# StudyBot v8 组 D 交付报告 — 真题演练 + 考点匹配 + 真题结构化

- 任务：StudyBot v8 组 D（真题演练模式、考点匹配出题、真题结构化试点）
- 工程：`~/workspace/goals/xinjiang-gaokao-physics-tutoring/app/`（仓库 frankieleung-cdudjf/tifen-review-app）
- 交付日期：2026-12-10
- 版本：`APP_BUILD` / `version.json` 由 `202612101930` bump 至 **`202612102100`**（`/* PATCH-V8D-v1 */`）
- 本地提交：见文末（不推送）
- 约束遵守：只改 App 仓库副本，未动 CloudBase 线上版与 `files/`；`papers/` 与 `packages/papers-index*.json` 只读未改；只用本地引入库（KaTeX / PDF.js / jsPDF / html2canvas 均本地 vendored，无外部 CDN）；索引与试卷只走 GitHub raw，未引新境外主机；7 科不变。

## 1. 入口位置（搜索页顶部）

- **真题演练**卡片：搜索页顶部第一张卡，“已结构化 4 套 · 离线可用”，点开为选卷浮层（4 套各有“开始演练”按钮）。
- **考点匹配出题**卡片：搜索页顶部第二张卡，输入框 + “匹配出题”按钮，另有示例文案“异面直线夹角、椭圆动点”。

## 2. 表① 已结构化可匹配的真题题数（按年份 / 科目）

| 年份 | 试卷 | 科目 | 题数 | 总分 | 客观 / 主观 | 答案来源 |
|---|---|---|---|---|---|---|
| 2025 | 新高考II卷数学 | 数学 | 19 | 150 | 14 / 5 | 官方答案解析文件逐题核对 |
| 2026 | 新高考II卷数学 | 数学 | 19 | 150 | 14 / 5 | **据题重算核验，非官方答案文件**（2026 年无官方答案解析文件） |
| 2025 | **北京卷**物理 | 物理 | 20 | 100 | 14 / 6 | 官方答案解析文件逐题核对 |
| 2026 | **北京卷**物理 | 物理 | 20 | 100 | 14 / 6 | 官方答案解析文件逐题核对 |
| **合计** |  |  | **78** |  | **56 / 22** |  |

说明：

- **不存在“新高考II卷物理”**：2022–2026 年新高考 I/II 卷全国统一命题只有语数英；物理试点用的是北京卷单科卷，报告与界面均写明“北京卷”，不标 II 卷。
- 北京卷时长取索引 `duration` 字段 **90 分钟**（卷头亦为 90 分钟），不是单科默认 75 分钟；数学 120 分钟。英语含听力 30 分钟但无音频，演练界面会注明。
- 结构化文件：`www/data/papers-structured/`（`2025-newgaokao2-math.json`、`2026-newgaokao2-math.json`、`2025-beijing-physics.json`、`2026-beijing-physics.json`、`index.json`），随 App 打包，演练离线可用。字段与原有题库同一套：题号、科目、题型、考点标签、分值、题干、选项/填空、答案、解析、来源试卷 id/年份/卷种。依赖图的题干标注“（见原卷图）”。
- 答案交叉核验（本次会话程序比对官方答案文件）：2025 II 数学选择题 11 道全对上（C/A/D/C/A/C/B/D/AD/ABD/ACD），填空 1、−4、5/2 全对上；北京物理两套单选 14 道全对上（2025：D/B/A/C/B/C/A/D/C/D/B/C/A/D；2026：B/D/A/C/D/A/C/A/B/D/B/C/D/B），实验小问 BC/AC 等亦对上。2026 II 数学答案为逐题求解并独立复算（如第 11 题答案为 ABD 而非 ABCD，已用数值验证 C 选项为假并写入解析；第 18 题弦长为 √2；第 15 题四分位数 370/381；第 19 题 k 最小值 −2）。
- 分值复算：150 / 150 / 100 / 100，全部吻合。

## 3. 表② 仅 PDF 未结构化、暂不可匹配的试卷清单

> 以下为 **套数**，不是题数；未结构化即不可进入考点匹配池，不可与表①的 78 道题混淆。

