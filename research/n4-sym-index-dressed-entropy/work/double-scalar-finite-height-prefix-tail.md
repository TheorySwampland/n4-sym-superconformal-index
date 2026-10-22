# Finite-height prefix and tail

Date: 2026-10-22. Stopping the simultaneous outward auxiliary sweep between depths two and three gives an exact decomposition of the complete attached Abel current. Its completed prefix is the unsigned thirteen-type Young family on four circles. Every nonempty residual tail has a depth-two prefix provider, and its first possible new pole lies at depth three in the central phase.

The identity retains the terminal spectator circle, the full source, and every residual Abel factor. It is not a bounded-height compression of the entire attached current and does not identify a phase-restricted residual sector with the unsigned prefix. The deduction awaits independent review.

The stopped-sweep argument is the finite-height version of [outward attached current](double-scalar-outward-current.md), equation (7). The prefix circles and their complete product geometry are [outgoing four-level completion](double-scalar-outgoing-four-level-completion.md). The common translation identity is [pure annular attached current](double-scalar-annular-current.md).

## Full current and stopping circle

Keep the original roots \(V=(v_1,\ldots,v_r)\) on the unit circle, with their original marks and outer operation unchanged. Put
\[
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad d\mu(z)=\frac{dz}{2\pi iz}.
\tag{1}
\]
For \(D\) auxiliary variables, use the same full density throughout:
\[
\Omega_D(U;V)=
\prod_{a<b}Q(u_a/u_b)
\prod_{a,i}Q(u_a/v_i)\,
F_N(V,U)\,d\mu(U).
\tag{2}
\]
Any additional retained variables and source parameters remain coupled in \(F_N\). The original-root kernel, Fourier character, coarea, scalar normalization, and abelian removal can remain outside (2).

Work first at generic equal-modulus exterior scalars,
\[
|t|=|u|=e^\delta,\qquad \delta>0.
\]
Write \(C_h\) for the positively oriented full circle of logarithmic radius \(h\), and choose
\[
b=C_{-\delta/2},\qquad S=C_{5\delta/2},
\tag{3}
\]
\[
\mathsf A_+=C_{33\delta/32}-C_{31\delta/32},
\qquad
\mathsf A_-=C_{9\delta/4}-C_{7\delta/4},
\qquad
\mathsf L=\mathsf A_++\mathsf A_-.
\tag{4}
\]
The source is holomorphic on the actual swept product domains, with an open margin.

Let \(C_1,\ldots,C_D\) be the inherited outer levels, with their usual scalar-separated ordering, and require
\[
\min_i\log|C_i|>\frac{7\delta}{2}
\tag{5}
\]
with a strict margin. Thus every inverse image of an outer-circle spectator lies above \(S\). If needed, the original outer levels can first be shifted outward together while preserving their gaps, before any prefix is selected; the source domain must include that deformation. Their number and total span are not reduced by this note.

## Exact stopped sweep

Start \(k\) free auxiliary variables on the common \(b\)-circle and move their common frontier outward to \(S\). Keep all original roots frozen. Resolve coincident crossing levels by the same arbitrarily small auxiliary offsets used in the outward-current construction.

Every capture is a positive addable Young box. Reverse candidates remain behind the occupied parent and are not crossed by the moving frontier. Since \(S\) lies strictly between depths two and three, the captured prefix at each original root is precisely a Young diagram contained in
\[
\{(a,b):a,b\ge0,\ a+b\le2\}.
\tag{6}
\]
These are the thirteen nonempty root-containing types. Variables not captured remain on the actual common circle \(S\).

The normalized stopped identity is
\[
\boxed{
\begin{aligned}
&\frac1{k!}\left\langle b^k,\Omega_k\right\rangle\\
&\quad=
\sum_{\substack{p,q,n\ge0\\p+q+n=k}}
\frac{(-1)^{p+q}}{p!\,q!\,n!}
\left\langle
\mathsf A_+^p\mathsf A_-^q S^n,\Omega_k
\right\rangle\\
&\quad=
\left\langle
\frac{(S-\mathsf L)^k}{k!},\Omega_k
\right\rangle.
\end{aligned}
}
\tag{7}
\]
All products are symmetric currents paired with the same full density. Outer spectators on the circles in (5) may be held fixed throughout this identity.

