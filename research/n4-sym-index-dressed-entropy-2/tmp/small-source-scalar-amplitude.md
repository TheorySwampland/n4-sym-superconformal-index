# Signed scalar amplitude in a complex boundary tube

Date: 2026-10-28. Sixth analytic batch. Status: a new complex scalar extension with an explicit first correction and a growing tube; no full scalar-phase supremum is controlled. The derivation has not been independently reviewed.

Let (D_N(x)=\prod_{j=2}^N(1-x^j)), retain (q=xuv/p), and let (|u|=|v|=|p|=t\le1/4), with all three phases unrestricted. For every compact set

\[
 K\Subset\{z:\operatorname{Re}z>0,\ |\operatorname{Im}z|<\operatorname{Re}z\},
 \qquad x_N=e^{-z/N^2},
\]

the actual complete signed index has the uniform expansion

\[
 \boxed{
 D_N(x_N)I_N(x_N,u,v,p)
 =1+\frac zN\,\mathcal H(u,v,p)+O_{K,t}(N^{-2}),}
 \tag{1}
\]
\[
 \mathcal H(u,v,p)=\sum_{m\ge1}
 \left[1-\frac{(1-u^m)(1-v^m)}
 {(1-p^m)(1-(uv/p)^m)}\right].
 \tag{2}
\]

Every physical mode and the full SU subtraction are retained. In particular, the normalized amplitude is eventually nonzero uniformly on this entire transverse phase torus.

The leading real-scalar result is inherited, not new. At (x_N\in(0,1)), the pinned [Gaussian-Fredholm bound](../../n4-sym-index-dressed-entropy/work/gaussian-fredholm.md), read at commit (\texttt{fa83ee2}), already proves convergence to one whenever (N(1-x_N)\to0), uniformly on arbitrary compact complex transverse chambers. Its proof uses the positive scalar Slater mixture and does not require (|h_m|<1). The same pinned source already records (\mathbb E_{N,x}|P_m|^2\le N). Neither fact is reproved here. The coefficient (2) also agrees with the inherited exact [scalar wall first derivative](../../n4-sym-index-dressed-entropy/work/scalar-first-jet-subtraction-51.md). The new assertions are the complex comparison below, its uniform remainder in (1), and the growing scalar-phase tube in (15).

The root repository guide, the unit entry, the current report, and the three current scalar-pressure target notes were read. No numerical exploration or new arithmetic certificate is used.

## Exact source and normalization

Write

\[
 f_m=x^m+\gamma_m,\qquad
 \gamma_m=(1-x^m)h_m(x),
 \qquad
 h_m(x)=1-\frac{(1-u^m)(1-v^m)}
 {(1-p^m)(1-(xuv/p)^m)}.
 \tag{3}
\]

Let \(\mu_{N,x}\) be the normalized complex scalar Cauchy measure on (U(N)), with vacuum one. The exact original SU normalization is

\[
 P_N(x;u,v,p):=D_N(x)I_N(x,u,v,p)
 =e^{-A(x)}\int e^{B_x(U)}\,d\mu_{N,x}(U),
\]
\[
 A(x)=\sum_{m\ge1}\frac{\gamma_m}{m},
 \qquad B_x(U)=\sum_{m\ge1}\frac{\gamma_m}{m}|P_m(U)|^2.
 \tag{4}
\]

The scalar ratio-dependent integral has the same normalized value for (U(N)) and (SU(N)), and the factor (e^{-A}) in (4) keeps the complete adjoint subtraction. No trace direction or source is removed.

For (|x|<1) and the stated transverse moduli, define

\[
 H_m(t)=\frac{4t^m+2t^{2m}}{(1-t^m)^2},\qquad
 H_t=\sum_{m\ge1}H_m(t),\qquad
 C_t=\left(\sum_{m\ge1}\sqrt{H_m(t)}\right)^2.
 \tag{5}
\]

