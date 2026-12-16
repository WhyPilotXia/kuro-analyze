# 库街区抓包环境一键搭建（MuMu x86_64 Android 15 + mitmproxy）
# 用法: powershell -File setup_capture.ps1
# 前提: MuMu已启动且开启adb(16384端口)；本机已pip install mitmproxy frida-tools
$ErrorActionPreference = "Continue"
$adb = "D:\MuMuPlayer\nx_main\adb.exe"
$dev = "127.0.0.1:16384"
$caPem = "$env:USERPROFILE\.mitmproxy\mitmproxy-ca-cert.pem"
$workDir = Split-Path -Parent $PSScriptRoot   # kuro-analyze 根目录

"--- 1. adb connect ---"
& $adb connect $dev
& $adb -s $dev root | Out-Null
& $adb connect $dev | Out-Null

"--- 2. 启动 frida-server（备用，Java层hook在houdini下不可用，见README）---"
$fridaBin = Join-Path $workDir "tools\frida-server"
if (Test-Path $fridaBin) {
    & $adb -s $dev push $fridaBin /data/local/tmp/frida-server | Out-Null
    & $adb -s $dev shell "chmod 755 /data/local/tmp/frida-server; pkill -f frida-server; nohup /data/local/tmp/frida-server > /data/local/tmp/frida.log 2>&1 &"
}

"--- 3. mitmproxy CA 装入系统证书（先算出 subject_hash_old）---"
$hash = python -c @"
from cryptography import x509
import hashlib
cert = x509.load_pem_x509_certificate(open(r'$caPem','rb').read())
print(''.join(f'{b:02x}' for b in hashlib.md5(cert.subject.public_bytes()).digest()[:4][::-1]))
"@
$hash = $hash.Trim()
"CA hash: $hash"
& $adb -s $dev push $caPem "/system/etc/security/cacerts/$hash.0"
& $adb -s $dev shell "chmod 644 /system/etc/security/cacerts/$hash.0; chown root:root /system/etc/security/cacerts/$hash.0"

"--- 4. 关键：在 zygote64 的 mount 命名空间里做 bind mount（Android15 读 APEX cacerts）---"
$zygotePid = (& $adb -s $dev shell "pidof zygote64").Trim()
"zygote64 pid: $zygotePid"
& $adb -s $dev shell "nsenter -t $zygotePid -m -- mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts"
& $adb -s $dev shell "nsenter -t $zygotePid -m -- ls /apex/com.android.conscrypt/cacerts | grep $hash"

"--- 5. 设备代理指向宿主机 mitmproxy (10.0.2.2:8888) ---"
& $adb -s $dev shell "settings put global http_proxy 10.0.2.2:8888"
& $adb -s $dev shell "settings get global http_proxy"

"--- 6. 启动 mitmdump ---"
# New-Item -ItemType Directory -Force (Join-Path $workDir "captures") | Out-Null
# $flows = Join-Path $workDir "captures\kuro.flows"
# "flows -> $flows"
# mitmdump --listen-host 0.0.0.0 --listen-port 8888 -w $flows --set flow_detail=3
