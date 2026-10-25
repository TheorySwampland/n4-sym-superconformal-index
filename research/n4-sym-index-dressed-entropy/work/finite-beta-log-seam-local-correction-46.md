# Exact particle correction in a finite logarithmic junction window

Date: 2026-10-25. Fix a sufficiently large pure-band stage \(M\), then let the particle rank tend to infinity. At any fixed number of labels on either side of every true logarithmic seam, the complete finite-rank force equations can be solved exactly while the remaining particles are held fixed. The correction is \(O_{M,K}(N^{-1}\log^{-2}N)\). Its proof uses a coercive finite section of the two-sided lattice operator, with the exterior particles retained in the diagonal.

This is an actual local subsystem solve, with the original regulator and complete source. It is not an exact critical array: the unsolved exterior force equations still need the global inverse. The final sections give a two-color resolvent identity and a Gamma factorization that preserve the discrete color information at a logarithmic seam.

The geometric input is the [positive pure-band contour](finite-beta-pure-band-positive-contour-45.md). The all-rank reference and force bound are supplied by the [global quantile calculation](finite-beta-pure-band-quantile-residual-46.md). The [universal junction model](finite-beta-log-seam-particle-model-46.md) gives a complementary explicit first displacement.

## Complete pair force and reference

Use the force normalization

\[
 e_{N,i}(r)=\frac1N\sum_{k\ne i}\mathcal F_{\delta_N}(r_i-r_k),
 \qquad \delta_N=\beta/N^2,
 \tag{1}
\]

\[
 \mathcal F_\delta(u)=\cot\pi u+i u+
 \frac{h_\delta(u)+u h_\delta'(u)+v_\delta'(u)}{2\pi}.
 \tag{2}
\]

Thus the force \(f_N\) in the quantile note is \(2\pi e_N\). The analytic kernels in (2) are the complete periodic source kernels, with all their original Fourier coefficients. On the protected pair strip, their required derivatives are uniformly bounded. The only singular part is \(\cot\pi u\). The force is odd, vanishes in its regular part at coincidence, and depends only on differences. Common trace centering therefore changes no force.

Let \(z_N(t)\), \(0\le t\le1\), be the folded positive mass curve, and let \(q_N(t)\in\{0,1\}\) be its color. Use the global grid

\[
 t_i=(i+\alpha_N)/N\pmod1,
 \qquad \widehat r_i=z_N(t_i)-q_N(t_i).
 \tag{3}
\]

The phase is chosen in the quantile note so that every seam at mass \(T_{j,N}\) has signed labels

\[
 p=N(t_i-T_{j,N})\in\mathbb Z+\nu_{j,N},
 \qquad c_M\le\nu_{j,N}\le1-c_M.
 \tag{4}
\]

No parity restriction or rational filling hypothesis is needed. Every fixed-stage band contains particles for sufficiently large rank. One may work with \(\widehat r\) and recenter after the correction, or use its already centered version throughout.

At a true seam, write \(w=z-z_{j,N}\). The two physical density germs have a common nonzero logarithmic coefficient:

\[
 \rho_\pm(z_{j,N}+w)
 =C_{j,N}\Log_\pm w+D_{j,N}^{\pm}+O_M(w\Log w),
 \qquad c_M\le|C_{j,N}|\le C_M.
 \tag{5}
\]

Their inverse mass coordinate, uniformly on every fixed finite set of labels in (4), obeys

\[
 z_N(T_{j,N}+p/N)-z_{j,N}
 =\kappa_{j,N}\left[p+O_{M,K}\!\left(\frac{\log\log N}{\log N}\right)\right],
 \qquad
 \kappa_{j,N}=-\frac1{C_{j,N}N\log N}.
 \tag{6}
\]

