# Exact first-marked Ward factorization

Date: 2026-10-25. Batch 39, starting from baseline 87fecb8. The difference-of-powers formula proposed in batch 38 is proved at every even rank, and the proof extends to every integer antipodal depth. An exact thermal residue identity removes the shifted-contact contour **before** the antipodal limit. The remaining insertion is a product of bounded row factors at a generic source value, so the existing complete paired-row factorization applies without dropping confluent derivatives or subleading partition terms.

The resulting normalized first-marked current obeys the desired two-state recurrence. Its depth-one support thickens by \(m-1\) degrees on each side of the one-flavor band at rank \(N=2m\). The formula concerns the complete unfiltered highest coefficient. It does not yet bound the prescribed quadratic-degree filters, the macroscopic transverse series, or all lower scalar Laurent coefficients.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the complete [one-box rational current](macdonald-first-marked-trace-38.md), the [paired-row aggregate factorization](macdonald-antipodal-aggregate-factorization-34.md), and the [universal insertion theorem](macdonald-universal-insertion-denominator-34.md). The exact identity and its factorization below are new deductions and await independent review. A [finite symbolic check](macdonald-first-marked-ward-check-39.py) and its [output](macdonald-first-marked-ward-check-39.json) test the new Ward identity and the depth-one block identity.

## Complete one-box moment

Use Macdonald parameters \((p,t)\), the scalar source \(u\), and partitions \(\nu\) with at most \(N\) rows, including zero rows. Set

\[
x_i=p^{\nu_i}t^{N-i},\qquad
Q_\nu(z)=\prod_{i=1}^N(z-x_i),
\]

\[
G_\nu(z)=
\frac{Q_\nu(tz)Q_\nu(pz/t)}
{Q_\nu(z)Q_\nu(pz)},\qquad
F_\nu(z)=\frac{G_\nu(z)}z.
\tag{1}
\]

The complete face weight and stable one-mode metric are

\[
\begin{aligned}
R_{N,\nu}
&=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\nu_i}}
{(pt^{N-i};p)_{\nu_i}},\\
H_N
&=\frac{(p;p)_\infty}{(t;t)_N(pt^N;p)_\infty},
\qquad
\chi_1=\frac{1-p}{1-t}.
\end{aligned}
\tag{2}
\]

Let \(\mathcal L_{N,(1)}\) denote the original face moment with \(X_1=p_1(Z)p_1(Z^{-1})\) inserted. The completed one-box formula is

\[
\mathcal L_{N,(1)}
=H_N\sum_{\ell(\nu)\le N}u^{|\nu|}R_{N,\nu}W_N(\nu),
\]

\[
W_N(\nu)=
\sum_{j=1}^N\prod_{\ell\ne j}
\frac{(1-tx_j/x_\ell)(1-(p/t)x_j/x_\ell)}
{(1-x_j/x_\ell)(1-px_j/x_\ell)}.
\tag{3}
\]

For generic parameters,

\[
W_N(\nu)
=c(p,t)\sum_{z=x_i}\operatorname{Res}F_\nu(z)\,dz,
\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\tag{4}
\]

Forbidden additions have zero residue in (4). The sum, not an individual Pieri factor, is the physical insertion. Equations (1)–(4) are the exact identities established in the batch-38 note.

## Thermal pairing of the two root sets

Define

\[
A=1-u,\qquad B=p-ut,\qquad
z_*=\frac AB,\qquad
K(z)=\frac{1-pz}{A-Bz}.
\tag{5}
\]

Consider an allowed edge \(\kappa=\nu+e_i\), and write \(x=x_i(\nu)\). Only one content changes:

\[
x_i(\kappa)=px,\qquad
\frac{R_{N,\kappa}}{R_{N,\nu}}
=\frac{1-tx}{1-px}.
\tag{6}
\]

The root \(z=x\) belongs to \(Q_\nu(z)\) and to \(Q_\kappa(pz)\). Direct substitution of

\[
Q_\kappa(w)=Q_\nu(w)\frac{w-px}{w-x}
\]

into (1) gives the exact opposite-residue identity

\[
\boxed{
\operatorname{Res}_{z=x}F_\kappa(z)\,dz
=-\operatorname{Res}_{z=x}F_\nu(z)\,dz.
}
\tag{7}
\]

This calculation is made at generic simple roots; it is a rational identity and hence determines the confluent continuation as well.

Put \(w_\nu=u^{|\nu|}R_{N,\nu}\). The two weighted residues with the multiplier \(K\) combine to

