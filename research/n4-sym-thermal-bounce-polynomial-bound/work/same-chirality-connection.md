# Same-chirality connection mode

**Subsequent ghost result:** the [full NS seeds](ns-brst-ghost-seed.md) now include their exact off-shell ghost remainders, and [the actual metric Ward contacts](ns-mixed-ward-contact.md) cancel all twenty mixed and the relative-trace tests. The Ramond [picture/Jordan lift](rr-picture-relocation.md) and [restricted preimage gauge lift](rr-preimage-gauge-lift.md) are also explicit. These complete specified constraint tests, not the full second-order interacting field or a scalar mass.

The previous metric operator omitted a level-preserving contribution of the picture-zero connection term. The bosonic coordinate oscillator and a nonzero fermion-current mode can act on the **same** chiral factor, while the opposite derivative supplies its momentum zero mode. Their level changes cancel. This term is absent from the earlier reduction to current zero modes plus the tidal quadrupole.

For the product TT background, its transverse RR coefficient projection in the specified canonical inverse-picture section is

\[
\boxed{\delta U_{\rm conn}|R\rangle
=k\left[\frac{16}{9}|R\rangle+\frac{\sqrt{70}}{45}|W\rangle\right].}
\tag{1}
\]

Its physical NSNS projection vanishes at rest, but its NSNS descendant output is nonzero. Thus the old claims of a complete raw metric image and the associated scalar subtotals are superseded. The full four-point, first-order flux and polar-frame calculations are unaffected.

## Mode omitted by the earlier projection

The picture-zero metric vertex contains

