# Full-current Cartan identities and scalar recurrence

Date: 2026-10-28. Fifteenth analytic batch, baseline e8f2f40. Status: new full-current chain identities, an actual cokernel splitting, and an original-index scalar recurrence, awaiting independent review. The unit entry and fifteenth coordination were read in full. The Markdown style skill remains in use. No parameter scan, unchanged-proof review, report edit, or commit was performed.

The proposed odd derivation extends to every original current coefficient once the missing constant ghost is handled explicitly. A weighted companion contraction then counts the original transverse degree, including both derivative directions. On the full one-operator cokernel, the two operators give an exact chain-level splitting into opposite-parity pieces separated by one scalar charge. No component of the original source is dropped.

The same operators preserve the original gauge-invariant complex. This produces a concrete cohomological primitive whose Euler coefficient is the complete signed scalar prefix of the index. A further quotient by a same-charge paired subcomplex places the whole positive-transverse Euler current on two scalar Casimir hypersurface complexes, with all derived specialization terms retained. The coherent quotient current has no new pressure bound here.

## Full generating field

Use the complete current presentation from [collision-parity-module.md](../work/collision-parity-module.md), equations (3)–(6), and [signed-cohomology-complex.md](../work/signed-cohomology-complex.md), equations (1)–(7). Let the two derivative variables be \(z_+,z_-\), and write
\[
X=X_1(z),\quad Y=X_2(z),\quad Z=X_3(z),\quad
U=\Psi_{12}(z),\quad V=\Psi_{13}(z),\quad
W=\Psi_{23}(z),\quad F=F(z).
\]
The fields \(X,Y,Z,F\) are even, and \(\lambda,U,V,W\) are odd. Put
\[
\Phi=X(0),\qquad \lambda(0)=0,\qquad
E_z=z_+\partial_{z_+}+z_-\partial_{z_-}.
\tag{1}
\]
The absent \(\lambda(0)\) is the original relative constant-ghost condition, not an additional truncation.

