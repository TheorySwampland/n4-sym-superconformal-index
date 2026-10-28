# Translation injection and macroscopic parity overlap

Date: 2026-10-28. Seventh analytic batch. Status: exact classical-cohomology injection, signed descendant-sector transport, and a macroscopic parity-overlap consequence, awaiting independent review. The unit entry and current report were reread in full. No quantum-survival assumption, numerical study, report edit, or commit is used.

Both holomorphic translations are injective on every nonvacuum piece of the complete classical relative cohomology. They preserve the actual collision/normal/high-flavor-depth remainder. Consequently opposite signed rectangular multiplicities at finitely separated charges can be moved to the same exact charge without changing parity. Combining this with the finite-offset two-saddle result in [collision-weight-parity.md](collision-weight-parity.md) gives exponentially large even and odd multiplicity spaces at one identical physical charge and flavor highest weight inside the retained kernel.

Translation also carries an explicitly defined signed subspace to angular-dressed intensive charges. Its signed coefficient rate is evaluated there. This does not bound the full index from below: the complementary cohomology at the destination remains allowed to cancel it.

## Complete coefficient action

Use

\[
A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3),
\qquad
C_N=C^\bullet(\mathfrak{sl}_N[A],\mathfrak{sl}_N;\mathbb C),
\qquad H_N=H^\bullet(C_N).
\tag{1}
\]

For a coefficient generator \(\xi_{r,s,I}\), associated with
\(z_+^rz_-^s\theta_I\), write

\[
d_A=r+s+|I|.
\]

The generator with \((r,s,I)=(0,0,\varnothing)\) is absent. Its parity is \(1+|I|\), and its original weight is \(p^rq^sx_I\), with \(pq=x_1x_2x_3\).

Derivations of \(A\) preserve the constant Lie subalgebra and therefore induce operators on the relative complex. In particular, \(\partial_{z_+}\) need not preserve the augmentation ideal, but it does preserve the constant subalgebra, which is the condition needed for relative cochains. With coefficient-action signs chosen consistently, the projective vector fields

\[
\partial_{z_+},\qquad z_+E_A,\qquad E_A+z_+\partial_{z_+},
\qquad
E_A=z_+\partial_{z_+}+z_-\partial_{z_-}
+\sum_i\theta_i\partial_{\theta_i}
\tag{2}
\]

give even cochain operators

\[
\begin{aligned}
P_+\xi_{r,s,I}&=(r+1)\xi_{r+1,s,I},\\
K_+\xi_{r,s,I}&=-(d_A-1)\xi_{r-1,s,I},\\
H_+\xi_{r,s,I}&=(2r+s+|I|)\xi_{r,s,I}.
\end{aligned}
\tag{3}
\]

The second line is zero when \(r=0\). It also vanishes on the primitive current \(\xi_{1,0,\varnothing}\), so it never produces the omitted constant ghost. Extend (3) by the ordinary derivation rule on the coefficient superalgebra. These operators commute with the CE differential and preserve constant-group invariants.

Directly from (3),

\[
\boxed{
[P_+,K_+]=H_+,
\qquad [H_+,P_+]=2P_+,
\qquad [H_+,K_+]=-2K_+.}
\tag{4}
\]

The corresponding operators for \(z_-\) are

\[
\begin{aligned}
P_-\xi_{r,s,I}&=(s+1)\xi_{r,s+1,I},\\
K_-\xi_{r,s,I}&=-(d_A-1)\xi_{r,s-1,I},\\
H_-\xi_{r,s,I}&=(r+2s+|I|)\xi_{r,s,I},
\end{aligned}
\tag{5}
\]

with the same commutators. The two translation operators commute with one another.

In fine bookkeeping degree \((n_1,n_2,n_3;r,s)\), their Cartan weights are

\[
h_+=2r+s+|n|,
\qquad h_-=r+2s+|n|.
\]

After the original quotient, \(a_i=n_i+s\) and \(v=a_4=r-s\), so

\[
\boxed{
h_+(a)=a_1+a_2+a_3+2v,
\qquad
h_-(a)=a_1+a_2+a_3+v.}
\tag{6}
\]

In particular, these weights are constant along each original index line; no extra fine grading is retained in (6).

## Injection theorem

Every cochain has nonnegative \(H_+\) and \(H_-\) weight, and only the vacuum has weight zero. Equivalently, the original support conditions \(a_i\ge0\), \(a_i+v\ge0\) imply \(h_\pm(a)>0\) for every nonzero supported charge. The operators \(K_\pm\) lower the positive physical grade by three, so they act locally nilpotently on the cohomology.

