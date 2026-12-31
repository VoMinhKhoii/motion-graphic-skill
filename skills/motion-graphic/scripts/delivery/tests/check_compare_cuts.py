#!/usr/bin/env python3
"""check_compare_cuts.py: run compare_cuts.py on small synthetic films with known timing.

Usage: check_compare_cuts.py    (writes to a temporary folder; exit 1 if a case gives the wrong answer)
"""
import os, subprocess, sys, tempfile

TOOL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'compare_cuts.py')


def film(path, size, late=0.0, dur=8):
    """A box that jumps at irregular times. From second 4 on, `late` delays it."""
    w, h = map(int, size.split('x'))
    t = f'(t-{late}*gte(t,4))'
    x = f"(iw-iw/4)*(0.5+0.5*sin({t}*{t}*1.7))"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=white:s={size}:r=30:d={dur}',
                    '-f', 'lavfi', '-i', f'color=c=black:s={w // 4}x{h // 4}:r=30:d={dur}',
                    '-filter_complex', f"[0][1]overlay=x='{x.replace('iw', str(w))}':y={h // 3}", '-pix_fmt', 'yuv420p', path], check=True)


def main():
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        p = lambda n: os.path.join(d, n + '.mp4')
        film(p('wide'), '640x360'); film(p('feed'), '360x450'); film(p('late'), '640x360', late=0.2); film(p('short'), '640x360', dur=7)
        for name, a, b, want, text in [('same edit, two ratios', 'feed', 'wide', 0, 'same timing'),
                                       ('second scene 6 frames late', 'feed', 'late', 1, 'lag  +6'),
                                       ('one second missing', 'feed', 'short', 1, 'DIFFERENT')]:
            r = subprocess.run([sys.executable, TOOL, p(a), p(b), '--starts', '0,4'], capture_output=True, text=True)
            good = r.returncode == want and text in r.stdout
            bad += not good
            print('ok  ' if good else 'FAIL', name)
            if not good:
                print(r.stdout, r.stderr)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