Then (|h_m(x)|\le H_m(t)), uniformly in every transverse phase. The complete sums converge. Elementary geometric bounds give

\[
 H_t\le\frac{6t}{(1-t)^3}\le\frac{32}{9},
 \qquad
 C_t\le\frac{6t}{(1-t)^2(1-\sqrt t)^2}
 \le\frac{32}{3}
 \quad(t\le1/4).
 \tag{6}
\]

The proof below works at any fixed strict (t<1); the last constants are convenient for the present target radii.

## Direct comparison of scalar angle measures

Put (x=e^{-\delta+i\theta}), with (0<\delta\le1), and assume

\[
 \cosh\delta\cos\theta>1.
 \tag{7}
\]

Define (d>0) and (r_0\in(0,1)) by

\[
 \cosh d=\cosh\delta\cos\theta,
 \qquad r_0=e^{-d}.
\]

Then (0<d\le\delta), so (r_0\ge|x|). For a relative eigenangle \(\phi\), let (D=1-\cos\phi\ge0). The scalar pair factor satisfies the exact identity

\[
 S_x(e^{i\phi})
 =\frac{(1-e^{i\phi})(1-e^{-i\phi})}
 {(1-xe^{i\phi})(1-xe^{-i\phi})}
 =x^{-1}\frac{D}{D+\cosh(\delta-i\theta)-1}.
\]

Taking a real part only in this denominator yields

\[
 |S_x(e^{i\phi})|\le\frac{r_0}{|x|}S_{r_0}(e^{i\phi}).
 \tag{8}
\]

The normalized scalar density on the full eigenangle torus is

\[
 d\mu_{N,x}
 =Q_N(x)\prod_{i<j}S_x(e^{i(\theta_i-\theta_j)})
 \prod_i\frac{d\theta_i}{2\pi},
\]
\[
 Q_N(x)=\frac{(x;x)_N}{N!(1-x)^N}
       =\prod_{j=1}^N\frac{1+x+\cdots+x^{j-1}}{j}.
\]

The polynomials in this last product have nonnegative coefficients. Therefore
\(|Q_N(x)|\le Q_N(|x|)\le Q_N(r_0)\).
Combining this with (8) gives the useful angular-measure comparison

\[
 \boxed{
 |d\mu_{N,x}|\le\mathfrak C_N(x)\,d\mu_{N,r_0},
 \qquad
 \mathfrak C_N(x)
 \le\exp\left[\frac{N(N-1)}2(\delta-d)\right].}
 \tag{9}
\]

This compares the actual angle measures, rather than bounding the variation of their discrete occupation expansion.

Moreover,

\[
 \frac{\delta^2-d^2}{2}
 \le\cosh\delta-\cosh d
 =\cosh\delta(1-\cos\theta)
 \le\frac{\cosh\delta}{2}\theta^2.
\]

Since (\cosh\delta<2), equation (9) implies

\[
 \mathfrak C_N(x)\le\exp\left(\frac{N^2\theta^2}{\delta}\right).
 \tag{10}
\]

Condition (7) holds, for example, when (|\theta|\le\delta/2\) and (\delta\le1). It also holds uniformly for sufficiently small (\delta) when (|\theta|\le\kappa\delta), for any fixed (\kappa<1).

## Quantitative full-source amplitude

For arbitrary complex (gamma_m), the inherited positive-scalar result states that

\[
 \mathbb E_{N,r_0}
 \left(e^{\sum_m|\gamma_m||P_m|^2/m}-1\right)
 \le\frac{\eta_N}{1-\eta_N},
 \qquad
 \eta_N=N\left(\sum_m\sqrt{|\gamma_m|/m}\right)^2<1.
 \tag{11}
\]

The inequality (|1-x^m|\le m|1-x|) and (5) give

\[
 \eta_N\le NC_t|1-x|,
 \qquad |A(x)|\le H_t|1-x|.
\]

