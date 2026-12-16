# 从 mitmproxy flow 文件提取指定接口的请求/响应详情
# 用法: python dump_flows.py <flows文件> <url关键字1> [关键字2 ...]
import sys
from mitmproxy import io
from mitmproxy.exceptions import FlowReadException

def dump(path, keywords):
    with open(path, "rb") as f:
        reader = io.FlowReader(f)
        try:
            for flow in reader.stream():
                if flow.type != "http":
                    continue
                url = flow.request.pretty_url
                if not any(k in url for k in keywords):
                    continue
                print("=" * 80)
                print(f"{flow.request.method} {url}")
                print("--- request headers ---")
                for k, v in flow.request.headers.items():
                    if k.lower() in ("cookie",):
                        continue
                    print(f"  {k}: {v}")
                body = flow.request.get_text(strict=False) or ""
                print("--- request body ---")
                print(f"  {body[:2000]}")
                print(f"--- response {flow.response.status_code if flow.response else '?'} ---")
                if flow.response:
                    resp = flow.response.get_text(strict=False) or ""
                    print(f"  {resp[:3000]}")
        except FlowReadException as e:
            print(f"read error: {e}", file=sys.stderr)

if __name__ == "__main__":
    dump(sys.argv[1], sys.argv[2:])
