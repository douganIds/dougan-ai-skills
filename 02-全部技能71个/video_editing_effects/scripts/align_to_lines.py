#!/usr/bin/env python3
r"""WhisperX 词级对轴 JSON → text_fx.py 的 lines.json（卡拉OK带真实逐词时间）。

用法：
  align_to_lines.py 对轴结果.json lines.json [--style karaoke]

输入：whisperx_align.py 输出的 JSON（segments[].words[] 含 word/start/end）。
输出：[{"t0","t1","text","style","words":[...]}]，text_fx.py 的 karaoke
样式会按 words 的真实时长生成逐词 \k 高亮，不再逐字均分。
无 words 的段落退化为整句行（text_fx 逐字均分），并在 stderr 提示。
"""
import json
import sys


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    style = "karaoke"
    if "--style" in sys.argv:
        style = sys.argv[sys.argv.index("--style") + 1]
    if len(args) < 2:
        print(__doc__)
        return 2
    data = json.load(open(args[0], encoding="utf-8"))
    lines = []
    for seg in data.get("segments", []):
        words = [w for w in seg.get("words", []) if "start" in w and "end" in w]
        text = "".join(w["word"] for w in words) if words else seg.get("text", "").strip()
        if not text:
            continue
        t0 = words[0]["start"] if words else seg["start"]
        t1 = words[-1]["end"] if words else seg["end"]
        line = {"t0": round(t0, 3), "t1": round(t1, 3), "text": text, "style": style}
        if words:
            line["words"] = [{"word": w["word"], "start": round(w["start"], 3),
                              "end": round(w["end"], 3)} for w in words]
        else:
            print("提示：段 %.2fs 无词级时间，退化为整句行" % t0, file=sys.stderr)
        lines.append(line)
    json.dump(lines, open(args[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote %s (%d lines)" % (args[1], len(lines)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
