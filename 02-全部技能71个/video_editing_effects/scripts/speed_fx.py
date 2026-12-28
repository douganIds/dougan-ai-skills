#!/usr/bin/env python3
"""变速/速度曲线：按时间段给不同倍速（慢动作、加速、卡点变速）。

用法：
  speed_fx.py 输入.mp4 输出.mp4 '[{"t0":0,"t1":3,"factor":0.5},{"t0":3,"t1":8,"factor":1.5}]'
未覆盖的时间段保持 1.0 倍。音频用 atempo 链同步（0.5–2.0 链式）。
"""
import json, subprocess, sys, tempfile
from pathlib import Path

def probe_dur(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())

def atempo_chain(f):
    parts = []
    while f > 2.0:
        parts.append("atempo=2.0"); f /= 2.0
    while f < 0.5:
        parts.append("atempo=0.5"); f /= 0.5
    parts.append(f"atempo={f:.4f}")
    return ",".join(parts)

def main():
    src, out, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    dur = probe_dur(src)
    # build full segment list covering [0,dur]
    segs, cur = [], 0.0
    for s in sorted(spec, key=lambda x: x["t0"]):
        if s["t0"] > cur:
            segs.append((cur, s["t0"], 1.0))
        segs.append((s["t0"], min(s["t1"], dur), float(s["factor"])))
        cur = min(s["t1"], dur)
    if cur < dur:
        segs.append((cur, dur, 1.0))
    with tempfile.TemporaryDirectory() as td:
        td = Path(td); parts = []
        for i, (t0, t1, f) in enumerate(segs):
            p = td/f"seg{i}.mp4"
            r = subprocess.run(["ffmpeg","-y","-v","error","-ss",str(t0),"-to",str(t1),"-i",src,
                                "-vf",f"setpts=PTS/{f},fps=30,format=yuv420p",
                                "-af",atempo_chain(f),"-c:v","libx264","-crf","18","-preset","medium",
                                "-c:a","aac","-b:a","192k",str(p)], capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"段{i}失败:\n{r.stderr[-600:]}")
            parts.append(p)
        lst = td/"list.txt"
        lst.write_text("\n".join(f"file '{p}'" for p in parts))
        r = subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),
                            "-c","copy",out], capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(f"拼接失败:\n{r.stderr[-600:]}")
    print(f"done {out} segs={len(segs)} new_dur={probe_dur(out):.2f}s (was {dur:.2f}s)")

if __name__ == "__main__":
    main()
