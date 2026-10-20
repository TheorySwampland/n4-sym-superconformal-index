# Physical-cycle monodromy of the corrected coordinate

Date: 2026-10-20. The corrected Gaussian coordinate is an exact logarithmic coordinate for the Bethe map. On the physical gauge torus, a fundamental period loop becomes an integer root-lattice translation in that coordinate. The continued residual then acquires the inverse Gaussian multiplier, whereas the local branch used for the periodic Chern–Simons completion remains periodic. These are different inverse-map continuations.

This is an exact obstruction to identifying the completed local Gaussian current with the original physical cycle using the same periodic residual branch. It does not obstruct a closure that sums the required branches and retains their critical, boundary, and capture currents. At the basic Bethe grid the multiplier is one, so the obstruction is invisible to the exact local grid evaluation.

## Full source and corrected map

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad
p=e^L,\qquad
\omega=\frac{2\pi i}{L}
=-\frac{15}{4}-\frac{5i\sqrt{15}}4,
\tag{1}
$$

and

$$
t=e^{-\delta+2\pi i/5},\qquad
v=pe^{\delta/2+4\pi i/5},\qquad
tv^2=p^2,\qquad 0<\delta<\beta/2.
\tag{2}
$$

Let \(W_\delta\) be the complete unordered gamma pair factor. Its multiplicative transport is

$$
\begin{aligned}
W_\delta(px)&=\mathcal R_\delta(x)W_\delta(x),\\
\mathcal R_\delta(x)
&=-x\,
\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2},\\
\mathcal R_\delta(px)&=\mathcal R_\delta(x),\qquad
\mathcal R_\delta(x^{-1})=\mathcal R_\delta(x)^{-1}.
\end{aligned}
\tag{3}
$$

Work on the trace hyperplane

$$
\mathsf H=\{\mathbf r\in\mathbb C^N:\ \sum_i r_i=0\},
\qquad
\mathsf Q=\mathsf H\cap\mathbb Z^N,
\tag{4}
$$

with \(z_i=p^{r_i}\). The physical \(SU(N)\) torus is parameterized by \(\mathbf r=\omega\mathbf s\), \(\mathbf s\in\mathsf H_{\mathbb R}/\mathsf Q\).

The local factorization and Gaussian change of coordinate are developed in [finite-beta-bethe-gaussian-normal-form.md](finite-beta-bethe-gaussian-normal-form.md). Write its odd, one-periodic logarithm as

$$
\mathcal R_\delta(p^r)
=-\exp[2\pi i r+h_\delta(r)].
\tag{5}
$$

On its initial analytic collar, \(h_\delta\) is the convergent Fourier function of \(e^{2\pi i r}\). Define

$$
a_i(\mathbf r)=\frac1{2\pi iN}\sum_{j\ne i}h_\delta(r_i-r_j),
\qquad
y_i=r_i+a_i(\mathbf r).
\tag{6}
$$

Oddness gives \(\sum_i a_i=0\), so \(\mathbf y\in\mathsf H\).

Let

$$
A_i(\mathbf r)=\prod_{j\ne i}\mathcal R_\delta(p^{r_i-r_j}).
\tag{7}
$$

Then the corrected map satisfies the exact identity

$$
\boxed{
\exp(2\pi iN y_i)=(-1)^{N-1}A_i(\mathbf r).
}
\tag{8}
$$

Indeed, \(\sum_{j\ne i}(r_i-r_j)=Nr_i\) on \(\mathsf H\), and (5) supplies the remaining term in (6). Thus the corrected coordinate is a local logarithm of the actual Bethe map. Its analytic continuation is determined by logarithmic monodromy of that map.

## Winding on the physical torus

At positive regulator,

$$
|p|<|t|<1,\qquad |p|<|v|<1.
\tag{9}
$$

For either \(a=t\) or \(a=v\), every factor in

