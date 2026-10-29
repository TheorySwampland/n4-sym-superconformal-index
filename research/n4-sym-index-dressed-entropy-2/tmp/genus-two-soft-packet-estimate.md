# Selected soft current and joint-packet boundary

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a new quantitative selected-flavour pair estimate on its stated local current, a complete-corner estimate, and an exact first-jet test of the remaining proper-packet gap. The exploration entry, sixteenth coordination, and report completion requirement were read in full. This path was checked absent before writing. No scan, unchanged-proof rerun, or old certificate was used.

The desired bound is for a complete proper cluster containing every nearby genus-two, standard, and excess branch before any small normal constant is divided. That bound is not obtained here. The new exact genus-two factor does give a uniform local estimate at the actual selected flavour under a quantitative outside-pair separation condition. It bounds the full proper-source corner current and the complete three-root sum along its specified symmetric target path. Neither current is silently identified with the whole elliptic component.

An explicit bounded unit-source example satisfying constant on-curve leading density shows why that last distinction remains necessary: the finite three-root limit depends on the target direction through its first normal jet. Thus exact smoothing and constant leading quadratic density do not by themselves supply the missing multivariate proper-target germ.

## Desired original estimate

The original remaining trace is the exact proper trace minus its completed isolated standard sum and completed three-coset packets. A new genus-two contribution can be subtracted only through a whole proper cluster projector. Overlapping presentations must be united before taking the physical-target limit.

For such a cluster \(\Gamma\), the intended estimate is

\[
|\mathfrak P_{\Gamma,N}|\le A_{\Gamma,N}e^{o(N^2)},
\qquad
\log\left(1+\sum_\Gamma A_{\Gamma,N}\right)=o(N^2).
\tag{1}
\]

All normal constants tending to zero, identically singular blocks, higher excess, contact ends, and target-face terms belong to the left side. An estimate for a restricted target ray is not (1).

## Quantitative pair chart at the selected flavour

Fix an actual character of order at least five. Use the unchanged selected flavour and the actual complete eigenvalues from [the normalization anchor](genus-two-anchor-estimate.md). Put

\[
P=C\{Y+\log(NT+e)\},\qquad
m=\min_{\psi\notin\{1,\chi,\chi^{-1}\}}|\lambda_\psi|,
\]
\[
E=P+\log^+(1/m)+1,
\qquad
B_H=\log^+|\mathscr D_H|^{-1}+CNP.
\tag{2}
\]

An empty outside set has \(m=1\). The selected standard estimates give

\[
B_H=o(N^2),\qquad E=O(N(E_N+\log N)+P)=o(N^2).
\tag{3}
\]

The actual pair and all outside modes remain in these expressions. The complete outside determinant is bounded by the complete standard product with the pair removed. It is not replaced by \(m^{N-3}\).

There is a sufficiently large fixed constant \(C_0\) for which the following quantitative separation is sufficient:

\[
\boxed{0<|\lambda_\chi|\le e^{-C_0E}.}
\tag{4}
\]

This is stronger than mere membership in the inherited soft set. It is an explicit condition on the current spectrum, not a further choice of physical phase.

The exact cyclic node section has independent holomorphic parameters \(a,b\), with the physical curve given by the following equation. Fixed nonzero tangent rescalings, including a possible sign of \(\mu\), are absorbed into this paired character frame; their bounds are already part of \(e^{\pm P}\).

\[
ab=\mu,\qquad
e^{-P}|\lambda_\chi|\le|\mu|\le e^P|\lambda_\chi|,
\qquad
e^{-P}\le|\lambda_\chi/\mu|\le e^P.
\tag{5}
\]

The node-to-root map, its fixed-order derivatives, and its nonzero character tangent scales have bounds \(e^{\pm P}\). Extend its two tangent directions by the actual outside character coordinates. The quantitative hard implicit theorem applies on a bidisk of radius at least \(e^{-C_1E}\); its whole hard density, including the full proper source, obeys

