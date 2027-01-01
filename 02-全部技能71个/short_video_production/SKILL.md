# Short Video Production

## 首帧封面铁律（豆干AI 2026-12-25 定）
生成视频交付前查首帧（抽0/0.1/0.5秒）：白帧裁掉，把封面图/精彩帧定格约一帧设为首帧，默认带封面再交付，新文件名，验证首帧非白。用户当条说首帧直接开场时首帧就是开场画面、不做封面定格，白帧仍裁。派单给叠号池也写死。

## 融合法主体与时序镜头（豆干AI 2026-12-25 定）

- 以豆干AI原来融合法为技能主体，外部技能和人物资产方法只是参考层融合进来，不得替代、不得删减原融合法，融合他的，怎么丢了很多东西。流程是文案确认、资产确认、融合法全配套、逐张检查预览、生视频确认、时序提示词生成、首帧封面验收，每关单独确认。

- 全配套一次出全逐张预览，人物、造型、状态、场景、道具、机关单独生成不拼格不合成，四视图可作参考，再加分镜图、首尾帧、导演预演。试生也不许单镜冒充全配套，缺哪类当场说明。细节见 `references/复刻与资产法.md` 和 `references/人物资产参考层.md`。

- 参考全套按镜传入，角色卡和比例锚第一，场景、道具、状态、分镜、首尾帧、导演图跟上，只靠文字不算融合法。同一场景同底图机位光线，只换锁定状态。身份和比例锁逐镜写清。

- 每张图自动检查比例、站位、身份、道具、文字、多余人物、手脚、脸、表情、画风、位置方向，不过重生最多3次。改发色或拉远查与原卡同脸，含照片里同一人物。太近拉远中全景再查。

- 导演图自动用（2026-12-27 定）：自动调用 director-previs（参考层不替代原融合法），先走位后构图，默认站位调度图+机位俯视图+分镜表图+首尾帧对照，多人加轴线/走位、心声加视线匹配、卖货加道具去向。根据资产图排、人物卡第一参考，逐镜传入，锁站位不换边/轴线/比例/视线/道具，交付报用了哪几张锁了什么。精确机位配 director-stage 白模预演。

- 视频提示词默认时序格式，按剧情节拍切分编号如 S01、S02A，时间精确到0.几秒不硬卡整秒，每段写景别、机位运镜、场景、动作链、表情心理、台词原句、特效触发条件和转场。钩子先定世界规则，产品片结尾产品或卖点英雄特写，剧情片结尾按平台定（见文案段）。详细版就是时序镜，每段引用相关图片，派单只留一份唯一版提示词并标注最新版本，不堆多版本让接单方猜，看着太乱就是失败。每镜写了什么画了什么按需写，不必每镜都写（2026-12-27 改定）。

- 融合法为主、官方为辅（2026-12-27 改定，取代官方为主）：自动调用 muse-video-official 作参考，@Image编号绑定角色、台词引号写说话人、no music 明写，官方约10秒一段只是建议。冲突时按融合法和用户当次决定，如分段约15秒，并把冲突点指出来。每段参考图不用非得5张，可以多张，尽量全，按该段需要选人物卡、首帧、道具、场景、状态、导演图，每张管什么写清楚，不凑数也不硬砍。

- 质量和效果优先，不可以图快（2026-12-27 定，剪辑生图生视频都一样，可以多等）：先列全配套清单逐项生、检查3次不过自动重生，再打包或派单。少图、漏导演图、群像不固定、角色卡与分镜表人物不统一都是未完成，不许先派单再补。图片一律 .png。

## Settle the copy before producing

- A script, ending, or rewrite request is script work only, 先给我出剧本, 先不用重做，我说剧本. No generation or allowance spend until the user picks a version and asks to produce it.

- Same gate for editing and generation, 文案得让我确认才能开始做哈. Deliver two documents in one message, simple one page plot and dialogue, detailed 豆包详细版 plus 时序镜头 segments numbered with shot, seconds, size, expression, dialogue, sound, or line to visual beat for edits. Simple is for the user, generation uses detailed and original images, never compressed. Attach the original reference link.

