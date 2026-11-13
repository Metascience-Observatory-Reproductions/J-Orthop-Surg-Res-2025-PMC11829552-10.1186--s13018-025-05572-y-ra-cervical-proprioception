"""Consistency checks between Supplementary Material 1 and the paper's own tables and text
(no generator needed, except check 8, which redraws the 164 skipped draws).

1. Tables 1-2 "mean (SD)" vs the workbook's own means and SDs.
2. Table 2 SEM column: which n does it imply?
3. Table 2 confidence intervals vs mean, SD and n = 82.
4. Table 2 Cohen's d vs the table's means and SDs, and vs the workbook.
5. Independent t-tests on the workbook.
6. Table 1 counts and percentages vs the workbook's categorical columns; how those columns are laid out.
7. Values outside the scales the paper defines.
8. The 164 draws before the first block: could they be the Age column?
9. Correlations reported in the text vs the workbook (RA group), and the text's own r-p pairs.
10. What cannot be rechecked.

Run:  python checks.py      (numpy and scipy)
"""

import csv
import itertools
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "moesm1_sheet1.csv", encoding="utf-8")))
RA, CT = rows[:82], rows[82:]


def col(rs, name):
    return np.array([float(r[name]) for r in rs if r[name] != ""])


# Table 1 and Table 2, as printed: column -> (RA mean, RA sd, control mean, control sd)
MEANSD = {
    "Body Mass Index": (27.33, 4.45, 25.89, 3.60),
    "Cervical Flexion (°)": (4.39, 1.21, 1.13, 0.82),
    "Cervical Extension (°)": (6.78, 1.26, 2.52, 0.76),
    "Cervical Rotation Left (°)": (5.23, 2.02, 2.01, 0.81),
    "Cervical Rotation Right (°)": (5.73, 1.32, 2.41, 0.76),
    "CoP Length (mm)": (350.90, 52.29, 285.70, 46.13),
    "ESA 95% (mm^2)": (510.08, 142.10, 293.20, 90.00),
    "CoP Velocity (mm/s)": (15.06, 3.12, 8.78, 2.43),
}
RA_ONLY = {"Disease Duration": (8.20, 5.34), "Pain (VAS)": (55.62, 19.47), "Disability (NDI)": (17.24, 7.88)}
SEM = {  # Table 2 SEM column: (RA, control)
    "Cervical Flexion (°)": (0.22, 0.15), "Cervical Extension (°)": (0.23, 0.14),
    "Cervical Rotation Left (°)": (0.37, 0.15), "Cervical Rotation Right (°)": (0.24, 0.14),
    "CoP Length (mm)": (9.55, 8.42), "ESA 95% (mm^2)": (25.96, 16.43), "CoP Velocity (mm/s)": (0.57, 0.44),
}
CI = {  # Table 2 95% CI: (RA, control)
    "Cervical Flexion (°)": ((4.12, 4.66), (0.93, 1.33)), "Cervical Extension (°)": ((6.47, 7.09), (2.30, 2.74)),
    "Cervical Rotation Left (°)": ((4.77, 5.69), (1.76, 2.26)), "Cervical Rotation Right (°)": ((5.41, 6.05), (2.19, 2.63)),
    "CoP Length (mm)": ((340.87, 360.93), (276.66, 294.74)), "ESA 95% (mm^2)": ((485.36, 534.80), (274.61, 311.79)),
    "CoP Velocity (mm/s)": ((14.38, 15.74), (8.23, 9.33)),
}
COHEN_D = {"Cervical Flexion (°)": 3.14, "Cervical Extension (°)": 4.07, "Cervical Rotation Left (°)": 2.08,
           "Cervical Rotation Right (°)": 3.06, "CoP Length (mm)": 1.32, "ESA 95% (mm^2)": 1.81,
           "CoP Velocity (mm/s)": 2.24}

print("1. Tables 1-2 'mean (SD)' vs the workbook's own mean (SD)")
print(f"   {'column':<28}{'group':<5}{'table':>18}{'workbook':>20}   equal at printed precision?")
n_equal, n_pairs = 0, 0
for c, v in {**MEANSD, **{k: (a, b, None, None) for k, (a, b) in RA_ONLY.items()}}.items():
    for g, rs, (m, s) in (("RA", RA, v[:2]), ("ctl", CT, v[2:])):
        if m is None:
            continue
        x = col(rs, c)
        same = round(x.mean(), 2) == m and round(x.std(ddof=1), 2) == s
        n_equal += same
        n_pairs += 1
        print(f"   {c:<28}{g:<5}{m:>10.2f} ({s:>6.2f}){x.mean():>12.2f} ({x.std(ddof=1):>6.2f})   {'yes' if same else 'no'}")
print(f"   {n_equal} of {n_pairs} table pairs equal the workbook's own mean (SD); "
      "all 19 equal the (mean, sd) of the generating call (replay.py).\n")