\[
\begin{aligned}
&w_\nu K(x)\operatorname{Res}_{x}F_\nu
+w_\kappa K(x)\operatorname{Res}_{x}F_\kappa\\
&\qquad
=w_\nu K(x)
\left(1-u\frac{1-tx}{1-px}\right)
\operatorname{Res}_{x}F_\nu
=w_\nu\operatorname{Res}_{x}F_\nu,
\end{aligned}
\tag{8}
\]

because the bracket is exactly \((A-Bx)/(1-px)\). Thus the complete thermal sum converts the residues of **both** root sets of \(F_\nu K\) into the original one-box current.

The boundary terms are explicit:

* If a removal in row \(i<N\) is forbidden because \(\nu_i=\nu_{i+1}\), then at the candidate \(Q_\nu(pz)\) pole \(z=x_i/p\), the numerator \(Q_\nu(pz/t)\) vanishes since \(x_{i+1}=x_i/t\).
* For the unmatched bottom zero row, \(x_N=1\), and its \(Q_\nu(pz)\) pole is \(z=1/p\). The numerator of \(K\) cancels that pole.
* If an addition is forbidden because \(\nu_{i-1}=\nu_i\), then \(Q_\nu(tz)\) cancels the corresponding \(Q_\nu(z)\) pole.

No boundary edge is discarded.

To avoid an infinite contour argument, truncate the partition sum at \(|\nu|\le M\). Pair every internal edge using (8), and apply the ordinary rational residue theorem to the finite sum. At an unpaired top edge with \(|\nu|=M\), the difference between \(K(x)\) and one is \(O(u)\), so the resulting error is \(O(u^{M+1})\). For generic \(p,t\), the \(Q_\nu(z)\) roots never equal \(1/p\), so this expansion is legitimate. The exceptional bottom \(Q_\nu(pz)\) pole has already been canceled exactly. Taking \(M\to\infty\) coefficientwise proves the thermal identity below.

## Exact Ward identity

The remaining poles of \(K(z)F_\nu(z)\) are zero, \(z_*\), and infinity. Since \(G_\nu(0)=G_\nu(\infty)=1\), their residues are

\[
\operatorname{Res}_{0}KF_\nu=\frac1A,\qquad
\operatorname{Res}_{\infty}KF_\nu=-\frac pB,\qquad
\operatorname{Res}_{z_*}KF_\nu=
\frac{u(t-p)}{AB}G_\nu(z_*).
\tag{9}
\]

Hence the sum of its content-root residues is

\[
\frac{u(t-p)}{AB}\bigl(1-G_\nu(z_*)\bigr).
\tag{10}
\]

Using \(c(p,t)(t-p)=-t\chi_1\) in (4), (8), and (10) gives

\[
\boxed{
\frac{\mathcal L_{N,(1)}(t,u;p)}{\chi_1}
=
\frac{ut}{(1-u)(p-ut)}
H_N(t;p)\sum_{\ell(\nu)\le N}
u^{|\nu|}R_{N,\nu}(t;p)
\bigl(G_\nu(z_*)-1\bigr).
}
\tag{11}
\]

Equation (11) is an identity of the complete original moment, first as a scalar-source series at generic inside parameters, then by meromorphic continuation. At \(u=0\), \(G_\nu(z_*)\) has at most a simple pole: generically only the bottom zero-row content can equal \(p z_*(0)=1\). The prefactor \(u\) therefore makes (11) coefficientwise meaningful. At each fixed scalar degree only finitely many partitions enter.

The identity is obtained before the antipodal limit. It retains the entire normal dependence of the moment, including the cancellations between subleading terms of different partitions. In particular it does not assert that the separate partition terms in (3) have the universal pole ceiling.

Combining it immediately with the physical first-transverse insertion gives the compact exact formula

\[
\boxed{
[z]I_N^U(t,u,z;p)
=\frac{ut}{p}H_N(t;p)
\sum_{\ell(\nu)\le N}u^{|\nu|}R_{N,\nu}(t;p)
\bigl(G_\nu(z_*)-1\bigr).
}
\tag{11a}
\]

The factor \(ut/p\) is exact before the wall limit. This is the form to retain when extracting lower normal coefficients.

## Passage to the antipodal wall

Fix an integer \(a\ge1\), real \(0<p<1\), even rank \(N=2m\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
t=t_0(1-h)^{1/2}.
\tag{12}
\]

For a fixed generic \(u\) with \(0<|u|<1\), \(z_*(t_0,u)\) avoids the discrete sets of possible denominator contents

\[
p^n t_0^{N-i},
\qquad p^{n-1}t_0^{N-i},
\qquad n\ge0,\quad 1\le i\le N.
\tag{13}
\]

Such \(u\) form a nonempty open set. On a sufficiently small normal disk, the row factor

