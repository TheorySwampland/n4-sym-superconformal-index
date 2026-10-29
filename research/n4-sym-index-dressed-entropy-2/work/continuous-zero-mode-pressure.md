# Complete zero-mode current of the three-coset family

Date: 2026-10-28. Fifteenth analytic batch, starting from e8f2f40. Status: a new complete zero-target packet theorem for the three-coset continuous family, including its actual first normal jet, vector and electric ends, and coherent proper-trace cap correction. New derivations await independent review. The exploration entry was reread in full. The standard determinant and previous whole-fiber scalar identities are inputs; no unchanged proof or parameter scan was repeated.

On one compatible all-rank physical regulator, the sum of the absolute values of the **complete three-coset packets** has zero upper quadratic pressure. The statement uses the newly completed original proper-trace representation. It includes the neighboring generic roots and the discriminant, wheel, and period-carry terms belonging to these packets. It is not obtained by dividing only the source restricted to a curve.

Other nonstandard physical-fiber components remain in the exact original trace. No full-index pressure or four-charge coefficient entropy is established.

## Common parameter and normalization

Keep the supporting radii and rational centre
\[
L=\log4,\quad Q\asymp\log^2N,\quad Q\nmid N,\quad Q>53,\quad
\delta_N=\frac{2L}{2Q-1},
\]
\[
\tau_N=-\frac5{24}+\frac{iQ\delta_N}{2\pi},\qquad
\alpha_*=-\frac{17}{36}+\frac{i\delta_N}{4\pi}+\frac1Q,\qquad
\alpha_N=\alpha_*+t_N.
\tag{1}
\]
Here \(t_N\) is one common real fine selection. The physical fugacities remain
\[
a=e^{2\pi i\alpha_N},\quad x=a^2,\quad u=v=p/a,\quad
p=q=e^{2\pi i\tau_N}.
\tag{2}
\]
Thus \(xuv=pq\), every original radius is unchanged, and the limiting supporting point is unchanged. The new exclusions below fit in the same interval with
\[
\log(1/r_N)=O(m/\log^4m),\qquad N=3m.
\tag{3}
\]
They preserve the completed standard theorem, transition normal theorem, and [full deep source/normal theorem](deep-nonstandard-pressure.md). The final phase is also chosen outside the flavour torsion set, as permitted by the positive-measure common selection and required by the carried proper-trace construction. At ranks not divisible by three the packet family considered here is empty; no rank subsequence is selected.

For \(N=3m\), let \(H\subset E_{\tau_N}\) have order \(m\), and put
\[
K=[2]^{-1}H,\qquad S=K\setminus H,\qquad
\Delta_{H,\perp}(1)=\prod_{\chi\in\widehat H\setminus\{1\}}\det B_{H,\chi}(1).
\]
The input scalar coefficient is
\[
\boxed{\mathcal A_H=\frac{\mathcal Z_S}{4\Delta_{H,\perp}(1)}.}
\tag{4}
\]
The numerator includes the original \(SU(N)\) Cartan factor, and every nontrivial \(H\)-character block is in (4). The two zero-mode variables have not been divided out. The joint transition and deep theorems give
\[
\log\left(1+\sum_{|H|=m}|\mathcal A_H|\right)=o(N^2),\qquad
\max_{H,\chi\ne1}\log^+|d_{H,\chi}|^{-1}=o(N^2),
\tag{5}
\]
where \(\det B_{H,\chi}(\xi)=d_{H,\chi}\mathfrak n(\xi)\) and \(\mathfrak n(\xi)=(\xi+1)^2/\xi\). In the very deep region the individual inverse bound is \(Cm\). The deep inverse **product** need not be subquadratic; its quadratic action has already been combined with the source in the first bound of (5).

