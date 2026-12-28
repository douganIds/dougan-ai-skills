#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sfx_search.py - 免费音效搜索（Openverse API）

Openverse（WordPress/openverse）是 CC 授权聚合搜索：它聚合 Freesound、
Wikimedia Commons、Jamendo 等来源的开放授权音频，本身不保证每条结果的
授权准确无误。商用前务必看每条结果的 license 字段，并到
foreign_landing_url 原站复核授权：
  - 优先 cc0 / pdm（公共领域，无需署名）和 by（署名即可商用）；
  - by-sa 需相同方式共享，by-nd 禁止改编；
  - 含 nc（非商业）的授权不要用于带货/推广等商业视频。
本脚本默认 license_type=all（返回全部授权类型），商用流程建议加
--license-type commercial 或在结果里按 license 过滤。

用法：
  python3 sfx_search.py "whoosh" [--type audio] [--limit 10]
                         [--license-type all] [--out 结果.json]
                         [--download 目录] [--download-limit 1]

输出：JSON 列表（stdout；给了 --out 时同时写文件），每条含
  title / url（直链）/ foreign_landing_url / license / license_url /
  duration（秒，由毫秒换算）/ filetype / creator，外加 id、duration_ms、
  license_version、provider、source 等辅助字段。
--download 时把前 --download-limit 条（默认全部返回条数）下载到指定目录，
成功条目带 local_path，失败条目带 error 并跳过，不中断整批。

网络失败/限流（HTTP 429 等）：stderr 报错、退出码非零，不假装成功。
匿名访问有速率限制（实测 2026-12-20：anon_search 10 次/天、共享网络
1 次/分钟，共享出口下极易 429）。可选：注册 Openverse API 后把
access token 放进环境变量 OPENVERSE_ACCESS_TOKEN，脚本会自动带
Authorization: Bearer 头，限额显著更高；不设则匿名访问。
纯标准库实现（urllib），python3 直接可跑。
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API_BASE = os.environ.get("OPENVERSE_API_BASE", "https://api.openverse.org/v1")
USER_AGENT = "sfx_search.py/1.0 (video_editing_effects skill; Openverse client)"
DEFAULT_TIMEOUT = 30


def eprint(*args):
    print(*args, file=sys.stderr)


def build_search_url(query, limit, license_type="all", media_type="audio"):
    params = {
        "q": query,
        "page_size": max(1, min(int(limit), 500)),
        "license_type": license_type,
    }
    return f"{API_BASE}/{media_type}/?" + urllib.parse.urlencode(params)


def fetch_json(url, timeout=DEFAULT_TIMEOUT):
    """GET JSON；失败抛 RuntimeError（含 HTTP 状态/限流信息），由调用方转退出码。"""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    token = os.environ.get("OPENVERSE_ACCESS_TOKEN", "").strip()
    if not token:
        # 豆干AI 已注册应用「豆干AI 素材」：优先用连接器助手自动换取的 token 缓存
        cache = os.path.expanduser("~/.config/muse-credentials/openverse-token.json")
        try:
            import time as _time
            c = json.load(open(cache))
            if c.get("expires_at", 0) > _time.time() + 60:
                token = c["access_token"]
        except Exception:
            token = ""
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read()
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:500]
        except Exception:
            pass
        retry_after = exc.headers.get("Retry-After") if exc.headers else None
        msg = f"HTTP {exc.code} {exc.reason}"
        if retry_after:
            msg += f"; Retry-After: {retry_after}s"
        if detail:
            msg += f"; body: {detail}"
        raise RuntimeError(f"Openverse API 请求失败: {msg} (url={url})") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Openverse API 网络失败: {exc.reason} (url={url})") from exc
    except TimeoutError as exc:
        raise RuntimeError(f"Openverse API 请求超时 (url={url})") from exc
    try:
        return json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"Openverse API 返回非 JSON 内容 (url={url})") from exc


def normalize(item):
    """把 Openverse 原始条目映射为本脚本输出字段。duration: 毫秒 -> 秒。"""
    duration_ms = item.get("duration")
    if isinstance(duration_ms, (int, float)):
        duration_s = round(duration_ms / 1000.0, 3)
    else:
        duration_ms = None
        duration_s = None
    return {
        "id": item.get("id"),
        "title": item.get("title"),
        "url": item.get("url"),
        "foreign_landing_url": item.get("foreign_landing_url"),
        "license": item.get("license"),
        "license_version": item.get("license_version"),
        "license_url": item.get("license_url"),
        "duration": duration_s,
        "duration_ms": duration_ms,
        "filetype": item.get("filetype"),
        "creator": item.get("creator"),
        "creator_url": item.get("creator_url"),
        "provider": item.get("provider"),
        "source": item.get("source"),
        "filesize": item.get("filesize"),
        "category": item.get("category"),
        "attribution": item.get("attribution"),
    }


