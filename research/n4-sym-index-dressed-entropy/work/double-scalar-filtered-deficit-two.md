# Filtered compact deficit-two current

Date: 2026-10-20. The complete deficit-two current on the common original-root chart admits a signed norm for analytic functions of finitely many normalized collective moments. In particular, its established compact suppression extends from additional insertion one to the actual central polynomial filter of degree $O(N^2/\beta^2)$. The estimate is uniform in the one-sided scalar regulators and at the equal-color limit. The inverse-axis correction is kept and estimated through its joint raw Cauchy moment. No full-rank total variation or separate confluent residue norm is used.

The exact current and chart are those of [double-scalar-common-mean.md](double-scalar-common-mean.md), the outgoing-pole argument is [squashed-boundary-light.md](squashed-boundary-light.md), and the collective calculus is [double-scalar-collective-core-filter.md](double-scalar-collective-core-filter.md). This is a new numerator-stability deduction from those estimates, rather than a new deformation of the closed central integral. It awaits independent review.

## Actual compact functional

Let $r=N-2$ and retain the common original-root chart

$$
v_i=e^{2\pi i(c+\xi_i)},\qquad
\xi_i\in[-L,L],\qquad \sum_{i=1}^{r}\xi_i=0.
\tag{1}
$$

Its measure, Weyl factor, and exact abelian removal are those of common-mean (3)–(6). In particular, the chart is chosen before marking a root. Keep the full regular source $e^{R_N}$, its balance dependence, and the complete pointwise identity

$$
\mathscr A_{2\mid r}
=c_{\rm sc}^2\left(\frac12B_{11}+B_{12}-J_-+E_{--}\right).
\tag{2}
$$

The original-root chart indicator multiplies all of (2) before estimation. The terms on its right use their specified broad rectangles, strict inner inverse rectangle, and inverse-axis boundary prescription. They are not arbitrary choices of residues.

Write $\mathcal T_N[B]$ for the resulting complete compact $SU(N)$ deficit-two contribution with symmetric additional physical insertion $B(Z)$, divided by

$$
\mathcal M_N=\exp[(N^2-1)\mathcal F],
\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{3}
$$

All of the hypotheses of the compact estimate are retained. In particular:

* The scalar phases satisfy $\operatorname{Re}\Delta_s=1/3+O(\beta)$ and $|1-s^3|\ge c_0\beta$ for $s=t,u$.
* The angular-period, nome-layer, rectangle, and spare analytic-width margins are fixed in the parameter order used in common-mean and boundary-light.
* Both exterior scalar regulators use their inherited side and are much smaller than the fixed temperature scale.
* The inverse-axis raw/core pair uses the real trace $\sum x+a=0$. Its return divisor stays a fixed scaled distance from the joint rectangle vertices, and its pole and trace normals are independent.

Let

$$
\begin{aligned}
E_N={}&-\frac{cN}{\beta^2}
+\frac{CNL_1^2}{\beta^2}
+\frac{CN}{\beta}
+CN\left(1+\log\frac1\beta\right)\\
&+\frac C{\beta^2}+C\log\frac N\beta,
\qquad M_{2,N}=e^{E_N},
\end{aligned}
\tag{4}
$$

with constants enlarged once to include the finite term sum and fixed rank polynomials. Thus the existing theorem is $|\mathcal T_N[1]|\le M_{2,N}$. After choosing $L_1$ and then $\beta$ sufficiently small, $E_N\le-c'N/\beta^2$ for large $N$. The number $M_{2,N}$ is an upper allowance; it is not the signed value of the current.

## Stability under one-body numerator

Remove the common center $z_*=e^{2\pi ic}$. In the first three terms of (2), $N-2$ slots are retained compact roots and two slots are broad auxiliaries. In the inverse-axis term, $N-3$ retained slots form the core and the three exceptional slots are the marked root and its two inverse descendants. This is the original physical slot count, before any symbolic collapse of an alphabet.

Choose once a slightly enlarged collection $\Omega_{\rm c}$ of the compact-core domains used in the moment estimate, including the actual segment, enlarged saddle box, narrow endpoint rectangles, and the complex neighborhoods needed for the finite number of joint Cauchy derivatives. Let $\Omega_{\rm e}$ contain the exceptional physical slots on the broad contours and inverse triples, including their small complex neighborhoods for the single global color derivative. Express these sets in $z/z_*$ coordinates. These domains have margins independent of $N$ and of the exterior regulator, at fixed admissible temperature; in physical angular coordinates the relevant normal margin is proportional to $\beta$.

If $V$ is holomorphic on these domains and

