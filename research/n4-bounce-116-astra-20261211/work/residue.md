# A sufficient estimate modulo analytic thermal terms

At each fixed finite coupling suppose the ordinary finite-rank local CFT inputs of [the local note](local.md) hold for the diagonal spatial components. Also use physical-time spectral positivity with spatial translations, as for a Hermitian current in a Gibbs state. All estimates below may be restricted to one unbounded sequence of ranks depending on the coupling.

Let the separation be on the \(x_1\) axis. Write \(g_{A,N}=G^E_{AA}\) for \(A=1,2\) (longitudinal and one tangential component), \(Z=\tau+ir,\ W=\tau-ir\), and
\[
 f_{A,N}=-\partial_\tau^2g_{A,N},\qquad
 \sigma_1=-1,\quad \sigma_2=1 .
\]
The transfer spectral measure of \(\sigma_A f_{A,N}\) is positive, with \(E\ge|\omega_n|\ge2\pi\), because the derivative kills the zero mode. In physical time it is \(-f_{A,N}\) that has a positive two-sided spectral weight. The two signs serve different reflections.

## Main implication

The following two estimates suffice for the full \(1/8\) extension.

1. For both components the one-turn differences of \(f_{A,N}\) in \(Z\) and in \(W\) are locally bounded on the logarithmic unit bidisc, uniformly on the chosen sequence.
2. On \(\tau=0,\ \Re r>0,\ |r|<r_0<1\), the function \(F_{A,N}(r)=\sigma_A f_{A,N}(0,r)\) can be written
\[
 F_{A,N}(r)=H_{A,N}(r)+B_{A,N}(r),
 \qquad |B_{A,N}'(r)|\le C |r|^{-k}.
 \tag{1}
\]
Here \(H_{A,N}\) is even and holomorphic on \(|r|<r_0\). No bound on it is needed. The constants in (1) are independent of rank, and \(B_{A,N}\) is holomorphic in the open half-disc. One may replace (1) by a polynomial bound on \(F_{A,N}(s)\) for small positive real \(s\).

The second item retains poles invisible to monodromy. For instance the identity is a single-valued meromorphic term and has a fixed coefficient. The theorem does not assume a uniform bound on the analytic part of the local OPE, nor the existence of a local planar correlator.

### Transfer bound from (1)

