# Mixed branch reassembly

Date: 2026-10-20. At fixed real FI parameter, the original mixed core product contour has an exact bulk, partial-capture, and maximal-capture expansion, with both endpoint connectors retained in its cleared path. Continuing the opposite external variables to a broad closed boundary requires the inherited cut-crossing indices. For an explicit common outward-stem continuation those indices are all \(+1\), and the entire correction is the closed chain \(\Gamma_{\mathrm{out}}-2\Gamma_x\). The expansion then stops after \(4k\) captures and has a concrete representation using two scalar-regulator-independent core boundaries.

This reassembles a physical local germ on a specified continued branch. It does not identify an arbitrary mixed angular piece of the completed mean current with that external boundary. The exact additional relative-chain term is described below. No estimate is asserted for a connector chain that has not been included in the inherited homotopy.

The initial core capture sign is that of [closed square current](double-scalar-closed-square-current.md). The broad phase geometry is [broad square completion](double-scalar-broad-square-completion.md). The globally completed circular source current is [closed mean current](double-scalar-closed-mean-current.md), while [pure annular attached current](double-scalar-annular-current.md) explains why angular subdivision retains shared radial faces.

## Physical product contour

Use the full scalar pair kernel
\[
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
\]
There are \(k\) forward anchors \(V=(v_\alpha)\), \(k\) opposite external slots \(W=(w_\beta)\), and \(n\) original core slots. All remaining external factors belong to the complete kernel \(K_E(V,W)\); none is removed before continuation.

Let \(A\) be the positively oriented physical central core arc, with its original two endpoints. In an initial mixed chamber the forward nodes
\[
\mathcal A=\{tv_\alpha,uv_\alpha:1\le\alpha\le k\}
\tag{2}
\]
lie on the outward side of \(A\), while the inverse nodes
\[
\mathcal B(W)=\{w_\beta/t,w_\beta/u:1\le\beta\le k\}
\tag{3}
\]
lie on the opposite side. Every node has the stated angular endpoint clearance. Take an outward radial core displacement of height \(H=O(\beta)\), beyond the forward nodes, and denote the shifted horizontal arc by \(C_H\).

Let \(E_{\mathrm l},E_{\mathrm r}\) be the radial segments from the original left and right endpoints to the corresponding endpoints of \(C_H\), each oriented outward. The endpoint-fixed cleared chain is
\[
B=C_H+E_{\mathrm l}-E_{\mathrm r}.
\tag{4}
\]
It has precisely the same boundary as \(A\). In particular \(B\) is not just the shifted horizontal arc.

For the positively oriented radial strip \(S\) between \(A\) and \(C_H\),
\[
\partial S=B-A.
\tag{5}
\]
Initially this strip contains the forward nodes (2), but none of (3). Removing small positive disks around the forward nodes gives
\[
\partial S^\circ=B-A-\rho_{\mathcal A},
\qquad
A\equiv B-\rho_{\mathcal A}
\tag{6}
\]
in relative homology in the polar complement. The residue-loop chain \(\rho_{\mathcal A}\) is the complete sum around all forward nodes. The minus sign agrees with the outward-circle convention \(C_\rho=C_R-\rho_{\mathcal A}\).

All core paths and their sweeps remain in one phase sector. Hence no free core-core scalar divisor is crossed. After a core node is captured it remains in that same sector, so this statement also holds at every later step of the sequential deformation.

## Exact capture sum at real FI

Choose additive logarithms \(\zeta(x)\) continuously on the core phase sector. At a fixed real parameter \(\eta\), retain the exact factor
\[
\exp\!\left(i\eta\sum_{j=1}^n\zeta(x_j)\right)
\tag{7}
\]
in the original source. Thus a captured core slot at \(a\) carries its actual factor \(e^{i\eta\zeta(a)}\). These factors must not be replaced by a real-part prescription or by an independent source at a smaller rank.

Write
\[
\begin{aligned}
\Phi_\eta(V,W;X)
={}&
\prod_{i<j}Q(x_i/x_j)
\prod_{i,\alpha}Q(x_i/v_\alpha)
\prod_{i,\beta}Q(x_i/w_\beta)\\
&\times F_N(V,W,X)
\exp\!\left(i\eta\sum_i\zeta(x_i)\right),
\end{aligned}
\tag{8}
\]
where \(F_N=e^{R_N}B_N\) is the actual inherited physical source and filter, with their original rank and balancing data. The source may couple all slots.

