#!/usr/bin/env python3
"""Text effects for short videos, rendered with libass (ASS subtitles).

Generates an .ass file from timed lines with animated styles, and can burn
it into a video with ffmpeg. No third-party deps.

Styles:
  karaoke   逐字高亮变色 (per-character color sweep)
  typewriter 打字机 (characters appear one by one)
  pop       弹跳入场 (scale pop-in, Douyin title style)
  glow      发光描边标题 (thick outline + blur glow, static)
  slideup   上滑入场 (rise + fade)
  banner    色块横幅 (boxed background bar, good for prices)

Usage:
  text_fx.py lines.json out.ass [--style karaoke] [--pos bottom|center|top]
             [--size 56] [--color FFFFFF] [--accent FFD54F] [--font "Noto Sans CJK SC"]
  text_fx.py lines.json out.ass --render in.mp4 out.mp4

lines.json: [{"t0": 0.0, "t1": 3.0, "text": "三十秒视频，不到六块"}, ...]
Per-line "style" overrides the global style.
"""
import argparse, json, subprocess, sys

def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def bgr(hex_rgb):
    r, g, b = hex_rgb[0:2], hex_rgb[2:4], hex_rgb[4:6]
    return f"&H00{b}{g}{r}"

def esc(text):
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")

def style_line(name, font, size, color, outline_color, border, alignment, margin_v, bold=1, back="&H80000000", secondary="&H00FFFFFF"):
    return (f"Style: {name},{font},{size},{color},{secondary},{outline_color},{back},"
            f"{bold},0,0,0,100,100,0,0,{border},3,1,{alignment},40,40,{margin_v},1")

def karaoke_text(text, dur, words=None):
    # words: [{"word","start","end"}] 真实词级时间（whisperx_align.py 输出），
    # 有则按每词真实时长生成 \k（词间间隙并入前一词）；无则逐字均分。
    if words:
        out = []
        for i, w in enumerate(words):
            nxt = words[i + 1]["start"] if i + 1 < len(words) else w["end"]
            cs = max(1, int(round((nxt - w["start"]) * 100)))
            out.append(f"{{\\k{cs}}}{esc(w['word'])}")
        return "".join(out)
    chars = [c for c in text if c != "\n"]
    if not chars:
        return esc(text)
    per = max(1, int(dur * 100 / len(chars)))
    return "".join(f"{{\\k{per}}}{esc(c)}" for c in text)

def typewriter_events(t0, t1, text, style_name):
    chars = list(text)
    if not chars:
        return []
    step = (t1 - t0) / len(chars)
    events = []
    for i in range(len(chars)):
        s = t0 + i * step
        shown = esc("".join(chars[: i + 1]))
        events.append(f"Dialogue: 0,{ass_time(s)},{ass_time(t1)},{style_name},,0,0,0,,{shown}")
    return events

def build(lines, args):
    align = {"bottom": 2, "center": 5, "top": 8}[args.pos]
    margin_v = {"bottom": 90, "center": 0, "top": 70}[args.pos]
    main = bgr(args.color); accent = bgr(args.accent)
    styles = [
        style_line("Main", args.font, args.size, main, "&H00000000", 1, align, margin_v),
        style_line("Karaoke", args.font, args.size, accent, "&H00000000", 1, align, margin_v, secondary=main),
        style_line("Glow", args.font, int(args.size * 1.15), main, accent, 1, align, margin_v),
        style_line("Banner", args.font, args.size, main, "&H00000000", 3, align, margin_v, back="&H99000000"),
    ]
    events = []
    for ln in lines:
        t0, t1, text = float(ln["t0"]), float(ln["t1"]), ln["text"]
        style = ln.get("style", args.style)
        dur = t1 - t0
        an = {"bottom": "\\an2", "center": "\\an5", "top": "\\an8"}.get(ln.get("pos", ""), "")
        if style == "karaoke":
            body = karaoke_text(text, dur, ln.get("words"))
            events.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Karaoke,,0,0,0,,{{{an}\\fad(120,120)}}{body}")
        elif style == "typewriter":
            events += typewriter_events(t0, t1, text, "Main")
        elif style == "pop":
            body = esc(text)
            events.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Main,,0,0,0,,"
                          f"{{{an}\\fscx40\\fscy40\\t(0,220,\\fscx112\\fscy112)\\t(220,340,\\fscx100\\fscy100)\\fad(60,150)}}{body}")
        elif style == "glow":
            body = esc(text)
            events.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Glow,,0,0,0,,{{{an}\\blur2\\bord6\\fad(200,200)}}{body}")
        elif style == "slideup":
            body = esc(text)
            y_end = {"bottom": 980, "center": 540, "top": 120}[args.pos]
            events.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Main,,0,0,0,,"
                          f"{{\\move(960,{y_end + 90},960,{y_end},0,320)\\fad(200,200)}}{body}")
        elif style == "banner":
            body = esc(text)
            events.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Banner,,0,0,0,,{{{an}\\fad(150,150)}}{body}")
        else:
            raise SystemExit(f"unknown style: {style}")
    header = f"""[Script Info]
Title: text_fx
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
""" + "\n".join(styles) + """

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    return header + "\n".join(events) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lines"); ap.add_argument("out_ass")
    ap.add_argument("--style", default="karaoke",
                    choices=["karaoke", "typewriter", "pop", "glow", "slideup", "banner"])
    ap.add_argument("--pos", default="bottom", choices=["bottom", "center", "top"])
    ap.add_argument("--size", type=int, default=56)
    ap.add_argument("--color", default="FFFFFF")
    ap.add_argument("--accent", default="FFD54F")
    ap.add_argument("--font", default="Noto Sans CJK SC")
    ap.add_argument("--render", nargs=2, metavar=("IN", "OUT"))
    args = ap.parse_args()
    lines = json.load(open(args.lines, encoding="utf-8"))
    open(args.out_ass, "w", encoding="utf-8").write(build(lines, args))
    print(f"wrote {args.out_ass} ({len(lines)} lines, style={args.style})")
    if args.render:
        src, dst = args.render
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", src,
               "-vf", f"ass={args.out_ass}", "-c:a", "copy", dst]
        subprocess.run(cmd, check=True)
        print(f"rendered {dst}")

if __name__ == "__main__":
    main()
