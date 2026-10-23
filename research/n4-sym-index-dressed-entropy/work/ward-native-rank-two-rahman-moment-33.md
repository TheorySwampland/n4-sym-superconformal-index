# Rank-two Rahman moment

Date: 2026-10-23. Batch 33. This note records an exact Nassrallah--Rahman representation of the complete rank-two Hermite functional. Every normalization factor is retained. The identities below are analytical reductions, not a proof of joint coefficient positivity. No finite coefficient box or third-thermal-degree calculation is used.

## Conventions

All unlabelled shifted factorials have base \(h\). Set
\[
D(q,u;h)=\frac{(qu;h)_\infty^2}{(q;h)_\infty^2(u;h)_\infty^2},
\qquad
C(q,u;h)=\frac{(q^2u^2;h)_\infty}{(q^2;h)_\infty(u^2;h)_\infty}.
\]
With \(z=w^2\), \(x=w+w^{-1}\), and the full functional from [the Hermite reduction](ward-native-rank-two-hermite-reduction-32.md), direct cancellation of the three Mehler kernels gives
\[
\mathcal L(P)=D\frac{(h;h)_\infty}{2}
\operatorname{CT}_z
P\,\frac{(z,z^{-1},quz,qu/z;h)_\infty}
{(qz,q/z,uz,u/z;h)_\infty}.
\tag{1}
\]
This rewriting already includes \(C\): the squared-parameter factors from the Mehler kernels cancel against it. It does not remove a central scalar from the original functional. Only even polynomials in \(x\), equivalently polynomials in \(y=z+z^{-1}\), are used.

The convention for \({}_{r+1}\phi_r\) includes the usual \((h;h)_n\) in its denominator and no additional sign or Gaussian power. These identities can first be read for \(0<h<1\) and small \(q,u\), then continued analytically. Expressions containing negative powers of \(h,q,u\) are to be read as complete grouped identities, not as positive formal summands.

## Nassrallah--Rahman embedding

The elementary product identity
\[
(z^2;h)_\infty=(z,-z,\sqrt h z,-\sqrt h z;h)_\infty
\]
turns the weight in (1) into an Askey--Wilson numerator with five denominator parameters
\[
\boldsymbol a=(q,u,-1,\sqrt h,-\sqrt h),
\qquad \lambda=qu,
\qquad \prod_i a_i=hqu.
\tag{2}
\]
The parameter \(-1\) is obtained by a radial limit from the standard strict-radius domain. The zero in the Askey--Wilson numerator cancels the endpoint denominator factor, so the resulting original weight is regular there.

Use the symmetric Nassrallah--Rahman integral in [Cohl and Costas-Santos, equation (28)](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932468):
\[
\begin{aligned}
&\int_0^\pi
\frac{(z^2,z^{-2},\lambda z,\lambda/z;h)_\infty}
{\prod_{i=1}^5(a_i z,a_i/z;h)_\infty}\,d\theta\\
&\quad=\frac{2\pi(\lambda a_1,\ldots,\lambda a_5,
\prod_i a_i/\lambda;h)_\infty}
{(h,\{a_i a_j\}_{i<j},\lambda^2;h)_\infty}
{}_8W_7\!\left(\frac{\lambda^2}{h};
\frac\lambda{a_1},\ldots,\frac\lambda{a_5};h,
\frac{\prod_i a_i}{\lambda}\right),
\qquad z=e^{i\theta}.
\end{aligned}
\tag{3}
\]
At (2), the last two upper parameters are \(\pm qu/\sqrt h\), the square roots of the leading parameter \(q^2u^2/h\). Their ratio cancels the very-well-poised factor. The remaining parameter \(-qu\) cancels its denominator partner. Therefore the \({}_8W_7\) reduces to a \({}_3\phi_2\).

Define
\[
\mathcal P(q,h,u)=
\frac{(h,q^2u,qu^2;h)_\infty}
{(q,u,q^2,u^2;h)_\infty}.
\tag{4}
\]
The complete vacuum is
\[
\boxed{
\mathcal L(1)=\mathcal P\,
{}_3\phi_2\!\left(\begin{matrix}q^2u^2/h,q,u\\q^2u,qu^2\end{matrix};h,h\right).
}
\tag{5}
\]
For clarity about normalization, the product prefactor in (3), before multiplication by \(D(h;h)_\infty\), simplifies to
\[
\frac{(q^2u,qu^2,q,u;h)_\infty}
{(qu;h)_\infty^2(q^2,u^2;h)_\infty}.
\]
Since the symmetric constant term equals \(\pi^{-1}\) times the integral on \([0,\pi]\), the factor \(1/2\) in (1) cancels the \(2\pi\) in (3), giving exactly (4).

