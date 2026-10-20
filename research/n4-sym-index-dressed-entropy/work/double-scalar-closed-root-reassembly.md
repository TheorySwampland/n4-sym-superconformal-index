# Closed-root reassembly

Date: 2026-10-20. The actual finite completed fiber has an exact variable-rank reassembly in which every explicit original-root factor is the closed difference \(R=A-B_\sigma\). The other explicit \(B_\sigma\) factors return to the signed core. The core rank remains at least \(N-3D\), the exceptional alphabet initially has at most \(3D\) physical slots, and all normalization, source, filter, and original Fourier factors remain unchanged.

This is a concrete Boolean incidence assembly before any further residues. The explicit original-root endpoint boundaries cancel exactly. It does not convert the resulting exceptional current into the broad affine exterior class. In fact, its actual geometry gives a sharp obstruction to applying the annular signed-block theorem directly: a nonzero closed central-sector root period cannot be an ordinary pole-free product with full auxiliary circles. Joint pole transport remains necessary.

The starting identity and conventions are [finite completed mean fiber](double-scalar-finite-completed-fiber.md). The subsequent stopped transport is [damping-side exceptional prism](double-scalar-damping-prism.md). The target closed-circle estimate is [signed norm of a completed annular block](double-scalar-annular-signed-block.md), while the exact whole-sweep condition is [relative packet criterion](double-scalar-relative-packet-criterion.md).

## Actual Boolean expansion

Fix the real Fourier parameter \(\lambda\), write \(\sigma=\operatorname{sign}\lambda\), and use the original endpoint-compatible paths

\[
A=[-L,L],\qquad
B=B_\sigma,\qquad
\partial A=\partial B=[L]-[-L].
\tag{1}
\]

Both endpoint curtains are included in \(B\). Put

\[
R=A-B,\qquad
n=N-D,\qquad q=2D,\qquad m=n-q=N-3D.
\tag{2}
\]

Then \(\partial R=0\). The source-retaining residue capacity is the supplied identity \(R^k=0\) for \(k>q\), paired with the full physical kernel and source.

Before taking any residues, the two-coordinate and three-coordinate tensor identities are

\[
\begin{aligned}
A_1A_2={}&B_1B_2+R_1B_2+B_1R_2+R_1R_2,\\
A_1A_2A_3={}&B_1B_2B_3
+R_1B_2B_3+B_1R_2B_3+B_1B_2R_3\\
&+R_1R_2B_3+R_1B_2R_3+B_1R_2R_3
+R_1R_2R_3.
\end{aligned}
\tag{3}
\]

These are identities of labeled chain expressions, with the inherited joint prescription at every polar incidence. They do not factor the physical source or prescribe independently collapsed residues at an intersecting corner.

For \(n\) original roots, symmetrizing the Boolean expansion and retaining the original \(1/n!\) gives

\[
\boxed{
\frac{A^n}{n!}
\equiv
\sum_{k=0}^{q}
\frac{R^kB^{n-k}}{k!(n-k)!}.
}
\tag{4}
\]

Every coefficient in (4) is the original coefficient: \(\binom nk/n!=1/[k!(n-k)!]\). The truncation uses only the supplied capacity identity. It is valid for the full coupled source and the entire Fourier factor on the original roots.

The same reassembly follows directly from the finite polynomial. Its exact coefficients in the \(R,B\) variables are

\[
\boxed{
\mathcal P_{n,q}(A,B)
=
\sum_{k=0}^{q}
\frac{q!m!}{k!(n-k)!}\,R^k B^{q-k}.
}
\tag{5}
\]

For example, at \(q=2\),

\[
\mathcal P_{m+2,2}(A,B)
=R^2+\frac{2}{m+1}RB
+\frac{2}{(m+1)(m+2)}B^2.
\tag{6}
\]

Multiplication by \(B^m/(2!m!)\) gives exactly the \(k=2,1,0\) terms of (4). Thus the reassembly does not discard a bulk or partial-capture term in favor of a maximal closed cycle.

## Signed core of variable rank

For the term indexed by \(k\), put

\[
r_k=n-k=N-D-k,\qquad
W=(w_1,\ldots,w_k),\qquad
E=(e_1,\ldots,e_D).
\tag{7}
\]

Here \(W\) consists of original-root coordinates on \(R\), not newly defined auxiliary variables. Let \(v(x)=e^{2\pi ix}\), and keep the original symmetric physical source \(F_N=e^{R_N}B_N\).

Define the still-signed core

\[
\begin{aligned}
\mathcal B^{(k)}_{r_k,\lambda}(W,E)
={}&\frac1{r_k!}
\int_{B^{r_k}}K_{r_k}(v(Y))
\prod_{\substack{y\in Y\\z\in v(W)\sqcup E}}
Q(v(y)/z)\\
&\qquad\qquad\times
F_N(v(Y),v(W),E)
e^{2\pi i\lambda\sum_{y\in Y}y}\,d^{r_k}Y.
\end{aligned}
\tag{8}
\]