### 3.1 汇总（来自 `packages/papers-index-newgaokao.json` 42 条 + `packages/papers-index-legacy.json` 130 条中 `kind: "paper"` 的 95 套，减去已结构化的 4 套）

- **仅 PDF 未结构化：91 套**
- 按年份：2017 年 7、2018 年 7、2019 年 7、2020 年 8、2021 年 7、2022 年 13、2023 年 13、2024 年 11、2025 年 9、2026 年 9
- 按科目：数学 8、英语 10、语文 10、物理 63
- 按卷种：新高考II卷 13、新高考I卷 15、全国I卷 4、全国II卷 4、全国III卷 4、全国乙卷 3、全国甲卷 3、北京 8、天津 10、江苏 10、浙江 10、上海 7
- 其中 2022–2026 年新高考 I/II 卷语数英未结构化共 29 套（2026 II 卷数学已结构化，不在其中），按任务既定顺序下一批先做 2022–2026 年 II 卷 7 科，再 I 卷、再全国甲/乙、再自主命题。

### 3.2 完整清单（91 套，年份 | 卷种 | 科目 | 索引 id）

```
2017 | 全国III卷 | 物理 | 2017-III-physics-paper
2017 | 全国II卷 | 物理 | 2017-II-physics-paper
2017 | 全国I卷 | 物理 | 2017-I-physics-paper
2017 | 北京 | 物理 | 2017-BJ-physics-paper
2017 | 天津 | 物理 | 2017-TJ-physics-paper
2017 | 江苏 | 物理 | 2017-JS-physics-paper
2017 | 浙江 | 物理 | 2017-ZJ-physics-paper
2018 | 全国III卷 | 物理 | 2018-III-physics-paper
2018 | 全国II卷 | 物理 | 2018-II-physics-paper
2018 | 全国I卷 | 物理 | 2018-I-physics-paper
2018 | 北京 | 物理 | 2018-BJ-physics-paper
2018 | 天津 | 物理 | 2018-TJ-physics-paper
2018 | 江苏 | 物理 | 2018-JS-physics-paper
2018 | 浙江 | 物理 | 2018-ZJ-physics-paper
2019 | 全国III卷 | 物理 | 2019-III-physics-paper
2019 | 全国II卷 | 物理 | 2019-II-physics-paper
2019 | 全国I卷 | 物理 | 2019-I-physics-paper
2019 | 北京 | 物理 | 2019-BJ-physics-paper
2019 | 天津 | 物理 | 2019-TJ-physics-paper
2019 | 江苏 | 物理 | 2019-JS-physics-paper
2019 | 浙江 | 物理 | 2019-ZJ-physics-paper
2020 | 全国III卷 | 物理 | 2020-III-physics-paper
2020 | 全国II卷 | 物理 | 2020-II-physics-paper
2020 | 全国I卷 | 物理 | 2020-I-physics-paper
2020 | 北京 | 物理 | 2020-BJ-physics-paper
2020 | 天津 | 物理 | 2020-TJ-physics-paper
2020 | 江苏 | 物理 | 2020-JS-physics-paper
2020 | 浙江 | 物理 | 2020-ZJ-physics-paper
2020 | 上海 | 物理 | 2020-SH-physics-paper
2021 | 全国乙卷 | 物理 | 2021-YI-physics-paper
2021 | 全国甲卷 | 物理 | 2021-JIA-physics-paper
2021 | 北京 | 物理 | 2021-BJ-physics-paper
2021 | 天津 | 物理 | 2021-TJ-physics-paper
2021 | 江苏 | 物理 | 2021-JS-physics-paper
2021 | 浙江 | 物理 | 2021-ZJ-physics-paper
2021 | 上海 | 物理 | 2021-SH-physics-paper
2022 | 新高考II卷 | 数学 | 2022-II-math-paper
2022 | 新高考II卷 | 英语 | 2022-II-english-paper
2022 | 新高考II卷 | 语文 | 2022-II-chinese-paper
2022 | 新高考I卷 | 数学 | 2022-I-math-paper
2022 | 新高考I卷 | 英语 | 2022-I-english-paper
2022 | 新高考I卷 | 语文 | 2022-I-chinese-paper
2022 | 北京 | 物理 | 2022-BJ-physics-paper
2022 | 天津 | 物理 | 2022-TJ-physics-paper
2022 | 江苏 | 物理 | 2022-JS-physics-paper
2022 | 浙江 | 物理 | 2022-ZJ-physics-paper
2022 | 上海 | 物理 | 2022-SH-physics-paper
2022 | 全国乙卷 | 物理 | 2022-YI-physics-paper
2022 | 全国甲卷 | 物理 | 2022-JIA-physics-paper
2023 | 新高考II卷 | 数学 | 2023-II-math-paper
2023 | 新高考II卷 | 英语 | 2023-II-english-paper
2023 | 新高考II卷 | 语文 | 2023-II-chinese-paper
2023 | 新高考I卷 | 数学 | 2023-I-math-paper
2023 | 新高考I卷 | 英语 | 2023-I-english-paper
2023 | 新高考I卷 | 语文 | 2023-I-chinese-paper
2023 | 北京 | 物理 | 2023-BJ-physics-paper
2023 | 天津 | 物理 | 2023-TJ-physics-paper
2023 | 江苏 | 物理 | 2023-JS-physics-paper
2023 | 浙江 | 物理 | 2023-ZJ-physics-paper
2023 | 上海 | 物理 | 2023-SH-physics-paper
2023 | 全国乙卷 | 物理 | 2023-YI-physics-paper
2023 | 全国甲卷 | 物理 | 2023-JIA-physics-paper
2024 | 新高考II卷 | 数学 | 2024-II-math-paper
2024 | 新高考II卷 | 英语 | 2024-II-english-paper
2024 | 新高考II卷 | 语文 | 2024-II-chinese-paper
2024 | 新高考I卷 | 数学 | 2024-I-math-paper
2024 | 新高考I卷 | 英语 | 2024-I-english-paper
2024 | 新高考I卷 | 语文 | 2024-I-chinese-paper
2024 | 北京 | 物理 | 2024-BJ-physics-paper
2024 | 天津 | 物理 | 2024-TJ-physics-paper
2024 | 江苏 | 物理 | 2024-JS-physics-paper
2024 | 浙江 | 物理 | 2024-ZJ-physics-paper
2024 | 上海 | 物理 | 2024-SH-physics-paper
2025 | 新高考II卷 | 英语 | 2025-II-english-paper
2025 | 新高考II卷 | 语文 | 2025-II-chinese-paper
2025 | 新高考I卷 | 数学 | 2025-I-math-paper
2025 | 新高考I卷 | 英语 | 2025-I-english-paper
2025 | 新高考I卷 | 语文 | 2025-I-chinese-paper
2025 | 北京 | 物理 | 2025-BJ-physics-paper
2025 | 天津 | 物理 | 2025-TJ-physics-paper
2025 | 江苏 | 物理 | 2025-JS-physics-paper
2025 | 浙江 | 物理 | 2025-ZJ-physics-paper
2026 | 新高考II卷 | 英语 | 2026-II-english-paper
2026 | 新高考II卷 | 语文 | 2026-II-chinese-paper
2026 | 新高考I卷 | 数学 | 2026-I-math-paper
2026 | 新高考I卷 | 英语 | 2026-I-english-paper
2026 | 新高考I卷 | 语文 | 2026-I-chinese-paper
2026 | 北京 | 物理 | 2026-BJ-physics-paper
2026 | 天津 | 物理 | 2026-TJ-physics-paper
2026 | 江苏 | 物理 | 2026-JS-physics-paper
2026 | 浙江 | 物理 | 2026-ZJ-physics-paper
```

