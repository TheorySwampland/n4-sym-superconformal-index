# Mixed-chamber complement obstruction

Date: 2026-10-23. The physical mixed chamber already has a quadratic-rank logarithmic divergence in the diffuse total variation of its deficit-zero density. This holds for \(|t|=e^\delta\), \(|u|=e^{-\lambda\delta}\), \(0<\lambda\le1/2\), uniformly as \(\delta\downarrow0\). It rules out replacing the logarithmic complement allowance in [mixed finite prefix](double-scalar-mixed-prefix-core.md), equation (19), by a regulator-uniform absolute estimate. A signed complement estimate or a recombination before taking absolute values is still possible.

The construction is the mixed-radius extension of the three-cluster obstruction in [two-scalar exterior](double-scalar-exterior.md), equations (19)–(28). It applies to the actual \(D=0\) term of [mixed-chamber row current](double-scalar-mixed-chamber-row-current.md), equation (9), with the full physical wheel, source, and abelian division retained. It is not an assertion about the signed value of that term.

## Physical setting

Fix a scalar phase \(\alpha\) such that

\[
k\alpha\notin2\pi\mathbb Z\qquad(1\le k\le4).
\tag{1}
\]

It may be chosen arbitrarily close to \(2\pi/3\). Fix \(\beta>0\), choose the original transverse radii and phases \(w,p\), and set

\[
t=e^{\delta+i\alpha},\qquad
u=e^{-\lambda\delta+i\alpha},\qquad
q=\frac{tuw}{p},\qquad 0<\lambda\le\frac12.
\tag{2}
\]

The transverse variables \(w,p\) remain fixed. Assume their boundary values at \(\delta=0\) obey a strict source margin. Then, for a sufficiently small \(\delta_0>0\),

\[
|w|,|p|,|q|\le e^{-c\beta},\qquad
0<\delta<\delta_0,
\tag{3}
\]

uniformly in \(\lambda\). Constants below may depend on these fixed data and \(\alpha,\beta\), but are independent of \(N,\delta,\lambda\).

Use the physical pair kernel and source

\[
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\tag{4}
\]

\[
R_N(Z)=\sum_{j\ge1}\frac{g_j}{j}p_j(Z)p_{-j}(Z),\qquad
g_j=(1-t^j)(1-u^j)
\frac{w^j-p^j-q^j+(pq)^j}{(1-p^j)(1-q^j)}.
\tag{5}
\]

The actual deficit-zero measure, with insertion one, is

\[
d\nu^{(0)}_{N,\delta}
=\frac{c(t,u)^N}{N!}\prod_{a<b}Q_{t,u}(z_a/z_b)
e^{R_N(Z)}\prod_a\frac{d\theta_a}{2\pi},\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
\tag{6}
\]

Both scalar phases, and their product phase, stay away from one by (1), so \(|c(t,u)|\) has positive upper and lower bounds. The physical source is normally convergent on the actual gauge torus. Reducing \(\delta_0\) using (3) gives

\[
\sum_{j\ge1}\frac{|g_j|}{j}\le C_\beta,
\qquad
|\operatorname{Re}R_N(Z)|\le C_\beta N^2.
\tag{7}
\]

For example, absorb the possible \(e^{j\delta}\) growth from \(1-t^j\) into the spare exponential decay in (3), then bound the remaining denominators by \((1-e^{-c\beta j})^{-2}\). No scalar inversion or modification of \(q=tuw/p\) is used.

## Cluster lower bound

Let \(N=4m\). Put \(m,2m,m\) eigenvalues in three arcs

\[
\theta_{a,j}=a\alpha+\delta x_{a,j},\qquad
0\le a\le2,\qquad |x_{a,j}|\le1,
\tag{8}
\]

with occupancies \(n_0=m,n_1=2m,n_2=m\). For all sufficiently small \(\delta\), the following lower bounds hold uniformly on those arcs:

\[
\begin{aligned}
|Q_{t,u}(e^{i\delta(x-y)})|
&\ge c_\alpha\delta^2|x-y|^2,
&&\text{within one cluster},\\
|Q_{t,u}(e^{i\alpha+i\delta(x-y)})|
&\ge c_\alpha\delta^{-2},
&&\text{between adjacent clusters},\\
|Q_{t,u}(e^{2i\alpha+i\delta(x-y)})|
&\ge c_\alpha\delta,
&&\text{between the endpoint clusters}.
\end{aligned}
\tag{9}
\]

For the first line, the two vector factors supply \(\delta^2|x-y|^2\), and the wheel factors stay bounded below. For the second line, exactly one denominator for each scalar has phase near zero and modulus at most \(C\delta\); all four numerator factors stay bounded below by (1). For the third line, the physical product wheel supplies one small numerator. Its radial distance gives the uniform lower bound