In the normalization used here, the full original differential is
\[
\begin{aligned}
Q\lambda&=-\lambda^2,\\
QX&=-[\lambda,X],&
QY&=-[\lambda,Y],&
QZ&=-[\lambda,Z],\\
QU&=[X,Y]-[\lambda,U]_{\mathrm s},&
QV&=[X,Z]-[\lambda,V]_{\mathrm s},\\
QW&=[Y,Z]-[\lambda,W]_{\mathrm s},\\
QF&=[X,W]-[Y,V]+[Z,U]-[\lambda,F]_{\mathrm s}.
\end{aligned}
\tag{2}
\]
All products in (2) are generating-field products and retain the complete convolution over both derivative orders. In particular \(Q\Phi=0\). The generating-field source is the classical complex of [Chang–Yin, Sections 2–3](https://arxiv.org/html/1305.6314v2#S2), used at its already recorded scope.

For scalar-module statements, use the critical cohomological grading: \(\deg\lambda=1\), scalar degree zero, pair-fermion degree minus one, and \(\deg F=-2\). Then \(Q\) has degree one, \(s\) degree minus one, and \(\delta\) degree one. The ring \(R_N\) has critical degree zero. At fixed transverse degree, the complex is bounded in this grading and each matter packet is finite. Ordinary CE word degree, which changes under Casimir multiplication, is not the grading used for scalar flatness below.

## Two odd derivations on every coefficient

Define the odd derivation \(s\) by
\[
\begin{aligned}
s\lambda&=X-\Phi,&sX&=0,\\
sY&=U,&sZ&=V,&sW&=F,\\
sU&=sV=sF=0.
\end{aligned}
\tag{3}
\]
It acts on every coefficient and is extended by the graded Leibniz rule. Subtracting \(\Phi\) in the first line is forced by the absence of \(\lambda(0)\). It gives \(s\Phi=0\).

Define a second odd derivation \(\delta\) by
\[
\begin{aligned}
\delta\lambda&=\delta Y=\delta Z=\delta W=0,\\
\delta X&=E_z\lambda,\\
\delta U&=(E_z+1)Y,&
\delta V&=(E_z+1)Z,&
\delta F&=(E_z+2)W.
\end{aligned}
\tag{4}
\]
Here \(E_z+k\) acts on the displayed generating field before taking coefficients. For example,
\[
\delta X_{r,s}=(r+s)\lambda_{r,s},\qquad
\delta U_{r,s}=(r+s+1)Y_{r,s}.
\]
Thus \(\delta\Phi=0\). At derivative order zero, (4) reduces to the BMN contraction
\(\delta U=Y,\delta V=Z,\delta F=2W\).

The unweighted contraction \(\iota_1\) from the earlier parity construction counts only the occurrences of flavor directions two and three. It leaves positive-current \(\lambda\) and \(X\) modes unpaired. The \(E_z\) terms in (4) are the new ingredient; they cannot be omitted when the target grading is the original physical transverse degree.

Both derivations are constant-gauge equivariant and preserve traceless matrices. Their original four-charge shifts are
\[
\operatorname{wt}(s)=x,\qquad
\operatorname{wt}(\delta)=x^{-1}.
\tag{5}
\]
They annihilate every polynomial in the constant scalar \(\Phi\).

## Complete generator identities

Let
\[
A_\Phi=[\Phi,-]
\]
denote the infinitesimal conjugation derivation on all coefficient fields. The exact full-current identities are
\[
\boxed{
s^2=\delta^2=0,\qquad
Qs+sQ=A_\Phi,\qquad
Q\delta+\delta Q=0.}
\tag{6}
\]

The square identities hold on each generator in (3)–(4), hence on the full coefficient algebra. To check the first anticommutator, write \(\widetilde X=X-\Phi\). For example,
\[
\begin{aligned}
(Qs+sQ)Y
&=[X,Y]-[\lambda,U]_{\mathrm s}
-[\widetilde X,Y]+[\lambda,U]_{\mathrm s}\\
&=[\Phi,Y].
\end{aligned}
\]
On the current ghost,
\[
(Qs+sQ)\lambda
=-[\lambda,X]+[\lambda,\widetilde X]
=[\Phi,\lambda].
\]
On \(X\), the result is
\[
s(-[\lambda,X])=-[\widetilde X,X]=[\Phi,X].
\]
The \(U,V\) calculations have the same two gauge terms as \(Y,Z\). On \(W\), the terms involving \([Y,V]\), \([Z,U]\), and \([\lambda,F]\) cancel, leaving \([\Phi,W]\). On \(F\), the two additional odd brackets cancel because
\[
[U,V]_{\mathrm s}=[V,U]_{\mathrm s},
\]
and the result is \([\Phi,F]\). This proves \(\{Q,s\}=A_\Phi\) on every generating field.

The weighted identity for \(\delta\) uses the ordinary Leibniz rule for \(E_z\). On \(X\),
\[
Q\delta X=-E_z(\lambda^2),\qquad
\delta QX=[\lambda,E_z\lambda]_{\mathrm s},
\]
and these sum to zero. On \(U\),
\[
\begin{aligned}
Q\delta U
&=-(E_z+1)[\lambda,Y]\\
&=-[E_z\lambda,Y]-[\lambda,(E_z+1)Y],\\
\delta QU
&=[E_z\lambda,Y]+[\lambda,(E_z+1)Y].
\end{aligned}
\]
The \(V\) identity is identical with \(Y\) replaced by \(Z\).

For the only remaining nontrivial generator,
\[
\begin{aligned}
Q\delta F
&=(E_z+2)\bigl([Y,Z]-[\lambda,W]_{\mathrm s}\bigr),\\
\delta QF
&=[E_z\lambda,W]_{\mathrm s}
-[Y,(E_z+1)Z]+[Z,(E_z+1)Y]\\
&\qquad+[\lambda,(E_z+2)W]_{\mathrm s}.
\end{aligned}
\tag{7}
\]
Expanding the first line by the \(E_z\) Leibniz rule cancels every term in the other lines. The checks on \(\lambda,Y,Z,W\) are zero term by term. Equations (6)–(7) are full generating-field identities, so no derivative-order remainder is present.

Since both operators are gauge equivariant and kill \(\Phi\),
\[
\boxed{[A_\Phi,s]=[A_\Phi,\delta]=0.}
\tag{8}
\]
They are linear over
\[
R_N=\mathbb C[P_2(\Phi),\ldots,P_N(\Phi)].
\]

## The anticommutator is the original transverse Euler operator

Let \(\mathsf H\) be the even derivation with the following action:
\[
\begin{array}{c|c}
\text{field}&\mathsf H\text{ on the field}\\ \hline
\lambda,X&E_z\\
Y,Z,U,V&E_z+1\\
W,F&E_z+2.
\end{array}
\]
Equations (3)–(4) give, on every generator,
\[
\boxed{\delta s+s\delta=\mathsf H.}
\tag{9}
\]
For example,
\[
(\delta s+s\delta)\lambda=E_z\lambda,\qquad
(\delta s+s\delta)X=s(E_z\lambda)=E_zX,
\]
because \(E_z\Phi=0\). The other rows follow directly.

For a coefficient corresponding to
\(z_+^r z_-^s\theta_I\), its \(\mathsf H\)-eigenvalue is
\[
r+s+\mathbf1_{\{2\in I\}}+\mathbf1_{\{3\in I\}}.
\]
Under the original balance relation \(pq=xuv\), this is exactly
\[
\boxed{h(a)=a_2+a_3+a_4.}
\tag{10}
\]
Indeed \(p\) and \(q\) each have transverse degree one, \(u,v\) each have degree one, and \(x\) has degree zero. Thus (9) survives the physical quotient of the bookkeeping lattice without introducing an independent flavor grading.

Every coefficient generator other than \(\Phi\) has strictly positive \(h\): the only possible exception would have been \(\lambda(0)\), which is absent. The \(h=0\) part of the principal coefficient algebra is therefore precisely \(R_N\). The derivations \(Q,s,\delta\) preserve \(h\).

## Exact splitting of the full cokernel complex

Retain the actual module cokernel
\[
\mathscr C_N=\mathscr B_N/A_\Phi\mathscr B_N
\tag{11}
\]
from [gauss-law-correction-entropy.md](../work/gauss-law-correction-entropy.md). It is not treated as a quotient algebra. Equations (8) ensure that \(s,\delta\) descend as linear operators to (11), and (6) becomes
\[
\{Q,s\}=\{Q,\delta\}=0
\]
there. Fix \(h>0\) and put
\[
p_h=\frac{\delta s}{h},\qquad
q_h=\frac{s\delta}{h}.
\tag{12}
\]
These are even \(R_N\)-linear chain maps and satisfy
\[
p_h^2=p_h,\qquad q_h^2=q_h,\qquad
p_hq_h=q_hp_h=0,\qquad p_h+q_h=1.
\tag{13}
\]
Only division by the positive integer \(h\) is used. No scalar localization or denominator clearing occurs.

Let
\[
\mathscr K_{N,h}=\ker(\delta:\mathscr C_{N,h}\to\mathscr C_{N,h}).
\]
Then
\[
\operatorname{im}p_h=\ker\delta=\operatorname{im}\delta,
\qquad
\operatorname{im}q_h=s\mathscr K_{N,h}.
\]
The map \(s:\mathscr K_{N,h}\to s\mathscr K_{N,h}\) is injective, with inverse \(\delta/h\), and it reverses parity while increasing the scalar charge by one. Consequently
\[
\boxed{
\mathscr C_{N,h}\cong
\mathscr K_{N,h}\oplus s\mathscr K_{N,h}
\quad\text{as actual }Q\text{-complexes},\qquad h>0.}
\tag{14}
\]
The differential on the second copy has the usual shifted sign because \(Qs=-sQ\). Passing to \(Q\)-cohomology gives
\[
H_Q(\mathscr C_{N,h})
\cong M_{N,h}\oplus sM_{N,h},
\qquad
M_{N,h}=H_Q(\mathscr K_{N,h}).
\tag{15}
\]
The induced \(M_{N,h}\) is also the kernel of \(\delta\) on the full cokernel cohomology.

Every map is \(R_N\)-linear. Hence the operators preserve the canonical scalar-base torsion subcomplex, its quotient, scalar-annihilator filtrations, and their exact connecting maps. Applying any finite scalar Koszul complex retains the same operators on every term. All Tor and extension contributions remain; no localized Euler series is formed.

At \(h=0\), both operators vanish and the complete cokernel is \(R_N\), with zero \(Q\)-differential. It is not contracted by (12). Writing
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
\mathscr M_N=\bigoplus_{h>0}M_{N,h},
\]
the exact full Euler identity is
\[
\boxed{
\operatorname{sch}H_Q(\mathscr C_N)
=\frac1{D_N(x)}+(1-x)\operatorname{sch}\mathscr M_N.}
\tag{16}
\]
The factor \(1-x\) records a scalar-charge shift. It is not a same-charge zero-Euler cancellation and cannot be deleted.

