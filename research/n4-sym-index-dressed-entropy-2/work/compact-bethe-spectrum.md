# Compact and transition Bethe spectrum

Date: 2026-10-28. Twelfth analytic batch. Status: new quantitative hard-spectrum, local-reduction, and one-row signed-residue theorems, awaiting independent review. The exploration entry and specified input were read in full. No numerical scan or unchanged-proof review was used. **The complete compact-label inverse determinant and coupled residue pressure remain unresolved.**

For every standard Bethe label whose reduced quotient torus stays in a fixed compact shape region, all but at most $144Q=O(\log^2N)$ actual character modes now have a combined inverse cost $O(N\log^4N)=o(N^2)$. An explicit height-dependent extension covers the entire transition region $Y\le576Q\log N$ with cost $O(N\log^7N)=o(N^2)$. The analytic prefactor in both bounds is controlled by an explicit pole residue. The only unbounded determinant factor is a product of at most $144Q$ distances from actual character points to moving zeros.

A separate nonlinear calculation bounds a complete one-variable packet of each physical Bethe row, including every zero in that packet and possible collisions. It gives zero upper quadratic pressure with the full gamma numerator retained. The other Bethe denominators are absent from this one-row packet, so its bound cannot be multiplied into a bound for the full coupled residue.

## Exact physical family

Retain the regulator and the actual standard normalization from [the determinant theorem](bethe-determinant-pressure.md):

\[
L=\log4,\qquad
\log^2N\le Q=Q_N\le2\log^2N,\qquad Q\text{ prime},\quad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau_Q=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_Q=-\frac{17}{36}+\frac{i\delta}{4\pi},
\qquad a=e^{2\pi i\alpha_Q},\quad p=e^{2\pi i\tau_Q}.
\tag{1}
\]

The physical parameters are $x=a^2$ and $u=v=p/a$. For $H=H_{m,n,r}$, $mn=N$, the full eigenvalues and grouped residue are

\[
\Lambda_\chi=
\sum_{h\in H}(1-\chi(h)^{-1})
\left.z\partial_z\log R(z)\right|_{z=e^{2\pi ih}},
\qquad
R(z)=\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2},
\]
\[
\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi,
\qquad
\boxed{\mathcal B_H=(-1)^{N-1}\mathcal Z_H/\mathscr D_H.}
\tag{2}
\]

The full gamma numerator is $\mathcal Z_H=\mathcal I_1^{N-1}\mathcal W_H$. No Cartan determinant, center multiplicity, or rank power is transferred to that numerator.

Write the quotient lattice as

\[
L_H=\mathbb Z+\tau_Q\mathbb Z+H
=\omega(\mathbb Z+\sigma\mathbb Z),\qquad \sigma\in K,
\tag{3}
\]

where $K$ is a fixed compact subset of the standard modular fundamental region. All constants below depend only on $K$ and the fixed base family. The covolume identity gives $|\omega|\asymp_K N^{-1/2}$. Every limit is through all integer ranks with labels satisfying (3); no subsequence or fixed divisor of $N$ is selected.

## Quantitative spectrum theorem

Put $T=144Q$. The [compact symbol proof](../tmp/compact-bethe-symbol.md) gives an intrinsic, inversion-invariant set of actual nontrivial characters

\[
\mathcal S_H=\left\{\chi\ne1:
|\Lambda_\chi|<c_K\sqrt N\,
e^{-C_K\{T^2+T\log(NT+e)\}}\right\},
\qquad |\mathcal S_H|\le T.
\tag{4}
\]

Every other character obeys the displayed lower threshold. Hence the complete hard product satisfies

\[
\boxed{
\sum_{\chi\notin\mathcal S_H\cup\{1\}}
\log^+\frac{\sqrt N}{|\Lambda_\chi|}
\le C_KN\{Q^2+Q\log(NQ+e)\}
=O_K(N\log^4N)=o(N^2).}
\tag{5}
\]

All winding terms, aliases, and finite-rank soft values are retained. The remaining characters are present in the exact product

\[
\mathscr D_H=
\prod_{\chi\notin\mathcal S_H\cup\{1\}}\Lambda_\chi
\prod_{\chi\in\mathcal S_H}\Lambda_\chi.
\tag{6}
\]

There is also a complete order-two estimate:

\[
\boxed{\operatorname{ord}\chi=2
\quad\Longrightarrow\quad
|\Lambda_\chi|\ge c_K\sqrt N\,Q^{-5}.}
\tag{7}
\]

The [local-reduction companion](../tmp/compact-bethe-reduction.md) proves (7) on the degree-two intermediate cover using the exact five-point zero divisor, its nonzero pole residue, and torsion clearance. Thus no order-two character belongs to (4) for sufficiently large $N$.

