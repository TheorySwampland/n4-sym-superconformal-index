# Caloron quartic lifting

## Status

The aligned periodic ADHM chain gives an explicit mixed quartic on the sixteen fermionic coordinates that approach the supersymmetry and superconformal modes of a small $SU(2)$ instanton. The algebra and its finite-chain limit give

\[
\boxed{
S_{4,\mathrm{chain}}
=-\frac{32\pi^6}{3g_{\mathrm{YM}}^2}
\left(\frac{\rho}{\beta}\right)^4
\epsilon_{ABCD}B^{AB}B^{CD}.
}
\tag{1}
\]

The conventions for $B$ and the fermionic coordinates are fixed below. Within the chain functional this is exact, and in particular the first nonzero term has order $(\rho/\beta)^4$. The quartic is nonzero and can saturate all sixteen coordinates.

**Scope:** the finite-chain ADHM calculation and its per-cell matrix limit are proved below. The subsequent [caloron action transfer](caloron-action-transfer.md) proves convergence of the spacetime action per cell to the one-period thermal action under the standard ADHM field construction, using uniform core and spatial-tail bounds, control of the chain ends, and the thermal boundary cancellation. This closes the classical Harrington–Shepard action identification in the displayed fermionic coordinates. No nonzero correction to the specified thermal cubic correlator, determinant estimate, or bound along $\lambda_N=\sqrt N$ follows here.

This calculation supplies a concrete candidate for the previously unevaluated overlap in [caloron-insertion.md](caloron-insertion.md). The $SU(2)$ core is used to study lifting; the problem's nonzero cubic probe requires its $SU(3)$ or higher-rank embedding and the remaining fermion coordinates.

## Convention

Use the canonical ADHM conventions of [Dorey et al., hep-th/9901128v3](https://arxiv.org/pdf/hep-th/9901128), equations (2.50)–(2.53), (2.73)–(2.75), and (3.2). In particular,

\[
\Lambda^{AB}=\frac{1}{2\sqrt2}
\left(\overline{\mathcal M}^{A}\mathcal M^{B}
-\overline{\mathcal M}^{B}\mathcal M^{A}\right),
\quad
S_4=\frac{\pi^2}{g_{\mathrm{YM}}^2}
\epsilon_{ABCD}\operatorname{tr}\left(\Lambda^{AB}L^{-1}\Lambda^{CD}\right),
\tag{2}
\]

and

\[
L\Omega=\frac12\{\Omega,W^0\}
+[a'_\mu,[a'_\mu,\Omega]].
\tag{3}
\]

For an isolated instanton at the origin, the fermion-coordinate convention is $\mu=4\rho\bar\eta$ and $\mathcal M'_{\alpha}=4\xi_\alpha$. These are unrescaled ADHM coordinates, rather than orthonormal thermal zero-mode coefficients. The action has the usual overall $g_{\mathrm{YM}}^{-2}$ in this convention; it must not be confused with the canonical-field $g_{\mathrm{YM}}^2Q$ convention used in the Gaussian reduction of the preceding note.

Let $n_{\alpha\dot\alpha}$ denote the Euclidean thermal unit vector. Define an undotted spinor $t^A$ by

\[
t^{A\alpha}n_{\alpha\dot\alpha}=\bar\eta^A_{\dot\alpha},
\qquad
B^{AB}=\xi^{A\alpha}t^B_\alpha-\xi^{B\alpha}t^A_\alpha.
\tag{4}
\]

This definition removes an ambiguity between a spinor epsilon contraction and a componentwise dot product. There is no factor $1/2$ in $B$. Changing a consistent spinor-raising convention can change the sign of $B$, which leaves (1) unchanged.

## Aligned chain

For integer labels $i$, set

\[
d_i=i\beta,\qquad s_i=(-1)^i,\qquad
w_i=\rho\mathbf1_2,\qquad
a'_{\alpha\dot\alpha,ij}=d_i n_{\alpha\dot\alpha}\delta_{ij}.
\tag{5}
\]

These are aligned 't Hooft ADHM data; the infinite periodic array is the trivial-holonomy caloron construction. The periodic ADHM and replica construction of antiperiodic adjoint modes is described in [García Pérez–González-Arroyo–Sastre, 0807.2285, section 2](https://arxiv.org/pdf/0807.2285), and [0905.0645, sections 3–4](https://arxiv.org/pdf/0905.0645).

