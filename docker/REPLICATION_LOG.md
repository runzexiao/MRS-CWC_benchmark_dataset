---
venue: IROS
year: 2025
repo: runzexiao__MRS-CWC_benchmark_dataset
url: https://github.com/runzexiao/MRS-CWC_benchmark_dataset
commit: b605414
paper: "MRS-CWC: A Weakly Constrained Multi-Robot System with Controllable Constraint Stiffness for Mobility and Navigation in Unknown 3D Rough Environments"
languages: Python, CoppeliaSim scenes
ros: none
upstream_docker: none
replication_files: docker/ (Dockerfile, demo.py, extract_trials.py, paper_tables.py, REPLICATION_LOG.md)
base_image: python:3.11-slim
gpu_required: "no"
data: "bundled: 800 recorded trials of the paper (8 methods, 2 x 50 terrains)"
demo: recomputes Tables II and III (64 numbers) from the 800 raw recordings, with the definitions as written and with the recipe that gives the printed numbers
run_command: docker build -t mrs-cwc-eval docker && docker run --rm -v "$PWD":/data:ro mrs-cwc-eval
result: partial
result_detail: "No simulation was repeated (CoppeliaSim needs a licence to be accepted); only the tables were recomputed from the 800 released recordings. With the definitions as written, 13 of 64 numbers of Tables II and III pass our criterion (FAIL). All 64 are reproduced to the printed digit from the authors' own summary files with two steps that the paper does not mention and that we inferred: the first terrain is left out (successes still divided by 50), and NEC leaves out 1.5 IQR outliers; the files themselves set the completion of successful trials to 100 % and start the path length at the initial height. MRS-CWC + TDT keeps the best success rate in group A (98 %), and both MRS-CWC variants in group B (78 and 80 % against at most 52 %)"
fixes: "none needed in the repository; own evaluation scripts, because it has none; goal taken as (9, -9), the frame of the recordings"
image_size: 388 MB
build_minutes: 1
work_minutes: 50
date: "2026-12-25"
---

## Summary

The repository holds CoppeliaSim scenes and all 800 recorded trials of the paper. **We did not run any simulation**: the
CoppeliaSim download asks to accept a licence. We recomputed the two result tables (8 methods x 4 metrics x 2 terrain groups)
from the raw recordings.

- With the definitions written in the README and paper, 13 of 64 numbers agree. This was our criterion, so it is a **FAIL**.
- One single recipe gives **all 64 printed numbers to the last digit**. The recordings are therefore those of the paper,
  but the recipe differs from the text in five points (below). Points 3 and 4 can be seen in the authors' summary files and recordings;
  points 1, 2 and 5 are our inference, because no document or script states them.
- The main conclusion holds either way: MRS-CWC + TDT has the highest success rate in group A (98 %, next 96 %), and the two
  MRS-CWC variants lead clearly in group B (78 and 80 %, next 52 %).

The result is **partial**: the tables follow from the data only with undocumented steps, and the simulations are not repeated.

## Repository

- One branch (`main`), no evaluation script, one open issue (unrelated: hosting on Hugging Face). The README cites a LICENSE file
  that is missing, and `simulation_controller.py`, whose real name is `simlulation_controller.py`.
- Its only script starts a trial in the simulator, so no script of the authors could be run here.
- Paper: arXiv 2503.11461v1. The IROS version was not compared.

## Steps

1. Tables II and III read from the PDF text and from the page image; both agree.
2. Criterion written before any metric was computed (`CRITERION.txt`): definitions as written, all 50 terrains; NSR exactly equal,
   NCR, NEF and NEC within the printed rounding or 2 %. Known before: the number of files named success and fail.
   The criterion was not changed after the FAIL.
3. First computation: FAIL. NSR was 2 points too high for most methods. Leaving out terrain 1 explained NSR, NCR and NEF at once.
   For NEC we tried a list of 47 outlier filters with 4 denominators, with and without terrain 1; one (1.5 IQR on NEC) matched all 16
   values, the next best 9.
4. Runs: the first demo run gave 63 of 64 to the digit (6530.1 for 6530.0). The completion rate is now rounded to 6 decimals, as in the
   authors' summary files, which gives 64. Two further runs are identical.
   All runs on the CPU only.

## Result

Final output of the first version of the demo (excerpt; the demo of this branch prints it differently, see "Test of this branch"):

