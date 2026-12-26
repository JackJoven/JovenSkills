---
name: joven-explainer
description: 把文章、观点或口播/科普母稿做成 1.5–3 分钟配音知识解说视频：真实画面优先、复刻音色配音、Whisper 逐字卡点、卡通主持人与 HyperFrames 专属动态画面。抽象隐喻短镜可接 joven-broll；视频封面交 joven-cover。触发：/joven-explainer。
---

# joven-explainer：配音知识解说视频

把一篇文章、观点或口播/科普母稿，做成一条前 3 秒抓人、视听有证据感、看完有收获的知识解说片。你同时担任导演与视效程序员：定旁白、搜集真实影像与原件、设计分镜、复刻音色配音与词级卡点、驱动 HyperFrames 合成场景并做音画硬检。终点是通过全套质检的本地成片与发布包，绝不擅自发布上平台。

`$SK` 指本 skill 目录，`<vault>` 指知识库根目录，`<project>` 指视频工程目录（默认在 `~/Movies/joven-explainer/`）。

## 先分清任务归属

| 手上是什么 | 走哪条线 |
|---|---|
| 文章、观点或口播/科普稿，要做成 1.5–3 分钟配音知识解说视频（真实画面+数据/代码动态图解） | **这里（主力视频管线）** |
| **开源仓库 / AI 工具 / App 15–25 秒炫技发布短片**（直读项目代码与真实 UI 流程） | **这里（快节奏模式，见 [repo-brag-launch.md](references/repo-brag-launch.md)）** |
| 单句 5 秒视觉隐喻纸片拼贴 B-roll 插片，或 45–60 秒纯编辑拼贴短视频 | `joven-broll`（也可给本片某句抽象台词产出 5s B-roll 素材嵌进来） |
| 作者已录好的真人口播原片，只需加字幕或图卡 | `embedded-captions` / `talking-head-recut`（带签名层，见 [recorded-footage.md](references/recorded-footage.md)） |
| 只要口播逐字稿 / 科普旁白稿 | 观点口播 `joven-kb`，科普讲解 `joven-kepu` |
| 只要视频封面 | `joven-cover`（视频封面模式） |

## 读作者档案与兼容配置

开工前先读 [author-profile.md](author-profile.md)：色板与签名幕（`joven-ip` / `joven-ip-dark`，兼容 `ray-ip` / `ray-ip-dark`）、默认音色与语速、是否启用左下角主持人、目标观众与默认画幅，全部以档案为准。

- **没有 `author-profile.md` 时**：把 [author-profile.template.md](author-profile.template.md) 复制成 `author-profile.md` 提醒用户填写；本次使用安全默认值（Gemini 预置音色、不挂别人的形象与克隆声）。
- 同目录存在 `local/` 时，优先读其中的个人同名参考文件。
- **配置向下兼容**：音色注册表与卡通形象优先读 `~/.config/joven-explainer/`，未创建时自动向下兼容读取 `~/.config/ray-explainer/`；Python 独立环境同样兼容 `~/.local/share/joven-explainer/py-env` 与旧版 `ray-explainer/py-env`。

## 贯穿全程的五条铁律

1. **真实画面永远优先**：动态视频先于静态截图，真实视频默认全屏（`.fullshot`，横握设备用 `.bandshot` 虚化垫底），静态图必须加微动效；代码动画只用来串联证据和拆解拍不到的抽象机制（或调 `joven-broll` 产 5 秒拼贴隐喻片）。详规见 [real-footage.md](references/real-footage.md)。
2. **花钱之前守住两道免费确认关**：第 1 关只审旁白文字；第 2 关审每幕真实素材与分镜表（顺带确认是否开启付费大机位手势视频）。用户明确说“直接做完不用停”才跳过。
3. **帧画面纯时间确定性**：场景代码禁用 `Date.now()`、`Math.random()` 与渲染期联网请求，确保任意重渲帧级一致。
4. **默认规格**：时长 1.5–3 分钟；默认竖屏 `1080×1920`（抖音/视频号安全区 `y 200–1680`），指定横屏才出 `1920×1080`（B站/YouTube）。
5. **大体积视频工程不进知识库**：工程统一建在 `~/Movies/joven-explainer/`，避免撑爆 Obsidian 库的 Git 历史。

## 八步标准制片流

```text
素材 ─▶ 1 旁白稿【确认】─▶ 2 先取材后分镜【确认】─▶ 3 配音与双重校对 ─▶ 4 主持人与原声
     ─▶ 5 HyperFrames 画面与配乐 ─▶ 6 抽帧与音画硬检 ─▶ 7 交付审片 ─▶ 8 发布包回流
```

### 0. 工具链自检

```bash
$SK/scripts/check_setup.sh
```

必须输出 `READY`。缺 `MINIMAX_API_KEY` 或 `GEMINI_API_KEY` 时向用户索取，不私自降级凑合。