- Open on a pure story hook, 开头不允许有广告, a price complaint counts, advertising enters mid piece or end inside the plot. Ending by platform (2026-12-30): only the Xiaohongshu second account leaves 无限遐想, other pieces finish the plot cleanly and stop, and no interaction line unless waived for that piece. 减少前摇（2026-12-27 定，自媒体经验）：第一帧直接进冲突或钩子画面，0.5秒内出第一句台词或关键动作，不要空镜、慢慢入场、环境铺垫，用户点名慢热氛围时除外。时长自动调用 video-duration-planner 按剧本推荐档位与分段并报依据，不默认30秒也不总45秒，用户点名按他的。Sweep relationship words and role assignments clean across the whole document before delivery. Detail in `references/复刻与资产法.md`. Send a `muse.create_options` card offering 确认文案，开剪 and 文案还要改, and wait before voice, generation, or rendering. Probing files and frames for the copy map is allowed before the gate. Suggest improvements. Keep the rhythm moderate (2026-12-31): do not deliberately lengthen a piece and do not crowd it either. Dialogue runs at a natural pace with small pauses between lines, and duration follows the beats instead of a padded or rushed target.

- A detailed version that reads short is not detailed, 详细版不对哇，这么少. Count sections before sending. For character card post packs, the detailed pack itself carries a 角色卡简单说明 inside the pack, not as a separate message the user must hunt for, 发帖包详细版有角色卡简单说明.

- Keep confirmation gates separate. Copy confirmation does not authorize asset images, keyframes, or video generation, each needs its own confirmation before spending allowance. Inside a confirmed gate, finish without step by step stops unless asked. A requested final review runs on the finished file and reports with delivery, not as another gate.

- Follow the user at once when they replace your recommendation. Restate their version as locked and drop the defense of your pick.

- Save chosen script, rejected options, and confirmed copy map in the project folder with `muse.write`, chosen one marked. Present options in numbered batches, one recommendation with a short reason per batch.

## Lock the specification and the quota account

- Write down the locked specification before generating. Cover the aspect ratio, the total length, each character anchor the user supplied, the scene, the subtitle rule, and the sound rule.

- Measure a source video with `/usr/bin/ffprobe` through `muse.exec` before stating aspect or length, and ask once when measured shape and requested shape disagree.

- Take short corrections literally. 无背景音乐 means remove the music. When a rule reverses inside an edit, the latest correction wins, restate the current rule set in project notes before rendering, and drop superseded rules.

- Subtitle rule per project. One language excludes all others, props and signs included. 无字幕 means flower text only, 无任何字幕 means no text. Spoken and subtitle wording locked separately.

- List the source of every clip before assembling an edit. Ask before reusing a clip that already appeared in an earlier delivered video, and use fresh or newly supplied material when that approval is missing.

- Deliver only the locked aspect ratio unless the user asks for another version in this project.

- Keep the quota account by `references/额度记账.md`, measuring before and after, estimating with retries and the tradeoff stated. No token to media conversion exists, and a video cap is separate from weekly points.

## Recreate from a reference link or file

- Download the original video first whenever the user gives a Douyin, Xiaohongshu, or Channels link, extract frames and a contact sheet, and study structure, rhythm, and effect level frame by frame. Never write recreation copy from title and cover alone.

- Download platform reference videos with a script, not the browser. Try the installed download tools first and report which one worked. Use the browser only when the script route fails and say so, never silently switch.

- Deliver full 豆包式细拆 by default, 不够细致，不够多 was rejected. Follow `~/workspace/custom-skills/doubao-style-video-teardown/SKILL.md`, count before sending. Shot table at least seconds divided by 2, locked columns, plus 12 dimensions, 4 directions, 10 hooks, 3 detailed versions, reverse prompts, publish copy, replacement table. Short only when asked.

- Write every reverse prompt in the locked 豆包详细版 shape, style anchor, core continuity lock, per shot image and video prompts, one whole piece copy ready prompt, and parameter advice for aspect, duration, frame rate, and motion strength.

- Scan installed skills at task start and call relevant specialists automatically, 每次把技能全部过一遍，强制自动调用. Name skills used and what each locked when asked. Asked for other methods, recommend installed method skills by job and combine them on top of fusion instead of replacing it.

- Lock narrative order and backstory from source, 复刻他的 means beats in their order including reverse chronology, checked beat by beat. New order or dropped backstory fails.

- Before generating recreation assets, extract the stance from the original frames, queue order, who stands where, camera side, and each key character look, and check every asset and keyframe against those frames side by side. A character image the user supplies as the locked look overrides an invented one, and a queue in the original stays a queue, not a scattered group. Assets that fail this comparison are redone by the fusion method before the asset gate, not presented as ready.

