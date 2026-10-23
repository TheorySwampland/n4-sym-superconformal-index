# Thermal source gauge and exact Gaussian bulk extraction

Date: 2026-10-23. Batch 30. This note gives an exact signed transformation of the complete physical source on the original unit circle. The common-graph homotopy already proves that this is the same full integral as the legal product contour, including every sector and connector.

The result is a bounded similarity between the random physical Cauchy operator and a scalar thermal operator times \(I+\) trace class. The trace-class correction is uniformly controlled as the regulator approaches the fifth root of unity. Its determinant contracts exactly under the full Gaussian source, producing the finite Euler product \([(p;p)_\infty/(v;v)_\infty]^2\). All possible quadratic pressure remains in an explicit signed boundary coefficient.

A further consequence locates an important obstruction: along \(5\mid N\), the physical source coefficient divided by the scalar coefficient tends to \(1\) for every fixed Gaussian realization. Any positive quadratic pressure must therefore come from failure of uniform integrability over rare source realizations. This statement does not supply the missing annealed estimate or prove that the pressure is positive. The new derivations await separate independent review.

## Physical canonical source

Retain the original parameters

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\zeta=e^{2i\gamma},\qquad
\delta=\frac{\beta}{N^2},
\]
\[
p=e^{-\beta-i\gamma},\qquad
q=e^{-\delta}\zeta,\qquad
v=p\zeta^2e^{\delta/2},\qquad qv^2=p^2.
\tag{1}
\]

All uniform statements below hold on \(0<\delta\le\beta/4\), covering \(N\ge2\). Set

\[
a_m=1-\frac{(1-v^m)^2}{(1-p^m)^2},\qquad
c_m=\frac{1-q^m}{m}a_m,\qquad
G=\sum_{m\ge1}c_m.
\tag{2}
\]

Let \(\xi_m\) be independent standard circular complex Gaussian variables, normalized by \(\mathbb E|\xi_m|^2=1\). Define

\[
u_m=\sqrt{|c_m|}\,\xi_m,\qquad
w_m=\frac{c_m}{\sqrt{|c_m|}}\,\overline{\xi_m},
\qquad
X(z)=\sum_{m\ge1}(u_mz^m+w_mz^{-m}).
\tag{3}
\]

A zero coefficient contributes zero. The regular pair factor on the unit circle satisfies

\[
\prod_{i<j}\mathscr R(z_i/z_j)
=e^{-NG}\mathbb E\prod_i e^{X(z_i)}.
\tag{4}
\]

The source series is used only in its fixed annulus of convergence about the unit circle. Its use on a wider graph is neither needed nor asserted.

Let \(H=\ell^2(\mathbb Z_{\ge0})\), \(Se_n=e_{n+1}\), and

\[
D_qe_n=q^ne_n.
\tag{5}
\]

Under the Hardy-space convention \(T(z)=S\), the Toeplitz operator of the physical source has the exact ordered factorization

\[
T(e^X)=e^{W}e^{U},\qquad
U=\sum_{m\ge1}u_mS^m,\qquad
W=\sum_{m\ge1}w_m(S^*)^m.
\tag{6}
\]

The coanalytic factor is on the left. This ordering is essential: the reversed product has a boundary correction.

Put \(A_q=D_qT(e^X)\). The scalar Cauchy determinant and the original \(SU(N)\) Cartan factor give

\[
\boxed{
\mathcal I_N^{SU}
=I_1^{N-1}(1-q)^Nq^{-N(N-1)/2}e^{-NG}
\mathbb E\left([s^N]\det(I+sA_q)\right),
}
\tag{7}
\]
\[
I_1=(p;p)_\infty^2\Gamma_e(q;p,p)\Gamma_e(v;p,p)^2.
\tag{8}
\]

The Cartan identity \(I_1=(1-q)^{-1}e^G\) follows directly from its convergent logarithm. Thus the prefactor in (7) can also be written \(I_1^{-1}q^{-N(N-1)/2}\). Keeping the expanded form records how the scalar Cauchy factor and diagonal Gaussian normalization cancel.

