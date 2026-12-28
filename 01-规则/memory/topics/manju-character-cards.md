# AI漫剧 character designs and account-2 daily singles

## Character design candidates (2026-12-20 evening)
- 豆干AI asked for MJ-style popular漫剧 character designs for Xiaohongshu. Delivered two 1344×1792 character sheets at `~/workspace/your_files/ai-manju-character-design-2026-12-20/`:
  - 沈清鸢 — ancient rebirth divine-doctor嫡女： red hair ribbon, gold plum hairpin, amber eyes, moon-white/vermilion hanfu, jade pendant + needle pouch.
  - 陆沉舟 — modern cold CEO: black trench coat, dark-red tie, brow-tail mole, silver cufflinks.
  - Each: turnaround + 5 expressions + swatches + props, face/front anchors, MJ `--niji 6 --cref --cw 100` prompts and a throttle-safe Xiaohongshu publish pack in the folder's 分析与MJ提示词 doc.
- Known flaw: 沈清鸢 main portrait's tear mole reads as a tear streak — lock face from expression #1 for video use. Candidates only, not confirmed final. Next options offered: episode-1 storyboard, add supporting pair, or a 豆姐漫剧版 variant.
- 真人有氛围感 versions (21:16 ask): `03-shenqingyuan-real-atmosphere.png` (snowy plum garden, lantern light) and `04-luchenzhou-real-atmosphere.png` (rainy city night, transparent umbrella), anchors preserved, real-face anchor crops and MJ `--v 6.1 --style raw` prompts appended. The anime sheets remain the production基准卡； the real versions are cover/still visuals — do not mix anchors between the two lines once he picks one.
- Standard character-card generation format (21:18, his words: "保留参考图的人物五官、身材比例，以及左侧大头特写+右侧正面/侧面/背面三视图的拼版结构和纯白背景。真人版本，生成角色卡给我"): real-person white-background cards `05-shenqingyuan-real-character-card.png` and `06-luchenzhou-real-character-card.png` (left large head close-up + right front/side/back, verified same person/outfit across views, with card face/front anchors). The format is the default, written into `~/workspace/shared/prompts/生成提示词格式模板.md` and `xiaohongshu_ops`.

## 二号漫剧连载候选库 (set 2026-12-20 21:43: "我每天都会设计这个")
- AI漫剧《重生神医嫡女：这一世我不忍了》: 沈清鸢重生打脸 + 陆沉舟现代霸总魂穿摄政王双身份. Added 沈婉柔 (甜妹反派假千金， card 07), 萧景珩 (反派王爷， card 08), dual key visual 09 雪夜救王爷. Files in `~/workspace/your_files/ai-manju-story-xhs2/`.
- Story and characters are candidates; 豆干AI has not locked the draft. The serial framing was superseded the same evening by the independent-singles routine below; this story stays a candidate library. The Space that holds it is described in the routine section below.
- Public version (21:47 ask, 22:37 approved): static read-only Space 「小红书双号漫剧空间公开版」 (xiao-hong-shu-shuang-hao-man-ju-kong-jian-gong-kai-ban) showing story/character cards/publish packs/method, without account IDs or internal data: https://muse.ai/s/xiao-hong-shu-shuang-hao-man-dd29f021-gb6xuxrvxl1cxaxw/6yVbxs44Wff0bh8wQhjGezqWy0uR0dTR_jxYdwpzDUs — after edits it needs a fresh share for visitors to see changes.

