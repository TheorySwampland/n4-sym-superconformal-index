# Complete scalar-phase convergence test

Date: 2026-10-28. Fifth analytic batch. Status: an exact physical reference, a new explicit interior charge target, and a sufficient graded-operator estimate. No uniform signed pressure bound or signed deconfinement theorem has been established at the target radii. The full entry and current report were reread after resumption; the two completed specialist investigations were continued from their saved state.

The actual angular nome gives a complete Macdonald reference with uniformly decaying residual activities at \(t=2/9>e^{-\pi/2}\). The unresolved quantity is its completed nonnormal product trace. The new charge calculation below shows that a full-phase pressure below \(1555/800000\) at this same radius would already refute the proposed entropy equality. The alternative \(t=1/4\) target and its quantitative scalar-phase completion theorem give a larger allowed pressure, but require a different estimate of the low-mode signed trace.

## Original observable

Put \(n=N^2\), fix \(\tau>0\), and retain the original four independent variables

\[
x=r_Ne^{i\theta_x},\qquad
u=te^{i\theta_u},\qquad
v=te^{i\theta_v},\qquad
p=te^{i\theta_p},\qquad
r_N=e^{-\tau/n},\qquad q=xuv/p.
\]

Define the completed signed supremum and its upper pressure by

\[
M_N(t)=\sup_{\boldsymbol\theta\in\mathbb T^4}
|I_N(x,u,v,p)|,\qquad
\mathcal P_\tau(t)=
\limsup_{N\to\infty}\frac1n\log(1+M_N(t)).
\tag{1}
\]

The gauge integral is completed before taking the supremum. The original \(SU(N)\) subtraction, the dependent fugacity \(q\), all regular modes, and all four coefficient variables remain present.

For an original coefficient \(c_N(a)\), the legal four-dimensional Cauchy formula gives

\[
|c_N(a)|\le M_N(t)
\exp\left(\frac{\tau a_1}{n}
+\beta(a_2+a_3+a_4)\right),
\qquad \beta=-\log t.
\tag{2}
\]

Writing \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\), summing (2) over a fixed local window and then shrinking that window proves

\[
s_+(\alpha)\le \beta H(\alpha)+\mathcal P_\tau(t).
\tag{3}
\]

There are only polynomially many lattice points in the window. The scalar cost in (2) is bounded in the logarithm and vanishes after division by \(n\). Thus (3) respects the original order of limits and is an upper bound on the absolute values of already-signed coefficients.

## Exact reference at \(t=2/9\)

The complete derivation is in [scalar-uniform-projection.md](scalar-uniform-projection.md). Use the actual complex \(p\) as the Macdonald parameter, and set

\[
a_m=\frac{1-x^m}{1-p^m},\qquad
b_m=\frac{x^m-p^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\]

The exact physical letter index splits as

\[
f_m=b_m+a_mH_m.
\]

With no phase specialization, the full \(SU(N)\) index satisfies

\[
D_N(x)I_N
=R_N(p,x)e^{-G}\,
\operatorname{Tr}^{\mathrm{comp}}\!\left(C_N(p,x)T_H\right),
\tag{4}
\]
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
R_N(p,x)=\frac{(px;p)_\infty}{(px^N;p)_\infty},
\qquad
G=\sum_{m\ge1}\frac{a_mH_m}{m}.
\]

The source substitution is diagonal in power sums:

\[
T_Hp_\nu=H_\nu p_\nu,\qquad
H_\nu=\prod_m H_m^{\nu_m}.
\]

The rank operator is diagonal in the Macdonald basis with multipliers

\[
d_{N,\lambda}(p,x)=
\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}{1-p^jx^{N-i}},
\qquad \ell(\lambda)\le N,
\tag{5}
\]

and zero on longer partitions. The completion in (4) is fixed by the original marked integral; absolute convergence of the unrestricted shape sum is not assumed.

For every physical phase,

\[
|H_m|\le B(t^m)\le B(t)^m,\qquad
B(t)=\frac{3t+t^2}{1-t}.
\tag{6}
\]