The error in (6) is uniform for \(|p|\le K+1\). It follows directly by substituting \(w=\kappa_{j,N}p(1+o(1))\) in the integrated logarithmic germ. Unequal bounded finite parts in (5) do not affect (6). In particular all signed labels at this seam approach one common straight lattice, including particles of different physical colors. Their physical difference can be close to a nonzero integer; the cotangent singularity is the same folded difference appearing in (6).

The quantile force estimate gives

\[
 |e_{N,i}(\widehat r)|\le \frac{C_M}{1+|p|}+\frac{C_M}{N}
 \tag{7}
\]

in each seam collar, and \(O_M(N^{-1})\) on compact parts of the open bands. In particular every selected fixed label has an \(O_M(1)\) force, with no \(\log\log N\) loss.

## Frozen exterior lattice operator

Fix an integer \(K\ge1\), independent of rank, and at each seam select the labels

\[
 I_K=\{-K,-K+1,\ldots,K-1\},
 \qquad p=n+\nu_{j,N},\quad n\in I_K.
 \tag{8}
\]

The selected sets are disjoint for large rank. Move these folded particles by

\[
 z_{j,n}(u)=z_{j,n}^0+\kappa_{j,N}u_{j,n},
 \tag{9}
\]

leaving all other particles fixed and retaining every color. Recalculate the complete pair force (1), including all changed empirical source moments. Normalize the selected rows as

\[
 \mathcal G_{N,j,n}(u)
 =\pi N\kappa_{j,N}\,e_{N,j,n}(r(u)).
 \tag{10}
\]

By (6)–(7),

\[
 \|\mathcal G_N(0)\|_\infty\le\frac{C_{M,K}}{\log N}.
 \tag{11}
\]

Define the finite Dirichlet lattice operator

\[
 (L_Ku)_n=
 \sum_{\substack{m\in I_K\\m\ne n}}
 \frac{u_n-u_m}{(n-m)^2}
 +u_n\sum_{m\notin I_K}\frac1{(n-m)^2}.
 \tag{12}
\]

Its diagonal is \(\pi^2/3\); its off-diagonal entries are \(-1/(n-m)^2\). The second term is the force derivative from the frozen exterior. Dropping it would introduce a translation kernel and would change the local problem.

This matrix is positive definite. In fact,

\[
 \langle u,L_Ku\rangle
 =\frac12\sum_{\substack{n,m\in I_K\\n\ne m}}
 \frac{|u_n-u_m|^2}{(n-m)^2}
 +\sum_{n\in I_K}|u_n|^2
       \sum_{m\notin I_K}\frac1{(n-m)^2}.
 \tag{13}
\]

Its inverse has the elementary maximum-principle bound

\[
 \boxed{\|L_K^{-1}\|_{\infty\to\infty}\le K+1.}
 \tag{14}
\]

Indeed, the exterior row sum is at least \((K+1)^{-1}\). At a component of maximal modulus, multiply the equation by the conjugate phase of that component and take its real part. Every interior difference has nonnegative real part, which proves (14) for complex data as well.

## Convergence of the actual local derivative

Uniformly in all compact phases (4),

\[
 \boxed{
 D\mathcal G_N(0)\longrightarrow
 -\operatorname{diag}(L_K,\ldots,L_K).
 }
 \tag{15}
\]

Here there is one block for each true seam. This is convergence of the actual complete finite-particle Jacobian, not only a formal tangent model.

For two distinct selected labels at the same seam, the singular derivative in (1)–(2) gives

\[
 \pi N\kappa_{j,N}\frac1N
 \bigl[-\pi\csc^2\pi(z_{j,n}^0-z_{j,m}^0)\bigr]\kappa_{j,N}
 \longrightarrow-\frac1{(n-m)^2}.
 \tag{16}
\]

The sign in the off-diagonal Jacobian entry is reversed because moving the second particle changes its difference with the first with a minus sign. Thus (16) gives the diagonal difference form \(-L_K\).

The same calculation applies to every fixed exterior label. To pass from finitely many labels to the complete diagonal sum, the two-sided logarithmic inverse gives, for a target in (8) and sufficiently large \(|m|\) inside the collar,

