# Gaussian budget for the quarter-root boundary

Date: 2026-10-28. Seventh analytic batch. Status: an explicit sharp Gaussian integrability budget and a physical failure certificate for the available localized-norm envelope. No complete canonical remainder or quarter-root index pressure is evaluated. No numerical scan or independent review was performed.

The correctly rooted relative clock determinant has a uniformly convergent complete Gaussian integral. Its exact quadratic coefficient is retained below. The unresolved canonical complement requires an additional bound whose quadratic cost fits the remaining Gaussian covariance. This note evaluates that budget and shows that the current Wiener/singular-value determinant envelope fails it, already at a physical confined Schur point and even after the correct fourth-root normalization. Thus the failure is quantitative, rather than an unspecified constant in an \(e^{CY^2}\) estimate.

## Input and physical source

The unit entry and current report were read in full, together with [quarter-root-pressure.md](../work/quarter-root-pressure.md), [rational-phase-pressure.md](../work/rational-phase-pressure.md), and the old [thermal boundary localization](../../n4-sym-index-dressed-entropy/work/finite-beta-thermal-boundary-localization-30.md), read at the pinned commit \(\texttt{fa83ee2}\). The new exact clock identity and arbitrary-field bounds used here are supplied by [root-cycle-boundary.md](../work/root-cycle-boundary.md). Its algebra is not independently reviewed or rerun.

Keep

\[
 x=i e^{-\delta+i\theta},\qquad
 |u|=|v|=|p|=t,\qquad q=xuv/p,
\]
\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad g_m=(1-x^m)h_m.
 \tag{1}
\]

All transverse phases are free. The symmetric physical Gaussian field is

\[
 V(z)=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
       \left(\xi_mz^m+\overline{\xi_m}z^{-m}\right),
 \qquad \mathbb E|\xi_m|^2=1,
 \tag{2}
\]

using the same square root in both fields. The full SU factor remains outside the Gaussian expectation in the canonical index formula.

The resonant source \(g_{4k}\) is \(O(\delta+|\theta|)\) on the regulated arc. It is not set to zero and is never divided by \(1-x^{4k}\) here. The orbital bulk in the clock identity remains a separate coarse scalar bath.

## Exact quadratic factor and remaining margin

Let \(K=D_xT(e^V)\) and retain the completed identity

\[
 K^4=D_x^4[T(A_4)+B_4].
\]

The natural analytic fourth root of the relative boundary determinant, normalized to one at zero field, is exactly

\[
 \mathcal C_x(\xi)
 =\det[T(A_4)^{-1}(T(A_4)+B_4)]^{1/4}
 =\exp\left(\sum_{m\ge1}\alpha_m(x)|\xi_m|^2\right),
\]
\[
 \alpha_m(x)=b_m(x)h_m,
 \qquad b_m(x)=1-\frac{1+x^{-m}+x^{-2m}+x^{-3m}}4.
 \tag{3}
\]

At \(x=i\), \(b_m=1\) for \(4\nmid m\) and \(b_m=0\) for \(4\mid m\). Formula (3), including its regulator dependence, is the exact input from the clock-boundary note. It is not a formula for the entire canonical coefficient.

For the physical source define

\[
 \kappa(s)=\left(\frac{1-s}{1+s}\right)^2
                  (1-8s^2+8s^4).
\]

The established phase-uniform accretivity estimate gives
\(\operatorname{Re}(1-h_m)\ge\kappa(t^m)>0\) for \(t<\sin(\pi/8)\). In particular,

\[
 \kappa(2/9)=\frac{200753}{793881},\qquad
 \kappa(1/4)=\frac{153}{800}.
 \tag{4}
\]

Geometric mode decay and \(b_m(x)\to b_m(i)\) imply, on a sufficiently small fixed quarter-root neighborhood,

\[
 k_m(x):=1-\operatorname{Re}\alpha_m(x)
 \ge\frac12\kappa(t^m)
 \ge\frac12\kappa(t)>0,
 \qquad \sum_m|\alpha_m(x)|<C_t.
 \tag{5}
\]

This is the uniform bound supplied by the parent rational-root argument. At the exact root the factor \(1/2\) is unnecessary. Consequently