The explicit sufficient activity range is \(t<\sqrt5-2\). In particular,

\[
\boxed{t=\frac29,\qquad |H_m|\le\rho^m,\qquad
\rho=\frac{58}{63}<1.}
\tag{7}
\]

The same note proves, uniformly over the entire phase torus and all partition degrees,

\[
|d_{N,\lambda}|\le K_t^N,\qquad
K_t=2\prod_{j\ge1}\frac{1+t^j}{1-t^j},\qquad
\log K_{2/9}\le\log2+\frac{36}{49}.
\tag{8}
\]

Both \(R_N\) and \(R_N^{-1}\) are bounded by constants depending only on \(t\), while

\[
|G|\le\frac{18}{7}\log\frac{63}{5},\qquad
\bigl|\log|D_N(x)|\bigr|=O_\tau(N\log(N+1)).
\tag{9}
\]

Consequently the pressure (1) at \(t=2/9\) equals the upper pressure of the completed product trace in (4). The factors carrying the exact scalar normalization and \(SU(N)\) subtraction have uniformly subquadratic cost in both directions.

Equations (7) and (8) are separate spectral estimates. At generic complex \(p,x\), the two operators have different diagonalizing bases. Multiplying their eigenvalue bounds does not bound their product trace. This is the remaining analytic problem, not an established convergence theorem.

## A native interior charge target

The pinned [dressing geometry](../../n4-sym-index-dressed-entropy/work/geometry.md), equations (9)–(11), was read at commit \(\texttt{fa83ee2}\). Its exact plateau applies for every \(s>1\), independently of any index theorem:

\[
\alpha=(a_1,B,B,0),\qquad
B=\frac{s^3-s}{2},\qquad a_1\ge\frac{s^3}{2},
\]
\[
\widehat s_{\mathrm{dress}}(\alpha)
=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\tag{10}
\]

Choose

\[
s=\frac{21}{20},\qquad
\boxed{\alpha_\dagger=
\left(1,\frac{861}{16000},\frac{861}{16000},0\right).}
\tag{11}
\]

The exact maximizing core and dressing are

\[
b_\dagger=
\left(\frac{881}{1600},\frac{41}{1600},\frac{41}{1600},
\frac{451}{16000},\frac{451}{16000}\right),
\qquad
r_\dagger=\left(\frac{6739}{16000},0,0,0,0\right).
\tag{12}
\]

The core has

\[
A(b_\dagger)=\frac{1763}{2560000}>0,\qquad
\pi(b_\dagger)=
\left(\frac{9261}{16000},
\frac{861}{16000},\frac{861}{16000},0\right).
\]

Its five components are positive and satisfy the exact sheet equation. The positive first-electric displacement puts (11) strictly beyond onset. The pinned domain characterization
\(\mathscr D=\{\alpha_i>0,\ \alpha_i+\alpha_4>0,\ i=1,2,3\}\)
also puts it strictly inside the original four-dimensional domain. Formula (10) therefore gives

\[
\boxed{\widehat s_{\mathrm{dress}}(\alpha_\dagger)
=\frac{\pi\sqrt{1763}}{800},\qquad
H(\alpha_\dagger)=\frac{861}{8000}.}
\tag{13}
\]

There is a strict rational gap at the reference radius:

\[
\boxed{
\frac{\pi\sqrt{1763}}{800}
-\frac{861}{8000}\log\frac92
>\frac{1555}{800000}.}
\tag{14}
\]

For a direct certificate, use
\(\pi>157/50\), \(\sqrt{1763}>419/10\), and
\(\log(9/2)<151/100\). They give respectively

\[
\frac{\pi\sqrt{1763}}{800}>
\frac{131566}{800000},\qquad
\frac{861}{8000}\log\frac92<
\frac{130011}{800000}.
\]

