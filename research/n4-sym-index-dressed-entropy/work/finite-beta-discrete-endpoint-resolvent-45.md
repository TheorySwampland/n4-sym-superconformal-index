# Discrete resolvent at the regularized endpoint

Date: 2026-10-25. Batch 45. At finite rank, the complete critical-point equation has an exact Riccati form with a derivative term divided by \(N\). This term replaces the continuum soft-edge compatibility condition; it cannot be removed by invoking the cancellation that occurs in a different integration-by-parts identity.

For the explicit CS reference curve, the classical edge slope is of order \(\sqrt d\). Its discrete turning-point length is therefore \(N^{-2/3}d^{-1/6}\), and it meets the shrinking endpoint layer at \(Nd\asymp1\). This is a local resolution scale. A singular projection also has a logarithmic shoulder contribution, while pointwise quantile-force control has a stronger scale. Those distinctions are retained below. No finite-rank saddle or signed physical-cycle contribution is constructed.

## Exact finite-rank force

Fix distinct modular coordinates \(r_1,\ldots,r_N\), with no difference in \(\mathbb Z\), and assume reflection symmetry and exact trace zero. Set

\[
z_j=e^{2\pi ir_j},\qquad
\mu_N=\frac1N\sum_{j=1}^N\delta_{r_j},\qquad
P_m=\mu_N[e^{2\pi imr}],\quad
L_m=\mu_N[re^{2\pi imr}].
\tag{1}
\]

The variable \(z\) in this note is the modular exponential. It is not the physical gauge eigenvalue \(p^r\). A neighborhood of the ordered two-wrap arc carries the lifted logarithm \(r(z)\); this lift is used throughout.

Retain the complete physical modular bath \(\mathscr B_\delta[P,L]\) from [the endpoint moment block](finite-beta-endpoint-moment-block-44.md). With \(\tau=b_v/(2\pi)\), the conditional residual at the nodes is

\[
\begin{aligned}
e_j={}&\frac1N\sum_{k\ne j}\cot\pi(r_j-r_k)+f_N(r_j),\\
f_N(r)&=ir+\mathscr B_{\delta_N}[P,L](r)
-2\tau R\sin(b_vr),
\qquad\delta_N=\beta/N^2.
\end{aligned}
\tag{2}
\]

Every physical source mode is retained in \(\mathscr B\). The regular pair force is odd and vanishes at coincidence, so including its diagonal in the empirical moment formula creates no additional self term. The term \(ir_j\) is exact because \(N^{-1}\sum_k(r_j-r_k)=r_j\). The complete physical critical equation is \(e_j=0\) and \(R=0\); a conditional critical array can have \(R\ne0\).

Define the rational empirical resolvent and its regular part at a node by

\[
C_N(z)=\frac1N\sum_{j=1}^N\frac1{z-z_j},\qquad
C_{N,j}^{\rm reg}=\frac1N\sum_{k\ne j}\frac1{z_j-z_k}.
\tag{3}
\]

Since \(\cot\pi(r_j-r_k)=i(z_j+z_k)/(z_j-z_k)\), equation (2) is equivalent to

\[
2z_j C_{N,j}^{\rm reg}
=1-\frac1N+i f_N(r_j)-i e_j.
\tag{4}
\]

In particular, the \(1/N\) diagonal term is present in the deterministic critical-point equation.

## Riccati identity and force defect

On a lifted neighborhood containing the nodes, define the holomorphic function

\[
A_N(z)=\frac{1-N^{-1}+i f_N(r(z))}{z}
\tag{5}
\]

and its divided-difference average

\[
E_N(z)=\frac1N\sum_{j=1}^N
\frac{A_N(z)-A_N(z_j)}{z-z_j}.
\tag{6}
\]

Every apparent singularity of (6) is removable. The lift, complete source, and empirical moments make \(A_N\) and \(E_N\) locally holomorphic even though neither is a globally periodic physical-torus observable.

Partial fractions give the exact identity

\[
C_N(z)^2+\frac1N C_N'(z)
=\frac2N\sum_j\frac{C_{N,j}^{\rm reg}}{z-z_j}.
\tag{7}
\]

Combining (4)–(7) yields

\[
\boxed{\quad
C_N^2-A_NC_N+E_N+\frac1N C_N'
=-\frac{i}{N}\sum_j\frac{e_j}{z_j(z-z_j)}.
\quad}
\tag{8}
\]

This is an exact complete-source force-defect formula at every finite \(N\). No continuum limit or quadrature estimate is used.

Put

\[
y_N=C_N-\frac12A_N,\qquad
Q_N=\frac14A_N^2-E_N-\frac1{2N}A_N'.
\tag{9}
\]

Then