\[
 \left|\frac{\kappa_{j,N}}
 {z_N(T_{j,N}+(m+\nu)/N)-z_{j,n}^0}\right|
 \le \frac{C_{M,K}}{|m|}.
 \tag{17}
\]

One way to see (17) is to use \(|z_N(T+s)-z_{j,N}|\asymp_M |s|/\log(e/|s|)\), then the common acute tangent cone on both sides of the seam. The ratio \(\log(eN/|m|)/\log N\) is bounded above for \(|m|\ge1\). The square of (17) is summable, with tail \(O_{M,K}(R^{-1})\) after label \(R\). Away from this collar, simplicity modulo integer translation gives a fixed positive divisor distance. Its \(N\) terms contribute only \(O_{M,K}(N|\kappa_{j,N}|^2)=O_{M,K}(N^{-1}\log^{-2}N)\). This proves convergence of the entire diagonal to the exterior term in (12).

The regular derivative from (2) has the same last bound. Selected particles at different seams are a fixed distance apart modulo integers, so their off-block entries tend to zero. These statements retain the affine integer-lift term and every analytic source mode. They also remain valid when the original regulator varies with rank.

For a fixed sufficiently small \(r_0>0\), all configurations \(\|u\|_\infty\le r_0\) stay away from every particle divisor. The nearest frozen exterior labels are also separated by a fixed fraction of \(|\kappa_{j,N}|\). Differentiating the rational singularity once more and using the cube of (17) proves

\[
 \sup_{\|u\|_\infty\le r_0}
 \|D^2\mathcal G_N(u)\|_{\infty,\infty\to\infty}
 \le C_{M,K}.
 \tag{18}
\]

The analytic source has a smaller contribution. Equations (15) and (18) provide a genuine holomorphic inverse neighborhood; no positivity of the full complex physical Hessian is assumed.

## Exact finite-window theorem

For every fixed \(M,K\), all sufficiently large ranks admit a unique small solution of the selected complete equations,

\[
 \mathcal G_N(u_N)=0,
 \qquad
 \|u_N\|_\infty\le\frac{C_{M,K}}{\log N}.
 \tag{19}
\]

This follows by Newton's contraction from (11), (14)–(15), and (18). More explicitly, \(D\mathcal G_N(0)^{-1}\) is bounded independently of rank. The first Newton vector has size \(O_{M,K}(\log^{-1}N)\), and the derivative variation on a ball of twice that size tends to zero. The map preserves this ball and contracts there. It gives the useful first-step formula

\[
 u_N=-D\mathcal G_N(0)^{-1}\mathcal G_N(0)
       +O_{M,K}(\log^{-2}N).
 \tag{20}
\]

Consequently the corrected physical particles satisfy

\[
 \boxed{
 e_{N,j,n}(r^{\rm loc}_N)=0\quad(n\in I_K),
 \qquad
 |r^{\rm loc}_{N,j,n}-\widehat r_{N,j,n}|
 \le\frac{C_{M,K}}{N\log^2N}.
 }
 \tag{21}
\]

Every selected equation is exact, including its interaction with all exterior particles and the complete source. The correction is smaller than the adjacent spacing by \(O_{M,K}(\log^{-1}N)\), so it introduces no collision or source-pole crossing. After solving, subtract the common empirical trace. It preserves (21) and all pair differences. The additional translation caused by this local correction is \(O_{M,K}(N^{-2}\log^{-2}N)\).

This theorem is restricted to fixed \(K\). It does not assert the estimates needed to let the number of corrected labels grow with rank. The maximum-principle constant in (14) displays one of the costs that such an extension would have to retain.

