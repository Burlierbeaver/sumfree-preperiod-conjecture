---
title: "On the Period and Preperiod Conjectures for Greedy 2-Sumfree Sequences"
author: "Jack Laclair"
date: "December 2026"
---

## Abstract

For positive integers $f<g$, the greedy strict 2-sumfree sequence $S_{f,g}$ starts with $f,g$ and continues with the least integer exceeding all previous terms that is not a sum of two distinct earlier terms. Van Berkel and Bosma recently conjectured exact formulas for the period length $P(d,f)$ (Conjecture 5, via Definition 3) and the preperiod length $Q(d,f)$ (Conjecture 9, via Definition 8) of $S_{f,f+d}$ for all $f,d\ge1$, and state that both are confirmed for all $f,d\le250$. We report that Conjecture 9, as printed, is contradicted by the authors' own computed data. In the regime $h\ge3$ (where $d=r+2fh$ and Definition 8 involves no small-parameter corrections), the formulas of Definition 8 disagree with the true preperiod lengths in clauses (d), (h)/(i) and (j). They disagree in every case of clause (j) tested and in $975$ of the $4{,}140$ cases with $5\le f\le40$, $d\le250$. For $f=9$ the disagreements occur in exactly the residue classes $r=9,11,12,13,15,16$ of the table in the authors' Example 11, whose entries we confirm by independent computation. By contrast, the linear clauses (a), (b), (c), (e), (f), (g) agree in every case tested, as does Conjecture 5, which we confirm beyond the authors' verified range. We also note two slips in the paper's Example 18.

**Keywords:** sum-free sequence; greedy sequence; ultimate periodicity; Stanley sequence; computational number theory.

**2020 Mathematics Subject Classification:** 11B83, 11Y55, 11B13.

## 1. Introduction

Let $f\ge1$ and $g>f$. The strict, greedy 2-sumfree sequence $S_{f,g}=(s_0,s_1,\dots)$ is defined by $s_0=f$, $s_1=g$, and, for $k\ge2$, by letting $s_k$ be the least integer greater than $s_{k-1}$ that is not of the form $s_i+s_j$ with $i<j<k$ [1]. Write $d=g-f$. Following [1], $S_{f,g}$ is *eventually periodic with preperiod $k$ and period $p$* if the difference sequence $D_{f,g}=(s_i-s_{i-1})_{i\ge1}$ is eventually periodic with minimal preperiod length $k$ and minimal period length $p$. Equivalently, $s_{i+p}-s_i$ is constant for all $i\ge k$, with $k$ and $p$ minimal.

Van Berkel and Bosma [1] conjecture that every such sequence is eventually periodic (their Conjecture 1). They also give exact conjectural formulas for the period length $P(d,f)$ and the preperiod length $Q(d,f)$.

- **Conjecture 5 of [1].** $P(d,f)=L_f(d)$ for all $f,d\ge1$, where $L_f$ is given in Definition 3 of [1].
- **Conjecture 9 of [1].** $Q(d,f)=K_r(h,f)$ for all $f,d\ge1$, where $d=r+2fh$ with $1\le r\le2f$ and $K_r$ is given in Definition 8 of [1].

Theorem 16 of [1] states that both conjectures correctly predict all values for $f\le250$ and $f<g\le f+250$, and Theorem 17 states the same for period lengths with $f,d\le500$.

For $f\ge5$, Definition 8 assigns to each residue class $r$ a linear function of $h$ (clauses (a)–(g)) or a quadratic function of $h$ (clauses (h), (i), (j)). It then lists corrections (k0)–(k7), all of which apply only when $h\le2$. In the regime $h\ge3$, therefore, Definition 8 is a single closed formula per residue class. We compare these formulas with the true preperiod lengths.

## 2. Computation

We generate $S_{f,g}$ exactly, using a bitset of the 2-sums of the terms found so far. From a long initial segment we read off the minimal $k$ and $p$ such that $s_{i+p}-s_i$ is constant for $i\ge k$. We certify ultimate periodicity with Theorem 15 of [1]: we choose $M$ a multiple of the period of the characteristic sequence with the preperiod contained in $[0,M)$, and check that the characteristic sequence on $[M,5M)$ consists of four identical nonzero blocks. If the certificate fails, the computed range is doubled.

As a check, the program reproduces all $400$ entries of the $20\times20$ matrices of preperiod and period lengths in Example 2 of [1], and all worked examples in [1] ($S_{3,7}$, $S_{2,8}$, $S_{12,30}$, $S_{3,6}$). It also reproduces the full list of $234$ preperiod lengths for $f=9$, $1\le d\le234$, given in Example 11 of [1]. We implemented Definitions 3 and 8 separately. We checked the implementation of Definition 3 against the conjectured values listed in Examples 4, 6 and 7 of [1]. They agree except at a single value, discussed in Section 5.

## 3. Conjecture 9 and the authors' Example 11

Example 11 of [1] lists the computed preperiod lengths of $S_{9,9+d}$ for $1\le d\le234$, and these values are correct. For $f=9$, Definition 8 is meant to predict them. Table 1 compares the two for $h\ge3$, residue class by residue class.

**Table 1.** Definition 8 against Example 11 of [1], $f=9$, $h\ge3$ (ten values of $h$ per class).

| $r$ | clause | agree | disagree | first disagreement |
|---:|:---|---:|---:|:---|
| 1–8, 10, 14, 17, 18 | (a), (b), (c), (e), (i0), (f), (g) | 10 each | 0 | — |
| 9 | (d) | 0 | 10 | $d=63$: formula $153$, data $117$ |
| 11 | (j) | 0 | 10 | $d=65$: formula $539$, data $91$ |
| 12, 13 | (i2) | 0 | 10 each | $d=66$: formula $346$, data $289$ |
| 15, 16 | (i1) | 0 | 10 each | $d=69$: formula $369$, data $312$ |

