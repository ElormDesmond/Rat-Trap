import subprocess
import time
import os
from config_manager import ConfigManager
from watcher import Watcher, process_trap_line

def start_tarpit_server():
    print("[*] Compiling and starting Go Tarpit server...")
    # This assumes we are in the orchestrator directory
    go_cmd = ["go", "run", "main.go", "-port", "8080"]
    # Run Go server in background
    process = subprocess.Popen(go_cmd, cwd="../core", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return process

def main():
    print("=== Rat-Trap Defensive Orchestrator ===")
    
    # 1. Generate bait config
    manager = ConfigManager()
    manager.generate_config()
    
    # 2. Ensure logs directory and file exist
    os.makedirs("../logs", exist_ok=True)
    open("../logs/tarpit_access.log", "a").close()

    # 3. Start Watcher in a separate thread/process is complex with Watchdog, 
    # so we'll just start it here and it will block.
    # In a real scenario, we'd use a subprocess for the Go server.
    
    tarpit_proc = start_tarpit_server()
    
    try:
        watcher = Watcher("../logs/", process_trap_line)
        watcher.start()
    except KeyboardInterrupt:
        print("\n[*] Shutting down Rat-Trap...")
        tarpit_proc.terminate()

if __name__ == "__main__":
    main()