Let \(u\in H_N\) have \(H_+\)-weight \(h>0\), and suppose \(P_+u=0\). Choose the largest \(m\) for which \(K_+^m u\ne0\). The \(\mathfrak{sl}_2\) identity from (4) gives

\[
P_+K_+^{m+1}u=(m+1)(h-m)K_+^m u.
\tag{7}
\]

The left side vanishes. Therefore \(h=m\), but then \(K_+^m u\) has weight \(h-2m=-h<0\), which is impossible. The same argument applies to (5). Hence

\[
\boxed{P_+,P_-\text{ are injective on every nonvacuum part of }H_N.}
\tag{8}
\]

This proof is algebraic. It does not use a Hilbert-space inner product, a quantum non-renormalization statement, or an assumption that a classical class remains in the exact BPS spectrum.

The translations have original weights

\[
\operatorname{wt}(P_+)=p,
\qquad \operatorname{wt}(P_-)=q=x_1x_2x_3/p.
\tag{9}
\]

Thus \(P_+^rP_-^s\) is injective and parity preserving, with charge shift

\[
(s,s,s,r-s).
\tag{10}
\]

## Actual retained kernel

Let \(\mathcal J_N\) be the collision/normal subspace of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md). Its defining Levi restrictions commute with (3) and (5), because they act on color indices. Its normal ideals are also preserved: a translation or lowering operator changes the mode of one coefficient matrix without changing its color indices or the number of off-block factors. Consequently \(\mathcal J_N\) is stable under \(P_\pm\) and \(K_\pm\).

For a physical flavor partition \(\lambda\) and spin difference \(v\), the translations act as

\[
\begin{aligned}
P_+:(\lambda,v)&\longmapsto(\lambda,v+1),\\
P_-:(\lambda,v)&\longmapsto(\lambda+(1,1,1),v-1).
\end{aligned}
\tag{11}
\]

They commute with \(SL_3\) flavor. The determinant shift in the second line comes solely from the original balance relation.

For effective determinant depth

\[
d_{\rm fl}(\lambda,v)=\min(\lambda_3,\lambda_3+v),
\]

neither line of (11) decreases the depth. Therefore the actual high-depth subspace

\[
\mathcal J_N^{\rm hi}=P_{>D_N}\mathcal J_N
\tag{12}
\]

is stable under both translations. The lowering operators need not preserve its lower depth boundary; this does not affect injectivity, which was proved in the ambient cohomology.

Thus every map used below is an injection into the actual retained collision/normal/high-depth kernel, including its full derivative completion.

## Same-charge parity overlap

The finite-offset result of [collision-weight-parity.md](collision-weight-parity.md) supplies the following input at a fixed sufficiently large ordinary-core density

\[
\alpha_0=(a_0,a_0,a_0,0),\qquad S_0>0.
\tag{13}
\]

For a fixed finite integer \(Q\), integers \(k_N/N^2\to a_0\), and a constant \(c>0\), every sufficiently large rank has offsets \(q_+(N),q_-(N)\in\{0,\ldots,Q\}\) such that

\[
\begin{aligned}
m_{\mathcal J_N^{\rm hi}}((k_N+q_+)^3,0)
&\ge cN^{-9}e^{(N^2-1)S_0},\\
m_{\mathcal J_N^{\rm hi}}((k_N+q_-)^3,0)
&\le-cN^{-9}e^{(N^2-1)S_0}.
\end{aligned}
\tag{14}
\]

That companion derives (14) from the inherited complete two-saddle formula and the strictly smaller quotient error. Both signs concern actual signed cohomological multiplicities; neither is inferred from an unsigned count.

Apply the even injective operator

\[
(P_+P_-)^{Q-q}
\tag{15}
\]

to the source rectangle at offset \(q\). Equation (11) puts every such image in the same exact physical representation

\[
\lambda_N^\dagger=(k_N+Q,k_N+Q,k_N+Q),\qquad v=0.
\tag{16}
\]

The rectangle is a one-dimensional determinant representation, so its multiplicity space is also an actual fixed-four-charge subspace. The positive signed multiplicity in (14) implies an even population at least that large. The negative one implies an odd population at least that large. Injection in (15) preserves these lower bounds. Therefore

