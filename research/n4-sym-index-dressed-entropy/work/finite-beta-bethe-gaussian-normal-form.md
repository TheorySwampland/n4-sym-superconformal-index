# Exact Gaussian normal form in a Bethe collar

Date: 2026-10-20. The complete physical pair weight admits an exact change of variables to the critical Chern–Simons Gaussian measure times a periodic analytic factor. The factor includes every modular Fourier mode and the exact Jacobian. It can be integrated by analytic root-grid quadrature, without truncating its Fourier series. A specified noncompact, Abel-regularized logarithmic-spiral completion consequently equals the basic Bethe sector exactly, with its center multiplicity and orientation recorded below.

This does not identify that completion with the original compact gauge cycle. The corrected variables are logarithms of the actual Bethe multipliers. Continuing their local inverse around a physical gauge period changes its sheet, and the local periodic factor acquires a nontrivial automorphy factor. The complementary sheet and capture current remains unestimated. The result is an exact completion formula, not a proof of the signed pressure of the full index. These new deductions await independent review.

## Full pair factor

Use the physical parameters, abelian factor \(\mathcal I_1\), and basic sector \(\mathcal B_N\) of [the basic Bethe sector](finite-beta-basic-bethe-sector.md). In particular,

$$
p=e^{2\pi i\tau},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
0<\delta\le10^{-2}.
$$

The balanced sequence \(\delta_N=\beta/N^2\) eventually lies in this interval. All formulas below retain the complete elliptic-gamma pair weight \(W_\delta\), including the higher modes. They extend to \(\delta=0\) in the modular collar.

The [affine pair normal form](finite-beta-affine-pair-normal-form.md) proves

$$
\boxed{
W_\delta(p^r)
=C_\delta
\exp\!\left[i\pi r^2+r\,h(e^{2\pi ir})
+v(e^{2\pi ir})\right](2\sin\pi r)^2,
\qquad
C_\delta=e^{2\mathcal S(\delta)-i\pi/6}.
}
\tag{1}
$$

Here \(h(w^{-1})=-h(w)\), \(v(w^{-1})=v(w)\), and both functions have normally convergent Laurent expansions on a fixed annulus containing \(100^{-1}\le |w|\le100\). Their exact coefficients and the scalar constant are given in that companion note. In particular no constant Fourier mode has been silently discarded.

For \(N\) additive coordinates, write

$$
r_{ij}=r_i-r_j,\qquad w_i=e^{2\pi ir_i},\qquad
\mathcal V_N(\mathbf r)
=\prod_{i<j}(2\sin\pi r_{ij})^2,
$$
$$
Q_N(\mathbf r)
=i\pi\sum_{i<j}r_{ij}^2
=i\pi\left[N\sum_i r_i^2-\left(\sum_i r_i\right)^2\right].
\tag{2}
$$

Define the correction and the new coordinate by

$$
a_i(\mathbf r)
=\frac{1}{2\pi iN}\sum_{j\ne i}h(w_i/w_j),
\qquad
R_i=r_i+a_i(\mathbf r).
\tag{3}
$$

Oddness gives \(\sum_i a_i=0\), so the center coordinate is unchanged. It also gives the exact square completion

$$
\boxed{
Q_N(\mathbf R)
=Q_N(\mathbf r)
+\sum_{i<j}r_{ij}h(w_i/w_j)
+i\pi N\sum_i a_i^2.
}
\tag{4}
$$

Indeed the middle term is \(\sum_i r_i\sum_{j\ne i}h(w_i/w_j)=2\pi iN\sum_i r_i a_i\). Formula (4) is algebraic; it is not an expansion in the small modular coefficients.

## Uniform inverse

The [modular Bethe collar](finite-beta-modular-bethe-collar.md) supplies the uniform bound

$$
\sup_{100^{-1}\le|w|\le100}
\bigl\{|h(w)|,\ |D h(w)|\bigr\}
\le L,\qquad L<0.335,\qquad D=w\partial_w.
\tag{5}
$$

Put \(x_i=2\pi ir_i\) and \(y_i=2\pi iR_i\). The inverse equation is

