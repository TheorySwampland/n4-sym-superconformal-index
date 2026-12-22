# An exact test on a finite interval of real frequencies

This is an equivalence for the original order of limits. It does not use thermal OPE convergence, growth outside the strip, meromorphicity, a retarded boundary distribution, or a rate of convergence in rank or coupling. It identifies a real-frequency cancellation that would decide [#116](../input/problem.md) in either direction. The cancellation for the actual finite-coupling theory remains to be determined.

## A test using derivatives in the strip

For an integer \(m\ge4\) put
\[
 L_m(w)=-\frac1m\log(1-w),\quad r_m(h)=1-e^{-mh},\quad k_m(h)=-\log r_m(h)\quad(h>0).
\]
Use the logarithm real on \(w<1\) in the unit disc. Define coefficients by the strip germ
\[
 b_{m,n}(\lambda)=[w^n]C_\lambda(1/2+iL_m(w))
 =\left.\frac1{n!}\prod_{j=0}^{n-1}\left(j+\frac{i}{m}\partial_z\right) C_\lambda(z)\right|_{z=1/2}.
 \tag{1}
\]
The identity follows by expanding the translation operator. Thus for each **fixed** \(m,n,\lambda\), the coefficient is also the ordinary limit in \(N\) of the same expression for \(C_{N,\lambda}\), by Cauchy's formula. Define
\[
 d_m(\lambda)=\limsup_{n\to\infty}\frac1n\log^+|b_{m,n}(\lambda)|,
 \qquad d_m=\limsup_{\lambda\to\infty,\ \lambda<\infty}d_m(\lambda).
\]
Here \(\log^+ x=\log\max(1,x)\). The coupling limsup is over the full real tail. The strip gives \(0\le d_m\le k_m(1/2)\).

**Theorem.** The proposition is equivalent to each of the following conditions.
\[
 \exists m\ge4:\quad d_m<k_m(1),
 \qquad\qquad \lim_{m\to\infty}e^m d_m=0 .
 \tag{2}
\]
If the proposition fails, \(d_m\ge k_m(1)>e^{-m}\) for every integer \(m\ge4\).

More generally let \(H\) be the supremum of heights \(h\) for which a common open neighborhood of \(1/2+i[0,h]\) attached to \(S\) works for all sufficiently large finite couplings. One may take a tube of constant positive width, by compactness. Then
\[
 H=\lim_{m\to\infty}-\frac1m\log d_m ,
 \qquad -\log 0=+\infty .
 \tag{3}
\]
The supremum may be infinite. The problem asks if \(H>1\).

**Proof.** For \(|w|<r_m(h)\), one has
\[
 -\log 2/m<\Re L_m(w)<h,\qquad |\Im L_m(w)|<\pi/(2m).
\]
If a common neighborhood works to height \(h\), its union with \(S\) includes the image for all sufficiently large \(m\). Consequently \(d_m\le k_m(h)\). There is no need for a common sup norm on that image.

Conversely, if \(d_m<k_m(h)\), choose \(d_m<c<k_m(h)\). On some whole coupling tail the Taylor series in (1) all have radius at least \(e^{-c}>r_m(h)\). Choose \(r_m(h)<r<e^{-c}\). The map \(w=1-e^{-m s}\), \(s=-i(z-1/2)\), takes the segment to \([0,r_m(h)]\). A fixed tube around it maps inside \(|w|<r\) by compactness. Composition with the series therefore defines holomorphic functions on this tube. They agree near the base point with the given strip germs. The tube and strip have connected intersection, which proves agreement on the overlap. For instance a radius \(\delta\) with \(m\delta e^{m\delta}<r-r_m(h)\) works by comparison with the nearest segment point. Taking \(h=1\) and decreasing \(\delta\) to \(1/8\) if needed proves the first converse.

If \(h<H\), the first argument gives \(d_m\le k_m(h)\) eventually. If \(h>H\), the converse forces \(d_m\ge k_m(h)\) for every \(m\). Since \(k_m(h)\sim e^{-mh}\), this proves (3). An admissible neighborhood at height one contains a neighborhood at some strictly greater height. This proves both equivalences and the strict dichotomy. In particular deciding whether \(H=1\) cannot be done by requiring holomorphy just below height one.

## Positivity with the actual ball prescription

In the thermal problem the real-time two-sided current is of positive type in time and space. For example, at finite volume the matrix element weights for a Hermitian current are \(Z^{-1}e^{-\beta(E_i+E_j)/2}|j_{ij}|^2\). The flat local limit preserves positivity of quadratic forms. At the half-period displacement the two insertions are separated. Spatial integration over a sharp ball by itself is not a positive Fourier projection. The following argument retains exactly the limit in the problem.

For a ball \(B_L\) take the spatially averaged current with factor \(|B_L|^{-1/2}\) on each insertion. Translation invariance weights the relative coordinate by the overlap fraction
\[
 a_L(r)=1-\frac{3r}{4L}+\frac{r^3}{16L^3}\quad(0\le r\le2L),
 \qquad a_L(r)=0\quad(r>2L).
\]
The resulting time kernel is positive definite. Smooth spatial approximations give the same kernel by separation. Its value is the integral of the original radius-\(s\) ball response against \(-a_L'(s)\,ds\) on \([0,2L]\). These are probability measures tending to zero on each bounded interval. Convergence of the stipulated ball integral gives exactly \(C_{N,\lambda}\) in the limit. Positivity passes next to the fixed-\(\lambda\) planar limit. Exchange of the two Hermitian insertions at half period gives evenness after spatial averaging.

By Bochner's theorem there is a finite even positive measure \(\mu_\lambda\) with
\[
 C_\lambda(z)=\int_{\mathbb R}e^{-i\nu z}\,d\mu_\lambda(\nu),
 \qquad \int e^{a|\nu|}\,d\mu_\lambda(\nu)<\infty\quad(0<a<1/2).
 \tag{4}
\]
For completeness the moments follow from strip holomorphy without an ultraviolet estimate. Integrate \((2-2\cos(t\nu))^j/t^{2j}\) and let \(t\to0\). The integral is a central difference with limit \((-1)^j C_\lambda^{(2j)}(0)\). Fatou first gives a finite \(2j\)-th moment and domination by \(|\nu|^{2j}\) then gives equality. Summing the nonnegative cosh series at \(a<1/2\) gives \(C_\lambda(ia)\). The Fourier integral now agrees throughout \(S\) by analytic uniqueness. In particular the half-period smearing used here is the one in the observable, with no extra subtraction.

## A linear frequency window

Write \((x)_n=x(x+1)\cdots(x+n-1)\). For \(m\) fixed the negative frequencies in (1) generate
\[
 \int_{\nu<0} e^{-i\nu/2}(1-w)^{|\nu|/m}\,d\mu_\lambda(\nu),
\]
holomorphic for \(|w|<1\), since \(\log 2/m<1/2\). An atom at zero contributes only to \(n=0\). The positive contribution is exactly
\[
 \int_0^\infty e^{-i\nu/2}\frac{(\nu/m)_n}{n!}\,d\mu_\lambda(\nu).
 \tag{5}
\]
This follows by differentiation at zero in the strip. No density is assumed.

Define for \(x>0\)
\[
 p_m(x)=(1+x)\log(1+x)-x\log x-mx/2,\qquad k=k_m(1).
\]
The superlevel set \(p_m\ge k/m\) is a compact interval \([a_m,b_m]\subset(0,\infty)\). Indeed \(p_m(0+)=0\), it is strictly concave and tends to \(-\infty\), with maximum \(k_m(1/2)>k\) at \(x=(e^{m/2}-1)^{-1}\). Set
\[
 T_{m,n}(\lambda)=
 \int_{mn a_m\le\nu\le mn b_m}
 e^{-i\nu/2}\frac{(\nu/m)_n}{n!}\,d\mu_\lambda(\nu).
 \tag{6}
\]
One may replace \(b_{m,n}\) by \(T_{m,n}\) in both tests in (2). The critical exponent and the dichotomy are unchanged.

To see this, for \(x=\nu/(mn)>0\), bound the positive coefficient of \((1-w)^{-nx}\) by evaluating on the circle of radius \(1/(1+x)\). This gives
\[
 (\nu/m)_n/n!\le
 e^{n[(1+x)\log(1+x)-x\log x]} .
\]
On the complement of the window, choose \(\eta>0\) small enough that \(p_m(x)+\eta mx\le 2k/m\). Such a choice is uniform in \(x\) there, by first using \(\eta<1/4\) and the negative linear tail, then compactness. The discarded positive contribution is at most
\[
 e^{2nk/m}\int_{\nu>0} e^{(1/2-\eta)\nu}\,d\mu_\lambda(\nu).
\]
Together with the negative-frequency radius this proves that the exponent of the difference is at most \(2k/m\) for each coupling. The prefactor may be arbitrarily large as a function of coupling. For the outer limsup of either coefficient sequence, the exponent is bounded by the maximum of the other exponent and \(2k/m\). Since \(2k/m<k\) and \(e^m 2k/m\to0\), both tests follow. If (3) is desired as well, use the wider window \(p_m\ge e^{-m^2}\) and the identical proof with discarded exponent \(2e^{-m^2}\).

## Calibration and limitation

The [classical benchmark](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/classical-benchmark.md) has principal part \(i\pi^2/[6(z-1/2-i)^3]\). For \(m\ge4\), \(|\Im L_m|<\pi/(2m)<1/2\) and \(\Re L_m>-\log 2/m\). The pole lattice therefore leaves only this pole on the first circle of convergence, at \(r=r_m(1)\). The next possible pole on the same vertical line has strictly greater height. Since \(1-L_m(w)\sim (e^m-1)(1-w/r)/m\), principal-part subtraction gives
\[
 b_{m,n}(\infty)=\frac{\pi^2m^3}{6(e^m-1)^3}\binom{n+2}{2}r^{-n}
 +O_m(n r^{-n}).
\]
The exponent is exactly \(k_m(1)\), and remains so after (6). This is a threshold check on the classical model only. At finite coupling (6) requires the phase of the true weighted measure. Using absolute values gives only the larger exponent \(k_m(1/2)\) under the strip estimate. A high-frequency expansion to bounded order, including the protected vacuum term, does not control this oscillatory integral to the required accuracy.
