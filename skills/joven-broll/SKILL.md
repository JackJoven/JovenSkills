---
name: joven-broll
description: 把口播金句或短视频选题做成编辑隐喻定格拼贴视频：单句 5 秒 B-roll 插片（可嵌入真人口播或 joven-explainer），或 45–60 秒带旁白字幕的 Vox 风拼贴讲解短视频。视频封面交 joven-cover。触发：/joven-broll。
---

# joven-broll：编辑隐喻拼贴 B-roll 与拼贴短视频

把一句抽象口播或一个短视频选题压成锋利的视觉隐喻（sharp visual idea），再做成**从纯色空场逐件滑入组装的半调纸片定格拼贴视频**。既能产 **5 秒无声 B-roll 插片**（喂给真人口播剪辑或 `joven-explainer` 的抽象概念幕），也能直接产 **45–60 秒带变速旁白与安全区字幕的完整竖屏拼贴短视频**。

去品牌化准则：画面严禁出现第三方 Logo、水印或模仿在世艺术家的签名；“Vox 风”统一转译为可精确描述的编辑拼贴工艺（黑白半调网点照片切件、局部彩色卡纸、奶油白裁切描边 keyline、纸张纤维底色与柔和投影）。

`$SK` 指本 skill 目录。

## 三道成本递增闸门（默认工作流）

1. **Gate 1（0 成本）**：提炼视觉隐喻与组装顺序（关键物件 ≤4 组），停下等用户确认。
2. **Gate 2（低成本）**：生成最终完成态静帧（禁一切文字防 AI 假字，批量用首张过审图做 `--style-ref` 风格锚），生成编号 contact sheet 等用户确认。
3. **Gate 3（高成本）**：从成图实测采样底色生成纯色空首帧（防首尾跳色），分发首尾帧组装视频生成（Gemini Omni / fal 可灵 O3 / Seedance 2.0，或刚体滑入镜头改走 HyperFrames 零成本确定性动画），并跑客观评分 QA。

> 用户明确说“直接跑完不用停”时可连续自动过三关，但 `gate2-qa.md` 与 `gate3-qa.md` 必须照常落盘记录成本账。

## 环境自检与坑位防护

每次触发先运行：

```bash
bash $SK/scripts/check_setup.sh
```

- **环境变量快照坑**：用户刚把 `GEMINI_API_KEY` 或 `FAL_KEY` 写进 `~/.zshrc` 时，批处理 bash 脚本严禁 `set -e` + `source ~/.zshrc`（zsh 语法会让 bash 静默退出），应精准提取：`export GEMINI_API_KEY=$(grep -o 'GEMINI_API_KEY="[^"]*"' ~/.zshrc | cut -d'"' -f2)`。
- **macOS SSL 证书坑**：`generate_video.py` 已内置 `certifi` 自动接线；venv 内装包若遇证书错误加 `SSL_CERT_FILE=$(venv/bin/python -m certifi)`。

## 模型与降本纪律

- **静帧**：`gemini-3-pro-image`（质量档）或 `gemini-3.1-flash-image`（低成本试水档）。
- **视频（首尾帧插值）**：默认 Google `gemini-omni-flash-preview`；也可在 `video-jobs.json` 设 `"provider": "fal"` 切换 `kling-o3-standard` / `kling-o3-pro` / `seedance-2.0` / `seedance-2.0-fast`（仅允许显式支持尾帧的模型，拒绝静默退化为单图生视频）。
- **旁白**：`gemini-3.1-flash-tts-preview`（`scripts/generate_tts.py`）。
- **铁律**：重跑永远带 `--resume`（已存在且 `ffprobe` 校验通过的成片自动跳过，**严禁整批重跑烧钱**）；每次运行自动记账至 `cost-ledger.jsonl`。8 beat 短片中刚体滑入/堆叠类 beat 优先标 `"route": "hyperframes"`（详见 [references/flow-runbook.md](references/flow-runbook.md)），整片成本可从 ~$3.5 压至 ~$1。

## 视觉语法与色彩语义

