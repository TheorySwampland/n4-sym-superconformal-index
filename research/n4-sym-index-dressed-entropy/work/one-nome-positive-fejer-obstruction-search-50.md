# Positive-density obstruction search on the actual profile

Date: 2026-10-27. Batch 50, baseline `798924b`. A bounded search over positive centered Fejér mixtures found no positive-action candidate at the three selected radii of the actual complete center profile:

| Radius | Actual phase | Circle height | Best computed candidate action |
| ---: | ---: | ---: | ---: |
| $0.9$ | $0.0516373383$ | $0.4889784658$ | $-0.5520258700$ |
| $0.8$ | $0.1094353971$ | $0.4854093019$ | $-0.4561598632$ |
| $0.365$ | $0.5389191353$ | $0.4322255439$ | $-0.4570349795$ |

These are numerical candidate values, not global upper bounds. No positive explicit measure was found to certify, so this branch does not establish an obstruction to the global total-variation method. It also does not establish that such an obstruction is absent.

The entry was reread in full. The [search code](one-nome-positive-fejer-search-50.py) and [recorded candidates](one-nome-positive-fejer-search-50.json) are new batch-50 files. The calculation used one numerical thread, three physical radii, and six starts per radius. No particle-rank scan, covariance Gram optimization, report edit, or commit was performed. The worker exited successfully.

## Actual complete profile

The center is $c(r)=re^{i\psi_{47}(r)}$. The phase is exactly the profile defined in [batch 47](one-nome-origin-all-shape-bound-47.md): it equals $\phi=\arctan(2/3)$ through $r=0.36$, interpolates smoothly on $[0.36,0.37]$, and equals the original global boundary profile thereafter. At the transition midpoint $r=0.365$, the smooth-step weight is $1/2$; the phase is the average of $\phi$ and the boundary-profile phase at that radius.

The tested circle height was derived from this phase. It was not selected independently to improve the action. Every selected point remains inside the physical nesting domain, so the full transformed logarithmic kernel and its centered-moment expansion apply.

## Positive centered candidate class

Let $D=24$ and use $96$ equally spaced angles $\theta_j=2\pi j/96$. A nonnegative mixture of translated Fejér kernels has moments

$$
\rho_k=\left(1-\frac{k}{D+1}\right)
\sum_{j=0}^{95}w_j e^{ik\theta_j},\qquad 1\le k\le D,
\qquad \rho_k=0\quad(k>D).
\tag{1}
$$

The intended exact feasibility constraints are

$$
w_j\ge0,\qquad \sum_jw_j=1,\qquad
\sum_jw_j\cos\theta_j=0,\qquad
\sum_jw_j\sin\theta_j=0.
\tag{2}
$$

They make the density positive and centered, with $\rho_1=0$. The search allows the full complex moment vector. It imposes no reflection symmetry or even-density restriction.

For $y_k=\rho_k/\sqrt{k}$, $k\ge2$, the objective is the full transformed mean-field functional

$$
\mathscr E_c(\rho)
=\operatorname{Re}S(c)+2\tau(c)\cdot\operatorname{Re}y
+y^*(\mathsf H(c)-I)y.
\tag{3}
$$

The negative identity is the complete Haar energy for this finite-degree density. The scalar, linear, and quadratic terms retain the physical source phases.

Each radius used the uniform density, three antipodal mixtures, and two rotated threefold mixtures as starting points. The asymmetric starts prevent the computation from being confined to the real-moment subspace merely by its initialization. All eighteen solves reported successful termination. The best candidates had centering residuals below $4.3\times10^{-13}$ and nonnegative reported weights. Their largest imaginary moments were about $2.8\times10^{-6}$, $1.1\times10^{-5}$, and $9.6\times10^{-7}$, respectively. This numerical tendency toward near-even candidates is not a proof that reflection averaging bounds the action from above.

## Complete physical kernel and computational cutoff

