# Uniform caloron size and center estimate

## Result

The simultaneous small-size and far-center limit of the specified leading scalar-Gaussian, weighted-reference caloron coefficient is integrable. The estimate keeps the unsaturated core action until the size power has been counted; dividing by its vanishing partition factor too early obscures this conclusion.

Use the insertion and measure of [caloron-global-difference.md](caloron-global-difference.md), set $\beta=1$, and write $\rho$ for the physical size. For a compact set of separated real physical times, or for the physical comparison contour $\Gamma_s:0\to(1-is)/2\to1$, the reference-subtracted center integral satisfies

\[
\int_0^\infty r^2dr\,
\left|\int_{\Gamma_z}da_0\,\mathcal T_N(z;a_0,r,\rho)
-\frac{C(z)^2}{C(1/2)^2}
\int_0^1da_0\,\mathcal T_N(1/2;a_0,r,\rho)\right|
\leq C_0\rho^{-4}(1+|\log\rho|),
\qquad 0<\rho\leq\rho_0.
\tag{1}
\]

Here $C_0$ and a sufficiently small fixed $\rho_0>0$ are independent of $N\geq3$. The finite-degree insertion is normalized by its fixed-modulus Grassmann partition factor as in the preceding notes; the common physical measure is excluded from (1). In particular, the factor $\rho^{11}d\rho$ in that measure makes the right-hand side integrable.

Together with the existing polynomial large-size envelope and determinant estimate, (1) proves existence of the full weighted-reference coefficient on these physical contours, with its fugacity removed, and gives

\[
|\mathcal F_N(-z_b)|\leq C_1\sqrt N.
\tag{2}
\]

This result concerns the precisely subtracted Gaussian coefficient. The global relative-cycle passage and transfer to the exact thermal theory are separate from this real/comparison-contour estimate.

## Uniform inverse and row estimate

Let $t$ be an insertion time relative to the temporal center. On a bounded complex set $|\operatorname{Im}t|\leq B$, choose $r\geq R_B>2B+2$. Put

\[
q_i=r^2+(t-i)^2,\qquad
q_{0,i}=r^2+(\operatorname{Re}t-i)^2,\qquad
S=\sum_iq_i^{-1},\qquad \Pi=1+\rho^2S.
\]

Then $|q_i|\geq c q_{0,i}$, $|S|\leq C/r$, and $|\Pi|\geq1/2$ uniformly for $0\leq\rho\leq\rho_0$ after increasing $R_B$ if necessary. The exact aligned inverse

\[
f_{ij}=\frac{\delta_{ij}}{q_i}
-\frac{\rho^2}{\Pi q_iq_j}
\tag{3}
\]

therefore obeys $\|D_0^{1/2}fD_0^{1/2}\|\leq C$, where $D_0=\operatorname{diag}(q_{0,i})$. This is an estimate on analytic left and right rows separately; no complex-conjugation prescription for the continued time is introduced.

Use the small-size coordinates of [caloron-size-integrability.md](caloron-size-integrability.md),

\[
\xi=\sqrt\rho\,\widehat\xi,\qquad
t_{\rm F}=\rho^{-1/2}\widehat t,\qquad
\nu=\sqrt\rho\,\widehat\nu,\qquad
\bar\nu=\sqrt\rho\,\widehat{\bar\nu}.
\tag{4}
\]

The symbol $t_{\rm F}$ denotes the fermionic core coordinate, not the insertion time. The projected supersymmetry row has a factor $\rho^{3/2}$ and one inverse displacement; the projected superconformal row has a factor $\rho^{1/2}$ and a bounded zeroth-order term. Their additional Hilbert-transform terms contain nonnegative powers of $\rho$ and bounded cotangent/cosecant functions at $t\pm ir$. Consequently their weighted norms are bounded by

\[
\|\ell_\xi D_0^{-1/2}\|\leq C\rho^{3/2}r^{-3/2},
\qquad
\|\ell_tD_0^{-1/2}\|\leq C\rho^{1/2}r^{-1/2}.
\tag{5}
\]

