#!/usr/bin/env python3
"""自动字幕（剪映式逐字高亮）：已知分段文案 -> 卡拉OK ASS -> 烧录。

用法：
  auto_caption.py segments.json 输入.mp4 输出.mp4 [--style karaoke|plain] [--ass-only out.ass]
segments.json 格式同 align_dub.py：[{"text":..,"start":..,"end":..}]
逐字时间按字数均分（配音是逐段合成的，均分误差小）；karaoke 样式当前字变黄。
"""
import argparse, json, subprocess, sys
from pathlib import Path

HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Source Han Sans SC,64,&H00FFFFFF,&H0000E5FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,2,80,80,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def ts(s):
    h = int(s//3600); m = int(s%3600//60); sec = s%60
    return f"{h}:{m:02d}:{sec:05.2f}"

def build_ass(segs, style):
    lines = [HEAD]
    for s in segs:
        text = s["text"].strip()
        start, end = float(s["start"]), float(s["end"])
        if style == "karaoke":
            chars = [c for c in text]
            total_cs = int((end-start)*100)
            per = max(1, total_cs//max(1, len(chars)))
            body = "".join(f"{{\\kf{per}}}{c}" for c in chars)
        else:
            body = text
        lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Cap,,0,0,0,,{body}")
    return "\n".join(lines)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("segments"); ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--style", default="karaoke", choices=["karaoke", "plain"])
    ap.add_argument("--ass-only", default="")
    a = ap.parse_args()
    segs = json.loads(Path(a.segments).read_text(encoding="utf-8"))
    ass = build_ass(segs, a.style)
    ass_path = a.ass_only or (a.out + ".ass")
    Path(ass_path).write_text(ass, encoding="utf-8")
    if a.ass_only:
        print(f"done {ass_path} segs={len(segs)}"); return
    r = subprocess.run(["ffmpeg","-y","-v","error","-i",a.video,"-vf",f"ass={ass_path}",
                        "-c:v","libx264","-crf","18","-preset","medium","-c:a","copy",a.out],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"失败:\n{r.stderr[-800:]}")
    print(f"done {a.out} style={a.style} segs={len(segs)} ass={ass_path}")

if __name__ == "__main__":
    main()
