import os
import psutil

def MAXit():
    print("Running MAXit FPS Booster...")
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            essential_processes = ["explorer.exe", "System", "svchost.exe", os.path.basename(__file__)]
            if proc.info['name'] not in essential_processes and proc.info['cpu_percent'] > 5:
                psutil.Process(proc.info['pid']).terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    os.system("powercfg /S SCHEME_MIN")
    print("MAXit FPS Booster applied!")

