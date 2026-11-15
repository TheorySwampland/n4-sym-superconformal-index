# From the ghost Green operator to puncture oscillator coefficients

The negative-weight Dolbeault gap in [the ghost measure calculation](string-ghost-measure.md) gives a uniform boundary-oscillator estimate after two additional steps: localizing the global zero-mode constraints away from the external coordinate bands, and using an explicit annular Poisson lift and holomorphic Fourier trace. Both steps can be controlled independently of valence.

For a general fixed hyperbolic boundary length, the resulting estimate gives a bounded oscillator matrix, without proving the strict contraction required by commuting superghosts. There is a constructive improvement within the same geometric family: sufficiently small intrinsic boundary length provides a conformal collar of length proportional to \(L^{-1}\), while the local norm constants remain at most polynomial. The positive-input \(\beta\gamma\) matrix then obeys \(\|W_t\|\leq Ce^{-c/L}<1\), with positive oscillator weight. This uses the collar already present in the geometric vertex, rather than adding an untracked stub.

The theorem concerns a localized reduced Dolbeault slice with specified puncture trivializations. The determinant-line/puncture normalization, its identification with the sphere-CFT prescription, odd supercurrent coefficient, and sewing compatibility remain separate. An unrestricted Ramond zero-to-zero block is not covered.

The subsequent [full linear supercurrent estimate](string-ghost-insertion.md) uses this same covariance and adds the matter-plus-ghost linear odd coupling. [The normalization comparison](string-critical-normalization.md) identifies the residual scalar ratio; its exponential bound remains open.

## Canonical complex and reserved coordinate band

Use the complete punctured hyperbolic surface \(X\) and bundle

\[
\mathcal L=K_X^{-a}\otimes\mathcal F,
\qquad a=1\quad(c),\qquad a=\tfrac12\quad(\gamma),
\tag{1}
\]

where \(\mathcal F\) is the unitary spin/parabolic twist when required. Let \(D=\bar\partial_{\mathcal L}\) with the closed punctured \(L^2\) domain. The already established gap gives

\[
G=(D^\dagger D)^{-1}D^\dagger,
\qquad \|G\|\leq a^{-1/2},
\]

\[
GD=1,\qquad DG=1-QQ^\dagger,
\tag{2}
\]

where \(Q:\mathbb C^r\to\operatorname{coker}D\) is an isometric inclusion. Its Serre-dual representatives are holomorphic fields of weight \(1+a\): quadratic \(b\) fields or weight-\(3/2\) \(\beta\) fields.

The grafted coordinate cylinder and its fixed inward collar are those of [the metric comparison](grafted-metric-comparison.md). The canonical punctured metric is uniformly comparable with the bordered metric on every reserved core band. We use this result directly and do not identify the two metrics or their moduli measures.

The unmodified reduced kernel need not be chiral in the external collars: its left Green identity contains the smooth cokernel projector in (2). Applying a holomorphic trace estimate to it without first treating that term would be incorrect.

## Uniform localization of the zero-mode constraint

The full norm of a dual holomorphic field is controlled by its norm on a core that excludes all coordinate cylinders and a fixed outer collar band. This extends the quadratic-differential estimate to \(\beta\) fields without a valence loss.

To see it, use a physical cylinder coordinate \(w_0=s+iy\), \(y\sim y+L\), and an inward conformal collar of width \(\ell\). Choose \(3d<\ell\). A dual field has expansion

\[
q(w_0)=\sum_{r\in\Lambda,\ r>0}q_r e^{-2\pi r w_0/L}.
\tag{3}
\]

The smallest positive rate is \(r=1\) for \(b\), \(r=1/2\) for NS \(\beta\), and \(r=1\) for R \(\beta\). These are global punctured \(L^2\) zero-mode orders, not the unrestricted local Ramond \(\beta_0\) oscillator.

Let \(A\) be the cusp-barrier shift from the metric comparison and \(k_r=4\pi r/L\). The cusp contribution is bounded by

\[
L\sum_r|q_r|^2\frac{P_a(k_r)}{k_r},
\quad
P_1(k)=A^2+2A/k+2/k^2,
\quad P_{1/2}(k)=A+1/k.
\tag{4}
\]

