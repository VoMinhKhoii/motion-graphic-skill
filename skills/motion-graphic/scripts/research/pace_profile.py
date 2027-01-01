#!/usr/bin/env python3
"""pace_profile.py: how a film spends its time between moving and resting, next to the references it should feel like.

Usage:
  pace_profile.py film.mp4 [more.mp4 ...]
  pace_profile.py film.mp4 --ref grok1.mp4 grok2.mp4 grok3.mp4

Every film is read at 30 fps on a copy of about 130,000 pixels, whatever its size or ratio. A frame is still when
fewer than 0.5% of those pixels change by more than 16 of 255 grey levels, so typing in a small field can count as
still. A rest is at least 0.5 s of still frames in a row.

  still      share of the film that is still
  rests/min  how often it stops
  rest       the median rest, in seconds
  longest    the longest rest
  no rest    the longest stretch without one, and the second it starts at

With --ref it also prints the median of the references. A low-bitrate copy of a film is good enough to measure.
It cannot read typing speed or the pause before a tap: time those by hand (references/pacing.md).
Needs ffmpeg and numpy.
"""
import argparse, os, subprocess, sys
import numpy as np

FPS, PIXELS, STEP, SHARE, REST = 30, 130_000, 16, 0.005, 0.5


def still_frames(path):
    size = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                           '-of', 'csv=p=0:s=x', path], capture_output=True, text=True, check=True).stdout.split()[0]
    w, h = map(int, size.split('x')[:2])
    k = (PIXELS / (w * h)) ** 0.5
    w, h = round(w * k), round(h * k)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf',
                          f'fps={FPS},scale={w}:{h}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    last, out = None, []
    while len(raw := p.stdout.read(w * h)) == w * h:
        f = np.frombuffer(raw, np.uint8).astype(np.int16)
        if last is not None:
            out.append((np.abs(f - last) > STEP).mean() < SHARE)
        last = f
    if p.wait() or not out:
        sys.exit(f'could not read {path}')
    return np.array(out)


def profile(still):
    """still %, rests a minute, median rest, longest rest, longest stretch without a rest, where that stretch starts."""
    edges = np.flatnonzero(np.diff(np.r_[False, still, False]))
    rests = [(s, e) for s, e in zip(edges[::2], edges[1::2]) if e - s >= REST * FPS]
    lengths = [(e - s) / FPS for s, e in rests] or [0.0]
    marks = np.r_[0, np.array(rests, int).reshape(-1), len(still)] / FPS
    runs = np.diff(marks)[::2]
    i = int(runs.argmax())
    return [still.mean() * 100, len(rests) / (len(still) / FPS / 60), float(np.median(lengths)), max(lengths), float(runs[i]), float(marks[::2][i])]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('films', nargs='+'); ap.add_argument('--ref', nargs='+', default=[])
    o = ap.parse_args()
    print(f'{"":32s} {"length":>7s} {"still":>6s} {"rests/min":>10s} {"rest":>6s} {"longest":>8s} {"no rest":>8s}')

    def row(name, length, p):
        where = f' from {p[5]:.1f}s' if len(p) > 5 else ''
        print(f'{name[:32]:32s} {length:6.1f}s {p[0]:5.0f}% {p[1]:10.0f} {p[2]:5.2f}s {p[3]:7.2f}s {p[4]:7.2f}s{where}', flush=True)

    refs = []
    for path in o.films + o.ref:
        still = still_frames(path)
        refs += [[len(still) / FPS, *profile(still)]] if path in o.ref else []
        row(os.path.basename(path), len(still) / FPS, profile(still))
    if refs:
        m = np.median(refs, axis=0)
        row(f'median of {len(refs)} references', m[0], m[1:6])


if __name__ == '__main__':
    main()
