#!/usr/bin/env python3
"""Voiceover TTS with three engines. Default: doubao (Volcano Engine).

Engines:
  doubao  豆包语音合成大模型 2.0 (火山引擎). Needs env DOUBAO_TTS_APP_ID and
          DOUBAO_TTS_ACCESS_KEY (from the secure vault flow, never in code).
          Supports [情感] segment markers -> per-segment emotion control.
  piper   Offline open-source (rhasspy/piper). Chinese voice in voices/.
  edge    Microsoft Edge neural voices (edge-tts). NOTE: in this VM the
          egress proxy breaks its WebSocket; works in normal networks.

Usage:
  voice_tts.py "文案" out.mp3 [--engine doubao] [--voice 小何] [--rate 1.0]
  voice_tts.py --file script.txt out.mp3 --voice 刘飞
  voice_tts.py --list-voices

Voice presets map friendly names to speaker IDs (see VOICES below).
Emotion markers for doubao: [开心]太好了！[严肃]但是要注意……
"""
import argparse, base64, json, os, re, subprocess, sys, urllib.request

VOICES = {
    # 豆包 2.0 预置音色 (seed-tts-2.0)
    "小何": ("zh_female_xiaohe_uranus_bigtts", "自然亲切女声，通用默认"),
    "Vivi": ("zh_female_vv_uranus_bigtts", "多语种女声，情感丰富"),
    "爽快思思": ("zh_female_shuangkuaisisi_uranus_bigtts", "爽朗活泼女声，带货/女团解说"),
    "甜美小源": ("zh_female_tianmeixiaoyuan_uranus_bigtts", "甜美女声"),
    "甜美桃子": ("zh_female_tianmeitaozi_uranus_bigtts", "甜美女声"),
    "邻家女孩": ("zh_female_linjianvhai_uranus_bigtts", "亲切邻家女声"),
    "清新女声": ("zh_female_qingxinnvsheng_uranus_bigtts", "清新淡雅女声"),
    "流畅女声": ("zh_female_liuchangnv_uranus_bigtts", "流畅自然，适合长文朗读"),
    "魅力女友": ("zh_female_meilinvyou_uranus_bigtts", "魅力成熟女声，御姐向"),
    "知性灿灿": ("zh_female_cancan_uranus_bigtts", "知性干练女声"),
    "云舟": ("zh_male_m191_uranus_bigtts", "通用男声，沉稳"),
    "小天": ("zh_male_taocheng_uranus_bigtts", "年轻男声"),
    "刘飞": ("zh_male_liufei_uranus_bigtts", "通用男声，情感控制效果好"),
    # piper 离线
    "花妍": ("piper:zh_CN-huayan-medium", "离线开源中文女声，无网可用"),
    # edge
    "晓晓": ("edge:zh-CN-XiaoxiaoNeural", "微软神经女声"),
    "云希": ("edge:zh-CN-YunxiNeural", "微软神经男声"),
}

def resource_id(speaker):
    if speaker.startswith("S_"):
        return "seed-icl-2.0"
    if "_uranus_" in speaker or speaker.startswith("saturn_"):
        return "seed-tts-2.0"
    return "seed-tts-1.0"

def parse_segments(text):
    parts = re.split(r"\[([^\]]+)\]", text)
    segs, emotion = [], None
    for i, p in enumerate(parts):
        if i % 2 == 1:
            emotion = p.strip()
        elif p.strip():
            segs.append((emotion, p.strip()))
    return segs or [(None, text.strip())]