Then the original fixed-auxiliary fiber is exactly

\[
\boxed{
\Phi_{n,\lambda}(E)
=
\sum_{k=0}^{q}\frac1{k!}
\int_{R^k}
K_{D+k}(v(W),E)
e^{2\pi i\lambda\sum_{i=1}^k w_i}
\mathcal B^{(k)}_{r_k,\lambda}(W,E)\,d^kW.
}
\tag{9}
\]

The original auxiliary polynomial \(P_D\), its \(1/D!\), the closed mean current, and every scalar or abelian factor remain outside (9) with their original coefficients. Equation (9) holds on the same generic external patches as the finite-fiber identity, and its continuation at boundary contacts must use that inherited joint prescription.

The exact source factorization in (8) gives

\[
r_k\ge N-3D,\qquad
M_{\rm exc}=D+k\le3D.
\tag{10}
\]

The \(B^{q-k}\) factors have merely been reassociated with the existing \(B^m\) core. No new smaller-rank physical source is substituted. In particular, the Fourier sum still runs over precisely the original \(n\) original-root labels, including the \(k\) variables in \(W\).

The number of possible \(k\) is \(q+1\), and the normalization in (9) introduces no uncanceled factorial or binomial coefficient. Uniform signed-core bounds over \(r_k\ge N-3D\), with \(D+k=O(D)\) external slots, can therefore be summed with the same allowed \(O(D\log N)\) coefficient budget.

## What endpoint incidence cancels

Every explicit root factor in (9) obeys

\[
\partial R=\partial A-\partial B=0.
\tag{11}
\]

Consequently, before angular subdivision and with the auxiliary closed polynomial retained, the explicit exceptional chain

\[
\Gamma_k=R^k\times P_D
\tag{12}
\]

has no bare original-root endpoint boundary. At the level of labeled products, the endpoint faces of the \(A\) part and the complete \(B\) part of each \(R\) cancel with opposite orientations. This is the concrete incidence cancellation supplied by the Boolean expansion.

After a common angular subdivision, its artificial side faces still have to be matched. At polar contacts, the inherited joint indentation and all its corner pieces remain part of the current. Thus (11) is not permission to replace the actual joint current by separately specialized residue products.

For a coherent further transport of the complete \(\Gamma_k\), the \(H\partial\Gamma_k\) term receives no contribution from these canceled explicit-root endpoints. This improves the boundary bookkeeping compared with treating every \(A^{q-j}B^j\) monomial separately.

The retained core in (8) is still relative. Its physical \(B\) endpoints have not canceled, and any raw original root marked by a later capture retains that same \(B\) path. The stopped-component construction can be applied with \(D+k\) initially exposed physical slots. Its same generic counting argument gives at most \(D\) additional marked original roots:

\[
M_{\rm exc}^{\rm stopped}\le D+k+D\le4D,
\qquad
r_k-p\ge N-4D.
\tag{13}
\]

The normal motion remains one-sided. Every point of \(A\), \(B_\sigma\), and hence the support of \(R\), has nonnegative damping height. A negative chain coefficient does not change that support statement. The same representative-based positive translation and stopping rule therefore preserve the original Fourier sign.

The source/core interface is correspondingly precise. The already supplied boundary-row and normalized-jet estimates may be used at ranks \(r_k-p\ge N-4D\) with \(O(D)\) flavors and with the original \(F_N\). They do not, just from these counts, turn the remaining core period into a holomorphic source on a full exceptional annulus. Its inherited boundary contacts and affine kernel still have to be handled.

## Why this is not the broad annular class

The obstruction can be stated using the actual geometry of \(R\), rather than a generic affine-homology example.

Under \(v(x)=e^{2\pi ix}\), the closed path \(R=A-B\) maps to the boundary of a compact annular-sector rectangle contained in the central angular wedge. Let \(\mathcal R\) be that region, and write \(\operatorname{wind}_R\) for winding about its multiplicative boundary \(v(R)\). It does not contain zero, and its boundary has winding number zero about zero.

Let \(C\) be any full auxiliary circle of the annular polynomial. For each scalar multiplier
\(s\in\{t,u,t^{-1},u^{-1}\}\), the curve \(sC\) winds once about zero. Suppose that the ordinary product \(R\times C\) avoids the corresponding root-auxiliary pole divisor. Then \(sC\) is disjoint from \(R\), so

\[
e\longmapsto \operatorname{wind}_R(se)
\tag{14}
\]

is constant along the connected circle \(C\). That constant is zero. Indeed, \(sC\) cannot lie inside the contractible region \(\mathcal R\) avoiding zero, since a closed curve contained there has winding number zero about zero. For a round circle, one can also see directly that it has points outside the central angular wedge.

It follows that every scalar node \(se\), \(e\in C\), lies outside \(\mathcal R\). Apply this argument to each auxiliary circle and each scalar image. There are no scalar poles between two original-root coordinates in the central wedge. Hence, if the remaining source is holomorphic in the root variable on \(\mathcal R\), Cauchy's theorem gives

