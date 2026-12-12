# A positive moment of the cubic vacuum monodromy

## Claim

Let $v_{E,N}$ be the component of radial energy $E$ in the normalized antipodal pair of [the vacuum estimate](vacuum.md), with $q_{E,N}=\|v_{E,N}\|^2$. With the same unitary vacuum $\mathcal N=4$ superconformal input, the following estimate holds at finite rank, uniformly in the coupling:
$$
\boxed{\displaystyle
\sum_E\frac{|1-e^{i\pi E}|^2 q_{E,N}}{(1+E)^{14}}\le \frac C{c_N}.}
\tag{1}
$$
Thus at fixed positive distance from the radial convergence boundary the vacuum **norm** of the branch difference is $O(c_N^{-1/2})$. The estimate concerns the actual Hermitian cubic, including all supermultiplets and degeneracies. It neither bounds nor eliminates the thermal functional. This is a paper proof subject to review. The [algebra certificate](check_dispersion.py) checks the polynomial and logarithmic kernel calculations exactly.

The idea is to use a real part of a diagonal dispersion integral of the *difference* between the interacting and free $3333$ correlators. The rank-suppressed right hand side comes from resonant free radial weights at energies six and eight in shifted blocks. Merely setting their pointwise double discontinuities to zero would give a false zero right hand side. The method was motivated by [dispersive CFT sum rules](https://arxiv.org/abs/2008.04931), the [planar stress-multiplet analysis](https://arxiv.org/abs/2207.01615), and [the separate #116 calculation](../../n4-bounce-116-astra-20261211/work/vacuum.md) at commit `a702944`. No Regge intercept assumption or planar limit is used here.

## Three positive expansions

Use the notation and references of [the vacuum input](vacuum.md#vacuum-input), in particular [Dolan–Osborn v4](https://arxiv.org/abs/hep-th/0412335v4), §§2–3. We make one change of threshold convention. In the $11$ channel take the coefficient at superprimary dimension $\ell+4$ to be
$$
\widehat A_{11,2\ell}=A_{11,2\ell}+\tfrac1{24} A_{00,0\,\ell+2}.
$$
This is nonnegative since it is the coefficient of $\mathcal C_{11,\ell}$ after canceling the nonunitary terms. The subthreshold singlet of spin $\ell+2$ contributes the indicated $1/24$ by the diagonal shortening formula. The corresponding fixed term is transferred to $\mathcal H_{\rm fix}$. The $00$ convention still uses $A_{00,1\ell}+b_{0,\ell+1}/4$, and the $10$ threshold coefficient stays raw. All changes to the fixed part are independent of coupling.

On the diagonal $z=\bar z$ write $F=(S,A,T)^t$ for the resulting positive functions, so
$$
z^{-6}(\mathcal H-\mathcal H_{\rm fix})
=S-3(\sigma-\tau)A/6+[3(\sigma+\tau)-1]T/6 .
$$
Set $y(z)=(1-\sqrt{1-z})/(1+\sqrt{1-z})$. The radial expansions are
$$
F_i(z)=z^{-10}\sum_\nu b_{i,\nu}\, y(z)^\nu,\qquad b_{i,\nu}\ge0,\qquad
\nu\ge(6,9,8)_i .
\tag{2}
$$
Here $b_{i,\nu}$ are radial weights, distinct from the protected coefficients $b_{n,\ell}$ of Dolan–Osborn. A superprimary of dimension $\Delta$ and spin $\ell$ contributes at $\nu=\Delta+4+2k$, $k\ge0$. The equal-external blocks only have even levels in the symmetric radial frame. The sign $(-1)^\ell$ has already been taken out in $F_A$.

Let $F^0$ denote the free functions at the same rank in this convention. Write $f=F-F^0$, $J=\operatorname{diag}(1,-1,1)$. The crossing rule in the vacuum note gives
$$
f(1-z)=M f(z),\qquad
M=\begin{pmatrix}
1/6&5/12&5/9\\
1&1/2&-2/3\\
1&-1/2&1/3
\end{pmatrix}.
\tag{3}
$$
Indeed the coefficients of $1,\sigma,\tau$ are $S-T/6,(T-A)/2,(T+A)/2$. On the difference, crossing swaps the first and third and fixes the second. This form gives $M^2=1$. The logarithms in (2) are continued from $0<z<1$ into the upper or lower half-plane as appropriate. For $0<x<1$, the lift to $-x/(1-x)+i0$ sends $y(x)$ to $e^{i\pi}y(x)$. The right cut is then treated with (3) and conjugation.

### Bounds for the contours

At each rank the vacuum radial series for all fixed polarizations converge normally in the interior. For $|z|\to\infty$ with $\Re z\le1/2$, $1-|y(z)|$ is comparable to $|z|^{-1/2}$. The absolute radial comparison for the full stripped vacuum four-point functions gives $O(|z|^6)$. In detail, Cauchy–Schwarz compares each ordered four-point radial sum to the two reflected pair norms at $|y|$. The positive norms have growth at most $(1-|y|)^{-12}$ by crossing to a Euclidean OPE at small separation, with fixed finite-dimensional polarization tensors. Only finiteness at each rank is needed here. On the difference the Ward polynomial $s$ has leading term $\sigma^2 z^4$ for generic polarizations. Dividing by this factor and by $z^6$, and evaluating at three independent polarizations with $\sigma\ne0$, proves $f=O(|z|^{-4})$. Crossing gives the same estimate in the other half.

Near zero, $f=O(|z|^{-4})$ by (2), and near one it is $O(|1-z|^{-4})$ by (3). For interchanging the positive sums we also need the individual $F,F^0$ on the positive interval. As $x\uparrow1$, they are $O((1-x)^{-6})$. To see this, $F^0$ is given by the free rational $\mathcal H$ with at worst a $v^{-3}$ pole, minus the fixed terms. For the latter the coefficients are $O(2^{-\ell}(1+\ell)^5)$ directly from the protected $b_{n,\ell}$. A shifted fixed-twist block is bounded near $x=1$ by
$$
C\,2^\ell (1+\ell)y^\ell(1-y)^{-3},\qquad y=y(x).
$$
This follows from the quadratic transformation in the vacuum note. Each hypergeometric series after transformation is at most $(1-y^2)^{-1/2}$ and its derivative in $y$ is $O((1-y)^{-3/2})$. The diagonal divided difference uses one derivative and $dy/dx=O((1-y)^{-1})$. The fixed terms sum to $O((1-y)^{-10})$. Adding $f$ gives the asserted bound for $F$.

## Kernel and contour identity

Use the following polynomial rows, in $S,A,T$ order:
$$
\begin{aligned}
P_S&=6x(252x^5-516x^4-345x^3+1145x^2-933x+222),\\
P_A&=-15(12x^6+12x^5+67x^4-235x^3+389x^2-280x+70),\\
P_T&=20x(72x^5-264x^4+324x^3-127x^2+54x-24),\\
Q_S&=-36x(x-2)(x-1)(42x^4+19x^3-45x^2+52x-26),\\
Q_A&=90x^2(x-1)(2x^4+3x^3+13x^2-32x+16),\\
Q_T&=-120x(x-2)(x-1)(12x^4-14x^3+9x^2+10x-5).
\end{aligned}
$$
For a row $B$ define $\mathcal C B=B(1-x)M$ and $\mathcal U B=(1-x)^8B(-x/(1-x))J$. Write $U=\mathcal U P$. Polynomial multiplication gives
$$
\mathcal C P=P,\quad \mathcal C Q=-Q,\quad
\mathcal U Q=-Q,\quad P+U+\mathcal C U=0 .
\tag{4}
$$
These linear equations, cancellation of the powers above two at infinity, and the desired endpoint orders are a way to search for a kernel. Define
$$
w(z)=P(z)+Q(z)\log\frac z{z-1},\qquad
K(x)=U(x)-Q(x)\log x\quad(0<x<1).
$$
Use the branch vanishing at infinity for the logarithm. Its expansion there is $\sum_{k\ge1} z^{-k}/k$, so $w(z)=O(z^2)$ by direct substitution. It is real outside $[0,1]$ on the real axis. Equation (4) implies
$$
\Re w(x+i0)=-K(x)-K(1-x)M,\qquad
(1-x)^8 w(-x/(1-x))=K(x)J.
\tag{5}
$$
Also $w(1-z)M=w(z)$ with the reflected continuation. In particular $K(x)=O((1-x)^6)$ at one by the bound on $w$ at infinity.

For $J_i=J_{ii}$ put
$$
m_i(\nu)=(1-J_i\cos\pi\nu)
\int_0^1 K_i(x)\,x^{-10}y(x)^\nu\,dx
\tag{6}
$$
initially where convergent, taking removable values of the analytically continued product elsewhere on the allowed spectrum. Then
$$
\boxed{\displaystyle
\sum_{i,\nu} b_{i,\nu} m_i(\nu)
=\sum_{i,\nu} b^0_{i,\nu} m_i(\nu).}
\tag{7}
$$

Here are details of the endpoint prescription. Integrate $w(z) f(z)$ over the upper half-plane contour with small upper detours at $0,1$ and take the real part. The arc at infinity vanishes by the bounds above. On the interior interval (5) gives two equal contributions $-\int K f$ after reflection. Each exterior interval contributes the real part of the negative-axis continuation under $z=-x/(1-x)$, with a factor $(1-x)^{-2}$ from the Jacobian and $(1-x)^{10}$ from $z^{-10}$. This gives $+\int K_i(x) J_i\cos(\pi\nu) x^{-10}y(x)^\nu dx$ per radial term of (2), with the sign of its theory. Thus the real contour is minus twice the difference in (7) in the absence of endpoint singularities.

For a precise regularization choose the interior endpoints $\epsilon,1-\epsilon$ and the exterior ones $-\epsilon/(1-\epsilon),1/(1-\epsilon)$. Use reflected detours joining them. Interior crossing is exact with these cutoffs. The outer integrals after substitution run up to $x=1$, while the interior integrals stop at $1-\epsilon$. The unmatched terms vanish as $\epsilon\downarrow0$ by $K=O((1-x)^6)$ and the individual $F,F^0$ bound. Near $x=0$ only finitely many small $\nu$ require special treatment. For such a term use the arc at zero and the two adjacent real segments ending at fixed small positive and negative points. Their sum for $z^{-10}y(z)^\nu$ is independent of the detour by holomorphy and is analytic in $\nu$ using a fixed detour. The real-part operation here means taking the real part for real $\nu$ and extending it by averaging the two conjugate analytic expressions. Replacing $\Re w$ on the positive segment by $-K$ changes it by $-K(1-x)M$, integrable and analytic for $\Re\nu>3$. The local real integral with this change therefore agrees throughout by analytic continuation with the continuation from large $\nu$. The arc at one follows by reflection. The rest of the spectrum has vanishing arcs by normal convergence with a positive power margin at fixed rank. This proves precisely the continuation prescription in (6), including its possible nonzero limits at even integers. Interchange at $x=1$ is justified by the individual bounds and positivity in (2). At $x=0$ remove the finite low terms first.

## Positivity, including the low singlet

Put $x=4y/(1+y)^2$ on the positive interval and define
$$
k_i(y)=(1-y)(1+y)^{17}K_i(x),\qquad
k_S^*=(y\partial_y-1)^2 k_S,\quad k_A^*=k_A,\quad k_T^*=k_T .
$$
Since $x^{-10}dx=4^{-9}y^{-10}(1-y)(1+y)^{17}dy$, two integrations by parts, initially at large $\nu$, give
$$
m_i(\nu)=
\frac{1-J_i\cos(\pi\nu)}{4^9\,d_i(\nu)}
\int_0^1 y^{\nu-10}k_i^*(y)\,dy,\qquad
(d_S,d_A,d_T)=((\nu-8)^2,1,1).
\tag{8}
$$
The sign follows from the adjoint eigenvalue $8-\nu$ for $y\partial_y-1$. The endpoint at one contributes zero. At zero the operator eliminates both $y$ and $y\log y$. With $L=-\log x$ the expansions are
$$
k_S^*=y^3(170496 L+O(1)),\qquad
k_A^*=1050+o(1),\qquad k_T^*=y(4800 L+O(1)).
\tag{9}
$$
Consequently (8) converges for $\nu>6,9,8$ respectively, with the ratio at $\nu=8$ in $S$ taken by continuity. At the three lower endpoints the logarithmic coefficients and the double zeros of $1-J_i\cos(\pi\nu)$ give
$$
m_S(6)=\frac{\pi^2}{2\cdot4^9}42624,\quad
m_A(9)=0,\quad
m_T(8)=\frac{\pi^2}{2\cdot4^9}4800 .
$$
At $\nu=8$ in $S$ one may instead use (6) with $k_S=y(7488 L+O(1))$, giving $m_S(8)=7488\pi^2/(2\cdot4^9)$. The double pole at six in $S$ has no uncanceled single-pole obstruction between six and eight, by (8)–(9).

We give a finite rational positivity certificate. Write $w_0=(1-y)/(1+y)$ so $L=-\log(1-w_0^2)$. For each $k_i^*$ keep $L$ formal and let $n$ be the degree as a polynomial in $y$. Differentiating uses $y L'=(y-1)/(1+y)$, and all denominators cancel. Write
$$
(1+w_0)^n k_i^*\big((1-w_0)/(1+w_0)\big)=a_i(w_0)+b_i(w_0)L.
$$
Bound $L$ on both sides by
$$
L_0=\sum_{j=1}^6 w_0^{2j}/j\le L\le L_0+w_0^{14}/[7(1-w_0^2)] .
$$
For each of the two polynomials
$$
p=a_i+b_iL_0,\qquad p=(1-w_0^2)(a_i+b_iL_0)+b_iw_0^{14}/7
$$
set $d=\deg p+32$. All coefficients of $(1+t)^d p(t/(1+t))$ are nonnegative, with first nonzero coefficient at index $11,13,13$ for $S,A,T$. This is checked by the binomial sums $\sum_{j\le k}p_j\binom{d-j}{k-j}$ in [check_dispersion.py](check_dispersion.py). Checking both bounds avoids a sign assumption on $b_i$. It follows that $k_i^*>0$ on the entire open interval, with orders $11,13,13$ at one. In particular the positive moments satisfy with a universal $c_*>0$
$$
m_i(\nu)\ge c_* (1-J_i\cos\pi\nu)(1+\nu)^{-14}
\tag{10}
$$
for all allowed $\nu$. For large $\nu$ integrate over $1-1/\nu\le y\le1-1/(2\nu)$ and include $d_i$. On a bounded range use a fixed interior interval and the removable values.

## Normalization of the positive sum rule

In the free theory all $\nu$ have the channel parity. Only the nonzero exceptional values above survive. In the normalization of (2) the required weights are
$$
\begin{aligned}
b^0_{S,6}&=4^6 a/3,\\
b^0_{S,8}&=4^8[(6a+b)/60+3a/35]+(66/35)b^0_{S,6},\\
b^0_{T,8}&=4^8(12a+b)/10 .
\end{aligned}
\tag{11}
$$
Here $a,b$ are the two color coefficients in [vacuum (2)](vacuum.md#vacuum-input). The $p=3$ formulas of Dolan–Osborn give the twist-two singlet coefficient $2^{\ell+1}(\ell+2)!^2 a/(2\ell+4)!$, the twist-four spin-zero singlet $(6a+b)/60$, and the shifted twist-four spin-zero $11$ coefficient $(12a+b)/60$. The factor six in $T$ is part of our definition. In four dimensions the leading diagonal coefficient of $g_{d,\ell}$ is $(4y)^d(\ell+1)/2^\ell$. The spin-two singlet hence contributes $3a/35$ inside the bracket. For the scalar $d=6$ the first relative correction is $66y^2/35$. Indeed setting $f_h(t)=\vphantom{F}{}_2F_1(1/2,h;h+1/2;t)$ in the quadratic transformation gives
$$
\frac{g_{6,0}(x,x)}{(4y)^6}
=\frac{f_3 f_2+2t(f_3'f_2-f_3f_2')}{1-t},\qquad t=y^2 .
$$
The coefficient is $1+3/7+2/5+2(3/7-2/5)$. Consequently (7) becomes
$$
\boxed{\displaystyle
\sum_{i,\nu} b_{i,\nu} m_i(\nu)
=\frac{42\pi^2}{5}(124 a+9 b)=O(1/c_N).}
\tag{12}
$$
The algebra, including the substitution of (11), can be reproduced from the unit root with `uv run --no-project --with sympy==1.14.0 python work/check_dispersion.py`. The check does not test the Ward solution, analytic continuation, or any thermal hypothesis.

## Transfer to the Hermitian cubic

Take the full stripped four-point difference. It is $s x^6$ times the difference of the normalized degree-one polynomials in the three rows. Hence each series in powers of $y$ in (2) is multiplied by $x^{-4}s$ times one of the fixed $Y$ polynomials, with the normalization and sign specified before (2). On the diagonal,
$$
x^{-4}s=\big[x^{-2}-(1+\sigma-\tau)x^{-1}+\sigma\big]^2,\qquad
x^{-1}=(1+y)^2/(4y).
$$
Thus after the fixed real-polarization projection of the vacuum note the multipliers are Laurent polynomials in $y$ with exponents $k\in[-4,4]$. They are even for $S,T$ and odd for $A$. Indeed $y\mapsto-y$ sends $x^{-1}\mapsto 1-x^{-1}$, and exchanging $\sigma,\tau$ then preserves the square and changes the sign of $Y_{10}$ alone. The projection is invariant under this exchange since the four external components are identical.

For $E=\nu+k$ this proves $1-\cos\pi E=1-J_i\cos\pi\nu$. The free identical-scalar weights themselves have even energies, by the free Wick polynomial and pair symmetry. All free row weights likewise have zero phase defect. Multiply the difference identity by the phase defect coefficient by coefficient, using uniqueness of the locally finite convergent radial expansions. The finite shifts preserve $(1+E)^{-14}$ up to a fixed constant. The triangle inequality, (10) and (12) prove (1).

In particular for $t<1$
$$
\|(1-e^{i\pi D})v_N(t)\|
\le C c_N^{-1/2}(1-t^2)^{-7}.
\tag{13}
$$
Use $\sup_{E\ge0}(1+E)^{14}t^{2E}\le C(1-t^2)^{-14}$. This is stronger than the unfiltered vacuum estimate at fixed radius. It is uniform on the actual sequence and also applies at any fixed finite coupling with the same protected vacuum data.

## Thermal implication and gap

Use $r_0\in(r_b,1)$ in the thermal cut construction and $t=r_b/r_0$. Let $P_E$ denote the orthogonal projection onto the line spanned by $v_{E,N}$, zero for a vanishing component. For the exterior $\Psi=\Psi_{N,r_0}$ define
$$
B_N^2=\sum_{E\notin2\mathbb Z}(1+E)^{14}t^{2E}\|P_E\Psi\|^2 .
$$
As usual equal energies are combined before projection. In the finite-norm realization of the exterior, $B_N$ is finite at each rank. Equation (1) and Cauchy–Schwarz now give
$$
\boxed{\displaystyle
|H_N^\gamma(z_b)-H_N(-z_b)|\le C B_N/\sqrt{c_N}.}
\tag{14}
$$
This also holds for the radial coefficient functional when the displayed sum is finite. There is no cost from exact even energies. Keeping all energies and using the full exterior norm gives the coarser $C(1-t^2)^{-7}\sqrt{F_N(r_0)-1}/\sqrt{c_N}$.

The vacuum estimate pays a power of $c_N$ in our favor. It cannot absorb exponential growth of a thermal norm. In particular no polynomial bound on $B_N$ has been proved for the prescribed state. The physical contribution obeys $|H_N(-z_b)|\le8H_N(1/2)$ and also needs a rank estimate in this route. The target only asks for the sum on the selected branch and allows cancellation beyond (14).
