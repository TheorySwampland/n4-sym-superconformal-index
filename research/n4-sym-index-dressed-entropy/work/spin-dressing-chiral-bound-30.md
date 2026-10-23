# Spin dressing and a chiral coefficient bound

Date: 2026-10-23. This independent anisotropic route gives two exact results: a global open phase whose only necessary dressing is one angular momentum, and a coefficient upper bound that removes both spurious vector-fermion towers from the unrestricted Fock majorant. The new bound applies to the exact signed coefficient window. It does not yet contradict or establish the proposed equality. The derivation awaits independent review.

The [input](../input/81-n4-sym-index-dressed-entropy.md) fixes the sheet and coefficient observable. The [boson–fermion bound](entropy-bound-scan.md) supplies the positive oscillator notation. The vector estimate below strengthens the zero-pressure Haar argument to an explicit bound uniform in rank.

## Exact angular plateau

Fix three positive numbers \(a_1,a_2,a_3\), and write

\[
U=a_1+a_2+a_3,\qquad T=a_1a_2a_3,\qquad D=U+\tfrac12.
\]

Let \(z_*\) be the smallest positive root of

\[
\boxed{z_*(D-2z_*)^2=T.}\tag{1}
\]

This root is simple and satisfies \(0<z_*<\min_i a_i/4\). Define

\[
\begin{gathered}
q_i=a_i-z_*,\quad Q=\sum_iq_i,\quad K=\sum_{i<j}q_iq_j,\quad H=Q+\tfrac12,\\
j_2=z_*,\qquad j_1=2K-2z_*(Q+1),\qquad
v_*=j_1-j_2,\qquad A_*=z_*H.
\end{gathered}\tag{2}
\]

Then all five charges in (2) are positive and give a regular core. The full dressing optimization has the exact value

\[
\boxed{\widehat s_{\rm dress}(a_1,a_2,a_3,v)=2\pi\sqrt{A_*}
\quad\text{for every }v\ge v_*.}\tag{3}
\]

The maximizing core is unique. At \(v>v_*\), its unique dressing uses \(r_{J_1}=v-v_*\) and no other physical component. Since the root in (1) is simple, these plateaux fill an open four-dimensional region.

### Global reduction

For any feasible regular core, put \(u_i=q_i+j_2\), \(z=j_2\), and \(U_u=\sum_i u_i\). The six feasibility bounds give \(0<u_i\le a_i\); the electric pair inequalities give \(2z\le u_i+u_j\). Direct elimination of the sheet equation gives

\[
\boxed{A=\frac{u_1u_2u_3}{U_u+1/2-2z}-z^2.}\tag{4}
\]

The denominator is positive: it equals \(Q+j_2+1/2\), while \(Q+j_2=(q_1+q_2)+(q_3+j_2)\ge0\). At fixed \(z\), the derivative of the fraction in (4) with respect to \(u_i\) is

\[
\frac{u_ju_k\,[u_j+u_k+1/2-2z]}{(U_u+1/2-2z)^2}>0.
\]

Increasing the three \(u_i\) to \(a_i\) preserves every electric pair inequality. Thus every feasible core is bounded by the relaxed one-variable maximum

\[
A\le\max_{z\le z_{\max}}\Phi(z),\qquad
\Phi(z)=\frac{T}{D-2z}-z^2,\qquad
z_{\max}=\frac12\min_{i<j}(a_i+a_j).
\tag{5}
\]

No regularity of the intermediate relaxed charges is assumed in this upper bound.

