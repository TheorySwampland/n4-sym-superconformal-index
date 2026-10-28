# Biorthogonal control of the complete complex scalar trace

Date: 2026-10-28. Status: new analytic upper bound and coefficient-sector reduction; the universal entropy proposition remains unresolved. The derivations await independent review.

The complete signed index now has two positive-space representations at generic complex scalar values, without requiring the original Hall–Littlewood rank operator and substitution operator to share a normal metric. They give actual bounds on the original index, including every source mode and the \(SU(N)\) singlet subtraction.

The strongest fixed-region result controls a tube containing the entire scalar phase circle and an unrestricted common electric/angular phase. At \(\alpha_*=(5,3,3,0)\), a concrete tube contributes coefficient upper rate

\[
 E_*^{\mathrm{tube}}
 =6\log2+\frac{38025}{200704}
 <\frac{\pi\sqrt{15}}2.
 \tag{1}
\]

Thus deciding the proposed equality at this benchmark is equivalent to deciding it for the complementary signed Cauchy integral. A second representation proves zero added-one pressure, and exponentially negative extensive-source pressure, on an explicit fixed scalar phase set of positive measure with independent complex transverse perturbations.

This note combines the constructions in [biorthogonal-fock.md](biorthogonal-fock.md) and [biorthogonal-projection.md](biorthogonal-projection.md), and derives the explicit benchmark and local-rate consequences. It does not modify the preceding proof or replace the original observable by an unsigned count.

## Complete trace

Use \(n=N^2\), the original independent variables \((x,u,v,p)\), \(q=xuv/p\), and

\[
 f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
                    {(1-p^m)(1-q^m)}.
\]

Write \(Z_N[f]\) for the normalized \(U(N)\) integral without singlet subtraction. The exact specified index is

\[
 I_N=e^{-\sum_m f_m/m}Z_N[f].
 \tag{2}
\]

On ordinary Hall Fock space, let \(\Pi_N\) be the orthogonal projection onto Schur partitions of length at most \(N\). In the orthonormal power-sum basis \(e_\nu=p_\nu/\sqrt{z_\nu}\), put

\[
 S_fe_\nu=|f_\nu|^{1/2}e_\nu,\qquad
 U_fe_\nu=\operatorname{phase}(f_\nu)e_\nu,\qquad
 f_\nu=\prod_m f_m^{\nu_m}.
\]

The diagonal phase can be set to one at a zero eigenvalue. Although \(S_f\) need not be bounded, the operator \(V_{N,f}=\Pi_NS_f\), initially defined on finite vectors, extends to a Hilbert–Schmidt operator. Indeed,

\[
 \sum_\nu\|V_{N,f}e_\nu\|^2
 =\sum_\nu\frac{|f_\nu|}{z_\nu}
                  \int_{U(N)}|p_\nu(U)|^2dU
 =Z_N[|f|]<\infty.
\]

The finiteness follows directly at a strict fugacity point from
\(Z_N[|f|]\le\exp[n\sum_m|f_m|/m]\). Consequently \(K_{N,f}=V_{N,f}^*V_{N,f}\) is a positive trace-class operator and

\[
 \boxed{
 Z_N[f]=\operatorname{Tr}(K_{N,f}U_f),\qquad
 \operatorname{Tr}K_{N,f}=Z_N[|f|].}
 \tag{3}
\]

This is an exact convergent realization of the complete trace. The scalar phases reside in a unitary paired with the positive operator; the finite-rank projection remains inside that operator. The positive trace provides an upper bound only. Neither deleting \(U_f\) nor replacing singlet projection by a diagonal gauge replica is claimed to preserve an exponential rate.

The earlier Hall–Littlewood trace has the same assembled value:

\[
 \operatorname{Tr}(C_N(x)T_h)
 =(x;x)_N\operatorname{Tr}(K_{N,f}U_f),
 \qquad h_m=\frac{f_m-x^m}{1-x^m}.
 \tag{4}
\]

Thus (3) resolves a representation problem at nonreal \(x\); it does not contradict the degree-two simultaneous-normality obstruction in [nonreal-trace.md](nonreal-trace.md).

