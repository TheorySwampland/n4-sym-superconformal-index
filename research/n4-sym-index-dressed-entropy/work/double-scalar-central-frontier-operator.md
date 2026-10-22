# Central frontier operator

Date: 2026-10-22. The first residual wall after the canonical depth-two prefix is an exact central capture with a finite pool. If the prefix contains \(q\) depth-two slots, that pool has at most \(\lfloor4q/3\rfloor\) nodes. A bounded six-circle representative gives its full contour operation before packet expansion. Common Abel translation then expresses the remaining tail with positive capture coefficients and retains its complete postwall Abel factor.

This is a first-frontier identity for the physical coupled source. It does not bound or remove the later tail. The deduction awaits independent review.

The preceding complete-current identity is [finite-height prefix and tail](double-scalar-finite-height-prefix-tail.md), equation (17). Its prefix geometry is [four-level completion](double-scalar-outgoing-four-level-completion.md). The polynomial operation and its common translation are [pure annular attached current](double-scalar-annular-current.md).

## Input current

Keep the original roots \(V=(v_1,\ldots,v_r)\), their original Fourier marks, trace, face restriction and coarea unchanged. Use the full auxiliary density
$$
\Omega_D(U;V)=
\prod_{a<b}Q(u_a/u_b)
\prod_{a,i}Q(u_a/v_i)
F_N(V,U)\,d\mu(U),
\tag{1}
$$
where
$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad d\mu(z)=\frac{dz}{2\pi iz}.
\tag{2}
$$
The original-root kernel and the unchanged outer operation may remain outside (1). Every displayed product current acts on this same full \(D\)-slot density; no spectator factor is absorbed into a scalar constant.

Work first with \(|t|=|u|=e^\delta\), \(\delta>0\), and let \(C_h\) be the positive full circle of logarithmic radius \(h\). Put
$$
\begin{aligned}
\mathsf A_+&=C_{33\delta/32}-C_{31\delta/32},\\
\mathsf A_-&=C_{9\delta/4}-C_{7\delta/4},
\qquad S=C_{5\delta/2}.
\end{aligned}
\tag{3}
$$
For \(p,q,M\ge1\), \(D=p+q+M\), the exact residual term is
$$
\mathcal T_{p,q,M}
=\frac{1}{p!q!M!}
\left\langle
\mathsf A_+^p\mathsf A_-^q
P_M(C_1-S,\ldots,C_M-S),\Omega_D
\right\rangle.
\tag{4}
$$
The scalar names \(t,u\) are fugacities; \(p,q,M\) in (4) are counts. The inherited outer circles \(C_i\) retain their scalar-separated ordering. For the additional deformation below, strengthen their inner clearance to
$$
\min_i\log|C_i|>\frac{9\delta}{2}
\tag{5}
$$
with a strict margin. The full source must be holomorphic on the actual swept product domains. At the original sufficiently small regulator, the outer circles can be shifted together to satisfy (5), preserving their nested gaps, provided that deformation stays inside the source collar. No such condition is inferred at a fixed regulator with arbitrarily many outer levels.

## Completed central boundary

In the cubic scalar patch write
$$
\frac{\arg s}{2\pi}=\frac13+\epsilon_s,
\quad |\epsilon_s|\le E,
\quad s=t,u,
\qquad |\arg v_i/(2\pi)|\le L_0.
\tag{6}
$$
Choose disjoint phase neighborhoods and a positive angular margin \(\tau\). The completed positive and negative sectors have widths
$$
W_+=L_0+E+\tau,
\qquad W_-=L_0+2E+2\tau,
\tag{7}
$$
and radial half-widths \(\eta_+=\delta/32\), \(\eta_-=\delta/4\), centered at levels \(\delta\), \(2\delta\). Denote their complete boundaries by \(\Gamma_+\), \(\Gamma_-\).

Define
$$
W_c=L_0+3E+3\tau,
\qquad \eta_c=\frac{3\delta}{8},
\tag{8}
$$
$$
D_c=\{e^{h+2\pi i\theta}:3\delta-\eta_c<h<3\delta+\eta_c,
\ |\theta|<W_c\},
\qquad \Gamma_c=\partial D_c.
\tag{9}
$$
The scalar images of the entire negative sector lie strictly inside this central sector:
$$
t\overline{D_-},\ u\overline{D_-}\Subset D_c,
\qquad \eta_c-\eta_-=\frac{\delta}{8},
\tag{10}
$$
with angular margin at least \(\tau\). This inclusion uses the unexpanded negative boundary. A narrower central contour adequate only after taking its residues would not establish (10).