Multilinearity of chain integration and (6), applied sequentially before any absolute value, give
\[
\boxed{
\begin{aligned}
\mathcal J_{n,\eta}^{\mathrm{phys}}(V,W)
&=\frac{K_E}{n!}\int_{A^n}\Phi_\eta\,d\mu^n\\
&=
K_E\sum_{r=0}^{n}
\frac{(-1)^r}{r!(n-r)!}
\int_{\rho_{\mathcal A}^{\,r}B^{n-r}}
\Phi_\eta\,d\mu^n.
\end{aligned}}
\tag{9}
\]
Every summand keeps the complete remaining signed \(B\)-core, including all products of horizontal and endpoint segments when \(B^{n-r}\) is expanded.

At generic parameters, (2) has \(2k\) distinct nodes. Two captured core labels at the same simple node give zero because \(Q(x_i/x_j)\) has a double diagonal zero. Thus (9) truncates exactly at \(r\le\min(n,2k)\). Equivalently, if \(\operatorname{Res}_{\mathcal S}\) takes one logarithmic core residue at every node in a subset \(\mathcal S\subset\mathcal A\),
\[
\boxed{
\mathcal J_{n,\eta}^{\mathrm{phys}}
=K_E
\sum_{\substack{\mathcal S\subset\mathcal A\\|\mathcal S|\le n}}
\frac{(-1)^{|\mathcal S|}}{(n-|\mathcal S|)!}
\int_{B^{n-|\mathcal S|}}
\operatorname{Res}_{\mathcal S}\Phi_\eta\,d\mu^{n-|\mathcal S|}.
}
\tag{10}
\]
The ordered capture assignments cancel the \(r!\) in (9). The residue operator in (10) includes every source evaluation, FI phase, captured-captured pair, and captured-spectator pair. It is not a product of isolated square activities.

At coincident colors or anchor nodes, the closed-chain expression in (9), followed by its grouped limit, defines the current. One does not specialize separate residues before grouping. The truncation remains valid by continuation from generic parameters.

## Inherited cut index

The fixed \(B\)-integrals in (9) have cuts in the external parameter plane along
\[
w_\beta=sB,\qquad s=t,u.
\tag{11}
\]
They include the translated endpoint segments \(sE_{\mathrm l},sE_{\mathrm r}\), not merely \(sC_H\).

Take a specified continuation path \(p_\beta\) for \(w_\beta\), initially in the mixed chamber, and indent it around polar coincidences. Crossing (11) changes the fixed-path representation of the transported core chain. In relative homology the correction is
\[
B^{\mathrm{inh}}(W)
\equiv B+
\sum_{\beta=1}^k\sum_{s=t,u}
\nu_{\beta s}\,\gamma_{w_\beta/s}.
\tag{12}
\]
Here \(\gamma_b\) is a positive small core loop around \(b\), and \(\nu_{\beta s}\) is the oriented intersection number of \(p_\beta\) with \(sB\). The sign convention is fixed by an outward radial crossing of \(sC_H\): it contributes \(+1\). This is the same sign required to retain an inverse node that the fixed cleared contour ceases to enclose.

More explicitly,
\[
\nu_{\beta s}
=I(p_\beta,sC_H)
+I(p_\beta,sE_{\mathrm l})
-I(p_\beta,sE_{\mathrm r}).
\tag{13}
\]
At a corner, endpoint contact, or simultaneous crossing, use a common small indentation and take its grouped limit. Independent one-sided prescriptions at those contacts are not justified.

Consequently the actual inherited core fiber is
\[
\boxed{
A^{\mathrm{inh}}(W)
\equiv
B-\rho_{\mathcal A}
+\sum_{\beta,s}\nu_{\beta s}\gamma_{w_\beta/s}.
}
\tag{14}
\]
The full physical continuation is the \(n\)-fold product of (14), with the original normalization and source. This follows from the initial product identity and sequential pole transport; no new fixed-source or factorization assumption is introduced.

