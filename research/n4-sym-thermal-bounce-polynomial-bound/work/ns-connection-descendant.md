# NS connection descendant from the metric insertion

**Subsequent Ward result:** the nonzero matter sources below are now accompanied by explicit [full BRST seeds](ns-brst-ghost-seed.md) and [metric ghost contacts](ns-mixed-ward-contact.md). Their complete tested null Ward matrix elements vanish; the separate matter source and its zero transverse projection remain as derived here.

The same-chirality part of the quadratic metric connection produces a nonzero auxiliary NS source at the first massive level. It maps the physical $44$ into one time-like $\psi_{-3/2}$ component and twenty time-index three-fermion components. Its physical transverse projection vanishes, but its positive super-Virasoro images do not. Thus the earlier physical NSNS diagonal is not changed by this term alone, while the full BRST reconstruction must retain it.

This note first computes the oscillator operator before its common metric-vertex coefficient and then restores that coefficient explicitly. None of the results below assign a mass shift.

## Level-preserving connection mode

The picture-zero vertex contains

\[
H_{PQMN}Y^Q:\psi^P\psi^M:\bar\partial X^N
\tag{1}
\]

and its right-moving counterpart. When the derivative on the opposite chirality is replaced by its momentum zero mode, the oscillator $Y$ and a nonzero fermion-current mode on the same chirality can preserve the external level. The allowed combinations include $\alpha_1^QJ_{-1}^{PM}$ and $\alpha_{-1}^QJ_1^{PM}$; discarding every nonzero current mode misses them.

Use

\[
J_n^{PM}=\sum_{r\in\mathbb Z+1/2}:\psi_{n-r}^P\psi_r^M:,
\qquad
[J_n^{PM},\psi_r^b]=\eta^{Mb}\psi_{n+r}^P-\eta^{Pb}\psi_{n+r}^M.
\tag{2}
\]

At rest, for the diagonal TT Hessians used in this unit, define

\[
d_i=H_{0ii0}-H_{ii00},
\qquad
\boxed{\mathcal D=\sum_{i=1}^9d_i
\left(\alpha_1^iJ_{-1}^{0i}-\alpha_{-1}^iJ_1^{0i}\right).}
\tag{3}
\]

The sign in (3) follows the oscillator difference in $Y\propto\alpha_1-\alpha_{-1}$; an overall sign or factor belonging to (1) is not absorbed into $d_i$. The product TT Hessian gives

\[
d_a=k\quad(a=1,\ldots,4),\qquad
d_s=\frac45k\quad(s=5,\ldots,9).
\tag{4}
\]

For comparison, the mixed TT representative gives $d_i=kj_i/10$ with $j_i=(1_4,-1_4,0)$. The mode identities below apply to either choice.

The full metric normalization fixes the omitted term per chirality to

\[
U_{\rm same}=-\sqrt{\frac{\alpha'}2}\,p^N H_{PQMN}
\left(\alpha_1^QJ_{-1}^{PM}-\alpha_{-1}^QJ_1^{PM}\right).
\tag{4a}
\]

Indeed, the connection prefactor after mass-shell conversion is $-2/\alpha'$, while $Y_L=i\sqrt{\alpha'/2}(\alpha_1-\alpha_{-1})$ and the opposite derivative zero mode is $-i\alpha'p/2$. Their product gives (4a). At the first massive rest shell $\sqrt{\alpha'/2}\,m=\sqrt2$, so the actual source is $-\sqrt2\,\mathcal D$ on each chiral side. The explicit NS sources below are multiplied by that common factor when inserted into the full equation.

## Exact physical input image

Let

\[
|S\rangle=S_{ij}\alpha_{-1}^i\psi_{-1/2}^j|p\rangle,
\qquad S_{ij}=S_{ji},\qquad \sum_iS_{ii}=0,
\tag{5}
\]

with all indices spatial. The current acts as

\[
J_{-1}^{PM}\psi_{-1/2}^b|p\rangle
=\left(\eta^{Mb}\psi_{-3/2}^P-\eta^{Pb}\psi_{-3/2}^M
+\psi_{-1/2}^b\psi_{-1/2}^P\psi_{-1/2}^M\right)|p\rangle.
\tag{6}
\]

The second term in (3) annihilates the input (5). The first annihilates its bosonic oscillator and gives

\[
\boxed{\mathcal D|S\rangle
=\left[C(S)\psi_{-3/2}^0
+\sum_{i<j}T_{ij}(S)\psi_{-1/2}^0\psi_{-1/2}^i\psi_{-1/2}^j\right]|p\rangle,}
\tag{7}
\]

\[
C(S)=\sum_i d_iS_{ii},\qquad
T_{ij}(S)=(d_i-d_j)S_{ij}.
\tag{8}
\]

