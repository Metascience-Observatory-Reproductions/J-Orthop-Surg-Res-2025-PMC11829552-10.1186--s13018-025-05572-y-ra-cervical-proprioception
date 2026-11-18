# Reproducing data in "Cervical proprioception, postural control, and pain: unraveling the interconnected challenges in rheumatoid arthritis" with a random number generator

**Summary**

- All **1,558** numeric cells of the paper's Supplementary Material 1 (a 164-row workbook: 82 RA patients, then 82 controls) are reproduced by one seed-0 stream of NumPy's legacy generator: 19 blocks of 82 `np.random.normal(mean, sd, 82)` draws, after 164 skipped draws.
- The 19 `(mean, sd)` pairs are exactly the "Mean (SD)" values printed in the paper's Tables 1 and 2, and the blocks follow the rows of those tables. The workbook's own means and SDs differ from all 19.
- The paper presents the data as measured in 82 recruited RA patients and 82 matched controls, and never mentions simulation.
- Table 2's SEM column implies n of about 30 in all 14 rows (the groups have 82), and none of the 12 correlations reported in the text matches the workbook's RA rows (1 of the 12 is even significant).

## Paper

Alkhamis B. A., Elrefaey B. H., Alahmari K. A., Koura G. M., Alfaya F. F., Reddy R. S.
"Cervical proprioception, postural control, and pain: unraveling the interconnected challenges
in rheumatoid arthritis." *Journal of Orthopaedic Surgery and Research* 2025; 20: 169, published
15 February 2025. [doi:10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11829552).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The only data file is **Supplementary Material 1** (`13018_2025_5572_MOESM1_ESM.xlsx`, sheet
`Sheet1`, transcribed in `moesm1_sheet1.csv`), with no caption beyond that name. Rows 2-83 are
"RA Patients", rows 84-165 "Asymptomatic Individuals". It has 17 columns: group, marital status,
education, employment, BMI, disease duration, DMARDs, NSAIDs, pain (VAS), disability (NDI), four
cervical errors and three postural measures. Five columns are empty for the controls.

What the paper says about the participants:
- Abstract: "In this cross-sectional study, 82 RA patients and 82 age- and gender-matched
  controls were recruited."
- Methods, Participants: "Participants for this study were recruited from the rheumatology and
  physical therapy clinics at King Khalid University Hospital between January 2022 and May 2023."
- Methods, Data analysis: "The data were analyzed using IBM SPSS Statistics Version 24.0."
- Data availability: "The data used for this study is publicly available on the “ZENODO”
  repository." (DOI 10.5281/zenodo.12161842.)
- The words "simulated", "synthetic" and "seed" do not occur in the article. "Random" occurs only
  in reference titles.

