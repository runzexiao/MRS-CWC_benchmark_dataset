"""Reduce every raw recording of the paper to one row of per-trial quantities."""
import hashlib
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

GOAL = np.array([9.0, -9.0])  # frame of the recordings: y is mirrored
START_DISTANCE = 9.0 * np.sqrt(2.0)
RADIUS = 0.5
TIME_LIMIT = 1000.0
STRIDES = (1, 4, 10, 40)
RESULTS = "example_simulation_result (paper_data)"


def path_length(points, stride=1):
    """Length of the polyline through every stride-th point (last one kept)."""
    index = np.arange(0, len(points), stride)
    if index[-1] != len(points) - 1:
        index = np.append(index, len(points) - 1)
    return float(np.linalg.norm(np.diff(points[index], axis=0), axis=1).sum())


def read_trial(path):
    """Return the quantities of one recording."""
    path = Path(path)
    outcome, number = re.fullmatch(r"(success|fail)_(\d+)", path.stem).groups()
    raw = path.read_bytes()
    frame = pd.read_csv(path)
    time = frame["Time"].to_numpy()
    xyz = frame[["X", "Y", "Z"]].to_numpy()
    distance = np.linalg.norm(xyz[:, :2] - GOAL, axis=1)
    energy = frame["power_sekibun"].to_numpy()
    in_time = time <= TIME_LIMIT + 1e-6
    row = {
        "group": path.parts[-3],
        "method": path.parts[-2],
        "terrain": int(number),
        "file_success": outcome == "success",
        "md5": hashlib.md5(raw, usedforsecurity=False).hexdigest(),
        "rows": len(frame),
        "nan": int(frame.isna().sum().sum()),
        "t_end": time[-1],
        "dt_min": np.diff(time).min(),
        "dt_max": np.diff(time).max(),
        "reached": bool((distance[in_time] < RADIUS).any()),
        "d_min": distance.min(),
        "d_end": distance[-1],
        "d_column_error": np.abs(distance - frame["distance_2"]).max(),
        "energy": energy[-1],
        "energy_min_step": np.diff(energy).min(),
        "journey_2": frame["journey_2"].iloc[-1],
        "journey_3": frame["journey_3"].iloc[-1],
        "x0": xyz[0, 0],
        "y0": xyz[0, 1],
        "z0": xyz[0, 2],
        "max_step": np.linalg.norm(np.diff(xyz, axis=0), axis=1).max(),
    }
    # the same trial, cut at the first sample closer than 0.5 m (if any)
    hits = np.flatnonzero((distance < RADIUS) & in_time)
    stop = hits[0] if len(hits) else len(frame) - 1
    row["cut_d"] = distance[: stop + 1].min()
    row["cut_energy"] = energy[stop]
    row["cut_J3"] = path_length(xyz[: stop + 1])
    for stride in STRIDES:
        row[f"J3_s{stride}"] = path_length(xyz, stride)
        row[f"J2_s{stride}"] = path_length(xyz[:, :2], stride)
    return row


def extract(data_dir, workers=2):
    """Read all recordings below the results folder."""
    files = sorted(
        str(p) for p in (Path(data_dir) / RESULTS).glob("*/*/*.csv")
        if not p.name.endswith("final_data.csv")
    )
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(read_trial, files, chunksize=8))
    return pd.DataFrame(rows).sort_values(["group", "method", "terrain"])
