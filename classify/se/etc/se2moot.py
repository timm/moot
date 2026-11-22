#!/usr/bin/env python3
"""se2moot: copy SE classification data into moot/classify/se, in moot's
csv conventions (Uppercase = num, lowercase = sym, last col = class!).
Usage: python3 -I se2moot.py DODGE_DATA SCW_DATA OUT
  DODGE_DATA = github.com/amritbhanu/Dodge/data
  SCW_DATA   = github.com/yrahul3910/static-code-warnings/data"""
import csv, glob, os, re, sys

DODGE, SCW, OUT = sys.argv[1:4]

def num(v):
  try: float(v); return True
  except ValueError: return False

def clean(v):
  v = v.strip().replace(",", ";").replace('"', "")
  return "?" if v in ("", "NA", "nan", "NaN") else v

def name(h, is_num, klass=False):
  "moot header: case of 1st char = type; no accidental +,-,!,X suffix"
  h = re.sub(r"\s+", "_", h.strip()) or "col"
  h = (h[0].upper() if is_num else h[0].lower()) + h[1:]
  if klass: return h.rstrip("!") + "!"
  return h + "_" if h[-1] in "+-!X" else h

def write(path, head, rows, kfn=None):
  "head: raw names (last = class); rows: lists of str"
  rows = [[clean(v) for v in r] for r in rows]
  if kfn: rows = [r[:-1] + [kfn(r[-1])] for r in rows]
  n = len(head) - 1
  isn = [all(num(r[i]) for r in rows if r[i] != "?") for i in range(n)]
  out = [name(h, isn[i]) for i, h in enumerate(head[:-1])]
  out.append(name(head[-1], False, klass=True))
  seen = {}
  for i, h in enumerate(out):                    # unique names
    if h in seen: seen[h] += 1; out[i] = f"{h[:-1]}{seen[h]}{h[-1]}" \
                    if h.endswith("!") else f"{h}{seen[h]}"
    else: seen[h] = 0
  os.makedirs(os.path.dirname(path), exist_ok=True)
  with open(path, "w") as f:
    f.write(",".join(out) + "\n")
    for r in rows: f.write(",".join(r) + "\n")
  return len(rows)

def read(f):
  rs = [r for r in csv.reader(open(f, errors="ignore")) if r]
  return rs[0], rs[1:]

log = []
# issues/7: issue close time within 7 days (Dodge)
for f in sorted(glob.glob(f"{DODGE}/issue_close_time/7 days/*.csv")):
  h, rs = read(f)
  log.append(("issues/7", os.path.basename(f),
              write(f"{OUT}/issues/7/{os.path.basename(f)}", h, rs)))

# smells (Dodge)
for f in sorted(glob.glob(f"{DODGE}/smell/*.csv")):
  h, rs = read(f)
  log.append(("smells", os.path.basename(f),
              write(f"{OUT}/smells/{os.path.basename(f)}", h, rs)))

# defect (Dodge): per-version files and single-version projects only;
# skip unversioned merges that have versioned siblings, and top_changes*.
# Class: bug count > 0.
fs = sorted(glob.glob(f"{DODGE}/defect/*.csv"))
stems = {os.path.basename(f)[:-4] for f in fs}
for f in fs:
  s = os.path.basename(f)[:-4]
  if s.startswith("top_changes"): continue
  if "-" not in s and any(t.startswith(s + "-") for t in stems): continue
  h, rs = read(f)
  log.append(("defect", s + ".csv", write(f"{OUT}/defect/{s}.csv", h, rs,
              kfn=lambda v: "yes" if num(v) and float(v) > 0 else "no")))

# static code warnings (Yedida et al. 2016 reference revision):
# train (B) + test (C) merged; cooked = cleaning.py's golden features minus leaked ones (DROP=true),
# rows labelled "deleted" removed, exact duplicate rows removed.
GOLD = ("F123", "F105", "F68", "F101", "F104", "F65", "F22", "F71", "F72",
        "F25", "F3-", "F15", "F126", "F41", "F77")
for tr in sorted(glob.glob(f"{SCW}/reimplemented_2016/train/*_features.csv")):
  p = os.path.basename(tr).split("_")[0]
  te = glob.glob(f"{SCW}/reimplemented_2016/test/{p}_C_*eatures.csv")[0]
  parts = []
  for f in (tr, te):
    h, rs = read(f)
    parts.append((h, [dict(zip(h, r)) for r in rs]))
  allc = []
  for h, _ in parts:
    allc += [c for c in h if c not in allc and c != "category"]
  rows = [d for _, ds in parts for d in ds if d.get("category") != "deleted"]
  onehot = lambda c: re.match(r"F\d+-", c) is not None
  fill = lambda d, c: d.get(c, "0" if onehot(c) else "?")
  common = set.intersection(*[{c for c in h if c.startswith(GOLD)}
                              for h, _ in parts])
  cook = [c for c in allc if c in common]
  seen, out = set(), []
  for d in rows:
    r = tuple([fill(d, c) for c in cook] + [d["category"]])
    if r not in seen: seen.add(r); out.append(list(r))
  log.append(("static/cooked", p + ".csv",
              write(f"{OUT}/static/cooked/{p}.csv", cook + ["category"], out)))

for d, f, n in log: print(f"{d:14} {f:28} {n:6} rows")
