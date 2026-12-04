"""
build_unlock_launch.py
Master runner to build all launch components for App 01: Unlock.
"""

import subprocess
import sys

scripts = [
    "build_unlock_data_and_engine.py",
    "build_unlock_ui_and_res.py",
    "build_unlock_web_and_kit.py"
]

print("Executing build sequence for App 01: Unlock...")
for s in scripts:
    print(f"\n--- Running {s} ---")
    ret = subprocess.run([sys.executable, s])
    if ret.returncode != 0:
        print(f"Error running {s}")
        sys.exit(ret.returncode)

print("\nApp 01: Unlock generated completely with 100% success!")