```
[demo] 800 recordings, terrains per method and group: 50 to 50, repeated files: 0
[demo] trials named fail that came closer than 0.5 m in time: 7
literal:       cells within criterion 13/64, to the printed digit 4: {'NSR': 4, 'NCR': 9, 'NEF': 0, 'NEC': 0}
paper_recipe:  cells within criterion 64/64, to the printed digit 64: {'NSR': 16, 'NCR': 16, 'NEF': 16, 'NEC': 16}
[demo] RESULT: FAIL (criterion: definitions as written, 13/64 cells)
```

Definitions as written, ours (paper):

| Group | Method | NSR % | NCR % | NEF | NEC J/m |
| --- | --- | --- | --- | --- | --- |
| A | MRS-CWC + TDT | 98.0 (96.0) | 96.4 (98.2) | 0.827 (0.775) | 733.4 (269.0) |
| A | MRS-CWC + A\* | 96.0 (94.0) | 93.7 (97.5) | 0.790 (0.755) | 960.0 (277.1) |
| A | MRS-MJ + TDT | 96.0 (94.0) | 95.8 (97.7) | 0.743 (0.701) | 72894.9 (267.6) |
| A | MRS-MJ + A\* | 94.0 (92.0) | 93.7 (97.4) | 0.735 (0.707) | 72264.3 (258.9) |
| A | MRS-CS + TDT | 90.0 (88.0) | 91.8 (93.4) | 0.772 (0.723) | 1817.5 (261.8) |
| A | MRS-CS + A\* | 96.0 (94.0) | 92.7 (96.4) | 0.787 (0.753) | 9869.4 (273.6) |
| A | MRS-D + TDT | 64.0 (62.0) | 78.3 (79.1) | 0.565 (0.531) | 1.6e+17 (286.0) |
| A | MRS-D + A\* | 66.0 (64.0) | 77.9 (80.1) | 0.560 (0.539) | 8.4e+16 (409.0) |
| B | MRS-CWC + TDT | 78.0 (74.0) | 89.0 (90.3) | 0.353 (0.336) | 2229.6 (754.5) |
| B | MRS-CWC + A\* | 80.0 (78.0) | 85.7 (88.6) | 0.383 (0.371) | 63187.7 (639.7) |
| B | MRS-MJ + TDT | 44.0 (38.0) | 67.7 (67.8) | 0.214 (0.200) | 698951.0 (3332.5) |
| B | MRS-MJ + A\* | 52.0 (52.0) | 69.9 (73.2) | 0.255 (0.248) | 786189.0 (2711.3) |
| B | MRS-CS + TDT | 50.0 (40.0) | 73.5 (73.8) | 0.272 (0.253) | 4313.4 (1797.3) |
| B | MRS-CS + A\* | 48.0 (48.0) | 68.0 (69.5) | 0.280 (0.273) | 263506.0 (2340.5) |
| B | MRS-D + TDT | 0.0 (0.0) | 20.2 (20.4) | 0.058 (0.054) | 4.6e+17 (6530.0) |
| B | MRS-D + A\* | 0.0 (0.0) | 20.4 (20.6) | 0.050 (0.046) | 7.1e+17 (8909.7) |

**The recipe that gives the printed numbers**

1. Terrain 1 is left out in every method and both groups. The successes of the other 49 are still divided by 50, so NSR is 2 points low
   wherever terrain 1 was a success (12 of the 14 methods with any success). A header row read as data, or a similar slip, could explain it; this is a guess.
2. NCR, NEF and NEC are means over these 49.
3. A successful trial counts as 100 % completion, although the robot stops 0.25 or 0.5 m before the goal.
4. The path length is 3D and starts at |Z(0)|, not at 0. This lengthens the path by 8 % (group A) and 6 % (group B) on average.
5. NEC leaves out values outside the 1.5 IQR fences, and trials without progress. In group B it removes only failed trials, for example 6 of 12
   for MRS-CWC + TDT (754.5 J/m; 2229.6 with all 50 trials). The paper calls it the average over 50 trials.

**Checks on the raw data**

- 800 trials, 50 per method and group, no missing or repeated file, no empty value, constant step of 0.025 s.
  The summary files of the authors agree with the recordings (1e-5 or better).
