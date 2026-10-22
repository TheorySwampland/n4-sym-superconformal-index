# Four-slot completion at an even nome depth

Date: 2026-10-22. On the original unit-root contours, the complete fourteen-term positive-Young sum at \(N=4\), including every deficit \(D=0,1,2,3\), retains the nonzero \(h^{-3}\) antipodal coefficient of the two-horizontal-row term. The other deficits have smaller order. This supplies a precise interface with the continuation problem: cancellation, if present in the full analytically continued physical index, must involve its additional nome-contour correction. The fixed-circle sum alone does not compute that correction.

The input coefficient and full gamma normalization are [antipodal pinch at even nome depth](double-scalar-even-nome-depth-pinch.md). The inherited Young coefficients are [common-circle continuation](double-scalar-common-circle.md), with the full activity in [fused kernel character](double-scalar-fused-hook-character.md). This note uses generic multiplicatively independent nomes; it does not specialize to \(p=q\), where individual gamma pole multiplicities change.

## Full fourteen-term sum

Write \(\Gamma=\Gamma_e(\,\cdot\,;p,q)\), \(\varkappa=(p;p)_\infty(q;q)_\infty\), and retain

$$
\mathfrak K(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)},
\qquad
\mathfrak c=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{1}
$$

Balance remains \(tuw=pq\). The regular exponential source, including its diagonal terms, is already in (1). Pair the actual central and diffuse insertions on each common current, so their sum is one before any normal derivative.

For a Young diagram \(\lambda\), its full activity is

$$
\mathfrak A_\lambda=
\varkappa
\frac{\displaystyle\prod_{s\in\lambda}
\Gamma(t^{a(s)+1}u^{-l(s)})
\Gamma(t^{-a(s)}u^{l(s)+1})}
{\displaystyle\Gamma(tu)
\prod_{s\ne(0,0)}\Gamma(\chi_s^{-1})\Gamma(tu\chi_s)},
\qquad \chi_{ij}=t^iu^j.
\tag{2}
$$

Define the canceled spectator and cross products

$$
S_\lambda(z)=\prod_{s\in\lambda}\mathfrak K(\chi_s z),
\qquad
R_{\lambda,\mu}(z)=
\prod_{s\in\lambda,\,b\in\mu}
\mathfrak K(\chi_s z/\chi_b).
\tag{3}
$$

Let \(\langle\cdot\rangle_r\) be the original normalized \(r\)-root pairing, without a Weyl factorial. It retains the original Fourier factor \(\exp(2\pi i\lambda\sum_{j=1}^r\xi_j)\), its original-root marks, and its inherited trace prescription. No attached box gains a mark. For the unmarked full torus the empty integrand has period one; the normalized determinant-one root fiber has the same convention.

Use \(H=(2)\), \(V=(1,1)\), and \(T=(3),L=(2,1),W=(1,1,1)\). The complete fixed-circle sum is

$$
\mathcal P_4^+(h)=\sum_{D=0}^{3}\mathcal J_D(h),
\tag{4}
$$

with the following exact fourteen grouped terms:

$$
\mathcal J_0=
\frac{\mathfrak c^4}{24}
\left\langle\prod_{i<j}\mathfrak K(v_i/v_j)\right\rangle_4,
\tag{5}
$$

$$
\mathcal J_1=
\frac{\mathfrak c^2}{2}
\sum_{\rho\in\{H,V\}}\mathfrak A_\rho
\left\langle
\mathfrak K(y_1/y_2)
S_\rho(v/y_1)S_\rho(v/y_2)
\right\rangle_3,
\tag{6}
$$

$$
\begin{aligned}
\mathcal J_2={}&
\sum_{\rho\le\sigma\in\{H,V\}}
\frac{\mathfrak A_\rho\mathfrak A_\sigma}
{1+\delta_{\rho\sigma}}
\left\langle R_{\rho,\sigma}(v_1/v_2)\right\rangle_2\\
&+\mathfrak c
\sum_{\rho\in\{T,L,W\}}
\mathfrak A_\rho\left\langle S_\rho(v/y)\right\rangle_2,
\end{aligned}
\tag{7}
$$

$$
\mathcal J_3=
\sum_{\rho\in\{(4),(3,1),(2,2),(2,1,1),(1,1,1,1)\}}
\mathfrak A_\rho\langle1\rangle_1.
\tag{8}
$$

The coefficient in (6) is \(3/3!=1/2\); the unequal two-row term in (7) has coefficient \(2/2!=1\). These are the original \(1/r!\) coefficients. There is no cluster-size divisor and no product of independent scalar residues.

