# Signed index at the small-charge supporting point

Date: 2026-10-28. Ninth analytic batch. Status: the complete basic Bethe contribution is evaluated uniformly, but the original signed gauge-cycle amplitude remains unresolved. No full-index positive-pressure theorem, zero-pressure theorem, or new coefficient-window conclusion is claimed. The derivations await independent review.

The candidate phases are exactly balanced and agree with the inherited scalar-onset phase formula at $s=17/15$. Its complete basic residue has quadratic rate $0.0270078920178706\ldots$, slightly above the allowance for the specified rational charge target. At the nearby exact optimizing phase, the same complete residue has rate exactly $\Delta(\log4)$, the sharp gravitational allowance. Neither value lower-bounds the original signed index.

The attempt to connect that residue to the full original cycle yields a concrete obstruction: an auxiliary Bethe double pole approaches the original gauge-ratio circle, while the full physical gamma kernel is regular there. Therefore the otherwise solvable rational modular reference is not a uniform approximation on that cycle. The total variation of the original integral also has rate greater than $29/400$, so taking its modulus cannot settle the desired $0.027$ test.

## Verified supporting point

Let $L=\log4$, $r_N=e^{-\delta_N}$ with $\delta_N>0$ and $\delta_N\to0$, and set

\[
x_N=r_Ne^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p_N=q_N=\frac14\sqrt{r_N}\,e^{-2\pi i5/24}.
\tag{1}
\]

The phase and modulus equalities are

\[
\frac1{18}+2\frac{19}{72}=\frac7{12}
=2\left(-\frac5{24}\right)+1,
\qquad |x_Nuv|=r_N/16=|p_Nq_N|.
\]

Thus $x_Nuv=p_Nq_N$ exactly. All physical fugacities lie in the strict original chamber at positive $\delta_N$.

The additive parameters are

\[
\tau_\delta=-\frac5{24}+
\frac{i(L+\delta/2)}{2\pi},\qquad
\Delta_1(\delta)=\frac1{18}+\frac{i\delta}{2\pi},
\]
\[
\Delta_2=\Delta_3=\frac{19}{72}+\frac{iL}{2\pi},
\qquad \sum_a\Delta_a=2\tau_\delta+1.
\tag{2}
\]

The pinned [scalar-onset formula](../../n4-sym-index-dressed-entropy/work/plateau-approach.md), equation (14), has electric phases $(s-1)/(3s-1)$ and $(2s-1)/[2(3s-1)]$, and angular phase $-1/[2(3s-1)]$. Substituting $s=17/15$ gives (2). Its exact onset decay is $5\pi/(8\sqrt2)$, which differs slightly from the chosen $L$; the two are not identified in the calculation.

The direct Cauchy test may use the slow sequence $\delta_N=1/\log(N+e)$. The uniform isolated-residue theorem below also allows every other positive sequence tending to zero. The radial Cauchy cost of (1) tends to zero at the $N^2$ scale at each fixed intensive charge.

## Complete regulated basic residue

Let $\mathcal B_N(\delta)$ be the full isolated contribution of the basic configuration

\[
u_j=\bar u+j\tau_\delta/N,
\qquad j=0,\ldots,N-1,
\]

including the determinant-one constraint, center and Weyl multiplicity, the exact Jacobian, and the original $SU(N)$ abelian factor. Define

\[
Q=e^{-2\pi i/\tau_\delta},\qquad
X_a=e^{-2\pi i\Delta_a/\tau_\delta},\qquad
Y_a=Q/X_a,
\qquad X_1X_2X_3=Q.
\]

For $0\le\delta\le1/100$, the complete modular box obeys

\[
|X_1|<1/2,\qquad |X_2|=|X_3|<1/100,
\qquad |Q|<1/20000.
\tag{3}
\]

It lies in the second modular chamber, with primed representatives equal to the displayed $\Delta_a$. The scalar boundary is not a modular-chamber boundary.

Write

\[
\mathcal I_1(\delta)
=(p;p)_\infty^2\prod_{a=1}^3
\Gamma_e(e^{2\pi i\Delta_a};p,p),
\]
\[
\mathcal S(\delta)
=-\frac{\pi i\Delta_1(\delta)\Delta_2^2}{\tau_\delta^2},
\]
\[
\mathcal C(\delta)=
-\frac{e^{-\pi i/12}}{\tau_\delta\mathcal I_1(\delta)}
\prod_{k\ge1}
\left[\frac{1-Q^k}{\prod_{a=1}^3(1-X_a^k)}\right]^2.
\tag{4}
\]

The full abelian factor and infinite product are holomorphic, nonzero, and bounded above and away from zero on this interval. The complete result is

\[
\boxed{
\mathcal B_N(\delta)
=N\mathcal C(\delta)e^{N^2\mathcal S(\delta)}
\left[1+O(N^2 2^{-N})\right],
\qquad 0\le\delta\le1/100.}
\tag{5}
\]

