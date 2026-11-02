# A thermal purity-gap range obstruction

The actual hyperbolic boundary profiles in the harmonic collar problem lie outside the square-root range of the **full local thermal purity gap**. The proof first treats the direct position-covariance crossmap and then uses the pure thermofield-double Gaussian purification to incorporate the global thermal contribution. Both arguments include the natural finite-energy completion of complement sources.

The result excludes the half-power endpoint. It does **not** exclude smaller positive fractional powers, which are the relevant remaining possibility in [local-purity-boundary-range.md](local-purity-boundary-range.md).

## Covariance crossmap

Use the geometry $I=(-R,R)\Subset J=(-L,L)$, with $m,\beta>0$. Let $C=J\setminus\overline I$, and let

\[
h=\sqrt{-\partial_x^2+m^2}_D,
\qquad
X=\frac1{2h}\coth\frac{\beta h}{2},
\tag{1}
\]

where the subscript denotes Dirichlet conditions at $\pm L$. Write $X_A,X_C,X_{AC}$ for its spatial blocks on $L^2(I)\oplus L^2(C)$.

Positivity of the covariance gives the bounded contraction

\[
B=X_A^{-1/2}X_{AC}X_C^{-1/2}:L^2(C)\longrightarrow L^2(I),
\qquad \|B\|\leq1,
\tag{2}
\]

where unbounded factors are interpreted by their natural closures. Equivalently, for an exterior source $g\in L^2(C)$, the map initially acts as

\[
B(X_C^{1/2}g)=X_A^{-1/2}X_{AC}g.
\tag{3}
\]

The right side is bounded by $\|X_C^{1/2}g\|$. Thus (3) extends to the completion of the exterior sources in their covariance norm. Since $X_C$ is injective, its square-root range is dense and this completion is identified with $L^2(C)$.

For

\[
\nu_n=\frac{2\pi n}{\beta},\qquad
\kappa_n=\sqrt{m^2+\nu_n^2},\qquad n\in\mathbb Z,
\]

take any nonzero profile

\[
f(x)=a\cosh(\kappa_nx)+b\sinh(\kappa_nx),\qquad x\in I.
\tag{4}
\]

The cutoff extension estimate in [harmonic-boundary-resolvent.md, equation (7)](harmonic-boundary-resolvent.md) proves $f\in\operatorname{Dom}X_A^{-1/2}$. Set $v_f=X_A^{-1/2}f$.

**Proposition.** For every nonzero profile (4),

\[
\boxed{
v_f\notin\operatorname{Ran}B
=\operatorname{Ran}(BB^*)^{1/2}.
}
\tag{5}
\]

## Euclidean strip representation

Put $b_\beta=\beta/2$. For an ordinary exterior source $g$, extended by zero to $I$, define on the strip $J\times(0,b_\beta)$

\[
U_g(x,\tau)
=\left[
\frac{\cosh((b_\beta-\tau)h)}{2h\sinh(b_\beta h)}g
\right](x).
\tag{6}
\]

This function satisfies

\[
(-\partial_x^2-\partial_\tau^2+m^2)U_g=0,
\quad U_g(\pm L,\tau)=0,
\quad \partial_\tau U_g(x,b_\beta)=0,
\tag{7}
\]

and its lower boundary data are

\[
U_g(x,0)=Xg(x),\qquad
-\partial_\tau U_g(x,0)=\frac12g(x).
\tag{8}
\]

The factor $1/2$ in (8) matches the covariance convention (1). In particular, the lower Neumann datum is zero on $I$. Integration by parts gives the positive energy identity

\[
\mathcal E(U_g):=
\int_0^{b_\beta}\!d\tau\int_J\!dx\,
\left(|\partial_xU_g|^2+|\partial_\tau U_g|^2+m^2|U_g|^2\right)
=\frac12\langle g,X_Cg\rangle.
\tag{9}
\]

These formulas pass to the completed source space in (3). Indeed, if $X_C^{1/2}g_j$ is Cauchy, (9) makes $U_{g_j}$ Cauchy in the strip energy norm. Since $m>0$, this controls its $H^1$ norm. The limit retains the zero side traces, the weak Neumann condition at the top, and the weak zero Neumann datum on the open inner part of the bottom. The latter follows by testing against functions whose bottom trace is compactly supported inside $I$. No $L^2$ representative of the completed source is required.

If $B(X_C^{1/2}g_j)\to v_f$, the inner bottom values satisfy

\[
X_{AC}g_j\longrightarrow f
\quad\text{in }L^2(I),
\]

because multiplication by the bounded operator $X_A^{1/2}$ converts (3) to this convergence. Thus a hypothetical range representation in (5) produces a finite-energy solution $U$ with

\[
U(x,0)=f(x),\qquad \partial_\tau U(x,0)=0,
\qquad x\in I.
\tag{10}
\]

## Cauchy uniqueness and the outer wall

Reflect the weak solution evenly across the bottom on any smaller open interval inside $I$. The homogeneous Neumann datum in (10) makes the reflection a weak solution of the same constant-coefficient elliptic equation. Interior regularity makes it real analytic there.

The analytic solution with the Cauchy data (10) is

\[
U_f(x,\tau)=f(x)\cos(\nu_n\tau).
\tag{11}
\]

It solves the field equation because $f''=\kappa_n^2f$ and $\kappa_n^2=m^2+\nu_n^2$. Its normal derivative vanishes at the top as well, since $\nu_n b_\beta=\pi n$. Analytic Cauchy uniqueness first identifies $U=U_f$ near the inner bottom, and unique continuation then identifies them throughout the connected strip.

