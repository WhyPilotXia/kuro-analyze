# 生成脱敏抓包文档：
#  1) captures/kuro.flows -> sanitized/kuro-signin-flows.md（签到关键接口完整请求/响应）
#  2) 库街区主流程抓包.saz -> sanitized/main-flow-capture.md（api.kurobbs.com 会话摘要）
# 脱敏规则：JWT token 与手机号替换为占位符，其余信息保留。
import gzip
import io as _io
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sanitized"
OUT.mkdir(exist_ok=True)

PHONE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")
# UID 字段（JSON 键值 / URL 参数 / 表单参数）
UID_RE = re.compile(r'((?:"(?:viewUserId|queryUserId|userId|uid|roleId|targetUid)"\s*:\s*"?)|(?:\b(?:viewUserId|queryUserId|userId|uid|roleId|targetUid)=))(\d{5,})')
# 用户名/角色名（JSON）
USERNAME_RE = re.compile(r'("(?:userName|nickName|roleName)"\s*:\s*")([^"]{2,})(")')
# 采集用：明文字面量（用于全文二次替换，覆盖嵌套JSON/裸值等遗漏场景）
SENS_NAME_RE = re.compile(r'"(?:userName|nickName|roleName)"\s*:\s*"([^"]{2,})"')
SENS_UID_RE = re.compile(r'(?:viewUserId|queryUserId|userId|targetUid|uid|roleId)["=:\s]+"?(\d{5,})')
# 设备型号（JSON 字段 / HTTP 头）
MODEL_JSON_RE = re.compile(r'("(?:lastLoginModelType|model)"\s*:\s*")([A-Za-z0-9]{4,})')
MODEL_HDR_RE = re.compile(r'(?im)^(model|lastLoginModelType)(:\s*)([A-Za-z0-9]{4,})\s*$')
MODEL_UA_RE = re.compile(r'(;\s*)([A-Za-z0-9]{4,})(\s*Build/)')

def mid_mask_num(s: str) -> str:
    return s if len(s) <= 4 else s[:2] + "**" + s[-2:]

def mid_mask_str(s: str) -> str:
    return s if len(s) <= 2 else s[0] + "**" + s[-1]

def mask(text: str) -> str:
    # 先采集本段文本中的敏感字面量（用户名/UID），最后做全文二次替换
    names = set(SENS_NAME_RE.findall(text))
    uids = set(SENS_UID_RE.findall(text))
    text = JWT_RE.sub("<REDACTED_TOKEN>", text)
    text = PHONE_RE.sub("<REDACTED_PHONE>", text)
    text = UID_RE.sub(lambda m: m.group(1) + mid_mask_num(m.group(2)), text)
    text = USERNAME_RE.sub(lambda m: m.group(1) + mid_mask_str(m.group(2)) + m.group(3), text)
    text = MODEL_JSON_RE.sub(lambda m: m.group(1) + mid_mask_str(m.group(2)), text)
    text = MODEL_HDR_RE.sub(lambda m: m.group(1) + m.group(2) + mid_mask_str(m.group(3)), text)
    text = MODEL_UA_RE.sub(lambda m: m.group(1) + mid_mask_str(m.group(2)) + m.group(3), text)
    # 字面量二次替换：覆盖嵌套JSON字符串、裸值、其他字段名等遗漏场景
    for n in names:
        text = text.replace(n, mid_mask_str(n))
    for u in uids:
        text = text.replace(u, mid_mask_num(u))
    return text

