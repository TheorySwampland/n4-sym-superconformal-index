# Complete deep nonstandard alias

Date: 2026-10-28. Fifteenth analytic batch. Status: a new complete horizontal alias calculation, a corrected quadratic monomial, and uniform local jet data at every critical strip, awaiting independent review. The entry, fifteenth coordination, and assigned nonstandard records were read in full. The completed standard determinant theorem is not a target of this note. No parameter scan was used.

The formal quarter-strip formula in equation (22) of [the previous nonstandard record](../work/nonstandard-supporting-pressure.md) is correct in the bulk only for $1/3<\beta<1/2$. For $1/4<\beta<1/3$, its quadratic monomial must be replaced by $(a'^4/p')^M$. The complete finite aliases give explicit factors for every edge character. At $\beta=1/4,1/3,1/2,0$, the remaining sparse resonances have polynomial local jets of bounded order, after retaining the correct common monomial. These are the inputs required for the companion common fine-phase selection; a raw standard-Jacobian lower bound is not substituted.

## Parameter and actual block

First take the transformed horizontal subgroup $H=(M,1)$, of order $M$, and suppress primes on its nome and flavor. Put

\[
p=e^{2\pi i\tau'},\qquad a=e^{2\pi i\alpha'},\qquad
P=p^M,\quad A=a^M,
\]
\[
u=p^b,\qquad y=a^b,\qquad1\le b<M,
\qquad |a|=|p|^\beta,\quad0\le\beta\le\frac12.
\tag{1}
\]

Period shifts and flavor inversion reduce the vertical fraction to this interval; flavor inversion changes the sign of the kernel and hence only the phase of its cubic block determinant. Every fractional nome power below uses the additive period, including its phase.

The anchor is the punctured two-division grid $[2]^{-1}H\setminus H$, the $\xi=1$ fiber of the three-coset continuous family. Its actual block is

\[
B_b(1)=M
\begin{pmatrix}
q-\kappa_1&-b_3&-b_2\\
-b_3&q-\kappa_2&-b_1\\
-b_2&-b_1&q-\kappa_3
\end{pmatrix}.
\tag{2}
\]

The quantities on the right are normalized by $M$. Define $G=\det B_b(1)/M^3$. This is the complete normal block, including the subtraction of the removed coset. It is not a principal minor of a standard block.

## Exact quarter-strip Fourier coefficient

For $1/4<\beta<1/2$, set

\[
d=\frac{a^2}{\sqrt p},\qquad e=\frac{\sqrt p}{a},\qquad
v=d^b=\frac{y^2}{\sqrt u},\qquad w=e^b=\frac{\sqrt u}{y},
\]
\[
D=d^M=\frac{A^2}{\sqrt P},\qquad E=e^M=\frac{\sqrt P}{A},
\qquad \bar v=D/v,\quad\bar w=E/w.
\tag{3}
\]

All four radial quantities $|v|,|w|,|\bar v|,|\bar w|$ are less than one. The exact positive and negative horizontal Fourier coefficients coincide on each of the two half-period layers. On the real layer the coefficient is

\[
f(v,w)=\frac{2vw-v^2w^2+w^2-2vw^3}{1-v^2w^4},
\tag{4}
\]

and on the $\tau'/2$ layer it is

\[
t(v,w)=\frac{-v-2w+vw^4+2v^2w^3}{1-v^2w^4}.
\tag{5}
\]

Their winding constants are respectively $1$ and $-2$. These formulas follow by moving each of the four theta arguments into its convergent annulus. In particular the two arguments crossing the nome period on the second layer both contribute to its constant $-2$.

For either function $F=f,t$, define the complete finite aliases

\[
\mathcal A_\pm F
=\sum_{h\ge0}(\pm1)^hF(vD^h,wE^h)
+\sum_{h\ge1}(\pm1)^hF(D^h/v,E^h/w).
\tag{6}
\]

Then every entry in (2) is given exactly by

\[
\begin{aligned}
\kappa_1&=1+2\sum_{h\ge1}(-1)^hf(D^h,E^h),\\
\kappa_2&=-2+2\sum_{h\ge1}t(D^h,E^h),\\
\kappa_3&=-2+2\sum_{h\ge1}(-1)^ht(D^h,E^h),\\
b_1&=\mathcal A_-f,\qquad b_2=\mathcal A_+t,\qquad b_3=\mathcal A_-t,\\
q&=-2-\mathcal A_+f
+4\sum_{h\ge1}\{f(D^{2h},E^{2h})+t(D^{2h},E^{2h})\}.
\end{aligned}
\tag{7}
\]

