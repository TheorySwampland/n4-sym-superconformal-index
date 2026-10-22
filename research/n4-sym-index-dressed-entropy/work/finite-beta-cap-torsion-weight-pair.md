# Exact signed pairing of the cap torsion weights

Date: 2026-10-22. The two negative torsion denominators are uniformly of order \(K\) at the actual regulator. More strongly, their source-independent residue weights have an exact signed sum equal to minus the positive torsion weight. Their individual ratios to that weight are explicit theta expressions in the extra root of the original lift factor; all flavor-denominator corrections cancel from these ratios. This gives a precise signed interface for the two half-grid orbit sums. These deductions await independent review.

The exact period and residue convention are those of [the midpoint period reduction](finite-beta-binary-grid-period-reduction.md). The companion [negative torsion bound](finite-beta-negative-torsion-bound.md) estimates the complete gamma source on the negative row. This note proves the denominator and weight statements and does not repeat that source estimate.

## Dual coordinate

Keep the full physical \(W,R\), \(\delta=\beta/N^2\), \(K=N-1\), \(L=-\beta-i\pi/5\), and \(\rho=e^{L/K}\). Set

$$
\nu=\frac{\sqrt{15}}4,\qquad
\epsilon=e^{-2\pi\nu}<0.003,\qquad
\tau=-\frac14+5i\nu,\qquad
q=e^{2\pi i\tau}=-i\epsilon^5.
\tag{1}
$$

The physical logarithmic period is \(T=2\pi i/L=-\tau-4\). Use \(\sqrt q=e^{\pi i\tau}\), and the compatible branch \(\sqrt{q^K}=(\sqrt q)^K\). With \(w=p/v\), define

$$
a=\frac{\log w}{L}\pmod{\mathbb Z},\qquad
\mathfrak a=e^{2\pi ia}
=-\epsilon^{2-\delta/(4\beta)}
e^{5\pi i\delta/(8\beta)}.
\tag{2}
$$

The exact degree-three transport in this coordinate is

$$
R(p^u)=
\frac{\theta(\mathfrak a^2 Z;q)\theta(Z/\mathfrak a;q)^2}
{\theta(Z/\mathfrak a^2;q)\theta(\mathfrak a Z;q)^2},
\qquad Z=e^{2\pi iu}.
\tag{3}
$$

Equality follows from its elliptic divisor and the value \(R(1)=-1\). This is the original full multiplier, not a first-mode replacement.

Write \(A_K(z)\) for the midpoint norm multiplier in the period-reduction note. Put

$$
Q=q^K,\qquad B=\mathfrak a^K,\qquad Y=-e^{2\pi iKu}.
\tag{4}
$$

Theta multiplication gives

$$
A_K(p^u)=
\frac{\theta(B^2Y;Q)\theta(Y/B;Q)^2}
{\theta(Y/B^2;Q)\theta(BY;Q)^2}.
\tag{5}
$$

The negative torsions are

$$
z_+=-1,\quad u_+=T/2,\qquad
z_-=-\sqrt\rho,\quad u_-=T/2+1/(2K).
\tag{6}
$$

If \(\sigma=+1\) or \(-1\), respectively, their \(Y\)-coordinate is equivalent modulo \(Q\) to \(-\sigma\sqrt Q\).

## Uniform denominator

Define

$$
c=\frac{\mathfrak a^2}{\sqrt q},\qquad
d=\frac{\sqrt q}{\mathfrak a},\qquad
c_K=c^K,\qquad d_K=d^K.
\tag{7}
$$

Theta inversion and quasiperiodicity give the exact row identity

$$
\frac{\theta(B^2\sqrt Q\,s;Q)\theta(\sqrt Q\,s/B;Q)^2}
{\theta(\sqrt Q\,s/B^2;Q)\theta(B\sqrt Q\,s;Q)^2}
=s^{-2}
\frac{\theta(c_Ks;Q)\theta(d_Ks;Q)^2}
{\theta(c_K/s;Q)\theta(d_K/s;Q)^2}.
\tag{8}
$$

