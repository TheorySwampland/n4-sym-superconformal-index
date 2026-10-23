# Rank-two Pearson recurrence

Date: 2026-10-23. Batch 33. This note derives an exact four-term recurrence in Hermite source order from the complete rank-two weight. It retains the scalar normalization. Its coefficients are signed, so it does not prove coefficient positivity.

## Full weight

Use the full functional in [the Rahman reduction](ward-native-rank-two-rahman-moment-33.md). Put
\[
p=qu,\qquad s=q+u,\qquad y=z+z^{-1},\qquad
W(z)=\frac{(z,z^{-1},pz,p/z;h)_\infty}
{(qz,q/z,uz,u/z;h)_\infty}.
\]
The complete functional is a fixed scalar times \(\operatorname{CT}_z W(z)\); the scalar stays inside every moment below. Its Pearson quotient is
\[
\frac{W(hz)}{W(z)}=
\frac{(hz-1)(hz-p)(1-qz)(1-uz)}
{(1-z)(1-pz)(hz-q)(hz-u)}.
\tag{1}
\]
Define
\[
A(z)=\frac{(1-qz)(1-uz)(1-p/(hz))}{1-z}.
\]
Then
\[
W(hz)A(1/(hz))=W(z)A(z).
\tag{2}
\]
Consequently the symmetric difference operator
\[
\mathscr Df=A(z)(f(hz)-f(z))+
A(z^{-1})(f(z/h)-f(z))
\tag{3}
\]
satisfies \(\mathcal L(\mathscr Df)=0\). The identity follows first by shifting contours in a strict annulus with sufficiently small \(q,u\), and then by analytic continuation. For symmetric Laurent polynomials, the apparent pole at \(z=1\) cancels. The identity therefore also applies degreewise to the original formal functional.

## Folded Hermite action

Write
\[
P_k(y)=H_{2k}(w+w^{-1}),\qquad z=w^2,
\]
\[
e_k=h^{2k}(1+h),\qquad
\gamma_k=(1-h^{2k})(1-h^{2k-1}),\qquad \gamma_0=0.
\]
The folded recurrence is
\[
yP_k=P_{k+1}-e_kP_k+\gamma_kP_{k-1}.
\tag{4}
\]
Introduce
\[
D_jf=\frac{z^j(f(hz)-f(z))}{1-z}
+\frac{z^{-j}(f(z/h)-f(z))}{1-z^{-1}}.
\]
Two exact actions are
\[
D_0P_k=(h^{-k}-1)P_k,
\qquad
D_1P_k=(1-h^k)P_k+h^{-k}\gamma_kP_{k-1}.
\tag{5}
\]
These identities follow directly from
\[
P_k=\sum_{r=-k}^k {2k\brack k-r}_h z^r.
\]
For example, if \(c_r={2k\brack k-r}_h\) and \(a=h^k\), then
\[
\frac{c_{r-1}}{c_r}=
\frac{1-ah^r}{1-ah^{1-r}}.
\]
This proves the first identity in (5) coefficientwise. For the second, the coefficient of \(z^r\) in
\(zP_k(hz)-P_k(z/h)+a(1-z)P_k\) is
\[
c_r(1-ah^r)(h^{r-1}-h^{-r}),
\]
which equals the corresponding coefficient in
\(a^{-1}\gamma_k(1-z)P_{k-1}\).

The operator identities
\[
D_{-1}=yD_0-D_1,\qquad D_2=yD_1-D_0
\]
now give the useful decomposition
\[
\boxed{
\mathscr D=
\left(1-p+\frac ph(s-y)\right)D_0
+\left(py-s+\frac ph(1-p)\right)D_1.
}
\tag{6}
\]
Thus its action has only the four source orders \(k+1,k,k-1,k-2\). No coefficient of source order \(k+2\) remains.

## Four-term recurrence