The direct outgoing external poles \(w_\beta=v_\alpha/s\) do not change a core fiber winding number. They remain poles of the full external form. The composite sites \(w_\beta=sqv_\alpha\) are collisions of a forward core node \(qv_\alpha\) with an inverse node \(w_\beta/s\); their residue tubes remain in the joint transport. Equations (12)–(14) do not authorize passing through such a collision without its prescribed indentation.

## Broad all-order boundary

Choose the phase sectors \(D_x,D_w\) of the broad-completion note, with
\[
\mathcal A\Subset D_x,\qquad
t\overline{D_x}\cup u\overline{D_x}\cup V/t\cup V/u
\Subset D_w,
\tag{15}
\]
and \(c\beta\) margins. Choose \(D_x\) to contain the whole cleared path \(B\), including both endpoint segments. Set \(\Gamma_x=\partial D_x\), \(\Gamma_w=\partial D_w\).

For \(W\in\Gamma_w^k\), every inverse node in (3) is outside \(\overline{D_x}\). Therefore the grouped forward-loop chain is exactly
\[
\rho_{\mathcal A}\equiv\Gamma_x.
\tag{16}
\]
If the inherited cut indices vanish, the exact full broad-boundary period is
\[
\boxed{
\oint_{\Gamma_w^k}
\mathcal J_{n,\eta}^{(0)}\,d\mu^k(W)
=
\sum_{r=0}^{\min(n,2k)}
\frac{(-1)^r}{r!(n-r)!}
\int_{\Gamma_w^k\Gamma_x^rB^{n-r}}
K_E\Phi_\eta\,d\mu^{n+k},
}
\tag{17}
\]
Thus the maximal \(r=2k\) current of the broad-square note is one term of an exact bulk-plus-partial-plus-maximal formula. The condition on the cut indices is essential.

For a general inherited branch, replace \(-\Gamma_x\) in (17)'s binomial by
\[
R_{\mathrm{inh}}(W)
=-\Gamma_x+\sum_{\beta,s}\nu_{\beta s}\gamma_{w_\beta/s}.
\tag{18}
\]
This is a complete local branch formula, but it is not yet a uniformly clear boundary representation if the indices differ between colliding inverse nodes.

## Coherent outward stem

There is a concrete continuation for which (18) has a uniformly clear closed representative. For each \(w_\beta\), choose its base point on the outward radial side of \(\Gamma_w\). Assume that the angular projections of \(w_\beta/t,w_\beta/u\) lie strictly inside the horizontal angular span of \(C_H\), with fixed endpoint margins.

Move \(w_\beta\) from its physical radial position outward to that base point. Its two inverse nodes start on the inner side of \(A\) and finish beyond \(C_H\). The radial stem crosses each of \(tC_H,uC_H\) once positively and crosses neither translated endpoint segment. Any composite-point detour is made in the inner region, below the cleared horizontal cut, so it does not change these intersections. Hence
\[
\nu_{\beta t}=\nu_{\beta u}=1
\quad\text{for every }\beta.
\tag{19}
\]
The entire \(\Gamma_w\) boundary lies outside \(tB,uB\) by (15). Thus these indices remain \(+1\) as each external variable traverses its complete broad closed loop. Same-phase external-external divisors do not interfere with this transport.

Choose one larger central sector \(D_{\mathrm{out}}\), within the same source annulus, containing
\[
\overline{D_x}\cup B\cup
\{w/t,w/u:w\in\Gamma_w\}
\tag{20}
\]
with \(c\beta\) clearance, and let \(\Gamma_{\mathrm{out}}=\partial D_{\mathrm{out}}\). Its radial width is still \(O(\beta)\), and its angular enlargement is a fixed constant. Existence requires the corresponding spare source-annulus and phase-box margins; these are geometric hypotheses, not consequences of holomorphy alone.

There are no other core poles in this central phase sector. Therefore
\[
\sum_{\beta,s}\gamma_{w_\beta/s}
\equiv \Gamma_{\mathrm{out}}-\Gamma_x,
\qquad
\boxed{R_{\mathrm{inh}}=\Gamma_{\mathrm{out}}-2\Gamma_x.}
\tag{21}
\]
The current \(\Gamma_{\mathrm{out}}\) encloses both forward and inverse nodes, while \(\Gamma_x\) encloses only the forward nodes. Thus (21) has winding \(-1\) at every forward node and \(+1\) at every inverse node, exactly as required by (14).

