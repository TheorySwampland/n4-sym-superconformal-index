# A finite-rank vacuum sum rule for the stress multiplet

The diagonal contour method for the [cubic in #117](../../n4-bounce-117-astra-20261211/work/dispersion.md), commit `5b9e4db0963ec7d16ae7099140bd8750332c10f9`, also works in a single channel here. It gives [the coarse bound (2)](vacuum.md#a-positive-shell-estimate) on the **unexpanded** spectrum at every rank. The argument uses unitary vacuum superconformal data and crossing. It avoids a separate Regge assumption, planar truncation and any exchange with the thermal limit. The final section gives a polynomially weighted bound for the actual curl pair. The thermal estimate in [the signed criterion](signed.md) remains open.

## Vacuum input

We use the unitary stress-tensor multiplet Ward solution of [Dolan and Osborn](https://arxiv.org/abs/hep-th/0412335v4), [Beem, Rastelli and van Rees, §§2.3–2.4](https://arxiv.org/pdf/1612.02363#page=15), with the block and color conventions of [Caron-Huot et al., (2.4)–(2.11)](https://arxiv.org/pdf/2207.01615#page=6). Write $c=(N^2-1)/4\ge3/4$. Use the common short part at this $c$, assigning recombining multiplets to the long block at its threshold, including in the free comparison theory. The variable $z$ in this section denotes a vacuum cross ratio.

On the diagonal $z=\bar z$ the long function and its free counterpart at the same rank have the forms
$$
 F(z)=z^{-8}\sum_{\Delta,J}p_{\Delta,J}G_{\Delta+4,J}(z,z)
     =z^{-8}\sum_{\nu\ge6} b_\nu y(z)^\nu,\qquad
 y(z)=\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}},\qquad F^0(z)\ \text{likewise}.
 \tag{1}
$$
Here $p=c\,\lambda_{\rm canonical}^2\ge0$, $J$ is even, $\Delta\ge J+2$. The shifted ordinary blocks are unitary equal-external blocks. Their antipodal expansions have nonnegative diagonal weights and only even levels, so $\nu=\Delta+4+2k$ with $k\ge0$. The leading coefficient in $G_{d,J}$ is $4^d(J+1)$ in powers of $y$. In particular $b_\nu\ge0$. Use the discrete spectrum with finite multiplicities on the sphere and interior radial convergence at fixed rank. The Ward solution and crossing give
$$
 f=F-F^0,\qquad f(1-z)=f(z).
 \tag{2}
$$
In particular the protected contributions are taken care of before applying the contour. We need the full positive OPE on each side of the comparison.

For clarity take the external bottom component to be the same Hermitian unit-normalized operator at all four points. In the usual $12,34$ stripped correlator the long part is $z^4s(z)F(z)/c$. Here $s$ is the projection of $[1-(1+\sigma-\tau)z+\sigma z^2]^2$ to this choice of four equal traceless symmetric polarizations, with the $12,34$ polarization prefactor included. The constant, value at one and leading degree-four coefficient are all one, from the three unit pairings. The long part is a sum over complete unitary multiplets, hence is bounded on the positive diagonal by the full reflected norm. This applies also at threshold by recombination. Thus
$$
 F(x), F^0(x)=O((1-x)^{-4}) \quad(x\uparrow1).
 \tag{3}
$$
The full norm has this bound by the crossed Euclidean OPE. Alternatively the bound for $F$ follows from that for $F^0$ and (2), since $f(z)=O(|z|^{-2})$ at zero.

For $\Re z\le1/2$ and $|z|$ large one has $1-|y(z)|\asymp |z|^{-1/2}$. The absolute radial sum of the full stripped four-point function is bounded by its positive value at $|y|$, which is $O((1-|y|)^{-8})$. Dividing the difference by $z^4s(z)/c$ gives $f(z)=O(|z|^{-4})$. Equation (2) gives the other half. These contour bounds require no uniformity in rank.

## A positive kernel

