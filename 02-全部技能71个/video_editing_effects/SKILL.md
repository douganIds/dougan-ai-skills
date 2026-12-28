# Video Editing Effects

## 开头选单（豆干AI 2026-12-25 定：下次剪辑先问他选哪个，不擅自自动使用）
A Guanmo卡片转盘（质感最好，渲染约16分钟慢）/ B Card Fan卡片扇开（Remotion，约34秒，日常推荐）/ C 3D Carousel卡环（约22秒，多工具展示）/ D Card Flip翻卡（约17秒，价格揭晓）/ E 开源开头特效库挑新花样（remotion-templates 81模板/motion-craft 43风格103分镜/RenderComp 50模板，候选池 `references/开头特效库.md`，搜 `python3 scripts/search_openings.py "卡片 价格"`）/ F 不用开头直接录屏。B/C/D在 `~/workspace/tools/remotion/src/Openings.tsx`（改CARDS数组换卡面），渲染 `cd ~/workspace/tools/remotion && npx remotion render src/index.ts CardFan out.mp4 --concurrency=2`。演示与说明：`~/workspace/your_files/开头选单演示-2026-12-25/`（简单+详细双份）。模板库 `~/workspace/tools/remotion-templates/`；freelancer-templates为CC-BY-NC-SA只借机制不商用模板。

## 开头特效库每日自动更新（豆干AI 2026-12-27 定，不需要他确认）
开源三家已装进开头选单E项：reactvideoeditor/remotion-templates（81模板，授权标识未独立确认只借机制）、RajaskaJanuardani/motion-craft（MIT）、RenderComp/free-remotion-templates（MIT）。外部仓库只读文本学习，不运行其代码、不复制其文件，选中效果在本机Remotion原创复刻。候选池 `references/开头特效库.md`（2026-12-27种子36+首批入库15=51个）。已加入技能每日巡查 cron `daily-skill-update`（每天约10:42）：每天自动新增十几个（10–19个，目标15个）不重复，运行 `python3 ~/workspace/custom-skills/video_editing_effects/scripts/generate_openings.py --count 15` 组合生成入库、名称签名去重，只更文本不渲染、不花额度，同步登记REGISTRY并在巡查报告报新增数与总个数。不需要豆干AI确认、不逐条审批。选单规则不变：开剪前先让他选开头，不擅自用。

## Guanmo Studio 卡片转盘开头（2026-12-25 装，v0.1.0 MIT）
本地质感开头模板，不用AE：`~/workspace/tools/guanmo-studio`，卡片展开旋转聚焦主角15秒1920×1080/60fps，另有数字地平线7秒片尾。用法：复制 `examples/styled-starter` 到 `examples/<项目>` 改 config.json（brand/cards 7-31张/featured/hero/background.preset），先 `npm run update -- <项目>` 出关键帧检查，再 `--draft` 960×540草稿、`--final` 定稿，成片 `renders/<项目>.mp4`。注意本机无GPU软件渲染慢（实测草稿约5秒/帧、450帧约38分钟），先关键帧定版再后台渲染；制作先读其 templates/card-carousel/SKILL.md。

## 首帧封面铁律（豆干AI 2026-12-25 定）
生成视频交付前必须抽0/0.1/0.5秒帧查首帧：白帧/黑帧/空帧裁掉；无封面元数据时把封面图或0.5秒精彩帧定格约0.1秒作首帧，默认带封面（首帧定格+封面图文件随包），新文件名交付并验证首帧非白再报完成。派别的号生成也写死这条。

Edit an existing video (especially screen recordings and product demos) with
smooth zoom moves and highlight effects that follow what the copy is talking
about. No video generation quota is spent; everything is local ffmpeg/Python.

## 工具优先级（豆干AI 2026-12-22 定）

剪辑优先用开源剪映类引擎：**Shotcut/MLT melt**（`~/workspace/tools/shotcut/Shotcut.app/melt`，多轨时间线/转场/滤镜/花字走它渲染）。其他剪辑技能和库（screenstudio-alt 点击推近、Remotion、MoviePy、ffmpeg 脚本、auto-editor 等）按任务需要自己看着调用，不用请示。缺工具自己找开源方案装好实测登记（见 AGENTS.md 缺技能自找自装）。

## Workflow

1. **Probe first.** Run `ffprobe` on the source: width, height, fps, duration,
   audio. Never guess the shape.
2. **Clean before effects.** If the recording shows browser chrome, account
   names, phone numbers or other private UI, crop/cover those first and
   verify with extracted frames before adding effects.
3. **Map copy beats to screen regions.** Read the publish copy line by line.
   For each claim (price, duration, feature, button), find the UI element that
   proves it and note its pixel rectangle in source coordinates. Extract
   frames at 1 fps and read them to place rectangles precisely.
4. **Write a plan JSON** with:
   - `keyframes`: `{t, cx, cy, zoom}` camera moves. Interpolate with
     smoothstep easing so zooms glide instead of jumping. Hold a keyframe by
     repeating the same values at a later `t`.
   - `highlights`: `{t0, t1, x, y, w, h}` rounded-rectangle glows in source
     coordinates, timed to the copy beat they support.
   - `fade_in` / `fade_out` seconds (white fade suits light UI recordings).
5. **Render** with `scripts/zoom_fx.py input.mp4 output.mp4 plan.json`.
   Keep zoom modest (1.3–1.7x) for screen text so words stay readable;
   the crop clamps at frame edges automatically.
6. **Verify with measurements.** `ffprobe` the output, extract frames at
   every zoom hold and highlight beat, and read them: the right region is
   enlarged, text is still sharp, highlights sit on the intended element,
   and no covered private area reappears at any zoom.
7. **Subtitle rule.** When the user said 无字幕， add no text overlays,
   titles or captions to the picture. Zoom and highlight boxes are fine;
   new words are not.

## Text effects (`scripts/text_fx.py`)

