# Scalar transport of the bounded whole correction

Date: 2026-10-22. The specific whole central-inward correction in [central defect resummation](double-scalar-central-defect-resummation.md), equation (11), has a bounded three-level representative. It is holomorphic in a small exterior scalar cone, with a source width independent of the total auxiliary degree. Its closed scalar-torus pairing is therefore invariant under common radial transport. Nome poles occurring in its expanded inward or row terms cancel in this whole correction.

This result concerns that correction, not the full physical index. It also does not give a global scalar transport theorem for each actual-far-degree component. The latter has a valid local chart, but its scalar joining faces remain explicit. The local adaptive norm is treated separately in [adaptive far current](double-scalar-adaptive-far-current.md).

## Actual three-level identity

Keep the root-only seed \(V=(v_1,\ldots,v_r)\), \(|v_i|=1\), and the complete symmetric physical density

$$
\Omega_D(U;V)=
\prod_{a<c}Q(u_a/u_c)
\prod_{a,i}Q(u_a/v_i)
F_N(V;U)\,d\mu(U).
\tag{1}
$$

Here \(F_N\) is the unchanged regular physical source and insertion. Original-root factors, the original Fourier character, and their fixed face currents may remain outside (1).

On \(|t|=|u|=e^\delta\), choose

$$
b=C_{-\delta/2},\qquad
p=C_{7\delta/8},\qquad
B=C_{9\delta/8}.
\tag{2}
$$

Let \(\rho\) be the complete positive primitive around all \(tv_i,uv_i\). In every joint product with the remaining variables on \(b\) or in this positive band,

$$
\boxed{\rho=B-p.}
\tag{3}
$$

This is an equality of periods of the full coupled density. To prove it, hold the other variables fixed and sweep the annulus between \(p\) and \(B\). Its original-root poles are exactly \(tv_i,uv_i\). A \(b\)-slot has forward images at height \(\delta/2\), below this annulus. A remaining positive-band slot has inverse images between \(-\delta/8\) and \(\delta/8\), and forward images between \(15\delta/8\) and \(17\delta/8\). Neither family enters the annulus. The source is holomorphic there.

Replace primitive slots successively. Every already replaced slot is still on \(p\) or \(B\), so the same guards apply at the next step. Pole confluence among the original forward images is kept inside their common annular boundary. No selected parent or individual residue is introduced.

Consequently the entire correction is

$$
\boxed{
\mathcal R_D
=\left\langle
\frac{B^D-(b+\rho)^D}{D!},\,\Omega_D
\right\rangle
=\left\langle
\frac{B^D-(b+B-p)^D}{D!},\,\Omega_D
\right\rangle .
}
\tag{4}
$$

All products in (4) use the same full density. The original factorial is unchanged. Equation (4) is the whole correction of the resummation identity; it is not a replacement for one fixed inward-layer or fixed capture-degree summand.

## Source width and holomorphic cone

The three pairwise radial separations are

$$
B-p=\frac{\delta}{4},\qquad
p-b=\frac{11\delta}{8},\qquad
B-b=\frac{13\delta}{8}.
\tag{5}
$$

Each is separated from the scalar radial log \(\delta\) by a fixed multiple of \(\delta\). Equal-level pairs have radial ratio one. Original-root pairs also have a fixed multiple of \(\delta\) as their guard: \(p\) is below both forward root poles, \(B\) is above them, and \(b\) lies between the inverse root poles and the original roots.

These statements remain valid in the open cone

$$
\delta_t=\log|t|,\quad\delta_u=\log|u|,\quad
\bar\delta=\frac{\delta_t+\delta_u}{2}>0,
$$

$$
|\delta_t-\bar\delta|,\ |\delta_u-\bar\delta|
<\frac{\bar\delta}{64},
\qquad
\bar\delta<c_0\beta,
\tag{6}
$$

using the radii (2) with \(\delta=\bar\delta\). Choose \(c_0\) within the original physical source margin; \(c_0\le1/8\) suffices for a source condition of the form “radial span \(<\beta-\delta_t-\delta_u\).”

Indeed, the complete physical alphabet in (4), including the unit roots, has radial span only \(13\bar\delta/8\). There is no \(D\bar\delta\) term. Thus the exact regular source is holomorphic on a neighborhood of every product in (4), uniformly in the number of contour levels because there are only three.

At any point of (6), fix the contours at their current radii. The strict guards persist in a complex parameter neighborhood, and the integral is holomorphic there. Nearby admissible choices of the three radii have the same periods by their pole-free deformation. These local definitions therefore give a single-valued holomorphic function on the full cone (6), for all scalar phases. No choice of scalar logarithm is needed for the ungraded product-circle expression.

The original inward resummation agrees with (4) on its initial source domain, where \(D\delta\ll\beta\). Continuing that complete identity makes (4) its holomorphic continuation throughout (6). In particular, the sum of the principal parts at any apparent nome divisor is zero in this whole family. This includes the source-pole and root-contour terms required to continue its individual summands. It does not assert cancellation in an incompletely continued sum of old wide-contour formulas.

## Closed scalar Cauchy pairing

Let \(\Psi(t,u)\) be the original scalar extraction or filter kernel, holomorphic as a Laurent function on the swept exterior annulus. Write

$$
\mathcal C_D(\delta)
=\int_{|t|=|u|=e^\delta}
\Psi(t,u)\mathcal R_D(t,u)\,
\frac{dt}{2\pi it}\frac{du}{2\pi iu}.
\tag{7}
$$

For \(0<\delta_0\le\delta_1<c_0\beta\), the common radial homotopy stays in (6), and

$$
\boxed{\mathcal C_D(\delta_0)=\mathcal C_D(\delta_1).}
\tag{8}
$$

