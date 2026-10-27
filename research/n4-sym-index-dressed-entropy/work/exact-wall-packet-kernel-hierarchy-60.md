# Exact-wall packet kernel hierarchy

Batch 60. Baseline: `7cf92a3`.

The complete negative-site packet has an exact finite period-shift hierarchy, including every higher-order residue jet. Each initial moving-pole class has occupancy at most three, so its fourth period difference vanishes. An explicit quartic primitive converts the inner-face defect from [batch 59](exact-wall-two-site-packet-period-defect-59.md) into ordinary inherited annulus residues with no contour remainder.

Subsequent moving residues can combine kernel powers. The recurrence therefore closes on marked residue and derivative states, rather than on the two population numbers alone. The resulting finite signed recurrence does not yet bound the pressure of the complete period. The [full-index recurrence](exact-wall-signed-period-recursion-60.md) treats the other pole packets and the general elimination process.

## Complete packet

Keep the canonical wall pair \(W\), Cartan factor \(C\), and constants

\[
 a=-p^{17},\qquad R=p^{100},\qquad b=-p^2,
 \qquad W(Rz)=W(z),
 \qquad \Phi_R(Rz)=\Phi_R(z)-1.
 \tag{1}
\]

Here \(\Phi_R(z)=z\partial_z\log\theta(z;R)\). The fixed anchor \(b\) and the required nonzero kernel values are certified in [the scalar companion](exact-wall-fusion-pressure-59.md). The full degree-66 interaction remains part of \(W\).

Let \(w_0=1,w_1,\ldots,w_{n-1}\) be the core eigenvalues and \(y_1,\ldots,y_m\) the negative variables. Set \(N=n+m\), and let

\[
 F_{n,m}(w,y)=
 \prod_{0\le i<k<n}W(w_i/w_k)
 \prod_{1\le j<\ell\le m}W(y_j/y_\ell)
 \prod_{i=0}^{n-1}\prod_{j=1}^{m}W(y_j/w_i).
 \tag{2}
\]

For an assignment \(\alpha=(\alpha_1,\ldots,\alpha_m)\in\{0,\ldots,n-1\}^m\) and a subset \(K\subseteq\{1,\ldots,m\}\), define

\[
 g_{\alpha,K}(w)=
 \operatorname{Res}_{y_j=aw_{\alpha_j}\ (1\le j\le m)}
 F_{n,m}(w,y)
 \prod_{j\in K}\Phi_R(y_j/b)
 \prod_{j=1}^{m}\frac{dy_j}{y_j}.
 \tag{3}
\]

The residue is the simultaneous product residue on the initially generic domain. At repeated selected points the pair factors have zeros, so this product residue is unambiguous. Its meromorphic continuation defines (3) elsewhere. Kernel-anchor collisions are treated by that continuation; separate kernel-anchor branches of the full index are not silently added to this packet.

The complete packet is

\[
 P_{n,m}(w)=\sum_\alpha g_{\alpha,\{1,\ldots,m\}}(w).
 \tag{4}
\]

All of its selected poles \(a,aw_i\) lie inside the original negative annuli when the core eigenvalues lie on their nested circles. Their coefficients are \(+1\). After the exact positive-face folding of batch 59, its physical contribution is

\[
 \frac{C^{N-1}}{N!}
 \oint_{\prod_{i=1}^{n-1}C_i}
 P_{n,m}(w)\prod_i\frac{dw_i}{2\pi iw_i}.
 \tag{5}
\]

Other pole levels and kernel-anchor residues supply the other blocks of the full physical index.

## Exact moving-pole shift

Write

\[
 T_i h(w)=h(w_1,\ldots,Rw_i,\ldots,w_{n-1}),
 \quad \Delta_i=T_i-1,
 \quad I_i(\alpha)=\{j:\alpha_j=i\}.
 \tag{6}
\]

Under \(w_i\mapsto Rw_i\), change the residue variables by \(y_j=R\widetilde y_j\) for precisely the labels \(j\in I_i(\alpha)\). Every physical pair factor and logarithmic differential is unchanged. For an active kernel the exact transformation is \(\Phi_R(R\widetilde y_j/b)=\Phi_R(\widetilde y_j/b)-1\). Consequently

\[
 \boxed{
 T_i g_{\alpha,K}
 =\sum_{S\subseteq K\cap I_i(\alpha)}
 (-1)^{|S|}g_{\alpha,K\setminus S}.
 }
 \tag{7}
\]

This is a coordinate-change identity before any derivative formula for the residue is used. It therefore includes all jets of triple poles, confluent same-site residues, and the theta kernels. No derivative correction is missing.

For one active mover, (7) is exactly

\[
 g(Rw_i)=g(w_i)-g_0(w_i),
 \tag{8}
\]

where \(g_0\) is the same moving-pole residue with that one kernel deleted. The pole representative is moved along with \(w_i\); (7) is a meromorphic continuation law, not an instruction to omit the representative change in the inherited annulus.