For (4), $C=(k/5)\operatorname{tr}_A S$ and $T_{as}=(k/5)S_{as}$, with all same-block $T$ zero. Therefore only the relative-trace and mixed AdS/sphere components of the chiral $44$ have a nonzero image. The $9$- and $14$-dimensional traceless block components vanish.

Every state on the right side of (7) contains a time index. Its overlap with every physical transverse $44$ or $84$ polarization is zero. This is an actual final physical projection, not a claim that the unprojected source vanishes.

For a physical three-form input $\psi_{-1/2}^a\psi_{-1/2}^b\psi_{-1/2}^c|p\rangle$ with spatial indices, the first term in (3) has no boson to annihilate. The second contains $J_1^{0i}$, whose two positive half-integer modes would require a temporal fermion to contract. Hence

\[
\boxed{\mathcal D|84\rangle_{\rm chiral}=0.}
\tag{9}
\]

## Positive supercurrent source

Use the standard NS matter modes

\[
G_r=\sum_n\alpha_n\cdot\psi_{r-n},\qquad
[G_r,\alpha_n^\mu]=-n\psi_{r+n}^\mu,
\qquad\{G_r,\psi_s^\mu\}=\alpha_{r+s}^\mu.
\tag{10}
\]

Write $a^0=\alpha_0^0=\sqrt{\alpha'/2}\,m$ at rest. Applying these relations to (7) gives

\[
\boxed{G_{1/2}\mathcal D|S\rangle
=\left[C(S)\alpha_{-1}^0
+a^0\sum_{i<j}T_{ij}(S)\psi_{-1/2}^i\psi_{-1/2}^j\right]|p\rangle,}
\tag{11}
\]

\[
\boxed{G_{3/2}\mathcal D|S\rangle=a^0C(S)|p\rangle.}
\tag{12}
\]

The source is thus not a matter superprimary even though the physical transverse projection vanishes. These are the matter coefficients entering the $\gamma_{-1/2}G_{1/2}$ and $\gamma_{-3/2}G_{3/2}$ pieces of the BRST test. They are nonzero in precisely the auxiliary channels absent from the old physical zero-mode compression.

One can also display the descendant content directly. With the momentum-vacuum convention $G_{-1/2}|p\rangle=-a^0\psi_{-1/2}^0|p\rangle$,

\[
\psi_{-3/2}^0|p\rangle
=G_{-1/2}\alpha_{-1}^0|p\rangle
+a^0\alpha_{-1}^0\psi_{-1/2}^0|p\rangle,
\tag{13}
\]

\[
\psi_{-1/2}^0\psi_{-1/2}^i\psi_{-1/2}^j|p\rangle
=-\frac1{a^0}G_{-1/2}
\bigl(\psi_{-1/2}^i\psi_{-1/2}^j|p\rangle\bigr)
+\frac1{a^0}\left(\alpha_{-1}^i\psi_{-1/2}^j
-\alpha_{-1}^j\psi_{-1/2}^i\right)|p\rangle.
\tag{14}
\]

Equations (13)–(14) are explicit matter-state identities. They do not by themselves identify (7) as a BRST-exact state: the ghost completion and the remaining inhomogeneous background terms have to be included. Likewise, nonzero (11)–(12) is not an inconsistency of the deformed background; it identifies terms that its full constraint equation must accommodate.

## Size and scope of the auxiliary image

In the unit relative-trace tensor $S=\operatorname{diag}(5\mathbf1_4,-4\mathbf1_5)/\sqrt{180}$, the coefficient in (7) has squared magnitude $4k^2/45$. For each unit mixed symmetric tensor, the three-form coefficient has squared magnitude $k^2/50$. The corresponding matter Lorentz norms are negative because each output has one temporal fermion. Thus this is a rank-$21$ chiral auxiliary map, with one relative-trace and twenty mixed components.

For the unit closed reflected $44$ scalar, the left and right auxiliary images are orthogonal. Before restoring the common coefficient of (1), the Lorentz norm of their sum is $-k^2/45$; after (4a), it is $-2k^2/45$. This indefinite norm is only a diagnostic of a nonzero auxiliary source; it is not a positive physical bound or a new scalar mass matrix element.

The physical NSNS diagonal previously obtained from the projected metric operator is unchanged by the separate term (3), since (7) has zero physical projection. The **complete** insertion and its BRST reconstruction do change: the source (7) and the nonzero tests (11)–(12) must accompany that projection. The Ramond sector need not share the zero physical projection, because its image ket contains bosonic and fermionic oscillator sectors that the same connection modes can interconvert.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/ns-connection-descendant.py`. The exact finite Fock calculation verifies (7), (11) and (12) on all $44$ physical symmetric-tensor basis states, and (9) on all $84$ physical three-form basis states. It retains the temporal anticommutator sign and introduces no physical projection before the connection acts. The common vertex coefficient (4a) is restored algebraically above and remains outside this script.
