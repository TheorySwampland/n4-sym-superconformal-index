# Continuation of a mixed spin cluster

Individual complex-spin trajectory singularities are not necessarily singularities of the residue-weighted contribution to the current. Keeping a mixing cluster intact gives a continuation theorem that does not diagonalize the twist operator or require analytic individual eigenvalues. The sufficient bound is an operator-valued version of the signed moment norm in [logarithmic-spin moment calculus](log-spin-moment-calculus.md).

The result below is a mathematical theorem under explicit exact-data hypotheses. A two-state example has square-root trajectory branch points in the right spin half-plane, while its complete cluster continues on the full retarded domain needed for the problem. An actual tree-level vacuum twist-three sum supplies a separate finite-order moment calibration. Neither calculation establishes the corresponding exact thermal norm in finite-coupling SYM; the bounce proposition remains undecided.

## Why group the residue

Let \(s\) denote complex spin data and let \(A(\tau,s)\) be a meromorphic inversion coefficient in the twist variable. Suppose a closed contour \(\mathcal C\) surrounds a finite cluster of its poles, remains a positive distance from them, and on \(\mathcal C\) the coefficient is holomorphic in \(s\). For a weight \(f(\tau,s,u)\) holomorphic near the enclosed cluster, the expression

\[
G(s,u)=\frac1{2\pi i}\oint_{\mathcal C}
A(\tau,s)f(\tau,s,u)\,d\tau
\tag{1}
\]

is holomorphic in \(s,u\), provided the integrand has a local compact majorant. This follows directly by differentiating the compact contour integral. Pole collisions inside the contour do not change that statement. The sign convention of the physical inversion residue can be absorbed into \(A\).

For an analytic matrix \(D(s)\) and source matrix \(B(s)\), the choice \(A(\tau,s)=\operatorname{tr}[B(s)(\tau-D(s))^{-1}]\) gives \(G=\operatorname{tr}[B(s)f(D(s),s,u)]\). Its spectral labels can have branch points even when the contour expression is regular. At an exceptional point, a double pole of the resolvent produces a derivative of \(f\), rather than a singular physical sum. Thus continuation of every individual eigenvalue and residue is a stronger requirement than continuation of the grouped contribution.