Drop the indices. Positivity gives \(F(r)=\int e^{-Er}d\mu(E)\), \(E\ge2\pi\). Choose a real even smooth function \(\varphi\) of sufficiently small compact support and nonzero integral. For \(a=\varphi*\varphi\) its Fourier transform is nonnegative and bounded below by a positive constant on \([-1,1]\), after scaling the support down. Write \(a_L(t)=L a(Lt)\) and assume \(L\ge1\). Then
\[
 \lim_{\epsilon\downarrow0}
 \int a_L(t)(-F'(\epsilon+it))\,dt
 = \int E\widehat a(E/L)\,d\mu(E)
 \tag{2}
\]
by monotone convergence on the spectral side. The \(H'\) integral tends to zero by oddness, separately for each rank. There is no passage of a bound for \(H\) through the limit.

To estimate the \(B'\) integral choose \(0<b<r_0/2\) containing the support of \(a\) in \((-b,b)\). Increase \(k\) to an integer at least one. Subtract the Taylor polynomial of \(a_L\) of degree \(k\) at zero on \([-b,b]\). The remainder is bounded by \(C_a L^{k+2}|t|^{k+1}\), giving an integrable uniform estimate by (1). For the polynomial integral, the factor \(t^j\) is \(((r-\epsilon)/i)^j\) on the original segment. Bend that segment to the right semicircle centered at \(\epsilon\) of radius \(b\). It stays away from zero, so (1) gives \(O_a(L^{k+1})\) for the polynomial contribution. This proves \(\mu([2\pi,L])\le C'(1+L)^{k+2}\) by (2) and the gap. In particular the positive Laplace transform is uniformly polynomial as \(s\downarrow0\). The same bound with \(s=\min(\Im Z,-\Im W)\) controls the opposite half-plane products, with the reversed signs on the other one.

### Why the physical tubes are bounded

At real \(0<\tau<1\) the function \(r\mapsto f_{A,N}(\tau,r)\) is holomorphic for \(|r|<\min(\tau,1-\tau)\) by the local lift. For \(\Re r\ne0\) in this disc its absolute value is bounded by the transfer estimate at \(|\Re r|\). At \(\Re r=0\) use a small circle centered there and multiply by a sufficiently high power of the polynomial vanishing at its two intersections with the imaginary axis, as in [the line argument](branch.md#preliminary-extension). This gives a uniform local bound throughout the indicated discs, also with \(\tau\) in real compact intervals and \(r\) staying a fixed distance inside.

For fixed real \(\tau\), the kernel \(-f_{A,N}(\tau,r)\) on the real spatial line is the Fourier transform of a positive momentum measure. In the thermal representation the second time derivative multiplies the integrand by the square of the energy difference. Evenness in \(r\) follows by spatial rotations. As in [the moment argument](window.md#positivity-with-the-actual-ball-prescription), holomorphy at \(r=0\) identifies the exponential moments all the way to \(|\Im r|<\min(\tau,1-\tau)\) by the nonnegative cosh series. In the joint energy-momentum representation, imaginary parts of \(\tau\) and real parts of \(r\) only add phases. Hence
\[
 |f_{A,N}(\tau,r)|\le -f_{A,N}(\Re\tau,i\Im r)
 \quad (0<\Re\tau<1,\ |\Im r|<\min(\Re\tau,1-\Re\tau)).
\]
This is precisely the positive physical product \(P_+\) of [the branch theorem](branch.md). Exchange gives \(P_-\), and the agreement with the transfer products follows from the real Euclidean overlaps. Thus item 1 and that theorem now give local boundedness on the lifted bidisc.

### Integration

Apply [the cross construction](cross.md) to each component. Replace the trace factor \(f_N\) in its integral by \(f_{1,N}+2 f_{2,N}\) by spatial rotation of the original ball integral. The signs of the transfer measures are immaterial to the contour once their absolute bounds have been established. The result extends \(-P_N''\) normally along the selected ranks. Its unique limit agrees with \(C_\lambda''\) in the \(z\) convention on the strip overlap. The two integration constants come from that strip. If the hypotheses hold for all sufficiently large finite couplings this proves the precise original assertion.

## A real OPE version

Here is one way of checking the two estimates. For fixed \(N\), expand the two components separately in the rotation plane,
\[
 g_{A,N}(Z,W)=
 \sum_{\Delta,m} t_{A,N}(\Delta,m)
 Z^{(\Delta-6+m)/2}W^{(\Delta-6-m)/2}.
 \tag{3}
\]
The Fourier mode \(m\) of the direction is even by simultaneous reversal. Both signs occur. \(|m|\le\Delta+2\) suffices, since each vector index contributes at most one in addition to the radial state rotation. Degeneracies are grouped before absolute values. The fixed-rank series converges normally with any strict radius margin by radial sewing and Cauchy–Schwarz, including the polynomial multiplicity in the angular projection.

Define
\[
 d(\Delta,m)=\min\big(1,\operatorname{dist}(\Delta,\ 6+|m|+2\mathbb Z_{\ge0})\big).
\]
Suppose, for \(A=1,2\) and each \(0<R<1\),
\[
 \sup_N\sum_{\Delta,m}|t_{A,N}(\Delta,m)| R^\Delta d(\Delta,m)<\infty .
 \tag{4}
\]
Then items 1 and 2 hold. If \(d<1\), replace \(\Delta\) in the two powers by the nearest point \(\Delta_0\) of the displayed progression. This makes both exponents nonnegative integers. The resulting sum for these terms is a holomorphic function of the ordinary bidisc at each rank by (3) and the bounded displacement. Its coefficients may be unbounded across ranks. It is even under simultaneous sign reversal and symmetric under \(Z\leftrightarrow W\) since the rounding is unchanged under \(m\mapsto-m\). Keep the difference of the two terms in a remainder, and keep the whole term there for \(d=1\).

On a compact lifted bidisc the difference has a factor \(d\) by integrating the dimension derivative, which inserts \((\log Z+\log W)/2\). The negative exponents are bounded below by \(-4\), and the finite displacement can cost at most an additional half power. A larger radius below one absorbs all fixed derivative factors. Thus (4) gives locally bounded remainders and branch differences, also after \(-\partial_\tau^2\). At \(Z=ir,W=-ir,\ \Re r>0\), bounded arguments and (4) give the derivative in (1) at most \(C|r|^{-10}(1+|\log|r||)\) for small \(|r|\): the undifferentiated total degree is \(\Delta-6\), the displacement costs at most one, and three derivatives cost three powers. The analytic sum gives the even \(H\). This proves the assertion.

In particular (4) does not charge any term that is an ordinary Taylor monomial, however large its coefficient. For twists in the direction variable \(\Delta-|m|\ge6\), the weight is comparable to \(|\sin(\pi\Delta/2)|\), the factor in [the vacuum norm](vacuum.md). Terms of lower directional twist, including poles with trivial monodromy, are retained. For the individual current components the vacuum norm argument uses the corresponding product instead of the contracted trace. A plane half-turn changes both component signs or neither, so the same double-discontinuity proof applies.

**Missing estimate.** Neither (4) nor the two weaker items above have been proved uniformly in rank for the given finite-coupling SYM plasma. In particular the vacuum bound has no information about the factor multiplying the vacuum coefficient in the thermal state. This argument removes the need for a separate estimate on the regular Taylor part once the stated residual data are controlled.