Set
$$
\begin{aligned}
 P(x)&=x(x-1)(x^2-x+1),\\
 Q(x)&=-x(x-2)(x-1)(x+1)(2x-1)/2,\\
 U(x)&=x(x-1)^2(x^2-x+1),\\
 w(z)&=P(z)+Q(z)\log\frac z{z-1},\qquad
 K(x)=U(x)-Q(x)\log x\quad (0<x<1).
\end{aligned}
$$
Use the branch of the logarithm vanishing at infinity. With $\mathcal C h(x)=h(1-x)$, $\mathcal U h(x)=(1-x)^6 h(-x/(1-x))$, direct multiplication gives
$$
 \mathcal C P=P,\quad
 \mathcal C Q=\mathcal U Q=-Q,\quad
 \mathcal U P=U,\quad P+U+\mathcal C U=0.
$$
Consequently $w(1-z)=w(z)$ and
$$
 \Re w(x+i0)=-K(x)-K(1-x),\qquad
 (1-x)^6w(-x/(1-x))=K(x).
 \tag{4}
$$
The Laurent expansion of $\log(z/(z-1))=\sum_{k\ge1}z^{-k}/k$ gives $w(z)=(35/12)z^2+O(z)$. Thus $K(x)\sim(35/12)(1-x)^4$ at one. At zero, $K=x(1-\log x)+O(x^2(1+|\log x|))$.

To check positivity put $t=1-x$. Then
$$
 \frac{K(x)}{xt}=t(1-t+t^2)+\frac{(1+t)(2-t)(1-2t)}2\log(1-t).
$$
For $t\ge1/2$ both terms are nonnegative with the first strictly positive. For $0<t<1/2$ use $-\log(1-t)\le t+t^2/[2(1-t)]$. This bounds the right side from below by $t^3(2t^2-11t+11)/[4(1-t)]>0$.

## Contour identity and endpoint

Define
$$
 m(\nu)=(1-\cos\pi\nu)\int_0^1 K(x)x^{-8}y(x)^\nu\,dx\quad(\nu>6),
 \qquad m(6)=\frac{\pi^2}{2\cdot4^6}.
 \tag{5}
$$
The latter is the removable limit. The integral has leading double pole $4^{-6}/(\nu-6)^2$ from $-x\log x$ at zero. We claim
$$
 \sum_\nu b_\nu m(\nu)=\sum_\nu b^0_\nu m(\nu).
 \tag{6}
$$

Integrate $w f$ along the upper boundary values on the real axis with small upper detours about zero and one and close at infinity. The large arc vanishes. Take the real part. The interval $(0,1)$ gives twice $-\int K f$ by (2) and (4). The left exterior interval is parametrized by $z=-x/(1-x)+i0$. It gives the sign of the theory times
$$
 b_\nu\int K(x)x^{-8} y(x)^\nu\cos(\pi\nu)\,dx
$$
per term since $y(z)=e^{i\pi}y(x)$ there, and the factor $(1-x)^6$ comes from $z^{-8}$ and the Jacobian. The other exterior interval gives the same by reflection and conjugation.

More precisely, take cutoffs $\epsilon,1-\epsilon$ on the interior and $-\epsilon/(1-\epsilon),1/(1-\epsilon)$ on the exterior with reflected detours. The exterior integrals after substitution reach $x=1$, with the extra pieces tending to zero by (3) and the fourth-order zero of $K$. Absolute interchange there follows from nonnegative coefficients. Near zero, after removal of $\nu=6$, normal convergence with a strictly positive power margin at fixed rank makes the detour contribution vanish. The detour at one is treated by reflection.

For a term at six, replace its exponent temporarily by $\nu$ near six on the detour at zero and the two short adjacent intervals, truncated at fixed endpoints corresponding to $x=\delta$. The sum of the three integrals is independent of the detour size and analytic in $\nu$ using a fixed detour. For the real part on real $\nu$, average the analytic expression and its conjugate evaluated at the conjugate parameter. Replacing $\Re w(x+i0)$ by $-K(x)$ on the short positive interval introduces only an integral of $K(1-x)x^{-8}y(x)^\nu$, analytic for $\Re\nu>3$ since $K(1-x)=O(x^4)$. This term is accounted for by the reflected interior interval. The resulting local expression thus takes the value obtained by analytic continuation from $\nu>6$. This proves (6) with precisely (5), without discarding the endpoint contribution of an exactly even level.

