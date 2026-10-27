# Growing inherited-chain band

Date: 2026-10-27. Batch 57, starting from 35a9ac0. The physical root period of \(c\) original even forward chains now has a controlled complete contact expansion. The original side labels remain attached to surviving roots. A nested-separator recursion crosses only zero-nome contacts, has at most \((1+O(Nc))^c\) terminal histories, and matches each complete iterated residue to a bounded logarithmic forest tube. This closes the cycle, incidence, and nome-winding gap left by batch 56 for this family.

For cubic source and nome windows, \(O(N)\) normal jets, and original filter degree \(O(N^2)\), the actual \(h^c\)-regularized current satisfies the explicit logarithmic bound

\[
\boxed{
O\!\left((c+1)N^{3/2}+Nc\log(N+2)+Nc^2\right).
}
\tag{1}
\]

In particular every prescribed band \(c=c_N=o(\sqrt N)\) has subquadratic coefficient cost. This includes \(c=O(\log N)\). The estimate retains the full source, original Ward-transformed filter and threshold, complete \(SU\) quotient, original normal coordinate, and rank-\(N\) polar projection. It does not control chain populations of order \(\sqrt N\) or larger with a subquadratic bound, or exhaust the other neutral geometries of the original index. The universal entropy proposition remains unresolved.

The [entry](../ENTRY.md) was read in full, together with the current report's batch-56 section. The style-markdown skill is used. The companion [actual nested-separator recursion](macdonald-inherited-nested-separator-recursion-57.md) supplies the exact physical identity and finite incidence count. The local inputs are the [batch-56 forest-tube theorem](macdonald-balanced-forest-contact-tube-56.md), [the genuine inherited-side example](macdonald-colored-forest-inherited-cycle-56.md), and [the assembled Ward-filter estimate](macdonald-compact-fourier-filter-bound-53.md). No mathematical computation, old check, or independent review was run.

## Actual period

Let \(k_1,\ldots,k_c\in2\mathbb N\), \(N=\sum_i k_i\), and

\[
\tau=pt=-s,\qquad s=(1-h)^{1/2},\qquad
\nu=\log s,\qquad q=-sz.
\tag{2}
\]

The original letters in chain \(i\) are \(\tau^aX_i\), \(0\le a<k_i\). Its actual internal scalar is \(G_{k_i}\). The complete cross bath is

\[
K_{\boldsymbol k}(\boldsymbol X)
=\prod_{i<j}B_{k_i,k_j}(X_i/X_j).
\tag{3}
\]

Fix a finite original filter \(F_0\), with its original threshold and a normalized first-mode or adjoint mark, and apply its exact Ward-history operator \(\mathcal O_{\mathfrak h}\) on the original \(N\) labels. Put \(B=K_{\rm filter}+r_{\rm mark}\). Write

\[
\begin{aligned}
\mathcal J_{\boldsymbol k,\mathfrak h}^U
&=\left(\prod_iG_{k_i}\right)
\operatorname{CT}_{\Gamma_{\rm inherited}}
K_{\boldsymbol k}\,\mathcal O_{\mathfrak h}F_0,\\
\mathcal J_{\boldsymbol k,\mathfrak h}^{SU}
&=c_{\rm ab}^{-1}\mathcal J_{\boldsymbol k,\mathfrak h}^{U}.
\end{aligned}
\tag{4}
\]

Here \(c_{\rm ab}\) is the complete abelian current, divided out once. The original flag incidence and Weyl normalization can be attached to (4).

After the disjoint internal chain flags, \(\Gamma_{\rm inherited}\) is the original root torus with generic nearby radii in the defining chamber. This is an actual starting cycle. In the exact pair formula, orient the longer chain first: its denominator slopes are \(-l,k,-a,k+1-a\), with \(1\le a\le l\le k\), so none is zero. Strong separation of \(|\tau|\) from \(|p|\), followed by sufficiently small \(|q|\), leaves an annulus around the original unit root torus free of poles. Generic nearby root radii therefore represent the same period before any colored capture.

The exact recursion is applied to that period, including the original insertion. It is not applied to a shifted bath after discarding its inherited contours.

## A common separator chamber

The original pair denominator count obeys

\[
P_0
=\sum_{i<j}\bigl(2+2\min(k_i,k_j)\bigr)
\le(c-1)(N+c).
\tag{5}
\]

