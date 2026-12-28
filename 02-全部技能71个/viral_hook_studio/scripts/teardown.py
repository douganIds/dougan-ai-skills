#!/usr/bin/env python3
"""爆款拆解素材包：链接/本地视频 -> 抽帧拼图 + 规格 + 场景切点，供 Muse 视觉拆解。

用法：
  teardown.py <抖音/小红书链接或本地mp4> [--out DIR] [--fps 1]

链接走 ~/workspace/tools/video_link_fetch/fetch_video.py 下载（抖音分享页直链/小红书 explore 改写）。
输出：<out>/frames/ 逐秒帧、contact.jpg 拼图、spec.json（时长/分辨率/响度/切点）、audio.wav。
"""
import argparse, json, subprocess, sys
from pathlib import Path

FETCH = Path.home() / "workspace/tools/video_link_fetch/fetch_video.py"

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"失败: {' '.join(map(str, cmd))}\n{r.stderr[-600:]}")
    return r

def probe(p):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=width,height,r_frame_rate,codec_type", "-show_entries",
             "format=duration,size", "-of", "json", str(p)])
    return json.loads(r.stdout)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out", default="")
    ap.add_argument("--fps", type=float, default=1.0)
    args = ap.parse_args()

    src = Path(args.src)
    if args.src.startswith("http"):
        out = Path(args.out or "teardown_out")
        out.mkdir(parents=True, exist_ok=True)
        run([sys.executable, str(FETCH), args.src, "--out", str(out / "dl")])
        vids = sorted((out / "dl").rglob("*.mp4"))
        if not vids:
            sys.exit("下载失败：未找到 mp4")
        src = vids[0]
    else:
        out = Path(args.out or f"teardown_{src.stem}")
        out.mkdir(parents=True, exist_ok=True)
    if not src.exists():
        sys.exit(f"文件不存在: {src}")

    frames = out / "frames"; frames.mkdir(exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
         "-vf", f"fps={args.fps},scale=480:-1", str(frames / "f_%04d.jpg")])
    flist = sorted(frames.glob("*.jpg"))
    # 拼图：每行 6 张
    from PIL import Image
    if flist:
        ims = [Image.open(f) for f in flist[:60]]
        w, h = ims[0].size
        cols = 6
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (w * cols, h * rows), "black")
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet.save(out / "contact.jpg", quality=85)
    # 场景切点
    r = subprocess.run(["ffmpeg", "-i", str(src), "-vf",
                        "select='gt(scene,0.4)',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True)
    cuts = []
    for line in r.stderr.splitlines():
        if "pts_time:" in line:
            cuts.append(round(float(line.split("pts_time:")[1].split()[0]), 2))
    # 音频与响度
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vn", "-ac", "1",
         "-ar", "16000", str(out / "audio.wav")])
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(src), "-af",
                        "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    loud = {}
    if "{" in r.stderr:
        tail = r.stderr[r.stderr.rindex("{"):]
        loud = json.loads(tail[:tail.rindex("}") + 1])
    spec = {"source": str(src), "probe": probe(src), "scene_cuts": cuts,
            "frames": len(flist), "loudness": {k: loud.get(k) for k in
            ("input_i", "input_tp")}}
    (out / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
    print(f"拆解包就绪: {out} 帧={len(flist)} 切点={cuts} "
          f"响度={spec['loudness']}")

if __name__ == "__main__":
    main()