Apply (9) to (e^{B_x}-1), then use (11), and finally restore (e^{-A}). This proves the finite-rank relative bound

\[
 \boxed{
 |P_N(x;u,v,p)-1|
 \le e^{H_t|1-x|}
 \left[
 \mathfrak C_N(x)\frac{NC_t|1-x|}{1-NC_t|1-x|}
 +H_t|1-x|
 \right],}
 \tag{12}
\]

whenever (NC_t|1-x|<1) and (7) holds. This is an estimate of the actual signed amplitude, with its complete source, uniformly on the transverse phase torus.

For

\[
 x_N=\exp\left(-\frac{\tau_N}{N^2}
                     +i\frac{\sigma_N}{N^2}\right),
 \qquad \tau_N>0,
\]

one has (|1-x_N|\le\sqrt{\tau_N^2+\sigma_N^2}/N^2). Hence (12) gives

\[
 |P_N-1|
 \le
 e^{H_t\sqrt{\tau_N^2+\sigma_N^2}/N^2}
 \left[
 e^{\sigma_N^2/\tau_N}
 \frac{C_t\sqrt{\tau_N^2+\sigma_N^2}/N}
 {1-C_t\sqrt{\tau_N^2+\sigma_N^2}/N}
 +\frac{H_t\sqrt{\tau_N^2+\sigma_N^2}}{N^2}
 \right],
 \tag{13}
\]

under the displayed finite-rank conditions. For compact (z=\tau-i\sigma) in the cone of (1), this is (O(N^{-1})).

## Growing tube

Suppose (\tau_N\to\infty), (\tau_N=o(N)), and

\[
 |\sigma_N|\le\kappa\tau_N\quad\hbox{for a fixed }\kappa<1,
 \qquad
 \frac{\tau_N}{N}e^{\sigma_N^2/\tau_N}\longrightarrow0.
 \tag{14}
\]

Condition (7) holds uniformly for sufficiently large (N), and (13) proves

\[
 \boxed{
 D_N(x_N)I_N(x_N,u,v,p)\longrightarrow1
 \quad\hbox{uniformly over all transverse phases}.}
 \tag{15}
\]

For example, if (|\sigma_N|\le C\sqrt{\tau_N}), the error is (O_{t,C}(\tau_N/N)). Another example is (\tau_N=\log\log N) and (|\sigma_N|\le\kappa\tau_N): the error is

\[
 O_{t,\kappa}\left(
 \frac{\log\log N\,(\log N)^{\kappa^2}}{N}
 \right).
 \tag{16}
\]

These are actual phase-local amplitude theorems. Any separate equivalence of a full scalar supremum under a growing regulator does not turn (15) into a bound at the other scalar phases.

## Uniform first correction

Fix the compact cone (K) in (1). We first bound the exact normalized scalar moments

\[
 M_m(N,x)=\int|P_m|^2\,d\mu_{N,x}.
\]

The pinned [canonical occupation identity](../../n4-sym-index-dressed-entropy/work/finite-beta-root-resonant-occupation.md), read at commit (\texttt{fa83ee2}), gives

\[
 M_m(N,x)=
 \sum_{a=1}^{\min(m,N)}
 \frac{a\,x^{(m-a)(N-a)}
 {m-1\brack a-1}_x
 \prod_{j=N-a+1}^N(1-x^j)}{1-x^a}.
 \tag{17}
\]

No root specialization is made in this finite identity. At (x=e^{-z/N^2}), it implies

\[
 \boxed{|M_m(N,x)-N|\le C_Km\qquad(m\ge1),}
 \tag{18}
\]

uniformly for (z\in K) and sufficiently large (N). Here are complete bounds for that deduction. The (a=1) term in (17) is

\[
 x^{(m-1)(N-1)}\frac{1-x^N}{1-x};
\]

for (m\le N), its difference from (N) is at most (|z|m), using the geometric-sum formula and (|1-x^k|\le k|z|/N^2). For (a\le N), uniformly on (K),