## Order of the other deficit

Fix \(a\ge1\) and

$$
t_0=-p^{-a},\qquad
x=p^{2a}t^2=1-h,\qquad
\alpha=\sqrt{1-h},\qquad
t=-p^{-a}\alpha,
\qquad h\downarrow0.
\tag{9}
$$

Choose the same isolated generic nome and \(u\) patch as the antipodal-pinch note. All statements in this section concern fixed depth. Constants may depend on this patch and on \(a\).

For \(D=0\), put \(s=p^at=-\alpha\). Removing the paired gamma poles at the antipodal ratio and the original vector zero at the diagonal gives

$$
\mathfrak K(z;t,u)=Q_s(z)\,L(z,h),
\qquad
Q_s(z)=\frac{(1-z)(1-z^{-1})}{(1-sz)(1-s/z)},
\tag{10}
$$

where \(L\) is holomorphic on a fixed product annulus about the unit root ratios, jointly for small \(h\). The full physical multiplier \(\mathfrak c^4\prod L\) is retained.

Use the ordinary four-by-four Cauchy determinant for \(\prod Q_s\). In its permutation expansion, a directed cycle of even length can have all of its denominators small at \(s=-1\); an odd cycle cannot. After fixing one center, the absolute integral of a resonant cycle is at most \(C h^{-1}(1+|\log h|)^m\), for a fixed \(m\). One proof bounds one edge by \(C/h\) and integrates the remaining edges along a spanning path, each with its elementary logarithmic \(L^1\) bound. For an odd cycle at least one edge has a fixed gap, and the same path bound has no inverse power of \(h\). A permutation of four labels has at most two nontrivial even cycles. Therefore

$$
\mathcal J_0=O\!\left(h^{-2}(1+|\log h|)^M\right)
\tag{11}
$$

for some fixed \(M\). The argument also bounds pairings with the unchanged real Fourier multiplier, which has modulus one on the original roots.

For \(D=1\), \(\mathfrak A_H=O(h^{-1})\) and \(\mathfrak A_V=O(1)\). The exact horizontal telescope has local form

$$
S_H(z)=U_H(z,h)
\frac{1-z}{1-xz}\frac1{1+\alpha/z},
\tag{12}
$$

and the vertical telescope has local form

$$
S_V(z)=\frac{U_V(z,h)}{1+\alpha z}.
\tag{13}
$$

Here the \(U\)'s are bounded holomorphic factors on the relevant diagonal and antipodal neighborhoods, and the diagonal quotient in (12) is uniformly bounded on the circle. The two spectator Cauchy poles are both near \(y_j=-v\), whereas the remaining pair mass is near \(y_1=-y_2\). These three contacts cannot coincide. Near the pair mass at most one spectator denominator is small, so its integral adds at most a logarithm to the pair's \(O(h^{-1})\) mass. Away from that pair contact the two one-sided spectator factors have only logarithmic absolute integrals. Consequently

$$
\mathcal J_1=O\!\left(h^{-2}(1+|\log h|)^M\right).
\tag{14}
$$

This bound does not require a cancellation of its one-sided currents or an altered FI factor.

For \(D=3\), the pure-wall hook orders of the five activities in (8) are respectively

$$
2,\quad1,\quad1,\quad0,\quad0.
\tag{15}
$$

There is only one original root and no cross interaction; hence \(\mathcal J_3=O(h^{-2})\).

The previous antipodal calculation already accounts for every shape in \(\mathcal J_2\). Its unique third-order term is \(H,H\). Thus, as an original-root current,

$$
\boxed{
h^3\mathcal P_4^+(h)
\longrightarrow
\frac{V_{2a}^{\,2}C_a}{2}\,
\langle\delta_{-1}(v_1/v_2)\rangle_2.
}
\tag{16}
$$

The full gamma coefficient \(C_a\) and activity coefficient \(V_{2a}\) are exactly equations (11) and (16) of the antipodal-pinch note. They are generically nonzero. The inherited Fourier current on this support is still \(\exp[2\pi i\lambda(2\xi_1+1/2)]\), with the corresponding original lifts at the branch cut. Restoring the normalized trace gives the nonzero coefficient \(V_{2a}^2C_a/2\). An original \(U\)-to-\(SU\) divisor is applied once afterward.

## Exact antipodal residue jet

The antipodal part also admits a finite gamma formula for its scalar residue, including the two normal jets required by its third-order pole. Use the complete canceled row pair

