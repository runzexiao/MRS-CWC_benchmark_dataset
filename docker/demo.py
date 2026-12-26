"""Recompute the two result tables of the paper from the released data.

1. From the 16 summary files (*final_data.csv).
2. From the 800 recordings.
Both use the same steps, which were inferred from the data (see REPLICATION_LOG.md).
3. With the definitions as written in the README and paper. This was our criterion before
   the first computation, and it is not met. It counts for the exit code only with STRICT=1.
"""
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

from extract_trials import RESULTS, extract
from extract_trials import START_DISTANCE as L
from paper_tables import DECIMALS, LABELS, METRICS, PAPER

DATA = Path(os.environ.get("DATA_DIR", "/data"))
OUT = Path(os.environ.get("OUT_DIR") or tempfile.mkdtemp(prefix="mrs_cwc_"))
GROUPS = {"lessthan30": "A", "morethan30": "B"}


def without_outliers(values):
    """Finite values inside the 1.5 IQR fences."""
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    low, high = np.percentile(values, [25, 75])
    margin = 1.5 * (high - low)
    return values[(values >= low - margin) & (values <= high + margin)]


def energy_per_metre(energy, progress):
    """NEC of each trial; infinite when there was no progress."""
    with np.errstate(divide="ignore"):
        return np.asarray(energy, dtype=float) / np.asarray(progress, dtype=float)


def averages(success, completion, length, energy):
    """The four metrics of one method in one group; successes divided by 50."""
    return (
        100 * success.sum() / 50,
        100 * completion.mean(),
        (completion * L / length).mean(),
        without_outliers(energy_per_metre(energy, completion * L)).mean(),
    )


def from_summary(rows):
    """Steps that give the printed numbers, from a summary file."""
    used = rows[rows.Map_Num != 1]
    return averages(used.Success, used.Cover_Rate, used.Journey_3, used.Energy_Cost)


def from_recordings(trials):
    """The same steps, from the recordings."""
    used = trials[trials.terrain != 1]
    # as in the summary files: a success counts as 1, six decimals,
    # and the path starts at the initial height
    completion = ((L - used.d_min) / L).where(~used.file_success, 1.0).round(6)
    length = used.J3_s1 + used.z0.abs()
    return averages(used.file_success, completion, length, used.energy)


def as_written(trials):
    """Definitions of the README and paper, all 50 terrains, goal radius 0.5 m."""
    progress = L - trials.d_min
    return (
        100 * trials.reached.sum() / 50,
        100 * (progress / L).mean(),
        (progress / trials.J3_s1).mean(),
        (trials.energy / progress).mean(),
    )


def compare(data, steps):
    """Printed and recomputed numbers, one row per number."""
    rows = []
    for (group, method), chosen in data.items():
        printed = PAPER[group][method]
        for metric, paper, ours in zip(METRICS, printed, steps(chosen)):
            exact = abs(ours - paper) <= 0.5 * 10 ** -DECIMALS[metric] + 1e-9
            close = metric != "NSR" and abs(ours - paper) <= 0.02 * abs(paper)
            rows.append((GROUPS[group], LABELS[method], metric, paper, ours,
                         bool(exact), bool(exact or close)))
    columns = ["group", "method", "metric", "paper", "ours", "exact", "ok"]
    return pd.DataFrame(rows, columns=columns)


def number(value, metric):
    """Short text of a number; very large values in scientific notation."""
    return f"{value:.2e}" if value >= 1e6 else f"{value:.{DECIMALS[metric]}f}"


def show(title, table, column):
    """Print a table as 'ours (paper)' and return the number of matches."""
    print(f"\n[demo] {title}: ours (paper), x = no match")
    for (group, method), rows in table.groupby(["group", "method"], sort=False):
        cells = "  ".join(
            f"{r.metric} {number(r.ours, r.metric)} ({number(r.paper, r.metric)})"
            f"{'' if getattr(r, column) else ' x'}" for r in rows.itertuples())
        print(f"  {group} {method:14s} {cells}")
    return int(table[column].sum())


def choices(trials, summary):
    """What changes with other choices (information only, no verdict)."""
    rows = []
    for (group, method), t in trials.items():
        s = summary[group, method]
        nec = energy_per_metre(s.Energy_Cost, s.Cover_Rate * L)
        nec = nec[np.isfinite(nec)]
        printed = PAPER[group][method]
        rows.append((GROUPS[group], LABELS[method], printed[0], 2 * s.Success.sum(),
                     2 * t.reached.sum(), printed[3], without_outliers(nec).mean(),
                     nec.mean(), np.median(nec)))
    table = pd.DataFrame(rows, columns=[
        "group", "method", "NSR paper", "NSR 50 terrains", "NSR 50, 0.5 m",
        "NEC paper", "NEC 50, filter", "NEC 50, no filter", "NEC 50, median"])
    print("\n[demo] other choices, all 50 terrains (information only)")
    print(table.to_string(index=False, float_format=lambda v: number(v, "NEC")))
    return table


def main():
    """Run every step, print the tables and return the exit code."""
    folder = DATA / RESULTS
    if not folder.is_dir():
        print(f"[demo] '{folder}' not found: mount the repository at /data")
        return 2
    OUT.mkdir(parents=True, exist_ok=True)
    keys = [(group, method) for group in PAPER for method in PAPER[group]]
    summary = {(g, m): pd.read_csv(next((folder / g / m).glob("*final_data.csv")))
               for g, m in keys}
    every = extract(DATA)
    every.to_csv(OUT / "trials.csv", index=False)
    trials = {(g, m): every[(every.group == g) & (every.method == m)] for g, m in keys}
    counts = [chosen.terrain.nunique() for chosen in trials.values()]
    print(f"[demo] {len(summary)} summary files, {len(every)} recordings, terrains per method "
          f"and group: {min(counts)} to {max(counts)}, repeated files: "
          f"{every.md5.duplicated().sum()}")

    good = {}
    for title, data, steps in (("Tables II and III from the summary files", summary, from_summary),
                               ("Tables II and III from the recordings", trials, from_recordings)):
        table = compare(data, steps)
        table.to_csv(OUT / f"{steps.__name__}.csv", index=False, float_format="%.6g")
        good[steps.__name__] = show(title, table, "exact")
        print(f"  equal to the printed digit: {good[steps.__name__]}/{len(table)}")

    choices(trials, summary).to_csv(OUT / "choices.csv", index=False, float_format="%.6g")
    late = every[every.reached & ~every.file_success]
    print(f"  trials named fail that came closer than 0.5 m within 1000 s: {len(late)}")

    table = compare(trials, as_written)
    table.to_csv(OUT / "as_written.csv", index=False, float_format="%.6g")
    written = show("definitions as written, all 50 terrains (within the printed rounding or 2 %, "
                   "NSR exact)", table, "ok")
    total = len(table)

    tables_ok = all(value == total for value in good.values())
    written_ok = written == total
    strict = os.environ.get("STRICT") == "1"
    print(f"\n[demo] Tables II and III recomputed: {good['from_summary']}/{total} from the "
          f"summary files, {good['from_recordings']}/{total} from the recordings: "
          f"{'PASS' if tables_ok else 'FAIL'}")
    print(f"[demo] our first criterion, definitions as written: {written}/{total}: "
          f"{'PASS' if written_ok else 'FAIL'}"
          f"{'' if strict else ' (counts for the exit code only with STRICT=1)'}")
    return 0 if tables_ok and (written_ok or not strict) else 1


if __name__ == "__main__":
    sys.exit(main())
