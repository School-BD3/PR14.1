import time
import json
import sys
import urllib.request

# Zero external dependencies script to test OpenHAB REST API & simulate local sensor changes
OPENHAB_URL = "http://localhost:8080/rest/items"

def post_state(item_name, value):
    url = f"{OPENHAB_URL}/{item_name}/state"
    req = urllib.request.Request(url, data=str(value).encode("utf-8"), method="PUT")
    req.add_header("Content-Type", "text/plain")
    try:
        with urllib.request.urlopen(req, timeout=3) as resp:
            print(f"[OK] {item_name} -> {value} (HTTP {resp.status})")
    except Exception as e:
        print(f"[ERR] Failed to update {item_name}: {e}")

def run_demo_scenario():
    print("=== Starting Local Edge Simulation (No Cloud) ===")
    post_state("Edge_Internet_Online", "OFF")
    time.sleep(1)

    print("\n1. Simulating temperature drop to 18.5 C (Target is 21.5 C)...")
    post_state("LivingRoom_Temp", "18.5")
    post_state("LivingRoom_Humidity", "48")
    time.sleep(2)

    print("\n2. Simulating motion in living room...")
    post_state("LivingRoom_Motion", "OPEN")
    time.sleep(2)

    print("\n3. Simulating temperature reaching 22.2 C...")
    post_state("LivingRoom_Temp", "22.2")
    time.sleep(2)

    print("\n4. Simulating internet link recovery (syncing buffered events)...")
    post_state("Edge_Internet_Online", "ON")
    print("\n=== Simulation Complete ===")

if __name__ == "__main__":
    run_demo_scenario()
