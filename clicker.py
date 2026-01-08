#!/Users/ljhastr/Projects/clicker/venv/bin/python3
"""Auto-clicker script that clicks until Ctrl+C is pressed."""

import pyautogui
import time
import sys
import argparse

# Disable pyautogui's fail-safe (moving mouse to corner stops it)
# Keep it enabled for safety - move mouse to top-left corner to stop
pyautogui.FAILSAFE = True

def main():
    parser = argparse.ArgumentParser(description="Auto-clicker that clicks until Ctrl+C")
    parser.add_argument("-i", "--interval", type=float, default=0.1,
                        help="Seconds between clicks (default: 0.1)")
    args = parser.parse_args()

    print(f"Auto-clicker started! Interval: {args.interval}s")
    print("Press Ctrl+C to stop.")
    print("(You can also move mouse to top-left corner as emergency stop)")
    print()
    
    click_count = 0
    try:
        while True:
            pyautogui.click()
            click_count += 1
            print(f"\rClicks: {click_count}", end="", flush=True)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print(f"\n\nStopped after {click_count} clicks.")
        sys.exit(0)

if __name__ == "__main__":
    main()