There is nevertheless a nonquantitative diagonal consequence. At this fixed stage choose increasing thresholds \(N_K\) so that (19)–(21) hold for every \(N\ge N_K\), the selected windows are disjoint, and their adjacent relative strain is at most \(K^{-2}\) in square-sum norm. This is possible for each fixed \(K\): only \(O_M(K)\) adjacent gaps change, and each changes relatively by \(O_{M,K}(\log^{-1}N)\). Increase the thresholds further so that \(K/N\to0\). Setting \(K_N=K\) on \([N_K,N_{K+1})\) gives an all-rank array with

\[
 K_N\longrightarrow\infty,
 \qquad e_{N,j,n}=0\quad(-K_N\le n<K_N),
 \qquad X_N(r_N^{\rm loc}-r_N^0)\longrightarrow0.
 \tag{21a}
\]

Here \(X_N\) is the adjacent relative-strain norm in the quantile note. This asserts no prescribed growth rate for \(K_N\). It makes every fixed microscopic label exactly critical eventually, while the exterior rows remain unsolved. The correction preserves the continuum weak limit and, by the strain transfer in [the complete action note](finite-beta-positive-band-action-limit-46.md), the same fixed-stage normalized action. These conclusions use a slow diagonal choice rather than an unproved uniform large-window inverse.

## Exterior force left by the correction

The local solve does not silently set the exterior equations to zero. For an unselected particle in the same seam collar, with signed label \(p\), the mean-value formula, (17), and (21) give

\[
 |e_{N,i}(r^{\rm loc}_N)-e_{N,i}(\widehat r_N)|
 \le\frac{C_{M,K}}{(1+|p|)^2}
       +\frac{C_{M,K}}{N^2\log^2N}.
 \tag{22}
\]

The constant includes the finitely many labels just outside \(I_K\). Farther out, the inverse-square decay follows directly from differentiating the cotangent pole. On a compact band segment separated from every seam, only the second term is needed. The regular complete source has that same smaller order because a fixed number of particles moved by \(O(N^{-1}\log^{-2}N)\), each with mass \(1/N\).

Thus the local construction removes the force at any prescribed fixed group of junction particles and leaves a controlled exterior tail. It supplies a concrete microscopic correction without resolving the actual global inverse, its finite-dimensional filling modes, or original-cycle incidence.

The distinction has a quantitative weak form. The [deterministic junction contact calculation](finite-beta-log-seam-weak-contact-46.md) identifies a \((\log N)/N\) force functional for tests whose physical lift jumps across a seam. At fixed \(K\), the correction (21) changes that functional by only \(O_{M,K}(N^{-1})\). Thus solving finitely many individual junction rows leaves its leading contact unchanged. A full critical array must also supply the correction on labels beyond that fixed window; the exact local solve does not establish that global matching.

## Two-color resolvent retaining the junction data

There is an exact scalar identity with one additional color resolvent. It explains why choosing a single logarithm lift across a folded seam loses data. Use the modular exponential \(Z_i=e^{2\pi i z_i}=e^{2\pi i r_i}\), and a locally chosen folded logarithm \(z(Z)\) on a slit neighborhood. Write \(r_i=z_i-q_i\), and set

\[
 C_N(Z)=\frac1N\sum_i\frac1{Z-Z_i},
 \qquad C_{1,N}(Z)=\frac1N\sum_i\frac{q_i}{Z-Z_i}.
 \tag{23}
\]

For fixed empirical data, the regular force is affine in the target color:

\[
 f_q(z)=f_0(z)-qJ(z),\qquad
 J(z)=i+\frac{(h_\delta'*\mu_N)(z)}{2\pi},
 \tag{24}
\]

\[
 f_0(z)=i(z-\bar r)+\frac1{2\pi}
 \left[(h_\delta+v_\delta')*\mu_N
       +z\,h_\delta'*\mu_N-h_\delta'*(r\mu_N)\right](z).
 \tag{25}
\]

The convolutions use the folded source argument; the moment \(r\mu_N\) uses the physical lift. Equations (24)–(25) are just the exact pair force (2), including its zero self value. Define

\[
 A(Z)=\frac{1-N^{-1}+i f_0(z(Z))}{Z},
 \qquad G(Z)=\frac{iJ(z(Z))}{Z},
 \tag{26}
\]

\[
 E(Z)=\frac1N\sum_i
 \frac{A(Z)-A(Z_i)-q_i[G(Z)-G(Z_i)]}{Z-Z_i}.
 \tag{27}
\]

All apparent singularities of \(E\) at particle locations are removable. Partial fractions give the exact identity

\[
 \boxed{
 C_N^2+\frac1N C_N'-A C_N+G C_{1,N}+E
 =-\frac{i}{N}\sum_i\frac{e_{N,i}}{Z_i(Z-Z_i)}.
 }
 \tag{28}
\]

For example, the node relation is
\(2Z_iC_{N,i}^{\rm reg}=1-N^{-1}+i f_0(z_i)-iq_iJ(z_i)-ie_{N,i}\), which proves the sign of the color term. Holomorphy of the left side at every particle is equivalent to all critical equations. The derivative term cancels the double poles of \(C_N^2\); the color resolvent supplies the distinct simple-pole data on the two bands.

Let \(P=P_0P_1=\prod_i(Z-Z_i)\), where \(P_q\) contains precisely the nodes of color \(q\). Then (28) is equivalently

\[
 P''-NA P'+NGP_0P_1'+N^2EP
 =-iN P\sum_i\frac{e_{N,i}}{Z_i(Z-Z_i)}.
 \tag{29}
\]

At a critical array the right side vanishes. The coefficients still depend on the complete empirical data, so (29) is not an independently solved differential equation. Its advantage is that the physical binary lift remains explicit. This identity is local in the chosen folded logarithm chart; around a seam one can put its chart cut elsewhere on the circle. Any resulting integer relabeling must be retained in (24), rather than suppressed.

## Universal phase and Gamma factor

At the straight lattice limit of a single seam, the signed nodes are \(p_n=n+\nu\), \(0<\nu<1\). Symmetric summation gives

\[
 W_\nu(s)=\operatorname{PV}\sum_{n\in\mathbb Z}\frac1{s-n-\nu}
          =\pi\cot\pi(s-\nu).
 \tag{30}
\]

The two one-sided color sums have separate regularizations:

\[
 W_+(s)=\sum_{n\ge0}
 \left[\frac1{s-\nu-n}+\frac1{n+1}\right]
 =\psi(\nu-s)+\gamma,
 \tag{31}
\]

\[
 W_-(s)=\sum_{n\ge0}
 \left[\frac1{s-\nu+n+1}-\frac1{n+1}\right]
 =-\psi(1+s-\nu)-\gamma.
 \tag{32}
\]

Their sum is (30). Canonical factors whose logarithmic derivatives are (31)–(32) are

\[
 P_+(s)=\frac{e^{\gamma s}}{\Gamma(\nu-s)},
 \qquad
 P_-(s)=\frac{e^{-\gamma s}}{\Gamma(1+s-\nu)},
 \tag{33}
\]

\[
 P_+(s)P_-(s)=\frac{\sin\pi(\nu-s)}{\pi}.
 \tag{34}
\]

The formulas follow from the reciprocal Gamma product and the Gamma/digamma reflection identities; see [DLMF §5.8](https://dlmf.nist.gov/5.8) and [DLMF §5.5](https://dlmf.nist.gov/5.5). They can also be checked by differentiating the convergent regularized sums above. Swapping the two physical colors exchanges the factors.

Every lattice node has zero regular part in (30), so its leading \(O(\log N)\) force cancels for every compact phase, not just the half phase. Moreover

\[
 W_\nu^2+W_\nu'=-\pi^2,
 \tag{35}
\]

which is the exact cancellation of the microscopic double poles. The next force depends on the logarithmic variation of spacing and is the subject of the explicit first correction in the companion note. The Gamma factorization identifies the local color data and shows why the arbitrary all-rank phase is compatible with the leading junction equation; it does not impose a new half-phase filling condition.