Thus the terms of size $D^2$ and $E^2$ in the mean are present alongside the two Fourier edges. Omitting them changes the leading determinant.

## Exact quadratic coefficient

Treat $G$ as an analytic function of $(v,w,\bar v,\bar w)$, with $D=v\bar v$, $E=w\bar w$. Its degree-zero and degree-one terms in the barred pair vanish. At zero barred pair, the last two rows coincide, and the first variation has zero cofactor on their null vector. Character inversion exchanges the two pairs and conjugates the matrix by a diagonal sign matrix. Hence every monomial has degree at least two in each pair.

The exact coefficient of barred degree two is

\[
\boxed{
\begin{aligned}
G_2={}&\frac{4(v-w)^2}{1-v^2w^4}\\
&\times\bigl[\bar v(1-v)(1-vw)-\bar w(1-w)^2(1+w)\bigr]\\
&\times\bigl[\bar v(1+v)(1-vw)-\bar w(1+w)^2(1-w)\bigr].
\end{aligned}}
\tag{8}
\]

This new identity was obtained by exact algebra and certified in [deep_nonstandard_alias.py](deep_nonstandard_alias.py), with its polynomial output retained in [deep_nonstandard_alias.txt](deep_nonstandard_alias.txt). No physical parameter was sampled.

The separate degree-two vanishing is important for uniformity. On a region $|v|,|w|\le1-c\kappa$ and $\max(|\bar v|,|\bar w|)\le1/4$, Cauchy bounds on the exact series (6)–(7) give

\[
|G-G_2|
\le C\kappa^{-C}\max(|v|,|w|)^2
\max(|\bar v|,|\bar w|)^3.
\tag{9}
\]

The constants are absolute. The same bound with a fixed extra polynomial factor in $M$ holds for any fixed number of flavor derivatives. A bound that omitted the unbarred degree two would fail near $b=M/2$.

## Complete open-strip asymptotic

Use character inversion to take $b\le M/2$. Let $P_0=-\log|p|$ and let $\kappa$ be $\min(1,P_0\eta)$, where $\eta$ is the distance of $\beta$ from the endpoints of the open strip under consideration and from $1/3$ when relevant. Suppose $M\kappa\gg\log(M+e)$.

For $1/4<\beta<1/3$, $\bar w/\bar v$ is exponentially small. Equation (8) and (9) give

\[
\boxed{
G=4\frac{A^4}{P}\,
\frac{(1-u/y^3)^2(1-y^4/u)(1-y)^2}{1-u}
\left[1+O\left(\kappa^{-C}e^{-cM\kappa}\right)\right].}
\tag{10}
\]

For $1/3<\beta<1/2$, $\bar v/\bar w$ is exponentially small, and

\[
\boxed{
G=4\frac P{A^2}\,
\frac{(1-y^3/u)^2(1-u/y^2)^3}{1-u}
\left[1+O\left(\kappa^{-C}e^{-cM\kappa}\right)\right].}
\tag{11}
\]

Every numerator factor displayed in its respective strip has modulus strictly inside the unit circle before subtracting it from one. Its lower bound follows from radial clearance. Thus (10)–(11) are relative estimates for all edge labels, not just a limit with $b/M$ fixed away from zero.

For $0<\beta<1/4$, put instead $y=a^b$ and $z=(\sqrt p/a^2)^b$. The second layer has winding zero. Its exact first Fourier coefficient is

\[
\frac{z(1-y)^3(1+y)}{1-z^2y^4}.
\]

The unwrapped block has one antisymmetric eigenvalue two, and its remaining determinant simplifies exactly to

\[
4\left[
\left(\frac{(1-y)^2(1-z^2y^2)}{1-z^2y^4}\right)^2
-\left(\frac{z(1-y)^3(1+y)}{1-z^2y^4}\right)^2
\right]
=4\frac{(1-y)^4(1-z^2)}{1-z^2y^4}.
\]

The complete aliases therefore give

\[
\boxed{
G=4\frac{(1-y)^4(1-u/y^4)}{1-u}
\left[1+O\left(\kappa^{-C}e^{-cM\kappa}\right)\right].}
\tag{12}
\]

This includes the original supporting horizontal strip as a special case, but was derived here for the transformed open strip.

## Entire horizontal product

Define

\[
J(\beta)=
\begin{cases}
0,&0\le\beta\le1/4,\\
4\beta-1,&1/4\le\beta\le1/3,\\
1-2\beta,&1/3\le\beta\le1/2.
\end{cases}
\tag{13}
\]