The full physical branch on the broad boundary now has the exact representation
\[
\boxed{
\begin{aligned}
\oint_{\Gamma_w^k}
\mathcal J_{n,\eta}^{(+)}\,d\mu^k(W)
={}&
\sum_{r=0}^{\min(n,4k)}
\frac1{r!(n-r)!}\\
&\times
\int_{\Gamma_w^k
(\Gamma_{\mathrm{out}}-2\Gamma_x)^r B^{n-r}}
K_E\Phi_\eta\,d\mu^{n+k}.
\end{aligned}}
\tag{22}
\]
The correction now has at most \(4k\) distinct simple nodes, so repeated-node cancellation proves the stated truncation. This includes all bulk and capture orders of the specified continued branch, rather than only the square term.

Expanding the correction into its two broad boundaries gives coefficient mass \(3^r\). Every captured slot remains a physical slot. Hence an order-\(r\) term has \(2k+r\le6k\) exceptional slots, and its full exceptional pair kernel has the same \(\beta^{-O(k^2)}\) boundary bound as in the broad-completion argument. This observation is a geometric interface for a norm, not a replacement for the signed \(B^{n-r}\) estimate.

If the cut indices are unequal, (21) is unavailable: a contour enclosing two colliding inverse nodes has one common winding number, whereas (18) may assign them different weights. The missing object is then a weighted moving-node current with its inherited joint indentation, not an omitted scalar factor in the source.

## Real trace reconstruction

The product identity above is made at real \(\eta\), before imposing the core trace. This avoids replacing the original trace cube by an unrelated fixed product domain.

For a rigorous trace identity, first insert a real-FI Gaussian regulator:
\[
\mathcal T_\varepsilon(T)
=\frac{\sqrt n}{2\pi}
\int_{\mathbb R}
e^{-i\eta T-\varepsilon\eta^2}
\mathcal J_{n,\eta}\,d\eta,
\qquad \varepsilon>0.
\tag{23}
\]
Every contour in a fixed finite-rank identity is compact, and its FI dependence has at most exponential growth in \(|\eta|\). Thus (9), (14), or (22) may be integrated exactly against this regulator, with the full source and all captured FI phases retained.

On the original real product contour, Fourier inversion gives the Gaussian approximation to
\[
\sqrt n\,\delta\!\left(\sum_j\zeta(x_j)-T\right).
\tag{24}
\]
As \(\varepsilon\downarrow0\), the original side therefore tends to the original induced real-trace integral, at regular trace values or in the distributional sense. The complete reassembled right side has the same limit by equality for every \(\varepsilon>0\). No complex value of \(T\), no complex FI contour, and no independent lower-rank source have been introduced.

Termwise removal of the FI regulator, or a uniform bound on individual reassembled terms, requires the signed cleared-core estimate including the endpoint products in \(B^{n-r}\). An estimate for \(C_H^{n-r}\) alone is insufficient. Moreover, even the complete polynomial FI tail of the endpoint-retaining \(B\)-core does not automatically control the two-sided broad normal circles: their captured FI phases can grow as \(e^{Cr\beta|\eta|}\). The scalar-regulator-independent, unweighted kernel/source bound on \(\Gamma_x,\Gamma_{\mathrm{out}}\) therefore cannot simply be integrated termwise in FI.

A valid unsmoothed transfer must retain the Gaussian Abel regulator until the required grouped cancellation is established, use a trace-compatible homotopy that controls these phases, or construct an FI-dependent damping boundary with a proved polynomial cost. The quadratic endpoint tail and mixed-source guards remain necessary inputs but are not, by themselves, such a transfer. This qualification does not weaken the exact fixed-real-FI identity (22).