def pretty(body: str, limit: int = 3000) -> str:
    try:
        obj = json.loads(body)
        body = json.dumps(obj, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return body[:limit]

# ---------- 1. mitmproxy flows ----------
def export_flows():
    from mitmproxy import io as mio
    keywords = ("sdkLogin", "signIn", "queryRecord", "initSignIn", "surface", "getTotalGold")
    lines = ["# 库街区签到流程抓包（脱敏版）",
             "",
             "> 来源：captures/kuro.flows（mitmproxy，App v4.0.0，MuMu Android 15）。",
             "> 已脱敏：JWT token -> `<REDACTED_TOKEN>`，手机号 -> `<REDACTED_PHONE>`，UID/用户名/设备型号 -> 中间`**`。",
             ""]
    with open(ROOT / "captures" / "kuro.flows", "rb") as f:
        for flow in mio.FlowReader(f).stream():
            if flow.type != "http":
                continue
            url = flow.request.pretty_url
            if "kurobbs.com" not in url or not any(k in url for k in keywords):
                continue
            lines.append("=" * 70)
            lines.append(f"## {flow.request.method} {url}")
            ua = flow.request.headers.get("user-agent", "")
            src = "H5/WebView" if "Mozilla" in ua else "native"
            lines.append(f"_来源: {src}  UA: {mask(ua[:80])}_")
            lines.append("")
            lines.append("**请求头**（省略 cookie）:")
            lines.append("```")
            for k, v in flow.request.headers.items():
                if k.lower() == "cookie":
                    continue
                lines.append(mask(f"{k}: {v}"))
            lines.append("```")
            body = flow.request.get_text(strict=False) or ""
            if body:
                lines.append("**请求体**:")
                lines.append("```")
                lines.append(mask(pretty(body, 1500)))
                lines.append("```")
            if flow.response:
                lines.append(f"**响应 {flow.response.status_code}**:")
                lines.append("```json")
                lines.append(mask(pretty(flow.response.get_text(strict=False) or "")))
                lines.append("```")
            lines.append("")
    (OUT / "kuro-signin-flows.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", OUT / "kuro-signin-flows.md")

# ---------- 2. Fiddler .saz ----------
def read_saz_entry(z, name):
    try:
        return z.read(name).decode("utf-8", errors="replace")
    except KeyError:
        return None

def maybe_decompress(body_bytes: bytes, headers: str) -> str:
    if "Content-Encoding: gzip" in headers or "content-encoding: gzip" in headers:
        try:
            return gzip.GzipFile(fileobj=_io.BytesIO(body_bytes)).read().decode("utf-8", errors="replace")
        except Exception:
            return "<gzip 解压失败>"
    return body_bytes.decode("utf-8", errors="replace")

def export_saz():
    saz = ROOT / "库街区主流程抓包.saz"
    z = zipfile.ZipFile(saz)
    client_files = sorted(n for n in z.namelist() if re.fullmatch(r"raw/\d+_c\.txt", n))
    lines = ["# 库街区主流程抓包（脱敏版）",
             "",
             "> 来源：库街区主流程抓包.saz（Fiddler Classic）。仅收录 api.kurobbs.com 会话。",
             "> 已脱敏：JWT token -> `<REDACTED_TOKEN>`，手机号 -> `<REDACTED_PHONE>`，UID/用户名/设备型号 -> 中间`**`。",
             ""]
    count = 0
    for cf in client_files:
        sid = re.search(r"(\d+)_c\.txt", cf).group(1)
        c_raw = read_saz_entry(z, cf)
        if not c_raw or "kurobbs.com" not in c_raw.split("\r\n\r\n", 1)[0]:
            continue
        count += 1
        c_head, _, c_body = c_raw.partition("\r\n\r\n")
        lines.append("=" * 70)
        lines.append(f"## 会话 {sid}")
        lines.append("**请求**:")
        lines.append("```")
        lines.append(mask(c_head))
        if c_body:
            lines.append("")
            lines.append(mask(pretty(c_body, 1000)))
        lines.append("```")
        s_raw_bytes = None
        try:
            s_raw_bytes = z.read(f"raw/{sid}_s.txt")
        except KeyError:
            pass
        if s_raw_bytes:
            s_head, _, s_body_b = s_raw_bytes.partition(b"\r\n\r\n")
            s_head_s = s_head.decode("utf-8", errors="replace")
            status = s_head_s.splitlines()[0] if s_head_s else "?"
            s_body = maybe_decompress(s_body_b, s_head_s)
            lines.append(f"**响应** `{status}`:")
            lines.append("```json")
            lines.append(mask(pretty(s_body)))
            lines.append("```")
        lines.append("")
    lines.insert(4, f"> 共收录 {count} 个会话。\n")
    (OUT / "main-flow-capture.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", OUT / "main-flow-capture.md", f"({count} sessions)")

if __name__ == "__main__":
    export_flows()
    export_saz()
