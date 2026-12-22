# A cutoff adapted to the thermal midpoint

## Goal and main estimate

There is a geometric problem with applying a positive fluctuation estimate to a sharp cutoff of the radial OPE. The original radius $1/\sqrt2$ is greater than the largest time separation $1/2$ available to bound the variance of a local source in the physical Gibbs trace. Even at zero coupling, the real-time source can have very large fluctuations from the highest power kept by a sharp cutoff. Here is a different sequence of finite sources. It recovers the prescribed point with exponentially small error at each rank. It has a polynomial bound in the cutoff for both of the following positive forms:

* The ordinary **vacuum** correlation of the actual, interacting source at time separation $1/2$, or spatial separation at least two, uniformly in rank and coupling.
* The ordinary **thermal** correlation at those same separations in the free plasma, uniformly in rank. This includes the unfiltered source with all even terms present.

The thermal estimate in the interacting theory is open. The construction does not assume the thermal OPE converges in a Gibbs Hilbert norm. It needs the thermal **one-point** expansion of the problem for the error estimate, the vacuum four-point function for the vacuum calculation, and separated correlators of *finite* local fields for the thermal application.

Let $\mathcal O_E$ denote the full scaling-field coefficient of the centered time-axis cubic pair,
$$
 z^6 O(ze_0/2)O(-ze_0/2)\ \sim\ 1+\sum_{E>0} z^E\mathcal O_E(0).
 \tag{1}
$$
Keep all components including translation descendants. The notation specifies vacuum OPE coefficients, grouped by exact dimension. The expectation in the selected plasma is $a_{E,N}$. The pair and each full coefficient are invariant under time reflection and spatial rotations, with the ordinary reflected adjoint for real coefficients. One can project to the $R$ singlet throughout without changing the expectation. The derivation below works with the unprojected coefficients.

Write $B=1+M_N(49/50)$. For each integer $L\ge2$ we will give real-field combinations with complex coefficients $X_L$ supported in $0<E\le L$. With $\mathsf D$ the linear multiplier by scaling dimension at zero and the bracket denoting the actual thermal mean, there exist absolute $C<\infty$ and $\mathfrak r>1$ such that
$$
 \boxed{\displaystyle
 |H_N^\gamma(z_b)-1-\langle\mathsf D X_L\rangle_\beta|
     \le C B\,\mathfrak r^{-L}.}
 \tag{2}
$$
There is a second choice $X_L^{\rm diff}$ with $\mathcal D_N$ in place of $H_N^\gamma(z_b)-1$, retaining only the change of branch. In the vacuum, writing $Q_{a}^{\rm vac}$ for the sum of the squared reflected norms of the real and imaginary parts at either of the above separations,
$$
 \boxed{\displaystyle
 Q_a^{\rm vac}(X_L)\le C L^{12}\log^2(2L),\qquad
 Q_a^{\rm vac}(X_L^{\rm diff})\le C L^{14}\log^2(2L)/c_N .}
 \tag{3}
$$
The first bound also holds at zero coupling with the free thermal norm in place of the vacuum norm. One can smooth the cutoff with a uniformly bounded profile which equals one up to $L$ and vanishes above $2L$, with bounded total variation independent of $L$. The resulting source uses dimensions up to $2L$.

## The map

Consider the bounded domain in $z=x+iy$
$$
 \mathscr U=\big\{x^2+(y^2-1/4)^2<1/4\big\}.
$$
It contains zero, is simply connected, and has regular analytic Jordan boundary. Indeed for $|y|<\sqrt3/2$ each horizontal section is one interval centered on the imaginary axis, and the boundary gradient never vanishes. Its closure satisfies
$$
 |x|\le1/2,\qquad |z|^2\le3/4-(y^2-3/4)^2\le3/4 .
$$
In particular the target $z_b$ is at the smooth leftmost boundary at height $1/2$, and the modulus stays strictly below one.

Let $Z(w)$ map the unit disk conformally to $\mathscr U$, with $Z(0)=0,\ Z'(0)>0$. By the Riemann mapping theorem and reflection across the analytic boundary, $Z$ extends holomorphically past the closed disk. Uniqueness gives $Z(-w)=-Z(w)$ and real Taylor coefficients. The quotient $J(w)=Z(w)/w$ is even and nonvanishing on a slightly larger disk. Use its holomorphic logarithm real at zero. There exist absolute $\mathfrak r>1,\ b<49/50$ with $|Z(w)|\le b$ on $|w|\le\mathfrak r$ and with this logarithm defined there.

