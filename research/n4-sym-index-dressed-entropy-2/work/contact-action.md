# Complete action on the repaired gauge contour

Date: 2026-10-28. Status: complete scalar-plus-Haar action bounds and a complete obstruction for the specified contact-Laplacian graph. The entry and current report were reread in full. Two analytic specialists developed the scalar-contact and Haar-action components; this was research delegation, not independent review. No numerical study was performed.

## Result

The full Haar and pure-scalar factor on the legal graph of [contour-flow.md](contour-flow.md) has an exact Cauchy-determinant representation. Polynomial separation from scalar poles gives a uniform \(\exp[O(N\log N)]\) bound on that entire factor. A sharper cylinder-kernel inequality retains its nonpositive quadratic energy with an explicit finite-rank diagonal correction. The complete regular source and SU factor remain present.

Nevertheless, the specified graph does not suppress the [zero-charge-residual witness](charge-residual-witness.md). There is a sequence of microscopic configurations whose empirical measure tends to that smooth positive density, but whose scalar-contact graph is connected. The large contact weights then force the displacement to be \(O(N^{-3})\). The complete deformed action retains the witness's leading energy, and a polynomial-width configuration box has only subquadratic volume cost. Consequently

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{TV}^{\rm def}_N(X_{*,N})
\ge\mathcal E_{1/2}(\theta_*,\rho_*)
>\frac{63}{32}.}
\tag{1}
\]

Adding the benchmark Cauchy weight gives

\[
6\log2+\limsup_N N^{-2}\log\operatorname{TV}^{\rm def}_N
>\frac{\pi\sqrt{15}}2+\frac{109}{5600}.
\tag{2}
\]

This excludes a phase-uniform upper estimate at the target rate by taking total variation on this same repaired graph. It is not a lower bound on the signed index. The obstruction holds along a specified rank subsequence; the contour identity and the full action upper inequalities hold at every admissible finite rank.

## Exact scalar and Haar factor

Put

\[
n=N^2,\quad \varepsilon=\tau/n,\quad
x=e^{-\varepsilon+i\theta},\quad
z_i=e^{i\zeta_i},\quad E_N=N(N-1)/2.
\]

The full scalar/Haar factor, including the SU Cartan subtraction, is

\[
\mathcal S_{N,x}(z)=
\frac{\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)}
{(1-x)^{N-1}\prod_{i\ne j}(1-xz_i/z_j)}.
\tag{3}
\]

The Cauchy determinant gives the exact identity

\[
\boxed{
\mathcal S_{N,x}(z)
=(1-x)x^{-E_N}
\det\left[\frac1{1-xz_i/z_j}\right]_{i,j=1}^{N}.}
\tag{4}
\]

Indeed, the Cauchy numerator contributes
\(x^{E_N}\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)\), and its denominator contains the \(N\) diagonal factors \((1-x)^N\). This proves (4), including its scalar power and singlet normalization.

If every ordered scalar denominator has modulus at least \(d_N>0\), Hadamard's inequality gives

\[
|\mathcal S_{N,x}|
\le |1-x|e^{\varepsilon E_N}N^{N/2}d_N^{-N}.
\tag{5}
\]

On the existing repair with inner contact width \(\varepsilon\), the pole-distance estimate gives \(d_N\ge\varepsilon/4\) for all sufficiently large ranks. Hence

\[
\frac{|\mathcal S_{N,x}|}{N!}
\le
\frac{2e^{\tau/2}(4/\tau)^N N^{5N/2}}{N!}
=\exp[O_\tau(N\log N)].
\tag{6}
\]

Unlike separate Taylor estimates for the Haar and scalar terms, (5) controls their complete product. It holds independently of eigenvalue collisions; a numerator zero only improves the estimate.

## Retained cylinder energy

The determinant bound can be sharpened without losing finite-rank control. On the cylinder \(\mathbb C/(2\pi\mathbb Z)\), let

\[
L(z)=\log|2\sin(z/2)|,
\qquad a=\theta+i\varepsilon,
\]
\[
K_a(z)=2L(z)-L(z+a)-L(z-a).
\tag{7}
\]