$$
|V|\le e^{B_{\rm c}}\text{ on }\Omega_{\rm c},
\qquad |V|\le e^{B_{\rm e}}\text{ on }\Omega_{\rm e},
\qquad B_{\rm c},B_{\rm e}\ge0,
\tag{5}
$$

then the proof of the compact estimate gives the refined numerator bound

$$
\boxed{
\left|\mathcal T_N\!\left[\prod_{j=1}^{N}V(z_j/z_*)\right]\right|
\le M_{2,N}\exp(NB_{\rm c}+3B_{\rm e}).
}
\tag{6}
$$

The slightly wasteful coefficient $N$ in (6) makes one uniform expression for all four terms. It can be replaced termwise by $N-2$ or $N-3$, with respectively two or three exceptional factors. The constants in $E_N$ do not depend on $V$, $B_{\rm c}$, or $B_{\rm e}$.

For $B_{11}$, $B_{12}$, and the strict two-contour representation of $J_-$, the proof is the ordinary analytic-numerator theorem: multiply each retained one-body weight by $V$, charge its logarithmic upper bound once per retained slot, and keep the two external factors in the external source. The strict contour gaps and the exact physical regular source are unchanged. This uses the signed core estimate before the two auxiliary integrations.

For $E_{--}$, use the degree-one triangular identity of boundary-light (13). Multiplication by $V$ leaves its clearing polynomial and its one boundary-row structure unchanged. Every analytic cofactor has $V$ in each of its represented core slots, and the single raw moment has the remaining core factor $V$. The three exceptional slots contribute precisely the three corresponding numerator factors. Consequently the common exponential bound is $e^{nB_{\rm c}+3B_{\rm e}}$, where $n=N-3$.

The joint Cauchy estimate differentiates its amplitude a fixed number of times. Use Cauchy estimates on the spare joint neighborhoods in $\Omega_{\rm c}$ and $\Omega_{\rm e}$ before taking a bound. These derivatives cost only fixed inverse powers of the neighborhood width and fixed rank polynomials; their numerator contribution remains $e^{nB_{\rm c}+3B_{\rm e}}$. In particular, no polynomial in an unspecified derivative norm of $V$ is left in (6).

The equal-color term is one divided difference of the full axis functionals. Its one global logarithmic color derivative may differentiate the raw pole, producing its already controlled order-two Cauchy denominator, or differentiate a holomorphic amplitude. The latter is treated by the same spare-width Cauchy estimate. The unmarked physical root coordinates and $z_*$ are held fixed under this derivative; only the descendant slots in the inserted physical alphabet vary. The source remains the full evaluated $N$-slot source. There is no independently color-summed weight at each retained coordinate.

For high FI, shift exactly the same $n-1$ analytic directions as in boundary-light (21). The numerator is holomorphic on all their shifted segments and endpoint curtains. Its fixed finite derivative cost changes only the existing rank polynomial; it changes neither the number of shifted directions nor the one-sided raw-pole order. The endpoint Gaussian and the original source balancing therefore absorb those polynomials as in the uninserted proof. This proves (6), including the uniform one-sided boundary value.

The need for the spare neighborhoods is substantive. A bound only on the real chart does not control the derivatives of the joint Cauchy amplitude. The neighborhoods here are precisely the same fixed-margin neighborhoods already used for the physical amplitude and its finite derivatives in the compact theorem; the new numerator is required on them as well.

## Collective operator norm

Let $\phi_1,\ldots,\phi_s$ be holomorphic on $\Omega_{\rm c}\cup\Omega_{\rm e}$, with

$$
|\phi_j|\le q_{{\rm c},j}\text{ on }\Omega_{\rm c},
\qquad |\phi_j|\le q_{{\rm e},j}\text{ on }\Omega_{\rm e}.
$$

Define, using all $N$ physical slots,

$$
A_j(Z)=\frac1N\sum_{a=1}^{N}\phi_j(z_a/z_*),
\qquad d_{N,j}=q_{{\rm c},j}+\frac3Nq_{{\rm e},j}.
\tag{7}
$$

For fixed $c$, the generating insertion is symmetric in the complete physical alphabet. Apply (6) to

$$
V_\lambda(z)=\exp\left(\frac1N\sum_j\lambda_j\phi_j(z)\right).
$$

It gives the entire generating-function estimate

$$
\boxed{
\left|\mathcal T_N\!\left[e^{\sum_j\lambda_jA_j}\right]\right|
\le M_{2,N}\exp\left(\sum_jd_{N,j}|\lambda_j|\right).
}
\tag{8}
$$

This is an estimate of the complete grouped current. Its derivation retains the cancellation between colors and the joint marked-root integration; it is not a bound on individual residue coefficients.