Take $w_b$ on the unit circle with $Z(w_b)=z_b$. Its argument lies between $\pi/2$ and $\pi$ by the symmetries and univalence. Use the continuous log on the upper arc for $w_b^E$. Then $w_b^E J(w_b)^E=z_b^E$ with the specified lift, since the arc from $1$ to $w_b$ maps through the upper half-plane. Its radial homotopy in the punctured disk gives the same determination as the original arc. The reflected point $-w_b$ uses argument $\arg w_b-\pi$.

Define
$$
 C_{E,k}=[w^{2k}]J(w)^E,\qquad
 W_L(E)=\sum_{k\ge0:\ E+2k\le L} C_{E,k} w_b^{E+2k},
 \qquad X_L=\sum_{0<E\le L}\frac{W_L(E)}E\,\mathcal O_E .
 \tag{4}
$$
For the difference source multiply $W_L(E)$ by $1-e^{-i\pi E}$. This is the same multiplier for every $k$ at given $E$. The change from an ordinary dimension cutoff is essential. Each weight includes contributions from *all* earlier Taylor powers in this coordinate.

## Scalar error

Cauchy's coefficient formula gives
$$
 |C_{E,k}|+|\partial_E C_{E,k}|
 \le C b^E \mathfrak r^{-E-2k}.
$$
For fixed $k$ bound the tail $E>L-2k$ by partial summation against $a_{E,N}(49/50)^E$, before summing over $k$. With $\xi=b/(49/50)<1$, the multiplier and its first energy derivative cost at most $C\xi^E\mathfrak r^{-E-2k}$ including the unit phases. The resulting bound is
$$
 C B \mathfrak r^{-2k}
 (\xi/\mathfrak r)^{\max(0,L-2k)} .
$$
It sums to $O(B\mathfrak r^{-L})$. This also justifies the exchange of the infinite Taylor and ordered dimension sums by first taking a finite dimension cutoff and using the same uniform tail majorant. The full sum at each $E$ is the prescribed $z_b^E$, proving (2). A bounded-variation profile follows by a signed average of sharp cutoffs with cutoff values between $L$ and $2L$.

## Vacuum kernel in the time quantization

