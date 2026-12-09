# SPDX-License-Identifier: MIT
"""Conjectured period length L_f(d) (Definition 3 / Conjecture 5) and preperiod length
Q(d,f) = K_r(h,f) (Definition 8 / Conjecture 9) of van Berkel & Bosma, arXiv:2609.18522v1.
Implemented for f >= 3, where the blocks of Definition 3 do not overlap."""
from fractions import Fraction as Fr

def L(f, d):
    assert f >= 3
    qm, qp = f // 2, (f + 1) // 2
    if 1 <= d <= f - 1:
        val = f
    else:
        k = (d + f) // (2 * f)              # block k covers (2k-1)f <= d <= (2k+1)f - 1
        base = (2 * k - 1) * f
        j = d - base
        if 0 <= j <= qm:
            val = k * (f + 1 + j)                                   # (2)
        elif f % 2 == 1 and j == qp:
            val = qp                                                # (3)
        elif qp + 1 <= j <= qp + 1 + qm + 1:
            jj = j - (qp + 1)
            val = k * (f + 1 + qm) + qp + 1 - jj * (k - 1)          # (4)
            if d == 2 * k * f - 1 and (f <= 4 or k > 1):
                val -= k
        else:
            assert 2 * k * f + 3 <= d <= (2 * k + 1) * f - 1, (f, d)
            val = (k + 1) * (f - 1) + 3                             # (5)
            if k == 1: val += 1
            if k == 2 and d == 4 * f + 3: val = 3 * f + 1
    if f == 3:
        if d % 6 == 5: val = 2
        special = {6: 4, 7: 2, 8: 4, 9: 4, 10: 5, 15: 26}
        if d in special: val = special[d]
        if d % 6 == 4 and d >= 16: val += Fr(d + 20, 6)
        if d % 6 == 3 and d >= 21: val += 4
    if f == 4:
        if d == 5: val = 2
        if d == 36: val = 5
        if d % 8 == 4 and d >= 44: val += Fr(d + 44, 8)
    return val

def K(f, d):
    r = (d - 1) % (2 * f) + 1
    h = (d - r) // (2 * f)
    if f == 3:
        tab = {1: lambda h: {0: 4, 1: 5, 2: 8}.get(h, 7 * h + 13),
               2: lambda h: {0: 4, 1: 5}.get(h, 6 * h + 13),
               3: lambda h: {0: 4, 1: 19, 2: 36, 3: 81}.get(h, 10 * h + 19),
               4: lambda h: 4 if h == 0 else 9 * h + 14,
               5: lambda h: {0: 9, 1: 26}.get(h, Fr(21, 2) * h * h + Fr(27, 2) * h),
               6: lambda h: 3 * h + 5}
        return tab[r](h)
    if f == 4:
        def k6(h):
            if h <= 3: return {0: 5, 1: 14, 2: 20, 3: 51}[h]
            return Fr(25, 4) * h * h - 7 if h % 2 == 0 else Fr(25, 4) * h * h - Fr(29, 4)
        tab = {1: lambda h: {0: 5, 1: 6, 2: 10}.get(h, 9 * h + 15),
               2: lambda h: {0: 5, 1: 6}.get(h, 8 * h + 15),
               3: lambda h: {0: 5, 1: 6, 2: 43}.get(h, 5 * h + 16),
               4: lambda h: {0: 5, 1: 12, 2: 116, 3: 112, 4: 193}.get(h, 32 * h + 40),
               5: lambda h: {0: 5, 1: 13}.get(h, 11 * h + 15),
               6: k6,
               7: lambda h: 11 if h == 0 else 4 * h + 9,
               8: lambda h: 4 * h + 6}
        return tab[r](h)
    assert f >= 5
    if r == 1: v = (2 * f + 1) * h + (2 * f + 7)
    elif r == 2: v = (2 * f) * h + (2 * f + 7)
    elif 3 <= r <= f - 1: v = (f + 1) * h + (3 * f + 1 + r)
    elif r == f: v = (4 * f + 1) * h + (5 * f - 3)
    elif r == f + 1: v = (2 * f + 3) * h + (2 * f + 7)
    elif r == 2 * f - 1: v = f * h + (2 * f + 1)
    elif r == 2 * f: v = f * h + (f + 2)
    elif r == f + 2:
        v = (4 * f + 9) * h * h + (4 * f + 9) * h
        if d % (4 * f) == (3 * f + 2) % (4 * f): v -= 1
    else:
        assert f + 3 <= r <= 2 * f - 2
        q = (f + 1) // 2
        s = r - (f + q)
        if f % 2 == 0:
            if s == 0: v = Fr(9 * f + 14, 4) * h * h + Fr(15 * f + 42, 4) * h + Fr(3 * f + 2, 2)
            elif s > 0: v = Fr(9 * f + 16 - 2 * s, 4) * h * h + Fr(15 * f + 40 + 10 * s, 4) * h + Fr(3 * f + 2 * s, 2)
            else: v = Fr(9 * f + 16 + 2 * s, 4) * h * h + Fr(15 * f + 42 + 6 * s, 4) * h + Fr(3 * f + 2 + 2 * s, 2)
        else:
            if s == 0: v = Fr(9 * f + 15, 4) * h * h + Fr(15 * f + 45, 4) * h + Fr(3 * f - 1, 2)
            elif s > 0: v = Fr(9 * f + 15 - 2 * s, 4) * h * h + Fr(15 * f + 45 + 10 * s, 4) * h + Fr(3 * f + 1 + 2 * s, 2)
            else: v = Fr(9 * f + 15 + 2 * s, 4) * h * h + Fr(15 * f + 45 + 6 * s, 4) * h + Fr(3 * f + 3 + 2 * s, 2)
    # corrections (k0)-(k7), applied cumulatively
    if h == 0: v -= 2 * f + r
    if h == 1: v -= 3 * f + r
    if r == 1 and h == 0: v += f - 5
    if r == 1 and h == 1: v -= 5
    if r == 1 and h == 2: v -= 4 * f + 7
    if r == 2 and h == 0: v += f - 4
    if r == 2 and h == 1: v -= 3
    if r == 3 and h == 2: v += 4 * f + 1
    return v