All current values retain the exact original normalization
\[
c_N=\frac{\mathcal I_1^{N-1}}{N!},\qquad z_N=1,\qquad
d\mu=\prod_{i<N}\frac{dz_i}{2\pi iz_i}.
\tag{6}
\]
When \(\mathcal Z\) rather than the pair product is used in a reduced density, the Cartan factor is already present and the remaining prefactor is \(1/N!\). Linear Fourier and quotient-coordinate changes, the common SU direction, and finite gauge-frame changes retain their actual Jacobians. Their coefficient costs are at most \(\exp[O(N\log N)]\). No extra \(U(1)\) theory is introduced.

## Original assignment before the estimate

The [primitive proper-trace theorem](../tmp/primitive-bethe-trace.md) supplies the exact original assignment
\[
\boxed{I_N=\mathcal T_N(\mathbf1).}
\tag{7}
\]
Here \(\mathcal T_N\) is the complete proper generic-fiber trace, continued holomorphically to the physical target. Its dynamically periodic source is
\[
\mathcal G_N=\mathcal W_N
\prod_{i<N}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{8}
\]
The theorem derives (7) from the full original primitive annular period. Its wrong-denominator cancellations and complete partial traces assemble every former side, proper face, deleted corner, and transport term; those terms were not individually set to zero.

We use the physical zero-target value of this exact trace current. A packet contains all its nearby generic branches and all end branches. At a vector collision the exact finite Weyl pushforward below is performed before localization; it has no additional distribution supported only on the collision locus. This gives a current-supported packet even when the unsaturated equations have spurious coincident-root strata.

Let \(\mathfrak P_{H,N}\) denote the complete packet belonging to the three-coset curve for \(H\), including its full Weyl orbit, reference choices, and attached end resolutions. It carries (6) and the ordinary ordered residue orientation inherited from (7). The following isolation and current-transformation arguments justify this definition before a pressure estimate is taken.

## Complete curve and regular isolation

On \(E_{\tau_N}/H\), let \(R_H\) be the full degree-three multiplier. Its fibers are degree-three divisors in \(|3[0]|\). In additive edge coordinates,
\[
R_H(X)=R_H(Y)=R_H(Z)=\xi,\qquad X+Y+Z=0.
\tag{9}
\]
The reduced gauge configuration is \((0,X+Y,X)\), and its multipliers are
\[
A_1=R_H(Y)/R_H(Z),\qquad
A_2=R_H(X)/R_H(Y),\qquad A_0=(A_1A_2)^{-1}.
\tag{10}
\]
The actual nonzero-character equations vanish identically on the three-orbit fixed subspace. Their inverse blocks eliminate precisely those directions; the zero-target elimination graph is zero, with no frozen-normal substitution.

If at least two of \(X,Y,Z\) are distinct, the third fiber point is determined by the Abel sum, including multiplicities. Thus (10) gives exactly (9), with its ordinary ramification branches. The alternative \(X=Y=Z=t\) has \(3t=0\) and is a standard order-three extension \(J/H\) or the fully coincident identity. A nonidentity extension meets (9) only at a triple fiber, equivalently when its relevant standard eigenvalue vanishes. The completed standard theorem excludes this and supplies quantitative individual clearance from its product lower bound and the polynomial upper bounds on the other eigenvalues.

At every other regular point, some reduced equation is a primitive local defining function for the curve. Together with the nonzero hard blocks, this excludes another regular physical branch through that point. The vector and electric ends are treated separately below.

## Common exclusion of the identity triple end