For an open strip let $F_b$ be the displayed edge factor in (10), (11), or (12), and set

\[
\mathcal L=
\begin{cases}
1,&0<\beta<1/4,\\
a^4/p,&1/4<\beta<1/3,\\
p/a^2,&1/3<\beta<1/2.
\end{cases}
\]

Then the complete nontrivial-character product is

\[
\boxed{
\prod_{b=1}^{M-1}\det B_b(1)
=(4M^3)^{M-1}\mathcal L^{M(M-1)}
\prod_{b=1}^{M-1}F_{\min(b,M-b)}
\left[1+O\left(M\kappa^{-C}e^{-cM\kappa}\right)\right].}
\tag{14}
\]

The even-rank middle mode occurs once. The additive phases of $p,a$ are retained in $\mathcal L$ and $F_b$.

The elementary convergent product bound $\sum_{b\ge1}-\log(1-e^{-\lambda b})\le\pi^2/(6\lambda)$ gives

\[
\sum_{b=1}^{M-1}|\log|F_{\min(b,M-b)}||\le C/\kappa.
\tag{15}
\]

Consequently the quadratic logarithm of the full normal product is

\[
\boxed{
\log\left|\prod_{b=1}^{M-1}\det B_b(1)\right|
=-M(M-1)P_0J(\beta)
+3(M-1)\log M+(M-1)\log4
+O(\kappa^{-1})+o(1).}
\tag{16}
\]

In particular the formal monomial $4M^3(p/a^2)^M$ is correct for a bulk mode only in the upper quarter strip. Below $1/3$, the term $4M^3(a^4/p)^M$ is larger and must be retained. This correction is essential before combining with the signed source action.

## Quarter-wall edge and bulk

At $\beta=1/4$, $|D|=|v|=1$ while $E$ and the opposite wrapped variables are exponentially small. Resumming every nondecaying $d$ alias and retaining the exact first endpoint gives

\[
\boxed{
G_{1/4}^{\rm edge}
=\frac{4D^2(1-v^2)(1-vw)^2
\bigl[(v-w)^2-D^2(1-vw)^2\bigr]}
{v^2(1-D^2)^2(1-v^2w^4)}.}
\tag{17}
\]

The complete error, including a fixed number of flavor derivatives, is a polynomial in the edge clearances times $e^{-cY}$, where $P=e^{-2\pi Y}$ in modulus. The exact new rational identity is certified by [deep_nonstandard_wall_identity.py](deep_nonstandard_wall_identity.py), with output [deep_nonstandard_wall_identity.txt](deep_nonstandard_wall_identity.txt).

Away from the two edge windows, $w$ is smaller than an arbitrarily prescribed inverse power of the rank. The bulk model is

\[
\boxed{
G_{1/4}^{\rm bulk}
=\frac{4R(1-r)(1-R/r)}{(1-R)^2},
\qquad R=D^2,\quad r=v^2.}
\tag{18}
\]

At the torsion center, $R$ has a surviving $Q$-primary part, so $R\ne1$. The soft sets $r=1$ and $r=R$ are disjoint and have simple zeros in the physical flavor direction.

For example, with physical flavor coordinate $s$ and transformed variation $d\alpha'/ds=1/(c\tau+d)$, at $r=1$ one has

\[
\frac d{ds}G_{1/4}^{\rm bulk}
=-\frac{4R}{1-R}\frac{dr}{ds},
\qquad \frac{dr}{ds}=\frac{8\pi ib}{c\tau+d}.
\tag{19}
\]

At $r=R$, the analogous formula uses the nonzero frequency $M-b$. These derivatives have polynomial lower bounds. All other bulk values are polynomially separated by root-of-unity clearance.

## Third-wall normalized bulk

At $\beta=1/3$, neither term in (8) can be removed. Set

\[
r=v/w=y^3/u,\qquad R=D/E=A^3/P,\qquad T=R/r.
\]

After removing the common quadratic monomial $4E^2=4P/A^2$, the exact edge model is

\[
\boxed{
\frac{G_2}{4E^2}
=\frac{(r-1)^2}{1-u}
\bigl[T(1-v)(1-y)-(1-w)^2(1+w)\bigr]
\bigl[T(1+v)(1-y)-(1+w)^2(1-w)\bigr].}
\tag{20}
\]

In the bulk it becomes

\[
\boxed{F_{1/3}^{\rm bulk}=(r-1)^2(T-1)^2.}
\tag{21}
\]

The two resonant sets are disjoint because $R\ne1$. At $r=1$, the second physical-flavor derivative is