## The original invariant complex has the same structure

Let \(\mathscr I_N\) denote the original relative gauge-invariant cochain complex before principal-section descent. The full operators (3)–(4) are constant-gauge equivariant, so they preserve \(\mathscr I_N\). Moreover,
\[
A_\Phi f=0\qquad(f\in\mathscr I_N).
\]
To see this, express \(A_\Phi\) as the scalar-coordinate linear combination of the infinitesimal constant-gauge generators. Each generator annihilates an invariant cochain. Thus (6) gives \(\{Q,s\}=0\) on \(\mathscr I_N\) itself.

Define
\[
\mathscr L_N=
\ker\delta\big|_{\mathscr I_N^{h>0}}.
\]
The same projectors (12) give
\[
\boxed{
\mathscr I_N
=R_N\oplus\mathscr L_N\oplus s\mathscr L_N,
\qquad
\mathcal I_N
=\frac1{D_N(x)}+(1-x)\mathcal L_N,
\quad
\mathcal L_N:=\operatorname{sch}H_Q(\mathscr L_N).}
\tag{17}
\]
This is an actual full-current cochain splitting, not merely a formal division by \(1-x\). Every original derivative mode and the traceless gauge projection remain.

All original cochain letters have nonnegative first-scalar charge. Hence the coefficients \(\ell_N(a)\) of \(\mathcal L_N\) vanish for \(a_1<0\). For every fixed transverse triple with \(h=a_2+a_3+a_4>0\), (17) gives the finite exact recurrence
\[
\boxed{
c_N(A,a_2,a_3,a_4)
=\ell_N(A,a_2,a_3,a_4)
-\ell_N(A-1,a_2,a_3,a_4),}
\tag{18}
\]
and, for \(A\ge0\),
\[
\boxed{
\ell_N(A,a_2,a_3,a_4)
=\sum_{j=0}^{A}c_N(j,a_2,a_3,a_4).}
\tag{19}
\]
The sum in (19) is signed. It is neither an absolute scalar prefix nor a local four-charge window. A large value of the primitive at one scalar charge need not make its adjacent difference large. Thus (18) identifies a concrete forcing problem at \(A\asymp N^2\), but does not supply the missing fourth-charge lower extraction.

