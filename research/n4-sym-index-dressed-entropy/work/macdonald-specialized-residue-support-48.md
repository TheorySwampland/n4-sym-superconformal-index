# Canonical-block support of the specialized source current

Date: 2026-10-27. Batch 48, starting from `410cdb5`. The actual specialized source residue on \(qt^\ell=1\), with \(\ell>N/2\) and \(u=p^2\), annihilates every finite gauge insertion that vanishes on the canonical \(\ell\)-block variety. This is an identity of the completed signed current. It follows by continuing the generic-\(u\) restriction identity through a jointly regular residue germ after the only extra merging divisor has been removed.

Consequently, completed mixed-theta contributions away from that variety cancel, including primitive mixed circuits with two interior first-scalar paths and otherwise generic spectators. Contacts lying on the canonical-block variety remain possible. The result does not identify their residual functional with an ordinary block average or a lower-rank physical current.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the generic completed [partial-cycle telescope](macdonald-long-source-rank-reduction-45.md), the whole-current [mixed-divisor removal](macdonald-thermal-analytic-source-completion-46.md), and the exact [backward-circuit winding theorem](macdonald-backward-circuit-winding-48.md). No earlier calculation is rerun, no numerical computation is used, and no subagent is activated.

## Full restriction and its ideal

Keep generic nonzero \(p,t\), with \(0<|p|<1\), and set

\[
S=1-qt^\ell,\qquad
r=N-\ell<\ell,\qquad
u_0=p^2,\qquad
z=\frac{pq}{tu}.
\tag{1}
\]

All arguments are made at generic points of this source divisor, away from additional scalar or abelian divisors. The insertion is any finite symmetric common-rotation-invariant Laurent polynomial \(F_N(Z)\), with coefficients holomorphic in the local parameters.

Let \(\mathscr A_N\) be this gauge algebra and define the full canonical restriction

\[
\boxed{
\operatorname{Res}_\ell F_N(x,Y)
=F_N(x,xt,\ldots,xt^{\ell-1},Y_1,\ldots,Y_r).
}
\tag{2}
\]

The block anchor \(x\) is retained. In particular, (2) is not its ordinary constant term in \(x\). Let \(V_\ell\) be the union of labeled configurations containing such a block, or its image in the symmetric gauge quotient, and put

\[
\mathscr J_\ell
=\ker\operatorname{Res}_\ell
=\{F_N\in\mathscr A_N:F_N|_{V_\ell}=0\}.
\tag{3}
\]

Symmetry makes the choice of block labels immaterial. This is the complete vanishing ideal for the restriction, not a power of that ideal.

For generic \(u\) near \(u_0\), the completed simple source residue has the form

\[
R_u[F_N]
:=\left.S\,\mathcal I_N^U[F_N]\right|_{S=0}
=\mathcal T_u[\operatorname{Res}_\ell F_N],
\tag{4}
\]

where \(\mathcal T_u\) includes the block scalar, the full cross potential, and the physically transported relative spectator current. Its precise value is not needed below. Equation (4), as a completed generic residue identity, immediately gives

\[
R_u[F_N]=0\qquad(F_N\in\mathscr J_\ell).
\tag{5}
\]

Because the cross potential depends on the anchor relative to the spectators, (4) does not generally factor through \(\operatorname{CT}_x\operatorname{Res}_\ell F_N\).

## Joint residue germ at the terminating slice

A critical scalar cycle with color counts \(L,B,c\) and nome budgets \(J,K\ge0\) has equation

\[
t^{L-c}u^{B-c}p^{J+c}q^{K+c}=1,
\qquad L+B+c\le N.
\tag{6}
\]

On \(u=p^2\), \(q=t^{-\ell}\), generic independent \(p,t\) give

\[
L=(\ell+1)c+\ell K,
\qquad J+2B=c.
\tag{7}
\]

Since \(\ell>N/2\), besides the original pure \(\ell\)-cycle the only extra nonempty type is \(c=1\), \(K=B=0\), \(J=1\), \(L=\ell+1\). Its generic divisor is

\[
C=1-pt^{\ell+1}z
=1-\frac{p^2}{u}(1-S).
\tag{8}
\]

The thermal analytic theorem removes the entire divisor (8) in the actual assembled current, for every finite insertion. It includes all shared-vertex unions and confluent flags. Equation (7) excludes any other distinct generic divisor merging into \(S=0\) at \(u=u_0\).

Write \(\delta=u/p^2-1\). In a sufficiently small generic neighborhood of \((S,\delta)=(0,0)\), the complete current therefore has only the source divisor \(S=0\) as a possible pole. Its generic order is one. It follows that

\[
\boxed{
\mathcal G_F(S,\delta)
:=S\,\mathcal I_N^U[F_N](S,\delta)
\text{ is jointly holomorphic near }(0,0).
}
\tag{9}
\]

Indeed, the pole order along the irreducible divisor cannot increase only at a codimension-two point once there is no second polar divisor; the remaining possible codimension-two singularity of \(\mathcal G_F\) is removable. This applies to each finite insertion separately and asserts no rank-uniform bound.

Thus the actual specialized residue is the regular value

\[
R_0[F_N]
:=\left.S\,\mathcal I_N^U[F_N]\right|_{S=0,u=p^2}
=\mathcal G_F(0,0).
\tag{10}
\]

This commutes specialization and source residue for the assembled current. It does not commute specialization with a pointwise simplification inside \(\mathcal T_u\). A finite relative-contact contribution to (10) is still compatible with (9).

