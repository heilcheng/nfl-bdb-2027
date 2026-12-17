import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis import load, player_table, h1, h2, MIN_SNAPS
P, rush = load(); T, r = player_table(P, rush); Tm = T[T.snaps >= MIN_SNAPS]
print(len(T), len(Tm))
print("H1", json.dumps(h1(Tm, nboot=2000, nperm=5000)))
print("H2", json.dumps(h2(r, P)))