print("2. Table 2 SEM column: n implied by SEM = SD / sqrt(n)")
implied = []
for c, (sr, sc) in SEM.items():
    for (m, s, sem, g) in ((MEANSD[c][0], MEANSD[c][1], sr, "RA"), (MEANSD[c][2], MEANSD[c][3], sc, "ctl")):
        n = (s / sem) ** 2
        implied.append(n)
        print(f"   {c:<28}{g:<4} SD {s:>7.2f}  SEM {sem:>6.2f}  SD/sqrt(82) = {s / 82 ** .5:>6.2f}  implied n = {n:5.1f}")
print(f"   implied n: {min(implied):.1f} to {max(implied):.1f} over {len(implied)} rows; the groups have 82 each.\n")

print("3. Table 2 confidence intervals vs mean +- t(0.975, 81) x SD / sqrt(82)")
t81 = stats.t.ppf(0.975, 81)
ratios = []
for c, (cr, cc) in CI.items():
    for (m, s, (lo, hi), g) in ((MEANSD[c][0], MEANSD[c][1], cr, "RA"), (MEANSD[c][2], MEANSD[c][3], cc, "ctl")):
        half = t81 * s / 82 ** .5
        ratios.append((hi - lo) / 2 / (s / 82 ** .5))
        print(f"   {c:<28}{g:<4} printed [{lo:>7.2f}, {hi:>7.2f}]   computed [{m - half:>7.2f}, {m + half:>7.2f}]")
print(f"   printed half-width / (SD/sqrt(82)) ranges {min(ratios):.2f} to {max(ratios):.2f} "
      f"(a 95% interval at n = 82 gives {t81:.2f}); {sum(abs(r - t81) < 0.05 for r in ratios)} of {len(ratios)} rows within 0.05.\n")

