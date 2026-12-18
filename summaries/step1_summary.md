# Step 1 summary

**release:** Curated MNP dataset for Task 1 — release `curated-2026-11-06` | last test run: 2026-12-17

**counts:** 15 sources, 81 samples, 814 measurements, 155 series (758 members),
500 curves (17.112 points), 560 parameters, 323 issues (7.610 links, 18.301 candidate
values), 569 changes.
all measurements, curves and parameters are unreviewed as this is the first release.

**checks:** The following checks were performed:
- Unique keys (all pass)
- Measurements (all pass)
- Curves and points  (all pass)
- Readings (1 failure in source 2018-cabrera-dynamical)
- Spectra (3 failured rows belonging to the same Figure in source 2018-cabrera-dynamical)
- References (all pass)

**Puzzles:** The following 5 Puzzles were investigated:
- The failures in task 1.2's Spectra, which have frequencies above the paper's stated upper limit (up to ~50kHz found, 40kHz were stated as upper limit for the specific curves); affected measurement: `2018-cabrera-dynamical_np21_m02`; No issues mentioning the frequency spectra were found, but a note of the measurement referes to it.
- The failure in task 1.2's Readings, which has a single row that names an alternative_of row that does not exist (`2018-cabrera-dynamical_np11_m14_M_loop`). Investigated was the stated issue behind the alternative value. affected measurement: `2018-cabrera-dynamical_np11_m14`; Two issues are present in the dataset that are related to the measurement: `2018-cabrera-dynamical_i14`,` 2018-cabrera-dynamical_i16`.
- Task 1.4's 14 ACS measurements that are missing chi_real. The source of these measurements are two papers that are missing one for different reasons:
 - 2017-remmer-dynamics: The paper states that the real part was outside the measurement window and could therefore not be analyzed. No issue related to chi_real was found.
 - 2019-hess-size: The corresponding issue `2019-hess-size_i13` states that some parts of curves were not parsed due to either issues of readability, insufficient confidence or were manually removed.
- Task 1.4's samples that fall under the `other` method. The source of these measurements are three papers:
 - 2011-dutz-magnetic: The corresponding issue `2011-dutz-magnetic_i17` states that these measurements are Quasistatic VSM loops.
 - 2016-sanz-insilico: As stated by issue `2016-sanz-insilico_i21`, the method is not stated by the paper.
 - 2009-kallumadil-suitability: Similar case as `2016-sanz-insilico`; related issue: `2009-kallumadil-suitability_i20`
- Task 1.5's samples that have no frequency. Two papers were identified as the cause:
 - 2011-dutz-magnetic: for the same reason as in the previous puzzle, issue `2011-dutz-magnetic_i17`, it is quasistatic.
 - 2014-dicorato-magnetic: Multiple measurements in this Paper, as well as it's SI are missing frequencies (and Field Amplitudes). `2014-dicorato-magnetic_i02` and `2014-dicorato-magnetic_i26` are the two issues that relate to this. Two potential alternate values exist for these measurements frequencies.