def search(query, limit, license_type="all", media_type="audio", timeout=DEFAULT_TIMEOUT):
    if media_type != "audio":
        raise RuntimeError(f"暂只支持 --type audio，收到: {media_type}")
    url = build_search_url(query, limit, license_type, media_type)
    payload = fetch_json(url, timeout=timeout)
    results = payload.get("results")
    if not isinstance(results, list):
        raise RuntimeError(f"Openverse API 返回结构异常：缺少 results 列表 (url={url})")
    return [normalize(r) for r in results], payload.get("result_count")


def safe_filename(item, index):
    title = (item.get("title") or "untitled").strip()
    base = re.sub(r"[^\w\-]+", "_", title, flags=re.UNICODE).strip("_")[:60] or "untitled"
    ext = (item.get("filetype") or "").strip().lstrip(".").lower()
    if not ext:
        path = urllib.parse.urlparse(item.get("url") or "").path
        ext = path.rsplit(".", 1)[-1].lower() if "." in path else "bin"
    ext = re.sub(r"[^a-z0-9]", "", ext)[:8] or "bin"
    suffix = (item.get("id") or str(index))[:8]
    return f"{index:02d}_{base}_{suffix}.{ext}"


def download_item(item, out_dir, index, timeout=DEFAULT_TIMEOUT):
    """下载单条；成功返回 local_path，失败抛异常由调用方记录 error。"""
    url = item.get("url")
    if not url:
        raise RuntimeError("缺少直链 url")
    filename = safe_filename(item, index)
    local_path = os.path.join(out_dir, filename)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    if not data:
        raise RuntimeError("下载内容为空")
    with open(local_path, "wb") as fh:
        fh.write(data)
    return local_path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="用 Openverse API 搜索免费（CC 授权）音效，输出 JSON 列表。"
    )
    parser.add_argument("query", help="搜索关键词（英文效果最好，如 whoosh / pop / click）")
    parser.add_argument("--type", dest="media_type", default="audio",
                        help="媒体类型，目前只支持 audio（默认 audio）")
    parser.add_argument("--limit", type=int, default=10,
                        help="返回条数上限 page_size（默认 10）")
    parser.add_argument("--license-type", default="all",
                        help="Openverse license_type：all / commercial / modification（默认 all）")
    parser.add_argument("--out", default=None, help="把 JSON 结果同时写入此文件")
    parser.add_argument("--download", default=None, metavar="DIR",
                        help="把结果下载到此目录，JSON 里标 local_path / error")
    parser.add_argument("--download-limit", type=int, default=None,
                        help="最多下载前 N 条（默认下载全部返回条数）")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                        help=f"单次请求超时秒数（默认 {DEFAULT_TIMEOUT}）")
    args = parser.parse_args(argv)

    if args.limit < 1:
        eprint("错误: --limit 必须 >= 1")
        return 2

    try:
        items, result_count = search(
            args.query, args.limit, args.license_type, args.media_type, args.timeout
        )
    except RuntimeError as exc:
        eprint(f"错误: {exc}")
        return 1

    eprint(f"Openverse 搜索 {args.query!r}: result_count={result_count}, "
           f"本次返回 {len(items)} 条")

    if args.download:
        try:
            os.makedirs(args.download, exist_ok=True)
        except OSError as exc:
            eprint(f"错误: 无法创建下载目录 {args.download}: {exc}")
            return 1
        n = args.download_limit if args.download_limit is not None else len(items)
        for i, item in enumerate(items[:max(0, n)], start=1):
            try:
                item["local_path"] = download_item(item, args.download, i, args.timeout)
                eprint(f"已下载 [{i}] {item.get('title')!r} -> {item['local_path']}")
            except Exception as exc:  # 单条失败跳过并记录，不中断整批
                item["error"] = str(exc)
                eprint(f"下载失败 [{i}] {item.get('title')!r}: {exc}")

    text = json.dumps(items, ensure_ascii=False, indent=2)
    if args.out:
        try:
            out_dir = os.path.dirname(os.path.abspath(args.out))
            os.makedirs(out_dir, exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
        except OSError as exc:
            eprint(f"错误: 无法写入 --out 文件 {args.out}: {exc}")
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
