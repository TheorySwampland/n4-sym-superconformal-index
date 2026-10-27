# Exact-wall principal-part projection

Batch 61. Baseline: `e96fd06`.

The complete one-variable elliptic principal-part expansion has an exact cancellation on the inherited circle: every derivative term has zero period, and all simple-pole terms cancel in total. The period is the constant left by elliptic partial-fraction reconstruction. This yields an explicit first-transition norm with only linear growth in the number of principal-part slots.

It does not remove the principal-part data from that constant. Moreover, the full physical rank-three partial integral is provably non-elliptic. Thus its degree-one kernel coefficient, equivalently its complete moving-pole current, does not vanish. This is a definite obstruction to iterating a scalar elliptic projection without the kernel marks in [the signed recursion](exact-wall-signed-period-recursion-60.md). No numerical calculation or truncated interaction is used.

## Full physical input

Keep the actual complex wall parameters and complete pair:

\[
 q=-p^{50},\qquad a=-p^{17},\qquad R=p^{100},
 \qquad b=-p^2,
 \qquad P=|p|<1,
 \tag{1}
\]

\[
 W(z)=\frac{[\Gamma(az;p,q)\Gamma(a/z;p,q)]^3}
 {\Gamma(z;p,q)\Gamma(1/z;p,q)},
 \qquad W(Rz)=W(z)=W(1/z).
 \tag{2}
\]

The physical \(p\) is the canonical complex value in [the wall normalization](exact-wall-original-period-58.md); no real-nome substitution is made. The complete Cartan factor is

\[
 C=(p;p)_\infty(q;q)_\infty\Gamma(a;p,q)^3,
 \qquad
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\mathcal C}F_N\prod_i\frac{dz_i}{2\pi iz_i},
 \quad F_N=\prod_{i<j}W(z_i/z_j),\quad z_N=1.
 \tag{3}
\]

Take the same nested radii \(r_i=P^{\epsilon_i}\), with \(\epsilon_N=0<\epsilon_1<\cdots<\epsilon_{N-1}<1\), and annuli

\[
 \mathcal B_i=\{|R|r_i<|z_i|<r_i\}.
 \tag{4}
\]

All poles of \(F_N\) in a generic first variable are \(-p^kz_j\), \(17\le k\le83\), \(j\ne i\). Their orders are three except for the double pole at \(k=50\). Distinct spectator radii prevent collisions on the remaining product contour. All these representatives lie strictly in (4). The full pair, including its degree-66 interaction, is retained throughout.

## Elliptic principal-part identity

Let \(f(w)\) be elliptic with multiplicative period \(R\), with no pole on the two boundaries of an inherited annulus \(\mathcal B\). Choose exactly one representative \(\alpha\in\mathcal B\) of each pole. In logarithmic local coordinates write

\[
 f(\alpha e^t)=\sum_{r=1}^{d_\alpha}A_{\alpha,r}t^{-r}+O(1).
 \tag{5}
\]

Use \(D=w\partial_w\) and \(\Phi_R(w)=D\log\theta(w;R)\). Its local expansion starts with \(\Phi_R(e^t)=t^{-1}+O(1)\), so the exact elliptic partial-fraction form is

\[
 \boxed{
 f(w)=c+
 \sum_\alpha\sum_{r=1}^{d_\alpha}
 \frac{(-1)^{r-1}A_{\alpha,r}}{(r-1)!}
 D^{r-1}\Phi_R(w/\alpha).
 }
 \tag{6}
\]

Indeed each displayed summand has exactly the required principal part. The elliptic residue theorem gives

\[
 \sum_\alpha A_{\alpha,1}=0,
 \tag{7}
\]

which cancels the quasi-period of the undifferentiated kernels. The difference between the two sides of (6) is therefore a holomorphic elliptic function and hence a constant.

For every chosen representative \(\alpha\in\mathcal B\), the original outer circle \(C\) satisfies

\[
 \oint_C\Phi_R(w/\alpha)\frac{dw}{2\pi iw}=1,
 \qquad
 \oint_CD^s\Phi_R(w/\alpha)\frac{dw}{2\pi iw}=0
 \quad(s\ge1).
 \tag{8}
\]