### Dual character construction

The physical flavor is an exact torsion section:

\[
T\alpha_Q=(-68Q+15)+72\tau_Q\in\mathbb Z+\tau_Q\mathbb Z.
\tag{8}
\]

In the quotient coordinate, write $z_0=\alpha_Q/\omega=(A_0+B_0\sigma)/T$. A character has quotient-period multipliers $e^{2\pi iu}$ and $e^{2\pi iv}$ and dual coordinate $\eta=u\sigma-v$. Since it is trivial on the original period lattice,

\[
\xi_\chi=e^{2\pi i(A_0u+B_0v)/T}\in\mu_T.
\tag{9}
\]

Reduce $z_0$ modulo the quotient periods to $z=(A+B\sigma)/T$, while keeping the unreduced phase (9). Set

\[
F_z(\eta)=e^{2\pi iB\eta/T}
\frac{\theta_1'(0;\sigma)\theta_1(z+\eta;\sigma)}
{\theta_1(z;\sigma)\theta_1(\eta;\sigma)},
\qquad C(z)=2E_1(2z;\sigma)-4E_1(z;\sigma).
\]

The exact completed Kronecker calculation gives

\[
\Lambda_\chi=\frac{G_{\xi_\chi}(\eta_\chi)}{2\pi i\omega},
\]
\[
G_\xi(\eta)=C(z)-\xi^2F_{2z}(\eta)-\xi^{-2}F_{2z}(-\eta)
+2\xi F_z(\eta)+2\xi^{-1}F_z(-\eta).
\tag{10}
\]

Define the character of the quotient period lattice

\[
\rho(s+t\sigma)=e^{2\pi i(Bs-At)/T},\qquad
L_z=\ker\rho.
\tag{11}
\]

The order $d$ of $z$ divides $T$ and is divisible by $Q$. Each $G_\xi$ is elliptic on the minimal cover $\mathcal E_z=\mathbb C/L_z$, of degree at most $d$. The exact covariance

\[
G_\xi(\eta+\lambda)=G_{\xi\rho(\lambda)}(\eta)
\tag{12}
\]

collapses the $T$ phases to $T/d\le144$ translated sectors. Their total zero degree is at most $T$. Distinct translated actual character points remain separated by $c_K/\sqrt N$ on this cover.

The bound also controls the analytic prefactor. At a pole $\eta=s+t\sigma$, let $y=\xi\rho(s+t\sigma)$. Its exact residue is

\[
\boxed{\operatorname{Res}G_\xi
=-\frac{(y-1)^3(y+1)}{y^2}.}
\tag{13}
\]

Because $d\ge Q$, every sector has a pole whose residue has modulus at least $1/2$. The reduced minimal cover has height at most $C_Kd$, and its normalized pole separation is at least $c_K/\sqrt d$. An explicit theta-product Green bound therefore gives a divisor normalization cost $O_K(d^2+d\log d)$, uniformly even when this small cover has growing height. Outside disks of radius $c_K/\sqrt N$ around its zeros, its logarithmic lower bound is $-C_K\{d^2+d\log(Nd+e)\}$. Each disk contains at most one actual character point. This proves both (4) and (5).

### Exact remaining distance product

Let $Z_j$ be the zero divisor of each translated sector, with multiplicities, and $\widetilde\eta_\chi$ the translated actual character point. For $\rho_N=c_K/(4\sqrt N)$ put

\[
\Xi_H=\prod_{\chi\ne1}\prod_{z_j\in Z_{j(\chi)}}
\min\left\{1,
\frac{\operatorname{dist}_{\mathcal E_z}(\widetilde\eta_\chi,z_j)}{\rho_N}
\right\}.
\tag{14}
\]

At most $T$ factors in (14) differ from one. The complete determinant satisfies

\[
\boxed{
|\mathscr D_H|\ge(c_K\sqrt N)^{N-1}
\exp\!\left[-C_KN\{Q^2+Q\log(NQ+e)\}\right]\Xi_H.}
\tag{15}
\]

The established qualitative nonvanishing implies $\Xi_H>0$. It does not bound $-\log\Xi_H$. The factors concern moving zeros, which need not be torsion; the earlier order-three example remains relevant. Equation (15) removes an uncontrolled analytic prefactor from the compact spectral problem, but one extremely small distance in (14) could still carry quadratic cost.

## Uniform transition extension

The spectral argument also gives explicit dependence on the reduced quotient height $Y=\operatorname{Im}\sigma$, without assuming a fixed compact set. The original base torus stays in a fixed compact family and

\[
|\omega|\asymp(NY)^{-1/2},\qquad
\sqrt3/2\le Y\le C N.
\tag{15a}
\]

The upper bound follows from $N L_H\subset L_0$: a nonzero vector $N\omega$ belongs to the fixed base lattice. If
$1=\omega(a+b\sigma)$ and $\tau=\omega(c+d\sigma)$, the character conditions give the exact dual sample lattice identity

\[
\eta_\chi=\frac{\tau k_1-k_2}{N\omega},\qquad k_1,k_2\in\mathbb Z.
\tag{15b}
\]

Thus distinct actual character samples have separation $c\sqrt{Y/N}$. The minimal cover of degree $d_z\le T$ has normalized height at most $C d_zY$, period scale at most $C\sqrt{d_zY}$, and a pole residue anchor of at least $c/\sqrt{d_zY}$. The same theta-product Green calculation, with zero disks of radius $c\sqrt{Y/N}$, proves

\[
\boxed{
|\mathcal S_H|\le144Q,\qquad
|\Lambda_\chi|\ge c\sqrt{NY}\,
e^{-C\{Q^2Y+Q\log(NQY+e)\}}
\quad(\chi\notin\mathcal S_H\cup\{1\}).}
\tag{15c}
\]

The constants in (15c) are independent of $Y,N,Q,m,n,r$. The complete hard inverse cost is

\[
\boxed{
\sum_{\chi\notin\mathcal S_H\cup\{1\}}
\log^+\frac{\sqrt{NY}}{|\Lambda_\chi|}
\le C N\{Q^2Y+Q\log(NQY+e)\}.}
\tag{15d}
\]

The distance-product version of (15) also holds with $\sqrt N$ replaced by $\sqrt{NY}$, the exponent replaced by that in (15d), and the zero-disk radius replaced by $c\sqrt{Y/N}$. At most $144Q$ distance factors differ from one. In particular,

\[
Y\le576Q\log N
\quad\Longrightarrow\quad
\text{complete hard inverse cost}=O(N\log^7N)=o(N^2).
\tag{15e}
\]

This reaches the transition cutoff used by the independent growing-cusp theorem. It estimates every hard mode throughout that region, while retaining its actual exceptional product. It does not give a full transition determinant bound.

## Exact local soft reduction

Compact geometry improves the original spatial pole clearance to $c_K/(Q\sqrt N)$. At coordinate radius $c_K/(Q^3\sqrt N)$, the full gamma numerator varies by at most $\exp[C_KN^2/Q^2]$. This estimate uses the original physical gamma product.

The [local-reduction proof](../tmp/compact-bethe-reduction.md) applies the analytic implicit-function theorem quantitatively to the actual logarithmic Bethe map in unitary character coordinates. With

\[
E_N=C_K\{Q^2+Q\log(NQ+e)\},
\qquad
r_N=c_KQ^{-2}N^{-3/2}e^{-E_N},
\tag{16}
\]

all hard equations have a unique holomorphic solution $h=h(s)$ on the product patch $\|s\|_2,\|h\|_2<r_N$. The complete local zero set is exactly the zero set of a retained map in

\[
k=|\mathcal S_H|\le144Q
\tag{17}
\]

complex variables. Its induced hard residue density satisfies

\[
\mathcal A_H(s)=
\frac{\mathcal Z(u_H+s+h(s))\,U_H(s)}
{\det D_hG_h(s+h(s))},
\]
\[
\boxed{
\sup_{\|s\|_2<r_N}
\log^+\left|\mathcal A_H(s)/\mathcal Z_H\right|
\le C_KN\{Q^2+Q\log(NQ+e)\}=o(N^2).}
\tag{18}
\]

Here $U_H$ is the exact holomorphic unit determined by the logarithmic equation and SU coordinate changes, with its constant calibrated by the known standard normalization (2). The ordinary residue density applies to a complete isolated cluster contained in the patch; the analytic zero-set reduction also retains any other local component. The actual induced cycle and its incidence must still be supplied by the original current. The small dimension (17) alone gives no lower bound on the remaining analytic factor.

The same local reduction extends uniformly to the transition region by taking $E_{N,Y}=C\{Q^2Y+Q\log(NQY+e)\}$ and radius $cQ^{-2}N^{-3/2}Y^{-1/2}e^{-E_{N,Y}}$. Its hard density costs at most $CNE_{N,Y}$, hence $O(N\log^7N)=o(N^2)$ below the cutoff in (15e). The following complete one-row theorem uses fixed compact quotient shape.

## Complete frozen-row signed packet

The [one-row proof](../tmp/compact-bethe-cluster.md) gives a genuine nonlinear bound for each actual Bethe row. Move one root by $t$, keep the other pair differences frozen, and then subtract $t/N$ from every root to restore the SU representative. Put $\beta=\alpha_Q/\omega$ on the quotient. The exact norm identity is

\[
\boxed{A_i(t)=
\frac{R_\beta(t/\omega;\sigma)}{R_{\alpha_Q}(t;\tau_Q)}.}
\tag{19}
\]

The physical self-factor in the denominator is retained. If $G_i(v)=\log A_i(\omega v)$, then $G_i$ is odd and

\[
\max\{|G_i'(0)|,|G_i'''(0)|\}\ge c_K.
\tag{20}
\]

The anchor comes from the exact normalized elliptic identities

\[
B_1=\frac{\wp''(\beta)}{\wp'(\beta)},\qquad
B_3=6\wp'(\beta)-6\wp(\beta)B_1+\frac{B_1^3}{2}.
\tag{21}
\]

Their first and third jets cannot vanish together on a nonsingular compact family. The physical self-factor changes them by $O(N^{-1/2})$ and $O(N^{-3/2})$, respectively.

For $\rho=c_KQ^{-3}$, one of the two circles $|v|=\rho/2$ and $|v|=\rho$ bounds a complete packet of at most three zeros and satisfies $|1-A_i(\omega v)|\ge c_K\rho^3$. The cubic jet and a fifth-order remainder $O_K(Q^5|v|^5)$ prove this uniformly, including row-derivative zeros and collisions of the enclosed roots.

Let $\mathcal Z_i(t)$ be the full gamma numerator on this slice and define the entire one-row packet by

\[
\mathfrak R_{H,i}=\frac1{2\pi i}
\oint\frac{\mathcal Z_i(\omega v)\,\omega\,dv}
{1-A_i(\omega v)},
\tag{22}
\]

over the selected circle. The estimate is

\[
\boxed{
|\mathfrak R_{H,i}|
\le C_K\frac{Q^6}{\sqrt N}\,|\mathcal Z_H|
\exp(C_KN/Q^2).}
\tag{23}
\]

Every enclosed zero is included with its residue, rather than estimating a selected inverse derivative. The full numerator changes on this one-root slice by at most $\exp(C_KN/Q^2)$ because only $O(N)$ pair factors move.

Together with the inherited all-label numerator theorem, (23) proves the signed-packet pressure statement

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{\substack{H\ne H_{\rm basic}\\\sigma_H\in K}}
\sum_{i=1}^N|\mathfrak R_{H,i}|\right)=0.}
\tag{24}
\]

