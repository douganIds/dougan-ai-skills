#!/usr/bin/env python3
"""WhisperX 词级字幕对轴脚本 (CPU 版).

用法:
    whisperx_align.py <音频文件> [输出JSON路径] [--model tiny|base] [--language zh]

流程:
    whisperx.load_model(model, device="cpu", compute_type="int8") 转写
    -> whisperx.load_align_model(language_code=...) 加载对齐模型
    -> whisperx.align(...) 得到词级时间戳

输出 JSON:
    {"file": ..., "language": ..., "duration_s": ...,
     "segments": [{"start": .., "end": .., "text": ..,
                   "words": [{"word": .., "start": .., "end": .., "score": ..}]}]}

运行环境:
    ~/workspace/.whisperx-venv/bin/python
    例: ~/workspace/.whisperx-venv/bin/python ~/workspace/tools/whisperx_align/whisperx_align.py in.wav out.json --model tiny --language zh

注意:
    - 中文对齐模型 (wav2vec2) 首次运行会从 HuggingFace 自动下载到本地缓存
      (~/.cache/huggingface), 约数百 MB, 之后离线复用。
    - CPU + int8 推理, 内存偏紧的机器优先 --model tiny。
    - 若某词对齐失败 (无 start/end), 该词仍保留在 words 中但时间戳为 null,
      调用方应自行处理。
"""

import argparse
import json
import os
import sys
import time

# 本机网络下 HF 的 xet 传输曾出现 "error decoding response body" 中断大模型下载;
# 默认关闭 xet, 走可断点续传的经典 HTTP 下载 (可用环境变量 HF_HUB_DISABLE_XET=0 覆盖)。
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="WhisperX CPU 词级对齐: 音频 -> 词级时间戳 JSON"
    )
    p.add_argument("audio", help="音频文件路径 (wav/mp3/m4a 等)")
    p.add_argument(
        "output",
        nargs="?",
        default=None,
        help="输出 JSON 路径 (省略则默认与音频同目录、同名 .align.json)",
    )
    p.add_argument(
        "--model",
        default="tiny",
        choices=["tiny", "base", "small", "medium", "large-v2", "large-v3"],
        help="Whisper 模型大小 (默认 tiny; 内存紧优先 tiny)",
    )
    p.add_argument(
        "--language",
        default="zh",
        help="语言代码 (默认 zh; 传 auto 则由模型自动检测)",
    )
    p.add_argument(
        "--batch-size",
        type=int,
        default=4,
        help="转写 batch size (默认 4; 内存紧可调小)",
    )
    p.add_argument(
        "--compute-type",
        default="int8",
        help="计算类型 (默认 int8, CPU 推荐)",
    )
    p.add_argument(
        "--align-model",
        default=None,
        help="对齐模型名 (省略则用 WhisperX 按语言的默认模型; zh 默认 jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn)",
    )
    return p.parse_args(argv)


def ensure_punkt_tab():
    """WhisperX 对齐时需要 NLTK 的 punkt_tab 分句模型。

    本机环境下 nltk.download 会被其 SSRF 安全检查拦截 (代理 IP 落在受限段),
    且 group-writable 的数据目录会被 NLTK 拒绝读取, 故手动下载 zip 并收紧权限。
    """
    import nltk

    try:
        nltk.data.find("tokenizers/punkt_tab/english/")
        return
    except LookupError:
        pass

    print("      未找到 NLTK punkt_tab, 尝试下载...", file=sys.stderr)
    data_dir = os.path.expanduser("~/nltk_data")
    tok_dir = os.path.join(data_dir, "tokenizers")
    os.makedirs(tok_dir, exist_ok=True)
    url = "https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/tokenizers/punkt_tab.zip"
    try:
        import io
        import urllib.request
        import zipfile

        with urllib.request.urlopen(url, timeout=120) as r:
            blob = r.read()
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            z.extractall(tok_dir)
    except Exception as e:
        print(f"      punkt_tab 直接下载失败 ({e}), 回退 nltk.download", file=sys.stderr)
        nltk.download("punkt_tab", download_dir=data_dir, quiet=True)
    # NLTK 拒绝读取 group/other 可写的数据目录
    for root, dirs, files in os.walk(data_dir):
        os.chmod(root, 0o755)
        for fn in files:
            os.chmod(os.path.join(root, fn), 0o644)
    nltk.data.find("tokenizers/punkt_tab/english/")  # 仍失败则抛错, 由调用方报告
    print("      punkt_tab 就绪", file=sys.stderr)


