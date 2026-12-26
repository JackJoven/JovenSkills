# 双主题离线 SVG 架构 / 流程 / 时序图设计系统

> 改编自 MIT 协议开源项目 `JimLiu/baoyu-skills`（`baoyu-diagram`），并重写为零依赖 Python 3 主题切换脚本（`scripts/svg_theme_switch.py`）。

产出的每一张 SVG 均**完全离线自包含**（禁止 `@import` 外网字体、禁止外链图片或脚本），所有颜色统一走 `:root` CSS 变量，**一键无损切换深色、浅色或个人品牌色主题**。

---

## 一、输出文件规范

对 `<name>.svg`，标准产物组合为：
- `<name>.svg`：源 SVG（默认深色 `:root` 变量）
- `<name>.light.svg`：通过 `svg_theme_switch.py --theme light` 生成的浅色版
- `<name>@2x.png` / `<name>.light@2x.png`（可选）：加 `--png` 且本机存在 `rsvg-convert` / Chromium 等光栅化器时自动导出

---

## 二、八层由后向前绘制顺序（防线条穿模硬规）

SVG 按 DOM 顺序从后往前画，**严格按以下 8 层排列**：

1. **背景底色 + 网格图案**（`<rect fill="var(--bg)"/>` + `<rect fill="url(#grid)"/>`）
2. **分组/区域虚线框**（`stroke-dasharray="8,4"`）
3. **连接线与箭头**（优先使用 `<marker id="arrow">` / `arrow-primary` / `arrow-open`）
4. **不透明遮罩矩形（`fill="var(--mask)"`）**——**必画！** 组件框底色是半透明的，不垫 `--mask` 会导致底下箭头穿字穿框
5. **组件外框**（`fill="var(--color-*-fill)" stroke="var(--color-*-stroke)"`）
6. **文字标签**（主标题 16px bold、组件名 11–12px semibold、副标签 9px muted、箭头小字 7–8px）
7. **图例（Legend）**（置于最底部或右下角，离开所有虚线框至少 `20px`）
8. **左上角标题块**（距离画布左上角 `20px`，位于主图外部）

### 遮罩 + 组件标准写法

```xml
<!-- 第 4 层：不透明遮罩防箭头透出 -->
<rect x="100" y="100" width="180" height="62" rx="6" fill="var(--mask)"/>
<!-- 第 5 层：语义色组件框 -->
<rect x="100" y="100" width="180" height="62" rx="6"
      fill="var(--color-primary-fill)" stroke="var(--color-primary-stroke)" stroke-width="1.5"/>
<!-- 第 6 层：居中文字 -->
<text x="190" y="126" fill="var(--text)" font-size="11" font-weight="600" text-anchor="middle">口播脚本引擎</text>
<text x="190" y="144" fill="var(--text-muted)" font-size="9" text-anchor="middle">joven-kb / joven-kepu</text>
```

---

## 三、间距与中文字宽硬规则

- **禁止硬编码颜色属性**：所有 `fill` / `stroke`（除 `none`）必须写 `var(--...)`。
- **禁止固定 `width`/`height` 属性**：根节点写 `xmlns="http://www.w3.org/2000/svg" viewBox="0 0 W H"`，四周保留 `30px` 留白。
- **中文字体栈（离线安全）**：
  ```css
  text { font-family: 'JetBrains Mono', 'Noto Sans SC', 'PingFang SC', 'Hiragino Sans GB', sans-serif; }
  ```
- **CJK 盒宽加宽**：每个中文字符按 `1.1–1.25×` 字号预估宽度，常规组件盒宽至少 **180–220px**、高 **56–70px**。
- **最小间距**：垂直间隔 `≥ 40px`、水平间隔 `≥ 30px`、箭头标签离任何边框 `≥ 10px`、分组虚线框内边距 `≥ 20px`。

---

## 四、22 个语义 CSS 变量（见 `themes/dark.json` & `themes/light.json`）

- 画布与基础：`--bg`、`--bg-grid`、`--mask`（与 `--bg` 同色且不透明）、`--text`、`--text-muted`、`--arrow`
- 八组语义色对（`--color-<role>-fill` 与 `--color-<role>-stroke`）：
  - `primary`：前端 / 入口 / 用户侧
  - `secondary`：处理 / 引擎 / 服务层
  - `tertiary`：知识库 / 存储 / 持久化
  - `accent`：区域边界 / 外部平台 / 重点判断
  - `alert`：风险 / 拦截门禁 / 错误
  - `connector`：队列 / 总线 / 管线连接
  - `neutral`：通用 / 外部依赖
  - `highlight`：当前步骤 / 关键主路径

**自定义品牌主题**：把任意扁平 JSON（键以 `--` 开头）放进 `themes/<my-brand>.json` 即可用 `--theme <my-brand>` 一键套用，无需改脚本。

---

## 五、9 类常用图型布局要点

| 图型 | 推荐流向与画法 |
|---|---|
| **Architecture 架构图** | 左→右 或 上→下；虚线框划分层级；存储/底座放底部或右侧 |
| **Flowchart 流程图** | 上→下主流程；菱形判断框出口标 是/否；主成功路径用 `highlight` |
| **Sequence 时序图** | 顶部并排角色盒 + 垂直虚线生命线；实线同步请求、虚线返回 |
| **Structural 类/ER/组织图** | 分隔栏矩形框（名称 / 属性 / 方法） |
| **Mind Map 思维导图** | 中心节点向四周发散三次贝塞尔曲线 `<path>`，字号逐层递减 |
| **Timeline 时间线** | 水平/垂直主轴 + 圆点/菱形事件锚点 + 上下交替注释 |
| **State Machine 状态机** | 圆角矩形状态 + 实心起点 + 牛眼终点 + `事件 [条件] / 动作` 标注 |
| **Data Flow 数据流** | 加工节点 + 数据存储 + 外部实体 |
| **Conceptual 概念对比图** | 自由构图、对称分栏与视觉锚点图标 |

---

## 六、命令行切换主题 / 扁平化导出

```bash
# 切换浅色主题 -> 生成 foo.light.svg
python3 scripts/svg_theme_switch.py foo.svg --theme light

# 应用自定义品牌 JSON 主题并输出指定路径
python3 scripts/svg_theme_switch.py foo.svg --theme path/to/brand.json --output foo.brand.svg

# 将 var(--...) 内联替换为字面颜色（供 rsvg-convert / Figma / 老旧渲染器使用）
python3 scripts/svg_theme_switch.py foo.svg --theme light --flatten --output foo.light.flat.svg

# 可选：若本机装有 rsvg-convert，直接顺带导出 2x PNG
python3 scripts/svg_theme_switch.py foo.svg --theme dark --png --scale 2
```
