# Full-cycle obstacle at the small-charge supporting phase

Date: 2026-10-28. Ninth analytic batch. Status: exact original-cycle and auxiliary-divisor bounds, plus a completely solvable rational Bethe reference. No positive or zero pressure theorem for the original signed index is established. The derivations await independent review.

The unit entry, current report, and [scalar-pressure tolerance](../work/scalar-pressure-tolerance.md) were read in full. The calculations below concern the precise candidate phase assigned to this route, with an arbitrary inward scalar radius tending to one. They do not replace the full signed index by the basic residue.

Two concrete obstructions survive at this phase. The total variation on the original gauge cycle has quadratic rate greater than $29/400$, well above the approximately $0.027$ gravitational allowance. Moreover, the apparently small second modular flavor produces a double Bethe-operator pole that approaches the original unitary cycle, while the full gamma kernel remains finite and nonzero. Thus neither a positive absolute-value estimate nor a uniform small-modular-flavor perturbation on the original cycle closes the signed problem.

There is an exact useful reference: after retaining the larger modular flavor and removing the other two, every noncoincident rational Bethe solution is the uniform grid, at every rank, with a uniform normal Jacobian bound. The original-cycle pole calculation explains precisely why that complete rational classification is not yet a classification or pressure estimate for the full index.

## Candidate and full source

Put

\[
t=\frac14,\quad \beta=\log4,\quad r=e^{-\delta},\quad
x=r\omega,\quad \omega=e^{2\pi i/18},
\]
\[
u=v=t e^{2\pi i19/72},\qquad
p=q=t\sqrt r\,e^{-2\pi i5/24},\qquad \delta>0.
\tag{1}
\]

The exact balance is $xuv=pq$. Every physical fugacity is in the strict defining chamber. The discussion allows any sequence $\delta_N\downarrow0$, including $1/\log(N+e)$.

Retain

\[
f_m=1-\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2}
=x^m+g_m,
\qquad
h_m=1-\frac{(1-u^m)^2}{(1-p^m)^2},\quad
g_m=(1-x^m)h_m.
\tag{2}
\]

At $\delta=0$, exact rational interval arithmetic gives

\[
\boxed{\operatorname{Re}(f_1-1)>\frac{29}{100},\qquad
|h_1|>\frac{26}{25}.}
\tag{3}
\]

For orientation only, their values are

\[
\operatorname{Re}(f_1-1)=0.297880432955\ldots,
\qquad |h_1|=1.044727976161\ldots.
\]

The certificate uses $333/106<\pi<355/113$, alternating Taylor bounds for sine and cosine at $\pi/36,\pi/12,\pi/9$, and rational interval operations in (2). The fixed calculation [supporting_cycle_certificate.py](supporting_cycle_certificate.py) proves (3); it is not a phase scan. Its resulting enclosures are $0.2978676<\operatorname{Re}(f_1-1)<0.2978856$ and $1.0914370<|h_1|^2<1.0914700$.

## Original-cycle total variation

Define the actual original gauge total variation

\[
\mathcal V_N=
\int_{SU(N)}dU\,
\exp\left[
\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right].
\tag{4}
\]

The adjoint integrand can equally be integrated over the $U(N)$ eigenvalue lift. Choose independent trial angles with density

\[
\rho(\phi)=1+\cos\phi
\quad\text{relative to }\frac{d\phi}{2\pi}.
\]

Its only nonzero positive Fourier moment is $\rho_1=1/2$. Jensen's inequality applied to the full Haar density and the full source gives

\[
\begin{aligned}
\log\mathcal V_N\ge{}&
\frac{N(N-1)}4\operatorname{Re}(f_1-1)
+(N-1)\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}\\
&-N\int\rho\log\rho\,\frac{d\phi}{2\pi}
-\log N!.
\end{aligned}
\tag{5}
\]

Indeed,

\[
\mathbb E_\rho|\operatorname{Tr}U^m|^2
=N+N(N-1)|\rho_m|^2,
\qquad
\mathbb E_\rho\log|\Delta(U)|^2=-\frac{N(N-1)}4.
\]

Thus no higher mode is discarded in (5). The complete remaining source term is uniformly bounded as $\delta\downarrow0$:

\[
\sum_{m\ge1}\frac{f_m}{m}
=-\log(1-x)+\sum_{m\ge1}\frac{g_m}{m},
\]

where the first term is bounded because $\omega\ne1$, and

\[
|g_m|\le\frac{12t^m}{(1-t^m)^2}
\]

controls the second uniformly. All other terms in (5) cost $O(N\log N)$. By continuity of $f_1$ and (3), for every choice $r_N\uparrow1$,