Choose fermionic data

\[
\mu_i^A=4\rho s_i\bar\eta^A,
\qquad \bar\mu_i^A=-4\rho s_i\bar\eta^A,
\qquad
\mathcal M'^A_{\alpha,ii}=4s_i\xi^A_\alpha,
\tag{6}
\]

with spinor placements on $\mu,\bar\mu$ as in (2), and for $i\ne j$,

\[
\mathcal M'^A_{\alpha,ij}
=-4\rho^2\frac{s_i-s_j}{d_i-d_j}\,t^A_\alpha.
\tag{7}
\]

The first fermionic ADHM constraint is

\[
\bar\mu_i^A w_{j\dot\alpha}
+\bar w_{i\dot\alpha}\mu_j^A
+[\mathcal M'^{A\alpha},a'_{\alpha\dot\alpha}]_{ij}=0.
\tag{8}
\]

The first two terms in (8) equal $4\rho^2(s_j-s_i)\bar\eta^A_{\dot\alpha}$. The commutator of (7) with the diagonal $a'$ cancels them. The diagonal constraint vanishes separately. Equation (7) is symmetric under $i\leftrightarrow j$, and the second fermionic constraint is satisfied by the standard identification of $\bar{\mathcal M}'$ with the raised-index $\mathcal M'$.

Under a simultaneous shift of the chain labels, $i,j\mapsto i+1,j+1$, the bosonic data translate by $\beta n$ while every fermionic datum in (6)–(7) changes sign. The ADHM formula for the physical Weyl mode is linear in $\mathcal M,\bar{\mathcal M}$, so this gives antiperiodic spacetime modes after the ADHM relabeling. This is a statement about exact constrained ADHM data, not an assumed image sum of unconstrained BPST wavefunctions. The central block approaches the ordinary $\mu=4\rho\bar\eta$, $\mathcal M'=4\xi$ coordinates as $\beta\to\infty$.

## Quartic source

Write $h_{ij}=(s_i-s_j)/(d_i-d_j)$ off the diagonal. In $\bar{\mathcal M}^A\mathcal M^B$, the $\mu\mu$ term and the pure $\xi\xi$ and $tt$ terms are symmetric in $A,B$ and therefore cancel from $\Lambda^{AB}$. The mixed terms give

\[
\boxed{
\Lambda^{AB}_{ij}
=-4\sqrt2\,\rho^2
\frac{(s_i-s_j)^2}{d_i-d_j}\,B^{AB},
\quad i\ne j,
\qquad\Lambda^{AB}_{ii}=0.
}
\tag{9}
\]

Thus the source is antisymmetric in its chain labels. It vanishes at even separations; at odd separation $i-j=n$ its scalar coefficient is $-16\sqrt2\rho^2/(n\beta)$. There is no pure supersymmetry or pure superconformal quartic in this restriction.

Here $W^0_{ij}=2\rho^2$. For an antisymmetric scalar matrix $\Omega$, write $r_i=\sum_j\Omega_{ij}$. Equation (3) becomes

\[
(L\Omega)_{ij}=(d_i-d_j)^2\Omega_{ij}+\rho^2(r_i-r_j).
\tag{10}
\]

On the infinite chain the solution

\[
(L^{-1}\Lambda^{AB})_{ij}
=\frac{\Lambda^{AB}_{ij}}{(d_i-d_j)^2}
\tag{11}
\]

has coefficients proportional to the odd sequence $1/n^3$. Its row and column sums converge absolutely and vanish. Consequently the $W^0$ part in (10) is zero, and (11) solves the full scalar ADHM equation, rather than only its large-separation approximation.

## Finite-chain limit

The per-cell trace in (2) can also be obtained without assigning a value to a conditionally convergent row sum of $\Lambda$. Take a finite chain $i=0,\ldots,K-1$ and strip off the common factor $-4\sqrt2\rho^2 B^{AB}$. Define

\[
\lambda_{ij}=\frac{(s_i-s_j)^2}{d_i-d_j},\qquad
b_i=\sum_{j\ne i}\frac{\lambda_{ij}}{(d_i-d_j)^2},
\tag{12}
\]

and the positive graph Laplacian

\[
\mathsf A_{ij}=-\frac1{(d_i-d_j)^2}\quad(i\ne j),
\qquad
\mathsf A_{ii}=\sum_{j\ne i}\frac1{(d_i-d_j)^2}.
\tag{13}
\]

