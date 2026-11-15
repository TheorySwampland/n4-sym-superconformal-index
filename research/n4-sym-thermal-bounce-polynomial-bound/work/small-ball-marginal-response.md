# Small-ball marginal response in thermal SYM

The ordinary relative entropy of a small ball gives an explicit same-theory benchmark for the paired marginal response at escort order one. Its stress-tensor and exactly marginal scalar quadratic contributions depend only on the pressure, its coupling derivatives, and protected vacuum normalizations. At planar strong coupling, their first coupling-dependent terms have a finite polynomial rank scale and an integrable large-coupling tail.

These selected coefficients do not provide an upper bound on the complete finite-rank relative entropy or its escort family. Other thermal singlet operators and the remainder of the small-ball expansion remain unbounded. The result is actual SYM response data within the stated expansion, with no interacting transfer theorem asserted.

## State and coupling coordinate

Let $B_R\subset\mathbb R^3$ be a ball, write $r=R/\beta$, and let $\rho_{\beta,\lambda}^{B_R}$ and $\sigma_{0,\lambda}^{B_R}$ be the ordinary thermal and vacuum restrictions in the same theory. Fix rank while differentiating in

\[
s=\log\lambda,\qquad \lambda=g_{\rm YM}^2N,\qquad\theta_{\rm YM}=0.
\tag{1}
\]

Set the flat vacuum pressure to zero and write the thermal pressure as

\[
p_N(\lambda,T)=T^4 a_N(s),\qquad T=\beta^{-1}.
\tag{2}
\]

Conformal invariance gives the energy density $\varepsilon_N=3T^4a_N$. Define the real marginal conformal primary $M_s$ by the local action derivative, with its primary representative and contact prescription fixed:

\[
\partial_sS=\int d^4x\,M_s(x),\qquad
\langle M_s(x)M_s(0)\rangle_0=\frac{C_M}{|x|^8}.
\tag{3}
\]

Homogeneity removes total-derivative improvements from its one-point function. Differentiating the vacuum-subtracted pressure gives

