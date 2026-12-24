# Offline Approximation for Penalized Piecewise Regression via Exact Geometric Search

**Yuki Fujita** · Independent Researcher · [ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828) · Preprint, December 2026

[Preprint PDF](paper.pdf) · [LaTeX](paper.tex) · [Japanese reading guide](GUIDE-ja.md) · [Prior work](PRIOR.md)

The entire sequence is known in advance. A transfer theorem turns static exact searches into approximate prefix decisions. The paper separates expected bounds from improvements conditional on stronger search routines.

**Research status.** AI systems did most of the proof development, testing and writing. Independent human verification is pending. This work has not received human peer review. Priority remains unresolved. [Contributions and review](AI.md)

[Code: MIT](LICENSE) · [Paper and documentation: CC BY 4.0](LICENSE-docs) · [License scope](LICENSING.md)

## Abstract

We study penalized least-squares segmentation with all observations available in advance. We give a transfer theorem from exact static minimization on separated sets of endpoints to relative approximation of every prefix optimum. Its proof uses a summation bound for a determinant interaction between two extensions of a regression interval. The bound permits singular central Gram matrices and noncommuting extensions. A two-stage search with buffering stores parents realizing the reported costs in linear working space for each fixed exponent loss. We construct a randomized semialgebraic search algorithm that yields expected time bounds with precision exponents $45/98$ for weighted linear regression and $2/5$ for equally spaced, equally weighted linear regression, up to arbitrarily small exponent losses and logarithmic factors. We also give fixed-degree bounds and isolate the stronger exact search hypotheses under which the corresponding linear-regression exponents become $4/9$ and $3/8$.

## Reading the claims

All observations are available before the computation. The paper distinguishes randomized bounds from bounds conditional on stronger exact search routines.

check.py compares two five-point regressions and associated restrictions, checks exact fits and handles short singular windows. This is not a performance benchmark or an implementation of general geometric searching.

## Reproduction

Use a clean copy. Check the distributed files before rebuilding the PDF. Use Python 3.12 with assertions enabled and its standard library. A command-line replay is provided.

```sh
python3 -IB -X utf8 verify.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

The tests compare the recorded output with a fresh run, allowing differences in line endings. The PDF was built with pdfTeX and TeX Live 2023. Fonts and timestamps can change PDF hashes. The checksums identify the supplied version.

## Related manuscripts

Separately maintained manuscripts are cited by title. Their public availability may differ from that of this preprint.

- *Exact Subquadratic Algorithms for Penalized Univariate Piecewise Polynomial Regression* (Yuki Fujita, 2026). The companion on exact regression also uses geometric minimization of potential-shifted interval costs. Our task is a relative approximation. Our bounds use the specific search assumptions or algorithms stated here.
- *Principal angles of interval designs for predetermined queries and causal segmentation* (Yuki Fujita, 2026). The principal-angle analysis also measures how two extensions interact. Its scalar-query and causal guarantees concern different access models.
- *Causal Approximation for Convex Quadratic Interval Losses* (Yuki Fujita, 2026). The causal algorithm must commit to each parent upon arrival. Our input is available in advance and our bounds do not provide this guarantee.

## Citation and reuse

Please use [CITATION.cff](CITATION.cff) or [BibTeX](CITATION.bib). Cite the commit for a specific snapshot. [SHA-256 manifest](SHA256SUMS) · [MIT for code](LICENSE) · [CC BY 4.0 for the manuscript and documentation](LICENSE-docs) · [Scope](LICENSING.md).