\[
\sup |\mathcal A_H|\le |\mathcal Z_H|e^{B_H+C_1E}.
\tag{6}
\]

To obtain (6), compare the hard determinant with its complete actual standard product on a chart where its relative operator perturbation is at most one half. The distortion costs \(e^{CN}\). The source chart lies inside the original physical and vector pole clearance, so the full gamma product and the dynamically elliptic theta factors have controlled holomorphic norms. The coordinate and logarithmic-equation units are retained. Fixed-order inverse-function derivatives cost powers of \(m^{-1}\), whose logarithms enter \(E\); there is no multiplication of \(\log m^{-1}\) by the number of hard modes.

Every point of the exact node curve inside this chart solves the hard equations. Hard-graph uniqueness therefore identifies it with the same eliminated graph. After an equivariant analytic reparameterization of the two retained inputs, the actual soft map vanishes on \(ab=\mu\), and has the exact factor

\[
\boxed{G_s(a,b)=(ab-\mu)L(a,b),\qquad
L(0)=0,\qquad DL(0)=-\frac{\lambda_\chi}{\mu}I_2.}
\tag{7}
\]

This is a selected-flavour identity, rather than the earlier factor at an auxiliary critical point. The equivariant reparameterization only uses the nonzero node-to-character tangent scales and their controlled derivatives. Its Jacobian is included in (6).

The quotient in (7) has a uniform bound with no negative power of \(\mu\). On a distinguished torus \(|a|=|b|=R\), where \(|\mu|\le R^2/2\),

\[
|ab-\mu|\ge R^2/2.
\]

The quotient is holomorphic across its zero divisor. The maximum principle thus bounds \(L\) by \(2\sup|G_s|/R^2\), and Cauchy bounds its fixed-order derivatives. Equations (4)–(5) and the quantitative inverse theorem give a smaller chart of radius at least \(e^{-C_2E}\) on which \(L\) is biholomorphic. Use its exact coordinates

\[
x=L_1(a,b),\qquad y=L_2(a,b),\qquad
C(x,y)=a(x,y)b(x,y)-\mu.
\tag{8}
\]

All new density and coordinate bounds still have logarithm at most \(B_H+C_2E\). No individual genus-two normal constant \(C_F\) or \(C_\psi\) has been divided in (7)–(8).

## Complete proper source and reflection

The numerator for this calculation is the actual dynamically elliptic proper source. In a pinned reference chart it is

\[
\mathcal G=\mathcal W\prod_{i<N}
\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{9}
\]

Choose the reference root fixed by the standard inversion permutation. Under \(S:u_i\mapsto-u_i\), followed by that permutation, \(z_i\mapsto z_i^{-1}\) and \(A_i\mapsto A_i^{-1}\). The theta identity \(\theta_p(z^{-1})=-z^{-1}\theta_p(z)\) gives

\[
\frac{\theta_p((z_iA_i)^{-1})}{\theta_p(z_i^{-1})}
=A_i^{-1}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\]

Since the full pair source is inversion invariant and \(\prod_iA_i=1\),

\[
\boxed{\mathcal G(Su)=A_N(u)\mathcal G(u).}
\tag{10}
\]

Consequently \(\mathcal G_{\rm can}=\mathcal G A_N^{1/2}\) is exactly reflection invariant on the local logarithmic chart. This retains the full proper first normal source jet. On every fixed logarithmic target fiber, restoring \(\mathcal G\) multiplies every root residue by the same known target factor, tending to one at target zero.

The hard graph and the coordinate map in (8) can be chosen equivariantly. In the paired character normalization, \(S(x,y)=(-y,-x)\), and \(C\) and the canonical full density \(H\) are invariant. Thus \(c(t)=C(t,t)\) and \(h(t)=H(t,t)\) are even. The estimates above give a radius \(r\ge e^{-C_3E}\) for which

\[
c(t)=-\mu+bt^2+R_4(t),\qquad
e^{-C_3E}\le|b|\le e^{C_3E},
\]
\[
|\mu|\le |b|r^2/8,
\qquad
\sup_{|t|=r}|R_4(t)|\le |b|r^2/8.
\tag{11}
\]

