#!/usr/bin/env python3
"""拟人浏览节奏助手：给采集/访问脚本提供真人化的等待、滑动与停留节奏。

原则（参考 ghost-cursor / humanpace 的拟人化思路，自有实现）：
- 等待时间用对数正态分布采样，不用固定间隔
- 滑动分多段小步 + 停顿，速度先快后慢（模拟手指惯性）
- 点开内容后先停留阅读（按内容长度估算），偶尔回滑
- 连续访问之间插入随机冷却；单次会话设上限
"""
import math, random, time

def human_wait(base=1.2, spread=0.7, cap=8.0):
    """真人化等待：对数正态采样，单位秒。"""
    t = random.lognormvariate(math.log(base), spread)
    t = min(max(t, 0.3), cap)
    time.sleep(t)
    return t

def scroll_steps(total_px=2400):
    """把一次大滑动拆成多段小步，返回每段像素列表（先快后慢+抖动）。"""
    steps, remain, v = [], total_px, random.uniform(500, 800)
    while remain > 0:
        step = min(remain, max(80, int(v * random.uniform(0.7, 1.15))))
        steps.append(step); remain -= step; v *= random.uniform(0.72, 0.9)
    return steps

def dwell_seconds(kind="note", chars=300):
    """内容停留时长估算：笔记按字数读速，视频按时长比例看一段。"""
    if kind == "video":
        return random.uniform(4, 12)
    read = chars / random.uniform(6, 10)  # 每秒6-10字
    return min(max(read * random.uniform(0.6, 1.3), 2.5), 45)

def session_cooldown(n_done):
    """连续访问冷却：第 n 个目标后等待秒数（越往后越久，偶尔长歇）。"""
    base = random.uniform(6, 15) * (1 + n_done * 0.15)
    if random.random() < 0.15:
        base += random.uniform(30, 90)
    return base

if __name__ == "__main__":
    print("wait sample:", round(human_wait(0.01), 2))
    print("scroll steps:", scroll_steps(2400))
    print("dwell note:", round(dwell_seconds("note", 500), 1))
    print("dwell video:", round(dwell_seconds("video"), 1))
    print("cooldowns:", [round(session_cooldown(i), 1) for i in range(5)])