$$
x_i=y_i-\frac1N\sum_j h(e^{x_i-x_j}).
\tag{6}
$$

For every \(\mathbf y\) with \(|\operatorname{Re}y_i|<1/2\), its right side maps the closed polydisk \(\|\mathbf x-\mathbf y\|_\infty\le L\) into itself. Every pair difference in that polydisk has real part of magnitude less than \(1+2L<\log100\). The Lipschitz constant is at most \(2L<0.67\). Thus (6) has a unique solution, holomorphic in the fixed tube

$$
\boxed{
\mathcal T_N
=\left\{\mathbf R:
|\operatorname{Im}R_i|<\frac1{4\pi}\ \text{for every }i
\right\}.
}
\tag{7}
$$

This construction is uniform in \(N\) and \(\delta\). It is equivariant under permutations, common complex translations, and independent integer shifts:

$$
\mathbf r(\mathbf R+\mathbf k)=\mathbf r(\mathbf R)+\mathbf k,
\qquad \mathbf k\in\mathbb Z^N.
\tag{8}
$$

The Jacobian

$$
J(\mathbf r)=\det\frac{\partial\mathbf R}{\partial\mathbf r}
\tag{9}
$$

is analytic, periodic, and nonzero there. The center eigenvalue is one, and the remaining eigenvalues lie in \(|z-1|\le2L\). In particular

$$
(1-2L)^{N-1}\le |J|\le(1+2L)^{N-1}.
\tag{10}
$$

For real \(\mathbf r\), the graph \(\mathbf R(\mathbf r)\) obeys \(|\operatorname{Im}R_i|\le L/(2\pi)<1/(4\pi)\). Its straight bounded homotopy to the real plane stays inside (7).

## Periodic residual

With the inverse in (6), define

$$
\begin{aligned}
F_N(\mathbf R)
={}&C_\delta^{N(N-1)/2}
\exp\!\left[
\sum_{i<j}v(e^{2\pi i r_{ij}(\mathbf R)})
-i\pi N\sum_i a_i(\mathbf r(\mathbf R))^2
\right]\\
&\times
\frac{\mathcal V_N(\mathbf r(\mathbf R))}
{\mathcal V_N(\mathbf R)}
\frac1{J(\mathbf r(\mathbf R))}.
\end{aligned}
\tag{11}
$$

The apparent collision singularities in this formula are removable. If \(R_i-R_j=k\in\mathbb Z\), interchange coordinates \(i,j\), compensate by integer shifts, and apply uniqueness of (6). This gives \(r_i-r_j=k\). Conversely, a collision in \(\mathbf r\) gives the same collision in \(\mathbf R\) directly from (3). The biholomorphic map is transverse to each collision hyperplane. Hence the corresponding sine quotient extends holomorphically and is nonzero; the product extends across simultaneous collisions as well.

Thus \(F_N\) is symmetric, holomorphic, invariant under common translations, and individually one-periodic in every \(R_i\). On every smaller closed tube its Fourier series is absolutely summable. The exact differential-form identity is

$$
\boxed{
e^{\,i\pi(\sum_i r_i)^2}
\prod_{i<j}W_\delta(p^{r_{ij}})
\,d^N\mathbf r
=
e^{\,i\pi N\sum_i R_i^2}
\mathcal V_N(\mathbf R)F_N(\mathbf R)
\,d^N\mathbf R.
}
\tag{12}
$$

The added center Gaussian makes the right side a product Gaussian. Since both the physical weight and \(F_N\) are invariant under common translations, it can be removed explicitly after integration.

The terms \(r_{ij}h(w_i/w_j)\) in (1) cannot simply be dropped by a root-of-unity selection rule: they are not periodic. Their exact absorption into (3), together with the quadratic correction and Jacobian in (11), is what makes the analytic root-grid rule applicable.

## Exact analytic completion

Define the following integral, with the indicated holomorphic regulator:

$$
\mathfrak G_N(\delta)
=\lim_{\varepsilon\downarrow0}
\frac1{N!}\int_{\mathbb R^N}
e^{\,i\pi(\sum_i r_i)^2}
\prod_{i<j}W_\delta(p^{r_{ij}})
\exp\!\left[-\varepsilon\sum_iR_i(\mathbf r)^2\right]
\,d^N\mathbf r.
\tag{13}
$$

The regulator uses \(R_i^2\), not \(|R_i|^2\). This definition is part of the completion: no assertion of equivalence with an unspecified regularization is needed.

At each \(\varepsilon>0\), change variables by (3). Equation (12) puts the integral on a bounded periodic graph inside (7). The graph can be moved to \(\mathbb R^N\): on the side faces of a large box the Gaussian damping is quadratic in the real coordinates, whereas the bounded contour displacement changes its real exponent by at most a linear term. The side integrals therefore vanish.

The [analytic critical-CS quadrature](finite-beta-critical-cs-quadrature.md) then gives

$$
\boxed{
\mathfrak G_N
=Z_N^{\rm CS}\,F_N(\mathbf R^*),
\qquad
Z_N^{\rm CS}=e^{\,i\pi(N^2+2)/12},
}
\tag{14}
$$

where \(\{e^{2\pi iR_i^*}\}\) is any common rotation of the complete \(N\)th-root grid. The choice of common rotation is allowed because \(F_N\) is center invariant.

For completeness, the quadrature follows from the normalized one-body Abel moments

$$
\mu_k(\varepsilon)
=\exp\!\left[-\frac{\pi^2 k^2}{\varepsilon-i\pi N}\right],
\qquad |\mu_k(\varepsilon)|\le1.
\tag{15}
$$

At \(\varepsilon=0\), \(\mu_{k+N}=(-1)^N\mu_k\), so the moment functional is supported algebraically on the \(N\) nodes \(-e^{2\pi ij/N}\). The Vandermonde forces every node to be occupied once. Absolute Fourier summability permits dominated convergence from Laurent polynomials to the full analytic \(F_N\). This is why all periodic corrections in (11) are included in (14).

## Basic-sector normalization

Take the centered grid

$$
r_j^*=R_j^*=\frac{j-(N-1)/2}{N},
\qquad 0\le j<N.
\tag{16}
$$

Every sum \(\sum_jh(e^{2\pi i(r_i^*-r_j^*)})\) vanishes exactly, so \(a_i=0\) at the grid. Also

$$
\mathcal V_N(\mathbf r^*)=N^N,\qquad
Q_N(\mathbf r^*)=\frac{i\pi(N^2-1)}{12}.
\tag{17}
$$

Let \(\mathcal W_N=\prod_{i<j}W_\delta(p^{(i-j)/N})\) be the raw grid weight and \(J_*=J(\mathbf r^*)\). Equations (11) and (17) give

$$
F_N(\mathbf R^*)
=\frac{\mathcal W_N}
{e^{\,i\pi(N^2-1)/12}N^N J_*},
\qquad
\boxed{
\mathfrak G_N
=e^{i\pi/4}\frac{\mathcal W_N}{N^N J_*}.
}
\tag{18}
$$

The exact Fourier eigenvalues in the basic-sector note give

$$
J_*=d_N^{\,N-1}\mathcal D_N,\qquad
H_N=N^N\left(-\frac1\tau\right)^{N-1}J_*.
\tag{19}
$$

Here \(H_N\) is the standard basic Bethe Jacobian, and \(d_N,\mathcal D_N\) have exactly the definitions in that note. Consequently

$$
\boxed{
(-\tau\mathcal I_1)^{N-1}e^{-i\pi/4}
\mathfrak G_N
=\mathcal I_1^{N-1}\frac{\mathcal W_N}{H_N}
=\frac{\mathcal B_N}{N}.
}
\tag{20}
$$

This records the orientation explicitly. A logarithmic-spiral cycle oriented in the \(-\tau\) direction has differential factor \((-\tau)^{N-1}\). Reversing that convention multiplies the single-sheet formula by \((-1)^{N-1}\).

The factor \(e^{-i\pi/4}\) removes the auxiliary center Gaussian. Indeed, write \(r_i=s_i+c\), \(\sum_i s_i=0\), with \(s_N=-\sum_{i<N}s_i\). Then \(d^N\mathbf r=N\,d^{N-1}\mathbf s\,dc\), and

