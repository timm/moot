# moot blog

Newest first.

## 2026-05-12 — Row-count check + new bugs

`check.py` now also flags rows whose cell count differs from
header. New violations surfaced:

- `classify/german.csv` — 1 row with wrong cell count
- `regression/bank32nh.csv` — all 8192 rows wrong (header says
  33 cols)
- `regression/bank8FM.csv` — all 8192 rows wrong (header says 9)
- `regression/delta.ailerons.csv` — 7129 rows wrong (cells are
  space-separated number lists — odd shape)
- `regression/delta.elevators.csv` — 9517 rows wrong (same)

Pattern: several `regression/` files were generated with a
non-standard cell separator. Open question whether to reshape
(re-parse upstream) or rename headers to Sym and treat the cell
as a string.

## 2026-05-12 — Fixed `classify/sponge.csv`

`NAME` (Num by convention) carried strings like `AAPTOS_AAPTOS`.
Renamed to `name` (Sym). Real type now matches naming.

## 2026-05-12 — `check` rewritten in Python

The gawk version of `etc/check.awk` was naïve about commas
inside quoted CSV fields, producing false positives on:
- `optimize/behavior_data/all_players.csv :: GK Reflexes`
- `optimize/behavior_data/player_statistics_cleaned_final.csv ::
  FlashKeybind`
- `optimize/process/nasa93dem.csv :: MonthsX`
- `optimize/sales_data/Marketing_Analytics.csv ::
  ACCEPTEDCMPOVERALL`

Replaced with `etc/check.py` using `csv.reader`. False positives
gone. Trailing/leading whitespace warnings dropped — tools that
strip cells (and tiim's `csv()` does) don't see those as bugs.

## 2026-05-12 — Errors found by `make check`

First run of the new validator surfaced real header bugs across
the corpus:

- `classify/breastcancer.csv` — trailing space: `class! `
- `classify/pendigits.csv` — 16 `INPUT*` cols typed as Num but
  carry string values (~10k each)
- `classify/sponge.csv` — `NAME` is Num? Should be Sym
- `optimize/behavior_data/all_players.csv` — `GK Reflexes` (Num)
  has 17,737 non-numeric values
- `optimize/behavior_data/player_statistics_cleaned_final.csv` —
  `FlashKeybind` (Num) has 81 non-numeric
- `optimize/config/X264_AllMeasurements.csv` —
  `Performance-` (Num) has 1,152 non-numeric (likely missing
  markers other than `?`)
- `optimize/health_data/Life_Expectancy_Data.csv` — trailing
  spaces on `Life_expectancy ` and `Under-five_deaths `
- `optimize/process/coc1000.csv` — 7+ cols with leading spaces
  (` PCAP`, ` PCON`, ` PLEx-`, ` PMAT`, ` PREC`, ` PVOL`,
  ` RELY`)

Implication: any tool obeying the moot naming convention
(uppercase first → Num, last char `+-!` → y) will misclassify
these columns and either crash on numeric ops over strings or
silently treat goal columns as features.

## 2026-05-12 — New tool: `etc/check.awk`

Five-line gawk script that audits each CSV against moot's naming
convention:

- Uppercase first char → Num. Values must be numeric.
- Last char in `+-!` → y goal (max+, min-, class!).

Reports violations one per line, suitable for piping through
`sort -u`. Fast: `xargs -P 20` parallelism over the corpus.
(Later replaced by `etc/check.py` — see above.)

## 2026-05-12 — New `Makefile` targets

Two additions to the moot root Makefile:

- `make check` — runs `etc/check.awk` across `classify/`,
  `optimize/`, `regression/` in parallel. Prints any header
  violations.
- `make clean` — removes `__pycache__`, `.DS_Store`, `*.pyc`,
  `*.bak`.

Existing targets (`help`, `pull`, `push`) unchanged.