The higher differences have the explicit formula

\[
 \boxed{
 \Delta_i^r g_{\alpha,K}
 =r!\sum_{\substack{S\subseteq K\cap I_i(\alpha)\\|S|\ge r}}
 (-1)^{|S|}
 \left\{\begin{matrix}|S|\\r\end{matrix}\right\}
 g_{\alpha,K\setminus S},
 \qquad r\ge1.
 }
 \tag{9}
\]

The braces denote Stirling numbers of the second kind. To verify (9), apply (7) repeatedly: \(T_i^k\) replaces each active moving kernel by \(\Phi_R-k\), then use the ordinary finite difference of \(k^{|S|}\). In particular, the top difference for \(h\) active movers is \((-1)^h h!\) times the completely deleted state.

## Uniform initial degree

Let \(h_i=|I_i(\alpha)|\). For generic core eigenvalues, each selected site \(aw_i\) is a triple pole for each negative variable assigned there. Their mutual factors have double zeros. If \(h_i\) variables approach that site, the local numerator contains \(\Delta(\eta)^2\), of degree \(h_i(h_i-1)\), while the residue target has degree \(2h_i\). Thus

\[
 \boxed{g_{\alpha,K}=0\quad\text{if any }h_i>3.}
 \tag{10}
\]

Deleting kernels does not change this conclusion: the remaining kernels and all other spectator factors are holomorphic at the generic selected site. Meromorphic continuation extends the zero identity. It follows in particular that \(P_{n,m}=0\) if \(m>3n\).

Equations (7)--(10) give the rank-independent initial bounds

\[
 \boxed{\Delta_i^4P_{n,m}=0,}
 \qquad
 \prod_i\Delta_i^{r_i}P_{n,m}=0
 \quad\text{if }\sum_i r_i>m.
 \tag{11}
\]

There is also a direct polynomial description. Expand the kernels in logarithmic coordinates at their selected poles. The zero-order value at a moving site is

\[
 X_i(w_i)=\Phi_R(aw_i/b),\qquad T_iX_i=X_i-1.
 \tag{12}
\]

Every positive-order logarithmic derivative of \(\Phi_R\) is \(R\)-periodic. The complete pair factors and their logarithmic derivatives are also periodic. Therefore

\[
 P_{n,m}(w)=\sum_{\nu}A_\nu(w)\prod_{i=1}^{n-1}X_i(w_i)^{\nu_i},
 \qquad 0\le\nu_i\le3,\quad |\nu|\le m,
 \tag{13}
\]

with coefficients \(A_\nu\) elliptic in every core variable. The fixed-root kernel and its derivatives are constants in these coefficients. Since \(X_i-\Phi_R(w_i/b)\) is elliptic, (13) also holds with \(X_i\) replaced by the original kernel \(\Phi_R(w_i/b)\), without increasing the degree bounds.

## Quartic completion of the inner face

Put \(Z_i=\Phi_R(w_i/b)\). Define

\[
 \boxed{
 Q_i[P]=Z_iP
 +\binom{Z_i}{2}\Delta_iP
 +\binom{Z_i}{3}\Delta_i^2P
 +\binom{Z_i}{4}\Delta_i^3P.
 }
 \tag{14}
\]

Because \(T_iZ_i=Z_i-1\) and \(\Delta_i^4P=0\), the binomial difference identity telescopes to

\[
 \boxed{(1-T_i)Q_i[P]=P.}
 \tag{15}
\]

For example, the coefficient of \(\Delta_i^jP\) in \((1-T_i)Q_i\) is \(\binom{Z_i-1}{j}\), and the preceding shifted term cancels it for every \(j\ge1\); the remaining \(j=0\) term is \(P\). In the elliptic-coefficient representation (13), the primitive has degree at most four: \(\Delta_i^j\) lowers the degree by at least \(j\).

For one marked residue with at most three active movers, (14) can be written without differences. Let the sums below run over deletion subsets of the active movers at site \(i\). Then

\[
 \begin{aligned}
 Q_i[g]={}&Z_i g
 -\frac{Z_i(Z_i-1)}2\sum_{|S|=1}g_{\mathrm{drop}\,S}\\
 &+\frac{Z_i(Z_i-1)(2Z_i-1)}6
 \sum_{|S|=2}g_{\mathrm{drop}\,S}\\
 &-\frac{Z_i^2(Z_i-1)^2}{4}
 \sum_{|S|=3}g_{\mathrm{drop}\,S}.
 \end{aligned}
 \tag{16}
\]

Empty deletion levels are absent. Formula (16) follows directly from (9). It is an explicit finite correction involving the same residue locations and lower kernel counts.

For the actual annulus \(\mathcal B_i\), (15) gives