All free levels are even. At six only the scalar singlet of dimension two contributes. In free fields with unit propagator coefficient put $n=N^2-1$,
$$
 O_S=\frac{S_{ij}X_i^aX_j^a}{\sqrt{2n}},\qquad
 O_K=\frac{X_i^aX_i^a}{\sqrt{12n}},
 \qquad S=S^t,\quad \operatorname{tr}S=0,\quad \operatorname{tr}S^2=1
$$
with vacuum normal ordering. Wick contraction gives $\lambda_{SSK}=8n/(2n\sqrt{12n})$. Hence $c\lambda_{SSK}^2=1/3$, and $b_6^0=4^6/3$. We obtain the finite-rank identity
$$
 \boxed{\displaystyle\sum_\nu b_\nu m(\nu)=\frac{\pi^2}{6}.}
 \tag{7}
$$

Near $y=1$, $K(x)x^{-8}dx\asymp(1-y)^9dy$. Integrating on $1-1/\nu\le y\le 1-1/(2\nu)$ for large $\nu$, and using an interior interval on bounded ranges, gives
$$
 m(\nu)\ge C_0(1-\cos\pi\nu)(1+\nu)^{-10}\qquad(\nu\ge6)
$$
for an absolute $C_0>0$. Keep the leading term of each positive block in (1). In particular
$$
 \boxed{\displaystyle
 \sum_{\Delta,J}p_{\Delta,J}(J+1)4^\Delta
 \frac{\sin^2(\pi\Delta/2)}{(1+\Delta)^{10}}\le C_1.}
 \tag{8}
$$
The constant is independent of rank and coupling. The replacement of the earlier $B_1$ input is for this coarse estimate. The more detailed spin kernel of [the earlier calculation](vacuum.md) is a separate statement.

## A polynomially weighted bound for the vacuum curl pair

