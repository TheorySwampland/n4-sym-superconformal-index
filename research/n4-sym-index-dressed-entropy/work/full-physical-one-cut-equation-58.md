# Full physical force and one-cut equation

Date: 2026-10-27. Batch 58, baseline `4d1f018`. The exploration entry was reread in full. This note turns the complete correlated physical source into an analytic pair-force formula and an inversion-symmetric one-cut Fredholm equation. The close-\(p\) vector product is retained exactly outside its narrow Fourier strip. It supplies a continuum interface and complete cutoff errors for the selected full-source saddle exploration; it does not assert existence, physical filling, or original-cycle incidence of a proposed saddle.

## Complete pair potential

Use the original modulus family \(1\le c\le13/10\), \(P=e^{-c/17}\), \(Q=e^{-50c/17}\), \(X=e^{-c}\), and the balanced source

\[
pq=x_1x_2x_3,\qquad
f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}
{(1-p^m)(1-q^m)},\qquad |p|=P,\ |q|=Q,\ |x_j|=X<1.
\tag{1}
\]

The phase choices remain arbitrary. Split only the slowly decaying vector family:

\[
f_m=-\frac{p^m}{1-p^m}+g_m,\qquad
g_m=-\frac{q^m}{1-q^m}
+\frac{\sum_jx_j^m-\sum_{i<j}(x_ix_j)^m}
{(1-p^m)(1-q^m)}.
\tag{2}
\]

The complete pair weight, including the Haar pair, is

\[
\begin{split}
W(z)
&=\frac{\prod_{j=1}^3\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q)}
{\Gamma_e(z;p,q)\Gamma_e(1/z;p,q)}\\
&=(1-z)(1-z^{-1})
\prod_{n\ge1}(1-p^nz)(1-p^n/z)
\exp\left\{\sum_{m\ge1}\frac{g_m}{m}(z^m+z^{-m})\right\}.
\end{split}
\tag{3}
\]

The second line is valid by analytic continuation on

\[
X<|z|<X^{-1},
\tag{4}
\]

where the \(g_m\) series converges normally. At scale one, this is \(e^{-1}<|z|<e\), much wider than the strip \(|p|<|z|<|p|^{-1}\) of the original full Fourier series. The physical chiral poles lie outside (4). Vector factors have zeros at \(z=p^{\pm n}\); these are not poles of the original integrand, although logarithmic forces are singular there.

The physical pair-product representation has prefactor \(\mathcal C^{N-1}\), where \(\log\mathcal C=\sum_{m\ge1}f_m/m\). Equivalently the complete trace-form integral is multiplied by \(\mathcal C^{-1}\). These exact normalizations are consistent because the trace form includes its \(N\) diagonal source contributions. The pair-product prefactor has only \(O(N)\) logarithm.

Define \(K(z)=z\partial_z\log W(z)\). The exact full force and its logarithmic derivative are

\[
\boxed{\displaystyle
K(z)=\frac{z+1}{z-1}
+\sum_{n\ge1}\frac{p^n(z^{-1}-z)}
{(1-p^nz)(1-p^n/z)}
+\sum_{m\ge1}g_m(z^m-z^{-m}),
}
\tag{5}
\]
\[
\boxed{\displaystyle
z\partial_zK(z)=-\frac{2z}{(z-1)^2}
-\sum_{n\ge1}\left\{
\frac{p^nz}{(1-p^nz)^2}+\frac{p^n/z}{(1-p^n/z)^2}\right\}
+\sum_{m\ge1}m g_m(z^m+z^{-m}).
}
\tag{6}
\]

These are suitable for the finite physical holonomy equations
\(\sum_{j\ne i}K(z_i/z_j)=0\), with one common rotation fixed. They retain every source mode through convergent products and complete tails. For actions, the logarithm in (3) must be continued along the prescribed cycle or source path; an untracked change of principal branches is not a cycle argument.

## Complete evaluation error

Suppose \(|z|,|z|^{-1}\le B\), \(XB<1\), and \(BP^{L+1}<1\). Retain vector factors \(n\le L\) and source orders \(m\le M\). Put

