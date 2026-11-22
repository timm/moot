# Changelog

## 2026-11-22 (b)

- New `classify/se/`: 61 software-engineering classification sets, in moot's
  csv conventions (Uppercase = number, lowercase = symbol, last column ends
  in `!` = class). Built by `classify/se/etc/se2moot.py`, which re-creates
  every file from the two source repos.
  - `issues/7/` (9 sets): was an issue closed within 7 days? Source:
    github.com/amritbhanu/Dodge `data/issue_close_time/7 days/`.
  - `smells/` (4 sets: DataClass, FeatureEnvy, GodClass, LongMethod): does a
    class or method have this smell? Source: Dodge `data/smell/`.
  - `defect/` (40 sets): does a class have a bug? Source: Dodge
    `data/defect/`. Class is `bug > 0` (yes/no); the raw bug count is
    dropped. Kept: per-version files (e.g. `camel-1.4`) and single-version
    projects. Skipped: unversioned files that have versioned siblings (e.g.
    `camel.csv`; its rows match no single version) and `top_changes*`.
  - `static/cooked/` (8 sets): is a static warning (FindBugs) actionable?
    Source: github.com/yrahul3910/static-code-warnings,
    `data/reimplemented_2016`, train (B) and test (C) merged into one file
    per project. Columns: the "golden features" kept by that repo's
    `src/cleaning.py` with leaked features removed (its `DROP=true` list).
    Rows labelled `deleted` removed; exact duplicate rows removed. Not
    applied: min-max scaling (trees do not need it) and the paper's
    oversampling (SMOTE etc.), which would leak test rows into training if
    baked into the csv. See Yedida et al., arXiv:2205.10504.
- Header clean-up applied to all of the above: column names ending in
  `+`, `-`, `!` or `X` get a trailing `_`, so they are not misread as goals,
  classes or skips; spaces become `_`; commas and quotes in cells removed;
  empty / NA cells become `?`.
- Not added: the raw (uncooked) static-warning files, which include the
  leaked features. Re-create them with `se2moot.py` if needed.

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