Let
\[
m_k=\mathcal L(P_k)=(1-h)^kB_k,
\qquad a=h^k,\qquad \delta=1-a.
\]
Define
\[
J_k=p(1+h+h^2)a^3-hpa^2+
\bigl(hs+p^2-p(1+h)\bigr)a-h-ps,
\]
\[
K_k=hs+p^2+p\bigl((h+1+h^{-1})a^2-(h+1)a\bigr).
\tag{7}
\]
Combining (4)--(6) with \(\mathcal L(\mathscr DP_k)=0\) yields, for every \(k\ge1\),
\[
\boxed{
0=-p\delta(1-ha)m_{k+1}
-\delta J_km_k
-\gamma_kK_km_{k-1}
+ph\gamma_k\gamma_{k-1}m_{k-2}.
}
\tag{8}
\]
At \(k=1\), the final term is zero by \(\gamma_0=0\). All coefficients are polynomials after \(a=h^k\) is substituted; the apparent \(h^{-1}\) in (7) causes no negative power for \(k\ge1\).

The same recurrence for the normalized Hermite source is
\[
\begin{aligned}
0={}&-p\delta(1-ha)(1-h)B_{k+1}
-\delta J_kB_k\\
&-\frac{\gamma_k}{1-h}K_kB_{k-1}
+\frac{ph\gamma_k\gamma_{k-1}}{(1-h)^2}B_{k-2}.
\end{aligned}
\tag{9}
\]
The two displayed quotients are polynomials in \(h\). Equations (8)--(9) determine later source orders from the first two over the rational function field. Formal regularity on the axes still uses cancellation of the apparent \(p^{-1}\) when solving for the next order.

For an alternative compact normalization, put
\[
U_k=\frac{B_k}{A_k(h)},\qquad
A_k(h)=\frac{[2k]_h!}{[k]_h!}.
\]
Since \(A_k/A_{k-1}=(1+h^k)[2k-1]_h\), (8) is equivalent to
\[
\begin{aligned}
p(1-ha^2)(1-h^2a^2)U_{k+1}
={}&\Bigl[h(1-sa)+p\bigl(s+a(1+h)+ha^2-a^3(1+h+h^2)\bigr)-p^2a\Bigr]U_k\\
&+\Bigl[-hs-p^2+pa(1+h)-pa^2(1+h+h^2)/h\Bigr]U_{k-1}\\
&+p(h-a)U_{k-2}.
\end{aligned}
\tag{10}
\]
This additional normalization is only an algebraic convenience; positivity of \(U_k\) is not assumed.

## Sign and limiting structure

The next-order coefficient of \(m_{k-1}\) obtained from (8) contains
\[
-\frac{h(q+u)\gamma_k}{qu\,\delta(1-h^{k+1})}.
\]
It is a signed Laurent coefficient in the thermal variables, so (8) is not a positive transition rule. Even \(K_k\) itself is not coefficientwise positive: for every \(k\ge2\), its coefficient of \(p h^k\) is \(-1\). Thus neither direct induction in source order nor a declaration that each band is positive closes the conjecture.

On the rational face \(h=0\), (8) reduces for every \(k\ge1\) to
\[
m_{k+1}-s m_k+p m_{k-1}=0,
\qquad
m_{k+1}-q m_k=u(m_k-qm_{k-1}).
\tag{11}
\]
For fixed strict \(h\)-radius, the limiting characteristic polynomial as \(k\to\infty\) factors exactly:
\[
p\lambda^3-(h+ps)\lambda^2+(hs+p^2)\lambda-ph
=p(\lambda-q)(\lambda-u)(\lambda-h/p).
\tag{12}
\]
This algebraic factorization may help distinguish the physical solution from other solutions of the recurrence. It is not by itself a theorem about asymptotic branch amplitudes or a coefficientwise bound.

## Analytic source decay

The complete physical sequence satisfies a decay estimate independently of the signed recurrence.

**Proposition.** Fix \(0\le Q,H,U<1\). For every
\[
\max(Q,U)<\rho<1,
\]
there is a constant \(C=C(Q,H,U,\rho)\) such that
\[
\boxed{
\|m_k\|_{Q,H,U}
\le C(2k+1)\rho^k\qquad(k\ge1),
}
\tag{13}
\]
where
\[
\|f\|_{Q,H,U}:=
\sum_{a,b,c\ge0}|[q^ah^bu^c]f|Q^aH^bU^c
\]
is the joint absolute Taylor norm. In particular, at every fixed strict complex parameter triple,
\[
\limsup_{k\to\infty}|m_k(q,h,u)|^{1/k}
\le\max(|q|,|u|).
\tag{14}
\]