\[
T_0(t)=\frac{t^{M+1}}{1-t},\qquad
T_1(t)=t^{M+1}\left(\frac{M+1}{1-t}+\frac{t}{(1-t)^2}\right),
\]
\[
G_j(B)=
\frac{3\{T_j(XB)+T_j(X^2B)\}}
{(1-P^{M+1})(1-Q^{M+1})}
+\frac{T_j(QB)}{1-Q^{M+1}}\qquad(j=0,1).
\tag{7}
\]

All geometric arguments are below one. Uniformly on this closed annulus, the omitted force and derivative obey

\[
\boxed{\displaystyle
E_K\le
\frac{2BP^{L+1}}{(1-P)(1-BP^{L+1})}+2G_0(B),
}
\]
\[
\boxed{\displaystyle
E_{z\partial K}\le
\frac{2BP^{L+1}}{(1-P)(1-BP^{L+1})^2}+2G_1(B).
}
\tag{8}
\]

For the logarithmic pair value, the omitted analytic tail has bound

\[
E_{\log W}\le
\frac{2BP^{L+1}}{(1-P)(1-BP^{L+1})}
+\frac{2G_0(B)}{M+1}.
\tag{9}
\]

Only the retained factors need explicit separation from vector-zero surfaces when evaluating (5)–(6). Equations (8)–(9) do not replace such separation. They follow by summing the geometric bounds for the omitted factors and differentiating their absolutely convergent tails.

## Folded one-cut kernel

Consider an inversion-symmetric continuum ansatz with eigenvalue coordinate \(z=e^{i\theta}\) and equal mass at \(\theta\) and \(-\theta\). Fold the support by \(x=\cos\theta\) to a single cut from \(a\) to \(1\), with normalized measure \(d\sigma(x)\). Its moments are

\[
\rho_m=\rho_{-m}=\int T_m(x)\,d\sigma(x),
\tag{10}
\]

where \(T_m,U_m\) are the Chebyshev polynomials. A complex cut and density are allowed at this formal analytic stage; a positive physical filling trajectory is an additional condition.

For a vector factor \(v\), set

\[
\mathcal D_v(x,y)
=(1-v^2)^2+4v^2(x^2+y^2)-4v(1+v^2)xy.
\tag{11}
\]

Writing \(x=(z+z^{-1})/2\), \(y=(w+w^{-1})/2\), this is exactly

\[
\mathcal D_v=
(1-vz/w)(1-vw/z)(1-vzw)(1-v/(zw)).
\tag{12}
\]

The complete folded interaction derivative is

\[
\boxed{\displaystyle
\mathcal K_f(x,y)=
-2\sum_{n\ge1}
\frac{p^n\{(1+p^{2n})y-2p^nx\}}{\mathcal D_{p^n}(x,y)}
+2\sum_{m\ge1}g_mU_{m-1}(x)T_m(y).
}
\tag{13}
\]

To verify the rational term, use the exact generating identity

\[
\sum_{m\ge1}v^mU_{m-1}(x)T_m(y)
=\frac{v\{(1+v^2)y-2vx\}}{\mathcal D_v(x,y)}
\tag{14}
\]

first where its series converges, then continue the rational expression. Equation (13), unlike a truncation of \(\sum_m f_mU_{m-1}T_m\), remains valid beyond the first vector Fourier annulus.

The full saddle equation is

\[
\boxed{\displaystyle
\operatorname{PV}\int\frac{d\sigma(y)}{x-y}
+\int\mathcal K_f(x,y)\,d\sigma(y)=0,\qquad
\int d\sigma=1.
}
\tag{15}
\]

The singular first term is the Haar interaction; all higher physical sources are in the second term. On a protected analytic neighborhood of the cut, require that all four ratios in (12) lie in (4) and that no retained \(\mathcal D_{p^n}\) vanish. Then the second term is an analytic Fredholm kernel. If a vector-zero surface meets the cut, its passage and induced residues must be specified; (15) is not silently continued across it.

For a direct kernel-tail bound, assume the individual unfolded coordinates satisfy \(|z|,|z|^{-1},|w|,|w|^{-1}\le B_0\), with \(XB_0^2<1\). The elementary bounds \(|T_m(y)|\le B_0^m\) and \(|U_{m-1}(x)|\le mB_0^{m-1}\) give

\[
E_{\mathcal K_f}\le
\frac{2B_0P^{L+1}}{(1-P)(1-B_0^2P^{L+1})^2}
+\frac{2}{B_0}G_1(B_0^2).
\tag{16}
\]

