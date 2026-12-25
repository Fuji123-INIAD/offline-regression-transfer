# Prior work and scope of the comparison

Where both links are given, the DOI identifies the publication and the section, theorem and equation numbers refer to the linked preprint.

## Closest approximation results

The closest result identified in the paper is [*Efficient Algorithms for Least Square Piecewise Polynomial Regression*](https://doi.org/10.4230/LIPIcs.ESA.2021.63) (ESA 2021, LIPIcs 204, article 63). For sorted, unweighted univariate data and fixed polynomial degree, Theorem 1 and Section 3 give a relative approximation in time


$$
O\!\left((n/\varepsilon)\log(2/\varepsilon)\right).
$$


Algorithm 1 computes approximate dynamic programming values and minimizing starts at right endpoints. The present paper explains that, for strictly increasing explanatory variables, the argument in Lemmas 7 and 8 applies to each prefix. Thus approximate prefix values and parents are already available in that setting.

The comparison concerns the dependence on precision, positive observation weights, and the exact searches needed to obtain the stated bounds. The earlier approximation theorem does not supply the stronger exact search assumptions used here. Section 5 of the ESA paper discusses the complexity of exact computation as an open question.

For piecewise constant least squares, [*Approximate Dynamic Programming using Halfspace Queries and Multiscale Monge Decomposition*](https://doi.org/10.1137/1.9781611973082.129) ([2010 preprint](https://arxiv.org/abs/1003.4942)) gives a relative approximation in $O(n\log^2 n/\varepsilon)$ time through its multiscale Monge decomposition in Section 3.2, equation (6) and Corollary 1. Theorem 3 treats additive approximation and its propagation through prefixes. Both approaches group transitions at several scales and minimize costs after adding row offsets. The present paper controls the error of separating two interval endpoints through Gram determinants and the variation in residual cost.

## Related search and matrix results

[*On the Fine-Grained Complexity of One-Dimensional Dynamic Programming*](https://doi.org/10.4230/LIPIcs.ICALP.2017.21) (ICALP 2017, [arXiv version](https://arxiv.org/abs/1703.00941)), especially Lemma 3.8 and Theorem 3.9, also uses static subproblems. Those reductions concern low-rank representations and integer inner products. The present paper gives a constant-regression example with costs $1-1/(j-i)$ on separated endpoints. The reciprocal term forms a Cauchy matrix of unbounded rank. The proposed search instead compares polynomial expressions in interval statistics.

Two further references clarify the scope of the ingredients.

- [*From Log-Determinant Inequalities to Gaussian Entanglement via Recoverability Theory*](https://doi.org/10.1109/TIT.2017.2737546) ([2017 preprint](https://arxiv.org/abs/1703.06149)), Section I, equations (10) and (14), gives related information quantities. The present paper derives its determinant identities and the summation estimate for interval extensions separately.
- [*Hopcroft's Problem, Log-Star Shaving, 2D Fractional Cascading, and Decision Trees*](https://doi.org/10.1137/1.9781611977073.10) ([arXiv version](https://arxiv.org/abs/2111.03744)), Theorem 3.3, gives an $O(n^{4/3})$ planar point-line incidence decision bound. The search required here handles fixed Boolean combinations of polynomial signs, unequal list sizes, and a minimizing start for every requested end.

## Claims and qualifications

Using the geometric search developed in the paper, the stated expected precision exponents for linear regression are $45/98$ with positive weights and $2/5$ with equal spacing and equal weights. These exponents describe the factor multiplying $n$ in the approximation branch, with additional powers of $\log(2n)$ and an arbitrarily small positive exponent loss. An exact alternative supplies a separate bound in terms of $n$. The stronger precision exponents $4/9$ and $3/8$ depend on unproved exact search assumptions.

The results concern offline computation on an exact real RAM with fixed dimension and linear working space. They provide no practical speed comparison, numerical stability guarantee, or optimality result for the precision exponents. This account follows the comparisons and references supplied in the paper. Independent human verification of the proofs has not been established.

## Related preprints by the author

[Causal Approximation for Convex Quadratic Interval Losses](https://doi.org/10.83249/dtme-3366) (alphaXiv AI Track, v1, 2026). The causal algorithm commits to each parent before observing the next loss. It handles general nonnegative convex quadratic losses. Here the static searches can use future observations, so the offline precision exponents do not imply causal bounds.

[Principal angles of interval designs for predetermined queries and causal segmentation](https://doi.org/10.83249/srtn-5s76) (alphaXiv AI Track, v1, 2026). The principal-angle analysis also measures how two extensions interact. Its scalar-query and causal guarantees concern different access models.