The fixed outer band \([-2d,0]\) is bounded above by a constant times

\[
L\sum_r|q_r|^2\frac{e^{2k_rd}-1}{k_r},
\]

while the deeper band \([-3d,-2d]\) bounds from below a constant times

\[
L\sum_r|q_r|^2\frac{e^{3k_rd}-e^{2k_rd}}{k_r}.
\tag{5}
\]

Their ratios are uniformly finite because \(k_r\geq k_{\min}>0\). Disjoint collars allow summing these inequalities over all punctures without another factor of \(n\).

Choose a real smooth core cutoff \(0\leq\chi\leq1\), zero throughout the external disks and reserved trace/source bands, and one beyond a fixed deeper collar. Equations (4)–(5) imply

\[
\boxed{M:=Q^\dagger\chi Q\geq c_{L,a}I,\qquad c_{L,a}>0,}
\tag{6}
\]

with no valence dependence. Define

\[
H_\chi=\chi QM^{-1},\qquad
P_\chi=H_\chi Q^\dagger,
\qquad G_\chi=G(1-P_\chi).
\tag{7}
\]

Since \(Q^\dagger H_\chi=1\), \(P_\chi\) is an oblique projection and

\[
DG_\chi=1-P_\chi,\qquad G_\chi D=1.
\tag{8}
\]

Moreover \(\chi^2\leq\chi\) gives \(\|H_\chi\|^2\leq\|M^{-1}\|\). The norm of a nontrivial oblique projection equals that of its complement, so

\[
\boxed{\|G_\chi\|\leq(ac_{L,a})^{-1/2}.}
\tag{9}
\]

When the cokernel is empty, simply use \(G_\chi=G\). The correction has finite rank, but its bound does not grow with that rank. Its left projection term is supported in the core, so the Green kernel is chiral in each external disk away from the diagonal pole. The right identity in (8) supplies the corresponding chiral identity in the other variable.

The associated localized constraints have a precise zero-mode normalization. For \(\beta=Qb+\beta_\perp\), impose \(H_\chi^\dagger\beta=0\). These equations read \(b=-H_\chi^\dagger\beta_\perp\), with unit Jacobian in the coordinates \(b\). Thus the normalized zero-mode saturation is retained, but the covariance changes from \(G\) to \(G_\chi\). One must not localize the constraints while keeping the old covariance. The kinetic operator and its specified nonzero determinant have not been replaced by an unrelated determinant.

## Cylinder modes and puncture convention

Rescale the cylinder coordinate to

\[
w=s+i\theta=-\log\zeta,\qquad \theta\sim\theta+2\pi,
\tag{10}
\]

where \(\zeta\) is the original puncture coordinate. A regular negative-weight section has cylindrical coefficient

\[
u(w)=\sum_{r\in\Lambda_{\rm out}}u_r e^{-rw}.
\tag{11}
\]

A polar input mode is \(e^{kw}(dw)^{-a}\). Its dual positive-weight mode is \(e^{-kw}(dw)^{1+a}\); their puncture residue pairing is one. In the \(\zeta\) trivialization their powers are \(\zeta^{a-k}\) and \(\zeta^{k-a-1}\), respectively. Thus no \(\sqrt{k}\) oscillator normalization enters this first-order ghost pairing.

The canonical mode sets are

| Sector | Output modes of the negative-weight field | Positive-weight input modes |
| --- | --- | --- |
| \(bc\), relative to the puncture ground convention | \(r=0,1,2,\ldots\) | \(k=1,2,\ldots\) |
| NS \(\beta\gamma\), picture \(-1\) | \(r=1/2,3/2,\ldots\) | \(k=1/2,3/2,\ldots\) |
| R \(\beta\gamma\), picture \(-1/2\) | \(r=0,1,2,\ldots\) | \(k=1,2,\ldots\) |

The Ramond row \(r=0\) is retained. It is not a positive-grade oscillator, nor is it one of the global \(\beta\) zero modes localized in (7). A different external picture or BPZ-dual output convention must retain its own exceptional zero-mode map. The table does not replace that map by an inverse picture-changing operation.

