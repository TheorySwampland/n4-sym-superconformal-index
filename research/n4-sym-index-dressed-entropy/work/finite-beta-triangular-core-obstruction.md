# The triangular core and its period-transfer obstruction

Date: 2026-10-20. The complete physical pair kernel has an exact elliptic-period transport identity. It produces an infinite-dimensional isotropic subspace of the real pair-energy form on the triangular collinear core, including perturbations that preserve the first moment. Thus this candidate cannot satisfy a strictly positive real energy Hessian, even after its internal vector zeros have been extracted. At finite rank, the same identity makes every integer lift of an eigenvalue contribute through an explicit one-body Bethe multiplier. These are structural statements about the full physical source, not a signed pressure theorem. The new deductions await independent review.

The triangular core is a known collinear saddle construction, distinct from an ordinary analytic one-cut density. The specialization below connects it to the benchmark and its auxiliary radial stationarity. The numerical smooth-core continuation is a separate diagnostic; neither its real-ray modulus maximum nor an unresolved continuation toward the triangular support is declared a contributing saddle.

## Full physical kernel

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\quad
p=e^{-\beta-i\pi/5},\quad
t=e^{-\delta+2\pi i/5},\quad
v=p e^{4\pi i/5+\delta/2},\quad tv^2=p^2.
\tag{1}
$$

Write $\Gamma(x)=\Gamma_e(x;p,p)$ and $\theta(x)=\theta(x;p)$. The full unordered pair factor is

$$
W(x)=\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)}.
\tag{2}
$$

It includes the Haar factor, the scalar source, and every regular Fourier mode. Its conditional counterpart, with only the first regular mode removed, is

$$
W_{>1}(x)=e^{-g_1(x+x^{-1})}W(x),\qquad
g_m=(1-t^m)\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right].
\tag{3}
$$

The elliptic functional equations used in [finite-beta-monodromy.md](finite-beta-monodromy.md) give

$$
\boxed{W(px)=R(x)W(x),\qquad
R(x)=-x\frac{\theta(tx)\theta(vx)^2}{\theta(t/x)\theta(v/x)^2}.}
\tag{4}
$$

Theta quasiperiodicity and $tv^2=p^2$ imply the two additional exact identities

$$
\boxed{R(px)=R(x),\qquad R(x^{-1})=R(x)^{-1}.}
\tag{5}
$$

For the first, the numerator theta factors acquire $-1/(tv^2x^3)=-1/(p^2x^3)$ under $x\mapsto px$, whereas the denominator acquires $-tv^2/(p^3x^3)=-1/(px^3)$. Their ratio cancels the extra $p$ in the prefactor. The second follows either directly or from $W(x)=W(x^{-1})$ and (4). In particular,

$$
\boxed{W(p^k x)=R(x)^kW(x),\qquad
W(px)W(p^{-1}x)=W(x)^2,\quad k\in\mathbb Z.}
\tag{6}
$$

These are meromorphic identities at every regulator in (1). They are not restricted to a scalar string or a truncated regular source.

## Triangular benchmark candidate

[Choi–Jeong–Kim–Lee, section 3](https://arxiv.org/html/2111.10720v2#S3) construct a collinear full-kernel saddle as a degeneration of their parallelogram distribution. At equal angular potentials the resulting density is triangular; an appropriate one-sided infinitesimal tilt specifies how to pass the vector singularities. Their calculation supplies the formal cubic action. It does not supply the uniform signed contour estimate needed here as $\delta=\beta/N^2$ approaches the scalar boundary.

For the present benchmark set

$$
\tau=-\frac1{10}+\frac{i\beta}{2\pi},\quad
\Delta_1=\frac15+\frac{i\delta}{2\pi},\quad
\Delta_2=\Delta_3=\frac3{10}+\frac{i(\beta-\delta/2)}{2\pi}.
\tag{7}
$$

Then $\sum_I\Delta_I=2\tau+1$. The lower-branch parameters $\Delta_I=-a_I+2b_I\tau$ are

$$
\begin{aligned}
b_1&=\frac{\delta}{2\beta},&
a_1&=-\frac15-\frac{\delta}{10\beta},\\
b_2=b_3&=\frac12-\frac{\delta}{4\beta},&
a_2=a_3&=-\frac25+\frac{\delta}{20\beta}.
\end{aligned}
\tag{8}
$$

For $0<\delta<\beta$, these lie in the stated open branch ranges. The limiting triangular measure is

$$
z=p^s,\qquad d\mu_\triangle(s)=(1-|s|)\,ds,
\qquad -1<s<1.
\tag{9}
$$

Its support has angular width $2\pi/5$ and radial span $2\beta$. In radian eigenangles its endpoints are $\pm b_\triangle$, where

$$
b_\triangle=\frac\pi5-i\beta.
\tag{10}
$$

The distribution folded modulo one period is uniform: for $0<x<1$,

$$
(1-|x|)+(1-|x-1|)=1.
\tag{11}
$$

This exact folding property distinguishes (9) from a regular square-root one-cut density.

Let $L=\log p=-\beta-i\pi/5$. Its moments are elementary:

$$
\boxed{m_m=m_{-m}=\int_{-1}^1(1-|s|)e^{mLs}\,ds
=\left[\frac{2\sinh(mL/2)}{mL}\right]^2.}
\tag{12}
$$

At zero regulator,

$$
\begin{aligned}
m_1&=1.01919924733+0.08639185461i,\\
c_\triangle=g_1m_1&=3.36964768005+1.73842880994i,\\
y_\triangle=\frac{c_\triangle^2}{g_1}
=g_1m_1^2&=3.28415629028+2.06291544708i.
\end{aligned}
\tag{13}
$$

These numbers are evaluations of (12), not interval certificates. They show that the candidate's actual auxiliary stationary point is not on the positive real $y$ contour. The formal cubic action tends to

$$
\operatorname{Re}\left[-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\tau^2}\right]
\longrightarrow P_*=\frac{3\beta}{2}.
\tag{14}
$$

