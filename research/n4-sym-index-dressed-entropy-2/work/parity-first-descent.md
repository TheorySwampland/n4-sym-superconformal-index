# Parity-first descent of the complete signed residual

Date: 2026-10-28. Fifteenth analytic batch, baseline e8f2f40. Status: new full-current odd identities, actual same-charge cancellation before scalar descent, and two complete derived-fibre coefficient norms equivalent to the original entropy test. The supported fibres have evaluated positive growth at inherited strict ordinary-core densities, which obstructs a support-only zero-rate estimate. **Their signed growth at the small targets and benchmark remains unresolved.** New derivations await independent review.

The unit entry and fifteenth coordination were read in full. The Markdown style skill remains in use. One child derived the full-current identities and the first growth test. No parameter scan or unchanged-proof review was performed. The main report and git integration remain with the research lead.

This construction removes an actual same-charge, opposite-parity subcomplex before any collision denominator is cleared. A relative construction then places the remaining two currents on the intersections of the scalar discriminant with two Casimir hypersurfaces, including every normal thickness and specialization Tor. The joint coefficient norm is essential: a lone finite scalar difference need not preserve local entropy.

## Complete original complex and odd identity

Let \(\mathscr I_N\) be the original relative invariant complex of [signed-cohomology-complex.md](signed-cohomology-complex.md), with \(\operatorname{sch}H_Q(\mathscr I_N)=I_N(x,u,v,p)\) and \(q=xuv/p\). Put
\[
\Phi=X_1(0),\qquad
\mathsf R_N=\mathbb C[P_2,\ldots,P_N],\quad
P_j=\operatorname{Tr}\Phi^j,\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{1}
\]
The physical transverse degree is \(H=a_2+a_3+a_4\). Every generator other than \(\Phi\) has positive \(H\); the constant current ghost is absent. Hence the \(H=0\) complex is exactly \(\mathsf R_N\), with zero differential.

For scalar flatness use the critical cochain grading
\[
\deg\lambda=1,\qquad \deg X_i=0,\qquad
\deg\Psi_{ij}=-1,\qquad \deg F=-2.
\tag{2}
\]
Then \(Q\) has degree one and \(\mathsf R_N\) degree zero. Fixed transverse \(H\) gives a bounded complex of finite source representations. Kostant separation makes its original invariant cochain terms finite free over \(\mathsf R_N\), as recorded in [gauss-law-degree-localization.md](gauss-law-degree-localization.md), equations (7)–(8). This does not assert scalar regularity on \(Q\)-cohomology.

The [full-current companion](../tmp/cokernel-cartography.md) constructs two odd derivations on every coefficient. Write \(X=X_1(z)\), \(Y=X_2(z)\), \(Z=X_3(z)\), \(U=\Psi_{12}(z)\), \(V=\Psi_{13}(z)\), \(W=\Psi_{23}(z)\), and \(E_z=z_+\partial_{z_+}+z_-\partial_{z_-}\). Their values are
\[
\begin{array}{c|cccccccc}
&\lambda&X&Y&Z&U&V&W&F\\ \hline
s&X-\Phi&0&U&V&0&0&F&0\\
\delta&0&E_z\lambda&0&0&(E_z+1)Y&(E_z+1)Z&0&(E_z+2)W .
\end{array}
\tag{3}
\]
They have weights \(x,x^{-1}\), respectively, and kill the scalar base. The complete generator calculation gives
\[
\boxed{
s^2=\delta^2=0,\qquad
\{Q,s\}=[\Phi,-],\qquad
\{Q,\delta\}=0,\qquad
\{\delta,s\}=\mathsf H,}
\tag{4}
\]
where \(\mathsf H\) acts by the original integer \(H\). The subtraction of \(\Phi\) in \(s\lambda\) accounts for the omitted constant ghost. The \(E_z\) terms include both derivative directions; an unweighted flavour contraction would not count the physical grading.

The operators commute with constant gauge transformations, scalar multiplication, and ordinary Cartan restriction. On invariant cochains \([\Phi,-]\) vanishes, so both operators anticommute with \(Q\). They also descend to the actual module cokernel \(\mathscr B_N/[\Phi,\mathscr B_N]\), preserving its torsion, reflected quotient, and connecting maps. No quotient-algebra structure is assumed.

For any such complex at \(H=h>0\),
\[
p_h=\delta s/h,\qquad q_h=s\delta/h
\tag{5}
\]
are complementary even chain idempotents. If \(K_h=\ker\delta\), then
\[
\boxed{C_h=K_h\oplus sK_h,}
\tag{6}
\]
and \(s\) has inverse \(\delta/h\) on its image. Only a positive integer is divided out. The second copy has opposite parity and scalar shift one; this shifted pair is not yet a same-charge cancellation.