\[
 \boxed{
 \oint_{C_i}P\frac{dw_i}{2\pi iw_i}
 =\oint_{\partial\mathcal B_i}Q_i[P]\frac{dw_i}{2\pi iw_i}
 =\sum_{\zeta\in\mathcal B_i}
 \operatorname{Res}_{w_i=\zeta}
 Q_i[P]\frac{dw_i}{w_i}.
 }
 \tag{17}
\]

No inner contour remains in (17). Every pole of the corrected primitive must be included, including its kernel poles.

More explicitly, the unevaluated correction in batch 59 satisfies

\[
 \begin{aligned}
 &\oint_{RC_i}Z_i(w_i)
 [P(w_i)-P(w_i/R)]\frac{dw_i}{2\pi iw_i}\\
 &\qquad=
 \oint_{\partial\mathcal B_i}
 \left[
 \binom{Z_i}{2}\Delta_iP
 +\binom{Z_i}{3}\Delta_i^2P
 +\binom{Z_i}{4}\Delta_i^3P
 \right]\frac{dw_i}{2\pi iw_i}.
 \end{aligned}
 \tag{18}
\]

Thus the period defect is exactly resummed into inherited residues of the finite kernel-deletion hierarchy. It has not been set to zero or estimated by absolute values.

## Elimination state and pole support

Define \(E_iP\) to be the full residue sum on the right of (17). This eliminates one core variable exactly. Subsequent elimination uses the same primitive construction at the degree of the resulting state.

All pole locations remain in a finite multiplicative arrangement. Let

\[
 G=\{\pm p^k:0\le k<100\}\quad\text{modulo }R^{\mathbb Z}.
 \tag{19}
\]

Initially, the packet and its primitive have poles only at fixed points \(w_i\in G\) or pair locations \(w_i/w_j\in G\). Evaluating the negative residues only substitutes \(y_j=aw_{\alpha_j}\); the factors \(a,b\), and \(b/a\) all belong to \(G\). Derivatives increase pole orders but introduce no new locations. A subsequent residue \(w_i=gw_j\) or \(w_i=g\) therefore preserves this arrangement.

The actual representative remains essential. For \(g=\pm p^k\), \(1\le k\le99\), the representative \(gw_j\) lies in \(\mathcal B_i\). For \(k=0\), use \(gw_j\) if \(\epsilon_j>\epsilon_i\), and \(Rgw_j\) if \(\epsilon_j<\epsilon_i\). A fixed level-zero point uses \(Rg\). The extra factor \(R\) changes a kernel value by \(-1\) and is retained in (7), (14), and the residue evaluation. It cannot be suppressed by merely recording an elliptic point of \(G\).

The initial uniform degree three does **not** persist after fusion. Suppose a current state has kernel degrees \(d_i,d_j\). Its primitive in \(w_i\) has degree at most \(d_i+1\). At a moving residue \(w_i=gR^t w_j\), those powers become powers of \(\Phi_R(gw_j/b)-t\), whose difference from \(\Phi_R(w_j/b)\) is elliptic. Hence

\[
 d_j^{\mathrm{new}}\le d_j+d_i+1.
 \tag{20}
\]

Fixed-anchor residues add no degree to another variable. All positive-order derivative kernels are periodic, so the jet formulas do not increase this transfer bound. Starting from total degree at most \(m\), after \(k\) core eliminations the total number of kernel marks is at most

\[
 m+k\le N-1.
 \tag{21}
\]

Thus each stage is finite, but a later primitive may have degree greater than four. For example, merging two degree-three states allows degree seven in the surviving variable. The appropriate state records the surviving anchors, inherited representatives, kernel marks, and derivative orders. It is not specified by \((n,m)\) alone.

Iterating the finite residue maps gives an exact scalar evaluation formula for this packet:

\[
 \boxed{
 \frac{C^{N-1}}{N!}
 \oint_{\prod_iC_i}P_{n,m}\prod_i\frac{dw_i}{2\pi iw_i}
 =\frac{C^{N-1}}{N!}
 (E_{n-1}\cdots E_1)P_{n,m}.
 }
 \tag{22}
\]

All remaining contours have been eliminated. The full-index recurrence must also include every other negative pole block; that completion is described in [the main batch-60 note](exact-wall-signed-period-recursion-60.md).

## Cancellation implication

The folded real-root rational packet from batch 59 has a vanishing unweighted sum at equal kernel values. Formula (16) shows what the inherited completion additionally contains: residues with one, two, or three moving kernels deleted, weighted by distinct explicit polynomials in the actual positive kernel. The unweighted local zero does not imply that this corrected combination vanishes.

Equations (7)--(22) resolve the inner-face defect algebraically and provide a finite signed recurrence with no omitted contour. They do not give a two-population reflection identity, a scalar value for the completed growing-rank packet, or an \(N^2\)-pressure estimate. Those require control of the signed marked-state sum after the moving fusions. No further individual positive-pressure family, finite-rank numerical test, or formal quiver invariant is used here.
