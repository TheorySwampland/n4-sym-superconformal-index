# A single sine-weighted estimate suffices

**Result.** Under the fixed-rank local CFT hypotheses specified below, assume for each sufficiently large finite \(\lambda\) that along some unbounded sequence of ranks
\[
 \boxed{\quad \sup_N \sum_{\Delta,m}
 (5/6)^\Delta |\sin(\pi\Delta/2)|
 \big(|t_{1,N}(\Delta,m)|+|t_{2,N}(\Delta,m)|\big)<\infty .\quad}
 \tag{1}
\]
Here \(t_{A,N}\) are the coefficients of the local spatial components in [the real angular expansion](residue.md#a-real-ope-version), with identical dimensions and angular modes combined. Then [#116](../input/problem.md) holds. Neither a bound at dimension two nor a gap about two is required. All exactly even dimensions, including the lightcone poles, drop out of (1). The constant, sequence and spectrum may depend arbitrarily on the finite coupling.

The result is conditional. In particular the thermal input (1) is **unproved**. The argument also gives a weaker sufficient condition in terms of two functions below. It uses the physical-strip convergence from the question in an essential compactness argument, to exclude an unbounded coefficient of a meromorphic term.

## Local setting

Set \(\beta=1\). At each fixed rank use the local radial sewing and causal transfer assumptions in [the local note](local.md), three-dimensional rotation covariance and the positive spatial vector decomposition in [the screening note](screening.md#two-densities), physical-time positivity and translation invariance of separated current correlators, and the ordinary conserved-current OPE with the four-dimensional unitary spin bounds. These are inputs about the finite-rank CFT. Uniform estimates are derived below, not assumed as part of finite-rank reconstruction. The only physical limits used are the ones in the question.

Let \(G_{ij}\) be the spatial Euclidean current two-point tensor. Put
\[
 B_i=\epsilon_{iab}\partial_a j_b,\quad
 K_N(\tau,r)=\sum_i\langle B_i(\tau,\mathbf x)B_i(0)\rangle,\quad
 r=|\mathbf x|,\qquad P_N(\tau)=C_{N,\lambda}(z),\quad\tau=1/2+iz .
\]
Translation invariance gives the exact identity
\[
 K_N=-\nabla^2 G_{ii}+\partial_i\partial_jG_{ij}.
 \tag{2}
\]
The curl is used to analyze the specified current. In the end it is removed by an integration identity. All operations are on separated correlators.

For a smooth test \(h\) supported in \(0<\tau<1\) with \(\int h=0\), one has
\[
 4\pi\int_0^\infty r^4 dr\int h(\tau)K_N(\tau,r)\,d\tau
 =-12\int h(\tau)P_N(\tau)\,d\tau .
 \tag{3}
\]
Indeed, on a ball integrate (2) against \(r^2\). The two derivatives of the weight give \(-6 G_{ii}+2G_{ii}\), and spatial rotation gives the three equal integrated components. At the origin the real Euclidean times are separated. At infinity the mean-zero test eliminates the static term, and the remaining spatial transfer terms and their derivatives decay exponentially by \(E\ge|\omega_n|\ge2\pi\). Polynomial surface weights are harmless. On the right use the assumed local uniform ball limit. This proves (3), without assigning a value to a separate static spatial integral. In particular one can use \(h\) equal to the second derivative of an arbitrary compactly supported test, or differentiate the separated identity twice in time.

## The transfer spectrum of the curl

At nonzero spatial separation the transverse spatial vector measure \(d\sigma_{T,n}(M^2)\) contributes to (2) through
\[
 (|\mathbf k|^2\delta_{ij}-k_i k_j)G_{ij,n}(\mathbf k)
  =\int \frac{2|\mathbf k|^2}{|\mathbf k|^2+M^2}\,d\sigma_{T,n}(M^2)
       \quad \text{modulo contacts}.
\]
This notation specifies the separated transform of the kernel even when subtractions are needed. Every longitudinal gradient is killed. The constant from the numerator division has support at \(\mathbf x=0\). The remaining Yukawa kernel gives, for \(r>0\),
\[
 -K_N(\tau,r)=\frac1r\sum_{n\in\mathbb Z}e^{i\omega_n\tau}
     \int_{[|\omega_n|,\infty)}e^{-Mr}\,d\zeta_{N,n}(M),
 \qquad d\zeta_{N,n}=\frac{M^2}{2\pi}\,d\sigma_{T,n}(M^2)\ge0 .
 \tag{4}
\]
In (4) the measure is pushed forward to \(M\). A static massless gradient and a zero-momentum state of the spatial vector have zero curl. The contact prescription in individual Matsubara kernels is never used to integrate a singular term at \(r=0\). In particular (3) was proved directly in position space.

With \(F_N(r)=-K_N(0,r)\), Tonelli gives
\[
 F_N(r)=\int_0^\infty e^{-Er}w_N(E)\,dE,\qquad
 w_N(E)=\sum_n\zeta_{N,n}([0,E]).
 \tag{5}
\]
This density is nonnegative and nondecreasing. Positivity has opposite signs in the two channels. \(K_N\) is a sum of autocorrelations of Hermitian spatial curls in physical time, while \(-K_N\) has the positive transfer representation (4). The sign in (4) comes from the separated spatial Laplacian.

## What is needed on the logarithmic cover

The proof below uses just the following two estimates at the chosen coupling and ranks.

* On the logarithmic bidisc \(0<|Z|,|W|<5/6\), \(Z=\tau+ir,\ W=\tau-ir\), the one-turn differences in each coordinate of \(K_N\) are locally bounded.
* For some \(b>0\) on \(0<|r|<b,\ \Re r>0\),
\[
 F_N(r)=H_N(r)+a_N r^{-4}+b_N r^{-2}+D_N(r),\qquad
 |D_N'(r)|\le C |r|^{-k},
 \tag{6}
\]
where \(H_N\) is even holomorphic on the whole small disc. There is **no** assumed bound on \(H_N,a_N,b_N\). The exponent \(k\) and constant \(C\) do not depend on rank. The remainder is holomorphic on this half-disc.

Here is why (1) implies both. Write the spatial tensor in terms of \(L=G_{11}\) and \(T=G_{22}\) at separation along \(x_1\). The diagonal contractions only use its symmetric part. In any direction this part is \(\delta_{ij}T+x_i x_j(L-T)/r^2\). Direct differentiation in (2) gives
\[
 K_N=-2T''+(2L'-6T')/r+2(L-T)/r^2
 \tag{7}
\]
with radial derivatives. The local radial expansion of a component contains \(Z^{(\Delta-6+m)/2}W^{(\Delta-6-m)/2}\) with \(m\) even and \(|m|\le\Delta+2\). A turn has multiplier \(e^{i\pi\Delta}\), so (1) bounds the differences on every compact, also after differentiation by a radius margin. The apparent denominators at \(Z=W\ne0\) in (7) are removable. Rotations give \(L-T=O(r^2)\) and evenness in \(r\) at each dimension, also after turns since the phase is common at each dimension. Alternatively take the radial expansion of the local curl itself and use Cauchy's estimate on the boundary of a small transverse disc about the apparent pole.

At \(\tau=0\) put \(L_\Delta=\sum_m i^m t_{1,N}(\Delta,m)\) and \(T_\Delta=\sum_m i^m t_{2,N}(\Delta,m)\). Equation (7) gives the \(\Delta\)-term
\[
 K_{N,\Delta}(0,r)=
 2(\Delta-5)\,[L_\Delta-(\Delta-5)T_\Delta]\,r^{\Delta-8}.
 \tag{8}
\]
The identity has known coefficient (\(-40r^{-8}\) in \(K_N\)) and can be put in \(D_N\). In a fixed neighborhood of 2 such as \(|\Delta-2|<1/2\), the only contributing thermal primaries are scalars. Indeed a rotation singlet requires a symmetric traceless representation of the four-dimensional rotation group, a nonzero spin has dimension at least three, and translation descendants have zero one-point functions. For a scalar, current conservation fixes \(L_\Delta/T_\Delta=3/(\Delta-3)\) in the sense of the linear identity, including if both vanish. To see it, differentiate the tensor \((x^2)^{(\Delta-6)/2}(\delta_{\mu\nu}-q x_\mu x_\nu/x^2)\), which gives \(q=(6-\Delta)/(3-\Delta)\). Thus
\[
 L_\Delta-(\Delta-5)T_\Delta
 =-\frac{(\Delta-2)(\Delta-6)}{\Delta-3}\,T_\Delta .
\]
The entire near-two contribution is bounded by (1) with a fixed inverse power at zero, including after a derivative. The exact dimension-two tensor is a gradient and its curl vanishes. No division at \(\Delta=3\) is used.

Outside that neighborhood and below dimension three, nonidentity terms are controlled directly by (1). At \(\Delta\ge3\) round to the nearest even \(\Delta_0\), ties upwards, **only in the power of \(r\)** in (8). The derivative of the rounding error is bounded by a polynomial in \(1+\Delta\) times \(|\sin(\pi\Delta/2)|\,|r|^{\Delta-10}(1+|\log|r||)\), multiplied by \(|L_\Delta|+|T_\Delta|\). This follows from \(|\Delta-\Delta_0|\le|\sin(\pi\Delta/2)|\) and one integration in the exponent. Taking a strict smaller radius than \(5/6\) controls the sum by (1). The remaining even series at each rank has only the two negative powers in (6) and an even holomorphic part. This proves (6).

## Excluding unbounded coefficients in (6)

Use a real even smooth compactly supported \(a=\varphi*\varphi\) as in [the positive transfer test](residue.md#transfer-bound-from-1), with \(\widehat a\ge0\), strictly positive on \([-1,1]\) and support of \(a\) well inside \((-b,b)\). Pair \(-F_N'(\epsilon+it)\) with \(L a(Lt)\) and pass to \(\epsilon\downarrow0\). The even analytic part gives zero, the remainder is bounded by Taylor subtraction on the real interval followed by deformation of its polynomial terms to a right semicircle, and the two poles are elementary Laplace transforms. Explicitly, for all \(L\ge1\),
\[
 \begin{aligned}
 \mathcal M_N(L)&=\int_0^\infty E\widehat a(E/L)\,w_N(E)\,dE\\
 &=\tfrac16 a_N L^5 I_4+b_N L^3 I_2+O((1+L)^{k+2}),\qquad
 I_j=\int_0^\infty x^j\widehat a(x)\,dx>0 .
 \end{aligned}
 \tag{9}
\]
The error constant is independent of rank. Increase \(k\) to an integer at least one if necessary.

Suppose \(d_N=|a_N|+|b_N|\to\infty\) on a subsequence. Divide all covariances and measures by \(d_N\), using a tilde for the resulting objects. Take a further subsequence so that \((a_N,b_N)/d_N\to(\alpha,\gamma)\) with \(|\alpha|+|\gamma|=1\). The normalized moments are uniformly polynomial in \(L\). From monotonicity,
\[
 \widetilde w_N(L)L^2\le C_0\widetilde{\mathcal M}_N(2L)\qquad(L\ge1)
 \tag{10}
\]
by integration over \([L,2L]\). Hence there is a uniform polynomial bound on the cumulative masses, including near zero, and we may pass vaguely to nonnegative measures \(\zeta_{*,n}\) on \([0,\infty)\) for all \(n\) at once. The gap is preserved. Only finitely many labels occur below any fixed mass. The cumulative functions converge at continuity points, and the rapid decay of \(\widehat a\) allows passage to the limit in (9). Writing \(w_*=\sum_n\zeta_{*,n}([0,E])\), we obtain
\[
 \mathcal M_*(L)=\tfrac16\alpha L^5 I_4+\gamma L^3 I_2,\qquad
 w_*(L)=O(L^3)\quad(L\ge1).
 \tag{11}
\]
Here the last estimate uses (10) for the limiting positive measure. It improves on the prelimit polynomial bound since the remainder disappeared after division.

For \(r>0\) use these limiting measures in (4) to define \(K_*\). Convergence of \(\widetilde K_N\) holds uniformly on compact positive \(r\)-intervals for real \(\tau\), by the polynomial bounds. We also have a uniform bound down to \(r=0\) for \(\tau\) in any compact interval \(J\subset(0,1)\). Indeed for \(|r|\) less than the distance of \(J\) from the strip ends, the local radial lift gives holomorphy for each rank. On a smaller circle \(|r|=r_0\), (4)–(5) on \(\Re r>0\) and evenness on \(\Re r<0\) give a common polynomial bound in \(1/|\Re r|\) by (10). Multiplication by \((1+r^2/r_0^2)^l\) for sufficiently large \(l\) absorbs the two exceptional points, giving the desired bound on \(|r|\le r_0/2\) by the maximum principle. The matching on these half-discs follows first on positive or negative real \(r\) and then by holomorphic uniqueness.

Take the limit in (3) after division by \(d_N\). The right hand side vanishes by the given physical-strip convergence. On the left the bound just proved controls the origin, while the mean-zero test and the gap give a common exponentially decreasing tail. Therefore the limiting left hand side is zero for every such test. By (11),
\[
 \sum_{n\ne0}\int M^{-4}\,d\zeta_{*,n}(M)<\infty .
 \tag{12}
\]
Indeed the gap removes zero and the dyadic shell bound is \(O(2^{-j})\). The nonstatic part of the limiting spatial moment is thus the absolutely convergent Fourier series
\[
 -24\pi \sum_{n\ne0}e^{i\omega_n\tau}\int M^{-4}\,d\zeta_{*,n}(M).
 \tag{13}
\]
The coefficient uses \(\int_0^\infty r^3e^{-Mr}dr=6/M^4\). This continuous periodic function annihilates all mean-zero tests in \((0,1)\). It is constant on that interval, hence constant everywhere, and all displayed Fourier coefficients vanish. Positivity shows that every nonstatic limiting measure is zero.

The remaining static term would give
\(-K_*(\tau,r)=r^{-1}\int e^{-Mr}d\zeta_{*,0}(M)\).
Any nonzero positive measure would force divergence at \(r=0\), in contradiction to the established bound on \(J\). This also excludes an atom at mass zero created in the limit. Thus \(w_*=0\), and (11) at two distinct \(L\)'s gives \(\alpha=\gamma=0\). The contradiction proves boundedness of both Laurent coefficients in the original family.

## Back to the physical strip

Equations (9) and (10) now give uniform polynomial control of the actual transfer measures. Equation (4) gives local boundedness in \(M_{+-},M_{-+}\), with at most polynomial growth at the real edge. The same circle estimate at fixed real \(\tau\), centered at any allowed purely imaginary \(r\), bounds \(K_N(\tau,r)\) inside \(|r|<\min(\tau,1-\tau)\). Physical-time positivity of the current curls gives the positive physical product bound by [the exponential moment argument](residue.md#why-the-physical-tubes-are-bounded), using \(K_N\) in place of \(-f_{A,N}\). The negative product follows by exchange. The [branch theorem](branch.md) therefore gives local boundedness throughout the lifted bidisc, by rescaling to any fixed radius below \(5/6\). Here all tubes can be shrunk by the same positive dilation because the strip and transfer conditions still hold there. The one-turn bounds also give bounded differences for any finite number of turns by telescoping.

Finally take two time derivatives of (3) in the sense of testing against \(h=\phi''\). Continue
\[
 -P_N''(\tau)=\frac{\pi}{3}\int_0^\infty r^4\,\partial_\tau^2 K_N(\tau,r)\,dr
\]
by the contour in [the spatial integral theorem](cross.md), using radius \(0.83\) as in [the smaller-radius geometry](rank.md#one-real-radius-and-averaged-dimension-cutoffs). The new polynomial \(r^4\) is harmless by the gap on nonstatic modes. Differentiation is controlled on the local arm by Cauchy estimates and on the transfer arm by \(\omega_n^2\le E^2\). The prescribed planar strip derivative is the unique limit on the overlap. Gluing and integrating twice extend the original \(C_\lambda\). This completes the conditional implication.

The argument excluded a potential loss in regular even-dimensional sectors using positivity of a different local observable and the given planar strip limit. It yields no uniform estimate for noninteger thermal branch data by itself.
