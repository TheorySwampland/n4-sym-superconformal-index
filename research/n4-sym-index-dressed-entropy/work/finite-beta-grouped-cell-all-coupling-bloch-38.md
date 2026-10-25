# All-coupling Bloch stability of the grouped four-site cell

Date: 2026-10-25. The grouped balanced four-site branch is spectrally stable at every real coupling from zero to one and at every nonzero real Bloch frequency. Its acoustic eigenvalue has the same leading coefficient throughout this interval. A second exact polynomial argument excludes every extra Bloch zero throughout the complete complex unit coupling disk. The repeated array, including its Gaussian derivative, has a particle maximum-norm inverse bounded uniformly in all sufficiently large ranks throughout that disk and a neighborhood of it. On the real interval and a smaller neighborhood, the bound holds at every rank divisible by four.

This closes a complete coupling domain for this particular cell, extending the [physical-coupling Bloch theorem](finite-beta-grouped-cell-bloch-29.md). It does not establish a complementary inverse for a varying array with arbitrary color fractions, and does not estimate the complete modular perturbation in that array. The original signed coefficient problem remains open. The new deduction awaits independent review.

The exact algebra is retained in the [author program](finite_beta_grouped_cell_all_coupling_bloch_38.py) and [coefficient certificate](finite_beta_grouped_cell_all_coupling_bloch_38.json). It uses rational arithmetic in a quadratic extension, with no frequency sampling or rank cutoff.

## Cell parameter

For $0\le\lambda\le1$, set

\[
R=\frac{3+2\lambda}{3-2\lambda},\qquad
2Rv^2+(R-1)^2v+2R=0,
\qquad \operatorname{Im}v>0.
\tag{1}
\]

Then $1\le R\le5$, $|v|=1$, and

\[
\operatorname{Re}v=-\frac{(R-1)^2}{4R}\in[-4/5,0].
\tag{2}
\]

Choose the root coordinates, up to common scale,

\[
(w_1,w_2,w_3,w_4)=(v,1,-Rv,-R),
\tag{3}
\]

with the first two in color $A$. All roots are nonzero and distinct throughout the interval. Their logarithms can be chosen analytically in a complex neighborhood of the interval. The quadratic discriminant stays away from zero there.

The two monic color polynomials are

\[
A(z)=(z-v)(z-1),\qquad B(z)=(z+Rv)(z+R).
\tag{4}
\]

Using (1), direct coefficient substitution gives

\[
z(AB)''-(3-2\lambda)A'B-(3+2\lambda)AB'=0.
\tag{5}
\]

Thus (3) is the balanced grouped branch of the [varying-coupling cell equation](finite-beta-varying-coupling-cell-continuation-35.md). At $\lambda=0$, it is the uniform four-site lattice with grouped coloring. At $\lambda=1$, it is the earlier grouped physical cell, up to common scale and an exchange of the two $B$ labels.

## Symbol and characteristic polynomial

Let $q_a$ be logarithmic coordinates with $w_a=e^{2\pi iq_a/4}$. The repeated array has microscopic sites $4n+q_a$. Put

\[
\begin{aligned}
D_{ab}&=-\frac{w_aw_b}{2(w_a-w_b)^2},&
C_{ab}&=\frac{w_b}{2(w_a-w_b)} &&(a\ne b),\\
D_{aa}&=-\sum_{b\ne a}D_{ab},&C_{aa}&=0.
\end{aligned}
\tag{6}
\]

For $0<\theta<1$, set

\[
s=\theta(1-\theta),\quad
M=D+\theta C-\frac s4 I,\quad
E=\operatorname{diag}(e^{2\pi i\theta q_a/4}).
\tag{7}
\]

The exact Bloch symbol is

\[
J_\lambda(\theta)=\pi^2 EME^{-1}.
\tag{8}
\]

The partial-fraction proof and finite-ring normalization are unchanged from the earlier theorem. In particular $E$ is generally not unitary and must be retained in a norm estimate. It and its inverse are uniformly bounded on the compact coupling-frequency rectangle.