\[
-\frac{\alpha'}2H_{PQMN}Y^Q
\left(:\psi^P\psi^M:\,\bar\partial X^N
+\partial X^M:\widetilde\psi^P\widetilde\psi^N:\right).
\tag{2}
\]

Its overall conversion to the mass-shell operator is $4/\alpha'^2$, as in the existing background-insertion derivation. Use

\[
Y_L^Q=i\sqrt{\frac{\alpha'}2}\sum_{n\ne0}\frac{\alpha_n^Q}{n},
\qquad
J_L^{PM}(1)=\sum_\ell J_{L,\ell}^{PM},
\qquad
\bar\partial X_0^N=-\frac{i\alpha'}2p^N.
\tag{3}
\]

Projection to a fixed chiral level retains $n+\ell=0$. At the first massive level, only $n=\pm1$ can act on the available bosonic oscillator. Consequently (2) gives

\[
\boxed{
\delta U_{\rm conn}
=-\sqrt{\frac{\alpha'}2}\,p^N H_{PQMN}
\sum_{\chi=L,R}
\left(\alpha_{\chi,1}^QJ_{\chi,-1}^{PM}
-\alpha_{\chi,-1}^QJ_{\chi,1}^{PM}\right).
}
\tag{4}
\]

The two factors of $i$ in (3) and the sign of the connection vertex fix the sign in (4). The normal ordering introduces no boson/fermion contraction between these two factors. In the real-current convention $J_n^{PM\dagger}=-J_{-n}^{PM}$, the difference in parentheses is self-adjoint in the compatible oscillator pairing.

The earlier current-current term retained $Y$ on the opposite chirality, where it pairs with that side's derivative and leaves the fermion current at mode zero. That term remains present. Equation (4) is the additional same-chirality allocation; it cannot be excluded by arguing that a nonzero current mode changes the chiral level, because its companion $\alpha_{\mp1}$ changes it back.

## Product TT contraction

At rest define

\[
d_i=H_{0ii0}-H_{ii00}.
\tag{5}
\]

The product TT Hessian gives

\[
d_i=\frac{k}{10}(9+j_i),\qquad j_i=(1_4,-1_5),
\quad d_A=k,\quad d_S=\frac45k,
\quad \sum_i d_i=8k.
\tag{6}
\]

Thus each chiral term in (4) is $-\sqrt{\alpha'/2}\,m\sum_i d_i(\alpha_1^iJ_{-1}^{0i}-\alpha_{-1}^iJ_1^{0i})$. Since $m^2\alpha'=4$, the common coefficient is $-\sqrt2$ at the first massive level.

The [Ramond calculation](rr-connection-mode.md) retains the image ket $G_0B=A-cB\slashed p$, its canonical $B$ dual, and both oscillator sectors. The new operator converts $A$ to $B$, so the old argument that the dual could select the ket's original $B\otimes B$ sector before applying the background is no longer valid for this term. Its spatial physical compression is $PDP$ on each chiral vector-spinor, with $D=\operatorname{diag}(d_i)$.

In the three paired invariant channels $A,S,0$, the closed-state multipliers are

\[
\left(2,\frac85,\frac{82}{45}\right)k.
\tag{7}
\]

The low channel has AdS/sphere vector weights $5/9$ and $4/9$, giving chiral eigenvalue $41k/45$. With scalar weights $3/8,1/2,1/8$, (7) gives $16k/9$. Its component orthogonal to $R$ is exactly $k\sqrt{70}W/45$, proving (1).

For the mixed TT source alone, $d_i=kj_i/10$ with $\sum_i j_i=0$, so the additional RR scalar diagonal vanishes. This does not eliminate the term as a full operator. The full product representative has the nonzero trace (6), and the self-null pieces also contribute.

## NSNS descendant

For a transverse symmetric tensor $S_{ij}\alpha_{-1}^i\psi_{-1/2}^j$, define

\[
C_S=\sum_i d_iS_{ii},\qquad
T_{ij}=(d_i-d_j)S_{ij},\quad i<j.
\tag{8}
\]

Before the common coefficient $-\sqrt2$, the same-chirality operator produces

\[
C_S\psi_{-3/2}^0
+\sum_{i<j}T_{ij}\psi_{-1/2}^0\psi_{-1/2}^i\psi_{-1/2}^j.
\tag{9}
\]

All terms have a temporal fermion index, so their projection onto the physical transverse $44$ and $84$ is zero. The operator annihilates a transverse $84$ input at rest. Nevertheless the positive-supercurrent actions on (9) are nonzero: with $a_0=\sqrt{\alpha'/2}\,m$, they include

\[
G_{1/2}(9)=C_S\alpha_{-1}^0+a_0\sum_{i<j}T_{ij}\psi_{-1/2}^i\psi_{-1/2}^j,
\qquad G_{3/2}(9)=a_0C_S.
\tag{10}
\]

These are actual missing inputs to the BRST ghost/descendant equations. The full derivation and normalization are in [ns-connection-descendant.md](ns-connection-descendant.md). The metric source is not required to be BRST closed by itself, since the quadratic RR source also enters the background and fluctuation equations. A nonzero (10) therefore identifies a term that must be retained; it does not by itself establish an inconsistency or prescribe a compensating constant.

The [explicit matter-null completion](ns-connection-null-completion.md) supplies the precise additional NS tensor components that would complete this auxiliary part. After restoring its coefficient $-\sqrt2$, the required companion is

\[
\delta S_{\rm comp}=C_S\alpha_{-1}^0\psi_{-1/2}^0
+\frac{C_S}{3}\sum_i\alpha_{-1}^i\psi_{-1/2}^i
+\sum_{i<j}T_{ij}\left(\alpha_{-1}^i\psi_{-1/2}^j-\alpha_{-1}^j\psi_{-1/2}^i\right).
\tag{10a}
\]

The actual auxiliary image plus (10a) is

\[
\frac{C_S}{3}(G_{-3/2}+2G_{-1/2}L_{-1})|p\rangle
+\sum_{i<j}T_{ij}G_{-1/2}\psi_{-1/2}^i\psi_{-1/2}^j|p\rangle.
\tag{10b}
\]

It has zero positive-supercurrent images and zero Lorentz norm. These are exact matter-state identities, not an assertion that the other interaction terms already supply (10a). The corresponding ghost seeds and the remaining full $Q_B$ check are retained explicitly in the completion note. The BRST reconstruction has thus gained a fixed finite target rather than an adjustable mass counterterm.

## Corrected displayed matter subtotal

Adding (1) to the previously displayed product-gauge metric image gives

\[
\boxed{U_{h,\rm displayed}^{\rm eq}|R\rangle
=k\left[\frac{1496}{567}|R\rangle
+\frac{2951\sqrt{70}}{2835}|W\rangle\right].}
\tag{11}
\]

The corresponding canonical RR diagonal is $3602k/567$. The NSNS physical entries $76k/63$ and $-8k/7$ are unchanged by this mode because (9) projects to zero. The physical first-order flux map of $W$ is also unchanged, so its source still has the already computed first-order gap; only its quadratic source coefficient changes.

The correction adds $8k/9$ to either bright scalar projection. In the bookkeeping of the existing notes, this changes

\[
\begin{array}{c|c|c}
\text{quantity}&\text{previous displayed value}&\text{value including (4)}\\\hline
\text{canonical bright metric}&19231k/9072&27295k/9072\\
\text{equation-frame bright metric}&2383k/9072&10447k/9072\\
\text{constant-packet quadratic subtotal}&65465k/4536&69497k/4536\\
\text{specified radial-family subtotal}&259567k/20736&277999k/20736
\end{array}
\tag{12}
\]

These are revised displayed matter subtotals, not physical masses. The new connection term is momentum multiplication before changing the frame, so its on-shell bright addition in (12) does not acquire another derivative-conjugation term. The chosen radial extension, the common four-point normalization and the previously closed sphere polar transport are retained.

## Affected claim and remaining reconstruction

The metric reductions in [konishi-background-insertion.md](konishi-background-insertion.md) and [konishi-covariant-background.md](konishi-covariant-background.md) must include (4). Their earlier assertion that only fermion-current zero modes can survive the first-level projection omitted its compensating bosonic mode.

The stated complete metric images and source responses in [rr-offpacket.md](rr-offpacket.md), [rr-ads-momentum-slice.md](rr-ads-momentum-slice.md), [rr-product-gauge.md](rr-product-gauge.md), [product-scalar-metric.md](product-scalar-metric.md), [full-quadratic-subtraction.md](full-quadratic-subtraction.md) and [bright-radial-frame.md](bright-radial-frame.md) require the new addition. Their current-current, frame-only, tidal, four-point and flux calculations retain their separately stated meanings. In particular, the old full-image scalar and norm tables cannot be treated as complete after (4).

The Ramond image of (4) also has temporal, gamma-trace and opposite-sign $A$-sector terms not represented by its physical $PDP$ compression. Together with (9)–(10), these supply concrete missing components for the CCY shifted-state reconstruction. Constructing and solving the full BRST source, including the quadratic RR interaction and compatible picture image, remains necessary. The numerical correction in (12) is derived from the vertex modes alone; no external spectrum value has been used to choose its sign or magnitude.

The [Ramond preimage test](rr-connection-mode.md) further shows why this qualification matters: the isolated matter source has a nonzero $G_0$ defect, so its pairing does not descend to the matter preimage quotient by itself. Lifting that observation to a full SFT gauge statement requires the correct superghost/picture constraints and has not been assumed. The $16k/9$ entry is a component in the stated representative, not a cohomology-invariant mass on its own.