The central roofs have logarithmic radii
$$
\ell_c=\frac{21\delta}{8},
\qquad h_c=\frac{27\delta}{8},
\qquad B_c=C_{h_c}.
\tag{11}
$$
The complete central capture can also be represented by the full annular difference
$$
\boxed{\rho_c=C_{h_c}-C_{\ell_c}.}
\tag{12}
$$
To obtain (12), enlarge the central sector while the prefix remains on its two completed sectors. It already contains every forward image of a negative prefix point. Root images have levels \(\pm\delta\); positive-prefix forward images have levels at most \(65\delta/32\); their other images are lower. None lies in the central annulus. The central band has width \(3\delta/4<\delta\), so another central variable supplies no pole in the enlargement. The outer spectators are excluded by (5).

Afterwards enlarge the negative and positive sectors in that order to (3). A central boundary point has inverse-image levels
$$
\ell_c-\delta=\frac{13\delta}{8},
\qquad h_c-\delta=\frac{19\delta}{8},
\tag{13}
$$
both outside the negative interval \([7\delta/4,9\delta/4]\). Its forward images are higher still. Thus the prefix captures exactly its old pool throughout these enlargements. For a central connector before enlargement, the inverse-image angular boundary lies beyond the entire negative sector by the margin in (8). This also excludes connector crossings.

The six full radial levels in this captured block are
$$
\frac{31\delta}{32},\quad\frac{33\delta}{32},\quad
\frac{7\delta}{4},\quad\frac{9\delta}{4},\quad
\frac{21\delta}{8},\quad\frac{27\delta}{8}.
\tag{14}
$$
Every difference between two displayed levels stays a fixed positive multiple of \(\delta\) away from the scalar shift \(\delta\). The closest new negative-central gap has margin \(\delta/8\). Together with the original positive-root margin, every raw scalar denominator on these circles has modulus at least \(c\delta\), uniformly in every angle. The corresponding sector products have the bound \(c\min(\delta,\tau)\) on all roofs, connectors and product corners. The radial span, including the original roots, is \(27\delta/8\), independently of the number of captures.

The central capture is near the original-root phase. The all-far assertion for the two prefix colors is not assigned to this third color.

## Actual central pool

Take generic prefix residues first. At a root \(v_i\), write its occupied depth-two set using the bits
$$
a_i=\mathbf1_{t^2v_i\text{ occupied}},\qquad
b_i=\mathbf1_{tuv_i\text{ occupied}},\qquad
c_i=\mathbf1_{u^2v_i\text{ occupied}}.
\tag{15}
$$
These are the thirteen prefix types: no depth-two box is present without its required depth-one predecessor. The possible depth-three poles are precisely
$$
\begin{array}{c|c}
\text{node}&\text{condition for a simple pole}\\ \hline
t^3v_i&a_i=1\\
t^2uv_i&a_i b_i=1\\
tu^2v_i&b_i c_i=1\\
u^3v_i&c_i=1.
\end{array}
\tag{16}
$$
For example, the scalar denominators at \(t^2uv_i\) come from its occupied predecessors \(t^2v_i\), \(tuv_i\), while the occupied \(tv_i\) contributes one wheel zero. The net pole order is \(a_i+b_i-1\) when that predecessor is present. It is one exactly when both depth-two predecessors are present, and otherwise is nonpositive. The other mixed node is identical with \(t,u\) interchanged. The pure axis nodes have one scalar provider and no such wheel cancellation.

Let \(n_\triangle\) count full depth-two triangles, with \((a_i,b_i,c_i)=(1,1,1)\), and let \(n_\square\) count the square-only depth-two choice \((0,1,0)\). The complete pool size is
$$
\boxed{
G=\sum_i(a_i+c_i+a_ib_i+b_ic_i)
=q+n_\triangle-n_\square
\le\left\lfloor\frac{4q}{3}\right\rfloor.
}
\tag{17}
$$
For all other allowed depth-two choices the number of addable depth-three nodes equals the number of occupied depth-two nodes. Each full triangle contributes four nodes for three occupied slots; each square-only choice contributes zero for one slot. This proves the equality and the bound in (17).

