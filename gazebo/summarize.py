# Summarise every scenario in sim_out/ into one table.
# Usage: python3 summarize.py   ->  prints table and writes sim_out/summary.csv
import csv, statistics
from collections import Counter, defaultdict
from pathlib import Path

rows_out = []
for d in sorted(Path("sim_out").iterdir()):
    f = d / "detections.csv"
    if not f.exists():
        continue
    frames = defaultdict(list); lat = {}
    for r in csv.DictReader(open(f)):
        lat[r["frame"]] = float(r["infer_ms"])
        if r["class"]:
            frames[r["frame"]].append((r["class"], float(r["conf"])))
    n = len(lat)
    if n == 0:
        continue
    # typical (median) count per class across frames
    per_class = defaultdict(list)
    for fr in lat:
        c = Counter(k for k, _ in frames.get(fr, []))
        for k in set(k for v in frames.values() for k, _ in v):
            per_class[k].append(c.get(k, 0))
    confs = defaultdict(list)
    for v in frames.values():
        for k, s in v:
            confs[k].append(s)
    counts = "; ".join(f"{k}={int(statistics.median(v))}" for k, v in sorted(per_class.items())) or "none"
    mconf = "; ".join(f"{k}={statistics.mean(v):.2f}" for k, v in sorted(confs.items())) or "-"
    rows_out.append([d.name, n, counts, mconf, f"{statistics.median(lat.values()):.0f}"])

hdr = ["scenario", "frames", "median_count_per_class", "mean_conf_per_class", "median_infer_ms"]
w = csv.writer(open("sim_out/summary.csv", "w", newline="")); w.writerow(hdr); w.writerows(rows_out)
for r in [hdr] + rows_out:
    print(" | ".join(str(x) for x in r))