The \(h=0\) term is exactly the original pure-scalar array. It cannot be inferred by extending the \(h>0\) recurrence through the missing constant ghost.

## Same-charge quotient before cohomology

There is a full-original alternative to imposing scalar regularity on cohomology. At fixed \(h\) and fixed critical cohomological degree, the original invariant cochains are finite free \(R_N\)-modules by the inherited Kostant separation theorem. The projector \(p_h=\delta s/h\) is \(R_N\)-linear and preserves that critical degree. Thus every such term of \(\mathscr L_N\) is a direct summand of a free \(R_N\)-module.

For \(N\ge3\), multiplication by \(P_2(\Phi)\) and \(P_3(\Phi)\) is therefore injective on the cochains of \(\mathscr L_N\). This does not assert injectivity on \(H_Q(\mathscr L_N)\). Define the actual paired subcomplex
\[
\mathscr P_N
=P_3(\Phi)\mathscr L_N
\oplus
P_2(\Phi)s\mathscr L_N
\subset\mathscr I_N^{h>0}.
\tag{20}
\]
Its two summands are copies of \(\mathscr L_N\) with the same scalar shift three and opposite parity. The equality of their complete Euler characters is exact. The quotient complex is
\[
\boxed{
\mathscr Q_N=
\mathscr L_N/P_3\mathscr L_N
\oplus
s\bigl(\mathscr L_N/P_2\mathscr L_N\bigr).}
\tag{21}
\]
All products and quotients in (20)–(21) are performed on actual cochain modules. Each fixed original charge is finite.

Because the cochain terms are flat over \(R_N\), each quotient in (21) computes the corresponding derived hypersurface specialization. Possible higher Tor of \(H_Q(\mathscr L_N)\) is retained by its full quotient complex. It is not replaced by the ordinary specialization of cohomology.