def audio_duration_s(path):
    """用 wave/ffprobe 尽量拿到时长; 拿不到返回 None (由 whisperx 音频数组推算)。"""
    try:
        import wave

        with wave.open(path, "rb") as w:
            return w.getnframes() / float(w.getframerate())
    except Exception:
        return None


def main(argv=None):
    args = parse_args(argv)

    audio_path = os.path.abspath(args.audio)
    if not os.path.isfile(audio_path):
        print(f"错误: 音频文件不存在: {audio_path}", file=sys.stderr)
        return 1

    if args.output:
        out_path = os.path.abspath(args.output)
    else:
        base, _ = os.path.splitext(audio_path)
        out_path = base + ".align.json"

    t0 = time.time()

    import whisperx  # 延迟导入, --help 时不加载重依赖

    device = "cpu"

    # 1) 加载转写模型 (首次运行自动下载权重)
    t = time.time()
    print(f"[1/4] 加载 Whisper 模型: {args.model} (device={device}, compute_type={args.compute_type})", file=sys.stderr)
    model = whisperx.load_model(
        args.model, device, compute_type=args.compute_type,
        language=None if args.language == "auto" else args.language,
    )
    print(f"      模型就绪, 耗时 {time.time() - t:.1f}s", file=sys.stderr)

    # 2) 加载音频并转写
    t = time.time()
    print(f"[2/4] 转写: {audio_path}", file=sys.stderr)
    audio = whisperx.load_audio(audio_path)
    duration_s = len(audio) / 16000.0  # whisperx 内部统一 16kHz
    result = model.transcribe(audio, batch_size=args.batch_size)
    language = result.get("language") or (None if args.language == "auto" else args.language)
    print(f"      转写完成: language={language}, segments={len(result.get('segments', []))}, 耗时 {time.time() - t:.1f}s", file=sys.stderr)

    # 释放转写模型内存, 给对齐模型腾空间 (小内存机器重要)
    del model
    try:
        import gc

        gc.collect()
    except Exception:
        pass

    # 3) 加载对齐模型 (中文为 wav2vec2 中文模型, 首次自动下载)
    t = time.time()
    print(f"[3/4] 加载对齐模型: language={language}", file=sys.stderr)
    model_a, metadata = whisperx.load_align_model(
        language_code=language, device=device, model_name=args.align_model
    )
    print(f"      对齐模型就绪, 耗时 {time.time() - t:.1f}s", file=sys.stderr)

    # 4) 词级对齐
    t = time.time()
    print("[4/4] 词级对齐中...", file=sys.stderr)
    ensure_punkt_tab()
    aligned = whisperx.align(
        result["segments"], model_a, metadata, audio, device,
        return_char_alignments=False,
    )
    print(f"      对齐完成, 耗时 {time.time() - t:.1f}s", file=sys.stderr)

    # 组装输出
    segments_out = []
    word_count = 0
    for seg in aligned.get("segments", []):
        words_out = []
        for w in seg.get("words", []):
            words_out.append(
                {
                    "word": w.get("word"),
                    "start": w.get("start"),
                    "end": w.get("end"),
                    "score": w.get("score"),
                }
            )
            word_count += 1
        segments_out.append(
            {
                "start": seg.get("start"),
                "end": seg.get("end"),
                "text": (seg.get("text") or "").strip(),
                "words": words_out,
            }
        )

    if duration_s is None:
        duration_s = audio_duration_s(audio_path)

    payload = {
        "file": audio_path,
        "language": language,
        "duration_s": round(duration_s, 3) if duration_s is not None else None,
        "model": args.model,
        "segments": segments_out,
    }

    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    total = time.time() - t0
    print(f"完成: {out_path} (segments={len(segments_out)}, words={word_count}, 总耗时 {total:.1f}s)", file=sys.stderr)
    # stdout 打印输出路径, 便于工作流脚本捕获
    print(out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