The other $N-2$ Bethe denominators are absent from (22). Equation (24) is therefore a complete one-variable signed statement, not a bound for $\mathcal B_H$ or a full multivariable residue cluster.

## Remaining coupled factor

Hard elimination modifies the nonlinear row jets. For a soft inverse character pair, suppose $\chi^2$ is hard and define, in a consistent additive logarithmic normalization,

\[
T_\chi=\sum_hK'(h)(1-\chi(h)^{-1})^2,
\qquad
U_\chi=\sum_hK''(h)(1-\chi(h)^{-1})^2(1-\chi(h)),
\]

where $K$ is the complete pair kernel. The first reduced cubic coefficient is

\[
\boxed{\frac12\left(U_\chi+
\frac{T_\chi^2}{\lambda_{\chi^2}}\right).}
\tag{25}
\]

Here $\lambda_{\chi^2}$ is the eigenvalue in the same additive normalization. If $\chi^2$ is soft, its equation is retained instead. Equation (25) exhibits the additional cancellation not controlled by (20). No lower bound for (25), a completed higher jet, or the full soft Leray boundary has been established.

The exact character diagonalization is consistent with [Mamroud, Appendix B.2](https://arxiv.org/html/2212.11925#A2.SS2), whose explicit large-rank determinant asymptotic then specializes to the $m=1$ cusp regime. That result does not estimate the compact exceptional product (14). The present bound is a separate dual-variable argument; it does not import a complete-standard or full-index dominance claim from the literature.

The compact and transition determinant problems are therefore reduced quantitatively to at most $144Q$ actual spectral distance factors. A second local reduction leaves an actual soft residue problem with a controlled hard density. A proof that $-\log\Xi_H=o(N^2)$ uniformly, or a completed soft-cycle estimate with that cost, would finish the corresponding pressure bound when combined with the existing numerator theorem. Neither has been proved here. The independent determinant route treats the deep cusp region; nonstandard components, scalar contacts, original-cycle incidence, and the four-charge window remain outside these conclusions.