The unordered scalar/Haar pair logarithm is exactly

\[
\varepsilon+K_a(\zeta_i-\zeta_j).
\tag{8}
\]

Let \(\eta_\sigma\) be uniform probability on a Euclidean disk of radius \(\sigma\), periodized horizontally, and set

\[
L_\sigma=L*\eta_\sigma*\eta_\sigma,
\qquad
K_{a,\sigma}=2L_\sigma-L_\sigma(\cdot+a)-L_\sigma(\cdot-a).
\]

Take \(\sigma<\pi/4\) and suppose every shifted difference \(\zeta_i-\zeta_j\pm a\), including \(i=j\), has cylinder distance greater than \(2\sigma\) from zero. The shifted logarithms are harmonic on the averaging disks and are unchanged. The unshifted logarithm is subharmonic, so

\[
K_a(\zeta_i-\zeta_j)
\le K_{a,\sigma}(\zeta_i-\zeta_j)
\qquad(i\ne j).
\tag{9}
\]

For a probability measure \(\nu\) on a bounded cylinder strip, put

\[
Q_{a,\sigma}(\nu)=
\iint K_{a,\sigma}(z-w)\,d\nu(z)d\nu(w).
\]

Using the Fourier convention
\(\widehat\nu(m,k)=\int e^{i(m\operatorname{Re}z+k\operatorname{Im}z)}d\nu(z)\), one has

\[
\boxed{
Q_{a,\sigma}(\nu)=
-\frac1\pi\sum_{m\in\mathbb Z}\int_{\mathbb R}
\frac{1-\cos(m\theta+k\varepsilon)}{m^2+k^2}
|\widehat\eta_\sigma(m,k)|^2
|\widehat\nu(m,k)|^2\,dk\le0.}
\tag{10}
\]

For \(m=0\), the quotient at \(k=0\) is read by continuity. The formula follows directly from

\[
L(s,y)=\frac{|y|}{2}
-\sum_{m\ge1}\frac{e^{-m|y|}}m\cos(ms).
\]

Its cylinder Fourier multiplier is \(-1/(m^2+k^2)\). Translation by \(\pm a\) multiplies this by \(2(1-\cos(m\theta+k\varepsilon))\), while the self-convolution of the disk measure supplies the nonnegative multiplier \(|\widehat\eta_\sigma|^2\). The smoothing makes the displayed expression convergent.

The diagonal constant is explicit:

\[
L_\sigma(0)=\log\sigma-\frac14.
\tag{11}
\]

To see this, \(L(z)-\log|z|\) is harmonic on the disk in question and averages to its value zero at the origin. The logarithmic potential of uniform probability on the unit disk, evaluated at \(|z|\le1\), is \((|z|^2-1)/2\). Averaging once more gives \(-1/4\), proving (11).

For \(\nu_N=N^{-1}\sum_i\delta_{\zeta_i}\), insert the diagonal after applying (9). Since
\(L(a)=\log|1-x|+\varepsilon/2\), the full SU normalization gives

\[
\boxed{
\log|\mathcal S_{N,x}|
\le\frac\tau2+\log|1-x|
-N\log\sigma+\frac N4
+\frac{n}{2}Q_{a,\sigma}(\nu_N).}
\tag{12}
\]

The Cartan factor in (3) cancels the otherwise extensive diagonal term \(N L(a)\), leaving precisely the displayed expression.

For the \(\varepsilon\)-collar repair, every shifted difference has cylinder distance at least \(\varepsilon/2\). Thus \(\sigma=\varepsilon/16\) is permissible when \(\varepsilon\le1\). The finitely many smaller ranks can use any radius satisfying the stated clearance condition; (12) itself is a finite-rank inequality.

## Complete deformed period

Retain the full regular source

\[
G_N(\zeta)=\sum_{m\ge1}\frac{g_m}{m}
\bigl(P_m(\zeta)P_{-m}(\zeta)-1\bigr),
\quad P_m(\zeta)=\sum_i e^{im\zeta_i},
\tag{13}
\]

