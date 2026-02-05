import os
import time
import webbrowser
import subprocess

# ================= 配置区域 =================
APP_ID = "4147820"              # Steam App ID
PROCESS_NAME = "YourMom.exe" # 进程名称
LOOP_INTERVAL = 40           # 循环间隔 (秒)
RUN_INTERVAL  = 10
# ===========================================

def run_cycle():
    print(f"[{time.strftime('%H:%M:%S')}] 正在启动 App ID: {APP_ID}...")
    # 使用浏览器协议调用 Steam 启动
    webbrowser.open(f"steam://rungameid/{APP_ID}")
    
    time.sleep(RUN_INTERVAL)
    
    # 关闭进程
    print(f"[{time.strftime('%H:%M:%S')}] 正在关闭 {PROCESS_NAME}...")
    # Windows 下杀进程命令
    os.system(f"taskkill /f /im {PROCESS_NAME}")

if __name__ == "__main__":
    while True:
        run_cycle()
        print(f"等待 {LOOP_INTERVAL} 秒后进行下一次启动...")
        time.sleep(LOOP_INTERVAL)
