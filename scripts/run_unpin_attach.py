# Frida Python 驱动（attach 模式）：附着已运行的库街区 -> 注入 unpinning.js -> 常驻
# 用法: python run_unpin_attach.py   (Ctrl+C 结束)
import time
import frida

SCRIPT_PATH = r"E:\git包\kuro-analyze\scripts\unpinning.js"
PKG = "com.kurogame.kjq"

def on_message(message, data):
    if message["type"] == "send":
        print("[js]", message["payload"], flush=True)
    else:
        print("[err]", message, flush=True)

def main():
    device = frida.get_usb_device(timeout=10)
    matches = [p for p in device.enumerate_processes()
               if "kurogame" in p.name or "库街区" in p.name]
    if not matches:
        raise RuntimeError("kurogame process not found")
    pid = matches[0].pid
    print(f"[driver] found process {matches[0].name} pid={pid}", flush=True)
    session = device.attach(pid)
    with open(SCRIPT_PATH, "r", encoding="utf-8") as f:
        script = session.create_script(f.read())
    script.on("message", on_message)
    script.load()
    print(f"[driver] attached {PKG} pid={pid}, hooks active", flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        session.detach()
        print("[driver] detached", flush=True)

if __name__ == "__main__":
    main()