Euler additivity of the short exact sequence with kernel (20) gives
\[
\boxed{
\mathcal I_N
=\frac1{D_N(x)}
+\operatorname{sch}H_Q(\mathscr L_N/P_3\mathscr L_N)
-x\,\operatorname{sch}H_Q(\mathscr L_N/P_2\mathscr L_N).}
\tag{22}
\]
Equivalently, the two hypersurface currents combine to
\[
(1-x^3)\mathcal L_N-x(1-x^2)\mathcal L_N
=(1-x)\mathcal L_N.
\]
No term of either quotient is dropped. The two quotients have different scalar annihilators and can still cancel with each other.

For the renormalized original carrier \(U_N=\mathcal I_N-A/D_N\) of the thirteenth batch, (22) becomes
\[
\boxed{
U_N
=\frac{1-A}{D_N}
+\operatorname{sch}H_Q(\mathscr L_N/P_3\mathscr L_N)
-x\,\operatorname{sch}H_Q(\mathscr L_N/P_2\mathscr L_N).}
\tag{23}
\]
The first term has zero added-one local and full Gaussian pressure, by the already proved reference theorem. The coherent difference of the two complete derived hypersurface currents is therefore another actual target for the original coefficient entropy. Their individual or combined target rates are not evaluated here.

## Positive entropy in the complete relative fibers

The additional discriminant support does not by itself give an entropy estimate for the new complete fibers. This can be tested on those exact fibers, rather than on a reduced support model.

Let \(\mathscr T_N\) be the complete Weyl-invariant Cartan complex from [signed-cohomology-complex.md](../work/signed-cohomology-complex.md), and let \(\mathcal T_N\) be its Euler series. Its differential is zero. Define the actual relative complex
\[
\mathscr R_N=
\operatorname{Cone}(\mathscr I_N\longrightarrow\mathscr T_N)[-1].
\]
The operators above commute with restriction. Extending each odd operator with a minus sign on the shifted Cartan summand gives the same identities on \(\mathscr R_N\). Its \(h=0\) part is acyclic because the scalar restriction \(R_N\to\mathbb C[\mathfrak h]^{S_N}\) is an isomorphism. Put \(\mathscr K_N^{\mathrm{rel}}=\ker\delta\) on its positive-\(h\) part.

Termwise flatness also holds for this relative kernel. The original terms are flat by the critical-degree argument above. The scalar Cartan ring is free over \(R_N\), and Weyl averaging makes each fixed-matter invariant term a direct summand of a free \(R_N\)-module. The cone and the projector \(\delta s/h\) preserve flatness. Consequently the two ordinary quotient complexes below compute full derived specializations, retaining every Tor term.

For \(j=2,3\), define
\[
\Xi_{N,j}
=\operatorname{sch}H_Q
\left(\mathscr K_N^{\mathrm{rel}}/
P_j(\Phi)\mathscr K_N^{\mathrm{rel}}\right).
\]
Their entire signed Euler arrays satisfy the exact identity
\[
\boxed{
\Xi_{N,j}
=B_j(x)(\mathcal I_N-\mathcal T_N),
\qquad
B_j(x)=1+x+\cdots+x^{j-1}.}
\tag{24}
\]
Indeed the chain splitting gives \((1-x)\operatorname{sch}H_Q(\mathscr K_N^{\mathrm{rel}})=\mathcal I_N-\mathcal T_N\), and termwise injectivity of \(P_j\) multiplies this kernel character by \(1-x^j\). These are finite coefficientwise Euler operations. They do not form a localized coefficient series.

The inherited full off-diagonal contraction makes \(\mathscr R_N\) acyclic after the scalar discriminant is inverted. Its direct summand \(\mathscr K_N^{\mathrm{rel}}\) is then acyclic. At fixed transverse degree, bounded flat derived specialization commutes with that localization, so the cohomology defining \(\Xi_{N,j}\) has support contained in
\[
V(\Delta_N,P_j).
\]
The hypersurface equation \(P_j=0\) acts exactly on the quotient complex. Arbitrary discriminant-annihilator orders and all derived thickness remain; no reduced-support substitution is used.

Now take a fixed strict ordinary-core point \(b\) from [macroscopic-torsion-asymptotic.md](../work/macroscopic-torsion-asymptotic.md), equations (2)–(10), at its inherited evidence status. Write its target and entropy as \(\alpha(b)\) and \(S(b)>0\). Since the entire supporting scalar circle has \(|x|<1\), both \(B_2\) and \(B_3\) are analytic and nonzero at the two coefficient saddles. Their coefficients are real. The saved bounded-analytic-insertion theorem therefore applies to each complete array \(B_j\mathcal I_N\), without rerunning its saddle proof.

