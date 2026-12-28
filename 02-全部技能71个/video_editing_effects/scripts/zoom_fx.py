#!/usr/bin/env python3
"""Smooth zoom + highlight effects for screen-recording videos.

Usage: zoom_fx.py input.mp4 output.mp4 plan.json

Plan format:
{
  "fps": 30,
  "fade_in": 0.25, "fade_out": 0.3, "fade_color": [255,255,255],
  "keyframes": [{"t":0,"cx":960,"cy":448,"zoom":1.0}, ...],
  "highlights": [{"t0":1,"t1":3,"x":90,"y":310,"w":330,"h":80,
                  "color":[124,58,237]}, ...]
}
Coordinates are source pixels. Zoom interpolates with smoothstep easing.
"""
import json, math, subprocess, sys
from PIL import Image, ImageDraw

def probe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "json", path])
    s = json.loads(out)["streams"][0]
    return s["width"], s["height"]

def smooth(u):
    return u * u * (3 - 2 * u)

def cam_at(kfs, t):
    if t <= kfs[0]["t"]:
        k = kfs[0]; return k["cx"], k["cy"], k["zoom"]
    for a, b in zip(kfs, kfs[1:]):
        if a["t"] <= t <= b["t"]:
            span = max(b["t"] - a["t"], 1e-6)
            u = smooth((t - a["t"]) / span)
            cx = a["cx"] + (b["cx"] - a["cx"]) * u
            cy = a["cy"] + (b["cy"] - a["cy"]) * u
            z = math.exp(math.log(a["zoom"]) + (math.log(b["zoom"]) - math.log(a["zoom"])) * u)
            return cx, cy, z
    k = kfs[-1]; return k["cx"], k["cy"], k["zoom"]

def main():
    inp, outp, plan_path = sys.argv[1], sys.argv[2], sys.argv[3]
    plan = json.load(open(plan_path))
    fps = plan.get("fps", 30)
    W, H = probe(inp)
    kfs = sorted(plan["keyframes"], key=lambda k: k["t"])
    hls = plan.get("highlights", [])
    fade_in = plan.get("fade_in", 0.0)
    fade_out = plan.get("fade_out", 0.0)
    fc = tuple(plan.get("fade_color", [255, 255, 255]))

    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", inp, "-vf", f"fps={fps}",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-i", inp, "-map", "0:v", "-map", "1:a?",
         "-vf", "eq=saturation=1.05:contrast=1.02,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", outp],
        stdin=subprocess.PIPE)

    frame_size = W * H * 3
    idx = 0
    # first pass count unknown; fade_out needs duration: probe it
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", inp]).strip())
    while True:
        buf = dec.stdout.read(frame_size)
        if len(buf) < frame_size:
            break
        t = idx / fps
        img = Image.frombytes("RGB", (W, H), buf)
        cx, cy, z = cam_at(kfs, t)
        cw, ch = W / z, H / z
        x0 = min(max(cx - cw / 2, 0), W - cw)
        y0 = min(max(cy - ch / 2, 0), H - ch)
        box = (int(round(x0)), int(round(y0)), int(round(x0 + cw)), int(round(y0 + ch)))
        frame = img.crop(box).resize((W, H), Image.LANCZOS)

        active = [h for h in hls if h["t0"] <= t <= h["t1"]]
        if active:
            overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(overlay)
            for h in active:
                a_in = min(1.0, (t - h["t0"]) / 0.3) if t - h["t0"] < 0.3 else 1.0
                a_out = min(1.0, (h["t1"] - t) / 0.3) if h["t1"] - t < 0.3 else 1.0
                alpha = int(255 * min(a_in, a_out))
                col = tuple(h.get("color", [124, 58, 237]))
                ox = (h["x"] - x0) * z; oy = (h["y"] - y0) * z
                ow = h["w"] * z; oh = h["h"] * z
                pulse = 1 + 0.25 * math.sin(t * 6.0)
                for i, (pad, aa) in enumerate([(10, 50), (6, 90), (2, 150)]):
                    d.rounded_rectangle(
                        [ox - pad, oy - pad, ox + ow + pad, oy + oh + pad],
                        radius=14, outline=col + (int(alpha * aa / 255),),
                        width=max(2, int(3 * pulse)))
                d.rounded_rectangle([ox, oy, ox + ow, oy + oh], radius=12,
                                    outline=col + (alpha,), width=max(3, int(5 * pulse)))
            frame = Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB")

        f = 0.0
        if fade_in and t < fade_in:
            f = 1 - t / fade_in
        if fade_out and t > dur - fade_out:
            f = max(f, (t - (dur - fade_out)) / fade_out)
        if f > 0:
            frame = Image.blend(frame, Image.new("RGB", (W, H), fc), min(f, 1.0))

        enc.stdin.write(frame.tobytes())
        idx += 1
    dec.stdout.close(); dec.wait()
    enc.stdin.close(); enc.wait()
    print(f"frames={idx} dur={dur:.2f} out={outp}")

if __name__ == "__main__":
    main()