### 3.3 补漏组 F 刚到的文件（待下一批，不在本批结构化）

`packages/papers-index-legacy2.json` 在本批收尾时才到盘（62 条：31 套试卷 + 31 份答案），**未结构化**，列入待下一批：2021 年 3 套、2022 年 13 套、2023 年 5 套、2024 年 10 套；按科目：化学 7、英语 5、生物 5、地理 5、数学 5、语文 4；按卷种：全国甲卷 14、全国乙卷 8、浙江卷 7、北京卷 1、江苏卷 1。完整 31 套清单：

```
2021 | 全国乙卷 | 英语 | 2021-YI-english-paper
2021 | 全国乙卷 | 语文 | 2021-YI-chinese-paper
2021 | 浙江卷 | 生物 | 2021-ZJ-biology-paper
2022 | 全国乙卷 | 化学 | 2022-YI-chemistry-paper
2022 | 全国乙卷 | 地理 | 2022-YI-geography-paper
2022 | 全国乙卷 | 数学 | 2022-YI-math-li-paper
2022 | 全国乙卷 | 数学 | 2022-YI-math-wen-paper
2022 | 全国乙卷 | 英语 | 2022-YI-english-paper
2022 | 全国乙卷 | 语文 | 2022-YI-chinese-paper
2022 | 全国甲卷 | 数学 | 2022-JIA-math-li-paper
2022 | 全国甲卷 | 数学 | 2022-JIA-math-wen-paper
2022 | 全国甲卷 | 英语 | 2022-JIA-english-paper
2022 | 全国甲卷 | 语文 | 2022-JIA-chinese-paper
2022 | 浙江卷 | 化学 | 2022-ZJ-chemistry-paper
2022 | 浙江卷 | 地理 | 2022-ZJ-geography-paper
2022 | 浙江卷 | 生物 | 2022-ZJ-biology-paper
2023 | 全国甲卷 | 化学 | 2023-JIA-chemistry-paper
2023 | 全国甲卷 | 地理 | 2023-JIA-geography-paper
2023 | 全国甲卷 | 数学 | 2023-JIA-math-wen-paper
2023 | 全国甲卷 | 生物 | 2023-JIA-biology-paper
2023 | 全国甲卷 | 英语 | 2023-JIA-english-paper
2024 | 全国甲卷 | 化学 | 2024-JIA-chemistry-paper
2024 | 全国甲卷 | 地理 | 2024-JIA-geography-paper
2024 | 全国甲卷 | 生物 | 2024-JIA-biology-paper
2024 | 全国甲卷 | 英语 | 2024-JIA-english-paper
2024 | 全国甲卷 | 语文 | 2024-JIA-chinese-paper
2024 | 北京卷 | 化学 | 2024-BJ-chemistry-paper
2024 | 江苏卷 | 化学 | 2024-JS-chemistry-paper
2024 | 浙江卷 | 化学 | 2024-ZJ-chemistry-paper
2024 | 浙江卷 | 地理 | 2024-ZJ-geography-paper
2024 | 浙江卷 | 生物 | 2024-ZJ-biology-paper
```

