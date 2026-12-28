#!/usr/bin/env python3
"""开头特效库每日组合生成：每天新增10-19个不重复（豆干AI 2026-12-27定）。
签名=分类+基础效果+风格变体，与库已有行+批内去重。只更文本不渲染。
用法: generate_openings.py --count 15 [--dry-run] [--date YYYY-MM-DD]
"""
import argparse, datetime, hashlib, pathlib, random, re, sys

LIB = pathlib.Path(__file__).resolve().parent.parent / "references" / "开头特效库.md"
SOURCES = ["remotion-templates", "motion-craft", "RenderComp"]
BASES = [
    ("卡片类", "旋转卡环", "多卡围环转动聚焦主卡", "多工具并列"),
    ("卡片类", "扇形展开", "卡片从轴点扇开主卡抬起", "功能展示"),
    ("卡片类", "翻卡揭晓", "单卡翻面揭晓答案", "价格钩子"),
    ("卡片类", "卡堆滑动", "顶卡滑走下卡升起", "逐个选优"),
    ("卡片类", "便当格揭示", "大格先出小格跟随", "功能总览"),
    ("卡片类", "炸开成格", "堆叠炸开排成网格", "素材集合"),
    ("标题类", "电影标题入场", "标题弹簧入场下划线生长", "质感开场"),
    ("标题类", "标题合拢", "左右标题中间合拢定格", "钩子句"),
    ("标题类", "逐词弹跳标题", "逐词弹性落下", "活泼钩子"),
    ("标题类", "章节标题卡", "编号加延伸线", "教程分段"),
    ("倒计时类", "圆环倒计时", "3-2-1圆环倒数", "挑战揭晓"),
    ("粒子类", "粒子迸发", "中心粒子爆炸散开", "惊喜揭晓"),
    ("转场类", "圆形擦除", "圆扩散吞没画面", "场景切换"),
    ("转场类", "墨迹扩散", "墨晕漫开转场", "国风片"),
    ("转场类", "翻页转场", "整页翻过换场景", "故事片"),
    ("转场类", "像素溶解", "像素块溶解重组", "科技感"),
    ("镜头类", "静图缓推", "封面图缓推缓移", "封面动效"),
    ("镜头类", "视差横移", "多层景深横移", "场景介绍"),
    ("镜头类", "冲击震屏", "落点震动衰减", "金字砸屏"),
    ("数据类", "柱状图生长", "柱子错峰长高", "数据对比"),
    ("列表类", "清单滑入", "条目错峰滑入", "功能清单"),
    ("图片类", "图片横滑聚焦", "横滑中心放大", "作品集"),
    ("品牌类", "笔刷揭示", "笔刷扫过带出标志", "品牌片头"),
    ("社交类", "聊天气泡弹出", "气泡逐条弹出", "对话钩子"),
    ("社交类", "眨眼揭示", "眼睛睁开露场景", "悬念开场"),
    ("结尾类", "收藏结尾卡", "要点总览加收藏引导", "片尾"),
]
STYLES = ["霓虹描边", "金色质感", "国风宣纸", "科技蓝光", "奶油暖色", "黑金高级", "粉彩少女", "复古90年代", "极简白底", "深空星尘", "翡翠绿意", "橙红爆款"]

def existing(text):
    sigs, maxn = set(), 0
    for line in text.splitlines():
        m = re.match(r"(\d+)\.\s*\[([^\]]+)\]\[([^\]]+)\]\s*([^｜]+)｜", line)
        if m:
            maxn = max(maxn, int(m.group(1)))
            sigs.add(m.group(4).strip())
    return sigs, maxn

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=15)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    if not 10 <= a.count <= 19:
        print("count必须10-19（十几个就行）", file=sys.stderr); return 2
    text = LIB.read_text(encoding="utf-8")
    sigs, maxn = existing(text)
    combos = [(c, s, b, e, u) for (c, b, e, u) in BASES for s in SOURCES]
    # 风格变体进名称，保证组合空间足够且签名可去重
    pool = []
    for c, src, b, e, u in combos:
        for st in STYLES:
            name = f"{b}·{st}版"
            if name not in sigs:
                pool.append((c, src, name, e, u, st))
    seed = int(hashlib.sha256(a.date.encode()).hexdigest()[:8], 16)
    random.Random(seed).shuffle(pool)
    # 分类轮换：尽量每类都有
    picked, seen_cat = [], {}
    for item in pool:
        if len(picked) >= a.count: break
        if seen_cat.get(item[0], 0) >= 3: continue
        if item[2] in [x[2] for x in picked]: continue
        picked.append(item); seen_cat[item[0]] = seen_cat.get(item[0], 0) + 1
    for item in pool:
        if len(picked) >= a.count: break
        if item not in picked: picked.append(item)
    lines = []
    for i, (c, src, name, e, u, st) in enumerate(picked, 1):
        lines.append(f"{maxn+i}. [{c}][{src}] {name}｜{e}，{st}配色｜{u}｜渲染约20-35秒")
    print(f"新增{len(lines)}个（{a.date}，去重后），总{maxn+len(lines)}个")
    print("\n".join(lines))
    if not a.dry_run:
        LIB.write_text(text.rstrip() + f"\n\n## 自动组合入库 {a.date}（新增{len(lines)}个，去重）\n" + "\n".join(lines) + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
