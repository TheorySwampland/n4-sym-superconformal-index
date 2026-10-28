# Corner test for the complete canonical return

Date: 2026-10-28. Tenth analytic batch. Status: exact marked corner coefficients and an evaluated complete marked-bath allowance. **No positive signed lower pressure, full corner amplitude, or counterexample to \(b_N=o(N^2)\) is proved.** The derivation awaits independent review.

The lower-right corner \(\lambda_c=3/2-i/2\) of the ninth-batch marker rectangle makes the first full coefficient have real and imaginary parts greater than two at both requested transverse radii. Nevertheless, the scalar pair poles, canonical rank extraction, and full higher source remain in the same integral. The large first coefficient does not by itself establish a positive signed rate. The full marked higher regular bath costs less than

\[
\boxed{\frac{21}{100}+\frac32\delta}
\tag{1}
\]

on the unitary gauge contour, and less than \(7/25+81\delta/40\) on the fixed complex annulus specified below. These are positive quadratic allowances, not relative errors tending to zero.

The full unit entry and [ninth continuation](../output/ninth-continuation.md) were reread. The exact marker and normalization are those of [unstable-root-pressure.md](../work/unstable-root-pressure.md), equations (13)--(18). The full-source saddle equation and unmarked bath bounds are retained from [unstable-root-saddle.md](unstable-root-saddle.md), without an independent review. The Markdown style skill was applied. Only the prescribed corner and exact rational bounds were evaluated; no parameter scan, subagent, report edit, or commit was performed.

## Exact marked observable

Keep

\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\qquad p=te^{-i\pi/4},\qquad q=rp,
\qquad t\in\{1/4,2/9\}.
\tag{2}
\]

The actual odd marker is

\[
h_m^{(\lambda)}=
\begin{cases}h_m,&m\ \mathrm{even},\\
\lambda h_m,&m\ \mathrm{odd},\end{cases}
\quad
g_m^{(\lambda)}=(1-x^m)h_m^{(\lambda)},
\quad f_m^{(\lambda)}=x^m+g_m^{(\lambda)}.
\tag{3}
\]

Every scalar coefficient is unmarked, and the original singlet factor remains unmarked as well. With \(G=\sum_mg_m/m\),

\[
I_N^{(\lambda)}
=(1-x)e^{-G}
\int_{U(N)}\exp\left[
\sum_{m\ge1}\frac{f_m^{(\lambda)}}mP_mP_{-m}
\right]dU.
\tag{4}
\]

Thus the canonical return has the exact equivalent normalization

\[
\boxed{
H_N(\lambda)
=\frac{(x;x)_N}{Z_\lambda}
\int_{U(N)}\exp\left[
\sum_{m\ge1}\frac{f_m^{(\lambda)}}mP_mP_{-m}
\right]dU,
\qquad
Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}.
}
\tag{5}
\]

The ninth-batch full-mode bound makes \(Z_\lambda\) regular and nonzero on the whole rectangle
\(0\le\operatorname{Re}\lambda\le3/2\), \(|\operatorname{Im}\lambda|\le1/2\). At the slow radius \(\delta_N=1/\log(N+e)\), the remaining scalar normalization in (5) has subquadratic logarithm. Consequently a positive signed corner amplitude of order \(e^{\sigma N^2}\), \(\sigma>0\), would refute the rectangle bound. Such an amplitude has not been derived here.

## Exact corner coefficient

Set \(s=\sqrt2\) and first take the boundary \(r=1\). At \(t=1/4\), put \(C_4=321-136s>0\). Direct substitution gives

\[
h_1=\frac{73-44s+i(113+28s)}{C_4},
\]
\[
\boxed{
h_1^{(\lambda_c)}
=\frac{166-52s+i(133+64s)}{C_4},
\qquad
f_1^{(\lambda_c)}
=\frac{299+12s+i(288-20s)}{C_4}.
}
\tag{6}
\]

At \(t=2/9\), put \(C_9=7873-3060s>0\). The corresponding exact expressions are

\[
h_1=\frac{1492-1026s+i(2608+738s)}{C_9},
\]
\[
\boxed{
h_1^{(\lambda_c)}
=\frac{3542-1170s+i(3166+1620s)}{C_9},
\qquad
f_1^{(\lambda_c)}
=\frac{6708+450s+i(7497-270s)}{C_9}.
}
\tag{7}
\]

Both cases satisfy

\[
\operatorname{Re}f_1^{(\lambda_c)}>2,
\qquad \operatorname{Im}f_1^{(\lambda_c)}>2,
\qquad
\frac12<\operatorname{Re}h_1^{(\lambda_c)}<1.
\tag{8}
\]

These inequalities follow directly by multiplying by the positive denominators; for example the first imaginary inequality is equivalent to \(s>59/42\), and the second follows from \(s>707/500\). Both lower rational bounds square to numbers less than two. The other inequalities have larger elementary margins.

