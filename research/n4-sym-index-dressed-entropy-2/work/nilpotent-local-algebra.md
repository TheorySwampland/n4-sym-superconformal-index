# Nilpotent local algebra and the actual restriction image

Date: 2026-10-28. Seventh analytic batch. Status: exact local character and completed restriction-image bound, awaiting independent review. The entry and current report were read in full. No numerical search, report edit, or commit was performed.

Evaluation at a nilpotent scalar gives an actual graded map from the original cohomology to an unprojected differential graded fiber. A finite filtration reduces its dimension estimate to the kernel and cokernel of the nilpotent adjoint map. Their common dimension is the Jordan centralizer dimension. Keeping every derivative and positive-mode ghost, the complete common image over partitions with centralizer dimension at most \(N^2/10\) has benchmark local rate below \(6.05\), and full Gaussian rate below \(6.073\) for \(\kappa\ge16\).

This is a bound on a genuine quotient of the original cohomology. It is not an Euler decomposition into nilpotent strata. The exact signed Euler factor of each unprojected fiber is also obtained, but it is not the Euler factor of the image of original cohomology. Nilpotent normal extensions can be invisible under fiber evaluation; the companion [formal-slice construction](nilpotent-derived-slice.md) retains all those normal orders under a smaller centralizer-size hypothesis.

## Local algebra and stabilizer

Fix a partition \(\lambda=(\lambda_1,\ldots,\lambda_k)\vdash N\). Let \(e_\lambda\) be the nilpotent scalar with these Jordan block sizes. Equivalently,

\[
V_\lambda=\bigoplus_{a=1}^k
\mathbb C[t]/(t^{\lambda_a}),
\qquad
E_\lambda=\operatorname{End}_{\mathbb C[t]}(V_\lambda).
\tag{1}
\]

The dimension is