This bound includes the folded point \(x=1\); it does not divide by \(\sin\theta\).

## Linear density and scalar endpoint equation

Write \(a=1-2d\), \(x(t)=1-d+dt\), and use the arcsine parameterization

\[
d\sigma(x(t))
=q(t)\,\frac{dt}{\pi\sqrt{1-t^2}},\qquad
q(t)=1+2\sum_{n\ge1}c_nT_n(t),\qquad -1<t<1.
\tag{17}
\]

Normalization is automatic. The exact Hilbert-transform identity

\[
\operatorname{PV}\int_{-1}^1
\frac{T_n(s)}{t-s}\frac{ds}{\pi\sqrt{1-s^2}}
=-U_{n-1}(t)\quad(n\ge1)
\tag{18}
\]

turns (15) into a linear equation for the density at fixed complex endpoint \(d\). For

\[
\Pi_nF=\frac2\pi\int_{-1}^1F(t)U_{n-1}(t)\sqrt{1-t^2}\,dt,
\quad
(\mathcal L_dq)(t)=
\int_{-1}^1\mathcal K_f(x(t),x(s))q(s)
\frac{ds}{\pi\sqrt{1-s^2}},
\]

the exact coefficient system is

\[
\boxed{\displaystyle
c_n=\frac d2\,\Pi_n\mathcal L_d
\left(1+2\sum_{k\ge1}c_kT_k\right),\qquad n\ge1.
}
\tag{19}
\]

Equivalently, \((I-\mathcal M(d))c=b(d)\), with entries given by the displayed analytic integrals. The left endpoint is soft precisely when

\[
\boxed{\displaystyle 1+2\sum_{n\ge1}(-1)^nc_n(d)=0.}
\tag{20}
\]

Hence a protected one-cut candidate reduces to a linear Fredholm solve plus one complex scalar endpoint equation. Neither invertibility of \(I-\mathcal M(d)\) nor a root of (20) is presumed.

As a normalization identity, if all sources except \(f_1=f\) are set to zero, (19) has only \(c_1=df\rho_1\). Equation (20) gives \(c_1=1/2\), \(\rho_1=1-d/2\), and \(fd(2-d)=1\). Thus \(1/d=f+\sqrt{f(f-1)}\) on the familiar branch. This checks the analytic normalization; no pure-mode numerical run is used or transferred to the full source.

## Full candidate action and missing cycle statement

The quadratic action corresponding to (15), normalized to vanish for the uniform unit-circle measure, is

\[
\boxed{\displaystyle
\mathcal F[\sigma]
=\frac14\iint\Log[4(x-y)^2]\,d\sigma(x)d\sigma(y)
+\frac14\sum_{n\ge1}\iint\Log\mathcal D_{p^n}(x,y)\,d\sigma(x)d\sigma(y)
+\sum_{m\ge1}\frac{g_m}{m}\rho_m^2.
}
\tag{21}
\]

The first logarithm is the symmetric product of the two folded Haar pairs. Its real-reference value is \(2\log|2(x-y)|\), so the first term of (21) is \(\frac12\iint\log|2(x-y)|\,d\sigma(x)d\sigma(y)\). Continuous branch choices and the diagonal regularization must be inherited in a complex calculation. Varying (21) and differentiating along the support gives (15), including every factor of two.

For a complex measure of total variation at most \(V\), protected by the \(B_0\) bound above, the omitted non-Haar action tail is bounded by

\[
V^2\left\{
\frac{B_0^2P^{L+1}}{(1-P)(1-B_0^2P^{L+1})}
+\frac{G_0(B_0^2)}{M+1}\right\}.
\tag{22}
\]

This follows directly from the four logarithms in (12) and \(|\rho_m|\le VB_0^m\). The exact scalar and diagonal-source normalization described after (4) has at most \(O(N)\) logarithm and does not change the candidate quadratic rate.

The companion [full difference spectral system](full-physical-difference-spectral-system-58.md) couples the same complete pair potential to eight shifted characteristic polynomials and records its exact elliptic difference structure. Equations (15)–(22) provide a complementary local cut representation. A solution with \(\operatorname{Re}\mathcal F\) above or below the gravitational band is still only a formal candidate until its physical filling, protected original-cycle incidence, competing contributions, and signed cancellation are controlled. The ansatz does not exclude asymmetric or multiple-cut solutions.
