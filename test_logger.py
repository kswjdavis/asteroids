from logger import log_event
import sys
import os

print("Testing logger...")
try:
    log_event("test_event", message="hello")
    print("Logged event.")
except Exception as e:
    print(f"Error logging: {e}")

if os.path.exists("game_events.jsonl"):
    print("File created successfully.")
    with open("game_events.jsonl", "r") as f:
        print(f"File content: {f.read()}")
else:
    print("File NOT created.")
