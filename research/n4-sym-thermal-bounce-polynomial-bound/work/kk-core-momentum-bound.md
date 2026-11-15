# Complex momentum bound for the core variation

## Result and scope

Let $z=\kappa^2$ and let $\psi_0^+(q,z),\psi_1^+(q,z)$ be the canonically normalized adjacent-ray solutions of

\[
\psi''+Q_z(q)\psi=0,
\qquad Q_z(q)=\frac14(q+z/q+q^{-2}),
\tag{1}
\]

in the conventions of [recent-continuation-reference.md](recent-continuation-reference.md). Define the inherited formal first variation by

\[
F(z)=-\frac12\int_{\mathscr C}
\left(-\frac{237}{2q^5}-\frac{12z^2}{q^6}
-\frac{2221z}{4q^7}-\frac{144153}{16q^8}\right)
\psi_0^+(q,z)\psi_1^+(q,z)\,dq.
\tag{2}
\]

The contour goes from infinity on $\arg q=0$ to infinity on $\arg q=-2\pi/3$, clockwise around zero, with a finite nonzero detour. It is the same oriented first-variation contour as in [kk-core-first-variation.md](kk-core-first-variation.md).

There are constants $C_0,C_1$ independent of $\kappa\in\mathbb C$ such that

\[
\boxed{
|F(\kappa^2)|
\leq C_0(1+|\kappa|)^{-3/2}
\exp\!\left[C_1(1+|\kappa|)^{3/2}\right].
}
\tag{3}
\]

Moreover, $F(z)$ is entire in $z$ and has order at most $3/4$. Thus its series about zero is convergent for every finite complex $\kappa$, rather than merely a formal momentum expansion. This is a bound for the exact uncorrected core solutions and the displayed formal insertion. It is not a decaying bound on the real momentum axis and does not justify the physical local momentum integral.

The [uniform parameter decay theorem](kk-core-decay-sector.md), combined with the [projective reduction](kk-core-projective-reduction.md), gives a stronger sectorial consequence below: $F(\kappa^2)$ decays exponentially on every closed subsector of $-\pi/2<\arg\kappa<-\pi/6$. In particular, its formal local moment is absolutely convergent on the canonical ray $\arg\kappa=-\pi/3$.

## Canonical solution on each ray

On either ray write $q=e^{i\theta}t$, where $\theta=0$ or $-2\pi/3$ and $t\geq1$. The unperturbed $z=0$ solutions are the normalized Hankel functions already used in the zero-momentum calculation. Their elementary large-argument estimates give

\[
|\psi_{\rm B}^{\pm}(t)|\leq Ct^{-1/4},
\qquad
|\partial_t\psi_{\rm B}^{\pm}(t)|\leq Ct^{1/4}.
\tag{4}
\]

Constant ray phases do not change these bounds. Their Wronskian is a nonzero constant. The corresponding Volterra Green kernel therefore has

\[
|G(t,s)|\leq C t^{-1/4}s^{-1/4},
\qquad s\geq t\geq1.
\tag{5}
\]

The additional potential is $e^{i\theta}z/(4t)$ after the ray rotation. Factoring out $t^{-1/4}$ in the integral equation leaves an integrable majorant $C|z|s^{-3/2}$. Ordered iteration, or its elementary Volterra inequality, gives

\[
\boxed{
|\psi_j^\pm(q,z)|
+|q|^{-1/2}|\partial_q\psi_j^\pm(q,z)|
\leq C|q|^{-1/4}
\exp(C|z|/\sqrt{|q|})
}
\tag{6}
\]

on the ray where that basis is normalized. The iteration converges locally uniformly for every complex $z$, and hence constructs solutions entire in $z$. Its integral tends to zero at infinity, preserving the unit leading WKB coefficient and introducing no additive phase constant. The same statements hold for the negative-frequency partner needed to form a basis.

## Enlarged finite contour

Choose

\[
R=2(1+|\kappa|),\qquad |z|=|\kappa|^2\leq R^2/4.
\tag{7}
\]

There are no finite singularities of (1) except $q=0$, so the finite detour may be enlarged to the arc $q=Re^{i\theta}$, $-2\pi/3\leq\theta\leq0$, without changing (2). The turning points of $Q_z$ are ordinary points of the exact differential equation and cause no obstruction to this deformation.

On this arc $|Q_z(q)|\leq CR$. Introduce the scaled first-order vector

