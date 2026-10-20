# Physical Bloch lift and regulator escape

Date: 2026-10-20.

The exact full-source transport gives a convergent theta representation of a Gaussian-weighted sum over all integer lifts. Its multiplier is the actual Bethe character on the original physical cycle. This theta function does not have a bounded projector limit there: on explicit physical two-cluster configurations at \(\delta_N=\beta/N^2\), its logarithmic escape rate is \(N^3\log^2N\) divided by the regulator. The statement is pointwise and signed; it follows from the theta sum itself, rather than from replacing that sum by absolute values.

This excludes the natural Gaussian Bloch sum as a uniformly bounded way of projecting the physical cycle onto the basic Bethe completion. It does not exclude cancellation after integration or a different contour construction.

## Exact lift character

Use the full pair factor and multiplier of [finite-beta-corrected-cycle-monodromy.md](finite-beta-corrected-cycle-monodromy.md):

\[
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-\pi i/5},\qquad
\zeta=e^{2\pi i/5},\\
t=\zeta e^{-\delta},\qquad
v=p\zeta^2e^{\delta/2},\qquad
tv^2=p^2,\\
W_\delta(px)=\mathcal R_\delta(x)W_\delta(x),\qquad
\mathcal R_\delta(px)=\mathcal R_\delta(x),\\
\mathcal R_\delta(x)
=-x\,\frac{\theta_p(tx)\theta_p(vx)^2}
{\theta_p(t/x)\theta_p(v/x)^2}.
\end{gathered}
\tag{1}
\]

On the trace hyperplane \(H=\{\mathbf r\in\mathbb C^N:\sum_i r_i=0\}\), put

\[
\mathcal F_N(\mathbf r)
=\prod_{i<j}W_\delta(p^{r_i-r_j}),
\qquad
A_i(\mathbf r)
=\prod_{j\ne i}\mathcal R_\delta(p^{r_i-r_j}).
\tag{2}
\]

Let

\[
Q=H\cap\mathbb Z^N,\qquad
P=Q^*
=\left\{\mathbf n-\frac{\sum_i n_i}{N}\mathbf1:
\mathbf n\in\mathbb Z^N\right\}.
\tag{3}
\]

The covolume of \(Q\) in the Euclidean trace hyperplane is \(\sqrt N\). Exact transport and reciprocal symmetry give

\[
\boxed{\displaystyle
\mathcal F_N(\mathbf r+\mathbf k)
=\mathcal F_N(\mathbf r)\prod_iA_i(\mathbf r)^{k_i},
\qquad \mathbf k\in Q.}
\tag{4}
\]

Choose logarithms locally and project out their common component:

\[
\ell_i=\log A_i-\frac1N\sum_j\log A_j,\qquad
\boldsymbol\ell=\mathbf x+i\mathbf y\in H.
\tag{5}
\]

Then \(\prod_iA_i^{k_i}=e^{\mathbf k\cdot\boldsymbol\ell}\). Changing the logarithm branches adds \(2\pi iP\) to \(\boldsymbol\ell\), so every formula below is independent of that choice. Since \(\prod_iA_i=1\), its real part is simply \(x_i=\log|A_i|\).

For \(\epsilon>0\), define the Gaussian lift sum

\[
\begin{aligned}
\mathscr P_{N,\epsilon}(\mathbf r)
&=\sum_{\mathbf k\in Q}e^{-\epsilon|\mathbf k|^2}
  \mathcal F_N(\mathbf r+\mathbf k)\\
&=\mathcal F_N(\mathbf r)\,
  \Theta_{\epsilon,Q}(\boldsymbol\ell(\mathbf r)),\\
\Theta_{\epsilon,Q}(\boldsymbol\ell)
&=\sum_{\mathbf k\in Q}
  e^{-\epsilon|\mathbf k|^2+\mathbf k\cdot\boldsymbol\ell}.
\end{aligned}
\tag{6}
\]

This is an exact representation of the full lift sum. It converges normally wherever the original density and multipliers are regular. It is not an assertion that integrating (6) over the physical cycle preserves the index; shifting that cycle through the \(p\)-direction may cross divisors.

The same character occurs in the corrected Bethe coordinate. On the trace hyperplane,

\[
A_i=(-1)^{N-1}e^{2\pi iN R_i}.
\tag{7}
\]

Thus the lift character is \(e^{2\pi iN\mathbf k\cdot\mathbf R}\). Continuing the physical inverse branch and returning along the periodic completion branch instead gives its reciprocal. Replacing \(\boldsymbol\ell\) by \(-\boldsymbol\ell\) leaves (6) unchanged.

## Theta formula and exact escape rate

Poisson summation on \(Q\), applied first for imaginary \(\boldsymbol\ell\) and then continued holomorphically, gives

