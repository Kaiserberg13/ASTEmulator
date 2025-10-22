import json
import os
import subprocess
from utils.logger import log
from interpreters import python_runner, node_runner, cpp_runner, java_runner

TOOLS_DIR = "tools"

def load_info(tool_path):
    info_file = os.path.join(tool_path, "info.json")
    if not os.path.exists(info_file):
        log(f"[!] info.json not found in {tool_path}")
        return None
    with open(info_file, "r", encoding="utf-8") as f:
        return json.load(f)

def run_tool(tool_name):
    tool_path = os.path.join(TOOLS_DIR, tool_name)
    info = load_info(tool_path)
    if not info:
        return

    lang = info.get("language")
    log(f"→ Running {tool_name} ({lang})")

    if lang == "python":
        python_runner.run(tool_path, info)
    elif lang == "node":
        node_runner.run(tool_path, info)
    elif lang == "cpp":
        cpp_runner.run(tool_path, info)
    elif lang == "java":
        java_runner.run(tool_path, info)
    else:
        log(f"[x] Unknown language: {lang}")

if __name__ == "__main__":
    tools = [d for d in os.listdir(TOOLS_DIR) if os.path.isdir(os.path.join(TOOLS_DIR, d))]
    print("Available tools:")
    for i, t in enumerate(tools):
        print(f"{i+1}. {t}")

    choice = int(input("Select tool: ")) - 1
    run_tool(tools[choice])
