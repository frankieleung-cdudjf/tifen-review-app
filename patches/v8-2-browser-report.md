# StudyBot v8.2 内置浏览器报告

基线：`7eddd5d v8.2（构建号 202612110130）`，本地提交，未推送。只改 `www/index.html`（+379/−4）与新增本地资源 `www/browser-home.html`；未碰 `papers/`、`papers-index.json`、`version.json`、`APP_BUILD`、18 道三电荷题。

## 入口位置（最终）
- 首页工具区第 3 行：公式搜索 / 图形演示 / **浏览器**（`data-home-tool="browser"`，🌐，副标题“内置搜索与浏览 · 默认必应 / 百度，大陆直连”）。
- 搜索页顶部卡片：真题演练上方，同款入口。
- Tab 总数保持 5 个，液态玻璃胶囊自适应不变；浏览器是首页 section 下的 `.g-subpage#g-browser-view`，与公式/演示子页同模式；打开时隐藏首页主区，返回按钮（`‹ 首页`）恢复。

## 键名（全部本地 localStorage）
- `tifen-browser-hist-v1`：浏览历史，最多 100 条 `{url,title,at}`。
- `tifen-browser-fav-v1`：收藏网址。
- `tifen-browser-engine-v1`：默认引擎 `bing | baidu`，默认 `bing`。
- `tifen-browser-dl-v1`：浏览器下载登记 `{id,url,file,bytes,downloaded,status,path,at}`。
- 落盘目录（原生）：`DOCUMENTS/browser-downloads/`（安卓 Documents/Downloads 语义、iOS Documents）。

## 实现方式
- 浏览器页：顶部细线加载进度条（`.br-progress`）+ 骨架屏；地址栏居中圆角胶囊（搜索图标、清除 ✕、蓝色“搜索”按钮，输入关键词直接搜、输入网址直接打开，Enter 同效）；线性 SVG 图标的前进/后退/刷新（44pt 圆形按钮）+ 首页；Bing/百度分段切换；毛玻璃底部工具栏（历史/收藏/下载/视频/系统打开）；历史/收藏/下载为卡片列表，空态有插画式文案（🧭/⭐/📥）而非空白；深色模式沿用全 App 变量（`--card/--label/--sep/--blue`），无单独配色。
- 地址栏显示：搜索 URL 显示解码后的关键词（如“高考真题”），普通 URL 去掉协议头；完整 URL 只存 `BROWSER_STATE.currentUrl`。
- 搜索引擎：`brSearchUrl(q)`，Bing `https://www.bing.com/search?q=`、百度 `https://www.baidu.com/s?wd=`，关键词 `encodeURIComponent`；不用 Google 作默认。
- 内嵌：iframe 优先（`allowfullscreen`、`allow="fullscreen; picture-in-picture; autoplay"`）；系统浏览器兜底走既有 `@capacitor/browser`（原生）/`window.open`（Web），顶部、底部、“页面打不开？”三处入口；不引入外部 CDN 或境外搜索接口；浏览器内不自动登录任何账号。
- 下载（第 3 类“浏览器下载”）：下载管理 hub 增加第三个入口，子菜单独立列表/计数/清空，与题库/真题互不混；行内显示文件名、大小、进度条、速度、暂停/续传/删除，完成后可打开、分享（Share 插件）、导出；原生走 `fetch` 流式读 + `Filesystem.writeFile`（`DOCUMENTS/browser-downloads/`，Range 断点续传意向、失败明确提示 + 重试）；Web 环境走 `fetch + Blob + <a download>` 兜底。`AbortSignal` 不兼容环境（如 jsdom 的 node fetch）有去 signal 重试一次的兜底。
- 视频：iframe 内原生 video 控件优先；“视频增强条”在同源页检测到 `<video>` 或点工具栏“视频”时出现：播放/暂停、seek 滑杆、音量、倍速（0.5/1/1.25/1.5/2x）、全屏、画中画。全屏用 `requestFullscreen()`，iOS 用 `webkitEnterFullscreen` 兜底，并尝试 `screen.orientation.lock("landscape")`，退出全屏时解锁方向；退出页面/切 Tab/页面隐藏时一律 `pause` 所有 video。
- 起始页：新增 `www/browser-home.html`（同源，可 iframe）：必应/百度快捷卡片、“搜一搜：高考真题”、同源演示视频（MDN flower.mp4，仅用于验证增强条）。