Here \(b=(-\lambda_\chi/\mu)^{-2}\) in the diagonal tangent normalization. A sufficiently large fixed \(C_0\) in (4) guarantees the final smallness requirement after the finitely many chart reductions.

## Selected symmetric-path estimate

At the actual symmetric logarithmic soft target \((\eta,\eta)\), every ordinary root in the chart has \(x=y=t\), because \(C\ne0\) at a nonzero target. The complete fiber in that chart consists of the three zeros, with multiplicity, of

\[
tc(t)-\eta=0.
\]

The full-source contour argument from the [transported-triple lemma](transported-soft-triple.md) now applies at this selected flavour. It gives

\[
\boxed{
\mathscr R_{\rm sym}(\eta)=
\oint_{|t|=r}\frac{h(t)}{c(t)[tc(t)-\eta]}
\frac{dt}{2\pi i},}
\tag{12}
\]

for \(|\eta|\le|b|r^3/4\), including every collision of its three roots. The actual proper-source factor from (10) is common to the fiber and is restored exactly. Therefore

\[
\boxed{
|\mathscr R_{\rm sym}(\eta)|
\le |\mathcal Z_H|\exp[B_H+CE]
=|\mathcal Z_H|e^{o(N^2)}.}
\tag{13}
\]

The constant is uniform as the selected \(\lambda_\chi\) tends to zero within (4). The standard root and both nearby continuous-branch caps are included. This is a new conditional estimate at the actual selected flavour. Its source is the completed proper source, not only the physical numerator restricted to the zero curve.

Equation (13) is still a statement along the specified symmetric target path. It does not assert a multivariate holomorphic proper-cluster germ or exhaustion of the full elliptic family.

## Complete local corner estimate

There is also a bound with no target-direction restriction for a specified fixed corner current. On a smaller balanced torus \(|x|=|y|=r_c\), with \(r_c\ge e^{-CE}\), the exact inverse map gives

\[
C(x,y)=-\mu+bxy+O((|x|+|y|)^3),
\qquad |C(x,y)|\ge c|b|r_c^2.
\tag{14}
\]

All fixed-order remainder bounds follow from the preceding actual chart. Let \(H_{\rm prop}(x,y)\) be the unaveraged full proper-source density after hard elimination and the exact coordinate change. Then

\[
\mathfrak C(\eta_1,\eta_2)=
\frac1{(2\pi i)^2}\int_{|x|=|y|=r_c}
\frac{H_{\rm prop}(x,y)\,dx\,dy}
{[xC(x,y)-\eta_1][yC(x,y)-\eta_2]}
\tag{15}
\]

is holomorphic for \(|\eta_i|\le c|b|r_c^3\), and

\[
\boxed{\sup|\mathfrak C(\eta_1,\eta_2)|
\le |\mathcal Z_H|\exp[B_H+CE].}
\tag{16}
\]

This follows directly from the boundary gap (14). It does not require canonical reflection or drop any first normal source term.

The corner torus is not automatically the Leray cycle of a proper cluster. The continuous zero divisor crosses the source side faces, and a residue localization of (15) contains their transported terms. Equation (16) bounds the fixed corner representative, not the sum of only its ordinary interior roots. Its relation to the whole original component requires those faces and the global proper-cluster projector.

## A joint corner with every retained equation

The [uniform joint-hard theorem](genus-two-joint-hard-estimate.md) now gives one actual graph with \(k=|J_H|\le T\), radius

\[
R_0\ge e^{-CP},\qquad
\sup|\mathcal A_{H,J_H}|\le |\mathcal Z_H|e^{o(N^2)},
\tag{16a}
\]

containing every previously constructed balanced genus-two node. The following estimate applies to its full retained map \(g=(g_1,\ldots,g_k)\), including mixed and resonant terms. It does not assume an intensity-only normal form or invert a matrix of mixed cubic coefficients.

