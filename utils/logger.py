# utils/logger.py
import datetime
from config import LOG_FILE

def log(message):
    timestamp = datetime.datetime.now().isoformat()
    line = f"{timestamp} {message}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")
