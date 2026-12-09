#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Resumable test of Conjecture 5 (Definition 3 of arXiv:2609.18522v1) beyond the authors'
verified range. Appends one line per (f, d) to the output file and skips pairs already done.

Usage:  python3 sweep_period.py ../results/period_beyond.txt 5 30 501 900
Each line: f d preperiod period modulus conj=<L_f(d)> OK|MISMATCH
"""
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_sumfree import kp  # noqa: E402
from conjectures import L  # noqa: E402


def job(fd):
    f, d = fd
    return (f, d) + kp(f, f + d)


if __name__ == "__main__":
    out = sys.argv[1]
    fmin, fmax, dmin, dmax = map(int, sys.argv[2:6])
    done = set()
    if os.path.exists(out):
        for line in open(out):
            a = line.split()
            done.add((int(a[0]), int(a[1])))
    pairs = [(f, d) for f in range(fmin, fmax + 1) for d in range(dmin, dmax + 1) if (f, d) not in done]
    with Pool(os.cpu_count() or 2) as pool, open(out, "a") as fh:
        for f, d, k, p, m in pool.imap_unordered(job, pairs, chunksize=2):
            c = L(f, d)
            fh.write(f"{f} {d} {k} {p} {m} conj={c} {'OK' if c == p else 'MISMATCH'}\n")
            fh.flush()