\[
Y=(R^{1/4}\psi,R^{-1/4}\psi').
\]

Its angular evolution matrix has norm at most $CR^{3/2}$. Combining the finite-interval matrix bound with (6) at either end of the arc gives

\[
|\psi_j^+(q,z)|\leq CR^{-1/4}e^{CR^{3/2}}
\tag{8}
\]

throughout the arc. The corresponding derivative bound follows from the same vector estimate.

To extend the estimate to the opposite infinite ray, expand each solution in the canonical basis on that ray. The expansion coefficients are Wronskians at the finite endpoint, divided by the fixed canonical Wronskian. Equations (6)–(8) bound those coefficients by $Ce^{CR^{3/2}}$, with no spectral denominator or possible zero in the denominator. Consequently the product appearing in (2) satisfies

\[
|\psi_0^+\psi_1^+|
\leq
\begin{cases}
CR^{-1/2}e^{CR^{3/2}},&q\text{ on the arc},\\
C|q|^{-1/2}e^{CR^{3/2}},&|q|\geq R\text{ on either ray}.
\end{cases}
\tag{9}
\]

The constants in this argument do not depend on the argument of $\kappa$.

## Integration and entire order

The arc and the two ray tails in (2) are absolutely bounded by the same four powers. Specifically,

\[
|F(z)|\leq Ce^{CR^{3/2}}
\left(R^{-9/2}+|z|^2R^{-11/2}
+|z|R^{-13/2}+R^{-15/2}\right).
\tag{10}
\]

For example, the quartic-momentum term has tail integral bounded by
$C|z|^2\int_R^\infty t^{-13/2}dt=C'|z|^2R^{-11/2}$; its arc has the same power. Since $|z|\leq R^2/4$, (10) proves (3).

For $z$ in any compact set, one can instead fix one sufficiently large $R$ for the whole set. The canonical solutions are entire in $z$ there and the tail bounds are locally uniform. Differentiation under (2) therefore proves that $F$ is entire. Rewriting (3) in $z$ gives

\[
\log\bigl(1+|F(z)|\bigr)
\leq C(1+|z|^{3/4}),
\tag{11}
\]

which proves the order bound. Cauchy's coefficient estimate also gives constants $C_2,C_3$ such that, for $F(z)=\sum_{n\geq0}f_nz^n$,

\[
|f_n|\leq C_2\left(\frac{C_3}{n}\right)^{4n/3},
\qquad n\geq1.
\tag{12}
\]

To obtain (12), minimize $e^{Cr^{3/4}}r^{-n}$ in the Cauchy radius $r$. This supplies an analytic coefficient envelope for extending the computed zero- and low-momentum data. It supplies no sign information about those coefficients.

## Decaying first variation and local moment

The canonical family used in the projective reduction is

\[
\psi''+\left[\frac q4+c+\frac{z}{4q}
+\frac{1-9\eta^2}{4q^2}\right]\psi=0,
\]

with multiplier $\mathfrak R(c,z,\eta)$ even in the core index $\eta$. Its uniform decay estimate in [kk-core-decay-sector.md](kk-core-decay-sector.md) holds on fixed small complex disks in $c,\eta$ and every closed angular subsector

\[
\Theta\Subset(-\pi/2,-\pi/6).
\tag{13}
\]

The exact first-order identity in equation (16) of [kk-core-projective-reduction.md](kk-core-projective-reduction.md) reads

\[
F(z)=c_0(z)\partial_c\mathfrak R
+4c_1(z)\partial_z\mathfrak R
-\frac{4c_2(z)}9\partial_{\eta^2}\mathfrak R
\quad\text{at }c=\eta=0,
\tag{14}
\]

where the three polynomials have degrees at most $5,4,6$, respectively. The constant part of the projective coordinate change is included with its canonically varied WKB phase, so (14) preserves the connection normalization.

Cauchy's formula bounds the first and third derivatives using the fixed parameter disks. The derivative in $\eta^2$ means the coefficient of $\eta^2$ in the even canonical multiplier; it is not a derivative of a single Friedrichs determinant domain. For the $z$ derivative, a fixed small complex disk around a large $z$ stays within a slightly larger closed angular subsector. The uniform decay theorem therefore applies there as well. Absorbing its subleading $O(|\kappa|^{1/2}+\log|\kappa|)$ exponent and enlarging constants on the bounded remaining region gives

\[
\boxed{
|F(\kappa^2)|
\leq C_\Theta(1+|\kappa|)^{12}
e^{-c_\Theta|\kappa|^{3/2}},
\quad \arg\kappa\in\Theta,
\quad c_\Theta>0.
}
\tag{15}

Every fixed polynomial momentum moment is consequently absolutely convergent on such rays. In particular,

\[
\boxed{
M_1=\int_{0}^{e^{-i\pi/3}\infty}\kappa^2F(\kappa^2)\,d\kappa
}
\tag{16}
\]

is a well-defined finite complex number, with no finite-part prescription. Its nonvanishing or sign has not been established. The positivity of the previously computed $F(0)$ does not determine this integral.

Entire dependence on $\kappa$ and (15) permit rotating the ray of (16) to any other ray strictly within (13)'s open sector. On a large connecting arc the integral is bounded by a polynomial times $e^{-cR^{3/2}}$, and the small-origin arc is $O(r^3)$. Both vanish at the corresponding limit. Thus $M_1$ is independent of that internal ray choice, with the oriented differential $d\kappa$ retained.

The second-quadrant frequency choice

\[
\frac\pi2<\arg\omega<\frac{3\pi}4
\]

lies in the classical reconstruction wedge. Real positive physical momentum gives $\kappa=k\omega^{-1/3}$ with $\arg\kappa=-\arg\omega/3\in(-\pi/4,-\pi/6)$, inside the decay sector. Hence the formal correlated-core moment can be formed there without rotating physical $k$ separately. This does not yet interchange the high-frequency limit with the full physical momentum integral.

## Consequence for the next comparison

The optimized contour is useful because an estimate close to $q=0$ would expose large powers of $\kappa$ from the shrinking hard-edge scale $q\sim\kappa^{-2}$. Those powers are not an obstruction to the entire formal connection: it can be calculated on the exterior detour (7), where the original four-term insertion has the explicit bound (10). A projective reduction to lower moments must preserve the cancellations implicit in this estimate.

For the physical local correlator, further information is essential. Equation (15) establishes the auxiliary core moment, but the exterior matching factors, singularities of the complete frequency/momentum problem and its large-$k/\omega$ region must still be controlled. The correlated approximation alone does not cover that latter region. The result here is global complex-momentum control and an absolutely convergent formal moment for one core response, with those distinct transfer questions left explicit.
