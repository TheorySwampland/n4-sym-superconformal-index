# Complete quarter-contact hierarchy with a defect bound

Date: 2026-10-28. Tenth analytic batch. Status: exact grouped hierarchy through all integer ranks, with an evaluated near-quartet contribution and full original coefficient transfer. The complementary large-defect current remains unevaluated. The full entry and ninth continuation were reread. No numerical search or independent review was performed. A small exact scalar check of the new matching normalization is recorded below.

The two contact moves can be completed without dropping their partial matchings or deformed bulk. Every resulting term is a mixed Cauchy determinant with string lengths at most four and three explicit center radii. The complete hierarchy has at most \((N+1)^4\) grouped terms. Its unmatched-color count is exactly

\[
R=N-4k_4.
\tag{1}
\]

After the entire physical source is integrated, the family with \(R\le\rho N+o(N)\) has raw upper pressure at most \(16\rho^2/3\), for every bounded original radial Gaussian mask. In particular,

\[
\boxed{R\le N/18
\quad\Longrightarrow\quad
\text{raw upper pressure}\le4/243<12/625.}
\tag{2}
\]

This includes all integer ranks and enlarges the previously evaluated perfect-quartet component. No hard gauge-moment mask is transported.

## Original current

Retain the original variables and complete source:

\[
x=r e^{i(\pi/2+\eta)},\qquad
r=e^{-\delta},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{3}
\]

Eventually take \(\delta=\delta_N=1/\log(N+e)\). At fixed original Gaussian fields,

\[
w(z)=\exp\left[
\sum_{m\ge1}\sqrt{h_m/m}
\left((1-x^m)Z_mz^m+\overline{Z_m}z^{-m}\right)
\right],
\qquad
w_L(z)=\prod_{j=0}^{L-1}w(x^jz).
\tag{4}
\]

Let \(\chi\) be any measurable function of the original Gaussian radii with \(|\chi|\le1\). It can depend on rank and the external fugacities. The original annulus
\(N/200<W_0<10N\), with
\(W_0=\sum_m\sqrt{|h_m|/m}|Z_m|\), is allowed.

For a list of lengths \(\boldsymbol L\) and heights \(\boldsymbol h\), with
\(\sum_aL_a=N\), define the assigned current

\[
\begin{aligned}
\mathcal F_N(\boldsymbol L,\boldsymbol h;\chi)
={}&\frac{(1-x)e^{-G}x^{-E_N}}{N!}\\
&\times
\int_{\prod_a|z_a|=r^{h_a}}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]
\mathbb E\left[\chi\prod_aw_{L_a}(z_a)\right]
\prod_a\frac{dz_a}{2\pi iz_a},
\end{aligned}
\tag{5}
\]
\[
E_N=N(N-1)/2.
\]

The list can be ordered in any fixed way. Simultaneous relabeling of rows, columns, source factors, and contour variables leaves (5) unchanged. There is no extra factorial for the number of centers: the original \(N!\) remains in (5).

For \(N\) singleton lengths at height zero, (5) is exactly the original masked \(SU(N)\) index. The unique singlet subtraction is \((1-x)e^{-G}\), throughout the hierarchy.

## Single grouped matching wall

Suppose a block of centers of a common length \(B\) moves inward. A stationary row \(a\), of length \(A\) and height \(h_a\), has a scalar pole when a moving column reaches height \(h_a+A\). At that wall, its Cauchy entry has the normalized boundary-value jump imposing

\[
z_b=x^A z_a.
\tag{6}
\]

The logarithmic residue is one. The determinant expansion chooses disjoint stationary rows and moving columns. If \(p\) stationary rows and \(q\) moving columns meet this wall, its \(j\)-matching multiplicity is

\[
C(p,q,j)=\binom pj\binom qj j!,
\qquad 0\le j\le\min(p,q).
\tag{7}
\]

A matching contracts the row/column pair exactly:

* Row \(a\) and column \(b\) are removed.
* The former row \(b\), evaluated at (6), becomes the row of length \(A+B\) rooted at \(z_a\).
* The source factors concatenate:
  \(w_A(z_a)w_B(x^Az_a)=w_{A+B}(z_a)\).
* Each contraction changes the determinant orientation by a factor \(-1\).

