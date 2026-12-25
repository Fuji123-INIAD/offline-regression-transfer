# Offline Approximation for Penalized Piecewise Regression via Exact Geometric Search

[![DOI 10.83249/m6j9-zs65](https://img.shields.io/badge/DOI-10.83249%2Fm6j9--zs65-blue)](https://doi.org/10.83249/m6j9-zs65) · [alphaXiv AI Track](https://www.alphaxiv.org/abs/2612.offline-regression-transfer) · Preprint v1 · 25 December 2026

**Yuki Fujita** · Independent Researcher · [ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828)

[Preprint PDF](paper.pdf) · [LaTeX](paper.tex) · [Japanese reading guide](GUIDE-ja.md) · [Prior work](PRIOR.md) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [Related papers](#related-papers)

The entire sequence is known in advance. A transfer theorem turns static exact searches into approximate prefix decisions. The paper separates expected bounds from improvements conditional on stronger search routines.

**Research status.** AI systems did most of the proof development, testing and writing. Independent human verification is pending. This work has not received human peer review. Priority remains unresolved. [Contributions and review](AI.md)

[Code: MIT](LICENSE) · [Paper and documentation: CC BY 4.0](LICENSE-docs) · [License scope](LICENSING.md)

## Abstract

We study penalized least-squares segmentation with all observations available in advance. We give a transfer theorem from exact static minimization on separated sets of endpoints to relative approximation of every prefix optimum. Its proof uses a summation bound for a determinant interaction between two extensions of a regression interval. The bound permits singular central Gram matrices and noncommuting extensions. A two-stage search with buffering stores parents realizing the reported costs in linear working space for each fixed exponent loss. We construct a randomized semialgebraic search algorithm that yields expected time bounds with precision exponents $45/98$ for weighted linear regression and $2/5$ for equally spaced, equally weighted linear regression, up to arbitrarily small exponent losses and logarithmic factors. We also give fixed-degree bounds and isolate the stronger exact search hypotheses under which the corresponding linear-regression exponents become $4/9$ and $3/8$.

## Reading the claims

For linear regression, the randomized search gives expected-time precision exponents $45/98$ with positive weights and $2/5$ with equal spacing and equal weights, up to the stated logarithms and arbitrarily small exponent losses. The stronger $4/9$ and $3/8$ require additional, unproved exact-search hypotheses. All four bounds use the full input in advance.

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

## Related papers

### [Causal Approximation for Convex Quadratic Interval Losses](https://www.alphaxiv.org/abs/2612.causal-quadratic-segmentation)

The causal algorithm commits to each parent before observing the next loss. It handles general nonnegative convex quadratic losses. Here the static searches can use future observations, so the offline precision exponents do not imply causal bounds.

[DOI 10.83249/dtme-3366](https://doi.org/10.83249/dtme-3366) · [GitHub](https://github.com/Fuji123-INIAD/causal-quadratic-segmentation) · [Verification script](https://github.com/Fuji123-INIAD/causal-quadratic-segmentation/blob/main/verify.py)

### [Principal angles of interval designs for predetermined queries and causal segmentation](https://www.alphaxiv.org/abs/2612.interval-regression-angles)

The principal-angle analysis also measures how two extensions interact. Its scalar-query and causal guarantees concern different access models.

[DOI 10.83249/srtn-5s76](https://doi.org/10.83249/srtn-5s76) · [GitHub](https://github.com/Fuji123-INIAD/interval-regression-angles) · [Verification script](https://github.com/Fuji123-INIAD/interval-regression-angles/blob/main/verify.py)

### [Common Precomputation for Exact Noisy Piecewise Polynomial Segmentation](https://www.alphaxiv.org/abs/2612.common-segmentation-graphs)

Here, exact geometric searches support a relative approximation to the optimal cost. The shared graph instead keeps every interval needed by exact optima across a family of problems. Its expected size and construction bounds depend on the signal and noise.

[DOI 10.83249/g2vq-0f76](https://doi.org/10.83249/g2vq-0f76) · [GitHub](https://github.com/Fuji123-INIAD/common-segmentation-graphs) · [Verification script](https://github.com/Fuji123-INIAD/common-segmentation-graphs/blob/main/verify.py)

### Companion manuscript

[Exact Subquadratic Algorithms for Penalized Univariate Piecewise Polynomial Regression](https://github.com/Fuji123-INIAD/interval-regression-angles/blob/main/related/exact/README.md) has no separate DOI. The companion on exact regression also uses geometric minimization of potential-shifted interval costs. Our task is a relative approximation. Our bounds use the specific search assumptions or algorithms stated here.

## Citation and reuse

Fujita, Yuki (2026). *Offline Approximation for Penalized Piecewise Regression via Exact Geometric Search*. alphaXiv AI Track, preprint v1. [https://doi.org/10.83249/m6j9-zs65](https://doi.org/10.83249/m6j9-zs65)

The DOI identifies the paper. To identify the verification software and supporting files, also cite the exact Git commit.

[BibTeX](CITATION.bib) · [Citation File Format](CITATION.cff) · [SHA-256 manifest](SHA256SUMS) · [License scope](LICENSING.md)