\[
\left|1-e^{(1-\lambda)\delta+i\delta(x-y)}\right|
\ge e^{(1-\lambda)\delta}-1
\ge\frac\delta2.
\tag{10}
\]

The other wheel factor and the vector factors stay bounded below. Upper bounds on all remaining denominator factors are fixed. These arguments require \(3\alpha\ne0\) modulo \(2\pi\): precisely at the cubic phase extra wheel zeros change the cluster degree. A fixed noncubic phase arbitrarily close to it is sufficient here.

The exact powers from (9) are

\[
\begin{array}{c|c}
\text{factor}&\text{power of }\delta\\\hline
\text{within-cluster vector factor}&6m^2-4m\\
\text{two adjacent scalar denominators}&-8m^2\\
\text{physical wheel between endpoints}&m^2\\
\text{angular measure}&4m.
\end{array}
\tag{11}
\]

Their sum is \(-m^2\).

To control all factors uniformly in rank, restrict the \(x\) coordinates in a cluster of size \(n\) to disjoint intervals of width \(c/n\) about an equally spaced grid. Then

\[
|x_i-x_j|\ge c\frac{|i-j|}{n},\qquad
\prod_{i<j}\left(\frac{j-i}{n}\right)^2
\ge e^{-Cn^2}.
\tag{12}
\]

The second estimate follows by writing the numerator as \((\prod_{j=1}^{n-1}j!)^2\), or by the elementary bound \(\sum_{d=1}^{n-1}(n-d)\log(n/d)\le Cn^2\). The normalized interval volumes and \(1/N!\) cost at most \(e^{-CN\log(N+1)}\) after their explicit \(\delta^N\) factor. Combining (7)–(12) proves, on the resulting cluster set \(\mathcal D_\delta\),

\[
\boxed{
\int_{\mathcal D_\delta}|d\nu^{(0)}_{N,\delta}|
\ge
\exp\left[
\frac{N^2}{16}\log\frac1\delta
-C_{\beta,\alpha}N^2-CN\log(N+1)
\right],\qquad N\in4\mathbb N.
}
\tag{13}
\]

The constants are uniform for \(0<\delta<\delta_0\) and \(0<\lambda\le1/2\). Thus (13) holds directly for every sequence \(\delta_N\downarrow0\), including \(\delta_N=N^{-a}\) for any fixed \(a>0\); its leading lower bound is then \((a/16)N^2\log N-O_{\beta,\alpha}(N^2)\). It also holds for the slower scales used with a growing deficit cutoff.

## Complement and normalization

For \(\alpha\) close enough to \(2\pi/3\), the three cluster centers have a fixed positive mutual separation. A sufficiently short fixed gauge arc contains at most \(N/2\) particles, so \(\mathcal D_\delta\) belongs to the diffuse region of every clump cover whose majority threshold is \(1-\kappa>1/2\). This remains true after simultaneous gauge rotation.

Saturate \(\mathcal D_\delta\) under that rotation. Both the density and this enlarged event depend only on ratios. The common rotation therefore factors with normalized volume one; passing to the original \(SU(N)\) trace quotient does not remove the lower bound. The single abelian division has modulus bounded above and below at these fixed phases:

\[
I_1^U=c(t,u)\exp\left(\sum_{j\ge1}\frac{g_j}{j}\right).
\tag{14}
\]

It changes only the fixed constant in (13). The source stays at the original rank \(N\), and no auxiliary height or new Fourier trace is introduced.

The same construction can also be placed in a chemical complement by fixing admissible transverse phases there; (7) still holds. Consequently the obstruction is not peculiar to the exact dominant chemical point. For a chemical-phase integral rather than a pointwise estimate, thicken the scalar phases in (2) by \(O(\delta)\) and use a fixed small transverse neighborhood. The bounds (9) persist, and the additional chemical volume costs only \(O(\log(1/\delta))\), not \(O(N^2\log(1/\delta))\).

Every finite pressure level and every fixed-temperature regular-source action gap are \(O_\beta(N^2)\). Equation (13) exceeds them as \(\delta_N\to0\). An extra fixed chemical or gauge filter whose modulus on a subregion of this construction has a lower bound \(e^{-C_\beta N^2-o(N^2\log(1/\delta_N))}\) does not change that conclusion. This conditional statement does not assume a lower bound for an arbitrary insertion with zeros.

The inward Cauchy determinant bound in mixed-chamber-row-current (17) is fully compatible with (13): it controls the reference determinant, whereas the physical row insertion retains the second scalar and wheel responsible for (9). There is therefore no regulator-uniform replacement of the full physical diffuse total variation by that determinant norm alone. Any successful growing-prefix proof must keep signed cancellation across this cluster region, or recombine exact terms before estimating their modulus. The result does not rule out either route and gives no lower bound on a signed mixed-chamber period.