The last statement follows equally by contracting the directed edge in each determinant permutation cycle: deleting one vertex reverses its permutation sign. After relabeling the remaining roots, all matchings of the same size give the same mixed current. Thus the coefficient is \((-1)^jC(p,q,j)\).

The unmatched moving contours are assigned the post-wall boundary value, then continued inward to the next specified wall. This prescription groups every partial matching and fixes its side of each scalar pole. It is not an integral of an isolated divergent residue.

One can prove the identity with a finite source cutoff by subtracting the two Fourier expansions of the crossing Cauchy block. The difference is the periodic delta kernel. Determinant multilinearity uses distinct rows and columns, so every chosen matching is a well-defined product of independent contact constraints. Contracting them leaves the same row-length Cauchy kernel. Its remaining post-wall entries are kept together and continued in their specified chamber. This also supplies the confluent continuation when contact locations coincide.

The perfect-matching instance is the jump used in [signed-joint-contact.md](signed-joint-contact.md). Here all values of \(j\), including zero, are retained.

## First move

Split the original singleton labels into blocks of sizes

\[
a=\lceil N/2\rceil,\qquad b=\lfloor N/2\rfloor.
\tag{8}
\]

Keep the first block at height zero and move the second to height \(3/2\), meaning radius \(r^{3/2}\). It crosses only the wall at height one.

Let \(m\) be the number of matches there. Its coefficient is
\((-1)^mC(a,b,m)\), and the resulting centers are

\[
s_0=a-m\quad\text{singletons at height }0,
\]
\[
s_1=b-m\quad\text{singletons at height }3/2,
\qquad
m\quad\text{pairs at height }0.
\tag{9}
\]

No additional pole is crossed between heights one and \(3/2\): newly formed pair rows have their next inward pole at height two. This first step already includes its separated bulk, corresponding to \(m=0\).

## Second move and every crossed wall

For each \(m\)-term, split its pair centers into

\[
u=\lceil m/2\rceil,\qquad v=\lfloor m/2\rfloor.
\tag{10}
\]

Keep the \(u\) centers stationary and move the \(v\) pair centers from height zero to height \(11/4\). This is a chosen split of identical pair centers, so no extra split multiplicity is introduced.

There are exactly three walls.

| Moving height | Eligible stationary row | Result of a match |
| --- | --- | --- |
| \(1\) | Singleton at height \(0\) | Triple at height \(0\) |
| \(2\) | Pair at height \(0\) | Quartet at height \(0\) |
| \(5/2\) | Singleton at height \(3/2\) | Triple at height \(3/2\) |

Let the matching counts be \(j_1,j_2,j_3\), respectively. Their allowed ranges are

\[
0\le j_1\le\min(s_0,v),\qquad
0\le j_2\le\min(u,v-j_1),
\]
\[
0\le j_3\le\min(s_1,v-j_1-j_2).
\tag{11}
\]

A new triple at height zero has its next pole at height three, beyond the endpoint \(11/4\). A new quartet has its next pole at four. A new triple at height \(3/2\) has its next pole at \(9/2\). Thus none can be consumed by another crossing in this move.

There is also no reverse crossing from a moving row to a stationary column. Every moving row has length two, while every stationary column has height at most \(3/2\); the equation \(h_{\rm stationary}=h_{\rm moving}+2\) cannot hold. Ratios between moving centers are unchanged. These observations exhaust the scalar walls, rather than merely listing a preferred set of contacts.

The full physical source remains analytic throughout the motion. All actual string alphabets stay in a bounded logarithmic gauge strip; the conservative bound \(h+j\le23/4\) is sufficient. For \(\delta\le1/100\) and \(t\le1/4\), the complete Gaussian source is absolutely integrable at each fixed rank on this strip. Hence no regular-source pole is crossed. Finite-mode contour identities pass to the full source by the complete bound cited below.

## Exact four-integer hierarchy

Write \(\mathfrak h=(m,j_1,j_2,j_3)\) for an allowed history. Its final center multiplicities are

| Length and height | Multiplicity |
| --- | --- |
| \(1,0\) | \(a-m-j_1\) |
| \(1,3/2\) | \(b-m-j_3\) |
| \(2,0\) | \(u-j_2\) |
| \(2,11/4\) | \(v-j_1-j_2-j_3\) |
| \(3,0\) | \(j_1\) |
| \(3,3/2\) | \(j_3\) |
| \(4,0\) | \(j_2\) |