For \(z<0\), \(\Phi'(z)>0\). For positive \(z\), the derivative changes sign according to \(T-g(z)\), where \(g(z)=z(D-2z)^2\). This function increases up to \(D/6\) and then decreases up to \(D/2\). Order the charges \(a\le b\le c\). One has

\[
g(a/4)=\frac a4(b+c+a/2+1/2)^2>abc=T,
\]

and

\[
g(z_{\max})=\frac{a+b}{2}(c+1/2)^2>abc=T.
\]

Also \(a/4<D/6\) and \(z_{\max}<D/2\). Therefore the first root in (1) is the only crossing on the allowed interval: \(\Phi\) rises up to \(z_*\) and falls afterwards. At that root,

\[
\Phi(z_*)=z_*(D-3z_*)=A_*>0.
\]

### Regularity and attainment

The inequality \(z_*<\min a_i/4\) makes every \(q_i\) positive. Expanding (1) in \(q_i=a_i-z_*\) gives

\[
T_q=z_*[H^2+z_*(Q+1)-K],\qquad T_q=q_1q_2q_3.
\tag{6}
\]

The definitions (2) and (6) imply both \(A=K-(j_1+j_2)/2=z_*H\) and \(T_q+j_1j_2/2=HA\), so the sheet equation holds.

To prove \(j_1>0\), suppose instead \(K\le z_*(Q+1)\). Equation (6) gives \(T_q\ge z_*H^2\), while the elementary inequality \(QK\ge9T_q\) gives

\[
H^2\le\frac{Q(Q+1)}9,
\]

which is impossible because \(H=Q+1/2\). Thus all five charges are positive, \(A>0\), and the core is regular. Its first three projected coordinates equal \(a_i\) and its fourth equals \(v_*\). Dressing only \(J_1\) attains (3). Strict monotonicity in (4) and the unique maximum in (5) prove uniqueness.

An exact benchmark is

\[
\boxed{
\widehat s_{\rm dress}(4/9,4/9,4/9,v)=\frac{\pi\sqrt7}{6}
\quad(v\ge8/9),
}
\tag{7}
\]

with core \((q_1,q_2,q_3,j_1,j_2)=(5/12,5/12,5/12,11/12,1/36)\). This is a global optimization result, including every unequal or negative-charge competitor.

## Chiral coefficient bound

Write \(x_i=e^{-\beta_i}\), \(p=e^{-\omega_1}\), \(q=e^{-\omega_2}\), with \(\beta_i,\omega_1,\omega_2>0\) and \(\sum_i\beta_i=\omega_1+\omega_2\). Define

\[
\begin{aligned}
H_{\rm ch}(\beta)={}&
\sum_i\sum_{r,s\ge0}-\log(1-e^{-\beta_i-r\omega_1-s\omega_2})\\
&+\sum_{i<j}\sum_{r,s\ge0}\log(1+e^{-\beta_i-\beta_j-r\omega_1-s\omega_2}).
\end{aligned}\tag{8}
\]

The previous Fock function is \(H_{\rm BF}=H_{\rm ch}+F(\omega_1)+F(\omega_2)\), where \(F(\omega)=\sum_{k\ge1}\log(1+e^{-k\omega})\). The vector towers can be removed completely at the \(N^2\) exponential scale:

\[
\boxed{
s_+(\alpha):=\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}L_{N,\epsilon}(\alpha)
\le U_{\rm ch}(\alpha):=\inf_{\beta\in K}[\beta\cdot\alpha+H_{\rm ch}(\beta)].
}\tag{9}
\]

The same upper bound applies to the lower window rate. This is an actual coefficient theorem, rather than an unsigned-cohomology or formal pressure assertion.

### Signed vector factor

Split the exact letter into

\[
f=f_{\rm ch}+f_{\rm v},\quad
f_{\rm ch}=\frac{\sum_i x_i-\sum_{i<j}x_ix_j}{(1-p)(1-q)},\quad
f_{\rm v}=-\frac p{1-p}-\frac q{1-q}.
\tag{10}
\]

For all phases and every Fourier mode,

\[
\Re f_{{\rm v},m}
\le\frac{|p|^m}{1+|p|^m}+\frac{|q|^m}{1+|q|^m}<1.
\tag{11}
\]