## 二号每日独立单篇 (set 2026-12-20 22:38–22:52, running Dec 21)
- Routine (his words: "不是连载的哈" / "最流行的小说，你可以简单改编，每次都不同" / "上午约 7:21 中午12点 下午4点"): three batches a day (07:21 / 12:00 / 16:00 Asia/Shanghai) of independent single-episode candidates adapted from currently popular novel tracks (original people/plots); cards and copy generate only after he clicks a candidate ("我点了，才生成"); candidates/cards/packs are favoritable ("看见顺眼的可以点收藏"). Account-2 content originally lived in the dual-account Space ("二号小红书 都放到小红书双号里面", built Dec 20, account-2 candidate cards + 「生成角色卡+文案」 button, account-1 pipeline/assets/packs); that Space is now gone — candidates go in main chat + xiaohongshu_ops ledger, never claim written to space. All Dec 21 batches ran: morning 3 candidates written and verified, midday +1, afternoon no new track so none added. These run details come from Muse's Dec 21 cron reports, recorded 2026-12-21.
- `web-novel-writing` （网络小说创作技能 v7.52) installed Dec 21 and wired into the daily candidates: scan rankings → pick track → golden-opening hook → 爽感闭环/打脸四拍 episode hooks → interaction question → character anchors and copy; auto-update/online AI-detection off unless he approves.
- Dec 21 morning batch (from 番茄女频 December rankings): A 《恶毒女配醒了，退婚改开茶楼》 (recommended; 苏桃夭×沈砚之）, B 《七零闪婚后，糙汉把她宠成宝》 (唐小禾×陆铁山）, C 《探花郎是女儿身，满朝都慌了》 (叶青梧/萧明珠/江采莲）. Midday addition: 《炮灰NPC反杀BOSS，副本归她管了》 (林雾×江屿）.
- Pick A generated: 苏桃夭 card `13-sutaoyao-real-character-card.png` (high ponytail, peach-wood hairpin, fox eyes with mole, pomegranate-red ruqun, abacus pendant, tea-house ledger), 沈砚之 card `14-shenyanzhi-real-character-card.png` (jade crown, moon-white bamboo robe, folding fan, jade pendant), cover `15-cover-sutaoyao.jpg`, face-anchor page `18-face-sutaoyao-1080.jpg`, intro page `16-intro-sutaoyao-shenyanzhi.jpg`, vote page `17-vote-kaimen-guanmen.jpg`; 6-image pack `今日二号-2026-12-21-恶毒女配.md`. Briefs: 苏桃夭 — 苏家庶女 originally doomed as the villainess; wakes, tears the marriage contract, exposes the scumbag, buys the tea house with her dowry; sharp-tongued, ledger-smart; catchphrase 「这婚，我退了。」 沈砚之 — new 探花郎， gentle scholar who witnesses the tearing, later writes the tea-house sign, shields her and invests; catchphrase 「这茶楼，我入股了。」 Publish unconfirmed.
- Pick C generated (after he asked to redesign other stories): 叶青梧 card `19-yeqingwu-real-character-card.png` (woman disguised as man who places as 探花； white-jade hairpin, teal official robe, fine brush; catchphrase 「臣，问心无愧。」), 江采莲 card `20-jiangcailian-real-character-card.png` (chief minister's son; gold crown, red brocade robe, folding fan; catchphrase 「这秘密，我替你守。」), palace still `21-yeqingwu-palace-still.png`, cover `22-cover-yeqingwu.jpg`, pack `今日二号-2026-12-21-探花郎女儿身.md`. His editing-page screenshot showed title 「Image2.6无限生成 AI漫剧角色卡 | 探花郎」 with 3 images (cover, 叶青梧， 江采莲） still in edit, not confirmed published.
- Post format (his Dec 21 screenshots/instructions): title → 角色简介 (short, ~2 sentences per lead; reusable template, "文案说明角色简介 以后可以复用") → 剧情 (2–3 sentences, plot woven into the copy) → tags at the end; no pinned comment ("不需要置顶评论"). (Interaction-question line superseded Dec 24: post packs have NO「互动：」line.) Title format since 17:24: 「image2.6免费生成角色卡｜」+ persona features, ≤20 chars (see `xiaohongshu-accounts.md`).
- Space mismatch (Dec 21): the Space holds 0 publish packs and the midday batch overwrote the morning candidates in the UI, so 苏桃夭/叶青梧 packs are invisible there (its stored anchors also differ from the final cards); file packs publish fine. Fixing the Space (batch switching + real packs inside) awaits his authorization.
- Prompt图鉴 side line (Dec 21): he asked for collectible prompt-card images with different people/outfits/actions for account 2, then set the boundary "二创 图片什么的，不要模仿" (original people/outfits/actions/copy), later corrected to allow following the reference's image-text structure ("图的结构也用他的"), real-person MJ style ("要真人版的，MJ生图风格"). Muse's 沈青梧/林小满 versions (`~/workspace/your_files/xhs2-提示词图鉴-2026-12-21/`) still read wrong to him ("图上的图文结构还不对"); he made his own two cards with ChatGPT instead （甜美学姐/都市御姐）, and that set became the current account-2 post 「image2.6免费生成角色卡｜学姐御姐」 (pack `~/workspace/your_files/xhs2-照抄就能生-2026-12-21/`). Whether Muse's 图鉴 expands to a 9-set series is undecided (2 extra images were generated).

- Dec 22 morning batch (written to the Space and read back, workbench marked 待点选； nothing generated, no quota spent): A 《替嫁小厨娘，侯府全家听她心声》 (recommended; 古言脑洞+女配打脸+金手指， 番茄女频女配+28.3%/打脸+22.2%), B 《七零供销社小妹，闪婚糙汉后》 (年代×先婚后爱）, C 《闪婚上司后，我的工牌成了他的软肋》 (豪门总裁×先婚后爱）. He picked A that evening (see below). From Muse's Dec 22 report, recorded 2026-12-22.

## 《替嫁小厨娘》 video versions (Dec 22 evening)

- He picked A, had ChatGPT make 苏小满/陆承渊 cards, post pack delivered (title 「image2.6免费生成角色卡｜替嫁小厨娘」), publish unconfirmed.
- Storyboard/first-last-frame 12-shot pack made; Ryan Thomas generated first 10s — he judged transitions hard-cut/not smooth, not final. Asset-reference method (人物/场景/道具资产图， no storyboard) first 10s: one-take, zero hard cuts detected, he approved ("不错"); last 20s one generation, spliced 30s asset version — he said OK but plot not compact enough.
- Compact rewrite with new screenwriting skills (10 beats, 婆婆反转 + ending hook), Ryan one-shot 30s returned, dialogue all present （再来一碗 said twice). Optimized 30s returned: dialogue complete, said once, but burned-in gibberish subtitles removed by center crop (tight framing, apron close-up opening); he then set the 心声闭嘴铁律. Detailed-copy V4 judged expression scheduling unreasonable in places; V5 fix unconfirmed — do not generate or call final. No version confirmed final or published.
- Version figures come from Muse's Dec 22 verification reports, recorded 2026-12-22.

## 2026-12-25 account-2 pick
Morning batch (扫榜番茄12.14~12.20: 甜宠32/团宠31, 古风世情33.4万, 现言脑洞50.0万, 穿书23, 金手指+161.3%): A《穿书女配不作妖，靠空间药圃救了小将军》沈棠梨×谢临渊 (recommended), B《能听见猫心声的宠物医生》陆绵绵×江叙白+橘猫阿橘, C《重生回及笄宴，她当众撕了假账本》姜令仪×裴九章. 豆干AI picked B to publish; simple+detailed pack (`workspace/your_files/小红书二号-听猫心声宠物医生-简单版.md` / `-详细版.md`) and 3 real-person character-card prompts （陆绵绵/江叙白/阿橘， left大头+right三视图 pure white, no text) delivered. He generates cards himself and publishes himself; publish unconfirmed.

## 2026-12-25 afternoon/evening
- Afternoon batch (scheduled report):扫榜 no new signal, no candidates, no催点选, no images/quota. Tomorrow tracks: 好闺蜜双女主×种田美食, 掉马甲×非遗手艺.
- Evening account-2: he iterated主人公 several times (rejected青铜器千年前 hook), final唐小葵25岁植物医生《她给绿植看病，整栋楼都来挂号》; ending warmed per him: 独居老人枯枝茉莉「根还活着，它在等春天」→根活着等他每天说话, spring sprout, 1号病人已康复牌. Card prompt + simple/detailed delivered; publish unconfirmed, not定稿 until he picks.
- Teardown for account-2图文: his 76.1s vertical video (拆分图层/原生透明底/精准修改/对比image2.6/API价格没涨); simple+detailed delivered, direction原创女主角色卡拆层内页5图, title「image2.6免费生成角色卡｜拆层换装不换脸」, no互动行, soft price analogy, don't copy USD prices. Next step unconfirmed.
- Three三视图设定图 sent for professional evaluation (白大褂抱橘猫宠物医生 / 绿围裙喷壶绿植园艺师 / 黑围裙猫罐头宠物护理): full analysis not yet delivered.

## 2026-12-26 morning
Scheduled扫榜 report (recorded Dec 26): 番茄女频12.14~12.20团宠31本/种田15/马甲9/美食8. Candidates A⭐《真千金回府那天，假千金抱着绣绷哭了》苏晚棠×沈青禾 (真假千金+好闺蜜+非遗苏绣）, B《被全村宠坏的小厨娘，一锅桂花粥救了秋收》林小满×顾砚之 (种田美食+团宠）, C《小师妹的皮影一开口，满堂师兄都红了眼》白小渔×沈听澜 (掉马甲+非遗皮影+团宠）. He said「准备发小红书二号」but repeatedly asked换一条 and about穿越剧情； simple+detailed packs prepared for真千金苏绣/桂花粥小厨娘/皮影小师妹/奶茶店团宠/穿越小厨娘. None of those confirmed selected or published; 唐小葵/听猫心声 also still unconfirmed.

## 2026-12-26 afternoon/evening
- Afternoon scheduled increment (scheduled report recorded Dec 26):扫榜 no new爆款赛道 (12-25番茄快照青春甜宠新书中位日增+1.1万升温未爆，金手指+168.8%/空间+15.6%), no candidate added, no images/quota; tomorrow tracks青春甜宠×救人报恩、重生复仇×金手指/空间.
- Evening he asked再换一批 twice. Batch 1: A⭐《雨夜救人后，他找了她三年》许星遥×顾听澜， B《重生后，她把空间种满了药》温以宁， C《穿成女配后，她开了间书局》姜云舒×沈砚 (`workspace/your_files/小红书二号-新候选-2026-12-26晚/`). Batch 2: A⭐《和闺蜜互换身份一周后》林小鹿×周晴 (he asked剧情详细，逐天版 delivered), B《修表铺小妹，修好了时间》沈听钟， C《她在阳台种出一片菜园》程麦麦 (`workspace/your_files/小红书二号-新候选2-2026-12-26晚/`). All simple+detailed, no互动行， no images generated.
- He selected B《修表铺小妹，修好了时间》("修表铺小妹，修好了时间可以"): copy delivered (title「image2.6免费生成角色卡｜修表铺里藏着的钟表师」,暴雨夜百年天文钟/三小时修理/钟底刻「听」/无指针表结尾留遐想）, detailed扩写 delivered, then角色卡 prompts for沈听钟/馆长/专家/队首男人； he specified都有真人感， so all four prompts rewritten真人电影感、真实皮肤光影、左大头右三视图白底. Whether he generated cards or published unconfirmed.

## Dec 27 XHS-2 picks

- Morning A《小邮差的布包里，藏着一整个春天》苏小禾×陈远舟 （年代+布包空间）, simple+detailed+card prompts delivered; first detailed too thin, he flagged, redone full. Card/publish unconfirmed.
- Afternoon B《海岛渔女的潮汐空间》沈潮生×陆听海， simple+detailed+发帖包+4人卡说明 delivered; detailed发帖包 must include角色卡简单说明 (his rule Dec 27). Card/publish unconfirmed.

## Dec 28 morning candidates (scheduled-task report, recorded Dec 28)

- 扫榜： 番茄女频金手指新进+119.0%、种田+35.3%、古言脑洞+13.8%; 团宠/快穿降温避开. A《好闺蜜的旧相机，拍出了她藏了十年的马甲》林小棠×沈青瓷 (好闺蜜+掉马甲/非遗古建）; B⭐《扎染小娘子一出手，整条街的白布都开了花》蓝小满×陆青崖 (金手指+非遗扎染+救人报恩）; C《她能听见古画的心声，画里小将军求她别卖掉自己》姜晚晴×谢云起 (听心声+古画修复）. Awaiting his pick/换一批； no images/quota before pick. Candidates in xiaohongshu_ops ledger, workbench status updated.

## Related detail files

- `~/memory/topics/xiaohongshu-accounts.md` — both accounts' strategy, title rules and ops-skill routing. Open for account-level decisions behind these cards.