with the physical relation \(q=xuv/p\) imposed before all Adams substitutions. The series is normally convergent on the graph because its height diameter is strictly smaller than \(-\log t\). The pure scalar series is represented by its exact rational factor (3), not expanded outside its convergence annulus.

The homologous graph \(\zeta=\varphi+i h(\varphi)\) therefore obeys

\[
\boxed{
|\mathcal I_N|
\le\frac{2e^{\tau/2+N/4}\sigma^{-N}}{N!}
\int
\exp\left[\operatorname{Re}G_N
+\frac n2 Q_{a,\sigma}(\nu_N)\right]
|\det(I+iDh)|\,d\lambda^N.}
\tag{14}
\]

Here \(d\lambda=d\varphi/(2\pi)\). The center-invariant U(N) Weyl representation equals the original normalized SU(N) integral; no decoupled U(1) has been added. The established polynomial derivative bound for the graph makes its Jacobian cost \(\exp[O(N\log N)]\). Equation (14) is a full-action upper estimate, with every regular mode and the complete negative cylinder energy retained.

It does not yet give a decrement relative to the original real-cycle energy. The next construction shows that no uniform sufficient decrement is available for this particular repair.

## Connected orbit cluster

Fix an irrational scalar angle \(\theta/(2\pi)\), strict transverse fugacities, and a \(C^1\) probability density \(w\) relative to \(d\lambda\), with \(0<c\le w\le C\). Let

\[
\varepsilon_N=\tau/N^2,
\qquad W_N=\frac{N(1+V)^2}{\varepsilon_N^2},
\qquad h=(I+L_w)^{-1}v_N,
\tag{15}
\]

be the contact repair from [contour-flow.md](contour-flow.md), with bump collar width \(\delta_N=\varepsilon_N\). The Laplacian weights in (15) are the contact weights; the density \(w\) is a separate scalar function. Assume the drive is centered and satisfies

\[
\|v_N\|_\infty\le V,\qquad
\|Dv_N\|_2\le K,
\qquad 2V<-\log t,
\tag{16}
\]

uniformly in rank. The complete regular imaginary-force drive has these properties after multiplication by a sufficiently small fixed constant.

Let \(L=q_k\) run through continued-fraction denominators of \(\theta/(2\pi)\), and put \(a_j=j\theta\pmod{2\pi}\), \(0\le j<L\). These orbit points have separation at least \(c_0/L\) and converge uniformly in distribution to the circle measure. The standard denominator estimates needed here are

\[
\min_{1\le m<q_k}\|m\theta/(2\pi)\|
=\|q_{k-1}\theta/(2\pi)\|
>\frac1{q_k+q_{k-1}},
\qquad
\left|\frac{\theta}{2\pi}-\frac{p_k}{q_k}\right|
<\frac1{q_kq_{k+1}}.
\tag{17}
\]

They follow from the determinant identity for consecutive convergents and the continued-fraction tail formula. The second bound compares the orbit to a permuted uniform grid with error \(O(1/L)\).

Set \(\varepsilon_0=\tau/L^4\) and \(D_L=\operatorname{dist}(L\theta,2\pi\mathbb Z)\). Choose

\[
N=
\begin{cases}
L^2,&D_L<\varepsilon_0/2,\\
4L^2,&D_L\ge\varepsilon_0/2.
\end{cases}
\tag{18}
\]

Then the actual \(\varepsilon=\tau/N^2\) satisfies either \(D_L<\varepsilon/2\) or \(D_L\ge8\varepsilon\). This separates the possible wrapping contact from the bump transition.

Assign integer multiplicities \(m_j\) by rounding

\[
N\frac{w(a_j)}{\sum_{k<L}w(a_k)},
\]

adjusting at most one unit per group so that \(\sum_jm_j=N\). Then \(c_1L\le m_j\le C_1L\). Place the \(m_j\) distinct angles at equally spaced positions in an interval of width \(\varepsilon/32\) centered at \(a_j\).

