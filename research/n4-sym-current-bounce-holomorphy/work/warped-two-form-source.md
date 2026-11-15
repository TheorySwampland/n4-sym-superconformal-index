# A massive two-form source on the AdS black-brane exterior

The covariant curl reduction of [the Rindler calculation](horizon-vector-source.md) extends exactly to a specified massive two-form model on the five-dimensional Euclidean AdS black brane. The curl sector becomes a positive scalar radial pencil after a simple weight conjugation. For a coupling \(B\cdot[t(r)F]\), its source is \(d(tF)=dt\wedge F\), which retains the cancellation responsible for the improved Rindler estimate.

This gives an \(O(h^4\operatorname{poly}|n|)\) exchange remainder after two \(h\)-weighted mixings, where \(h=M^{-2}\). More strongly, the local comparison holds on the full zero-source Maxwell energy space, and controls the boundary response of this exact quadratic model on a logarithmic frequency window. An explicit radial recursion controls every fixed order of the exchange expansion on the actual boundary-normalized classical Maxwell profile.

The model is not identified with an IIB string mode. In particular, a physical two-form must have the current's internal quantum numbers before this coupling can occur in the R-symmetry-preserving plasma. The existence of ordinary NSNS or RR two-forms alone does not authorize it. [The actual current-channel analysis](current-kk-source.md) distinguishes the excluded ordinary supergravity tensor representations from a massive adjoint metric/four-form vector partner. That physical vector requires its own source and constraint calculation; it is not the two-form in this note. No conclusion about the complete SYM correlator or its bounce continuation follows from this model theorem.

## Geometry and normalization

Fix \(L=r_h=1\) and

\[
ds^2=f(r)d\tau^2+\frac{dr^2}{f(r)}+r^2d\mathbf x^2,
\qquad f(r)=r^2-r^{-2},\qquad r>1.
\tag{1}
\]

The Euclidean time period is \(\beta=\pi\). Write the separated angular factors as \(e^{\pm iQ\tau}\), with \(Q=2n\), and analytically continue from positive integer \(n\) to \(\operatorname{Re}n>0\). Thus \(n=Q/(2\pi T)\) is the same Matsubara variable as in [the exterior Maxwell bound](exterior-resolvent-bound.md). Restoring the boundary convention \(\beta=1\) rescales frequency; it does not change any domain or power estimate below.

The transverse Maxwell field is

\[
\mathcal A_\pm=A_n(r)e^{\pm iQ\tau}dx_1,
\qquad A_n(\infty)=1,
\]