Identifying this action with the original integral requires both a signed contour contribution and control of the auxiliary deformation toward (13).

## Internal vector zero

Reflection and the elliptic functional equation give

$$
\frac1{\Gamma(x)\Gamma(1/x)}
=-x^{-1}\theta(x)^2.
\tag{15}
$$

Consequently the vector factor has a double zero at every $x=p^k$, $k\in\mathbb Z$. For $0\le\delta\le0.01$, none of the chiral factors in (2) cancels these zeros. Indeed, cancellation would require $t$ or $v$ to be an integral power of $p$. Their moduli rule this out for $\delta>0$ in this interval; at $\delta=0$, their phases rule out the remaining possibilities $t=1$ and $v=p$.

The support product of (9) contains the internal divisors $s-s'=\pm1$, in addition to the ordinary diagonal $s=s'$. The full pair logarithm therefore has additional logarithmic singularities there. Merely subtracting the ordinary coincidence logarithm leaves no analytic pair remainder on a neighborhood of the entire support product. These zeros do not obstruct contour legality, but they obstruct an analytic-pair expansion of the usual regular one-cut type.

The zero locations can be factored using a periodic Vandermonde after folding $s$ modulo one. That operation does not repair the strict-convexity problem below: (6) is an identity of the complete pair kernel and survives any exact refactorization.

## Period-transfer form

Define the real symmetric kernel and its bilinear form by

$$
K(z,w)=\log|W(z/w)|,\qquad
B(\eta,\xi)=\iint K(z,w)\,d\eta(z)\,d\xi(w).
\tag{16}
$$

Use smooth bounded signed densities on the interior of (9), so all logarithmic singularities are integrable. Let $Pz=pz$ and put

$$
\nu_\eta=P_*\eta-\eta.
\tag{17}
$$

Equation (6) implies, away from the divisors and hence after integration,

$$
\begin{aligned}
&K(pz,pw)-K(pz,w)-K(z,pw)+K(z,w)\\
&\qquad=2\log|W(z/w)|-\log|W(pz/w)|-\log|W(z/(pw))|=0.
\end{aligned}
\tag{18}
$$

Thus

$$
\boxed{B(\nu_\eta,\nu_\xi)=0\quad\text{for every admissible }\eta,\xi.}
\tag{19}
$$

This proof uses absolute values only to remove logarithmic branch ambiguities; it is an exact identity for the real Hessian kernel, not an upper bound on the original signed integral.

For the triangular support, choose $\eta=f(s)\,ds$ compactly supported in $(-1,0)$. Its transfer (17) is supported inside $(-1,1)$ and has total mass zero. Both $\mu_\triangle+\epsilon\nu_\eta$ and $\mu_\triangle-\epsilon\nu_\eta$ are positive probability measures for sufficiently small real $\epsilon$, because the background density is bounded below on these compact supports. There are infinitely many independent such perturbations.

Inversion-even transfers are also available. Impose

$$
f(-1-s)=-f(s).
\tag{20}
$$

Then the transferred density is even under $s\mapsto-s$, or $z\mapsto z^{-1}$. Imposing in addition

$$
\int z\,d\nu_\eta(z)=0
\tag{21}
$$

removes at most two real dimensions from this infinite-dimensional space. By evenness the inverse first moment vanishes as well.

For the conditional kernel (3), the real pair energy changes by $-\operatorname{Re}(g_1m_1m_{-1})$. The transfers satisfying (20)–(21) therefore obey

$$
\boxed{B_{>1}(\nu_\eta,\nu_\xi)=0}
\tag{22}
$$

