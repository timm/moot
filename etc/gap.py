#!/usr/bin/env python3
"""gap.py: report disty min/mean/max per CSV. Big gap = strong
optimization signal; small gap = rows already near optimum or no
signal."""
import sys, math
def coerce(s):
  s = s.strip()
  try: return int(s)
  except:
    try: return float(s)
    except: return s
def norm(mu, sd, v):
  z = max(-3, min(3, (v-mu)/(sd+1e-32)))
  return 1/(1+math.exp(-1.7*z))
def main(file):
  rows = []
  for l in open(file):
    l = l.split("#")[0].strip()
    if l: rows.append([coerce(x) for x in l.split(",")])
  hdr, rows = rows[0], rows[1:]
  ys = [(i, n[-1]) for i,n in enumerate(hdr)
        if isinstance(n,str) and n[-1:] in "+-"]
  stats = {}
  for i,g in ys:
    vs = [r[i] for r in rows if isinstance(r[i],(int,float))]
    if len(vs)<2: continue
    mu = sum(vs)/len(vs)
    sd = math.sqrt(sum((v-mu)**2 for v in vs)/(len(vs)-1))
    stats[i] = (mu, sd, 0 if g=='-' else 1)
  if not stats:
    print(f"# skip {file}: no num y cols"); return
  ds = []
  for r in rows:
    s, n = 0, 0
    for i,(mu,sd,h) in stats.items():
      v = r[i]
      if isinstance(v,(int,float)):
        s += (norm(mu,sd,v) - h)**2; n += 1
    if n: ds.append((s/n)**0.5)
  if not ds: return
  ds.sort()
  mn, mx = ds[0], ds[-1]
  mu = sum(ds)/len(ds)
  gap = (mu-mn)/(mx-mn+1e-32)
  cvs = ",".join(f"{stats[i][1]/(abs(stats[i][0])+1e-32):.2f}"
                 for i in stats)
  print(f"{gap:.3f} cv={cvs} {file}")

if __name__ == "__main__": main(sys.argv[1])
