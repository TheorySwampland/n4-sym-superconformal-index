# Joint-rank charge projection at the pure-vector self weight

Date: 2026-10-25. Batch 41. The exploration entry was reread in full. This note treats a genuinely joint limit of the sector size \(m\) and determinant charge \(N\). At the pure-vector self weight, it proves a Gaussian loss relative to the unprojected Hilbert–Schmidt bound when \(N=o(m)\), including a bound that sums every reverse degree at the small fixed weight used in batch 39. It also records an exact phase-preserving fixed-width limit. These results do not bound the complete physical self weight or establish the original entropy proposition. No numerical computation or finite-rank extrapolation is used.

## Projection and vacuum floor

Fix

$$
p=\frac9{10}-\frac i4,\qquad s=|p|,\qquad
\phi_m(p)=(p;p)_m,\qquad
W_{m,p}(U)=\prod_{i,j=1}^m(1-pu_i/u_j)^{-1}.
\tag{1}
$$

Let \(R=(N^m)\). The exact character projection from [batch 39](global-fredholm-projected-norm-39.md) gives

$$
A_{m,N}:=\|Q'_R[p]\|_0^2
=\|\Pi_{-N}(\phi_mW_{m,p})\|_2^2,
\qquad
U_m:=|\phi_m(p)|^2 Z_m^{\mathrm{ph}}(p),
\tag{2}
$$

where

$$
Z_m^{\mathrm{ph}}(p)=\int_{U(m)}|W_{m,p}(U)|^2\,dU.
$$

Thus \(A_{m,N}\le U_m\). The trivial character has coefficient one in \(\phi_mW_{m,p}\), and it belongs to every cutoff, so

$$
\boxed{A_{m,N}\ge1.}
\tag{3}
$$

In the matrix notation of [batch 40](global-fredholm-degree-projection-40.md), \(C_{R,0}(W_{m,p})=1/\phi_m(p)\). The charge projection therefore cannot make the absolute projected Hilbert–Schmidt norm \(e^{-cm^2}\) for any \(c>0\). The relevant question is its size relative to the unprojected norm, which can itself have positive area pressure.

## Finite lower bound for the unprojected norm

The required positive lower pressure has a direct finite-rank proof:

$$
\boxed{
Z_m^{\mathrm{ph}}(p)
\ge\frac1{m!}
\exp\left[
\frac{m(m-1)}5
+m\left(-2\log|1-p|-1+\log2\right)
\right].
}
\tag{4}
$$

Use the Weyl integral and change its flat product measure to \(m\) independent samples from

$$
d\mu(e^{i\theta})=(1+\cos\theta)\frac{d\theta}{2\pi}.
\tag{5}
$$

Its moments are \(u_1=1/2\) and \(u_k=0\) for \(k\ge2\). Consequently

$$
\mathbb E_\mu|\operatorname{Tr}U^k|^2
=m+m(m-1)|u_k|^2.
$$

The expectation of the logarithm of the squared Weyl determinant is

$$
\mathbb E_{\mu^{\otimes m}}\log|\Delta(U)|^2
=-\frac{m(m-1)}4.
$$

The relative entropy of \(\mu\) with respect to flat circle measure is \(D(\mu\|\mathrm{flat})=1-\log2\). One direct evaluation uses

$$
\log(1+\cos\theta)
=-\log2+
2\sum_{k\ge1}\frac{(-1)^{k-1}}k\cos(k\theta)
$$

in its integrable Fourier sense. The density in (5) selects only its constant and first harmonic.

The source contribution has expectation

$$
-2m\log|1-p|+\frac{2\Re p}{4}m(m-1)
=-2m\log|1-p|+\frac9{20}m(m-1).
$$

Jensen's inequality after the change of measure now gives (4). All logarithmic terms are integrable under (5), including the density zero at one point and the Weyl coincidences. Every source mode is retained; the higher empirical moments vanish only in the selected trial measure.

Write

$$
c_p=-2\log|1-p|-1+\log2=\log(800/29)-1>\frac15.
\tag{6}
$$

The last inequality follows, for example, from \(800/29>8>e^{6/5}\). In particular, (4) proves

$$
\liminf_{m\to\infty}m^{-2}\log Z_m^{\mathrm{ph}}(p)\ge\frac15
\tag{7}
$$