Use one common theta-section coefficient chart, with a section for each actual character. The linear node-to-root map is diagonal in characters, with scales and fixed-order coordinate derivatives bounded by \(e^{\pm CP}\). A cyclic node surface associated to an old retained pair has section coefficients

\[
s_\chi=a+O_4(a,b),\qquad
s_{\chi^{-1}}=b+O_4(a,b),\qquad
s_\psi=O_4(a,b)\quad(\psi\ne\chi,\chi^{-1}).
\tag{16b}
\]

Here \(O_4\) denotes terms of total degree at least four, and the tangent rescalings are included. This follows from the exact node series: its next terms are \(a^3b\widehat q_2\) and \(ab^3\widehat q_{-2}\). Character aliases do not lower their total degree when the pair has order greater than two.

The uniform exact quotient \(G(S(a,b))=(ab-\mu)R(a,b)\) has \(DR(0)=\Gamma_{\rm eff}DS(0)\), with \(|\Gamma_{\rm eff}|\ge e^{-CP}\). All outside-pair output components of \(R\) start in degree two. Consequently their quadratic and cubic forcing on (16b) is \(O(\mu e^{CP})\). Eliminating only the directions outside \(J_H\), whose inverse has bound \(e^{CP}\), changes the retained self mixed cubic by at most \(O(\mu e^{CP})\), after enlarging the fixed constant.

For every old pair, \(|\mu|\le e^{-E_H+CP}\), and \(E_H\) dominates \(P\). Thus its actual retained self mixed coefficient is bounded below by \(b_3=e^{-CP}\). Every newly added row in \(J_H\) instead has its actual linear coefficient at least \(b_1=e^{-E_H-CP}\), by the definition of the old intrinsic soft set and the much smaller selected phase change. Hence each row of the **same** joint map has a coefficient of total degree at most three satisfying

\[
\boxed{\max_{1\le|\nu|\le3}|[s^\nu]g_i|\ge b,
\qquad b=e^{-C(E_H+P)},\qquad 1\le i\le k.}
\tag{16c}
\]

All other coefficients remain; (16c) selects an anchor, not a truncation of the physical map. The analytic norm and fixed-order coefficient upper bounds on the graph are at most \(M=e^{CP}\), after reducing \(R_0\) by a fixed factor.

Here is a complete polyradius estimate using these finite jets. Let \(m=\binom{k+3}{3}\) bound the number of degree-at-most-three monomials in one row, and set

\[
A=24k^2\log(4m).
\tag{16d}
\]

Let \(L=\log(4m)\). In the log-radius cube \([-A,0]^k\), delete the set where the logarithms of the largest and second-largest monomial moduli in any row differ by less than \(L\). The following envelope estimate avoids counting every pair of monomials. If two leading exponent vectors differ, choose a coordinate \(j\) in which they differ. Moving only \(x_j\) in the direction favoring the second term makes the current winner change within distance \(L\). A same-slope term cannot overtake it along that line. For fixed other coordinates, the upper envelope has slopes only \(0,1,2,3\), and therefore at most three breakpoints. The bad set in this line has length at most \(6L\). Taking the union over \(j\) and over the \(k\) rows, Fubini bounds its volume fraction by \(6k^2L/A\), which is at most one quarter for (16d).

Choose a remaining point \(x\) and radii

\[
r_j=R e^{x_j},\qquad Re^{-A}\le r_j\le R.
\]

On the resulting full product torus, one degree-at-most-three monomial dominates the sum of all the others in each row, uniformly in every phase. Its modulus is at least \(b_3R^3e^{-3A}\) in an old row and \(b_1Re^{-A}\) in an added row. The analytic Taylor remainder is bounded by \(CM(kR/R_0)^4\). Take a fixed small constant times the following minimum:

\[
R=c\min\left\{\frac{R_0}{2k},
\frac{b_3e^{-3A}R_0^4}{CMk^4},
\left(\frac{b_1e^{-A}R_0^4}{CMk^4}\right)^{1/3}\right\}.
\tag{16e}
\]

The full physical map, not only its polynomial jet, then obeys

