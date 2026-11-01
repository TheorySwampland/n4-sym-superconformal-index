# Coupling growth of the exact cigar continuation

The exact NS5/cigar reflection transform has a complete inverse-level expansion on its physical strip and an entire continuation at every finite level. Nevertheless, its values grow exponentially with level at fixed times arbitrarily close to the classical bounce. For the convention used in the supplied source, the explicit asymptotic is

\[
\boxed{
R_k(a+i\pi)
=\frac{k}{\sqrt\pi}e^{ka/4}
\exp\!\left[-2i e^{ka/2}+\frac{i\pi}{4}\right]
+O_a(k),
\qquad a>0,
\quad k\to\infty.
}
\]

Thus no neighborhood of the old bounce can have a locally polynomial bound in \(k\) for this family. This calibrates an additional growth hypothesis one might try to impose on the SYM problem; it does not transfer the cigar continuation result to SYM.

## Exact kernel and normalization

Use the physical sheet and frequency convention of [Stringy resolution of bouncing singularities, sections 3.2–3.4](../input/arxiv-2610.12311v1/source/paper-draft.tex). Write \(w=\hat\omega\), choose \(\nu(k)=1\), and put

\[
q(w)=\sqrt{w^2-1}\sim w
\]

at infinity, with the boundary value above the cut. The exact reflection coefficient is

\[
\mathcal R_k(w)
=S_k(q(w))\mathcal R_{\rm cl}(w),
\qquad
S_k(q)=\frac{\Gamma(1+iq/k)}{\Gamma(1-iq/k)},
\]

\[
\mathcal R_{\rm cl}(w)
=\frac{\Gamma(iq)}{\Gamma(-iq)}
\frac{\Gamma((1-iq-iw)/2)^2}
{\Gamma((1+iq-iw)/2)^2}.
\]

The Fourier transform is

\[
R_k(t)=\frac1{2\pi}\int_{\mathbb R}dw\,
e^{-iwt}\mathcal R_k(w+i0),
\qquad |\operatorname{Im}t|<\pi.
\]

The supplied source establishes its unique entire continuation for every \(k>1\) by rotating both tails upward. The classical positive-frequency asymptotic, including differentiated remainders from Stirling's formula, is

\[
\mathcal R_{\rm cl}(w)
=-2i e^{-\pi w}
\left[1+O\!\left(\frac{\log w}{w}\right)\right],
\qquad w\to+\infty.
\]

The classical bounce is \(t_b=i\pi\). The level \(k\) in this note is not the SYM coupling \(\lambda\).

## Complete strip expansion

Let \(G(z)=\Gamma(1+iz)/\Gamma(1-iz)\). It is holomorphic near zero, with Taylor radius one. Its logarithm begins

\[
\log G(z)=-2i\gamma_E z
+\frac{2i\zeta(3)}3z^3
-\frac{2i\zeta(5)}5z^5+\cdots.
\]

For every fixed order \(M\) and \(0<\eta<1\), its Taylor remainder is bounded by \(C_{M,\eta}|z|^{M+1}\) on \(|z|\leq\eta\). To integrate the expansion of \(G(q/k)\), split the real frequency line at \(|q|=\eta k\).

On the lower-frequency part, the Taylor estimate gives an integrable remainder bounded by \(k^{-M-1}\) times a fixed frequency moment of the classical reflection coefficient. On the upper-frequency tails, \(q\) is real and \(|G(q/k)|=1\); the classical factor decays as \(e^{-\pi|w|}\). For a compact substrip \(|\operatorname{Im}t|\leq\pi-\delta\), both the exact tail and every fixed Taylor polynomial tail are exponentially small in \(k\). The finite interval \(|w|<1\), where \(q\) is imaginary, has uniformly bounded gamma ratios for sufficiently large \(k\).

Consequently there are holomorphic strip functions \(R_n(t)\), obtained by integrating the Taylor coefficients, such that

