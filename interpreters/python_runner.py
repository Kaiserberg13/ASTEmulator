import os
import subprocess
from utils.logger import log

def run(path, info):
    entry = info.get("entry", "tool.py")
    script_path = os.path.join(path, entry)

    if not os.path.exists(script_path):
        log(f"[x] Script not found: {script_path}")
        return

    log(f"[*] Running Python tool: {entry}")

    try:
        subprocess.run(["python", entry], cwd=path, check=True)
    except FileNotFoundError:
        log("[x] Python not found! Please install Python and add it to PATH.")
    except subprocess.CalledProcessError as e:
        log(f"[x] Error executing {entry}: {e}")