The derivative identity follows by integrating a single-valued logarithmic derivative around the closed circle. For the first identity, \(1<|w/\alpha|<|R|^{-1}\); multiplying the argument by \(R\) puts it in the annulus where \(\Phi_R\) has zero Laurent constant, and \(\Phi_R(Rv)=\Phi_R(v)-1\) supplies the constant one. Thus all simple-pole currents have the same circle weight because their **actual representatives** were chosen in the same inherited annulus.

Combining (6)--(8),

\[
 \boxed{\oint_Cf(w)\frac{dw}{2\pi iw}=c.}
 \tag{9}
\]

This is a complete signed cancellation identity. It is stronger than dropping one derivative term in an isolated residue branch: it includes every pole and the total simple-pole relation (7).

The derivative primitives in (8) are used on the original circle. In particular \(D\Phi_R\) has zero circle period although its primitive \(\Phi_R\) is not elliptic. No assertion that every such term is globally exact on both elliptic cycles is needed.

## Constant reconstruction and jet retention

At the regular anchor \(b\), (6) determines the surviving constant exactly:

\[
 \boxed{
 c=f(b)-
 \sum_\alpha\sum_{r=1}^{d_\alpha}
 \frac{(-1)^{r-1}A_{\alpha,r}}{(r-1)!}
 D^{r-1}\Phi_R(b/\alpha).
 }
 \tag{10}
\]

Thus the vanishing periods of the derivative basis functions do not permit discarding their coefficients before reconstructing \(c\). For example, if \(f=D\Phi_R(w/\alpha)\), its true period is zero; keeping only the anchor value and simple-pole data would incorrectly return \(f(b)\).

Equation (10) is exactly the complete degree-zero transition of batch 60, expressed in a principal-part basis. To see this, use

\[
 \Phi_R(v^{-1})=1-\Phi_R(v),
 \qquad
 D^s\Phi_R(v^{-1})=(-1)^{s+1}D^s\Phi_R(v)
 \quad(s\ge1).
 \tag{11}
\]

The \(r=1\) constants cancel by (7), leaving

\[
 c=f(b)+\sum_\alpha
 \operatorname{Res}_{w=\alpha}
 \left[f(w)\Phi_R(w/b)\frac{dw}{w}\right].
 \tag{12}
\]

The anchor term in (12) is indispensable. The partial-fraction cancellation removes basis periods, not the dependence of the physical transition on high principal parts.

## A uniform first-transition norm

For \(f=F_N\) in one variable, all generic pole orders are at most three. At a pole \(\alpha=-p^kz_j\), set \(t=Rb/\alpha\). The actual spectator radii give

\[
 |t|\le P^{18}=:u,
 \qquad |R/t|\le P^{15}=:v,
 \qquad |R|<|t|<1.
 \tag{13}
\]

On this annulus,

\[
 \Phi_R(t)=-\sum_{\ell\ge1}
 \frac{t^\ell-(R/t)^\ell}{1-R^\ell}.
 \tag{14}
\]

The absolutely convergent differentiated series gives the constants

\[
 M_0=1+\frac{u/(1-u)+v/(1-v)}{1-P^{100}},
 \tag{15}
\]
\[
 M_1=\frac{u/(1-u)^2+v/(1-v)^2}{1-P^{100}},
 \qquad
 M_2=\frac{u(1+u)/(1-u)^3+v(1+v)/(1-v)^3}
 {1-P^{100}}.
 \tag{16}
\]

They bound respectively \(|\Phi_R(b/\alpha)|\), \(|D\Phi_R(b/\alpha)|\), and \(|D^2\Phi_R(b/\alpha)|\). The added one in \(M_0\) is the actual shift \(\Phi_R(b/\alpha)=\Phi_R(t)+1\).

Consequently the complete first transition obeys

