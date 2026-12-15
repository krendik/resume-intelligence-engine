"""Summarize an exported simulation CSV. No external packages required."""
import argparse
import csv
import json
import math
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def report(rows, threshold=5):
    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Expected a positive finite threshold")
    series = defaultdict(dict)
    for row in rows:
        name = row["station"].strip()
        minute = int(row["minute"])
        value = Decimal(row["tvoc_ppm"])
        if not name or minute < 0 or not value.is_finite() or value < 0:
            raise ValueError("Invalid station, minute or TVOC value")
        if minute in series[name]:
            raise ValueError(f"Duplicate minute {minute} at {name}")
        series[name][minute] = value
    if not series:
        raise ValueError("No observations")
    results = {}
    for name, data in sorted(series.items()):
        active = False
        events = high = valid = 0
        for minute in sorted(data):
            window = range(minute - 4, minute + 1)
            if not all(t in data for t in window):
                active = False
                continue
            valid += 1
            elevated = sum(data[t] for t in window) >= Decimal(str(threshold)) * 5
            high += elevated
            events += elevated and not active
            active = elevated
        results[name] = dict(samples=len(data), start=min(data), end=max(data),
                             missing_minutes=max(data)-min(data)+1-len(data),
                             mean_ppm=float(sum(data.values()) / len(data)),
                             peak_ppm=float(max(data.values())), valid_windows=valid,
                             elevated_windows=high, episodes=events)
    return {"synthetic": True, "threshold_ppm": threshold, "window_minutes": 5,
            "stations": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--threshold", type=float, default=5)
    args = parser.parse_args()
    with args.file.open(encoding="utf-8-sig", newline="") as source:
        print(json.dumps(report(csv.DictReader(source), args.threshold), indent=2, allow_nan=False))