- The initial height is identical for the 8 methods on all 100 terrains, so they used the same terrains.
- **The goal radius is not the same for all methods.** Successful TDT runs end at 0.25 m, A\* runs at 0.5 m. The paper states 0.5 m.
  Seven TDT trials in group B are named fail but came closer than 0.5 m in time: 4 MRS-CS, 2 MRS-MJ, 1 MRS-CWC.
  With 0.5 m for all, group B gives MRS-CS + TDT 50 % (paper 40), MRS-MJ + TDT 44 % (38), MRS-CWC + TDT 78 % (74).
- Path length depends on the sampling: from every step to every 40th step (1 s), the mean over group B falls from 49.3 to 43.3 m for
  MRS-CWC + TDT and from 59.9 to 40.2 m for MRS-MJ + TDT.
- Energy: only the running integral is recorded, not torque and speed of the 12 wheels, so the integral itself could not be checked.
  Five MRS-D trials have more than 1e5 J (up to 4.5e8 J), probably numerical blow-ups of the simulation.
- 26 trials end as fail before 1000 s, all others at 1000 s or at the goal.
- The paper has no statistical tests.

**Terrains**

- The files hold wave parameters, not height maps: 50 for group B, 80 for group A. The first 50 rows are the ones used
  (initial heights correlate with the formula, 0.79; not with the last 50 rows).
- The scale of the waves is not given. We fitted the formula of the paper to the recorded heights of 16 terrains (R2 = 0.967, so approximate).
  With this law all 50 terrains of group B have a mean slope above 30 deg, but only 35 of 50 in group A are below 30 deg.
  With the mean slope along one axis, 49 or 50 of group A are below, but then only 35 to 38 of group B are above
  (45 to 49 with wave constants rounded to 4/3, 4, 10 and amplitudes 10, 5, 1, which fits the one-axis definition better).
  The group limits are therefore **not confirmed**; the authors' definition of average slope is not documented.
- The scenes are packed binary files; the controllers inside them could not be read.

## How to reproduce

```bash
git clone -b osrr-replication https://github.com/OpenSourceRoboticsRepos/runzexiao__MRS-CWC_benchmark_dataset.git
cd runzexiao__MRS-CWC_benchmark_dataset
docker build -t mrs-cwc-eval -f Dockerfile docker
docker run --rm -v "$PWD":/data:ro mrs-cwc-eval
```

This is the first version of the demo, on the fork. Its last line says FAIL, because the criterion is the definitions as written; the line
before it gives the score of the inferred recipe. For the version of this branch, see the next section.

## Test of this branch

```bash
docker build -t mrs-cwc-eval docker
docker run --rm -v "$PWD":/data:ro mrs-cwc-eval                 # exit code 0
docker run --rm -e STRICT=1 -v "$PWD":/data:ro mrs-cwc-eval     # exit code 1, see below
```

Compared with the first version, the Dockerfile is in `docker/`, matplotlib (not used) is gone, and the demo now shows the recomputed tables
first. The computations and all limits are the same.

```
[demo] Tables II and III recomputed: 64/64 from the summary files, 64/64 from the recordings: PASS
[demo] our first criterion, definitions as written: 13/64: FAIL (counts for the exit code only with STRICT=1)
```

Our first criterion was set before the first computation, and it is still not met.

Further checks for this branch:

- **First row.** Among the 50 possible choices of one terrain to leave out, only terrain 1 gives 64 of 64 (the next best gives 32).
  Reading the summary files with pandas and one row too many skipped, `pd.read_csv(f, skiprows=1)`, also gives 64 of 64: the first data row is
  then taken as the header. This shows that a small slip is enough, not that it happened. Dividing the successes by 49 gives 50 of 64.
- **All 50 terrains** make the success rate 2 points higher in 12 of 16 cases, and equal in 4. It is never lower.
- **Goal radius.** The paper and the README give 0.5 m only. `simlulation_controller.py` does not contain a radius, and the text of the scripts
  inside the scene files is encoded, so we could not read it. In the recordings, successful TDT trials end at 0.236 to 0.250 m and A\* trials
  at 0.488 to 0.500 m.
- **NEC.** The arXiv version (v1, the only one there), the README and the project page do not mention a filter. The mean is very sensitive, because
  E is divided by the progress, which is nearly zero in some trials (completion of 0.00005 in one MRS-CS trial, and exactly 0 in 21 MRS-D trials).
  Of the 49 trials, 2 to 8 per method and group are left out, and 15 and 16 for MRS-D in group B (these counts include the trials with
  zero progress). In group A some of them are successful trials (12 in total), in group B none.
