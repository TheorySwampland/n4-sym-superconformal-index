# Pure-vector subtraction in the complete Fredholm sector

Date: 2026-10-23. The exploration entry was reread in full. This batch gives an exact double-unitary representation of every complete averaged Fredholm sector and a uniform growing-rank bound on the first linear number of sectors. On the entire rational scalar disk used in the previous winding calculation, their absolute sum through sector size \(\lfloor N/10\rfloor\) tends to zero exponentially in \(N\). Every pure-vector sector vanishes separately. The tail of sectors larger than \(N/10\) remains uncontrolled, so this is not a confinement or zero-density theorem for the full index.

The new estimate retains every physical source mode, both nomes, and the complex pure-vector cancellation. It is not a bound obtained by retaining a fixed number of modes or a fixed number of sectors. The derivation and scalar author certificate await separate review.

## Complete physical dual source

Use

\[
p=9/10-i/4,\qquad x=(2/7)w,\qquad q=x^3/p,
\qquad |w|\le1.
\tag{1}
\]

The full Haar letter and its dual are

\[
f_k=1-\frac{(1-x^k)^3}{(1-p^k)(1-q^k)},
\qquad
\gamma_k=\frac{f_k}{1-f_k}
=\frac{(1-p^k)(1-q^k)}{(1-x^k)^3}-1.
\tag{2}
\]

Define the complete residual covariance

\[
\delta_k=\gamma_k+p^k
=(1-p^k)\left[\frac{1-q^k}{(1-x^k)^3}-1\right]
=\frac{(1-p^k)h_k}{1-h_k},
\tag{3}
\]

where \(h_k\) is the complete Whittaker source. Thus the pure-vector baseline is exactly \(\gamma_k=-p^k\). The residual decays on the scalar scale rather than the nome scale.

Let \(G_N^{(m)}\) denote the \(m\)-th averaged Borodin–Okounkov sector. The adjoint subtraction is independent of the gauge rank and cancels from the normalized ratio \(I_N/I_\infty\), so the same sectors apply to the SU\((N)\) index. The general formal determinant expansion is [Murthy, §5](https://arxiv.org/html/2202.06897v2#S5); its statement of convergence is explicitly convergence as a formal power series. No analytic convergence of the infinite sector sum at (1) is imported from that statement.

## Exact contour sector

Put

\[
\mathcal E_\gamma(z,v)
=\exp\left[-\sum_{k\ge1}\frac{\gamma_k}{k}
\left(\sum_i z_i^k-v_i^k\right)
\left(\sum_i z_i^{-k}-v_i^{-k}\right)\right].
\]

Gaussian contraction of the free-fermion kernel, summation of the occupied levels above \(N\), and antisymmetrization give

\[
\boxed{
G_N^{(m)}
=\frac{(-1)^m}{(m!)^2}
\oint\prod_{i=1}^m\frac{dz_i\,dv_i}{(2\pi i)^2}
\left(\frac{v_i}{z_i}\right)^N
\det\!\left[\frac1{z_i-v_j}\right]^2
\mathcal E_\gamma(z,v).
}
\tag{4}
\]

Initially take \(|z_i|=1\), \(|v_i|=\rho\), with \(\max(|p|,|x|,|q|)<\rho<1\). All scalar covariance series then converge absolutely. To see the second determinant directly, summing the diagonal occupation levels first gives one Cauchy determinant times \(\prod_i(z_i-v_i)^{-1}\), with coefficient \((-1)^m/m!\). The rest of the integrand is separately symmetric in the two species. Antisymmetrizing that product against the first determinant supplies the other determinant and the extra \(m!\).

The baseline exponential is exactly

\[
\mathcal E_{-p}(z,v)
=\frac{\prod_{i,j}(1-pz_i/v_j)(1-pv_i/z_j)}
{\prod_{i,j}(1-pz_i/z_j)(1-pv_i/v_j)}.
\tag{5}
\]

It is not a Laurent polynomial in every variable: the within-species denominators remain. Its cross-species dependence is polynomial. After (5) is factored out, the remaining covariance series converges for every

\[
\max(|x|,|q|)<\rho<1.
\tag{6}
\]

There is no pole at the old radius \(|p|\). Within-species denominators are unaffected by simultaneous radial motion of one species and are nonzero because \(|p|<1\). Consequently (4), with (5) inserted, continues each complete sector into the wider annulus (6).

## Exact double-unitary identity

Take \(\rho<|p|\) as well, set \(z_i=u_i\), \(v_i=\rho v_i'\), and write \(U=\operatorname{diag}(u_i)\), \(V=\operatorname{diag}(v_i')\). Both now range over \(U(m)\). Define

