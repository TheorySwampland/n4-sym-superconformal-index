# Triangle circle gluing

Date: 2026-10-22. The complete rank-two triangle–spectator pairing on the original trace circle has a regulator-uniform operator norm on a fixed analytic source annulus. Its exact Fourier functional is a one-sided Hardy multiplier of order three. In particular, the constant-source period is exactly \(2\sqrt2\,\mathcal A_\triangle\), so the divergent endpoint terms of a clipped arc cancel against its actual complementary arcs.

The full physical source and original-root Fourier marks remain unchanged. A noninteger real-FI phase has an explicit seam term before the trace is imposed; it cannot be replaced by an integer compact-trace mode. The centered rank-two full square is a special case in which the final real zero-trace slice already covers the compact trace circle. The deduction awaits independent review.

The clipped endpoint calculation is [triangle hard endpoint](double-scalar-triangle-hard-endpoint.md). General balanced circle transport, beyond the finite rank-two operator here, is [triangle circle transport](double-scalar-triangle-circle-transport.md).

## Full kernel and pole orientation

Use the exact triangle activity \(\mathcal A_\triangle(t,u)\) and kernel of [top outgoing triangle](double-scalar-outgoing-top-triangle.md). The triangle–spectator kernel is

$$
\boxed{
K(U)=
\frac{
(tu-U)(U-1)(Ut^2-1)(Uu^2-1)(Utu-1)
(Utu^3-1)(Ut^2u^2-1)(Ut^3u-1)}
{
(Ut-1)(Uu-1)(Ut^2-u)(t-Uu^2)
(Ut^3-1)(Uu^3-1)(Utu^2-1)(Ut^2u-1)
}.
}
\tag{1}
$$

Assume \(|t|=|u|=e^\delta\), \(\delta>0\), with both phases in the prescribed small neighborhood of \(2\pi/3\). Small radial perturbations preserving the strict inward inequalities below are also permitted.

The full pole multiset is

$$
\begin{aligned}
\mathcal P_{\mathrm o}
&=\{t^{-1},u^{-1},u/t^2,t/u^2\},\\
\mathcal P_{\mathrm c}
&=\{t^{-3},(t^2u)^{-1},(tu^2)^{-1},u^{-3}\},\\
\mathcal P&=\mathcal P_{\mathrm o}\sqcup\mathcal P_{\mathrm c}.
\end{aligned}
\tag{2}
$$

Every pole lies inside the unit circle. The first group has modulus \(e^{-\delta}\) and phase near \(-2\pi/3\); the cubic-return group has modulus \(e^{-3\delta}\) and phase near zero. The groups remain separated by a fixed angular distance even at colour confluence and under general sufficiently small \(O(\beta)\) angular detuning.

The zero multiset is

$$
\mathcal Z=
\{tu,1,t^{-2},u^{-2},(tu)^{-1},
(tu^3)^{-1},(t^2u^2)^{-1},(t^3u)^{-1}\}.
\tag{3}
$$

The complete rational function has \(K(\infty)=1\), so

$$
\boxed{
K(U)=
\frac{\prod_{b\in\mathcal Z}(1-b/U)}
{\prod_{a\in\mathcal P}(1-a/U)}.
}
\tag{4}
$$

Thus no off-central pole or numerator zero has been dropped to obtain the circle operator.

## Exact Hardy multiplier

The exterior Laurent expansion is

$$
K(U)=\sum_{n=0}^{\infty}c_nU^{-n},
\qquad c_0=1.
\tag{5}
$$

Let \(e_j\) and \(h_m\) denote elementary and complete homogeneous symmetric polynomials, with \(h_m=0\) for \(m<0\). The exact multiplier is

$$
\boxed{
c_n=
\sum_{j=0}^{\min(8,n)}
(-1)^j e_j(\mathcal Z)h_{n-j}(\mathcal P).
}
\tag{6}
$$

This formula has no inverse colour separation. A useful sharper growth bound uses the two four-pole groups rather than a single eight-pole estimate.

Write \(P_g(U)=\prod_{a\in\mathcal P_g}(U-a)\), \(g=\mathrm c,\mathrm o\), and let \(N(U)\) be the monic numerator in (4), after clearing \(U^{-8}\). There are unique polynomials \(R_{\mathrm c},R_{\mathrm o}\) of degree at most three such that