\[
\boxed{
\int_{v(R)}
\left[\prod_{\text{physical spectators }z}Q(w/z)\right]
H(w)\,\frac{dw}{w}=0
}
\tag{15}
\]

for an ordinary product geometry that is clear for every auxiliary point. The original real-\(\lambda\) Fourier factor is holomorphic on the fixed logarithm branch of this contractible region, so it can remain inside \(H\).

In particular, a nonzero \(k\ge1\) term in (9) cannot be represented by the simple product of its unchanged contractible root loops with full auxiliary circles while avoiding every scalar divisor. Its nontrivial period uses joint pole incidence or a contour correction. The original physical source is unchanged in this argument.

The signed annular-block theorem instead integrates its marked roots over full common circles. Such a circle has a different winding class from \(R\). Replacing \(R\) by that circle, or by a difference of concentric full circles, requires the additional angular regions and their polar corrections. Closedness of (12) does not supply those corrections.

This does not say the complete exceptional current has zero period. The actual current has the inherited joint pole prescription precisely where the ordinary product in (15) would fail. The conclusion concerns a proposed pole-free product realization, not the completed current.

## Cauchy closure and its retained endpoint data

The same issue is visible in one coordinate before any absolute estimate. At fixed generic auxiliary data, a simple pole \(p(E)\) contributes to the \(R\)-period as

\[
\operatorname{wind}_R(p(E))\,
\operatorname*{Res}_{w=p(E)}\Omega(w;E).
\tag{16}
\]

Along a full auxiliary circle the winding coefficient selects a proper angular range whenever that pole enters the central rectangle. It changes exactly when the scalar image meets the actual horizontal or vertical part of \(R\). Thus eliminating the closed root variable transfers its original geometry to a clipped auxiliary current; it does not produce a globally holomorphic angular multiplier.

For the original relative root arc \(A\), the local Cauchy primitive has the familiar exact endpoint form

\[
\int_a^b\frac{f(w,E)}{w-p(E)}\,dw
=
f(p(E),E)
\bigl[\log(b-p(E))-\log(a-p(E))\bigr]
+G(E),
\tag{17}
\]

where the remainder is holomorphic on the local chart after the difference
\(f(w,E)-f(p(E),E)\) is divided by \(w-p(E)\). The formula retains the full source value at the physical pole. The analogous \(B\)-integral has the same endpoints with its inherited continuation, and their difference produces the winding coefficient in (16).

A closure using Cauchy kernels or logarithms is therefore possible only with these continuation data retained. The endpoint logarithms or winding jumps cannot be treated as a bounded holomorphic source on the annulus used by the signed-block theorem. No holomorphic angular projector can equal one on a nonempty open arc and zero on another open arc of the same connected annular neighborhood.

At multiple poles, grouped derivatives replace the simple residue in (16), but the boundary-incidence issue is unchanged. This is where the finite-affine relative-current estimate remains necessary after reassembly.

## What simultaneous cubical transport does not add

There is a second, purely coefficient-level reason not to infer the full outer-packet identity directly from the finite polynomial. Write

\[
J=B-A,\qquad B=A+J.
\]

Then

\[
\boxed{
\mathcal P_{n,q}(A,A+J)
=
\sum_{k=0}^{q}
(-1)^k
\frac{q!\,m\,(m+k-1)!}{k!\,n!}\,
A^{q-k}J^k.
}
\tag{18}
\]

To obtain (18), substitute \(B=A+J\) in the finite polynomial and use
\[
\frac{m}{m+j}=m\int_0^1 x^{m+j-1}\,dx.
\]
The coefficient of \(A^{q-k}J^k\) is
\[
(-1)^k\binom qk m
\int_0^1x^{m+k-1}(1-x)^{q-k}\,dx,
\]
which is the coefficient displayed in (18).

For \(q=2\), this reads

\[
\frac{2}{(m+1)(m+2)}A^2
-\frac{2m}{(m+1)(m+2)}AJ
+\frac{m}{m+2}J^2.
\tag{19}
\]

These are not the coefficients of a complete Boolean outer face \((A+J)^q\). Every coefficient through degree \(q\) is nonzero; the capacity relation removes only higher powers.

A simultaneous cubical deformation supplies consistent incidences and cancels internal subdivision faces. It does not change (18) into the missing outer-face coefficient pattern. For the stopped construction, later transports also act on the previously merged component, so they cannot simply be replaced by commuting independent coordinate translations after residues have already been taken.

The valid assembly accomplished here is (4)–(12): partial relative root factors return to the signed core, while the explicit root factors become closed. A further identity of the form
\(\Gamma_{\rm in}+L_{\rm total}=\Gamma_{\rm out}\), including its exact inner face, must still be supplied for any proposed broad affine packet. Equations (14)–(17) identify the concrete joint geometry that prevents bypassing that step in the present compact-root chart.
