# StudyBot v8 补丁说明（搜索 Tab + 真题索引/下载/预览）

构建号：202612101800（`www/index.html` 内 `APP_BUILD` 与 `version.json` 已同步）

## 改了什么

- `www/index.html`（+386/−13，全部标记 `PATCH-V8-v1`）
  - 底栏 4 项 → 5 项（首页/习题/教材/搜索/我的）；按钮本就是 `flex:1`，胶囊自适应宽度；滑动指示 pill 与弹簧 `cubic-bezier(0.34,1.56,0.64,1)`、Haptics 轻触沿用 v7 实现，零改动。
  - 新增搜索页 `#g-tab-search`：居中搜索框、年份/科目筛选 chips、结果列表、右上角常驻下载角标（`#g-paper-dl-badge`，显示进行中任务数与总速度，点进设置里的下载管理——先切到“我的”页再打开下载详情页，因详情页挂在该页下）。
  - 模糊匹配：年份/省份/卷型/科目/文件名/note 任意片段；“二卷”→“II卷”归一化；命中多个全列出、按年份倒序；科目 chips 写死 7 科（语文/数学/英语/物理/化学/生物/地理），不随索引内容变化。
  - 下载：复用 v4 流式引擎（fetch + AbortController 暂停 + HTTP Range 断点续传 + `.part` 落盘 + `DL_PART_KEY` 登记）；引擎按 `meta.dir/ext/isPaper` 泛化，真题写 `papers/<id>.pdf`，已下载登记用独立键 `tifen-papers-v1`（不混入 `tifen-packs-v1`，否则 `exLoad` 会把 PDF 当题库 JSON 解析）。下载管理详情页新增真题区（已下载：分享/删除；进行中/已暂停：进度条/暂停/继续/删除）。分享复用 `Filesystem.getUri + Share.share`（与教材分享同一写法）。
  - 在线预览：独立浮层 `#g-paper-viewer`，`PDF.js getDocument({url})` 流式加载，不写盘、不计入已下载、不产生下载管理记录；上下页翻页。
  - 删除入口：搜索结果页与下载管理里都能删已下载真题（`dlDeletePack` 按 `isPaper` 分支，不触 `exReload`）。
- `packages/papers-index.json`（规范来源）+ `www/data/papers-index.json`（App 内打包副本，`cap sync` 随 `www/` 下发；搜索离线可用，不启动联网拉索引）。
- `papers/2025/2025年新高考II卷数学试卷-参考答案.pdf`（974,635 字节，PDF.js 核验 11 页）。
- `patches/v8-shots/`：4 张 Playwright 截图（402×874）。

## 占位与待主代理合并

- 索引是占位：仅 2 条（2025 年新高考II卷数学试卷 + 答案解析），两条同指一个合订本 PDF（试卷+参考答案 11 页，答案附后），note 中已写明。最终构建前须替换为真实合并索引（`papers-index-newgaokao.json` + `papers-index-legacy.json`），替换时**两个文件都要换**（`packages/papers-index.json` 与 `www/data/papers-index.json`），否则 App 内还是旧副本。
- 科目只做 7 科；抽离卷（2017–2021 物化生自理综抽离、地理自文综抽离）按普通条目处理，无特殊逻辑——文件名含“（自理综抽离）”/“（自文综抽离）”，note 为“原卷为综合卷，已抽离”，duration 75；检索覆盖 filename 与 note 字段即可命中（jsdom 已用合成抽离条目断言通过）。
- 未实测：真题在真机上的实际下载（GitHub raw Range 断点续传）与分享——与 v7 下载管理同款“需真机验证”状态；jsdom 只覆盖了状态机渲染（下载/暂停/继续/删除/分享入口）与下载管理列表，Playwright 只覆盖了预览渲染链。`dlStartDownload` 的真题分支（写 PDF、登记 `tifen-papers-v1`）未在真机跑通过。

## 验证

- `node --check`：30 个内联脚本全部通过。
- jsdom（`/tmp/v8test/v8-jsdom.js`）：52/52 通过——5 Tab 顺序与 pill 位移、索引 2 条、模糊命中（2025/新疆/数学/二卷/新高考）与不命中（2024/语文）、抽离卷合成条目命中（抽离/理综/2019/物理）、科目 chips 恰为 7 科、关键词与 chip 过滤、已下载态（分享/删除/预览）、已暂停态（继续/删除/进度条）、下载详情页真题区、预览浮层入口、角标点击打开下载管理。
- Playwright（Chromium，402×874）：首页 5 项 Tab、搜索页、点行预览第 1 页（PDF.js 真实渲染，`1 / 11`）、翻到第 2 页、关闭预览均通过；raw 域名用路由拦截返回本地 PDF（仓库未推送，远端还是 404）。截图见 `patches/v8-shots/`。
- 说明：Playwright 控制台出现 15 个 `/packages/*.json` 404，系测试桩副作用——桩把远端 manifest 请求也当成 PDF 返回，`exLoad` 回退本地加载时 `www/` 下本无 `packages/` 副本；v7 原有静默跳过逻辑，不影响 v8 功能。