$$
N-P_{\mathrm c}P_{\mathrm o}
=R_{\mathrm c}P_{\mathrm o}+R_{\mathrm o}P_{\mathrm c}.
\tag{7}
$$

Their coefficients remain bounded and holomorphic through collisions within either group: the resultant between the two groups stays away from zero. Hence

$$
K(U)=1+
\frac{R_{\mathrm c}(U)}{P_{\mathrm c}(U)}+
\frac{R_{\mathrm o}(U)}{P_{\mathrm o}(U)}.
\tag{8}
$$

Each four-pole denominator has complete homogeneous coefficients bounded by \(\binom{m+3}{3}e^{-\delta m}\). It follows that

$$
\boxed{
|c_n|\le C(n+1)^3e^{-\delta n},\qquad n\ge0,
}
\tag{9}
$$

with a constant uniform in the regulator, colour confluence and the stated angular detuning. The cubic group actually has the stronger factor \(e^{-3\delta n}\); using \(e^{-\delta n}\) accommodates both groups.

For an annular Laurent source \(\psi(U)=\sum_{m\in\mathbb Z}\psi_mU^m\), the exact circle pairing is therefore

$$
\boxed{
\int_{|U|=1}K(U)\psi(U)\frac{dU}{2\pi iU}
=\sum_{n\ge0}c_n\psi_n.
}
\tag{10}
$$

The source stays inside this linear operator. The negative Laurent modes make no contribution; they are not replaced by an assumed extension of the physical source through the origin.

## Complete-pole Cauchy form

Let \(P_+\) denote the nonnegative Laurent projection of an annular holomorphic function. Define

$$
H_g(U)=\frac{R_g(U)\psi(U)}{U},
\qquad g=\mathrm c,\mathrm o.
\tag{11}
$$

Equation (8) gives the equivalent exact formula

$$
\boxed{
\int_{|U|=1}K(U)\psi(U)\frac{dU}{2\pi iU}
=\psi_0+
[\mathcal P_{\mathrm c}]\,P_+H_{\mathrm c}
+[\mathcal P_{\mathrm o}]\,P_+H_{\mathrm o}.
}
\tag{12}
$$

Here \([a_1,a_2,a_3,a_4]\) is the ordinary third divided difference, including confluent multiplicities. It follows by expanding the Cauchy denominator outside its four nodes. If a group coalesces at \(a\), its term is exactly

$$
\frac1{3!}\bigl(P_+H_g\bigr)^{(3)}(a).
\tag{13}
$$

The derivative acts on the complete regular numerator times the projected actual source. Formula (12) is not an estimate of four separately singular simple residues.

## Original compact trace and full source

Parametrize the original rank-two compact trace by

$$
v=z,\qquad w=z^{-1},\qquad |z|=1.
\tag{14}
$$

For the triangle attached to \(v\), retain the actual physical source

$$
\Phi(z)=
F_N\!\left(
z,z^{-1};\,tz,uz;\,t^2z,tuz,u^2z;\,\mathcal X
\right),
\tag{15}
$$

where every unchanged physical argument in \(\mathcal X\) remains present. Any additional fixed original-root marks must retain their own trace contribution; (14) is the rank-two zero-trace component, not a redefinition of a higher-rank trace. The source is not factorized. Physical permutation symmetry gives the other attachment source \(\Phi(z^{-1})\).

Since the ratio is \(U=z^2\), the one-assignment normalized circle period is

$$
\boxed{
\int_{|z|=1}K(z^2)\Phi(z)\frac{dz}{2\pi iz}
=\sum_{n\ge0}c_n\widehat\Phi_{2n}.
}
\tag{16}
$$

The even-mode selection accounts for the twofold map \(z\mapsto U\); it does not assume that the physical source is even. Equivalently, one may use the single-valued annular source

$$
\Psi(U)=\frac{\Phi(\sqrt U)+\Phi(-\sqrt U)}2,
\qquad \Psi_n=\widehat\Phi_{2n},
\tag{17}
$$

in (10) or (12). Both terms in (17) are actual original-root configurations.

The two attachment integrals are equal by \(z\mapsto z^{-1}\). With original coarea measure \(dH_1=\sqrt2\,dx\), \(z=e^{2\pi ix}\), the complete trace-circle period is

$$
\boxed{
\mathcal T_{\mathrm{circle}}[F]
=2\sqrt2\,\mathcal A_\triangle
\sum_{n\ge0}c_n\widehat\Phi_{2n}.
}
\tag{18}
$$