$$
\theta(ax;p)
=\prod_{n\ge0}(1-ap^n x)(1-p^{n+1}/(ax))
\tag{10}
$$

has zero winding as \(x\) traverses the unit circle. Both coefficients have modulus strictly below one. Normal convergence allows the windings to be summed. The same holds for \(\theta(a/x;p)\). The prefactor \(-x\) in (3) therefore gives

$$
\boxed{
\operatorname{wind}_{|x|=1}\mathcal R_\delta(x)=1.
}
\tag{11}
$$

In particular, \(\mathcal R_\delta\) has no zero or pole on that circle. The factors \(A_i\) are finite and nonzero everywhere on the original physical gauge torus, including eigenvalue coincidences.

For \(\mathbf q\in\mathsf Q\), traverse the physical loop

$$
\mathbf s(u)=\mathbf s_0+u\mathbf q,\qquad 0\le u\le1.
\tag{12}
$$

The ratio \(z_i/z_j\) winds \(q_i-q_j\) times. Equation (11) gives

$$
\Delta\log A_i
=2\pi i\sum_{j\ne i}(q_i-q_j)
=2\pi iNq_i.
\tag{13}
$$

Choose the logarithms in (8) continuously on the universal cover of the physical torus, with \(\sum_i y_i=0\). It follows that

$$
\boxed{
\mathbf y(\mathbf s+\mathbf q)
=\mathbf y(\mathbf s)+\mathbf q,
\qquad \mathbf q\in\mathsf Q.
}
\tag{14}
$$

This statement does not assume that the corrected map has nonzero Jacobian on the whole physical cycle. It is a statement about its continuous logarithmic lift.

It also determines the unpunctured homology class of its image. The homotopy
\((1-u)\mathbf s+u\mathbf y(\mathbf s)\) is equivariant under \(\mathsf Q\). Hence the image of the physical torus in \(\mathsf H/\mathsf Q\) is homologous to the real root-lattice torus. Deleting a discriminant or a pole divisor can change which such homotopies are legal for the integration form; the preceding homotopy makes no claim that they are avoided.

## Two inverse-map continuations

Put

$$
\mathcal F_N(\mathbf r)
=\prod_{i<j}W_\delta(p^{r_i-r_j}),
$$
$$
G_N(\mathbf y)
=e^{\pi iN\sum_i y_i^2}
\prod_{i<j}4\sin^2\!\pi(y_i-y_j).
\tag{15}
$$

At a regular inverse branch \(\mathbf r_\alpha(\mathbf y)\), define the residual density by

$$
\mathcal F_N(\mathbf r)\,d\mathbf r
=G_N(\mathbf y)\,\mathcal B_\alpha(\mathbf y)\,d\mathbf y.
\tag{16}
$$

Here \(d\mathbf r,d\mathbf y\) are corresponding translation-invariant top forms on \(\mathsf H\); \(\mathcal B_\alpha\) includes the inverse Jacobian and all full-source factors. Any fugacity-only normalization is immaterial to the monodromy.

For \(\mathbf q\in\mathsf Q\), the pure Gaussian density obeys

$$
\boxed{
G_N(\mathbf y+\mathbf q)
=e^{2\pi iN\,\mathbf q\cdot\mathbf y}\,G_N(\mathbf y).
}
\tag{17}
$$

The sine squares are unchanged. The other Gaussian factor is
\(e^{\pi iN\|\mathbf q\|^2}=1\), since
\(\|\mathbf q\|^2\equiv\sum_iq_i=0\pmod2\).

There are now two distinct paths to the same translated corrected coordinate.

For a real-period, or \(B\)-direction, shift \(\mathbf r\mapsto\mathbf r+\mathbf q\), the periodic function \(h_\delta\) in (6) is unchanged. Thus \(\mathbf y\mapsto\mathbf y+\mathbf q\), while the exact full-kernel transport gives

