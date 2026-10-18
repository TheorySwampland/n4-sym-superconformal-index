# Degree bound for every fixed multimode Ward moment

Every fixed occupation multi-index has the scalar thermal leading term, with one power of $\sqrt d$ for each occupied oscillator. The proof combines a positive-current source lift for a primitive mode with an exact primitive-mode contraction, then closes a finite mixed-current induction above a Durfee cutoff. The resulting constants are not uniform in the marked degree. This derivation is new exploration and awaits independent review.

## Statement

Let $\gamma=(\gamma_1,\gamma_2,\ldots)$ be a fixed finitely supported multi-index. Write

$$
b=\sum_{m\geq1}m\gamma_m,\qquad
k=\sum_{m\geq1}\gamma_m,\qquad
\gamma!=\prod_{m\geq1}\gamma_m!,
$$

$$
p^\gamma=\prod_m p_m^{\gamma_m},\qquad
\partial^\gamma=\prod_m\partial_{p_m}^{\gamma_m},\qquad
\mathcal M_\gamma(h)=\operatorname{Tr}(h^D p^\gamma\partial^\gamma\mathsf R_\xi),
\qquad
\mathcal T(h)=\operatorname{Tr}(h^D\mathsf R_\xi).
$$

Use the modified Macdonald convention and joint absolute coefficient norm of [ward-physical-character.md](ward-physical-character.md). For every fixed strict triple $\rho,Q,U<1$,

$$
\boxed{
\left\|[h^d]\left(
\mathcal M_\gamma-
\gamma!\prod_m\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}\mathcal T
\right)\right\|_{\rho,Q,U}
=o(p(d)).
}
\tag{1}
$$

Consequently, for fixed $\gamma$,

$$
\boxed{
\left\|\operatorname{Tr}_{\Lambda_d}
(p^\gamma\partial^\gamma\mathsf R_\xi)\right\|_{\rho,Q,U}
\leq C_\gamma d^{k/2}p(d),
}
\tag{2}
$$

and

$$
\boxed{
\frac{\operatorname{Tr}_{\Lambda_d}
(p^\gamma\partial^\gamma\mathsf R_\xi)}{d^{k/2}p(d)}
\longrightarrow
\gamma!\left(\frac{\sqrt6}{\pi}\right)^k
\prod_m m^{-\gamma_m}\,R_\infty,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
}
\tag{3}
$$

Thus the degree exponent is determined by $k$, the number of occupied oscillators, rather than by the box degree $b$. The case $\gamma=0$ is the scalar trace estimate.

## Fixed-mode input

Put $a=qu$ and let $E_f,F_g$ be analytic one-cell raising and lowering currents: their ordinary $p_1,\partial_{p_1}$ edges are multiplied by $f(\chi),g(\chi)$. They obey

$$
[F_g,E_f]=C_{fg},\qquad
C_v(\lambda)=\oint v(z)\frac{1-P_\lambda(1/z)}{1-a}\frac{dz}{2\pi iz}.
\tag{4}
$$

For a diagonal content product $V_f$, with $f(0)=1$, [ward-positive-slope.md](ward-positive-slope.md) proves the source identity

$$
\operatorname{Ad}(V_f)^n(p_m)=p_m+U_{m,f,n},
\tag{5}
$$

where $U_{m,f,n}$ is an ordered block of exactly $m$ nonnegative one-cell raising currents with an analytic joint symbol. On smaller fixed content radii its symbol norm is bounded by

$$
C_m\sup_{|z_i|\leq R}
\left|\prod_{i=1}^m f(z_i)^n-1\right|.
\tag{6}
$$

The lift is linear in the active symbol and preserves every total content degree. Its constants are uniform on a fixed positive strict parameter torus; only finitely many cyclotomic normalization denominators are needed at fixed $m$.

[ward-mode-contraction.md](ward-mode-contraction.md) proves that, for $m\geq2$,

$$
[\partial_{p_m},E_f]
\tag{7}
$$

is a finite sum of one Cartan insertion and $m-1$ analytic nonnegative lowering currents. Its construction starts from

$$
[\partial_{p_m},\mathsf B]
=\frac1m\sum_{j=0}^{m-1}(-1)^j\binom{m-1}{j}
F_0^jF_1F_0^{m-1-j},
$$

and sums every vertical Taylor degree into

$$
\frac{f(z)-f(-S)}{z+S},\qquad S=\sum_{j=1}^{m-1}x_j.
\tag{8}
$$

