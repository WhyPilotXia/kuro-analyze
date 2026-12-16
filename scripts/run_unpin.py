# Frida Python 驱动：spawn 库街区 -> 注入 unpinning.js -> resume -> 常驻
# 用法: python run_unpin.py   (Ctrl+C 结束)
import sys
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
    pid = device.spawn([PKG])
    session = device.attach(pid)
    with open(SCRIPT_PATH, "r", encoding="utf-8") as f:
        script = session.create_script(f.read())
    script.on("message", on_message)
    script.load()
    device.resume(pid)
    print(f"[driver] spawned {PKG} pid={pid}, hooks active", flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        session.detach()
        print("[driver] detached", flush=True)

if __name__ == "__main__":
    main()