On the original invariant complex, define \(\mathscr L_N=\ker\delta|_{\mathscr I_N^{H>0}}\). Equation (6) gives
\[
I_N=D_N^{-1}+(1-x)\mathcal L_N,\qquad
\mathcal L_N=\operatorname{sch}H_Q(\mathscr L_N).
\tag{7}
\]
At fixed positive transverse charge its scalar coefficients are the complete signed scalar prefixes of the original coefficients. They are not absolute prefixes or local windows.

## Same-charge cancellation before cohomology

The projector (5) is \(\mathsf R_N\)-linear and preserves the critical degree (2). Every cochain term of \(\mathscr L_N\) is therefore a direct summand of a finite free \(\mathsf R_N\)-module. For \(N\ge3\), multiplication by \(P_2,P_3\) is injective before cohomology.

The actual subcomplex
\[
\mathscr P_N=P_3\mathscr L_N\oplus P_2s\mathscr L_N
\subset\mathscr I_N^{H>0}
\tag{8}
\]
has two copies of the same complex, both shifted by scalar degree three and with opposite parity. Its full Euler array is zero. A charge-preserving auxiliary odd differential maps \(P_3k\) to \(P_2sk\) and maps the second summand to zero. Its inverse on the second summand is a contracting homotopy, and it anticommutes with the original \(Q\). This contraction is used only on (8); no extension to the whole original complex is assumed.

Removing (8) leaves
\[
\mathscr L_N/P_3\mathscr L_N
\ \oplus\
s(\mathscr L_N/P_2\mathscr L_N).
\tag{9}
\]
Each quotient computes the derived hypersurface specialization because the cochain terms are flat. Its complete \(Q\)-homology retains the kernel and cokernel of multiplication on \(H_Q(\mathscr L_N)\), including their connecting maps. In particular no specialization Tor is suppressed.

Thus
\[
I_N=D_N^{-1}
+\operatorname{sch}H_Q(\mathscr L_N/P_3\mathscr L_N)
-x\operatorname{sch}H_Q(\mathscr L_N/P_2\mathscr L_N).
\tag{10}
\]
This cancellation applies to the whole positive-transverse complex, including the earlier families whose individual spectral images required quartic scalar clearing. Both quotient currents remain signed.

## Relative descent and actual geometric support

Let
\[
\rho:\mathscr I_N\longrightarrow\mathscr A_N^{\rm Cart}
\tag{11}
\]
be ordinary restriction to the full Cartan coefficient algebra followed by Weyl invariants. The target has zero \(Q\)-differential because its coefficient Lie algebra is abelian. Every current and derivative generator remains. Define
\[
\mathscr E_N=\operatorname{Cone}(\rho)[-1],\qquad
\mathcal E_N=\operatorname{sch}H_Q(\mathscr E_N)
=I_N-\mathcal A_N^{\rm Cart}.
\tag{12}
\]
This keeps both the kernel and cokernel of restriction. It does not replace the original complex by its Cartan image.

The entire Cartan algebra satisfies
\[
\log\sum_{j\le J}\dim(\mathscr A_N^{\rm Cart})_j
\le C(N-1)^{1/3}J^{2/3},
\qquad j=2(a_1+a_2+a_3)+3a_4.
\tag{13}
\]
This is the full-alphabet estimate underlying [signed-cohomology-complex.md](signed-cohomology-complex.md), equations (11)–(20), before restricting to its image. It is \(O(N^{5/3})\) on quadratic charge prefixes and controls the entire Gaussian tail. Consequently \(\mathcal A_N^{\rm Cart}\) has zero original local and fixed-strength full Gaussian pressure at every target.

The operators commute with \(\rho\). Give each odd operator its usual minus sign on the shifted Cartan summand of the cone. Then (4)–(6) hold on \(\mathscr E_N^{H>0}\). Its \(H=0\) part is the cone of the identity \(\mathsf R_N\to\mathsf R_N\), hence is acyclic. Set
\[
\mathscr K_N=\ker\delta|_{\mathscr E_N^{H>0}},
\qquad
\mathcal K_N=\operatorname{sch}H_Q(\mathscr K_N).
\]
We obtain
\[
\boxed{\mathcal E_N=(1-x)\mathcal K_N.}
\tag{14}
\]

The relative cochains are flat over \(\mathsf R_N\). The original term uses Kostant separation. In the Cartan term, the ordered scalar ring is free over the symmetric invariant ring, and Weyl averaging makes every finite source packet a direct summand of a free module. The projector (5) preserves this property. Fixed \(H\) still gives bounded critical degree.

