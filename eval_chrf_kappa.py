import csv
from collections import Counter
from sacrebleu.metrics import CHRF

# 1. Real chrF++ on Easy-20 for NLLB
with open("results_nllb.csv", encoding="utf-8-sig") as f:
    easy = list(csv.DictReader(f))

refs = [[r["maithili_ref"] for r in easy]]
hyps = [r["model_output"] for r in easy]
chrf_score = CHRF(word_order=2).corpus_score(hyps, refs).score
print(f"NLLB Easy-20 chrF++ = {chrf_score:.2f}")

# 2. Weighted kappa verification
NEHA_EASY = [1,1,0.5,1,1,1,1,1,1,1,1,0.5,1,1,1,1,1,1,1,1]
ANIT_EASY = [1,1,0.5,0,1,1,1,0.5,1,1,1,0.5,1,0.5,1,1,0.5,0.5,1,1]
AUTH_EASY = [float(r["your_grade"]) for r in easy]

def w_kappa(a, b, weight="linear"):
    n = len(a)
    cats = [0.0, 0.5, 1.0]
    idx = {v: i for i, v in enumerate(cats)}
    def w(i, j):
        d = abs(i - j)
        return d if weight == "linear" else d * d
    obs = sum(w(idx[x], idx[y]) for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    exp = sum((ca[x]/n)*(cb[y]/n)*w(idx[x], idx[y]) for x in cats for y in cats)
    return 1 - obs / exp if exp else 0.0

for name, a, b in [
    ("Neha vs Anit", NEHA_EASY, ANIT_EASY),
    ("Author vs Neha", AUTH_EASY, NEHA_EASY),
    ("Author vs Anit", AUTH_EASY, ANIT_EASY),
]:
    print(f"{name}: linear κ = {w_kappa(a,b,'linear'):.2f} | quadratic κ = {w_kappa(a,b,'quadratic'):.2f}")