\[
 |1-x^a|\ge\frac{|z|a}{2N^2},\qquad
 \left|\prod_{j=N-a+1}^N(1-x^j)\right|
 \le\left(\frac{|z|}{N}\right)^a,
 \qquad
 \left|{m-1\brack a-1}_x\right|
 \le\binom{m-1}{a-1}.
\]

The total of the terms (a\ge2), for (m\le N), is therefore at most

\[
 2|z|(m-1)\left(1+\frac{|z|}{N}\right)^{m-2}
 \le2|z|me^{|z|}.
\]

For (m>N), (9) and the inherited positive-scalar inequality (\mathbb E_{N,r_0}|P_m|^2\le N) give (|M_m|\le C_KN), which also proves (18). This controls the entire mode tail after multiplication by the geometric source majorant.

Next, the nonlinear exponential remainder is uniformly quadratic in (1/N). Let

\[
 V=\sum_m\frac{|\gamma_m|}{m}|P_m|^2\ge0.
\]

For (\eta_N\le1/2), set (\lambda=(2\eta_N)^{-1}\ge1). The nonnegative Taylor series and (11), applied at scaled coupling \(\lambda\), imply

\[
 \mathbb E_{N,r_0}(e^V-1-V)
 \le\lambda^{-2}\mathbb E_{N,r_0}(e^{\lambda V}-1)
 \le4\eta_N^2.
 \tag{19}
\]

The complex measure comparison consequently gives

\[
 \int e^{B_x}\,d\mu_{N,x}
 =1+\sum_m\frac{\gamma_m}{m}M_m(N,x)
 +O_K(\eta_N^2).
 \tag{20}
\]

The physical source has the uniformly summable expansion

\[
 \frac{\gamma_m}{m}
 =\frac z{N^2}h_m(1)
 +O_K\left(\frac{mJ_m(t)}{N^4}\right),
 \qquad \sum_m mJ_m(t)<\infty.
 \tag{21}
\]

For completeness, (|1-e^{-zm/N^2}-zm/N^2|\le |z|^2m^2/(2N^4)), while differentiating only the physical dependent (q^m=x^m(uv/p)^m) yields

\[
 |h_m(x)-h_m(1)|
 \le\frac{m|z|}{N^2}
 \frac{t^m(1+t^m)^2}{(1-t^m)^3}.
\]

Thus (J_m) may be taken to be a fixed constant times the sum of (H_m) and the last geometric quotient. Equations (18), (20), and (21) show

\[
 \sum_m\frac{\gamma_m}{m}(M_m-1)
 =\frac zN\sum_m h_m(1)+O_{K,t}(N^{-2}).
\]

Since (A(x)=O(N^{-2})) and (\eta_N=O(N^{-1})), multiplying (20) by the exact (e^{-A(x)}) proves (1). This is a uniform analytic Taylor remainder along the complex rank-dependent approach. The exact first wall derivative alone did not supply that remainder.

## Scope for scalar pressure

Equations (1) and (15) evaluate the actual signed normalized amplitude, give uniform eventual nonvanishing, and retain the physical (q=xuv/p). They apply on the full transverse phase torus at the target radii (2/9) and (1/4), including points where the absolute Hall–Littlewood activity exceeds one. They require no positive interpretation of that residual activity.

The scalar normalization has subquadratic logarithm in these regimes, so the original index has zero quadratic logarithmic rate there. The new phase tube still shrinks to the unit scalar point. Condition (7) requires its phase to be comparable to or smaller than the radial clearance; this argument does not reach a scalar phase of order (1/N) when (\tau_N=o(N)), and does not control any fixed nonzero scalar phase.

Consequently no complete supremum bound or counterexample follows from this result alone. The current gravitational-pressure tolerance requires uniform control over the remaining scalar phases as well. No coefficient lower rate or original coefficient-window equality is inferred from this boundary amplitude.