## Exact annular trace and Poisson lift

Reserve nested dimensionless bands with

\[
0<d_0<d_1<d_2,
\]

all lying outside the support of \(\chi\). Let the negative-weight section norm density on \(-d_0<s<0\) be at least \(m_0>0\). Parseval gives the exact flat coefficient integral

\[
\int_{-d_0}^0\!\int_0^{2\pi}|u(w)|^2d\theta ds
=\pi\sum_{r>0}|u_r|^2\frac{e^{2rd_0}-1}{r}
+2\pi d_0|u_0|^2.
\tag{12}
\]

For \(t<d_0\), the weighted trace \(T_tu=(e^{tr}u_r)_r\) therefore obeys

\[
\boxed{
\|T_t\|^2\leq C_T(t)^2
:=\sup_{r\in\Lambda_{\rm out}}
\frac{r e^{2tr}}{\pi m_0(e^{2rd_0}-1)}.}
\tag{13}
\]

For a zero row, the corresponding entry in the supremum means \((2\pi m_0d_0)^{-1}\). The maps from all external bands form a direct sum. Because the bands are disjoint, the same constant applies to the combined map; it is not multiplied by the number of punctures.

For the input lift choose a radial cutoff \(\theta_0(s)\) equal to zero at \(s\leq-d_2\) and one at \(s\geq-d_1\). Given mode coefficients \(a_k\), put

\[
E_ta=\bar\partial\theta_0\,
\sum_{k\in\Lambda_{\rm in}}e^{tk}a_ke^{kw}.
\tag{14}
\]

This is an \(L^2\) Dolbeault source supported in the intermediate annulus; the growing polar function itself is not asserted to be a global \(L^2\) section. If the source-space norm density there is bounded above by \(M_1\), another Parseval calculation gives