$$
N\int_{\mathbb R}e^{i\pi N^2c^2}\,dc=e^{i\pi/4}
\tag{21}
$$

in the same Abel sense. The correction has zero center and hence does not alter this separation. Finally, the usual \(N\) center copies in the basic \(SU(N)\) sector turn (20) into exactly \(\mathcal B_N\).

Thus the completed integral has the known balanced asymptotic

$$
N(-\tau\mathcal I_1)^{N-1}e^{-i\pi/4}\mathfrak G_N
=N\mathcal C_0e^{-\beta}
\exp\!\left[N^2\left(\frac{3\beta}{2}+\frac{7\pi i}{10}\right)\right]
\left[1+O(N^{-2})\right].
\tag{22}
$$

No local Gaussian approximation or nondegenerate triangular-core Hessian was used.

## Global continuation

The new coordinates have an exact Bethe interpretation. The modular pair multiplier is

$$
\mathscr R(w)=-w\,e^{h(w)},\qquad
A_i=\prod_{j\ne i}\mathscr R(w_i/w_j).
$$

Therefore

$$
\boxed{
A_i=(-1)^{N-1}
\exp\!\left[2\pi iN(R_i-\overline R)\right],
\qquad
\overline R=\frac1N\sum_iR_i.
}
\tag{23}
$$

The inverse used in (6) is one branch of the actual logarithmic Bethe map. Its periodicity in (8) comes from the \(p\)-period in the original holonomy. It does not identify analytic continuation around the other physical period with the same inverse branch.

In particular, on the original unitary cycle, the full multiplier has winding one in each relative holonomy. A physical root-lattice loop \(r_i\mapsto r_i+\tau^{-1}m_i\), \(\sum_i m_i=0\), continues the centered corrected coordinates by \(R_i\mapsto R_i+m_i\). The original physical density returns to itself, whereas the bare Gaussian density changes by

$$
\exp\!\left[
2\pi iN\sum_iR_i m_i+i\pi N\sum_i m_i^2
\right]
=\exp\!\left[2\pi iN\sum_iR_i m_i\right].
\tag{24}
$$

The last equality uses the even norm of the integer root lattice. The continued residual must acquire the inverse factor in (24). This is a concrete sheet automorphy obstruction to extending the single periodic residual (11) over the full physical gauge cycle. Critical fibers, chiral divisors, and capture currents may enter that continuation.

The [corrected-cycle monodromy](finite-beta-corrected-cycle-monodromy.md) records this obstruction and its current interpretation. The [lattice periodization](finite-beta-cs-lattice-periodization.md) gives the corresponding pure Gaussian theta identity and explains why its periodic-source hypothesis cannot absorb the physical automorphy factor. Formula (14) evaluates the specified collar completion; it does not remove the other inverse sheets or replace their incidence data by one.

## Remaining signed term

Let \(\mathcal I_N^{\rm phys}\) be the original compact \(SU(N)\) integral. The exact completion isolates the following remaining quantity:

$$
\boxed{
\mathfrak E_N
=\mathcal I_N^{\rm phys}
-N(-\tau\mathcal I_1)^{N-1}e^{-i\pi/4}\mathfrak G_N
=\mathcal I_N^{\rm phys}-\mathcal B_N.
}
\tag{25}
$$

Geometrically, this is the physical compact current minus the \(N\) specified oriented Abel completions, with all intervening sheet, cap, and capture contributions retained. No estimate of \(\mathfrak E_N\) is proved here. In particular, it is not an exponentially small error, a finite-mode remainder, or a discarded zero-Jacobian sector.

The pressure question is now exactly the question whether

$$
\frac1{N^2}\log\left|1+\frac{\mathfrak E_N}{\mathcal B_N}\right|
\longrightarrow0.
\tag{26}
$$

The local normal form and analytic quadrature prove the nonzero completed contribution in full. Establishing (26) still requires a global signed closure or a quantitative estimate of the complementary physical Bethe current.
