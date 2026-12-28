#!/usr/bin/env python3
"""音效合成与摆放：whoosh/pop/click/ding/riser/impact，离线合成零版权。

用法：
  sfx_fx.py --list
  sfx_fx.py make whoosh out.wav
  sfx_fx.py place 输入.mp4 输出.mp4 '[{"t":2.7,"sfx":"whoosh","gain":0.5},{"t":6.8,"sfx":"pop"}]'
"""
import argparse, json, subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(11)

def env_exp(n, rate):
    return np.exp(-np.arange(n)/SR*rate)

def make_sfx(name):
    if name == "whoosh":
        n = int(0.6*SR); t = np.arange(n)/SR
        noise = rng.standard_normal(n)
        # sweeping bandpass via time-varying one-pole pair (approx): modulate amplitude + lowpass sweep
        fc = 400 + 2400*np.sin(np.pi*t/0.6)**2
        y = np.empty(n); acc = 0.0
        for i, v in enumerate(noise):
            a = 1-np.exp(-2*np.pi*fc[i]/SR)
            acc += a*(v-acc); y[i] = acc
        return y * np.sin(np.pi*t/0.6)**1.5 * 2.2
    if name == "pop":
        n = int(0.12*SR); t = np.arange(n)/SR
        f = 500*np.exp(-t*40)+90
        ph = 2*np.pi*np.cumsum(f)/SR
        return np.sin(ph)*env_exp(n, 35)
    if name == "click":
        n = int(0.04*SR)
        y = rng.standard_normal(n)
        sos = butter(2, 3000, btype="highpass", fs=SR, output="sos")
        return sosfilt(sos, y)*env_exp(n, 160)*0.7
    if name == "ding":
        n = int(0.7*SR); t = np.arange(n)/SR
        return (np.sin(2*np.pi*1568*t)+0.4*np.sin(2*np.pi*3136*t))*env_exp(n, 7)*0.6
    if name == "riser":
        n = int(0.9*SR); t = np.arange(n)/SR
        f = 200*(6**(t/0.9))
        ph = 2*np.pi*np.cumsum(f)/SR
        return np.sin(ph)*(t/0.9)**2*0.5
    if name == "impact":
        n = int(0.5*SR); t = np.arange(n)/SR
        low = np.sin(2*np.pi*58*t)*env_exp(n, 9)
        noise = rng.standard_normal(n)*env_exp(n, 40)*0.4
        return low+noise
    sys.exit(f"未知音效 {name}，可用: whoosh pop click ding riser impact")

def write_wav(path, y):
    peak = np.max(np.abs(y)) or 1.0
    pcm = (y/peak*0.8*32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"失败: {' '.join(map(str,cmd))}\n{r.stderr[-600:]}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list or a.cmd == "":
        print("whoosh 呼啸转场 / pop 弹出 / click 点击 / ding 叮提示 / riser 上升蓄势 / impact 撞击")
        return
    if a.cmd == "make":
        write_wav(a.args[1], make_sfx(a.args[0]))
        print("done", a.args[1])
        return
    if a.cmd == "place":
        src, out, spec = a.args[0], a.args[1], json.loads(a.args[2])
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            inputs, filters = [], []
            for i, s in enumerate(spec):
                p = td/f"sfx{i}.wav"
                write_wav(p, make_sfx(s["sfx"]))
                inputs += ["-i", str(p)]
                ms = int(s["t"]*1000); g = s.get("gain", 0.6)
                filters.append(f"[{i+1}:a]adelay={ms}|{ms},volume={g}[s{i}]")
            mix = "".join(f"[s{i}]" for i in range(len(spec)))
            fc = ";".join(filters) + f";[0:a]{mix}amix=inputs={len(spec)+1}:duration=first:normalize=0[a]"
            run(["ffmpeg","-y","-v","error","-i",src,*inputs,"-filter_complex",fc,
                 "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k",out])
        print(f"done {out} placed={len(spec)}")
        return
    sys.exit("cmd 需为 make 或 place")

if __name__ == "__main__":
    main()