Every zero-nome contact can be witnessed by an original divisor \(p^b\tau^nX_i/X_j=1\), with \(|b|\le1\) and \(-k_j\le n\le k_i\) in that orientation. Along a forest, write

\[
X_i=p^{B_i}\tau^{A_i}Z_{C(i)}
\tag{6}
\]

relative to its surviving original root. The exact path invariant is

\[
|B_i-B_j|\le c-1,\qquad |A_i-A_j|\le N
\tag{7}
\]

inside a component, and \(|B_i|\le c-1\), \(|A_i|\le N\) with that root normalized to zero. The slope bound follows because a simple path uses each departing or arriving chain length at most once. Restricting an original divisor between two separately normalized components consequently gives a root pole

\[
Z_C=p^b\tau^aZ_D,\qquad |b|\le2c-1,\quad |a|\le3N.
\tag{8}
\]

Complete higher residues may raise orders, but do not add a gauge zero locus beyond such restrictions of original factors.

For each chosen coefficient scale \(M\), choose original radii \(r_i^0=e^{\epsilon_i}\), with \(\epsilon_i=\beta\vartheta_i/(1000M)\), where the distinct generic numbers \(\vartheta_i\in(-1,1)\) and their ordering are fixed throughout that continuation. Set \(\epsilon=\beta/(1000M)\). The original radii therefore approach one with \(M\); they are held fixed while continuing that particular coefficient contour. The initial defining point may use the same \(|p|=e^{-\beta/M}\) as the final contour. Write

\[
x=-\log|p|>0,\qquad y=-\log|\tau|.
\]

An envelope \(\Lambda=e^H\) with

\[
H>2cx+3N|y|+4\epsilon
\tag{9}
\]

covers both directions of every monomial in (8). Assign

\[
R_i=e^{-3(c-i+1)H},\qquad 1\le i\le c,
\qquad |q|<e^{-(3c+2)H}.
\tag{10}
\]

These imply the companion's universal separator conditions

\[
\boxed{
\Lambda R_i<R_{i+1},\qquad
\Lambda R_c<r_{\min}^0,\qquad
|q|\Lambda r_{\max}^0<R_1.
}
\tag{11}
\]

In a defining subchamber one may take \(y>(8c+8)x\) and \(\epsilon<x/100\), then choose \(H,q\) as above. A candidate root pole \(Z_i=p^b\tau^aZ_j\) lies inside its original root circle precisely when

\[
a y+b x+\epsilon_i-\epsilon_j>0.
\tag{12}
\]

For this defining subchamber the test is lexicographic in \((a,b,\epsilon_i-\epsilon_j)\). In particular, a genuine fixed pole with \(a=b=0\) retains the inherited side \(\mathbf1_{\epsilon_i>\epsilon_j}\).

The finite inequalities \(\Lambda^{-1}<|p^b\tau^a|<\Lambda\), (11), and the ordering of the \(R_i\)'s are linear in logarithmic moduli. Their common domain is logarithmically convex. The initial crossing list is chosen by (12) there and then retained as meromorphic data; it is not reselected after continuation.

This domain reaches the full coefficient contours

\[
\begin{gathered}
M\ge N,\qquad |p|=e^{-\beta/M},\qquad
|z|=e^{-\gamma_c/M},\qquad
|h|\le\rho=\frac{\eta}{NM},\\
H=\frac{H_0(c+1)}M,\qquad
\gamma_c=\gamma_0(c+1)^2,
\end{gathered}
\tag{13}
\]

for fixed \(\beta>0\), sufficiently small \(\eta>0\), sufficiently large \(H_0\), and then sufficiently large \(\gamma_0\). Indeed, \(|\log|\tau||\le C\eta/(NM)\), while the explicit original-radius choice gives \(4\epsilon=4\beta/(1000M)\). Thus (9) holds with a fixed sufficiently large \(H_0\), uniformly in \(N,c,M\). The last inequality of (11) follows by making \(\gamma_0\) dominate \(3H_0\) and the fixed margins. The other inequalities follow directly from (10). Initial and final data can be joined inside the common logarithmic-modulus domain, with these \(M\)-dependent original radii and their ordering held unchanged along that continuation.

Parameter-only poles of an individual residue are continued meromorphically, rather than replaced by contour prescriptions. They do not invalidate the finite meromorphic identity. On (13), the nonzero-height parameter divisors are separated by the same \(p\)-margin; the normal coalescences at \(h=0\) are handled by the complete tubes below.

