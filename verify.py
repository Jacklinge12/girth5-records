"""Verify: the graph in graph_n198_e1167_edges.txt has 198 vertices, 1167 edges and girth >= 5
(no triangles, no 4-cycles). Standard library only.

Criterion: a simple graph has no C3 and no C4 iff
  (a) no two ADJACENT vertices have a common neighbour  (no triangle), and
  (b) no two distinct vertices have two or more common neighbours (no 4-cycle).
Also cross-checks the graph6 file against the edge list.
"""
import sys
from itertools import combinations

def read_edges(fn):
    n = None; E = []
    for line in open(fn):
        line = line.strip()
        if not line: continue
        if line.startswith('#'):
            if 'n=' in line: n = int(line.split('n=')[1].split()[0])
            continue
        a, b = map(int, line.split()); E.append((a, b))
    return n, E

def g6decode(s):
    s = s.strip(); d = [ord(c) - 63 for c in s]
    if d[0] < 63: n, p = d[0], 1
    else: n, p = (d[1] << 12) | (d[2] << 6) | d[3], 4
    bits = [(x >> k) & 1 for x in d[p:] for k in range(5, -1, -1)]
    E = []; i = 0
    for j in range(1, n):
        for a in range(j):
            if bits[i]: E.append((a, j))
            i += 1
    return n, E

n, E = read_edges('graph_n198_e1167_edges.txt')
assert n == 198, n
S = set()
for a, b in E:
    assert 0 <= a < n and 0 <= b < n and a != b, (a, b)
    e = (min(a, b), max(a, b)); assert e not in S, ('duplicate', e); S.add(e)
m = len(S)
n6, E6 = g6decode(open('graph_n198_e1167.g6').read())
assert n6 == n and set(E6) == S, 'graph6 file differs from edge list'

N = [set() for _ in range(n)]
for a, b in S: N[a].add(b); N[b].add(a)
# (a) no triangles
for a, b in S:
    assert not (N[a] & N[b]), ('triangle', a, b, N[a] & N[b])
# (b) no 4-cycles: every pair of vertices has at most one common neighbour.
# Count, for every vertex w, the pairs of its neighbours; any pair seen twice is a C4.
seen = set()
for w in range(n):
    for p in combinations(sorted(N[w]), 2):
        assert p not in seen, ('4-cycle through pair', p)
        seen.add(p)
print(f'OK: n={n}, m={m}, no C3, no C4 (girth >= 5); degrees {min(map(len,N))}..{max(map(len,N))}')
print('Hence ex(198; {C3,C4}) >= %d (previous best known 1166).' % m)
