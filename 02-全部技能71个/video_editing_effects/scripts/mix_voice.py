#!/usr/bin/env python3
"""Mix voiceover into a video: optional BGM ducking + publish loudness.

Usage:
  mix_voice.py video.mp4 voice.mp3 out.mp4 [--bgm music.mp3] [--bgm-db -22]
               [--lufs -14] [--voice-delay 0.3]

- Voice is compressed and loudness-normalized; BGM (if given) is ducked
  under the voice with sidechain compression.
- Final output measured and printed (integrated LUFS + true peak).
"""
import argparse, subprocess

def probe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("voice"); ap.add_argument("out")
    ap.add_argument("--bgm"); ap.add_argument("--bgm-db", type=float, default=-22)
    ap.add_argument("--lufs", type=float, default=-14)
    ap.add_argument("--voice-delay", type=float, default=0.3)
    args = ap.parse_args()
    vdur = probe_dur(args.video)
    delay_ms = int(args.voice_delay * 1000)
    fmt = "aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo"
    voice_chain = (f"[1:a]{fmt},adelay={delay_ms}|{delay_ms},apad,atrim=0:{vdur},"
                   f"acompressor=threshold=-18dB:ratio=3:makeup=4dB[voice]")
    if args.bgm:
        fc = (f"{voice_chain};"
              f"[2:a]{fmt},atrim=0:{vdur},volume={args.bgm_db}dB[bgm];"
              f"[voice]asplit=2[vmain][vside];"
              f"[bgm][vside]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[ducked];"
              f"[vmain][ducked]amix=inputs=2:duration=first:normalize=0,"
              f"loudnorm=I={args.lufs}:TP=-2.5[aout]")
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", args.video, "-i", args.voice,
               "-i", args.bgm, "-filter_complex", fc, "-map", "0:v", "-map", "[aout]",
               "-c:v", "copy", args.out]
    else:
        fc = f"{voice_chain};[voice]loudnorm=I={args.lufs}:TP=-2.5[aout]"
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", args.video, "-i", args.voice,
               "-filter_complex", fc, "-map", "0:v", "-map", "[aout]",
               "-c:v", "copy", args.out]
    subprocess.run(cmd, check=True)
    m = subprocess.run(["ffmpeg", "-i", args.out, "-af", "loudnorm=print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    import json, re
    block = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", m)
    if block:
        d = json.loads(block.group(0))
        print(f"done {args.out} LUFS={d['input_i']} TP={d['input_tp']}dB")
    else:
        print(f"done {args.out} (loudness measure unavailable)")

if __name__ == "__main__":
    main()