\[
\boxed{
\liminf_{N\to\infty}N^{-2}\log\mathcal V_N
>\frac{29}{400}=0.0725.}
\tag{6}
\]

This is a lower bound on the integral of the modulus, not on $|I_N|$. It rules out obtaining the required $0.027$ signed-pressure ceiling by taking the modulus on this unchanged gauge cycle. The choice of a slower scalar regulator does not remove the obstruction.

The second inequality in (3) also prevents an absolute first-mode geometric majorant in the scalar-normalized activity $h_1$ from reaching the physical marker value one. Resumming that mode or deforming its Gaussian variables remains possible; (3) is not a singularity claim for the exact physical index.

## A Bethe pole approaching the original cycle

Let $\Gamma_p(z)=\Gamma_e(z;p,p)$ and $\theta_p(z)=(z;p)_\infty(p/z;p)_\infty$. The complete pair kernel and exact transport multiplier are

\[
W_\delta(z)=
\frac{\Gamma_p(xz)\Gamma_p(x/z)
\Gamma_p(uz)^2\Gamma_p(u/z)^2}
{\Gamma_p(z)\Gamma_p(1/z)},
\]
\[
R_\delta(z)=
-z\frac{\theta_p(xz)\theta_p(uz)^2}
{\theta_p(x/z)\theta_p(u/z)^2},
\qquad W_\delta(pz)=R_\delta(z)W_\delta(z).
\tag{7}
\]

Set

\[
c=\frac{17}{36},\qquad z_0=e^{2\pi i c},\qquad
s_\delta=\frac up=r^{-1/2}z_0.
\tag{8}
\]

At $z=s_\delta$, the factor $\theta_p(u/z)=\theta_p(p)$ vanishes. All other theta factors in (7) are nonzero for sufficiently small $\delta$. Therefore $R_\delta$ has a double pole at $s_\delta$, a radial distance $\delta/2+O(\delta^2)$ from the original unitary gauge-ratio cycle.

The full physical gamma pair is regular and nonzero at that same point. In fact $u/s_\delta=p$, $xs_\delta=1/s_\delta$, and $\Gamma_p(p)=1$, so its value is exactly

\[
\boxed{W_\delta(s_\delta)
=\frac{\Gamma_p(x/s_\delta)\Gamma_p(p/x)^2}
{\Gamma_p(s_\delta)}.}
\tag{9}
\]

Every argument in (9) remains off the gamma zero and pole lattice near $\delta=0$. Thus the large auxiliary multiplier is not a physical pair-integrand singularity.

The divergence is visible directly on the original unit circle. At the fixed ratio $z=z_0$,

\[
\frac{u}{z_0}=p_0=p_\delta e^{\delta/2},
\qquad p_0=t e^{-2\pi i5/24}.
\]

Theta quasiperiodicity gives

\[
\theta_{p_\delta}(p_\delta e^{\delta/2})
=-e^{-\delta/2}\theta_{p_\delta}(e^{\delta/2})
=\frac\delta2(p_0;p_0)_\infty^2+O(\delta^2).
\tag{10}
\]

Consequently

\[
\boxed{\delta^2R_\delta(z_0)\longrightarrow C_R\ne0,}
\tag{11}
\]
\[
C_R=-4z_0
\frac{\theta_{p_0}(\omega z_0)\theta_{p_0}(u z_0)^2}
{\theta_{p_0}(\omega/z_0)(p_0;p_0)_\infty^4}.
\]

Meanwhile $W_\delta(z_0)$ tends to a finite nonzero value. For a fixed nonzero auxiliary twist $\kappa$, the exact local factor $W_\delta/(1-\kappa R_\delta)$ therefore vanishes like $\delta^2$ here. Replacing it by a large-multiplier absolute bound or deleting it before contour transport loses that cancellation.

This pole is distinct from the physical scalar contact at $z=x^{-1}$. Both must remain in a global Bethe-current argument, with their different roles kept separate.

## Complete rational reference

The candidate has a solvable modular reference that retains the larger transformed flavor. Write

\[
\tau_\delta=-\frac5{24}+
\frac{i(\beta+\delta/2)}{2\pi},\qquad
\Delta_1=\frac1{18}+\frac{i\delta}{2\pi},\qquad
\Delta_2=\frac{19}{72}+\frac{i\beta}{2\pi},
\]
\[
Q=e^{-2\pi i/\tau_\delta},\qquad
A=e^{-2\pi i\Delta_1/\tau_\delta},\qquad
B=e^{-2\pi i\Delta_2/\tau_\delta},\qquad AB^2=Q.
\tag{12}
\]