$$
R_{H,H}(z)=
\prod_{\epsilon=\pm1}
\frac{\Gamma(tz^\epsilon)\Gamma(uz^\epsilon)
\Gamma(t^2z^\epsilon)\Gamma(uz^\epsilon/t)}
{\Gamma(z^\epsilon)\Gamma(tuz^\epsilon)
\Gamma(z^\epsilon/t)\Gamma(t^2uz^\epsilon)}.
\tag{17}
$$

Its inward antipodal pole is \(z_a=p^at=-\alpha\). Define

$$
r_a=\frac1{\varkappa\prod_{j=1}^a\theta(p^{-j};q)},
\qquad
b(h)=h\mathfrak A_H(t,u),
\tag{18}
$$

and

$$
\begin{aligned}
E_a(h):={}&h\operatorname*{Res}_{z=z_a}
R_{H,H}(z)\frac{dz}{z}\\
={}&h r_a
\frac{
\Gamma(tz_a)\Gamma(uz_a)\Gamma(t^2z_a)\Gamma(uz_a/t)
\Gamma(u/z_a)\Gamma(t^2/z_a)\Gamma(u/(tz_a))}
{
\Gamma(z_a)\Gamma(tuz_a)\Gamma(z_a/t)\Gamma(t^2uz_a)
\Gamma(1/z_a)\Gamma(tu/z_a)\Gamma(1/(tz_a))\Gamma(t^2u/z_a)}.
\end{aligned}
\tag{19}
$$

The residue sign is positive because the removed pole is \((1-z_a/z)^{-1}\). Both \(b\) and \(E_a\) are holomorphic at zero, with

$$
b(0)=V_{2a},\qquad E_a(0)=C_a.
\tag{20}
$$

On a thin annulus about the root circle, the other inward pole of (17) is the diagonal pole \(z=x\). Deforming the ratio circle to a fixed inner circle therefore decomposes its period into an analytic inner period, the residue at \(z=x\), and the exact antipodal residue (19). The diagonal residue is \(O(h)\), since its vector numerator has the two factors of \(Q_x\). None of these terms is discarded from the full row period.

The antipodal component of the \(H,H\) period is exactly

$$
\mathcal J_{HH,\mathrm{ant}}(h)
=\frac{b(h)^2E_a(h)}{2h^3}.
\tag{21}
$$

Equation (21) is in the normalized closed root-period convention. The relative root deformation may be made tangent to the original mean by writing \(\xi_1=\mu+\eta/2\), \(\xi_2=\mu-\eta/2\). Its Fourier factor \(e^{4\pi i\lambda\mu}\) is unchanged; it stays in the inherited center pairing. The two lifts and the usual coarea normalization are retained when restoring the determinant-one fiber. No FI weight is reassigned to a row box. A moving clipped chain would require its additional face jets and is not the closed-period calculation (21).

Since \(dt/t=-dh/[2(1-h)]\), its exact logarithmic scalar residue is

$$
\boxed{
\mathcal R_{HH,\mathrm{ant}}
=-\frac14[h^2]\frac{b(h)^2E_a(h)}{1-h}.
}
\tag{22}
$$

This is an explicit finite gamma-jet formula; it retains the full physical activity and cross interaction. The inner period, diagonal residue, and the other thirteen terms also contribute to the complete scalar residue. Equation (16) alone does not determine that residue.

## Continuation interface

The common-circle theorem identifies (4) with the continued physical functional in its stated shallow exterior cone. It explicitly does not identify the ordinary unit-root expression with the continuation at every exterior nome depth. A path from that cone to (9) crosses further root-pole sheets; their inherited residue cycles belong to the physical continuation.

Consequently, if \(\mathcal N_4\) denotes the difference between that transported complete current and the fourteen fixed-circle periods, the exact bookkeeping is

$$
\mathcal I_4^{\mathrm{ac}}=\mathcal P_4^++\mathcal N_4,
\qquad
\operatorname*{Res}\mathcal I_4^{\mathrm{ac}}\frac{dt}{t}
=\operatorname*{Res}\mathcal P_4^+\frac{dt}{t}
+\operatorname*{Res}\mathcal N_4\frac{dt}{t}.
\tag{23}
$$

Here \(\mathcal N_4\) is a contour correction, not another positive-Young shape omitted from (5)–(8). No value or sign for it is proved in this note. Equation (16) rules out cancellation by the other fixed-circle deficit terms. It neither proves nor excludes cancellation after the actual nome transport. A full scalar-residue theorem must control that transported current, including its lower normal coefficients.
