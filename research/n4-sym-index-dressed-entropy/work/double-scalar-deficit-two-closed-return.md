# Deficit-two closed return

Date: 2026-10-20. One actual polar component at deficit \(D=2\) closes as a finite signed operator. Its residual projector is \(P_0=1\). Expose its two original anchors before clearing the remaining core, and select the term with no additional raw boundary rows in the exact core expansion. The resulting four-slot source is an existing physical cleared-core determinant with the original source expectation and filter, rather than a new holomorphy hypothesis. The complete transported representation of this component, including its inverse and outgoing crossing tubes and original faces, has a regulator-uniform bound after recombination. Its real Fourier integral is controlled by the existing quadratic core tail.

The component is the pure-return projection of the one-positive-capture block. Other boundary-row terms, nonreturn divisors, the zero-positive and two-positive components, and the deficit-three square family remain outside this result. In particular, this note does not assert a norm for the whole deficit-two sector.

## Select the actual component before clearing

The normalized deficit-two positive primitive has the exact expansion

$$
\frac{P_2(A-\rho)}{2}
=\frac{P_2(A)}2-\rho(C_1-b)+\frac{\rho^2}{2}.
\tag{1}
$$

Its component with exactly one positive capture is therefore

$$
\rho(b-C_1).
\tag{2}
$$

Here \(b\) denotes the inner-circle current of radius \(b_0\), while \(C_1\) denotes the first outer-circle current.

Fix distinct original labels \(v,w\). The positive mark chooses \(x=sv\), and the inverse mark chooses the pure-return channel involving \(q=w/s\), with \(s\in\{t,u\}\). Keep both \(v,w\) explicit before applying any core row operation. At deficit two there are initially \(N-2\) original roots; the remaining core thus has

$$
m=N-4
\tag{3}
$$

original labels, while the four explicit physical slots are \((v,x,q,w)\).

Apply the exact identity of [boundary row source](double-scalar-boundary-row-source.md) to these remaining \(m\) roots:

$$
\det\mathsf X^B
=
\sum_{S,J}
(-1)^{\sum S+\sum J}
\det\mathsf E^B_{S,J}\,
\det\mathsf Y^A_{S^c,J^c}.
\tag{4}
$$

Choose its actual term \(S=J=\varnothing\):

$$
\mathcal C^{(0)}(v,x,q,w;\lambda)
=\det\mathsf Y^A(v,x,q,w;\lambda).
\tag{5}
$$

No extra raw root is exposed in this term. The pole \(q=w/s\) remains in the explicit four-slot kernel: the selected anchor \(w\) has not been included in the core in (4). This order matters. Clearing \(w\) into an analytic core first would remove its pole from that analytic component and would not justify subsequently selecting the same capture there.

The superscript \((0)\) denotes this term of the row expansion, not omission of its clearing polynomial, light flavors, or source fields. Its Gaussian level, balancing data, Fourier normalization, and original-rank source expectation are unchanged.

## The physical four-slot source

Let \(\mathscr G^{(0)}_{N,2}(v,x,q,w;\lambda)\) be the following actual regular factor: multiply (5) by the inherited regular four-slot weights, retain every original source-field value at those slots, apply the original source expectation, and perform the established collective-probe operation for the original \(N\)-slot filter. The four-slot scalar factors \(Q\) responsible for the specified polar block are kept outside this factor.

Equivalently, if \(\mathcal L_N\) denotes that existing collective-probe operation and \(\mathcal R_{N,2}\) the inherited regular weights, this is the exact linear construction

$$
\mathscr G^{(0)}_{N,2}(Z;\lambda)
=
\mathcal L_N\,
\mathbb E_{\rm original}
\left[
\mathcal R_{N,2}(Z;\text{fields})\,
\det\mathsf Y^A(Z;\lambda,\text{fields},\text{probes})
\right],
\quad Z=(v,x,q,w).
\tag{6}
$$

The core path \(A\) in (6) is fixed. Formula (6) uses no inverse core determinant and no source measure reconstructed at rank \(N-4\).

Equations (14)–(18) of the boundary-row note apply to this specific \(S=J=\varnothing\) term. On the inherited physical-slot tube of radius \(\rho=c\beta\),

$$
\|\mathscr G^{(0)}_{N,2}(\,\cdot\,;\lambda)\|_\rho
\le \mathfrak M_{N,2}(\lambda),
\tag{7}
$$

and normalized ambient source derivatives obey the corresponding Cauchy bounds. This is an application of the already established physical source estimate to the explicit determinant (5), not an assumption that a remaining singular operator acts boundedly on arbitrary holomorphic functions.

At high Fourier parameter, the rank-\(m\) term has the tail exponent

$$
K_m=\left\lceil\frac{m^2}{2}\right\rceil.
\tag{8}
$$

