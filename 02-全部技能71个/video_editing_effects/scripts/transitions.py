#!/usr/bin/env python3
"""多片段转场拼接（剪映式转场）：ffmpeg xfade + acrossfade。

用法：
  transitions.py --list
  transitions.py 输出.mp4 fadewhite 0.5 片段1.mp4 片段2.mp4 [片段3.mp4 ...]
  （第2参=转场样式，第3参=转场秒数；所有片段先统一到 1920x1080/30fps）
"""
import subprocess, sys

STYLES = {
    "fade": "fade", "fadewhite": "fadewhite", "fadeblack": "fadeblack",
    "wipeleft": "wipeleft", "wiperight": "wiperight", "wipeup": "wipeup", "wipedown": "wipedown",
    "slideleft": "slideleft", "slideright": "slideright", "slideup": "slideup", "slidedown": "slidedown",
    "zoomin": "zoomin", "circleopen": "circleopen", "circleclose": "circleclose",
    "dissolve": "dissolve", "pixelize": "pixelize", "radial": "radial",
    "smoothleft": "smoothleft", "smoothright": "smoothright",
}

def probe_dur(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        print(" ".join(STYLES)); return
    out, style, tdur = sys.argv[1], sys.argv[2], float(sys.argv[3])
    clips = sys.argv[4:]
    if style not in STYLES:
        sys.exit(f"未知转场 {style}，可用: {' '.join(STYLES)}")
    if len(clips) < 2:
        sys.exit("至少 2 个片段")
    durs = [probe_dur(c) for c in clips]
    inputs, fc = [], []
    for i, c in enumerate(clips):
        inputs += ["-i", c]
        fc.append(f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,settb=AVTB[v{i}]")
        fc.append(f"[{i}:a]aresample=44100[a{i}]")
    # chain xfade
    cur_v, cur_a, offset = "v0", "a0", durs[0]-tdur
    for i in range(1, len(clips)):
        nv, na = f"vx{i}", f"ax{i}"
        fc.append(f"[{cur_v}][v{i}]xfade=transition={STYLES[style]}:duration={tdur}:offset={offset:.3f}[{nv}]")
        fc.append(f"[{cur_a}][a{i}]acrossfade=d={tdur}[{na}]")
        cur_v, cur_a = nv, na
        offset += durs[i]-tdur
    cmd = ["ffmpeg","-y","-v","error",*inputs,"-filter_complex",";".join(fc),
           "-map",f"[{cur_v}]","-map",f"[{cur_a}]","-c:v","libx264","-crf","18","-preset","medium",
           "-c:a","aac","-b:a","192k",out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"失败:\n{r.stderr[-800:]}")
    total = sum(durs)-tdur*(len(clips)-1)
    print(f"done {out} style={style} clips={len(clips)} dur≈{total:.2f}s")

if __name__ == "__main__":
    main()
