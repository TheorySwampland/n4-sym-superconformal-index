# Direct specialized current and source-contact orientation

Date: 2026-10-25. Batch 47, starting from `6ef4c95`. Specializing the original physical integral at \(u=p^2\) gives an exact theta-kernel period, and the Frobenius determinant identity gives an exact signed permutation representation of that actual specialized current. The isolated positive source-cycle distribution and its scalar factor are explicit. Identifying their rank-reduced expression with the complete source residue remains conditional: backward theta poles can have negative first-nome exponent and permit additional oriented contact circuits.

Thus the relative-period identification left conditional in the [batch-46 scope note](macdonald-completed-long-source-reduction-46.md) is not promoted here. The exact representations retain all normal coefficients, the literal original filter, and the complete special-unitary quotient. Distinct pure source families can also coalesce at the normal wall; that later confluence remains separate.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The [normalization note](macdonald-specialized-cycle-normalization-47.md) supplies the bilateral cycle distribution and all scalar factors. No numerical computation or previous full-rank calculation is rerun.

## Specialize in the physical chamber

Let \(F_N\) be a symmetric common-rotation-invariant finite Laurent insertion. Begin in the genuine defining chamber

\[
0<|p|<1,\qquad |t|<1,\qquad
0<|q|<|pt|<1,\qquad
u=p^2,\qquad z=\frac q{pt}.
\tag{1}
\]

All scalar fugacities have modulus below one. The original unitary integral is therefore defined on its ordinary torus, and specializing \(u=p^2\) there introduces no transported contact.

Write \(\theta(x)=\theta(x;q)\), \(Q=(q;q)_\infty\), and

\[
c=Q^2\frac{\theta(p)}{\theta(t)\theta(pt)}.
\tag{2}
\]

Elliptic reflection and the two first-nome shifts give the exact physical-period identity

\[
\boxed{
\mathcal I_N^U[F_N]
=\frac{c^N}{N!}\operatorname{CT}_{\mathrm{phys},Z}
F_N(Z)
\prod_{i\ne j}
\frac{\theta(Z_i/Z_j)\theta(pZ_i/Z_j)}
{\theta(tZ_i/Z_j)\theta(ptZ_i/Z_j)}.
}
\tag{3}
\]

The factor \(c\) includes the entire abelian zero-weight contribution. Identity (3) is established before any source-wall continuation. Its meromorphic continuation is consequently the actual specialized current; it is not a pointwise limit of an already extracted generic source block.

## Exact determinant and denominator circuit

For generic auxiliary \(\alpha\), put

\[
K_\alpha(v)=\frac{\theta(\alpha tv)}{\theta(\alpha)\theta(tv)},
\qquad
H_N(Z)=\prod_{i\ne j}\frac{\theta(pZ_i/Z_j)}{\theta(ptZ_i/Z_j)}.
\tag{4}
\]

The Frobenius elliptic Cauchy identity gives

\[
\prod_{i\ne j}\frac{\theta(Z_i/Z_j)}{\theta(tZ_i/Z_j)}
=\frac{\theta(t)^N\theta(\alpha)}
{\theta(\alpha t^N)t^{N(N-1)/2}}
\det_{i,j}K_\alpha(Z_i/Z_j).
\tag{5}
\]

This is the specialization of Corollary 4.7 in [Rosengren–Schlosser, *Elliptic determinant evaluations and the Macdonald identities for affine root systems*](https://www.mat.univie.ac.at/~schlosse/pdf/determinants-new.pdf). Thus

\[
\mathcal I_N^U[F_N]
=\frac{P_N}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\mathrm{phys},Z}
F_N(Z)H_N(Z)
\prod_iK_\alpha(Z_i/Z_{\sigma(i)}),
\tag{6}
\]

where

\[
P_N=Q^{2N}
\left[\frac{\theta(p)}{\theta(pt)}\right]^N
\frac{\theta(\alpha)}
{\theta(\alpha t^N)t^{N(N-1)/2}}.
\tag{7}
\]

Choose \(\alpha\) generically so that its displayed scalar factors are units in the neighborhood under study. Formula (6) is a finite exact signed sum in the physical chamber and after continuation.

Consider a generic point of

\[
S_\ell=1-qt^\ell=0,\qquad \ell>N/2.
\tag{8}
\]