Using the weaker accepted uniform selected-minor exponent would also suffice. The source expectation retains its \(O(D)=O(1)\) exceptional-field allowance. Taking the finitely many derivatives below does not increase that field count or alter the original filter.

## Exact polar operator with no residual auxiliary

The inverse and outgoing histories in (2) have opposite pure-return residues. On the original unit-root plateau, \(b\) encloses the inverse node but not the outgoing node, whereas \(C_1\) encloses both. The exact calculation and transported chain identity are given in [deficit-two return transport](double-scalar-deficit-two-return-transport.md). Thus the return projection of (2) is the inverse return, equivalently the negative of the outgoing return, with coefficient \(+A_{4,s}\) in the logarithmic \(v/w\) orientation.

There is no residual auxiliary contour in this component:

$$
\frac{P_{D-2}(A-\rho)}{(D-2)!}\bigg|_{D=2}=P_0=1.
\tag{9}
$$

Put \(v=e^{2\pi i x}\), \(w=e^{2\pi i y}\), with both original roots on their same original interval \(I=[a_-,a_+]\), of length \(L<1/8\). For the return projection define the actual source value

$$
G^{(0)}_{4,s}(v;\lambda)
=
\mathscr G^{(0)}_{N,2}(v,sv,s^2v,s^3v;\lambda).
\tag{10}
$$

The physical slots in (10) are evaluated on the meromorphic return. The original two-root Fourier phase remains

$$
\Phi_\lambda(x,y)=e^{-i\lambda(x+y)}
\tag{11}
$$

at the original real coordinates. It is not substituted into (10).

After collecting the two ordered roles of this original root pair, the initial polar operator is exactly

$$
\begin{aligned}
\mathcal T^{(0)}_{N,2}(\lambda)
={}&\int_{I^2}\Phi_\lambda(x,y)\,[t,u]_s
\Bigl\{
\Xi(s;t,u)\bigl[
G^{(0)}_{4,s}(v;\lambda)\mathcal K_{r_s}(x-y)\\
&\hspace{43mm}
+G^{(0)}_{4,s}(w;\lambda)\mathcal K_{r_s}(y-x)
\bigr]\Bigr\}\,dx\,dy .
\end{aligned}
\tag{12}
$$

Every original Weyl and sector normalization multiplies (12) unchanged. Summing marked original pairs uses their actual label multiplicity; its crude upper bound is \(O(N^2)\), if a separate bound for that sum is desired. There is no additional residual-projector coefficient or inserted \(1/2\) in (12).

The remaining original labels have already been integrated in the signed determinant (5). There is therefore no unestimated singular source operator behind (12). Its only raw variables are the two original roots, and its explicitly retained singularities are the two pure-return divisors and their color confluence.

## Uniform norm and the completed transport

Assume the physical small cubic neighborhood satisfies \(\operatorname{Im}r_s>0\) and \(|r_s|\le L/4\) along the logarithmic color interpolation. The original complete root square is used; it is not replaced by independently estimated clipped cells. The embedding in (10) has bounded derivative coefficients, independently of \(N\). Applying (7) to the exact numerator identity and signed Cauchy estimate in [paired return Cauchy current](double-scalar-paired-return-cauchy-current.md) gives

$$
\boxed{
|\mathcal T^{(0)}_{N,2}(\lambda)|
\le
C\,L\left(1+\frac L\rho\right)^2
\mathfrak M_{N,2}(\lambda)\,
(1+L|\lambda|).
}
\tag{13}
$$

This retains the actual source-width dependence if the original root interval is longer than \(\rho\). No artificial partition into intervals of length \(\rho\) is needed. The factor preceding \(\mathfrak M_{N,2}\) is polynomial in the inverse source width and has no dependence on the exterior regulator or on \(1/|t-u|\).

For an explicit completed representation, take the actual equal-modulus wall

$$
|t|=|u|=e^\delta,\qquad
b_0=e^{-\delta/2},\qquad
R_1=e^{16\delta},
\tag{14a}
$$

where the outer radius is the \(j=1\) instance of the original prescription in [radial level reduction](double-scalar-radial-level-projector.md). Move both selected original roots by the same logarithmic radial amount \(h\), from \(h=0\) to \(H=\delta\), while keeping the \(q\)-circles fixed. The physical regulator regime gives \(H\ll\rho\). Every ratio \(v/w\) stays fixed, so this root transport crosses no return divisor.

The inverse node has radius \(e^{h-\delta}\), while the outgoing node has radius \(e^{h+2\delta}\). Both remain inside \(C_1\). The inverse node crosses \(b\) at \(h_*=\delta/2\), and the outgoing node stays outside \(b\). Consequently the actual projected mismatch is