## Scalar phase tube

For fixed transverse variables, the physical letter is a Möbius map of its scalar argument:

\[
 f_m=F_m(x^m),\qquad
 F_m(z)=1-A_m\frac{1-z}{1-B_mz},
\]
\[
 A_m=\frac{(1-u^m)(1-v^m)}{1-p^m},
 \qquad B_m=(uv/p)^m.
\]

Its image of the unit disk has center and radius

\[
 C_m=1-\frac{A_m(1-\overline{B_m})}{1-|B_m|^2},
 \qquad R_m=|1-C_m|.
\]

Define the nonnegative complete mode defect

\[
 \Delta_m=|C_m|+|1-C_m|-1,\qquad
 \mathcal E=\sum_{m\ge1}\frac{\Delta_m}{m}.
 \tag{5}
\]

The [complete Möbius comparison](biorthogonal-fock.md) evaluates the positive trace in (3), retaining an exact positive-real scalar reference. It proves

\[
 |I_N|\le \frac{C(u,v,p)}{(r;r)_N}\exp(n\mathcal E),
 \qquad r=|x|,
 \tag{6}
\]

with an explicitly finite prefactor throughout each stated compact transverse domain. At \(r_N=e^{-\tau/n}\), the scalar factor has logarithm \(O_\tau(N\log(N+1))\). The entire scalar phase circle is included.

Near the Schur submanifold

\[
 u=p=s,\qquad |s|=t,\qquad v=t,\qquad 0<t<1,
\]

the centers in (5) equal \(2t^m/(1+t^m)\in(0,1)\). The inequality

\[
 |c+z|+|1-c-z|-1
 \le \frac{|z|^2}{2c(1-c)}
 \qquad(0<c<1)
\]

cancels the linear perturbation. The complete source estimate in the linked proof gives, for \(t<T<\sqrt t\),

\[
 |u-s|,\ |p-s|,\ |v-t|\le\eta
 \quad\Longrightarrow\quad
 \mathcal E\le \eta^2\mathcal B_{t,T},
 \tag{7}
\]

on its explicit uniform neighborhood. No transverse relation \(u=p\) is imposed on the perturbed point.

On the original physical coefficient torus
\(|u|=|v|=|p|=t\), define

\[
 \mathcal T_\delta=
 \left\{|\arg v|_{\mathbb T}\le\delta,\quad
        |\arg u-\arg p|_{\mathbb T}\le\delta\right\}.
 \tag{8}
\]

Both \(\arg x\) and the common \(\arg p\) are unrestricted. Taking \(s=p\) in (7) gives \(\eta=t\delta\). This region has fixed positive four-dimensional angular measure; it is not a shrinking root neighborhood.

A concrete admissible choice is

\[
 t=\frac12,\qquad T=\frac35,\qquad
 \delta=\frac1{1000}.
 \tag{9}
\]

The exact constants of the linked proof simplify to

\[
 \eta_0=\frac2{625},\qquad
 \mathcal B_{1/2,3/5}=\frac{594140625}{784},\qquad
 t^2\delta^2\mathcal B_{1/2,3/5}
 =\frac{38025}{200704}<\frac15.
 \tag{10}
\]

The required \(t\delta\le\eta_0\) holds. These are finite rational simplifications, not a numerical search or pressure optimization.

The same complete bound holds uniformly for the normalized inserted head

\[
 J_{N,M,\lambda}
 =e^{-\sum_m f_m^{<M}/m}
 \int_{U(N)}
 e^{\sum_m f_m^{<M}|p_m(U)|^2/m}
 \prod_m\left(\frac{|p_m(U)|^2-1}{N^2-1}\right)^{\nu_m}dU,
\]

where \(f_m^{<M}=x^m+\mathbf1_{m<M}g_m\). The insertion has modulus at most one, and the omitted regular modes leave the exact scalar tail. Thus there is no factorial or degree loss in \(M\) or \(\lambda\). This supplies a usable upper bound for the full inserted family in [signed-remainder.md](signed-remainder.md) on the tube; it does not replace that assembly by its bare head.

## Generic scalar phase