$$
\mathcal F_N(\mathbf r+\mathbf q)
=\mathcal F_N(\mathbf r)\prod_iA_i(\mathbf r)^{q_i}
=e^{2\pi iN\,\mathbf q\cdot\mathbf y}\,
\mathcal F_N(\mathbf r).
\tag{18}
$$

The Jacobian is also unchanged. This is the continuation on which the local residual is periodic:

$$
\boxed{
\mathcal B_{\alpha_B}(\mathbf y+\mathbf q)
=\mathcal B_\alpha(\mathbf y).
}
\tag{19}
$$

For a physical \(A\)-direction loop, the source coordinate instead goes from \(\mathbf r\) to \(\mathbf r+\omega\mathbf q\). The full density returns exactly:

$$
\mathcal F_N(\mathbf r+\omega\mathbf q)
=\mathcal F_N(\mathbf r).
\tag{20}
$$

Equation (14) still gives \(\mathbf y\mapsto\mathbf y+\mathbf q\). The differential of the logarithmic Bethe map is periodic under the physical translation, so the inverse Jacobian has the same endpoint value on a continued regular germ. Combining (16), (17), and (20) yields

$$
\boxed{
\mathcal B_{\alpha_A}(\mathbf y+\mathbf q)
=e^{-2\pi iN\,\mathbf q\cdot\mathbf y}
\mathcal B_\alpha(\mathbf y)
=\left(\prod_iA_i^{q_i}\right)^{-1}
\mathcal B_\alpha(\mathbf y).
}
\tag{21}
$$

If the continuation encounters the Jacobian discriminant, a regular inverse branch must be continued around it or replaced by a grouped pushforward current. It cannot be passed through by simply retaining one regular branch. The logarithmic endpoint relation (14) remains valid independently of this issue.

Equations (19) and (21) are compatible because \(\alpha_A\) and \(\alpha_B\) need not be the same inverse branch. In the original variable their endpoints differ by \((\omega-1)\mathbf q\). Treating them as the same globally periodic residual branch would impose

$$
\left(1-e^{-2\pi iN\,\mathbf q\cdot\mathbf y}\right)
\mathcal B_\alpha(\mathbf y)=0
\tag{22}
$$

on an open set, which is impossible for a nonzero regular residual and nonzero \(\mathbf q\).

## Why the grid evaluation does not detect the cocycle

At the retained basic grid, \(A_i=1\) for every \(i\). Therefore

$$
e^{2\pi iN\,\mathbf q\cdot\mathbf y}
=\prod_iA_i^{q_i}=1
\qquad(\mathbf q\in\mathsf Q).
\tag{23}
$$

The residual values obtained from (19) and (21) agree at that locus. This explains why an exact Chern–Simons root-grid filter can reproduce the local basic Bethe contribution while leaving the global physical-cycle question open. The agreement is an evaluation at the trivial value of the cocycle, not an identity of its continuation on an open domain.

The same distinction applies to the Jacobian. A nonzero basic-grid Jacobian proves local invertibility there. It does not remove the discriminant or the branch monodromy away from the grid.

## Current consequence

The physical cycle becomes a compact root-lattice torus current in the logarithmic Bethe coordinate, carrying the residual continuation (21). The completed Chern–Simons integral uses a noncompact Gaussian current and the periodic branch (19). These currents cannot be identified by declaring the same residual periodic on both.

An exact replacement must account for the branch changes required by (21), together with any boundary, discriminant, and capture currents created while moving between the physical compact current and completed Gaussian sheets. The exact pure-kernel theta construction in [finite-beta-cs-lattice-periodization.md](finite-beta-cs-lattice-periodization.md) supplies Gaussian unfolding with the correct trace lattices and center cosets. It supplies a different theta density and does not supply the missing continuation of the physical residual.

Thus the local normal-form completion may retain the basic sector exactly, with its center multiplicity, while an explicit complementary current is still required for the original index. No estimate making that complementary signed current negligible follows from the cocycle computation.
