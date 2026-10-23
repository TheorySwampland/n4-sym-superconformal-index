# Critical alternating cell and its logarithmic correction

Date: 2026-10-23. The frozen half-density microscopic equation behind the balanced folded grid has no finite two-periodic correction at the physical Gaussian coupling. Keeping the rank-suppressed displacement term produces an explicit nonlinear cell, whose correction is of order $(\log N)/N$ and whose physical Jacobian is of order $\log N$, rather than $N$.

This is an exact result for the specified frozen cell. It supplies a necessary change of scale for a two-periodic local construction, not an all-rank stationary-point theorem for the full physical force. A subsequent [period-four construction](finite-beta-period-four-critical-cell-28.md) gives a bounded, nondegenerate cell at the same half density by using grouped colors. Consequently the obstruction here must not be generalized to arbitrary periodic microscopic structure. Matching either construction to the varying balanced lift, retaining the smooth nonlocal source, and treating the outer edge remain open. The deductions await independent review.

The starting physical force and balanced grid are given in [the linear-step note](finite-beta-balanced-fold-linear-step.md). The companion [sharp difference-kernel bound](finite-beta-discrete-difference-kernel-28.md) explains separately why bounded discrepancy alone does not produce a correction smaller than one mesh interval.

## Frozen equation

Near folded position $x=1/2$, the two physical lifts are approximately $1/2$ and $-1/2$. The balanced rounding word has alternating stretches there. At microscopic scale, replace that varying word by the exact two-periodic configuration

$$
q_{2\ell}=2\ell+a,\qquad
q_{2\ell+1}=2\ell+1-a,
\qquad \ell\in\mathbb Z.
\tag{1}
$$

Here $q$ is measured in mesh units: the physical displacement of the even population is $u=a/N$, and that of the odd population is $-u$.

The physical cotangent force has residue $2$ at each integer divisor. In the frozen infinite lattice, the same-population symmetric principal sum vanishes. The other population gives exactly

$$
2\operatorname{PV}\sum_{\ell\in\mathbb Z}
\frac{1}{2a-1-2\ell}
=\pi\cot\!\left(\frac{\pi(2a-1)}2\right)
=-\pi\tan(\pi a).
\tag{2}
$$

The identity follows directly by pairing positive and negative integers in the partial-fraction expansion of the cotangent; it is normally convergent after pairing away from its poles. The opposite population has the opposite force.

The Gaussian part of the actual force is $2\pi i s$. Freezing the undisturbed lift at $s=1/2$ and retaining its displacement gives the scalar equation

$$
G_N(a):=-\pi\tan(\pi a)+i\pi+
\frac{2\pi i a}{N}=0.
\tag{3}
$$

Equation (3) is the model studied here. Its constant and displacement coefficients come from the actual physical Gaussian force. The replacement of the complete finite configuration by (1), however, is a model reduction: the periodic and affine source and the variation of the folded density have not been proved to contribute a negligible remainder in this microscopic regime.

## Critical obstruction

Dropping the last term in (3) gives

$$
\tan(\pi a)=i.
\tag{4}
$$

There is no finite complex solution. Indeed, with $z=e^{2\pi i a}\ne0$,

$$
\tan(\pi a)=-i\frac{z-1}{z+1};
$$

equating this to $i$ would require $z=0$. A pole of the tangent cannot solve (4) either.

More generally, replacing the frozen constant by $i\pi\lambda$, $0\le\lambda<1$, and still omitting the displacement term gives the branch

$$
a_\lambda=\frac{i}{\pi}\operatorname{arctanh}\lambda
=\frac{i}{2\pi}\log\frac{1+\lambda}{1-\lambda}.
\tag{5}
$$

It escapes every bounded microscopic set as $\lambda\uparrow1$. Thus a homotopy that solves only this frozen, rank-independent cell cannot remain uniformly bounded at the physical endpoint.

This excludes a finite two-periodic limiting correction for that model. It does not exclude a nonperiodic microscopic configuration, a different global critical point, or a matched construction whose microscopic correction grows with rank.

## Exact regularized cell

Put

$$
v=-2\pi i a,
\qquad a=\frac{i v}{2\pi}.
\tag{6}
$$

Using $\tan(i v/2)=i\tanh(v/2)$, equation (3) becomes

$$
\boxed{\quad v(e^v+1)=2\pi iN.\quad}
\tag{7}
$$

No approximation has been made between (3) and (7). In particular, the extra $+1$ in (7) is retained.

Let $z_N=2\pi iN$, and let $v_N^{(0)}$ denote the solution of

$$
v_N^{(0)}e^{v_N^{(0)}}=z_N
\tag{8}
$$

with positive real part and imaginary part in $(0,\pi/2)$, for sufficiently large $N$. This is the principal Lambert branch. There is one solution of (7) in a disk

$$
|v-v_N^{(0)}|\le
3\frac{|v_N^{(0)}|}{|z_N|}
\tag{9}
$$

