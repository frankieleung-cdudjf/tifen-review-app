import UIKit
import Capacitor
import WebKit

class AppDelegate: NSObject, UIApplicationDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }

    // PATCH-V8-1: 全 App 禁止 WKWebView 页面缩放（双击/捏合）。
    // 与 index.html 的 viewport(user-scalable=no, maximum-scale=1) 与 CSS touch-action 双保险。
    // 3D 画布内的模型缩放由 JS 指针事件接管（不依赖原生捏合手势），不受此影响。
    func applicationDidBecomeActive(_ application: UIApplication) {
        disablePageZoom()
    }

    private func disablePageZoom() {
        for window in UIApplication.shared.windows {
            disableZoom(in: window)
        }
    }

    private func disableZoom(in view: UIView) {
        if let webView = view as? WKWebView {
            webView.scrollView.pinchGestureRecognizer?.isEnabled = false
            webView.scrollView.maximumZoomScale = 1.0
            webView.scrollView.minimumZoomScale = 1.0
        }
        for sub in view.subviews {
            disableZoom(in: sub)
        }
    }

    func application(
        _ application: UIApplication,
        configurationForConnecting connectingSceneSession: UISceneSession,
        options: UIScene.ConnectionOptions
    ) -> UISceneConfiguration {
        let configuration = UISceneConfiguration(name: nil, sessionRole: connectingSceneSession.role)
        configuration.delegateClass = SceneDelegate.self
        return configuration
    }

    func application(
        _ application: UIApplication,
        supportedInterfaceOrientationsFor window: UIWindow?
    ) -> UIInterfaceOrientationMask {
        ApplicationDelegateProxy.shared.application(application, supportedInterfaceOrientationsFor: window)
    }
}
