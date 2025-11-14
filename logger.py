import csv
from datetime import datetime
import os

def log_action(user_id, action, amount):
    with open("actions_log.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), user_id, action, amount])


def log_error(message):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(base_dir, "error_log.txt")
    print(f"Trying to write to: {log_path}")
    try:
        with open(log_path, mode="a") as file:
            file.write(f"[{datetime.now()}] ERROR: {message}\n")
        print("Log write successful!")
    except Exception as e:
        print(f"Failed to write log file: {e}")

# Force a test error to log
log_error("This is a test error.")