- **Order of the methods in NEC.** Group B: both MRS-CWC variants are the lowest with the filter and with the median. For successful trials only, the values are close:
  638 and 688 J/m for MRS-CWC, 650 for MRS-CS + TDT, which has about half as many successes.
  In group A the choice matters for MRS-D: 286.0 and 409.0 J/m with the filter are the highest values, but its medians, 155 and 151 J/m, are the
  lowest (all others: 245 to 266).
- One detail of the text: it gives 92 to 96 % success for the six methods with constraints in group A, and Table II has 88.0 for MRS-CS + TDT.

All 50 terrains, from the summary files (NSR in %, NEC in J/m; trials with zero progress left out of NEC):

| Group | Method | NSR paper | NSR | NSR, 0.5 m for all | NEC paper | NEC, filter | NEC, no filter | NEC, median |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | MRS-CWC + TDT | 96.0 | 98 | 98 | 269.0 | 268.1 | 728.0 | 265.4 |
| A | MRS-CWC + A\* | 94.0 | 96 | 96 | 277.1 | 275.7 | 949.2 | 266.1 |
| A | MRS-MJ + TDT | 94.0 | 96 | 96 | 267.6 | 254.8 | 72797.2 | 253.5 |
| A | MRS-MJ + A\* | 92.0 | 94 | 94 | 258.9 | 258.8 | 72161.7 | 244.7 |
| A | MRS-CS + TDT | 88.0 | 90 | 90 | 261.8 | 259.9 | 1812.7 | 260.9 |
| A | MRS-CS + A\* | 94.0 | 96 | 96 | 273.6 | 270.9 | 9870.3 | 261.2 |
| A | MRS-D + TDT | 62.0 | 64 | 64 | 286.0 | 255.8 | 776.0 | 155.2 |
| A | MRS-D + A\* | 64.0 | 66 | 66 | 409.0 | 402.9 | 316793.8 | 151.4 |
| B | MRS-CWC + TDT | 74.0 | 76 | 78 | 754.5 | 707.9 | 2219.2 | 569.7 |
| B | MRS-CWC + A\* | 78.0 | 80 | 80 | 639.7 | 640.5 | 63148.8 | 603.3 |
| B | MRS-MJ + TDT | 38.0 | 40 | 44 | 3332.5 | 3277.4 | 698225.5 | 3278.3 |
| B | MRS-MJ + A\* | 52.0 | 52 | 52 | 2711.3 | 2938.5 | 785330.8 | 1842.9 |
| B | MRS-CS + TDT | 40.0 | 42 | 50 | 1797.3 | 1771.2 | 4307.9 | 1556.9 |
| B | MRS-CS + A\* | 48.0 | 48 | 48 | 2340.5 | 2339.6 | 264207.5 | 1625.9 |
| B | MRS-D + TDT | 0.0 | 0 | 0 | 6530.0 | 6673.9 | 1.47e+07 | 7407.5 |
| B | MRS-D + A\* | 0.0 | 0 | 0 | 8909.7 | 7848.1 | 1.89e+06 | 6841.2 |

## Limitations / notes

- No simulation, no controller and no prototype experiment was tested. We only show that the tables follow from the released recordings.
- The recipe is an inference. It matches 64 numbers, and the outlier filter was found by a search.
- The terrain fit was exploratory and is not part of the demo.

## Reviewer note (2026-12-25)

- **All 64 numbers were computed again with an own script**, in two ways. From the authors' 16 summary files (`*final_data*.csv`), without the first row: 64 of 64 to the printed digit. From the 800 recordings: 63 of 64 (6530.1 for 6530.0, rounding).
- **Text corrected: two of the five steps are not hidden.** The summary files give a completion of exactly 1 for every successful trial, and the path column of the recordings starts at the initial height. Only two choices are not visible anywhere: the first row is not used, and outliers are removed for NEC.
- The missing first row may be a slip when the file is read (for example the header taken away twice). It makes the authors' own success rates look 2 points **worse**, not better.
- Confirmed: successful TDT trials end at 0.24 to 0.25 m from the goal and A* trials at 0.49 to 0.50 m; seven trials named fail came within 0.5 m (0.257 to 0.489 m). With one radius for all, the baselines gain more than MRS-CWC in group B, but its lead stays (78 and 80 % against at most 52 %).
- The terrain slopes were not checked again; they depend on a fit and on the definition of the average slope.
- `partial` stays: the released data are those of the paper, but the criterion with the written definitions failed and no simulation was run.