Equation (7) is the unit-circle specialization of [the complete canonical Fredholm identity](finite-beta-product-cycle-fredholm-completion-29.md). Passing from the full circle to \(H\) uses the equality of the nonzero spectra of the two products \(M_{e^X}D_q\) and \(D_qT(e^X)\). The normalized \(U(N)\) ratio integral equals the normalized \(SU(N)\) ratio integral before attaching the Cartan factor, so the exponent in (7) remains \(N-1\).

Every fixed canonical coefficient is integrable. Indeed \(D_q\) is trace class and \(\|T(e^X)\|\le e^{\|X\|_\infty}\), while \(\|X\|_\infty\) has exponential moments of every finite order. As in the preceding note, no interchange of the Gaussian expectation with an entire grand determinant is required.

## Cancellation of the thermal denominator

Define analytic and coanalytic operators

\[
\mathsf a=\sum_{m\ge1}\frac{u_m}{1-q^m}S^m,\qquad
\mathsf c=\sum_{m\ge1}\frac{w_m}{1-q^m}(S^*)^m,
\qquad
\mathsf a_q=\sum_{m\ge1}\frac{q^mu_m}{1-q^m}S^m.
\tag{9}
\]

Although \(1-q^{5k}\to0\), all three operators have a uniform Gaussian majorant. More precisely, constants \(C,\sigma>0\), independent of \(\delta\), satisfy

\[
\left|\frac{u_m}{1-q^m}\right|
+\left|\frac{w_m}{1-q^m}\right|
\le C\frac{e^{-\sigma m}}{\sqrt m}|\xi_m|.
\tag{10}
\]

For \(5\nmid m\), \(|1-q^m|\) is bounded below uniformly and \(|a_m|\le Ce^{-7\beta m/8}\). For \(5\mid m\), write \(x=m\delta\) and use \(v^m=p^me^{x/2}\):

\[
a_m=
\frac{2p^m(e^{x/2}-1)-p^{2m}(e^x-1)}
{(1-p^m)^2}.
\tag{11}
\]

The exact ratios

\[
\frac{e^{x/2}-1}{1-e^{-x}}
=\frac{e^{x/2}}{1+e^{-x/2}},
\qquad
\frac{e^x-1}{1-e^{-x}}=e^x
\tag{12}
\]

show that \(|a_m|/|1-q^m|\le Ce^{-7\beta m/8}\). Since \(|c_m|=|1-q^m||a_m|/m\), this proves (10), for example with any fixed \(\sigma<7\beta/16\).

Consequently there is a finite random variable

\[
Y=C\sum_{m\ge1}\sqrt m\,e^{-\sigma m}|\xi_m|
\tag{13}
\]

that controls the coefficient sums in (9), their sums weighted by \(m\), and the original source norm. It satisfies \(\mathbb E e^{bY}<\infty\) for every finite \(b\), uniformly in the physical rank. In fact it has a Gaussian tail after adjustment of constants.

This is an exact cancellation by the physical source coefficients. Discarding the \(5\)-divisible modes before division is unnecessary and would change the transformation.

## Bounded similarity with a trace-class correction

Set

\[
K=e^{-\mathsf a_q}e^{\mathsf c},\qquad
R=e^{-\mathsf a}e^{\mathsf c}e^{\mathsf a}
e^{-\mathsf a_q}e^{-\mathsf c}e^{\mathsf a_q}.
\tag{14}
\]

Then

\[
\boxed{KA_qK^{-1}=D_qR.}
\tag{15}
\]

To verify it without moving an unbounded inverse of \(D_q\), also write
\(\mathsf c_q=\sum q^mw_m(1-q^m)^{-1}(S^*)^m\).
The shift relations give

\[
e^{\mathsf c}D_q=D_qe^{\mathsf c_q},
\qquad
e^{\mathsf a_q}D_q=D_qe^{\mathsf a}.
\tag{16}
\]

Using \(W=\mathsf c-\mathsf c_q\) and \(U=\mathsf a-\mathsf a_q\), one obtains

