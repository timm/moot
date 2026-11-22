# Changelog

## 2026-11-22

- `classify/COMPAS53.csv`: header now skips (`X` suffix) 29 columns that
  leaked the class or were row IDs. AUC fell from ~98 to ~69 (hair forest)
  and ~74 (LightGBM), in line with published COMPAS results (~0.70).
  - IDs and timestamps: `Id`, `name`, `first`, `last`, `dob`, `c_jail_in`,
    `c_jail_out`, `c_case_number`.
  - Outcomes known only after screening: `is_recid`, all `r_*` and `vr_*`
    columns, `violent_recid`, `is_violent_recid`, `event`, `end`.
  - COMPAS's own scores: both `decile_score`, `score_text`,
    `v_decile_score`, `v_score_text`.
  - Data rows are unchanged.