\[
\boxed{
\frac{d^2}{ds^2}F_{1/3}^{\rm bulk}
=2\left(\frac{6\pi ib}{c\tau+d}\right)^2(R-1)^2.}
\tag{22}
\]

At $T=1$, replace $b$ by $M-b$. Torsion root separation gives a polynomial lower bound for (22). The true normalized determinant $G/(4E^2)$ has the same lower jet bound after the complete alias error and the bulk-edge error are absorbed. No assertion that its value at the unperturbed resonant center is itself polynomially large is made.

## Half-boundary edge and bulk

At $\beta=1/2$, $|E|=|w|=1$ and $D$ is exponentially small. Define

\[
\begin{aligned}
P_-={}&E^3vw^5-E^3-E^2vw^4+E^2w
-Evw^3+Ew^2+vw^2-w^3,\\
P_+={}&E^3vw^5-E^3+E^2vw^4-E^2w
-Evw^3+Ew^2-vw^2+w^3.
\end{aligned}
\]

The complete unit-alias resummation and exact first endpoint give

\[
\boxed{
G_{1/2}^{\rm edge}
=\frac{4E^2(w^2-1)^3P_-P_+}
{w^6(E^2-1)^3(E^2+1)^2(v^2w^4-1)}.}
\tag{23}
\]

The new certificate is [deep_nonstandard_half_boundary.py](deep_nonstandard_half_boundary.py), with output [deep_nonstandard_half_boundary.txt](deep_nonstandard_half_boundary.txt). Taking $v\to0$ gives

\[
\boxed{
G_{1/2}^{\rm bulk}
=\frac{4R(r-R)^3(r-1)^3}
{r^3(R-1)^3(R+1)^2},
\qquad R=E^2,\quad r=w^2.}
\tag{24}
\]

The surviving $Q$-primary component excludes $R=\pm1$. The two soft sets are disjoint and have order three. For instance at $r=1$,

\[
\boxed{
\frac{d^3}{ds^3}G_{1/2}^{\rm bulk}
=-\frac{24R}{(R+1)^2}
\left(-\frac{4\pi ib}{c\tau+d}\right)^3.}
\tag{25}
\]

At $r=R$, the nonzero frequency is $M-b$. Again these are polynomial jet anchors for the true block after its uniform alias error is included.

## Zero-boundary model

At $\beta=0$, $A$ and $y$ are unit roots at the torsion center. The exact rational coefficient already proved in the cyclic-spectrum record supplies the complete endpoint model

\[
\boxed{
\begin{aligned}
G_0^{\rm edge}={}&
\frac{4(y-A)^2(y-1)^4(Ay-1)^2}
{y^6(A^2-1)^3(A^2+1)^2}\\
&\times
\frac{u(Ay-1)^2(A^2y-1)^2-(y-A^2)^2(y-A)^2}{1-u}.
\end{aligned}}
\tag{26}
\]

Here $u=p^b$ is retained. At this boundary every denominator involving $A$ is separated by its $Q$-primary root component. The exact finite theta formula therefore differs from (26), with any fixed number of flavor derivatives, by $e^{-cY}$ times a polynomial in the rank and torsion clearance. No relative error is asserted at a zero of (26).

The bulk model is

\[
\boxed{
G_0^{\rm bulk}
=-\frac{4(y-A)^4(y-1)^4(Ay-1)^2(y-A^2)^2}
{y^6(A^2-1)^3(A^2+1)^2}.}
\tag{27}
\]

Its soft sets have orders $4,4,2,2$, respectively at $y=A,1,A^{-1},A^2$. They are disjoint because the quotient flavor retains a prime component $Q>53$. The relevant nonzero flavor frequencies are $b-M,b,M+b,b-2M$. Every first nonzero jet in (27) consequently has a polynomial lower bound. The complete bulk error is absorbed exactly as for (19), (22), and (25).

## Uniform derivative error and finite edge jet

For a bulk character, impose a radial edge cutoff with a sufficiently large fixed multiple of $\log(mQ)$, where $m=|H|$ in the general subgroup application. Then the omitted positive-end parameters in (18), (21), (24), and (27) are smaller than $(mQ)^{-C_*}$ with arbitrarily prescribed fixed $C_*$. The opposite-end theta corrections are $e^{-cY}$ times a fixed polynomial. On a pole-free disk of inverse-polynomial flavor radius, the same estimates hold after any fixed number of derivatives, with only a further fixed polynomial factor.

