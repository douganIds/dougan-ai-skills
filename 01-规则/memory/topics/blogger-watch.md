# 博主观察中心 (blogger_watch)

- Built 2026-12-22 at 豆干AI's ask: collect other creators' 创意广告/AI剪辑/变装 work (recently hot is enough, need not be mega-viral), analyze style/hook/effects, and 二创 into his own creative ads / AI edits promoting his site. He will keep sending creator links; first was 番茄沙司Tomato《我把变装教程做成了抽卡机》 (164.8s, essentially a 豆包 workbench promo; teardown done; 二创 candidates: 提示词抽卡机 recommended / 五人角色抽卡 / 工具抽卡机 — unpicked).
- Collection: his own Douyin account 豆干ai scanned in (login state saved Dec 22, verified), human-like read-only browsing only — no like/follow/comment/DM, slow pace (each video watched most of the way, rests between searches, 45–75 min low-density rounds; collect less rather than speed up). Originally 3 rounds/day at randomized times, 30–50 candidates/round; after repeated Douyin puzzle captchas on Dec 22 evening he cut it to once a day (morning round only; afternoon/evening stopped). Manual extra collection Dec 22 21:34 hit captcha again, +0.
- Trial round: 8 candidates; big round Dec 22 14:18–14:50: 35 new, pool 43, creator list 40+. Highlights flagged: 介休优加蛋糕店复古电视购物风 (15.0万赞）, lawapa光线旅程汽车片 (23.9万）, 孙建国Pro「让ChatGPT给自己拍了一条广告」, 尤野抹窗雾一镜跨年变装 — he has not picked which to tear down.
- Display: 豆干AI工作台 (dou-gan-ai-gong-zuo-tai) is the sole entry/data center (his Dec 22 order: 全部整合、只留工作台、数据统一） — blogger section with candidate pool/创意库/博主名单， covers (original video covers/screenshots, never frame-grabs passed off as covers), search/filter/sort by publish time or likes, 「去拆解」action that runs teardown tools and backfills hook/structure/effects/二创方案. Independent blogger Space kept only as transition until he accepts the workbench. Retention: teardown/distill reports text only, 创意 kept 2 months, videos downloaded only when he picks one to tear down.
- blogger-distiller (open source) installed at his confirm and combined: fed by his scanned-account human collection, NOT its paid TikHub API; statistics + three-layer distill (cognition/strategy/content) + cover analysis backfilled to workbench; auto creator-level distill at 3 works per creator. Tested on the 8 trial candidates (total 62,298 likes).
- Workbench loading optimized Dec 22 after he reported blank/slow skill section (skeleton screen, per-section loading, 12 cards first); he had not re-accepted it as fixed. Later Dec 22 he ordered all 80 skills into the workbench; measured display was only 39, 41 missing — see MEMORY.md / shared-workspace-skill-hub.md.
- Figures above come from Muse's Dec 22 browser-task and build reports, recorded 2026-12-22.

## 2026-12-24 update
He asked why the center had not updated. Morning 13 candidates were only in the candidate file (collection task lacked sync step, no single links, stopped on real captcha). He chose: open Douyin, he passes captcha, assistant fills links and syncs; also corrected browser choice — fixed no-xdg-open browser from the start for all Douyin collection/link/search. Browser task located all 13 links without captcha; sync result: pool 50→61 (+11 new, lawapa deduped, Crisc uncertain held out), blogger list 39→59. Collection task changed: sync each batch immediately into workbench with covers, dedup by link, verify pool count increase; candidate-file-only is not done.

## 2026-12-25 morning round
Scheduled report recorded Dec 25: fixed browser, 09:40–10:48, 35 collected （创意变装10+AI短片8+产品广告8+AI剪辑9), all with single links and synced to workbench, pool 61→96, blogger list 59→92, no captcha/popup. All 35 cover URLs not exposed on detail pages, covers待补. Candidates: `~/workspace/blogger-watch/inbox/候选-2026-12-25.md`; teardown pick pending.

## 2026-12-25 cover rule
He asked有封面吗 / 为什么, then ruled以后必须补: covers must be completed, no cover = sync not complete. (The 35 morning covers were later backfilled; covers missing 0 by Dec 26 noon.)

## 2026-12-26 update
- Morning round first hit a real captcha (点击两个形状相同的物体) searching「AI广告」一周内， stopped, 0 collected, pool 96/92 unchanged. He corrected browser choice twice; measured truth: **cloud 1 is the fixed browser** (cloud 1搜AI广告一周内 no xdg-open, no captcha; cloud 2 detail pages pop xdg-open). Earlier same-day note saying cloud 2 was wrong and superseded. Write cloud 1 into collection/link/search tasks.
- Rules set Dec 26: collect **100+ every day** ("再采100多条，每天都是"); every item cover screenshot, retry on failure; covers auto-completed/auto-approved, never make him approve covers one by one; 边采集边同步 data+covers into workbench.
- Cover storage correction: Douyin cover external links are hotlink-blocked (grey/broken in workbench); cover image files must be stored in workbench's own storage (uploadcandidatecover). Original 96 covers backfilled as files, missing 0.
- By Dec 26 noon: pool **156**, bloggers **150**, covers missing **0** (subagent recheck, recorded Dec 26); ~100 collected that day incl. dedup; last 5 product ads lack detail direct links due to Douyin click soft-block, unsynced.
- Auto-teardown: collected videos auto-拆解 per skills (copy/创意点/钩子/结构/特效/借鉴法） and backfill创意库 for later auto-borrow; teardown copy always详细版 (详细剧本+逐镜表+时序镜头 full, no简版总结）. Trial: 公爵的AI工坊《假如广告可以这么拍》. By noon 21 teardowns detailed-backfilled (incl. id81; high-like set incl.《人生反悔局》《卖寿命》时间对照）, payloads in `~/workspace/blogger-watch/teardown/`. Teardown mp4: compressed, keep 1 day only, then delete video only — copy/cover/link kept.
- Workbench display: card text must full-wrap not truncate; teardown summaries must show fully in candidate cards, detail and创意库. Making/editing video: proactively borrow创意中心/创意库 candidates and remind him.

## Dec 27

- Morning cloud1: collected 130+18, 21 IDs dead/skip, new effective 94 covers 94/94 stored, pool 271 (pending223/done28/skip21/pick1) bloggers 250. Teardown +7.
- He found many candidates without teardown, ordered 通通都拆. Cause: collect 100+/day vs auto-teardown 5/day backlog. Dec 27拆58 detailed (2 failed), 1回填， 57 payloads awaiting fillbreakdown, ~163 remain. Teardown rate must rise to match collection or backlog regrows.
