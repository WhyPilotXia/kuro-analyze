# 库街区 App 签到链路分析

针对库街区（com.kurogame.kjq，库洛游戏社区）App v4.0.0 的静态分析记录，
目标：定位签到接口 / 评估并绕过 SSL pinning 以支持 HTTPS 抓包，
为 [nonebot-plugin-kurogames](https://github.com/ConcyWee/nonebot-plugin-kurogames) 开发提供接口依据。

## 目录结构

| 路径 | 说明 |
|---|---|
| `库街区.apk` | 分析对象（v4.0.0, versionCode 40000） |
| `apk-unzipped/` | APK 直接解压结果（改 .zip 后 Expand-Archive） |
| `jadx-out/` | jadx 全量反编译输出（shell + 三方 SDK；业务代码不在其中） |
| `dex1-strings.txt` | classes.dex 关键字字符串索引（geetest/OSS/壳特征） |
| `scripts/find_dex.ps1` | 在各 classesN.dex 中定位关键字符串 |
| `scripts/dex_strings.ps1` | 从 dex 提取含关键字的字符串 |
| `scripts/probe_endpoints.ps1` | 签到端点存活探测（无需账号） |
| `scripts/unpinning.js` | Frida 去 SSL pinning 脚本（Java层，houdini 下不可用，仅真机用） |
| `scripts/run_unpin.py` / `run_unpin_attach.py` | Frida spawn / attach 驱动 |
| `scripts/dump_flows.py` | 从 mitmproxy flows 提取指定接口的请求/响应 |
| `scripts/setup_capture.ps1` | **抓包环境一键搭建（已实测可用）** |
| `scripts/make_sanitized_export.py` | 从抓包文件生成脱敏 Markdown（屏蔽 token/手机号） |
| `sanitized/` | 脱敏抓包文档：签到全流程 + 主流程摘要（可直接公开） |
| `captures/` | mitmproxy flows 抓包原文件（含敏感凭证，不入库） |

> **工具准备**：jadx 1.5.3（同 `E:\git包\mys-analyze\jadx\`），Java 17+。

## 关键结论：APK 被百度加固，业务代码不可静态分析

- Manifest 的 Application 是 `com.sagittarius.v6.StubApplication`（百度加固壳），
  `com.kurogame.kjq` 包下在 dex 中只剩 `R.java`。
- 真实业务代码加密存放在 `assets/baiduprotect1~5.jar`（共约 6MB），
  由 `lib/libbaiduprotect.so` 运行时解密加载。
- 字符串/端点搜索证实：4 个 classesN.dex 里只有三方 SDK（geetest 验证码、
  阿里 OSS、华为/友盟推送统计、okhttp 库本体），**没有任何 api.kurobbs.com 端点**。
- Manifest 仍保留业务 Activity 声明，签到页为
  `com.kurogame.kjq.userlogin.ui.activity.SignActivity`；
  `assets/lottie/sign_dialog.json`、`assets/sign/sign_loading.json` 为签到动效资源。
- 壳有简单反调试：`StubApplication.attachBaseContext` 里
  `Debug.isDebuggerConnected() → killProcess`（对 Frida spawn 模式无影响）。

**因此签到接口走"抓包 + 已证实端点"路线，不做静态提取**（mys-analyze 的
静态路线在此不适用，这正是需要去 SSL pinning 的原因）。

## 签到接口现状（2026-12-16 真机抓包实测验证）

插件 `nonebot-plugin-kurogames` 现行实现（见 `handler/bbs_handlers/bbs_detail_handler.py`），
本次在 MuMu 模拟器抓包确认**全部接口与参数格式未变**：

```
POST https://api.kurobbs.com/user/signIn            # 库街区每日签到
体: gameId=2&geeTestData=                           # 2=库街区社区
返: {"code":200,"data":{"continueDays":2,
     "gainVoList":[{"gainTyp":2,"gainValue":30}],
     "geeTest":false,"totalSignInDay":46},...}
⚠️ 新发现 geeTestData 参数 + geeTest 响应字段：服务端带极验风控，
   平时为空即可；若 geeTest=true 则需过验证码（插件需关注）

POST https://api.kurobbs.com/user/signIn/info       # ← 新发现：签到状态查询
体: gameId=2
返: {"code":200,"data":{"continueDays":1,"hasSignIn":false},...}

POST https://api.kurobbs.com/encourage/signIn/v2    # 游戏内签到（鸣潮=3/战双=2）
体: gameId=3&serverId=<32位hex>&roleId=<数字>&userId=<数字>&reqMonth=12
返: {"code":200,"data":{"todayList":[{"goodsId","goodsNum","goodsUrl"}],
     "tomorrowList":[...]},...}
⚠️ serverId 实测为 32 位 hex 串（非数字 ID），来自角色绑定接口
```

游戏签到实际由 **H5（WebView）** 发起：签到页是
`web-static.kurobbs.com/events2.0/index.html#/mc-month-sign/home`（鸣潮）/
`#/zs-month-sign/home`（战双），UA 为
`Mozilla/5.0 (...) Kuro/4.0.0 KuroGameBox/4.0.0`。
配套流程接口（H5 顺序调用）：`encourage/signIn/surface` → `initSignInV2`
→ `commendPost/commendFollow/commendSkip` → `gold/getTotalGold`
→ `queryRecordV2` → **`signIn/v2`** → 再刷 init/record。

**登录接口**（短信验证码，实测）：

```
POST https://api.kurobbs.com/user/sdkLogin
体: code=<6位短信码>&devCode=<40位hex>&gameList=&mobile=<手机号>
返: {"code":200,"data":{"token":"eyJhbG...(JWT HS256)","userId":"...",
     "userName":"...","headUrl":"...","signature":"..."},...}
token 为 JWT：payload 含 {created, source:"android", userId}
```

**标准请求头**（原生接口实测，全部都要，token 头即凭证）：

```
source: android
version: 4.0.0            # App 版本，随版本更新
versionCode: 40000
osVersion: 35             # Android API 级别（新发现）
channelId: 6              # 渠道号（新发现）
countryCode: CN
lang: zh-Hans
model: <设备型号>
devCode: <40位大写hex设备码>
distinct_id: <uuid>
ip: <内网IP>               # 新发现，可随意
token: <JWT>               # sdkLogin 获取
content-type: application/x-www-form-urlencoded
user-agent: okhttp/3.11.0
```

**devCode 校验宽松**（实测）：H5 签到请求把 `devCode` 头错传成
`"null, Mozilla/5.0..."` / `"<IP>, Mozilla/5.0..."` 服务端照样返回 200。
插件现有的固定 devcode 值可继续用。

**变化信号**：`code=220`（token 空/过期）以外的鉴权类新错误码（如历史上的 10902）
通常意味着接口地址又改了 → 用下面的抓包流程重新定位；
`geeTest=true` 表示触发极验风控。

## SSL pinning 实测结论：无 pin-set，标准系统证书校验

2026-12-16 实测：**App 不做证书固定**。mitmproxy 证书装入系统 CA 后即可
正常解密全部 `api.kurobbs.com` 流量。难点全在环境，不在 App：

- `res/xml/network_security_config.xml` 只有
  `<base-config cleartextTrafficPermitted="true"/>` —— 无 `<pin-set>`。
- shell dex 中的 `okhttp3.CertificatePinner` 只是库本体（DEFAULT 空 pins），
  全代码无 `sha256/` pin 字符串；业务层实测也不校验 pin。
- 此前以为的 "pinning 拦截"，实为 Android 7+ 默认不信任用户证书 +
  Android 15 系统 CA 目录在只读 APEX 挂载点 两个系统行为叠加。

### 实测可用的抓包方案（mitmproxy 路线，已跑通）

环境：MuMu Player（x86_64, Android 15, `adb root` 可用）+ 宿主机 mitmproxy。
一键脚本：`scripts/setup_capture.ps1`。手动步骤与关键坑：

1. **不要用 Frida spawn**：App 的 ARM so 走 MuMu houdini 翻译，
   Frida spawn 注入会触发 houdini 内存执行崩溃（SIGSEGV）；
   且 frida 17 的 Java 桥在该 houdini ART 下报
   `cannot take address of non-memory expression`，Java 层 hook 整体不可用。
   真机（ARM + KernelSU/Magisk root）不受此限。
2. adb 连接：`adb connect 127.0.0.1:16384`，`adb root`。
3. mitmproxy 监听 `0.0.0.0:8888`；
   设备设代理 `settings put global http_proxy 10.0.2.2:8888`
   （MuMu NAT 下 10.0.2.2 = 宿主机）。
4. mitmproxy CA（`~/.mitmproxy/mitmproxy-ca-cert.pem`）按
   `subject_hash_old`（MD5(主题DER) 前4字节小端 hex）命名为 `<hash>.0`，
   push 到 `/system/etc/security/cacerts/`（该目录在此模拟器可写）。
   脚本 `scripts/setup_capture.ps1` 内含 Python 算 hash 的代码。
5. **关键坑**：Android 15 的 Conscrypt 实际读
   `/apex/com.android.conscrypt/cacerts`（loop 只读挂载），
   且 adb shell 里的 bind mount 不会传播到 Zygote 孵化出的 App 进程。
   必须在 **zygote64 的 mount 命名空间**里做 bind mount：
   ```
   adb shell "nsenter -t $(adb shell pidof zygote64 | tr -d '\r') -m -- \
     mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts"
   ```
   之后**重启 App** 生效（重启模拟器需重做 4-5 步）。
6. 抓包：`mitmdump -w captures/kuro.flows`，
   事后用 `scripts/dump_flows.py captures/kuro.flows <关键字>` 提取详情。
7. 结束：`settings put global http_proxy :0` 恢复设备网络。

### Frida 路线（仅真机 ARM）

真机无 houdini 问题，`scripts/unpinning.js` + `run_unpin.py`（spawn）或
`run_unpin_attach.py`（attach）可备用；但既然实测无 pinning，
真机同样推荐直接用上面的系统 CA 方案，更省事。

### 方案 B：重打包改 network_security_config（不推荐）

apktool 改配置信任用户 CA 后重签名，但百度加固壳含签名校验/反篡改
（`AppInfo.FLAGS` 位控制），重打包大概率闪退，无需考虑。

## 新版本 APK 复用分析流程

1. 解压 APK，`scripts/find_dex.ps1` 定位关键字分布；若 `com.kurogame`
   包在 dex 中仍只有 R.java 且存在 `assets/baiduprotect*.jar`，则仍是加固版，
   直接转抓包流程（`scripts/setup_capture.ps1`），不必反编译。
2. 若某版本不再加固（无 baiduprotect），用 jadx 反编译含 `kurobbs` 的 dex，
   重点看网络层 Retrofit/OkHttp 接口定义与 `devcode` 生成逻辑。
3. `scripts/probe_endpoints.ps1` 快速确认签到端点是否改版。

## 备注

- 壳特征速查：包名 `com.sagittarius.v6`（百度加固 v6 系壳）、
  `assets/baiduprotect*.jar` + `libbaiduprotect.so`。
- 登录接口 `POST /user/sdkLogin`（短信验证码登录）同样在 api.kurobbs.com 下，
  插件已有实现；抓包验证时一并核对。
- 抓包工具：本次用 mitmproxy（跨平台、flows 可脚本化分析）；
  Fiddler Classic 同样可用（装其 CA 替代第 4 步的 pem）。
- `captures/` 含真实 token / 手机号，已加入 .gitignore，切勿提交。
- mumu去广告：`adb shell pm disable-user --user 0 com.mumu.store`
- ```hosts
  127.0.0.1  api.mumu.nie.netease.com
  127.0.0.1  mumu.nie.netease.com 
  ```
