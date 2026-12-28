#!/usr/bin/env python3
"""分段对齐配音：逐段生成 Muse 中文配音，按时间表摆放，与无声视频合成。

默认音色 = 台湾妹子（Lily 女声 avocado_v2:Lily，豆干AI 2026-12-20 定版命名）。
默认带感情处理（豆干AI 2026-12-20 试听选定「感情版」）：标点强化 + 语速 105；
Muse TTS 无感情开关，靠文案标点与语速叠出情绪。用 --no-emotion 关闭。
用法：
  align_dub.py segments.json silent.mp4 out.mp4 [--voice avocado_v2:Lily] [--speed 100] [--no-emotion]

segments.json 格式：
  [{"text": "AI生成视频的价格被打下来了！", "start": 0.2, "end": 2.9}, ...]

规则（实测经验）：
- 每段单独合成，时长超窗口时 atempo 加速上限 1.15；超太多会警告——
  正确做法是删减文案或放慢视频镜头（zoom_fx/ffmpeg setpts），不要硬加速人声。
- 摆放后整体 loudnorm 到 -15 LUFS / TP -2.0，再复测一遍报数。
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

TTS = "/opt/hatch/bin/tts"
MAX_ATEMPO = 1.15

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"失败: {' '.join(map(str, cmd))}\n{r.stderr[-800:]}")
    return r

def duration(p):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(p)])
    return float(r.stdout.strip())

PUNCH_WORDS = ("块", "搞定", "拉满", "免费", "会员", "打下来", "手慢", "太香", "全搞定")

def emotion_prep(text):
    """感情处理·标点强化：疑问钩子加叹号，含卖点词的句末改感叹。
    只动标点不动词句，避免改变原意。"""
    t = text.replace("？", "？！").replace("?", "？！")
    out = []
    for sent in t.replace("。", "。\n").split("\n"):
        s = sent.strip()
        if s.endswith("。") and any(w in s for w in PUNCH_WORDS):
            s = s[:-1] + "！"
        if s:
            out.append(s)
    return "".join(out)

def synth(text, out, voice, speed):
    run([TTS, "speak", "--language", "zh", "--voice", voice,
         "--speed", str(speed), "--output", str(out), "--text-stdin"],
        input=text)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("segments")
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--voice", default="avocado_v2:Lily", help="Muse TTS 音色 ID，默认台湾妹子（Lily 女声，豆干AI 2026-12-20 试听8个音色后定版并命名）；备选 Aria=avocado_v2:MAI_01，旧男声中文变体=default")
    ap.add_argument("--speed", type=int, default=100)
    ap.add_argument("--emotion", action=argparse.BooleanOptionalAction, default=True,
                    help="感情处理（默认开）：标点强化+语速105；--no-emotion 关闭")
    ap.add_argument("--lufs", type=float, default=-15.0)
    args = ap.parse_args()
    speed = args.speed
    if args.emotion and speed == 100:
        speed = 105

    segs = json.loads(Path(args.segments).read_text(encoding="utf-8"))
    vdur = duration(args.video)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        inputs, filters = [], []
        for i, s in enumerate(segs):
            mp3 = td / f"seg{i}.mp3"
            text = emotion_prep(s["text"]) if args.emotion else s["text"]
            synth(text, mp3, args.voice, speed)
            d = duration(mp3)
            window = s["end"] - s["start"]
            tempo = 1.0
            if d > window:
                tempo = d / window
                if tempo > MAX_ATEMPO:
                    print(f"警告: 第{i}段需加速 {tempo:.2f}x 超上限 {MAX_ATEMPO}，"
                          f"请删减文案或放慢视频镜头。文本: {s['text']}", file=sys.stderr)
                    tempo = MAX_ATEMPO
            inputs += ["-i", str(mp3)]
            delay = int(s["start"] * 1000)
            fc = f"[{i}:a]"
            if tempo > 1.0:
                fc += f"atempo={tempo:.3f},"
            fc += f"adelay={delay}|{delay}[a{i}]"
            filters.append(fc)
            print(f"段{i}: {s['start']:.2f}s 起, 原始 {d:.2f}s, 窗口 {window:.2f}s, atempo {tempo:.2f}")
        mix = "".join(f"[a{i}]" for i in range(len(segs)))
        filters.append(f"{mix}amix=inputs={len(segs)}:normalize=0,apad=whole_dur={vdur:.2f}[vo]")
        voice_wav = td / "voice.wav"
        run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex",
             ";".join(filters), "-map", "[vo]", str(voice_wav)])
        tmp = td / "tmp.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-i", args.video, "-i", str(voice_wav),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-af", "acompressor=threshold=-18dB:ratio=3:attack=5:release=120,"
                    f"loudnorm=I={args.lufs}:TP=-2.0:LRA=11",
             "-c:a", "aac", "-b:a", "192k", "-shortest", str(tmp)])
        run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-c:v", "copy",
             "-af", f"loudnorm=I={args.lufs}:TP=-2.0:LRA=11",
             "-c:a", "aac", "-b:a", "192k", args.out])
    r = run(["ffmpeg", "-v", "info", "-i", args.out, "-af",
             "loudnorm=print_format=json", "-f", "null", "-"])
    tail = r.stderr[r.stderr.rindex("{"):]
    m = json.loads(tail[:tail.rindex("}") + 1])
    print(f"done {args.out} LUFS={m['input_i']} TP={m['input_tp']}dB 时长={duration(args.out):.2f}s")

if __name__ == "__main__":
    main()