without importing a large-deviation theorem.

## Rectangular retention at joint rank

Define the exact retained fraction

$$
\mathcal R_{m,N}=\frac{A_{m,N}}{U_m}\in(0,1].
\tag{8}
$$

The contingency-table estimate from [batch 37](global-fredholm-complex-rectangle-37.md) gives

$$
A_{m,N}\le {N+m-1\choose N}^{m}.
$$

Combining it with (4) yields the finite bound

$$
\boxed{
\mathcal R_{m,N}
\le
\frac{m!}{|\phi_m(p)|^2}
{N+m-1\choose N}^{m}
\exp\left[-\frac{m(m-1)}5-mc_p\right].
}
\tag{9}
$$

Let

$$
H(a)=(1+a)\log(1+a)-a\log a,\qquad H(0)=0.
\tag{10}
$$

The elementary binomial entropy bound and the already certified \(|\phi_m(p)|>9/100\) imply

$$
\log\mathcal R_{m,N}
\le m^2\left[H(N/m)-\frac15\right]
+m\log m+m(1/5-c_p)+2\log(100/9).
\tag{11}
$$

This applies to simultaneous growth of both ranks. If \(N=o(m)\), including sequences \(N\to\infty\), then (3) and the same entropy estimate prove

$$
\boxed{
\frac1{m^2}\log A_{m,N}\longrightarrow0,
\qquad
\limsup\frac1{m^2}\log\mathcal R_{m,N}\le-\frac15.
}
\tag{12}
$$

At a fixed aspect \(m/N\to\kappa\), equation (11) gives the upper retention rate \(H(1/\kappa)-1/5\). A simple explicit far-aspect consequence is

$$
\boxed{
\mathcal R_{m,N}
\le(100/9)^2
\exp\left[-\frac{299}{10240}m^2\right],
\qquad m\ge\max(32N,256).
}
\tag{13}
$$

Indeed, \(\log(1+a)\le a\) and \(\log2<7/10\) give

$$
H(1/32)<\frac{145}{1024},
\qquad
\frac15-\frac{145}{1024}=\frac{299}{5120}.
$$

For \(m\ge256\), \(\log m/m\) is decreasing and \(\log256<28/5<299/40\), so \(m\log m\le(299/10240)m^2\). Apply these bounds in (11), dropping the helpful negative linear term.

This relative Gaussian loss does not contradict the fixed-rank limit \(N\to\infty\), where the retained fraction tends to one. The two statements concern different joint regimes.

## Degree-aware finite bound

The charge restriction can also be retained at positive reverse degree. Put \(d=mN\), and use the exact pure-weight matrix from batch 40:

$$
C^N_{d+j,j}(W_{m,p})_{\lambda\mu}
=\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{K_{\lambda,\tau+R}(p)K_{\mu\tau}(p)}
{b_{\tau+R}(p)}.
\tag{14}
$$

Let \(\mathfrak p(j)\) be the number of partitions of \(j\), and set \(c=9/100\). For all \(m,N\ge1\) and \(j\ge0\),

$$
\boxed{
\begin{aligned}
\|C^N_{d+j,j}(W_{m,p})\|_{\mathrm{HS}}^2
\le{}&
\mathfrak p(j)^2c^{-2(1+\sqrt{2j})}\\
&\times
\exp\left\{m^2
\left[
H\left(\frac Nm+\frac j{m^2}\right)
+H\left(\frac j{m^2}\right)
\right]\right\}.
\end{aligned}
}
\tag{15}
$$

Here the comparison is applied to the exact signed coefficient vectors in (14), after their Hall–Littlewood projection.

To prove (15), let \(\nu\) be any partition of length at most \(m\), padded by zeros. Positivity of the Kostka–Foulkes coefficients gives

$$
\|Q'_\nu[p]\|_0^2
\le\|h_\nu\|_0^2
\le\prod_{i=1}^m{\nu_i+m-1\choose\nu_i}
\le\exp\left[m^2H(|\nu|/m^2)\right].
\tag{16}
$$

The middle bound counts nonnegative matrices with the prescribed row sums and drops their column constraints. The final bound uses
\(\log{\nu_i+m\choose\nu_i}\le mH(\nu_i/m)\), followed by concavity of \(H\).