## Actual finite contact expansion

The companion proves the following recursion with (11). Always process the least surviving unprocessed original root \(i\), holding all other surviving contours fixed.

* The base term moves \(i\) from \(r_i^0\) to \(R_i\) and freezes it there.
* A contact term takes the complete residue at \(Z_i=p^b\tau^aZ_j\), where \(j\) is still unprocessed and the defining inside test (12) holds. It merges the \(i\)-component into the \(j\)-component. The surviving root \(j\) keeps \(r_j^0\).

For a previously frozen root \(j<i\), every zero-nome pole is below the new target, since \(\Lambda R_j<R_i\). A later deformation cannot recapture that component. All surviving radii, including those during a deformation, lie in \([R_1,r_{\max}^0]\). The single last inequality of (11) gives

\[
|aZ_jq^n|<R_1\quad(n\ge1),\qquad
|aZ_jq^n|>r_{\max}^0\quad(n\le-1).
\tag{14}
\]

Thus no nonzero nome translate is crossed at any step. Every new constraint has nome exponent zero, so no winding is accumulated through the recursion. This is a proof retaining all nome families; the positive translates remain in the base periods, and the negative translates stay outside every deformation.

At most \(P_0\) complete pole locations occur in a step. Identical locations are grouped as one higher-order pole. Each branch removes one root from the unprocessed set, and the ordinary inward residue theorem gives unit geometric incidence. Hence the exact inherited identity has at most

\[
\boxed{
T_{N,c}\le(1+P_0)^c,\qquad
\log T_{N,c}\le Cc\log(Nc+2).
}
\tag{15}
\]

terminal unexpanded histories. Its complex residue signs, original incidence, and the original insertion remain in the terms. Every terminal term has a forest of \(r\le c-1\) original zero-nome constraints and the separated root periods of its surviving components.

The recurrence is first an identity of actual product contours in the defining chamber. Its terminal base periods remain separated by (11), so the common chamber continues the finite identity to (13). The remaining issue is quantitative identification of each complete residue cycle; the next section gives it.

## Matching the complete residue tube

List the actual captures of a terminal history as \(f_1,\ldots,f_r\). For each capture choose one original denominator occurrence witnessing its root pole. The chosen edges form a spanning forest; all other original factors, including dependent poles and zeros, stay in the integrand.

For the edge \(f_t\), use its original-edge logarithmic coordinate \(u_t\). The alphabet on the full tube is

\[
X_i=p^{B_i}\tau^{A_i}Z_{C(i)}
\exp\!\left(\nu v_i(\boldsymbol u)\right),
\tag{16}
\]

where \(v_i\) is the signed sum on the unique root-to-\(i\) forest path. Choose a fixed ratio, independent of \(c\),

\[
\boxed{
\delta=\frac1{32},\qquad
\varepsilon_t=\delta^{\,r-t+1},\qquad |u_t|=\varepsilon_t.
}
\tag{17}
\]

Earlier captures have smaller loops. This reverses the edge order in the batch-56 tube convention.

At capture \(t\), let \(y_t\) be the logarithmic root-ratio fiber coordinate centered at its selected pole after all earlier residues. Its relation to the original-edge coordinate is triangular:

\[
y_t=u_t+\sum_{s<t}\sigma_{ts}u_s,
\qquad \sigma_{ts}\in\{0,1,-1\}.
\tag{18}
\]

The earlier terms are the two disjoint forest paths from the new edge's endpoints to their current roots. Each earlier edge occurs at most once. Thus the ordinary iterated complete fiber residues can be represented by circles \(|y_t|=\varepsilon_t\), with each earlier fiber much smaller than the next.

This order is essential at a dependent intersection. A later circle encloses the entire group of poles split by earlier nonzero fiber coordinates. It therefore takes the residue of the completed earlier form, including all derivatives, rather than choosing one constituent pole after an incomplete substitution.

In the \(u\)-coordinate, the fiber circle is shifted by the earlier path sum in (18). Homotope that shift to zero, keeping the preceding smaller circles. Uniformly throughout this triangular homotopy,

\[
\frac12\varepsilon_t\le|u_t|\le2\varepsilon_t.
\tag{19}
\]