Equations (6)--(8) are statements about the actual complete marked coefficient. They neither evaluate a saddle's contour incidence nor bound the cancellation of the full integral. The positive marked Gaussian precision remains compatible with the corner's unstable first real mode.

The regulated corner is the same continuous family. The source derivative bound from the preceding note gives

\[
|g_1(r)-g_1(1)|\le4\delta,
\qquad
|f_1^{(\lambda_c)}(r)-f_1^{(\lambda_c)}(1)|
\le\frac{37}{5}\delta,
\tag{9}
\]

using \(|\lambda_c|=\sqrt{10}/2<8/5\). No boundary-root value is substituted for a regulated canonical coefficient.

## Complete marked higher bath

For every point of the rectangle, \(|\lambda|\le\sqrt{10}/2<8/5\). At \(r=1\), the second mode remains unmarked, the fourth regular mode is zero, and the previously derived physical estimates are

\[
\frac{|g_2|}{2}<\frac{187}{1024},
\qquad \frac{|g_3|}{3}<\frac1{80},
\qquad \sum_{m\ge5}\frac{|g_m|}{m}<\frac1{240}.
\]

It follows, with every higher odd and even mode included, that

\[
\begin{aligned}
B_{\ge2}^{(\lambda)}(1,t)
&:=\sum_{m\ge2}\frac{|g_m^{(\lambda)}|}{m}\\
&<\frac{187}{1024}
+\frac85\left(\frac1{80}+\frac1{240}\right)
=\frac{16073}{76800}<\frac{21}{100}.
\end{aligned}
\tag{10}
\]

For the radial change use \(|g_m(r)-g_m(1)|\le16m t^m\delta\). Keeping the even and odd sums separate gives

\[
\begin{aligned}
B_{\ge2}^{(\lambda)}(r,t)
&<\frac{16073}{76800}
+16\delta\left(
\frac{t^2}{1-t^2}+\frac85\frac{t^3}{1-t^2}
\right)\\
&\le\frac{16073}{76800}+\frac{112}{75}\delta
<\frac{21}{100}+\frac32\delta.
\end{aligned}
\tag{11}
\]

In particular, no regulated resonant coefficient has been discarded.

For a complex gauge annulus \(R^{-1}\le|z_j|\le R\), \(1\le R<2\), put
\(a=tR^2<1\). The same full-source calculation gives

\[
\boxed{
B_R^{(\lambda)}
:=\sum_{m\ge2}\frac{|g_m^{(\lambda)}|}{m}R^{2m}
<\frac{187}{1024}R^4
+\frac85\left[\frac{R^6}{80}
+\frac{16a^5}{5(1-a)}\right]
+16\delta\frac{a^2+(8/5)a^3}{1-a^2}.
}
\tag{12}
\]

For the fixed annulus \(16/17\le|z_j|\le17/16\), this evaluates to

\[
\boxed{
B_{17/16}^{(\lambda)}
<\frac{43292259187489}{157840048128000}
+\frac{77591009}{38602200}\delta
<\frac7{25}+\frac{81}{40}\delta.
}
\tag{13}
\]

The differences from the final two rational constants are
\(902954288351/157840048128000\) and
\(289223/19301100\), respectively. These evaluated allowances hold uniformly on the whole marker rectangle, not only at its corner.

## What the allowance does and does not transfer

Let \(\Phi_{N,\lambda}^{(1)}\) retain every scalar coefficient and the marked first regular pair source, together with the same full unmarked singlet factor as (4). Then the complete marked integrand is exactly

\[
\Phi_{N,\lambda}
=\Phi_{N,\lambda}^{(1)}
\exp\left[\sum_{m\ge2}\frac{g_m^{(\lambda)}}mP_mP_{-m}\right].
\tag{14}
\]

The absence of \(-1\) in (14) is intentional: the singlet subtraction is common and unmarked. On an actual contour piece in the annulus of (12),

\[
\int_\Gamma|\Phi_{N,\lambda}|
\le e^{N^2B_R^{(\lambda)}}
\int_\Gamma|\Phi_{N,\lambda}^{(1)}|.
\tag{15}
\]

This could transfer a proved native absolute contour gap larger than (12). It supplies no signed lower bound. In particular, it does not preserve a proposed leading saddle contribution at relative error \(o(1)\), and it does not exclude cancellation by other admissible contour components.

The native loop equation retains
\(R(xz)\) and \(R(z/x)\), with the inner and outer prescriptions inherited as \(x\to i\). Marking the odd \(g_m\) in its regular term does not remove these shifted scalar terms or their pair pole \(z_j/z_k=x^{-1}\). The canonical rank coefficient is still extracted before the Gaussian average. Thus a positive action of the ordinary one-mode GWW model does not establish the hypothesis needed for a lower amplitude at (6) or (7).

The corner test therefore remains undecided. No new full averaged canonical-return bound was obtained, and the rectangle claim is not labeled false. Equations (6)--(13) provide exact corner data and the complete marked perturbation allowance for a future native contour or canonical calculation. The separate quadratic upper-growth envelope being developed by the parent is not duplicated here.