For \(j=2,3\), define the complete derived fibre currents
\[
\mathscr F_{j,N}
=\mathscr K_N\otimes_{\mathsf R_N}^{\mathbf L}\mathsf R_N/(P_j)
\simeq\mathscr K_N/P_j\mathscr K_N,\qquad
\mathcal F_{j,N}=\operatorname{sch}H_Q(\mathscr F_{j,N}).
\tag{15}
\]
All specialization Tor is included. Applying the same-charge cancellation inside the relative complex gives
\[
\boxed{
\mathcal E_N=\mathcal F_{3,N}-x\mathcal F_{2,N},\qquad
\mathcal F_{j,N}=B_j(x)\mathcal E_N,\qquad
B_j(x)=1+x+\cdots+x^{j-1}.}
\tag{16}
\]
For the previously established \(U_N=I_N-A/D_N\),
\[
\boxed{
U_N=\left(\mathcal A_N^{\rm Cart}-A/D_N\right)
+\mathcal F_{3,N}-x\mathcal F_{2,N}.}
\tag{17}
\]
The reference in parentheses has zero original local and full Gaussian pressure by (13) and [maximizing-root-pressure.md](maximizing-root-pressure.md). Every reflected, torsion, contact, and extension contribution remains in this exact assembly.

Let \(\Delta_N\) be the scalar discriminant. The full off-diagonal restriction theorem in [torsion-finite-stratum.md](torsion-finite-stratum.md), equation (17), makes (11) a quasi-isomorphism after inverting \(\Delta_N\). It retains the complete nonlinear differential through a finite transverse filtration. Passing to the ordered cover and then taking finite Weyl invariants gives precisely the Cartan target used here.

Thus \(\mathscr E_N[\Delta_N^{-1}]\), and its projector summand \(\mathscr K_N[\Delta_N^{-1}]\), are acyclic. Flat localization commutes with the derived specialization in (15). Therefore
\[
\boxed{
\operatorname{Supp}_{\mathsf R_N}H_Q(\mathscr F_{j,N})
\subset V(\Delta_N,P_j),\qquad j=2,3.}
\tag{18}
\]
The \(P_j\) action is zero on the quotient complex. Discriminant torsion may have arbitrarily large annihilator order; all its thickness remains. No localized Euler series is formed.

## The joint fibre norm preserves the original pressure

Let \(e_N(a)\) and \(f_{j,N}(a)\) be the original four-charge coefficients of \(\mathcal E_N\) and \(\mathcal F_{j,N}\). With \(e_1=(1,0,0,0)\), (16) is
\[
\begin{aligned}
f_{2,N}(a)&=e_N(a)+e_N(a-e_1),\\
f_{3,N}(a)&=e_N(a)+e_N(a-e_1)+e_N(a-2e_1),\\
e_N(a)&=f_{3,N}(a)-f_{2,N}(a-e_1).
\end{aligned}
\tag{19}
\]
Each fibre coefficient is already its complete signed Euler sum. A positive sum over the two channels is taken only afterward.

For a charge window \(W\), let \(W^{+r}\) be its enlargement by at most \(r\) lattice steps in the scalar charge. Minkowski and the finite inverse in (19) give
\[
\left(\|f_2\|_{2,W}^2+\|f_3\|_{2,W}^2\right)^{1/2}
\le\sqrt{13}\,\|e\|_{2,W^{+2}},
\]
\[
\|e\|_{2,W}
\le\sqrt2
\left(\|f_2\|_{2,W^{+1}}^2+\|f_3\|_{2,W^{+1}}^2\right)^{1/2}.
\tag{20}
\]
The analogous \(\ell^1\) bounds are finite as well. A fixed intensive window has only polynomially many coefficients, so its \(\ell^1\) and \(\ell^2\) rates agree. The lattice enlargements disappear after the all-integer-rank limit and then the shrinking-window limit. Together with the complete Cartan error bound, this proves equality of both original local rates with the joint fibre rates. Neither individual fibre is assumed to have a lower limit, and the larger channel may change with rank.

Set \(n=N^2\). For the full Gaussian define
\[
G^{\rm fib}_{N,\kappa}(\alpha)
=\frac1{2n}\log\left(
1+\sum_a(|f_{2,N}(a)|^2+|f_{3,N}(a)|^2)
e^{-2\kappa|a-n\alpha|^2/n}\right).
\tag{21}
\]
Then
\[
\boxed{
G^{\rm fib}_{N,\kappa}(\alpha)-G^I_{N,\kappa}(\alpha)
\longrightarrow0
\quad\text{for every fixed }\alpha,\ \kappa>0.}
\tag{22}
\]

