# Matched logarithmic correction and quantized filling

Date: 2026-10-25. The logarithmic junction correction has a consistent outer interpretation. On an open pure band, the leading quantile force is the logarithmic density derivative plus an explicit Bernoulli term from the rounded color masses. Its local inverse has the same quarter coefficient as the microscopic lattice solution. The arbitrary lattice phase becomes a finite mass-flux contact at the seam, and that contact is exactly the band-counting discrepancy.

This identifies the matching data and the zero-mode balance of the source. It is a matched outer calculation, not a proved uniform expansion of an exact Newton saddle. The projected finite-dimensional compatibility is recorded in [the forced-period calculation](finite-beta-forced-period-filling-current-47.md). The source resolvent and the original regulator are retained throughout.

## Reference and phase convention

Fix a sufficiently large stage \(M\), then let \(N\to\infty\). Use the [complete positive contour](finite-beta-pure-band-positive-contour-45.md), the [global mass grid](finite-beta-pure-band-quantile-residual-46.md), and the complete force normalization

\[
 f_{N,i}=\frac1N\sum_{k\ne i}F_{\delta_N}(r_i-r_k),
 \qquad
 F_\delta(u)=2\pi\cot\pi u+2\pi i u
             +h_\delta(u)+u h_\delta'(u)+v_\delta'(u),
 \qquad \delta_N=\beta/N^2.
 \tag{1}
\]

The folded position is \(z=\Phi_N(t)\), the physical position is \(r=z-q\), and \(\rho(z)\,dz=dt\). At seam \(j\), let \(T_j\) be its mass, \(z_j\) its folded position, and \(\sigma_j\in\{+1,-1\}\) the jump in the lift color. The protected wrapped point is regular and contributes no additional seam. Signed labels and Bernoulli coefficients are

\[
 a=N(t_i-T_j)=n+\nu_j,
 \qquad \nu_j\in[\nu_0,1-\nu_0],
 \qquad b_j=\frac12-\nu_j.
 \tag{2}
\]

The number of actual seams is fixed at this stage. All coefficient and collar estimates below are uniform in the original regulator family. Write