## Actual annihilator identity

For \(F_N\in\mathscr J_\ell\), equation (5) says that the holomorphic function \(\mathcal G_F(0,\delta)\) vanishes at generic nonzero \(\delta\). Its value at zero also vanishes. Hence

\[
\boxed{
R_0[\mathscr J_\ell]=0.
}
\tag{11}
\]

Equivalently, the actual specialized residue descends to the restricted gauge algebra

\[
\boxed{
R_0:\mathscr A_N/\mathscr J_\ell\longrightarrow
\text{meromorphic parameter germs}.
}
\tag{12}
\]

This is a signed current statement. If the algebra acts on the current by
\((aR_0)[F]=R_0[aF]\), then \(\mathscr J_\ell R_0=0\), because \(\mathscr J_\ell\) is an ideal. Localizing this current module at any point outside \(V_\ell\) gives zero: some element of \(\mathscr J_\ell\) is invertible there and annihilates the current. This is the precise sense in which its completed algebraic support is contained in \(V_\ell\).

The statement applies to the full ideal, so an independent transverse derivative current violating (11) cannot survive assembly. It does not exclude distributions in the anchor or spectator directions within \(V_\ell\), nor contacts supported on its self-intersections.

For either unchanged original filter \(F_N^{\mathrm{orig}}\), the filtered current

\[
R_0^{\mathrm{orig}}[G]
=R_0[F_N^{\mathrm{orig}}G]
\]

has the same annihilator. No bound on the finite degree is used, so the original quadratic binomial degree and every finite mark remain literal.

## Primitive mixed circuit and its support

The physical denominator products have four oriented colors

\[
A=tq^n,\quad \overline A=q^{n+1}/t,\quad
B=ptq^n,\quad \overline B=q^{n+1}/(pt),
\qquad n\ge0.
\tag{13}
\]

For a primitive source-critical circuit on (1) using fewer than \(2\ell\) vertices, the actual winding is one. First-nome balance forces equal numbers of \(B\) and \(\overline B\), while every reversed edge consumes at least one unit of winding. The [winding theorem](macdonald-backward-circuit-winding-48.md) consequently identifies the genuine second-layer mixed type as exactly \(\ell\) forward \(A\) edges, one \(B\), and one \(\overline B\), with no additional nome shifts.

Contract its two forward \(A\) paths. Write their edge lengths as \(a,b\ge0\), with \(a+b=\ell\). Up to a common anchor and relabeling, the resulting actual coordinates are

\[
X_i=xt^i\quad(0\le i\le a),
\qquad
Y_j=pxt^{a+1+j}\quad(0\le j\le b).
\tag{14}
\]

The forward \(B\) joins \(X_a\) to \(Y_0\); the backward \(\overline B\) joins \(Y_b\) to \(X_0\), because \(qt^\ell=1\). The component uses \(\ell+2\) vertices. Formula (14) retains the physical orientation of the backward pole rather than replacing it by a positive first-nome edge.

At generic \(p,t\), a canonical \(\ell\)-string cannot move from the first path in (14) to the second: their first-nome powers differ. With all remaining spectator coordinates generic, (14) therefore contains a canonical block precisely when one of the two paths already has at least \(\ell\) vertices. Since their lengths are \(a+1\) and \(b+1\), this is equivalent to

\[
\boxed{\min(a,b)\le1.}
\tag{15}
\]

For every interior split

\[
2\le a,b\le\ell-2,
\tag{16}
\]

the generic mixed configuration is outside \(V_\ell\). Equation (11) consequently forces cancellation of the completed source current there. This conclusion is global in the signed current: it is not inferred from an isolated residue or a positive power count.

The boundary splits \((0,\ell),(1,\ell-1)\) and their reversals already contain a canonical block and two additional vertices. Their completed contribution is not killed by (11). An interior split can also meet \(V_\ell\) on a nongeneric locus where the remaining spectators extend one of its paths or where several critical components overlap. Those attached and overlapping contacts remain within the allowed support.

## Quotient and remaining current

At generic points under discussion, the complete physical abelian factor is a nonzero unit. Thus

\[
\mathcal I_N^{SU}[F_N]
=\mathcal I_N^U[F_N]/\mathcal I_1^U,
\qquad
R_0^{SU}[\mathscr J_\ell]=0.
\tag{17}
\]

The whole abelian quotient is retained when taking normal coefficients or source windows. Its value at one exterior pole is not substituted for the full factor.

Equations (11)–(16) give actual source-current cancellation and a narrower location for any mixed correction. They do not prove that the surviving functional on \(V_\ell\) is the ordinary anchor average followed by a rank-\(r\) physical current. The finite correction \(R_0-\widetilde R\), if nonzero, can still live on anchor-spectator contact loci inside \(V_\ell\). No actual lower-rank identity, normal-order improvement, or norm estimate for that residual functional follows from support alone. The separate confluence of the pure companion source families is unchanged.

The next substantive lemma is an identity of the actual signed current after contracting a forward \(A\)-forest: every complete backward residue, including attached and overlapping \(B/\overline B\) contacts on \(V_\ell\), must be included before comparison with the residual physical rank-\(r\) current. The exact two-path telescope supplies local algebra for such a contraction, but does not yet identify that inherited integration class. Neither compactness by itself nor the already established four-variable local vanishing statement replaces this signed forest-current identity.
