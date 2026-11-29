#!/usr/bin/env python3
"""check.py: validate CSV header conventions.
   Num col = first char uppercase, values numeric.
   Sym col = otherwise.
   y col  = last char in +-! (max+, min-, class!).
Reports cells violating these rules. Handles quoted commas."""
import csv, sys

def numeric(v):
  try: float(v); return True
  except: return False

def check(path):
  with open(path) as f:
    rdr = csv.reader(f)
    try: hdr = next(rdr)
    except StopIteration: return
    hdr = [h.strip() for h in hdr]
    isN = [h[:1].isupper() for h in hdr]
    bad = [0]*len(hdr)
    wrong = 0
    for n,row in enumerate(rdr, 2):
      if len(row) != len(hdr):
        wrong += 1; continue
      for i,v in enumerate(row):
        v = v.strip()
        if isN[i] and v and v != "?" and not numeric(v):
          bad[i] += 1
    if wrong:
      print(f"{path}: {wrong} rows with wrong cell count "
            f"(expected {len(hdr)})")
    for i,n in enumerate(bad):
      if n: print(f"{path}: {hdr[i]} (Num) has {n} non-numeric values")

if __name__ == "__main__":
  for p in sys.argv[1:]: check(p)