\[
\boxed{\displaystyle
\Theta_{\epsilon,Q}(\boldsymbol\ell)
=\frac{(\pi/\epsilon)^{(N-1)/2}}{\sqrt N}
\sum_{\lambda\in P}
\exp\!\left[
\frac{(\boldsymbol\ell-2\pi i\lambda)
      \cdot(\boldsymbol\ell-2\pi i\lambda)}
     {4\epsilon}
\right].}
\tag{8}
\]

The quadratic form in (8) is complex bilinear. In particular, for \(\boldsymbol\ell=\mathbf x+i\mathbf y\),

\[
\operatorname{Re}
\bigl[(\boldsymbol\ell-2\pi i\lambda)^2\bigr]
=|\mathbf x|^2-|\mathbf y-2\pi\lambda|^2.
\tag{9}
\]

For every fixed \(N\) and fixed \(\boldsymbol\ell\),

\[
\boxed{\displaystyle
\limsup_{\epsilon\downarrow0}
\epsilon\log|\Theta_{\epsilon,Q}(\boldsymbol\ell)|
=\frac14\left[
|\mathbf x|^2-\operatorname{dist}(\mathbf y,2\pi P)^2
\right].}
\tag{10}
\]

This includes points on a Voronoi boundary. To see this, let \(d\) be the displayed distance, and let \(\mathcal M\) be the finite set of nearest lattice points. Factoring the largest exponential in (8) leaves

\[
\sum_{\lambda\in\mathcal M}
\exp\!\left[
\frac{i\,\mathbf x\cdot(\mathbf y-2\pi\lambda)}
     {2\epsilon}
\right]
 +O(e^{-c/\epsilon})
\tag{11}
\]

for some \(c>0\). The finite trigonometric sum in (11) is not identically zero: after equal frequencies are grouped, every coefficient is a positive integer. Its mean square on the variable \(1/\epsilon\) is positive, so it stays bounded away from zero along an unbounded sequence. The remaining lattice points have a strictly larger distance and give the indicated exponentially smaller term. This proves the lower limsup; the same Poisson series gives the upper bound. The polynomial prefactor in (8) does not change (10).

The weight lattice has the elementary covering bound

\[
\boxed{\displaystyle
\operatorname{dist}(\mathbf y,2\pi P)^2\le\pi^2N
\quad(\mathbf y\in H_{\mathbb R}).}
\tag{12}
\]

Indeed, round each coordinate of \(\mathbf y/(2\pi)\) to an integer and project the resulting vector orthogonally to the trace hyperplane. Projection cannot increase the error, whose squared norm before projection is at most \(N/4\).

For \(\mathbf x=0\), (8) is the usual narrowing lattice heat kernel, whose distributional concentration lies at \(\mathbf y\in2\pi P\). The physical Bethe multipliers need not have unit modulus. The positive term \(|\mathbf x|^2/(4\epsilon)\) is then an actual signed growth term, with the possible oscillations already accounted for by (10).

## Explicit physical configuration

The needed nonunit multiplier is especially strong at a fixed physical angle. Set

\[
x_0=\zeta^{-2},\qquad |x_0|=1.
\tag{13}
\]

At \(\delta=0\), the numerator factor \(\theta_p(vx_0)^2=\theta_p(p)^2\) has a double zero. All the other theta factors in (1) are nonzero there. The identities

\[
\theta_p(pz)=-z^{-1}\theta_p(z),
\qquad
\theta_p'(1)=-(p;p)_\infty^2
\tag{14}
\]

therefore give the explicit expansion

\[
\boxed{\displaystyle
\mathcal R_\delta(x_0)
=c_p\,\delta^2[1+O(\delta)],
\qquad
c_p=-\frac{\zeta(p;p)_\infty^4}
{4\theta_p(\zeta^{-2})\theta_p(\zeta^{-1})}\ne0.}
\tag{15}
\]

For example, \(vx_0=pe^{\delta/2}\), so its theta factor is
\((p;p)_\infty^2\delta/2+O(\delta^2)\). The other denominator factor at zero regulator is
\(\theta_p(p\zeta^{-1})=-\zeta\theta_p(\zeta^{-1})\), which gives precisely the constant in (15).

Along the balanced sequence,

\[
\delta_N=\frac{\beta}{N^2},
\qquad
L_N:=\log|\mathcal R_{\delta_N}(x_0)|
=-4\log N+\log|c_p\beta^2|+O(N^{-2}).
\tag{16}
\]

Put \(n=\lfloor N/2\rfloor\), \(m=N-n\). First consider \(n\) unit holonomies near \(1\) and \(m\) near \(x_0\). At exact coincidences within each cluster, the Bethe multipliers are still regular because \(\mathcal R_\delta(1)=-1\). Their real logarithms are