\[
 \boxed{
 |c|\le |F_N(b)|+
 \sum_{\alpha\in\mathcal B_i}
 \left[M_0|A_{\alpha,1}|+M_1|A_{\alpha,2}|
 +\frac{M_2}{2}|A_{\alpha,3}|\right].
 }
 \tag{17}
\]

Missing principal-part coefficients are set to zero. There are exactly \(67(N-1)\) generic pole slots, so with

\[
 J_i=\max_{\alpha,\ 1\le r\le3}|A_{\alpha,r}|,
\]

one also has the explicit rank-dependent operator bound

\[
 |c|\le |F_N(b)|+
 67(N-1)(M_0+M_1+M_2/2)J_i.
 \tag{18}
\]

The constants depend only on the fixed physical nome, not on rank or the spectator angles. Equations (17)--(18) bound the projection against a principal-part norm. They do not bound the size of its input coefficients, which can contain the large full interaction and near-collision cancellations. They are therefore not an index pressure estimate.

## The surviving simple-pole current

When a spectator \(z_j\) is shifted by \(R\), the chosen poles attached to it move by \(R\). Their logarithmic principal-part coefficients are unchanged by the exact period of \(F_N\). In (10), every derivative kernel with \(r\ge2\) is periodic, whereas the undifferentiated kernel increases by one. Hence

\[
 \boxed{
 (T_j-1)c=-A_{ij},\qquad
 A_{ij}=\sum_{k=17}^{83}
 \operatorname{Res}_{w=-p^kz_j}
 F_N(w,z)\frac{dw}{w}.
 }
 \tag{19}
\]

The complete currents obey \(\sum_{j\ne i}A_{ij}=0\), with the fixed root included. This sum rule does not imply that each \(A_{ij}\) vanishes. High derivative data contribute to the elliptic coefficient in the transfer; simple-pole currents govern its nonperiodicity.

The following full-source argument proves that a nonzero current really survives, rather than merely being allowed by the representation.

## Non-ellipticity of the full rank-three transfer

For the complete rank-three integrand,

\[
 F_3(y,z)=W(y)W(z)W(y/z),
 \qquad
 H(z)=\oint W(y)W(y/z)\frac{dy}{2\pi iy}.
 \tag{20}
\]

The partial transfer is \(W(z)H(z)\), and its physical normalization in the index remains \(C^2/6\). The circle in (20) is in the original pole-free chamber; it may be taken to be the unit circle near \(|z|=1\).

Write the absolutely convergent Laurent expansion near that circle as

\[
 W(z)=\sum_{\ell\in\mathbb Z}c_\ell z^\ell.
 \tag{21}
\]

The exact inversion symmetry gives \(c_{-\ell}=c_\ell\). Therefore

\[
 H(z)=\sum_{\ell\in\mathbb Z}c_\ell^2z^\ell.
 \tag{22}
\]

Let \(\beta_k=-p^k\), \(17\le k\le83\), and write the logarithmic principal parts of the complete \(W\) as

\[
 W(\beta_ke^t)=\sum_{r=1}^{d_k}a_{k,r}t^{-r}+O(1),
 \qquad d_k\le3.
 \tag{23}
\]

For a positive integer \(\ell\), apply the annular residue theorem to \(W(z)z^{-\ell}\). It gives

\[
 c_\ell(1-R^{-\ell})
 =\sum_{k=17}^{83}\beta_k^{-\ell}
 L_k(\ell),
 \qquad
 L_k(s)=\sum_{r=1}^{d_k}
 \frac{a_{k,r}(-s)^{r-1}}{(r-1)!}.
 \tag{24}
\]

Define the polynomial

\[
 B(s,t)=-\sum_{k=17}^{83}L_k(s)t^{100-k}.
 \tag{25}
\]

Then

\[
 \boxed{
 c_\ell=(-1)^\ell
 \frac{B(\ell,p^\ell)}{1-p^{100\ell}}.
 }
 \tag{26}
\]

The polynomial \(B\) is nonzero and has \(t\)-degree exactly \(83\): the complete pair has a genuine triple pole at \(-p^{17}\), so \(a_{17,3}\ne0\) and the coefficient of \(t^{83}\) in (25) is a nonzero quadratic polynomial in \(s\). All its \(t\)-powers lie between \(17\) and \(83\).

