#!/usr/bin/env python3
"""Measure a finished cut: shot lengths, pacing curve, hook density, loudness.

    python3 ve-workflow/scripts/cut-analysis.py VIDEO [--threshold 10] [--json]

Needs ffmpeg/ffprobe on PATH. Stdlib only.

What it reports (all measured, nothing inferred):
  duration, shot count, average shot length (ASL), median, min/max,
  coefficient of variation (how uneven the rhythm is),
  cuts in the first 3 s and first 10 s (hook density),
  cuts per minute in each tenth of the runtime (pacing curve),
  integrated loudness (LUFS), loudness range (LU), true peak (dBTP).

Interpret the numbers with the skills, not here:
  ve-rhythm-pacing        shot-length norms and what CV means
  ve-sound-music          loudness targets per platform
  ve-edit-review          how to turn these numbers into notes

Scene detection misses dissolves and fades and can fire on flashes or
fast pans. Treat the cut list as a draft: spot-check a few timestamps.
"""
import argparse, json, re, statistics, subprocess, sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", path])
    if r.returncode:
        sys.exit(f"ffprobe failed: {r.stderr.strip()}")
    return float(r.stdout.strip())


def cut_times(path, threshold):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-an",
             "-vf", f"scdet=threshold={threshold}", "-f", "null", "-"])
    return [float(t) for t in re.findall(r"lavfi\.scd\.time:\s*([\d.]+)", r.stderr)]


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
             "-af", "ebur128=peak=true", "-f", "null", "-"])
    summary = r.stderr[r.stderr.rfind("Summary:"):] if "Summary:" in r.stderr else ""
    def grab(label):
        m = re.search(label + r":\s*(-?[\d.]+|-inf)", summary)
        return None if not m or m.group(1) == "-inf" else float(m.group(1))
    return {"integrated_lufs": grab("I"), "range_lu": grab("LRA"), "true_peak_dbtp": grab("Peak")}


def analyse(path, threshold):
    dur = duration(path)
    cuts = cut_times(path, threshold)
    bounds = [0.0] + cuts + [dur]
    shots = [b - a for a, b in zip(bounds, bounds[1:]) if b - a > 0]
    tenths = []
    for i in range(10):
        lo, hi = dur * i / 10, dur * (i + 1) / 10
        n = sum(lo <= c < hi for c in cuts)
        tenths.append(round(n / ((hi - lo) / 60), 1))
    mean = statistics.mean(shots)
    return {
        "file": path,
        "duration_s": round(dur, 2),
        "shots": len(shots),
        "asl_s": round(mean, 2),
        "median_shot_s": round(statistics.median(shots), 2),
        "min_shot_s": round(min(shots), 2),
        "max_shot_s": round(max(shots), 2),
        "cv": round(statistics.pstdev(shots) / mean, 2),
        "cuts_first_3s": sum(c < 3 for c in cuts),
        "cuts_first_10s": sum(c < 10 for c in cuts),
        "cuts_per_min_by_tenth": tenths,
        "cut_times_s": [round(c, 2) for c in cuts],
        "loudness": loudness(path),
    }


def report(a):
    L = a["loudness"]
    curve = " ".join(f"{x:g}" for x in a["cuts_per_min_by_tenth"])
    print(f"{a['file']}  {a['duration_s']}s")
    print(f"  shots {a['shots']}   ASL {a['asl_s']}s   median {a['median_shot_s']}s   "
          f"min {a['min_shot_s']}s   max {a['max_shot_s']}s   CV {a['cv']}")
    print(f"  hook: {a['cuts_first_3s']} cuts in first 3s, {a['cuts_first_10s']} in first 10s")
    print(f"  cuts/min by tenth: {curve}")
    print(f"  loudness: {L['integrated_lufs']} LUFS integrated, LRA {L['range_lu']} LU, "
          f"true peak {L['true_peak_dbtp']} dBTP")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("video")
    p.add_argument("--threshold", type=float, default=10.0,
                   help="scdet threshold 0-100; lower finds more cuts (default 10)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    result = analyse(a.video, a.threshold)
    if a.json:
        print(json.dumps(result, indent=2))
    else:
        report(result)
