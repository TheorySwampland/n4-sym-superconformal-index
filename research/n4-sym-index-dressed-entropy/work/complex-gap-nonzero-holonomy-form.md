# Invariant Hermitian form at the nonzero short target

Date: 2026-10-22. The actual nonzero-target monodromy representation has a unique invariant Hermitian form up to real scale, namely \(i\Omega\) in the endpoint solution basis. It has signature \((1,1)\). Transporting this form to the differential-equation fiber gives endpoint finite parts involving \(\operatorname{Im}A\) and \(\operatorname{Im}D\). The outstanding Green-identity term instead involves \(\operatorname{Re}(A+D+2\varepsilon)\).

The constant matrix \(i\Omega\) in the differential-equation fiber does detect those real parts, but it is not parallel: its derivative reproduces the existing Green identity. Thus invariant holonomy and the displayed endpoint asymptotics supply no additional vanishing or sign condition for that term. This is an exact obstruction to this proposed argument, not an exclusion of the remaining targets. The derivation awaits independent review.

## Actual moving-cusp monodromy

Use the notation of [the nonzero short boundary form](complex-gap-nonzero-short-boundary-form.md). For \(\operatorname{Im}m>0\),

$$
Y'=\frac{V}{t(1-t)},\qquad
V'=\frac{hY}{t-m}.
\tag{1}
$$

Let \(f_0,f_1\) be the endpoint-analytic columns, normalized to \(e_1\) at zero and one, respectively. Put

$$
F=(f_0,f_1),\qquad
S=\det(f_1,f_0),\qquad
\det F=-S,\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

At the nonzero higher target,

$$
\varepsilon=R/C\in\{1,-1\},\qquad
S=\frac{\varepsilon i}{2\pi},\qquad
hC^2=-\frac1{4\pi^2},
\tag{2}
$$

and the moving-cusp column, normalized to \(e_2\) at \(t=m\), obeys

$$
f_m=\frac C S Fv,\qquad
v=\begin{pmatrix}1\\\varepsilon\end{pmatrix}.
\tag{3}
$$

All matrices below act on coefficients in the basis \(F\). The positive endpoint monodromies are

$$
M_0=\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},\qquad
M_1=\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix}.
\tag{4}
$$

At the moving cusp the residue is \(hE_{21}\). Since \(e_2e_2^{\mathsf T}\Omega=-E_{21}\), its rank-one monodromy formula in the differential-equation fiber is

$$
\mathcal M_m=I-2\pi i h f_m f_m^{\mathsf T}\Omega.
$$

Use \(F^{\mathsf T}\Omega F=-S\Omega\) and (3). The coefficient-space matrix is

$$
\begin{aligned}
M_m
&=I+\frac{2\pi i hC^2}{S}vv^{\mathsf T}\Omega\\
&=I-\varepsilon vv^{\mathsf T}\Omega
=\boxed{\begin{pmatrix}2&-\varepsilon\\\varepsilon&0\end{pmatrix}}.
\end{aligned}
\tag{5}
$$

Thus the moving-cusp sign follows from the actual residue and central amplitude. Each matrix in (4)–(5) is real with determinant one, and \(M_mv=v\).

## Unique invariant form

Let

$$
Q=\begin{pmatrix}a&z\\\bar z&d\end{pmatrix},\qquad a,d\in\mathbb R,
$$

be Hermitian. The equation \(M_0^*QM_0=Q\) forces

$$
a=0,\qquad \operatorname{Re}z=0.
$$

The equation \(M_1^*QM_1=Q\) then forces \(d=0\). Hence

$$
\boxed{Q=b\,i\Omega,\qquad b\in\mathbb R.}
\tag{6}
$$

Every real determinant-one matrix preserves \(\Omega\), so (5) imposes no further restriction. For \(b\ne0\), the form is nondegenerate with eigenvalues \(b,-b\). There is no positive-definite invariant form.

The three parabolic fixed directions \(e_1,e_2,v\) are null for this form. In particular the coefficient vector of \(f_m\) in (3) is null. Its normalization introduces no further Hermitian constraint beyond (2).

## Transported endpoint form

Choose the scale \(Q=i\Omega\). The corresponding form in the differential-equation fiber is

$$
G(t)=F(t)^{-*}(i\Omega)F(t)^{-1}.
\tag{7}
$$

