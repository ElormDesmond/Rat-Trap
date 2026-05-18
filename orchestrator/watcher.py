import time
import re
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class LogHandler(FileSystemEventHandler):
    def __init__(self, log_path, callback):
        self.log_path = log_path
        self.callback = callback
        # Extract directory and filename from log_path
        self.dir = os.path.dirname(log_path) or "."
        self.filename = os.path.basename(log_path)
        self.file = open(log_path, "r")
        self.file.seek(0, 2)  # Go to end of file

    def on_modified(self, event):
        if event.src_path.endswith(self.filename):
            lines = self.file.readlines()
            for line in lines:
                if "[!] TRAPPED:" in line:
                    self.callback(line)

class Watcher:
    def __init__(self, log_path, callback):
        self.log_path = log_path
        self.callback = callback

    def start(self):
        print(f"[*] Starting Watcher on {self.log_path}...")
        event_handler = LogHandler(self.log_path, self.callback)
        observer = Observer()
        observer.schedule(event_handler, path=os.path.dirname(self.log_path) or ".", recursive=False)
        observer.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
        observer.join()

def process_trap_line(line):
    # Example line: [!] TRAPPED: IP=127.0.0.1:54321 Path=/media/customer_address/ UA=curl/7.68.0
    match = re.search(r"IP=(.*?) Path=(.*?) UA=(.*)", line)
    if match:
        ip = match.group(1)
        path = match.group(2)
        ua = match.group(3)
        print(f"\n[ALERT] Scanner Trapped!")
        print(f" > IP: {ip}")
        print(f" > Target: {path}")
        print(f" > Agent: {ua}")

if __name__ == "__main__":
    # Ensure log file exists
    log_dir = "../logs"
    log_file = os.path.join(log_dir, "tarpit_access.log")
    os.makedirs(log_dir, exist_ok=True)
    open(log_file, "a").close()
    
    watcher = Watcher(log_file, process_trap_line)
    watcher.start()