print("4. Cohen's d: printed vs from the table's means and SDs vs from the workbook")
for c, d in COHEN_D.items():
    m1, s1, m2, s2 = MEANSD[c]
    dt = (m1 - m2) / np.sqrt((s1 ** 2 + s2 ** 2) / 2)
    a, b = col(RA, c), col(CT, c)
    dw = (a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    print(f"   {c:<28} printed {d:>5.2f}   table {dt:>5.2f}   workbook {dw:>5.2f}")
print()

print("5. Independent t-tests on the workbook, RA vs control (the paper reports p < 0.001 for all)")
for c in COHEN_D:
    r = stats.ttest_ind(col(RA, c), col(CT, c))
    print(f"   {c:<28} t = {r.statistic:>6.2f}   p = {r.pvalue:.1e}")
print()

print("6. Table 1 counts and percentages vs the workbook")
T1 = {  # variable -> {level: (RA n, RA % printed, control n, control % printed)}
    "Marital Status": {"Single": (28, 36, 32, 39), "Married": (54, 66, 50, 61)},
    "Education Level": {"High School": (22, 27, 25, 30), "College": (40, 49, 35, 43), "Graduate": (20, 24, 22, 27)},
    "Employment Status": {"Employed": (50, 61, 52, 63), "Unemployed": (20, 24, 18, 22), "Other": (12, 15, 12, 15)},
    "DMARDs": {"Yes": (74, 90, None, None)}, "NSAIDs": {"Yes": (58, 71, None, None)},
}
bad_pct, n_levels, n_count_ok = [], 0, 0
for var, levels in T1.items():
    for lev, (nr, pr, nc, pc) in levels.items():
        wr = sum(r[var] == lev for r in RA)
        wc = sum(r[var] == lev for r in CT)
        n_levels += 1 + (nc is not None)
        n_count_ok += (wr == nr) + (nc is not None and wc == nc)
        for g, n_t, p_t in (("RA", nr, pr), ("ctl", nc, pc)):
            if n_t is not None and round(100 * n_t / 82) != p_t:
                bad_pct.append(f"{var}={lev} ({g}): n = {n_t} is {100 * n_t / 82:.1f}%, printed {p_t}%")
print(f"   {n_count_ok} of {n_levels} Table 1 counts equal the workbook's counts.")
print(f"   printed percentages that are not round(100 n / 82): {bad_pct if bad_pct else 'none'}")
for var in ("Marital Status", "Education Level", "Employment Status", "DMARDs", "NSAIDs"):
    for g, rs in (("RA", RA), ("ctl", CT)):
        runs = [(k, len(list(v))) for k, v in itertools.groupby(r[var] or "(empty)" for r in rs)]
        print(f"   {var:<18}{g:<4} runs in row order: {runs}")
print("   Each categorical column is one run per level (sorted blocks), not an interleaved sequence.\n")

print("7. Values outside the scales the paper defines (Table 1: VAS 0-100, NDI 0-50; durations and errors)")
ra_dd, ra_ndi, ra_vas = col(RA, "Disease Duration"), col(RA, "Disability (NDI)"), col(RA, "Pain (VAS)")
print(f"   Disease Duration < 0:        {(ra_dd < 0).sum()} of 82 RA rows (min {ra_dd.min():.2f} years)")
print(f"   Disability (NDI) < 0:        {(ra_ndi < 0).sum()} of 82 RA rows (min {ra_ndi.min():.2f}); > 50: {(ra_ndi > 50).sum()}")
print(f"   Pain (VAS) > 100:            {(ra_vas > 100).sum()} of 82 RA rows (max {ra_vas.max():.2f}); < 0: {(ra_vas < 0).sum()}")
for c in ("Cervical Flexion (°)", "Cervical Extension (°)", "Cervical Rotation Left (°)", "Cervical Rotation Right (°)"):
    print(f"   {c:<28} < 0: RA {(col(RA, c) < 0).sum()}, control {(col(CT, c) < 0).sum()}")
print(f"   BMI range: RA {col(RA, 'Body Mass Index').min():.1f}-{col(RA, 'Body Mass Index').max():.1f}, "
      f"control {col(CT, 'Body Mass Index').min():.1f}-{col(CT, 'Body Mass Index').max():.1f}\n")

print("8. The 164 draws before the first block (positions 0-163): hypothesis that they are Age")
rs_ = np.random.RandomState(0)
age_ra, age_ct = rs_.normal(55.25, 10.02, 82), rs_.normal(54.18, 10.15, 82)
print("   Table 1: Age 55.25 (10.02) RA, 54.18 (10.15) control, range 40-70 in both; the workbook has no Age column.")
for g, a in (("RA", age_ra), ("ctl", age_ct)):
    print(f"   normal(table mean, table sd, 82) as the first draws, {g}: mean {a.mean():.2f}, sd {a.std(ddof=1):.2f}, "
          f"range {a.min():.1f}-{a.max():.1f}; outside 40-70: {((a < 40) | (a > 70)).sum()}")
print("   (Untested: the draws cannot be compared with anything in the workbook; unclipped, they would fall outside 40-70.)\n")

print("9. Correlations in the text (RA group, n = 82) vs the workbook")
TEXT_R = [  # (column a, column b, r, p) as printed
    ("Cervical Flexion (°)", "Cervical Extension (°)", 0.31, 0.015), ("Cervical Flexion (°)", "Cervical Rotation Left (°)", 0.49, 0.021),
    ("Cervical Flexion (°)", "CoP Length (mm)", 0.38, 0.028), ("Cervical Flexion (°)", "ESA 95% (mm^2)", 0.25, 0.041),
    ("Cervical Flexion (°)", "CoP Velocity (mm/s)", 0.25, 0.018), ("Cervical Extension (°)", "Cervical Rotation Right (°)", 0.46, 0.033),
    ("Cervical Extension (°)", "CoP Length (mm)", 0.38, 0.011), ("Cervical Extension (°)", "ESA 95% (mm^2)", 0.41, 0.034),
    ("Cervical Rotation Left (°)", "Cervical Rotation Right (°)", 0.49, 0.012), ("Cervical Rotation Left (°)", "CoP Length (mm)", 0.45, 0.048),
    ("CoP Length (mm)", "ESA 95% (mm^2)", 0.33, 0.027), ("CoP Length (mm)", "CoP Velocity (mm/s)", 0.29, 0.014),
]
print(f"   {'pair':<58}{'text r':>7}{'text p':>8}{'p for r, n=82':>15}{'workbook r':>12}{'workbook p':>12}{'r, all 164':>12}")
n_sig, close_all = 0, 0
for a, b, r, p in TEXT_R:
    t = r * np.sqrt(80 / (1 - r * r))
    p82 = 2 * stats.t.sf(t, 80)
    w = stats.pearsonr(col(RA, a), col(RA, b))
    n_sig += w.pvalue < 0.05
    r_all = stats.pearsonr(col(rows, a), col(rows, b)).statistic
    close_all += abs(r_all - r) <= 0.02
    print(f"   {a[:24] + ' x ' + b[:24]:<58}{r:>7.2f}{p:>8.3f}{p82:>15.1e}{w.statistic:>12.2f}{w.pvalue:>12.2f}{r_all:>12.2f}")
print(f"   {n_sig} of {len(TEXT_R)} text correlations are significant at 0.05 in the workbook's RA rows; "
      f"{close_all} of {len(TEXT_R)} are within 0.02 of the correlation over all 164 rows.")
print("   In the text, r = 0.25 has p = 0.041 and p = 0.018; r = 0.49 has p = 0.021 and p = 0.012; r = 0.38 has p = 0.028 and p = 0.011.\n")

print("10. Not recomputable from the workbook")
print("   Table 3 (regressions) and Table 4 (mediation) need Age, medication use coded as a predictor and a 'postural control'")
print("   score; the workbook has no Age or sex column and the paper does not define the composite. Fig. 3 and Fig. 4 are images.")
