---
name: joven-cover
description: 给定稿长文或自媒体视频制作高点击率中文封面：文章封面按公众号、X、5:2 X Article 各自比例直出；视频封面支持真人照片配大标题（默认 3:4，可出 9:16 竖屏与 16:9 横屏），支持局部无损改字换人。触发：/joven-cover。
---

# joven-cover：自媒体图文封面与视频封面

把一篇定稿长文或一条视频成片压成信息流里 0.5 秒就能抓眼球的封面。由生图模型按目标平台比例**一次性直出画面与中文标题**（绝不先画无字底图再贴呆板字，也绝不把同一张图硬裁硬拉到别的尺寸）。终点是通过逐字与缩略图验收的本地成品；上传草稿箱交 `joven-wechat` / `joven-x-article`。

`$SK` 指本 skill 目录，`<vault>` 指知识库根目录，`<p>` 指平台代号。

## 先分清做图文封面还是视频封面

| 封面类型 | 平台代号与画幅 | 吸睛核心 | 执行路径 |
|---|---|---|---|
| **文章封面** | 公众号 `wechat`、普通 X `x`、长文 `x-article`（5:2） | 锋利视觉隐喻 + 三层递进文案 | 走下方「文章封面四步」→「生成、验收、交付」 |
| **视频封面** | 视频号/小红书 `xhs`（3:4 默认）、抖音竖屏 `vertical`（9:16）、B站/YouTube `landscape`（16:9） | 真人情绪表情 + 超大反差标题 | 按 [video-cover.md](references/video-cover.md) 选照片、写大字与风格提示词 →「生成、验收、交付」 |
| **改已有封面** | 保持已认可构图做微调 | 局部编辑 / 无损换照片 / 擦除副标题 | 直接走下方「无损修改」 |

图文封面与视频封面的文案层级、构图安全区完全不同，严禁混用规则。

## 读作者档案

开工前读 [author-profile.md](author-profile.md)：个人品牌色、禁用色相、真人出镜照片路径与授权范围、默认风格与先审文案还是直接出图，全部以档案为准。

- **没有 `author-profile.md` 时**：把 [author-profile.template.md](author-profile.template.md) 复制成 `author-profile.md` 提示用户填写；本次按内容语意选色，未经用户当轮提供并同意绝不使用任何真人照片。
- 同目录有 `local/` 时，优先读其中的个人同名参考文件。

## 文章封面四步

1. **读透全文与核心冲突**：必须读完整定稿与成稿包（一句话判断、核心冲突、传播金句），不看正文只看标题不准开工；文章核心判断未定稿时退回 `joven-writer`。
2. **写三层不重复文案（[cover-copy.md](references/cover-copy.md)）**：主标题（2–8 字砸判断）+ 副标题（补主标题没说的反差/机制）+ 小字（硬数据或栏目锚点）。准备 1 组主推 + 1–2 组备选。
3. **选定单一 Punk 视觉风格（[styles.md](references/styles.md)）**：一期只锁一种风格（内置 `assets/punk/` MIT 风格库）。
4. **按平台单独写完整蓝图提示词**：读所选风格的 `META.md`、`STYLE.md` 与 `cover-prompt-blueprint.md`，结合 [platform-output.md](references/platform-output.md) 的像素尺寸与安全区，分别写入 `<封面目录>/prompts/<p>.md`。不贴原文，不写“xx style”空话，只写具体材质、空间、配色与逐字中文。

## 生成、验收与交付

### 并行生成

封面默认落盘 `<vault>/60-素材/10-图片/10-封面/<YYYY-MM-DD-主题>/`（兼容 `.joven-obsidian.json` 与 `.ray-obsidian.json`；无知识库时落当前工作区）：

```bash
python3 $SK/scripts/gen_cover.py <封面目录> --platforms wechat,x,x-article
```

- `--backend api`（默认）：读 `OPENAI_API_KEY` 直调图像接口，约 30–50 秒/张。
- `--backend codex`：无 API Key 或特殊比例时走已登录 Codex CLI 图像生成。
- 脚本自动校验返回比例，等比导出 `<p>-cover.png` 与 `420px` 缩略图 `<p>-thumb.jpg` 并写 `manifest.json`。

### 逐图 Read 硬验收

每张成品与 `420px` 缩略图都必须实际打开目视核验：
1. **中文字字精准**：缺字、错别字、AI 私自乱加的伪英文标语 → 只重跑出错的那个平台（重跑前按下方规范给旧版加 `-v1` 留档）。
2. **品牌色与禁区**：符合档案色板，关键文字不贴边、在手机小缩略图上依然一眼可读。
3. **风格到位**：材质与版式真正呈现所选风格语言。

## 无损修改（保住好构图）

用户认可整体构图后，优先局部修，避免重抽把神态和版式全换掉：

| 修改诉求 | 命令与做法 |
|---|---|
| 改一处细节 / 换底色 / 去杂物 | 写 `prompts/<p>-edit.md`（写明“只改一处……其余完全不变”），跑 `gen_cover.py <封面目录> --platforms <p> --edit`（自动把旧版备份为 `-v1`） |
| 视频封面只换真人照片、保留构图与大字 | `gen_cover.py <封面目录> --platforms <p> --edit --ref <新照片路径>`（详规见 [video-cover.md](references/video-cover.md)） |
| 删掉或缩短一行副标题/标签 | `python3 $SK/scripts/erase_text.py` 原地无痕抹字 |
| 彻底重排构图 | 先把原平台的 `raw-<p>.png`、`<p>-cover.png`、`<p>-thumb.jpg`、`manifest.json` 改名 `-v1` 归档，再改提示词重跑 |