The full Cartan array has zero local and complete Gaussian rate. Multiplication by the fixed polynomial \(B_j\) preserves that error. Subtracting it in (24) cannot cancel the positive exponential coefficient witness. Thus both actual relative hypersurface currents satisfy
\[
\boxed{
s_-^{\Xi_j}(\alpha(b))
=s_+^{\Xi_j}(\alpha(b))
=S(b),\qquad j=2,3.}
\tag{25}
\]
More precisely, with \(L=N^2-1\) and \(k_N=\operatorname{round}(L\alpha(b))\),
\[
\boxed{
\max_{a=k_N,\;k_N+e_1}
|[X^a]\Xi_{N,j}|
\ge c_{b,j}N^{-3}e^{LS(b)}
}
\tag{26}
\]
for every sufficiently large integer rank. The complete Gaussian bounds are
\[
\boxed{
S(b)\le g_{\kappa}^{\Xi_j,-}(\alpha(b))
\le g_{\kappa}^{\Xi_j,+}(\alpha(b))
\le S(b)+\frac{|b|_2^2}{4\kappa}.}
\tag{27}
\]
All charge tails remain. These statements evaluate the complete new fibers at known ordinary-core densities; they do not enlarge the original-index equality region.

Equations (25)–(27) give a specific obstruction to a support-only small-color estimate for the current proposal. A completed model with only \(m_N=o(N^2)\) copies of the full one-color alphabet, and with subquadratic total multiplicity cost, would have logarithmic dimension \(O_K(m_N^{1/3}N^{4/3})=o(N^2)\) through grade \(KN^2\), by the inherited complete alphabet estimate. That would contradict the actual witnesses (26). Thus the conditions \(\Delta_N=0\) and \(P_j=0\) do not justify replacing these fibers by subquadratic color data. Their allowed support locus includes the full punctual scalar fiber; neither condition controls its retained derived thickness.

The remaining task at \(\alpha_\star\) or the benchmark is the signed growth of the complete fibers in (24), or their coherent difference. Their extra support and the finite scalar recurrence are exact interfaces, not a new subgravity estimate at those targets.

## Scope and continuation

The new all-mode correction is explicit: the term \(s\lambda=X-\Phi\) accounts for the omitted constant ghost, while \(E_z\) in \(\delta\) supplies every derivative contribution to the original transverse Euler operator. The full identities imply exact chain splittings of both the actual cokernel and the original invariant complex. They preserve every scalar torsion and derived specialization term.

The one-unit shifted pair in (16) or (17) is not a same-charge cancellation. The same-charge pair in (20) has zero Euler, but its quotient (21) remains. Fixed-degree scalar support by itself does not bound the number, parity, or signed growth of the quotient's generators.

Equations (18)–(19) are a complete finite scalar recurrence, with the signed prefix represented by an actual cohomology complex. They do not convert a three-charge amplitude or a scalar-boundary rate into the missing fourth-charge asymptotic. No improved full upper ceiling, new original equality region, native signed rate, or interior counterexample is claimed.

## Source boundary

* [collision-parity-module.md](../work/collision-parity-module.md) supplies the full generating-field normalization and the earlier unweighted contractions. Its older parity construction is not rerun.
* [signed-cohomology-complex.md](../work/signed-cohomology-complex.md) supplies the relative constant-ghost condition, original four-charge completion, and equality of the full Euler series with the specified index.
* [gauss-law-correction-entropy.md](../work/gauss-law-correction-entropy.md) supplies the actual one-operator cokernel and its zero-error relation to the index.
* [gauss-law-degree-localization.md](../work/gauss-law-degree-localization.md), equations (7)–(8), records the Kostant separation input used only for termwise scalar flatness in (20)–(22).
* [macroscopic-torsion-asymptotic.md](../work/macroscopic-torsion-asymptotic.md), equations (2)–(10), supplies the inherited strict-core coefficient input and bounded-analytic-insertion theorem. Equations (24)–(27) apply that unchanged theorem to the two actual new relative fibers.
* The full \(s,\delta\) identities, original transverse Euler calculation, actual chain projectors, finite scalar recurrence, and same-charge quotient are derived here.