**Proof.** Relative to the normalized continuous Hermite measure \(\mu_h\), the full functional is
\[
\mathcal L(P)=\int P(w+w^{-1})g(w)\,d\mu_h(w),
\]
\[
g(w)=D(q,u;h)\,
\frac{(quw^2,qu/w^2;h)_\infty}
{(qw^2,q/w^2,uw^2,u/w^2;h)_\infty},
\tag{15}
\]
with the complete scalar \(D\) defined in the Rahman note. Choose
\[
1<R<\frac1{\sqrt{\max(Q,U)}}
\]
(the upper bound is absent if \(Q=U=0\)). On the closed parameter polydisk and the annulus
\(R^{-1}\le|w|\le R\), all denominator factors in (15) stay nonzero, the products converge uniformly, and \(g\) has a uniform bound \(M_R\). It is even in \(w\) and invariant under \(w\mapsto w^{-1}\).

Its symmetric Laurent truncation through powers \(w^{\pm(2k-2)}\) is a polynomial in \(x=w+w^{-1}\) of degree at most \(2k-2\). Call it \(g_{<2k}\). Cauchy's Laurent coefficient bounds give
\[
\sup_{|w|=1}|g(w)-g_{<2k}(w)|
\le\frac{2M_R R^{-2k}}{1-R^{-2}}.
\tag{16}
\]
Bilinear Hermite orthogonality annihilates \(g_{<2k}\). This orthogonality holds for complex \(|h|<1\) by analytic continuation from the real interval; no conjugation of the polynomial coefficients is used.

For \(|h|\le H\), the Gaussian-binomial formula supplies the uniform bound
\[
\left|{2k\brack j}_h\right|
\le \frac{(-H;H)_\infty}{(H;H)_\infty^2},
\qquad
\sup_{|w|=1}|H_{2k}(w+w^{-1})|
\le C_H(2k+1).
\tag{17}
\]
The complex measure \(\mu_h\) also has uniformly bounded total variation on this disk: its unit-circle density is an absolutely convergent product, bounded by a constant depending only on \(H\). Integrating the product of (16) and (17) therefore yields
\[
\sup_{|q|\le Q,\,|h|\le H,\,|u|\le U}|m_k|
\le C_{Q,H,U,R}(2k+1)R^{-2k}.
\tag{18}
\]
Taking the radius limit at fixed parameters proves (14).

For (13), choose larger radii
\[
Q<Q_+<\rho,\qquad U<U_+<\rho,\qquad H<H_+<1,
\]
and then choose \(R\) with
\[
\max(Q_+,U_+)<R^{-2}<\rho.
\]
Apply (18) on the larger polydisk and use multivariable Cauchy bounds. Summing the resulting geometric coefficient bounds multiplies the supremum estimate only by
\[
\frac1{(1-Q/Q_+)(1-H/H_+)(1-U/U_+)}.
\]
This proves (13). The argument includes zero target radii by choosing positive larger radii.

The compact normalization in (10) obeys the same decay rate, since
\[
U_k=m_k\frac{(h;h)_k}{(h;h)_{2k}}
=\frac{m_k}{(h^{k+1};h)_k}
\]
and the additional factor has Taylor norm bounded uniformly in \(k\) by \((H;H)_\infty^{-1}\). For \(B_k=(1-h)^{-k}m_k\), the corresponding immediate estimate is
\[
\|B_k\|_{Q,H,U}\le C(2k+1)
\left(\frac{\rho}{1-H}\right)^k.
\tag{19}
\]

The rate bound (14) excludes a genuine dominant asymptotic component with rate \(h/(qu)\) wherever
\(|h/(qu)|>\max(|q|,|u|)\). It does not assume or establish a three-branch asymptotic expansion of the recurrence, and it does not prove nonnegative Taylor coefficients. Its content is a direct bound on the complete physical moments and their joint Taylor norm.

## Scope

The exact advances are a recurrence of fixed bandwidth for every Hermite source order and an independent strict-radius decay theorem for the complete source moments and their absolute Taylor norms. The signed recurrence locates the cancellation that a positive comparison argument must handle. Full rank-two Hermite positivity, the generic normalized packet conjecture, and an all-rank fixed-radius estimate remain open here.
