---
id: xhs-daily-manju
title: 小红书双号每日漫剧选题
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 10:21:43
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:timing-window-start:10:05:00, cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"ef8acdcb-6baf-4641-9afb-90871c742be5"}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」执行（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与「已选剧情台账」）：

1. 先查当下最流行的小说榜单（番茄女频阅读榜/新书榜等，用 browser.search 查最新榜单与在读数据），从热门赛道简单改编出 3 个**新的** AI 漫剧候选：借题材与钩子结构，人物姓名/设定/剧情全部原创改写，不照搬原著；与台账已选剧情不重复，每次不同。按二号数据加权甜妹/古装/国风。
2. 每个候选写清：改编来源赛道（榜单依据）、剧名+剧情一句话（钩子+反转）、主角角色卡设定（人设、视觉锚点词组、服装）、二号（豆干说ai）文案方向（标题草案≤20字+互动问题）、一号（豆干AI工坊）联动视频角度。给一个推荐和理由。
3. 用 muse.create_options 给出点选按钮（选A/选B/选C/换一批），在主聊天交付。**豆干AI 点选之前不生成任何图片、不花额度。**
4. 红线：标题文案不写价格/免费无限/引流词；二号发角色卡图鉴、一号发制作过程，不双发同内容。
5. 候选与点选结果记入技能台账（点选后由主聊天生成环节追加）。