For the coefficient, choose the \(d=p+q\) captured labels and assign them to the actual depth-one and depth-two boxes. The \(d!\) label assignments cancel their normalized captured factorial, leaving \(1/n!\) for the continuing labels. Each outward capture has sign minus, so the sign is \((-1)^d\). There is no additional flag or tableau coefficient.

The four-circle prefix operation in (7) remains valid with the coupled terminal \(S\)-spectators. Their inverse scalar images have logarithmic radius \(3\delta/2\), strictly between the positive and negative bands in (4); their forward images are above both bands. Consequently they put no pole inside either prefix annulus. The outer spectators satisfy the stronger exclusion (5). The mutual negative-to-positive inverse images remain outside the narrower positive band, as in the four-level completion theorem.

In source notation, a term with terminal alphabet \(Y\) uses
\[
F_Y(Z)=F_N(Z,Y)
\prod_{z\in Z,\ y\in Y}Q(z/y),
\qquad Z=V\cup X_{\rm prefix},
\tag{8}
\]
together with the full \(Y\)-\(Y\) kernel. In particular the original-root-to-\(Y\) factors are included. Formula (7) is not a product of separately evaluated prefix activities and a free-circle integral.

## Unsigned prefix

Define the normalized completed prefix current
\[
\boldsymbol\Pi_d=\frac{\mathsf L^d}{d!}.
\tag{9}
\]
Its period is
\[
\Pi_d[F](V)=
\sum_{p+q=d}\frac1{p!\,q!}
\left\langle\mathsf A_+^p\mathsf A_-^q,\Omega_d\right\rangle
=\sum_{p+q=d}\mathcal J_{p,q}[F](V).
\tag{10}
\]
This is the canonical depth-at-most-two family, with no restoration sign attached to the number of positive captures.

It differs from the previously completed all-negative restoration family
\[
\mathcal O_d=\sum_{p+q=d,\ p\ge1}
(-1)^{p+1}\mathcal J_{p,q}.
\tag{11}
\]
Already at degree two,
\[
\Pi_2=\mathcal J_{2,0}+\mathcal J_{1,1},
\qquad
\mathcal O_2=-\mathcal J_{2,0}+\mathcal J_{1,1}.
\tag{12}
\]
Thus the signed outgoing family cannot be substituted for the canonical prefix.

## Abel substitution

The complete attached operation is
\[
\mathcal A_D[F](V)=
\left\langle
\frac{P_D(C_1-b,\ldots,C_D-b)}{D!},
\Omega_D
\right\rangle.
\tag{13}
\]
Expand only its common inner symbol:
\[
\frac{P_D(C-b)}{D!}
=
\sum_{k=0}^D
\frac{(-b)^k}{k!}
\frac{P_{D-k}(C_1,\ldots,C_{D-k})}{(D-k)!}.
\tag{14}
\]
In each summand, the outer variables are legitimate spectators for (7), by (5). Replacing the complete \(b^k\) period by its stopped expression and then resumming gives the period of
\[
\frac{P_D(C-S+\mathsf L)}{D!}.
\tag{15}
\]
Apply common translation once more. The exact prefix–tail identity is
\[
\boxed{
\begin{aligned}
\mathcal A_D[F](V)
&=
\sum_{d=0}^D
\left\langle
\frac{\mathsf L^d}{d!}\,
\frac{P_{D-d}(C_1-S,\ldots,C_{D-d}-S)}{(D-d)!},
\Omega_D
\right\rangle\\
&=
\sum_{\substack{p,q,n\ge0\\p+q+n=D}}
\frac1{p!\,q!\,n!}
\left\langle
\mathsf A_+^p\mathsf A_-^q
P_n(C_1-S,\ldots,C_n-S),
\Omega_D
\right\rangle.
\end{aligned}
}
\tag{16}
\]
The signs from the outward stop have disappeared through the substitution \(b\mapsto S-\mathsf L\); the prefix coefficients in (16) are positive. This is a complete-current identity before packet expansion or absolute estimates.

## Tail begins at the central third layer