Use also the separated-point Ward reconstruction of [the current calculation](vacuum.md#transfer-to-the-whole-traced-pair). Define $B_i=\epsilon_{iab}\partial_a j_b$ with spatial indices and, in the time and first spatial plane, $e_\varphi=(\cos\varphi,\sin\varphi,0,0)$. In radial quantization put
$$
 V_N(r,\varphi)=(2r)^8\sum_{i=1}^3 B_i(r e_\varphi)B_i(-r e_\varphi)|0\rangle,\qquad 0<r<1.
$$
The primary component of multiplet $a$ is $(2r)^{\Delta_a}F_{a,N}(\varphi)$ in an orthonormal conformal-primary basis. Use the Fourier coefficients $F_{a,N,m}$ of this vector in $\varphi$. The exchanged labels now denote **ordinary conformal** primaries, with arbitrary degeneracies. We claim there are fixed $C,p<\infty$ such that
$$
 \boxed{\displaystyle
 c\sum_{a,m}
 \frac{4^{\Delta_a}\sin^2(\pi\Delta_a/2)}{(1+\Delta_a)^p}
 \|F_{a,N,m}\|^2\le C.}
 \tag{9}
$$

The half-turn of the plane sends each $B_i$ back to itself up to sign and interchanges the insertions. The contracted pair is therefore invariant. As in the current calculation the matrix element of $1-\cos(\pi D_0)$ is the vacuum double discontinuity winding one radial cross ratio about zero with the other fixed. Here $D_0$ is the radial Hamiltonian. The radial adjoint of each derivative is obtained by differentiating the inversion formula before evaluation. This introduces only a fixed number of rational factors and derivatives. Equivalently the whole matrix element is obtained by applying a rational differential operator to the bottom-component dynamical function, with overall coefficient $1/c$, plus single-valued free terms. The derivative and continuation commute on separated configurations, and all component tensors transform with the indicated signs under the half-turn. For the Lie algebra generator in the question the relative normalizations of components within the unit-normalized stress multiplet are fixed.

We spell out the uniformity near $r=1$ needed for (9). The two radial variables of the unrotated four points are both $r^2$. For $1/2\le r<1$, all fixed-order derivatives of the scalar double discontinuity in a sufficiently small neighborhood of these cross ratios are bounded by a fixed power of $(1-r)^{-1}$ by (8). Indeed the two arguments of the ordinary block can be allowed radial modulus at most $1-(1-r)/2$ and bounded away from zero. In the quadratic transform in [the current calculation](vacuum.md#transfer-to-the-whole-traced-pair), each hypergeometric factor is then $O((1-r)^{-1/2})$. Any fixed differentiation, the removable divided difference, and the polynomial weight of (8) cost only powers of $(1-r)^{-1}$ by Cauchy estimates on slightly larger neighborhoods and $\sup_{\Delta\ge0}(1+\Delta)^k(1-b(1-r))^\Delta=O_k((1-r)^{-k})$ for fixed $0<b<1$. Such neighborhoods in the ordinary cross ratios can have radii a small multiple of $(1-r)^2$, since $1-z=(1-y)^2/(1+y)^2$. There is no endpoint distribution on these open neighborhoods.

For the Ward pullback, rotate the configuration to a fixed axis and keep the bounded component tensors. All squared distances, the elementary symmetric functions of the two cross ratios, and the kinematic coefficients are rational in positions before solving the quadratic for the cross ratios. At the unperturbed positions the first two types of functions have finite limits or at most poles of finite order as $r\uparrow1$. A position perturbation of size at most $(1-r)^A$ with $A$ fixed sufficiently large thus changes each root by $o((1-r)^2)$, using the square-root bound for the roots at coincidence. If the rational differential formula has apparent poles on the collinear locus, take the perturbation on a generic complex line with scalar parameter $h$, $|h|=(1-r)^A$. After clearing denominators each nonzero denominator polynomial on the line has a lowest nonzero coefficient in $h$ rational in $r$. This coefficient has finite order at $r=1$. Increasing $A$ makes its term dominate all higher powers on that circle, giving a polynomial bound for the reciprocal there. One may first write derivatives in the symmetric invariants, using Cauchy's estimate for the symmetric analytic block in those invariants on a neighborhood of power-law size. This avoids any division by a difference of roots on the line. The full component double discontinuity is regular at the center by the interior radial OPE, so Cauchy's formula gives the same polynomial bound at $h=0$. Compact ranges strictly below one require only the interior argument. The rotation to a fixed axis uses finitely many tensor components, uniformly for all real $\varphi$.

Consequently for some finite $q$,
$$
 2c\,\|\sin(\pi D_0/2)V_N(r,\varphi)\|^2\le C(1-r)^{-q}
 \quad(1/2\le r<1).
$$
Dropping descendants by positivity, averaging over $\varphi$ and using Parseval gives a partial sum bound with weight $4^{\Delta_a}$ and cutoff $\Delta_a\le L$ of order $(1+L)^q$ by taking $r=e^{-1/L}$ for $L\ge2$. Summing dyadic shells gives (9) for any $p>q$.

Finally let $B_{a,N}^{\rm th}$ be the one-point vector dual to $F_{a,N,m}$, restricted to the rotation components with a thermal expectation. Then
$$
 c_N(\Delta,m)=\sum_{\Delta_a=\Delta}\langle B_{a,N}^{\rm th},F_{a,N,m}\rangle
$$
in [the signed criterion](signed.md#statement). For any test $\phi$ and $R=5/6$, (9) gives
$$
 |\langle\mathcal B_{N,R},\phi\rangle|^2\le
 \frac Cc \sum_{a,m}(1+\Delta_a)^p(5/12)^{2\Delta_a}
 |\phi(\Delta_a,m)|^2\,\|P_{a,m}B_{a,N}^{\rm th}\|^2 .
 \tag{10}
$$
$P_{a,m}$ projects onto the vacuum coefficient line, zero for a vanishing coefficient or zero sine. One may group all exactly degenerate primaries at the same energy before projection. Equation (10) locates the residual thermal difficulty at radius $5/12$. Large disconnected thermal expectations of composites and cancellations at nearby energies make a uniform right side a stronger requirement than [the signed test](signed.md). The positive vacuum identity (7) does not establish that requirement.
