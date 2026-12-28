#!/usr/bin/env python3
"""封面自动组装：精彩帧+花字标题 -> 封面png -> 定格为视频首帧 -> 小预览+原片。
本地原创实现，只借鉴 ffmpeg thumbnail 滤镜 / vcsi 接触表思路，不运行外部代码。
用法:
  cover_auto.py 成片.mp4 --title "生图插件的最高的山来了！" --out-dir 目录
  cover_auto.py 成片.mp4 --cover 已有封面.png --out-dir 目录
  cover_auto.py 成片.mp4 --title "..." --at 2.5   # 指定精彩帧秒数
首帧组装法: overlay enable='eq(n,0)' 只替换第0帧，时长/音轨不变，不影响效果。
"""
import argparse, json, os, subprocess, sys
from pathlib import Path

HUAZI = Path.home() / "workspace/custom-skills/video_editing_effects/scripts/huazi_fx.py"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"命令失败: {' '.join(map(str,cmd))}\n{r.stderr[-2000:]}")
    return r

def probe(path):
    r = run(["ffprobe","-v","error","-show_entries",
             "stream=codec_type,width,height,r_frame_rate",
             "-show_entries","format=duration","-of","json",str(path)])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"]=="video")
    fps = eval(v["r_frame_rate"]) if "/" in v["r_frame_rate"] else float(v["r_frame_rate"])
    return v["width"], v["height"], fps, float(d["format"]["duration"])

def pick_frame(video, out_png, at, w, h):
    if at is not None:
        run(["ffmpeg","-y","-ss",str(at),"-i",str(video),"-frames:v","1",
             "-vf",f"scale={w}:{h}","-update","1",str(out_png)])
        return f"指定 {at}s"
    # ffmpeg thumbnail 滤镜: 一批帧里挑最典型帧，自动跳过黑/白闪帧
    run(["ffmpeg","-y","-i",str(video),"-vf",
         f"thumbnail=300,scale={w}:{h}","-frames:v","1","-update","1",str(out_png)])
    return "thumbnail滤镜自动选帧"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--title", default="")
    ap.add_argument("--cover", default="", help="已有封面png，跳过选帧花字")
    ap.add_argument("--at", type=float, default=None, help="精彩帧秒数")
    ap.add_argument("--out-dir", default="")
    ap.add_argument("--name", default="", help="输出名前缀，默认视频名")
    ap.add_argument("--style", default="hot")
    ap.add_argument("--font", default="huangyou")
    a = ap.parse_args()
    video = Path(a.video).expanduser().resolve()
    out = Path(a.out_dir).expanduser() if a.out_dir else video.parent
    out.mkdir(parents=True, exist_ok=True)
    name = a.name or video.stem
    w, h, fps, dur = probe(video)

    cover = out / f"{name}-封面.png"
    if a.cover:
        run(["ffmpeg","-y","-i",a.cover,"-vf",f"scale={w}:{h}","-frames:v","1",
             "-update","1",str(cover)])
        how = "已有封面"
    else:
        frame = out / f"{name}-精彩帧.png"
        how = pick_frame(video, frame, a.at, w, h)
        if a.title:
            # 花字顶部居中：先出透明花字量宽，再合成（huazi --bg 直接合成，pos 估算居中）
            size = max(60, int(w * 0.075))
            run([sys.executable, str(HUAZI), "--text", a.title, "--style", a.style,
                 "--font", a.font, "--shear", "-12", "--size", str(size),
                 "--bg", str(frame), "--pos", f"{int(w*0.06)},{int(h*0.04)}",
                 "--out", str(cover)])
        else:
            frame.replace(cover)

    orig = out / f"{name}-封面首帧-原片.mp4"
    run(["ffmpeg","-y","-i",str(video),"-i",str(cover),"-filter_complex",
         f"[1:v]scale={w}:{h}[c];[0:v][c]overlay=0:0:enable='eq(n,0)'[v]",
         "-map","[v]","-map","0:a?","-c:v","libx264","-crf","18","-preset","medium",
         "-pix_fmt","yuv420p","-r",str(fps),"-c:a","copy","-movflags","+faststart",
         str(orig)])
    pw = 854 if w >= h else 480
    ph = int(pw * h / w) // 2 * 2
    prev = out / f"{name}-封面首帧-小预览.mp4"
    run(["ffmpeg","-y","-i",str(orig),"-vf",f"scale={pw}:{ph}",
         "-c:v","libx264","-crf","26","-preset","fast","-pix_fmt","yuv420p",
         "-c:a","aac","-b:a","96k","-movflags","+faststart",str(prev)])

    # 验证：首帧抽出、时长不变
    chk = out / f"{name}-首帧核对.png"
    run(["ffmpeg","-y","-i",str(orig),"-frames:v","1","-update","1",str(chk)])
    _,_,_,dur2 = probe(orig)
    print(json.dumps({"cover":str(cover),"original":str(orig),"preview":str(prev),
                      "first_frame_check":str(chk),"pick":how,
                      "size":f"{w}x{h}","fps":fps,
                      "duration_before":round(dur,3),"duration_after":round(dur2,3)},
                     ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