The coefficients were assembled from the exact physical-factor representation, rather than the older source-power substitution outside its operator convergence domain. For each factor $A$, put

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2}.
$$

The normalized factor matrix is

$$
(\mathsf D_A)_{kl}
=\sqrt{kl}\sum_{n=1}^{\min(k,l)}
\frac{t_A^n}{n}
\binom{k-1}{n-1}\binom{l-1}{n-1}
(-d_A)^{k+l-2n}.
$$

The complete quadratic operator is

$$
\mathsf K=-\sum_{n\ge1}(\mathsf D_{p^n}+\mathsf D_{q^n})
+3\sum_{a,b\ge0}(\mathsf D_{\xi p^aq^b}-\mathsf D_{\xi^2p^aq^b}).
\tag{4}
$$

The linear factor coefficients are the corresponding exact powers of $d_A$ and $c$. The scalar uses $S(c)=\log(1-c^2)+\sum_{m\ge1}f_mc^{2m}/m$.

The numerical discovery included $p^n$ through $n=150$, $q^n$ through $n=3$, and both chiral families for $0\le a\le150$, $0\le b\le3$. The scalar series used $m\le100$. These are declared computational cutoffs. The computation did not drop the higher-mode bath or replace it by a first-mode model.

There is an analytic way to control the omitted physical source for any exact feasible degree-24 density. Let $P=|p|$, $Q=|q|$, $X=|\xi|$, and let $W_{\rm tail}$ be the sum of absolute omitted factor parameters with multiplicity. Then

$$
W_{\rm tail}\le
\frac{P^{151}}{1-P}+\frac{Q^4}{1-Q}
+\frac{3(X+X^2)}{(1-P)(1-Q)}(P^{151}+Q^4).
\tag{5}
$$

For all $|c|\le0.9$ and omitted $|A|\le a_*:=\max(P^{151},Q^4)$, set

$$
d_*:=\frac{0.9(1+a_*)}{1-0.9^2a_*},\qquad
R_*:=\frac{(1+0.9^2)^2}{(1-0.9^2a_*)^2(1-d_*^2)},\qquad
q_*:=d_*+a_*R_*(1+d_*).
$$

The complete omitted quadratic norm is at most

$$
\varepsilon_K=\frac{R_*}{1-q_*^2}W_{\rm tail}.
$$

The omitted centered linear norm is at most

$$
\varepsilon_\tau=
\frac{0.9(1+0.9^2)}{1-0.9^2a_*}
\sqrt{\frac1{(1-q_*^2)^2}-1}\,W_{\rm tail}.
\tag{6}
$$

These follow from the same small-factor Dirichlet bound and power-difference bound used in the completed operator certificates. Since $|\rho_k|\le1$, put $h_D=\sum_{k=2}^{24}1/k$. The complete physical source-cutoff error in (3) is bounded by

$$
h_D\varepsilon_K+2\sqrt{h_D}\,\varepsilon_\tau
+\frac{30(0.9^2)^{101}}{101(1-0.9^2)}.
\tag{7}
$$

Thus the full source has an explicit convergent remainder; its omission is not an unbounded assumption. Equation (7) is provided as an analytic completion of the computational kernel. The recorded discovery values themselves were not converted into an outward action certificate using this remainder and the matrix arithmetic errors.

## Scope of the result

The weights in the output are floating-point candidates satisfying (2) numerically. They have not been replaced by an exact feasible measure, and the coefficient arithmetic has not been enclosed for these three runs. Consequently the displayed actions are approximate lower tests, not rigorously certified lower bounds.

A positive candidate with a sufficient margin would have justified constructing one exact positive centered measure and certifying its complete physical action. No such candidate appeared in this bounded search. The negative values do not bound the maximizer over all degree-24 Fejér mixtures, over all centered densities, or over the entire actual center cycle. Higher degree, different supports, and other stationary branches remain outside this result.