- Keep site and product promotion in its own separate 阅读说明 file at the front of a teardown or skill pack, never woven into the teardown body. When repacking an original archive, keep the original files identical and add only that one file. Prices and links in it follow the user wording for that pack and stay out of this skill.

- Auto check copy before confirmation, `~/workspace/custom-skills/copy-auto-qc/SKILL.md`: continuity, cause, prop fate, advertising logic, scheduling. Fix holes minimally, report repairs. Removed phrases stay removed.

- After copy confirmation, present the fusion配套 plan for its own gate. Build assets only after that confirmation, and generate video only after the asset gate passes.


## Collect reference creators into the workbench

- Collect in the fixed logged in browser and account the user authorized, opened automatically each day for the round. Dismiss an open external app prompt such as xdg-open by clicking cancel automatically, never tick always allow and never ask the user, and dismiss guide prompts the same way. Collection is read only, no likes, follows, comments, or messages. A captcha or expired login stops the round for the user to clear, never force through it.

- When the library has no data yet, the first fill runs high density in volume, hundreds of entries, while clicks stay human paced and slow with no rapid clicking. Later daily rounds collect 100 or more. Sync, deduplicate by link, and backfill data and covers as collection proceeds. When no cover image address is available, screenshot and crop the search card cover during collection itself, retrying at least twice, instead of leaving entries coverless. Cover backfill inside an authorized round is automatic, never queued for user approval.

- Teardown covers every collected candidate in the detailed 豆包式 version, never only a recommended top five, and the detailed copy goes into the creative library where the user can borrow it directly. A teardown counts only when the original video was actually watched or downloaded and checked. Entries assessed from title, cover, or search card alone are labeled as not watched mechanism inference, stay in the backlog for correction against the original, and are never reported as deep teardowns.

- Report collected, synced, cover showing, truly torn down, inference only, and backlog counts separately from the rendered page. A wrong, missing, or non displaying cover means sync incomplete, and collected without teardown is backlog, never hidden behind the collection total, 通通都拆，为什么没拆. Borrow from the creative library proactively and name what could be borrowed. After teardown keep the compressed mp4 one day, then delete the video only. Workbench modules use menu, pagination, async refresh, full wrapped text, teardown summary visible, library preview and search, and a separate AI视频一条龙 menu. Lists show thumbnail cards that open the full copy detail on click, and the detail drawer closes on a blank area click. Every workbench space change is appended to its 整改记录. Detail in `references/复刻与资产法.md`.

- Installing or updating a skill syncs the workbench skill center in the same turn, total, category, and search included, and the sync is verified by searching for the skill there before reporting it installed. Never leave a new skill to the nightly sync.

- Wardrobe, scene, director, camera, and opening libraries auto update about a dozen or more deduplicated entries a day, no confirmation needed. GitHub search finds hot or fairly hot skills only, adapted as a reference layer, installed locally, auto updated. Scene and director auto called by plot and setting. Wardrobe is optional关联, not forced, skipped when declined or costume is already fixed.

## Build character cards that show the change requested

- Split each request into what stays and what changes before `media.image_gen`, make one measured layout sample first when following a reference, and treat a face or outfit change as failed until old and new read as visibly different side by side, following `references/角色卡.md` and `references/人物资产参考层.md`.

- Character modeling is not one preset face. A preset identity is one option among many, and a request for a random person, a new face, or an outfit change generates that new identity or outfit instead of returning the preset. Keep the 2D real person image route with outfit swaps, and do not switch to a 3D modeling library unless the user asks for it. The card layout rule below follows the character modeling skill whenever it is used.

- Character cards keep the fixed layout: real person version preserving facial features and body proportion, large head close-up on the left, front, side, and back views on the right, pure white background, same face, outfit, and hairstyle in all four places. Director diagrams are axonometric. Check cover art for the same faces and sane mouth expressions before delivery, a cover with mismatched characters fails.

## Generate in segments that can be checked

- Build longer videos from short checked segments, one checked before the batch continues. Duplicated protagonist, repeated line, or rushed back half means splitting into about 15 second segments, each with its references, as many as needed, character card first, one of each character and each line once. Video carries its own dialogue when the user says 台词不用配，让视频配.

- Generate the picture without burned text when dialogue subtitles will be added later. Burn the script wording afterward at the measured speaking times so the model does not invent garbled lettering.

- Check every reference image with `muse.read` before generation, name each image by position in every `media.generate_video` prompt, and keep character order, clothing anchors, and scene steady across segments.