\[
e^{\mathsf c}A_qe^{-\mathsf c}
=D_qe^{\mathsf c}e^{\mathsf a}e^{-\mathsf a_q}e^{-\mathsf c}.
\tag{17}
\]

Conjugating once more by \(e^{-\mathsf a_q}\) proves (15).

The correction satisfies \(R-I\in\mathfrak S_1\). Indeed

\[
R=
\left(e^{-\mathsf a}e^{\mathsf c}e^{\mathsf a}e^{-\mathsf c}\right)
\left(e^{\mathsf c}e^{-\mathsf a_q}e^{-\mathsf c}e^{\mathsf a_q}\right),
\tag{18}
\]

a product of two multiplicative commutators. Since

\[
\|[S^m,(S^*)^n]\|_1\le\min(m,n),\qquad
\operatorname{tr}[S^m,(S^*)^n]=-m\,\mathbf1_{m=n},
\tag{19}
\]

the additive commutators in (18) are trace class. The usual double Duhamel integral then gives, with deterministic constants,

\[
\|K\|\,\|K^{-1}\|\le e^{CY},\qquad
\|R-I\|_1+\|R^{-1}-I\|_1
\le CY^2e^{CY}.
\tag{20}
\]

All constants are independent of \(N\). Thus the full random source has been reduced to a boundary correction of uniformly finite trace norm for each fixed source realization. The bound is not uniform over the Gaussian probability space.

## Exact determinant of the boundary correction

For bounded \(B,C\) with trace-class commutator, the multiplicative commutator identity is

\[
\det(e^Be^Ce^{-B}e^{-C})
=\exp(\operatorname{tr}[B,C]).
\tag{21}
\]

One direct proof differentiates the determinant of \(e^{rB}e^Ce^{-rB}e^{-C}\). The logarithmic derivative has trace \(\operatorname{tr}(B-e^CBe^{-C})=\operatorname{tr}[B,C]\); every further nested commutator has zero trace because its inner commutator is trace class. The determinant equals \(1\) at \(r=0\). This argument also fixes the sign in (21).

Apply (21) to the two factors in (18), using (19). The terms with denominators squared cancel:

\[
\begin{aligned}
\log\det R
&=\sum_{m\ge1}\frac{m\,u_mw_m}{(1-q^m)^2}
-\sum_{m\ge1}\frac{m\,q^mu_mw_m}{(1-q^m)^2}\\
&=\sum_{m\ge1}\frac{m\,u_mw_m}{1-q^m}
=\sum_{m\ge1}a_m|\xi_m|^2.
\end{aligned}
\tag{22}
\]

The notation for the logarithm means the continuous exponential in this identity; the determinant itself is unambiguous and nonzero. In particular,

\[
\boxed{\det R=\exp\!\left(\sum_{m\ge1}a_m|\xi_m|^2\right).}
\tag{23}
\]

This formula contracts the full source, including all \(5\)-divisible modes.

The determinant in (23) is the infinite-dimensional Fredholm determinant. Replacing the shifts by finite matrices before forming the multiplicative commutators would give determinant \(1\) and erase the boundary anomaly; finite approximations must instead truncate the already formed trace-class correction.

The [accretivity proof and interval certificate](finite-beta-gaussian-accretivity-30.md), with [saved output](finite-beta-gaussian-accretivity-30.json) and [reproducible script](finite-beta-gaussian-accretivity-30.py), prove on \(0\le\delta\le\beta/4\) that

\[
\operatorname{Re}a_1<0.918954,\qquad
\operatorname{Re}a_2<-0.453307,\qquad
|a_m|<0.547942\quad(m\ge3).
\tag{24}
\]

For the tail, the displayed constant is a decreasing geometric majorant beginning at \(m=3\). In particular \(\operatorname{Re}(1-a_m)>0.08\) uniformly. Since \(\sum_m|a_m|<\infty\) uniformly, both the complex Gaussian contraction and its absolute integral converge:

\[
\boxed{
Z_{\mathrm{bulk}}
:=\mathbb E\det R
=\prod_{m\ge1}\frac1{1-a_m}
=\left[\frac{(p;p)_\infty}{(v;v)_\infty}\right]^2.
}
\tag{25}
\]

