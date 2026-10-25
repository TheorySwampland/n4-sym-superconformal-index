# A spectral strip for the line kernel and the circular obstruction

Date: 2026-10-25. The bare period matrix on real interfaces admits an exact strain-space representation. For logarithmic distance on the line, alternating charges give a strict spectral strip of width \(2\pi\), and hence an unconditional inverse for \(I-iK/\pi\) at every fixed configuration. The corresponding circular argument loses a factor of two because its total seam charge is one. This note does not eliminate the determinant obligation in [the native period reduction](finite-beta-pure-contour-period-kernel-46.md).

The protected circular pattern also has a useful nearby exact reference: its positive and negative interfaces are two almost consecutive uniform grids. The reference has two exact zero modes of \(K\), both harmless for \(I-iK/\pi\). Positivity of its signed quadratic form is supported by a small diagnostic but is not proved here.

## The exact strain identity

Let \(x_1<\cdots<x_J\) be real points, let \(\sigma_j=(-1)^{j+1}\), and take \(J\) odd. For either \(L(r)=\log|r|\) on the line or \(L(r)=\log|2\sin\pi r|\) on the circle, define

\[
(KU)_j=\sum_{k\ne j}\sigma_k L(x_j-x_k)(U_j-U_k).
\tag{1}
\]