Write $h=1-\lambda^2\in[0,1]$. The complete characteristic polynomial is

\[
\det(xI-M)=x^4+A_3x^3+A_2x^2+A_1x+A_0,
\tag{9}
\]

where

\[
\begin{aligned}
A_3={}&\frac{2s+4h+1}{2},\\
A_2={}&\frac{162s^2+(864h+216)s+368h^2+488h+35}{432},\\
A_1={}&\frac{162s^3+(1620h+405)s^2
 +(2208h^2+2928h+210)s
 +256h^3+672h^2+480h+50}{2592},\\
A_0={}&\frac{s}{20736}\bigl[
81s^3+(1296h+324)s^2
+(3456h^2+4752h+540)s
+2048h^3+5376h^2+3840h+400\bigr].
\end{aligned}
\tag{10}
\]

Every displayed coefficient is positive. In particular the only zero mode at either frequency endpoint is the common translation; every nonzero frequency is invertible.

For reproducibility, the program reduces all expressions modulo $v^2+(R-1)^2v/(2R)+1$, sums the principal minors, and checks that their nonconstant quadratic-field parts cancel exactly. Substitution of $R=(3+2\lambda)/(3-2\lambda)$ then gives (10). The program also checks (5) and the $\lambda=1$ specialization.

## Spectral sign

The second Hurwitz expression is

\[
\begin{aligned}
2592(A_3A_2-A_1)={}&810s^3+(5508h+1377)s^2\\
&+(10368h^2+5184h+648)s\\
&+4160h^3+6288h^2+1404h+55>0.
\end{aligned}
\tag{11}
\]

For the remaining expression, define

\[
6718464(A_3A_2A_1-A_1^2-A_3^2A_0)
=\sum_{j=0}^6 b_j(h)s^j.
\tag{12}
\]

Its full coefficient table is positive:

| $j$ | $b_j(h)$ |
| --- | --- |
| $0$ | $1064960h^6+4405248h^5+6581760h^4+4183808h^3+1025280h^2+96600h+2750$ |
| $1$ | $9185280h^5+26064384h^4+22384896h^3+5552832h^2+455880h+11550$ |
| $2$ | $23908608h^4+41700096h^3+16399584h^2+2082672h+53865$ |
| $3$ | $23016960h^3+23048064h^2+5155488h+270216$ |
| $4$ | $9486720h^2+5241024h+546264$ |
| $5$ | $1679616h+419904$ |
| $6$ | (104976) |

Equations (10)–(12) give the quartic Hurwitz criterion directly. They can also be used without invoking that criterion: an imaginary root $x=iy\ne0$ would require $y^2=A_1/A_3$, after which its real equation contradicts (12). A zero root is excluded by $A_0>0$. At $\lambda=0$, the real uniform-lattice Hessian is negative on every nonconstant Bloch mode, as follows from its strictly negative sum of squared differences. Continuity in $\lambda$ now proves

\[
\boxed{\operatorname{Re}\operatorname{spec}J_\lambda(\theta)<0,
\qquad 0\le\lambda\le1,\quad0<\theta<1.}
\tag{13}
\]

At $s=0$, the optical cubic also has strictly negative real spectrum: $A_3,A_2,A_1>0$ and (11) give its cubic criterion. Its gap is uniform in the coupling by compactness. This is a spectral statement about the complex matrix, not positivity of a real quadratic comparison form.

## Universal acoustic coefficient

The same formulas give the exact identity

\[
\left.\frac{A_0}{s}\right|_{s=0}
=\left.A_1\right|_{s=0}>0.
\tag{14}
\]

The simple acoustic root of (9) therefore satisfies

\[
x_{\rm ac}(s)=-s+O(s^2),\qquad
\mu_{\rm ac}(J)=-\pi^2s+O(s^2),
\tag{15}
\]

uniformly over the complete coupling interval. The identity persists under analytic continuation of the cell parameter. Optical eigenvalues and eigenprojections remain uniformly bounded and separated from zero near both frequency endpoints. The two endpoints describe the same translation mode after the gauge in (8).

Consequently there is a finite constant $B$, independent of coupling, frequency, and $\eta\in[0,\pi]$, such that