\[
-(rfA_n')'+Q^2\frac r f A_n=0,
\qquad A_n\sim(r-1)^{n/2}\quad(r\downarrow1).
\tag{2}
\]

The boundary source is fixed once and for all. No frequency-dependent current rescaling is made. A fixed Maxwell action coefficient or the final vacuum-current normalization multiplies all quadratic response formulas by the same constant and may be restored at the end.

For response identities, opposite angular labels are paired bilinearly and their radial profiles depend holomorphically on the same \(n\). Complex conjugation appears only in Hilbert norms used for estimates. We write

\[
B_w(u,v)=\int_1^\infty\frac{uv}{r}\,dr.
\tag{3}
\]

Norms and forms are per unit boundary spatial volume and use the standard differential-form norm, including the usual \(1/p!\) in a \(p\)-form component contraction.

## Closed two-form sector and its scalar curl

Restrict the massive two-form to

\[
B=e^{iQ\tau}(b_r\,dr+b_\tau\,d\tau)\wedge dx_1.
\]

Its curl lies in the one-component sector

\[
C=dB=e^{iQ\tau}c\,dr\wedge d\tau\wedge dx_1,
\qquad c=b_\tau'-iQb_r.
\tag{4}
\]

Both sectors are preserved by \(\delta d\) and \(d\delta\), respectively. Their proper-volume Hilbert norms are

\[
\|B\|_2^2=\int_1^\infty
\left(rf|b_r|^2+\frac r f|b_\tau|^2\right)dr,
\qquad
\|C\|_3^2=\int_1^\infty r|c|^2dr.
\tag{5}
\]

Integration by parts, or a direct calculation of the codifferential, gives

\[
\delta C=e^{iQ\tau}
\left[\frac{iQ}{f}c\,dr
-\frac f r(rc)'\,d\tau\right]\wedge dx_1.
\tag{6}
\]

Hence the radial curl operator is

\[
K_Cc=-\partial_r\left[\frac f r\partial_r(rc)\right]
+\frac{Q^2}{f}c.
\tag{7}
\]

Conjugating by \(u=rc\) is unitary from the curl space in (5) to \(H_w=L^2((1,\infty),dr/r)\). The conjugated operator is

\[
\boxed{
K_n^{(C)}=-r\partial_r\left(\frac f r\partial_r\right)
+\frac{4n^2}{f}.}
\tag{8}
\]

Its positive real-frequency form is

\[
q_n^{(C)}[u]=\int_1^\infty
\left(\frac f r|u'|^2+\frac{4n^2}{rf}|u|^2\right)dr.
\tag{9}
\]

The raw operator on \(c\) contains a negative zeroth-order term when expanded into ordinary derivatives. The weighted form (9) shows that it is an artifact of that component representation; no negative potential estimate is needed.

## Domain and rotated mass estimate

Let \(V_C\) be the closure of compactly supported smooth radial functions in the norm

\[
\|u\|_{V_C}^2=\int_1^\infty
\left(\frac{|u|^2}r+\frac f r|u'|^2+\frac{|u|^2}{rf}\right)dr.
\tag{10}
\]

This common scalar form domain implements the horizon and normalizable AdS conditions. Near \(r=1\), a homogeneous regular mode has \(u\sim(r-1)^{n/2}\); the opposite branch has infinite form energy for \(\operatorname{Re}n>0\). At the AdS boundary, a homogeneous solution of \((M^2+K_n^{(C)})u=0\) has branches \(r^{\pm M}\), and the \(H_w\) condition selects \(r^{-M}\). This statement concerns the derived curl operator, not a generic massive scalar in AdS.

Put \(h=M^{-2}\) and

\[
R_{h,n}^{(C)}=(h^{-1}+K_n^{(C)})^{-1}.
\tag{11}
\]

For \(n=\sigma+it\), the massive form satisfies

\[
\begin{aligned}
\operatorname{Re}\frac{
h^{-1}\|u\|_w^2+q_n^{(C)}[u]}n
={}&\frac{\sigma}{|n|^2}
\left(h^{-1}\|u\|_w^2+\int\frac f r|u'|^2dr\right)\\
&+4\sigma\int\frac{|u|^2}{rf}dr.
\end{aligned}
\tag{12}
\]

Fix \(0<\sigma_0\leq\operatorname{Re}n\leq\sigma_1<\infty\), and set \(N=1+|n|\). The variational inverse is holomorphic and obeys

\[
\boxed{
\|R_{h,n}^{(C)}g\|_w\leq C hN\|g\|_w.}
\tag{13}
\]

The corresponding first-order energy estimate is \(O(\sqrt hN\|g\|_w)\). This proves proper-mass suppression on the whole vertical strip. It uses neither a gap in the optical Hamiltonian nor a large-frequency approximation.

## Exact source identity and boundary term

For a smooth radial scalar \(t(r)\), let

\[
J_\pm=tF_\pm,
\qquad F_\pm=d\mathcal A_\pm.
\]

The two-form Proca pencil is \(P_h=h^{-1}+\delta d\). The identity

\[
P_h^{-1}J=hJ-h\delta(h^{-1}+d\delta)^{-1}dJ
\tag{14}
\]

holds in the selected sector, with the physical radial conditions inherited from (10). Its curl is especially simple:

\[
dJ_\pm=\pm iQ t'A_n\,
e^{\pm iQ\tau}dr\wedge d\tau\wedge dx_1.
\]

Define its conjugated source by

\[
g_\pm=\pm iQ\,r t'A_n.
\tag{15}
\]

The complete exchange on the source-one Maxwell profile is therefore

\[
\boxed{
\mathcal E_h(n)
:={\cal B}_2(J_-,P_h^{-1}J_+)
=h{\cal B}_2(J_-,J_+)
-h B_w(g_-,R_{h,n}^{(C)}g_+).}
\tag{16}
\]

The integration-by-parts boundary term before conjugation is \(r b_{\tau,-}c_R\), or \(b_{\tau,-}u_R\) afterward. At the horizon it is \(O((r-1)^n)\) and hence vanishes for \(\operatorname{Re}n>0\). At infinity it vanishes for the decaying source profiles specified below. One can also obtain (16) by completion from smooth radial test data in the Maxwell source space, so no component-gradient condition is being imposed on the two-form.

For real positive \(n\), the second term in (16) is nonpositive, by positivity of the curl inverse. The local mass inverse overestimates this Euclidean exchange. The response is exactly local for a closed admissible source. A constant \(t\) gives a closed source, but its source-one AdS action has the ordinary boundary divergence; the finite formulas below instead use a decaying \(t\).

## Source bound for the actual Maxwell profile

Assume \(t\) is smooth at \(r=1\), bounded, and for some \(p>0\) satisfies

\[
|t^{(j)}(r)|\leq C_j r^{-p-j}
\quad(r\geq2)
\tag{17}
\]

for the derivatives required at the chosen order. Such a profile is smooth as a rotational scalar at the tip because \(r-1\) is proportional to squared proper distance. The example \(t=r^{-8}\), proportional to a curvature-squared radial profile, satisfies these conditions.

Use the zero-source Maxwell energy norm

\[
\|v\|_{E_n}^2=\int_1^\infty
\left(rf|v'|^2+|Q|^2\frac r f|v|^2\right)dr.
\tag{18}
\]

The unit-source solution can be written \(A_n=\eta+v_n\), where \(\eta=1\) near infinity and is zero near the horizon. The [existing Maxwell lift estimate](exterior-resolvent-bound.md), after \(u=r^{-2}\), gives

\[
\|v_n\|_{E_n}\leq CN^3.
\tag{19}
\]

Although \(A_n\) itself has the familiar logarithmically divergent unweighted Maxwell energy, the factor \(t\) removes it. Indeed,

\[
\|J_\pm\|_2^2=\int_1^\infty|t|^2
\left(rf|A_n'|^2+|Q|^2\frac r f|A_n|^2\right)dr,
\]

\[
\|g_\pm\|_w^2
=|Q|^2\int_1^\infty r|t'|^2|A_n|^2dr.
\tag{20}
\]

For the zero-source part, the first is bounded by \(\|t\|_\infty^2\|v_n\|_{E_n}^2\), while the second is bounded by \(\|\sqrt f\,t'\|_\infty^2\|v_n\|_{E_n}^2\). The lift contributions are finite by \(p>0\) and are \(O(N^2)\) in squared norm. Consequently

\[
\boxed{\|J_\pm\|_2+\|g_\pm\|_w\leq C_tN^3.}
\tag{21}
\]

Combining (13), (16), and (21) proves the whole-line estimate

\[
\boxed{
|\mathcal E_h(n)-h{\cal B}_2(J_-,J_+)|
\leq C_t h^2N^7.}
\tag{22}
\]

There is no loss from the differentiated Maxwell component at the horizon. The curl source (15) has the scalar regular branch, rather than the \(\rho^{n-1}\) component branch of the original two-form source.

## An energy-space local Schur comparison

The same estimate is not confined to \(A_n\). For every zero-source Maxwell profile \(v\) in (18), define

\[
T_nv=t\,d(v e^{iQ\tau}dx_1),
\qquad
C_nv=iQ r t'v.
\]

Then

\[
\|T_nv\|_2\leq\|t\|_\infty\|v\|_{E_n},
\qquad
\|C_nv\|_w\leq\|\sqrt f\,t'\|_\infty\|v\|_{E_n}.
\tag{23}
\]

The identity \(d(t\,dv)=dt\wedge dv\) holds in the weak curl domain by approximation from smooth Maxwell profiles; no second derivative of \(v\) is needed. With the analytic adjoint \(T^\sharp(n)=T(\bar n)^*\), two mixing vertices of size \(h\) give

\[
\begin{aligned}
\Sigma_h
&=h^2T_n^\sharp P_h^{-1}T_n\\
&=h^3T_n^\sharp T_n
-h^3 C_n^\sharp R_{h,n}^{(C)}C_n.
\end{aligned}
\tag{24}
\]

Therefore

\[
\boxed{
\|\Sigma_h-h^3T_n^\sharp T_n\|_{E_n\to E_n^*}
\leq C_t h^4N.}
\tag{25}
\]

This is a full energy-space comparison for the specified covariant coupling. It avoids the extra form-range condition that an arbitrary derivative vertex would require. The favorable factor \(h\) at each mixing remains a definition of the model, not a consequence of IIB power counting.

There is an exact quadratic boundary-response consequence. Take the bulk action, with one fixed Maxwell normalization,

\[
S[A,B]=\frac12\|F\|^2
+\frac12\left(\|dB\|^2+h^{-1}\|B\|^2\right)
-h\langle B,tF\rangle.
\tag{26}
\]

Eliminating the heavy field gives

\[
S_{\rm eff}[A]
=\frac12\|F\|^2-\frac{h^3}2\|tF\|^2
+\frac{h^3}2 B_w(C_nA,R_{h,n}^{(C)}C_nA),
\tag{27}
\]

where the action formula uses the corresponding opposite-frequency bilinear pairing. The local reference is the Maxwell problem with kinetic multiplier \(1-h^3t^2\), positive for \(h^3\|t\|_\infty^2<1/2\). Its rotated inverse and boundary lift have the same polynomial bounds as (19). The difference in (25), composed with that inverse, is \(O(h^4N^2)\). It is small on every fixed window \(|\operatorname{Im}n|\leq A\log(1/h)\), so the full nonlocal problem is stable there and its source-one solution retains the bound (21).

Let \(G_h\) and \(G_{\rm loc,h}\) denote the renormalized boundary quadratic kernels for these two problems, with the same source and the same Maxwell counterterm prescription. The extra forms in (27) are finite at the AdS boundary by (17); they do not change the leading source or the vacuum contact subtraction. Stationarity gives the exact bilinear difference of the nonlocal form evaluated on the two source-one solutions. Consequently

\[
\boxed{
|G_h(n)-G_{\rm loc,h}(n)|
\leq C_t h^4N^7
\quad\text{on }|\operatorname{Im}n|\leq A\log(1/h).}
\tag{28}
\]

This is a comparison of the complete boundary response of (26), not merely an isolated operator with its boundary source discarded. Its numerical normalization is the fixed one chosen for (26); multiplying by the physical vacuum-current normalization would multiply both kernels equally. The source/contact relation does not identify this model with any contribution to exact SYM.

## Fixed-order curl expansion on the classical profile

All fixed powers of \(K_n^{(C)}\) acting on the source (15) have polynomial frequency norms. A useful calculation avoids differentiating the Maxwell profile repeatedly. Set

\[
Y_n=fA_n',
\qquad A_n'=Y_n/f,
\qquad Y_n'=Q^2A_n/f-Y_n/r.
\tag{29}
\]

For \(u=sA_n+vY_n\), equation (8) and the Maxwell equation give

\[
K_n^{(C)}u=s_{\rm new}A_n+v_{\rm new}Y_n,
\]

\[
\begin{aligned}
s_{\rm new}={}&-fs''-(f'-f/r)s'
+2Q^2(v/r-v'),\\
v_{\rm new}={}&2(s/r-s')-fv''-(f'-3f/r)v'\\
&+(f'/r-3f/r^2)v.
\end{aligned}
\tag{30}
\]

Every apparent \(1/f\) cancels. Starting from \(s_0=\pm iQ r t'\), \(v_0=0\), the coefficients remain smooth at the horizon. Under (17), they have symbol decay \(s_k=O(\operatorname{poly}N\,r^{-p})\), \(v_k=O(\operatorname{poly}N\,r^{-p-1})\). They preserve the regular \((r-1)^{n/2}\) branch, including all the actual Maxwell boundary logarithms.

One convenient nonoptimal norm estimate is

\[
\boxed{
\|(K_n^{(C)})^k g_\pm\|_w
\leq C_{k,t}N^{2k+3},\qquad k\geq0.}
\tag{31}
\]

To see the frequency count, take \(s_k\) bounded by \(N^{2k+1}r^{-p}\) and \(v_k\), \(k\geq1\), by \(N^{2k-1}r^{-p-1}\). The \(s_kv_n\) norm uses the Maxwell frequency term and gains \(|Q|^{-1}\); the \(v_kY_n\) norm uses its gradient term. The lift contributions converge by \(p>0\). The horizon and boundary behavior also place these expressions in the successive scalar operator domains, so (31) controls operator powers, not only formal differential expressions.

For each fixed \(L\geq1\), the finite resolvent identity in (16) now gives

\[
\begin{aligned}
\mathcal E_h(n)
={}&h{\cal B}_2(J_-,J_+)
-\sum_{k=0}^{L-1}(-1)^k h^{k+2}
B_w(g_-,(K_n^{(C)})^kg_+)\\
&+(-1)^{L+1}h^{L+1}
B_w(g_-,R_{h,n}^{(C)}(K_n^{(C)})^Lg_+).
\end{aligned}
\tag{32}
\]

The last line is bounded by

\[
\boxed{C_{L,t}h^{L+2}N^{2L+7}.}
\tag{33}
\]

This whole-line statement is for the exchange evaluated on the classical source-one Maxwell field. The full coupled response in (28) is a separate logarithmic-window comparison. An all-orders Gevrey conclusion would require control of the growth of \(C_{L,t}\), which is not claimed here.

For the explicit profile \(t=r^{-8}\),

\[
g_+=-8iQ r^{-8}A_n,
\]

\[
K_n^{(C)}g_+
=iQ(512r^{-8}-768r^{-12})A_n
-144iQ r^{-9}Y_n.
\tag{34}
\]

The first exchange correction is particularly simple:

\[
\mathcal E_h(n)
=h{\cal B}_2(J_-,J_+)
-64h^2Q^2\int_1^\infty r^{-17}A_n(r)^2dr
+O(h^3N^9).
\tag{35}
\]

The square is the holomorphic opposite-frequency product, not an absolute square at complex \(n\). For real positive \(n\), its coefficient is strictly nonzero. Thus curvature variation produces a nonlocal correction even though constant-profile closed sources have an exactly local Proca inverse.

## What the warped model establishes

The proper mass bound, horizon domain, tensor cancellation, actual current-profile norm, source normalization, and local boundary subtraction are all controlled in the quadratic model (26). It supplies a fully warped realization of a derivative mixing whose energy-space Schur remainder is better than naive component estimates suggest.

The remaining physical identification is substantial: an actual IIB channel with the required internal representation, its kinetic and constraint system, the coefficient and scaling of its mixing, its additional couplings and contact terms, and the massive-tower sum. Higher-spin fields and RR mixing need not inherit the simple exterior-derivative structure used here. The model result establishes a concrete comparison mechanism; it does not insert that mechanism into SYM without these additional data.