- **极简克制**：每条只讲 1 个视觉关系，**纸片大组 ≤4 组**（超过 4 组或穿插缠绕会导致视频模型重排构图），保留 ≥40% 干净色场负空间。
- **彻底禁字**：AI 生图 prompt 必须写死 `no typography, no letters, no numerals, no logos, no UI`；便签/书页类物件强制追加 `carrying only abstract wavy squiggle doodle lines — absolutely no letters or words`。需要画内中文大标题时，只用 `scripts/render_headline.py` 确定性渲染剪纸卡纸字！
- **底色情绪字典**：
  - 焦橙 / 锈红：时间消耗、焦虑、紧迫冲突
  - 芥末黄：警示、工具误区、经验漏失
  - 墨绿 / 深青：认知升级、方法机制、自动协同
  - 深紫：系统沉淀、长期复利、底层规范

---

## 模式一：单句 / 批量 5 秒 B-roll 插片

1. **Gate 1 隐喻表**：交付每句的核心意思 / 情绪 / 一句话视觉命题 / ≤4 组物件 / 底色与点色 / 逐件滑入顺序。
2. **Gate 2 静帧生成**：
   ```bash
   ~/hyperframes-projects/.omni-venv/bin/python $SK/scripts/generate_image.py \
     --prompt-file <item>/imagegen-prompt.txt \
     --output <item>/frames/last-frame-original.png --aspect-ratio 9:16 \
     [--style-ref <首张过审静帧.png>]
   ```
   目检无假字、无 3D 塑料感、留白充足后出 contact sheet 过审。
3. **Gate 3 实测底色首尾帧 + 视频并发分发 + 客观分 QA**：
   ```bash
   bash $SK/scripts/prepare_frames.sh <item-dir> [采样坐标x:y]
   ~/hyperframes-projects/.omni-venv/bin/python $SK/scripts/video_dispatch.py \
     --batch <project>/video-jobs.json --concurrency 3 --resume
   bash $SK/scripts/qa_video.sh <成片.mp4> <确认静帧.png> [输出目录] [bg-hex]
   ```
   校验 `qa_score.py` 首帧纯净度（≥0.97）与尾帧还原度（≥0.90），输出 9:16、5 秒、零音轨无声 MP4（可直接拖进剪映或 `joven-explainer`）。批量项目跑 `overview.py --project <dir>` 出三张总览图。

---

## 模式二：45–60 秒完整拼贴讲解短视频

可独立承接一个选题，也可直接承接 `joven-kb` / `joven-kepu` 的母稿或 `joven-writer` 的核心判断：

1. **Beat Map 与叙事弧（`beats.json` 唯一事实源，schema 见 [beats-manifest.md](references/beats-manifest.md)）**：
   - 从 [narrative-arcs.md](references/narrative-arcs.md) 的 **14 条自媒体叙事弧**（观点 `opinion`、痛点营销 `pas`/`aida`、辟谣科普 `myth_buster`、时间线 `timeline`、人物起源 `origin` 等）选定结构，拆成 8–10 个 beat（每 beat 20–30 字口播 + 1 个隐喻，相邻 beat 必须换底色形成情绪推进）。
   - **Gate 1.5 主题 Bake-off**：从 [theme-presets.md](references/theme-presets.md) 挑 2–4 套预设对同一 beat 试渲，用户挑中一套锁死全片风格锚。
   - 每个 beat 标注 `"route": "hyperframes"`（刚体滑入/卡位）或 `"video-model"`（迸裂/穿透/有机形变）。
2. **角色分级变速旁白**：并行跑 `generate_tts.py` 后，不在 TTS prompt 里调语速，而由拼装器按 beat 角色执行 `ffmpeg atempo` + 尾部停顿（钩子 `1.04 / 0.35s`、过渡说明 `1.09 / 0.35s`、金句判断 `1.05 / 0.50s`、收尾反问 `1.02 / 0.85s`——重要的话慢且留停顿，过渡的话快）。
3. **竖屏安全区圆角字幕**：`render_caption.py`（Pillow + 苹方两行制，落位 `y ≤ 1680`，避开抖音/视频号底部文案遮挡，不依赖 ffmpeg drawtext）。
4. **一键零重生成拼装**：
   ```bash
   python3 $SK/scripts/assemble.py --project <dir>
   ```
   自动实测旁白时长、补 `tpad` 尾帧定格、叠字幕与画内剪纸大字、做 `volumedetect` 峰值核查（-1~-2 dB）并输出 `assembly/assemble-report.json`。调优节奏只需改 `beats.json` 重拼，零 API 额外花费。成片封面需要真人或平台大字封面时转交 `joven-cover`。