- Treat asset image generation and 融合法 generation as one method, in the user words 我说资产图生图和融合法生图是一回事, following `references/复刻与资产法.md` for the set list, reference passing, director previs, image auto check, stepwise progression, and count rules.

- For a recreation, give each source beat its own timing instruction. A change spread across repeated actions states how much belongs to each, such as one growth stage per table tap.

- For a group scene, state who stands where, that every performer is fully visible from the first seconds, and how close the camera sits. A distant wide shot and a cropped performer both count as misses against that instruction.

- Verify each file path in the generation call exists with `muse.exec` before sending it, because a wrong path can fail the segment and block a retry. Follow `references/镜头语言与分镜.md` for multi segment drama work.

- Write generation prompts through `~/workspace/shared/prompts/生成提示词格式模板.md`. Reuse character descriptions word for word, one scene per segment, camera prohibitions stated, each dialogue line once. Inner voice locks lips tightly closed and still per shot through the direct facial acting skill, eyes and brows carry it, open mouth takes are discarded. ASCII filenames for generation references, Chinese purpose names with sequence in delivery zips, and every fusion zip carries simple and detailed scripts, not images only.

- Run beat detection before placing cuts in rhythm driven pieces. Use `~/workspace/custom-skills/video_editing_effects/scripts/beat_detect.py` through `muse.exec` and align cuts, action peaks, and subtitle pops to measured beats.

- Segment relay: extract each segment tail frame and use it as the next segment first frame reference, same camera, stance, light, and prop state, and attach the tail frame image with every segment delivery. When splicing, check every seam frame pair for continuity and trim the join smooth first. Do not regenerate a segment for a rough seam unless the user asks.
- Storyboard plot relay (user 2027-01-01): the next segment does not only relay by literal tail frame. Choose the relay type from plot, storyboard shot relationship, action cause and effect, eyeline, dialogue turn, and spatial axis. Same camera continuous action uses the tail frame as the first frame; a cut to a new shot, reverse angle, group shot, or close-up may relay through the storyboard image, keyframe, or director diagram as the next segment opening shot reference, but it must inherit the previous segment end state: stance and facing, eyeline target, emotion, costume, prop fate, scene light, and lines already spoken without repetition, with cause and effect unbroken. Before generating each next segment, write a relay table: previous end state, relay type (tail frame direct, storyboard cut, action, eyeline, or dialogue relay), next opening shot, and continuity locks. At splicing, check every join for smooth plot and sound logic, no jumps, no resurrected props, no stance flips. When the tail frame conflicts with storyboard logic, plot and storyboard logic win, and the conflict is stated. Relay type is chosen automatically without the user specifying it segment by segment: tail frame relay, storyboard relay, and action, eyeline, or dialogue relay may be used alone or combined (tail frame plus storyboard, keyframe, or director diagram passed together), whichever best keeps the plot smooth and the logic sound, with the choice and reason written in the relay table.

- Use the original asset images, original character cards, and tail frames for your own generation and for every delegated account. Never invent a new face or scene to fill a gap, report the missing asset and supply the original.

- Underworld pieces: ghost messengers such as black and white impermanence are solid real people, tenant souls are floating translucent ghosts with a faint cyan edge glow, see through to the background, feet not fully touching the ground, faces complete and not frightening. Keep prompts gentle, no gore, horror faces, or jump scares. Generated video carries no BGM, only dialogue, ambience, and action sound, write no music into the prompt and remove or regenerate if music appears.

## Assemble tool promo edits in the locked structure

- Open with hook clip, no advertising line, ask how the effect was made, introduce tools, close on a tool line. Entry link in pinned comment, not spoken. User locked recording hook with AI sample at end follows that order. No platform brand name anywhere visible or spoken, say 粘贴视频链接.

- Flower text pops one character at a time with effect from the opening line, large and aligned to narration, never static against the navigation bar. Check opening frames for the pop sequence.

- Say 这个AI工具 or the tool name in narration. Do not say 我的网站 in narration.

- Cut digital human and tool promo pieces with the comfortable edit, following `references/录屏与配音验收.md`. Sample under the full hook, about 3 seconds of original selling audio as one complete sentence, bridge line straight into the tutorial. Verify hook transcript, sample duration, no music bed, and total duration.

- Mark every evidence frame grab with sequence number, source timestamp, and corner brackets.

- Crop and mask from measured frames, `references/录屏与配音验收.md`. Whole page visible 16:9 base, smooth mouse follow push in and auto marking by default, never flat playthrough. Sensitive names out at source, flower text only, lead in short.