\[
\boxed{
s\left|\left[J_\lambda(\theta)+i\eta sI\right]^{-1}_{ab}\right|\le B.
}
\tag{16}
\]

Indeed, on an interior frequency interval (13) excludes a zero after any of these purely imaginary shifts. Near an endpoint, the scaled acoustic denominator tends to $-\pi^2+i\eta$, which never vanishes, while the optical block has a uniform inverse. This proves continuity and boundedness of the scaled resolvent on the compactified parameter rectangle, including $s=0$. It does not estimate $B$ numerically.

The same argument supplies an open complex neighborhood $\mathcal U\supset[0,1]$ on which (16) holds with a possibly larger $B$. To justify a single neighborhood, use the analytic cell branch, the nonvanishing compact interior resolvent, the uniform endpoint optical gap, and the continued identity (14). This thickening is a resolvent statement; no claim of Hurwitz stability at arbitrary complex coupling is needed.

## Repeated finite array

Take $K$ cells and $N=4K$, with fixed coupling in $\mathcal U$. On a finite ring the exact cotangent multiplication formula gives the frequencies $\theta_j=j/K$. In physical coordinates, the bare Jacobian including the Gaussian derivative is

\[
\mathsf J_{N,\lambda}=N\mathsf L_{K,\lambda}+2\pi iI
\tag{17}
\]

on the trace-zero section. For $K\ge2$ and $j\ne0$,

\[
\eta_j=\frac{2\pi}{Ns_j}
=\frac{\pi K}{2j(K-j)}\le\pi.
\tag{18}
\]

Equation (16) therefore controls each inverse Bloch block by $B/(Ns_j)$ entrywise. For a scalar matrix entry of its inverse discrete Fourier transform, Parseval and Cauchy–Schwarz give an absolute row sum at most

\[
\frac BN\left(\sum_{j=1}^{K-1}s_j^{-2}\right)^{1/2}.
\tag{19}
\]

The exact sum is

\[
\sum_{j=1}^{K-1}s_j^{-2}
=2K^2H_{K-1}^{(2)}+4KH_{K-1}=O(K^2).
\tag{20}
\]

There are only four color entries per row. Thus (19) is bounded independently of $K$. The zero-frequency optical inverse is $O(N^{-1})$, uniformly in coupling: the corresponding finite-dimensional optical resolvent is uniformly invertible for the added shift $2\pi i/N\in i[0,\pi/2]$, after shrinking $\mathcal U$ if necessary. The excluded common translation is the trace direction. The case $K=1$ uses this same optical estimate.

It follows that a finite constant $C$ exists with

\[
\boxed{
\|\mathsf J_{N,\lambda}^{-1}\|_{\infty\to\infty}\le C,
\qquad 4\mid N,\quad N\ge4,\quad\lambda\in\mathcal U.
}
\tag{21}
\]

The proof retains interactions between all cells; it is not obtained by multiplying a one-cell estimate by the number of cells. Unlike the earlier physical endpoint bound, (21) supplies no explicit numerical margin for adding the full modular source. It concerns a repeated fixed cell, whose macroscopic force need not vanish.

## Complete complex coupling disk

There is a larger useful domain than a thin neighborhood of the real interval. Regard the numerator $P_s(h)=20736A_0/s$ from (10) as a cubic in $h$, with coefficients

\[
\begin{aligned}
c_3&=2048,\\
c_2&=5376+3456s,\\
c_1&=3840+4752s+1296s^2,\\
c_0&=400+540s+324s^2+81s^3.
\end{aligned}
\tag{22}
\]

All are positive, and

\[
c_2c_1-c_3c_0
=4313088s^3+22726656s^2+37711872s+19824640>0.
\tag{23}
\]

At $s=0$, $P_0(h)=16(8h+1)(4h+5)^2$ has only negative real roots. During continuation in $s\ge0$, a nonzero imaginary root would require $y^2=c_1/c_3$ from the imaginary equation and contradict (23) in the real equation. The constant term excludes a zero root. Thus every root of $P_s$ has negative real part. In particular,