For a solution \(f=Fc\), one has \(f^*Gf=c^*(i\Omega)c\). Thus \(G\) is the parallel indefinite form. It is not the constant matrix \(i\Omega\) in the \((Y,V)\) coordinates.

Let \(S=is\), where \(s=\varepsilon/(2\pi)\) is real and nonzero. The real-interval endpoint expansions are

$$
F(t)=
\begin{pmatrix}
1&A-S\log t\\
0&-S
\end{pmatrix}
+O(t\log t),\qquad t\downarrow0,
\tag{8}
$$

and

$$
F(t)=
\begin{pmatrix}
D-S\log(1-t)&1\\
S&0
\end{pmatrix}
+O((1-t)\log(1-t)),\qquad t\uparrow1.
\tag{9}
$$

Here \(A,D\) are precisely the finite parts in the boundary-form note. Substitution into (7) gives

$$
G(t)=
\begin{pmatrix}
0&-1/s\\
-1/s&2\log t/s-2\operatorname{Im}A/s^2
\end{pmatrix}
+o(1),\qquad t\downarrow0,
\tag{10}
$$

and

$$
G(t)=
\begin{pmatrix}
0&-1/s\\
-1/s&-2\log(1-t)/s+2\operatorname{Im}D/s^2
\end{pmatrix}
+o(1),\qquad t\uparrow1.
\tag{11}
$$

For example, the off-diagonal limit is \(-2\pi\varepsilon\), while the finite terms in \(G_{22}\) are \(-8\pi^2\operatorname{Im}A\) and \(8\pi^2\operatorname{Im}D\). The Frobenius remainders remain \(o(1)\) after the matrix inversions because powers of the endpoint distance dominate the resulting logarithms.

The invariant form therefore carries the imaginary finite parts in these endpoint expansions. Its logarithmic growth is compatible with parabolic monodromy and its indefinite signature. Neither invariance nor (10)–(11) supplies a condition on \(\operatorname{Re}(A+D+2\varepsilon)\).

## Constant physical current

Write the connection matrix of (1) along the real interval as

$$
\mathcal A(t)=
\begin{pmatrix}
0&1/[t(1-t)]\\
h/(t-m)&0
\end{pmatrix}.
$$

The first off-diagonal entry is real. Direct multiplication gives

$$
\boxed{
\mathcal A^*(i\Omega)+(i\Omega)\mathcal A
=\begin{pmatrix}
-2\operatorname{Im}[h/(t-m)]&0\\0&0
\end{pmatrix}.
}
\tag{12}
$$

Thus, for any solution, the constant-form current

$$
J_f(t)=f(t)^*(i\Omega)f(t)
=-2\operatorname{Im}(V\overline Y)
$$

satisfies

$$
J_f'(t)
=-2\operatorname{Im}\!\left(\frac h{t-m}\right)|Y(t)|^2.
\tag{13}
$$

This current has finite endpoint limits: the divergent logarithmic contributions to \(V\overline Y\) are real. It is (13), rather than constancy, that holds for the physical matrix \(i\Omega\).

For \(\Psi=f_0+\varepsilon f_1\), the endpoint data give

$$
J_\Psi(0)=\frac{1+\varepsilon\operatorname{Re}A}{\pi},\qquad
J_\Psi(1)=-\frac{1+\varepsilon\operatorname{Re}D}{\pi}.
\tag{14}
$$

Integration of (13) is therefore exactly

$$
\boxed{
\int_0^1
\operatorname{Im}\!\left(\frac h{t-m}\right)|Y_\Psi|^2\,dt
=\frac{\varepsilon}{2\pi}
\operatorname{Re}(A+D+2\varepsilon).
}
\tag{15}
$$

The normalization \(f_m=(C/S)\Psi\) and \(|C/S|^2=1/|h|\) recover the canonical moving-column identity with the additional factor \(1/|h|\). This is the previously identified finite boundary contribution, not an independent equation setting it to zero.

The null relation \(\Psi^*G\Psi=0\) uses the transported form (7); the current (14) uses the constant physical form. Keeping these distinct prevents an unwarranted cancellation of the real finite parts. Control of \(\operatorname{Re}(A+D+2\varepsilon)\) still requires additional information about the actual differential equation. No further target exclusion is claimed by the invariant-form calculation.