\[
 \mathbb E\mathcal C_x=\prod_{m\ge1}(1-\alpha_m)^{-1},
 \qquad
 \mathbb E|\mathcal C_x|=Z_x^{\rm abs}:=\prod_{m\ge1}k_m^{-1}<\infty.
 \tag{6}
\]

Both products converge uniformly in the stated parameters, and the signed product is nonzero. In particular, the correct coefficient is \(\alpha_m\), not \(4\alpha_m\). The exact Schur-center example in the clock note already rules out the latter normalization.

## Sharp norm criterion for the full Gaussian tail

Let \(a_m\ge0\) with

\[
 Y(\xi)=\sum_{m\ge1}a_m|\xi_m|,
 \qquad
 S_x=\sum_m\frac{a_m^2}{k_m}<\infty,
 \qquad
 \mu_x=\frac{\sqrt\pi}{2}\sum_m\frac{a_m}{\sqrt{k_m}}<\infty.
 \tag{7}
\]

Absorbing \(|\mathcal C_x|\) into the Gaussian measure and dividing by \(Z_x^{\rm abs}\) gives the positive product Gaussian with density
\(\prod_m(k_m/\pi)e^{-k_m|\xi_m|^2}d^2\xi_m\). Denote its expectation by \(\mathbb E_x\). Then

\[
 \boxed{
 \mathbb E_x e^{cY^2}
 \le\frac1{\sqrt{1-cS_x}}
 \exp\left(\frac{c\mu_x^2}{1-cS_x}\right),
 \qquad 0\le cS_x<1.}
 \tag{8}
\]