For the full-tail proof, a fixed strict physical-grading torus gives
\[
|e_N(a)|\le\exp(C_bN^2+b\,j(a))
\tag{23}
\]
at a fixed \(b>0\). The complete letter majorant uses at most \(N^2-1\) adjoint colours; the Cartan term obeys a smaller bound. Both finite filters preserve (23). Since \(j\) is linear, the Gaussian contribution outside \(|a-n\alpha|\le Kn\) has arbitrarily negative quadratic rate for a sufficiently large fixed \(K\).

Inside that region, shifting the scalar charge by one or two changes the square-root Gaussian weight by at most \(e^{C_{\kappa,K}}\). Apply (20) with these factors. The full tail is exponentially smaller than the added one, so the augmented logarithmic norms differ by \(O_{\kappa,K}(1)/N^2+o(1)\). The zero-pressure Cartan estimate then replaces \(\mathcal E_N\) by \(I_N\), proving (22) without a charge-tail deletion.

A lone finite scalar factor can cancel a long coefficient segment. Here there is both a finite forward map and a finite inverse from the joint array. The pressure equivalence does not assume that multiplication by \(1-x\), \(1+x\), or any single scalar factor preserves a local rate.

## Adjacent rank-scale Casimir fibre

The construction works with any two nonzero homogeneous scalar invariants of adjacent degrees \(d,d+1\): multiply \(\mathscr K_N\) by the degree-\(d+1\) invariant and \(s\mathscr K_N\) by the degree-\(d\) invariant. Cochain flatness makes the same-charge subcomplex a genuine zero-Euler pair.

For \(N\ge4\), choose the independent Casimirs \(P_{N-1},P_N\). Their complete relative fibre currents obey
\[
\mathcal F_{N,N}=B_N(x)\mathcal E_N,\qquad
\mathcal F_{N-1,N}=B_{N-1}(x)\mathcal E_N,\qquad
\boxed{\mathcal E_N=\mathcal F_{N,N}-x\mathcal F_{N-1,N}.}
\tag{24}
\]
The forward filters have length and shifts \(O(N)\); the inverse still has one shift. The norm cost is polynomial and the intensive displacement is \(O(N^{-1})\). In the Gaussian proof the extra weight cost is \(e^{O_{\kappa,K}(N)}\), still subquadratic. Thus their joint norm also preserves both original local rates and every fixed-strength full Gaussian pressure.

This interfaces exactly with the scalar degree-\(N\) occupied-bottom difference:
\[
(1-x^N)I_N
=(1-x)\mathcal F_{N,N}
+(1-x^N)\mathcal A_N^{\rm Cart}.
\tag{25}
\]
The last term has complete zero pressure, since its scalar translation is only \(N=o(N^2)\). The occupied-bottom current alone remains a scalar difference of a signed fibre. Its pressure is not identified with the original merely from (25); the adjacent fibre pair has the finite inverse.

## Actual growth test and remaining estimate

There is an explicit obstruction to estimating the fibres from their support alone. At every inherited strict ordinary-core saddle, \(B_2(x)\) and \(B_3(x)\) are bounded analytic and nonzero because \(|x|<1\). The complete bounded-insertion theorem from [macroscopic-torsion-asymptotic.md](macroscopic-torsion-asymptotic.md), together with the zero-pressure Cartan error, gives
\[
\boxed{
s_-^{\mathcal F_j}(\alpha(b))
=s_+^{\mathcal F_j}(\alpha(b))
=S(b)>0,\qquad j=2,3.}
\tag{26}
\]
The companion gives all-rank bounded-displacement coefficient witnesses and the full Gaussian bounds
\[
S(b)\le g_\kappa^{\mathcal F_j,-}(\alpha(b))
\le g_\kappa^{\mathcal F_j,+}(\alpha(b))
\le S(b)+\frac{|b|^2}{4\kappa}.
\tag{27}
\]
All normal thickness and quotient Tor remain in these positive-rate signed fibres. This is not a new original equality density. It rules out an \(o(N^2)\)-colour or subquadratic-multiplicity complete model justified solely by the support \(V(\Delta_N,P_j)\).

At the small targets and the benchmark, the coherent \(Q\)-homology inside (15) still has no evaluated signed rate. The new joint representation inherits the current full upper ceilings through its finite-filter bounds but does not improve them. Forgetting internal parity, applying a classwise conductor, or using a scalar-boundary amplitude would again omit the required cancellation.

The completed progress is an actual same-charge cancellation on the full complex, relative descent to two supported derived fibres, and a joint coefficient norm with a finite inverse to the original signed array. The remaining estimate is their signed growth at the previously uncontrolled densities. No new original equality region, complete upper improvement, or counterexample is claimed.