The apparent pole is removable. With residual radii at most $r/(2(m-1))$, the degree-one content factor in the numerator construction cancels the divided-difference cost $r^{-1}$. The summed analytic kernel norm is at most $2^m\|f-f(0)\|_r$, before the bounded Cartan exchange factors. Total content degree is preserved.

The algebraic adjoint in the modified Macdonald scalar product gives the companion contraction $[F_g,p_m]$: it is a finite sum of one Cartan factor and $m-1$ analytic nonnegative raising currents. Indeed,

$$
p_m^*=\kappa_m\partial_{p_m},\qquad
E_f^*=M F_f,\qquad
\kappa_m=(-1)^{m-1}m(1-q^m)(1-u^m),\qquad M=(1-q)(1-u),
$$

so it is the adjoint of (7), multiplied by $\kappa_m/M$. These fixed-mode factors have no zero denominator on the selected positive strict torus. The remaining primitive contraction is simply

$$
[\partial_{p_m},p_l]=\delta_{ml}.
\tag{9}
$$

## Mixed-current class

A mixed raising block contains primitive letters $p_m$ and analytic one-cell raising letters. A mixed lowering block contains primitive letters $\partial_{p_m}$ and analytic one-cell lowering letters. Give a primitive letter of mode $m$ weight $m$, and a one-cell letter weight one. A balanced block has raising and lowering weight at most $b$. It may carry a joint analytic symbol in all its one-cell content variables and a product of Cartan factors

$$
V_{\mathbf z}(\lambda)=\prod_{j=1}^rP_\lambda(1/z_j).
$$

The number of primitive letters, analytic letters, modes, and Cartan factors is bounded in terms of the fixed $b$. The joint-symbol convention permits dependence between different positions. As in [ward-firstmode-fixed-moment.md](ward-firstmode-fixed-moment.md), polynomial identities extend by absolutely convergent Taylor expansion on smaller polydiscs.

Normal-order a lowering block followed by a raising block. The branch with no contraction is the opposite ordered product. It cancels in their commutator. Every remaining branch reduces the balanced weight:

* Equation (4) removes one raising and one lowering box.
* Equation (9), when nonzero, removes $m$ raising and $m$ lowering boxes.
* Equation (7) replaces one primitive lowering letter of weight $m$ and one raising box by $m-1$ lowering boxes and a Cartan insertion. Both total weights fall by one.
* The adjoint contraction does the same with the roles reversed.

Moving new Cartan factors to the outside introduces only rational functions of content ratios. It changes the joint analytic symbol and does not increase either weight. The factors are analytic when remaining content variables are sufficiently smaller than the new Cartan contour. Thus normal ordering a commutator produces only mixed blocks of strictly smaller balanced weight. The number of displayed letters can increase when a primitive letter is replaced, but the weighted bound decreases; this is the terminating induction parameter.

## Cartan-adjusted thermal inverse

Let $W=h^D\mathsf R_\xi$, put $|h|=e^{-\varepsilon}$, and let $\Pi$ be the projector onto Durfee side at least $L=\lceil\varepsilon^{-1/2}\rceil$. Absorb the exterior Cartan product into the thermal weight $WV_{\mathbf z}$. Its one-cell content ratio is

$$
h f_{\mathbf z}(x),\qquad
f_{\mathbf z}(x)=r(x)\prod_j\zeta(x/z_j),\qquad
r(x)=\frac{1-\xi x}{1-a\xi x},
$$

$$
\zeta(t)=\frac{(1-t/q)(1-t/u)(1-at)}
{(1-t/a)(1-qt)(1-ut)}.
\tag{10}
$$

For a mixed raising block $X$ of weight $w\leq b$, use the complete inverse

$$
\mathcal A_X^{V_{\mathbf z}}
=\sum_{n\geq1}h^{wn}\operatorname{Ad}(V_{f_{\mathbf z}})^nX.
\tag{11}
$$

Only the high-Durfee edges and the fixed-width cutoff boundary are used. There the cell ratios determine the same conjugation as $\operatorname{Ad}(\mathsf R_\xi V_{\mathbf z})$, irrespective of an overall scalar eigenvalue of $V_{\mathbf z}$.

Conjugation of an analytic raising letter multiplies its edge symbol by $f_{\mathbf z}(x)^n$. Conjugation of a primitive letter uses (5). Expanding the finitely many choices in (5) keeps the result in the mixed class: every primitive letter is retained or replaced by an analytic block of exactly the same weight.

Choose nested content and Cartan radii as in the first-mode finite contraction lemma, with additional fixed reserve factors for the finite source lifts and the divided differences (8). At each stage, a new content radius is at most a sufficiently small $b$-dependent multiple of $\varepsilon$ times every preceding Cartan radius. Then on all larger discs required by the source lift,