The logarithm bound follows from \(\log3<11/10\) and \(\log2>69/100\). The first is certified by the exponential Taylor sum through degree five at \(11/10\); the second follows from the first three positive terms of
\(2\operatorname{arctanh}(1/3)=\log2\).
Only exact rational arithmetic is needed.

Combining (3) and (14) proves the conditional implication

\[
\boxed{
\mathcal P_\tau(2/9)<\frac{1555}{800000}
\quad\Longrightarrow\quad
s_+(\alpha_\dagger)<
\widehat s_{\mathrm{dress}}(\alpha_\dagger).}
\tag{15}
\]

Thus a small positive uniform pressure bound would suffice; zero pressure is stronger than necessary. The geometric computation and implication (15) are complete. Their antecedent has not been proved.

## A sufficient graded-operator estimate

The missing operator estimate can be specified without assuming positive normality. Equip homogeneous symmetric functions of degree \(D\) with the ordinary Hall inner product, so that

\[
\langle p_\nu,p_\mu\rangle_{\mathrm{Hall}}
=\delta_{\nu\mu}z_\nu.
\]

Let \(C_{N,D}\) be the degree-\(D\) block of the exact rank operator in (4). Its dimension is the partition number \(\mathrm p(D)\). Equation (7) gives the genuine operator-norm bound

\[
\|T_H|_D\|_{\mathrm{Hall}}\le\rho^D.
\tag{16}
\]

Suppose, as an additional estimate still to be proved, that uniformly over the full physical phase torus and every \(D\ge0\),

\[
\|C_{N,D}\|_{\mathrm{Hall}}
\le\exp(a_N+\sigma_ND),\qquad
a_N\ge0,\qquad
\delta_N=\log(63/58)-\sigma_N>0.
\tag{17}
\]

Then

\[
\sum_{D\ge0}
\left|\operatorname{Tr}_D(C_NT_H)\right|
\le e^{a_N}\sum_{D\ge0}\mathrm p(D)e^{-\delta_ND}
=e^{a_N}\prod_{k\ge1}(1-e^{-k\delta_N})^{-1}.
\tag{18}
\]

This convergent degree sum equals the prescribed completion. To see this, insert a degree marker \(z\), replacing \(H_m\) by \(z^mH_m\). The original marked integral is analytic for \(|z|<63/58\), since its entire regular source converges absolutely there at fixed rank. The sum in (18), with its marker, is analytic for \(|z|<e^{\delta_N}\). Both agree coefficientwise near zero, and both disks contain \(z=1\); analytic continuation therefore identifies their values there.

The elementary bound

\[
\log\prod_{k\ge1}(1-e^{-k\delta})^{-1}
=\sum_{\ell\ge1}\frac1{\ell(e^{\ell\delta}-1)}
\le\frac{\pi^2}{6\delta}
\]

now gives the full-index conclusion

\[
\boxed{
\mathcal P_\tau(2/9)
\le\limsup_N
\left(\frac{a_N}{N^2}
+\frac{\pi^2}{6N^2\delta_N}\right).}
\tag{19}
\]

In particular, \(a_N=o(N^2)\) and \(N^2\delta_N\to\infty\) would prove zero pressure. More generally, an upper bound in (19) below \(1555/800000\) would suffice for (15). A fixed \(\sigma<\log(63/58)\), together with a subquadratic prefactor, is one simpler sufficient case.

The deduction (17)–(19) is rigorous, but (17) is unproved. The rank-multiplier estimate (8) does not imply it. This identifies a concrete norm-growth budget for the next operator calculation while keeping the complete physical source and its prescribed completion.

## Relation to the quarter-radius test

The independent [scalar-phase analysis](scalar-phase-uniformity.md) gives the larger geometric tolerance

\[
t=\frac14,\qquad
\alpha_0=\left(1,\frac{33}{125},\frac{33}{125},0\right),
\]
\[
\widehat s_{\mathrm{dress}}(\alpha_0)
-H(\alpha_0)\log4
=\frac{\pi\sqrt{143}}{50}-\frac{66}{125}\log4
>\frac{203}{25000}.
\tag{20}
\]

