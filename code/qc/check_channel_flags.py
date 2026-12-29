"""Verify the channel flags in this release against the SNIRF measurements.

Run with Python 3, h5py and NumPy after obtaining the recordings.
For the low-light flag only the level is checked; the two heartbeat tests described in README.md are not repeated.
"""
import csv
from collections import Counter
from pathlib import Path

import h5py
import numpy as np

LOW_LIGHT = "Low light: below 1% of the usual level in recording for at least half of the time, no heartbeat found"

def check(recording):
    table = recording.with_name(recording.name.replace("_nirs.snirf", "_channels.tsv"))
    with table.open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    with h5py.File(recording, "r") as snirf:
        data = snirf["nirs/data1"]
        samples = data["dataTimeSeries"][:]
        times = data["time"][:].ravel()
        wavelengths = snirf["nirs/probe/wavelengths"][:].ravel()
        if samples.shape[1] != len(rows) or not np.isfinite(samples).all():
            raise ValueError(f"Unexpected dimensions or nonfinite data in {recording}")
        for index, row in enumerate(rows, start=1):
            measurement = data[f"measurementList{index}"]
            source = int(measurement["sourceIndex"][()])
            detector = int(measurement["detectorIndex"][()])
            wave = int(measurement["wavelengthIndex"][()])
            if (f"S{source}", f"D{detector}", wavelengths[wave - 1]) != (
                row["source"], row["detector"], float(row["wavelength_nominal"])
            ):
                raise ValueError(f"Channel order mismatch in {table} at {index}")

    sd = samples.std(axis=0)
    threshold = 0.01 * np.median(sd)
    usual = np.median(np.median(samples, axis=0))
    rate = round(1 / np.median(np.diff(times)))
    windows = samples[: len(samples) // rate * rate].reshape(-1, rate, samples.shape[1]).mean(axis=1)
    dark = (windows < 0.01 * usual).mean(axis=0) >= 0.5
    counts = Counter()
    for index, (row, channel) in enumerate(zip(rows, samples.T), start=1):
        boundaries = np.flatnonzero(np.diff(channel) != 0) + 1
        longest = np.diff(np.r_[0, boundaries, len(channel)]).max()
        reasons = []
        if sd[index - 1] < threshold:
            reasons.append("Low signal: SD below 1% of median channel SD in recording")
            counts["low"] += 1
        if longest >= 12:
            reasons.append(f"Partial flatline: longest constant segment {longest} samples")
            counts["flat"] += 1
        if not reasons and dark[index - 1]:
            if row["status"] == "bad":
                reasons.append(LOW_LIGHT)
                counts["low_light"] += 1
            else:
                counts["dark_but_marked_good"] += 1
        expected = ("bad", ". ".join(reasons)) if reasons else ("good", "n/a")
        if (row["status"], row["status_description"]) != expected:
            raise ValueError(f"Flag mismatch in {table} at {index}")
        counts[expected[0]] += 1
    counts["affected_recordings"] = int(counts["bad"] > 0)
    return counts


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    recordings = sorted(root.glob("sub-*/nirs/*_nirs.snirf"))
    if len(recordings) != 202:
        raise ValueError("Expected 202 recordings")
    totals = Counter()
    for recording in recordings:
        totals.update(check(recording))
    print(dict(totals))