For the constant analytic operator-test source,

$$
\boxed{
\mathcal T_{\mathrm{circle}}[1]
=2\sqrt2\,\mathcal A_\triangle
}
\tag{19}
$$

exactly, at every finite positive regulator. The normalized Haar version omits the factor \(\sqrt2\).

## Uniform analytic-source norm

Suppose the actual evaluated source (15) is holomorphic on a neighborhood of the closed annulus \(e^{-\rho}\le|z|\le e^\rho\), where \(\rho\asymp\beta\) is fixed independently of \(\delta\). The source annulus must accommodate all multiplied slots in (15); this holds, for example, after choosing \(\delta\) smaller than a fixed fraction of its available radial width. Put

$$
M_\rho=
\max_{|z|=e^{\pm\rho}}\|\Phi(z)\|_{\mathcal B},
\tag{20}
$$

where \(\mathcal B\) may be \(\mathbb C\) or an available Banach space of the remaining physical parameters. The Laurent coefficient estimate is

$$
\|\widehat\Phi_m\|_{\mathcal B}
\le M_\rho e^{-\rho|m|}.
\tag{21}
$$

Using (9) in (18) yields

$$
\boxed{
\|\mathcal T_{\mathrm{circle}}[F]\|_{\mathcal B}
\le C|\mathcal A_\triangle|\rho^{-4}M_\rho,
\qquad 0<\rho<\rho_0.
}
\tag{22}
$$

The constant is uniform as \(\delta\downarrow0\) and through colour collision. This is a norm of the operator applied to the complete physical source. Choosing \(\mathcal B=L^1\) is legitimate only when the corresponding Banach-valued analytic norm (20) is actually available; no pointwise supremum is inferred from an unrelated real-variable \(L^1\) estimate.

There is also a direct trace-preserving contour proof. For the first attachment, move \(|z|=1\) to \(|z|=e^\rho\). Every pole of \(K(z^2)\) lies strictly inside the original circle, so no pole is crossed. The original roots move as \((v,w)=(z,z^{-1})\), preserving their logarithmic sum exactly. The two separated four-pole groups give \(|K(z^2)|\le C\rho^{-4}\) on the displaced circle. Move inward for the other attachment. This proves the same estimate without assigning a norm to separate residues.

## Adjacent angular cut

Let two oriented angular arcs share an endpoint and carry restrictions of the same full analytic source. Their interior faces cancel with opposite orientations. The cancellation includes the source jets responsible for the clipped divergence.

For an explicit local form, choose a coordinate \(U\) near a confluent return \(a\), and include the exact Jacobian, regular kernel numerator and physical source in \(f(U)\). On either arc,