The Euler product is finite, nonzero, and uniformly bounded above and away from zero over this regulator interval. It has no quadratic-rank pressure.

## Complete signed extraction after the Gaussian bulk

For \(s\ne-q^{-n}\), put

\[
Q_s=(I+sD_q)^{-1},\qquad
B_q(s)=\det\!\left[I+Q_s(R^{-1}-I)\right].
\tag{26}
\]

An exact complementary determinant identity is

\[
\boxed{
\det(I+sA_q)
=(-s;q)_\infty\,\det R\,B_q(s).
}
\tag{27}
\]

To see it, multiply the operators:

\[
(I+sD_q)\left[I+Q_s(R^{-1}-I)\right]R
=I+sD_qR.
\tag{28}
\]

Take Fredholm determinants and use (15). The product on the right of (27) extends to an entire function of \(s\); the apparent vacuum singularities cancel. At \(s=0\), \(B_q(0)=(\det R)^{-1}\), as required.

Define a normalized finite complex Gaussian measure by

\[
d\mu_\delta(\boldsymbol\xi)
=Z_{\mathrm{bulk}}^{-1}
\exp\!\left(\sum_ma_m|\xi_m|^2\right)
d\mathbb P(\boldsymbol\xi).
\tag{29}
\]

It has total mass \(1\) and uniformly finite total variation. More explicitly, its total variation is

\[
\|\mu_\delta\|_{\mathrm{TV}}
=\prod_{m\ge1}
\frac{|1-a_m|}{1-\operatorname{Re}a_m}<\infty.
\tag{30}
\]

The measure is generally complex. No positivity is implied by its normalization.

The complete physical canonical identity now becomes

\[
\boxed{
\begin{aligned}
\mathcal I_N^{SU}
={}&I_1^{N-1}(1-q)^Nq^{-N(N-1)/2}e^{-NG}
Z_{\mathrm{bulk}}\\
&\times
\int [s^N]\left\{(-s;q)_\infty B_q(s)\right\}
\,d\mu_\delta(\boldsymbol\xi).
\end{aligned}
}
\tag{31}
\]

The coefficient is extracted before integration. This operation is rigorous even though an integrated grand determinant has not been constructed: pointwise, the coefficient in braces is \((\det R)^{-1}[s^N]\det(I+sA_q)\). Its absolute integral against \(|\mu_\delta|\) is exactly \(1/|Z_{\mathrm{bulk}}|\) times the already finite absolute integral of the original canonical coefficient.

Equation (31) is a full signed resummation. It retains the complete source, the original regulator, the exact scalar vacuum, and the \(SU(N)\) normalization. The common-graph invariance identifies it with that contour's full sector and connector sum. The finite bulk factor in (25) does not estimate the remaining boundary coefficient.

## Fixed-source canonical limit

The same gauge yields a simple source-by-source asymptotic that is unavailable before the thermal denominators are cancelled. Define the vacuum-normalized grand correction

\[
C_q(s)=
\det\!\left[I+s(I+sD_q)^{-1}D_q(R-I)\right].
\tag{32}
\]

For \(|s|<1\),

\[
\det(I+sA_q)=(-s;q)_\infty C_q(s),\qquad C_q(0)=1.
\tag{33}
\]

Fix \(0<\rho<1\). Equations (20) and (32) imply

\[
\sup_{|s|\le\rho}|C_q(s)|
\le M_\rho(Y)
:=\exp\!\left(\frac{\rho}{1-\rho}CY^2e^{CY}\right),
\tag{34}
\]

uniformly in the rank. Thus if \(C_q(s)=\sum_{k\ge0}b_{q,k}s^k\), then \(|b_{q,k}|\le M_\rho(Y)\rho^{-k}\).

The exact scalar coefficient is

\[
e_n(D_q)=[s^n](-s;q)_\infty
=\frac{q^{n(n-1)/2}}{(q;q)_n}.
\tag{35}
\]

Consequently, with the same \(q=q_N\) in numerator and denominator,

