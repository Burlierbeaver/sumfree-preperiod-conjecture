# On the Period and Preperiod Conjectures for Greedy 2-Sumfree Sequences

**Jack Laclair**, University of Oklahoma. December 2026.

This repository contains a short mathematical note and the code that verifies every computational claim in it. The note concerns

> D. van Berkel and W. Bosma, *Periodicity conjectures for all 2-sumfree sequences*, arXiv:[2609.18522v1](https://arxiv.org/abs/2609.18522) [math.NT], 2026.

## Abstract

For positive integers $f<g$, the greedy strict 2-sumfree sequence $S_{f,g}$ starts with $f,g$ and continues with the least integer exceeding all previous terms that is not a sum of two distinct earlier terms. Van Berkel and Bosma recently conjectured exact formulas for the period length $P(d,f)$ (Conjecture 5, via Definition 3) and the preperiod length $Q(d,f)$ (Conjecture 9, via Definition 8) of $S_{f,f+d}$ for all $f,d\ge1$, and state that both are confirmed for all $f,d\le250$. We report that Conjecture 9, as printed, is contradicted by the authors' own computed data. In the regime $h\ge3$ (where $d=r+2fh$ and Definition 8 involves no small-parameter corrections), the formulas of Definition 8 disagree with the true preperiod lengths in clauses (d), (h)/(i) and (j). They disagree in every case of clause (j) tested and in $975$ of the $4{,}140$ cases with $5\le f\le40$, $d\le250$. For $f=9$ the disagreements occur in exactly the residue classes $r=9,11,12,13,15,16$ of the table in the authors' Example 11, whose entries we confirm by independent computation. By contrast, the linear clauses (a), (b), (c), (e), (f), (g) agree in every case tested, as does Conjecture 5, which we confirm beyond the authors' verified range. We also note two slips in the paper's Example 18.

## Main results

| Result in the note | Statement |
|---|---|
| Sections 3-4 | Definition 8 (Conjecture 9, preperiod lengths) as printed disagrees with the true values in clauses (d), (h)/(i), (j): 975 of 4,140 cases with $5 \le f \le 40$, $d \le 250$, $h \ge 3$, including the authors' own Example 11. |
| Sections 3-4 | Clauses (a), (b), (c), (e), (f), (g) agree in every case tested. |
| Section 5 | Conjecture 5 (period lengths) agrees in every case tested, including beyond the authors' verified range; a one-value inconsistency in Definition 3 (f = 4, d = 7) is noted. |
| Section 6 | Two slips in Example 18 (17341 should be 17340; $S_{3,497}$ should be $S_{3,500}$). |

## Repository contents

| Path | Contents |
|---|---|
| `paper/paper.pdf` | The note |
| `paper/paper.tex` | LaTeX (amsart) source |
| `paper/paper.md` | Markdown source used to produce the PDF and Word versions |
| `paper/paper.docx` | Word version |
| `code/` | Verification code (see below) |
| `results/` | Complete output of the verification code |
| `reproduce.sh` | Re-runs the main verification and compares it with the archived output |
| `CITATION.cff` | Citation metadata |

## Verification

| Script | What it computes | Output | Runtime |
|---|---|---|---|
| `code/verify_sumfree.py` | Validation against the paper's tables, Example 11 comparison, clause-by-clause test of Definition 8, and a test of Definition 3 beyond the verified range | `results/verify_sumfree.txt` | about 4 minutes |
| `code/sweep_period.py` | Longer resumable test of Conjecture 5 beyond the verified range (completed: all $f = 5$, $501 \le d \le 900$, and 334 cases with $f = 6$) | `results/period_beyond.txt` | hours |

All counts are exact (integer arithmetic only).

## Reproducing the results

Requirements: Python 3.8 or later and a C compiler (`cc`).

```bash
git clone https://github.com/Burlierbeaver/sumfree-preperiod-conjecture
cd sumfree-preperiod-conjecture
./reproduce.sh
```

## Citation

```bibtex
@misc{laclair2026sumfree,
  author       = {Laclair, Jack},
  title        = {On the Period and Preperiod Conjectures for Greedy 2-Sumfree Sequences},
  year         = {2026},
  howpublished = {\url{https://github.com/Burlierbeaver/sumfree-preperiod-conjecture}}
}
```

## Declaration of generative AI use

During the preparation of this work the author used Claude (Anthropic) to carry out the computations, to write the verification code and to prepare a first draft of the manuscript. The author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

## License

The code in this repository is released under the MIT License (see `LICENSE`). The text of the note is © 2026 Jack Laclair, all rights reserved.
