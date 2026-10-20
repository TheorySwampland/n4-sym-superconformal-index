# A physical cycle containing the triangular lift strip

Date: 2026-10-20. The full physical gauge cycle has an exact pole-free coupled representative containing the entire product of the triangular collinear strip. The strip is the sum of two consecutively oriented elliptic-period segments, so its finite lift insertion is positive, \(\prod_i(1+A_i)\). Its complementary current remains essential. This determines a geometric patch and its lift signs; it does not establish that the patch dominates, that its signed integral is nonzero at the proposed exponential scale, or that it selects the triangular occupation density.

The companion [finite-beta-coherent-lift-patch.md](finite-beta-coherent-lift-patch.md) constructs a nonzero signed subcurrent inside this patch, with an explicit triangular empirical distribution and the proposed exponential rate. It still leaves cancellation against the complementary current unresolved.

The construction specializes [the contact-local cycle](finite-beta-contact-local-cycle.md) to radial span exactly \(2\beta\). At that span a fourth pole family must be protected. It uses the canceled full pair kernel from [the triangular-core analysis](finite-beta-triangular-core-obstruction.md), rather than separate regular-source factors with apparent poles.

## Exact pole divisor

Set

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=p\,e^{4i\gamma+\delta/2},
\qquad tv^2=p^2,
\tag{1}
$$

with \(0<\delta<\beta/2\). Write \(\Gamma(x)=\Gamma_e(x;p,p)\) and \(\theta(x)=\theta(x;p)\). The complete unordered pair factor is

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)}.
\tag{2}
$$

The identity

$$
\frac1{\Gamma(x)\Gamma(1/x)}
=-x^{-1}\theta(x)^2
\tag{3}
$$

shows that the vector factor has zeros and no poles on \(\mathbb C^*\). From the defining gamma product, every pole of (2) therefore lies in

$$
x=(tp^k)^{\pm1}
\quad\text{or}\quad
x=(vp^k)^{\pm1},
\qquad k\ge0.
\tag{4}
$$

Some listed poles could cancel; treating the whole list as forbidden suffices. There are no additional vector poles at \(p^{\mathbb Z}\). In particular, apparent regular-source denominators at the base \(p^2\) must not be retained as genuine poles after (3).

For a logarithmic radial span \(S=2\beta\), exactly the following four denominator bases from (4) have radial distance less than \(S\):

$$
\begin{array}{c|c|c}
a_\ell&\lambda_\ell=-\log|a_\ell|&\phi_\ell=\arg a_\ell\\ \hline
t&\delta&2\gamma\\
v&\beta-\delta/2&3\gamma\\
tp&\beta+\delta&\gamma\\
vp&2\beta-\delta/2&2\gamma.
\end{array}
\tag{5}
$$

Every other base has radial distance at least

$$
\min\{2\beta+\delta,\,3\beta-\delta/2\}>2\beta.
\tag{6}
$$

All ordered divisors \(1-a_\ell z_j/z_i=0\), \(i\ne j\), are protected below. This includes both signs in (4), independent of the multiplicity of a pole.

## Closed radial profile

Use angle coordinates \(-\gamma\le\theta\le2\pi-\gamma\), with the endpoints identified. Define the periodic piecewise linear profile

$$
h(\theta)=
\begin{cases}
\displaystyle\frac{\beta}{\gamma}\theta,
&-\gamma\le\theta\le\gamma,\\[6pt]
\displaystyle\beta-\frac{\beta}{\pi-\gamma}(\theta-\gamma),
&\gamma\le\theta\le2\pi-\gamma.
\end{cases}
\tag{7}
$$

Its range is exactly \([-\beta,\beta]\). The graph \(z=e^{h(\theta)+i\theta}\), oriented by increasing \(\theta\), is a simple closed curve of winding one. On

$$
J=[-\gamma,\gamma]
\tag{8}
$$

its arc is

$$
\Gamma:\quad z=p^s,\qquad s:1\longrightarrow-1,
\tag{9}
$$

passing successively through \(p,1,p^{-1}\). Denote the complementary arc by \(D:p^{-1}\to p\); then the radial graph is the closed one-chain \(\Gamma+D\).