There is in fact an explicit bound independent of rank. Put \(P=|p|\), \(Q=|q|\), and \(\gamma_m=P^m/(1+P^m)+Q^m/(1+Q^m)\). The elementary unitary Haar moment inequality is

\[
\int_{U(N)}\prod_m|\operatorname{Tr}U^m|^{2k_m}\,dU
\le\prod_m m^{k_m}k_m!.
\tag{12}
\]

For completeness, let \(\mu\) be the partition with \(k_m\) parts equal to \(m\). The power-sum expansion \(p_\mu=\sum_\lambda\chi^\lambda(\mu)s_\lambda\) and Schur orthogonality give the left side as \(\sum_{\ell(\lambda)\le N}|\chi^\lambda(\mu)|^2\). Dropping the length restriction and using the column orthogonality of symmetric-group characters gives \(z_\mu=\prod_m m^{k_m}k_m!\), proving (12). Positive series expansion therefore gives

\[
\int_{U(N)}\exp\left[\sum_{m\ge1}\frac{\gamma_m}{m}|\operatorname{Tr}U^m|^2\right]dU
\le\prod_{m\ge1}(1-\gamma_m)^{-1}.
\]

The product is finite because each \(\gamma_m<1\) and the sequence decays geometrically. Ratio-dependent integrands have the same \(U(N)\) and \(SU(N)\) Haar integrals. The \(-1\) in the adjoint character contributes a scalar bounded by \(\prod_m[(1-P^m)(1-Q^m)]^{-1}\). Since

\[
1-\gamma_m=\frac{1-(PQ)^m}{(1+P^m)(1+Q^m)},
\]

the vector factor \(V_N=\operatorname{PE}[f_{\rm v}\chi_{\rm adj}]\) obeys the finite-rank, full-phase-torus bound

\[
\boxed{
\int_{SU(N)}|V_N|\,dU\le M_{\rm v}(P,Q):=
\prod_{m\ge1}\frac{(1+P^m)(1+Q^m)}{(1-P^m)(1-Q^m)(1-(PQ)^m)}<\infty.
}\tag{13}
\]

Thus its modulus integral has zero upper \(N^2\) pressure. The proof retains the signed vector interaction before taking its pointwise modulus; it does not replace that interaction with an exterior-algebra coefficient majorant.

### Chiral modulus and coefficient extraction

Every adjoint eigenvalue has modulus one. The chiral bosonic factors satisfy \(|1-w|^{-1}\le(1-|w|)^{-1}\), and the chiral fermionic factors satisfy \(|1-w|\le1+|w|\). Their complete product therefore has modulus at most \(\exp[(N^2-1)H_{\rm ch}]\), uniformly in the gauge eigenvalues and external phases. Combining this with (13) gives the explicit finite-rank coefficient bound

\[
\boxed{
|c_N(a)|\le M_{\rm v}(e^{-\omega_1},e^{-\omega_2})
\exp[\beta\cdot a+(N^2-1)H_{\rm ch}(\beta)].
}\tag{14}
\]

Cauchy extraction produces the factor \(e^{\beta\cdot a}\) in (14). The prescribed fixed window has only \(O(N^8)\) lattice points, and its linear cost differs from \(\beta\cdot\alpha\) by at most \(\epsilon\|\beta\|_1\). This proves (9), including the order of limits and all integer ranks. The \(1\) in the window definition causes no change because \(H_{\rm ch}\ge0\) and \(\beta\cdot\alpha\ge0\) on the physical support cone. The explicit constant \(M_{\rm v}\) diverges when a nome radius approaches one; it is uniform in rank at each fixed strict pair of radii, as required here.

## Extreme-spin comparison

Fix \(a_i>0\), put \(U=\sum_i a_i\), and let \(v\to+\infty\) after defining the coefficient upper function. Then

