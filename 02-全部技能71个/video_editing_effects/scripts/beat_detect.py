#!/home/hatch/workspace/tools/audio_beat/.venv/bin/python
"""Beat detection for short-video workflows.

Usage:
    beat_detect.py <audio_file> [output_json_path]

Uses librosa to load audio and run beat tracking. Outputs JSON:
    {
      "file": "...",
      "duration_s": float,
      "bpm": float,
      "beat_count": int,
      "beats_s": [float, ...],
      "onsets_s": [float, ...],
      "sample_rate": int,
      "elapsed_s": float
    }

Without output path, JSON is printed to stdout.
Exits non-zero on missing/unreadable input.
Supports mp3/wav/flac/ogg natively via librosa/soundfile; mp4/mov/m4a
fall back to ffmpeg extraction when direct decoding fails.
"""
import json
import os
import subprocess
import sys
import tempfile
import time


def eprint(*args):
    print(*args, file=sys.stderr)


def load_audio(path, sr=22050):
    """Load audio with librosa; fall back to ffmpeg for video containers."""
    import librosa

    try:
        y, loaded_sr = librosa.load(path, sr=sr, mono=True)
        return y, loaded_sr
    except Exception as first_err:
        # Try ffmpeg extraction (handles mp4/mov/mkv/webm etc.)
        ext = os.path.splitext(path)[1].lower()
        video_exts = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v", ".m4a"}
        if ext not in video_exts and ext not in {".mp3", ".wav", ".flac", ".ogg"}:
            raise
        # Attempt ffmpeg route regardless for video-ish files
        tmp = None
        try:
            fd, tmp = tempfile.mkstemp(suffix=".wav", dir="/tmp")
            os.close(fd)
            cmd = [
                "ffmpeg", "-y", "-v", "error",
                "-i", path,
                "-vn", "-ac", "1", "-ar", str(sr),
                tmp,
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            if result.returncode != 0:
                raise RuntimeError(
                    f"librosa load failed ({first_err}); ffmpeg also failed: {result.stderr.strip()}"
                )
            y, loaded_sr = librosa.load(tmp, sr=sr, mono=True)
            return y, loaded_sr
        finally:
            if tmp and os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass


def detect(path):
    import librosa
    import numpy as np

    start = time.time()
    y, sr = load_audio(path, sr=22050)
    if y is None or len(y) == 0:
        raise RuntimeError("audio is empty after decoding")

    duration_s = float(librosa.get_duration(y=y, sr=sr))

    # Beat tracking (units='time' gives seconds directly)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
    # tempo may be ndarray (librosa >= 0.10 returns array even for mono)
    bpm = float(np.asarray(tempo).flatten()[0]) if np.size(tempo) else 0.0
    beats_s = [round(float(b), 4) for b in np.asarray(beats).flatten()]

    # Onsets (optional but useful for cut points)
    try:
        onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
        onsets_s = [round(float(o), 4) for o in np.asarray(onsets).flatten()]
    except Exception as exc:
        eprint(f"warning: onset detection failed: {exc}")
        onsets_s = []

    elapsed_s = round(time.time() - start, 3)

    return {
        "file": os.path.abspath(path),
        "duration_s": round(duration_s, 4),
        "bpm": round(bpm, 2),
        "beat_count": len(beats_s),
        "beats_s": beats_s,
        "onsets_s": onsets_s,
        "sample_rate": int(sr),
        "elapsed_s": elapsed_s,
    }


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        eprint("Usage: beat_detect.py <audio_file> [output_json_path]")
        return 2

    audio_path = argv[1]
    output_path = argv[2] if len(argv) >= 3 else None

    if not os.path.isfile(audio_path):
        eprint(f"error: file not found: {audio_path}")
        return 1

    try:
        result = detect(audio_path)
    except Exception as exc:
        eprint(f"error: beat detection failed for {audio_path}: {exc}")
        return 1

    text = json.dumps(result, ensure_ascii=False, indent=2)

    if output_path:
        try:
            out_dir = os.path.dirname(os.path.abspath(output_path))
            os.makedirs(out_dir, exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
        except Exception as exc:
            eprint(f"error: failed to write output: {exc}")
            return 1
        eprint(
            f"bpm={result['bpm']} beats={result['beat_count']} "
            f"duration={result['duration_s']}s elapsed={result['elapsed_s']}s -> {output_path}"
        )
    else:
        print(text)

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
