# 数学公式排版（mathtext 图）

手绘 deck 里写公式有三档载体，按"符号密度 / 长度"选，不要一律塞代码窗：

| 载体 | 何时用 | 例 |
|---|---|---|
| 手写体纯文本（`.inset`/`.t-body`） | 短公式、恒等式、一两个符号 | `prompt数 × G = gbs = 8×spg` |
| 代码窗 `.codewin` | 伪代码 / 算法步骤 / 配置，ASCII 为主 | 训练循环、loss 伪码 |
| **mathtext 图（`.figframe blend`）** | **长推导、符号密集**（∇ Σ 𝔼 希腊字母 上下标 分式） | policy gradient 推导链 |

## 为什么长推导要用 mathtext 图
- 手写体（Xiaolai）与 JetBrains Mono 子集**缺多数数学字形**（∇、Σ、𝔼、θ、π、上下标组合）。ASCII 近似（`∇J = Σ_τ ...`）字形不齐、上下标只能 `_` 平铺，符号一多就乱。
- matplotlib **mathtext** 渲染真 LaTeX 子集（`\nabla \sum \mathbb{E} \frac{}{} _{} ^{}`），输出论文级符号；存 PNG 后用 `.figframe blend` 嵌入，白底正片叠底融进羊皮纸色，与手绘框线不冲突。
- 只依赖 matplotlib（容器/本机已有），**不引 CDN / KaTeX**，符合零外链约束。

## 用法
```bash
python3 scripts/render_math.py "$DECK/images/fig15.png" \
  "objective||$J(\theta)=\sum_{\tau}P_{\theta}(\tau)R(\tau)$" \
  "$\nabla J=\mathbb{E}_{\tau}[\nabla\log P_{\theta}(\tau)R(\tau)]$"
```
每个参数是一行：`caption||$latex$` 或纯 `$latex$`；自上而下竖排，左侧英文步骤标签、右侧公式。
HTML 侧：
```html
<div class="figframe blend"><img src="images/fig15.png" alt="..."></div>
<p class="figcap">图：...（mathtext 排版）。</p>
```

## 坑（都踩过）
1. **raw string**：LaTeX 里 `\nabla`、`\nu` 等含 `\n`，普通字符串会被转义成换行+残字（`abla`）。**一律 `r'...'`** 或双反斜杠。caption 里嵌 `$...$` 同样要 raw。
2. **CJK 豆腐**：matplotlib 默认 `dejavusans` 无中文 → 中文 caption/xlabel 变 □□。**caption 用英文**；确需中文就显式加载 CJK 字体（`FontProperties(fname=...)`）再渲染。
3. **尺度**：mathtext 图是"小 multiples"，各面板/各行单位可不同但要在图内标清；不要拿它画需要统一尺度的对比条（那用 `.bar`/`.chart-line`）。
4. **调性**：短公式保持手写体（和全 deck 手绘调性统一）；只有符号密集的长推导才换 mathtext 图，避免整页"论文感"压过手绘感。
5. **子集脚本无关**：mathtext 图是 PNG，`refresh_cjk_subset.py` 不扫图内文字；图内英文不受字形覆盖探针约束，但 `.figcap` 的中文仍要走子集。

## 何时不该用
- 一两个符号的恒等式 → 手写体纯文本即可，别为它起一张图。
- 需要交互/悬停的公式 → mathtext 是静态 PNG，无交互；要交互改用 HTML/SVG 自建。