for every sufficiently large integer $N$.

To prove this claim, set $v=v_N^{(0)}+\eta$ and use the principal logarithms near $1$. Equation (7) is equivalent within this disk to the fixed-point equation

$$
\eta=\Psi_N(\eta):=
\log\!\left(1-\frac{v_N^{(0)}+\eta}{z_N}\right)
-\log\!\left(1+\frac{\eta}{v_N^{(0)}}\right).
\tag{10}
$$

Write $r_N=3|v_N^{(0)}|/|z_N|$. Since $|v_N^{(0)}|\to\infty$ and $r_N\to0$, the disk is contained in both logarithm domains, and

$$
\sup_{|\eta|\le r_N}|\Psi_N'(\eta)|
\le
\frac1{|z_N|-|v_N^{(0)}|-r_N}
+\frac1{|v_N^{(0)}|-r_N}
<\frac12
\tag{11}
$$

for sufficiently large $N$. Also,

$$
|\Psi_N(0)|
\le\frac43\frac{|v_N^{(0)}|}{|z_N|}
<\frac{r_N}{2}.
\tag{12}
$$

The map is therefore a contraction of the closed disk into itself. The logarithms used in (10) remain their branches at zero, so exponentiating neither adds nor removes a solution in that disk. This proves existence and local uniqueness for every sufficiently large integer rank.

## Scale and stiffness

Let

$$
L_N=\log(2\pi N)+\frac{\pi i}{2}.
$$

Solving $v+\log v=L_N$ by one further contraction near $L_N-\log L_N$ gives

$$
v_N^{(0)}=L_N-\log L_N
+O\!\left(\frac{\log\log N}{\log N}\right).
\tag{13}
$$

Indeed the substitution $v=L_N-\log L_N+\xi$ reduces to
$\xi=-\log[1-(\log L_N-\xi)/L_N]$, whose derivative is $O(1/\log N)$ on a disk of radius $C\log\log N/\log N$. Combining (9) and (13), the physical even-population displacement satisfies

$$
\boxed{
\begin{aligned}
\operatorname{Im}u_N
&=\frac{\log(2\pi N)-\log\log(2\pi N)}{2\pi N}
+O\!\left(\frac{\log\log N}{N\log N}\right),\\
\operatorname{Re}u_N
&=-\frac1{4N}+O\!\left(\frac1{N\log N}\right).
\end{aligned}}
\tag{14}
$$

The first estimate uses only the displayed accuracy in (13). For the sharper imaginary-coordinate control needed by the second, write $v_N^{(0)}=A+iB$. The branch relation gives $B+\arg(A+iB)=\pi/2$, with $0<B<\pi/2$ and $A\asymp\log N$, hence $B=\pi/2+O(1/\log N)$. Equation (9) preserves that estimate.

Adjacent populations differ by $2u_N$, whose ratio to one original mesh interval diverges like $(\log N)/\pi$. Nevertheless, the branch lies increasingly far from the alternating cotangent poles in the imaginary microscopic direction. A disk requiring every displacement difference to be smaller than its original real mesh interval cannot contain this branch.

The derivative with respect to the physical displacement $u=a/N$ is

$$
\frac{d}{du}G_N(Nu)
=-\pi^2N\sec^2(\pi Nu)+2\pi i.
\tag{15}
$$

At the solution, equation (7) gives the exact identity

$$
\boxed{
\frac{d}{du}G_N(Nu_N)
=2\pi i(v_N+1)-\frac{v_N^2}{N}.
}
\tag{16}
$$

Its modulus is $2\pi\log N\,[1+o(1)]$. The corresponding initial-grid derivative has modulus $\pi^2N[1+o(1)]$. Thus this microscopic direction loses most of its original $N$-scale stiffness while remaining nondegenerate on the constructed cell branch.

## Consequence for the physical construction

The cell calculation makes two concrete distinctions useful for the next step.

* A bounded microscopic correction is already impossible in the frozen two-periodic critical model. Enlarging a Taylor constant cannot repair that model at fixed microscopic radius.
* The retained rank-suppressed term resolves the two-periodic cell at logarithmic microscopic separation, with an explicit locally unique branch and a nonzero Jacobian. A matched approximation can allow that scale or use a different microscopic organization. The bounded grouped period-four branch is an explicit realization of the latter option.

The full physical grid has a spatially varying rounding word and smooth nonlocal interactions. The result above does not prove that its solution has (14), nor that the scalar branch supplies a valid preconditioner for every microscopic block. The missing task is an actual full-source matched estimate, including the transition between local color densities and the outer edge. Physical-cycle incidence, integrated normalization, and signed cancellation remain separate obligations even if such a stationary construction succeeds.

The [scalar calculation](finite_beta_critical_microscopic_cell.py) and [data](finite_beta_critical_microscopic_cell.json) evaluate (7), its displacement, and its exact derivative. They are high-precision diagnostics of the proved scalar equation, not interval certificates for the original index.