The naive product radial homotopy is not legal. For example, choose two angles in the interior of the descending arc with \(\theta_j-\theta_i=-2\gamma\). Equation (7) gives \(h(\theta_j)-h(\theta_i)=\beta/2\). At homotopy time \(\tau=2\delta/\beta\in(0,1)\),

$$
t\,e^{\tau[h(\theta_j)-h(\theta_i)]+i(\theta_j-\theta_i)}=1.
\tag{10}
$$

Thus that product homotopy crosses a scalar pole. A coupled correction is necessary even though the desired strip itself is legal.

## Coupled extension

For an angle vector \(\boldsymbol\theta\in\mathbb T^N\), let \(d_{\mathbb T}\) be circular angular distance and put

$$
c_{ij}(\boldsymbol\theta)
=\min_{\ell=1,\ldots,4}
\left\{\frac{\lambda_\ell}{2}
+C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)\right\},
\qquad i\ne j.
\tag{11}
$$

Choose, for example,

$$
C\ge \max\{2\beta/\gamma,\,2\beta\}.
\tag{12}
$$

Let \(d_{ij}\) be the shortest directed path cost from \(i\) to \(j\), including \(d_{ii}=0\), and define

$$
u_j(\boldsymbol\theta)
=\min_i\{h(\theta_i)+d_{ij}(\boldsymbol\theta)\}.
\tag{13}
$$

All nonempty edge costs are positive. A shortest path may therefore be chosen simple, and (13) is a periodic Lipschitz function given by finitely many minima. The shortest-path inequalities give

$$
-\beta\le u_j\le h(\theta_j)\le\beta,
\qquad u_j-u_i\le c_{ij}.
\tag{14}
$$

The coupled homotopy is

$$
z_j(\tau,\boldsymbol\theta)
=\exp[\tau u_j(\boldsymbol\theta)+i\theta_j],
\qquad 0\le\tau\le1.
\tag{15}
$$

It starts at the original unit torus and is an embedded real torus throughout, because its angular projection is the identity. At a possible selected pole phase \(\theta_j-\theta_i=-\phi_\ell\), equations (11) and (14) imply

$$
\tau(u_j-u_i)
\le\max\{0,u_j-u_i\}
\le\lambda_\ell/2<\lambda_\ell.
\tag{16}
$$

The radial pole equation is impossible. Every remaining base \(a\) in (4) is excluded by

$$
|a z_j/z_i|\le |a|e^{2\beta}<1,
\tag{17}
$$

using (6). Thus (15) avoids every pole of the complete pair integrand at every finite \(N\) and every regulator in (1).

The desired product strip is unchanged. On \(J\), \(h\) is increasing. If \(\theta_j-\theta_i\le0\), then \(h(\theta_j)-h(\theta_i)\le0<c_{ij}\). If \(0<\theta_j-\theta_i\le2\gamma\), its distance from any selected negative pole phase is at least

$$
\min_\ell\{\phi_\ell,\,2\pi-\phi_\ell-2\gamma\}
=\gamma.
\tag{18}
$$

Hence \(c_{ij}\ge C\gamma\ge2\beta\ge h(\theta_j)-h(\theta_i)\). The original heights obey every edge inequality on \(J^N\); summing along paths and using the empty path in (13) proves

$$
\boldsymbol\theta\in J^N
\quad\Longrightarrow\quad
u_j(\boldsymbol\theta)=h(\theta_j)
\quad\text{for every }j.
\tag{19}
$$

Consequently the time-one coupled cycle contains \(\Gamma^N\) with coefficient \(+1\) and its product orientation.

The infinite gamma product introduces no extra limiting issue at fixed \(N,\delta\). The homotopy image is compact in \((\mathbb C^*)^N\), its ratio moduli lie in \([e^{-2\beta},e^{2\beta}]\), and the finitely many possible nearby pole factors have strict clearance by (16). After those factors are separated, the tails converge normally by the geometric decay in the defining gamma product. Equation (3) handles the vector factor holomorphically, including its zeros. This argument concerns the canceled full kernel, and does not assert that every factor in an uncanceled regular-source representation remains separately bounded.

For the balanced regulator \(\delta_N=\beta/N^2\), the construction applies for every \(N\ge2\). One may choose \(C_N=C_0N^4\). The contact-local estimates then give polynomial inverse clearance for each selected denominator and a holomorphic Jacobian upper bound of the form \(\exp[O(N\log N)]\). These geometric estimates do not bound the signed integral over the contact region.