The denominator factors in (6) have theta arguments of colors \(t\) and \(pt\). If all pole equations are given the same formal orientation, a closed circuit would have

\[
t^Lp^Bq^A=1,
\qquad B\ge0,
\qquad A\in\mathbb Z.
\tag{9}
\]

For that formal orientation, (8) and generic independent \(p,t\) would imply

\[
B=0,\qquad L=\ell A.
\tag{10}
\]

This is not a complete classification of physical contour pinches. The orientation of a theta pole must retain the two factors in its defining product. In particular,

\[
\theta(ptv;q)^{-1}
=\prod_{a\ge0}(1-ptv q^a)^{-1}
\prod_{a\ge0}(1-q^{a+1}/(ptv))^{-1}.
\tag{10a}
\]

The second product has the reversed gauge orientation and first-nome exponent minus one. Assigning it the same orientation as the first product, while merely allowing an arbitrary integer \(q\)-shift, loses information needed for a transported contour.

An oriented circuit can consequently contain one forward \(pt\) edge and one backward \(q/(pt)\) edge. Their first-nome powers cancel. Together with \(\ell\) forward \(t\) edges, its product is \(qt^\ell\), and its \(\ell+2\) vertices can fit the ambient rank when spectators are present. Thus (10) does not exclude every additional contact. The exact determinant may cancel such contributions after assembly, but that cancellation is not established by the formal positive-color count.

## Residual cycle remains unresolved

An actual rank identity would require the cyclic contraction in (6) to commute with physical contour transport, including the meromorphic factor \(H_N\). For a finite Laurent test the contraction is an identity of the defining-chamber current, as the next section explains. That alone does not settle its application to every transported second-layer contact.

Spectator-only crossings would reproduce continuation of the rank-\(r\) current. To conclude that these are the only crossings relevant to the source residue, one must also show that cross-factor crossings contribute zero, with the backward factors in (10a) retained. The proposed exclusion by a positive first-nome exponent does not supply that statement.

No fixed representative of the complete residual physical cycle through the source wall is constructed here. In particular, the algebraic cancellation of a factor on the canonical orbit does not by itself exclude a finite contact from a colliding relative contour. This is the same logical distinction recorded in batch 46, now expressed in the specialized theta representation.

The [four-spectator contact calculation](macdonald-four-spectator-contact-47.md) proves that every finite anchored local contact with at most four spectator variables vanishes at \(u=p^2\), including confluent derivative flags, under its stated generic assumptions. It does not identify global transported homology, control accumulating crossings, or cover arbitrary spectator rank.

If the missing transport commutation is established, the residual permutation sum reconstructs the rank-\(r\) determinant in (5), with the correct prefactor and Weyl normalization. That algebraic reconstruction is exact, but its use to identify the complete actual source residue remains conditional.

## Cyclic distribution and scalar factor

In the defining annulus, the Kronecker expansion is

\[
K_\alpha(v)
=Q^{-2}\sum_{n\in\mathbb Z}
\frac{(tv)^n}{1-\alpha q^n},
\qquad |q|<|tv|<1.
\tag{11}
\]

The [normalization calculation](macdonald-specialized-cycle-normalization-47.md) applies this first to finite Laurent tests. The source pole in an \(\ell\)-cycle comes from the first positive Fourier tail; the negative tail has no pole on (8). For a symmetric block test, its distribution is

\[
\left.S_\ell\prod_{\mathrm{cycle}}K_\alpha\right|_{S_\ell=0}
\longmapsto
\ell\alpha Q^{-2\ell}
\operatorname{CT}_x
\bigl[\text{test}(x,xt,\ldots,xt^{\ell-1})\bigr].
\tag{12}
\]

The monomial derivation retains both Fourier tails and shows that no extra multiplier is hidden in (12) for the finite test. Local holomorphic tests follow where the corresponding convergence and fixed contours hold. Inclusion of every transported spectator and second-layer contact is the unresolved step described above.

On the canonical block orbit, the second-layer internal factor is

\[
H_\ell
=(-1)^\ell p^{-\ell}t^{-\ell(\ell+1)/2}
\left[\frac{\theta(pt)}{\theta(p)}\right]^\ell,
\tag{13}
\]