The constant \(S_x\) is the relevant covariance budget, not a freely rescalable numerical constant. To prove (8), first keep finitely many modes and write
\(\xi_m=(Z_{m,1}+iZ_{m,2})/\sqrt{2k_m}\), with independent standard real Gaussians. The Euclidean Lipschitz constant squared of \(Y\) is \(S_x/2\). The Gaussian logarithmic-Sobolev inequality and its Herbst deduction, in [Ledoux, Section 2.3](https://www.numdam.org/item/SPS_1999__33__120_0.pdf), therefore give

\[
 \mathbb E_x e^{sY}\le
 e^{s\mu_x+s^2S_x/4}
 \qquad(s\in\mathbb R).
\]

Applying the elementary real Gaussian identity
\(e^{cY^2}=\mathbb E_Z e^{\sqrt{2c}ZY}\) and completing the square proves (8). Mode truncation and monotone convergence give the full result.

The strict threshold in (8) is sharp. If \(cS_x>1\), a finite mode section already has \(cS_{x,M}>1\). On that finite section, restrict the radii to a small cone about the vector proportional to \(a_m/k_m\). The quadratic form

\[
 c\left(\sum_{m\le M}a_mr_m\right)^2
       -\sum_{m\le M}k_mr_m^2
\]

is positive there, so the Gaussian integral diverges. No claim at the equality endpoint is needed.

For any \(c<1/S_x\), (8) also gives the complete weighted rare-field estimate

\[
 \boxed{
 \mathbb E\left[|\mathcal C_x|\,
       \mathbf1_{Y>RN}\right]
 \le
 \frac{Z_x^{\rm abs}}{\sqrt{1-cS_x}}
 \exp\left(\frac{c\mu_x^2}{1-cS_x}-cR^2N^2\right).}
 \tag{9}
\]

Thus the exact rooted factor alone has a genuine uniform rare-tail estimate. An unbounded canonical complement cannot be omitted from (9).

If the remaining canonical factor \(\mathcal R_N(\xi)\) were proved to satisfy

\[
 |\mathcal R_N(\xi)|\le A_Ne^{c_0Y^2},
 \qquad \log A_N=o(N^2),\qquad c_0S_x\le1-\varepsilon,
 \tag{10}
\]

uniformly on the physical torus, (8) would yield zero upper pressure for its completed Gaussian expectation. Choosing any
\(0<c<\varepsilon/S_x\) in (9), with \(c_0+c\) in place of its exponent parameter, would also control the entire complementary rare-field integral. Equation (10) is stated as the exact additional obligation; it is not proved here.

## Actual analytic field norm

For the Wiener source norm appearing in the arbitrary-field boundary estimate, take

\[
 Y=\|V\|_{\mathcal A_\eta}
 =2\sum_{m\ge1}e^{\eta m}\sqrt{|g_m|/m}\,|\xi_m|,
 \qquad 0<\eta<\frac12\log(1/t).
 \tag{11}
\]

At a regulated point, retain the additional margin \(\eta+3\delta<\frac12\log(1/t)\). Equations (7) become the explicit complete physical quantities

\[
 S_x=4\sum_{m\ge1}\frac{e^{2\eta m}|g_m|}{m k_m},
 \qquad
 \mu_x=\sqrt\pi\sum_{m\ge1}
 e^{\eta m}\sqrt{\frac{|g_m|}{m k_m}}.
 \tag{12}
\]

No resonance denominator occurs. All resonant fields are included in these sums at their actual regulated size. From \(|g_m|\le2H_m(t)\le12t^m/(1-t)^2\) and (5), one obtains, for example,

\[
 S_x\le
 \frac{96}{\kappa(t)(1-t)^2}
 \log\frac1{1-e^{2\eta}t},
 \tag{13}
\]

and a convergent geometric bound for \(\mu_x\). Formula (12) is sharper and retains the actual physical coefficients. These are finite explicit covariance budgets; they cannot justify a Gaussian expectation if the deterministic remainder estimate uses a coefficient larger than their threshold.

## Failure of the available determinant envelope

The existing arbitrary-field bound itself can be tested without an optimization scan. At the exact physical Schur center

\[
 x=i,\qquad u=v=p=t=2/9,
 \qquad q=it,
\]

one has

\[
 h_1=\frac{22-14i}{85},\qquad
 g_1=(1-i)h_1=\frac{8-36i}{85},
 \qquad |g_1|=\frac4{\sqrt{85}}.
 \tag{14}
\]

Retain only its first Gaussian field, and write \(|\xi_1|=R\). This is a test of an upper envelope, not a deletion from the original index. For every orbital field in the four-cycle,

\[
 L_j=\|V_j\|_{\mathcal A_\eta}
 =2e^\eta\sqrt{|g_1|}\,R,
 \qquad L_\Sigma=8e^\eta\sqrt{|g_1|}\,R.
\]

Equation (14) of [root-cycle-boundary.md](../work/root-cycle-boundary.md) therefore supplies exactly the scalar upper-envelope value

\[
 C_{\eta}^{\rm env}(R)
 =24|g_1|R^2
    \exp\left(8e^\eta\sqrt{|g_1|}\,R\right).
 \tag{15}
\]

The exterior-power determinant envelope in that note is

\[
 \mathfrak D_\eta(R;z)
 =\prod_{j\ge0}
 \left(1+|z|C_{\eta}^{\rm env}(R)e^{-2\eta j}\right).
 \tag{16}
\]

For every fixed \(z\ne0\), its precise large-field coefficient is

\[
 \lim_{R\to\infty}\frac{\log\mathfrak D_\eta(R;z)}{R^2}
 =\frac{16e^{2\eta}|g_1|}{\eta}.
 \tag{17}
\]

To verify the limit, split the logarithmic product at
\(j=\lfloor\log(|z|C_{\eta}^{\rm env})/(2\eta)\rfloor\).
Summing its positive linear part gives
\(\log^2(|z|C_{\eta}^{\rm env})/(4\eta)+O_\eta(\log C_{\eta}^{\rm env}+1)\).
Substitution of (15) proves (17).

Even granting the favorable fourth-root normalization to this envelope, its quadratic Gaussian cost satisfies

\[
 \boxed{
 \lim_{R\to\infty}\frac{\log\mathfrak D_\eta(R;z)^{1/4}}{R^2}
 =\frac{4e^{2\eta}|g_1|}{\eta}
 \ge8e|g_1|
 =\frac{32e}{\sqrt{85}}>9>1.}
 \tag{18}
\]

Here \(\min_{\eta>0}e^{2\eta}/\eta=2e\), attained at \(\eta=1/2\). This width is admissible at \(t=2/9\), but the lower bound applies to every positive width. The strict rational comparison \(32e/\sqrt{85}>9\) follows, for example, from \(e>8/3\) and \(\sqrt{85}<28/3\).

It follows that the Gaussian mean of (16), even raised to \(1/4\), diverges for every such width. Taking a smaller fixed nonzero \(z\), or a nonzero \(z=z_N\) depending on rank, does not change the \(R\to\infty\) coefficient at that fixed rank. This is the same obstruction encountered by a shrinking resolvent radius, now with an explicit physical constant.

The full-field envelope is monotone in every \(L_j\ge0\), so its other modes cannot remove this divergence. The failure also persists on the actual regulated sequence with \(u=v=p=2/9\) and \(q=xt\): the first-mode orbital norms obey
\(L_j\ge e^\eta\sqrt{|g_1(x)|}R(|x|^{-j}+|x|^j)\ge2e^\eta\sqrt{|g_1(x)|}R\), and \(g_1(x)\to(8-36i)/85\). Thus a strict Gaussian-threshold excess remains for every sufficiently small positive regulator and every nearby scalar phase.

By contrast, the exact rooted determinant at this point has first-mode coefficient only \(\operatorname{Re}h_1=22/85<1\). Its complete Gaussian integral is controlled by (6). The divergence in (18) therefore certifies failure of this particular localized-norm envelope, not divergence or positive pressure of the physical index. The distinction is already present at a confined physical Schur specialization.

## Directional quadratic tail

The complementary [canonical extraction calculation](quarter-root-canonical.md) proves the full physical half-variance bound

\[
 q_m=\frac{|h_m|+\operatorname{Re}h_m}{2}
     =(\operatorname{Re}\sqrt{h_m})^2<\frac{31}{32},
 \qquad q_m\ge0,
\]
\[
 \sup_{m\ge2}q_m\le\frac{32}{75},
 \qquad \sum_{m\ge2}q_m\le\frac{128}{225}.
\]

This includes every mode and is uniform over all physical phases at \(t\le1/4\). Define \(Q(\xi)=\sum_mq_m|\xi_m|^2\) and \(p=63/62\). Then

\[
 pq_1<\frac{63}{64},\qquad
 \sup_{m\ge2}pq_m\le\frac{336}{775},\qquad
 \sum_{m\ge2}pq_m\le\frac{448}{775}.
\]

The exact product Gaussian integral and \(-\log(1-a)\le a/(1-\sup a)\) give

\[
 \boxed{\mathbb E e^{pQ}\le64e^{448/439}.}
 \tag{19}
\]

Consequently, for every \(R>0\), the complete quadratic envelope has the explicit rare-field tail

\[
 \boxed{
 \mathbb E\left[e^Q\mathbf1_{Q>RN^2}\right]
 \le64e^{448/439}\,e^{-RN^2/62}.}
 \tag{20}
\]

These constants are exact consequences of the established half-variance bound, not numerical optimization. If a complete canonical estimate with envelope \(e^Q\) and subquadratic prefactor were established, (19)–(20) would integrate it and control its entire rare tail. The existing determinant estimate (16) is not such an estimate. At the exact nonresonant root, the difference between this prospective envelope and the known bulk coefficient is
\(q_m-\operatorname{Re}h_m=(\operatorname{Im}\sqrt{h_m})^2\); obtaining precisely that remaining directional cost is an additional operator problem.

## Remaining estimate

The exact root-cycle determinant can be Gaussian-contracted with its correct normalization and full mode tail. The sharp norm test (8)–(12) specifies the remaining admissible covariance cost and provides an actual rare-field estimate whenever that cost is met. The available arbitrary-field Wiener/singular-value bound does not meet it; equation (18) proves this without an unknown constant.

The canonical rank expression contains the orbital coarse bath and a noncommuting resolvent in addition to the determinant in (3). No estimate for that full complementary factor satisfying (10) is obtained here. Its finite-rank linear-in-field bound restores integrability of the original Gaussian integral, but has not been combined with the clock cancellations at a pressure below \(191/62500\) or \(27/1000\).

Thus no quarter-root pressure certificate, full scalar cover, or counterexample to the entropy proposition follows from this note. A successful continuation must control the canonical complement with its signed boundary structure, rather than replace it by the envelope (16) or the determinant (3) alone.