## Exact patch decomposition

Write the full gauge top form as

$$
\Omega_N(\mathbf z)
=K_N\,\mathcal W(\mathbf z)
\prod_{i=1}^N\frac{dz_i}{2\pi i z_i},
\qquad
\mathcal W(\mathbf z)=\prod_{i<j}W(z_i/z_j),
\tag{20}
$$

where \(K_N\) includes any fugacity-only normalization, diagonal chiral factors, and Weyl normalization of the chosen \(N\)-variable gauge representation. They are unchanged throughout. This is the restored full pair integrand; a conditional first-mode external field is not included in (20).

Let \(\mathcal A_N\) denote the original product unit circle and \(\mathcal C_N\) the time-one image of (15), both oriented by the angle torus. The pole-free homotopy gives

$$
\int_{\mathcal A_N}\Omega_N
=\int_{\mathcal C_N}\Omega_N.
\tag{21}
$$

This is a homotopy of closed Lipschitz currents; smooth approximation within the strict pole clearance gives the same identity. Define \(\mathcal R_N\) by restricting the time-one parametrization to the complement of \(J^N\) in the angle torus. Then, as oriented currents,

$$
\boxed{
\mathcal C_N=\Gamma^N+\mathcal R_N,\qquad
\int_{\mathcal A_N}\Omega_N
=\int_{\Gamma^N}\Omega_N+\int_{\mathcal R_N}\Omega_N.}
\tag{22}
$$

The boundary relation is \(\partial\mathcal R_N=-\partial(\Gamma^N)\). The remainder contains both the cap geometry and its contact correction. No residue is crossed in obtaining (22), and no estimate making its second integral negligible is asserted.

## Positive lift insertion

Let

$$
B:\quad z=p^s,\qquad s:1\longrightarrow0.
\tag{23}
$$

Thus \(B\) is oriented from \(p\) to \(1\), and multiplication by \(p^{-1}\) carries it to the consecutive segment \(1\to p^{-1}\). The exact chain identity is

$$
\Gamma=B+p^{-1}B.
\tag{24}
$$

For the full kernel, the elliptic functional equations give

$$
\begin{aligned}
W(px)&=R(x)W(x),\\
R(x)&=-x\frac{\theta(tx)\theta(vx)^2}
{\theta(t/x)\theta(v/x)^2},\\
R(px)&=R(x),\qquad R(x^{-1})=R(x)^{-1}.
\end{aligned}
\tag{25}
$$

Define the multiplicative Bethe factors

$$
A_i(\mathbf w)=\prod_{j\ne i}R(w_i/w_j).
\tag{26}
$$

Pairwise inversion implies \(\prod_i A_i=1\), and integer transport gives

$$
\mathcal W(p^{k_1}w_1,\ldots,p^{k_N}w_N)
=\mathcal W(\mathbf w)\prod_i A_i(\mathbf w)^{k_i}.
\tag{27}
$$

Expand (24) in each coordinate and change variables in each of its \(2^N\) summands. The logarithmic differentials and their orientations are preserved, and all chain coefficients are \(+1\). Therefore

$$
\begin{aligned}
\int_{\Gamma^N}\Omega_N
&=K_N\int_{B^N}\mathcal W(\mathbf w)
\sum_{\epsilon_1,\ldots,\epsilon_N\in\{0,1\}}
\prod_i A_i(\mathbf w)^{-\epsilon_i}
\prod_i\frac{dw_i}{2\pi i w_i}\\
&=\boxed{K_N\int_{B^N}\mathcal W(\mathbf w)
\prod_i[1+A_i(\mathbf w)]
\prod_i\frac{dw_i}{2\pi i w_i}.}
\end{aligned}
\tag{28}
$$

The last equality uses

$$
\prod_i(1+A_i^{-1})
=\left(\prod_i A_i^{-1}\right)\prod_i(1+A_i)
=\prod_i(1+A_i).
\tag{29}
$$

These are meromorphic identities. If a separately written multiplier has a pole or zero on a degenerate folded configuration, each term is interpreted through its original transported \(\mathcal W\); the full chain integrand in (28) is its regular continuation wherever the original term is regular. In particular, internal vector zeros of the strip do not require deleting configurations.