To see this, the total possible shift is at most \(2\sum_{s<t}\varepsilon_s\le2\delta\varepsilon_t/(1-\delta)\). This is less than \(\varepsilon_t/2\).

Every original divisor inside a final component that reaches the even zero-height wall has zero-source linear form

\[
a+\sum_t\sigma_tu_t,\qquad
a\in2\mathbb Z,\quad |a|\le2N,\quad
\sigma_t\in\{0,1,-1\}.
\tag{20}
\]

If \(a\ne0\), its modulus stays at least one. If \(a=0\), choose the latest participating edge \(t\), which has the largest radius. By (19),

\[
\left|\sum_s\sigma_su_s\right|
\ge\frac12\varepsilon_t-2\sum_{s<t}\varepsilon_s
>\frac14\varepsilon_t
\ge\frac14\delta^r.
\tag{21}
\]

The path is nonempty for distinct original vertices. Thus no original dependent divisor is crossed by the homotopy. The other height, parity, component, and nome classes remain separated by (11) and (13). This proves that the terminal complete iterated residue is exactly the original-factor forest tube (16)--(17), with its retained orientation.

The forest incidence matrix is unimodular, so its logarithmic measure is

\[
\pm\nu^r\prod_{t=1}^rdu_t
\prod_{\text{surviving roots}}\frac{dZ}{Z},
\tag{22}
\]

before removing the common gauge circle. That circle contributes one because the insertion has zero total gauge charge.

The surviving root radii are a subset of the nested \(R_i\)'s. After dividing out their common scale, they can also be moved to the canonical ordered root radii of the batch-56 theorem. Both sets have adjacent logarithmic gaps greater than the monomial envelope and total spread \(O(c^2/M)\); their logarithmic interpolation remains separated from every zero-nome and nonzero-nome divisor. This root-circle adjustment adds no contact.

## Uniform completed bound

For each original even-chain pair, its signed theta array has exact balance at every height and parity. The integer shifts in (16) preserve that balance separately for each original pair. At an even zero-height wall factor write

\[
1-e^{\nu w}=-\nu w\,V_w(\nu),\qquad
V_w(\nu)=\frac{e^{\nu w}-1}{\nu w},\qquad V_w(0)=1.
\tag{23}
\]

All powers of \(\nu\) cancel in the complete integrand. The functions \(V_w\) and their inverses are bounded on (13), since \(|w|\le CN\). The lower bound (21) and the \(O(Nc)\) theta count give the linear-factor cost

\[
\exp\!\left(CNc\log(N+2)+CNc^2\right).
\tag{24}
\]

The fixed ratio in (17) improves the batch-56 \(Nc^2\log(c+1)\) term to \(Nc^2\). No growing coefficient occurs in the path forms or the coordinate change.

For all remaining theta factors, the paired logarithmic argument displacement is \(O(N^2|\nu|)\). The forest potentials and path variables cancel from each paired displacement. The full source-positive logarithmic derivative is bounded by \(CM\log(M+2)\), and the zero-source factors outside (23) have the established radial margins. Their total cost is \(\exp(CN\log(M+2))\).

Consequently each complete rank-\(r\) terminal contact functional divided by \(h^r\) is normal-holomorphic on (13), with bath norm

\[
\exp\!\left(CNc\log(NM+2)+CNc^2\right).
\tag{25}
\]

The proof keeps every confluent derivative inside the integral. It does not expand derivatives of either the bath or the carrier.

The original letters on every terminal tube have radial spread \(O((c+1)^2/M)\). The exact original Ward-filter estimate is therefore

\[
\sup|\mathcal O_{\mathfrak h}F_0|
\le
\exp\!\left(
CN\log(NM+2)+\frac{CB(c+1)^2}{M}
\right).
\tag{26}
\]

The support bound \((2B+1)^{N-1}\), at most \(N-1\) scalar Ward inverses of size \(CM\), and the norm-one zero-charge projector are all retained. In particular, no raw filter wall value is substituted after the Ward operator.

The internal regularization \(\prod_i(hG_{k_i})\) costs \(\exp(CN\log(NM+2))\). The complete abelian inverse for \(SU\) costs at most \(\exp(CM)\). A terminal history of rank \(r\) has at most pole order \(c-r\). Multiplication by \(h^c\) supplies an additional \(h^r\), with no adverse norm on the small disk. Sum the actual terminal histories using (15). The full physical current (4) satisfies