The moment argument of collective-core-filter (3)–(4) now applies without alteration. If $F$ is holomorphic on a neighborhood of $|a_j|\le r_j$, with $r_j>d_{N,j}$, then

$$
\boxed{
|\mathcal T_N[F(A)]|
\le3^sM_{2,N}\|F\|_{\mathbf r}
\prod_{j=1}^{s}\left(1-\frac{d_{N,j}}{r_j}\right)^{-2}.
}
\tag{9}
$$

At a positive regulator the functional is an ordinary compact grouped contour expression and is entire in $\lambda$. The estimates are uniform as the regulator vanishes. The joint boundary theorem gives the one-sided limit, so the same moment estimate and (9) pass to that limit. There is no interchange based on a singular absolute majorant.

## Actual central polynomial

Take

$$
\phi_+(z)=z-1,\qquad \phi_-(z)=z^{-1}-1.
$$

The compact physical core domains satisfy $|z-1|+|z^{-1}-1|\le C(L+\beta)$ after choosing the fixed auxiliary widths and period margins. The exceptional domains have bounded radius and bounded reciprocal radius. Thus

$$
d_{N,\pm}\le C(L+\beta)+\frac CN.
\tag{10}
$$

The complete invariant statistic has its exact original normalization:

$$
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2}
=1-(1+A_+)(1+A_-).
\tag{11}
$$

The marked inverse boxes in (11) are their actual complex values. They are not replaced by their real comparison representatives used in the action inequality.

Use the fixed filter $C_K=1-D_K$ of analytic-localization, and its constants $c_0,A_0>0$. Choose a fixed $r>0$ with

$$
2r+r^2\le\frac{c_0}{2A_0}.
$$

Choose $L$, then the fixed temperature, sufficiently small, and take $N$ large, so that $d_{N,+},d_{N,-}\le r/2$. On the polydisk $|a_+|,|a_-|\le r$,

$$
|D_K(1-(1+a_+)(1+a_-))|\le e^{-c_0K/2}.
$$

Equation (9) gives the explicit signed estimate

$$
\boxed{
|\mathcal T_N[C_K(Q_N)]-\mathcal T_N[1]|
\le144M_{2,N}e^{-c_0K/2}.
}
\tag{12}
$$

In particular,

$$
\boxed{
|\mathcal T_N[C_K(Q_N)]|
\le e^{E_N}\left(1+144e^{-c_0K/2}\right).
}
\tag{13}
$$

For the actual choice $K=\lceil\Lambda N^2/\beta^2\rceil$, the complete filtered compact deficit-two term therefore has the same $e^{-c'N/\beta^2}$ suppression as the unfiltered term. Its filter-removal error has the additional factor $e^{-c_0\Lambda N^2/(2\beta^2)}$. Neither a polynomial coefficient norm growing with $K$ nor a new quadratic-rank pressure loss occurs.

This is uniform at $t=u$ within the nonzero-return phase domain and under the prescribed simultaneous one-sided approach of the two radial gaps to zero. It does not extend through the genuine scalar-return divisor $s^3=1$, which is excluded by the retained hypothesis $|1-s^3|\ge c_0\beta$.

## Scalable part and missing contour

The mechanism extends any *established* fixed-block joint-current estimate whose proof has a fixed number of raw Cauchy moments, fixed pole order, and spare holomorphic amplitude neighborhoods. Cauchy estimates absorb the fixed derivatives before the normalized collective generating fields are optimized. The analytic insertion degree then disappears from the resulting operator constant.

For the present current all three requirements have been supplied by the exact deficit-two decomposition and the real common-mean chart. This establishes its high-degree-filter norm with an arbitrarily large retained core. It does not supply those requirements for growing deficit. There one needs a bound on the number and order of joint raw moments, the source width, and the factorial cost of the grouped residue operator.

The full central filtered integral still includes the complement of the common original-root chart, all higher-deficit terms, and the outgoing-merger currents generated by a new contour deformation. Equation (13) controls the complete compact deficit-two contribution in its actual normalization; it neither discards those terms nor identifies the global central integral with the compact chart.

The frozen complete attached current still has its genuine outgoing pole at $v_j=s^3v_i$. This theorem does not assert that it is a holomorphic source in the original roots. That pole is included in the jointly integrated inverse-axis term, with one marked root and one raw moment. The multiple-mark trace-face issue in [double-scalar-trace-face-obstruction.md](double-scalar-trace-face-obstruction.md) therefore does not occur in this proof: the first three terms of (2) retain their fixed-gap contour representations, while the last has only one raw/marked pair. A higher-deficit extension with several independently marked poles requires a separate joint-face or surviving-analytic-direction estimate.