Every pair in consecutive groups lies in an inner translated-contact collar. Other pairs lie outside the outer collar, except the wrapping pair, which is entirely inside or entirely outside by (18). Thus all bump values are locally constant. The contact graph contains the complete bipartite chain joining the \(L\) groups and is connected.

Allow each angle to vary by at most

\[
b_N=\frac{\varepsilon}{1000\max_jm_j}.
\tag{19}
\]

The particles remain distinct, all contact weights stay constant, and the resulting configuration box has

\[
\log\operatorname{vol}(\text{box})=-O(N\log N).
\tag{20}
\]

This is subquadratic volume cost. The construction is used in the center-invariant Weyl representation, so an arbitrary common angle does not affect the SU period.

## Vanishing displacement and preserved action

A connected unweighted graph of diameter \(D\) satisfies

\[
\lambda_2(L_G)\ge\frac4{ND}.
\tag{21}
\]

Indeed, the variance of any real vertex function is at most one quarter of its squared range, and a shortest path bounds that range squared by \(D\) times the graph Dirichlet energy. The chain above has diameter at most \(L+1\), so

\[
\lambda_2(L_w)\ge\frac{4W_N}{N(L+1)}.
\]

Since the drive is centered, throughout the box

\[
\|h\|_\infty\le\|h\|_2
\le\frac{V\sqrt N}{1+4W_N/[N(L+1)]}
=O(N^{-3}),
\tag{22}
\]
\[
0\le\frac1N v_N\cdot h
\le\frac{V^2}{1+4W_N/[N(L+1)]}
=O(N^{-7/2}).
\tag{23}
\]

Because the weights are constant on the box,

\[
Dh=(I+L_w)^{-1}Dv_N,
\qquad \|Dh\|_2=O(N^{-7/2}).
\tag{24}
\]

The range of \(Dv_N\) is centered, since \(\sum_i v_{N,i}=0\). Thus the spectral estimate applies to (24), and the Jacobian tends to one uniformly on the box.

The empirical measures converge to \(w\,d\lambda\). Their complete original logarithmic action also converges at the quadratic scale to \(\mathcal E_t(\theta,w\,d\lambda)\). The singular terms can be controlled explicitly:

* Pairs within a group have total normalized mass \(O(1/L)\), and their Haar logarithms have size \(O(\log N)\).
* Translated-contact pairs between consecutive groups have total mass \(O(1/L)\), with scalar logarithms of size \(O(\log N)\). The wrapping pair has mass \(O(1/L^2)\).
* Every other orbit difference is separated from an ordinary or translated contact by at least \(c_0/L\).

The first two costs are \(O(\log N/L)=o(1)\) after division by \(N^2\). For the remaining pairs, the spacing estimate gives a uniform logarithmic-tail bound of the form

\[
C\delta\bigl(1+|\log\delta|\bigr)
+C\frac{\log L}{L}
\tag{25}
\]

for circle separations less than \(\delta\). This follows by ordering distances from each orbit point and summing \(L^{-1}|\log(cj/L)|\). Continuous truncated kernels converge by weak convergence; (25) then removes the truncation. The regular source converges uniformly with all modes retained. The Cartan terms and \(N!\) have logarithm \(O(N\log N)\).

The deformation does not remove this action. Every original scalar denominator is at least \(1-e^{-\varepsilon}\ge c\varepsilon\). By (22), the complete scalar logarithmic change is bounded in absolute value by

\[
C N^2\frac{\|h\|_\infty}{\varepsilon}
=O(N)=o(N^2).
\tag{26}
\]

The full regular-source change is \(O(N^2\|h\|_\infty)=o(N^2)\). Finally, the Haar modulus never decreases under this vertical graph:

\[
\frac{|(1-e^{i(d+iy)})(1-e^{-i(d+iy)})|}
{|(1-e^{id})(1-e^{-id})|}
=1+\frac{\sinh^2(y/2)}{\sin^2(d/2)}\ge1.
\tag{27}
\]

Combining (20), (24), and (26)–(27) proves the actual complete-total-variation lower bound