def doubao_call(text, speaker, emotion=None, rate=1.0):
    app_id = os.environ.get("DOUBAO_TTS_APP_ID")
    key = os.environ.get("DOUBAO_TTS_ACCESS_KEY")
    if not app_id or not key:
        raise SystemExit("豆包引擎需要 DOUBAO_TTS_APP_ID 和 DOUBAO_TTS_ACCESS_KEY 环境变量（走安全页填写，不要写进代码）")
    additions = {}
    if emotion:
        additions["context_texts"] = [f"用{emotion}的语气说"]
    body = {
        "user": {"uid": "ong-video"},
        "req_params": {
            "text": text,
            "speaker": speaker,
            "audio_params": {"format": "mp3", "sample_rate": 24000,
                             "speech_rate": int((rate - 1) * 100)},
            "additions": json.dumps(additions, ensure_ascii=False),
        },
    }
    req = urllib.request.Request(
        "https://openspeech.bytedance.com/api/v3/tts/unidirectional",
        data=json.dumps(body, ensure_ascii=False).encode(),
        headers={"Content-Type": "application/json",
                 "X-Api-App-Id": app_id,
                 "X-Api-Access-Key": key,
                 "X-Api-Resource-Id": resource_id(speaker),
                 "X-Api-Request-Id": os.urandom(8).hex()},
        method="POST")
    audio = b""
    with urllib.request.urlopen(req, timeout=120) as resp:
        for line in resp:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if obj.get("code") not in (0, 20000000, None) and obj.get("data") is None:
                raise SystemExit(f"豆包 API 错误: {obj.get('code')} {obj.get('message')}")
            data = obj.get("data")
            if data:
                audio += base64.b64decode(data)
    if not audio:
        raise SystemExit("豆包 API 未返回音频数据")
    return audio

def synth_doubao(text, speaker, out, rate):
    chunks = []
    for emotion, seg in parse_segments(text):
        chunks.append(doubao_call(seg, speaker, emotion, rate))
    open(out, "wb").write(b"".join(chunks))

def synth_piper(text, voice, out, rate):
    here = os.path.dirname(os.path.abspath(__file__))
    model = os.path.join(here, "voices", f"{voice}.onnx")
    if not os.path.exists(model):
        raise SystemExit(f"piper 模型不存在: {model}")
    wav = out + ".wav"
    length_scale = str(round(1 / rate, 3))
    subprocess.run([os.path.join(here, ".venv/bin/piper"), "-m", model,
                    "--length-scale", length_scale, "-f", wav],
                   input=text.encode(), check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, out], check=True)
    os.remove(wav)

def synth_edge(text, voice, out, rate):
    import asyncio, ssl, certifi
    import edge_tts, edge_tts.network, edge_tts.communicate
    ctx = ssl.create_default_context(cafile=certifi.where())
    bundle = os.environ.get("SSL_CERT_FILE")
    if bundle and os.path.exists(bundle):
        ctx.load_verify_locations(cafile=bundle)
    edge_tts.network.SSL_CTX = ctx
    edge_tts.communicate.SSL_CTX = ctx
    rate_s = f"{int((rate - 1) * 100):+d}%"
    async def go():
        c = edge_tts.Communicate(text, voice, rate=rate_s,
                                 proxy=os.environ.get("https_proxy"))
        await c.save(out)
    asyncio.run(go())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="?"); ap.add_argument("out", nargs="?")
    ap.add_argument("--file"); ap.add_argument("--engine", default="doubao",
                    choices=["doubao", "piper", "edge"])
    ap.add_argument("--voice", default="小何")
    ap.add_argument("--rate", type=float, default=1.0)
    ap.add_argument("--list-voices", action="store_true")
    args = ap.parse_args()
    if args.list_voices:
        for name, (sid, desc) in VOICES.items():
            print(f"{name}\t{sid}\t{desc}")
        return
    text = open(args.file, encoding="utf-8").read() if args.file else args.text
    if not text or not args.out:
        raise SystemExit("需要文案（位置参数或 --file）和输出路径")
    sid, _ = VOICES.get(args.voice, (args.voice, ""))
    if args.engine == "doubao":
        synth_doubao(text, sid, args.out, args.rate)
    elif args.engine == "piper":
        synth_piper(text, sid.replace("piper:", ""), args.out, args.rate)
    else:
        synth_edge(text, sid.replace("edge:", ""), args.out, args.rate)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", args.out], capture_output=True, text=True).stdout.strip()
    print(f"done {args.out} duration={dur}s engine={args.engine} voice={args.voice}")

if __name__ == "__main__":
    main()
