# 提分复习系统 · App 工程

五科复习系统（物理 868 + 数学 463 + 化学 360 + 生物 503 + 地理 309 = 2503 考点）
的 Capacitor 包壳工程：WebView 加载本地单文件，完全离线，进度存在本机。

- 包名：`com.tifen.review`
- 桌面名：提分复习系统
- 内容源：`www/index.html`（MD5 `740f9a55a7ce851a36c2c8059c7e0fb5`，与五科完整版单文件一致）
- Capacitor 9.1.1 / Node 24 / JDK 17 / Android SDK API 37

## 目录

```
app/
├── www/index.html                  # 复习系统单文件（唯一内容源）
├── android/                        # Capacitor Android 工程
├── ios/                            # Capacitor iOS 工程（本机不编译）
├── .github/workflows/
│   ├── build-ios.yml               # 云端 Mac 编未签名 IPA（主路线）
│   └── build-android.yml           # 云端 Ubuntu 编 release APK（备用路线）
├── IOS-BUILD.md                    # iOS 打包完整说明（Mac 路线 / Actions 路线 / SideStore）
├── capacitor.config.json
└── package.json
```

## 本地编译 Android

```bash
export JAVA_HOME=~/workspace/review-system-app/.tools/jdk-17.0.21.1+2   # 实际解压目录
export ANDROID_HOME=~/Android/Sdk
export PATH=$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$PATH

npx cap sync android
cd android
./gradlew assembleDebug                 # 调试包
./gradlew assembleRelease --no-daemon \  # 发布包（debug keystore 签名，可直接安装）
  -Pandroid.injected.signing.store.file="$HOME/.android/debug.keystore" \
  -Pandroid.injected.signing.store.password=android \
  -Pandroid.injected.signing.key.alias=androiddebugkey \
  -Pandroid.injected.signing.key.password=android
```

## 云端构建（GitHub Actions）

推送到 `main` 分支或在 Actions 页面手动触发：

- `Build iOS (unsigned IPA)` → 产物 `ios-unsigned-ipa`（未签名 IPA + SHA256SUMS.txt）
- `Build Android (release APK)` → 产物 `android-release-apk`（APK + SHA256SUMS.txt）

工作流不含任何密钥、Token 或签名证书，全部公开构建。

## 首次推送到 GitHub（需你的账号）

```bash
cd ~/workspace/goals/xinjiang-gaokao-physics-tutoring/app
git init
git add .
git commit -m "提分复习系统 Capacitor 工程（五科完整版）"
gh repo create tifen-review-app --public --source=. --remote=origin --push
# 没有 gh 时：先在 github.com 手动新建空仓库，再执行
# git remote add origin https://github.com/<你的GitHub用户名>/tifen-review-app.git
# git push -u origin main
```

详细步骤见 `IOS-BUILD.md`。