\[
\boxed{
h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
\text{ is normal-holomorphic on (13)},\qquad G=U,SU,
}
\tag{27}
\]

\[
\boxed{
\sup_{(13)}
|h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}|
\le
\exp\!\left(
CM+CNc\log(NM+2)+CNc^2
+\frac{CB(c+1)^2}{M}
\right).
}
\tag{28}
\]

This is a bound for the actual inherited complete period, not just a candidate block or its original base torus.

## Physical coefficient and component window

The finite contour identity was obtained in the physical defining chamber, with all positive nome translates retained in the base periods. On each terminal base torus, orient the remaining root ratios by their ordered radii. The zero-source denominator expansions then have an acyclic direction. At fixed source degree, the carrier and source-positive factors have finite negative root bandwidth, so constant extraction uses only finitely many zero-source geometric terms.

Inside a contacted component, first make the exact normal cancellation (23). A remaining nonzero-height denominator can be inverted to a monomial times \(1-p^d\tau^a e^{\nu v}\), with \(1\le d\le c\), \(|a|\le2N\), and bounded \(v\). Its \(p\)-roots lie outside the circle in (13) when \(\beta\gg\eta\). Source-positive products converge normally by the \(\gamma_c\) margin. The internal chain factors and complete abelian quotient retain their already matched expansions. Thus Cauchy extraction from the continued complete identity computes the physical Laurent/source coefficients, with no reclassification of its contacts.

For windows \(|p\text{-degree}|\le P\), \(0\le z\text{-degree}\le D\), take

\[
M=N+(c+1)\sqrt{P+D+1}.
\tag{29}
\]

Then source and nome recovery costs at most \(\exp((\beta P+\gamma_cD)/M)\le\exp(CM)\). Normal extraction through order \(J\) costs at most \((J+1)(NM/\eta)^J\).

For every fixed \(A\), uniformly over \(1\le c\le N/2\), all even chain lengths, every allowed original history-transformed insertion, and

\[
P,D\le AN^3,\qquad J\le AN,\qquad B\le AN^2,
\tag{30}
\]

one obtains the explicit actual coefficient bound

\[
\boxed{
\begin{aligned}
&\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|[h^jp^az^b]\,
h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right|\\
&\qquad\le
\exp\!\left(
C_A(c+1)N^{3/2}
+C_A Nc\log(N+2)+C_A Nc^2
\right),\qquad G=U,SU.
\end{aligned}
}
\tag{31}
\]

In particular, if \(c_N=o(\sqrt N)\), every term in the exponent is \(o(N^2)\). A prescribed logarithmic component band has the more explicit bound \(\exp[O_A(N^{3/2}\log N+N(\log N)^2)]\). The terminal-history count is already part of (31).

The bound is uniform over the chain lengths. Summing their choices and the established \(\exp(O(N\log N))\) actual Ward histories in this stated geometry preserves subquadratic cost. This uses the original history-dependent insertion for every term; it does not identify different history operators or infer a bound for a geometry absent from this chain family.

## Original polar projection and scope

Put \(m_N=N/2\). Since \(c\le m_N\), the original normal coordinate gives

\[
\boxed{
\operatorname{pr}_{<m_N}
\!\left(h^{m_N}\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right)
=h^{m_N-c}
\sum_{j=0}^{c-1}h^j
[h^j]\!\left(h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right).
}
\tag{32}
\]

Every coefficient is covered by (31), including all contact and side-dependent contributions. The complete \(SU\) quotient was applied before this extraction. The finite projection can be evaluated on the original \(O(N^{-2})\) disk using these coefficient bounds. For cubic windows, the whole-germ estimate uses the smaller radius \(\rho=O(1/((c+1)N^{5/2}))\); no larger whole-germ disk is asserted.

The batch-56 fixed pole is fully compatible with this result. Its side is read from the original \(\epsilon_i\)'s in (12), and the additional complete residue appears in the appropriate branch. The theorem does not set that contribution to zero or replace it by a new unit-circle convention.

The new conclusion is an actual controlled component band for the original even-chain root periods, with every generated zero-nome forest contact, every inherited side, and all nome translates accounted for. The proof now supplies the previously missing cycle decomposition and incidence bound for that band. Larger component populations, other chain or neutral geometries, and the remaining full-current assembly needed for the universal entropy proposition are not settled by (31).