\[
\boxed{
c_\lambda:=\dim E_\lambda
=\sum_{a,b}\min(\lambda_a,\lambda_b)
=\sum_{r\ge1}(\lambda'_r)^2.}
\tag{2}
\]

Indeed, a homomorphism from \(\mathbb C[t]/(t^B)\) to \(\mathbb C[t]/(t^A)\) is determined by the image of one generator, which must be annihilated by \(t^B\); that space has dimension \(\min(A,B)\). The final identity follows by counting, for each \(r\), the ordered pairs of blocks of length at least \(r\).

If \(m_r\) is the multiplicity of the block length \(r\), then

\[
E_\lambda/\operatorname{rad}E_\lambda
\cong\prod_{r:m_r>0}\operatorname{Mat}_{m_r}(\mathbb C).
\tag{3}
\]

The quotient keeps the constant coefficient of the maps between equal-length summands. All maps mixing different lengths, together with positive powers of \(t\) within each length, form the radical. This can be seen from their action on the successive indecomposable summands and their simple tops.

The center of \(E_\lambda\) is \(\mathbb C[e_\lambda]\), of dimension \(\lambda_1\). To check this directly, a central element commutes with each block projection, with every endomorphism of a block, and with every inter-block homomorphism. It is consequently a polynomial on each Jordan block, and the inter-block maps force the polynomials to agree modulo every shorter block length.

The traceless Lie centralizer has dimension

\[
\mathfrak e_\lambda=E_\lambda\cap\mathfrak{sl}_N,
\qquad
\dim\mathfrak e_\lambda=c_\lambda-1.
\tag{4}
\]

Its group centralizer has a reductive quotient obtained from \(\prod_r GL_{m_r}\) by the determinant condition \(\prod_r\det(g_r)^r=1\). Its unipotent radical has dimension \(c_\lambda-\sum_r m_r^2\). In particular, for the principal partition \((N)\), the Lie centralizer is abelian of dimension \(N-1\), while the connected group centralizer is unipotent. No exactness of invariants under that centralizer is used below.

## Actual differential graded fiber

Let \(\mathscr S_N\) be the unprojected polynomial superalgebra of all coefficient matrices in the original relative current complex. Thus

\[
C_N=\mathscr S_N^{SL_N},
\qquad H_N=H^\bullet(C_N).
\tag{5}
\]

There is no constant current ghost, while every positive derivative ghost is included. The complete differential is the coefficient form of

\[
\begin{aligned}
Qc&=\tfrac12[c,c],&
QX_i&=[c,X_i],\\
Q\Psi_i&=[c,\Psi_i]+[X_j,X_k],&
QF&=[c,F]+\sum_i[X_i,\Psi_i],
\end{aligned}
\tag{6}
\]

as recorded in [collision-dt-identification.md](collision-dt-identification.md). In particular, \(\Phi=X_1(0)\) is closed. Its matrix entries therefore generate a differential-stable evaluation ideal, and

\[
\mathscr B_\lambda
=
\mathscr S_N/(\Phi-e_\lambda)
\tag{7}
\]

is a genuine dg algebra. Inclusion of invariants followed by evaluation gives a map

\[
C_N\longrightarrow\mathscr B_\lambda,
\qquad
\rho_\lambda^{\rm nil}:H_N\longrightarrow
H^\bullet(\mathscr B_\lambda).
\tag{8}
\]

The target is deliberately unprojected. The image is invariant under the stabilizer of \(e_\lambda\), but enlarging it to the whole target is only an upper-bound step. We neither replace the original gauge quotient by ordinary invariants of a nonreductive centralizer nor omit the original based-current ghosts.

## Original charge action after evaluation

Choose a basis \(v_{a,r}\), \(0\le r<\lambda_a\), in which \(e_\lambda v_{a,r}=v_{a,r-1}\), with \(v_{a,-1}=0\). Let

\[
d_\lambda(x)v_{a,r}=x^r v_{a,r}.
\tag{9}
\]

Then \(d_\lambda(x)e_\lambda d_\lambda(x)^{-1}=x^{-1}e_\lambda\). Compose the physical scalar scaling by \(x=x_1\) with this gauge conjugation. The resulting action fixes the evaluation point and defines the original scalar charge on (7). It may be viewed as \(GL_N\) conjugation, since its scalar part acts trivially and hence also acts trivially on the original \(SL_N\)-invariant domain.

The other independent variables remain \(u=x_2\), \(v=x_3\), and \(p=y\), with \(q=xuv/p\). On the invariant domain the extra conjugation has no effect. Consequently (8) preserves the original four-charge grading exactly; it does not replace that grading by a new physical charge.

For bookkeeping one may also retain a block-center variable \(z_a\). Set

\[
P^+=\sum_a z_a S_{\lambda_a}(x),\qquad
P^-=\sum_b z_b^{-1}S_{\lambda_b}(x^{-1}),\qquad
S_A(x)=1+x+\cdots+x^{A-1}.
\tag{10}
\]

The compensated character of the full matrix space is \(P^+P^-\). The traceless character is \(P^+P^--1\).

## Kernel and cokernel character

With \(A=\lambda_a\), \(B=\lambda_b\), and \(m=\min(A,B)\), the character of the homomorphisms commuting with \(e_\lambda\) from block \(b\) to block \(a\) is

\[
\mathcal A_{ab}
=\frac{z_a}{z_b}\,x^{1-B}S_m(x).
\tag{11}
\]

A commuting map is determined by the image of the highest basis vector \(v_{b,B-1}\); it can be any linear combination of \(v_{a,0},\ldots,v_{a,m-1}\). These maps have precisely the weights in (11).

Define

\[
\mathcal A_\lambda=\sum_{a,b}\mathcal A_{ab}-1,
\qquad
\mathcal B_\lambda
=x\,\mathcal A_\lambda^\vee,
\tag{12}
\]

where \(\vee\) reverses every \(x\) and center weight before the displayed factor \(x\) is inserted. The subtraction of one is the original traceless condition. The second character is the shifted cokernel character of the adjoint map. The trace pairing identifies its unshifted cokernel with the dual of its kernel.

Both characters in (12) have \(c_\lambda-1\) monomials counted with multiplicity. Every scalar exponent of \(\mathcal A_\lambda\) lies in \([1-N,0]\), and every exponent of \(\mathcal B_\lambda\) lies in \([1,N]\). Their exact virtual difference is

\[
\boxed{
\mathcal A_\lambda-\mathcal B_\lambda
=(1-x)(P^+P^--1).}
\tag{13}
\]

For each ordered block pair, (13) is the elementary telescoping identity

\[
(1-x)S_A(x)S_B(x^{-1})
=
x^{1-B}S_m(x)
-x^{A-m+1}S_m(x).
\tag{14}
\]

For the principal partition in \(SU(N)\),

\[
\mathcal A_{(N)}=\sum_{r=1}^{N-1}x^{-r},
\qquad
\mathcal B_{(N)}=\sum_{r=2}^{N}x^r.
\tag{15}
\]

Thus the equality of the centralizer dimension (2) with the scalar-string endpoint mass has a precise local explanation: the two endpoints are the kernel and shifted cokernel of the nilpotent adjoint map.

## Finite filtration with the complete source

Use the original nonnegative transverse degree

\[
D=a_2+a_3+a_4.
\tag{16}
\]

After \(\Phi\) has been evaluated, every remaining coefficient generator has \(D\ge1\). At fixed \(D\), only finitely many derivative modes occur, and any monomial contains at most \(D\) remaining letters. Filter (7) by their number. The linear part of (6) pairs

\[
\begin{array}{c|c|c}
\text{source}&Q_{\rm lin}\text{ source}&\text{mode range}\\ \hline
X_1-\Phi&[c,e_\lambda]&r+s>0\\
\Psi_3&[e_\lambda,X_2]&r,s\ge0\\
\Psi_2&[X_3,e_\lambda]&r,s\ge0\\
F&[e_\lambda,\Psi_1]&r,s\ge0 .
\end{array}
\tag{17}
\]

Every other term increases the number of positive-\(D\) letters. The filtration is finite in each transverse degree. Its first cohomology page is the free polynomial/exterior algebra on the kernel and cokernel of these four linear pairs. This follows by splitting each finite matrix complex into its cohomology and contractible linear pairs; a contractible polynomial/exterior pair contracts in characteristic zero. No nonlinear term is discarded in passing from that page to the original cohomology: the finite spectral sequence gives a coefficientwise dimension upper bound.

Put

\[
h=
\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}
=
\frac{u+v-uv}{(1-p)(1-q)}
-\left(\frac1{(1-p)(1-q)}-1\right).
\tag{18}
\]

The last parenthesis is the entire positive-mode ghost tower. The first three terms represent the two scalar towers and the pair-fermion tower. Equation (17) gives the surviving virtual character

\[
\boxed{\mathfrak l_\lambda
=h(\mathcal A_\lambda-\mathcal B_\lambda).}
\tag{19}
\]

All derivative modes and the single \(SU(N)\) subtraction remain in (19).

Since the target has finite pieces at fixed transverse and scalar degrees, its signed Euler series is exact:

\[
\boxed{
\operatorname{sch}H^\bullet(\mathscr B_\lambda)
=\operatorname{sch}\mathscr B_\lambda
=\operatorname{PE}\!\left[
h(\mathcal A_\lambda-\mathcal B_\lambda)\right].}
\tag{20}
\]

This is an equality in the completion by positive \(D\), allowing the finite negative scalar support at each \(D\). It can be seen either from Euler invariance of the finite filtration or directly from the cochain character after the constant scalar entries have been evaluated.

The factor in (20) is exactly the source factor
\(\operatorname{PE}[h(1-x)(P^+P^--1)]\) in [signed-contact-assembly.md](signed-contact-assembly.md). The full scalar-string term additionally has its determinant, exterior center prescription, continuation sign, normalization, and global sum. None of those data follows from (20), so this local equality does not identify a nilpotent cohomology image with an individual completed string contribution.

## Ordinary dimension majorant

At \(|u|=|v|=|p|=|q|=t<1\), the ordinary number of letters underlying \(h\), with their parities forgotten, is

\[
b_h(t)
=
\frac{2t+t^2}{(1-t)^2}
+\left(\frac1{(1-t)^2}-1\right)
=\frac{4t}{(1-t)^2}.
\tag{21}
\]

In particular, this count keeps the ghost tower instead of bounding its rational numerator term by term. There are two endpoint copies of dimension \(c_\lambda-1\). Replacing exterior factors by polynomial factors only for the dimension upper bound, define

\[
H(t)=4\sum_{m\ge1}
\frac{t^m}{m(1-t^m)^2}.
\tag{22}
\]

The finite spectral sequence and its first-page cochain algebra give

\[
\boxed{
\sum_a\dim H^\bullet(\mathscr B_\lambda)_a\,
t^{a_2+a_3+a_4}
\le
\exp[2(c_\lambda-1)H(t)]
\quad\text{at scalar coefficient radius one}.}
\tag{23}
\]

The sum counts all center weights, so it also bounds the center-invariant image. Equation (23) is an ordinary-dimension bound, not the modulus of the signed factor (20).

Every remaining generator in the fiber has scalar exponent at least \(-(N-1)\) and transverse degree at least one. Its additional physical scalar exponent from \(q=xuv/p\) is nonnegative. Therefore the complete cochain and cohomology arrays satisfy

\[
\operatorname{val}_x[\mathscr B_\lambda]_D
\ge-(N-1)D.
\tag{24}
\]

Fix \(\tau>0\), put \(r_N=e^{-\tau/N^2}\), and set
\(t_N'=t r_N^{-(N-1)}\). For all sufficiently large ranks, \(t_N'<1\). Equations (23)–(24) imply the full weighted bound

\[
\boxed{
\sum_a\dim H^\bullet(\mathscr B_\lambda)_a\,
r_N^{a_1}t^{a_2+a_3+a_4}
\le
\exp[2(c_\lambda-1)H(t_N')].}
\tag{25}
\]

There is no truncation of either scalar or transverse tails in (25). Unlike a completed string term, the present fiber has no scalar determinant denominator to restore.

## Common image and original rate

For a rank-dependent selection \(\mathcal L_N\) of nilpotent partitions, define the actual common image

\[
V_N^{\rm nil}
=
\operatorname{im}\left[
H_N\longrightarrow
\bigoplus_{\lambda\in\mathcal L_N}
H^\bullet(\mathscr B_\lambda)\right],
\qquad
v_N^{\rm nil}(a)=\operatorname{sdim}(V_N^{\rm nil})_a.
\tag{26}
\]

The map is the collection of (8), with the compensated action (9). It preserves the original grading, so (26) is an ordinary finite-graded quotient of \(H_N\). Its kernel and image give an exact signed decomposition of the original coefficient.

There are at most \(2^{N-1}\) partition types. Write
\(c_N^{\max}=\max_{\lambda\in\mathcal L_N}c_\lambda\), with an empty selection giving the zero image. The direct-sum dimension upper bound from (25) proves

\[
\boxed{
\sum_a|v_N^{\rm nil}(a)|r_N^{a_1}t^{a_2+a_3+a_4}
\le
2^{N-1}\exp[2(c_N^{\max}-1)H(t_N')].}
\tag{27}
\]

All overlaps are retained in the single common image; the direct sum is used only as an upper bound. If \(c_N^{\max}/N^2\le\delta+o(1)\), then

\[
\boxed{
s_+^{V^{\rm nil}}(\alpha)
\le
\max\left\{0,\inf_{0<t<1}
\left[-(\alpha_2+\alpha_3+\alpha_4)\log t
+2\delta H(t)\right]\right\}.}
\tag{28}
\]

The scalar Cauchy cost is \(O(1)\) on a quadratic-charge window and disappears after division by \(N^2\). The window has only polynomially many lattice points.

The full Gaussian estimate follows directly from (27). With
\(\eta=-\log t\) and
\(\ell_N=(\tau/N^2,\eta,\eta,\eta)\), complete the square:

\[
\sup_a\left[
\ell_N\cdot a-\frac{\kappa}{N^2}|a-N^2\alpha|_2^2
\right]
=N^2\left[
\ell_N\cdot\alpha+\frac{|\ell_N|_2^2}{4\kappa}
\right].
\tag{29}
\]

The weighted \(\ell^2\) norm is at most its weighted \(\ell^1\) norm. Thus the complete added-one Gaussian upper pressure of (26) obeys

\[
\boxed{
g_\kappa^{V^{\rm nil},+}(\alpha)
\le
\max\left\{0,\inf_{0<t<1}
\left[
-(\alpha_2+\alpha_3+\alpha_4)\log t
+2\delta H(t)
+\frac{3(\log t)^2}{4\kappa}
\right]\right\}.}
\tag{30}
\]

This controls every original charge, in the prescribed rank order, without a Gaussian cutoff. For \(c_N^{\max}=o(N^2)\), first fix \(t\), use (27), and then let \(t\uparrow1\) after the rank limit. Both error rates are zero. In that case removing the common image preserves both original local rates and every fixed-strength Gaussian rate.

## Evaluated small-centralizer exclusion

Select

\[
\mathcal L_N=
\{\lambda\vdash N:c_\lambda\le N^2/10\}.
\tag{31}
\]

At \(t=1/2\), the first three terms of (22) are \(8\), \(8/9\), and \(32/147\). For \(m\ge4\), use \(s=2^{-m}\le1/16\), hence
\(4s/(1-s)^2\le(1024/225)s\), and
\(\sum_{m\ge4}2^{-m}/m\le1/32\). Consequently,

\[
\boxed{
H(1/2)
\le8+\frac89+\frac{32}{147}+\frac{32}{225}
=\frac{101968}{11025}<\frac{37}{4}.}
\tag{32}
\]

The final strict gap is \(37/4-101968/11025=53/44100\). These are rational calculations, not sampled asymptotics.

At \(\alpha_*=(5,3,3,0)\), equations (28), (30), and \(\log2<7/10\) give

\[
\boxed{
s_+^{V^{\rm nil}}(\alpha_*)
<6\log2+\frac{37}{20}
<\frac{121}{20}=6.05,}
\tag{33}
\]

and

\[
\boxed{
g_\kappa^{V^{\rm nil},+}(\alpha_*)
<
\frac{121}{20}+\frac{147}{400\kappa}
\le\frac{38867}{6400}<6.073<S_*,
\qquad\kappa\ge16.}
\tag{34}
\]

The local cap is also below \(S_*=\pi\sqrt{15}/2\). The elementary gravitational lower bound already recorded in [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) suffices for both strict comparisons.

The family (31) contains every partition with a block of length at least \(7N/10\), for all sufficiently large \(N\). Indeed, if its other blocks have total size \(R\le3N/10\), then

\[
c_\lambda\le N+R+R^2
\le\frac9{100}N^2+\frac{13}{10}N
<\frac1{10}N^2.
\tag{35}
\]

All spectator blocks and their linear kernel/cokernel interactions are included. This does not identify a longest Jordan block of an actual state: the statement concerns the common restriction image at all these chosen nilpotent matrices.

## Combination and limit

If \(\mathcal J_N\subset H_N\) is the sixth-batch cohomology remainder, define

\[
\mathcal J_N^{\rm nil}
=
\mathcal J_N\cap
\bigcap_{\lambda\in\mathcal L_N}
\ker\rho_\lambda^{\rm nil}.
\tag{36}
\]

The quotient \(H_N/\mathcal J_N^{\rm nil}\) embeds into
\(H_N/\mathcal J_N\oplus V_N^{\rm nil}\). Equations (33)–(34) therefore do not increase the existing coefficient ceiling \(6.071\) or Gaussian ceiling \(6.082\) for \(\kappa\ge16\). The new retained classes additionally vanish under all the nilpotent fiber restrictions in (31).

No nonzero image of the already-retained \(\mathcal J_N\) is established here. It may happen that a given restriction is already zero on that space. In particular, the small dimension and abelian Lie centralizer of a principal nilpotent do not alone prove that the complete discriminant-torsion kernel maps to zero or survives. Such a conclusion would require a full relative double-jet comparison; it is not inferred from a zero-mode Morse–Bott argument.

The companion [nilpotent-derived-slice.md](nilpotent-derived-slice.md) treats \(\Phi=e_\lambda+s\) with \(s\) in a full Slodowy normal slice. Its scalar weights are positive under the same compensation, while negative scalar depth of the positive-\(D\) alphabet remains bounded by \((N-1)D\). The slice-adic filtration consequently remains finite at every original charge. That note proves a zero-rate common-image result retaining all normal orders when \(c_\lambda=o(N^2/\log N)\).

Neither construction supplies a decomposition of the original cohomology into independently counted Jordan strata. Evaluation can lose normal extensions; formal slice restriction still requires a separate detection and gluing theorem before its kernel can be named as support on the complementary Jordan locus. Similarly, the exact local source factor (20) does not carry the full center contour or determinant measure of the original scalar-string assembly.

## Source and scope

* [signed-cohomology-complex.md](signed-cohomology-complex.md) supplies the original signed Euler complex and coefficient completion.
* [collision-dt-identification.md](collision-dt-identification.md) supplies the complete double-jet differential, including the original positive-mode ghosts.
* [signed-contact-assembly.md](signed-contact-assembly.md) supplies the independent completed scalar-string identity. Only its local source character is identified with (20); its global integration data are not transferred.
* [nilpotent-derived-slice.md](nilpotent-derived-slice.md) supplies the all-normal-order extension and its stricter small-centralizer condition.
* The local algebra basis, exact endpoint character, finite-filtration image bound, and evaluated constants (32)–(34) are derived in this note.

The macroscopic signed entropy remains unresolved. The new bounds concern exact original-cohomology restriction images and their controlled quotient errors, with all four original charges and all integer ranks retained.