Choosing $C_*$ once, sufficiently large, makes the derivative errors smaller than half the polynomial lower bounds in the first nonzero bulk jets. This proves genuine jets of the actual finite determinant, not merely of a limiting matrix. At $1/3$ the statement is applied after division by $4P/A^2$; at the other three boundaries no quadratic monomial is divided out.

The remaining edge models also have bounded-order polynomial anchors. In a sufficiently deep cusp the retained edge labels have $b\ll M$ and $|u|\ge(mQ)^{-C}$. Clear the displayed rational denominator in (17), (20), (23), or (26). The resulting numerator is a finite exponential polynomial in the physical flavor variable, with at most 1000 monomials and frequencies of size $O(M)$ after the modular scaling. Distinct frequencies have inverse-polynomial separation.

There is a unique extreme-frequency coefficient of polynomial size:

* In (17), the highest-frequency term of the last bracket is $-D^2(vw)^2$.
* In each bracket of (20), the highest-frequency term is a nonzero sign times $R\sqrt u$.
* In each $P_\pm$ of (23), the lowest-frequency term is $E^3vw^5$.
* In the last bracket of (26), the highest-frequency term is $u(Ay)^2(A^2y)^2$.

The other displayed factors preserve a unique extreme term; its modulus stays above an inverse power because the edge radial parameters are above inverse powers. The cleared denominators and a fixed number of their derivatives are polynomially controlled at the torsion center.

The finite Vandermonde system for derivatives of an exponential polynomial now proves that some derivative of order at most 999 has modulus at least $(mQ)^{-C}$. This bound is absolute; there is no growing-degree divisor argument or unknown minimum over limiting constants. The actual complete theta determinant inherits the same bounded-order anchor because its derivative error is $\operatorname{poly}(m,Q)e^{-cY}$. The large universal order is only a convenient counting bound, not a claim that any edge actually needs that order.

## Interface for the common fine phase

At each critical strip, the bulk resonant equations have at most $C(m/Q+g)$ actual characters in the general $(M,g,r')$ grid. Their vanishing orders are bounded by four, as explicitly computed above. All nonresonant bulk values have polynomial lower bounds. The edge windows contain only a fixed power of $\log m$ characters in the very deep family $g^2|c\tau+d|^2=O(\log^8m)$.

Let $\rho_m$ be the common fine-phase radius with $\log(1/\rho_m)=O(m/\log^4m)$. A polynomial lower jet of order $j\le999$ gives, by Cauchy's estimate, an actual complex-disk anchor

\[
\sup_{|s|\le\rho_m}|F(s)|
\ge(mQ)^{-C}\rho_m^j,
\tag{28}
\]

where $F$ is the actual block after removal of its stated common quadratic monomial. Its upper bound on a fixed enlargement of that disk is polynomial. The companion local Cartan selection can therefore retain all these blocks with cost

\[
C\log m\,[\log(1/\rho_m)+\log(mQ)]
\tag{29}
\]

per selected exceptional block. Across $O(m/Q+g)$ sparse bulk blocks and the polylogarithmic number of edges, this is $o(m^2)$. Equation (28) uses the nonzero derivative; it does not assume a lower bound for the possibly much smaller center value. Vertical blocks are handled by the separate quotient-by-character-kernel argument.

## General-subgroup use and remaining current

The parent reduction identifies the same exact matrix function $G(P,A;u,y)$ for $(M,g,r')$ through

\[
P=(p')^{M/g}e^{2\pi ir'/g},\qquad
A=(a')^MP^{-B},\qquad
u=(p')^{b/g}\zeta_\nu,\qquad
y=(a')^bu^{-B},\quad B=\lfloor g\beta\rfloor.
\]

Then $|y|=|u|^t$, $|A|=|P|^t$, where $t=\{g\beta\}$, and character inversion is exactly $(u,y)\mapsto(P/u,A/y)$. Thus the algebraic identities (8), (10)–(12), and (17)–(27) do not require the special power relation $y=a^b,u=p^b$ beyond that interface. Folding $t$ to $s=\min(t,1-t)$ gives the quadratic normal cost

\[
\boxed{\frac{m^2P'}{g^2}J(s)}
\tag{30}
\]

up to subquadratic terms after the complete edge product, vertical blocks, and common critical-phase selection are included. The parent record supplies that assembly and the corresponding signed source comparison. The source's negative action must be combined with (30) before an upper envelope is taken.

This calculation controls the nonzero-character normal factor. It does not evaluate the remaining trivial-character operation, first transverse jet of the full source density, original component winding, or coherent contact and transport cap. Those currents remain part of the original nonstandard complement.