\[
\boxed{
\limsup_N\frac1{N^2}\log\operatorname{TV}^{\rm def}_N(X_N)
\ge\mathcal E_t(\theta,w\,d\lambda).}
\tag{28}
\]

The lower limit along the ranks (18) already satisfies this inequality. It therefore obstructs any proposed upper estimate uniform through all sufficiently large integer ranks. It does not imply a lower rate for the signed period.

## Optional Hessian weights and component force

Adding the scalar-Hessian weights of [contour-flow.md](contour-flow.md), equation (31), preserves (22), since it increases the Laplacian. For a gradient drive, including the regular imaginary force, the Jacobian has modulus at least one even though the added weights vary. Differentiation gives

\[
Dh=A^{-1}S,\qquad A=I+L_w>0,
\]

where

\[
S=Dv_N-B^{\mathsf T}
\operatorname{diag}\bigl(w'_{ij}(h_i-h_j)\bigr)B
\]

is real symmetric. Hence \(Dh\) is similar to the real symmetric matrix \(A^{-1/2}SA^{-1/2}\), and

\[
|\det(I+iDh)|=\prod_j\sqrt{1+\lambda_j^2}\ge1.
\tag{29}
\]

Thus (28) also applies to that augmented graph for the stated gradient drives.

For flat giant contact weights, let \(P_G\) average a vertex function on each connected component. The exact limiting mechanism is

\[
\frac1N v_N^{\mathsf T}(I+L_w)^{-1}v_N
=\frac1N\|P_Gv_N\|_2^2+O(N^{-3}).
\tag{30}
\]

The error follows from the connected-component spectral bound and \(W_N\asymp N^5\). The first term is the sum of squared component-average drives weighted by component size. A connected graph containing the entire centered configuration makes it zero. The microscopic orbit construction realizes this situation while preserving an arbitrary smooth positive limiting density; connectedness does not force that density to be invariant under scalar rotation.

## Benchmark application and remaining direction

For the exact witness,

\[
x_*=\frac{-7-24i}{25},\qquad
u=v=-\frac i2,\qquad p=\frac{4+3i}{10},
\]

take \(x_N=e^{-\tau/N^2}x_*\) and \(q_N=x_Nuv/p\). Its scalar angle is irrational: if \(x_*\) were a root of unity, \(x_*+x_*^{-1}=-14/25\) would be a rational algebraic integer and hence an integer. The density \(\rho_*\) in [charge-residual-witness.md](charge-residual-witness.md) is smooth, bounded, and strictly positive, so (28) proves (1).

These configurations remain in the retained benchmark phase region. Their transverse response tends to \((3,3,0)\); their full gauge imaginary force has a nonzero continuum norm, yet (23) shows that the feasible work of this repair vanishes. This is the precise gap between the unconstrained gauge force and the actual action decrease on the legal graph.

At a rational scalar phase of denominator \(d\), a connected contact graph with collar width \(O(N^{-2})\) lies within \(O(N\varepsilon)=O(N^{-1})\) of one \(d\)-point orbit, by following its edges. It cannot approximate a full-support smooth density in the same way. This distinguishes the irrational construction from rational-root-equivariant contours, without proving a positive decrement in the rational case.

The [contact-free gauge estimate](stationary-gauge-moment.md) provides a complementary signed decrease when every translated contact has a fixed separation. It does not remove the orbit-cluster boxes constructed here. Those boxes have only subquadratic volume and action costs, so they cannot be deleted merely as a narrow geometric set.

The results above concern the specified Laplacian repair, including its stated Hessian-weight extension. A broader obstruction for all bounded pole-free vertical graphs is not claimed. One-sided scalar-contact constraints suggest a bounded-variation argument along irrational orbit chains, but extending the proof requires uniform control when near contacts replace exact contacts and a lower bound on the complex volume Jacobian. A polynomial upper derivative bound alone does not give that lower Jacobian bound.

The full scalar/Haar action is now controlled. The remaining problem is a signed treatment of the connected orbit-cluster contribution, or a different contributing deformation that moves or resolves those clusters while retaining their exact incidence. No coefficient upper improvement, coefficient lower bound, or entropy equality is established by this note.
