# Reduced resolvent of the enlarged scalar block

**Correction:** the flux spectrum, gap and resolvent formulas below are unchanged. The specific metric-source coefficient in (5) omitted the [same-chirality connection mode](same-chirality-connection.md); its updated value is $b=2951\sqrt{70}/2835$. The previously evaluated metric-source responses must include this addition. Their perturbative order and finite-level gap conclusion are unaffected.

The computed off-packet metric source does not require cancellation to preserve the bright branch's quadratic eigenvalue. The exact constant-five-form map closes the normalized $W$ packet with a new NSNS state $C$, at half the original $B$–$R$ coupling. The original bright eigenvalues are simple in the entire fifteen-dimensional invariant scalar space and have a strictly positive first-order separation from every other invariant state.

This resolves the finite-level coupled-source issue at quadratic order. It does not determine the complete diagonal quadratic operator, identify a final local scalar action, or supply a thermal remainder.

## Actual first-order block

The [enlarged-flux calculation](rr-enlarged-flux.md) uses the full physical cubic tensors and finds

\[
V_0R=8\zeta_BB,\quad V_0B=8\zeta_BR,\quad V_0D=0,
\]

\[
\boxed{V_0W=4\zeta_BC,\qquad V_0C=4\zeta_BW,}
\tag{1}
\]

where $C$ is normalized and orthogonal to $B,D$. In particular, $C$ is an actual NSNS polarization determined by the cubic map, not a freely chosen auxiliary state. The source and its channel coefficients are saved in [rr-enlarged-flux.json](rr-enlarged-flux.json) and the linked derivation.

The complete invariant scalar space consists of four $44\otimes44$ singlets, five $84\otimes84$ singlets and six RR singlets. Its exact first-order spectrum is

\[
\boxed{\operatorname{spec}V_0
=\zeta_B\{+8,-8,+4^{[3]},-4^{[3]},0^{[7]}\}.}
\tag{2}
\]

Thus neither original bright eigenvalue has a hidden degeneracy elsewhere in the invariant scalar sector. The five-dimensional span of $B,R,C,W,D$ is closed under (1); the other invariant channels do not have to be added merely to iterate the source $W$ at first order.

With the already fixed conversion from the cubic to mass-squared units, the matrix is

\[
K_1=mf\begin{pmatrix}
0&2&0&0&0\\
2&0&0&0&0\\
0&0&0&1&0\\
0&0&1&0&0\\
0&0&0&0&0
\end{pmatrix}_{B,R,C,W,D},
\qquad m^2=4/\alpha',\quad k=f^2/16.
\tag{3}
\]

The phase convention assigns $u_s=(B+sR)/\sqrt2$, $s=\pm1$, the eigenvalue $2smf$. A consistent RR rephasing exchanges branch labels without altering the gap statement. For real positive $f$, the reduced resolvent on the full invariant complement obeys

\[
\boxed{\left\|(2smf-K_1)^{-1}(1-|u_s\rangle\langle u_s|)\right\|
=\frac1{mf}.}
\tag{4}
\]

Equation (4) is a finite-dimensional internal statement. It is not a bound on the unbounded center-of-mass differential operator or on arbitrarily high string levels.

## Explicit response to the metric source

The product-invariant metric calculation gives the known RR off-diagonal coefficient

\[
\langle W|K_2^{\rm metric}|R\rangle=bk,
\qquad b=\frac{2888\sqrt{70}}{2835}.
\tag{5}
\]

Its contribution to the source of $u_s$ is $s bkW/\sqrt2$. On the $(C,W)$ block,

\[
(2smf-K_1)^{-1}
=\frac1{3mf}\begin{pmatrix}2s&1\\1&2s\end{pmatrix}.
\tag{6}
\]

The corresponding first correction to the state is therefore

\[
\boxed{\delta u_s^{(W)}
=\frac{bk}{3\sqrt2\,mf}\left(sC+2W\right)
=\frac{bf}{48\sqrt2\,m}\left(sC+2W\right).}
\tag{7}
\]

This is $O(f/m)$, with an explicit coefficient. It solves the projected first-order-gap equation for the specified quadratic source. Other components of the full quadratic source, including a possible metric contribution into $C$ from the NSNS part of $u_s$, add linearly through (6); they do not invalidate the gap.

For this isolated source, the formal next eigenvalue contribution is

\[
\langle s bkW/\sqrt2,(2smf-K_1)^{-1}s bkW/\sqrt2\rangle
=\frac{s b^2k^2}{3mf}
=\frac{s b^2f^3}{768m}.
\tag{8}
\]

It first appears at cubic order in $f$, not at quadratic order. Equation (8) is a contribution of this source to formal perturbation theory; it is not the full cubic coefficient.

## Other computed off-diagonal term

The actual [four-point calculation](rr-offdiagonal-four-point.md) gives an identically zero full-$F_5$ $W$–$R$ kernel. Its mixed ordering also has zero logarithmic residues and zero round finite part.

For the normal cubic derivative, the complete zero-momentum source tensors from the normalized $44$ and $84$ scalar polarizations are individually collinear with $R$. Their canonical radial factors are respectively $x^{-1}$ and $x$, $x=E/m$. These are tensor-level factors coming from the number of fermionic image terms; they do not rotate the RR polarization. Consequently both overlaps with $W$ vanish for the whole radial family, and

\[
\langle W|V'_0|B\rangle=\langle W|V'_0|D\rangle=0.
\tag{9}
\]

Thus the known $W$ source is not being hidden in an uncomputed scalar cubic derivative. The enlarged block supplies its explicit state response instead. A pure two-RR quadratic interaction also cannot connect external NSNS $B$ directly to external RR $W$ by Ramond-sector parity; the four-RR calculation concerns its allowed $R$–$W$ component.

## Remaining scope

The original scalar line does not remain invariant as a state, but its first-order simple eigenbranch admits the controlled finite-level correction (7). Consequently the previously observed metric leakage is no longer a reason to leave the quadratic diagonal eigenvalue undefined within this invariant first-level perturbation problem.

The remaining mass/action task must still combine the complete diagonal NSNS and RR terms, the consistently transformed canonical pairing, the center-of-mass scalar equation and all required off-level contributions in one scheme. The fifteen-dimensional first-order gap does not replace those calculations. No known mass coefficient is used to choose a term, and no all-order or thermal-amplitude conclusion follows from this finite-order reduction.