## 4. 功能实现（PATCH-V8D-v1，源码 `app/patches/v8d.js`，已注入 `www/index.html`）

### 4.1 真题演练模式

- 独立入口在搜索页顶部；选卷后进入考试界面，倒计时按索引 `duration`（数学 120 分钟、北京物理 90 分钟），到时自动交卷，中途可提前交卷。
- 粉笔式界面：题面 + 答题区；单选/多选点选项按钮作答，填空键盘直接填，大题有键盘作答区 + 拍照导入（复用相机/相册，照片作为该题作答附件；浏览器无 Capacitor 插件时走文件选择兜底）。
- 判分：客观题本地即时自动判分（单选精确、多选全对才得分、填空归一化且分数与小数等值，如 5/2 = 2.5）；主观题无自建云端批改服务器——有用户 DeepSeek/豆包 Key 时调 AI 批改（复用 `tifen-ai-key-v1`，界面明确提示按量计费、结果为 AI 评判仅供参考），无 Key 时判为“待自评”，对照答案自评。
- 交卷后出成绩单：总分、各题对错标记；每题下方“查看答案”按钮默认折叠，点开显示该题答案详情。
- 演练答题记录存 `tifen-exam-records-v1`；答错的客观题进错题本（复用 `tifen-ex-wrong-v2`）。未结构化试卷在选卷处提示“尚未结构化，暂不能演练”。