Denote the corresponding current (5) by \(\mathcal F_{\mathfrak h,N}[\chi]\). Its exact integer coefficient is

\[
\boxed{
\begin{aligned}
c_{\mathfrak h}
={}&(-1)^{m+j_1+j_2+j_3}
C(a,b,m)\,
C(a-m,v,j_1)\\
&\times C(u,v-j_1,j_2)\,
C(b-m,v-j_1-j_2,j_3).
\end{aligned}
}
\tag{12}
\]

The complete contour identity is

\[
\boxed{
I_N[\chi]
=\sum_{\mathfrak h}c_{\mathfrak h}
\mathcal F_{\mathfrak h,N}[\chi].
}
\tag{13}
\]

All separated bulk terms, partial matchings, and complete contacts are included. The number of centers is
\(N-m-j_1-j_2-j_3\); their total original color length is still \(N\). The defect count is

\[
\boxed{R_{\mathfrak h}=N-4j_2.}
\tag{14}
\]

For \(N=4K\), the history
\((m,j_1,j_2,j_3)=(2K,0,K,0)\)
has coefficient \((-1)^K(2K)!K!\). It is exactly the perfect-quartet component of the preceding batch. Equation (13) supplies its previously unevaluated complementary matching hierarchy explicitly, now for every integer rank.

No extra \(x\)-dependent contraction factor appears: every logarithmic Cauchy residue in (6) is one. The original global power \(x^{-E_N}\), Weyl normalization, and single \(SU(N)\) factor remain those of (5).

There are at most \((N+1)^4\) grouped histories. Since
\(C(p,q,j)\le N^{2j}\le N^{2N}\),
their coefficient variation obeys the explicit subquadratic estimate

\[
\boxed{
\sum_{\mathfrak h}|c_{\mathfrak h}|
\le(N+1)^4N^{8N}.
}
\tag{15}
\]

This grouping is performed before any pressure bound.

As a normalization check, the source-free constant terms at \(N=2,\ldots,6\) and \(x=1/2\) were evaluated with rational arithmetic by summing the determinant permutation cycles on their actual radial chambers. Each grouped sum equals \(N!x^{E_N}/(x;x)_N\). This finite check is not an input to the wall-crossing proof.

## Actual center contours and scalar bound

Every final length/height pair is listed in the table above. For every row and column,

\[
e_{ab}=L_a+h_a-h_b
\]

is nonzero and satisfies \(|e_{ab}|\ge1/4\). Hence the actual rational Cauchy entry has

\[
\left|\frac1{1-x^{L_a}z_a/z_b}\right|
\le\frac8\delta,
\qquad \delta\le1/100.
\tag{16}
\]

This includes entries with negative radial exponent. They are kept on their actual exterior side; no positive Hardy expansion or interior rank operator is assumed for them.

If the history has \(J\le N\) centers, Hadamard's inequality gives

\[
|\det K^{\mathfrak h}|
\le(8\sqrt J/\delta)^J
\le(8\sqrt N/\delta)^N.
\tag{17}
\]

Thus all scalar determinants and the full matching multiplicity have subquadratic logarithmic cost at \(\delta_N=1/\log(N+e)\). The only quadratic scalar prefactor is \(r_N^{-E_N}\), whose normalized cost is at most \(\delta_N/2\to0\).

## Evaluated complete source

The companion [quarter-contact-source.md](quarter-contact-source.md) evaluates the complete physical source on precisely these mixed currents. Its proof first integrates every original Gaussian angle, retaining the exact product \(P_m^+P_m^-\), then bounds the resulting complete Bessel product. In particular, it does not assume
\(P_m^-=\overline{P_m^+}\) on the nonunit center circles.

For every history, every allowed center phase, and every bounded original radial mask, it proves

\[
\left|
\mathbb E\left[\chi\prod_aw_{L_a}(z_a)\right]
\right|
\le
\exp\left[\frac{16}{3}R_{\mathfrak h}^2
+60\delta N^2\right].
\tag{18}
\]