\[
R_k(t)=\sum_{n=0}^{M}k^{-n}R_n(t)
+O_{K,M}(k^{-M-1})
\]

on every compact \(K\) of \(|\operatorname{Im}t|<\pi\). The same argument permits any fixed number of time derivatives. The leading coefficient is the classical transform. This is a full Poincaré expansion on the physical strip, not just a fixed-frequency expansion of the kernel.

## A fixed time outside the open strip

Fix \(a>0\) and set \(t_a=a+i\pi\). Such points lie on the upper strip boundary, to the right of the old bounce, and belong to any disk about \(i\pi\) once \(a\) is sufficiently small.

The negative-frequency part at \(t_a\) is absolutely integrable, uniformly in large \(k\): its classical decay and Fourier factor combine into \(e^{-2\pi|w|}\). It is \(O(1)\). The positive-frequency part has no remaining exponential damping, but is a convergent oscillatory improper integral. Its large-frequency phase derivative grows as \((2/k)\log(w/k)-a\), and integration by parts gives convergence at infinity. The limit from \(\operatorname{Im}t<\pi\) is its Abel limit; the standard Abel theorem for a convergent improper integral identifies it with the boundary value of the entire continuation.

This provides a direct real-frequency representation of the continued value at the fixed point \(t_a\), without introducing a different continuation sheet.

## Saddle at exponentially large frequency

Choose a fixed sufficiently large \(C\) and first separate \(0\leq w\leq Ck\). Since \(e^{\pi w}\mathcal R_{\rm cl}(w)\) is bounded and the gamma ratio is uniformly bounded on the finite cut interval and has unit modulus above threshold, this part is \(O(k)\).

For \(w=kx\), \(x\geq C\), Stirling's formula gives

\[
\frac{\Gamma(1+ix)}{\Gamma(1-ix)}
=i\exp\!\left[2ix(\log x-1)\right]
\left[1+O(x^{-1})\right].
\]

Combining it with the classical factor yields

\[
R_k^+(t_a)
=\frac{k}{\pi}\int_C^\infty dx\,
A_k(x)\exp\!\left[i\Phi_k(x)\right]+O(k),
\]

\[
\Phi_k(x)=2x(\log x-1)-ka x,
\qquad
A_k(x)=1+O(x^{-1})
+O\!\left(\frac{\log(kx)}{kx}\right).
\]

The amplitude and its total variation on \([C,\infty)\) are bounded uniformly in large \(k\); differentiated Stirling estimates provide the corresponding local derivative bounds. The dispersion correction \(q(kx)/k=x+O(k^{-2}x^{-1})\) is included in this amplitude and tends to zero at the saddle.

There is one real saddle,

\[
X:=x_*=e^{ka/2},
\qquad
w_*=kX,
\qquad
\Phi_k(X)=-2X,
\qquad
\Phi_k''(X)=\frac2X.
\]

With \(x=Xy\), the phase becomes \(2Xy(\log y-1)\). On a fixed neighborhood of \(y=1\), stationary phase gives

\[
\int_C^\infty dx\,A_k(x)e^{i\Phi_k(x)}
=\sqrt{\pi X}\,e^{-2iX+i\pi/4}+O_a(1).
\]

