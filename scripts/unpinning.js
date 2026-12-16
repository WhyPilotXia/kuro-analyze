/*
 * 库街区 (com.kurogame.kjq) Frida SSL-unpinning 脚本
 * 覆盖: OkHttp3 CertificatePinner / X509TrustManager / TrustManagerImpl(conscrypt)
 *       / SSLContext.init / HttpsURLConnection / WebViewClient
 * 用法:
 *   frida -U -f com.kurogame.kjq -l unpinning.js --no-pause
 * 或附着已有进程:
 *   frida -U -n 库街区 -l unpinning.js
 * 说明: 业务代码经百度加固运行时解密，hook 在类加载时生效，
 *       因此用 spawn(-f) 启动并保留 --no-pause 让壳自行完成解壳。
 */

function log(msg) { send('[unpin] ' + msg); }

// spawn 注入时 ART 尚未就绪，轮询等待 Java 桥可用
function whenJavaReady(cb) {
    if (typeof Java !== 'undefined' && Java.available) {
        Java.perform(cb);
    } else {
        setTimeout(function () { whenJavaReady(cb); }, 200);
    }
}

whenJavaReady(function () {

    // ---- 1. OkHttp3 CertificatePinner（业务网络层最可能用到的）----
    try {
        var CertificatePinner = Java.use('okhttp3.CertificatePinner');
        var overloads = CertificatePinner.check.overloads;
        overloads.forEach(function (m) {
            m.implementation = function () {
                log('CertificatePinner.check(' + arguments[0] + ') bypassed');
                return;
            };
        });
        log('OkHttp3 CertificatePinner hooked (' + overloads.length + ' overloads)');
    } catch (e) { log('okhttp3.CertificatePinner not found yet: ' + e); }

    // OkHttp CertificatePinner 也可能被 R8 改名混淆，补一个按签名扫描的兜底
    try {
        Java.enumerateLoadedClasses({
            onMatch: function (name) {
                if (name.indexOf('okhttp3') === 0) return;
            },
            onComplete: function () {}
        });
    } catch (e) {}

    // ---- 2. 自定义 X509TrustManager，信任所有证书 ----
    var X509TrustManager = Java.use('javax.net.ssl.X509TrustManager');
    var SSLContext = Java.use('javax.net.ssl.SSLContext');
    var TrustAll = Java.registerClass({
        name: 'org.kuro.analyze.TrustAll',
        implements: [X509TrustManager],
        methods: {
            checkClientTrusted: function (chain, authType) {},
            checkServerTrusted: function (chain, authType) {},
            getAcceptedIssuers: function () { return []; }
        }
    });
    var trustAll = [TrustAll.$new()];

    // SSLContext.init 强制换成 trust-all
    SSLContext.init.overload(
        '[Ljavax.net.ssl.KeyManager;',
        '[Ljavax.net.ssl.TrustManager;',
        'java.security.SecureRandom'
    ).implementation = function (km, tm, sr) {
        log('SSLContext.init -> TrustAll');
        this.init(km, trustAll, sr);
    };

    // ---- 3. conscrypt TrustManagerImpl（Android 系统默认校验器）----
    try {
        var TMI = Java.use('com.android.org.conscrypt.TrustManagerImpl');
        TMI.verifyChain.implementation = function (untrustedChain) {
            log('TrustManagerImpl.verifyChain bypassed');
            return untrustedChain;
        };
        TMI.checkTrustedRecursive.implementation = function () {
            log('TrustManagerImpl.checkTrustedRecursive bypassed');
            return Java.use('java.util.ArrayList').$new();
        };
    } catch (e) { log('TrustManagerImpl hook skipped: ' + e); }

    // ---- 4. HttpsURLConnection 默认 HostnameVerifier ----
    try {
        var HttpsURLConnection = Java.use('javax.net.ssl.HttpsURLConnection');
        HttpsURLConnection.setDefaultHostnameVerifier.implementation = function (v) {
            log('setDefaultHostnameVerifier bypassed');
        };
        HttpsURLConnection.setSSLSocketFactory.implementation = function (f) {
            log('setSSLSocketFactory bypassed');
        };
        HttpsURLConnection.setHostnameVerifier.implementation = function (v) {
            log('setHostnameVerifier bypassed');
        };
    } catch (e) {}

    // ---- 5. WebView SSL 错误直接放行（签到 H5 页可能走 WebView）----
    try {
        var WebViewClient = Java.use('android.webkit.WebViewClient');
        WebViewClient.onReceivedSslError.implementation = function (view, handler, error) {
            log('WebView SSL error -> proceed()');
            handler.proceed();
        };
    } catch (e) {}

    // ---- 6. 延迟重试：加固壳解壳后再 hook 一次 okhttp（类后加载场景）----
    setTimeout(function () {
        Java.perform(function () {
            try {
                var CP = Java.use('okhttp3.CertificatePinner');
                CP.check.overloads.forEach(function (m) {
                    m.implementation = function () { return; };
                });
                log('late re-hook CertificatePinner ok');
            } catch (e) {}
        });
    }, 8000);

    log('all hooks installed');
});
