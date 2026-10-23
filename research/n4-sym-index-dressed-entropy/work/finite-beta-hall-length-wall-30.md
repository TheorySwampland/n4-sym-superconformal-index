# Hall–Littlewood length wall for the rare source

Date: 2026-10-23. Batch 30. The thermal source gauge admits an exact partition formulation in which its complete boundary correction is a scalar function of partition length. At the original fifth-root regulator, that scalar weight has an explicit uniform asymptotic and essentially constant phase in each length class modulo five.

This gives a concrete rare-source reduction and a limitation of finite boundary calculations: for sources of size \(N\), every fixed partition-length sector has at most linear exponential growth. A quadratic pressure requires partition length of order diverging with \(N\); the explicit length wall itself has only \(O(N\log N)\) logarithmic cost. The signed large deviation of the Hall–Littlewood weights at macroscopic length remains open.

## Exact finite Hall pairing

Use the parameters and source of [the thermal gauge](finite-beta-thermal-source-gauge-30.md), but first allow arbitrary analytic source coefficients

\[
X(z)=\sum_{m\ge1}(u_mz^m+w_mz^{-m}),\qquad
\sum_m(|u_m|+|w_m|)R^m<\infty
\quad\text{for some }R>1.
\tag{1}
\]

Let

\[
\mathcal F_N(u,w;q)
=\frac{[s^N]\det[I+sD_qT(e^X)]}
{[s^N]\det(I+sD_q)}.
\tag{2}
\]

The normalized scalar Cauchy measure is precisely the finite Hall–Littlewood pairing:

\[
\mathcal F_N=
\frac{(q;q)_N}{N!(1-q)^N}
\int_{\mathbb T^N}
\prod_{i\ne j}\frac{1-z_i/z_j}{1-qz_i/z_j}
\exp\!\left[\sum_m(u_mp_m(z)+w_mp_m(z^{-1}))\right]
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{3}
\]

This normalization gives \(\mathcal F_N(0,0;q)=1\). It is the same finite Hall pairing used in [the native rational-source contraction](ward-native-rational-schur-contraction-30.md); its parameter there called \(u\) is \(q\) here.

Define symmetric-function specializations \(\mathsf x,\mathsf y\) by

\[
p_m(\mathsf x)=\frac{m u_m}{1-q^m},\qquad
p_m(\mathsf y)=\frac{m w_m}{1-q^m}.
\tag{4}
\]

These are algebra homomorphisms, not necessarily lists of positive variables. Let \(P_\lambda,Q_\lambda\) have the usual Hall–Littlewood normalization

\[
Q_\lambda=b_\lambda(q)P_\lambda,\qquad
b_\lambda(q)=\prod_{j\ge1}(q;q)_{m_j(\lambda)}.
\tag{5}
\]

Finite orthogonality is

\[
\langle P_\lambda,P_\mu\rangle_{N,q}
=\mathbf1_{\lambda=\mu}
\frac{(q;q)_N}
{(q;q)_{N-\ell(\lambda)}b_\lambda(q)}.
\tag{6}
\]

Together with the Hall–Littlewood Cauchy identity, this gives the exact complete source formula

\[
\boxed{
\mathcal F_N
=\sum_{\ell(\lambda)\le N}
P_\lambda(\mathsf x;q)Q_\lambda(\mathsf y;q)
D_N(\ell(\lambda);q),
\qquad
D_N(L;q)=\frac{(q;q)_N}{(q;q)_{N-L}}.
}
\tag{7}
\]

The sum may always be read in groups of common partition size. To justify it analytically, insert a dilation \(u_m\mapsto t^mu_m,\ w_m\mapsto t^mw_m\). The two exponential sources in (3) are analytic for \(|t|<R\). Their uniformly convergent Taylor series, finite Hall expansion in each degree, and orthogonality give (7) at \(t=1\). No partition cutoff is imposed on the full source tail.

