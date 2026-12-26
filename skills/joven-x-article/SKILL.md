---
name: joven-x-article
description: 把定稿长文与 5:2 封面写入已登录的 X Articles 后台存为草稿，精准恢复富文本、原生表格与插图，核验 Preview 后将草稿地址回写知识库。用于“存进 X Articles 草稿箱”“放进 X 后台”。严禁点击 Publish。触发：/joven-x-article。
---

# joven-x-article：X Articles 富文本草稿箱交付

把定稿长文与 `5:2` 专属封面送进 X Articles 草稿箱。本地 Markdown 永远是唯一真源，浏览器仅用于恢复或创建草稿、上传封面、富文本粘贴、插入原生表格/图片及预览校验。**终点是已保存且核验通过的后台草稿，`Publish` 按钮及其弹窗绝对禁止触碰。**

`$SK` 指本 skill 目录。

## 第一步：判定本轮授权级别

只看用户**当前这轮原话**（与 `/joven`、`joven-wechat` 共用同一标尺）：

- **`local_only`**：只跑 `prepare_article.py` 产出本地交付包（富文本、块数期望值、表格图片清单），绝不开 X 后台。未同时点明“X 平台 + 存草稿/放后台”时一律走此级。
- **`draft_write`**：原话明确“保存到 X Articles 草稿箱”“更新 X 后台草稿”时，执行完整浏览器写入、Preview 验收与状态回写；动词含糊（如“推送到 X”）先做好交付包再问一句确认。
- **公开发布**：永不执行。

## 写入前四项硬门槛

1. 正文是经 `joven-writer` 格式检查通过的定稿。
2. 封面是 `joven-cover` 直出的 **`5:2`（`x-article`）成品**（16:9 普通分享图传上去会被裁毁标题，必须退回重出）。
3. 当前会话具备可操作已登录浏览器且支持本地文件上传（`setInputFiles`）的工具（详见 [browser-capability.md](references/browser-capability.md)）。
4. 译介稿的 `source_permission` 必须为 `granted` 或 `open-license`，且出处块与可点击原文链接随正文一并进编辑器。

铁律：**先查重再新建**（绝不在 Drafts 制造多份同名草稿）；**绝不点进 Published 已发文章编辑**（会导致 X 撤回已发布状态）；**绝不点击 `Publish`**。

## 五步标准流程

### 1. 生成本地交付包与期望块数

```bash
python3 $SK/scripts/prepare_article.py --article <文章.md> --cover <x-article-cover.png> --out <交付包.json>
```

脚本剥离 frontmatter、剔除 `publish_exclude_sections`，输出 `body_html`（不含表格）、纯文本 `body`、精确匹配的编辑器期望指标（`expected_editor.block_count`、`block_count_with_tables`、`h1_count`、`h2_count`、`bold_count_before_tables`、`start_anchor` / `end_anchor`）及按 `source_order` 排序的原生 `tables` 与 `images` 清单。`local_only` 到此交付。

### 2. 定位已有草稿（防重）

先读 [x-editor-contract.md](references/x-editor-contract.md)：
- frontmatter 有 `x_article_draft_url` → 直接打开核对标题续写；
- 状态为 `draft-needs-cover` → 只补传封面，不重刷正文；
- 无草稿 URL → 打开 `https://x.com/compose/articles`，先在 `Drafts` 查同名草稿，确无同名才点 `Write`。

### 3. 按序写入（封面 → 标题 → 富文本 → 校验块数 → 原生表格与插图）

1. **上传 5:2 封面**：直接向页面的 `input[type=file]` 注入本地绝对路径（**严禁点击 `Choose File` 触发系统原生弹窗卡死**）→ 弹出 `Edit media` 点 `Apply` → 确认封面渲染且出现 `Remove photo`。若遇目录沙箱未授权，按 [recovery-runbook.md](references/recovery-runbook.md) 记为 `draft-needs-cover` 请用户授权目录后回原 URL 续传。
2. **填入标题**：写入 `Add a title` 并逐字核对。
3. **双格式剪贴板粘贴正文**：将 `body_html`（HTML）与 `body`（纯文本）同时写入剪贴板粘贴，确保标题层级、列表、链接、加粗一次到位且零多余空行。
4. **插表插图前立即核对块数**：核对页面实际块数、空块数（必为 0）、`h1`/`h2` 数、加粗数与 `expected_editor` 完全一致，有序列表无双重编号。
5. **按 `source_order` 逐项插入原生表格与图片**：表格走 `Insert → Table` → `Edit block` 粘贴完整 Markdown 表格 → `Preview` 逐格核对后点 `Update`（严禁把 Markdown 竖线表直接当普通文本粘进正文）；图片按 `after_block` 逐张上传核位。
6. **等待保存信号**：确认页面显示 `Last saved just now` 或等效已保存状态。

### 4. Preview 全景验证

打开 `Preview` 核对封面裁切、标题、首尾句、原生表格、插图与作者抬头，退回编辑页再次确认格式未丢、保存状态最新。

### 5. 回写知识库草稿指纹

```bash
python3 $SK/scripts/record_draft.py \
  --article <文章.md> \
  --url <草稿地址> \
  --cover <x-article-cover.png> \
  --content-sha256 <交付包指纹>
```

交付时返回本地文章路径、5:2 封面路径与 X 草稿直达链接，并单独声明：**已保存并核验为 X Articles 草稿，未执行公开发布。**
