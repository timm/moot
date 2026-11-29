# moot TODO

## Validate optimization signal on low-CV datasets

`make gap` shows many `optimize/binary_config/*.csv` files have
y-column CV ≤ 0.05 (e.g. Cost varies <5% across all configs).
Concern: any "optimizer wins" on these may be statistical noise,
not real improvement.

Test to run:
- For each low-CV dataset, sample 100 random rows → record mean,
  median, best disty.
- Run EZR (or any optimizer) within same budget → record best
  disty.
- Compare: does optimizer best beat random-sample best by a
  statistically significant margin (cliffs-delta, KS)?
- If no — EZR results on those datasets are noise.

Caveats:
- Multi-y correlation can hide signal in raw per-y CV.
- Production-cost interpretation: 1-2% of large bills is real
  even when CV tiny.
- Tail behaviour: top 1% may differ even when mean flat.

Decision needed: which optimize/ datasets actually warrant
benchmarking, vs which should be flagged "low signal — exclude
or interpret with care."

Low-CV (all y CV ≤ 0.07) — exclude from experiments until signal
is confirmed:

- `optimize/binary_config/billing10k.csv`
- `optimize/binary_config/FFM-1000-200-0.50-SAT-1.csv`
- `optimize/binary_config/FFM-125-25-0.50-SAT-1.csv`
- `optimize/binary_config/FFM-250-50-0.50-SAT-1.csv`
- `optimize/binary_config/FFM-500-100-0.50-SAT-1.csv`
- `optimize/binary_config/FM-500-100-0.25-SAT-1.csv`
- `optimize/binary_config/FM-500-100-0.50-SAT-1.csv`
- `optimize/binary_config/FM-500-100-0.75-SAT-1.csv`
- `optimize/binary_config/FM-500-100-1.00-SAT-1.csv`
- `optimize/binary_config/Scrum100k.csv`
- `optimize/binary_config/Scrum10k.csv`
- `optimize/binary_config/Scrum1k.csv`

## Open data issues surfaced by `make check`

- [ ] `classify/german.csv` — 1 stray row (wrong cell count)
- [ ] `regression/bank32nh.csv` — all 8192 rows wrong (different
      separator?)
- [ ] `regression/bank8FM.csv` — all 8192 rows wrong (different
      separator?)
- [ ] `regression/delta.ailerons.csv` — multi-value cells
      (space-separated numbers inside one CSV field)
- [ ] `regression/delta.elevators.csv` — multi-value cells (same)