In the dual coordinate $w=e^{2\pi i u/\tau_\delta}$, the exact multiplier is

\[
\mathscr R(w)=-w
\frac{\theta_Q(A/w)\theta_Q(B/w)^2}
{\theta_Q(Aw)\theta_Q(Bw)^2}.
\tag{13}
\]

At the boundary the moduli are approximately $|A|=0.433276$, $|B|=0.000817517$, $|Q|=2.89573\times10^{-7}$. These decimals describe the scale only. Retaining $A$ exactly and taking the rational limit $B,Q\to0$ gives

\[
R_0(w)=-\frac{w-A}{1-Aw},\qquad |A|<1.
\tag{14}
\]

Every noncoincident solution of the rational reduced equations is a uniform grid. More generally suppose $w_i\ne0$ are distinct and all off-diagonal multipliers have a common value $\alpha$:

\[
\prod_{j\ne i}R_0(w_i/w_j)=\alpha.
\]

Let $P(z)=\prod_i(z-w_i)$ be monic. Including $R_0(1)=-1$, these equations give

\[
A^NP(w_i/A)+\alpha P(Aw_i)=0.
\]

The polynomial on the left must equal $(1+\alpha A^N)P(z)$. Comparing constant terms, using $P(0)\ne0$ and $A^N\ne1$, forces $\alpha=1$. For every coefficient $p_k$ of $z^k$, $0<k<N$, comparison now gives

\[
(1-A^k)(1-A^{N-k})p_k=0.
\]

Thus

\[
\boxed{P(z)=z^N+p_0,\qquad p_0\ne0.}
\tag{15}
\]

This is a global classification on the regular rational locus, not merely local uniqueness near the grid.

Its logarithmic Jacobian is also uniform. Fourier transformation at the grid gives the $N-1$ eigenvalues

\[
\boxed{\lambda_k=
N\frac{(1-A^k)(1-A^{N-k})}{1-A^N},
\qquad 1\le k<N.}
\tag{16}
\]

When $|A|\le11/25$ and $N\ge2$, every eigenvalue has modulus greater than $N/4$. The fixed certificate also proves this bound on $|A|$ at the candidate: $693/500<\beta<1387/1000$ and the stated bounds on $\pi$ give $-\log|A|>5/6$, while the first four positive terms of $e^{5/6}$ already exceed $25/11$. The strict bound persists for sufficiently small positive $\delta$. Thus the rational mean-zero inverse has Euclidean operator norm below $4/N$. No small-$A$ contraction is needed for this reference.

## Why the reference does not control the physical cycle

The double pole in (11) lies precisely in the omitted modular factor. At the original unitary ratio $z_0=e^{2\pi ic}$ its dual coordinate satisfies

\[
w_0=e^{2\pi ic/\tau_\delta},\qquad
Bw_0=e^{-\delta/(2\tau_\delta)}\longrightarrow1.
\tag{17}
\]

Thus the squared denominator $\theta_Q(Bw_0)^2$ in (13) vanishes quadratically as the regulator is removed. The rational reference (14) is finite and nonzero at the limiting $w_0=B^{-1}$. Equations (11) and (17) prove

\[
\boxed{\left|\frac{\mathscr R(w_0)}{R_0(w_0)}\right|
\ge c_0\delta^{-2}}
\tag{18}
\]

for a fixed $c_0>0$ and all sufficiently small $\delta$. This excludes a uniform small-$B$ comparison on the original cycle. It remains false for the slow regulator $\delta_N=1/\log(N+e)$, where the right side grows as $\log^2N$.

The rational grid theorem therefore supplies a possible exact reference for a future contour construction, but no estimate of the omitted physical period or cap current. Its normal inverse bound does not determine how a root or the original contour passes the divisors in (17). Existing exact Bethe-current identities retain those terms; they do not set their signed sum to zero.

## Signed-pressure status

The complete original signed pressure at (1) is still unevaluated. The present results establish neither a positive lower rate nor zero pressure. The one-point elementary calculation gives the formal basic cubic value $0.0270078920\ldots$, but no comparison with the complete signed index follows from that number. In particular the specified rational gravitational target has tolerance $0.0270072868\ldots$, so its very small separation from that cubic value cannot be used without a global amplitude theorem.

The recent [generalized Bethe expansion](https://arxiv.org/html/2411.12018v2) retains contour-dependent residue prescriptions and continuous components; it supplies no large-rank competition bound at this candidate. The exact deductions here are (6), (9)–(11), (15)–(16), and the physical-cycle failure (18). They identify the cancellations a new complete contour argument must retain.