$$
|f_{\mathbf z}-1|\leq c_b\varepsilon.
$$

The constant $c_b$ is chosen so small that the exponential cost in (6), for every factor in a block of weight at most $b$, leaves a strict margin against $e^{-wn\varepsilon}$. For a fixed block, its complete analytic majorant is therefore bounded by

$$
C_b(1+n)^{J_b}\varepsilon^{-A_b}e^{-wn\varepsilon/2}
$$

for finite $J_b,A_b$. Summing $n$ costs only another fixed power of $\varepsilon^{-1}$. In particular, the source lift does not require an estimate for an unbounded family of vertical PBW coefficients.

For a mixed lowering block $Y$ of weight $w$, the paired cutoff identity is

$$
\operatorname{Tr}(WV_{\mathbf z}\Pi XY)
=\operatorname{Tr}(WV_{\mathbf z}\Pi[Y,\mathcal A_X^{V_{\mathbf z}}])
-\operatorname{Tr}(WV_{\mathbf z}[\Pi,Y]\mathcal A_X^{V_{\mathbf z}}).
\tag{12}
$$

Normal ordering the commutator decreases the balanced weight. Equations (5)–(12) therefore close a finite induction, of depth at most $b$, on mixed blocks with Cartan insertions. Every terminal term is a diagonal contour integral. Every cutoff term lies within a $b$-dependent fixed-width strip about $L$.

## Active cancellation

Give each primitive horizontal letter total content degree zero. Suppose the joint analytic coefficient of a mixed block has positive total scaling degree: when all current and Cartan contour variables are multiplied by $t$, it is holomorphic for $|t|\leq1$ and vanishes at $t=0$.

The mixed reduction preserves this property. The finite source lift is homogeneous degree by degree. Cartan exchanges depend only on ratios. The divided-difference construction (8) loses one content degree and its explicit degree-one factor restores it. Thermal conjugation and its convergent sum are holomorphic under simultaneous scaling, since (10) has homogeneous ratio factors and $r(tx)$ is analytic at $t=0$.

Replace every final Cartan current $P_\lambda(1/z)$ by the scalar $a$. Each terminal scalar integrand still has positive total scaling degree. Simultaneously rotating all its contour variables and averaging extracts its absent degree-zero coefficient. Every scalar-replacement integral consequently vanishes.

The exact corner estimate, uniformly for all intermediate partitions, is

$$
\Theta_\lambda\leq C_be^{-cD(\lambda)},\qquad
|P_\lambda(1/z)-a|\leq C_b\Theta_\lambda/|z|.
$$

There are only finitely many nested polynomial scales in $\varepsilon$. The difference from the scalar replacement is thus bounded by

$$
C_b\varepsilon^{-A_b}\Theta_\lambda.
\tag{13}
$$

All cutoff terms are fixed finite words in the primitive modes and one-cell currents with bounded analytic decorations. The decorated finite-word estimate of [ward-fixed-mark.md](ward-fixed-mark.md) bounds their thermal sum by

$$
C_b\exp\!\left[C_b\varepsilon^{-1/2}\log(2/\varepsilon)\right],
\tag{14}
$$

after absorbing fixed polynomial factors. The scalar eigenvalues $R_\lambda$ are uniformly bounded at strict radii. Hence an active mixed block, after the high and low sectors are recombined, has the complete bound

$$
C_b\varepsilon^{-A_b}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}
+C_b\exp\!\left[C_b\varepsilon^{-1/2}\log(2/\varepsilon)\right].
\tag{15}
$$

The pointwise estimates use the larger quadratic-irrational parameter torus supplied by the fixed-mark theorem. Parameter Cauchy extraction is applied only to the recombined holomorphic full trace.

## Multimode recurrence

Apply the complete thermal inverse to the entire primitive raising block $p^\gamma$ of weight $b$. Its conjugation is the product of the conjugations of its primitive factors. Expanding (5), with $f=r$, gives

$$
\mathcal A_{p^\gamma}
=\frac{h^b}{1-h^b}p^\gamma
+\text{a finite sum of active mixed blocks with convergent thermal sums}.
\tag{16}
$$

Every term in the remainder has at least one positive-degree source. Its norm is bounded by a fixed power of $\varepsilon^{-1}$ on the nested discs, and (15) applies after contraction with $\partial^\gamma$.

The scalar part uses only the ordinary oscillator algebra:

$$
[\partial^\gamma,p^\gamma]
=\sum_{0<\eta\leq\gamma}
\binom\gamma\eta^2\eta!\,
p^{\gamma-\eta}\partial^{\gamma-\eta}.
$$

Consequently,

$$
\boxed{
\mathcal M_\gamma
=\frac{h^b}{1-h^b}
\sum_{0<\eta\leq\gamma}
\binom\gamma\eta^2\eta!\,\mathcal M_{\gamma-\eta}
+\mathcal E_\gamma,
}
\tag{17}
$$

where $\mathcal E_\gamma$ obeys (15). For $c_m=h^m/(1-h^m)$, the proposed scalar coefficient

$$
B_\gamma=\gamma!\prod_m c_m^{\gamma_m}
$$

satisfies the same recurrence without error. Indeed,

$$
\sum_{0<\eta\leq\gamma}\binom\gamma\eta^2\eta!
B_{\gamma-\eta}
=\gamma!\left[
\prod_m(1+c_m)^{\gamma_m}-\prod_m c_m^{\gamma_m}
\right],
$$

and $\prod_m c_m^{\gamma_m}=h^b\prod_m(1+c_m)^{\gamma_m}$. Induction on $k=\sum\gamma_m$, with the finite extra thermal denominators absorbed into $\varepsilon^{-A_b}$, proves (15) for $\mathcal M_\gamma-B_\gamma\mathcal T$.

## Degree extraction

The full trace is holomorphic and absolutely summable in $h$ at every strict radius by [ward-fixed-mark.md](ward-fixed-mark.md). Use parameter Cauchy extraction on the larger radii, then set $\varepsilon=\sqrt{A_0/d}$ with $A_0=\pi^2/6$ for the $h$ extraction. The estimates

$$
\mathcal Z(e^{-\varepsilon})\leq e^{A_0/\varepsilon},\qquad
p(d)\geq c d^{-1}e^{2\sqrt{A_0d}}
$$

show that (15), divided by $p(d)$ after coefficient extraction, tends to zero: its two terms are respectively a polynomial times $e^{-c'd^{1/4}}$ and an exponential with logarithm $-\sqrt{A_0d}+O_\gamma(d^{1/4}\log d)$. This proves (1).

List the $k$ oscillator modes with repetitions as $m_1,\ldots,m_k$. The scalar convolution is

$$
[h^d]\prod_m c_m^{\gamma_m}\mathcal Z(h)
=\sum_{n_1,\ldots,n_k\geq1}
p\left(d-\sum_{j=1}^k m_jn_j\right),
\tag{18}
$$

where $p(n)=0$ for $n<0$. The global partition-ratio bound dominates this sum by $C_\gamma d^{k/2}p(d)$. Under $n_j=t_j\sqrt d$, the local ratio gives a dominated Riemann sum with limit

$$
\int_{[0,\infty)^k}
\exp\left(-\sqrt{A_0}\sum_jm_jt_j\right)\,dt_1\cdots dt_k
=A_0^{-k/2}\prod_m m^{-\gamma_m}.
$$

Replacing $\mathcal T$ by $R_\infty\mathcal Z$ in (18) changes the result by $o(p(d))$, using the scalar stretched-exponential estimate and the same convolution bound. Equations (2) and (3) follow.

## Physical normalization and remaining constant problem

For each fixed $\gamma$, define

$$
\widehat{\mathcal M}_\gamma
=h^{-b}\prod_m(1-h^m)^{\gamma_m}\mathcal M_\gamma.
$$

The divisibility of $\mathcal M_\gamma$ by $h^b$ makes this holomorphic at zero. Equation (1) implies

$$
\left\|[h^d](\widehat{\mathcal M}_\gamma-\gamma!\mathcal T)\right\|
=o(p(d)).
\tag{19}
$$

Thus the limiting normalized occupation constant is exactly $\gamma!$, as for independent thermal oscillators. The statement is coefficientwise in a fixed transverse Taylor jet.

The proof has not bounded $C_\gamma$ by $C^b\gamma!$ with one exponential base. The primitive contraction itself has only exponential coefficient mass in its mode. The source lift uses finitely many polynomials for each fixed mode, but their size as that mode grows is uncontrolled here. The accumulated Cartan exchange cost, radius reserves, and contour depth are also nonuniform in $b$. [ward-mark-cost.md](ward-mark-cost.md) additionally proves that an absolute sum of individual Pieri paths has genuine $\exp(cb^2)$ growth, so that particular majorant cannot supply the missing uniform estimate. This is an obstruction to the majorant, not a counterexample to the complete trace. A positive transverse radius still requires a cancellation estimate uniform in all marks.