The [normal-jet companion](../tmp/continuous-normal-jet-bound.md) supplies the actual pole anchor
\[
K_{H,0}(\alpha)=\sum_{h\in H}\mathcal K_\alpha(h)
=\frac1{2\pi i\omega}
\frac{\wp''(\alpha/\omega;\sigma)}{\wp'(\alpha/\omega;\sigma)}.
\tag{11}
\]
Its physical-flavour pole degree is at most \(4m\), its residue at every point of \(H\) is \(-3/(2\pi i)\), and its pole spacing is at least \(c/m\). The Green divisor bound consequently has controlled normalization.

Over all \(H\), the zero degree is at most \(4m^2(1+\log m)\). Deleting disks of radius \(r_N\) divided by a sufficiently large polynomial in \(m\) removes an arbitrarily small fixed fraction of the existing interval. One common remaining point obeys
\[
\boxed{
\max_H\log^+|K_{H,0}|^{-1}
\le Cm\{\log(m+e)+\log(1/r_N)\}
=O(m^2/\log^4m+m\log m)=o(N^2).
}
\tag{12}
\]
The identity triple fiber is therefore absent at the actual regulator, while close approaches remain quantified. This is a legal common phase refinement, not deletion of a physical end after evaluating it. All six actual ramification ends remain.

## Complete vector packet

Every actual vector end now has pair collisions. For a pair difference \(d\), use \(q=d^2\). Equivariance gives the exact difference equation
\[
F_-=d\,G(q,\ldots).
\tag{13}
\]
The vector source has \(d^2\), the coordinate change has \(dd=dq/(2d)\), and the row factor supplies the remaining \(d\). These cancel in the complete quotient carrier.

The **whole Weyl packet** is grouped with its source, target, and gauge frames. A fixed-anchor version of (8) has only one remaining vector zero and can have the local compensator \(1+h/d\). Saturating that one ordered source would create a false normal-jet pole. Instead use the normalized Reynolds average of the complete packet. Every fixed-anchor proper source vanishes at least once on every collision hyperplane; invariance makes its reflection-normal order even. The average is therefore divisible by the full Vandermonde square. Its physical restriction is still the original source.

For a generic difference target \(\eta\), summing both lifts gives the exact factor
\[
\frac{qG}{qG^2-\eta^2}.
\tag{14}
\]
A centered complex target average converges to \(1/G\), including \(q=0\), and is bounded by \(1/|G|\). The odd target term is retained and averages to zero. Holomorphic target-dependent units remain in this limit. Conditional integration in a common radial target ball gives the product statement for all pairs. There is no omitted distribution supported only on \(q=0\).

On a fixed complete boundary, the same physical value can be computed using a Weyl-invariant potential deformation and then its zero-target limit. Its values at nonzero target are not identified with those of the ordinary target deformation. Regular quotient lifts cancel their local Weyl factor; generic spurious Weyl-fixed critical points have zero vector source. All transported faces belonging to the fixed boundary remain.

On the physical family the actual saturated hard block satisfies
\[
\det B^{\rm sat}_{H,\chi}
=d_{H,\chi}\frac{\mathfrak n(\xi)}{U_HV_{\rm fiber}^2},
\tag{15}
\]
where \(U_H\) is the retained nonzero coordinate/frame unit. This quotient has a nonzero limit at the pair-vector end. In the joint source/normal density only one geometric unit remains, not one uncontrolled inverse per character. Equations (5) and (12) bound its size and first jet by \(\exp[o(N^2)]\) relative to \(|\mathcal A_H|\).

The saturated zero-mode branch is primitive and smooth. Coincident-root pieces on which the saturated equations do not vanish have zero physical trace current by (14). Every approaching branch of ordinary roots must satisfy the saturated equations. The hard inverse and primitive zero-mode equation therefore retain all such branches in this packet. This is an exact current projector, rather than a claim that every unsaturated Weyl-fixed stratum is geometrically absent.

## Every electric opening direction

At an electric end, each \(h\in H\) has an actual wheel triple. Resolve it individually by
\[
\boxed{u_h=\sigma_hv_h^2,\qquad w_h=v_h.}
\tag{16}
\]
The complete multipliers become
\[
A_{A,h}=a_h(\sigma v^2,v,c)\frac{(1-\sigma_hv_h)^2}{\sigma_h},
\qquad
A_{B,h}=\frac{b_h(\sigma v^2,v,c)}{(1-\sigma_hv_h)^2},
\qquad
A_{C,h}=c_h^{\rm unit}(\sigma v^2,v,c)\sigma_h.
\tag{17}
\]
Every cross-wheel factor is in the holomorphic nonzero units. Prime flavour clearance keeps its divisor away. The complete source pole \(\prod_hu_h^{-1}\) and coordinate Jacobian \(\prod_hv_h^2\) cancel exactly. The remaining \(\prod_h\sigma_h^{-1}\) is a holomorphic unit near the physical point.

A finite nonzero target forces \(\sigma_h\) to a finite nonzero value: a finite nonzero limit of \((u_h-w_h)^2/u_h\) at \(u_h,w_h\to0\) forces \(u_h\asymp w_h^2\). Thus no missing \(\sigma_h=0\) or \(\infty\) chart approaches this physical fiber point. The affine vector \((v_h)\) includes every mixed opening direction.

On the uniform curve \(v_h=v\), the actual input-coordinate Jacobian of each hard block is \(v^2\). Hence
\[
\det B^{\rm resolved}_{H,\chi}
=v^2d_{H,\chi}\mathfrak n(\xi)
\longrightarrow c_Hd_{H,\chi}\ne0,
\qquad \xi=c'_Hv^2+O(v^3).
\tag{18}
\]
The resolved hard map, with the **original constant targets**, is holomorphic and invertible in every nonzero-character direction at \(v=0\). Its implicit solution gives a proper one-branch local hard trace containing every nearby generic normal root.

The free projective directions in a common substitution \(v_h=tr_h\) are not an omitted independent fiber. That substitution is an extra blowup of the regular affine point \(v=0\), with ordinary blowup Jacobian \(t^{m-1}\). Every remote \(r_h=0\) or \(\infty\) direction descends to the same product chart. The proper pushforward retains them all.

After this hard trace, use \(h=F_A\) as primitive normal coordinate. The exact reduced geometry is
\[
F_B=h\,v\,U(h,v),\qquad U(0,0)\ne0,\qquad
\Psi=\frac{P(h,v)\,dh\wedge dv}{(2\pi i)^2h^2vU(h,v)}.
\tag{19}
\]
The carrier \(P\) is holomorphic and retains the full resolved source, hard trace, and equation units. The electric end has the actual normal residue
\[
\eta_{\rm el}
=\left.\partial_h(P/U)\right|_{h=0}\frac{dv}{2\pi iv}.
\tag{20}
\]
Its simple pole and coefficient remain. They are not set to zero by importing a native rank-three cancellation. The reciprocal end has the same complete chart. Equation (19) shows that the local zero set is exactly the attached curve \(h=0\); no extra regular branch enters through an unexamined opening direction.

## Proper-packet separation

The regular-point argument, exact vector-current projector, and product-wheel charts cover the compact normalized three-coset curve. Nonidentity triple fibers are excluded by the standard theorem and the identity triple by (12). Its current-supported saturated closure is consequently separated from every other regular physical-fiber branch. All coincident strata have been included in the exact vector pushforward, with no unexplained collision-supported remainder.

A sufficiently small common target neighborhood contains the complete nearby generic roots. The hard inverses and coordinate conversions cost at most \(\exp[o(N^2)]\), so the chart and target radii can be chosen \(e^{-o(N^2)}\). The smaller common auxiliary domain used for the original proper trace lies inside them. The construction is at fixed rank before the rank limit.

The complete Weyl packet, reference choices, and subgroup/isogeny lifts enter with their original trace multiplicities and prefactor (6). The physical current projector may be used even if the unsaturated fiber has zero-source Weyl-fixed pieces. It is a zero-target statement; it does not assert equality of two different auxiliary deformations at nonzero target.

Thus \(\mathfrak P_{H,N}\) is an actual grouped contribution to (7). An individual side cap in an older annular-chain representation need not equal the intrinsic cap below. The proper-trace theorem has already assembled that representation coherently. In particular, the earlier positive-rate basic cap is not asserted to vanish individually.

## Actual first normal jet

On a regular primitive chart write
\[
h=F_2,\qquad F_1=hL(h,t),\qquad
\Psi_H=\frac{P_H(h,t)\,dh\wedge dt}{(2\pi i)^2h^2L(h,t)}.
\tag{21}
\]
The density includes (8), all hard residues, SU/Weyl normalization, coordinate Jacobian, and the exact logarithmic-equation unit. The full unsymmetrized residue is
\[
\boxed{\eta_H=
\left.\partial_h(P_H/L)\right|_{h=0}\frac{dt}{2\pi i}.}
\tag{22}
\]
The transverse equation jet is present as well as the source jet.

For \(\mathcal D=\mathcal Z/\Delta_\perp\), differentiation **before restriction** gives
\[
\boxed{
\partial_j\mathcal D|_{\mathcal C_H}
=\mathcal A_H\left[
\mathfrak n(\xi)\,\partial_j\log\mathcal Z|_{\mathcal C_H}
-\sum_{\chi\ne1}
\frac{\partial_j\det B_{H,\chi}|_{\mathcal C_H}}{d_{H,\chi}}
\right].
}
\tag{23}
\]
This contains a **sum** of individual inverse coefficients and does not charge the quadratic deep inverse product again. Equation (5), full gamma product derivatives, and three-by-three cofactor derivatives give subquadratic coefficient bounds relative to \(|\mathcal A_H|\).

At an ordered electric end with \(\xi=s^2\) or \(\xi^{-1}=s^2\), one has \(B_\chi=O(s^{-2})\), \(\partial B_\chi=O(s^{-4})\), and \(\partial\det B_\chi=O(s^{-8})\). The first ambient jet therefore has pole order at most eight, independently of rank. At the vector end the kernel has no vector pole and \(\mathfrak n\) cancels the source logarithmic derivative pole. The complete quotient resolutions above, rather than this removable ambient value alone, give the current extension.

The conversion unit is kept exactly:
\[
\mathcal U_{\log}=\prod_{i<N}\frac{\log A_i}{1-A_i},
\qquad
\partial\log\mathcal U_{\log}|_{A_i=1}
=-\frac12\sum_{i<N}\partial\log A_i.
\tag{24}
\]
Fixed coordinate units and their derivatives have the same controlled scale. Direct product and cofactor bounds give neighborhoods of radius \(e^{-o(N^2)}\) relative to the known joint density, rather than applying Cauchy to an unknown source amplitude.

## Assigned coherent cap correction

The proper source equals the physical source on the curve but not to first normal order. Put
\[
E_a=\sum_{i\text{ in orbit }a,\ i\ne\text{anchor}}\mathcal L_p(z_i),
\qquad \mathcal L_p(z)=z\theta_p'(z)/\theta_p(z).
\tag{25}
\]
Then
\[
\mathcal G/\mathcal W=1-\sum_{a=0}^2E_aF_a+O(F^2),
\qquad F_0=-F_1-F_2+O(F^2).
\]
Let \(\Omega_H^{\rm phys}\) be the full physical hard-reduced numerator two-form, with the same normalization, coordinate, and equation units used in \(\eta_H^{\mathcal W}\). Define \(\nu_1^{\rm unit}=-\operatorname{Res}(\Omega_H^{\rm phys}/F_2)\) and \(\nu_2^{\rm unit}=-\operatorname{Res}(\Omega_H^{\rm phys}/F_1)\). The full first-jet relation is
\[
\boxed{
\eta_H^{\mathcal G}
=\eta_H^{\mathcal W}
+(E_1-E_0)\nu_1^{\rm unit}
+(E_2-E_0)\nu_2^{\rm unit}.
}
\tag{26}
\]
It uses the complete Weyl/frame grouping at vector ends. These extra terms are not optional.

For a quotient period \(\lambda\in L_H\), its actual vertical carry is
\[
\ell_\lambda=m\,\operatorname{Im}\lambda/\operatorname{Im}\tau\in\mathbb Z.
\tag{27}
\]
The physical normal residue changes by \(\ell_\lambda\nu^{\rm unit}\), while the corresponding \(E_a\) changes by \(-\ell_\lambda\). Equation (26) is therefore a genuine meromorphic period-invariant completion. It is the coherent cap correction assigned by the exact proper trace, not a separate identification of an old open side cap with a chosen filling.

Every term in (26) has the fixed endpoint order and subquadratic coefficient bound. The physical contact and period-carry terms are estimated, not erased by a cyclic denominator average.

## Complete zero-mode operation

On the ordered normalized curve,
\[
L_0=L(0,t)=\frac{v_X}{v_Z}=\frac{K(Z)}{K(X)},\qquad \deg L_0\le16.
\tag{28}
\]
Its genus is four in the regular case, so there are at most \(38\) critical points of \(L_0\). Electric and ordinary ramification end ratios are \(0,\infty,-1\); ordinary vector end ratios lie in \(\{1,-2,-1/2\}\). Choose \(r\in[5/4,7/4]\) at a fixed positive distance from the moduli of the remaining finitely many critical values. The gap is uniform in rank. This gives the **whole** canonical lemniscate \(\gamma_r=\partial\{|L_0|<r\}\), not an arbitrary winding class.

For the standard ordered \((F_1,F_2)\) orientation,
\[
\boxed{
\int_{|F_2|=\epsilon,\ |F_1|=r\epsilon}\Psi_H
=-\int_{\gamma_r}\eta_H^{\mathcal G}.
}
\tag{29}
\]
The sign follows from \(d\arg F_1\wedge d\arg F_2=-d\arg h\wedge d\arg L\). The motion of the level contributes the exact differential
\[
-d_t\left[\frac{P_HL_h}{L L_t}\right]_{h=0},
\tag{30}
\]
which cancels on the complete closed level with its actual seams and end caps. It is not discarded on an open side current.

All generic target roots approaching this packet occur in the complete inverse fibers of \(L\), with the hard roots and the end resolutions already included. A fixed complete boundary has a holomorphic target germ. Centered averaging, or its physical-target limit, gives (29). The integral is not asserted to be constant at nonzero target.

The finite-degree geometry is quantitative. Nonvector triple-fiber discriminants are controlled by the corresponding standard rank-\(3m\) eigenvalues; the elliptic discriminant costs \(\exp[O(Y)]\); and (12) controls the identity near-triple. Since \(Y\le Cm\), these fixed-degree coordinate and branch-conversion costs are subquadratic. Combining this with (22)–(26), the whole level, every attached end packet, and its coherent cap correction obey
\[
\boxed{
|\mathfrak P_{H,N}|
\le|\mathcal A_H|\,
\exp\{\varepsilon_NN^2+C N\log(N+e)\},
\qquad \varepsilon_N\longrightarrow0,
}
\tag{31}
\]
uniformly in every subgroup shape and shear. All finite Weyl, reference, and cover multiplicities are included in the normalization cost. This is a completed two-variable current bound using the actual first normal jet and exact original trace assignment.

## Whole-family pressure and remaining trace

There are at most \(m(1+\log m)\) subgroup labels. Equation (5), (31), and the empty-family convention for \(3\nmid N\) give
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{\substack{H\subset E_{\tau_N}\\ |H|=N/3}}
|\mathfrak P_{H,N}|\right)=0.
}
\tag{32}
\]
Each complete physical family is counted once; all its ordered Weyl and reference representatives are already inside \(\mathfrak P_{H,N}\). A generic three-coset configuration has translation stabilizer exactly \(H\). An enhanced stabilizer makes its three quotient points a subgroup configuration and meets the continuous curve only at an excluded standard spectral zero. The end transformations retain the whole limiting packet rather than creating a second label.

These packets are exponentially smaller than the basic standard contribution of rate \(P_0\) and cannot supply its cancellation by themselves. The exact original trace still contains every other nonstandard or excess physical-fiber component, whose signed sum has no established rate here. Equal nomes do not perform the independent fourth-charge extraction.

The result is a complete continuous-family current estimate, not a proof of the universal entropy equality and not a claim that every original cap is small in every representation.