For instance, in the class $d\equiv9\pmod{18}$, clause (d) gives $K_9(h,9)=37h+42$. Example 11 lists $117$ at $h=3$ and $192,229,266,\dots$ for $h\ge4$, that is $37h+44$. The slope agrees, but the constant term does not, and $h=3$ is irregular. In the class $d\equiv11\pmod{18}$, clause (j) gives $45h^2+45h$. Example 11 lists $91,168,269,393,\dots$ for $h=3,4,5,6,\dots$, whose second differences ($24,23,22,23,\dots$) are close to $45/2$ rather than $90$. This suggests that a factor of $\frac14$ is missing from the quadratic coefficient in clause (j).

## 4. Conjecture 9 for $5\le f\le40$

Table 2 extends the comparison to all $5\le f\le40$ and $d\le250$ with $h\ge3$. Every case lies inside the range of Theorem 16 of [1].

**Table 2.** Definition 8 against true preperiod lengths, $5\le f\le40$, $d\le250$, $h\ge3$.

| clause | cases | disagreements | first disagreement $(f,d)$: formula vs. true value |
|:---|---:|---:|:---|
| (a) $r=1$ | 182 | 0 | — |
| (b) $r=2$ | 182 | 0 | — |
| (c) $3\le r\le f-1$ | 1751 | 0 | — |
| (d) $r=f$ | 166 | 159 | $(5,35)$: $85$ vs. $69$ |
| (e) $r=f+1$ | 165 | 0 | — |
| (f) $r=2f-1$ | 148 | 0 | — |
| (g) $r=2f$ | 148 | 0 | — |
| (h0)/(i0) $s=0$ | 158 | 52 | $(5,38)$: $232$ vs. $228$ |
| (h1)/(i1) $s>0$ | 547 | 231 | $(6,46)$: $268$ vs. $225$ |
| (h2)/(i2) $s<0$ | 528 | 368 | $(7,52)$: $290$ vs. $241$ |
| (j) $r=f+2$ | 165 | 165 | $(5,37)$: $347$ vs. $59$ |

In total, Definition 8 disagrees with the true preperiod length in $975$ of the $4{,}140$ cases. So Conjecture 9, with $K_r$ as printed in Definition 8, does not hold in the range covered by Theorem 16 of [1]. The disagreements are confined to the residue classes $r=f$ and $f+2\le r\le2f-2$, and in clause (j) they are total. The pattern is consistent with typographical errors in clauses (d), (h), (i) and (j) rather than with a failure of the underlying conjecture. In particular, every linear clause other than (d) is confirmed in all cases tested. We therefore offer these comparisons, and the complete data in the accompanying repository, as material for a corrected statement rather than as evidence against the authors' predictions.

We have restricted attention to $h\ge3$ because the corrections (k0)–(k7) for $h\le2$ admit more than one reading. For example, applied to clause (d), (k0) would make $K_f(0,f)=(5f-3)-3f=2f-3$, whereas Theorem 14 of [1] gives preperiod $f+1$ at $d=f$. We draw no conclusions in that regime.

## 5. Conjecture 5 beyond the verified range

In contrast, the period-length formula of Definition 3 agrees with the true period length in every case we tested. This includes all $3\le f\le40$ with $d\le250$ in the regime $k\ge2$ of Definition 3 (where $d\ge3f$), and $974$ distinct cases beyond the range $d\le500$ of Theorem 17 of [1]. These comprise all $5\le f\le10$ with $501\le d\le560$, all $f=5$ with $501\le d\le900$, and $334$ cases with $f=6$ and $d\le836$. We found no counterexample to Conjecture 5 in the regime $k\ge2$. The exact counts are recorded in the repository.

There is one small inconsistency in Definition 3 itself, in the block $k=1$. Clause (4) subtracts $k$ from $L_f(2kf-1)$ "if $f\le4$ or $k>1$". For $f=4$ and $k=1$ this gives $L_4(7)=9$. However, Example 6 of [1] lists $P(7,4)=10$, and the matrix of computed period lengths in Example 2 of [1] also gives $10$, which agrees with our computation. The condition should apparently read "$k>1$". This is why we restrict our test of Conjecture 5 to $k\ge2$.

## 6. Two slips in Example 18

Example 18 of [1] states that the longest preperiod for $f,d\le250$ is $17341$, "for $f=3$ and $g=248$", and that "$S_{3,497}$ has preperiod length $71709$ (period 2)". With $g$ meaning the second term, as elsewhere in [1], we find:

- $S_{3,248}$ (so $d=245$) has preperiod $17340$ and period $2$. This value $17340$ is also the value given by Definition 8 (clause $K_5$ for $f=3$, $h=40$).
- $S_{3,497}$ has preperiod $505$ and period $251$. The values quoted in [1] belong to $S_{3,500}$, that is $d=497$, which has preperiod $71709$ and period $2$, again as predicted by Definition 8.

So "$g$" in Example 18 should read "$d$" in the second statement, and $17341$ should read $17340$.

## Data availability

All computations are reproducible with the code at <https://github.com/Burlierbeaver/sumfree-preperiod-conjecture>. The repository contains a C program that generates $S_{f,g}$ exactly, a Python implementation of Definitions 3 and 8 of [1], and a driver script that produces every number in this note, together with the complete output.

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this work the author used Claude (Anthropic) to carry out the computations reported in Sections 2–6, to write the verification code described under Data availability, and to prepare a first draft of the manuscript. The author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

## References

[1] D. van Berkel and W. Bosma, Periodicity conjectures for all 2-sumfree sequences, arXiv:2609.18522v1 [math.NT], 2026.