\[
\boxed{\quad
y_N^2+\frac1N y_N'
=Q_N-\frac{i}{N}\sum_j\frac{e_j}{z_j(z-z_j)}.
\quad}
\tag{10}
\]

At a critical array, the right side is holomorphic. Conversely, the residue of the left side at \(z_j\), after the holomorphic term \(Q_N\) is subtracted, is \(-ie_j/(Nz_j)\). Distinct nodes therefore make holomorphy equivalent to all the critical equations. The double poles cancel exactly between \(y_N^2\) and \(y_N'/N\).

On a simply connected lifted neighborhood, the gauge transform

\[
\psi_N(z)=\exp\!\left[-\frac N2\int^z A_N(w)\,dw\right]
\prod_{j=1}^N(z-z_j)
\tag{11}
\]

satisfies \(\psi_N'/\psi_N=Ny_N\). Thus an exact critical array obeys the local scalar equation

\[
\boxed{\qquad \psi_N''=N^2Q_N\psi_N.\qquad}
\tag{12}
\]

The potential \(Q_N\) still depends on the empirical moments and nodes through (5)–(6). Equation (12) is an equivalent self-consistent formulation, not a solved differential equation with an independently prescribed potential.

This identifies the finite-rank replacement for the continuum endpoint projection. The empirical resolvent is rational and has simple poles at the particles. It has no soft branch cut on which one can directly impose the continuum condition \(\mathscr P_dh=0\). Replacing those poles by a branch cut before controlling the derivative term in (10) removes precisely the correction that can alter compatibility.

The [finite-rank loop calculation](finite-beta-finite-rank-loop-contact-45.md) gives the same correction in test-function form. For integer modular moments it is \(-(n/N)P_n\). An integration-by-parts identity for an admissible integration cycle has an additional divergence term and is a different statement. Neither its cancellation nor an action quadrature estimate proves that the derivative term in (10) is negligible for a deterministic array.

## Exact edge slope of the CS reference

The following calculation concerns the explicit bare CS reference measure. That measure is not a complete physical conditional saddle, as proved in batch 44. It nevertheless supplies an exact local curve against which the discrete term can be measured.

Let

\[
t=t_0+d,\quad t_0=-2\pi i,\quad
B=2\operatorname{arcosh}(e^{d/2}),\quad
a=1+\frac{iB}{2\pi},\quad
\alpha=e^{-B},\quad\lambda=e^B,
\qquad d>0.
\tag{13}
\]

For its continuum Cauchy transform \(C_d\), the bare force equation gives

\[
C_{d,+}+C_{d,-}=A_d,
\qquad
A_d(z)=\frac{1-c_dr(z)}z,
\qquad c_d=\frac{t_0}{t}.
\tag{14}
\]

Define \(y_d=C_d-A_d/2\). It changes sign across the cut. The positive angular endpoint \(r=a\) maps to \(z=\alpha\). In the density differential \(d\mu_d=\rho_d(r)dr\), the known endpoint expansion is

\[
\rho_d(r)=K_d(a-r)^{1/2}
\left[1+O\!\left(\frac{|a-r|}{\sqrt d}\right)\right],
\quad
K_d=-\frac{2i}{t}\sqrt{-2ih_d},
\quad h_d=\pi\sqrt{1-e^{-d}}.
\tag{15}
\]

The remainder is uniform for \(|a-r|\le c\sqrt d\), with fixed sufficiently small \(c\). This follows directly by expanding the inverse cosine: its argument has first derivative \(-ih_d\) at the endpoint and bounded second derivative, so the relative quadratic correction is \(O(|a-r|/\sqrt d)\).

Because \(d\mu_d=\rho_d\,dz/(2\pi iz)\), the Cauchy jump is \(C_{d,+}-C_{d,-}=-\rho_d/z\). Hence \(y_{d,+}^2=\rho_d^2/(4z^2)\), and \(Q_d:=y_d^2\) extends holomorphically through the local cut. Substituting (15) and \(z-\alpha=2\pi i\alpha(r-a)+O((r-a)^2)\) gives the exact slope

\[
\boxed{\quad
Q_d(z)=k_d(z-\alpha)
\left[1+O\!\left(\frac{|z-\alpha|}{\sqrt d}\right)\right],
\qquad
k_d=-\frac{\sqrt{1-e^{-d}}}{t^2\alpha^3}.
\quad}
\tag{16}
\]

In particular,

\[
|k_d|\asymp\sqrt d,\qquad
|\lambda-\alpha|\asymp\sqrt d,
\qquad d\downarrow0.
\tag{17}
\]

The constants are independent of the original physical regulator: this is a property of the explicit bare reference curve. The full bath remains in the exact finite-rank equation (10).

## Local discrete scale

For a simple turning point with slope \(k_d\), the length at which the derivative term in (10) is comparable to the quadratic term is

\[
\ell_{N,d}=(N^2|k_d|)^{-1/3}
\asymp N^{-2/3}d^{-1/6}.
\tag{18}
\]

This scaling can be read directly without assuming a discrete solution. On the classical reference \(y_d\sim\sqrt{k_d(z-\alpha)}\),

\[
\left|\frac{y_d'/N}{y_d^2}\right|
\asymp\frac1{N\sqrt{|k_d|}|z-\alpha|^{3/2}}
\tag{19}
\]

in a fixed local sector away from the cut. It is of order one at (18). At a fixed fraction of the shrinking classical layer, \(|z-\alpha|=c\sqrt d\), it has order

\[
\boxed{\qquad \frac1{Nd}.\qquad}
\tag{20}
\]

Likewise,

\[
\boxed{\qquad
\frac{\ell_{N,d}}{\sqrt d}\asymp(Nd)^{-2/3}.
\qquad}
\tag{21}
\]

Thus \(Nd\to\infty\) separates a local discrete edge layer from the classical endpoint layer. When \(Nd=O(1)\), the two scales meet, and a perturbation argument that simply deletes \(y_N'/N\) is not uniform in that region. The exact equation still allows such a finite-rank balance; equations (18)–(21) do not prove that a critical array realizing it exists.

The same length follows from the positive-mass endpoint law. If \(u\) is the remaining mass to the endpoint, then

\[
a-r(u)=L_d u^{2/3}[1+o(1)],
\qquad
L_d=\left(\frac3{2K_d}\right)^{2/3},
\qquad |L_d|\asymp d^{-1/6}.
\tag{22}
\]

The extreme midpoint quantile has \(u=1/(2N)\), so its endpoint distance has the size in (18). An endpoint neighborhood of width \(\sqrt d\) carries mass of order \(d\) and therefore contains order \(Nd\) particles. Independently, the internal integer seam is separated by order \(d\), while a fixed interior quantile mesh is of order \(1/N\). Both local geometries distinguish \(Nd\), rather than the endpoint height alone.

## What the local scale does not control

The singular continuum endpoint projection corresponds to the score-type test

\[
\phi_d(r)=\frac{it}{4\pi}\frac{\rho_d'(r)}{\rho_d(r)}.
\tag{23}
\]

It has a simple pole at a soft endpoint. The finite-rank test identity therefore amplifies its diagonal correction. The companion loop note derives a fixed-\(d\), large-\(N\) expansion and then estimates its coefficients as \(d\to0\): they identify an endpoint scale \(d^{1/3}N^{-2/3}\) and a shoulder scale \(|\log d|/N\). Its remainder is not asserted uniform through the joint crossover. These terms are also not the total discrete compatibility defect: the remaining off-diagonal quadrature terms must be controlled.

In particular, the local condition \(Nd\to\infty\) alone does not make every known projected correction negligible compared with the continuum obstruction of order \(d\). Suppressing both displayed contributions requires

\[
\frac{Nd}{|\log d|}\longrightarrow\infty.
\tag{24}
\]

Equation (24) is a comparison of those identified contributions, not a proved bound for the total projected error or a sufficient criterion for a corrected saddle.

Pointwise force accuracy is a separate question. [The direct midpoint-quantile calculation](finite-beta-cs-quantile-force-45.md) proves, for sufficiently resolved \(Nd\), the uniform complete-force estimate

\[
\max_j|F_{N,j}-F_{{\rm cont},d}(r_{N,j})|
\le C\left(d^{1/6}N^{-1/3}+\frac1{Nd}\right).
\tag{25}
\]

It also has a nonzero outermost-particle Cauchy defect of size \(d^{1/6}N^{-1/3}\) in the resolved-edge regime. Making that error small relative to an order-\(d\) continuum force requires the stronger comparison \(Nd^{5/2}\to\infty\); equation (25) makes this comparison sufficient for uniform error \(o(d)\). These are force estimates derived from diagonal principal-value subtraction and seam control, not consequences of the action theorem.

The same calculation bounds the continuum full force away from zero at a fixed interior point and proves \(\max_j|F_{N,j}|\ge d/20\) when \(Nd^2\to\infty\). Combining that bulk obstruction with the nonzero edge defect proves that every raw midpoint sequence with \(d_N\to0\) and \(Nd_N\to\infty\) is eventually noncritical. In particular the rank-dependent descending configurations from batch 44, such as \(d_N=N^{-1/4}\), are provably noncritical.

For these uncorrected quantiles, the unresolved microscopic window is therefore \(Nd=O(1)\). This conclusion does not exclude nearby displaced arrays. At finer scales, the derivative term in (10), singular projection contact terms, and internal near-integer interactions can change the balance. A construction must control these terms together, solve the complete moment-dependent equation, and only then address its signed physical cycle.