$$
\begin{aligned}
\int\frac{f(U)}{(U-a)^4}\,dU
={}&-
\left[
\frac{f(U)}{3(U-a)^3}
+\frac{f'(U)}{6(U-a)^2}
+\frac{f''(U)}{6(U-a)}
\right]_{\mathrm{arc\ endpoints}}\\
&+\frac16\int\frac{f'''(U)}{U-a}\,dU.
\end{aligned}
\tag{23}
$$

At a common cut, the two boundary brackets cancel exactly because they are evaluations of the same coupled source and its derivatives. The remaining simple Cauchy integrals assemble into the same uncut contour; their artificial cut logarithms cancel as well. For distinct return nodes, the complete divided difference in (12) gives the same identity before taking a confluent limit.

In particular, split the rank-two trace circle into the matched hard interval of the endpoint note and its actual complementary arcs. Then

$$
\mathcal T_{\mathrm{hard}}[F]
+\mathcal T_{\mathrm{complement}}[F]
=\mathcal T_{\mathrm{circle}}[F]
\tag{24}
$$

at every positive regulator. The right side obeys (22). For the constant source it is exactly (19), while the hard interval has the nonzero \(\delta^{-3}\) term already computed. The complementary arcs therefore carry its opposite leading term. This cancellation uses the actual adjacent restrictions of one source and orientation; arbitrary independently weighted subarcs need not have it.

## Integer compact Fourier mode

Before restricting to the compact trace, let

$$
\Phi(v,w)=F_N(v,w;tv,uv;t^2v,tuv,u^2v;\mathcal X)
=\sum_{r,s\in\mathbb Z}\phi_{r,s}v^rw^s.
\tag{25}
$$

For an integer compact mode \(\ell\), one attachment has the exact two-circle functional

$$
\boxed{
\mathcal I_\ell
=\mathcal A_\triangle
\sum_{n\ge0}c_n\phi_{n-\ell,-n-\ell}.
}
\tag{26}
$$

This follows directly from the original phase \(e^{2\pi i\ell(x+y)}\). If the actual source is analytic on a fixed product annulus, let \(M_\rho^{(2)}\) be its supremum norm on \(|v|=e^{\pm\rho},|w|=e^{\pm\rho}\). Its two-variable Laurent decay then makes the sum over \(\ell\) absolutely convergent. For example,

$$
\sum_{\ell\in\mathbb Z}|\mathcal I_\ell|
\le C|\mathcal A_\triangle|M_\rho^{(2)}\rho^{-5},
\tag{27}
$$

using \(|n-\ell|+|n+\ell|=2\max(n,|\ell|)\). Summing (26) reproduces the compact trace pairing in (16), with its original source. It does not identify a fixed real-FI mode with an integer mode.

## Noninteger real-FI seam

For a fixed second root, let \(f(x)\) denote the full periodic kernel-times-source as a function of the first original angle. Assume it is holomorphic in the pole-free outward strip \(x\mapsto x-is\), \(0\le s\le h\). For arbitrary real \(\lambda\), the exact rectangle identity is

$$
\boxed{
\begin{aligned}
\int_a^{a+1}e^{2\pi i\lambda x}f(x)\,dx
={}&e^{2\pi\lambda h}
\int_a^{a+1}e^{2\pi i\lambda x}f(x-ih)\,dx\\
&+i(e^{2\pi i\lambda}-1)e^{2\pi i\lambda a}
\int_0^h e^{2\pi\lambda s}f(a-is)\,ds.
\end{aligned}
}
\tag{28}
$$

The last line is the global seam. It vanishes for integer \(\lambda\). For noninteger real \(\lambda\), it must be retained, together with any other actual faces in the representation. Its full kernel and source remain inside the integral. Interior adjacent cuts still cancel: the seam in (28) arises only after identifying angles differing by one while the real-FI factor changes by \(e^{2\pi i\lambda}\).

Equivalently, for a chosen interval \([a,a+1]\), define

$$
E_a(\nu)=
e^{2\pi i\nu a}
\frac{e^{2\pi i\nu}-1}{2\pi i\nu},
\qquad E_a(0)=1.
\tag{29}
$$

The real-FI two-square functional contains

$$
\mathcal A_\triangle
\sum_{n\ge0}\sum_{r,s\in\mathbb Z}
c_n\phi_{r,s}
E_a(\lambda+r-n)E_b(\lambda+s+n),
\tag{30}
$$

at finite regulator. Only for integer \(\lambda\) do these factors reduce to the Kronecker constraints in (26). The compact Hardy estimate does not authorize dropping the seam or interchanging a nonuniform real-FI asymptotic with its integral.

## Rank-two real trace and lift

On the centered full original square \(x,y\in[-1/2,1/2]\), the real zero-trace slice \(y=-x\) parametrizes the entire compact trace circle. Its endpoint identification is

$$
(x,y)\longmapsto(x+1,y-1).
\tag{31}
$$

This preserves the original lifted sum \(x+y\), so the real-FI phase is unchanged for every real \(\lambda\), and is one on the slice. There is no noninteger seam in the correctly parametrized trace circle itself.

In this rank-two centered square, the additional compact sectors \(x+y=\pm1\) meet the square only at vertices and have no one-dimensional coarea contribution at finite regulator. Thus the final real zero-trace pairing and the compact trace-circle pairing agree here. This geometric statement does not make their individual real-FI and integer-Fourier representations termwise equal. It also does not extend automatically to higher rank, where other winding slices can have positive dimension, or to a different choice of angular lifts.

All phases above count only original roots. Captured triangle slots are retained in the source and kernel, and never added to the original trace.

## Scope

The established finite theorem is the exact gluing and regulator-uniform Hardy operator for the rank-two full trace circle with an actual fixed-annulus analytic source norm. It explains the cancellation of the earlier matched hard-endpoint divergence when its true complementary arcs are assembled. It also records the noninteger real-FI seam which must be kept before that closure.

The theorem does not supply an unavailable physical Banach source norm, replace a hard clipped sector by its completion without an incidence identity, or identify higher-rank real-trace winding components. Those issues remain in the general signed current.