For completeness, the nonstationary estimate follows by cutting outside \((1-\varepsilon)X<x<(1+\varepsilon)X\), where \(|\Phi_k'|=2|\log(x/X)|\) is bounded below. Integration by parts uses the uniformly bounded amplitude variation and the integrability of \(\Phi_k''/(\Phi_k')^2\). Its boundary term vanishes at infinity because \(\Phi_k'\to\infty\). These pieces are \(O(1)\); the stationary remainder is smaller. The constants can be chosen uniformly for \(a\) in a compact subset of \((0,\infty)\).

Multiplication by \(k/\pi\) and addition of the subleading pieces prove

\[
R_k(t_a)
=\frac{k\sqrt X}{\sqrt\pi}e^{-2iX+i\pi/4}+O_a(k),
\]

which is the stated asymptotic. In particular,

\[
\boxed{
|R_k(a+i\pi)|\sim\frac{k}{\sqrt\pi}e^{ka/4}.
}
\]

The result holds along the physical integer-level sequence as well as the mathematical real-\(k\) continuation. It is not an estimate at the moving scale \(a=O(1/k)\), nor does it assert this asymptotic at \(a=0\).

## Phase convention and mass correction

The chosen source convention is \(\nu(k)=1\). The Euler constant in the fixed-frequency expansion does not produce an extra constant shift in the large-frequency saddle: the latter uses the full gamma ratio and its Stirling phase \(2x(\log x-1)+\pi/2\). Replacing it by the first fixed-frequency Taylor term at \(x=X\) would be invalid.

If instead the normalization included \(\nu(k)^{-iq}\), the stationary equation would use \(a+\log\nu(k)\). For example, \(\log\nu(k)=c_1/k+O(k^{-2})\) changes \(X\) by the finite factor \(e^{c_1/2+O(1/k)}\). This is why the radial-origin convention must be held fixed when specifying the phase.

The coset dispersion \(q=w-1/(2w)+O(w^{-3})\) and the classical reflection corrections are negligible at \(w_*=ke^{ka/2}\). They change the amplitude by a quantity tending to zero and do not alter the coefficient \(ka/4\) in the growth exponent or the displayed leading phase for \(\nu(k)=1\).

## Consequence for a coupling growth hypothesis

Choose any neighborhood of \(i\pi\) and any fixed positive \(a\) small enough that \(a+i\pi\) lies in it. The proven growth exceeds \(k^p\) for every fixed \(p\). Thus this exact model simultaneously has:

* A common entire continuation for every finite \(k>1\).
* A complete inverse-\(k\) expansion on the physical strip.
* A singular leading classical continuation.
* Failure of every local polynomial-in-\(k\) bound near the classical bounce.

The large frequency \(w_*=ke^{ka/2}\) explains the nonuniformity. No finite inverse-level expansion at fixed frequency samples it. A normal-family or asymptotic-propagation argument that additionally assumes polynomial parameter growth excludes precisely this behavior and therefore adds substantive dynamical information.

## Distinction from the SYM expansion

For the actual current, the available higher-derivative result controls a finite order, beginning at \(\lambda^{-3/2}\), as recorded in [finite-coupling evidence](finite-coupling-evidence.md). It does not establish a complete physical-strip expansion with a remainder at every order, and supplies no bound on the continued response as a function of \(\lambda\).

Even the formal tree-level expansion is not naturally restricted to integer powers of \(\lambda^{-3/2}\). The type-II four-point dressing has

\[
\log\mathcal V
=2\sum_{m=1}^{\infty}\frac{\zeta(2m+1)}{2m+1}
\left(\frac{\alpha'}4\right)^{2m+1}
\bigl(s^{2m+1}+t^{2m+1}+u^{2m+1}\bigr),
\]

so its local expansion contains orders \(\alpha'^3,\alpha'^5,\alpha'^6,\ldots\). With \(\alpha'/L^2=\lambda^{-1/2}\), these correspond to several different half-integer powers. This formula, reviewed in [the amplitude calculation](string-amplitude-limit.md), does not prove that each order is nonzero in the selected thermal current channel. Nor does it rule out additional logarithmic or nonperturbative sectors in the complete response. Fixed-level massive-state dimensions have their own \(\lambda^{1/4}\) scaling; those spectral expansions cannot simply be substituted for a protected-current correlator expansion.

Accordingly, applying a parameter-growth theorem to SYM would require proving its precise asymptotic scale and remainders for this observable, in addition to the off-strip growth bound. The exact cigar calculation establishes why such a bound is nontrivial, not that SYM violates or satisfies it.
