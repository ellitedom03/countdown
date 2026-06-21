#!/usr/bin/env python3
"""Countdown — Countdown to a date. HamdenTwins Digital. MIT. v1.0.0"""
import sys, time, argparse
from datetime import datetime
V="1.0.0"
def main():
    p = argparse.ArgumentParser(description=f"Countdown v{V}")
    p.add_argument("date",help="Target date (YYYY-MM-DD or YYYY-MM-DD HH:MM)")
    p.add_argument("--live","-l",action="store_true",help="Live updating countdown")
    a = p.parse_args()
    try: target = datetime.fromisoformat(a.date)
    except: target = datetime.strptime(a.date, "%Y-%m-%d")
    if a.live:
        while True:
            delta = target - datetime.now()
            if delta.total_seconds() <= 0: print("\r  ✅ Time's up!              "); break
            d = delta.days; h, rem = divmod(delta.seconds, 3600); m, s = divmod(rem, 60)
            print(f"\r  {d}d {h:02d}h {m:02d}m {s:02d}s", end="", flush=True)
            time.sleep(1)
        print()
    else:
        delta = target - datetime.now()
        d = delta.days; h, rem = divmod(delta.seconds, 3600); m, s = divmod(rem, 60)
        print(f"  {d}d {h:02d}h {m:02d}m {s:02d}s until {a.date}")
if __name__=="__main__": main()