\[
g_z(x)=\frac{(tz-x)(pz/t-x)}{(z-x)(pz-x)}
\tag{14}
\]

is bounded uniformly over all allowed row lengths, at \(z=z_*(t,u)\). Indeed there are only finitely many potentially nearby contents in (13), while the large-row contents tend to zero and \(g_z(x)\to1\). The ordinary pole-cleared partition weights \(h^mH_NR_{N,\nu}\) are uniformly bounded in \(\nu\) on a fixed-rank disk by the existing aggregate argument. Multiplication by the bounded product \(\prod_i g_z(x_i)\) preserves its dominated convergence for \(|u|<1\).

It follows that the highest coefficient of the weighted sum in (11) can be taken term by term. Only the same maximal-pole partitions as in the unmarked face survive:

\[
\nu_{2r-1}=2a(m-r)+v_r,\qquad
\nu_{2r}=2a(m-r)+w_r,\qquad
0\le w_r\le v_r\le2a.
\tag{15}
\]

Their limiting contents are

\[
x_{2r-1}=-p^{v_r-a},\qquad x_{2r}=p^{w_r},
\tag{16}
\]

independently of the pair index. Thus the extra factor (14) is rowwise multiplicative and gives the same two-row weighted block in every pair.

Let \(R_a(u;p)=\lim_{h\to0}hI_2^U(t,u,0;p)\) be the established rank-two face polynomial. Let \(S_a(u;p)\) be the same six-term block at \(a=1\), or triangular \((2a+1)(2a+2)/2\)-term block at general \(a\), with the extra factor

\[
g_{z_*}(-p^{v-a})g_{z_*}(p^w)
\]

inserted at \(t=t_0\). The existing block telescope is unchanged outside these local factors. Therefore, writing \(L=2am(m-1)\),

\[
\boxed{
\begin{aligned}
\operatorname{Top}_{2m}I_{2m}^U(u,0;p)
&=\frac{u^L}{m!}R_a(u;p)^m,\\
\operatorname{Top}_{2m}\!\left(
H_{2m}\sum_\nu u^{|\nu|}R_{2m,\nu}G_\nu(z_*)
\right)
&=\frac{u^L}{m!}S_a(u;p)^m.
\end{aligned}
}
\tag{17}
\]

These identities first hold on the generic source set just described and then extend meromorphically. They do not move a limiting contact contour past a norm or drop its normal derivatives: that contour has already been eliminated by (11).

The same argument proves a useful multiplicative-insertion statement. If \(\phi(x)\) is holomorphic and bounded on the discrete limiting content set and its nearby tails, then inserting \(\prod_i\phi(x_i)\) replaces \(R_a^m\) by the \(m\)-th power of the rank-two block with \(\phi(-p^{v-a})\phi(p^w)\) inserted. In particular this applies to every fixed finite product of the rational factors \(g_{\zeta_\alpha}(x)\) at generic external parameters. For each rank the number of factors may be finite and rank-dependent; this statement by itself supplies no uniform norm in that number. Thus subsequent marked Ward identities may reuse the same completed scalar factorization.

## Difference of powers and the transfer recurrence

Let

\[
C_a(u;p)=[z]\mathcal T_2^U(u,z;p),
\qquad
M_a(u;p)=
\frac{C_a(u;p)}{(1-u)(1+u/p^{a+1})}.
\tag{18}
\]

The physical relation is \(q=tuz/p\). Its first transverse insertion is

\[
[z]I_N^U=
(1-u)(1-tu/p)\frac{\mathcal L_{N,(1)}}{\chi_1}.
\tag{19}
\]

At \(t=t_0\), multiplication of the scalar prefactor in (11) by that in (19) gives \(-u/p^{a+1}\). Applying (11) at rank two therefore identifies the weighted block exactly:

\[
\boxed{
S_a(u;p)=R_a(u;p)-\frac{p^{a+1}}u C_a(u;p).
}
\tag{20}
\]

No symbolic guess for the block is needed: (20) follows from the same exact Ward identity at \(N=2\).

Combining (17)–(20) proves, at every even rank and every depth,

\[
\boxed{
[z]\mathcal T_{2m}^U(u,z;p)
=
\frac{u^{2am(m-1)+1}}{p^{a+1}m!}
\left(R_a(u;p)^m-S_a(u;p)^m\right).
}
\tag{21}
\]

Equivalently, for the complete signed first-marked trace

\[
\mathcal M_{2m}^{(1)}
=\lim_{h\to0}\frac{h^m}{\chi_1}\mathcal L_{2m,(1)},
\]

