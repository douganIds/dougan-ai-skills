#!/usr/bin/env python3
"""滤镜预设（剪映式调色）：电影感/清新/复古/黑白/高饱和/暖阳。

用法：
  filter_fx.py --list
  filter_fx.py 输入.mp4 输出.mp4 cinema
"""
import subprocess, sys

PRESETS = {
    "cinema": "eq=contrast=1.08:saturation=0.92,colorbalance=rs=-0.06:gs=0.0:bs=0.10:rh=0.08:gh=0.02:bh=-0.06,vignette=PI/5,noise=alls=5:allf=t",
    "fresh":  "eq=brightness=0.03:contrast=1.02:saturation=1.16,colorbalance=rs=0.02:bs=0.03",
    "retro":  "eq=contrast=1.04:saturation=0.78:brightness=0.02,colorbalance=rs=0.10:gs=0.03:bs=-0.10,vignette=PI/4,noise=alls=8:allf=t",
    "mono":   "hue=s=0,eq=contrast=1.12:brightness=0.01,vignette=PI/6",
    "vivid":  "eq=contrast=1.06:saturation=1.38:brightness=0.01",
    "warm":   "eq=brightness=0.02:saturation=1.08,colorbalance=rs=0.09:gs=0.02:bs=-0.09",
    "cool":   "eq=saturation=0.95,colorbalance=rs=-0.05:bs=0.10",
}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        print("cinema 电影感 / fresh 清新 / retro 复古 / mono 黑白 / vivid 高饱和 / warm 暖阳 / cool 冷调")
        return
    src, out, preset = sys.argv[1], sys.argv[2], sys.argv[3]
    if preset not in PRESETS:
        sys.exit(f"未知滤镜 {preset}，可用: {' '.join(PRESETS)}")
    r = subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-vf",PRESETS[preset],
                        "-c:v","libx264","-crf","18","-preset","medium","-c:a","copy",out],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"失败:\n{r.stderr[-800:]}")
    print(f"done {out} filter={preset}")

if __name__ == "__main__":
    main()