On the locus \(A_i=1\) for every \(i\), the positive insertion in (28) equals \(2^N\). The factor \(\prod_i(A_i-1)\) instead belongs to the different alternating current \(\prod_i(pB-B)\). That alternating current is not the positively oriented patch obtained in (22).

Equation (28) fixes finite lift signs for this patch. It does not choose an empirical occupation law between the two lifts. In particular, the folded triangular density has lift weights depending on its folded coordinate, and those weights do not follow from the chain identity alone.

## Exact grid alignment

There is a configuration where every binary lift has exactly the same full pair value. Choose the folded grid

$$
w_i=p^{i/N},\qquad i=0,\ldots,N-1,
$$

using the fixed logarithm \(\log p=-\beta-i\gamma\); a common nonzero multiplier does not change any pair ratio. Modulo the period in (25), the ratios \(w_i/w_j\), \(j\ne i\), give the same complete set \(p^{n/N}\), \(1\le n\le N-1\), at every vertex. Hence

$$
A_i=\prod_{n=1}^{N-1}R(p^{n/N}).
$$

The factors at \(n\) and \(N-n\) cancel because

$$
R(p^{1-n/N})=R(p^{-n/N})=R(p^{n/N})^{-1}.
$$

For even \(N\), the remaining middle factor is \(R(p^{1/2})=1\), with its sign fixed exactly by theta quasiperiodicity. Indeed, writing \(x=p^{1/2}\), the identity \(\theta(z/p)=-(z/p)\theta(z)\) gives

$$
\theta(t/x)\theta(v/x)^2
=-\frac{tv^2}{x^3}\theta(tx)\theta(vx)^2
=-x\,\theta(tx)\theta(vx)^2,
$$

which gives \(R(x)=1\) in (25). Therefore

$$
\boxed{
A_i=1\quad\text{for every }i,\qquad
\mathcal W(p^{-\epsilon_0}w_0,\ldots,p^{-\epsilon_{N-1}}w_{N-1})
=\mathcal W(\mathbf w)
\quad\text{for every }\boldsymbol\epsilon\in\{0,1\}^N.}
$$

All \(2^N\) positively oriented terms of (28) have the same value and phase at this regular folded grid. This excludes pointwise binary-lift cancellation there. It does not imply that the grid solves the finite-\(N\) force equations, nor provide an integrated lower bound or control of the cap current.

## Necessary cap

Already in one variable, \(B\) and \(\Gamma\) are open chains in \(\mathbb C^*\):

$$
\partial B=[1]-[p],\qquad
\partial\Gamma=[p^{-1}]-[p].
\tag{30}
$$

There is no nonzero closed finite integer combination of the translates \(p^kB\). Indeed,

$$
\partial\!\left(\sum_k c_kp^kB\right)
=\sum_k c_k([p^k]-[p^{k+1}]),
\tag{31}
$$

and the points \(p^k\) are distinct. Boundary cancellation makes all \(c_k\) equal, while finite support then makes all of them zero.

The quotient \(E=\mathbb C^*/p^{\mathbb Z}\) gives the related topological statement. The unit-circle cycle and the projected period segment \(B\) are independent generators of \(H_1(E,\mathbb Z)\). Projected \(p^kB\) segments carry only the latter class; local residue loops vanish in the homology of the unpunctured torus. Hence the former class cannot be replaced by a finite sum of those period cycles and local residue loops alone. In the explicit construction the cap \(D\) supplies the missing component.

This is a restriction on a proposed geometric replacement. It does not preclude algebraic residue formulas with meromorphic weights or nonlocal contour terms. In (22), the essential additional term is the actual complementary current \(\mathcal R_N\).

## Remaining analytic step

The coupled physical representative supplies a positive triangular-strip patch with its complete finite lift factor. It also isolates the missing signed comparison:

$$
\int_{\mathcal A_N}\Omega_N
=
K_N\int_{B^N}\mathcal W(\mathbf w)\prod_i(1+A_i(\mathbf w))
\prod_i\frac{dw_i}{2\pi i w_i}
+\int_{\mathcal R_N}\Omega_N.
\tag{32}
$$

Neither the first term's order-\(N^2\) signed asymptotic nor cancellation with the second term is controlled here. Establishing those facts at \(\delta_N=\beta/N^2\), together with the appropriate auxiliary-field deformation when using a conditional representation, remains necessary for a pressure theorem.