Let \(E_Q(x)=x\theta'(x;Q)/\theta(x;Q)\). Differentiating (8) at \(s=-\sigma\), where \(A_K=1\), yields

$$
\boxed{
\partial_u A_K(p^{u_\sigma})
=-4\pi iK
\left[1-E_Q(-\sigma c_K)-2E_Q(-\sigma d_K)\right].}
\tag{9}
$$

For \(0<\delta\le\beta/100\),

$$
|c|=\epsilon^{3/2-\delta/(2\beta)}<0.0002,
\qquad |d|=\epsilon^{1/2+\delta/(4\beta)}<0.055.
\tag{10}
$$

The theta product implies \(E_Q(x)=O(|x|+|Q/x|)\) for the arguments in (9). Both ratios \(Q/c_K\) and \(Q/d_K\) are smaller than the displayed dominant scale. Hence, uniformly along the actual regulator sequence,

$$
\boxed{
\partial_u A_K(p^{u_\sigma})
=-4\pi iK[1+O(\epsilon^{K/2})].}
\tag{11}
$$

In particular, both derivatives have the same leading complex phase and modulus at least \(2\pi K\) for sufficiently large \(N\). Passing to the logarithmic derivative \(\dot A_K=z\partial_zA_K\) divides (11) by \(L\). There is no exponential denominator amplification at either negative torsion.

## Exact weight ratio

Keep \(F,P,H=FP\) from the midpoint period reduction. Define the three weights

$$
\alpha_0=\frac{P(1)}{\dot A_K(1)},\qquad
\alpha_\sigma=\frac{P(z_\sigma)}{\dot A_K(z_\sigma)}.
\tag{12}
$$

These are residues of the elliptic logarithmic form \(P(z)/(A_K(z)-1)\,dz/z\). The source-clearing identity proves that it has only the three torsion poles on \(\mathbb C^*/\rho^{\mathbb Z}\). Therefore

$$
\boxed{\alpha_0+\alpha_++\alpha_-=0.}
\tag{13}
$$

This relation is exact at finite \(K,N\). It is not obtained by subtracting two leading asymptotic formulas.

Let \(\mathfrak b=e^{2\pi i\zeta}\) be either extra root of \(1+R(p^u)\), chosen with \(0<\operatorname{Im}\zeta<\operatorname{Im}\tau\), as in [the elliptic root note](finite-beta-one-lift-elliptic-root.md). Put

$$
D=\mathfrak b^K,\qquad E=\frac D{\sqrt Q}
=\left(\frac{\mathfrak b}{\sqrt q}\right)^K.
\tag{14}
$$

The two choices of extra root replace \(E\) by \(E^{-1}\) and give the same formulas below. The exact dual theta factorization of \(P\), followed by the cleared formula for \(A_K-1\), gives

$$
\boxed{
\frac{\alpha_\sigma}{\alpha_0}
=-\frac{\sigma}{E}
\frac{\theta(-\sigma\sqrt Q;Q)^2\theta(-\sigma E;Q)^2}
{\theta(-1;Q)^2\theta(-D;Q)^2}.}
\tag{15}
$$

In particular, the flavor parameter \(B=\mathfrak a^K\) has canceled entirely from the ratio except through the actual extra root. To see the cancellation directly, write the elliptic quotient in the \(Y\)-coordinate as a constant times

$$
\frac{\theta(Y;Q)^2\theta(DY;Q)\theta(Y/D;Q)}
{Y\theta(Y^2;Q)}.
\tag{16}
$$

Its logarithmic residue at a nontrivial two-torsion point \(Y_*\) is that constant times

$$
\frac{\theta(Y_*;Q)^2\theta(DY_*;Q)\theta(Y_*/D;Q)}
{2Y_*^3\theta'(Y_*^2;Q)}.
\tag{17}
$$

Take the ratio of (17) at \(Y_*=-\sigma\sqrt Q\) and \(Y_*=-1\), and use \(\theta'(Q;Q)=-\theta'(1;Q)/Q\). This proves (15), including its sign.

## Uniform control of the extra root

No numerical root enclosure is needed for a useful uniform estimate. At the original nome \(q\), (8) with \(K=1\) says

$$
R\big|_{Z=\sqrt q\,s}
=s^{-2}\frac{\theta(cs;q)\theta(ds;q)^2}
{\theta(c/s;q)\theta(d/s;q)^2}.
\tag{18}
$$

For the four theta arguments on either circle \(|s|=4/5,5/4\), the non-leading product differs from one by less than \(10^{-6}\), using (10) and \(|q|<0.003^5\). Bounding their leading factors \(1-x\) gives

$$
|R|<0.81\quad (|s|=5/4),\qquad
|R|>1.24\quad (|s|=4/5).
\tag{19}
$$

There is no pole of (18) in this annulus. On its outer boundary \(1+R\) has winding zero. On its inner boundary it has the winding of \(R\), namely \(-2\), since the four theta factors are close to one and the prefactor is \(s^{-2}\). The argument principle therefore places exactly two zeros in the annulus. They are the two extra roots; the known root \(Z=1\) is outside it. Thus

$$
\boxed{
\frac45<\left|\frac{\mathfrak b}{\sqrt q}\right|<\frac54,
\qquad |E|+|E|^{-1}\le2(5/4)^K.}
\tag{20}
$$

Expanding the remaining theta products in (15) now gives a uniform absolute estimate

$$
\boxed{
\frac{\alpha_\sigma}{\alpha_0}
=-\frac{\sigma}{4E}(1+\sigma E)^2
+O\!\left[\left(\frac{25}{16}\sqrt{|q|}\right)^K\right].}
\tag{21}
$$

To justify this through possible zeros, divide \(\theta(-\sigma E;Q)\) analytically by \(1+\sigma E\). The remaining product has error \(O(|Q|(|E|+|E|^{-1}))\); the other factors contribute \(O(|D|+|Q/D|+|\sqrt Q|)\). Equation (20) then gives the absolute error in (21). In particular,

$$
\frac{\alpha_+}{\alpha_0}
=-\frac{E+2+E^{-1}}4+O(\mu^K),\qquad
\frac{\alpha_-}{\alpha_0}
=\frac{E-2+E^{-1}}4+O(\mu^K),
\quad \mu=\frac{25}{16}\sqrt{|q|}<1.
\tag{22}
$$

The exact sum remains (13), regardless of the errors displayed in (22). Also \(\alpha_0=L C_0^K/(\pi iK)[1+O(\epsilon^K)]\), where \(C_0=e^{g_0}\) is the full-source normalization in the elliptic root note. This last normalization follows from \(P(1)=2C_0^K[1+O(\epsilon^K)]\) and the positive-torsion derivative \(\partial_u A_K(1)=2\pi iK[1+O(\epsilon^K)]\).

## Signed source interface

Define the unlifted orbit sums

$$
U_0=\sum_{\ell=0}^{K-1}F(\rho^\ell),\qquad
U_+=\sum_{\ell=0}^{K-1}F(-\rho^\ell),\qquad
U_-=\sum_{\ell=0}^{K-1}F(-\rho^{\ell+1/2}).
\tag{23}
$$

The actual torsion residues in the naive period are \(\mathfrak r_1=\alpha_0U_0\) and \(\mathfrak r_{z_\sigma}=\alpha_\sigma U_\sigma\). Therefore (13) gives the exact grouped identities

$$
\boxed{
\mathfrak r_{-1}+\mathfrak r_{-\sqrt\rho}
=-\alpha_0 U_++\alpha_-(U_--U_+),}
\tag{24}
$$
$$
\boxed{
\mathfrak r_1+\mathfrak r_{-1}+\mathfrak r_{-\sqrt\rho}
=\alpha_0(U_0-U_+)+\alpha_-(U_--U_+).}
\tag{25}
$$

Thus the potentially large extra-root factor multiplies only the half-grid difference \(U_--U_+\). One direct consequence is

$$
|\mathfrak r_{-1}+\mathfrak r_{-\sqrt\rho}|
\le |\alpha_0|\left(|U_+|+C(5/4)^K|U_--U_+|\right).
\tag{26}
$$

Alternatively, the full-source row estimate in the companion negative-torsion note can be combined directly with (11), without resolving this difference. Neither route discards the scalar-source residue in the exact naive period. Physical fusion, contacted-core boundary connectors, and off-grid box integration remain the separate completion specified in the period-reduction and contact notes.