\[
\boxed{\langle M_s\rangle_\beta=-T^4a_N'(s).}
\tag{4}
\]

The sign follows from $f=-p$ and $\partial_sf=\langle M_s\rangle$. In the usual unrescaled-field dilaton convention, $M_s=-L_{\rm SYM}$ modulo the primary improvement and contact terms. The sign has no effect on the quadratic scalar contribution, but matters when identifying the actual source.

## Physical marginal normalization

For the stress tensor use

\[
\langle T_{\mu\nu}(x)T_{\rho\sigma}(0)\rangle_0
=\frac{C_T\,\mathcal I_{\mu\nu,\rho\sigma}(x)}{|x|^8},
\qquad C_T=\frac{40c_N}{\pi^4}=\frac{10(N^2-1)}{\pi^4}.
\tag{5}
\]

The real logarithmic-coupling source (3) has

\[
\boxed{C_M=\frac{3(N^2-1)}{\pi^4}=\frac{12c_N}{\pi^4}.}
\tag{6}
\]

The normalization can be fixed without importing a convention-dependent Zamolodchikov line element. [Giombi and Tseytlin, arXiv:2007.08512v4, section 4, equations (4.6)–(4.11) and footnote 8](https://arxiv.org/html/2007.08512v4#S4) identify the dilaton coordinate with $\log\lambda$ and give $3N^2/\pi^4$ in planar notation. They distinguish the conformal dilaton representative from the canonical action density by derivative and equation-of-motion terms.

For completeness, the finite-rank tree coefficient is elementary. After canonical rescaling, the separated-point free representative is

\[
M_s=-\frac14\sum_{A=1}^{N^2-1}:F^A_{\mu\nu}F^A_{\mu\nu}:
+\text{equation-of-motion terms}.
\tag{7}
\]

Scalar terms in the conformal representative take the form $\phi\Box\phi$, and fermion terms are likewise equations of motion at the free point; they contribute only contact terms to separated two-point functions. With action $\frac14\int F^2$,

\[
\langle F_{\mu\nu}(x)F_{\rho\sigma}(0)\rangle
=\frac{I_{\mu\rho}I_{\nu\sigma}-I_{\mu\sigma}I_{\nu\rho}}{\pi^2|x|^4}.
\tag{8}
\]

There are six independent antisymmetric components. Since $F_{\mu\nu}F_{\mu\nu}=2\sum_{\mu<\nu}F_{\mu\nu}^2$, Wick contraction gives $48/(\pi^4|x|^8)$ per color before the $1/16$ from (7), and hence $3(N^2-1)/\pi^4$.

The continuation of this coefficient away from the free point uses protection of the marginal two-point metric, not thermal protection. [Baggio, Niarchos and Papadodimas, arXiv:1409.4212, section 3.6, equation (3.27)](https://arxiv.org/html/1409.4212#S3.SS6) states that the $\mathcal N=4$ marginal metric has no quantum corrections for a semisimple gauge group, and identifies $c=\dim\mathcal G/4$. Along the real $s$ coordinate its coefficient is constant; the free-field calculation fixes its conversion to the physical density (3). This proves (6). The differing metric conventions discussed in [marginal-metric-obstruction.md](marginal-metric-obstruction.md) therefore do not change (6).

## Universal quadratic coefficient

[Sárosi and Ugajin, arXiv:1611.02959, equations (3.11), (3.26), and section 4](https://arxiv.org/html/1611.02959) give the small-ball quadratic relative-entropy kernels. For a scalar primary of dimension $\Delta$ and vacuum coefficient $C_O$, the coefficient is

\[
k_\Delta=\frac{\sqrt\pi\,\Gamma(\Delta+1)}{4\Gamma(\Delta+3/2)},
\qquad D_{[O]}=k_\Delta R^{2\Delta}\frac{(\Delta\langle O\rangle)^2}{C_O}.
\tag{9}
\]

For a homogeneous isotropic stress expectation in $d$ dimensions, multiply $k_d$ by $d/(d-1)$ and replace the scalar difference by the energy-density difference. Their holographic comparison includes the neutral black brane. Specializing these kernels to the thermal-vacuum pair in four dimensions gives

\[
\boxed{
D_{[T]}=\frac{256}{945}R^8\frac{\varepsilon_N^2}{C_T},\qquad
D_{[M]}=\frac{64}{315}R^8\frac{\langle M_s\rangle_\beta^2}{C_M}.
}
\tag{10}
\]

These labels denote the indicated quadratic conformal contributions. They are not separate density-matrix divergences. Distinct spin sectors have no mixed quadratic term because their separated vacuum two-point function vanishes. The CP-odd marginal scalar has vanishing one-point function at $\theta=0$; R-charged protected primaries and currents also have zero one-point function in the selected thermal state.

Using (2) and (4), the selected contribution and its paired response become

\[
\boxed{
D_{[T,M]}=r^8\left[
\frac{256}{105C_T}a_N^2
+\frac{64}{315C_M}(a_N')^2\right],
}
\tag{11}
\]

\[
\boxed{
\mathcal J_{1,[T,M]}:=\partial_sD_{[T,M]}
=r^8\left[
\frac{512}{105C_T}a_Na_N'
+\frac{128}{315C_M}a_N'a_N''\right].
}
\tag{12}
\]

Both protected coefficients are constant in $s$. Thus these terms in the ordinary paired response require pressure derivatives, rather than separate unrenormalized thermal and vacuum score norms. Equations (11)–(12) identify coefficients of the small-ball expansion; they do not justify differentiating an unknown uniform remainder.

As a normalization check, the vacuum ball modular Hamiltonian gives exactly

\[
\Delta\langle K_0\rangle
=\frac{8\pi^2}{15}R^4\varepsilon_N.
\tag{13}
\]

The first-law term of the entropy difference cancels (13). The stress contribution to relative entropy begins quadratically at $R^8$, as in (10).

## Planar strong-coupling value

At the known tree-level eight-derivative order, write

\[
a_N(s)=\frac{\pi^2N^2}{8}
\left[1+a\lambda^{-3/2}+\cdots\right],
\qquad a=\frac{15}{8}\zeta(3).
\tag{14}
\]

The coefficient follows from [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, equations (25)–(26)](https://arxiv.org/pdf/hep-th/9805156). That paper uses $g_{{\rm YM},{\rm GKT}}^2=2\pi g_s$; its combination $2g_{{\rm YM},{\rm GKT}}^2N$ equals the present $\lambda=4\pi g_sN$. The ellipsis retains uncomputed higher string-effective-action and genus contributions; it is not a finite-rank uniform error theorem.

Keeping $N^2$ in planar coefficients, substitution yields

\[
\boxed{
D_{[T]}=\frac{2\pi^8}{525}N^2r^8
\left[1+\frac{15}{4}\zeta(3)\lambda^{-3/2}+\cdots\right],
}
\tag{15}
\]

\[
\boxed{
\mathcal J_{1,[T]}
=-\frac{3\pi^8\zeta(3)}{140}N^2r^8\lambda^{-3/2}+\cdots.
}
\tag{16}
\]

The first dilaton one-point function is

\[
\langle M_s\rangle_\beta
=\frac{45\pi^2\zeta(3)}{128}N^2T^4\lambda^{-3/2}+\cdots.
\tag{17}
\]

Consequently its quadratic relative-entropy contribution and response are

\[
\boxed{
D_{[M]}=\frac{15\pi^8\zeta(3)^2}{1792}N^2r^8\lambda^{-3}+\cdots,
\qquad
\mathcal J_{1,[M]}=-3D_{[M]}+\cdots.
}
\tag{18}
\]

Equation (18) is the leading term in the dilaton sector. It is not the complete order-$\lambda^{-3}$ coefficient of the full relative entropy: the squared pressure correction and uncomputed pressure terms also enter the stress sector at that order.

At the prescribed $\lambda_N=\sqrt N$, the retained stress response scales as $N^{5/4}r^8$ and the retained marginal response as $N^{1/2}r^8$. Their signs are negative at the displayed order. At fixed rank, $\int^{\infty}\lambda^{-3/2}d\log\lambda$ converges, so this actual order-one response has an integrable strong-coupling tail in the coordinate used by the transport criterion. This is a useful benchmark for a proposed exact bound; it is not a proof of monotonicity of the complete response.

## Remaining scope

Several distinct limitations are retained.

* Equations (10)–(12) isolate universal quadratic sectors. Other R-singlet primaries may have thermal one-point functions. In particular, singlet double-trace operators with dimensions near four occur in the actual strong-coupling spectrum; see [Arutyunov, Frolov and Petkou, hep-th/0005182](https://arxiv.org/abs/hep-th/0005182). Their finite-rank contributions cannot be omitted when asserting the exact small-radius leading term. Conformal protection of $M_s$ does not eliminate them.
* The planar black-brane calculation determines controlled coefficients in its expansion. It supplies neither a uniform small-ball remainder along increasing rank and coupling nor a bound on its coupling derivative. Substituting $\lambda_N$ into the displayed terms records their scale, not an asymptotic theorem for the exact sequence.
* This computes the $u=1$ endpoint in [marginal-renyi-transport.md](marginal-renyi-transport.md). The sandwiched escort state for $u>1$ contains inverse powers of the local vacuum density and is not a homogeneous thermal state. Its one-point functions and response cannot be obtained by changing the temperature in (14).
* Ordinary relative entropy is below the required above-one Rényi quantities. An $O(c_Nr^8)$ order-one coefficient is therefore not the upper bound required for the local moment transfer, even if its remainder were controlled.

The concrete advance is the exact normalization and pressure-derivative form of the stress/marginal part of the paired order-one response, plus its first nonzero ordinary-thermal strong-coupling coefficients. The next additional estimate must control the other singlet sectors and the local escort deformation uniformly; these coefficients provide normalization and scaling tests for that estimate.