The need for this qualification can also be seen directly in the common-translation trace chart. If the original core cube is \(I^n\cap\{\sum x_i=T\}\), its inverse image under the spectator-sum projection is
\[
Y\in H_S\cap(I-a)^m,\qquad U_i+a\in I,
\qquad
a=\frac{T-S-\sum_iU_i}{n}.
\tag{25}
\]
It is not a fixed \(Y\)-cube. For a fixed smooth integrand \(f\) and real \(a\), put \(\mathcal A_f(a)=\int_{H_S\cap(I-a)^m}f\,dH_{m-1}\), with \(I=[-L,L]\). Its domain derivative, for \(m>1\), is the exact face current below, almost everywhere in \(a\) and distributionally across changes of the polytope combinatorics:
\[
\begin{aligned}
\mathcal A_f'(a)=\sqrt{\frac{m}{m-1}}
\sum_{j=1}^m\Bigg[
&\int_{\substack{H_S,\ Y_j=-L-a\\Y_{\ell\ne j}\in I-a}}
f\,dH_{m-2}\\
&-\int_{\substack{H_S,\ Y_j=L-a\\Y_{\ell\ne j}\in I-a}}
f\,dH_{m-2}
\Bigg].
\end{aligned}
\tag{25a}
\]
The factor is \(1/|\nabla_{H_S}Y_j|=\sqrt{m/(m-1)}\); the lower face enters positively and the upper face negatively. If the source itself depends on \(a\), its ordinary derivative is retained in addition. These are the trace-chart counterparts of the endpoint curtains already present in (4) and its products. The fixed-real-FI identity keeps them without analytically continuing a hard indicator.

## External relative-chain remainder

The local reassembly does not yet replace the actual mixed angular sector of the completed mean current by \(\Gamma_w^k\). Let \(C_{\mathrm{in}}\) be that inherited external/core relative chain and let \(C_{\mathrm{broad}}\) be the chosen broad-boundary lift. A proposed homotopy \(H\) between them must be considered in the full configuration space with every physical pair divisor retained.

Let \(H^\circ C_{\mathrm{in}}\) be its trace with small polar tubes removed. Use the usual prism orientation
\(\partial H+H\partial=C_{\mathrm{broad}}-C_{\mathrm{in}}\), and orient the excised Leray tube positively. Then the exact chain identity is
\[
\boxed{
C_{\mathrm{broad}}-C_{\mathrm{in}}
=
\partial(H^\circ C_{\mathrm{in}})
+H(\partial C_{\mathrm{in}})
+\mathcal L(HC_{\mathrm{in}}\cap\mathcal D).
}
\tag{26}
\]
Here \(\mathcal D\) is the full polar divisor, and \(\mathcal L\) is the entire excision boundary, with a common indentation at multiple contacts. Pairing the full closed meromorphic form with (26) leaves the two explicit contributions
\[
\int_{C_{\mathrm{broad}}}\Omega-
\int_{C_{\mathrm{in}}}\Omega
=
\int_{H(\partial C_{\mathrm{in}})}\Omega+
\int_{\mathcal L(HC_{\mathrm{in}}\cap\mathcal D)}\Omega.
\tag{27}
\]
This includes:

* The angular-sector radial faces and original external endpoints.
* The core endpoint curtains transported by the same homotopy.
* Outgoing external divisors \(w_\beta=v_\alpha/s\).
* Mixed and same-color composite contacts \(w_\beta=sqv_\alpha\).
* Uncaptured incidence divisors \(w_\beta=sx_j\), whose projections are precisely the cuts (11).
* Center divisors obtained when already captured slots meet further physical pair divisors.

All these are restrictions of the original full form, with its source and filter. They are not independently chosen endpoint counterterms. Internal forward-node collisions cause no additional correction when the whole equal-winding forward group stays inside \(\Gamma_x\); a collision between differently weighted groups instead belongs to the joint polar excision in (26).

Equations (9), (14), and (22) give exact local branch relations and specify the bulk, partial, inverse, and maximal capture currents that an actual mixed mean-sector transport must carry. What remains unspecified by the local phase data alone is the chain \(H\) from the inherited angular/mean sector to the broad external boundary, together with \(H(\partial C_{\mathrm{in}})\) and its actual cut indices. Simultaneously scaling all auxiliaries radially does not by itself produce the \(\beta\)-separation between the \(V\)-anchor band and the \(W\)-boundary band required in (15). An independent sector deformation, with its faces and polar intersections, is still needed.

Thus a coherent outward-stem branch has a concrete bounded-geometry all-order completion. Identifying the actual completed mixed mean current with that branch requires the missing external relative-chain data in (26), or a proof that its additional terms cancel after the global phase cover is assembled.
