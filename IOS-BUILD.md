# 提分复习系统 · iOS 打包说明（IOS-BUILD.md）

本工程把五科复习系统（单文件 HTML，完全离线，进度存在本地）用 Capacitor 包成手机 App。
包名：`com.tifen.review`，桌面名：提分复习系统。

> 本机是 Linux，没有 macOS / Xcode，IPA 不能在本地编译。iOS 一律走下面两条路线，
> **主路线是 B（GitHub Actions 云端编译）**。工作流里没有任何密钥、Token、证书或账号信息，
> 产出的是**未签名 IPA**，需用你自己的 Apple ID 通过 SideStore 自签安装。

---

## 路线 B（主路线，无 Mac）：GitHub Actions 云端编译

### 第 1 步：把工程推到 GitHub（只需做一次）

> 需要你提供：GitHub 用户名（仓库建在你的账号下）。本机目前没有登录态，不能代建仓库。

在工程目录执行（把 `<你的GitHub用户名>` 换成实际用户名，仓库名建议 `tifen-review-app`）：

```bash
cd ~/workspace/goals/xinjiang-gaokao-physics-tutoring/app
git init
git add .
git commit -m "提分复习系统 Capacitor 工程（五科完整版）"
gh repo create tifen-review-app --public --source=. --remote=origin --push
# 若没有 gh，用下面两行代替（先在 github.com 上手动新建空仓库 tifen-review-app）：
# git remote add origin https://github.com/<你的GitHub用户名>/tifen-review-app.git
# git push -u origin main
```

### 第 2 步：触发构建

- 推送到 `main` 分支后，工作流 `.github/workflows/build-ios.yml` 自动运行；
- 或在 GitHub 仓库页面点 **Actions → Build iOS (unsigned IPA) → Run workflow** 手动触发。

### 第 3 步：下载未签名 IPA

构建成功后，在那次运行的页面底部 **Artifacts** 处下载 `ios-unsigned-ipa`，
内含两个文件：

- `提分复习系统-unsigned.ipa`（未签名安装包）
- `SHA256SUMS.txt`（校验值；下载后可对照，确认文件完整）

### 第 4 步：SideStore 自签安装

1. iPhone 上用 SideStore，以你的 Apple ID 签名安装该 IPA；
2. 免费 Apple ID 自签限制：**同时最多 3 个自签应用（含 SideStore 本身），证书 7 天到期需续签**（SideStore 可自动续签，保持手机与电脑在同一 Wi-Fi 即可）；
3. 首次打开若提示“未受信任的开发者”，去 设置 → 通用 → VPN 与设备管理 → 信任你的 Apple ID。

---

## 路线 A（有 Mac）：Xcode 本地编译

1. 把工程拷到 Mac，安装 Node.js 24 与 JDK 17；
2. `npm ci && npx cap sync ios`；
3. 用 Xcode 打开 `ios/App/App.xcworkspace`，选真机（或 Any iOS Device），Product → Build；
4. 编出未签名 `.app` 后打包成 IPA（或直接用 Xcode 的 Archive 流程配你的签名）；
5. 没有开发者账号时，同样可用 SideStore 自签安装，限制同上（3 个应用、7 天续签）。

---

## Android（云端备用路线 / 本地已编译）

- 云端：`.github/workflows/build-android.yml`，推送到 `main` 或手动触发，产物为
  `android-release-apk`（`app-release.apk` + `SHA256SUMS.txt`，debug keystore 签名，可直接安装）。
- 本地：已在本机编译出 release APK（见工程 README），传到安卓手机直接安装即可。

## 常见问题

- **工作流失败怎么办？** 点进那次运行的失败步骤看日志；最常见原因是 `npm ci` 与 `package-lock.json` 不一致（改依赖后务必同步提交 `package-lock.json`），或 Xcode 版本变化导致参数调整。
- **IPA 装不上？** 先核对 SHA-256 与 `SHA256SUMS.txt` 是否一致；再确认 SideStore 证书未过期、3 个自签名额未占满。
- **更新内容后如何重新打包？** 替换 `www/index.html`（须与源文件 MD5 一致）→ `npx cap sync` → 重新推送触发构建。
- **拍照解题报 “missing NSPhotoLibraryAddUsageDescription”？** v5 已在 `ios/App/App/Info.plist` 补齐三项（`NSCameraUsageDescription`／`NSPhotoLibraryUsageDescription`／`NSPhotoLibraryAddUsageDescription`，中文描述），`npx cap sync ios` 已验证不会覆盖（含文件内注释说明）。注意：只有重新执行 `npx cap add ios`（删了重建 iOS 工程）才会丢掉这三项，重建后须重新补上；`www/index.html` 里另有相机失败→相册/file-picker 兜底与相机诊断（localStorage 键 `tifen-camera-diag-v1`）。