\[
 J_\delta(z)=2\pi i+h_\delta'(z),
 \qquad B(z)=(h_\delta'*\rho)(z).
 \tag{3}
\]

The exact logarithmic density coefficient is

\[
 C_j=-\frac{\sigma_j}{\pi}
          \left(i+\frac{B(z_j)}{2\pi}\right),
 \qquad
 2\pi^2C_j=-\sigma_j[2\pi i+B(z_j)].
 \tag{4}
\]

The common finite-part germ on the two physical sides is the one established in [the universal junction model](finite-beta-log-seam-particle-model-46.md). In particular the two oriented logarithms agree after their common tangent rotation.

## The actual open-band source

Let the target remain in a compact subset of an open band. The complete raw quantile force obeys

\[
 \boxed{
 N f_N^{\rm raw}(z)
 =D_z\log\rho(z)
  +\sum_j\sigma_j b_jJ_{\delta_N}(z-z_j)+o_M(1).
 }
 \tag{5}
\]

This holds uniformly on such compact target sets and for all the allowed grid phases. Common trace centering changes no pair force.

For the cotangent term, subtract the exact parameter cotangent as in the raw residual note:

\[
 \mathcal R_t(s)=2\pi\cot\pi(\Phi_N(t)-\Phi_N(s))
       -\frac{2\pi}{\Phi_N'(t)}\cot\pi(t-s).
 \tag{6}
\]

At the target, its removable value is

\[
 \mathcal R_t(t)
 =\frac{\Phi_N''(t)}{\Phi_N'(t)^2}
 =-\frac{\rho'(z)}{\rho(z)}.
 \tag{7}
\]

For a compact-band target, \(\mathcal R_t\) is continuous on the full mass circle and has an integrable derivative. Its derivative tends to a finite limit or to zero at the other logarithmic seams after the subtraction; fixed small seam collars have uniformly small derivative integral. Truncating these collars leaves uniformly smooth compact intervals. The periodic shifted-grid quadrature error is therefore \(o_M(N^{-1})\), including for the varying original regulator. The omitted self value in (7) supplies the positive sign of \(D_z\log\rho/N\).

The regular force has a jump at a source seam. Since

\[
 F_\delta(u+\sigma)-F_\delta(u)
   =\sigma J_\delta(u),
 \qquad \sigma\in\mathbb Z,
 \tag{8}
\]

its source-variable jump is \(\sigma_jJ_\delta(z-z_j)\). The shifted-grid Euler formula for a piecewise smooth periodic function \(g\) is

\[
 \frac1N\sum_i g(t_i)-\int_0^1g(t)dt
 =\frac1N\sum_j b_j[g]_{T_j}+o(N^{-1}).
 \tag{9}
\]

The sign follows, for example, by applying the formula to the periodic sawtooth: a jump \(-1\) at a grid phase \(\alpha\) gives the exact error \((\alpha-1/2)/N\). Subtract each jump before applying the continuous-function estimate. Equation (9), the exact continuum force equation, and (7) prove (5). No regular source mode is deleted in this calculation.

There is a periodic branch of \(\log\rho\) along the physical contour. The relative density estimate in the positive-contour construction keeps its argument in a fixed sector of width less than \(2\pi\), and \(\rho\) never vanishes on an open band. The logarithmic divergence at a seam has matched oriented branches. Thus \(D\log\rho\) is the derivative of an integrable \(\log\log\)-singular function; its mean-zero interpretation is the balanced native distributional derivative. An ordinary absolute integral of its local derivative would diverge and is not the convention in (5).

## The entropy flux and its local singularity

Use the scaled mass flux

\[
 p=N\rho u,
 \tag{10}
\]

where \(u\) is a position correction. Let \(\mathsf H\) be the native periodic Cauchy operator. The bare principal force operator is \(\mathcal T=-2\pi D_z\mathsf H\). The particular solution that cancels the first source in (5) is

\[
 p_{\log}^{\rm bare}=-\frac1{2\pi}\mathsf H\log\rho.
 \tag{11}
\]

For the complete source, use exactly the resolvent of [the native period calculation](finite-beta-pure-contour-period-kernel-46.md):

\[
 \mathcal E p=-(2h_\delta'+v_\delta'')*p
          -d\,h_\delta''*p+h_\delta''*(dp),
 \quad
 \mathcal R=(I+\mathcal V P_0\mathcal E)^{-1},
 \quad
 \mathcal V=\frac1{2\pi}\mathsf H D_z^{-1}.
 \tag{12}
\]

Then the complete particular flux is

\[
 \boxed{
 p_{\log}=-\frac1{2\pi}\mathcal R\mathsf H\log\rho.
 }
 \tag{13}
\]

This formula uses \(\log\rho\in L^2\), rather than assuming that \(D\log\rho\in L^2\). It thereby defines the particular solution for the actual singular source.

At seam \(j\), with signed mass \(t\), the local expansion is

\[
 \boxed{
 p_{\log}(z)
 =c_{\log,j}
 +\frac{C_j}{4\rho(z)}\operatorname{sgn}t
 +O_M(|\rho(z)|^{-3})+O_M(|z-z_j|\,|\log(z-z_j)|).
 }
 \tag{14}
\]

The finite limit \(c_{\log,j}\) contains the global contour and complete-source dependence. The singular coefficient \(1/4\) does not change when those modes are restored.

Here is the local calculation behind (14). Straighten the two oriented germs to their common tangent ray; changes away from the seam give a function analytic at the seam. Set \(Q=\rho/C_j\), with the constant analytic finite part included in \(Q\). Scaling the local Cauchy integral and pairing its positive and negative halves gives its singular part as

\[
 \frac1\pi\int_0^\infty
 \frac{\log[(Q-v)/(Q+v)]}{\sinh v}\,dv.
 \tag{15}
\]

The physical sign reverses on the other side of the seam. Expanding at large \(|Q|\) and using
\(\int_0^\infty v/\sinh v\,dv=\pi^2/4\) gives

\[
 \mathsf H\log\rho
 =A_j(z)-\frac{\pi C_j}{2\rho(z)}\operatorname{sgn}t
           +O_M(|\rho(z)|^{-3}).
 \tag{16}
\]

This is an asymptotic formula for the local singular part; altering the finite collar cutoff in (15) only changes the regular germ \(A_j\) and exponentially small terms. Taylor subtraction of the analytic coefficients in the density contributes \(O(w\log w)\). The operator \(\mathcal R-I=-\mathcal R\mathcal V P_0\mathcal E\) maps this input to a continuous finite part with at most \(O(w\log w)\) variation at a seam: the convolutions are analytic, the only nonsmooth multiplier is the fixed jump in \(d\), and \(\mathcal V\) integrates that jump before applying \(\mathsf H\). It therefore cannot change the displayed reciprocal-logarithm term. This proves (14).

The associated singular displacement is

\[
 u_{\log}^{\rm sing}(z)
 =\frac{C_j}{4N\rho(z)^2}\operatorname{sgn}t
      +O_M\!\left(\frac1{N|\rho(z)|^4}\right).
 \tag{17}
\]

It is the mesoscopic form of the two quarter tails in the universal lattice correction.

## Phase resummation and the overlap

At one seam suppress its index and define \(\kappa\) and \(\epsilon\) exactly as in the universal model:

\[
 N\kappa[C\Log\kappa+D-C]=1,
 \qquad \epsilon=N C\kappa\sim-(\log N)^{-1}.
 \tag{18}
\]

The microscopic correction is

\[
 \Delta w_n=\kappa\epsilon H_\nu(n),
 \quad
 H_\nu(n)=
 -b[\log|n+1/2|+1]
 +\frac14\operatorname{sgn}(n+1/2)+O(|n|^{-1}).
 \tag{19}
\]

Its large-label force is calculated in [the overlap and charge note](finite-beta-log-seam-overlap-charge-47.md):

\[
 2C(\mathcal L H_\nu)_n
 =\frac{C}{a}+O_M(a^{-2}),
 \qquad a=n+\nu.
 \tag{20}
\]

On the other hand, (5) gives \(D\log\rho/N\sim C/(Nt)=C/a\) at the same seam. Thus the leading open-band and lattice force sources agree, including their sign.

The phase tail in (19) has a useful resummation beyond the expansion in \(\epsilon\log|a|\):

\[
 \boxed{
 u_{\rm phase}(t)
 =\frac{b}{N\rho(z(t))}-b\kappa,
 \qquad
 p_{\rm phase}(t)=b-bN\kappa\rho(z(t)).
 }
 \tag{21}
\]

Before taking a large-label Taylor expansion, the corresponding mass-relabel expression is

\[
 w(t+b/N)-w(t)-b\kappa.
 \tag{22}
\]

For \(|a|\to\infty\), (22) differs from (21) by
\(O_M([N|a|\log^2(N/|a|)]^{-1})\). In the genuine overlap

\[
 |a|\to\infty,
 \qquad \log|a|=o(\log N),
 \tag{23}
\]

the inverse expansion and its derivative give

\[
 \frac1{N\rho(z(t))}
 =\kappa\{1-\epsilon[\log|a|+1]
             +O(\epsilon^2\log^2|a|)+o(\epsilon)\}.
 \tag{24}
\]

Consequently (21) matches the \(-b\log|a|\) part of (19), while (17) matches its quarter part. This supplies a common overlap, rather than extrapolating a fixed-label expansion to \(a\asymp N\). At fixed small nonzero mass \(t\), the second term in the scaled flux (21) tends to zero, and its outer contact is \(b\).

There is also an exact interpretation of the relabeling in (22): replacing the seam mass by \(T-b/N\) changes its local labels from \(n+\nu\) to \(n+1/2\). Its leading physical seam shift is \(-b\kappa\). The microscopic phase is therefore compatible with the half-phase model after a mass shift and a spatial shift are both retained.

## The contact is the rounded filling

Let a cyclic band run from seam \(j\) to seam \(j+1\), including the cyclic band through the regular wrapped point. Exact interval counting on the global grid gives

\[
 \boxed{
 n_j-Nm_j=b_j-b_{j+1}.
 }
 \tag{25}
\]

The sign can be checked from
\(\lceil NT_j-\alpha_N\rceil=NT_j-\alpha_N+\nu_j\), since no grid point lies on a seam. The same Euler formula applied to the physical position gives its uncentered trace discrepancy:

\[
 N\left[\frac1N\sum_i r(t_i)-\int r\,dt\right]
 =-\sum_j\sigma_jb_j+o_M(1).
 \tag{26}
\]

Thus the mass differences and the physical centroid fix the complete contact vector \(b\), including its otherwise undetermined common constant. Common trace centering implements the corresponding translation and does not change (5).

If \(U_j/N\) denotes an outer seam displacement, the scaled native flux has local form \(p=U_j\rho+c_j+o(1)\). The phase construction shows that its required finite part is

\[
 \boxed{
 \operatorname{FP}_{z_j}(p-U_j\rho)=c_j=b_j.
 }
 \tag{27}
\]

At finite rank the inner seam position also contains the separate shift \(-b_j\kappa_{j,N}\). It is \(O_M((N\log N)^{-1})\), whereas \(U_j/N\) is an outer \(O_M(N^{-1})\) displacement. In (21), subtracting the actual inner tip translation gives exactly the finite part \(b_j\); taking the outer limit first gives the same contact. These two shifts should not be identified. A uniform higher-order expansion of their interaction is not supplied here.

In particular, imposing the old zero-contact condition on this quantile problem would lose the rounded filling. Conversely, the local phase does not independently determine the outer endpoint vector: the finite parts of the complete particular flux (13) must still be matched. This is the forced native problem in the companion period note.

## The seam charge and zero mode

The phase-dependent part cannot be dropped merely because it is subleading at any one large label. Its balanced total microscopic charge is exact:

\[
 \boxed{
 \lim_{R\to\infty}
 \sum_{n=-R}^{R-1}(\mathcal L H_\nu)_n=\pi^2 b.
 }
 \tag{28}
\]

To see this directly, let \(v\) be the cosine-integral sequence in the universal note, so \(\mathcal Lv=-\pi^2\delta_0\). Equation (19) gives

\[
 H_\nu=-b v+\frac14\operatorname{sgn}(n+1/2)+r,
 \qquad r_n=O((1+|n|)^{-1}).
 \tag{29}
\]

The sign term has zero balanced sum. The sum of \(\mathcal Lr\) on a finite window is only its exterior boundary flux, which tends to zero. This proves (28). If the positive and negative label cutoffs have ratio \(\Lambda\), the \(1/(2a)\) tail instead adds \(\tfrac12\log\Lambda\). Such a term belongs to the chosen principal-value matching convention and must not be counted twice as an extra charge.

Multiplying (28) by the complete coefficient gives

\[
 Q_j^{\rm seam}=2\pi^2C_jb_j
     =-\sigma_jb_j[2\pi i+B(z_j)].
 \tag{30}
\]

Meanwhile the positive-mass mean of the Bernoulli source in (5) is

\[
 \int_\Gamma\rho(z)
       \sum_j\sigma_jb_jJ_\delta(z-z_j)\,dz
 =\sum_j\sigma_jb_j[2\pi i+B(z_j)].
 \tag{31}
\]

Here \(h_\delta'\) is even, and the equality retains its complete convolution. The balanced mass mean of the density-derivative term is zero, because it becomes \(\int\rho'\,dz\), and the two oriented density germs agree at each removed seam collar. Equations (30)–(31) therefore cancel exactly. They are the matched version of the zero-total-force identity. Keeping only the smooth outer Bernoulli source would produce a false scalar obstruction; keeping only the microscopic contact would produce its opposite.

## Remaining matching condition

The results above establish the open-band source, a common mesoscopic overlap, the complete-source quarter singularity, the contact \(c=b\), and the balancing seam charge. They identify what the projected global forced solve must match. In the notation of the companion note, it is

\[
 B_{\rm eff}U=c_{\log}-(I+D)b,
 \qquad
 c_{\log}=(c_{\log,j})_j,
 \tag{32}
\]

where the matrix \(D\) here denotes the endpoint evaluation of the complete seam-source response, not the derivative \(D_z\). Its exact definition and the equivalent period-map equation are in [the forced-period calculation](finite-beta-forced-period-filling-current-47.md).

The scalar equation remains explicit: the balanced positive-mass mean of the outer source plus the inner charges must vanish. Equations (30)–(31) prove this statement for the source. They do not, by themselves, extend a native Green identity to the reciprocal-logarithm cusp in (14), or identify the unprojected constant of every projected outer solution. That passage needs its own domain justification; an ordinary \(W^{1,2}\) Green formula cannot simply be applied to the cusp.

No determinant assumption was used to obtain the local matching data. If the matrix has a left cokernel, its pairing with the right-hand side of (32) is the projected solvability obstruction. Neither the quarter correction nor the source's exact zero-mode cancellation proves that every such pairing vanishes. A separate actual inverse theorem may close critical-array existence; the present calculation does not supply a uniform asymptotic expansion of that array.