For example, the squared norms reduce to $\rho^3\sum_iq_{0,i}^{-2}\leq C\rho^3r^{-3}$ and $\rho\sum_iq_{0,i}^{-1}\leq C\rho r^{-1}$. The off-diagonal terms preserve these bounds because their extra displacement factors improve the image summability. The same estimates hold for the analytic right rows.

The scalar ADHM formula, (3), and (5) yield the coefficientwise bounds

\[
\begin{aligned}
|\phi_{\xi\xi}|&\leq C\rho^3r^{-3},&
|\phi_{\xi t}|&\leq C\rho^2r^{-2},&
|\phi_{tt}|&\leq C\rho r^{-1},\\
|\phi_{\rm mixed}|&\leq C\rho r^{-1},&
|\phi_\nu|&\leq C\rho r^{-1}.
\end{aligned}
\tag{6}
\]

The core inverse term has size $O(\rho^4r^{-2})$ and is included in the weaker middle bound. For the mixed term, use $\|D_0^{-1/2}s\|\leq Cr^{-1/2}$ and the extra $\sqrt\rho$ from $\nu$. For the embedding term use its exact coefficient

\[
t_\nu(t,r)=\frac{S(t,r)[1+\rho^2A(r)]}{1+\rho^2S(t,r)},
\qquad A(r)=\frac\pi r\tanh\pi r,
\tag{7}
\]

and the factor $\rho$ in each embedding bilinear. Thus every scalar coefficient is bounded by $C\rho/r$. No negative size power arises from an image sum or inverse at large center distance.

## Uniform remainder of the contracted channel

The completed propagator sums in [caloron-infrared-difference.md](caloron-infrared-difference.md) may be expanded uniformly in

\[
h=\pi\rho^2/r,\qquad |h|\leq h_0<1.
\]

All their denominators $1+h$, $\Pi_x$, $\Pi_y$ stay separated from zero. Their nonstatic terms are bounded by a fixed polynomial in $r$ times $e^{-2\pi r}$, uniformly for bounded complex insertion times. Every background correction vanishes at $\rho=0$ and contains a factor $\rho^2$. Taylor's formula for $(1+h)^{-1}$ and $(1+h)^{-2}$, before estimating the rank-independent color blocks, therefore gives

\[
\|\Delta-C\mathbf1\|\leq C\rho^2r^{-2},
\tag{8}
\]

and, after subtracting the exact $r^{-2}$ and $r^{-3}$ terms, a remainder bounded by $C\rho^2r^{-4}$. An exponentially small term such as $\rho^2r^j e^{-2\pi r}$ is bounded by the same expression after enlarging the fixed $R_B$ and constant. The finite-degree color bound from [caloron-residue-weight.md](caloron-residue-weight.md) makes these constants independent of $N$ after the vacuum normalization.

The three-contraction insertion has no core moment denominator. Its free term is removed by the thermal partition subtraction. All nonlinear propagator corrections are at most $C\rho^4r^{-4}$. Thus its complete residual tail after the two exact counterterms is bounded by $C\rho^2r^{-4}$.

## Uniform remainder of the profile channel

Let $n$ count scalar contractions, and put $m=3-n$. A surviving profile monomial has external core degree $4j$ and spectator degree $4k$, with $j+k=m$. In the rescaled variables (4), the normalized core moment costs at most $C\rho^{-4j}$; the rescaled spectator quartic is bounded away from zero for $0\leq\rho\leq\rho_0$. Its fixed-degree normalized moments, combined with the explicit color loops and vacuum normalization, have a rank-independent bound. The restrictions $j\leq2$ for $n=0,1$ and $j\leq1$ for $n=2$ are the existing color/Grassmann grading; the pure core cubic vanishes.

For zero and one contraction, (6) immediately gives

\[
|\mathcal T_{N,0}|\leq C\rho^{-2}r^{-6},\qquad
|\mathcal T_{N,1}|\leq C\rho^{-4}r^{-4}.
\tag{9}
\]

There are only finitely many scalar blocks and fixed-degree moment types, so these are bounds for the complete channels, not for a number of terms growing with rank.