### 4.2 考点匹配出题

- 入口在搜索页顶部（演练卡片下方）；输入考点关键词（如“弦长”“异面直线夹角”“椭圆动点问题”），扫描匹配池（原有本地题库 + 已结构化真题），按题干 + 考点标签 + 解析关键词做强相关筛选，一行一行以题的形式列出（题号/科目/考点/题型/难度）。
- 点开不是文件，是粉笔式白底试题详情页：文字 + 图示、选择题点选、填空题键盘输入、解析可立即查看（“立即查看解析”按钮，默认折叠）。
- 难度说明：原有题库与结构化真题均无难度字段，界面如实显示“难度：未标注”，不编造。
- 本地/在线区分：本地题标“本地题·题库”或“本地题·真题”；未下载的结构化真题才需联网拉取（只走 GitHub raw），行内标“在线题（GitHub raw）”。
- 匹配示例实测：“弦长”命中 2025 II 卷数学第 16 题（椭圆弦长）；“电流”命中本地题库；“异面直线夹角”在当前 jsdom 环境（仅内置 119 道向量题）命中 0 道——真机上 9115 道题库（含立体几何）会有命中，该关键词本身不在本次 78 道结构化真题里。

### 4.3 合成套题 PDF

- 匹配结果右上角“选择”按钮，批量勾选后一键合成新套题：可重命名（prompt，默认名兜底）、分享到其他 App（走 Share）、自动归入“我的”页“合成套题”（接线 v8E 预留入口，存储键 `tifen-synth-v1`），可在“合成套题”里再次打开 / 分享 / 删除。
- PDF 生成：**本地 jsPDF + html2canvas 转图入 PDF**，无外部 CDN。**中文实测正常显示**（见下）。
- 每道题标注来源试卷 / 考点；来源可混用原题库题与已结构化真题。

## 5. 实测结果

### 5.1 jsdom 断言（`app/patches/v8d-jsdom.js`，jsdom 24.1.3，本地服务器 + raw 404 桩）

- **57 PASS / 0 FAIL**（exit 0）。覆盖：初始化、版本 bump、结构化索引 4 套 / 78 题、每套题数、考点标签、全本地标记、2026 数学据题重算标注、北京 90 分钟、索引 id→结构化 id 映射（含 2025 II 数学）、未结构化无映射、演练选卷 4 套、120 分钟倒计时启动与计时器显示、19 道题渲染、单选/多选/填空判分（5/2=2.5）、成绩单总分 150 与得分 16（Q1 5 + Q9 6 + Q12 5）、答错进错题本、答对不进错题本、演练记录保存、答案默认折叠/展开、主观题无 Key 显示待自评、北京 90 分钟倒计时与到时自动交卷、匹配“弦长”命中 2025-II-MATH-16、匹配行本地题区分、详情页白底与解析默认不展开/立即展开、选择模式、合成/存入/卡片显示/子页打开/分享入口/删除。
- 说明：jsdom 环境只加载内置向量题库 119 道（下载包在 `www/` 外），真机上匹配池为 9115 道题。

### 5.2 Playwright 真实渲染（Chromium，402×874，`app/patches/v8d-playwright.py`）

- 搜索页：演练入口与匹配入口均存在；演练选卷列出 4 套；开始 2025 II 数学演练后标题、计时“剩余 119:53”、题卡 19 道均正常；作答第 1 题选 C 后交卷，成绩单 5/150；答案默认折叠、点开即展开。
- 匹配“弦长”结果 1 条，含“本地题”标注；详情页白底 `rgb(255,255,255)`，公式正常渲染，解析可展开。
- 合成套题 1 道成功创建；html2canvas 画布 1520×364、含非白像素 290（抽样），jsPDF 生成 blob 2.2 MB；真实下载 `Playwright 测试套题.pdf` **5,682,365 字节、1 页**。
- 截图：`app/patches/v8d-shots/`（01-search、02-exam-picker、03-exam、04-exam-score、05-match、06-match-detail、07-synth.pdf、08-synth-view）。其中 07-synth.pdf 已逐页渲染核对（见 5.3）。
- 控制台 17 条资源错误与本组功能无关：16 条为 `packages/*.json` 404（下载包不在 `www/` 内，真机按需下载，属 v8E 既有行为），1 条为沙箱内到 GitHub raw 的隧道失败（沙箱无直连；真机大陆网络 GitHub raw 已验证可达）。