For \(D>0\), the \(d=0\) term of (16) vanishes by the root-free annular identity: every original-root scalar image lies below \(S\).

More generally, consider a term with \(n>0\) and \(q=0\). For every point of the positive band, its highest scalar image has level at most \(65\delta/32<5\delta/2\). All original-root images are also below \(S\). Holding that entire positive prefix fixed, its interactions with the residual annulus form a holomorphic insertion. The complete residual \(P_n(C-S)\) period therefore vanishes. The argument keeps its full mutual kernel; it does not set its separate circle monomials to zero.

If \(p=0\), the negative band contains no original-root pole and no scalar image of an \(S\)- or outer-circle spectator. Its complete period is zero. Consequently (16) reduces to
\[
\boxed{
\mathcal A_D[F](V)
=\Pi_D[F](V)+
\sum_{\substack{p,q,n\ge1\\p+q+n=D}}
\frac1{p!\,q!\,n!}
\left\langle
\mathsf A_+^p\mathsf A_-^q
P_n(C_1-S,\ldots,C_n-S),
\Omega_D
\right\rangle.
}
\tag{17}
\]

Take the generic prefix residues while the remaining variables stay on their actual \(S\) and outer circles. The prefix alphabet at a root is
\[
\{v_i\}\cup A_i v_i\cup B_i v_i,
\tag{18}
\]
where
\[
A_i\subseteq\{t,u\},\qquad
B_i\subseteq\mathcal B_{A_i},
\quad
\mathcal B_\varnothing=\varnothing,\quad
\mathcal B_{\{t\}}=\{t^2\},\quad
\mathcal B_{\{u\}}=\{u^2\},\quad
\mathcal B_{\{t,u\}}=\{t^2,tu,u^2\}.
\tag{19}
\]
The first scalar poles above the residual inner circle \(S\) can only be the forward images of its depth-two slots. Their actual pool is obtained from
\[
\{t^3v_i,\ t^2uv_i,\ tu^2v_i,\ u^3v_i\}_i
\tag{20}
\]
by the full occupied-box pole and wheel-zero rule. Shared providers are combined before taking a residue. No point is assigned independently to one parent at a shared square.

At the cubic scalar phase, all nodes in (20) lie in the central phase patch, with angular deviation at most \(L_0+3E\). This describes the first tail wall only. Later captures can return to either far phase.

The residual source after a prefix capture is still
\[
F_N(V,X_{\rm prefix},Y)
\prod_{a\in V\cup X_{\rm prefix},\ y\in Y}Q(y/a),
\tag{21}
\]
together with the complete residual and already captured pair kernels and their inherited coefficients. Captured auxiliaries remain physical providers, not new original-root marks. In particular the residual operation in (17) is not replaced by an independent canonical attached current with the prefix slots declared to be new thin-annulus roots.

## Scope of the recurrence

The finite-height stop uses only the bounded levels in (3)–(4). It may therefore be performed before resolving the thirteen packet types. Equations (7) and (16) supply its actual chain proof, including the coupled terminal spectator and all factorials.

The residual outer levels in (17) are still present. Their source domain and any later deformation must be justified for the full remaining current. Thus (17) identifies a bounded completed prefix and a concrete central first frontier; it does not cancel all spectator Abel factors or compress a generic deep Young current to finitely many bounded circles.

For comparison, before root localization and without Fourier marks, the full rank sum with a common root circle \(\gamma\) has the formal translation
\[
\sum_{r+D=N}\frac{\gamma^r}{r!}
\frac{P_D(C-b)}{D!}
=\frac{P_N(C+\gamma-b)}{N!}.
\tag{22}
\]
When the unmarked \(\gamma\)-circle can be moved to \(b\) through its thin pole-free band, its period reduces to \(P_N(C)/N!\). The \(N\) outer levels remain. With the original-root Fourier or arc current retained, \(\gamma\) cannot be identified with the unmarked \(b\)-circle. No such mark change is used in (16)–(17).

All identities in this note are pointwise in the original roots and in their retained face parameters. They therefore preserve the original root chart, trace, coarea, Fourier character, full-\(N\) source, and collective insertion when paired with that unchanged outer operation.