\[
\boxed{
\|E_t\|^2\leq C_E(t)^2
:=\frac{\pi M_1\|\theta_0'\|_\infty^2}{4}
\sup_{k\in\Lambda_{\rm in}}
\frac{e^{2tk}(e^{-2kd_1}-e^{-2kd_2})}{k}.}
\tag{15}
\]

The factor \(1/4\) uses \(\bar\partial\theta_0=\theta_0'/2\). A fixed factor in the Hermitian norm of \(d\bar w\) is included consistently in \(M_1\) and in the gap convention. Formula (15) is again a direct-sum estimate independent of valence.

The section \(-G_\chi E_0a\) is holomorphic in every trace band, has the punctured \(L^2\) output modes in the table, and is the regular response to the prescribed polar input. Equivalently, add \(\theta_0\sum a_ke^{kw}\) to it and subtract that local principal part afterward. This removes the universal same-puncture Cauchy contraction. The resulting reduced oscillator covariance is

\[
\boxed{
W_t=-T_tG_\chi E_t,
\qquad
\|W_t\|\leq
\frac{C_T(t)C_E(t)}{\sqrt{ac_{L,a}}}.}
\tag{16}
\]

This is the requested canonical-to-boundary estimate. It includes the zero-mode projection and makes the local pole subtraction explicit. At a fixed arbitrary \(L\), its right-hand side is finite; the preceding gap and metric comparisons alone do not make it less than one.

## A strict contraction from a sufficiently small intrinsic collar parameter

The geometric family allows a sharper conclusion than merely proposing additional stubs. Restrict initially to \(0<L\leq1\) and choose all reserved bands at fixed proper collar depths, small enough to fit inside a fixed guaranteed collar. The barrier constants in [the metric comparison](grafted-metric-comparison.md) can then be chosen independently of \(L\).

In the dimensionless coordinate (10), each band width has the form \(d_j=c_j/L\), with fixed \(c_j>0\), and one can choose \(\|\theta_0'\|_\infty\leq C L\). The canonical metric scale on the bands is comparable to \(L/(2\pi)\). For a weight-\(-a\) field and its Dolbeault source this gives

\[
m_0\geq cL^{2a+2},\qquad M_1\leq CL^{2a}.
\tag{17}
\]

The localization constant in (6) also stays uniformly positive. In the tail comparison (4)–(5), the barrier and proper band constants are fixed, while the smallest positive Fourier rate is proportional to \(L^{-1}\). Hence the discarded cusp and outer-band norms remain bounded by the retained deep-band norm with one common constant for \(L\leq1\).

Fix a positive weight \(t_0\), independent of \(L\). For sufficiently small \(L\), both \(d_0\) and \(d_1\) exceed \(t_0\). Every input mode has \(k\geq\kappa_{\rm in}>0\). Equation (15) gives the factor \(e^{-\kappa_{\rm in}(d_1-t_0)}\). The powers \(L^{a+1}\) from its metric density and cutoff derivative cancel the worst \(L^{-a-1}\) in the output trace. If an output zero row is present, its trace instead costs \(L^{-a-1/2}\) and is still controlled. Therefore

\[
\boxed{
\|W_{t_0}\|\leq C e^{-c/L}
\quad\text{for the positive-input blocks in the table}.}
\tag{18}
\]

The constants depend on the chosen fixed proper bands and ghost weight, but not on valence. There exists an \(L_*>0\) within the allowed hyperbolic family such that these \(\beta\gamma\) blocks have a strict uniform Gaussian contraction for every \(L<L_*\).

This is an existential small-\(L\) theorem, not a numerical certification for \(L=1\) or the maximal allowed boundary length. Choosing such an \(L\) defines the entire geometric vertex family consistently. It is not equivalent to changing only the cubic vertex by an extra stub and keeping the other data fixed.

A zero-to-zero input/output block would not have the exponential in (18). In (15), an input \(k=0\) would replace the quotient by \(2(d_2-d_1)\); its powers cancel the zero-row trace without leaving exponential suppression. Such a block requires a separately specified finite or restricted Ramond zero-mode prescription. It is absent from the canonical positive-input matrix in the table, but must not be dropped if a different picture convention introduces it.

## Compatibility with the localized odd sampling frame

The smooth cutoff frame (7) is not the only frame to which the boundary proof applies. In particular, the exact normalized sampling frame used for the matter coefficient in [string odd frame](string-odd-frame.md) can be used simultaneously.

Let \(\mathscr L\) be that frame's full constraint map, including its action on nonzero antighost modes. Under the same Riesz/Serre identification as in (2), put \(F=\mathscr L^\dagger\). Its construction gives

\[
Q^\dagger F=I,\qquad
\|F\|=\|\mathscr L\|\leq c_L^{-1/2},
\tag{18a}
\]

and \(F\) is supported in the union of the small core sampling disks. Define

\[
\boxed{
G_F=G(1-FQ^\dagger).}
\tag{18b}
\]

The same elementary projection algebra gives

\[
DG_F=1-FQ^\dagger,\qquad G_FD=1,
\qquad
\boxed{\|G_F\|\leq a^{-1/2}(1+\|F\|).}
\tag{18c}
\]

Its adjoint covariance is \((1-Q\mathscr L)G^\dagger\), precisely the antighost-side conditional covariance in that note. Thus there is no need to combine the odd matter coefficient from one constraint frame with a ghost kernel from another. Since \(F\) vanishes in the reserved external bands, the holomorphic trace construction and (16) apply with \(G_F\) in place of \(G_\chi\). The condition \(\mathscr LQ=I\) retains the unit zero-mode Jacobian.

The frame conditioning is uniform as the intrinsic length tends to zero, even though the sampling radius must shrink. Choose the deleted collar at a fixed proper depth, uniformly for \(0<L\leq L_0\leq1\). The odd-frame tail estimate gives \(A_L\leq A_0\). The metric comparison and systole bound permit embedded sampling disks of radius

\[
\delta(L)=c\min\{L,\delta_0\},
\tag{18d}
\]

with fixed sufficiently small \(c,\delta_0>0\). The local normalized bump-mean inequality has scale-independent constants: both the ball area and the squared bump mean scale as \(\delta^2\), while the derivative error costs \(\delta^2\). Summing it over a bounded-overlap net gives

\[
\|q\|^2
\leq A_0C_0\sum_j|\ell_j(q)|^2
+A_0\left(\tfrac32C_1\delta(L)^2
+C_2\delta(L)^4\right)\|q\|^2.
\tag{18e}
\]

Here the \(3/2\) is the holomorphic \(\beta\)-mode Bochner bound, and the remaining constants do not depend on \(L\), valence, or spin assignment. Choosing \(\delta_0\) small makes the parenthesis at most \(1/2\), so

\[
\boxed{
\sum_j|\ell_j(q)|^2\geq
\frac{1}{2A_0C_0}\|q\|^2.}
\tag{18f}
\]

Thus \(\|F\|\) and (18c) stay uniformly bounded as \(L\downarrow0\). The shrinking sampling disks introduce no inverse-radius loss into this \(L^2\) covariance estimate; their derivatives are not used by the boundary map. Their supports remain a fixed proper distance from the external coordinate circles, so the reserved bands in (13)–(15) remain available. The small-\(L\) contraction (18) consequently holds for this same normalized odd frame.

This does not make all constants in the odd coefficient uniform in \(L\). The coarse net count is \(M\leq Cn/L^2\), and derivatives or normalized local insertion states can also depend on \(L\). The exponential-in-valence matter/frame constant may therefore become large as \(L\) decreases. The compatible construction chooses one sufficiently small geometric \(L\) and keeps it fixed; it does not exchange that choice with the spacetime coupling limit. No finite nonlinear odd slice or sewing compatibility follows from this linear-frame compatibility.

## Level sum and Gaussian consequence

For \(0<t<t_0\), write

\[
W_t=D_{\rm out}(t_0-t)\,W_{t_0}\,D_{\rm in}(t_0-t),
\quad D(\epsilon)e_r=e^{-\epsilon r}e_r.
\]

The output mode set has at most one zero row per puncture and an arithmetic positive sequence. Therefore

\[
\operatorname{Tr}D_{\rm out}(\epsilon)^2\leq nZ_{\rm out}(\epsilon)<\infty,
\]

\[
\boxed{\|W_t\|_{\rm HS}^2
\leq nZ_{\rm out}(t_0-t)\|W_{t_0}\|^2.}
\tag{19}
\]

For fermionic \(bc\) oscillators this already bounds the determinant of the Gaussian by \(e^{C n}\), without any operator contraction requirement. For commuting \(\beta\gamma\), the small-\(L\) choice in (18) supplies \(\kappa:=\|W_{t_0}\|<1\), and

\[
-\log\det(1-W_t^\dagger W_t)
\leq\frac{\|W_t\|_{\rm HS}^2}{1-\kappa^2}
\leq Cn.
\tag{20}
\]

This proves an exponential valence bound for the normalized Gaussian factor of this localized slice. Including a Ramond \(\gamma_0\) output row in this Gaussian is legitimate because it is paired with positive input modes and (20) controls its occupations. It does not make the unrestricted zero-mode partition sum finite, or replace the restricted output/inverse-picture analysis in the earlier Ramond notes.

## Determinant and physical-vertex boundary

The construction keeps three different pieces distinct. The reduced covariance in (16) has its same-puncture vacuum contraction subtracted in the stated local coordinates. The nonzero determinant remains in the specified canonical punctured spectral convention of [the ghost measure note](string-ghost-measure.md). The global zero-mode saturation is normalized through the dual frame in (7), with its intrinsic moduli or odd-coordinate measure retained.

The conversion of these pieces to the sphere-CFT puncture vacua and determinant line has not been performed. Primary factors and the finite \(c\) and Ramond ground-state pairings cannot be set to one merely because the nonzero oscillator kernel is bounded. Nor has the localized smooth constraint frame been proved compatible with every sewing boundary; its supercurrent top coefficient and vertical corrections remain additional estimates.

The result closes a specific analytic gap: a topology-independent ghost Green gap, together with the established metric comparison, does yield a valence-independent boundary coefficient bound with positive level slack. It also yields a strict commuting-ghost contraction within a sufficiently small intrinsic hyperbolic-length family for the stated positive-input modes. It does not by itself establish the complete Type-II vertex bound or a finite-background thermal current theorem.