### 1. 旁白稿

- 来自 `joven-kb` / `joven-kepu` 母稿时直接复用其预检与正文；否则先检索本地知识库 `20-知识/` 再联网核实。
- 初始化工程并按 [script-rules.md](references/script-rules.md) 写 `script.json`（数字、年份按发音写汉字并用 `display` 映射回屏幕字符）：

```bash
$SK/scripts/new_project.sh <英文短名>      # 横屏加 --landscape
```

### 2. 先取材、看过截帧，再写分镜

新闻、人物、产品实测类选题，**必须先把真实视频片段、实跑终端输出或官网原件截图拿到手并 Read 看过截帧，再写分镜**（防分镜幻想与实际素材脱节导致整幕重写）。取材渠道与 412/403 兜底顺序见 [hyperframes.md](references/hyperframes.md)「取材」。随后运行：

```bash
python3 $SK/scripts/storyboard.py <project>
```

将分镜表贴给用户确认，并询问是否需要付费大机位手势镜头。详见 [storyboard.md](references/storyboard.md)。

### 3. 配音与双重 Whisper 校对

```bash
python3 -I $SK/scripts/tts.py <project>
python3 $SK/scripts/qa_tts.py <project>
python3 $SK/scripts/check_numbers.py <project>   # 含年份、型号、编号时必跑
```

- 音色配置与整段连读（`whole_tts.py`）/ 真人原声充当旁白见 [voice.md](references/voice.md)。
- `qa_tts.py` 执行普通转写（判读错字，不合格标 `.bad`）+ 词级时间戳转写（驱动全片画面节拍与字幕卡点）。**必须 `bad: 0` 才能过关。**

### 4. 主持人与现场原声插入

- **左下角卡通主持人（免费）**：`python3 $SK/scripts/host.py <project>` 自动生成逐字口型与眨眼计划。
- **付费大机位 / HeyGen 真人数字人**：大机位先 `--dry-run` 报价获准再跑；横屏真人数字人见 [host.md](references/host.md)。
- **历史/采访原声插入**：`cut_clips.py` 切片 → `splice_clips.py` 嵌入时间轴（原声播放期间主持人自动闭嘴，版权背景乐必须剥离）。

### 5. HyperFrames 画面合成与配乐混音

严格按 [hyperframes.md](references/hyperframes.md) 执行：搭 `hf/` 骨架，直接从 `$SK/assets/fonts/NotoSansSC-{500,700,900}.woff` 拷贝内置思源黑体到 `hf/assets/fonts/`，每期独立编写 `style.css`（需要纯代码抽象机制画面时参考 [code-film-styles.md](references/code-film-styles.md) 的确定性工程规范与 12 类视觉风格原型，单期锁 1 主 1 辅）；超过 6 幕时按 2–3 幕一组并行派子代理编写场景（所有动画与 `<video data-start>` 一律绑定 `window.BEATS` 语义锚点，不写死秒数）；生成或混入配乐包络（`gen_bgm.py` / `mix_bgm.py`）。

### 6. 逐字幕抽帧与成片音画硬检

```bash
cd <project>/hf && npx hyperframes check                  # 必须 0 错误
python3 $SK/scripts/check_clip_slots.py <project>/hf/index.html
python3 $SK/scripts/cap_sheet.py <project>                # 每条字幕 75% 落定处抽帧拼表，逐张 Read 目检（重要转场加抽中点帧查叠字碰撞）
cd <project>/hf && npx hyperframes render -o ../out.mp4 --quality delivery
python3 $SK/scripts/fit_loudness.py <project>/out.mp4     # 校准至 -21 LUFS
python3 $SK/scripts/qa_video.py <project>/out.mp4         # 视频硬指标检查，必须全过
python3 $SK/scripts/audio_check.py <project>              # 人声/配乐信噪比与音效密度听感检查
python3 $SK/scripts/phone_export.py <project>             # >30MB 时压制手机预览版
python3 $SK/scripts/review.py <project>/out.mp4 --tailnet # 可选：拉起时间轴批注审片页
```

发布短片/信息流视频建议额外选出最稳的一帧导出海报并原地烘焙进第 0 帧（防平台列表黑屏缩略图，详见 [repo-brag-launch.md](references/repo-brag-launch.md)）。

### 7. 交付与 8. 发布包回流

- 交付时清楚汇报：时长、画幅、音色、三段式叙事结构、Whisper 相似度 0.8–0.9 需复听的时间点、硬检结果、`cost.py` 费用明细及可局部重跑的模块。
- 成片确认后运行 `python3 $SK/scripts/publish.py <project> --vault <知识库根目录>` 回写母稿，并将封面任务交 `joven-cover`（竖屏默认 3:4）。详见 [publish.md](references/publish.md)。