At this radius the elementary reference bound (6) is \(B(1/4)=13/12>1\), so (7) is unavailable. This does not prove that the actual residual trace grows.

The complete [phase-completion theorem](scalar-uniformity-cover.md) supplies another exact route. Suppose an actual signed estimate holds on a scalar set \(E_N\), uniformly on the entire transverse phase torus:

\[
\sup_{\theta_x\in E_N,\ \boldsymbol\theta_\perp}
\frac1n\log(1+|I_N|)\le\epsilon_N,\qquad
\mu_N=|\mathbb T\setminus E_N|.
\tag{21}
\]

For \(c=\frac14\log(1/t)\) and the explicit normalized-index outer growth constant

\[
A_N=2G(\sqrt t)+O_t(\log N/N),\qquad
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2},
\]

that theorem proves

\[
\frac1n\log(1+M_N(t))
\le\epsilon_N+O_\tau(\log N/N)
+2A_N\sqrt{\frac{3N\mu_N}{2\pi c}}.
\tag{22}
\]

Hence \(\epsilon_N\to0\) and \(\mu_N=o(1/N)\) suffice for zero pressure. At \(t=1/4\), the bounds \(A_t<23\) and \(c>1/4\) show that

\[
\limsup_N\epsilon_N\le10^{-3},\qquad
\limsup_NN\mu_N\le10^{-8}
\tag{23}
\]

would imply pressure below \(79/10000<203/25000\), settling the conditional target (20). No full-transverse good-set bound satisfying (23) has been obtained. The theorem fills a sufficiently small uncontrolled scalar set; it does not estimate the signed trace on the good set.

## Established range and remaining gap

The available exact phase information does not yet cover either target torus.

* At \(t=1/4\), the complete transverse torus has zero upper pressure at the scalar roots of orders one, two, and three, and uniformly on shrinking arcs about them. The exact real-energy criterion at boundary mode phase \(0<\phi\le\pi\) is \(t^m\le\tan(\phi/8)\). Already the quarter roots fail that criterion at both target radii. The resulting positive first-mode real energy is an obstruction to that comparison, not a positive lower bound for the signed index.
* Absolute occupation bounds fail even where the actual signed problem is stable. At \(x=r_N,\ u=v=-t,\ p=t,\ q=r_Nt\), the first activity tends to \(-4t/(1-t)^2\), whose modulus exceeds one for \(t>3-2\sqrt2\). At the quarter-radius antipodal point \(x=-1,\ u=v=i/4,\ p=q=1/4\), one has \(|h_1|=10/9\) despite zero signed upper pressure. These examples rule out an absolute-activity shortcut; they do not establish deconfinement.
* The full physical source obeys \(\operatorname{Re}(1-h_m)>0\) for \(t<\sin(\pi/8)\), including both targets. No complete complex-scalar trace contraction follows from this accretivity alone. The completed Fock investigation did not produce such a theorem.
* The inherited original-coefficient lower theorem does give an actual positive signed pressure for \(t\) sufficiently close to one. For any valid sufficiently large onset parameter \(s_0\), its precise threshold is
    \[
    -\log t<
    \frac{\pi}{2s_0}\sqrt{\frac{3s_0-1}{s_0+1}}.
    \]
    The [signed lower-bound derivation](scalar-uniformity-lower.md) retains all integer ranks and the original coefficients. Its input supplies no explicit numerical onset threshold, and cannot be extrapolated to \(s\downarrow1\). It therefore neither excludes nor establishes the proposed small-radius convergence at \(t=2/9\) or \(t=1/4\).

The completed fifth-batch result is the explicit physical trace reduction, its native charge and gap (11)–(15), and the sufficient norm budget (17)–(19), together with the separate quarter-radius phase-completion target. Neither an actual signed good-set bound in this range nor a physical signed obstruction before it has been found. The completed nonnormal trace, rather than its separate spectra or a modulus saddle, remains the next object requiring evaluation.