All Gaussian and regular-source modes are retained. The mechanism distinguishes the resonant and nonresonant modes: quartet alphabets cancel to \(O(m\delta)\) when \(4\nmid m\), while the complete factor \(1-x^m\) is \(O(m\delta)\) when \(4\mid m\). Only the nonquartet color count enters the leading quadratic term.

Combining (15), (17), (18), and the original normalization in (5) proves the near-quartet theorem. For any selected family of histories with
\(R_{\mathfrak h}\le\rho N+o(N)\) uniformly,

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(
1+\sup_X\left|
\sum_{\mathfrak h\ {\rm selected}}
c_{\mathfrak h}\mathcal F_{\mathfrak h,N}[\chi]
\right|
\right)
\le\frac{16}{3}\rho^2.
}
\tag{19}
\]

The supremum is over all original transverse phases and the quarter-root arc in (3). There is no rank divisibility assumption. The statement also covers \(\rho=0\), including any uniformly sublinear defect count.

## Exact large-defect remainder

Define complete sums, with their original signs, by

\[
\mathcal Q_N^{\le\rho}[\chi]
=\sum_{R_{\mathfrak h}\le\rho N}
c_{\mathfrak h}\mathcal F_{\mathfrak h,N}[\chi],
\]
\[
\mathcal Q_N^{>\rho}[\chi]
=\sum_{R_{\mathfrak h}>\rho N}
c_{\mathfrak h}\mathcal F_{\mathfrak h,N}[\chi].
\tag{20}
\]

Equation (13) gives the exact identity

\[
\boxed{
I_N[\chi]
=\mathcal Q_N^{\le\rho}[\chi]
+\mathcal Q_N^{>\rho}[\chi].
}
\tag{21}
\]

Thus every term in the retained complement has more than \(\rho N\) colors outside quartets. There are no unlisted bulk or contact caps outside (20). The remaining problem is the signed value of that explicit high-defect sum, not its incidence or source completion.

At \(\rho=1/18\), (19) gives \(4/243\). Both the full mask and the original retained Gaussian annulus are covered. The negative-quarter-root arc is covered directly by replacing \(i\) with \(-i\): the four root phases still cancel, all radial walls and determinant clearances are unchanged, and the complete absolute source bounds are identical. This argument does not require a complex radial mask to commute with conjugation.

## Original four-charge consequence

At \(t=1/4\), take the small-charge target

\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\]

Integrate \(\mathcal Q_N^{\le1/18}[\chi]\) on the original four-dimensional Cauchy torus with the scalar angle restricted to the quarter-root arc. The uniform current bound gives, for every original lattice charge,

\[
|q_N^\le(a)|
\le
\exp\left[
N^2\left(\frac4{243}+o(1)\right)
+\delta_Na_1+\log4\,(a_2+a_3+a_4)
\right].
\tag{22}
\]

The complete original local error therefore lies below gravity by more than

\[
\boxed{\frac{27}{1000}-\frac4{243}
=\frac{2561}{243000}>0.}
\tag{23}
\]

This uses the fixed gravitational allowance from [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md), without assuming any index asymptotic.

The companion proves full-lattice square completion of (22). Its entire four-charge Gaussian error remains below gravity by more than \(1/250\) for every localization strength \(\kappa\ge256\). Negative charges introduced by the phase restriction are included; no truncated charge tail is assumed.

Since \(4/243<12/625\), this whole near-quartet family fits within the previously retained raw error allowance. On the quarter-root arc, the original radial annulus can consequently be replaced by the explicit sum \(\mathcal Q_N^{>1/18}\), while keeping the earlier error cap and its local and Gaussian gaps.

The hard original gauge-moment mask is not inserted into (13) or transported through any residue. Its previously controlled original-cycle contribution must remain a separate error. External phase restrictions and the original radial Gaussian mask do remain compatible with every identity above.

## Remaining signed estimate

The perfect quartet component has been enlarged to the entire grouped hierarchy with a small defect fraction, at all integer ranks. The bound tends quadratically to zero as that fraction decreases. Every remaining contact, source interaction, scalar denominator, and Gaussian tail is explicit in the large-defect current (20).

That signed current has not been evaluated below the gravitational allowance. Equation (19) at a larger defect fraction is not small enough to prove the full pressure test. No new full-index equality region or entropy counterexample is claimed.
