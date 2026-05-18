import requests
import threading
import time

TARGET_URL = "http://localhost:8080/media/customer_address/"

def attack(thread_id):
    print(f"[Thread {thread_id}] Attempting to scan {TARGET_URL}...")
    try:
        start_time = time.time()
        # This request should hang
        response = requests.get(TARGET_URL, timeout=60)
        print(f"[Thread {thread_id}] Received response: {response.text[:20]}... in {time.time() - start_time:.2f}s")
    except requests.exceptions.Timeout:
        print(f"[Thread {thread_id}] Request TIMED OUT as expected (Tarpit working)")
    except Exception as e:
        print(f"[Thread {thread_id}] Error: {e}")

def simulate_mass_scan(num_threads=5):
    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=attack, args=(i,))
        threads.append(t)
        t.start()
        time.sleep(0.5)

    for t in threads:
        t.join()

if __name__ == "__main__":
    simulate_mass_scan()