\[
\boxed{
\begin{aligned}
\dim\bigl(\mathcal J_N^{\rm hi}\bigr)^{\rm even}_{\lambda_N^\dagger,0}
&\ge cN^{-9}e^{(N^2-1)S_0},\\
\dim\bigl(\mathcal J_N^{\rm hi}\bigr)^{\rm odd}_{\lambda_N^\dagger,0}
&\ge cN^{-9}e^{(N^2-1)S_0}.
\end{aligned}}
\tag{17}
\]

The subscripts in (17) denote the rectangular isotypic multiplicity space, not all weights from other flavor representations at the same electric charge. Thus the opposite parities coincide in both the exact flavor highest weight and the exact original four charges.

If \(b_N,f_N\) are these two dimensions, the number of states removed in taking the Euler difference is

\[
b_N+f_N-|b_N-f_N|=2\min(b_N,f_N).
\]

Equation (17) gives the actual cancellation lower bound

\[
\boxed{
b_N+f_N-|b_N-f_N|
\ge2cN^{-9}e^{(N^2-1)S_0}.}
\tag{18}
\]

This rules out one-parity cohomology at those weights inside the macroscopic retained kernel itself. It is stronger than the earlier Cartan-visible examples. It does not prove that cancellation lowers the exponential rate relative to the unknown unsigned dimension: both parity populations and their surviving difference may have the same rate.

The bounded compatibility proof in [collision-parity-pressure.md, equations (10a)–(10e)](collision-parity-pressure.md) also transfers these already aligned populations to the intersection with the flavor-invariant complete nilpotent-slice kernel at centralizer scale \(o(N^2/\log N)\). Its ordinary quotient has only \(\exp[o(N^2)]\) dimension in every fixed quadratic prefix. Exact parity and flavor projection therefore subtract only that amount from each lower bound in (17). This uses intersection after alignment, and asserts no preservation of the additional kernel by translations.

## Signed image at an angular-dressed density

Fix \(\rho,\sigma\ge0\), and choose nonnegative integers \(r_N,s_N\) with
\(r_N/N^2\to\rho\), \(s_N/N^2\to\sigma\). Define the following actual subspace, using the whole finite rectangle band:

\[
\mathcal T_N^{\rho,\sigma}
=\bigoplus_{q=0}^{Q}
P_+^{r_N}P_-^{s_N}
\bigl(\mathcal J_N^{\rm hi}\bigr)_{(k_N+q)^3,0}.
\tag{19}
\]

The source terms in (19) are isotypic subspaces. Their images lie at distinct charges, so the displayed sum is direct. By (8), their signed multiplicities are exactly the original source multiplicities:

\[
\boxed{
m_{\mathcal T_N^{\rho,\sigma}}
\left((k_N+q+s_N)^3,r_N-s_N\right)
=m_{\mathcal J_N^{\rm hi}}((k_N+q)^3,0).}
\tag{20}
\]

They approach the new intensive density

\[
\boxed{
\alpha_{\rho,\sigma}
=(a_0+\sigma,a_0+\sigma,a_0+\sigma,\rho-\sigma).}
\tag{21}
\]

This is the angular-dressing cone of the original core point: \(P_+\) adds the first angular charge and \(P_-\) adds the second. For nonzero \((\rho,\sigma)\), it differs from \(\alpha_0\). The complete source-band asymptotic and (20) give

\[
\boxed{
s_-^{\mathcal T}(\alpha_{\rho,\sigma})
=s_+^{\mathcal T}(\alpha_{\rho,\sigma})=S_0.}
\tag{22}
\]

This evaluates signed multiplicities of an explicitly defined cohomological subspace at the destination. In particular, it is more than survival of individual classes or a lower bound on an unsigned dimension. It uses the full original source multiplicity, with all balanced derivative sectors already assembled.

The aligned even and odd populations in (17) can also be translated by these same powers. Thus the cancellation lower bound (18) holds at exact charges approaching every \(\alpha_{\rho,\sigma}\) as well.

## Limit of the transport

The original coefficient at the destination includes the complementary cohomology
\(\mathcal J_N^{\rm hi}/\mathcal T_N^{\rho,\sigma}\), as well as the already controlled exterior quotient. Nothing here bounds the Euler character of that complement. An injective parity-preserving map of signed spaces does not make its signed dimension a lower bound for the larger space.

Accordingly, (22) is a new-density signed-subspace theorem, not a new equality region or a lower bound for the full index. Its possible cancellation against the complement remains the precise missing step. The construction also does not move a single electric coordinate: a scalar-dressed plateau would require a different injective operation or an independent cancellation estimate for scalar multiplication.