and its complete cross factor with each spectator is the constant

\[
H_{\ell,\mathrm{cross}}=p^{-2}t^{-(\ell+1)}.
\tag{14}
\]

Choosing the block labels and its cycle, and using its sign, leaves the scalar
\((-1)^{\ell-1}\alpha Q^{-2\ell}P_N/P_r\).
Combining this with (13), (14), and
\(\theta(\alpha t^r)/\theta(\alpha t^N)=-q/(\alpha t^r)\)
on (8) gives exactly

\[
\boxed{p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}.}
\tag{15}
\]

Every auxiliary \(\alpha\), theta, and \(Q\) factor cancels. The calculation includes the physical cyclic incidence and the rank-\(r\) Weyl normalization.

## Conditional all-normal rank expression

For the literal insertion define

\[
\mathcal B_{\ell,t}F_N(Y)
=\operatorname{CT}_x
F_N(x,xt,\ldots,xt^{\ell-1},Y_1,\ldots,Y_r).
\tag{16}
\]

The exact cyclic distribution and scalar computation give the candidate reduced expression

\[
\boxed{
\widetilde R_{N,\ell}[F_N]
:=p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,z_\ell;p\bigr),
\qquad z_\ell=p^{-1}t^{-(\ell+1)}.
}
\tag{17}
\]

Now take even \(\ell=N-2j\), \(r=2j\), and
\(t=-p^{-1}s\), \(h=1-s^2\). Then

\[
\boxed{
\widetilde R_{N,\ell}[F_N]
=p^{N^2-r^2}s^{-(\ell+1)(N+r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,-p^\ell s^{-(\ell+1)};p\bigr).
}
\tag{18}
\]

All lower spectator normal coefficients remain on the right side. Identifying \(\widetilde R_{N,\ell}\) with the actual complete residue \(R_{N,\ell}\) is conditional on the unresolved transported-contact step. Since \(\ell>r\), the spectator source \(q=p^\ell\) lies on no source-dependent rank-\(r\) pinch at the wall. The terminating highest-current theorem therefore gives the following statement about the reduced expression, for \(F_N=f_N(X_1)\):

\[
\boxed{
\operatorname{ord}_{h=0}\widetilde R_{N,\ell}\ge-j,
\qquad
[h^{-j}]\widetilde R_{N,\ell}[f_N(X_1)]
=\frac{p^{N^2}}{2^j j!}
f_N\!\left(Y_\ell(-p^{-1})\right),
}
\tag{19}
\]

where
\(Y_\ell(t)=(\sum_{a=0}^{\ell-1}t^a)(\sum_{a=0}^{\ell-1}t^{-a})\).
The proof uses no fixed-degree restriction: it retains \(f_N(X)=B_N(1-X/N^2)\) with the original quadratic filter degree and all finite marks.

## Special-unitary quotient and remaining confluence

Form the full physical quotient

\[
\mathcal I_N^{SU}[F_N]
=\frac{\mathcal I_N^U[F_N]}{\mathcal A(h,p,z)},
\qquad \mathcal A=\mathcal I_1^U(t,p^2,z;p).
\tag{20}
\]

In terms of the actual residue \(R_{N,\ell}\), whose identification with (17) remains open, the special-unitary source residue is \(R_{N,\ell}/\mathcal A(h,p,z_\ell(h,p))\). A whole polar subtraction preserving the entire source dependence is

\[
\mathcal Q_{N,\ell}^{SU}(h,p,z)
=\frac{R_{N,\ell}[F_N](h,p)}
{\mathcal A(h,p,z)[1-z/z_\ell(h,p)]}.
\tag{21}
\]

Normal projection and any coefficient-window estimate must use (20) or (21), including the full abelian factor. Substituting \(\widetilde R_{N,\ell}\) into (21), or promoting its normal order and norm bounds to the actual source current, remains conditional.

The pure companion divisors
\[
1-p^{2k}qt^{\ell+2k}
=1-(1-h)^k(1-S_\ell),\qquad 0\le k\le j,
\]
still coalesce when \(h=0\). Their intermediate partial-family completion and possible cancellation in the projected normal current are additional unresolved issues. No actual arbitrary-spectator rank identity, actual normal-order improvement, or full normal-principal-current norm estimate is promoted in this batch.