Use two independent parameters $z,z'$ for the two normalized pairs at center separation $a=1/2$ along time. Order the four points as $-z/2,z/2,a-z'/2,a+z'/2$. On small positive separations the diagonal cross ratio and radial variable are
$$
 x=\frac{zz'}{a^2-(z-z')^2/4},\qquad
 y_*=\frac{zz'}{(\sqrt{A}+\sqrt{B_1})^2},
 \quad A=a^2-(z+z')^2/4,\quad B_1=a^2-(z-z')^2/4 .
$$
Here $y_*=(1-\sqrt{1-x})/(1+\sqrt{1-x})$. The full kernel is precisely $\sum_\nu q_{\nu,N}y_*^\nu$ of [the vacuum note](vacuum.md) in the normalization (1). This holds by conformal covariance and comparison with the symmetric radial configuration, which has cross ratio $4y_* /(1+y_*)^2$.

Substitute $z=Z(w),z'=Z(v)$. When $|w|,|v|\le s<1$, both $A,B_1$ have positive real part bounded below by $c(1-s)$. Indeed $a\pm\Re Z$ are positive harmonic functions with value $a$ at zero, so use Harnack's lower bound. Use principal square roots. Then
$$
 y_*=(wv)J_*(w,v),\qquad
 J_*=\frac{J(w)J(v)}{(\sqrt A+\sqrt{B_1})^2},\qquad
 |y_*|=\left|\frac{\sqrt{B_1}-\sqrt A}{\sqrt{B_1}+\sqrt A}\right|
 \le1-c'(1-s).
 \tag{5}
$$
For the last estimate use $\Re(\sqrt{B_1}\overline{\sqrt A})\ge\sqrt{\Re A\,\Re B_1}$ and the fixed upper bounds on $|A|,|B_1|$. The quotient $J_*$ is even in each variable, holomorphic and nonvanishing, with log real at zero.

To read off the norm in (3), first apply the two centered expansions (1) for small positive $z,z'$. The coefficients are the vacuum two-point Gram entries of the full local scaling fields. On the other side a term of energy $\nu$ has
$$
 y_*^\nu=(wv)^\nu J_*(w,v)^\nu
$$
and therefore only exponents $\nu+2i,\nu+2j$ in $w,v$. The coefficient comparison is justified by the convergent interior vacuum expansions and uniqueness of locally finite powers in each variable successively. Before changing coordinates the same comparison shows that Gram entries between energies not differing by an even integer vanish.

For clarity about the inverse-energy factor in (4), apply the identity
$$
 \frac{z^E}{E}=\int_0^1 (t z)^E\,\frac{dt}{t}
$$
on each side of (1) after removing the identity. In the two-variable kernel this is precisely the substitution $z\mapsto t Z(w),\ z'\mapsto t' Z(v)$ followed by integration in $t,t'$. All estimates leading to (5) hold uniformly for $t,t'\in[0,1]$. On $|w|=|v|=s$ one also has $|y_*|\le C tt'$. To handle the two integrals without losing the powers in (3), one can use the following stronger estimate. For $0\le t,t'\le1$,
$$
 |a^2-(t Z(w)\pm t' Z(v))^2/4|\ge
 a^2\left(1-\frac{(t+t')^2}4\right).
$$
Together with Harnack this gives $1-|y_*|\ge c(1-s+1-t+1-t')$ by the same square-root argument. Thus for $\nu\ge1$ the integral of the supremum of $|y_*|^\nu$ is bounded by $C\nu^{-2}e^{-c_1(1-s)\nu}$, with a possible smaller $c_1>0$. On $t,t'\ge1/2$ integrate the exponential directly. On its complement combine the estimate $Ctt'$ for one power with the strict bound less than one for the rest.

In applying the double Taylor cutoff, each coefficient with $\nu+2i,\nu+2j\le L$ costs at most $s^{-2L}$ times this last estimate by Cauchy's formula. A convenient sharper count uses the $L^1$ norm of the two Taylor summation kernels on the circles, each $O(\log(2L))$ for $s=1-1/(2L)$. Indeed each kernel is a geometric sum in $s^{-2}e^{2i\theta}$ with length at most $L+1$, hence bounded by $C\min(L+1,|\sin\theta|^{-1})$. There is an additional factor $s^{-2\nu}\le C$ for the fractional powers. All complex conjugations for a norm use $v$ phases conjugate to the $w$ phases. The result is bounded by
$$
 C\log^2(2L)\sum_{1\le\nu\le L}
   q_{\nu,N}\nu^{-2}e^{-c_1(1-s)\nu}.
 \tag{6}
$$
For the branch-difference source both factors in the norm are multiplied by phases with absolute product $|1-e^{-i\pi\nu}|^2$ because the Taylor shifts are even, also prior to the coordinate change. Using [the vacuum shell estimate](vacuum.md) or [the positive moment](dispersion.md) proves (3). In fact (6) saves two powers of $L$ relative to each displayed bound.

For a spatial center separation $a\ge2$, reverse the second pair to give a positive circular cross ratio for real parameters. In this case $A=a^2+(z-z')^2/4$ and $B_1=a^2+(z+z')^2/4$. This follows also by computing the two cross ratios on the plane of the time and spatial axes. They coincide, since the four points for real $z,z'$ lie on one circle. Both real parts are bounded below by $a^2-3/4$ and (5) holds with a strict margin. The same estimates apply. All cutoff estimates for a smoothed profile follow by bounded-variation summation in each variable.

## Free thermal calculation

Use the ordinary free scalar plasma correlator of the [old free benchmark][free] in flat space. The following check is exact in that state at every $N\ge3$. It is not a result for the interacting state. For the free centered pair the fields in (1) are precisely the Taylor coefficients obtained by Wick expanding the pair and expanding each vacuum-normal-ordered product in the two opposite displacements. Descendants are kept. Products of these local coefficients at separated centers equal Taylor coefficients of the thermal four-point kernel with the identity removed in each pair. This can be verified termwise by expressing vacuum normal ordering as thermal normal ordering plus smooth differences of Wick contractions near zero.

Each Wick graph has six propagators. With scalar normalization absorbed into the fixed graph coefficients they are
$$
 D(t,r)=\sum_{m\in\mathbb Z}[(t+m)^2+r^2]^{-1}.
$$
The coefficients of all graphs are uniformly bounded. For example express the cubic as a unit symmetric tensor on the field components with a fixed factorial normalization. The trace of this tensor in any two indices vanishes. In a complete graph contraction without self edges each edge variable appears in exactly two tensor entries, so iterated Cauchy–Schwarz in the edge variables bounds the color sum by the product of four Hilbert norms. There are only finitely many graphs independent of rank.

For $z=t Z(w),z'=t' Z(v)$ as above, within-pair poles at zero are canceled by $z^6(z')^6$, and other images stay uniformly separated. In the time quantization the cross propagators have arguments $1/2+(\pm z\pm z')/2$ at zero space. For $|w|,|v|\le s$, the real parts stay a distance at least $c(1-s)$ from the integers by Harnack. Each cross propagator is therefore $O((1-s)^{-2})$. In the spatial quantization the cross propagators at $a\ge2$ remain uniformly bounded since $|\Im((\pm z\pm z')/2)|<1$. The identity-removed kernel is bounded by $C(1-s)^{-12}$. If $t$ or $t'$ is below $1/2$, there is a fixed margin for all cross propagators and the subtracted kernel is $O(tt')$ by its zeros and the uniform rational or analytic factors in the Wick expansion. Hence integration in $dt\,dt'/(tt')$ preserves the bound.

Only even integer powers occur here. Ordinary two-variable Taylor summation with $s=1-1/(2L)$, using the geometric kernels from the vacuum calculation, proves
$$
 Q_a^{\rm free,\beta}(X_L)\le C L^{12}\log^2(2L).
 \tag{7}
$$
The difference source vanishes at zero coupling. Equation (7) is a check on a full thermal *fluctuation* estimate across arbitrary derivative order. It does not follow merely from the elementary free one-point sum.

## A sufficient thermal bound retaining the mean cancellation

Use the [finite-region Ward inequality][ward], with spatial lengths multiplied by four and time lengths unchanged. In detail write $Q(A)$ for the sum of the following positive forms at $\beta=1$:

* The temporal midpoint squared norm of $A(0)-A(12\mathbf e_1)$ using the spatial translation at equal time.
* The difference of spatial reflected two-point functions at separations two and four, along a spatial unit vector, with the supremum over directions if needed for components.

Use the sum for real and imaginary parts and for tensor components with their proper reflected adjoints. The local spacetime Ward and positive transfer hypotheses of that argument imply
$$
 |\langle\mathsf D X_L\rangle_\beta|^2\le C Q(T) Q(X_L).
 \tag{8}
$$
For clarity take the Euclidean Ward flux integrated over the cylinder $|\tau|\le1/2,\ |\mathbf x|\le4$ with the differences $T(x)-T(x+12\mathbf e_1)$ and $X_L(0)-X_L(-12\mathbf e_1)$. Only the unshifted contact is enclosed. The two time faces combine into a temporal midpoint difference pairing by periodicity. On the side wall join the separated spatial points by paths staying at radius at least four. A spatial derivative costs at most $C E e^{-4E}\le C'(e^{-2E}-e^{-4E})$ at transfer energy $E$, using transverse momentum bounded by that energy. Spatial spectral Cauchy–Schwarz and bounded path lengths give (8). This uses separated physical correlators throughout and the angular coefficient fields themselves do not have to be primaries. Both difference forms remove a constant disconnected contribution.

Thus one obtains
$$
 \boxed{\displaystyle |H_N^\gamma(z_b)|
 \le 1+C B\mathfrak r^{-L}+C\sqrt{Q(T)Q(X_L)} .}
 \tag{9}
$$
The source can be projected to the $R$ and spatial singlet and modified by any finite linear combination of translation descendants, using (8) on the resulting field, since the thermal means of those descendants and of their dilatations vanish. The change of weights in (4) is separate from this last freedom. Equation (3) controls the corresponding vacuum forms by the triangle inequality for translates. Equation (7) does the same in the free thermal state. For the free stress tensor $Q(T)=O(c_N)$ by Wick contraction, since there are $N^2-1$ independent free multiplets before taking invariant observables.

One possible remaining target in the exact interacting theory is a polynomial upper bound on $Q(T)Q(X_L)$ at **one** $L=L_N\ge\log B/\log\mathfrak r$ per rank. No cutoff-uniform limit of the thermal field norms is necessary. For example a bound polynomial in $c_N,L$ and a bound polynomial in $c_N$ on $\log B$ would suffice. A second option is the same estimate for the difference source together with a physical bound. These estimates are not obtained by analytic continuation of (7) in the coupling. The thermal four-point kernel contains data beyond the protected vacuum normalization, and can itself have nontrivial monodromy.

[free]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/sym-control.md
[ward]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/82f6441f5b6ac8367e445781603a415f4cf77dce/research/n4-bounce-116-astra-20261211/work/ward.md