The other construction uses a finite-mode covariance change rather than the positive estimator in (3). With \(a_m=\operatorname{Re}x^m\), its positive Fock covariance is \(m/(1-a_m)\). The [covariance-change theorem](biorthogonal-projection.md) gives the finite-head norm cost

\[
 C_M(r,a)=\prod_{m\le M}
 \max\left\{1,\frac{2(1-r^m)}{1-a_m}\right\}\le2^M.
 \tag{11}
\]

Its proof starts from the exact finite-rank scalar probability measure, applies normalized coherent states, and uses a Gaussian kernel Schur test. It avoids a dimension-independent claim about the Fock embedding.

The actual normalized index has the form

\[
 P_N(w)=e^{-wG_{\le M}}
       \operatorname{Tr}\bigl(A_{N,M}(x,w)\Gamma_b\bigr),
 \qquad
 b_m=\frac{wg_m}{1-\operatorname{Re}x^m}.
 \tag{12}
\]

Here \(A_{N,M}\) is a bounded, generally nonnormal complex operator containing the entire scalar source and all regular modes above \(M\), including their singlet subtraction. The operator \(\Gamma_b\) is diagonal and trace class when \(|b_m|<1\). Its norm is \(\prod_{m\le M}(1-|b_m|)^{-1}\). The bound for \(A_{N,M}\) contains (11) and the exact full-tail allowance; no source mode is discarded from (12).

An explicit fixed scalar set is

\[
 \mathcal D_{\mathrm{ph}}=
 \left\{\theta\in[2\pi/3,4\pi/3]:
  |\sin(m\theta/2)|\ge\frac1{100m^2}
  \text{ for all }m\ge1\right\}.
 \tag{13}
\]

It has positive measure:

\[
 |\mathcal D_{\mathrm{ph}}|
 \ge\frac{2\pi}{3}-\frac{2\pi}{100}\zeta(2)>0.
\]

It is not claimed to contain an interval. Independently vary the complex transverse parameters in

\[
 |u-\tfrac12|,\ |v-\tfrac12|,\ |p-\tfrac12|<10^{-9}.
 \tag{14}
\]

The linked proof establishes, uniformly in this whole set and all \(0<|x|<1\),

\[
 \frac{|g_m|}{1-\operatorname{Re}x^m}\le\frac{33}{40},
 \qquad w_0=\frac98,\qquad
 \frac{w_0|g_m|}{1-\operatorname{Re}x^m}\le\frac{297}{320}<1.
 \tag{15}
\]

The ratios have a uniform summable majorant. With \(r_N=e^{-\tau/n}\) and \(M_N=O(\log N)\), the arithmetic phase separation makes every factor in (11) equal to one for all sufficiently large ranks. The complete regular tail in (12) then has an \(o(1)\) logarithmic allowance. Therefore

\[
 \boxed{
 \sup_{\substack{\theta\in\mathcal D_{\mathrm{ph}}\\(u,v,p)\ \mathrm{in}\ (14)}}
 \frac1n\log(1+|I_N(r_Ne^{i\theta},u,v,p)|)\longrightarrow0,}
 \tag{16}
\]
\[
 \boxed{
 \limsup_N\frac1n\log
 \sup_{\substack{\theta\in\mathcal D_{\mathrm{ph}}\\(u,v,p)\ \mathrm{in}\ (14)}}
 |I_N^{\ge\lceil\varepsilon n\rceil}|
 \le-\varepsilon\log(9/8).}
 \tag{17}
\]

The raw full-index upper rate is at most zero; neighboring zeros remain possible. The source marker in (17) is the same non-Adams insertion marker used in the original exact reduction. This result controls a set of positive scalar measure at fixed rank-independent phases, beyond the shrinking arcs proved previously.

## Original coefficient comparison

Let \(d_N^{\mathrm{tube}}(a)\) be the original four-variable Cauchy integral restricted to (8), after completing the gauge integral. Let
\(d_N^{\mathrm{comp}}(a)=c_N(a)-d_N^{\mathrm{tube}}(a)\). These are complex restricted arrays, not separate physical indices.

Write