For two contractions, the only core pair that survives saturation supplies $\widehat\xi^2\widehat t^2$. It is a sum of $\phi_{\xi\xi}\phi_{tt}$ and $\phi_{\xi t}\phi_{\xi t}$. By (6), each is at most $C\rho^4r^{-4}$; its normalized core moment $O(\rho^{-4})$ leaves a bound $Cr^{-4}$. Two mixed profiles, or one core and one embedding profile, have core degree two and vanish in this channel. This retains the same exact grading that excluded its logarithmic tail at fixed size.

For the remaining embedding pair, (7) gives

\[
S(t,r)=\pi/r+O(e^{-2\pi r}/r),\qquad
t_\nu-S=\frac{\rho^2S(A-S)}{\Pi}
=O(\rho^2e^{-2\pi r}/r^2)
\tag{10}
\]

uniformly down to $\rho=0$. Its leading product is $\pi^2/r^2$, independent of insertion time; there is no algebraic $r^{-3}$ term. The exact leading coefficient multiplies $C(z)^2$ and is therefore removed by the weighted reference. Its remainder is at most $C\rho^2r^{-4}$, including replacement of either free propagator by (8). Combining these facts bounds the two-contraction residual by $Cr^{-4}$.

The entire subtracted insertion hence satisfies the deliberately nonoptimal uniform bound

\[
\boxed{
\left|\mathcal T_N(z;a_0,r,\rho)
-C(z)^2\left[\frac{A_{2,N}(\rho)}{r^2}
+\frac{A_{3,N}(\rho)}{r^3}\right]\right|
\leq C\rho^{-4}r^{-4},
\quad r\geq R_B,\quad0<\rho\leq\rho_0.
}
\tag{11}
\]

The exact counterterms are those already computed in the infrared note. Since they are independent of $a_0$, integrating over any bounded deformed period with $\int da_0=1$ preserves their cancellation. Equation (11) proves the missing simultaneous corner estimate, uniformly over compact complex time sets for which such far-center contours are bounded.

## Size integral and physical comparison

The exterior integral of (11) is at most $C\rho^{-4}/R_B$. On the bounded center region, the existing regular-gauge ultraviolet calculation gives the restored measure bounds $\rho^7$, $\rho^7(1+|\log\rho|)$, $\rho^9$, and $\rho^{11}$ for the four channels. Dividing by the common $\rho^{11}$ factor gives exactly the bounded-center part of (1). The one-Lipschitz comparison contour preserves those estimates through its regular denominator bound, with bounded contour length. This proves (1).

In $y=\pi^2\rho^2$, the combined center envelope may be chosen as

\[
E(y)\leq
\begin{cases}
C y^{-2}(1+|\log y|),&0<y\leq y_0,\\
C(1+y)^{15},&y\geq y_0,
\end{cases}
\tag{12}
\]

after enlarging the constant on the intervening compact interval. The large-size exponent is the nonoptimal exponent already established in the size-integrability note. The determinant multiplier satisfies $b(y)\asymp y^5$ near zero and $b(y)\asymp y$ at infinity. Finally $0<W_N(y)\leq W_3(y)=(1+2y)^6e^{-12y}$ for $N\geq3$. Therefore

\[
\int_0^\infty b(y)W_3(y)E(y)\,dy<\infty.
\tag{13}
\]

Tonelli's theorem for these absolute bounds and dominated holomorphic integration establish the weighted-reference germ and its physical comparison value. The only remaining rank factor is $\Gamma(N-1/2)/\Gamma(N-1)=O(\sqrt N)$, proving (2). The same domination removes a contribution from the simultaneous $y\to0$, $r\to\infty$ corner during any continuation whose noncompact far-center part remains in a bounded complex-time family.

It does not by itself decide the compact relative-cycle topology or all small-size attachment surfaces of a global contour. Those require the full angular classification and a compatible global chain construction. It also supplies no remainder estimate for the weak-coupling Gaussian approximation at $\lambda_N=\sqrt N$.
