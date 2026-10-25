# Weak contact at a logarithmic color junction

Date: 2026-10-25. Batch 46. For fixed sufficiently large \(M\), the actual global uniform-grid quantiles of the complete positive pure-band contour have an explicit signed weak-force defect of order \((\log N)/N\). Its coefficient is a finite sum of jumps of the test function between the two physical lifts at each color interface. Integer modular tests do not see this term.

The result supplies a finite-rank contact subtraction for the subsequent particle inverse. It also shows that correcting a fixed number of particles near each interface by \(O((N\log^2N)^{-1})\) leaves this leading weak defect unchanged. A mesoscopic or global correction remains necessary. No global particle inverse or critical array is asserted here.

**Normalization:** the force in this note is
\[
e_{N,i}=\frac1N\sum_{j\ne i}
\left[\cot\pi(r_i-r_j)+i(r_i-r_j)
+\frac{\Psi_\delta'(r_i-r_j)}{2\pi}\right].
\tag{1}
\]
Thus the contact coefficient is \((2\pi)^{-1}\sum_j\mathfrak c_j\Delta_j\phi\). In the convention \(f_{N,i}=2\pi e_{N,i}\), that coefficient is \(\sum_j\mathfrak c_j\Delta_j\phi\).

The complete original regulator \(\delta_N=\beta/N^2\) and every physical modular source mode are retained.

## Positive contour and global grid

Use the complete positive contour from [the pure-band construction](finite-beta-pure-band-positive-contour-45.md), with \(M\) fixed before \(N\to\infty\). Let \(z_M(t)\), \(0\le t\le1\), be its folded cumulative-mass parametrization. At the actual seams,
\[
0<T_1<\cdots<T_J<1,\qquad z_j=z_M(T_j),
\]
the color changes by
\[
c_j=q(T_j+)-q(T_j-)\in\{+1,-1\}.
\]
The physical lift is
\[
r(t)=z_M(t)-q(t),\qquad
r_j^\pm=z_j-q(T_j\pm),\qquad r_j^+-r_j^-=-c_j.
\tag{2}
\]
There is no logarithmic seam at the pinned wrap. There the physical lift joins regularly.

Use the rank-dependent phase of [the quantile-residual construction](finite-beta-pure-band-quantile-residual-46.md): choose \(\alpha_N\) at the midpoint of a largest complementary gap in the circle after removing
\(\{0\}\cup\{NT_{j,N}\pmod1\}_j\). The actual global uniform grid is
\[
t_i=\frac{i+\alpha_N}{N}\pmod1,\qquad i=0,\ldots,N-1,\qquad
r_i=r(t_i),\qquad
\mu_N=\frac1N\sum_i\delta_{r_i}.
\tag{3}
\]
Every seam phase lies in \([\varepsilon_M,1-\varepsilon_M]\), where \(\varepsilon_M=1/[2(J+1)]\). There are no seam hits, divisibility restrictions, or parity restrictions. The formulas below initially use this raw grid. Subtracting its empirical mean gives exactly the trace-centered array of the quantile-residual note; that mean is \(O_M(N^{-1})\). Force (1) is translation invariant, and translating the test and seam endpoints together gives the centered version of every weak identity.

The complete analytic pair term is
\[
\Psi_\delta(s)=
s\sum_{m\ge1}C_m(\delta)(e^{2\pi ims}-e^{-2\pi ims})
+\sum_{m\ge1}V_m(\delta)(e^{2\pi ims}+e^{-2\pi ims}).
\tag{4}
\]
It is analytic in a fixed pair strip and has odd derivative, with \(\Psi_\delta'(0)=0\). The uniform coefficient bounds are those of [the complete filling equation](finite-beta-fast-mixture-complete-source-filling-45.md). In particular the analytic bath has no singularity at the integer chord of a color junction; its singular part is precisely the cotangent in (1).

Let \(\mu\) denote the positive continuum measure. Its complete force vanishes on every open pure band. Its logarithmic seams are integrable, so this pointwise identity can be paired with the analytic tests used below.

## Matched logarithmic germ

The complete density decomposition is
\[
\rho=1+(i+a)Hd+\sigma,
\tag{5}
\]
where \(a,\sigma\) are analytic on a common neighborhood and \(d(z)=z-q(z)\). The logarithmic coefficient at seam \(j\) is therefore
\[
\boxed{\qquad
\mathfrak c_j=-\frac{c_j}{\pi}\,[i+a(z_j)]\ne0.
\qquad}
\tag{6}
\]
For sufficiently large fixed \(M\), \(a=O(M^{-1}\log M)\), so this coefficient is separated from zero.

More precisely, with local folded coordinate \(\zeta=z-z_j\), the two band germs have the form
\[
\rho_j^+(\zeta)=A_j(\zeta)+B_j(\zeta)\Log\zeta,\qquad
\rho_j^-(\zeta)=A_j(\zeta)+B_j(\zeta)\Log(-\zeta),
\qquad B_j(0)=\mathfrak c_j.
\tag{7}
\]
The analytic functions \(A_j,B_j\) are the same on both sides. In the bare logarithmic formula, all other seams are analytic at \(z_j\), and the selected seam changes only from \(\Log\zeta\) to \(\Log(-\zeta)\). Multiplication by the common analytic \(i+a\) and addition of \(\sigma\) preserve this matching. The branches in (7) are continued from the actual adjacent bands.

Let
\[
\zeta_+(s)=z_M(T_j+s)-z_j,\qquad
\zeta_-(-s)=z_M(T_j-s)-z_j,\qquad s>0.
\]
Integration and inversion of (7) give
\[
\zeta_+(s)
=-\frac{s}{\mathfrak c_j\log(1/s)}
\left[1+O_M\!\left(\frac{\log\log(1/s)}{\log(1/s)}\right)\right],
\tag{8}
\]
and the opposite sign on the other side. The common analytic finite part gives the stronger matching
\[
\boxed{\qquad
\zeta_+(s)+\zeta_-(-s)
=O_M\!\left(\frac{s^2}{\log^2(1/s)}\right).
\qquad}
\tag{9}
\]
Indeed the two primitives satisfy
\(F_j^-(-\zeta)=-F_j^+(\zeta)+O_M(\zeta^2\Log\zeta)\).
Their inverse derivative has size \(1/\log(1/s)\), proving (9).

On a sufficiently small fixed mass collar, these inverse germs also obey
\[
|\zeta_\pm'(s)|\le\frac{C_M}{\log(1/s)},\qquad
|\zeta_\pm''(s)|\le\frac{C_M}{s\log^2(1/s)},
\tag{10}
\]
and opposite-side separation is bounded below by a constant times
\(s/\log(1/s)+t/\log(1/t)\). These are consequences of (7), its nonzero logarithmic coefficient, and the opposed endpoint sectors of the positive contour.

## Exact weak identity

For a test \(\phi\) holomorphic on a fixed neighborhood of the lifted bands, define
\[
\mathcal R_N(\phi)=\frac1N\sum_i\phi(r_i)e_{N,i}.
\tag{11}
\]
The mean force is exactly zero by pair antisymmetry, so subtracting a constant from \(\phi\) does not change this expression.

The deterministic identity from [the finite-rank loop calculation](finite-beta-finite-rank-loop-contact-45.md) becomes
\[
\begin{aligned}
\mathcal R_N(\phi)={}&
i\{\mu_N[r\phi]-\mu_N[r]\mu_N[\phi]\}\\
&+\frac12\iint(\phi(r)-\phi(s))\cot\pi(r-s)\,d\mu_N(r)d\mu_N(s)\\
&+\frac1{4\pi}\iint(\phi(r)-\phi(s))
\Psi_\delta'(r-s)\,d\mu_N(r)d\mu_N(s)
-\frac1{2\pi N}\mu_N[\phi'].
\end{aligned}
\tag{12}
\]
The coincidence diagonal in the double cotangent integral is filled by \(\phi'(r)/\pi\). Equation (12) is exact and does not use an integral Ward cancellation.

The corresponding continuum expression is zero. At a color junction its cross-band kernel is integrable: it grows only as
\(\log(1/(s+t))/(s+t)\) in the two positive mass distances. Thus symmetrization and continuum stationarity are compatible with this weak pairing.

## Global-grid contact theorem

Define the physical test jump
\[
\Delta_j\phi=\phi(r_j^+)-\phi(r_j^-).
\tag{13}
\]
Then, uniformly for tests in a bounded analytic class and for the original regulator family,
\[
\boxed{\qquad
\mathcal R_N(\phi)
=\frac{\log N}{2\pi N}
\sum_{j=1}^J\mathfrak c_j\Delta_j\phi
+o_M\!\left(\frac{\log N}{N}\right).
\qquad}
\tag{14}
\]
The coefficients, interfaces, and continuum measure in (14) are evaluated at the same \(\delta_N\) as the particle force. Explicitly, without fixing a phase or parameter subsequence, the statement is
\[
\frac{N}{\log N}\mathcal R_N(\phi)
-\frac1{2\pi}\sum_j\mathfrak c_{j,N}\Delta_{j,N}\phi
\longrightarrow0.
\]
Uniform fixed-\(M\) estimates make taking a separate unregulated integral unnecessary.

Here is the signed corner calculation and its matching argument. At one junction, opposite-side ordered masses \(s,t>0\) contribute to the symmetrized cotangent functional through
\[
K_j(s,t)=
[\phi(r(T_j+s))-\phi(r(T_j-t))]
\cot\pi[\zeta_+(s)-\zeta_-(-t)].
\tag{15}
\]
Both orientations of the double integral have already been combined in (15). For fixed scaled masses,
\[
\frac1{N\log N}K_j(s/N,t/N)
\longrightarrow
-\frac{\mathfrak c_j\Delta_j\phi}{\pi(s+t)}.
\tag{16}
\]

Write the two nearest grid distances from the seam as \(\nu/N\) and \((1-\nu)/N\). Their sum is exactly \(1/N\), for every global-grid phase. The first \(L\) particles on each side consequently give the same leading kernel sum
\[
S_L=\sum_{j,k=0}^{L-1}\frac1{j+k+1}
=2L(H_{2L}-H_L)
=2L\log2-\frac12+O(L^{-1}).
\tag{17}
\]
The continuum corner integral is
\[
\int_0^L\int_0^L\frac{ds\,dt}{s+t}=2L\log2.
\tag{18}
\]
For the actual phase-shifted collar boundaries, its side lengths are \(L+b,L-b\), with \(|b|\le1/2\); this changes (18) only by \(O(L^{-1})\). Multiplying the defect \(-1/2\) by the negative coefficient in (16) gives the positive coefficient in (14).

The corner calculation alone would not suffice for a total weak theorem. The required matching is as follows. On the two axes, the oriented finite parts match by (7)–(9). In particular,
\[
K_j(s,0)-K_j(0,s)=O_M(1).
\tag{19}
\]
The leading axis Euler terms therefore cancel, since
\(B_1(\nu)+B_1(1-\nu)=0\); their unmatched remainder is \(O_M(N^{-1})\). This is the point at which the actual two-sided density germs matter.

After those axis terms are paired, the shifted-grid Euler remainders outside the corner of mass size \(L/N\) are bounded using (10). With \(R=L/N\),
\[
\int_{\substack{0<s,t<\epsilon\\s+t>R}}
\bigl(|\partial_s^2K_j|+|\partial_t^2K_j|\bigr)\,ds\,dt
\le C_M\frac{\log(1/R)}{R}.
\tag{20}
\]
For example, in \(s<t\), the term involving \(\zeta_+''(s)\) integrates as
\[
\frac{\log^2(1/t)}{t^2}
\int_0^t\frac{ds}{s\log^2(1/s)}
=\frac{\log(1/t)}{t^2}.
\]
The remaining derivative terms have the same bound. Thus the normalized unmatched tail has limit superior at most \(C_M/L\) after multiplication by \(N/\log N\). First let \(N\to\infty\) at fixed \(L\), then let \(L\to\infty\). The logarithmic inverse correction in (8) disappears in this order; no unjustified \(O(N^{-1})\) remainder is claimed.

Same-band coincidence kernels are removable. All other pair regions are regular at fixed \(M\), including the protected wrap. Their weak quadrature errors are \(O_M(N^{-1})\). The complete analytic bath, quadratic term, and explicit diagonal subtraction in (12) are also \(O_M(N^{-1})\). This proves that (14) is the total leading weak defect, rather than only an isolated cross-corner term.

## Finite-rank subtraction and periodic Ward data

The leading defect is the explicit finite-rank functional
\[
\mathcal C_M[\phi]=\frac1{2\pi}
\sum_j\mathfrak c_j\Delta_j\phi.
\tag{21}
\]
Consequently
\[
\widehat{\mathcal R}_{N,M}[\phi]
:=\mathcal R_N(\phi)-\frac{\log N}{N}\mathcal C_M[\phi]
=o_M(\log N/N).
\tag{22}
\]
This subtraction is data for a particle correction equation; it is not a change of the physical force.

For the lifted linear test,
\[
\boxed{\qquad
\mathcal C_M[r]
=\frac1{2\pi^2}\sum_j[i+a(z_j)].
\qquad}
\tag{23}
\]
Every seam has the same leading sign because \(c_j^2=1\). Alternating color charges therefore do not cancel this weak contact. For sufficiently large fixed \(M\), its leading imaginary part is nonzero.

Integer modular tests satisfy \(\Delta_j e^{2\pi inr}=0\), so (14) does not describe their next, order-\(N^{-1}\), term. That term has an exact complementary description. Put
\[
b_{j,N}=B_1(\{NT_{j,N}-\alpha_N\}),\qquad
A_{n,N}=\sum_jb_{j,N}c_j e^{2\pi inz_j}.
\tag{24}
\]
For the phase-selected global grid, the shifted periodic quadrature rule gives
\[
\mu_N[\phi]-\mu[\phi]
=\frac1N\sum_jb_{j,N}\Delta_j\phi
+O_M\!\left(\frac{\|\phi\|_{C^3}}{N^2\log N}\right).
\tag{25}
\]
Subtracting the step jumps leaves a function whose first derivative vanishes at each tip and whose second derivative is
\(O_M((s\log^2s)^{-1})\). The shifted periodic Euler remainder, split at distance \(1/N\), proves the displayed bound.

Thus \(P_{n,N}-P_n=o(N^{-1})\) while
\[
L_{n,N}-L_n=-A_{n,N}/N+o(N^{-1}).
\tag{26}
\]
For the complete zero-head loop, define
\[
(\mathcal T_PA)_n=A_n+\sum_{m\ge1}mC_m
\left[
P_{-m}A_{n+m}+P_mA_{n-m}
-A_{-m}P_{n+m}-A_mP_{n-m}
\right].
\tag{27}
\]
The exact deterministic loop then has leading residual
\[
\boxed{\qquad
-\frac1N\left[(\mathcal T_PA)_n-A_0P_n+nP_n\right]
+o(N^{-1}).
\qquad}
\tag{28}
\]
The \(A_0P_n\) term is the trace correction; it vanishes for an exactly reflection-centered grid. The final \(nP_n\) is the universal cotangent diagonal. Neither is removed by filling reality or by a \(\beta_{\rm ens}=2\) signed-integral Ward identity.

Equations (21) and (28) distinguish two forcing levels: a logarithmically larger interface jump functional and a periodic order-\(N^{-1}\) contact. A norm on periodic moments alone misses the first.

## Stability under a fixed-window particle correction

Suppose only a fixed number of particles in a fixed mass-index window at each seam are moved, with colors unchanged, and
\[
\max_i|\widetilde r_i-r_i|
\le\frac{C_M}{N\log^2N}.
\tag{29}
\]
Assume the short correction paths retain the local pair clearance. Then
\[
\boxed{\qquad
|\widetilde{\mathcal R}_N(\phi)-\mathcal R_N(\phi)|
\le\frac{C_{M,\phi}}N.
\qquad}
\tag{30}
\]
This allows the actual fixed-window force correction without assuming that the rest of the array is stationary.

To prove (30), differentiate the exact weak pair functional (12), rather than bounding individual forces separately. Same-color coincidence is removable. Across a color seam, the derivative of its weak kernel is bounded by a constant times the inverse square of the folded separation. For a moved particle in the fixed window, logarithmic spacing gives
\[
\sum_{\text{opposite-side }k}
|\zeta_i-\zeta_k|^{-2}
\le C_M N^2\log^2N
\sum_{k\ge0}(k+1)^{-2}.
\tag{31}
\]
Multiplication by the displacement in (29) and by the pair weight \(N^{-2}\) gives \(O_M(N^{-1})\). Every remaining pair and the complete analytic bath are smaller. The explicit self term in (12) is also harmless for the bounded analytic test class.

Therefore a fixed-window exact solve preserves the coefficient (21). This is compatible with small rowwise residuals: an order-\(1/j\) tail over increasing seam indices can have a logarithmic cumulative weak effect. Removing that tail belongs to the mesoscopic and global inverse, not to a second finite-window adjustment.

The result gives an explicit signed forcing and a controlled subtraction for that inverse. It does not prescribe an unverified displacement of the nearest particles, nor infer a full stationary array from the weak equations alone.