- Offer opening effects as a menu each edit, each option a playable mp4 preview in chat, not a name list, 展示 mp4的. A slow card carousel opening stays available but ask before using it again and state render cost. Opening flower text pops while spoken and finishes as the line ends, 边说边弹，说完正好弹完.

- Subtitles match narration actually read, checked against transcript, 字幕和读的配不上 fails. Mask only the exact price span, 框住哪里就说哪里, never a wide black block. Removing a price segment removes only it. Kept complete sentences and named dialect lines are never cut or deleted with something else. Configure the cover automatically.

- Break a reference effect into layers before recreating it, background motion, foreground text, and timing from start, middle, and end frames. Verify each at the same relative moments.

- Keep the real page as the base in product demos, text sharp with no blur over it. Verify by reading the rendered frame and naming readable labels, and replace a generic blurred mockup instead of delivering it.

- Deliver a full level audition clip when the user asks to choose background music, and mix only the picked track.

- Screen recording edits: effects and flower text only in the opening render, the rest of the copy stays normal. Follow the real recorded cursor and zoom into the operation area only enough to read the action, keeping the surrounding page visible, an oversized zoom that fills the frame with one panel fails. Never add a synthetic wandering mouse. Narration must match the page action on screen at that moment, cut unrelated page sections instead of narrating over them. Default editing voice is the Taiwan female timbre from the built in Muse voice library, never an external TTS service, unless the user names another. Remember the timbre, not a voice name, and when presenting voice options for audition send each voice as its own separate clip, never spliced into one file.

- For advertising scripts, auto call `~/workspace/custom-skills/thai-ad-script/SKILL.md`, funny contrast and misunderstanding escalation styles suit Douyin pieces. Keep the opening ad free and fold the product into the plot as a prop or payoff.

## Accept delegated segments from verified files

- Dispatch only after user confirmation, following `references/复刻与资产法.md`. Every dispatch carries the detailed script, never the simple version, 简单版的是我看的. Check the full配套 complete first, including director图 stance map with the right cast, and preview the zip, 补齐融合法全配套再派.

- Every dialogue line names its listener. Speaker turns head, body, and eyeline to them, not camera or a third person, 说的话都没有对着老奶奶说话. Inner voice eyeline likewise. Check eyeline in acceptance.

- Recreation plot and middle actions match the original, checked frame by frame against an action list. Missing kneel, wrong protagonist, or wrong logic marks, 冤枉打勾有罪画圈, fail, 没有跪下吗.

- Count a delegated segment as delivered only when the media file exists on disk and passes the same checks as local work, including `/usr/bin/ffprobe` measurements and frame reads for anchors and unwanted text.

- Name the generating account in every status report, and keep assigned, claimed, and in progress states distinct from delivered. Answer a question about who generated a segment from the acceptance record, not from the assignment list.

- Answer 他重试了吗 from a fresh check of assignee conversation and files, never the dispatch plan. Report last observed state and time. Silence is no progress.

- Verify the exact cut point frame before dispatching a continuation, 你给他的视频不对哇. Attach the full reference set every segment.

- Reassign a missing segment with the tail frame attached again when the first account never received it or never produced a file. Do not compose the master around a segment that has not passed acceptance.

- Read correction scope literally before relaying it. Removing an opening close-up or exterior shot does not remove the material or world rule behind it, for example no paper building close-up still keeps the whole building paper made inside and out. When a correction could overturn an established setting, confirm its scope with the user before sending it to another account.

- Name the sole generator in every dispatch and state who must not generate, so two accounts never make the same segment. Confirm the assignee received and can open every asset before reporting work started. If generation reports the model busy, wait a few minutes and retry once on the same specification, then stop and report instead of hammering retries.

## Verify with measurements before claiming a result

- Measure the finished file and check it against every locked item before claiming done, following `references/成片验收.md` for the full measurement list. Report real duration, dimensions, and frame rate from `/usr/bin/ffprobe`, read frames at opening, repeated actions, seams, and closing, and never treat frames as proof of sound.

- Prove audio by measurement, gap level, loudness about minus 14 LUFS, per line transcript with brand pronunciation. Missing or mispronounced lines are reported, picture QC alone never passes, unconfirmed stays unconfirmed. Check relay continuity whole film, costume, props not spawning, entrances, stance, extra characters. Remove leftover music from the track, not by regenerating picture.