Animated captions/titles via libass. Write timed lines JSON
(`[{"t0":0.3,"t1":3.2,"text":"...","style":"pop"}]`), then
`text_fx.py lines.json out.ass --style karaoke --render in.mp4 out.mp4`.
Styles: `karaoke` 逐字高亮变色， `typewriter` 打字机， `pop` 弹跳入场，
`glow` 发光描边标题， `slideup` 上滑入场， `banner` 色块横幅（价格条）。
Default font Noto Sans CJK SC. Verify by extracting frames mid-effect.
Respect the 无字幕 rule: only add text effects when the user wants text.

## Voiceover (`scripts/voice_tts.py` + `scripts/mix_voice.py`)

`voice_tts.py "文案" out.mp3 --engine doubao --voice 小何`, then
`mix_voice.py video.mp4 out.mp3 final.mp4 [--bgm music.mp3]` (voice
compression, BGM sidechain ducking, loudnorm to -14 LUFS, measured printout).

Engines:
- **doubao** (optional upgrade, not connected yet): 火山引擎豆包语音合成 2.0,
  HTTPS `openspeech.bytedance.com/api/v3/tts/unidirectional`. Needs env
  `DOUBAO_TTS_APP_ID` + `DOUBAO_TTS_ACCESS_KEY` from the secure vault flow
  (register at console.volcengine.com/speech/app, create a 豆包语音 app,
  Access Key under 访问控制）. Resource ID auto-routes by speaker
  (`*_uranus_bigtts` → seed-tts-2.0, `S_*` clones → seed-icl-2.0).
  Emotion markers `[开心]…[严肃]…` split into per-segment calls with
  context_texts. Voice presets in the script: 小何/Vivi/爽快思思/甜美小源/
  魅力女友/知性灿灿/云舟/小天/刘飞 etc. (`--list-voices`).
- **piper** (offline open-source fallback): rhasspy/piper, Chinese voice
  `voices/zh_CN-huayan-medium.onnx` installed; CPU-only, no network.
  Run with the skill venv python. Tested 2026-12-19 (5.6s clip).
- **edge**: edge-tts neural voices; in this VM the egress proxy breaks its
  WebSocket handshake (tested 2026-12-19), so it only works elsewhere.

Open-source landscape (researched 2026-12-19): CosyVoice (Alibaba,
Apache-2.0) and GPT-SoVITS/F5-TTS/IndexTTS give cloning and richer emotion
but need an NVIDIA GPU — this VM has none, so they are documented options,
not installed. Piper is the installed offline engine; Doubao API is the
quality path 豆干AI actually uses.

## Notes

- The script pipes raw frames ffmpeg → Python (PIL) → ffmpeg, so zoom
  interpolation is per-frame and smooth; do not use `zoompan` for video,
  it jitters.
- Keep the original audio track mapped through; measure loudness with
  `loudnorm` when the source has real sound and fix publish copies to
  about -14 LUFS.
- Vertical Douyin version of a landscape screen recording: blurred-fill
  background (`scale=1080:1920:force_original_aspect_ratio=increase,
  crop=1080:1920,gblur=sigma=45,eq=brightness=-0.14`), foreground scaled
  to 1080 wide and overlaid around y=408 so it clears Douyin's bottom
  caption zone. For voiceover, synthesize narration first, measure its
  duration against the video (aim: speech ends ~1.2s before the tail),
  then `acompressor=threshold=-18dB:ratio=3:makeup=4dB` +
  `loudnorm=I=-14.5:TP=-2.5` after padding to full length; verify
  integrated loudness, true peak (< -2 dB) and a silent tail with
  `volumedetect`. Tested on the SD 2.5 promo, 2026-12-19.
- Deliver the effects version as a separate file; never overwrite the
  clean version the user already approved.

## 配音（默认方案，2026-12-19 豆干AI 定版）

**默认音色 = 台湾妹子**（豆干AI 给 Lily 女声起的名字，2026-12-20：「改个音色名字，台湾妹子」；音色 ID `avocado_v2:Lily`，试听 8 个音色后定版；`align_dub.py` 默认值已改为此音色）。以后宣传/解说配音默认用台湾妹子，不用再问；豆干AI 说「台湾妹子」即指此音色。

**默认带感情处理**（豆干AI 2026-12-20 试听选定「感情版好，以后配音默认带感情处理」）：Muse TTS 无感情开关，`align_dub.py` 感情模式（默认开，`--no-emotion` 关）= 标点强化（疑问钩子「？」→「？！」；含卖点词块/搞定/拉满/免费/会员等的句末「。」→「！」）+ 语速 105。写文案时也可手动加停顿「——」与感叹强化情绪。试听对比在 `~/workspace/your_files/台湾妹子试音/`（05 感情版为选定版；06 音调微调版未选，不默认加音调处理）。

音色定版记录（2026-12-20，试听文件在 `~/workspace/your_files/女声试听/`，同一句台词对比）：
- **台湾妹子** `avocado_v2:Lily`（Mellow Saxophone，柔和友好女声）— 定版默认，中文咬字在女声里最顺。
- Aria `avocado_v2:MAI_01`（温暖亲切女声）— 同日短暂定版，被 Lily 替换，备选。
- Melody `avocado_v2:melody`（自信活力女声）、Paloma `avocado_v2:paloma`（轻快）、Isabella `avocado_v2:isabella`（英伦沉稳）、Sunny `avocado_v2:vdc_5`（明亮）、Jovial `avocado_v2:vdc_17383`（俄系）— 已试听，未选用。
- 男声中文变体 `--voice default`（`avocado_v2:MAI_03_zh_cn`，2026-12-19 认可）— 备选。
- Muse TTS 音色表（`/opt/hatch/bin/tts voices`，52 个）无母语中文女声，以上均为英文音色说中文，交付时留意口音可接受度；合成命令：`/opt/hatch/bin/tts speak --language zh --voice avocado_v2:Lily`。
- 豆包音色为可选升级（需凭证，未接入）；Kokoro/Piper 本地音色已被否定，不再默认使用。

**分段对齐配音（标准流程）**：`scripts/align_dub.py segments.json 无声视频.mp4 成品.mp4`
- segments.json 每段给 text/start/end（绝对秒）。每段单独合成、按 start 摆放，超窗口 atempo 上限 1.15 并警告。
- **文案太挤时删文案或放慢视频镜头，不要加速人声**：放大镜头段用 ffmpeg `trim+setpts=(PTS-STARTPTS)*1.25~1.3` 放慢（SD2.5 案例：18.8s→21.6s 后全程原速）。
- 每句对齐画面正在展示的内容（菜单项/文案区/参数区/按钮），先看抽帧和鼠标位置再写分段表。
- 成品响度 -15 LUFS / TP -2.0，脚本自动复测报数。实测：SD2.5 慢速对齐版 6 段全原速（atempo≤1.01），-15.6 LUFS。


## 剪映式能力包（2026-12-19 新增，全部本地零额度）

- **BGM** `scripts/bgm_fx.py`：程序化合成可循环背景音乐床（零版权风险）。四种情绪：tech 科技律动 122BPM / chill 轻快 92 / epic 大气 104 / tense 紧张 138。`bgm_fx.py --mood tech --duration 30 --out bgm.wav`，峰值 -6dB，8 小节循环交叉淡化拼到目标时长。配音混音用 `mix_voice.py --bgm` 自动闪避（sidechain，2026-12-19 已修复 asplit+统一采样格式，实测间隙电平 -42dB vs 无 BGM -91dB，混音 -15.03 LUFS）。真实歌曲 BGM 仍可用抽取的原片 BGM 或 豆干AI 提供的音频文件走同一混音流程。
- **音效** `scripts/sfx_fx.py`：离线合成 whoosh 呼啸 / pop 弹出 / click 点击 / ding 提示 / riser 蓄势 / impact 撞击。`sfx_fx.py place 输入 输出 '[{"t":2.7,"sfx":"whoosh","gain":0.5}]'` 按时间点摆放。
- **转场** `scripts/transitions.py`：多片段拼接，20 种 xfade 转场（fadewhite 白闪/zoomin 推镜/wipe/slide/circleopen/pixelize 等），音频 acrossfade 同步。`transitions.py 输出.mp4 zoomin 0.5 片段1 片段2`。
- **滤镜** `scripts/filter_fx.py`：cinema 电影感（青橙+暗角+颗粒）/ fresh 清新 / retro 复古 / mono 黑白 / vivid 高饱和 / warm 暖阳 / cool 冷调。
- **自动字幕** `scripts/auto_caption.py`：分段文案 JSON → 卡拉OK逐字高亮 ASS（白字黑边、当前字变黄）→ 烧录。`auto_caption.py segments.json 输入 输出 --style karaoke|plain`。注意 豆干AI 对具体片子的无字幕要求优先，字幕只在明确需要时加。
- **变速** `scripts/speed_fx.py`：分段倍速（慢动作/加速/卡点），`speed_fx.py 输入 输出 '[{"t0":0,"t1":3,"factor":0.5}]'`，音频 atempo 链同步。

实测演示（2026-12-19）：`剪辑能力演示-BGM音效字幕滤镜.mp4`（21.6s，BGM 闪避+3 音效+卡拉OK字幕+fresh 滤镜，-15.03 LUFS）、`剪辑能力演示-慢动作转场.mp4`（11.2s，西瓜 0.55 倍慢动作+zoomin 转场）。

## 按问题选手法与验证纪律（2026-12-20 巡查新增）

来源：Fangx-AI/fangxin-cut-skill（cut-director，2026-12-15 更新、2026-12-20 查）、chang416/cutcraft、kajisho5/ffmpeg-skill（v4.40.43，2026-12-19）的公开说明，只学方法不装代码，改写适配 豆干AI 的横版宣传片/复刻剪辑：

- **按观众的问题选手法，不按特效清单堆**：先写清这一段观众会卡在哪，再选手法并写检查法——「刚才点了哪儿」→ 焦点锁定/局部切近（zoom_fx.py），检查操作前后目标与反馈都看清；「前后到底改了什么」→ **同构图前后对比**（改前改后用同一位置同一比例，zoom 参数两段完全一致，只换素材），检查两帧叠看只有变化处不同；「讲到哪一步了」→ **演示接力**（上一镜的结果画面接下一镜的输入画面，如生成结果→成品展示），检查接点画面逻辑连贯；「叠加挡住操作了」→ 先标出控件和字幕的安全区位置，再放小窗/花字，检查叠加不压关键 UI。
- **单机位防疲劳**：长口播/录屏段每隔几秒做一次 1.00×↔1.08× 的节拍微推拉（zoom_fx.py 小幅 keyframe 即可），打破单机位疲劳；推拉点落在语义重音上，不乱推。
- **语速先测再剪**：配音/口播先量语速（总字数÷时长）。超过约 7.2 字/秒说明文案太挤——按 豆干AI 规矩删文案或放慢视频镜头，不加速人声；目标区间约 5.8–6.8 字/秒。量完把数字写进交付说明。
- **去静音保留呼吸**：剪掉句间死气时每侧保留约 0.2 秒呼吸间隙，剪太紧会像抢话；剪完抽听接点。
- **字幕样式诚实规则**：默认普通白字最稳；已有 SRT/分段表时可直接换样式重烧，不必重做转写；逐字变色（karaoke）必须有真实逐字时间，没有逐字时间就用整句高亮，不伪造逐字节奏。
- **验证分两栏报告**：交付说明分「实测达标」（ffprobe 规格、响度/峰值数字、帧检查结果）和「需人眼确认」（字幕位置是否压画面、主体是否被裁、叠加是否挡 UI）两栏；测不了的明说，不用「已验证」一笔带过。
- **开剪前一次定样式**：新宣传片开剪前，把字幕样式/大小/位置、音乐、特效、画幅等选择做成一页视觉选项让 豆干AI 一次定完（可回「全部用建议值」），定完再出第一剪；剪辑参数全部落 plan JSON/分段表，可复现、可改，不留一堆无名渲染文件。
- **结尾收藏卡（仅限允许文字的片子）**：干货/工具宣传片末尾约 2.5 秒放一张要点总览卡（价格/功能/步骤三行内）+ 收藏或截图引导，撬收藏权重；豆干AI 说无字幕的片子不加，沿用字幕规矩。

## 口播包装补充（2026-12-21 巡查新增）

来源：Fangx-AI/cut-director 2026-12-17 更新（0–3 秒 Hook 胶囊、静态 PiP 全脸规则、jump-cut 节拍，2026-12-21 查），只学方法不装代码，改写适配豆干AI 的横版工具宣传片/录屏口播：

- **Hook 胶囊（开场 0.5–4 秒）**：宣传片钩子段可叠一枚小胶囊条（权威背书或真实数据，如「30 秒直出」「实测 3 块」），4 秒内淡出，不挡主体和操作区；胶囊数字必须真实可兑现（沿用 hook_copywriter 红线），无字幕片不加。
- **PiP 小窗全脸规则**：画中画放人物/头像时用头肩全脸裁切（头顶留白、整张脸、下巴与领口完整入框，约占小窗宽 85%–95%），背景用静态柔焦暗底不晃动，滑入/淡出约 0.25 秒；检查不裁下巴、不压字幕安全区。适用于录屏讲解+人物小窗的宣传片版式。
- **librosa 版本注记（2026-12-21 实测）**：librosa 1.1.0（2026-12-14 发布）要求 Python ≥3.13，本机 3.12.3 无法安装，beat_detect 继续用 1.0.1（2026-12-21 实测：30.037s BGM → BPM 161.5、60 拍、7.2s）；升级需先重建 Python 3.13 venv，等豆干AI 确认再动共享环境。

## 开源工具整合（2026-12-20，抖音《20个开源工具》评估后装入）

来源：宽哥的木脑袋图文《给 Muse 装上这 20 个开源工具》（note 7713771462125931514）。20 个逐个评估后装入并整合自动使用的如下，未装的（3D 组、Blender、Tweakpane 等）理由见共享登记表。

- **卡点检测（自动触发）** `scripts/beat_detect.py`（librosa 1.0.1，venv 在 `~/workspace/tools/audio_beat/.venv`，脚本 shebang 已指向该 venv，可直接执行）：凡是卡点剪辑、舞蹈/变装/节奏型剪辑、给 BGM 排切点，先跑 `scripts/beat_detect.py 音乐.mp3 beats.json`，输出 `bpm / beat_count / beats_s[] / onsets_s[]`。切点、变速点（speed_fx）、转场点、字幕弹出点优先落在 `beats_s` 上，动作峰值对齐节拍。实测（2026-12-20）：参考 BGM 30.3963s → BPM 107.67、54 个节拍点、127 个 onset，首跑 36.0s（含 numba JIT，后续约 16–20s）；6.016s 人声 wav → BPM 89.1、7 拍。批量卡点时一次跑完多首、复用 JSON，不要逐段重复检测。
- **程序化批量片走 Remotion，实拍/录屏剪辑走 ffmpeg**：模板化批量出片（价格图鉴、大字标题条、数据卡、同一模板换文案批量渲染）用 `~/workspace/tools/remotion/`（remotion 4.0.550，BeatCard 模板 1920×1080/30fps，实测二次渲染 24s 出 3s 片，ffprobe 规格全对）；真实素材剪辑、录屏缩放、配音对齐仍用本技能的 ffmpeg 脚本链。Remotion 要点见 `~/workspace/tools/remotion/REMOTION-SKILLS-NOTES.md`（源自 remotion-dev/skills 提炼），工程说明见同目录 README.md。
- **动效缓动查表**：入场/退场/强调的缓动与节奏按 `references/motion-principles.md`（迪士尼 12 原则剪辑化条文，源自 LottieFiles/motion-design-skill 提炼）：入场 ease-out、退场 ease-in、强调动作给预备与跟随、动作峰值落在节拍点。zoom_fx 的 smoothstep、text_fx 的 pop、transitions 的时长选择都先过这张表。
- **缺音效先搜 Openverse** `scripts/sfx_search.py`：合成音效（sfx_fx）不够用时，先 `python3 scripts/sfx_search.py "whoosh" --limit 5 --out r.json --download 目录` 搜免费 CC 音效，输出含直链与 license 字段；商用优先 cc0/by，含 nc 的不用，下载后 ffprobe 验证规格再摆放。注意：2026-12-20 实测匿名 API 被共享出口限流（429），脚本支持环境变量 `OPENVERSE_ACCESS_TOKEN`（Openverse 免费注册凭据）提升限额；被限流时退回 sfx_fx 合成，不要反复重试刷接口。
- **Lottie 贴纸路线**：贴纸/小动画素材走 Remotion 工程的 LottieTest 模板（`~/workspace/tools/remotion/`，@remotion/lottie 4.0.551（2026-12-22 巡查小版本升级，BeatCard 实测渲染 46.2s→1920×1080/30fps/3.000s），实测 57.1s 渲染 2s 片、抽帧确认动画）：换素材只改 import 与 `animationData`，出现时机用 `<Sequence>` 对帧控制；素材优先 LottieFiles 免费库并核授权（免费≠可商用）。需要透明叠加到实拍上时，导出透明通道再 ffmpeg overlay，选型见 remotion README。
- **Manim 辅助图解**：坐标轴/函数曲线/几何作图/数字计数类图解段落用 `~/workspace/tools/manim/`（manim 0.22.1，实测价格条形 3s 冷渲染 8.5s、峰值 530MB）；故宫标注图、价格图鉴等图片排版型图解仍走 Remotion。Manim 无 LaTeX，只能用 Text 渲染文字。
- **词级字幕对轴（默认路线）** `scripts/whisperx_align.py`（WhisperX 3.8.6 CPU，venv `~/workspace/.whisperx-venv`）：带字幕的片子默认先跑 `~/workspace/.whisperx-venv/bin/python scripts/whisperx_align.py 音频.wav 对轴.json --model base` 拿逐词时间戳，再 `python3 scripts/align_to_lines.py 对轴.json lines.json` 转成 text_fx 的 lines（带 words 字段），`text_fx.py` 的 karaoke 会按每词真实时长生成逐词高亮，不再逐字均分。实测（2026-12-20，6.016s 中文音频）：base 转写正确「豆包 过来给我整理桌面」10 词、首词 0.49s 末词 2.10s，总耗时 45.3s、峰值内存约 2GB；tiny 把「豆包」误识为「都包」且耗时相近——**默认用 base**。整链实测：对轴 JSON→lines→text_fx 烧录，抽帧确认逐词高亮与时间戳吻合。注意内存：跑 WhisperX 时不要与 Remotion 渲染等大内存任务并发。纯段级转写（雷达文案提取等）仍用 faster-whisper（约 2–4s），词级只在字幕对轴时用。
- **封面/标题花字（自动触发）** `scripts/huazi_fx.py`：做封面或视频大标题时默认用花字，不再用纯色平字。14 种剪映式样式：outline 爆款描边 / gradient 渐变字 / double 双层描边 / extrude 立体字 / sticker 贴纸字 / glow 发光字 / rainbow 彩虹字 / metal 金属字 / bubble 气泡字（对话框）/ hollow 镂空字 / glitch 故障字（RGB 分离）/ neon 霓虹描边 / shadowpop 错位阴影 / variety 综艺字（逐字倾斜跳动）。用法：`python3 scripts/huazi_fx.py --text "标题" --style gradient --bg 底图.png --pos 60,60 --out 封面.png`（多行用 \n 分隔；不带 --bg 输出透明 PNG 标题层，可叠到视频）。选型：工具/价格类封面优先 gradient（黄橙渐变）或 sticker（黄贴纸黑字）；搞笑/综艺感用 variety 或 bubble；科技/故障感用 glitch 或 neon；严肃讲解用 double；夜景用 glow。视频内动态花字走 Remotion（FrameShow 贴纸弹簧入场同款手法）。字体（`--font`，字体库 ~/workspace/tools/fonts/，目录与授权见该目录 FONTS.md，全部免费商用）：huangyou 站酷庆科黄油体（默认，标题最有冲击力）/ kuaile 站酷快乐体（圆润活泼）/ smiley 得意黑（窄斜潮流）/ tehei 思源特黑900（剪映特黑体平替）/ puhuiti 普惠体115Black（价格标题）/ puhuiti105 普惠体105 / xiaowei 站酷小薇（文艺）/ wenkai 霞鹜文楷（国风）/ mashan 马善政毛笔 / zhimang 志莽行书 / longcang 龙藏体 / noto 思源黑。选型：封面大标题 huangyou/puhuiti/tehei/pangmen（庞门正道标题体）；促销价格 smiley/puhuiti；综艺搞笑 kuaile/shijinhei（猫啃什锦黑）/rounded（源泉圆体）；国风文化 mashan/cushu（粗书体）/wenkai/xiaowei/serif（思源粗宋）；手写标注 muyao（沐瑶软笔）/xiaolai/yozai/zhimang/longcang；像素游戏风 zpix。GitHub 开源字体源：jaywcjlove/free-font（免费商用合集）、lxgw、ButTaiwan、justfont、SolidZORO/zpix；GitHub 无成套花字模板项目，花字=字体+本脚本样式组合。剪映商业字体（华康/字由）全平台商用有风险，不用。另有 marker 荧光笔 / cartoon3d 卡通立体（带高光）/ gradoutline 渐变描边 / wave 波浪排版四种样式。**抖音热门花字复刻（豆干AI 2026-12-20 截图）**：`--style hot`（白粗描边+渐变填充+柔影）配合 `--shear -12`（粗斜体倾斜）和 `--line-sizes 80,190`（小字上标+大字主体）可复刻抖音封面编辑器热门款（冬天快乐冰蓝/四季碎片橙/开箱银白/疯狂种草绿）；抖音的羽逸/粗宋/乐真/元黑是字由商业字体无开源版，开源替代=黄油体/得意黑+倾斜变换，效果已实测接近（~/workspace/your_files/封面花字-抖音热门款复刻.jpg）。封面标题默认优先 hot 款。实测（2026-12-20）：豆姐破屏封面 10 款总览 + 新字体 8 款总览抽帧确认（~/workspace/your_files/封面花字-新字体8款.jpg）；豆干AI 反馈纯思源黑不够好看，封面默认改用 huangyou/kuaile/smiley 标题字体。
- **文案先确认再开剪（豆干AI 2026-12-21 定）**：任何剪辑任务，先把口播文案（逐句+花字）发豆干AI确认，他确认后才能开始剪辑制作；未确认不许先斩后奏出成片。复刻类任务同样适用：解析完先出复刻文案，他点头再动手。
- **开源剪辑工具（自动触发）**：粗剪/预处理默认用这两个已装工具——
  - **auto-editor 31.13.0**（~/workspace/tools/auto-editor，Unlicense）：自动剪掉静音/静止段，口播、录屏、生成视频先过一遍再精剪。用法：`~/workspace/tools/auto-editor 输入.mp4 --margin 0.2sec -o 输出.mp4`；也可 `--export shotcut/kdenlive/premiere` 导出时间线。实测（2026-12-20）：seg1 6.0s→5.04s，8.9s 完成。
  - **PySceneDetect 0.7.4**（~/workspace/tools/edit_tools_venv/bin/scenedetect，BSD）：镜头切分/场景检测，复刻拆解、长视频切段、找切点先跑它。用法：`scenedetect -i 输入.mp4 detect-content list-scenes`（输出场景表 CSV，可加 save-images 抽每镜首帧）。实测（2026-12-20）：30.4s 参考片检出 3 镜，4.6s 完成。
  - **桌面全功能剪辑器（给 豆干AI 的 Windows 手工精修，不装本机）**：Shotcut（GPL，轻量，内置语音转字幕）与 Kdenlive（GPL，多轨最接近剪映/PR，内置语音转文字）是开源剪映平替首选；LosslessCut 做无损粗剪；三者均无水印。豆干AI 需要手工精修时推荐装 Shotcut，auto-editor 可直接导出 Shotcut/Kdenlive 时间线衔接。HyperFrames（HTML→MP4，Apache-2.0）与已装 Remotion 同类，不重复装。
- **抽帧演示自动标记（豆干AI 2026-12-20 定）**：凡是用抽帧举例展示生成效果的段落，每帧自动带抽帧标记：左上角标「抽帧 i/N · 源视频时间点」（如 抽帧 2/6 · 2.2s），四角加取景框角标，让观众一眼看出这是从成品里抽出来的帧；贴图标签照常弹入。实现走 Remotion FrameShow 模板（`~/workspace/tools/remotion/src/FrameShow.tsx`，frames 传 src/label/time，cuts 对齐 beat_detect 的节拍点）。

## 开源剪映平替与字体库每日更新（2026-12-20 豆干AI 定）

- **有没有开源类似剪映的剪辑工具：有，分三档用**（2026-12-20 联网核查）：
  - **本机自动化档（已装，自动触发）**：auto-editor 31.13.0（自动剪静音/静止，实测演示片 11.2s→10.6s）+ PySceneDetect 0.7.4（镜头切分，实测 11.2s 演示片检出 5 镜、切点 2.167/3.500/4.233/4.967s）+ 本技能 ffmpeg 脚本链（转场/滤镜/花字/字幕/配音对齐）。Muse 剪片默认走这一档，不用等人工开软件。
  - **网页档**：OpenCut（MIT，约 10 万星，自称开源 CapCut 平替）——浏览器打开 opencut.app 即用、无账号无水印，有时间线/关键帧/蒙版/贴纸/字幕；但仍是早期 beta、正在用 Rust 重写（新版规划 MCP 接口给 AI 调用、headless 批量渲染），功能远不如剪映，只作临时手工修片备选，不进自动化管线。Concat（AGPL，Win/Mac/Linux/Android 桌面端，2026-12 仍在快速迭代）同理观察，巡查时复核成熟度。
  - **桌面手工档（豆干AI 的 Windows）**：Shotcut / Kdenlive（GPL，多轨、无水印）手工精修首选，auto-editor 可导出其时间线衔接；LosslessCut 无损粗剪。
  - **剪映草稿自动化**：pyJianYingDraft（Apache-2.0，pip 安装）用 Python 生成剪映草稿（轨道/转场/花字/字幕/模板换素材），草稿能在新版剪映打开；自动导出只支持 Windows + 剪映 6 及以下。豆干AI 想要「Muse 排好时间线、自己在剪映里微调」时走这条，未实测前不承诺导出。
  - 红线不变：剪映模板库/商业字体/贴纸素材没有开源等价物，不抽取、不搬运；`jianying_inventory.py` 只读盘点剪映工作区，给「哪些能用开源版替代、哪些别碰」对照表（实测：字体库目录 35 文件盘点正确）。
- **字体库每天自动更新**：字体库 `~/workspace/tools/fonts/` 共 25 款免费商用字体（目录与授权见 FONTS.md）。每日技能巡查（约 10:42）必须：① 跑 `python3 ~/workspace/tools/fonts/font_update.py` 核对 25 款齐全完好，缺失/损坏用 `--fetch` 补齐（无直链的从上游仓库手动补）；② 查上游新字体（jaywcjlove/free-font、lxgw、atelier-anchor/smiley-sans、站酷等），有更适合封面/综艺/国风的免费商用款评估入库，同步改 FONTS.md、huazi_fx.py 的 FONTS、font_update.py 清单三处；③ 有变化同步更新技能中心页与安装包并报豆干AI，没变化不刷屏。只收免费商用授权，剪映商业字体（华康/字由）永不入库。

## 豆干AI 剪辑交付规矩（2026-12-21 定）

- **文案确认关**：文案先发豆干AI 确认，他说确认才开剪；确认只过文案一关，过关后直接做完，不逐步停下来问（他点名自动审核时，成片后跑发布前检查并报分数与风险）。**确认必须用确认卡**（豆干AI 2026-12-22 定：「文案还没让我确认，不能开工。有个确认卡」）：发文案时同时弹选项卡（「确认文案，开剪」/「文案还要改」），他点确认或明确说开剪后才能动工；改完文案重新发卡确认，不许默认他已确认、不许先斩后奏录配音或开剪。
- **配音跟鼠标**：写分段表前先逐段看录屏的鼠标动作（点开下拉、悬停卡片、滚动位置），每句配音对齐鼠标正在做的事；字幕逐句与配音同进同出（字幕开/关逐条再定）。
- **录屏顶部裁剪**：浏览器标签页、地址栏、站内余额/充值区一律裁掉（页面内容居中放大补满，不随意放大到糊）。
- **余额/价格提示条遮挡**：页面内的余额警告条、预估费用条等一律遮掉；注意页面滚动会让提示条移位，遮挡范围要覆盖滚动前后的位置，交付前全片抽帧逐帧扫一遍确认零残留。
- **修订版换新文件名**：同名文件会被播放器缓存成旧版，改版交付一律新文件名并报新时长/响度。
- **成片默认 1.1 倍速**（豆干AI 2026-12-22 改定，1.2→1.15→1.1）：以后视频直接按 1.1 倍速出成片（画面+配音同步加速），报时长；他点名其他速度时按点名的来。
- **无字幕默认**（豆干AI 2026-12-22 定）：推广/录屏片默认不带字幕，只留花字压重音；他点名要字幕才加。
- **前摇要短**（豆干AI 2026-12-22 定）：开头钩子说完立刻进正题，删掉过渡废话句，句间停顿压短，不许长前摇拖节奏。
- **点击特效学抖音录屏风**（豆干AI 2026-12-22 定，参考浙大猫学长）：录屏点击做平滑推近到点击点（弹簧/缓动，不是硬切放大）、点击涟漪/高亮圈、click 音效，推近停留看清结果再平滑拉回；花字跟反应弹入。**放大不要频繁**（2026-12-22 补）：只在关键点击/重点信息处推近，一段最多一次，不要每句都放大晃眼睛。
- 句间停顿约 1 秒，结尾留约 1.4 秒，不要戛然而止。

## rea-video 拆解 + OpenMontage 合并（2026-12-22 豆干AI 定）

豆干AI 2026-12-22 定：rea-video 解析视频、OpenMontage 剪辑工具都装，并与本技能合并成一条线——**rea 负责拆，现有技能负责做，OpenMontage 是能力补充库，不是总管**。

### rea-video（拆解入口）
- 技能：`~/workspace/custom-skills/rea-video/`（合并规矩）+ 上游流程 `~/workspace/tools/rea-video/skills/rea-video/SKILL.md`。参考视频先拆：逐镜制作方式、字幕花字、切点节奏、声音来源、复刻方案。
- 不配外部 VLM、不填密钥，Muse 看图复核并入；拆完先出复刻文案，豆干AI 确认后才生成/开剪。
- 速度实测：21.6s 样本拆 1069.1s（约 49 倍实时），日常先评估 `--no-packaging`/关 OCR 快速模式，开跑前报预计耗时。

### OpenMontage（能力补充库）
- 位置：`~/workspace/tools/OpenMontage/`（OpenMontageInc/OpenMontage，AGPLv3，仓库内 venv 隔离安装）。**代码保持独立目录自用，不并入对外分发的技能包/技能中心**（AGPL 源码开放义务）；方法可改写吸收。
- 实测（2026-12-22）：隔离安装 5分17.8秒零失败；零密钥 demo `animated-reel-20s` 渲染成功 1920×1080/30fps/21.056s（约 8 分钟一条，渲染偏慢）；.env 50 键全空、无付费密钥。
- **预算锁死**：`config.yaml` 已改 `mode: cap` + `total_usd: 0`，12 条流水线 `budget_default_usd` 全部压到 0。生成仍走豆干AI 自己的工具和额度账，不填任何 provider 密钥。
- 合并定位（只用新增能力，重复的不替换现有栈）：
  - **clip-factory**（beta，`pipeline_defs/clip-factory.yaml`）：长视频批量切 ranked 短切片，长录屏/直播切片时用；无独立 CLI，按其 executive-producer 技能编排。
  - **screen-demo synthetic 模式**：程序化合成终端演示，只作补充；产品演示默认仍用真实页面录屏（保留真实样子、文字清晰）。
  - **enhancement 抠背景**：代码在 `tools/enhancement/`，但 rembg 未装，**待装后才能用**，不宣称已可用；超分/人脸修复需 torch/GPU，本机不启用。
  - **治理方法吸收**：预算预估/上限、checkpoint 断点续跑、成片自检（ffprobe+抽帧+音频）在本技能流程里执行，不必整仓跑流水线。
- 冲突覆盖（豆干AI 规矩优先）：只过文案确认一关（不用它的多级批准门，publish 关删除、发布他自己发）；默认锁横版 1920×1080（不用竖版模板）；字幕默认关、逐条开；欧美素材库（Archive/NASA/Pexels 等）只当候选池、逐条经他确认、素材不重复用；research 阶段默认关（选题走选题雷达）；Piper 配音只作离线兜底，默认台湾妹子。

## 抠图选型（2026-12-22 巡查新增，未装前不宣称可用）

来源：Media Matte / Video Background Removal 技能页与 RVM 本地抠像指南（2026-12-22 查）https://skillmd.com/skills/damionrashford/media-matte 、https://mnemelabs.si/blog/remove-video-background-ai-local 。本机现状：OpenMontage enhancement 抠背景代码在、rembg 未装（见上节），装之前本节只是选型表：

- **静图抠人/物**：rembg（MIT，`isnet-general-use` 通用、`u2net_human_seg` 人像）逐帧跑静图可以；产品图另有 RMBG-2.0（Apache 2.0），注意 RMBG v1.4 是 CC-BY-NC 非商用，别下错版本。
- **视频抠人别逐帧 rembg**：逐帧独立抠像边缘会闪烁、臂与颈的闭合空洞会漏背景；动的人像用带时序记忆的 RVM（RobustVideoMatting，GPL-3.0，自用处理素材与分发软件是两回事，不并入分发包），CPU 能跑但慢，1080p 全身 downsample-ratio 约 0.4、肖像约 0.25（缩后帧落在 256–512px）。
- **绿幕素材走 ffmpeg chromakey**，不用 AI 抠像；快速预览可用 MediaPipe Selfie 分割（快、边缘一般）。
- 抠完先查 matte 再合成：抽帧看发丝边缘、闭合空洞、手持物是否被抠没，确认后再 overlay，不直接出成片。

## BGM 版权与卡点选曲（2026-12-23 巡查新增）

来源：免费商用 BGM 合规选曲整理（2026-12-05 发布，2026-12-23 查）https://www.ffbo.cn/news/zuo-shi-pin-zong-pa-bgm-qin-quan-bei-tou-su-na-xie-yin-le-ke-yi-mian-fei-shang-yong-wu-ban-quan-bgm.html 。用自己的话改写：

- **授权分三档再选曲**：CC0 不用署名最省心；CC BY 必须在描述/片尾署名，漏署名即违约；免版税≠免授权，广告/带货范围看条款。CC BY-NC 禁商用，宣传片一律不用。免费下载≠免费商用。
- **平台热歌别跨平台搬**：抖音/剪映曲库授权多限站内，搬到小红书/视频号或下载二剪可能超范围；多平台发的片子优先 bgm_fx 程序化床、Openverse CC0（sfx_search 查授权字段）或豆干AI 提供的音频，选曲时把授权类型记进发布包。
- **先定 BPM 再筛曲**：卡点/舞蹈/变装选 120–140 BPM 鼓点明确的，日常口播 90–110；一首片子 1–2 首曲封顶。选完先 beat_detect 出节拍表再排切点（已有流程），试听直接跳重拍/drop 段对齐画面切换点。
- 口播片 BGM 压到人声下约 15–20dB 并走 mix_voice 闪避，交付报实测响度（已有规矩，不变）。

## 逐词字幕高亮细节（2026-12-23 巡查新增）

来源：karaoke 字幕做法整理（2026-12-23 查）https://sablate.com/blog/word-by-word-karaoke-captions 。仅在豆干AI 点名要字幕时适用（默认无字幕规矩不变）：

- **高亮保持到下一词开始**，不要词说完就熄灭：停顿处高亮闪烁最显廉价；词窗口首尾相接覆盖整句，剪辑后也不易错位。text_fx karaoke 用 WhisperX 真实词时长时按此检查间隙。
- ASS 标签选型：`\k` 整词瞬间变色（抖音式利落）、`\kf` 左到右填充（歌词跟唱感）、`\ko` 只变描边；宣传/口播用 `\k`，跟唱/舞蹈歌词才用 `\kf`。
- 一行别塞整句长高亮：横版每行控制在一口气能读完的短语，关键词单独变色/放大，其余白字黑边；高亮色全片只用一种。

## 数字人/工具推广片舒服剪法（豆干AI 2026-12-23 人工版定版，自动使用）

来源：豆干AI 人工处理版《数字人美妆带货》25.56s/1280×720/-14.96 LUFS，他评价「这样剪辑是很舒服的」。以后同类小红书一号工具教程/数字人推广片默认按这套，不用他再逐句纠正：

1. **开头样片边播边旁白**：AI 样片先行播放（不冻帧、不静音展示），旁白压在样片上读钩子（如「给你三秒钟，你能看出这是AI吗？」），旁白这句单独 1.25 倍速、必须读全（合成后查尾音不被转场吃掉，段尾留约 0.2s 再切），花字同句挂顶部居中黄字黑边。
2. **停顿放原声卖货句**：旁白结束后停顿，播放样片原来音频，只留完整一句卖货话（约 3s，如「这支口红不挑人，素颜涂也自然」），其余 AI 音频删掉；切点落在词级时间戳的句界上（先 WhisperX 对轴找句界），不切半句。
3. **桥句直切网站**：「想知道怎么做的吗？」一句桥，直接切到网站教程画面，不加教程倒计时/点赞收藏层、不加过渡废话。
4. **教程段**：全片其余 1.1 倍速；章节花字顶部居中（01 一句话交代需求 / 美妆产品展示 / 02 新建数字人 / AI补充人设和音色 / 03 AI写脚本），无字幕只花字；录屏整页可见为底，关键 UI 处平滑推近/横移跟随鼠标（缓动不硬切放大），段间短淡化（约 0.2s）带轻微重影感，不硬切、不频繁放大。
5. **声音**：不留 BGM（他明确不要时连垫底律动也不加），旁白台湾妹子感情版，句间留呼吸停顿，响度约 -15 LUFS、峰值压到 0dB 以下，交付报实测时长/响度。
6. **总长**：样片钩子+原声句+桥句控制在约 5s 内进教程，教程删句缩句，总长压到 25–29s；文案太长先删句，不加速人声凑时长（开头钩子句 1.25 倍除外）。

## 录屏教程清晰度与单步重录（2026-12-25 巡查新增，来源 pireel.com 2026-12-24）

- **清晰度录前定，后期补不回**：录前把窗口/网页缩放调到字「有点太大」再录（真实像素细节多），剪辑推近只放大已有细节。推近上限先算：录屏宽 ÷ 成片宽（如录 3840、成片 1920，最多推 2 倍还清楚）；超上限就别推，改整页可见+高亮框。与豆干AI「整页可见、不频繁放大」不冲突：整页为底，关键点击才推，且不超清晰上限。
- **切点选鼠标静止或画面切换处**，避免鼠标瞬移露剪辑痕；加载/打字等待段可 2–4 倍压短，但点击那一下与点击结果保持原速（我们默认 1.1 倍口径不变，等待段单独加速）。
- **隐私遮挡随滚动拆段**：遮挡框固定在画面坐标，页面一滚就错位；滚动处拆开、每段单独对框，交付前逐帧扫滚动前后几帧（与既有余额条漏遮教训同口径）。
- **界面改版只重录一步**：窗口尺寸与网页缩放调回与原录一致，只录改版那步，首尾各停静止画面，盖到旧片段上剪成同长、照原推近参数重做，不整条重录。

## 转场花字粒子参考层自动调用（2026-12-28）
剪辑开工自动查 references/转场花字粒子参考层-2026-12-28.md：段间选转场、花字逐字、开头粒子渲染，交付报用了哪几项。来源MIT只读借鉴本地原创，Remotion授权慎商用。