\[
\frac{e_{N-k}(D_q)}{e_N(D_q)}
=q^{-Nk+k(k+1)/2}
\prod_{j=N-k+1}^{N}(1-q^j).
\tag{36}
\]

Suppose \(5\mid N\). Among these \(k\) factors exactly \(\lceil k/5\rceil\) have \(5\mid j\), and each such factor is bounded by

\[
1-e^{-\delta j}\le\delta N=\frac{\beta}{N}.
\tag{37}
\]

Every other factor is at most \(2\), while
\(\left|q^{-Nk+k(k+1)/2}\right|\le e^{\beta k/N}\).
For a fixed constant \(L\), independent of \(k,N\), it follows that

\[
\left|\frac{e_{N-k}(D_q)}{e_N(D_q)}\right|
\le L^kN^{-\lceil k/5\rceil},
\qquad 1\le k\le N.
\tag{38}
\]

Group the coefficient convolution in blocks of five. For sufficiently large \(N\), (34) and (38) give

\[
\boxed{
\frac{[s^N]\det(I+sA_{q_N})}{e_N(D_{q_N})}
=1+O_\rho\!\left(\frac{M_\rho(Y)}{N}\right),
\qquad 5\mid N.
}
\tag{39}
\]

In particular the ratio tends to \(1\) for every realization for which \(Y<\infty\), hence almost surely when all regulators use the same Gaussian sequence. Convergence is uniform on every set \(Y\le L_0\) with fixed \(L_0\). No convergence of \(R_N\) is needed for this conclusion.

The scalar prefactor obtained by inserting (35) in (7) is

\[
I_1^{N-1}(1-q)^Ne^{-NG}(q;q)_N^{-1}.
\tag{40}
\]

Its logarithmic modulus is \(O(N\log N)\), hence it carries zero quadratic pressure. For any fixed cutoff \(Y\le L_0\), the expectation of the ratio in (39) converges to \(\mathbb P(Y\le L_0)\). Therefore a strictly positive quadratic rate for the complete physical index, if established, must be generated by the unbounded source tail. It cannot be deduced from a typical-source spectrum or a bounded-source perturbation of the scalar vacuum.

## Remaining signed estimate

The elementary majorant \(M_\rho(Y)\) in (34) is an exponential of \(Y^2e^{CY}\), so it cannot justify Gaussian averaging. The subsequent [boundary-localization result](finite-beta-thermal-boundary-localization-30.md) improves it to \(\exp(C_\rho Y^2)\), proves an all-rank canonical bound of the same form, and extends the convergence in (39) uniformly to \(Y\le c\log N\). In particular every source sequence \(Y_N=o(N)\) has nonpositive normalized quadratic limsup. The complete source tail is retained.

The constant in that quadratic bound has not been shown to lie below the physical Gaussian integrability threshold. Thus dominated convergence still cannot be applied, and the fixed-source limit does not imply a zero-pressure index. The genuinely unresolved regime is a source of size \(N\).

The extraction in (31) gives a concrete alternative: control the complete boundary coefficient under the finite complex measure (29), where the full determinant bulk has already been summed. Such a control must preserve cancellations between large source realizations. The positive full-source modulus witness from batch 29 continues to rule out recovering the target by an absolute complementary bound on the common contour.

[The Hall–Littlewood length-wall reduction](finite-beta-hall-length-wall-30.md) gives an exact partition form of this boundary coefficient, a uniform fifth-root wall asymptotic, and an actual signed one-row rare-field asymptotic. Every fixed partition-length sector has only \(O(N)\) logarithmic growth at source size \(N\); the open signed large-deviation problem requires growing partition length.

There is also a rigorous [signed boundary condition at source infinity](finite-beta-strong-source-boundary-30.md) for the complete coefficient with a bounded analytic tail. Its source parameter satisfies \(|g_N|/(N^3\log|g_N|)\to\infty\), far beyond the physical \(g=O(1)\) rare-field problem. It fixes the full Gaussian-cluster prefactor and proves noncancellation in that separate joint limit; it does not supply an asymptotic at the physical rare saddle.
