#!/Users/ljhastr/Projects/clicker/venv/bin/python3
"""Auto-clicker script that clicks until Ctrl+C is pressed."""

import pyautogui
import time
import sys

# Disable pyautogui's fail-safe (moving mouse to corner stops it)
# Keep it enabled for safety - move mouse to top-left corner to stop
pyautogui.FAILSAFE = True

CLICK_INTERVAL = 0.1  # seconds between clicks

def main():
    print("Auto-clicker started! Press Ctrl+C to stop.")
    print("(You can also move mouse to top-left corner as emergency stop)")
    print()
    
    click_count = 0
    try:
        while True:
            pyautogui.click()
            click_count += 1
            print(f"\rClicks: {click_count}", end="", flush=True)
            time.sleep(CLICK_INTERVAL)
    except KeyboardInterrupt:
        print(f"\n\nStopped after {click_count} clicks.")
        sys.exit(0)

if __name__ == "__main__":
    main()