\[
\boxed{
U_{\rm ch}(a_1,a_2,a_3,v)
=U\log v+2U-U\log U-\sum_i a_i\log a_i+O_a(v^{-1}).
}\tag{15}
\]

For the lower bound, retain only the \(q\)-derivative degree zero bosonic towers. Comparing their decreasing sums to integrals gives

\[
H_{\rm ch}\ge\frac1{\omega_1}\sum_i\operatorname{Li}_2(e^{-\beta_i})
\ge\frac1{\omega_1}\sum_i e^{-\beta_i}.
\]

At \(\omega_1<1/\max_i a_i\), independently minimizing \(a_i\beta_i+e^{-\beta_i}/\omega_1\) gives \(a_i[1-\log(a_i\omega_1)]\). Dropping the balancing restriction only weakens this lower bound. Minimizing the resulting expression in \(\omega_1\) gives exactly the main expression in (15), at \(\omega_1=U/v\). The complementary range \(\omega_1\ge1/\max_i a_i\) costs at least \(v/\max_i a_i\), which exceeds that expression for all sufficiently large \(v\).

For the upper bound choose

\[
\omega_1=U/v,\qquad e^{-\beta_i}=a_i\omega_1,\qquad
e^{-\omega_2}=\omega_1^3a_1a_2a_3e^{\omega_1}.
\]

These are admissible for large \(v\). The bosonic first Adams mode contributes \(U+O_a(\omega_1)\); all higher bosonic modes and all chiral fermionic modes together contribute \(O_a(\omega_1)\). Hence \(H_{\rm ch}=U+O_a(v^{-1})\), proving (15).

For comparison, the old unrestricted function satisfies

\[
U_{\rm BF}(a_1,a_2,a_3,v)
=\pi\sqrt{v/3}+\frac U2\log v+O_a(1).
\tag{16}
\]

The leading term comes entirely from the pure \(p\)-fermion tower: monotone sum-integral comparison gives \(\pi^2/(12\omega)-\log2\le F(\omega)\le\pi^2/(12\omega)\). Combining this with the preceding scalar lower bound and choosing \(\omega\asymp v^{-1/2}\), \(e^{-\beta_i}=a_i\omega\), gives (16). The new Haar estimate removes that artificial square-root cost. The exact gravitational answer is the finite constant (3), so even the logarithmic upper bound (15) remains too large to decide the plateau.

## Exploratory comparison

The script [spin-dressing-chiral-bound-30.py](spin-dressing-chiral-bound-30.py) subtracts the two vector tower functions and their analytic gradients from the existing Fock evaluator, then minimizes the new upper function. Its [saved scan](spin-dressing-chiral-bound-30.json) contains five exact benchmarks and 281 regular cores accepted from 320 random trials. The accepted set includes 68 negative-electric-charge cores and eight negative-spin cores; the spin difference was sampled up to the exact entropy-zero bound \(e^2<K^2+2q_1q_2q_3\), rather than restricted to positive spins. All 286 optimizations reported success, and none gave a value below a feasible core entropy. The smallest ratio was approximately \(1.42428\), at a large-charge asymmetric core. The exact benchmark (7) at its threshold gives numerical upper value \(4.22650\), compared with \(\pi\sqrt7/6\approx1.38531\). These optimizations are exploratory, with truncated convergent sums and no interval certification; they do not prove global optimality or a universal comparison inequality.

The optimization restricts both angular potentials to at least \(10^{-4}\) to keep exploratory sums bounded. This restriction was inactive in the saved results. Reproduce the scan with `uv run --with numpy --with scipy python research/n4-sym-index-dressed-entropy/work/spin-dressing-chiral-bound-30.py`.

The substantive new coefficient result is (9), and the new global geometric target is (3). Establishing a bounded coefficient rate as \(v\to\infty\), or producing a local coefficient lower bound that grows along this exact gravitational plateau, would require control of the remaining chiral and derivative cancellations. Neither behavior follows from the majorant.