Table 1 ("Demographic and clinical characteristics of participants") and Table 2 ("Comparison of
cervical proprioception errors and postural control measures between ra patients and controls")
print the 19 mean (SD) pairs listed in `replay.py`.

## Finding

```python
import numpy as np

np.random.seed(0)
np.random.normal(size=164)                         # stream positions 0-163, not in the workbook

# Table 1 (positions 164-573)
bmi_ra   = np.random.normal(27.33, 4.45, 82)       # Body Mass Index, RA        (164-245)
bmi_ctl  = np.random.normal(25.89, 3.60, 82)       # Body Mass Index, controls  (246-327)
dd_ra    = np.random.normal(8.20, 5.34, 82)        # Disease Duration, RA       (328-409)
vas_ra   = np.random.normal(55.62, 19.47, 82)      # Pain (VAS), RA             (410-491)
ndi_ra   = np.random.normal(17.24, 7.88, 82)       # Disability (NDI), RA       (492-573)

# Table 2 (positions 574-1721), each parameter's RA row then its control row
flex_ra  = np.random.normal(4.39, 1.21, 82)        # Cervical Flexion, RA          (574-655)
flex_ctl = np.random.normal(1.13, 0.82, 82)        # Cervical Flexion, controls    (656-737)
ext_ra   = np.random.normal(6.78, 1.26, 82)        # Cervical Extension, RA        (738-819)
ext_ctl  = np.random.normal(2.52, 0.76, 82)        # Cervical Extension, controls  (820-901)
rotl_ra  = np.random.normal(5.23, 2.02, 82)        # Cervical Rotation Left, RA    (902-983)
rotl_ctl = np.random.normal(2.01, 0.81, 82)        # Cervical Rotation Left, controls  (984-1065)
rotr_ra  = np.random.normal(5.73, 1.32, 82)        # Cervical Rotation Right, RA   (1066-1147)
rotr_ctl = np.random.normal(2.41, 0.76, 82)        # Cervical Rotation Right, controls (1148-1229)
copl_ra  = np.random.normal(350.90, 52.29, 82)     # CoP Length (mm), RA           (1230-1311)
copl_ctl = np.random.normal(285.70, 46.13, 82)     # CoP Length (mm), controls     (1312-1393)
esa_ra   = np.random.normal(510.08, 142.10, 82)    # ESA 95% (mm^2), RA            (1394-1475)
esa_ctl  = np.random.normal(293.20, 90.00, 82)     # ESA 95% (mm^2), controls      (1476-1557)
copv_ra  = np.random.normal(15.06, 3.12, 82)       # CoP Velocity (mm/s), RA       (1558-1639)
copv_ctl = np.random.normal(8.78, 2.43, 82)        # CoP Velocity (mm/s), controls (1640-1721)

# Sheet layout: rows 2-83 are the 82 RA patients, rows 84-165 the 82 controls
blank = np.full(82, np.nan)                        # the controls have no disease duration, pain or NDI
sheet = {
    "Body Mass Index":             np.concatenate([bmi_ra, bmi_ctl]),
    "Disease Duration":            np.concatenate([dd_ra, blank]),
    "Pain (VAS)":                  np.concatenate([vas_ra, blank]),
    "Disability (NDI)":            np.concatenate([ndi_ra, blank]),
    "Cervical Flexion (°)":        np.concatenate([flex_ra, flex_ctl]),
    "Cervical Extension (°)":      np.concatenate([ext_ra, ext_ctl]),
    "Cervical Rotation Left (°)":  np.concatenate([rotl_ra, rotl_ctl]),
    "Cervical Rotation Right (°)": np.concatenate([rotr_ra, rotr_ctl]),
    "CoP Length (mm)":             np.concatenate([copl_ra, copl_ctl]),
    "ESA 95% (mm^2)":              np.concatenate([esa_ra, esa_ctl]),
    "CoP Velocity (mm/s)":         np.concatenate([copv_ra, copv_ctl]),
}
for name, column in sheet.items():
    print(name, column[:3], column[82:85])
```

- **Values.** All 1,558 cells equal the draws to 15 or more significant digits (maximum relative
  difference 5.3e-16; 898 are bit-identical floats). Nothing is rounded.
- **Distribution.** Every block is an unclipped normal draw with the printed mean and SD, so some values are
  out of range (`checks.py` section 7).
- **Order.** The blocks are consecutive, with no gaps, and follow the row order of Table 1
  (BMI, disease duration, pain, NDI) then Table 2 (each parameter's RA row, then its control row).
- **Categorical columns** take no draws: they are sorted blocks with Table 1's counts.

Run `python replay.py` (NumPy only). It writes `compare.csv`, exits non-zero on any mismatch and
ends with

    1558 of 1558 numeric cells reproduced (19 blocks of 82, seed 0, stream positions 164-1721).

## Published vs generated values

First and last row of each group, to 6 decimals; `compare.csv` has all pairs at full precision.

<table>
<thead>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Body Mass Index</th><th colspan="2">Cervical Flexion (°)</th><th colspan="2">Cervical Extension (°)</th><th colspan="2">CoP Length (mm)</th><th colspan="2">ESA 95% (mm^2)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
</thead>
<tbody>
<tr><td>2</td><td>RA Patients</td><td>21.876812</td><td>21.876812</td><td>5.103755</td><td>5.103755</td><td>6.648527</td><td>6.648527</td><td>405.234353</td><td>405.234353</td><td>504.500018</td><td>504.500018</td></tr>
<tr><td>83</td><td>RA Patients</td><td>19.871783</td><td>19.871783</td><td>4.934152</td><td>4.934152</td><td>6.808929</td><td>6.808929</td><td>319.805764</td><td>319.805764</td><td>463.935829</td><td>463.935829</td></tr>
<tr><td>84</td><td>Asymptomatic Individuals</td><td>30.038394</td><td>30.038394</td><td>1.074834</td><td>1.074834</td><td>2.511529</td><td>2.511529</td><td>273.892673</td><td>273.892673</td><td>245.601713</td><td>245.601713</td></tr>
<tr><td>165</td><td>Asymptomatic Individuals</td><td>34.014205</td><td>34.014205</td><td>0.076667</td><td>0.076667</td><td>2.000586</td><td>2.000586</td><td>333.747550</td><td>333.747550</td><td>318.227294</td><td>318.227294</td></tr>
</tbody>
</table>

## Supporting observations (`python checks.py`)

1. (section 1) **Tables 1-2 print the generator's parameters, not the workbook's statistics.** 0 of 19
   mean (SD) pairs equal the workbook's own. Example: RA body mass index is 27.33 (4.45) in
   Table 1 and 26.73 (4.12) in the workbook; RA disease duration 8.20 (5.34) against 7.15 (5.05).
2. (sections 2, 3) **Table 2's SEM column implies n = 30.** SD / sqrt(n) with n of 29.2 to 30.5 reproduces the
   printed SEM in all 14 rows; with n = 82 they would be about 0.6 times as large. The
   confidence intervals fit neither (printed half-widths are 1.58 to 2.79 times SD / sqrt(82);
   1.99 expected).
3. (section 4) **Cohen's d** follows the table's means and SDs (within 0.02 in 7 of 7 rows), not the
   workbook's (4.52 against 4.07 printed for extension).
4. (section 9) **Reported correlations do not hold.** The text reports 12 correlations within the RA
   group. In the workbook's RA rows 1 of the 12 is significant (the largest |r| is 0.26); over
   all 164 rows they range 0.28-0.78. Some text p-values do not fit their r at n = 82
   (r = 0.49 gives p = 3e-06; printed 0.021 and 0.012).
5. (section 6) **Table 1 counts equal the workbook's counts** (18 of 18), but "28 (36%)" is 34.1%.
6. (section 7) **Out-of-range values.** 9 of 82 RA disease durations are negative (minimum -6.00 years), 4
   NDI scores are negative (scale 0-50), 1 pain score exceeds 100 (VAS 0-100) and 10 control
   cervical flexion errors are negative.
7. (section 5) The workbook's t-tests give p < 1e-11 for all 7 measures, as the paper reports.

## Not explained

- **Stream positions 0-163.** 164 = 2 x 82 draws precede the first block: one column of 82 per
  group. Table 1 lists Age (55.25 (10.02), 54.18 (10.15); range 40-70) and the regressions use it,
  but the workbook has no Age column. Were the draws `normal(55.25, 10.02, 82)` and
  `normal(54.18, 10.15, 82)`, 26 of 164 would lie outside 40-70 (`checks.py` section 8), so an
  Age column in the stated range would need clipping. This is untested.
- **Tables 3 and 4, Figures 3 and 4.** They need Age and a "postural control" score the paper
  does not define, so they cannot be recomputed from the workbook.
- **Why the CIs match neither n = 82 nor n = 30**, and how the workbook relates to the Zenodo deposit
  (the paper does not say).

## Open checks

- Compare Zenodo 10.5281/zenodo.12161842 (not fetched here) with the workbook: does it have Age
  and sex columns, and are its values these draws?

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Related reproductions

No existing reproduction repo shares an author with this paper. Fourteen other flagged papers do
(all with a King Khalid University affiliation); the screen flagged a NumPy legacy normal
stream, seed 0 in four and seed 42 in ten:

- Related flagged paper (no reproduction repo yet): Alkhamis BA et al., *PLOS ONE* 2024; 19: e0298625, doi:10.1371/journal.pone.0298625; shared authors Alkhamis, Reddy, Alahmari, Koura, Elrefaey; screen: seed 0.
- Related flagged paper (no reproduction repo yet): Reddy RS et al., *Frontiers in Public Health* 2024; 12: 1415882, doi:10.3389/fpubh.2024.1415882; shared authors Reddy, Alahmari, Alkhamis, Elrefaey, Koura; screen: seed 0.
- Related flagged paper (no reproduction repo yet): Reddy RS et al., *PeerJ* 2024; 12: e17630, doi:10.7717/peerj.17630; shared authors Reddy, Alkhamis, Koura; screen: seed 0.
- Related flagged paper (no reproduction repo yet): ALMohiza MA et al., *Journal of Orthopaedic Surgery and Research* 2025; 20: 285, doi:10.1186/s13018-025-05683-6; shared authors Reddy; screen: seed 0.
- Related flagged paper (no reproduction repo yet): Alqahtani TA et al., *Journal of Orthopaedic Surgery and Research* 2025; 20: 644, doi:10.1186/s13018-025-06054-x; shared authors Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Anand S et al., *PLOS One* 2025; 20: e0323457, doi:10.1371/journal.pone.0323457; shared authors Koura, Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Kardm SM et al., *Frontiers in Aging Neuroscience* 2025; 17: 1615399, doi:10.3389/fnagi.2025.1615399; shared authors Alkhamis, Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Alahmari KA et al., *Frontiers in Neurology* 2025; 16: 1524324, doi:10.3389/fneur.2025.1524324; shared authors Alahmari; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Reddy RS et al., *Frontiers in Neurology* 2025; 16: 1601778, doi:10.3389/fneur.2025.1601778; shared authors Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Koura G et al., *Frontiers in Pediatrics* 2025; 13: 1595125, doi:10.3389/fped.2025.1595125; shared authors Koura, Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Alkhamis BA et al., *Frontiers in Psychiatry* 2025; 16: 1610894, doi:10.3389/fpsyt.2025.1610894; shared authors Alkhamis, Elrefaey, Alahmari, Koura, Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Alshahrani A et al., *Frontiers in Public Health* 2025; 13: 1497079, doi:10.3389/fpubh.2025.1497079; shared authors Reddy; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Reddy RS et al., *PeerJ* 2025; 13: e20372, doi:10.7717/peerj.20372; shared authors Reddy, Alkhamis, Koura; screen: seed 42.
- Related flagged paper (no reproduction repo yet): Koura GM et al., *Frontiers in Medicine* 2026; 13: 1760680, doi:10.3389/fmed.2026.1760680; shared authors Koura, Reddy; screen: seed 42.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

## Technical notes

- NumPy's legacy `RandomState`, seed 0; `normal(mean, sd)` is `mean + sd * z`, with `z` from the
  polar method, which makes two values per round. Stream positions count standard-normal values;
  every block starts at an even position.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Body Mass Index' | `np.random.seed(0)`, then `np.random.normal(27.33, 4.45, 246)` | — | 164–245 | 82 of 82 |
| F1B2 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Body Mass Index' | `np.random.seed(0)`, then `np.random.normal(25.89, 3.6, 328)` | — | 246–327 | 82 of 82 |
| F1B3 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Disease Duration' | `np.random.seed(0)`, then `np.random.normal(8.2, 5.34, 410)` | — | 328–409 | 82 of 82 |
| F1B4 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Pain (VAS)' | `np.random.seed(0)`, then `np.random.normal(55.62, 19.47, 492)` | — | 410–491 | 82 of 82 |
| F1B5 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Disability (NDI)' | `np.random.seed(0)`, then `np.random.normal(17.24, 7.88, 574)` | — | 492–573 | 82 of 82 |
| F1B6 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Flexion (°)' | `np.random.seed(0)`, then `np.random.normal(4.39, 1.21, 656)` | — | 574–655 | 82 of 82 |
| F1B7 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Flexion (°)' | `np.random.seed(0)`, then `np.random.normal(1.13, 0.82, 738)` | — | 656–737 | 82 of 82 |
| F1B8 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Extension (°)' | `np.random.seed(0)`, then `np.random.normal(6.78, 1.26, 820)` | — | 738–819 | 82 of 82 |
| F1B9 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Extension (°)' | `np.random.seed(0)`, then `np.random.normal(2.52, 0.76, 902)` | — | 820–901 | 82 of 82 |
| F1B10 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Rotation Left (°)' | `np.random.seed(0)`, then `np.random.normal(5.23, 2.02, 984)` | — | 902–983 | 82 of 82 |
| F1B11 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Rotation Left (°)' | `np.random.seed(0)`, then `np.random.normal(2.01, 0.81, 1066)` | — | 984–1065 | 82 of 82 |
| F1B12 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Rotation Right (°)' | `np.random.seed(0)`, then `np.random.normal(5.73, 1.32, 1148)` | — | 1066–1147 | 82 of 82 |
| F1B13 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'Cervical Rotation Right (°)' | `np.random.seed(0)`, then `np.random.normal(2.41, 0.76, 1230)` | — | 1148–1229 | 82 of 82 |
| F1B14 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'CoP Length (mm)' | `np.random.seed(0)`, then `np.random.normal(350.9, 52.29, 1312)` | — | 1230–1311 | 82 of 82 |
| F1B15 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'CoP Length (mm)' | `np.random.seed(0)`, then `np.random.normal(285.7, 46.13, 1394)` | — | 1312–1393 | 82 of 82 |
| F1B16 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'ESA 95% (mm^2)' | `np.random.seed(0)`, then `np.random.normal(510.08, 142.1, 1476)` | — | 1394–1475 | 82 of 82 |
| F1B17 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'ESA 95% (mm^2)' | `np.random.seed(0)`, then `np.random.normal(293.2, 90, 1558)` | — | 1476–1557 | 82 of 82 |
| F1B18 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'CoP Velocity (mm/s)' | `np.random.seed(0)`, then `np.random.normal(15.06, 3.12, 1640)` | — | 1558–1639 | 82 of 82 |
| F1B19 | 13018_2025_5572_MOESM1_ESM.xlsx [Sheet1], column 'CoP Velocity (mm/s)' | `np.random.seed(0)`, then `np.random.normal(8.78, 2.43, 1722)` | — | 1640–1721 | 82 of 82 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `moesm1_sheet1.csv` | Supplementary Material 1, Sheet1, transcribed from the workbook with its column names |
| `replay.py` | regenerates the 1,558 numeric cells with NumPy and compares them; exits non-zero on any mismatch |
| `checks.py` | consistency checks against the paper's tables and text; no generator needed except section 8 |
| `compare.csv` | published value, generated value (exact generator output) and diff (published - generated) per cell, written by `replay.py` |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the workbook and the article XML, kept for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors extend their appreciation to the Deanship of Research and Graduate Studies at King Khalid University for funding this work through the General Research Project under grant number: GRP/112/45."
