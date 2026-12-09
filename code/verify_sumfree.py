#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Verification script for the note

    J. Laclair, "On the Period and Preperiod Conjectures for Greedy 2-Sumfree Sequences" (2026),

concerning D. van Berkel and W. Bosma, "Periodicity conjectures for all 2-sumfree sequences",
arXiv:2609.18522v1.

The sequences S_{f,g} are generated exactly by sumfree.c (a bitset of 2-sums). Preperiod k and
period p (of the difference sequence) are read off a long initial segment, and ultimate
periodicity is certified by Theorem 15 of the paper (five consecutive blocks of the
characteristic sequence, the last four identical and nonzero); the computed range is doubled
until the certificate holds. conjectures.py implements Definitions 3 and 8 of the paper.

Usage:  python3 verify_sumfree.py > ../results/verify_sumfree.txt     (about 3 minutes)
Requires Python 3.8+ and a C compiler (cc).
"""
import os
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "sumfree")
if not os.path.exists(BIN):
    subprocess.run(["cc", "-O2", "-o", BIN, os.path.join(HERE, "sumfree.c")], check=True)
sys.path.insert(0, HERE)
from conjectures import L, K  # noqa: E402


def kp(f, g):
    """(preperiod k, period p, modulus m) of S_{f,g}, certified by Theorem 15 of the paper."""
    limit = max(4000, 60 * (f + g))
    while True:
        out = subprocess.run([BIN, str(f), str(g), str(limit)], capture_output=True, text=True).stdout.split()
        k, p, m, cert = int(out[2]), int(out[3]), int(out[4]), int(out[5])
        if p > 0 and cert == 1:
            return k, p, m
        limit *= 2


def job(fd):
    f, d = fd
    return (f, d) + kp(f, f + d)


def clause(f, r):
    if r == 1: return "(a)"
    if r == 2: return "(b)"
    if 3 <= r <= f - 1: return "(c)"
    if r == f: return "(d)"
    if r == f + 1: return "(e)"
    if r == 2 * f - 1: return "(f)"
    if r == 2 * f: return "(g)"
    if r == f + 2: return "(j)"
    q = (f + 1) // 2
    s = r - (f + q)
    return "(h0/i0)" if s == 0 else ("(h1/i1)" if s > 0 else "(h2/i2)")


def section(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78, flush=True)


TABLE_K = """2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
0 2 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
4 5 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
1 6 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
5 4 9 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
1 5 5 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
7 7 5 11 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
1 8 5 6 30 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
8 6 19 6 13 21 8 9 10 11 12 13 14 15 16 17 18 19 20 21
1 7 23 6 7 25 23 9 10 11 12 13 14 15 16 17 18 19 20 21
9 9 26 6 7 15 39 25 10 11 12 13 14 15 16 17 18 19 20 21
1 10 8 12 7 8 29 26 27 11 12 13 14 15 16 17 18 19 20 21
10 26 8 13 7 8 17 31 28 29 12 13 14 15 16 17 18 19 20 21
1 26 25 14 7 8 9 33 48 30 31 13 14 15 16 17 18 19 20 21
11 11 36 13 14 8 9 19 35 31 32 33 14 15 16 17 18 19 20 21
1 12 32 10 15 8 9 10 37 37 33 34 35 15 16 17 18 19 20 21
12 31 69 10 16 8 9 10 21 39 57 35 36 37 16 17 18 19 20 21
1 31 11 31 71 16 9 10 11 41 41 36 37 38 39 17 18 19 20 21
13 13 34 43 16 17 9 10 11 23 43 43 38 39 40 41 18 19 20 21
1 14 31 116 12 18 9 10 11 12 45 45 66 40 41 42 43 19 20 21"""
TABLE_P = """1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
1 1 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
4 5 4 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
1 7 5 5 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
3 6 2 2 6 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
1 2 4 7 7 7 7 8 9 10 11 12 13 14 15 16 17 18 19 20
11 9 2 10 8 8 8 8 9 10 11 12 13 14 15 16 17 18 19 20
1 11 4 10 3 9 9 9 9 10 11 12 13 14 15 16 17 18 19 20
13 9 4 10 12 10 10 10 10 10 11 12 13 14 15 16 17 18 19 20
1 9 5 10 12 14 11 11 11 11 11 12 13 14 15 16 17 18 19 20
15 13 2 10 12 14 4 12 12 12 12 12 13 14 15 16 17 18 19 20
1 15 13 10 12 14 16 13 13 13 13 13 13 14 15 16 17 18 19 20
17 12 12 12 12 14 16 18 14 14 14 14 14 14 15 16 17 18 19 20
1 12 11 14 12 14 16 18 5 15 15 15 15 15 15 16 17 18 19 20
19 17 26 15 12 14 16 18 20 16 16 16 16 16 16 16 17 18 19 20
1 19 21 16 14 14 16 18 20 22 17 17 17 17 17 17 17 18 19 20
21 15 2 15 16 14 16 18 20 22 6 18 18 18 18 18 18 18 19 20
1 15 18 14 3 14 16 18 20 22 24 19 19 19 19 19 19 19 19 20
23 21 16 13 18 16 16 18 20 22 24 26 20 20 20 20 20 20 20 20
1 23 14 15 19 18 16 18 20 22 24 26 7 21 21 21 21 21 21 21"""

# Example 11 of the paper: computed preperiod lengths of S_{9,9+d}, 1 <= d <= 234
EXAMPLE11 = [int(x) for x in """10 10 10 10 10 10 10 10 10 10 10 27 28 48 35 37 21 11 11 11 11 11 11 11 11 11 22 23 24 76 79 115 88 90 28 20
20 61 88 52 53 54 55 56 90 67 35 148 153 203 164 166 37 29 82 79 61 62 63 64 65 66 117 88 91 289 301 364 312 315 46 38
101 97 71 72 73 74 75 76 192 109 168 478 495 577 510 512 55 47 120 115 81 82 83 84 85 86 229 130 269 713 736 838 755 755
64 56 139 133 91 92 93 94 95 96 266 151 393 994 1024 1147 1047 1044 73 65 158 151 101 102 103 104 105 106 303 172 539 1321
1359 1504 1386 1379 82 74 177 169 111 112 113 114 115 116 340 193 708 1694 1741 1909 1772 1760 91 83 196 187 121 122 123
124 125 126 377 214 899 2113 2170 2362 2205 2187 100 92 215 205 131 132 133 134 135 136 414 235 1113 2578 2646 2863 2685
2660 109 101 234 223 141 142 143 144 145 146 451 256 1349 3089 3169 3412 3212 3179 118 110 253 241 151 152 153 154 155 156
488 277 1608 3646 3739 4009 3786 3744 127 119""".split()]

if __name__ == "__main__":
    pool = Pool(os.cpu_count() or 2)

    section("1. Validation of the generator against the 20 x 20 tables K and P of the paper (Example 2)")
    Kt = [list(map(int, r.split())) for r in TABLE_K.split("\n")]
    Pt = [list(map(int, r.split())) for r in TABLE_P.split("\n")]
    res = pool.map(job, [(f, d) for d in range(1, 21) for f in range(1, 21)])
    bad = [(f, d, k, p) for f, d, k, p, m in res if (k, p) != (Kt[d - 1][f - 1], Pt[d - 1][f - 1])]
    print(f"400 entries compared, {len(bad)} disagreements")
    for f, g in ((3, 7), (2, 8), (12, 30), (3, 6)):
        print(f"S_({f},{g}): (preperiod, period, modulus) = {kp(f, g)}")

    section("2. The sequences quoted in Example 18 of the paper")
    for f, g in ((3, 248), (3, 251), (3, 497), (3, 500), (332, 831), (332, 832)):
        k, p, m = kp(f, g)
        d = g - f
        h = (d - ((d - 1) % (2 * f) + 1)) // (2 * f)
        pred = f"; Conjecture 9 predicts preperiod {K(f, d)}" if (f <= 4 or h >= 3) else ""
        print(f"S_({f},{g}) [d = {d}]: preperiod {k}, period {p}{pred}")

    section("3. Conjecture 9 (Definition 8) against the paper's own Example 11 (f = 9, h >= 3)")
    for r in range(1, 19):
        rows = [(d, (d - r) // 18) for d in range(r, 235, 18) if (d - r) // 18 >= 3]
        dis = [(d, h, K(9, d), EXAMPLE11[d - 1]) for d, h in rows if K(9, d) != EXAMPLE11[d - 1]]
        print(f"r={r:2d} clause {clause(9, r):8s}: {len(rows) - len(dis)} agree, {len(dis)} disagree"
              + (f"; e.g. d={dis[0][0]} (h={dis[0][1]}): Definition 8 gives {dis[0][2]}, Example 11 lists {dis[0][3]}" if dis else ""))
    got = [kp(9, 9 + d)[0] for d in range(1, 235)]
    print(f"Example 11 itself agrees with recomputation for all 234 values: {got == EXAMPLE11}")

    section("4. Conjecture 9 by clause, 5 <= f <= 40, d <= 250, h >= 3 (no small-h corrections apply)")
    pairs = [(f, d) for f in range(5, 41) for d in range(1, 251) if (d - ((d - 1) % (2 * f) + 1)) // (2 * f) >= 3]
    tally = {}
    for f, d, k, p, m in pool.imap_unordered(job, pairs, chunksize=8):
        r = (d - 1) % (2 * f) + 1
        c = clause(f, r)
        t = tally.setdefault(c, [0, 0, None])
        t[0] += 1
        if K(f, d) != k:
            t[1] += 1
            if t[2] is None or (f, d) < t[2][:2]:
                t[2] = (f, d, K(f, d), k)
    for c in sorted(tally):
        n, b, ex = tally[c]
        print(f"clause {c:8s}: {n:5d} cases, {b:5d} disagree with Definition 8"
              + (f"; first: f={ex[0]}, d={ex[1]}: Definition 8 gives {ex[2]}, actual {ex[3]}" if ex else ""))

    section("5. Conjecture 5 (Definition 3) beyond the verified range: 5 <= f <= 10, 501 <= d <= 560")
    pairs = [(f, d) for f in range(5, 11) for d in range(501, 561)]
    bad = 0
    for f, d, k, p, m in pool.imap_unordered(job, pairs, chunksize=4):
        if L(f, d) != p:
            bad += 1
            print(f"f={f} d={d}: period {p}, Conjecture 5 predicts {L(f, d)}")
    print(f"{len(pairs)} cases, {bad} disagreements")
    pool.close()
    pool.join()