Each summand in (14) is a rank-one matrix. Its two coefficient-vector norms are bounded by (16), with \(\nu=\tau+R\) and \(\nu=\tau\). There are at most \(\mathfrak p(j)\) summands. The partition \(\tau\) has at most \(\sqrt{2j}\) distinct positive parts, so \(\tau+R\) has at most \(1+\sqrt{2j}\) distinct parts, including the shifted zeros. The bound \(|\phi_k(p)|>c\) therefore gives

$$
|b_{\tau+R}(p)|^{-1}\le c^{-(1+\sqrt{2j})}.
$$

The Hilbert–Schmidt triangle inequality, followed by squaring, proves (15).

The elementary partition estimate

$$
\mathfrak p(j)\le e^{\pi\sqrt{2j/3}}
\tag{17}
$$

is sufficient here. For \(j>0\), it follows from the partition generating product and
\(\log\prod_{k\ge1}(1-e^{-tk})^{-1}\le\pi^2/(6t)\), optimized over \(t>0\); \(j=0\) is immediate.

As one consequence, whenever \(N=o(m)\) and \(J=o(m^2)\),

$$
\boxed{
\frac1{m^2}
\log\left[
\sum_{j=0}^{J}
\|C^N_{d+j,j}(W_{m,p})\|_{\mathrm{HS}}^2
\right]\longrightarrow0.
}
\tag{18}
$$

The upper bound follows from (15)–(17), uniformly for \(j\le J\). The lower bound is the vacuum entry \(1/\phi_m(p)\). Thus a whole growing low-reverse band has zero area rate, even though the unprojected norm has the positive lower pressure (7).

## Summation over every reverse degree

Let

$$
\mathscr S_N(z)=
\sum_{j\ge0}z^j
\|C^N_{d+j,j}(W_{m,p})\|_{\mathrm{HS}}^2,
\qquad
\mathscr B_m(z)=\int|W_{m,p}|^2W_{m,z}\,dU.
\tag{19}
$$

These are the projected and unprojected quantities from batch 40. For \(0\le z<t^2<1\), define the finite rank-independent constant

$$
\mathcal C(z,t)
=\sum_{j\ge0}
\left(\frac z{t^2}\right)^j
\mathfrak p(j)^2c^{-2(1+\sqrt{2j})}.
\tag{20}
$$

It is finite by (17). Then

$$
\boxed{
\mathscr S_N(z)
\le\mathcal C(z,t)
\exp\left\{
m^2\left[H(N/m)-2\log(1-t)\right]
\right\}.
}
\tag{21}
$$

This bound sums every reverse degree. To see it, use the subadditivity \(H(a+b)\le H(a)+H(b)\), followed by the elementary Legendre inequality

$$
H(b)\le-\log(1-t)-b\log t.
$$

In (15), the factor involving \(j\) is then at most \(t^{-2j}(1-t)^{-2m^2}\), and the remaining sum is (20). If an explicit scalar upper bound for (20) is desired, put

$$
q=z/t^2,\qquad
K=2\pi\sqrt{2/3}+2\sqrt2\log(1/c).
$$

For \(0<q<1\), completing the square yields

$$
\mathcal C(z,t)
\le
\frac{c^{-2}}{1-\sqrt q}
\exp\left[\frac{K^2}{-2\log q}\right].
\tag{22}
$$

The constant can be large; its independence of \(m,N\) is the relevant fact.

At the actual auxiliary reverse weight of batch 39, take

$$
z_0=\frac4{1125},\qquad t=\frac1{16},
\qquad z_0<t^2=\frac1{256}.
$$

Since \(-2\log(15/16)\le2/15\), (21) gives

$$
\mathscr S_N(z_0)
\le\mathcal C(z_0,1/16)
\exp\left[m^2\left(H(N/m)+\frac2{15}\right)\right].
\tag{23}
$$

The Cauchy sum \(W_{m,z_0}\) is pointwise at least one, so \(\mathscr B_m(z_0)\ge Z_m^{\mathrm{ph}}\). Combining (4) and (23) proves the finite retention estimate

$$
\boxed{
\frac{\mathscr S_N(z_0)}{\mathscr B_m(z_0)}
\le
\mathcal C(z_0,1/16)\,m!\,
\exp\left[
m^2\left(H(N/m)-\frac1{15}\right)
+m(1/5-c_p)
\right].
}
\tag{24}
$$