The transformation [DLMF 17.9.7](https://dlmf.nist.gov/17.9.E7), with its distinguished parameter chosen as the thermal variable \(q\), gives a second exact form:
\[
\boxed{
\mathcal L(1)=\frac{C(q,u;h)}{1-u}
{}_3\phi_2\!\left(\begin{matrix}qu,u^2,h\\hu,q^2u^2\end{matrix};h,q\right)
=\frac{C(q,u;h)}{1-u}
\sum_{n\ge0}\frac{(qu,u^2;h)_n}{(hu,q^2u^2;h)_n}q^n.
}
\tag{6}
\]
Exchanging \(q,u\) gives its symmetric counterpart. Formula (6) retains \(C\) explicitly, but its individual summands are not coefficientwise positive because \((qu;h)_n\) is signed.

## Shifted polynomial moment

Set
\[
T_j=\mathcal L\bigl((-z,-z^{-1};h)_j\bigr),\qquad j\ge0.
\]
Insertion of this finite product shifts the third denominator parameter in (2) from \(-1\) to \(-h^j\). The other parameters and \(\lambda=qu\) remain fixed. Thus the argument of the Rahman series changes to \(h^{j+1}\). The square-root pair still cancels the very-well-poised factor, but the remaining parameters \(-quh^{-j}\) and \(-quh^j\) no longer cancel. The result is
\[
\boxed{
\begin{aligned}
T_j={}&\mathcal P\,
\frac{(-q,-u;h)_j(h;h^2)_j}
{(-qu;h)_j(h;h)_j}\\
&\times{}_4\phi_3\!\left(
\begin{matrix}q^2u^2/h,q,u,-quh^{-j}\\q^2u,qu^2,-quh^j\end{matrix};h,h^{j+1}
\right).
\end{aligned}}
\tag{7}
\]
The finite prefactor can be checked directly at the product level. Relative to \(j=0\), the numerator factors from (3) supply \(1/[(-qu;h)_j(h;h)_j]\); the shifted denominator pairs supply \((-q,-u;h)_j(h;h^2)_j\).

At \(q=u=0\), Euler's identity gives
\[
{}_4\phi_3(0,0,0,0;0,0,0;h,h^{j+1})
=\frac1{(h^{j+1};h)_\infty},
\]
so (7) becomes the exact Hermite-measure moment
\[
T_j\big|_{q=u=0}=(h;h^2)_j.
\tag{8}
\]
This verifies the scalar and finite-factor normalization analytically for every \(j\).

## Hermite moment

The quadratic identification with continuous dual \(h\)-Hahn polynomials is
\[
H_{2k}(w+w^{-1})=
(-1)^k(h;h^2)_k
\sum_{j=0}^k
\frac{(h^{-k};h)_j h^j(-z,-z^{-1};h)_j}
{(h;h)_j(h;h^2)_j}.
\tag{9}
\]
This follows from the Askey--Wilson representation [DLMF 18.28.1_5](https://dlmf.nist.gov/18.28.E1_5) with parameters \((-1,\sqrt h,-\sqrt h,0)\), using \(y=z+z^{-1}\). Equivalently, both sides satisfy the folded continuous-Hermite recurrence and have the same leading coefficient. In particular \(H_2=y+1+h\).

Consequently, for \(B_k=\mathcal L(H_{2k})/(1-h)^k\),
\[
\boxed{
\begin{aligned}
B_k={}&\mathcal P\,
\frac{(-1)^k(h;h^2)_k}{(1-h)^k}
\sum_{j=0}^k
\frac{(h^{-k},-q,-u;h)_j h^j}
{(h;h)_j^2(-qu;h)_j}\\
&\times{}_4\phi_3\!\left(
\begin{matrix}q^2u^2/h,q,u,-quh^{-j}\\q^2u,qu^2,-quh^j\end{matrix};h,h^{j+1}
\right).
\end{aligned}}
\tag{10}
\]
This is a finite sum of explicit basic hypergeometric series, valid for every source order \(k\).

## Interchanged finite sum

The exact identity
\[
\frac{(a h^{-j};h)_n}{(a;h)_n}
=h^{-jn}\frac{(h/a;h)_j}{(h^{1-n}/a;h)_j}
\]
and \((a h^j;h)_n=(a;h)_n(a h^n;h)_j/(a;h)_j\) permit interchanging the finite \(j\)-sum with the Rahman summation index. Formula (10) becomes
\[
B_k=\mathcal P\,
\frac{(-1)^k(h;h^2)_k}{(1-h)^k}
\sum_{n\ge0}\frac{(q^2u^2/h,q,u;h)_n h^n}
{(h,q^2u,qu^2;h)_n}\,V_k(n),
\tag{11}
\]
where
\[
\boxed{
V_k(n)={}_4\phi_3\!\left(
\begin{matrix}h^{-k},-q,-u,-h/(qu)\\h,-h^{1-n}/(qu),-quh^n\end{matrix};h,h
\right).
}
\tag{12}
\]
For generic independent parameters this terminating \({}_4\phi_3\) is not balanced, so the usual balanced Sears transformation cannot be invoked directly. Equations (10)--(12) exhibit the remaining signed finite transform explicitly.

## Scope

The complete functional has an exact Rahman representation, an explicit vacuum \({}_3\phi_2\), and all-order Hermite moments given by (10) or (11). The central factor is preserved. The negative or reciprocal parameters in these formulas prevent an immediate coefficientwise interpretation. Real nonnegativity of the weight, or positive-real summands after a transformation, would not by itself prove nonnegative Taylor coefficients in \(q,h,u\). No positivity theorem for the full \(B_k\), for a different native polynomial basis, or for the generic normalized packet is asserted here.