\[
\boxed{|g_i(s)|\ge\delta:=\tfrac12
\min\{b_3R^3e^{-3A},b_1Re^{-A}\}
\quad\text{on }|s_j|=r_j,quad 1\le i\le k.}
\tag{16f}
\]

The exact proper-source corner carrier is therefore holomorphic for \(|\eta_i|<\delta/2\), and its integral has the bound

\[
\boxed{
|\mathfrak C_J(\eta)|\le
|\mathcal Z_H|\exp\{o(N^2)+Ck(E_H+P+A+\log(k+1))\}
=|\mathcal Z_H|e^{o(N^2)}.}
\tag{16g}
\]

The logarithmic-to-original equation units and target-dependent proper-source units are retained in the analytic density. For \(k\le T=O(\log^2N)\), the extra exponent is polylogarithmic in \(N\), with \(A=O(k^2\log(k+1))\). No \(C_F\), \(C_\psi\), or determinant of a coupled cubic matrix is inverted. Identically singular retained normal blocks remain in \(g\).

This estimate has an essential inclusion condition if it is to enclose the intended genus-two nodes:

\[
\boxed{\min_j r_j\ge e^{CP}\max_{\chi\text{ assigned to the corner}}
\sqrt{|\mu_{H,\chi}|}.}
\tag{16h}
\]

The coordinate factor in (16h) converts the exact node section to the common retained chart. The explicit choice (16e) gives

\[
-\log\min_jr_j\le
\max\{CP+4A,\ E_H/3+CP+4A/3\}.
\]

Since every old balanced node has size at most \(e^{-E_H/2+CP}\), a sufficient condition for the corner to contain all such nodes is

\[
\boxed{E_H\ge C\{P+k^2\log(k+1)\}.}
\tag{16i}
\]

This is a concrete all-node corner condition. It is not inferred from \(k\le T\) alone; the log-radius spread can still be too large in the compact, maximal-\(k\) case. If (16h) fails, this construction may enclose only the already controlled standard branch and is not counted as a genus-two estimate. Even when (16h) or (16i) holds, the side/face completion and proper-cluster projector remain necessary. Equation (16g) bounds the complete specified joint corner; it does not identify that corner with the original proper cluster.

## An exact first-jet test

The distinction persists even after imposing constant leading quadratic density. Consider the exact local gradient model

\[
F_1=a(ab-\mu),\qquad F_2=b(ab-\mu),\qquad 0<|\mu|\ll1,
\]
\[
\boxed{H(a,b)=\exp[(ab-\mu)(a^{2d}+b^{2d})],\qquad d\ge5.}
\tag{17}
\]

The source is a bounded holomorphic unit on any fixed small bidisk, with bounds independent of \(\mu\). It obeys cyclic character covariance and \(H(-b,-a)=H(a,b)\). On the smooth zero curve \(ab=\mu\), it equals one. The model's centered leading adjugate coefficient is constant in the logarithmic curve coordinate, so this imposes the constant leading quadratic-density input as well.

Take targets \((\eta,q\eta)\), with fixed \(q\ne0\), and a circle enclosing all three small roots while remaining in the bidisk. Ordinary roots satisfy \(b=qa\) and

\[
a(qa^2-\mu)-\eta=0.
\]

Put \(C_q=qa^2-\mu\) and \(A_q=(1+q^{2d})a^{2d}\). The complete three-root sum is

\[
\frac1\eta\oint\frac{a\exp(C_qA_q)}{aC_q-\eta}
\frac{da}{2\pi i}.
\tag{18}
\]

Its possible \(\eta^{-1}\) coefficient is zero: \(\exp(C_qA_q)/C_q=1/C_q+\text{holomorphic}\), and \(1/C_q\) is even. Its finite limit is nevertheless

\[
\begin{aligned}
\lim_{\eta\to0}\mathscr R_q(\eta)
&=\oint\frac{\exp(C_qA_q)}{aC_q^2}\frac{da}{2\pi i}\\
&=\oint\frac{A_q}{aC_q}\frac{da}{2\pi i}\\
&=\boxed{\mu^{d-1}(q^{-d}+q^d).}
\end{aligned}
\tag{19}
\]