$$
k_s(h)
=
[\chi_{b_0}(w/s)-\chi_{R_1}(w/s)]
-
[\chi_{b_0}(s^2v)-\chi_{R_1}(s^2v)]
=
\begin{cases}
1,&0<h<h_*,\\
0,&h_*<h<H.
\end{cases}
\tag{14b}
$$

Here \(\chi_R\) is the winding of the fixed circle of radius \(R\). Thus the terminal fixed-\(q\) branch has zero selected return projection. The exact transport note gives, with its inherited orientations,

$$
\mathcal T^{(0)}_{N,2}
=
\mathcal T^{(0)}_{\rm inverse\ tube}
+
\mathcal T^{(0)}_{\rm four\ root\ curtains}.
\tag{14}
$$

Each term here denotes its full oriented contribution, including its endpoint intersection. The first contains the fixed-\(q\) crossing at \(|w|=|s|b_0\) and the swapped crossing at \(|v|=|s|b_0\), with the complete color sum. The second contains the four sides of the original root square during this common radial motion. Their clipping changes at the same crossing and is retained.

The node angles do not move, and the whole inverse cloud lies inside the original negative phase plateau. There is therefore no new angular or height-transition crossing in this particular transport. If the already existing sector description subdivides it, the transport note retains the corresponding matching side currents. No artificial cut is added. The fixed analytic determinant in (5) introduces no further core-path face. Other four-slot divisors and nonreturn pieces of the same \(q\)-jump belong to the complementary component and have not been declared holomorphic.

Equation (14) is an identity of finite-parameter currents paired with the same source. Therefore (13) bounds its entire right-hand side after recombination. This is the asserted finite operator closure: the completed, genuinely polar transport component has a norm supplied by the actual physical source (6), with \(P_0\) exhausted. It does not require separate absolute bounds for its terminal, tube, or endpoint summands.

The original marked Fourier character is continued as part of the same density during a complex root transport. At each fixed real \(\lambda\), its exact recombination is the original real-root integral (12). One must perform that finite recombination before estimating or integrating in \(\lambda\); a possibly growing Fourier factor on an individual tube is not assigned its own integrable majorant.

## Real Fourier reconstruction

For clarity, let \(M_{\rm F}\) be the established Fourier scale expressed in the same normalization as \(\lambda\). The source estimate has the form

$$
\mathfrak M_{N,2}(\lambda)\le B_{\rm low}
\quad (|\lambda|\le\Lambda M_{\rm F}),
\qquad
\mathfrak M_{N,2}(\lambda)
\le B_{\rm high}
\left(\frac{CM_{\rm F}}{|\lambda|}\right)^{K_m}
\quad (|\lambda|>\Lambda M_{\rm F}),
\tag{15}
$$

with the original deterministic, Gaussian, filter, and physical coercivity allowances in \(B_{\rm low},B_{\rm high}\). No new normalization of the Fourier variable or of those source factors is made.

For \(K_m>2\), the extra first-degree Fourier factor in (13) is integrable. In fact,

$$
\begin{aligned}
\int_{|\lambda|>\Lambda M_{\rm F}}
(1+L|\lambda|)
\left(\frac{CM_{\rm F}}{|\lambda|}\right)^{K_m}d\lambda
={}&2M_{\rm F}C^{K_m}
\left[
\frac{\Lambda^{1-K_m}}{K_m-1}
+LM_{\rm F}\frac{\Lambda^{2-K_m}}{K_m-2}
\right].
\end{aligned}
\tag{16}
$$

The low-frequency integral is at most

$$
2\Lambda M_{\rm F}
(1+\Lambda LM_{\rm F})B_{\rm low}.
\tag{17}
$$

Multiplying (16) by \(B_{\rm high}\), adding (17), and multiplying by the prefactor in (13) gives an explicit exterior-regulator-independent bound for the real Fourier integral of the complete right-hand side of (14). In the large-rank regime the quadratic exponent \(K_m\) absorbs the single added Fourier power. The existing sufficiently large fixed threshold \(\Lambda\) gives the same quadratic tail suppression as before.

These steps can first be performed on a finite real Fourier cutoff, where (14) is an ordinary exact identity. The bounds (13), (16), and (17) then allow removal of that cutoff for the recombined component. This preserves the original real affine trace rather than reconstructing it from a complex merged-root trace.

## Boundary of the closure

The result closes one actual deficit-two polar component, not an arbitrary regular test function: its residual auxiliary projector is exactly exhausted, its remaining original core is the explicit \(S=J=\varnothing\) summand, and its complete transported representation has been bounded after recombination.

Terms with \(S\ne\varnothing\) expose additional original roots and their scalar interactions; they are not included in (13). The nonreturn core divisors of the four-slot rational packet remain in their own component. At \(D=3\), the residual factor is \(P_1(A-\rho)\), and its new physical poles and square contributions require another actual completion. None of these terms is removed by the present \(P_0\) closure.