### 5.3 合成 PDF 中文与公式实测

- **中文正常显示**：标题、来源、考点、题干中文全部清晰可读（图片型 PDF，无文字层，靠系统字体渲染后转图）。
- **公式渲染问题与修复**：首版 PDF 里含 `>` / `<` 的公式（如 `(a>b>0)`、`x₁x₂>0`）出现红色 LaTeX 源码回显。根因是既有渲染器 `exTex` 先 `esc()` 再送 KaTeX，`>` 被转成 `&gt;` 后 KaTeX 无法解析——这是全 App 既有缺陷，不只影响合成 PDF，演练/详情页同类公式亦然。已修复 `exTex`：先抽出 `$...$` 公式、其余文字 `esc`、公式原文直送 KaTeX。修复后重新生成 PDF 核对：椭圆方程 `x²/a²+y²/b²=1 (a>b>0)`、`x₁x₂=4/(2k²+1)>0`、`|k|>√2/2` 全部正常渲染，无红字源码。jsdom（57/57）与 Playwright 均已按修复后版本重跑通过。
- 兜底未启用：本地 html2canvas + jsPDF 方案已满足中文显示，**未使用**本地 HTML 导出 + 系统打印转 PDF 的兜底（代码里仍保留该兜底路径）。

## 6. 验证中发现并修复的两个问题

1. **`exTex` 公式转义缺陷**（上节 5.3）：含 `>` / `<` 的公式在全 App 红字回显源码。已修复，见 `www/index.html` 内 `exTex` 的 `PATCH-V8D-v1` 注释。
2. **2025 II 数学索引 id 映射错误**：结构化索引原先把 2025 II 数学映射到不存在的 `2025-newgaokao2-math-paper`，真实索引 id 是 `2025-II-math-paper`——导致搜索页点该卷会误报“尚未结构化”。已修正为 `["2025-II-math-paper", "2025-newgaokao2-math-paper"]`（保留旧 id 作兼容），并在 jsdom 增加对应映射断言。另两套北京卷与 2026 II 数学的 id 经核对无误。

## 7. 未完成项与原因（未虚构为已完成）

1. **AI 批改未用真实 Key 实测**：无 Key 分支（“待自评”）已断言通过；有 Key 的 DeepSeek/豆包批改调用链复用既有 AI Key 机制，代码已接线，但无真实 Key 可供实测——需真机填 Key 后验证计费提示、批改返回与“仅供参考”标注。
2. **拍照导入未在真机实测**：浏览器无 Capacitor Camera 插件，仅走文件选择兜底；真机相机实拍与相册导入需 iPhone/Android 真机验证。
3. **匹配池真机规模未实测**：jsdom 只含内置 119 道题；9115 道全量题库（含下载包）的匹配速度与命中质量需真机验证。
4. **仅试点 4 套结构化**：其余 91 套（+ legacy2 的 31 套）仍为 PDF，待下一批按既定顺序结构化；2026 II 数学答案为据题重算（非官方），待官方答案文件出现后可替换核对。
5. **英语听力无音频**：演练界面仅作文字注明，未提供音频（任务既定）。

## 8. 变更清单与提交

变更文件：

- `www/index.html`（PATCH-V8D-v1 功能注入 + `exTex` 修复；`APP_BUILD` → `202612102100`）
- `version.json`（build → `202612102100`）
- `www/data/papers-structured/`（4 套结构化 JSON + `index.json`，新建）
- `app/patches/v8d.js`（功能源码）、`app/patches/v8d-jsdom.js`（jsdom 断言）、`app/patches/v8d-playwright.py`（Playwright 验证）、`app/patches/v8d-shots/`（截图与合成 PDF 样张）、`app/patches/v8d-report.md`（本报告）

本地提交（不推送）：**`0fe2bf2`**（19 个文件，+2981/−16 行）。