All these poles are simple at generic parameters. Distinct central variables cannot select the same simple node because their mutual kernel has its double equality zero. Their own scalar images lie outside the central annulus. Therefore the complete capture satisfies
$$
\boxed{a\le G\le\lfloor4q/3\rfloor.}
\tag{18}
$$
Here \(a\) is the number of central captured variables, distinct from the local bit \(a_i\). The argument takes the full occupied-box product before assigning poles: a shared mixed node is not independently assigned to either predecessor. After the complete contour period has been formed, (18) extends through scalar and root confluence by holomorphic continuation. No separately singular packet coefficient is estimated in this passage.

## Positive postwall identity

Fix the prefix and outer spectators on the actual paths above. The whole interval from \(S\) to \(B_c\) has width
$$
\frac{27\delta}{8}-\frac{5\delta}{2}=\frac{7\delta}{8}<\delta.
\tag{19}
$$
Thus a free variable on any of these circles, or on the central capture boundary, has no scalar image inside this interval. The only poles crossed in the move from \(S\) to \(B_c\) are the forward images of negative prefix points, all contained in (12). The subinterval from \(S\) to \(C_{\ell_c}\) is pole-free. Replacing each ordinary-circle factor consequently gives the exact complete-product period identity
$$
B_c^m=(S+\rho_c)^m,
\qquad S^m=(B_c-\rho_c)^m.
\tag{20}
$$
These equations are identities after pairing with the full density and the displayed spectators. The mutual kernel remains present. Their ordinary binomial coefficients are justified because the width condition (19) excludes all additional free-variable walls in each replacement.

Expand the common inner symbol of the Abel polynomial and use (20). The common translation relation gives
$$
\boxed{
\frac{P_M(C-S)}{M!}
=\sum_{a=0}^M
\frac{\rho_c^a}{a!}
\frac{P_{M-a}(C_1-B_c,\ldots,C_{M-a}-B_c)}{(M-a)!}.
}
\tag{21}
$$
Again (21) is a complete period identity with the fixed prefix and same full source. All capture coefficients are positive. The \(a=0\) term vanishes for \(M>0\): every forward image of the old prefix has level at most \(13\delta/4<27\delta/8\), hence lies below \(B_c\), and the complete root-free annular identity applies to the residual \(P_M(C-B_c)\) operation.

Combining (4), (18) and (21) yields the explicit first-frontier formula
$$
\boxed{
\begin{aligned}
\mathcal T_{p,q,M}
={}&\sum_{a=1}^{\min(M,\lfloor4q/3\rfloor)}
\frac{1}{p!q!a!(M-a)!}\\
&\quad\times
\left\langle
\mathsf A_+^p\mathsf A_-^q\rho_c^a
P_{M-a}(C_1-B_c,\ldots,C_{M-a}-B_c),
\Omega_D
\right\rangle.
\end{aligned}
}
\tag{22}
$$
The prefix and central factors can be represented either by the actual completed sector product or by the six full circles (14). In both representations, outer and residual variables remain coupled in the full physical density. The factorials in (22) arise from the ordinary common translation. They add no ordering or tableau coefficient to the already normalized prefix.

## Remaining operation

Write \(h=M-a\). For \(h=0\), (22) is a completed depth-at-most-three captured block on the bounded six-circle geometry. For \(h>0\), its remaining operation is exactly
$$
\frac{1}{h!}P_h(C_1-B_c,\ldots,C_h-B_c)
\tag{23}
$$
against the original full source, original roots, and already captured prefix and central slots. After generic central residues, the first possible new images have total degree four and lie at logarithmic level \(4\delta\), in the positive cubic phase. They are above \(B_c\). Thus the root-free argument that removed the \(a=0\) term does not remove (23) after a nonzero central capture.

No captured slot is declared to be a new original root. Its forward factors remain physical providers in the source of (23), while the original Fourier character, trace and coarea still involve precisely their original labels. An estimate for an independent root-only base correction does not supply a bound for this coupled remaining operation.

The first-layer capacities imply
$$
p\le2r,\qquad q\le3r,\qquad a\le4r,
\qquad p+q+a\le9r.
\tag{24}
$$
For the terminal \(h=0\) subfamily this gives \(N\le10r\). For a nonterminal term, \(h\) is still present, so (24) gives no lower bound of that form for the original rank relative to the full \(N\).

The bounded captured block needs an \(O(\delta)\) source collar. The residual outer hierarchy in (23) still has its inherited size and source requirement. No fixed-regulator scalar transport of that hierarchy, no replacement of (23) by a scalar norm, and no global common-central clearing bound is established here. The exact completed first frontier (22), including its positive coefficients, finite pool and retained postwall operator, is the output of this reduction.