The error is uniform. In particular the basic contribution is eventually isolated and nonzero through every integer rank.

This is a specialization of the exact second-chamber residue formula in [Mamroud, equation (3.12) and Appendix B.2](https://arxiv.org/html/2212.11925v3), using the same normalization as the input-pinned basic-sector calculation. The proof of uniformity, including the actual finite-rank Jacobian, is supplied in [supporting-standard.md](../tmp/supporting-standard.md). Its essential lower bound uses

\[
a_k=\sum_a\frac{Y_a^k-X_a^k}{1-Q^k},\qquad
1+a_k=\frac{\prod_a(1-X_a^k)}{1-Q^k},
\qquad |1+a_k|>49/100.
\tag{6}
\]

Thus the first normalized Jacobian factor is not assumed close to one. Exact Fourier aliases and (6) control the whole determinant, and the remaining modular products have error bounded by a normally convergent series of order $N^2 2^{-N}$. Every physical mode and the full source prefactor remain.

For every positive $\delta_N\to0$,

\[
\boxed{\lim_{N\to\infty}N^{-2}
\log|\mathcal B_N(\delta_N)|=P_0:=\operatorname{Re}\mathcal S(0).}
\tag{7}
\]

At a slow inward approach, the full $\mathcal S(\delta_N)$ remains in the exponential of (5). Replacing it there by $\mathcal S(0)$ would lose an unbounded subquadratic exponent.

## Comparison with the gravitational allowance

At the rational point, the real action is exactly

\[
\boxed{P_0=
\frac{136L\pi^2(95\pi^2-432L^2)}
{27(25\pi^2+144L^2)^2}.}
\tag{8}
\]

For the current charge target

\[
\alpha_\star=(1,544/3375,544/3375,0),
\]

the allowance is

\[
\Gamma_\star=\frac{8\pi\sqrt2}{75}-\frac{1088}{3375}L.
\]

The fixed-point [rational certificate](../tmp/supporting-standard-certificate.py) proves

\[
\begin{aligned}
0.0270072867669839&<\Gamma_\star<0.0270072867669840,\\
0.0270078920178706&<P_0<0.0270078920178707,\\
0.0270126062091537&<\Delta(L)<0.0270126062091538.
\end{aligned}
\tag{9}
\]

The strict separation $P_0-\Gamma_\star>0.0000006052508866$ is certified. The basic rate is above $0.027$ but below the sharp optimized allowance.

That latter difference disappears at an explicitly defined nearby phase. Put

\[
s_L=\frac{-1+\sqrt{4+3\pi^2/L^2}}3,
\qquad 17/15<s_L<57/50,
\]
\[
\operatorname{Re}\Delta_1=\frac{s_L-1}{3s_L-1},\qquad
\operatorname{Re}\Delta_2=\frac{2s_L-1}{2(3s_L-1)},\qquad
\operatorname{Re}\tau=-\frac1{2(3s_L-1)},
\tag{10}
\]

with the same imaginary parts and radial balance as in (2). Bounds (3), (6), and the entire proof of (5) are uniform for $s\in[17/15,57/50]$. The sharp supporting identity is

\[
\boxed{\operatorname{Re}\mathcal S_{s_L}(0)
=\frac L2(s_L-1)^2(s_L+1)=\Delta(L).}
\tag{11}
\]

Thus a complete basic residue reaches the exact pressure allowance. This equality concerns the residue and the independently fixed gravitational optimization; it is not an equality for the index.

Every fixed nonzero shift of the cyclic label $m=1$ has a complete isolated-residue asymptotic with strictly negative rate. This controls any fixed finite collection of those shifts. Constants are not uniform for labels growing with $N$, and neither $m>1$ standard sectors nor nonstandard and continuous components are removed by that comparison.

## Original-cycle obstruction

The physical first-mode values are unstable for two relevant absolute estimates:

\[
\operatorname{Re}(f_1-1)>29/100,
\qquad |h_1|>26/25,
\qquad
f_m=x^m+(1-x^m)h_m.
\tag{12}
\]

These inequalities have a separate [rational arithmetic certificate](../tmp/supporting_cycle_certificate.py). They do not imply signed deconfinement.

They do imply an actual original-cycle total-variation bound. With trial eigenvalue density $1+\cos\phi$ relative to $d\phi/(2\pi)$, Jensen's inequality retains the full Haar factor, all source modes, and the $SU(N)$ subtraction. Its only nonzero positive Fourier moment is $1/2$ in mode one. The complete expectation therefore gives, for every $r_N\to1$,

\[
\boxed{
\liminf_NN^{-2}\log
\int_{SU(N)}\left|e^{\sum_{m\ge1}f_m\chi_m/m}\right|dU
>\frac{29}{400}.}
\tag{13}
\]

The source singlet and trial entropy cost only $O(N\log N)$. This rules out an unchanged-cycle modulus proof at the desired allowance. It does not lower-bound the modulus of the signed integral.

There is also an exact obstruction to a seemingly stronger modular comparison. Let $W_\delta(z)$ be the complete original elliptic-gamma pair kernel and $R_\delta(z)=W_\delta(pz)/W_\delta(z)$ its Bethe multiplier. Set

\[
z_0=e^{2\pi i17/36},\qquad
s_\delta=u/p=r_N^{-1/2}z_0.
\]

The multiplier has a double pole at $s_\delta$, only radial distance $\delta/2+O(\delta^2)$ from the original ratio circle. The physical kernel itself is regular there, with exact value

\[
\boxed{W_\delta(s_\delta)=
\frac{\Gamma_p(x/s_\delta)\Gamma_p(p/x)^2}
{\Gamma_p(s_\delta)},\qquad \Gamma_p(p)=1.}
\tag{14}
\]

All arguments stay off the gamma zero and pole lattice. Direct theta expansion at the fixed original-cycle point gives

\[
\boxed{\delta^2R_\delta(z_0)\longrightarrow C_R\ne0,
\qquad W_\delta(z_0)\longrightarrow W_0(z_0)\ne0.}
\tag{15}
\]

The full proof and phase-fixed constant are in [supporting-global-cycle.md](../tmp/supporting-global-cycle.md).

In modular variables $A=X_1$, $B=X_2$, the exact multiplier and its rational reference are

\[
\mathscr R(w)=-w
\frac{\theta_Q(A/w)\theta_Q(B/w)^2}
{\theta_Q(Aw)\theta_Q(Bw)^2},
\qquad
R_0(w)=-\frac{w-A}{1-Aw}.
\tag{16}
\]

The reference is globally solvable on its regular locus. If $P(z)=\prod_i(z-w_i)$ is monic and all reduced multipliers agree, polynomial comparison first forces their common value to one and then gives

\[
A^NP(z/A)+P(Az)=(1+A^N)P(z),
\qquad P(z)=z^N+p_0.
\tag{17}
\]

Thus every noncoincident reference root set is a uniform grid. Its nonzero Jacobian eigenvalues are

\[
\lambda_k=N\frac{(1-A^k)(1-A^{N-k})}{1-A^N},
\qquad |\lambda_k|>N/4
\]

at the candidate. This is complete control of the rational reference, but the omitted physical factors cannot be uniformly restored on the original cycle. At the point corresponding to $z_0$,

\[
Bw_0=e^{-\delta/(2\tau_\delta)}\to1,
\qquad
\boxed{|\mathscr R(w_0)/R_0(w_0)|\ge c\delta^{-2}.}
\tag{18}
\]

This remains unbounded for the slow regulator, where it grows at least as $\log^2N$. Small $|B|$ and a uniformly invertible reference Jacobian therefore do not give the required contour connection. The auxiliary pole is distinct from the original scalar pair pole; its regular physical numerator and the exact cap terms must remain in any completed transport.

## Required signed comparison

Let the exact full original index at (1) be $I_N$, and define the exact difference $E_N=I_N-\mathcal B_N$. Nothing above bounds $E_N$. If a complete pressure certificate gave

\[
\limsup_NN^{-2}\log|I_N|\le p<P_0,
\]

then (5) would force the coherent cancellation

\[
\boxed{E_N/\mathcal B_N
=-1+O\!\left(e^{-[P_0-p-o(1)]N^2}\right).}
\tag{19}
\]

At the optimized phase, replace $P_0$ by $\Delta(L)$. Thus an upper certificate below the sharp gravitational allowance must prove this cancellation at that phase or control the same complete signed current by another representation. Equation (19) does not rule the cancellation out.

The exact Bethe current identity still contains every proper-face term and all transported auxiliary divisors before twist removal. The previously established continuous families, normal quotients, and cap estimates do not supply their original-cycle incidence here. No global competition bound or contour connection eliminating $E_N$ has been obtained.

A pointwise **full-index** lower rate of $P_0$ at the rational point would obstruct the proposed pressure certificate for $\alpha_\star$. At (10), a full-index lower rate of $\Delta(L)$ would obstruct a strict single-radius certificate at $t=1/4$ after the sharp gravitational optimization. These are consequences of a still-missing full-index amplitude theorem, not conclusions from the basic residue. Both points lie on the balanced angular-radius torus, whose complete supremum is minimal by the established [angular-radius convexity result](angular-radius-convexity.md).

The calculation remains on $p=q$. A full pointwise canonical lower bound would be enough to challenge that particular supremum upper certificate, but it would not by itself prove the original four-charge coefficient entropy. The signed original-cycle amplitude, its global remainder, and the independent spin-difference extraction are all distinguished throughout.
