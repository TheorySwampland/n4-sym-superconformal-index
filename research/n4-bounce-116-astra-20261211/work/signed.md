# A signed estimate for one scalar distribution

The [curl argument](curl.md) can be carried out without absolute summability and without a separate estimate on either spatial current polarization. The new input is a distribution of **real** Euclidean OPE data. In particular arbitrarily large, oppositely signed coefficients at a splitting degeneracy can combine into finite derivatives of delta functions.

## Statement

Use the local and spectral hypotheses of [the curl argument](curl.md#local-setting). Let \(K_N\) be the spatial curl autocorrelation trace in that note. For \(\tau=\rho\cos\varphi,\ r=\rho\sin\varphi\), define the angular coefficients at each fixed rank by
\[
 K_N=\rho^{-8}\sum_{\Delta,m} c_N(\Delta,m)\rho^\Delta e^{im\varphi},
 \quad m\in 2\mathbb Z,\quad |m|\le\Delta+4.
 \tag{1}
\]
Here \(c_N(\Delta,m)\) denotes an OPE coefficient, not a central charge. Real angles are used in defining it. At a given dimension the vacuum pair rotation has plane weights of magnitude at most \(\Delta\), with up to four further vector or derivative indices. Parity of the modes follows from exchanging the identical insertions. Equivalently each term is a product of powers of \(Z,W\) with exponents \((\Delta-8\pm m)/2\). At each fixed rank, the series with a strict radius margin is absolutely convergent by the same radial argument as for the current.

Set \(R=5/6\). Define on \(\mathbb R\times\mathbb Z\)
\[
 \mathcal B_{N,R}=\sum_{\Delta,m}
 R^\Delta \sin(\pi\Delta/2)\,c_N(\Delta,m)\,\delta_{(\Delta,m)} .
 \tag{2}
\]
The following condition at each sufficiently large finite coupling suffices for [the proposition](../input/problem.md).
\[
 \boxed{\quad
  \exists\,N_j\to\infty\quad
  \forall\,\phi\in\mathcal S(\mathbb R\times\mathbb Z),\quad
  \sup_j|\langle\mathcal B_{N_j,R},\phi\rangle|<\infty .
 \quad}
 \tag{3}
\]
The same sequence is used for all tests at a given coupling. It need not be common to different couplings. No bounds on unsigned total variation, on the exactly even levels, or on any low-dimensional amplitude are assumed. The remaining input (3) is **not proved** for the plasma.

The test space consists of functions smooth in the real variable whose derivatives decay faster than any power jointly in both variables. By uniform boundedness on this Fréchet space, (3) gives a common bound by a constant times a finite sum of seminorms
\[
 \sup_{x,m}(1+|x|+|m|)^d |\partial_x^l\phi(x,m)|,\quad 0\le l\le d .
 \tag{4}
\]
One sufficient real-variable check is polynomially weighted integrability, uniform on the sequence, of the negative angular Sobolev norm of the dimension partial sums of (2). This follows by integrating the derivative of the test against those partial sums, as in [the averaged rank estimate](rank.md). One can alternatively bound a higher primitive in the dimension variable and integrate by parts more times.

## What (3) controls

The turn difference in \(Z\) or \(W\) has multiplier \(2i e^{i\pi\Delta/2}\sin(\pi\Delta/2)\). On a compact part of the logarithmic bidisc of radius \(R\), the remaining test has a common bound in (4), including after fixed derivatives in the coordinates. Indeed with \(x\) replacing \(\Delta\), multiply the test by smooth cutoffs to \(x\ge-1\) and \(|m|\le x+5\), equal to one on the support of (2). Terms at large \(x\) have exponential decay since
\[
 |\rho| e^{|\Im\varphi|}=\max(|Z|,|W|)<R .
\]
Derivatives in \(x\) cost bounded logarithms on compacta. This proves the required uniform control of the turns.

For use near zero we need a smooth version of rounding. Fix a smooth even cutoff \(\chi\) equal to one for \(|x|\le1/4\) and zero for \(|x|\ge 2/5\). Outside the identity take \(x\ge1\). Retain the analytic even powers
\[
 \sum_{j=2,4,\ldots}\rho^j\chi(x-j)
\]
in place of \(\rho^x\), putting the difference in a remainder. This division is smooth:
\[
 Q_\rho(x)=
 \frac{\rho^x-\sum_{j=2,4,\ldots}\rho^j\chi(x-j)}{\sin(\pi x/2)} ,
 \qquad x\ge1.
 \tag{5}
\]
In \(|x-j|\le1/4\) use
\[
 \rho^x-\rho^j=(x-j)\log\rho\int_0^1 \rho^{j+t(x-j)}dt .
\]
The quotient of \(x-j\) by the sine has uniformly bounded derivatives there. On the rest of the support the denominator is bounded away from zero. Thus for \(0<|\rho|\le b<R,\ |\arg\rho|\le\pi\), the \(l\)-th \(x\)-derivative is bounded by \(C_l|\rho|^{x-2/5}(1+|\log|\rho||)^{l+1}\). One \(\rho\)-derivative costs a further factor \(C_l(1+x)/|\rho|\). One can extend the test smoothly through \(x=1\) with a cutoff supported in \(x>1/2\). Multiplying (5) by \(R^{-x}e^{im\varphi}\) for real \(\varphi\), and the same angular cutoff as before, gives a bound by a fixed inverse power of \(|\rho|\) in (4). The error in \(K_N\) and its first radial derivative are therefore uniformly polynomial at the puncture and uniformly bounded on each fixed small radial circle for real angles. The identity of fixed coefficient is placed in this error.

## The special angular shape at dimension two

Near two, only a scalar can have a nonzero homogeneous thermal one-point function. Use the conserved scalar tensor from [the calculation of the curl](curl.md#what-is-needed-on-the-logarithmic-cover). If \(n=\Delta-6\), modulo a spatial gradient in each index the tensor is
\[
 T_\Delta\frac{\Delta-2}{\Delta-3}\delta_{ij}\rho^n .
\]
This follows by differentiating \(\rho^{n+2}\) twice and discarding the pure gradient after applying the curl. Thus its contribution to (1) before the angular expansion is proportional to
\[
 \nabla_{\mathbf x}^2 \rho^n
 =3n \rho^{\Delta-8}\left(1+\frac{\Delta-8}{3}\sin^2\varphi\right).
 \tag{6}
\]
The angular factor in parentheses is normalized to one at zero angle. At two it becomes \(\cos(2\varphi)\). When retaining the rounded term with \(j=2\), freeze this angular factor too. Its error divided by \(\sin(\pi\Delta/2)\) is smooth with bounded derivatives on the cutoff since the numerator is \((\Delta-2)\sin^2\varphi/3\). The overall coefficient at that dimension is \(\sum_m c_N(\Delta,m)\), so this error is controlled directly by (3). No estimate on the underlying scalar current Wilson coefficient is needed.

Consequently for real angles and small \(\rho\), with control also on the half-disc in \(\rho\), we have
\[
 K_N(\rho,\varphi)
 = A_N \rho^{-6}\cos(2\varphi)
   +\rho^{-8}\sum_{j\ge4,\ j\ {\rm even}}\rho^j H_{j,N}(\varphi)
   +D_N(\rho,\varphi).
 \tag{7}
\]
Here \(D_N\) has the uniform bounds just proved. The power series after factoring its first power converges at each fixed rank with any strict margin by radial sewing. There is as yet no rank bound on any of the rounded coefficients.

## A normalized limit removes the last pole

For \(F_N(r)=-K_N(0,r)\) in the time-radius notation, (7) gives the two poles in [Eq. (6) of the curl argument](curl.md#what-is-needed-on-the-logarithmic-cover) and the extra term \(A_N r^{-6}\). Write the other two coefficients as \(a_N,b_N\). If their joint size \(d_N=|A_N|+|a_N|+|b_N|\) is unbounded, normalize by \(d_N\) on a subsequence with \(d_N\to\infty\). Let the limiting normalized coefficients be \(A,\alpha,\gamma\), whose absolute values sum to one. The transfer moment calculation there gives
\[
 \mathcal M_*(L)=A L^7 I_6/120+\alpha L^5 I_4/6+\gamma L^3 I_2 .
 \tag{8}
\]
All prelimit polynomial estimates, vague extraction, passage to the test identity and local bounds at real positive Euclidean time in that argument still apply. At this point one only has \(w_*(L)=O(L^5)\). In particular one **cannot** yet use the summability of the nonstatic spatial moments.

Instead apply [the two-direction branch theorem](branch.md) to the normalized families. Their transfer densities have a uniform polynomial bound by (9)–(10) of [the curl argument](curl.md#excluding-unbounded-coefficients-in-6), now with the extra seventh power. This gives both physical products by the same circle and positivity argument as there. The turn differences are bounded, in fact tend to zero by (3). We obtain local boundedness throughout the lifted bidisc of any fixed radius below \(R\). In particular the normalized left side of (7) is uniformly bounded on a fixed small \(|\rho|=b\) for the compact ranges \(-\pi\le\arg\rho,\varphi\le\pi\). Subtract its normalized first term and error. The maximum principle for the even series **after removing its first power** bounds the normalized sum with prefactor \(\rho^{-8}\) by \(C|\rho|^{-4}\), uniformly in the real angle on the smaller disc. The normalized error tends to zero for each fixed nonzero \(\rho\). Taking the transfer limit for real \(r>0\) gives the estimate
\[
 K_*(\tau,r)=A\,\frac{\tau^2-r^2}{(\tau^2+r^2)^4}
     +O((\tau^2+r^2)^{-2})
 \qquad(0<\tau^2+r^2<b^2).
 \tag{9}
\]
In this estimate the constant is uniform as \(\rho\) tends to zero **after** taking the limit.

For \(0<\delta<b/2\) the function
\[
 J(\tau)=\int_0^\delta r^4 K_*(\tau,r)\,dr+
 \int_\delta^\infty r^4 K_{*,{\rm nonstatic}}(\tau,r)\,dr
\]
is continuous on \(0<\tau<1\) and is constant there. Indeed it annihilates every mean-zero test by (3) of [the curl argument](curl.md#local-setting) divided by \(d_N\), using the prescribed strip convergence. Passage to the limit on \(0<r\le\delta\) uses the uniform bound at time arguments on the compact support of the test, and the other integral has uniform exponential decay. The second integral stays bounded even as \(\tau\downarrow0\). In the first integral the error in (9) has bounded moment since \(r^4/(\tau^2+r^2)^2\le1\). But
\[
 \int_0^\delta r^4\,\frac{\tau^2-r^2}{(\tau^2+r^2)^4}\,dr
 =-\frac{\pi}{8\tau}+O_\delta(1).
\]
This follows by scaling \(r=\tau t\) and subtracting the two beta integrals \(\pi/32\) and \(5\pi/32\). Hence \(A=0\).

Equation (8) now gives \(w_*(L)=O(L^3)\). The absolute convergence, Fourier uniqueness and static exclusion in [the curl argument](curl.md#excluding-unbounded-coefficients-in-6) force the entire limiting measure to vanish, whence \(\alpha=\gamma=0\) as well. This contradiction bounds the three coefficients jointly. Returning to the unscaled sequence, [the same integration step](curl.md#back-to-the-physical-strip) extends the original strip limit. This proves (3) sufficient, with no uniform bound in coupling.

## Interpretation of the remaining input

An opposite pair \(M(\delta_d-\delta_{d+\eta})\) in (2) costs \(O(M|\eta|)\) on tests with bounded first derivative, in contrast to \(2M\) in total variation. Higher compensated clusters are covered by a finite number of derivatives in (4). Even for such smoothed data the needed bound has to hold at high dimension **and** through all trace orders, for the physical thermal expectation. The vacuum OPE norm and fixed-level factorization do not establish it.
