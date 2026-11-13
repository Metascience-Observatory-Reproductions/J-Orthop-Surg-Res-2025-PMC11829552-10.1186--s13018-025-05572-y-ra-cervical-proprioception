"""Regenerate the numeric columns of Supplementary Material 1 of PMC11829552 from np.random.seed(0).

Paper: "Cervical proprioception, postural control, and pain: unraveling the interconnected
challenges in rheumatoid arthritis", J Orthop Surg Res 2025; 20: 169.
https://doi.org/10.1186/s13018-025-05572-y

The supplementary workbook (13018_2025_5572_MOESM1_ESM.xlsx, sheet "Sheet1", transcribed in
moesm1_sheet1.csv) has 82 RA rows followed by 82 control rows. Its 19 numeric blocks (1,558 cells)
are consecutive blocks of ONE stream: seed once, skip 164 standard-normal draws, then draw
np.random.normal(mean, sd, 82) for each block in the order of the rows of the paper's Tables 1 and 2.
(mean, sd) are the "Mean (SD)" / "Mean +- SD" values printed in those tables.

Writes compare.csv (published, generated, diff for every numeric cell) and exits non-zero unless
every cell agrees with the published value to a relative difference of 1e-15 (the workbook stores
about 16 significant digits).

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 82                 # participants per group
SKIP = 164             # standard-normal draws taken before the first block (stream positions 0-163)
REL_TOL = 1e-15        # relative agreement required of every cell

# --- the generating recipe, in stream order -------------------------------------------------
# (spreadsheet column, group, mean, sd, source in the paper)
RECIPE = [
    ("Body Mass Index",             "RA Patients",             27.33,  4.45, "Table 1"),
    ("Body Mass Index",             "Asymptomatic Individuals", 25.89,  3.60, "Table 1"),
    ("Disease Duration",            "RA Patients",              8.20,  5.34, "Table 1"),
    ("Pain (VAS)",                  "RA Patients",             55.62, 19.47, "Table 1"),
    ("Disability (NDI)",            "RA Patients",             17.24,  7.88, "Table 1"),
    ("Cervical Flexion (°)",        "RA Patients",              4.39,  1.21, "Table 2"),
    ("Cervical Flexion (°)",        "Asymptomatic Individuals",  1.13,  0.82, "Table 2"),
    ("Cervical Extension (°)",      "RA Patients",              6.78,  1.26, "Table 2"),
    ("Cervical Extension (°)",      "Asymptomatic Individuals",  2.52,  0.76, "Table 2"),
    ("Cervical Rotation Left (°)",  "RA Patients",              5.23,  2.02, "Table 2"),
    ("Cervical Rotation Left (°)",  "Asymptomatic Individuals",  2.01,  0.81, "Table 2"),
    ("Cervical Rotation Right (°)", "RA Patients",              5.73,  1.32, "Table 2"),
    ("Cervical Rotation Right (°)", "Asymptomatic Individuals",  2.41,  0.76, "Table 2"),
    ("CoP Length (mm)",             "RA Patients",            350.90, 52.29, "Table 2"),
    ("CoP Length (mm)",             "Asymptomatic Individuals", 285.70, 46.13, "Table 2"),
    ("ESA 95% (mm^2)",              "RA Patients",            510.08, 142.10, "Table 2"),
    ("ESA 95% (mm^2)",              "Asymptomatic Individuals", 293.20, 90.00, "Table 2"),
    ("CoP Velocity (mm/s)",         "RA Patients",             15.06,  3.12, "Table 2"),
    ("CoP Velocity (mm/s)",         "Asymptomatic Individuals",  8.78,  2.43, "Table 2"),
]

rs = np.random.RandomState(0)      # np.random.seed(0)
rs.standard_normal(SKIP)           # positions 0-163: not in the workbook (see README, "Not explained")
generated = []                     # one (column, group, 82 exact draws, first stream position) per block
pos = SKIP
for col, grp, mean, sd, _ in RECIPE:
    generated.append((col, grp, rs.normal(mean, sd, N), pos))
    pos += N

# --- compare with the published workbook ---------------------------------------------------
rows = list(csv.DictReader(open(HERE / "moesm1_sheet1.csv", encoding="utf-8")))
assert len(rows) == 2 * N
columns = list(dict.fromkeys(c for c, *_ in RECIPE))       # spreadsheet order
by_cell = {}                                               # (column, row index) -> generated value
for col, grp, x, _ in generated:
    start = 0 if grp == "RA Patients" else N
    for i, v in enumerate(x):
        assert rows[start + i]["Group"] == grp
        by_cell[(col, start + i)] = float(v)

out, ok, exact, worst = [], 0, 0, 0.0
for i, r in enumerate(rows):
    o = {"sheet_row": i + 2, "Group": r["Group"]}
    for col in columns:
        if (col, i) not in by_cell:
            o.update({f"{col}_published": r[col], f"{col}_generated": "", f"{col}_diff": ""})
            continue
        pub, gen = float(r[col]), by_cell[(col, i)]
        d = pub - gen
        rel = abs(d) / abs(pub)
        worst = max(worst, rel)
        ok += rel <= REL_TOL
        exact += d == 0
        o.update({f"{col}_published": r[col], f"{col}_generated": repr(gen),
                  f"{col}_diff": "0" if d == 0 else f"{d:.2e}"})
    out.append(o)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

# cells the recipe does not generate must be empty in the workbook (Disease Duration, Pain, NDI for controls)
blank_ok = all(r[c] == "" for i, r in enumerate(rows) for c in columns if (c, i) not in by_cell)

print("block                                          stream positions   cells reproduced")
for (col, grp, x, p0), (_, _, mean, sd, src) in zip(generated, RECIPE):
    start = 0 if grp == "RA Patients" else N
    k = sum(abs(float(rows[start + i][col]) - v) <= REL_TOL * abs(float(rows[start + i][col])) for i, v in enumerate(x))
    print(f"{col + ' / ' + grp[:3]:<38} normal({mean:g}, {sd:g}) {p0:>5}-{p0 + N - 1:<5} {k:>3} of {N}")
n = len(by_cell)
print(f"\nmax relative difference {worst:.2e}; {exact} cells are bit-identical floats")
print(f"{ok} of {n} numeric cells reproduced (19 blocks of {N}, seed 0, stream positions {SKIP}-{pos - 1}).")
if not blank_ok:
    print("UNEXPECTED: a cell the recipe does not generate is not empty")
sys.exit(0 if ok == n and blank_ok else 1)