The Cauchy identity and Hall normalization are standard; the corresponding symmetric-function convention is recorded in [Macdonald's primary exposition](https://www.mat.univie.ac.at/~slc/s/s28macdonald.pdf). The finite zero-part factor in (6) is also retained explicitly in the local native-source note linked above.

For comparison, removing the finite wall gives

\[
\sum_\lambda P_\lambda(\mathsf x;q)Q_\lambda(\mathsf y;q)
=\exp\!\left(\sum_{m\ge1}\frac{m u_mw_m}{1-q^m}\right)
=\det R.
\tag{8}
\]

Thus the boundary extraction in the thermal-gauge note is exactly a Hall–Littlewood length cutoff with weight \(D_N\). Equation (7), rather than an unsigned partition law, is the object at the physical complex \(q\). The partition sum is performed before the Gaussian average. In particular one cannot interchange that average with unrestricted degree summation merely from the existence of the contracted expression (8).

## Uniform fifth-root wall

Now put

\[
N=5n,\qquad q=\zeta e^{-\delta},
\qquad \delta=\frac{\beta}{25n^2},\qquad \zeta^5=1,\quad \zeta\ne1.
\tag{9}
\]

For every \(0\le r\le n\), uniformly including the endpoints,

\[
\boxed{
D_{5n}(5r;q)
=\left(\frac{\beta}{n^2}\right)^r
\frac{n!}{(n-r)!}
\exp\!\left[-\frac{\beta\,r(2n-r+1)}{4n^2}\right]
\left[1+O(n^{-1})\right].
}
\tag{10}
\]

The relative error is complex and uniform; the displayed leading expression is positive real. In particular the phase of every complete five-block wall is \(O(n^{-1})\), not an extensive phase.

For the proof, group \(j=5k-4,\ldots,5k\). Replacing the four nonresonant radii \(e^{-\delta(5k-a)}\) by \(e^{-5k\delta}\) produces a relative error \(1+O(\delta)\), uniformly in \(1\le k\le n\), because \(|1-\zeta^{-a}|\) has a fixed positive lower bound for \(a=1,\ldots,4\). The resonant factor is left unchanged. Hence

\[
\prod_{a=0}^4(1-q^{5k-a})
=(1-e^{-25k\delta})[1+O(\delta)].
\tag{11}
\]

Moreover

\[
1-e^{-25k\delta}
=25k\delta\,
\exp\!\left[-\frac{25k\delta}{2}+O(k^2\delta^2)\right].
\tag{12}
\]

Multiplication over \(k=n-r+1,\ldots,n\) has total error \(O(n\delta+n^3\delta^2)=O(n^{-1})\). Summing \(k\) in the linear exponential yields (10).

For \(1\le d\le4\) and \(0\le r<n\), write

\[
c_d=\prod_{a=1}^{d-1}(1-\zeta^{-a}),\qquad c_1=1.
\tag{13}
\]

The incomplete block has the equally uniform formula

\[
\boxed{
D_{5n}(5r+d;q)
=D_{5n}(5r;q)\,
5(n-r)\delta\,c_d\,[1+O(n^{-1})].
}
\tag{14}
\]

The leading phase depends only on \(d\). Equations (10) and (14) also show

\[
\sup_{0\le L\le N}|\log|D_N(L;q_N)||=O(N\log N).
\tag{15}
\]

Thus this explicit wall has no quadratic pressure of its own. This does not authorize deleting it inside a signed sum: even a subquadratic weight can select or cancel competing exponential contributions.

## Fixed length cannot generate the rare-source quadratic rate

Write the exact-length groups

\[
H_L(u,w;q)
=\sum_{\ell(\lambda)=L}
P_\lambda(\mathsf x;q)Q_\lambda(\mathsf y;q),
\qquad H_0=1.
\tag{16}
\]

Consider rank-scaled source profiles

\[
u_m=N\alpha_{m,N},\qquad
w_m=N\omega_{m,N},\qquad
\sum_m(|\alpha_{m,N}|+|\omega_{m,N}|)\le B
\tag{17}
\]

with a fixed \(B\). This includes any fixed finite-mode Gaussian rare field \(\xi_m=N\eta_m\), and includes a complete analytic profile whenever its displayed norm stays bounded. The profiles are allowed to depend on the regulator.

For every fixed integer \(L_0\),

\[
\boxed{
\left|
\sum_{L=0}^{L_0}D_N(L;q_N)H_L(u,w;q_N)
\right|
\le N^{C_{L_0}}\exp(C_{L_0,B}N).
}
\tag{18}
\]

This is a signed-sector bound, obtained without changing the remaining source modes. To prove it, use the same source and regulator in the auxiliary \(j\)-particle scalar integral (3), for \(j=0,\ldots,L_0\). Its source modulus is at most \(e^{jBN}\), and every scalar denominator is bounded below by \(1-|q_N|\asymp N^{-2}\). Its normalized integral therefore satisfies

\[
|\mathcal F_j(u,w;q_N)|\le N^{C_j}e^{jBN}.
\tag{19}
\]

The finite triangular system

\[
\mathcal F_j=\sum_{L=0}^jD_j(L;q_N)H_L
\tag{20}
\]

has diagonal entry \(D_j(j;q_N)=(q_N;q_N)_j\). For fixed \(j\), its inverse grows only polynomially in \(N\), since precisely \(\lfloor j/5\rfloor\) factors approach zero at polynomial speed. Solve (20) successively for \(H_j\). The resulting bound, together with \(|D_N(L)|\le2^L\) for fixed \(L\), proves (18).

Consequently the logarithmic modulus of every fixed-length sector, divided by \(N^2\), has limsup at most zero. Fixed partition-height calculations cannot produce a positive rare-field quadratic rate.

There is also a complete-Gaussian version. For the actual unscaled Gaussian variables, replace the deterministic source bound \(BN\) in (19) by the uniform random majorant \(Y\) from the thermal-gauge note. The same finite triangular inversion bounds the entire fixed-length sector by \(N^{C_{L_0}}e^{L_0Y}\). Its Gaussian average is therefore polynomially bounded in \(N\), since \(\mathbb E e^{L_0Y}<\infty\). This conclusion keeps every source mode and all partition widths; it does not require termwise Gaussian averaging of an unrestricted partition series.

## An exact signed one-row rare-field asymptotic

The first sector illustrates the distinction between source size and partition height. Take only the first Fourier source:

\[
u_1=N\alpha,\qquad w_1=N\omega,\qquad
u_m=w_m=0\quad(m\ge2).
\tag{21}
\]

For a one-row partition \((k)\),

\[
Q_{(k)}(\mathsf x;q)=\frac{(N\alpha)^k}{k!},
\qquad
P_{(k)}(\mathsf x;q)=\frac{(N\alpha)^k}{(1-q)k!}.
\tag{22}
\]

Summing the empty and one-row sectors gives the exact expression

\[
\boxed{
\mathcal F_N^{(\ell\le1)}
=1+\frac{1-q^N}{1-q}
\left[I_0(2N\sqrt{\alpha\omega})-1\right].
}
\tag{23}
\]

Assume \(g=\sqrt{\alpha\omega}\) lies in a fixed compact subsector of \(\operatorname{Re}g>0\), away from zero. The elementary steepest-descent expansion of the Bessel integral then gives

\[
\boxed{
\mathcal F_N^{(\ell\le1)}
=
\frac{\beta}{(1-\zeta)\sqrt{4\pi g}}\,
N^{-3/2}e^{2Ng}
\left[1+O(N^{-1})\right].
}
\tag{24}
\]

Here \(1-q_N^N=\beta/N+O(N^{-2})\). The complex exponential and prefactor in (24) retain the sign and phase. The normalized quadratic rate is exactly zero.

For an actual first-mode Gaussian rare field \(\xi_1=N\eta\), one has \(\alpha\omega=c_1|\eta|^2\); the physical branch of \(\sqrt{c_1}\) has positive real part near the original regulator limit. Equation (24) is therefore an actual signed asymptotic for this partition sector. It is not the asymptotic of the entire first-mode source model, which includes every length up to \(N\).

## Remaining rare-source problem

Equations (7), (10), and (14) reduce the full signed source to five length classes with an explicit essentially real wall. The source determinant's exact bulk remains (8); the finite canonical correction is controlled by the Hall–Littlewood distribution of macroscopic partition length.

The fixed-length result (18) excludes a finite boundary sector as the origin of quadratic pressure, even when the source itself is of order \(N\). For a finite nonneutral Fourier source, with no mode divisible by five and with its coefficients fixed while \(q\to\zeta\), the specializations (4) are regular at that root. Coefficientwise in the source variables, the wall \(D_N(L)\) then vanishes to order \(\lceil L/5\rceil\) for \(5\mid N\). Thus any fixed formal regulator order sees only bounded lengths. This statement does not interchange an infinite source sum with the regulator expansion; the rare-field mechanism is precisely outside a fixed-length truncation.

What is still needed is a signed asymptotic for the Hall–Littlewood groups at growing length, or an equivalent complex-temperature hard-gap asymptotic in the periodic Schur formulation already recorded in [the root recurrence](root-recurrence.md). Real positive Hall measures and ordinary Gross–Witten asymptotics do not supply that result at the complex fifth root. No positive quadratic pressure or complete physical-index lower bound is inferred here.

The subsequent [finite-regulator column resummation](finite-beta-column-multiplicity-resummation-30.md) controls a different macroscopic family after the complete Gaussian average: every column length is retained, the whole column sector is \(1+O(N^{-1})\) along \(5\mid N\), and all columns of length at least five have an explicit \(O(N^{-3})\) signed sum. It also excludes a positive quadratic rate from the entire region of partition width \(o(N/\log N)\). Nonneutral modes regenerate repeated-five columns at positive regulator, so those families cannot simply be deleted using the zero-regulator LLT factorization.