\[
 H_\alpha=\alpha_2+\alpha_3+\alpha_4,\qquad \beta=-\log t.
\]

The scalar inverse monomial factor \(r_N^{-a_1}\) has bounded logarithmic cost on a quadratic charge window, while the transverse factor is \(e^{\beta(a_2+a_3+a_4)}\). The number of window lattice points is polynomial. Equations (6)–(8) therefore give

\[
 \lim_{\epsilon\downarrow0}\limsup_N
 \frac1n\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
                         |d_N^{\mathrm{tube}}(a)|\right)
 \le E_{\mathrm{tube}}(\alpha),
\]
\[
 E_{\mathrm{tube}}(\alpha)
 =\max\{0,\beta H_\alpha+t^2\delta^2\mathcal B_{t,T}\}.
 \tag{18}
\]

For the explicit benchmark choice (9), this is (1). The strict comparison follows without an entropy computation:

\[
 6\log2+\frac{38025}{200704}
 <\frac{21}{5}+\frac15=\frac{22}{5}
 <\frac92<\frac{\pi\sqrt{15}}2.
 \tag{19}
\]

The gravitational value is the inherited exact plateau specified in the current report.

Let \(s_\pm^{\mathrm{comp}}\) denote the original lower and upper local rates for the complementary array. The precise unconditional consequence is

\[
 \boxed{
 \max\{E_{\mathrm{tube}}(\alpha),s_\pm(\alpha)\}
 =\max\{E_{\mathrm{tube}}(\alpha),
                     s_\pm^{\mathrm{comp}}(\alpha)\}.}
 \tag{20}
\]

To prove this, fix a window and an error allowance. Eventually its restricted error sum is at most \(\exp[n(E_{\mathrm{tube}}+\text{allowance})]\). The triangle inequalities in both directions show that the two added-one sums, each clipped below this error scale, differ in logarithm by at most \(O(1)\). Take the appropriate rank limit, shrink the window, then send the allowance to zero.

In particular, for any proposed \(S>E_{\mathrm{tube}}(\alpha)\), the two original rates both equal \(S\) if and only if the two complementary rates do. This decision equivalence needs no pre-existing signed lower bound. It does not assert that rates below the error threshold are preserved.

The positive-measure region (13) times a sufficiently small transverse phase box from (14) has the sharper error bound
\(\max\{0,H_\alpha\log2\}\), by (16). At the benchmark it is strictly below gravity as well. With the explicit widths above, this region lies within the larger Schur tube; its extra content is the zero full-index pressure and the negative extensive-source estimate (17), rather than an additional disjoint phase exclusion.

## Gaussian consequence

For the four-charge Gaussian norm of the restricted array, completing the square in the same Cauchy weight gives

\[
 \limsup_N\frac1n
 \log\|d_N^{\mathrm{tube}}\|_{\kappa,\alpha}
 \le t^2\delta^2\mathcal B_{t,T}
       +\beta H_\alpha+\frac{3\beta^2}{4\kappa}.
 \tag{21}
\]

The Gaussian lattice sum is polynomial in rank. At the benchmark, sufficiently large fixed \(\kappa\) leaves the bound below the proposed entropy, in the exact localized norm of [four-charge-localization.md](four-charge-localization.md). The positive-measure region has the same formula with the first term removed.

These estimates apply to the exact four-charge object. They do not identify a positive gauge trace, a single Fock occupation, or an isolated macroscopic rank layer with a coefficient lower bound.

## Boundary

The new constructions provide actual bounded or trace-class representations at generic nonreal scalar values, an all-scalar Schur tube with a quantitative coefficient-sector gap, and a fixed positive-measure phase set with negative extensive-source pressure. They keep the full finite-rank projection, all physical modes, and the original singlet factor.

The remaining complementary phases still require a sharp upper or lower rate. In particular, the source-weighted unitary in (3) can cancel, and the finite-head ratios in (15) need not remain below one on that complementary region. No full benchmark bound, coefficient lower bound, or universal dressed-entropy equality is established.

The new operator constructions were developed in parallel and synthesized here. The only arithmetic check was the finite rational simplification in (10); no numerical optimization or independent review was performed.