\[
W_{m,p}(U)=\prod_{i,j}(1-pu_i/u_j)^{-1}
=\exp\sum_{k\ge1}\frac{p^k}{k}|\operatorname{Tr}U^k|^2,
\]

\[
L_\rho(y)=\frac{(1-\rho y/p)(1-p\rho y)}{(1-\rho y)^2},
\tag{7}
\]

and, with \(U_k=\operatorname{Tr}U^k\), \(V_k=\operatorname{Tr}V^k\),

\[
E_\delta(U,V;\rho)
=\exp\left[-\sum_{k\ge1}\frac{\delta_k}{k}
\left(|U_k|^2+|V_k|^2
-\rho^{-k}U_k\overline{V_k}
-\rho^kV_k\overline{U_k}\right)\right].
\tag{8}
\]

The new exact identity is

\[
\boxed{
\begin{aligned}
G_N^{(m)}
={}&p^{m^2}\rho^{mN}
\int_{U(m)^2}\det(VU^{-1})^N
W_{m,p}(U)W_{m,p}(V)\\
&\quad\times\prod_{i,j}L_\rho(v_j'/u_i)
E_\delta(U,V;\rho)\,dU\,dV.
\end{aligned}
}
\tag{9}
\]

Here Haar measure has mass one. To check the normalization, the squared Cauchy determinant and the two contour Jacobians give \(\rho^{m^2}\det(VU^{-1})^m\) times the two Weyl densities and \(\prod_{i,j}(1-\rho v_j'/u_i)^{-2}\). Factoring

\[
1-\frac{p u_i}{\rho v_j'}
=-\frac{p u_i}{\rho v_j'}
\left(1-\frac{\rho v_j'}{p u_i}\right)
\]

from (5) cancels that extra determinant power and turns \(\rho^{m^2}\) into \((-p)^{m^2}\). The sign \((-1)^m\) in (4) then disappears because \(m^2+m\) is even.

Equation (9) retains the full source. Unlike an estimate of the original complete-graph flow, its prefactor exhibits a quadratic suppression \(|p|^{m^2}\), and its within-species reference has a rank-uniform absolute integral.

## Exact vacuum cancellation and physical order

At \(x=0\), one has \(\delta_k=0\). The two \(W\) factors are invariant under the central rotation \(V\mapsto e^{i\theta}V\), while every term of \(\prod L_\rho(v_j'/u_i)\) has a nonnegative Fourier degree in that rotation. The insertion has positive degree \(mN\). Therefore

\[
\boxed{G_N^{(m)}(0)=0\quad\text{for every }m,N\ge1.}
\tag{10}
\]

No cancellation between different sector sizes is needed for the pure-vector vacuum.

More generally, \(\delta_k(x)=O(x^k)\). The only negative central degree in (8) comes from \(\delta_k\rho^{-k}U_k\overline{V_k}\); it has central degree \(-k\) and physical degree at least \(k\). It must cancel the insertion's degree \(mN\) and any additional nonnegative degree from (7). Hence

\[
\boxed{G_N^{(m)}(x)=O(x^{mN}).}
\tag{11}
\]

The physical sector series is therefore locally finite coefficientwise in \(x\), even though \(p\) is fixed away from zero. Its coefficientwise equality with the exact index follows from the general determinant identity and analytic continuation of each finite coefficient in the strict nome. Equation (11) alone does not imply analytic summability at fixed nonzero \(x\).

## Uniform growing-rank bound

Write \(s=|p|\). First,

\[
\int_{U(m)}|W_{m,p}(U)|\,dU
\le\int_{U(m)}\exp\sum_{k\ge1}\frac{s^k}{k}|\operatorname{Tr}U^k|^2\,dU
=\frac1{(s;s)_m}
\le\frac1{(s;s)_\infty}.
\tag{12}
\]

The equality is the one-scalar Cauchy identity and Schur orthogonality. This integrates the within-species factors together with the Weyl density, rather than bounding each denominator separately.

For \(\rho<s\), put

\[
\Lambda_\rho=\sum_{k\ge1}\frac{\rho^k}{k}
|2-p^k-p^{-k}|,
\qquad
D_\rho=\sum_{k\ge1}\frac{|\delta_k|}{k}
(2+\rho^k+\rho^{-k}).
\tag{13}
\]

The logarithm of (7) gives \(\sup_{|y|=1}|L_\rho(y)|\le e^{\Lambda_\rho}\), and \(|U_k|,|V_k|\le m\) gives \(|E_\delta|\le e^{D_\rho m^2}\). Equations (9)–(13) prove

\[
\boxed{
|G_N^{(m)}|
\le\frac{\rho^{mN}}{(s;s)_\infty^2}
\exp\left[m^2(\log s+\Lambda_\rho+D_\rho)\right].
}
\tag{14}
\]

For a concrete uniform estimate on (1), choose \(\rho=1/2\). The exact rational inequalities

\[
93/100<s<15/16,\quad |1-p|<27/100,
\quad r=2/7,\quad t=r^3/(93/100)
\]

give

\[
\frac{|\delta_k|}{k}
\le\frac{27}{100}
\left[\frac{1+t^k}{(1-r^k)^3}-1\right].
\tag{15}
\]

Also \(|2-p^k-p^{-k}|=|1-p^k|^2/s^k\), so

\[
\Lambda_{1/2}
\le(27/100)^2\frac{a}{(1-a)^2},
\qquad a=\frac{1/2}{93/100}.
\tag{16}
\]

For the tail in (15), let

\[
A=\frac{(1+t)/(1-r)^3-1}{r}.
\]

Positivity of the expansion in \(r^k,t^k\), and \(t<r\), imply
\([(1+t^k)/(1-r^k)^3-1]\le Ar^k\). Summing (15) through mode 30 and bounding the rest by three geometric series gives the exact rational certificate

\[
D_{1/2}+\Lambda_{1/2}
<3.297651618<10/3.
\tag{17}
\]

Finally, \((s;s)_\infty^{-2}\le16^{32}=2^{128}\): for \(a=15/16\),
\(-\log(a;a)_\infty\le-\log(1-a)/(1-a)=16\log16\).
Dropping the helpful negative term \(\log s\) in (14) proves

\[
\boxed{
\sup_{|w|\le1}|G_N^{(m)}(w)|
\le 2^{128}\,2^{-mN}\exp\bigl((10/3)m^2\bigr).
}
\tag{18}
\]

For \(1\le m\le N/10\), the last exponential costs at most \(e^{mN/3}\le2^{mN/2}\), since \(\log2>2/3\). Therefore

\[
\boxed{
\sup_{|w|\le1}
\sum_{m=1}^{\lfloor N/10\rfloor}|G_N^{(m)}(w)|
\le 2^{128}\frac{2^{-N/2}}{1-2^{-N/2}}
\longrightarrow0.
}
\tag{19}
\]

This includes the outer region where the original first-mode real-part criterion fails. The prefactor is deliberately loose and independent of rank; it is not intended for small-rank numerical evaluation.

## Scope and remaining obstruction

Equation (19) rules out a pressure or zero-density effect coming from any fixed sector, any sublinear number of sectors, and even the first specified linear fraction of sectors. If a full index effect arises through this expansion, its analysis must retain sectors of macroscopic size beyond that range or the analytic continuation of their combined tail.

The right-hand side of (18) grows for sufficiently large \(m\). It cannot be summed to infinity at fixed \(N\). Accordingly, no equality between an absolutely convergent physical sector sum and the full index has been proved here. The complementary complex-Gaussian work addresses the exact complete determinant before its minors are expanded; that is a separate issue from termwise averaging and summing these sectors.

The first defect from batch 34 is consistent with (11): only sector \(m=1\) can affect physical degree \(N\). The new result goes beyond that jet by controlling complete analytic sectors at fixed physical fugacity, uniformly in a number of sectors growing with rank. It does not control the large-sector tail, and the original entropy proposition remains unresolved.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_sector_certificate_35.py
```

The [script](global_fredholm_sector_certificate_35.py) uses exact rational arithmetic to verify the nome bounds and (17), with a complete infinite-mode tail. Its [output](global-fredholm-sector-certificate-35.json) records the bounds. No gauge-rank numerical experiment is used.