This uses the closed three-dimensional homotopy between the two scalar tori. It does not use a sequential rectangular motion which might leave the cone. Since the function in (4) is holomorphic on that homotopy, there is no scalar Leray correction and no extra nome compensation to estimate for this whole block.

The assertion remains valid after the original fixed root pairing and original Fourier operation whenever the same finite-regulator current is used. The roots have not moved, and no auxiliary slot receives a new Fourier mark.

## One fixed exterior radius

A separate radius for each far degree is not needed to remove the large-rank regulator loss. Choose one

$$
\delta_*=c_*\beta\kappa<c_0\beta
\tag{8a}
$$

for the entire correction, with \(f\le\kappa N\). Then a local external-current allowance of the form \(C f^2[1+\log(1/\delta_*)]\) satisfies

$$
C f^2[1+\log(1/\delta_*)]
\le C\kappa Nf[1+\log(1/(c_*\beta\kappa))].
\tag{8b}
$$

This is absorbed by the local source action \(-cNf/\beta^2\) whenever

$$
C\kappa[1+\log(1/(c_*\beta\kappa))]
<\frac{c}{2\beta^2}.
\tag{8c}
$$

Such a choice is possible with fixed temperature and sufficiently small fixed \(\kappa\). Equation (8) first transports the whole scalar torus to \(\delta_*\). The local actual-far decomposition is performed only there. Thus no graded scalar homotopy, fractional-log gluing, or joining face extending back to \(\delta_0\) is needed for this order of operations.

The local far-source estimate and the scalar angular complement still require their own bounds at \(\delta_*\). This corollary establishes the exact whole-current transport which allows those estimates to be made at one common radius.

## Local actual-far component

For the active estimate, restrict to the physical cubic scalar chart and the original central root chart. Choose the angular width so that the scalar images of the filled central region are outside that region. The positive primitive \(\rho\) is then genuinely far.

Use one common endpoint pair for the central representatives. A local holomorphic choice is

$$
A_\pm(t,u)=e^{\pm iW}
\exp\!\left[
\frac5{32}
\left(\log t+\log u-\frac{4\pi i}{3}\right)
\right].
\tag{9}
$$

On the common radial ray its height is \(5\delta/16\). This lies strictly between the largest inverse image of the positive band, \(\delta/8\), and the smallest forward image of \(b\), \(\delta/2\). Hence a common endpoint is separated from every scalar image of every slot in the band (2), by a fixed multiple of \(\delta\). The same is true in a smaller local cone.

Let \(C_i\) be the complete central representative of circle \(i\), and \(F_i=i-C_i\) its complementary relative current, for \(i=b,B\). Keep their actual endpoint connectors, polar prescriptions, and stopping pieces. Under the completed-path hypotheses already used by the common-defect construction, the local far-marked current is

$$
\mathcal R_D(z)=
\left\langle
\frac{(C_B+zF_B)^D-
       (C_b+z(F_b+\rho))^D}{D!},
\Omega_D
\right\rangle .
\tag{10}
$$

Its coefficient of actual far degree \(f\), including every primitive slot, is

$$
\boxed{
\mathcal R_{D,f}
=\left\langle
\frac{
C_B^{D-f}F_B^f-
C_b^{D-f}(F_b+\rho)^f}
{(D-f)!\,f!},
\Omega_D
\right\rangle .
}
\tag{11}
$$

Equation (11) retains the entire central operation. If a common row frame is used to expand its moments into bulk and defect terms, all those defect orders must be summed back into this fixed-\(f\) block before scalar transport is discussed. The physical label \(f\) does not depend on that row frame.

The zero-far coefficient vanishes exactly in this cubic chart:

$$
\boxed{\mathcal R_{D,0}=0.}
\tag{12}
$$

When every auxiliary is central, there is no original-root forward pole or mutual scalar pole in the filled central deformation. The two same-endpoint products \(C_B^D\) and \(C_b^D\) therefore deform to the same common central product, with the original source retained. This proves (12), including its endpoint convention. It is not an assertion about actual-far degree zero at other scalar phases.

## Joining face and exact scope

The local logarithms in (9) are not a global definition on the full scalar torus. Nor does the physical far/central split in (10) automatically agree across scalar charts. Thus the holomorphy of the ungraded expression (4) does not by itself imply a globally holomorphic fixed-\(f\) generating function.

For a scalar angular patch \(\mathcal A\), let \(\mathcal J_{\partial\mathcal A,f}\) be the actual radial joining faces between its radii, with their induced orientation. The completed local Cauchy identity is

$$
\boxed{
\int_{T_{\delta_0,\mathcal A}}\Psi\,\mathcal R_{D,f}
=
\int_{T_{\delta_f,\mathcal A}}\Psi\,\mathcal R_{D,f}
+
\int_{\mathcal J_{\partial\mathcal A,f}}
\Psi\,\mathcal R_{D,f}.
}
\tag{13}
$$

Any inherited scalar polar prescription is carried in this same identity. The joining term is not discarded, and a bound for the outer local current does not bound its portion near the smaller radius.

Taking \(\delta_f=c\beta f/N<c_0\beta\) is therefore compatible with the bounded source geometry and the local whole fixed-\(f\) operation. A radius-dependent choice for each separate defect-degree term is unnecessary and is not asserted.

The established global result is (8) for the whole ungraded correction, including the common-radius order of operations (8a)–(8c). The established local result is the fixed-actual-\(f\) formula (11), its zero-far cancellation (12), and the face-retaining relation (13). A global fixed-\(f\) gluing theorem would be required to use different scalar radii for different \(f\), but the common fixed-radius strategy does not require that extra theorem.
