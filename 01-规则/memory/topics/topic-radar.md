# Topic radar （选题雷达）

Built 2026-12-20 at 豆干AI's request: monitor competitor （友商） posting dynamics, surface recently viral copy/topics, auto-analyze what edit he should make today. It had a private Space 「选题雷达」 (slug xuan-ti-lei-da, unshared) — gone as of the Dec 22 check (see "Stopped" below); the former 「选题雷达共享数据」 static page's content was merged into it on Dec 20 and deleting the old page awaits his confirmation. 豆干AI authorized sharing his real-time radar data with other Muses on Dec 20 ("实时雷达数据 可以共用").

## System

- Script `~/workspace/tools/topic_radar/topic_radar.py` (watchlist/snapshot/diff/score/report; Douyin share-page stats + XHS metadata; tested Dec 20: five-dancer 16 likes/2 comments, Claude ep5 539/78/53/93) + skill `topic_radar` + three daily crons (~09:24 full, ~14:20/~19:40 incremental; set 3×/day Dec 20, gone by Dec 22 — see "Stopped"). Scoring: heat 40 + asset fit 30 + hook 20 − cost.
- Watchlist: 奇点AI and 乐总Ai源头 (Douyin AI-aggregator sellers), 麻哥生活在马来西亚 (AI creator, 穿越人生 series), 辰远玖零AIGC (Xiaohongshu 号 49321402975; page shows 1万+ followers, not the 5.5万 in share copy; recent notes only 3–50 likes — verified Dec 20), Claude-ep5 author as benchmark.
- `hotlist_fetcher.py`: Weibo/Douyin/Bilibili public hot lists, zero credentials (tested Dec 20: 51/50/30 items). TrendRadar evaluated as the open-source reference; MediaCrawler discontinued; Douyin_TikTok_Download_API shelved for cookie needs.

## Rules from 豆干AI (Dec 20)

- His main line: promoting his own website's AI video generation at 骨折价 (SD 2.5 / MU 2.0). Competitor-referenced price/tool-recommendation topics are the main candidates (≥3 per run); other viral AI videos are only 素材 inside price promos. Every run includes ≥1 price-lane topic; differentiation = finished-product evidence + character IP, not pure 无会员引流.
- Competitor topics with modest heat are fine to reference — replicability with his assets outranks raw heat.
- Edit recommendations must give the concrete cut (materials, structure, hook, length, cost), not just a topic name.
- The core input is the copy INSIDE competitors' videos (narration selling points, on-screen text, structure, price numbers); each run's recommendations cite which competitor video copy they reference. The profile/title/cover copy library at `~/workspace/tools/topic_radar/competitor_copy.md` is secondary and appends new competitor copy with source/date.

## In-video copy pipeline

- `video_copy_analyzer.py`: download → faster-whisper transcript → frame every 3s → copy pack (self-tested on the SD film, 6 segments correct; optional `--words` WhisperX mode exists but daily runs stay segment-level for speed). Benchmark test on Claude ep5 (7719963412209487114): 1 transcript segment, 6 frames, pure visual storytelling (conflict opening → mediator → cute ending).
- XHS direct route verified Dec 20: 豆干AI-sent xhslink → discovery-page masterUrl parse → download + 12-segment transcript of 辰远玖零's 长视频 video (26.4s). Her structure: 免费长视频钩子 → 「每天认识一个神奇网站」→ SD2.5接入 → 模板一键复刻 → 零门槛； her site lists Seedance 2.5 98% / MU Video 95% (same aggregator ecosystem 豆干AI promotes); no price numbers, no finished-product footage.
- `competitor_discovery.py` (tested Dec 20): search-engine routes unreliable (DDG 202 challenge, Bing locale, Baidu captcha); author verification via share page and XHS title-watch diffing work (title-watch caught 8 new 辰远玖零 titles, 「好用极了」formula); a sec_uid extraction tool archives a competitor's homepage from one video link. All account-listing open-source tools need a login cookie. Logged-out browser reads confirmed blocked for note IDs/Douyin works/search. Active route: 豆干AI sends links → immediate copy analysis, plus title-watch alerts; one QR login per platform or a self-hosted API (adapter stub ready) remain unchosen fallbacks.

## Dec 20 rounds and mainline output

- Day-1 ranking evolved: 《穿越豆姐的人生》 82 → price-lane 同题PK added at 74 → 12:27/12:30 rounds put 《五人战队变身》 #1 (84→83), 价格PK #3 at 80 (hook updated to 「即梦30秒8块4，我这条不到3块？现场PK」; 即梦 Seedance 2.5 official first-month 0.28元/秒 ≈ 8.4元/30s per aisurf's Dec 15 official-site check; a single-source "Sora 2 shut down" claim is unverified and must not be stated as settled) → after 豆干AI restated his main-line strategy the board reordered to 官方价PK 79, 一键复刻爆款 74, 漫剧一键生成 73, 按秒计价图鉴 72, with 战队变身 demoted to the 素材 layer. Afternoon round (14:20–14:32): no material change; Claude ep5 555/80/57/94, five-dancer flat 16/2/1/1, no new competitor posts retrieved; 一键复刻爆款 74→75.
- Mainline scripts delivered Dec 20 13:00 at `~/workspace/proactivity/2026-12-20-mainline-scripts/主线两条剧本-官方价PK与长视频直出.md`: A 《官方价PK》 (~32s, full narration table), B 《长视频直出》 (~30s, rebuilt from 辰远玖零's measured structure with price proof + finished footage), C 《一键复刻爆款》 outline. All zero-quota local edits. Still needed from 豆干AI: his site's per-model real prices (recording shows 预计⚡3.77, unit unclear; until confirmed only SD不到6块/MU不到3块 are used) long-video durations up to 10m were later evidenced on screen (Dec 21 v7). The site model list is visible at 6s in the MU recording (MU 2.0, SD2.5特价按次/按秒/官方直连， Happy Wan, 可灵4.5). 豆干AI had not picked A/B/both/revisions as of Dec 20 17:59.
- The radar facts above come from Muse's Dec 20 radar deliveries and cron reports, recorded 2026-12-20.

## Stopped — found Dec 22 morning

- Muse's Dec 22 07:44 check found the radar Space and all three daily crons (09:24/14:20/19:40) gone; data stops at Dec 20 evening and Dec 21 ran no rounds. No record was found of 豆干AI asking to stop it. The skill, scripts and competitor-copy library remain local, so recovery is rebuild-the-Space + restore crons + one full catch-up run; the recovery sheet is at `~/workspace/proactivity/2026-12-22-morning/选题雷达恢复单.md`. Options put to him Dec 22: restore as before / drop it and correct memory / one catch-up run only, no schedule. Unanswered as of Dec 22 09:43. Until he chooses, do not claim the radar is running. From Muse's Dec 22 morning report, recorded 2026-12-22.
