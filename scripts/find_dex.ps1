# 在各 classesN.dex 中定位签到/登录/SSL-pinning 相关字符串，确定目标 dex
# 用 Latin1 把字节映射为字符做快速 IndexOf 搜索（保持字节一一对应）
$dir = "E:\git包\kuro-analyze\apk-unzipped"
$names = @(
    "签到",
    "signIn",
    "sign_in",
    "signin",
    "task/sign",
    "community",
    "kurobbs",
    "kurogame",
    "wuthering",
    "sdkLogin",
    "geetest",
    "captcha",
    "CertificatePinner",
    "checkServerTrusted",
    "X509TrustManager",
    "OkHttpClient",
    "SSLContext",
    "TrustAll",
    "ssl"
)
$latin = [System.Text.Encoding]::GetEncoding(28591)
$utf8 = [System.Text.Encoding]::UTF8
$needles = $names | ForEach-Object { $latin.GetString($utf8.GetBytes($_)) }

Get-ChildItem $dir -Filter "classes*.dex" | ForEach-Object {
    $text = $latin.GetString([System.IO.File]::ReadAllBytes($_.FullName))
    $hits = @()
    for ($i = 0; $i -lt $needles.Count; $i++) {
        if ($text.Contains($needles[$i])) { $hits += $names[$i] }
    }
    "{0} ({1} hits): {2}" -f $_.Name, $hits.Count, ($hits -join ", ")
}
