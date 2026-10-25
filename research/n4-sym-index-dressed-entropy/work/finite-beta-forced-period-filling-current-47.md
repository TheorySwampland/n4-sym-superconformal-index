# Forced filling period and physical lift current

Date: 2026-10-25. Batch 47. The first correction to a pure-band quantile array contains two distinct sources: the derivative of \(\log\rho\) on each open band and a Bernoulli term recording the actual integer band counts. Their matched endpoint condition gives an explicit forced equation for the complete complex filling-period matrix. Separately, the positive-contact action has an exact band chemical-potential jump. That jump is the continuum limit of the complete single-particle lift multiplier, including its discrete phase.

These results retain the original regulator and every source mode. They identify the filling data and transport current needed beyond the fixed-window construction. They do not compute an original-cycle coefficient or assert a uniform global \(N^{-1}\) expansion of a corrected critical array.

## Actual grid and complete force source

Fix a sufficiently large stage \(M\), then let \(N\to\infty\). Use the [complete positive contour](finite-beta-pure-band-positive-contour-45.md) and the [phase-selected global grid](finite-beta-pure-band-quantile-residual-46.md), all at \(\delta_N=\beta/N^2\). Write \(z(t)\) for its folded mass coordinate, \(r(t)=z(t)-q(t)\) for its physical lift, and \(T_j,z_j\) for the true seam masses and positions. The color jump is \(\sigma_j=\pm1\), and there is no seam at the protected wrap.

The grid is \(t_i=(i+\alpha_N)/N\). Its compact seam phases and Bernoulli coefficients are

\[
 N(t_i-T_j)\in\mathbb Z+\nu_j,
 \qquad c_M\le\nu_j\le1-c_M,
 \qquad b_j=\frac12-\nu_j
 =B_1(\{NT_j-\alpha_N\}).
 \tag{1}
\]

Let \(m_j\) be the mass of the cyclic band from seam \(j\) to seam \(j+1\), and let \(n_j\) be its particle count. Exact interval counting gives

\[
 \boxed{n_j-Nm_j=b_j-b_{j+1}.}
 \tag{2}
\]

All indices are cyclic. The first and last outer pieces form one band through the regular wrap.

Use the force normalization \(f_N=2\pi e_N\), where