Consequently, in the genuinely joint regime \(N=o(m)\),

$$
\boxed{
\limsup\frac1{m^2}
\log\frac{\mathscr S_N(z_0)}{\mathscr B_m(z_0)}
\le-\frac1{15}.
}
\tag{25}
$$

A fixed-aspect version is also explicit. The same logarithmic inequalities give
\(H(1/128)<3781/81920<3/64\), so \(1/15-H(1/128)>19/960\). For \(m\ge1024\), \(\log m/m\le19/1920\). Thus

$$
\boxed{
\frac{\mathscr S_N(z_0)}{\mathscr B_m(z_0)}
\le\mathcal C(z_0,1/16)e^{-19m^2/1920},
\qquad m\ge\max(128N,1024).
}
\tag{26}
$$

This is an actual bound on the full reverse-degree projected norm in a joint-rank regime. It coexists with the fixed-\(m,N\), \(z\uparrow1\) theorem from batch 40, where the ratio instead tends to one. Neither limit can be substituted for the other.

## Exact fixed-width limit

The transpose suggestion has a complete phase-preserving answer at \(N=1\). No numerical evidence is needed. Since \(P_{(1^m)}=e_m\),

$$
Q'_{(1^m)}[X;p]=\phi_m(p)e_m[X/(1-p)].
$$

Power-sum orthogonality therefore gives

$$
\boxed{
A_{m,1}
=|\phi_m(p)|^2[z^m]
\exp\sum_{k\ge1}\frac{z^k}{k|1-p^k|^2}
=|\phi_m(p)|^2[z^m]
\prod_{a,b\ge0}(1-zp^a\overline p^{\,b})^{-1}.
}
\tag{27}
$$

Separate the factor \((a,b)=(0,0)\), writing the product as \((1-z)^{-1}A(z)\). The remaining product is holomorphic on \(|z|<1/s\), which strictly contains the closed unit disk. Hence
\([z^m](1-z)^{-1}A(z)\to A(1)\), with a geometric error on any circle \(1<R<1/s\). The convergent \(\phi_m\) factors cancel the two axes of \(A(1)\), giving

$$
\boxed{
\lim_{m\to\infty}A_{m,1}
=\prod_{a,b\ge1}(1-p^a\overline p^{\,b})^{-1}
\in(0,\infty).
}
\tag{28}
$$

The product is real and positive: off-diagonal factors pair with their complex conjugates, while diagonal factors are \(1-s^{2a}>0\). Thus the width-one rectangular norm is uniformly bounded in \(m\), with its complete complex phase retained in the exact limit.

This does not prove a bound \(\exp(C(p)N^2)\) uniform in \(m\) for general \(N\). [Macdonald duality, §3](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf) identifies \(\omega Q'_{(N^m)}\) with \(P_{(m^N)}(\,\cdot\,;p,0)\), but the width-one coefficient argument uses a one-row generating function and has not been extended here. The [restricted Cauchy identities of Imamura–Mucciconi–Sasamoto](https://sigma-journal.com/2024/064/sigma24-064.pdf) sum other shapes at the same first-row cutoff and do not, by themselves, isolate this rectangle.

## Full-self limitation

For the actual self weight

$$
F_t(U)=\exp\sum_{k\ge1}
\frac{p^k-\delta_k(t)}k|\operatorname{Tr}U^k|^2,
$$

the matrix always contains

$$
C_{(N^m),0}(F_t)=\int_{U(m)}F_t(U)\,dU.
\tag{29}
$$

This entry is independent of \(N\). Since \(p^k-\delta_k=-\gamma_k=-f_k/(1-f_k)\), it is the complete Haar partition function for the dual letter \(f\mapsto-f/(1-f)\). The pure-weight identity \(1/\phi_m(p)\) does not continue to an estimate of this signed dual integral at the physical source.

The new entropy bound (15) uses the exact pure-weight Kostka factorization, and the lower comparison (4) uses its known complex source. Neither applies unchanged to (29). Equations (12), (18), and (25) resolve the distinction between fixed-rank and joint-rank charge loss for the pure reference, while the macroscopic full-self vacuum and the complete signed sector remain open. The desired universal coefficient-window equality is not established.