on the same infinite-dimensional space, even at fixed external field $c$. The linear field contributes no quadratic variation.

Equations (19) and (22) rule out a strictly definite real energy Hessian on all admissible zero-mass density perturbations of the triangular support. The conditional smooth-core criterion in [finite-beta-smooth-core-phase.md](finite-beta-smooth-core-phase.md) cannot be verified for this core by simply extracting its additional zeros. An isotropic subspace is not automatically the kernel of the Hessian: its cross-pairing with other perturbations can be nonzero. No determinant degeneracy or absence of a complex descending cycle follows merely from (19).

If a chosen boundary prescription also makes the first variation vanish on these transfers, the real quadratic pair functional is exactly constant along each sufficiently small transfer line. The conclusion then concerns the whole pair functional, since it is quadratic in the measure. It still does not assert that every measure on that line is a critical point against all other variations.

## Auxiliary radial completion

For an inversion-even measure let $m=m_1=m_{-1}$, and let $\mathcal E_{\rm full}$ denote its full complex pair action on a consistent branch. Omitting only lower-order diagonal normalizations, the conditional radial action is

$$
\mathcal S(c,\mu)
=-\frac{c^2}{g_1}+2cm
+\mathcal E_{\rm full}(\mu)-g_1m^2.
$$

Completing the square gives the exact identity

$$
\boxed{\mathcal S(c,\mu)
=\mathcal E_{\rm full}(\mu)
-\frac{(c-g_1m)^2}{g_1}.}
\tag{23}
$$

Consequently the actual radial stationary condition is $c=g_1m$, and eliminating $c$ restores the complete physical pair action. Optimizing only its real part on $c=\sqrt{g_1y}$, $y>0$, imposes only one real condition and is insufficient. The exact first-moment-preserving subspace (21) already remains isotropic before this elimination.

## Finite-rank lift current

There is a discrete counterpart that retains the entire signed integrand. Fix generic folded positions $w_1,\ldots,w_N$ and integers $k_i$. Put

$$
\mathcal W(\mathbf w)=\prod_{i<j}W(w_i/w_j),\qquad
A_i(\mathbf w)=\prod_{j\ne i}R(w_i/w_j).
\tag{24}
$$

Equations (5)–(6) give

$$
\boxed{\mathcal W(p^{k_1}w_1,\ldots,p^{k_N}w_N)
=\mathcal W(\mathbf w)\prod_{i=1}^N A_i(\mathbf w)^{k_i},
\qquad\prod_i A_i=1.}
\tag{25}
$$

Indeed, each pair contributes $R(w_i/w_j)^{k_i-k_j}$, and inversion in (5) groups these factors by vertex. Conditional on the folded positions, all interactions between the integer lift labels disappear from (25). The equations $A_i=1$ are the associated multiplicative Bethe conditions; they are not claimed to be the original finite-rank force equations.

Let $\Gamma_i$ be oriented one-chains such that all integrals below are defined, and denote their images under $z\mapsto pz$ by $p\Gamma_i$. For the full pair top form, multilinearity and a change of variables give the exact alternating-current identity

$$
\boxed{
\int_{\prod_i(p\Gamma_i-\Gamma_i)}
\mathcal W(\mathbf z)\prod_i\frac{dz_i}{2\pi iz_i}
=\int_{\prod_i\Gamma_i}
\mathcal W(\mathbf w)\prod_i[A_i(\mathbf w)-1]
\prod_i\frac{dw_i}{2\pi iw_i}.}
\tag{26}
$$

No deformation through poles is used to prove (26): both sides are the same finite sum of parametrized chain integrals. Fugacity-only factors can be restored unchanged. The formula gives an actual signed cancellation mechanism for this specified lift current, whose insertion vanishes on the Bethe locus. Assigning that current, a different lift sum, or any particular winding coefficient to the physical gauge cycle requires additional contour information. Equation (26) supplies neither Bethe completeness nor a decomposition of the original integral.

For the conditional first-mode representation, the extra linear field and subtraction in (3) retain explicit lift dependence. They cannot be removed from (26) at fixed field. The full identity is restored before conditioning, while (23) describes its continuum stationary completion.

## Scope

The full-source triangular candidate has the formal action $P_*$ and a complex auxiliary stationary point. It also has internal vector zeros, admissible period-transfer directions with exactly zero real quadratic cost, and finite-rank lift weights governed by the multipliers (24). These features identify a nonregular, potentially signed periodic mechanism that is absent from the scalar-only one-cut approximation.

The missing step is to determine the actual lift current and its signed asymptotics at $\delta_N=\beta/N^2$, or to find a different full-source core satisfying a uniform noncancellation criterion. The identities above do not choose a contributing cycle, establish a pressure, or refute the proposed entropy.