\[
\det M_\lambda(\theta)\ne0
\quad\text{if}\quad
\operatorname{Re}(1-\lambda^2)\ge0,\qquad0<\theta<1,
\tag{24}
\]

wherever the selected cell branch is regular. The entire disk $|\lambda|\le1$ satisfies this condition. On that disk the branch is analytic and regular: the discriminant points of (1) occur at $\lambda=\pm3/\sqrt8$, outside the disk; $R$ is finite and nonzero; and substitution into (1) excludes root collisions in (3). The logarithmic gauge is bounded on the disk.

The endpoint optical determinant is also explicit:

\[
A_1(0)=\frac{(8h+1)(4h+5)^2}{1296}\ne0
\qquad(\operatorname{Re}h\ge0).
\tag{25}
\]

Together with the universal acoustic coefficient (15), this gives

\[
\sup_{|\lambda|\le1,\ 0<\theta<1}
s\|J_\lambda(\theta)^{-1}\|<\infty.
\tag{26}
\]

The absence of zero modes in (24) does not assert a negative real spectral sign at every complex coupling. Nevertheless the Gaussian shift is controlled at sufficiently large rank. In fixed endpoint neighborhoods the acoustic eigenvalue has real part at most $-\pi^2s/2$, uniformly over the disk, and its added shift is purely imaginary. The optical inverse there is uniformly bounded and tolerates $2\pi i/N$ for large $N$. On the remaining compact frequency interval, (24) gives a uniformly bounded inverse and the same small perturbation argument applies. The resulting shifted inverse again obeys an entrywise $B/(Ns_j)$ bound. Equations (19)–(20) prove constants $C_*,N_*$ with

\[
\boxed{
\|\mathsf J_{N,\lambda}^{-1}\|_{\infty\to\infty}\le C_*,
\qquad 4\mid N,\quad N\ge N_*,\quad |\lambda|\le1.
}
\tag{27}
\]

All compact resolvent margins and the continued acoustic identity persist on a sufficiently small open neighborhood of this closed disk, so (27) extends there after enlarging its constants.

This larger complex domain matters at the coarse seams. The [seam formula](finite-beta-seam-clearance-optical-scale-35.md) gives the actual coupling as

\[
\lambda=\left[\Sigma(y)-\frac{i}{M\pi}\log(2\sin\pi y)\right]^{-1}.
\tag{28}
\]

At the leading endpoint scale $\log(1/t)\asymp M$, its limiting path follows the lower diameter semicircle from (1) to (0), rather than staying close to the real interval. That semicircle lies inside the disk covered by (27). This observation concerns only the available symbol domain; it does not replace the bounds required for the actual varying array or assert them for other color fractions.

## Consequence for assembly

The general [cell continuation theorem](finite-beta-varying-coupling-cell-continuation-35.md) only avoids zero-frequency degeneracy. This calculation shows that nonzero-frequency degeneracy is absent throughout the complete complex unit disk for one nontrivial grouped word, and that its acoustic coefficient is independent of that coupling.

The resulting [general coefficient-pencil identity](finite-beta-quasipolynomial-bloch-pencil-38.md) now expresses every two-color Bloch matrix through the quasipolynomial linearization of its cell equation. It also proves that the acoustic coefficient is always \(-4\pi^2/l\) for a nondegenerate period-\(l\) cell. The remaining optical determinant is a degree-at-most-\(l-1\) polynomial in \(s\), but its zero location still depends on the actual branch. The positivity argument above supplies that missing information only for the grouped four-site case.

To apply such a result to the actual triangular arrays still requires a corresponding symbol bound for every needed color fraction and coupling path, control of changes between cells, and the full physical complementary inverse. The [coupled seam construction](finite-beta-seam-acoustic-schur-reduction-37.md) addresses different parts of that problem; the [coupling-derivative corrector](finite-beta-variable-cell-optical-parametrix-38.md) removes a separate directional-response condition once that inverse is bounded. Even a global linear inverse leaves the nonlinear microscopic strain estimate and physical-cycle cancellation required by the original entropy statement.
