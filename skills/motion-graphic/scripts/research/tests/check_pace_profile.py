#!/usr/bin/env python3
"""check_pace_profile.py: run pace_profile.py on a small synthetic film with known rests.

Usage: check_pace_profile.py    (writes to a temporary folder; exit 1 if a number is wrong)
"""
import os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pace_profile import profile, still_frames

MOVING = [(0, 2), (3, 4), (4.3, 5), (7, 10)]  # rests: 2-3 and 5-7. The 0.3 s stop at 4 is too short to count.


def main():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, 'film.mp4')
        moving = '+'.join(f'(between(t,{a},{b})*(t-{a})+gt(t,{b})*{b - a})' for a, b in MOVING)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=white:s=640x360:r=30:d=10',
                        '-f', 'lavfi', '-i', 'color=c=black:s=60x360:r=30:d=10',
                        '-filter_complex', f"[0][1]overlay=x='80*({moving})':y=0", '-pix_fmt', 'yuv420p', path], check=True)
        still, per_min, rest, longest, run, start = profile(still_frames(path))
    bad = 0
    for name, got, want, slack in [('rests a minute', per_min, 12, 0.5), ('median rest', rest, 1.5, 0.1), ('longest rest', longest, 2, 0.1),
                                   ('longest run', run, 3, 0.1), ('longest run starts at', start, 7, 0.1), ('still share', still, 33, 2)]:
        good = abs(got - want) <= slack
        bad += not good
        print('ok  ' if good else 'FAIL', f'{name}: {got:.2f}, expected {want}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