The distinction is relevant to the inspected literature. [Homrich–Simmons-Duffin–Vieira, 2211.13754, equation (1) and Section III](https://arxiv.org/html/2211.13754) distinguish bounded spin analyticity of the full vacuum inversion function on the principal dimension series from the additional nondegeneracy hypothesis used to pass to individual residues. [Their light-ray study, Section 4.1](https://arxiv.org/html/2409.02160#S4.SS1) exhibits perturbative twist-three trajectory and residue monodromy around left-half-plane branch points. Neither is an all-coupling bound for the thermal current. Formula (1) isolates the grouped analytic object without inferring a thermal theorem from vacuum inversion.

## Exact operator moment hypothesis

Fix an even spin cutoff \(J\), a finite-dimensional Hilbert space \(V\), and

\[
J_k=J+2k,\qquad L_k=1+k/\eta,
\qquad \eta>0,\quad a>0.
\]

Let \(\Chi\) be a self-adjoint matrix-valued signed measure on \([0,1]\), with operator-norm variation

\[
D=\int_{[0,1]}\|d\Chi(y)\|_{\rm op}<\tau_*-4.
\tag{2}
\]

Here variation is defined by the supremum of sums of matrix norms over measurable partitions; the integral notation denotes that variation measure. Define the Hermitian twist matrix at physical spin by

\[
\mathsf T_k=\tau_*\mathbf1+a\log L_k\,\mathbf1+\mathsf D_k,
\qquad
\mathsf D_k=\int_{[0,1]}y^k\,d\Chi(y).
\tag{3}
\]

Its eigenvalues exceed four. Let \(\Nu:C^r([0,1])\to\mathcal S_1(V)\) be a bounded linear map into trace-class matrices, with

\[
B_k=\Nu(x^k),\qquad
N_r=\sup_{\|f\|_{C^r}\leq1}\|\Nu(f)\|_1<\infty.
\tag{4}
\]

The norm \(\|f\|_{C^r}\) is the maximum of the sup norms of derivatives through order \(r\). Neither positivity of \(B_k\) nor commutation of \(B_k\) with \(\mathsf D_k\) is required. Matrices \(\Chi(E_1)\) and \(\Chi(E_2)\) may also fail to commute.

For the actual current, the interpretation would be that if \(P_{k,\alpha}\) is a spectral projection of \(\mathsf T_k\), the complete traced coefficient at that eigenvalue is \(\operatorname{tr}(B_kP_{k,\alpha})\). Equations (2)–(4), including this identification, are hypotheses on exact physical data. They do not follow from a numerical bound on the twists or from a finite-loop mixing matrix.

With the exact causal weight

\[
W_{\Delta,J}
=2\sin\pi(\Delta/2-3)\,
\pi2^{\Delta-3}(J+1)
\frac{\Gamma((\Delta+J-2)/2)\Gamma((\Delta-J-4)/2)}
{\Gamma(\Delta-2)},
\tag{5}
\]

define the cluster germ

\[
R(u)=\frac13\sum_{k\geq0}
\operatorname{tr}\left[
B_kW_{J_k+\mathsf T_k,J_k}
u^{J_k+\mathsf T_k-3}\right].
\tag{6}
\]

Matrix functions at each physical spin are defined by the Hermitian spectral calculus. The source norm bounds \(B_k\) by a polynomial in \(k\), while (3) has logarithmically growing twist and bounded remainder. The same beta estimate as in the scalar theorem therefore gives convergence near \(0<|u|<1/2\) in the right half-plane.

## Noncommuting exponential calculus

For complex \(c\), define a scalar functional on \(C^r([0,1])\) by the absolutely convergent series

\[
\begin{aligned}
\nu_c(f)
={}&\operatorname{tr}\Nu(f)\\
&+\sum_{n\geq1}\frac{c^n}{n!}
\int_{[0,1]^n}
\operatorname{tr}\left[
\Nu\bigl(x\mapsto f(xy_1\cdots y_n)\bigr)
d\Chi(y_1)\cdots d\Chi(y_n)\right].
\end{aligned}
\tag{7}
\]

Products occur in the displayed order. Since real contractions do not increase the \(C^r\) norm, trace duality gives

\[
\boxed{\quad
\|\nu_c\|_{-r}\leq N_re^{|c|D},
\qquad
\nu_c(x^k)=\operatorname{tr}\left[B_ke^{c\mathsf D_k}\right].
\quad}
\tag{8}
\]

The second equality follows by expanding the exponential: the integral in its \(n\)-th term is \(\operatorname{tr}(B_k\mathsf D_k^n)\). No simultaneous diagonalization has entered. The series is entire in \(c\) in the functional norm.

For \(\operatorname{Re}h>0\), define the Mellin contraction

\[
\mathcal T_h\nu(s)
=\frac1{\Gamma(h)}\int_0^\infty
dr\,r^{h-1}e^{-r}
\nu\left(\frac{(J+1)-(J-1)se^{-r/\eta}x}
{(1-se^{-r/\eta}x)^2}\right).
\tag{9}
\]

In its initial disk,

\[
\mathcal T_h\nu_c(s)
=\sum_{k\geq0}(J+2k+1)
\operatorname{tr}\left[B_ke^{c\mathsf D_k}\right]
L_k^{-h}s^k.
\tag{10}
\]

For a compact \(K\Subset\{\operatorname{Re}u>0,|u|<1\}\), set \(s=-4u^2t^2\), \(0\leq t\leq1\). The denominator in (9) is bounded away from zero uniformly in every real contraction and \(u\in K\). Its derivatives through order \(r\) are bounded there. Therefore

\[
|\mathcal T_h\nu_c(-4u^2t^2)|
\leq C_{K,J,r}N_re^{|c|D}
\frac{\Gamma(\operatorname{Re}h)}{|\Gamma(h)|}.
\tag{11}
\]

When \(\operatorname{Re}h\) is bounded below positively and \(|\operatorname{Im}h|\) is bounded, the gamma ratio is uniformly bounded. This includes the parameters used next.

## Cluster continuation theorem

Write

\[
c_\pm=\log\bigl(2u q\sqrt{t(1-t)}\bigr)\pm i\pi/2,
\qquad h_\pm=-ac_\pm,
\qquad \theta_*=\pi(\tau_*/2-3),
\tag{12}
\]

with the right-half-plane logarithm in \(u\). Equations (2)–(4) imply that (6) continues holomorphically to

\[
\boxed{\mathcal D=\{u:\operatorname{Re}u>0,\ |u|<1\}.}
\tag{13}
\]

An exact representation is

\[
\begin{aligned}
R(u)={}&\frac{\pi2^{J+\tau_*-1}}3
(-1)^{J/2}u^{J+\tau_*-3}
\int_0^1dt\,
t^{J+\tau_*/2-2}(1-t)^{\tau_*/2-2}\\
&\times\int_0^1dq\,q^{\tau_*-5}
\frac{
e^{i\theta_*}\mathcal T_{h_+}\nu_{c_+}(-4u^2t^2)
-e^{-i\theta_*}\mathcal T_{h_-}\nu_{c_-}(-4u^2t^2)
}{2i}.
\end{aligned}
\tag{14}
\]

To prove equality near the origin, diagonalize only the Hermitian matrix at each integer spin, apply the beta integral in (5), insert \((\tau-4)^{-1}=\int_0^1q^{\tau-5}dq\), and use (10). The scalar center in (3) commutes with every matrix, so the exponential twist factor separates into \(L_k^{ac_\pm}e^{c_\pm\mathsf D_k}\). This proves (14) term by term without analytically continuing any eigenvalue label.

For continuation, \(\operatorname{Re}h_\pm\geq a\log(1/\max_K|u|)>0\) and \(|\operatorname{Im}h_\pm|\) is bounded on \(K\). Moreover

\[
e^{D|c_\pm|}
\leq C_{K,D}q^{-D}[t(1-t)]^{-D/2}.
\tag{15}
\]

The \(q\)-endpoint is integrable because \(\tau_*-D>4\), and both beta endpoints are integrable under the same strict inequality. Equations (11) and (15) give an integrable compact majorant of the holomorphic integrand. Dominated integration proves (13) and

\[
\sup_{u\in K}|R(u)|
\leq C_{K,J,\tau_*,a,\eta,D,r}N_r.
\tag{16}
\]

The constant has no additional dependence on \(\dim V\). Rank enters only through the trace-class source norm already visible in \(N_r\). The same proof works on a separable Hilbert space if the operator measure admits a Bochner-integrable operator-norm density against a finite scalar control measure and \(\Nu\) takes values in trace class; those assumptions ensure all products and traces in (7) exist.

The translated upper Wightman tube satisfies \(|u|<1/\sqrt2+1/8<1\) and \(\operatorname{Re}u>0\), so this cluster domain contains every permitted width. The constants, cutoff, matrix size, and logarithmic slope may depend on coupling. A complete physical conclusion still requires the sum over clusters, the omitted spin sector, and the strip-edge identification used in [retarded continuation](retarded-continuation.md).

## Explicit trajectory branch point without a cluster obstruction

The theorem is strictly less restrictive than an assumption of individually holomorphic spin trajectories. Let

\[
\mathsf D(s)=(1-2e^{-s})\sigma_3+\sigma_1,
\qquad
B(s)=\frac{\mathbf1+\sigma_3}{2}.
\tag{17}
\]

At \(s=k\), these are exactly the data of

\[
\Chi=(\sigma_3+\sigma_1)\delta_1-2\sigma_3\delta_{e^{-1}},
\qquad
\Nu(f)=Bf(1),
\]

with \(D=\sqrt2+2\) and \(N_0=1\). Choose \(\tau_*>6+\sqrt2\) and any \(a,\eta>0\). The eigenvalue remainders are

\[
\zeta_\pm(s)=\pm\sqrt{1+(1-2e^{-s})^2}.
\tag{18}
\]

They have square-root branch points at

\[
s=\tfrac12\log2\ \pm i\pi/4+2\pi i n,
\qquad n\in\mathbb Z,
\tag{19}
\]

inside the right half-plane. Their individual spectral coefficients contain

\[
\operatorname{tr}(BP_\pm)
=\frac12\left(1\pm\frac{1-2e^{-s}}\zeta\right),
\qquad \zeta^2=1+(1-2e^{-s})^2,
\]

and diverge at these branch points. Nevertheless, for any function \(f\) holomorphic near the two twists, their sum is

\[
\begin{aligned}
\operatorname{tr}[Bf(\tau\mathbf1+\mathsf D)]
={}&\frac{f(\tau+\zeta)+f(\tau-\zeta)}2\\
&+\frac{1-2e^{-s}}{2\zeta}
\bigl[f(\tau+\zeta)-f(\tau-\zeta)\bigr].
\end{aligned}
\tag{20}
\]

Its limit is \(f(\tau)+(1-2e^{-s})f'(\tau)\). Its Taylor expansion contains only powers of \(\zeta^2\), so the singularity is removable. Equations (2)–(16) simultaneously control the entire spin sum. This is an explicit exact mixing model, not proposed SYM spectral or thermal data.

## Actual vacuum sum calibration

[Homrich–Simmons-Duffin–Vieira, equation (7)](https://arxiv.org/html/2211.13754) give the tree-level sum of squared BPS–BPS–twist-three structure constants, over all relevant families at fixed even spin \(S\):

\[
\sum_\alpha C_\alpha(S)^2
=\frac{\Gamma(S+1)^2}{\Gamma(2S+2)}
\frac{(S+1)(S+3)}3.
\tag{21}
\]

A consequence derived here is the exact moment representation

\[
4^S\sum_\alpha C_\alpha(S)^2
=\frac{(S+1)(S+3)}3
\int_0^1[4t(1-t)]^Sdt.
\tag{22}
\]

Put \(b(t)=4t(1-t)\), \(x(t)=b(t)^2\), and \(S=J+2k\). The right-hand side is the \(k\)-th moment of the order-two functional

\[
\nu_J(f)=\frac13\int_0^1 b(t)^J
\left[(J+1)(J+3)f(x)
+(4J+12)xf'(x)+4x^2f''(x)\right]_{x=x(t)}dt.
\tag{23}
\]

Thus

\[
\|\nu_J\|_{-2}
\leq\frac{J^2+8J+19}{3}
4^J\frac{\Gamma(J+1)^2}{\Gamma(2J+2)}.
\tag{24}
\]

This proof uses a beta integral and the polynomial \((J+1+2x\partial_x)(J+3+2x\partial_x)\). It controls the complete grouped coefficient despite the nontrivial algebraic individual coefficients. Without the displayed factor \(4^S\), the moment support contracts to \([0,1/16]\); the factor is stated explicitly and is not a redefinition of the current observable.

This is a vacuum, tree-level calibration. The exchanged operators carry R charge and have vanishing thermal one-point functions in the symmetric state of the target. Their classical twist is three, outside the \(\tau>4\) interior-integral theorem. Consequently (21) cannot be inserted as the thermal current coefficient in (6). Its useful content is narrower: an actual all-family coefficient has a controlled moment-functional norm even when tracking individual spectral labels is awkward.

## Next physical estimate

For the continuation route, a useful object to bound is now a grouped light-ray mixing operator and its thermal source functional, or equivalently a contour integral such as (1), rather than every individual QSC residue. This retains cancellations at trajectory collisions and the logarithmic terms generated by degeneracy.

Three requirements remain physical rather than supplied by this theorem:

* An exact finite-coupling representation of the relevant R-singlet current-channel twists and thermal coefficients satisfying the operator moment norms, or a different grouped contour bound strong enough for the same domain.
* Control of all clusters and of the infinitely many dimensions at the omitted spins, with a common domain for the entire large-coupling tail.
* Identification of the local planar trace and its continuation with the prescribed integrated physical-strip response.

The theorem removes individual trajectory analyticity as a necessary intermediate demand. It neither proves the positive proposition nor turns known QSC branch points into a negative result. The new derivations have not received a separately commissioned independent review.
