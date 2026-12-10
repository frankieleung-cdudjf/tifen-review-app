package com.tifen.review;

import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        // PATCH-V8-1: 全 App 禁止 WebView 页面缩放（双击/捏合只影响 3D 画布内的模型，由 JS 接管）。
        // 与 index.html 的 viewport(user-scalable=no, maximum-scale=1) 与 CSS touch-action 双保险。
        try {
            WebView wv = getBridge().getWebView();
            if (wv != null) {
                WebSettings ws = wv.getSettings();
                ws.setSupportZoom(false);
                ws.setBuiltInZoomControls(false);
                ws.setDisplayZoomControls(false);
            }
        } catch (Exception ignored) {
            // Bridge 尚未就绪时跳过，HTML 层禁缩放仍生效
        }
    }
}