\[
x_i=-mL_N\quad(i\text{ in the first cluster}),
\qquad
x_i=nL_N\quad(i\text{ in the second cluster}).
\tag{17}
\]

Consequently

\[
|\mathbf x|^2=nmN L_N^2
=4N^3\log^2N+O(N^3\log N).
\tag{18}
\]

To obtain regular, nonzero full densities, take distinct angles in boxes of width \(N^{-4}\) around these two centers. A common rotation then imposes the \(SU(N)\) determinant constraint without changing any pair ratio. Near \(x_0\), the angular logarithmic derivative of \(\mathcal R_{\delta_N}\) is \(O(\delta_N^{-1})\), from the separated double zero at \(p/v=x_0e^{-\delta_N/2}\). Thus these perturbations change each cross-cluster logarithm by \(O(N^{-2})\). Near \(1\), the logarithmic derivative is uniformly bounded. Summing over partners changes each \(x_i\) by only \(O(N^{-1})\), so (18) remains valid throughout these boxes.

At positive regulator the physical gamma factors have no chiral pole or zero at these generic distinct unit holonomies, and the vector zeros at coincidences have been avoided. Hence \(\mathcal F_N\ne0\). No lower bound on its modulus is required for the following limit, since it is independent of \(\epsilon\).

Combining (10), (12), and (18) proves, at these actual physical configurations,

\[
\boxed{\displaystyle
\limsup_{\epsilon\downarrow0}
\epsilon\log|\Theta_{\epsilon,Q}(\boldsymbol\ell)|
=N^3\log^2N+O(N^3\log N).}
\tag{19}
\]

The same formula holds with \(\Theta_{\epsilon,Q}\) replaced by the complete lift density \(\mathscr P_{N,\epsilon}\). The order of limits is explicit: for each fixed sufficiently large \(N\), first take the limsup as \(\epsilon\downarrow0\); then estimate its coefficient as \(N\to\infty\).

In particular, the theta function has no finite pointwise projector limit on this open physical region. A regulator-dependent scalar normalization valid at the trivial Bethe character cannot repair this: at \(\boldsymbol\ell=0\), (8) has only polynomial growth \((\pi/\epsilon)^{(N-1)/2}/\sqrt N\), whereas (19) is exponential in \(1/\epsilon\).

## What the theta representation changes

The theta sum does have exact automorphy:

\[
\begin{aligned}
\Theta_{\epsilon,Q}(\boldsymbol\ell+2\pi i\lambda)
&=\Theta_{\epsilon,Q}(\boldsymbol\ell),
&&\lambda\in P,\\
\Theta_{\epsilon,Q}(\boldsymbol\ell+2\epsilon\mathbf q)
&=e^{\epsilon|\mathbf q|^2+\mathbf q\cdot\boldsymbol\ell}
  \Theta_{\epsilon,Q}(\boldsymbol\ell),
&&\mathbf q\in Q.
\end{aligned}
\tag{20}
\]

Its transverse period is proportional to \(\epsilon\). Therefore its theta description lives on a degenerating complex torus; it does not supply a fixed physical elliptic curve with a bounded finite-degree projector as \(\epsilon\) is removed. Equation (19) is the quantitative failure in the actual source.

There is also no finite collection of scalar periodic inverse branches that removes the character. Where the physical and completion continuations can be compared as regular germs, their composition returns to the same corrected coordinate and acts on the residual by

\[
\mathcal B_\alpha(\mathbf R)
\longmapsto
e^{-2\pi iN\mathbf q\cdot\mathbf R}
\mathcal B_\alpha(\mathbf R).
\tag{21}
\]

If this operation merely permuted a finite collection of such germs, some finite iterate would return to the same germ. For a nonzero residual this would require
\(e^{-2\pi iNk\mathbf q\cdot\mathbf R}=1\) on an open set, for some positive integer \(k\), which is impossible when \(\mathbf q\ne0\). A character-valued line bundle or an infinite lift index retains this information; a finite relabeling does not. This observation does not forbid more general theta sections or grouped currents across the discriminant.

## Consequence

The Gaussian Bloch lift (6) is an exact full-source theta representation, with branch-independent logarithms and the correct root/weight lattices. Equations (15)–(19) show why its natural regulator removal fails on the physical cycle itself. It cannot be used as a bounded spectral projection onto the trivial Bethe character, nor can its pointwise growth be absorbed into an \(e^{O(N^2)}\) bound uniform in the regulator.

No conclusion about the signed integral of the escaping region follows from this pointwise result. Oscillation, contour displacement, or a grouped residue formula could still cancel or reorganize these terms. Such a construction must provide that cancellation explicitly; the theta representation alone does not estimate the compact-cycle-minus-completion current.