On the line, interpolate \(U\) linearly between successive points and constantly outside \([x_1,x_J]\). On the circle, use periodic linear interpolation across every cyclic band. Write this interpolant as \(u\), and put \(f=u'\). Define

\[
\begin{aligned}
g(x)&=\sum_k\sigma_kL(x-x_k),\\
F(x)&=\sum_k\sigma_kL(x-x_k)[u(x)-U_k],\\
(Af)(x)&=\sum_k\sigma_kL'(x-x_k)\int_{x_k}^x f(s)\,ds.
\end{aligned}
\tag{2}
\]

For the circle, the integral denotes the periodic primitive difference \(u(x)-u(x_k)\); it has no path ambiguity. Each vanishing factor in \(F\) cancels its own logarithmic divergence. Thus \(F(x_j)=(KU)_j\), and away from the vertices

\[
F'=g f+Af.
\tag{3}
\]

The strain inner product is

\[
\langle U,V\rangle_{\rm str}
=\sum_I\frac{\overline{\Delta_I U}\,\Delta_I V}{|I|}
=\int\overline{u'}v'\,dx.
\tag{4}
\]

It is positive on endpoint vectors modulo common translation. Since \(u'\) is constant on each band, integrating (3) gives the exact identity

\[
\boxed{
\langle U,KU\rangle_{\rm str}
=\int g|f|^2\,dx+\langle f,Af\rangle_{L^2}.
}
\tag{5}
\]

The first term is real. Therefore the entire imaginary numerical range of \(K\) in the discrete strain metric is the compression of the skew part of \(A\). No quadrature approximation occurs in (5).

## A strict strip on the line

For the line kernel, set

\[
q(x)=\sum_{x_j\le x}\sigma_j.
\tag{6}
\]

The alternating order implies \(q\in\{0,1\}\), with \(q=0\) to the left and \(q=1\) to the right. In particular \(q\) is a bounded multiplier, and both of its values occur on sets of positive measure. Distributionally \(q'=\sum_j\sigma_j\delta_{x_j}\).

The Fourier calculation for (2), with input frequency \(\xi\), multiplier frequency \(\eta\), and output frequency \(\zeta=\xi+\eta\), is

\[
\widehat{Af}(\zeta)
=-i\pi\int
\frac{|\eta|-\eta\operatorname{sgn}\zeta}{\xi}
\widehat q(\eta)\widehat f(\xi)\,d\xi.
\tag{7}
\]

The standard Fourier normalization changes the convolution measure but not the multiplier displayed in (7). One direct derivation inserts \(q=e^{i\eta x}\), \(f=e^{i\xi x}\) into (2), and uses that the principal-value kernel \(1/x\) has multiplier \(-i\pi\operatorname{sgn}\xi\). Bounded step multipliers follow by regularization.

The coefficient vanishes when \(\xi\) and \(\zeta\) have opposite signs. On the positive Hardy subspace it is nonzero only for \(\xi>\zeta>0\), where it equals

\[
-2\pi i\left(1-\frac\zeta\xi\right)\widehat q(\zeta-\xi).
\tag{8}
\]

Let \(T_q=P_+M_qP_+\), so \(0\le T_q\le I\). Let \(\Phi\) be the Schur multiplier in positive frequency with kernel

\[
\phi(\xi,\zeta)=\frac{\min(\xi,\zeta)}{\max(\xi,\zeta)}
=e^{-|\log\xi-\log\zeta|}.
\tag{9}
\]

This is a unital positive map. Explicitly, if \((D_t f)(\xi)=\xi^{it}f(\xi)\), then

\[
\Phi(T)=\int_{\mathbb R}D_tTD_t^*\,
\frac{dt}{\pi(1+t^2)}.
\tag{10}
\]

Equations (8)–(9) identify the Hermitian skew part:

\[
\boxed{
\left.\frac{A-A^*}{2i}\right|_{H_+}
=-\pi[T_q-\Phi(T_q)].
}
\tag{11}
\]

The negative Hardy block is its conjugate counterpart. Since both operators in brackets lie between zero and identity,

\[
|\operatorname{Im}\langle f,Af\rangle|
\le\pi\|f\|_2^2.
\tag{12}
\]

The inequality is strict for every nonzero \(f\). Indeed, Hardy boundary uniqueness gives

\[
0<\langle f_+,T_qf_+\rangle<\|f_+\|_2^2
\tag{13}
\]

for each nonzero positive Hardy component; the corresponding statement holds in the negative component. Equality at either extreme of (12) would require equality at an extreme in (13), which is impossible. This argument only needs the standard uniqueness fact that a nonzero Hardy function cannot have zero boundary values on a set of positive measure.

Restrict now to the finite-dimensional space of piecewise constant strains in (4). Compactness of its unit sphere turns the pointwise strict inequality into a configuration-dependent constant \(\varepsilon_x>0\):

\[
\boxed{
|\operatorname{Im}\langle U,KU\rangle_{\rm str}|
\le(\pi-\varepsilon_x)\|U\|_{\rm str}^2.
}
\tag{14}
\]

Consequently every eigenvalue of the line matrix satisfies \(|\operatorname{Im}\lambda|<\pi\), and

\[
\operatorname{Re}\langle U,(I-iK/\pi)U\rangle_{\rm str}
\ge\frac{\varepsilon_x}{\pi}\|U\|_{\rm str}^2.
\tag{15}
\]

This proves a genuine inverse on the translation quotient. It is stable under sufficiently small perturbations at a fixed configuration. The argument does not provide a uniform lower bound for \(\varepsilon_x\) as the number of seams grows or adjacent gaps collapse. It also does not prove that the line spectrum is real.

## Why the circular case is still open

For the actual circular charge set, the total charge is one. On a period with no seam at zero, put \(d=x-q\), where \(q\) is the binary color. Then \(d\) is periodic and

\[
d'=1-\sum_j\sigma_j\delta_{x_j}.
\tag{16}
\]

The uniform measure term in (16) contributes a selfadjoint Fourier multiplier to \(A\). The remaining Hardy calculation is the discrete-frequency version of (11), with \(q\) replaced, up to sign, by \(d\). But \(d\) can range from nearly \(-1\) to nearly \(1\). The elementary positive-operator argument therefore gives only the width \(4\pi\) bound

\[
|\operatorname{Im}\langle U,KU\rangle_{\rm str}|
\le 2\pi\|U\|_{\rm str}^2,
\tag{17}
\]

which does not exclude the eigenvalue \(-i\pi\).

Replacing \(d\) by the periodically extended binary \(q\) would incorrectly insert a compensating negative seam at the wrapped regular point. That changes the actual matrix. The line theorem must therefore not be used as a proof of the circular determinant.

A more precise version of the remaining operator estimate is available. For positive-frequency coefficients \(f_n\), write

\[
F(\theta)=\sum_{n\ge1}f_ne^{in\theta},\qquad
W(\theta)=\int_0^\infty 2s
\left|\sum_{n>s}\frac{f_n}{n}e^{in\theta}\right|^2ds.
\tag{18}
\]

The identity
\(\min(m,n)/\max(m,n)=\int_0^{\min(m,n)}2s/(mn)\,ds\)
shows that \(W\) is the density of the \(\Phi\)-state. Thus the circular obstruction is the quadratic form

\[
\int d(\theta)[|F(\theta)|^2-W(\theta)]\,d\theta.
\tag{19}
\]

Both densities have the same total integral. A bound on (19) strictly below \(\|f\|_2^2\), using the protected binary geometry rather than only the range of \(d\), would give the needed bare spectral strip. Such a bound has not been established here.

## The two-grid reference

The protected interfaces are

\[
a_p=\frac pM,
\qquad
b_p=\frac{(M+1)p+1/2}{M^2},
\tag{20}
\]

with \(1\le p\le M-1\) for \(a_p\) and \(1\le p\le M-2\) for \(b_p\). In particular each charge class is itself an equally spaced grid. Compare it with

\[
\widetilde b_p=\frac p{M-1},
\qquad
b_p-\widetilde b_p
=\frac{(M-1)/2-p}{M^2(M-1)}.
\tag{21}
\]

The reference pattern is again alternating, reflection symmetric, and protected at the wrapped point. Its color and periodic defect are exactly

\[
q(x)=\lfloor Mx\rfloor-\lfloor(M-1)x\rfloor,
\qquad
d(x)=\{Mx\}-\{(M-1)x\}.
\tag{22}
\]

The sine product gives

\[
\sum_j\sigma_jL(x-x_j)
=\log\left|\frac{\sin M\pi x}{\sin(M-1)\pi x}\right|.
\tag{23}
\]

At a positive or negative seam, respectively, the regular diagonal sums are

\[
\begin{aligned}
\sum_{k\ne j}\sigma_kL(a_p-x_k)
&=\log M-\log|2\sin\pi a_p|,\\
\sum_{k\ne j}\sigma_kL(\widetilde b_p-x_k)
&=-\log(M-1)+\log|2\sin\pi\widetilde b_p|.
\end{aligned}
\tag{24}
\]

There is also an exact cancellation in the cross-charge block:

\[
\sum_{q=1}^{M-2}L(a_p-\widetilde b_q)=0,
\qquad
\sum_{p=1}^{M-1}L(\widetilde b_q-a_p)=0.
\tag{25}
\]

For example, the first identity follows from
\(\prod_{q=1}^{M-2}|2\sin\pi(x-q/(M-1))|=|\sin((M-1)\pi x)/\sin\pi x|\)
and \(x=p/M\). Therefore both charge-class indicator vectors are exact zero modes of \(K\). One is common translation; the other is an additional zero mode of \(K\). Neither is a zero mode of \(I-iK/\pi\).

Let \(S=\operatorname{diag}\sigma\). The real matrix \(SK\) is symmetric. A targeted calculation at \(M=4,10,20\) found \(SK\) positive semidefinite with precisely the two zero modes above; its smallest positive eigenvalue was approximately \(0.0611,0.00337,0.000558\), respectively. This is a diagnostic, not a proof or a uniform coercivity estimate. For the original protected pattern, the same diagnostic gives one small negative eigenvalue of \(SK\), so positivity cannot simply be transferred unchanged.

## A complete three-seam check

For \(J=3\), put \(A=L_{12}\), \(B=L_{13}\), \(C=L_{23}\). The two nontranslation eigenvalues are

\[
\lambda=B\pm\sqrt{(B-A)(B-C)}.
\tag{26}
\]

If they are nonreal, the chord associated with \(B\) is the middle one. Write the three chord lengths as \(a\le b\le c\). The chord triangle inequality gives \(c\le a+b\), so

\[
|\operatorname{Im}\lambda|^2
=\log(b/a)\log(c/b)
\le t\log(1+e^{-t})
\le te^{-t}\le e^{-1},
\qquad t=\log(b/a).
\tag{27}
\]

Thus every circular three-seam configuration has \(|\operatorname{Im}\lambda|\le e^{-1/2}<\pi\), with no spacing hypothesis. This verifies that complex eigenvalues alone do not obstruct the required inverse. The argument has not been extended to arbitrary odd \(J\).

## Remaining physical obligation

The proven line theorem, the exact strain representation, the reference identities, and the three-seam strip are partial results. The circular protected matrix still needs a strict strip or another inverse estimate in a norm that controls its imaginary interface motion. Even a bare inverse would then have to survive the complete-source resolvent in equation (18) of [the native period note](finite-beta-pure-contour-period-kernel-46.md). At physical \(\delta=0\), that source remains nonzero. No complete-source determinant, rank-uniform inverse, or unconditional particle array is claimed in this note.