The side Dirichlet condition would therefore require $f(L)=f(-L)=0$. For (4) these two equations have determinant $-2\cosh(\kappa_nL)\sinh(\kappa_nL)\ne0$, since $m>0$. They force $a=b=0$, contrary to the hypothesis. This proves (5), including the completed-source case.

## The full thermal gap through purification

The direct crossmap (2) is only one contribution at finite temperature. To include thermal mixing, introduce a second copy of $J$ and the pure Gaussian covariance

\[
\mathbb X=
\begin{pmatrix}X&Z\\Z&X\end{pmatrix},
\qquad
Z=\frac1{2h}\operatorname{csch}(b_\beta h),
\qquad
\mathbb P=\frac14\mathbb X^{-1}.
\tag{12}
\]

The first-copy diagonal block of $\mathbb P$ is $P=\frac h2\coth(b_\beta h)$, so the first copy has exactly the original thermal covariance. For example, diagonalizing the copy index gives $X+Z=(2h)^{-1}\coth(b_\beta h/2)$ and $X-Z=(2h)^{-1}\tanh(b_\beta h/2)$, which verifies the stated momentum block and purity.

Retain $A=I$ on the first copy. Its complement is

\[
\mathcal K=L^2(C)\oplus L^2(J),
\]

consisting of the first-copy collar and the entire second copy. The closed-form Schur identity for this pure covariance gives

\[
X_A-\frac14P_A^{-1}
=\mathbb X_{A\mathcal K}\mathbb X_{\mathcal K}^{-1}
\mathbb X_{\mathcal K A}.
\tag{13}
\]

This identity can equivalently be obtained by minimizing the covariance quadratic form over the completed complement-source space; taking the inverse on the retained block gives the compression of $\mathbb X^{-1}=4\mathbb P$. Thus (13) is a form identity, not a multiplication of unrestricted unbounded inverse operators.

Define the normalized position component of the full local purity gap and its crossmap by

\[
G_\phi=I-\frac14X_A^{-1/2}P_A^{-1}X_A^{-1/2},
\qquad
\mathbb B=X_A^{-1/2}\mathbb X_{A\mathcal K}
\mathbb X_{\mathcal K}^{-1/2}.
\]

Then

\[
\boxed{G_\phi=\mathbb B\mathbb B^*,\qquad
\operatorname{Ran}G_\phi^{1/2}=\operatorname{Ran}\mathbb B.}
\tag{14}
\]

In the reference covariance metric, the self-adjoint symplectic polarizer has off-diagonal blocks $iX_A^{-1/2}P_A^{-1/2}/2$ and its adjoint. Therefore $G_\phi$ is precisely the position block of $I-d_\sigma^2$.

The complement-source argument has the same energy realization as before. For a bottom source $g_B$ supported in $C$ and an arbitrary top source $g_T$ on $J$, put

\[
U_{g_B,g_T}(\tau)=
\frac{\cosh((b_\beta-\tau)h)g_B+\cosh(\tau h)g_T}
{2h\sinh(b_\beta h)}.
\tag{15}
\]

Its two boundary values are

\[
U(0)=Xg_B+Zg_T,\qquad
U(b_\beta)=Zg_B+Xg_T,
\]

and its outward normal derivatives are $g_B/2$ at the bottom and $g_T/2$ at the top. In particular, the top source contributes zero normal derivative at the bottom. The exact energy identity is

\[
\mathcal E(U_{g_B,g_T})
=\frac12
\left\langle
\binom{g_B}{g_T},\mathbb X\binom{g_B}{g_T}
\right\rangle
=\frac12\langle g_{\mathcal K},\mathbb X_{\mathcal K}g_{\mathcal K}\rangle.
\tag{16}
\]

Consequently every completed complement source produces an $H^1$ strip solution with zero side traces and weak zero Neumann datum on the inner bottom. The proof of completeness and convergence is exactly (9)–(10), now with (16) as its positive norm. The top Neumann datum may be arbitrary and need not have an ordinary $L^2$ representative.

If $v_f\in\operatorname{Ran}\mathbb B$, this solution has bottom Cauchy data (10). The uniqueness argument again forces $U=f(x)\cos(\nu_n\tau)$ throughout the strip. It contradicts the side Dirichlet traces for every nonzero profile (4), independently of the permitted top source. Hence

\[
\boxed{
X_A^{-1/2}f\notin\operatorname{Ran}G_\phi^{1/2}
\quad\text{for every nonzero profile in (4).}
}
\tag{17}
\]

The purification is used only to identify the exact local gap and its finite-energy source range. No finite-dimensional purification or lattice-limit approximation is assumed.

## Consequence and limit

The direct positive Schur contribution $S=BB^*$ still obeys

\[
G_\phi\geq S,
\tag{18}
\]

but (17) now includes the additional thermal contribution through the exact purification.

Douglas factorization and (17) imply that no finite constant $K$ satisfies

\[
|v_f\rangle\langle v_f|\leq K G_\phi.
\tag{19}
\]

for an actual nonzero boundary profile. The positive relative position correction contains such a rank-one term already at the zero Matsubara frequency. Consequently it cannot be dominated by a constant times the full local position purity gap, even though its ordinary relative covariance trace is finite.

This is an endpoint obstruction for the actual massive finite-temperature collar geometry. It does not settle whether $v_f\in\operatorname{Ran}G_\phi^\alpha$ for $0<\alpha<1/2$. Those larger fractional ranges may still admit precisely the smaller powers needed at orders near one. Quantitative fractional-range control remains the open part of the intended Rényi argument. The derivation is new work in the unit and remains subject to independent mathematical review.