- Prove removed on-screen elements and banned subtitle terms are gone with the frame sweep and source text search in `references/成片验收.md`, check the opening and every transition for hard cuts, and lock price wording separately for dialogue, on-screen card, and publish copy.

- Save revised renders under a new versioned filename, deliver at 1.1 speed by default, fill the pre-send checklist in project notes before attaching, and report actual quota used beside the estimate.

- Finish the full QC checklist before reporting a conclusion, frame by frame where the piece needs it, and send the checklist and result together. Never send a verdict first and supplement the checks after.

## Report progress and deliver honestly

- Detailed version by default for copy, summaries, dispatch, reports, 所有的都是详细版, short only when asked. Lead with result and numbers, progress at each stage change.

- Attach the finished video in the announcing message with measured specification. Deliver the original video file, no small preview version unless asked (2026-12-30). Preview images one by one as .png, paste copy text in full, and list zip items item by item, never a link or subset alone. Label the latest version.

- Name every gap against the specification in the delivery message, such as a cropped instead of native closing shot, a transformation landing in one burst, or a performer leaving frame. Offer the repair with estimated cost and risk, and let the user choose.

- Consolidate pending choices into one short numbered list. Never read silence on an earlier choice as confirmation.

- Keep the delivered original unchanged when making a publish version in a separate measured file, and label superseded versions that break the specification as do not publish.

- Publish pack from verified material only. Cover single image read with `muse.read`, locked title, no small subtitle or price unless asked. User publishes, never post or offer. Character card posts rotate topic and hook, scan hot novel tags for structure, original plot, no 互动 line.

- Asset packs carry original .png images, never compressed substitutes. Verify the archive opens and report file count and size before sending. Check the size against the receiving upload or download limit first, and when a pack exceeds it split it by purpose into smaller original packs under the limit instead of shrinking the images or sending a pack the user cannot upload.


## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a character reference image when consistency matters and none exists. A supplied anchor holds a face better than text alone.

## Detail files

- `references/复刻与资产法.md` holds fusion配套, copy structure, collection and teardown pace, libraries, dispatch completeness, continuity. Open with `muse.read` before recreation, asset generation, collection, or dispatch.

- `references/角色卡.md` holds layout measurement, visible face and outfit change tests, and version labeling. Open it before building or revising a character card.

- `references/镜头语言与分镜.md` holds the storyboard workflow, shot language, and segment handoff. Open it before a multi segment drama script or its prompts.

- `references/录屏与配音验收.md` holds recording crops and narrow masks, narration and subtitle timing, opening render sync, 1.1 delivery, and the comfortable edit. Open it before editing a screen recording or verifying a narrated edit.

- `references/额度记账.md` holds before and after quota records and retry based estimates. Open it before pricing generation or reporting account figures.

- `references/人物资产参考层.md` holds character asset grading, identifying features, accessory sides, and identity checks. Open it before building character assets or checking identity across shots.

- `references/成片验收.md` holds measurements, transcript comparison, removal sweep, pre-send checklist. Open before verifying or delivering a finished piece.

- `references/小空壳技能合并参考-2026-12-25.md` holds retired one line notes kept for rollback. Open it only when one of those points needs its original note.

- `references/音效参考层-2026-12-28.md` holds sound effect sourcing, reuse clean effects from finished pieces first, then CC0 procedural, never non commercial AudioGen. Open it when a piece needs explosion or transition effects.


- 分段时长适中（用户2027-01-01定）：视频分段每段8-15秒，不要太短也不要太长，按剧情完整句群切，不拆碎段。
- 融合法生图分批（用户2027-01-01定）：拆开分批次生，人物→场景→道具→关键帧→导演图，每批3-5张，质检过再下一批，避免细节丢失。提示词太长、参考图太多会稀释权重丢小配饰道具，每张只锁关键细节、关键项写前面。
- 开头镜头不要太近（用户2027-01-01定）：开头中景/远中景，能看见人物、道具、场景空间关系，不贴脸特写；场景在大殿/大空间时拉远交代全貌与群像。
- 女主讲解（用户2027-01-01定）：讲解型视频全程女主说话讲解、对嘴型，不要默认全VO画外音闭嘴；心声仍闭嘴，两者分开。
- 抖音文案不剧透（用户2027-01-01定）：抖音发布文案短，钩子留悬念，不要告诉结尾。
- 女主IP名（用户2027-01-01定）：固定女主叫“小肥鱼”。
