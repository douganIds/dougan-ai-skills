---
id: xhs-daily-manju
title: 小红书双号每日漫剧选题
enabled: true
owner: goal:goal-6
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 07:21:00
delivery:
  - chat_id: 41602a5d-e804-41cb-854e-243c4841991c
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"41602a5d-e804-41cb-854e-243c4841991c","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: zh-CN
---
按 xiaohongshu_ops 技能「每日漫剧选题流程」执行（先读 ~/workspace/custom-skills/xiaohongshu_ops/SKILL.md 该节与「已选剧情台账」）：

1. 先自动扫榜（调用 web-novel-writing 扫榜模式查番茄女频当周热门题材/标签，用 browser.search 查最新榜单与在读数据，汇报带扫榜依据），从热门赛道简单改编出 3 个**新的** AI 漫剧候选：借题材与钩子结构，人物姓名/设定/剧情全部原创改写，不照搬原著；与台账已选剧情不重复。**话题每次自动轮换、不重复上一条用过的；结婚相关（退婚/替嫁/闪婚/先婚后爱）近期避开，优先好闺蜜/真假千金/掉马甲/听心声/重生复仇/团宠/穿书女配/救人报恩/种田美食/非遗手艺等非婚恋钩子（豆干AI 2026-12-24 定）。**按二号数据加权甜妹/古装/国风。**非连载：每个候选是独立单篇故事，一篇讲完（冲突→反转→收尾），不做连载追更、不留「下集待续」；角色可复用成固定IP出新单篇，但剧情不串联。**
2. 双号漫剧空间 er-hao-xiao-hong-shu-man-ju-sheng-cheng-tai 已不存在，不要调用其 action、不要声称候选已写入空间；候选直接在主聊天交付，收藏/点选状态记入台账文件。工作台状态更新（slug `dou-gan-ai-gong-zuo-tai`）先用 list_actions 确认 action 存在再调用，不存在就跳过并在简报里说明。
3. 在主聊天交付简报：3 个候选各一行（剧名+一句话+推荐标记+扫榜依据），用 muse.create_options 给点选按钮（选A/选B/选C/换一批）。**豆干AI 点选之前不生成任何图片、不花额度。**
4. 红线：标题文案不写价格/免费无限/引流词；二号发帖包不要「互动：」行、不要结尾互动提问，正文到剧情结束直接接标签；二号发角色卡图鉴、一号发制作过程，不双发同内容。
5. 候选与点选结果记入技能台账（点选后由主聊天生成环节追加）。