## 限制（实测后诚实写清，勿夸大）
1. **禁 iframe 自动检测做不到**：Playwright 探针（Bing/Google/example/百度四站）证实，页面 JS 无法区分“被 X-Frame-Options/CSP 禁止内嵌”和“正常跨域加载”——两种情况 `contentDocument` 同为 null、resource timing 同为不透明、无页面级控制台信号。初版按“跨域访问抛错即被禁”判定，在必应搜索结果页上误报，已改掉：跨域加载一律当正常浏览；兜底靠①常驻“系统打开”②“页面打不开？”手动兜底条③12 秒未加载完成自动提示条。
2. **跨域 iframe 内视频无法由父页控制**（同源策略）：增强条的播放/seek/倍速/全屏/画中画只对同源 video 生效；跨域页请用页面自带播放器，增强条此时只作提示。
3. **跨域 iframe 内文件链接点击无法由父页拦截**（同源策略）：浏览器内下载的真实入口是①地址栏直接打开文件 URL②下载面板粘贴文件链接③同源页面内文件链接由 iframe 点击监听拦截下载。
4. **DRM 加密/付费平台受保护视频**不承诺可下载、可离线，只保证普通网页视频能在线播放。
5. **搜索结果页渲染未在沙箱内目视确认**：沙箱代理不稳定（`ERR_TUNNEL_CONNECTION_FAILED` 间歇出现），必应搜索页在 headless iframe 里 8 秒仍空白（其搜索页无 X-Frame-Options 头，curl 200，疑为代理/反爬所致）；百度搜索页 curl 返回 302（疑似 Cookie/验证跳转）。已验证的是：搜索导航正确发出（iframe src = 正确搜索 URL）、无误报禁嵌、地址栏显示关键词。**真机 + 大陆网络下必应/百度结果页是否正常渲染，需她真机复核**。
6. **原生全屏/落盘未真机验证**：`allowsInlineMediaPlayback=false` 时的系统全屏属于原生层（Capacitor/WKWebView 配置），www 层只保证了 `allowfullscreen` 属性与 `webkitEnterFullscreen` 兜底调用；Filesystem 落盘的系统权限提示只在 Web 分支外有代码路径，需真机复核。下载暂停/续传代码已实现，Playwright 未做慢速下载的暂停断言（小文件瞬间完成）。
7. 视频演示源为 MDN 示例视频（外网），仅用于验证增强条；无视频文件随包。

## 验证结果
- `node patches/v8-2-browser-playwright.js`：**40 通过，0 失败**（iPhone 17 Pro Max 402×874）。含：初始化、Tab=5、两处入口、热区≥44pt、Bing/百度前缀切换与持久化、搜词导航、无误报禁嵌、地址栏开同源页加载成功、同源视频增强条出现、倍速 1.5x 生效、播放/全屏可点、前进后退刷新、Google 手动兜底条 + 系统打开调起当前网址、收藏/历史卡片列表、浏览器下载登记完成并进入下载管理第三类（hub + 子菜单 + 独立清空）、返回按钮可用且返回后视频停播、切 Tab 不失灵、搜索页入口、无页面错误。
- `node patches/v8-2-browser-jsdom.js`：**24 通过，0 失败**（含手动兜底条开/关、下载登记、下载管理第三类）。
- `node patches/v8-2-jsdom.js`（既有 v8.2 回归）：23 通过、3 失败；**与基线（stash 后无改动）完全相同**，3 项均为结构化索引 4 套/78 题的旧期望，与 v8.2 扩容（78→215 题）不一致，属既有失败，非本次回归。
- 修复过的两个真 bug：①委托处理器局部变量 `var brNav` 遮住同名函数致前进/后退/刷新抛错（已改名 `brNavEl`）；②jsdom node fetch 不认 jsdom AbortSignal 致下载失败（已加去 signal 重试）；③首屏 iframe 在监听挂载前加载完致视频检测漏跑（已补跑 `brOnLoad`）。
- 截图（已目视走查，返工后复查）：`patches/v8-2-shots/browser-{home,search,video,blocked,history,fav,download,download-empty,download-mgr}.png`。走查修掉的问题：地址栏占位/长 URL 截断难看（改为显示解码关键词/去协议头）、收藏按钮单独成行、音量滑杆挤成小圆点（音量/倍速分行）、底部栏“系统打开”截断、首页按钮 40px 低于 44pt（已恢复 44pt）。

## 待真机复核（需她 iPhone）
必应/百度搜索结果页在 iframe 内是否正常渲染；Google 等禁嵌站点的“页面打不开？”→系统浏览器；浏览器下载大文件的暂停/续传/落盘位置与权限提示；视频全屏/横屏/画中画在 iOS WKWebView 与安卓 WebView 下的表现；深色模式目视。
