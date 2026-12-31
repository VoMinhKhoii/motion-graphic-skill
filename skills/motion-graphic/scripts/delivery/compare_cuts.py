#!/usr/bin/env python3
"""compare_cuts.py: check that two exports of one edit run on the same timing (16:9 against 4:5, a re-render
against the approved master).

Usage:
  compare_cuts.py approved.mp4 new.mp4 [--starts 0,21.35,22.8,...] [--tolerance 1]

  --starts     scene start times in seconds, so a slipped scene is named. Without it the film is cut into 5 s parts.
  --tolerance  how many frames a scene may slip before it fails (default 1)

It compares frame counts, frame rates and the audio stream (copied packets, so only an identical encode matches),
then lines up how much the picture moves from frame to frame. Framing and size do not matter, timing does.
A scene with almost no motion, or whose motion does not line up at any offset, prints "unclear": look at it.
Exit code 1 if the frame count or rate differs or any scene slips, 2 if nothing slipped but a scene is unclear.
Different audio is printed, not failed.
Needs ffmpeg and numpy.
"""
import argparse, subprocess, sys
import numpy as np

WINDOW = 20  # frames searched either way
MIN_MATCH = 0.75


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                          'stream=width,height,r_frame_rate,nb_read_packets', '-of', 'default=nw=1', path],
                         capture_output=True, text=True, check=True).stdout
    d = dict(line.split('=') for line in out.split())
    num, den = map(int, d['r_frame_rate'].split('/'))
    return int(d['nb_read_packets']), num / den, int(d['width']), int(d['height'])


def audio_hash(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-c', 'copy', '-f', 'md5', '-'],
                       capture_output=True, text=True)
    return r.stdout.strip() or None


def motion(path, w, h):
    """Mean grey-level change between neighbouring frames, on a copy about 100 px on its short side."""
    k = 100 / min(w, h)
    w, h = round(w * k), round(h * k)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf', f'scale={w}:{h},format=gray',
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    last, out = None, []
    while len(raw := p.stdout.read(w * h)) == w * h:
        f = np.frombuffer(raw, np.uint8).astype(np.float32)
        if last is not None:
            out.append(np.abs(f - last).mean())
        last = f
    return np.array(out)


def best_lag(a, b, s, e):
    """Frames b runs behind a over [s, e), and how well the two line up there (correlation)."""
    x, best = a[s:e], (-1.0, 0)
    for lag in range(-WINDOW, WINDOW + 1):
        i, j = max(s, -lag), min(e, len(a), len(b) - lag)
        u, v = a[i:j], b[i + lag:j + lag]
        if j - i > 0.6 * len(x) and u.std() > 1e-6 and v.std() > 1e-6:
            best = max(best, (float(np.corrcoef(u, v)[0, 1]), lag))
    return best[1], best[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('a'); ap.add_argument('b'); ap.add_argument('--starts'); ap.add_argument('--tolerance', type=int, default=1)
    o = ap.parse_args()
    (na, fa, wa, ha), (nb, fb, wb, hb) = probe(o.a), probe(o.b)
    ok = na == nb and fa == fb
    print(f'{wa}x{ha} {na} frames at {fa:g} fps | {wb}x{hb} {nb} frames at {fb:g} fps: {"same length" if ok else "DIFFERENT"}')
    ha_, hb_ = audio_hash(o.a), audio_hash(o.b)
    print('audio:', 'none in one file' if not (ha_ and hb_) else 'identical' if ha_ == hb_ else 'different encode or mix')
    if fa != fb:
        return 1
    a, b = np.log1p(motion(o.a, wa, ha)), np.log1p(motion(o.b, wb, hb))
    starts = [float(t) for t in o.starts.split(',')] if o.starts else list(np.arange(0, na / fa - 1, 5))
    edges = [round(t * fa) for t in starts] + [min(len(a), na)]
    unclear = 0
    for i, (s, e) in enumerate(zip(edges, edges[1:]), 1):
        lag, match = best_lag(a, b, s, e)
        if match < MIN_MATCH:
            word, unclear = 'unclear', unclear + 1
        elif abs(lag) > o.tolerance:
            word, ok = 'SLIPPED', False
        else:
            word = 'ok'
        print(f'  {i:2d}  {s / fa:7.2f}-{e / fa:7.2f} s  lag {lag:+3d} frames  match {match:.2f}  {word}')
    print('timing differs' if not ok else f'no slips found, {unclear} unclear' if unclear else 'same timing')
    return 1 if not ok else 2 if unclear else 0


if __name__ == '__main__':
    sys.exit(main())