The one-variable residue formula (12), applied to (20), supplies a meromorphic continuation of \(H\). Its possible poles lie at positive torsion points \(z=p^jR^\ell\). Indeed the fixed and moving pair-pole collisions have ratios \(\beta_k/\beta_l=p^{k-l}\), while kernel-anchor collisions have ratios \(b/\beta_k=p^{2-k}\). Derivatives increase orders but create no other location. There are only finitely many possible pole classes.

Suppose, for contradiction, that \(H\) were \(R\)-elliptic. Its finite principal parts on that elliptic curve would then give a Laurent-coefficient formula of the same kind as (24). Since its pole classes are positive \(p\)-powers, this means that some polynomial \(D(s,t)\), of finite degree in \(s\) and \(t\)-degree less than \(100\), satisfies

\[
 c_\ell^2=\frac{D(\ell,p^\ell)}{1-p^{100\ell}}
 \qquad(\ell\ge1).
 \tag{27}
\]

An elliptic constant affects only the zero Laurent coefficient. Combining (26)--(27),

\[
 B(\ell,p^\ell)^2
 =(1-p^{100\ell})D(\ell,p^\ell)
 \qquad(\ell\ge1).
 \tag{28}
\]

Finite exponential polynomials with distinct bases \(p^j\) are independent here. Explicitly, if \(\sum_jQ_j(\ell)p^{j\ell}=0\) for all positive integers \(\ell\), divide by the term with the smallest nonzero \(j\). Its nonzero polynomial cannot be canceled by the exponentially decreasing remaining terms because \(0<|p|<1\). Thus (28) is an identity in \(\mathbb C[s,t]\):

\[
 B(s,t)^2=(1-t^{100})D(s,t).
 \tag{29}
\]

The polynomial \(1-t^{100}\) is square-free. Hence (29) forces it to divide \(B(s,t)\), which is impossible because \(B\ne0\) and \(\deg_tB=83\). This contradiction proves

\[
 \boxed{H(Rz)\not\equiv H(z).}
 \tag{30}
\]

Since \(W\) is nonzero and elliptic, \(W(z)H(z)\) is also non-elliptic. The complete first transition at rank three has kernel degree at most one by the exact recursion. Equation (30) proves that this degree-one part is actually present. In the notation of (19),

\[
 \boxed{A_{12}\not\equiv0\quad\text{for the full physical }F_3.}
 \tag{31}
\]

Thus the sum of all simple-pole currents being zero cannot be promoted to vanishing of the separate moving current or of the complete highest kernel degree at this first nontrivial rank.

## Neutral linear-jet cancellation

There is an additional exact cancellation for neutral torsion occupations. Use the divisor notation of [the neutral occupation analysis](exact-wall-neutral-occupation-compression-61.md): \(G=\{\pm p^k\}/R^{\mathbb Z}\), \(v(h)=\operatorname{ord}_{z=h}W(z)\), and \(V_{gh}=v(g/h)\). Let the occupation vector \(n_g\) obey

\[
 Vn=0.
 \tag{32}
\]

List the occupied sites with multiplicity as \(g_1,\ldots,g_N\). The elliptic spectator product \(S(z)=\prod_gW(z/g)^{n_g}\) has no divisor by (32), so it is a nonzero constant. Write each complete local pair as

\[
 W(he^t)=c_h t^{v(h)}\bigl(1+r_ht+O(t^2)\bigr),
 \qquad c_h\ne0.
 \tag{33}
\]

Expansion of the constant \(S(g_i e^t)\) gives \(\sum_gn_gr_{g_i/g}=0\). Also \(r_1=0\) because \(W(e^t)=W(e^{-t})\), and \(r_{h^{-1}}=-r_h\) by the same exact inversion identity. Therefore every linear coefficient in the full physical cluster cancels:

\[
 \prod_{i<j}W\bigl((g_i/g_j)e^{t_i-t_j}\bigr)
 =c_{\mathrm{loc}}H(t)U(t),
 \quad
 H(t)=\prod_{i<j}(t_i-t_j)^{v(g_i/g_j)},
 \quad
 \boxed{U(t)=1+O(t^2).}
 \tag{34}
\]

Indeed the coefficient of \(t_i\) in \(U\) is \(\sum_{j\ne i}r_{g_i/g_j}=0\). The scalar \(c_{\mathrm{loc}}\) is the product of the nonzero \(c_h\); no physical pair or Cartan normalization is removed.

Since \(v(1)=2\), neutrality gives \(\sum_{j\ne i}v(g_i/g_j)=-2\) at every vertex and hence \(\deg H=-N\). Fix the root offset to \(t_N=0\). If the actual kernel insertion \(K(t)\) has no pole at this cluster, let \(K_1(t)\) be its linear homogeneous Taylor term. Every fixed-root local residue then obeys

\[
 \boxed{
 \operatorname{Res}\left[c_{\mathrm{loc}}H(t)U(t)K(t)
 \prod_{i<N}dt_i\right]
 =c_{\mathrm{loc}}\operatorname{Res}\left[H(t)K_1(t)
 \prod_{i<N}dt_i\right].
 }
 \tag{35}
\]

The residue selects total degree \(-(N-1)\), so only an insertion of degree one can accompany \(H\). The possible physical linear term is zero by (34). Thus **all physical derivative jets cancel from an anchor-free neutral residue**; only the linear kernel insertion survives. In particular, the kernel-free neutral local residue vanishes exactly.

This statement does not discard the anchor-pole branches. If a kernel is evaluated at \(g_i/b\in R^{\mathbb Z}\), it can have a pole in \(t_i\). If the lifted kernel insertion has total pole order \(q\), then physical Taylor terms through degree \(q+1\) can still contribute. Their first-degree term vanishes, but the terms of degrees \(2,\ldots,q+1\) need not. The full signed recurrence includes these branches, and (35) is not a bound for them.

The same vertex-degree identity supplies a limited Möbius Ward relation. The full leading form \(H(t)\prod_{i=1}^Ndt_i\) is Möbius invariant. After fixing \(t_N=0\), put

\[
 \omega=H(t,0)\prod_{i<N}dt_i,
 \qquad
 \mathcal K=\sum_{i<N}t_i^2\partial_{t_i}.
 \tag{36}
\]

Its Lie derivative satisfies \(\mathcal L_{\mathcal K}\omega=0\). Therefore, for an admissible meromorphic insertion \(A\) on a closed local residue cycle,

\[
 \boxed{
 \operatorname{Res}\left[
 H(t,0)\sum_{i<N}t_i^2\partial_{t_i}A(t)
 \prod_{i<N}dt_i\right]=0.
 }
 \tag{37}
\]

This follows from the integral of \(d(\iota_{\mathcal K}(A\omega))\); it is an exact local integration-by-parts identity with the specified pole cycle. It does not force the arbitrary linear kernel insertion in (35) to vanish. Nor does it remove the additional poles of an anchor insertion. Those marked rational residues remain the unbounded part of the neutral-state problem after the regular-data compression in the companion note.

## Scope

Equations (6)--(12) give the exact complete principal-part cancellation on the original circle, and (17)--(18) give a uniform first-step projection norm against its full jet data. Equations (30)--(31) give a full-source obstruction to throwing away the surviving kernel module: even the complete rank-three transfer is not elliptic. Equations (34)--(37) add an exact neutral linear-jet cancellation and the corresponding limited Ward identity, with anchor poles explicitly retained as the remaining case.

This does not exclude a different bounded-degree reduction at higher rank, an additional signed identity among marked states, or an asymptotic cancellation of the final scalar index. It shows precisely why zero periods of derivative basis functions and the total simple-pole residue relation do not themselves produce such a reduction. The principal-part constant retains the derivative data, and the nonzero moving current requires the marked-state or equivalent cohomological information. No \(N^2\)-pressure estimate follows from the projection norm without a bound on those complete data.