The constant-source term integrates to zero. Every term of order \(C_q^2\) or higher in the exponential is holomorphic after the displayed division and has zero integral. The linear term has the stated coefficient by the geometric expansion of \((qa^2-\mu)^{-1}\). Thus (19) is exact.

Already two fixed finite directions, for example \(q=1\) and \(q=2\), give different limits. The three-root sum is therefore not the restriction of one multivariate holomorphic proper-target germ. The missing source-face contribution depends on the first normal jet even though the leading quadratic density is constant and the potential pole has canceled.

This is a test of the proposed inference from the available local inputs, not a physical Bethe-source counterexample or a new index lower bound. It shows precisely why (13), (16), and the constant on-curve density cannot alone establish (1).

## A joint coarea criterion and its missing hypothesis

There is an inverse-free bound if the actual complete reduced domain can be constructed. Suppose \(F:D\to\mathbb D_r^k\) is proper and generically finite of degree \(D_F\), with every sheet of the desired cluster retained, and \(\alpha=h(s)\,ds_1\wedge\cdots\wedge ds_k\) is its full holomorphic hard-reduced proper-source form. Suppose its complete scalar trace \(T\) extends holomorphically across the physical target. Then mean value, the complex area formula, and Cauchy–Schwarz give

\[
\boxed{|T(0)|\le
\left(\frac{D_F}{\operatorname{Vol}(\mathbb D_r^k)}\right)^{1/2}
\|\alpha\|_{L^2(D)}.}
\tag{20}
\]

Indeed the target integral of the absolute fiber sum is at most \(\int_D|h||\det DF|\), and \(\int_D|\det DF|^2=D_F\operatorname{Vol}(\mathbb D_r^k)\). The canonical-form \(L^2\) norm is coordinate invariant. No individual inverse Jacobian or normal constant appears. Any nonunit current weights must remain in the corresponding weighted degree and norm.

If \(k\le T\), a source cover with \(e^{O(N\log N)}\) charts and the bound (6), generic degree at most \(e^{O(N\log N)}\), and

\[
-\log r=O(N(E_N+\log N))
\]

would make the right side of (20) equal to \(|\mathcal Z_H|e^{o(N^2)}\). The small dimension genuinely avoids an extra factor \(N\) in the target-radius cost.

The actual hard chart alone does not provide that proper domain. The full genus-two zero curve exits it; additional soft directions can carry a larger-excess component; and the side faces in (15) cannot be omitted. Extending the domain to the whole original gauge space and taking its source norm would reopen the already proved fixed-average modulus obstruction, so that route is not used here.

The new [uniform joint-hard theorem](genus-two-joint-hard-estimate.md) is stronger than the first anchor companion: it retains an enlarged set \(J_H\) of at most \(T\) characters, has outside eigenvalue threshold \(e^{-CP}\), and gives a common actual hard graph of radius \(e^{-CP}\) containing every old selected genus-two node. Its full hard density is bounded by \(|\mathcal Z_H|e^{o(N^2)}\). Thus the old moderate hard-radius gap is removed. It still does not provide the complete proper reduced domain required by (20). Without that confinement and source cover, (20) is a criterion rather than a bound for the physical joint packet.

## Remaining estimate

The useful new estimates are (13) and (16) under the actual separation condition (4), and the full retained-map corner estimate (16g) with its explicit inclusion condition (16h). Every proper-source jet is kept, and no genus-two normal constant is divided. The first-jet calculation (19) identifies the precise face term that prevents promoting these local estimates to a proper packet solely from the constant leading density.

The complete \(k\le T\) retained soft residue, all larger-excess and family intersections, and the full elliptic side/end completion remain uncontrolled. In particular the standard linear inverse estimate for a moderate mode does not bound its separate nonstandard family. No complete genus-two packet pressure or original coefficient-window conclusion is claimed.