\[
 e_{N,i}=\frac1N\sum_{k\ne i}
 \left[\cot\pi(r_i-r_k)+i(r_i-r_k)
 +\frac{h_\delta(r_i-r_k)+(r_i-r_k)h_\delta'(r_i-r_k)
                  +v_\delta'(r_i-r_k)}{2\pi}\right].
 \tag{3}
\]

On each compact subset of an open band, the raw quantile force has the complete first-order expansion

\[
 \boxed{
 N f_N(z)=D_z\log\rho(z)
       +2\pi i\sum_j\sigma_jb_j
       +\sum_j\sigma_jb_jh_\delta'(z-z_j)+o_M(1).
 }
 \tag{4}
\]

The coefficients in (4) use the same regulator and continuum contour as the array; no phase subsequence is selected.

To derive the cotangent term, subtract the exact parameter cotangent as in the quantile note. For the normalization \(2\pi\cot\pi u\), its removable self value is
\(z''(t)/z'(t)^2=-\rho'(z)/\rho(z)\).
The parameter cotangent sum vanishes. The smooth remaining quadrature is \(o(N^{-1})\) at a compact target, whereas exclusion of its self value contributes \(+\rho'/[N\rho]\). The logarithmic source seams have matching continuous folded values and integrable second derivatives, which justify this sharper compact-target quadrature estimate.

For the regular force, the folded periodic moments have no order-\(N^{-1}\) jump. The physical lift does:

\[
 \mu_N[r]-\mu[r]=-\frac1N\sum_j\sigma_jb_j+o(N^{-1}),
 \qquad
 (r\mu_N)-(r\mu)
 =-\frac1N\sum_j\sigma_jb_j\delta_{z_j}+o(N^{-1})
 \tag{5}
\]

when tested against the analytic periodic source kernels. Substitution in the exact affine source formula gives the last two terms of (4), including their signs. Common trace centering changes no pair force. The [matched seam calculation](finite-beta-log-seam-matched-filling-47.md) treats the region where (4) is not uniform.

## The logarithmic particular flux

Use the native notation of [the period-kernel reduction](finite-beta-pure-contour-period-kernel-46.md):

\[
 \mathcal T=-2\pi D_z\mathsf H,
 \qquad
 \mathcal V=\frac1{2\pi}\mathsf H\mathcal P,
 \qquad
 \mathcal R=(I+\mathcal V P_0\mathcal E)^{-1},
 \tag{6}
\]

\[
 \mathcal E q=-(2h_\delta'+v_\delta'')*q
             -d\,h_\delta''*q+h_\delta''*(dq),
 \qquad d=z-q_{mathrm{color}}.
 \tag{7}
\]

Here \(\mathsf H\) is the native cotangent Cauchy operator, \(\mathcal P\) is its mean-zero primitive, and \(P_0\) removes the contour mean. The resolvent in (6) retains every source mode.

Choose the logarithm of the nonvanishing density by its physical continuation. Its argument is continued around the essential positive contour with zero winding, as in the nonvanishing inverse-lens deformation to the real reference density. Additive constants in this logarithm are immaterial below. It has only integrable \(\log\log\) divergences at the true seams. Set

\[
 \boxed{
 q_{\log}=-\mathcal R\mathcal V P_0D_z\log\rho
          =-\frac1{2\pi}\mathcal R\mathsf H\log\rho,
 \qquad c_{\log,j}=\lim_{z\to z_j}q_{\log}(z).
 }
 \tag{8}
\]

The derivative source in (8) is understood distributionally with matched two-sided endpoint cutoffs. Its primitive is an ordinary native \(L^2\) function. The common two-sided density germs make the local Hilbert singularity odd and vanishing, so the endpoint limit in (8) exists. The analytic-source correction \((\mathcal R-I)\mathsf H\log\rho\) changes a continuous finite part. In particular the leading local cusp of (8) is the one found in the matched seam note; dividing it by \(\rho\) reproduces the universal quarter coefficient of batch 46.

This extends the regular-forcing construction to the specific logarithmic source. It does not apply the old \(W^{1,2}\) endpoint Green formula blindly to a \(1/\log\) cusp.

## Forced finite matrix in actual filling variables

Let \(C_j\) be the logarithmic density coefficient and \(\ell_j\) the native mean-zero seam logarithm. Define

\[
 q_0[U]=\sum_j C_jU_j\ell_j,
 \qquad
 (\mathcal H_{\rm seam}b)(z)=\sum_j\sigma_jb_jh_\delta'(z-z_j),
 \qquad D=\operatorname{ev}\mathcal R\mathcal V\mathcal H_{\rm seam}.
 \tag{9}
\]

The vector \(U\) is the coefficient of an outer endpoint displacement \(U/N\). It is distinct from the smaller inner translation needed to match a given grid phase. For the scaled flux \(q=N\rho u\), the projected first-order equation from (4) has the explicit general solution

\[
 q=\mathcal Rq_0[U]+q_{\log}
             -\mathcal R\mathcal V\mathcal H_{\rm seam}b.
 \tag{10}
\]

The matched phase calculation fixes its finite parts to the actual counting data:

\[
 \operatorname{FP}_{z_j}(q-U_j\rho)=b_j.
 \tag{11}
\]

For example, the phase displacement resums locally as
\(u_{\rm ph}=b_j/(N\rho)-b_j\kappa_{j,N}\),
where \(\kappa_{j,N}\sim-[NC_j\log N]^{-1}\). Its inner endpoint translation is \(-b_j\kappa_{j,N}\); after removing that translation its scaled flux has finite part exactly \(b_j\). Equation (2) independently fixes the same differences of finite parts. Thus replacing (11) by zero would discard the actual integer filling mismatch.

Using the complete matrix \(B_{\rm eff}\) from the period-kernel note, (10)–(11) give

\[
 \boxed{B_{\rm eff}U=c_{\log}-(I+D)b.}
 \tag{12}
\]

This is a forced equation for the actual physical matrix, with no deleted source or bare replacement. Write

\[
 Qc=(c_1-c_2,\ldots,c_{J-1}-c_J,-\sum_j\sigma_jc_j),
 \qquad
 \Psi(Z)=(m_1,\ldots,m_{J-1},\mu),
 \tag{13}
\]

where \(\mu=\int d\rho\,dz\). The exact factorization
\(B_{\rm eff}=-(I+D)Q^{-1}D\Psi\)
then turns (12) into

\[
 \boxed{
 D\Psi(Z)U=Q(b-\eta),
 \qquad \eta=(I+D)^{-1}c_{\log}.
 }
 \tag{14}
\]

The vector \(Qb\) is the integer-count and trace forcing. The vector \(Q\eta\) is the period correction generated by the logarithmic particular flux. These terms are distinct, even though both occur at order \(N^{-1}\).

Without assuming a nonsingular period differential, the finite-dimensional solvability condition is exact:

\[
 \lambda^TQ(b-\eta)=0
 \quad\text{for every }\lambda^TD\Psi(Z)=0.
 \tag{15}
\]

If the complete period differential is nonsingular, (14) uniquely fixes the outer endpoint vector. The scalar mean equation is retained separately: the Bernoulli body source has weighted mean
\(\sum_j\sigma_jb_j[2\pi i+(h_\delta'*\rho)(z_j)]\),
and the matched microscopic charge supplies its opposite. The logarithmic derivative has zero balanced finite-part mean, \(\operatorname{FP}\int\rho D\log\rho\,dz=0\). This is the scalar source compatibility, not an invitation to discard the constant force equation.

Equations (8)–(15) solve the matched projected outer problem and identify its actual filling obstruction. Proving that the complete Newton-corrected array has this expansion uniformly across every intermediate scale requires an additional remainder estimate; that assertion is not made here.

## Exact band chemical potential

There is a separate exact connection to the action and its physical transport. Work first on the real reference circle, with the positive-contact sheet of [the complete action calculation](finite-beta-positive-band-action-limit-46.md). Put

\[
 f_0=(1-q)\rho,\qquad f_1=q\rho,
 \qquad F(x)=\int_0^x\rho(s)ds,
 \qquad m_0=\int_0^1f_0(s)ds,
 \tag{16}
\]

and \(L(x)=\log|2\sin\pi x|\). At trace zero, choose the two chemical potentials

\[
 \begin{aligned}
 \mathcal U_0(x)&=i\pi x^2+2L*\rho(x)
       -2\pi i\int_0^x f_1(s)ds+\mathcal A_0(x),\\
 \mathcal U_1(x)&=i\pi(x-1)^2+2L*\rho(x)
       -2\pi i\int_x^1 f_0(s)ds+\mathcal A_1(x),
 \end{aligned}
 \tag{17}
\]

where the complete source potential is

\[
 \mathcal A_q(z)=\int\bigl[(z-q-d(w))h_\delta(z-w)
                               +v_\delta(z-w)\bigr]\rho(w)dw.
 \tag{18}
\]

The periodic source is unchanged by the target lift, whereas the affine source changes by \(-h_\delta*\rho\). Subtracting (17) therefore gives

\[
 \boxed{
 \mathcal U_1(z)-\mathcal U_0(z)
 =2\pi i[F(z)-z+\tfrac12-m_0]-(h_\delta*\rho)(z).
 }
 \tag{19}
\]

The Volterra contact terms in (17) fix the sign and the cumulative mass in (19). Using only the principal periodic sine logarithm would lose that term.

Reflection gives \(m_0=1/2\) for the present family. Continue (17)–(19) along the same contour deformation and contact sheet as the action. On its actual band, \(D_z\mathcal U_q\) equals the complete individual-color force and is zero. Thus each cyclic band has a constant chemical potential \(\Lambda_j\). At seam \(j\), \(F(z_j)=T_j\), and

\[
 \boxed{
 J_j:=2\pi i(T_j-z_j)-(h_\delta*\rho)(z_j),
 \qquad \Lambda_j-\Lambda_{j-1}=\sigma_jJ_j.
 }
 \tag{20}
\]

The outer band joins through the regular wrap with the same potential, so \(\sum_j\sigma_jJ_j=0\). Equality of all band potentials is the stronger condition \(J_j=0\) for every seam. It is not implied by vanishing force on each open band or by real positive fillings. In the bare problem it would require \(T_j=z_j\), hence real seam positions; the imaginary interface construction does not supply this condition.

For any variation within the stationary continuum family, with total mass and trace fixed, the action differential is

\[
 \boxed{
 d\mathcal E_\delta=\sum_j\Lambda_j\,dm_j
                  =\sum_j\sigma_jJ_jc_j,
 \qquad dm_j=c_j-c_{j+1}.
 }
 \tag{21}
\]

To justify the endpoint calculation, truncate the logarithmic tips, use the first variation of the exact symmetric pair action, and then remove the truncation. The band potential has a finite endpoint limit and is constant on each open band. The two divergent density endpoint terms cancel in the same finite parts that define \(c_j\); their remaining combination is precisely the variation of the band mass. Equation (21) is therefore a filling differential of the complete action, not a bare electrostatic analogy.

## Flattening of the band potential

The band constants become equal in the triangular limit, in the stronger normalization

\[
 \boxed{\max_j|\Lambda_j|\longrightarrow0\qquad(M\to\infty),}
 \tag{22}
\]

uniformly in the original regulator interval. On the real reference circle, the action note proves bounded weak \(L^2\) limits
\(\rho\rightharpoonup1\), \(f_0\rightharpoonup1-x\), and \(f_1\rightharpoonup x\).
The Volterra map is compact from \(L^2\) to continuous functions, so its two terms in (17) converge uniformly to \(-i\pi x^2\) and \(-i\pi(1-x)^2\), respectively. They cancel the corresponding Gaussians. The periodic logarithm has Fourier coefficients of order \(1/|n|\), so convolution maps bounded \(L^2\) sets into bounded \(H^1\) sets and is compact into continuous functions. Its value tends uniformly to zero. Every complete analytic source mode tends to zero, and the exponential majorant permits uniform summation.

Moving to the small-slope interface graph changes these potentials by \(o_M(1)\), using the same continued logarithm ratio and pulled-back density bound as the action theorem. Moving a reference band to its positive arc preserves its constant potential on the selected branch. This proves (22), and therefore also \(\max_j|J_j|\to0\).

The result is compatible with a common limiting action. It does not control the signed sum over different fillings or the intersection number of a local saddle cycle.

## Exact centered lift multiplier

The physical meaning of (20) can be checked without a continuum approximation. Let \(\omega_N\) be the complete finite-rank density on the trace section, and lower particle \(i\) by one integer modular lift while keeping the trace fixed:

\[
 T_i^-r=r-e_i+\frac1N\mathbf1.
 \tag{23}
\]

Only its \(N-1\) pair differences change, each by \(-1\). The [exact affine pair transport](finite-beta-affine-pair-normal-form.md) gives

\[
 \boxed{
 (T_i^-)^*\omega_N
 =D_i^-\omega_N,
 \qquad
 D_i^-=(-1)^{N-1}
 \exp\left\{-N\left[2\pi i(r_i-\overline r)
                         +(h_\delta*\mu_N)(z_i)\right]\right\}.
 }
 \tag{24}
\]

The formula is invariant under common translation; \(\overline r=0\) on the trace section. Raising the particle by one gives the inverse exponential with the same sign \((-1)^{N-1}\). No complete source term has been dropped.

For an uncentered raw quantile \(r_i=z(t_i)-q_i\) with \(F(z(t_i))=t_i\), define the continuum lift jump

\[
 J(z)=2\pi i[F(z)-z]-(h_\delta*\rho)(z).
 \tag{25}
\]

Because \(Nq_i\) is an integer, comparison with (24) is the exact relation

\[
 \boxed{
 D_i^-e^{-NJ(z_i)}
 =(-1)^{N-1}e^{-2\pi i\alpha_N+2\pi iN\overline r}
   \exp\{-N[h_\delta*(\mu_N-\mu)](z_i)\}.
 }
 \tag{26}
\]

The folded analytic quadrature in the last factor is \(o(N^{-1})\), uniformly in the target, so that factor tends to one at fixed stage. Thus the continuum chemical-potential jump gives the exponential transport weight, while the common grid and trace phase remains explicit. This phase is not determined by a statement about the limiting real action.

Equation (24) transforms a current as well as its density: the physical holonomy test and its trace projection also change. The exact transformed center-neutral currents are given in [the closed-cycle Ward calculation](finite-beta-closed-cycle-seam-ward-47.md). An integer modular lift is not a period of the physical torus. Consequently (24)–(26) do not identify the transported chain with the original compact cycle. Any such identification must include the actual side current, all crossed divisor terms, and the transformed physical observable.

The completed connection is therefore explicit: actual integer counts force (14), the continuum filling work is (21), and the finite-rank transport weight is (24). These are data for the global cycle problem, with their phases and endpoint terms retained. They do not replace that problem by local saddle inclusion.

The separate [consecutive-grid critical-array theorem](finite-beta-consecutive-grid-critical-array-47.md) now closes the complete period condition on that newly constructed pure-band family and supplies nondegenerate critical arrays with normalized action tending to \(S_0\). The present formulas apply with that family's actual seams and periods. This existence result does not by itself prove the uniform first-order expansion discussed above, and it does not identify an original-cycle coefficient. The remaining cycle question must use the physical neutral current and its actual complementary chain.
