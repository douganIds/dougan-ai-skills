#!/usr/bin/env python3
"""程序化 BGM 生成：离线合成可循环背景音乐床（零版权风险、零凭证）。

用法：
  bgm_fx.py --mood tech --duration 30 --out bgm.wav
  bgm_fx.py --list

情绪：tech 科技律动 / chill 轻快日常 / epic 大气燃系 / tense 紧张悬念
原理：numpy 合成和弦铺底+贝斯+琶音+软鼓点，8 小节循环，交叉淡化拼接到目标时长。
输出峰值归一到 -6 dB，配音混音时用 mix_voice.py 做闪避。
"""
import argparse, subprocess, sys
import numpy as np

SR = 44100

def note_freq(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

def adsr(n, a=0.01, d=0.1, s=0.7, r=0.1, sr=SR):
    env = np.ones(n)
    ai, di, ri = int(a*sr), int(d*sr), int(r*sr)
    if ai: env[:ai] = np.linspace(0, 1, ai)
    if di: env[ai:ai+di] = np.linspace(1, s, di)
    if ri: env[-ri:] *= np.linspace(1, 0, ri)
    return env

def tone(freq, dur, kind="sine", sr=SR):
    t = np.arange(int(dur*sr)) / sr
    if kind == "sine":
        y = np.sin(2*np.pi*freq*t)
    elif kind == "tri":
        y = np.sin(2*np.pi*freq*t) + 0.3*np.sin(4*np.pi*freq*t) + 0.1*np.sin(6*np.pi*freq*t)
    elif kind == "saw_soft":
        y = np.sin(2*np.pi*freq*t) + 0.4*np.sin(4*np.pi*freq*t) + 0.2*np.sin(6*np.pi*freq*t) + 0.1*np.sin(8*np.pi*freq*t)
    return y

def lowpass(y, cutoff=1200, sr=SR):
    # one-pole
    alpha = 1 - np.exp(-2*np.pi*cutoff/sr)
    out = np.empty_like(y)
    acc = 0.0
    for i, v in enumerate(y):
        acc += alpha * (v - acc)
        out[i] = acc
    return out

def kick(dur=0.25, sr=SR):
    t = np.arange(int(dur*sr)) / sr
    f = 120 * np.exp(-t*30) + 40
    ph = 2*np.pi*np.cumsum(f)/sr
    return np.sin(ph) * np.exp(-t*18)

def hat(dur=0.05, sr=SR):
    n = int(dur*sr)
    y = np.random.default_rng(7).standard_normal(n)
    y = np.diff(np.concatenate([[0], y]))  # crude highpass
    return y * np.exp(-np.arange(n)/sr*120) * 0.5

MOODS = {
    # chords: list of (root_midi, [intervals]) per bar; arp_scale pentatonic offsets
    "tech":  dict(bpm=122, chords=[(57,[0,3,7]),(53,[0,4,7]),(48,[0,4,7]),(55,[0,4,7])],
                  arp=[0,3,7,10,12,10,7,3], kick=True, hat=True, pad_gain=0.16, arp_gain=0.20),
    "chill": dict(bpm=92,  chords=[(48,[0,4,7]),(53,[0,4,7]),(57,[0,3,7]),(55,[0,4,7])],
                  arp=[0,4,7,12,7,4], kick=False, hat=False, pad_gain=0.20, arp_gain=0.16),
    "epic":  dict(bpm=104, chords=[(50,[0,3,7]),(46,[0,4,7]),(53,[0,4,7]),(48,[0,4,7])],
                  arp=[0,3,7,12,15,12,7,3], kick=True, hat=False, pad_gain=0.24, arp_gain=0.14),
    "tense": dict(bpm=138, chords=[(52,[0,3,7]),(52,[0,3,7]),(51,[0,3,7]),(50,[0,3,7])],
                  arp=[0,3,6,12], kick=True, hat=True, pad_gain=0.12, arp_gain=0.10),
}

def render_loop(cfg, bars=8):
    bpm = cfg["bpm"]; beat = 60.0/bpm; bar = beat*4
    total = int(bar*bars*SR)
    y = np.zeros(total)
    chords = cfg["chords"]
    for b in range(bars):
        root, ivals = chords[b % len(chords)]
        b0 = int(b*bar*SR)
        # pad
        pad_len = int(bar*SR)
        pad = np.zeros(pad_len)
        for iv in ivals:
            for det in (-4, 0, 4):
                f = note_freq(root+12+iv) * 2**(det/1200)
                pad += tone(f, bar, "saw_soft")
        pad = lowpass(pad, 900) * adsr(pad_len, a=0.4, d=0.3, s=0.8, r=0.4) * cfg["pad_gain"]
        y[b0:b0+pad_len] += pad[:total-b0]
        # bass on beats 1 & 3 (tense: 8ths pulse)
        bass_steps = 8 if cfg is MOODS["tense"] else 2
        for s in range(bass_steps):
            t0 = b0 + int(s*(bar/bass_steps)*SR)
            bl = int(0.32*SR)
            seg = tone(note_freq(root), 0.32, "tri") * adsr(bl, a=0.005, d=0.08, s=0.6, r=0.08) * 0.30
            y[t0:t0+bl] += seg[:max(0,total-t0)]
        # arpeggio 8ths
        arp = cfg["arp"]
        for s in range(8):
            t0 = b0 + int(s*(bar/8)*SR)
            note = root + 24 + arp[s % len(arp)]
            al = int(0.22*SR)
            seg = tone(note_freq(note), 0.22, "tri") * adsr(al, a=0.003, d=0.05, s=0.4, r=0.06) * cfg["arp_gain"]
            y[t0:t0+al] += seg[:max(0,total-t0)]
        # drums
        if cfg["kick"]:
            for s in (0, 2):
                t0 = b0 + int(s*beat*SR)
                k = kick()
                y[t0:t0+len(k)] += k[:max(0,total-t0)] * 0.5
        if cfg["hat"]:
            for s in (1, 3):
                t0 = b0 + int(s*beat*SR)
                h = hat()
                y[t0:t0+len(h)] += h[:max(0,total-t0)] * 0.18
    return y

def tile_to(y, duration, sr=SR):
    target = int(duration*sr)
    if len(y) >= target:
        out = y[:target].copy()
    else:
        xf = int(0.5*sr)
        out = y.copy()
        while len(out) < target:
            nxt = y.copy()
            head = nxt[:xf] * np.linspace(0, 1, xf) + out[-xf:] * np.linspace(1, 0, xf)
            out = np.concatenate([out[:-xf], head, nxt[xf:]])
        out = out[:target]
    # fade in/out 0.3s
    fi = int(0.3*sr)
    out[:fi] *= np.linspace(0, 1, fi)
    out[-fi:] *= np.linspace(1, 0, fi)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mood", default="tech", choices=list(MOODS))
    ap.add_argument("--duration", type=float, default=30.0)
    ap.add_argument("--out", default="bgm.wav")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    if args.list:
        for k, v in MOODS.items():
            print(k, f"BPM {v['bpm']}")
        return
    y = render_loop(MOODS[args.mood])
    y = tile_to(y, args.duration)
    y = np.tanh(y * 1.2)
    peak = np.max(np.abs(y)) or 1.0
    y = y / peak * 0.5  # -6 dB peak
    pcm = (y * 32767).astype(np.int16)
    import wave
    with wave.open(args.out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg","-hide_banner","-i",args.out,"-af","loudnorm=print_format=json","-f","null","-"],
                       capture_output=True, text=True)
    lufs = ""
    for line in r.stderr.splitlines():
        if '"input_i"' in line:
            lufs = line.strip()
    print(f"done {args.out} mood={args.mood} dur={args.duration}s peak=-6dB {lufs}")

if __name__ == "__main__":
    main()