\[
\boxed{
\mathcal M_{2m}^{(1)}(u;p)
=\frac{u^{2am(m-1)}}{m!}
M_a(u;p)\sum_{j=0}^{m-1}S_a(u;p)^jR_a(u;p)^{m-1-j}.
}
\tag{22}
\]

Define the normalized current

\[
\mathfrak M_m=m!u^{-2am(m-1)}\mathcal M_{2m}^{(1)}.
\]

Then the requested recurrence is a theorem:

\[
\boxed{
\mathfrak M_0=0,\qquad
\mathfrak M_1=M_a,\qquad
\mathfrak M_m=R_a\mathfrak M_{m-1}+M_aS_a^{m-1}.
}
\tag{23}
\]

The term \(S_a^{m-1}\) includes the entire thermal contact completion. The recurrence was derived from the complete moment, rather than by assuming a local independent marked-pair rule.

## Explicit depth one

At \(a=1\),

\[
R(u;p)=
\frac{(p-u)(p+u)(p^2u+2p^2-2u^2-u)}
{2(1-p^2)^2},
\]

\[
C(u;p)=
-\frac{p^2}{2(1-p^2)}
(1-u^2)(1-u^2/p^2)(1-u^2/p^4),
\]

\[
M(u;p)=
-\frac{p^2}{2(1-p^2)}
(1+u)(1-u^2/p^2)(1-u/p^2),
\qquad
S=R-\frac{p^2}{u}C.
\tag{24}
\]

Here \(R\) has degree four, \(M\) has nonzero constant and degree-four coefficients, and \(S\) has nonzero endpoint degrees \(-1\) and five. Formula (22) therefore proves that the first-marked polynomial has exact endpoint degrees

\[
\boxed{
2m(m-1)-(m-1)
\ \le \deg_u\mathcal M_{2m}^{(1)}
\le\
2m(m-1)+4m+(m-1).
}
\tag{25}
\]

The endpoint coefficients cannot cancel: in the sum in (22), each extreme comes uniquely from \(S^{m-1}M\). The interval in (25) describes the endpoints of support, not a claim that every intermediate coefficient is nonzero. In particular the finite zero tails observed in batch 38 are now proved for every even rank.

The same formula gives an immediate subquadratic joint coefficient bound for this complete highest first-marked trace in bounded original charge windows. After \(u=vp\), \(R\), \(M\), and \(S\) are fixed Laurent rational functions with finite first-nome denominators. Their coefficient norms at \(|v|=|p|=e^{-\beta/(N+1)}\) grow at most polynomially in \(N\); taking \(m=O(N)\) powers and removing bounded-window weights costs \(\exp[O(N\log N)]\). This agrees with the existing fixed-transverse-band estimate and now has an explicit closed expression. It does not extend that estimate to transverse degree proportional to \(N^2\).

## Scope of the current and the original group

Equation (11) is exact before scalar continuation and therefore retains all normal orders formally. The factorization (17) and formulas (21)–(25) identify only the **highest** antipodal coefficient. A uniform norm bound for every lower normal coefficient is not inferred by freezing \(t=t_0\) in (11).

The argument is unfiltered. The original central and diffuse filters retain their prescribed degree, normalization, and threshold. For a nonconstant filter, the one-box moment has additional complete matrix elements, and the simple edge ratio in (6) is not a scalar replacement for them. Thus no filtered theorem is claimed by applying (11) after pulling out the filter.

For the original \(SU(N)\) index, first use the complete identity \(I_N^{SU}=I_N^U/I_1^U\) in the defining chamber \(|t|,|u|,|z|,|p|,|tuz/p|<1\), or its positive physical grading. At first transverse order the scalar abelian source is equivalent to replacing \(X_1\) by \(X_1-1\). Consequently at a generic antipodal point,

\[
\boxed{
[z]\mathcal T_{2m}^{SU}
=
\frac{(1-u)(1+u/p^{a+1})}
{I_1^U(t_0,u,0;p)}
\left(
\mathcal M_{2m}^{(1)}
-\frac{u^{2am(m-1)}R_a^m}{m!\chi_1(t_0)}
\right).
}
\tag{26}
\]

This is the complete first-order abelian subtraction. It does not divide an isolated exterior component by an abelian value. Its Laurent coefficient interpretation uses the inherited joint chamber after \(u=p^av\); the full abelian factor must remain inside any extraction of lower scalar normal coefficients.

The all-rank identity closes the first-marked contact completion. The unrestricted physical source and the prescribed filtered entropy estimate remain separate open problems.

The companion [contact classification](macdonald-first-marked-contact-39.md) explains why taking the wall limit inside the original contact contour would have required additional work: only six centers can contribute at depth one, but an individual partition already has excess pole order and demands subleading normal jets. The thermal identity above sums those terms before the limit.