If $\Omega=L^{-1}\lambda$, its row sums obey exactly

\[
r=(\mathbf1+\rho^2\mathsf A)^{-1}b.
\tag{14}
\]

The positive contraction $E_K=\sum_{ij}\lambda_{ij}\Omega_{ij}$ is therefore

\[
E_K=E_{0,K}
-2\rho^2b^T(\mathbf1+\rho^2\mathsf A)^{-1}b,
\qquad
E_{0,K}=\sum_{i\ne j}\frac{\lambda_{ij}^2}{(d_i-d_j)^2}.
\tag{15}
\]

Because $\mathsf A\geq0$, the correction lies between zero and $2\rho^2\|b\|^2$. The infinite odd sum $\sum_{n\ne0,\,n\ \mathrm{odd}}n^{-3}$ vanishes; its truncated tails give

\[
|b_i|\leq C\beta^{-3}
\left[(i+1)^{-2}+(K-i)^{-2}\right],
\qquad
\|b\|^2\leq C'\beta^{-6},
\tag{16}
\]

uniformly in $K$. Thus the difference $E_{0,K}-E_K$ is bounded independently of chain length. Counting pairs with fixed separation gives

\[
\lim_{K\to\infty}\frac{E_K}{K}
=\frac{16}{\beta^4}
\sum_{\substack{n\ne0\\n\ \mathrm{odd}}}\frac1{n^4}
=\frac{\pi^4}{3\beta^4},
\qquad
\sum_{\substack{n\ne0\\n\ \mathrm{odd}}}\frac1{n^4}
=\frac{\pi^4}{48}.
\tag{17}
\]

For antisymmetric matrices $\operatorname{tr}(\lambda L^{-1}\lambda)=-E_K$. Restoring the factor $(-4\sqrt2\rho^2)^2=32\rho^4$ and $\pi^2/g_{\mathrm{YM}}^2$ in (2) proves (1) as the per-cell ADHM functional. This also resolves the potentially nonuniform finite-chain $W^0$ term: it contributes only a boundary correction whose per-cell limit vanishes.

As a separate finite-pair check, two aligned instantons with opposite fermionic signs and separation $d$ give

\[
S_{4,\mathrm{pair}}
=-\frac{1024\pi^2\rho^4}
{g_{\mathrm{YM}}^2d^2(d^2+2\rho^2)}
\epsilon_{ABCD}B^{AB}B^{CD}.
\tag{18}
\]

Its leading large-separation term agrees with the two ordered pair contributions used above. Direct finite-chain linear solves for $K=31,101,301$ and $\rho/\beta=0.1,1,5$ also approached (17); the proof is (15)–(17), not that numerical check.

## Saturation and small-size interpretation

Set $\mathcal K=\epsilon_{ABCD}B^{AB}B^{CD}$. With the convention (4), exterior-algebra evaluation in a fixed ordered set of eight $\xi$ and eight $t$ generators gives

\[
[\xi^8t^8],\mathcal K^4
=35\,389\,440
=2^{18}3^3\cdot5\ne0.
\tag{19}
\]

This coefficient was computed in the parallel spinor calculation and communicated with the same no-$1/2$ convention for $B$; the overall Berezin sign depends on the chosen measure orientation. In particular, the fourth power of the candidate quartic saturates all sixteen core coordinates. This is stronger than merely allowing a mixed invariant by symmetry.

The bilinear $B$ is dimensionless when $\xi$ and $\bar\eta$ have their conventional inverse length dimensions. Equivalently, rescale $\xi=\sqrt\rho\,\widehat\xi$ and $t=\widehat t/\sqrt\rho$; then (1) begins at $(\rho/\beta)^4$ in dimensionless core coordinates. The chain calculation contains both constrained antiperiodic fermion data and the inverse scalar ADHM operator. It therefore does not isolate the constant free scalar thermal image while leaving the fermion profile unchanged.

The finite-chain result rules out cancellation of this mixed coefficient within that ADHM action, and [the spacetime transfer](caloron-action-transfer.md) identifies it with the classical thermal quartic. Relating the chosen ADHM coordinates and measure to an orthonormal thermal zero-mode basis still requires the corresponding Jacobian. Higher-rank spectator modes, the four cubic insertion terms, the thermal determinant, and the moduli contour are additional calculations. Nothing here supplies a uniform estimate for the original bounce proposition.
