# One-nome cavity residue and fusion

The complete cyclic sum admits an exact residue hierarchy with an explicit conditional Bethe operator. The operator is independent of every spectator's nome-shift color and reduces by an isogeny to one theta ratio with modulus \(N\omega/(1+50\omega)\). This makes the conditional roots and the additional chiral residues explicit. It does not isolate the original root block: a one-coordinate contour necessarily includes other conditional Bethe roots and, when some particles remain fixed, chiral fusion poles.

The three-particle fusion calculation also gives an exact first-order residue. Its regular internal factor contributes an explicit additional term that must remain in the residue formula. An exact nome-carry identity supplies the boundary term that must be controlled before claiming cancellation among cyclic anchorings. No such cancellation, or full signed pressure, is established here.

## Set-up and constraint

Throughout, \(L=50\) is fixed and

\[
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
T=1+50\omega,\qquad
\Delta=\frac23+17\omega,\qquad 3\Delta=51\omega+2.
\tag{1}
\]

Write \(\Gamma(z)=\Gamma_e(z;\omega,50\omega)\) and define the even pair weight

\[
W(z)=\frac{\Gamma(z+\Delta)^3\Gamma(-z+\Delta)^3}{\Gamma(z)\Gamma(-z)}.
\tag{2}
\]

Up to factors independent of the holonomies, \(\mathcal Z=\prod_{i<j}W(u_i-u_j)\). The base representatives are \(v_j=(j-(N-1)/2)T/N\).

The SU-constrained sum is

\[
S_N=\sum_{m_1,\ldots,m_{N-1}\in\mathbb Z_{50}}
\mathcal Z(v-m\omega),\qquad m_N=-\sum_{i<N}m_i.
\tag{3}
\]

On the subsequence \(\gcd(N,50)=1\), common-translation invariance gives the exact anchored version

\[
S_N=\sum_{m_1,\ldots,m_{N-1}\in\mathbb Z_{50}}
\mathcal Z(v_1-m_1\omega,\ldots,v_{N-1}-m_{N-1}\omega,v_N).
\tag{4}
\]

The derivation and the all-rank charge-sector correction are in [one-nome-coherent-clock-trace-32.md](one-nome-coherent-clock-trace-32.md). Equation (4) permits one-particle shifts without a compensating double step. All off-root functions below refer to this anchored analytic continuation; the equality with (3) is used at the base root.

## Physical operator and isogeny

The physical pair Bethe operator is

\[
S(z)=e^{6\pi iz}
\prod_{D\in\{\Delta,\Delta,-2\Delta\}}
\frac{\theta_0(D-z;\omega)}{\theta_0(D+z;\omega)}
=-\left[\frac{\theta_0(z+1/3;\omega)}{\theta_0(z-1/3;\omega)}\right]^3.
\tag{5}
\]

The first formula is equation (2.9) of [Aharony et al., arXiv:2402.03977v2](https://arxiv.org/html/2402.03977v2), specialized to the present fugacities. The second follows from theta inversion and \(\Delta=2/3+17\omega\). Thus \(S\) is elliptic with periods \(1,\omega\), and the normalized one-coordinate monodromy is

\[
\chi_i=(-1)^{N-1}Q_i,
\qquad Q_i=\prod_{j\ne i}S(u_i-u_j),
\qquad
\mathcal Z(u_i-50\omega)=\chi_i(u)\mathcal Z(u).
\tag{6}
\]

The family satisfies \(\chi_i=1\) at the base root; this finite-rank statement was proved in [one-nome-jacobian-31.md](one-nome-jacobian-31.md).

Set

\[
\tau'=\frac\omega T,\qquad
\delta=\frac23+\frac23\tau',\qquad
B(y)=e^{-2\pi iy}
\left[\frac{\theta_0(\delta-y;\tau')}{\theta_0(\delta+y;\tau')}\right]^3.
\tag{7}
\]

Modular covariance of the zero-sum physical operator gives \(S(Ty)=B(y)\). The function \(B\) is elliptic with periods \(1,\tau'\). Its zero at \(\delta\) and pole at \(-\delta\) both have order three.

Define

\[
B_N(t)=e^{-2\pi it}
\left[\frac{\theta_0(N\delta-t;N\tau')}{\theta_0(N\delta+t;N\tau')}\right]^3.
\tag{8}
\]

The elementary multiplication formula

\[
\prod_{j=0}^{N-1}\theta_0(z+j/N;\tau')=\theta_0(Nz;N\tau')
\]

follows by multiplying each absolutely convergent theta product over the roots of unity. It gives the exact isogeny identity

\[
\prod_{j=0}^{N-1}B(y-j/N)=(-1)^{N-1}B_N(Ny).
\tag{9}
\]

If particle \(i\) moves and all other base particles remain fixed, take \(y=(z-v_i)/T\). Then

\[
\boxed{\chi_i(z)=\frac{B_N(Ny)}{B(y)}.}
\tag{10}
\]

This formula is unchanged when any spectator is replaced by \(v_j-m_j\omega\): the operator \(S\) is periodic in \(\omega\). Hence all \(50^{N-2}\) spectator color choices share the same conditional Bethe equation.

The conditional equation is \(B_N(Ny)=B(y)\). Its elliptic degree is \(3(N-1)\): the full grid product has \(N\) triple zeros and poles, and division by \(B(y)\) removes precisely one pair. The zero and pole cosets do not overlap, since \(2\delta\) has imaginary-period coordinate \(4/3\). Thus a contour enclosing all conditional roots cannot keep only the original root. This degree count does not estimate the coherent block or its rank asymptotics.

## Several free particles

Let \(A\) be a set of free particles and leave the others at their cyclic base positions, with arbitrary nome colors. Choose the common origin so that the base positions in \(y\)-coordinates are \(a_j=j/N\), and write \(y_i=(z_i-v_0)/T\). Dividing (9) by the removed base factors and inserting the actual free-particle factors gives

\[
\boxed{
\chi_i(y_A)=B_N(Ny_i)
\frac{\displaystyle\prod_{j\in A}B(y_i-y_j)}
{\displaystyle\prod_{j\in A}B(y_i-a_j)},\qquad i\in A.
}
\tag{11}
\]

The factor with \(j=i\) in the numerator is \(B(0)=1\). Every spectator color again disappears from the conditional operator, though it remains in the weight \(\mathcal Z\). For one free particle, (11) reduces to (10). When all particles are free, the one-body factor cancels against the full denominator product in (9), recovering the original Bethe operator. Thus (11) is an exact hierarchy, rather than an approximation valid only for a fixed number of free particles.

## Cyclic sum as a residue

For a single free coordinate write \(f(z)=\mathcal Z(z,\text{spectators})\), \(\chi(z)=\chi_i(z)\), and

\[
G(z)=\sum_{m=0}^{49}f(z-m\omega).
\tag{12}
\]

Using \(f(z-50\omega)=\chi(z)f(z)\) and \(\chi(z-\omega)=\chi(z)\), one obtains the exact identity

\[
G(z-\omega)-G(z)=(\chi(z)-1)f(z).
\tag{13}
\]

At a simple conditional root \(r\), the residue of \(G/(\chi-1)\) is \(G(r)/\chi'(r)\). Equivalently, with

\[
K(z)=\frac{f(z)}{1-\chi(z)},
\]

the sum of the residues of \(K\) over the fifty translates \(r-m\omega\) is \(-G(r)/\chi'(r)\).

There is also a direct contour balance that retains the missing terms. Let \(P\) be a positively oriented parallelogram of width 1 and height \(50\omega\), with its upper edge \([a,a+1]\), avoiding poles on its boundary. Since \(K(z-50\omega)=K(z)-f(z)\), its vertical sides cancel and

\[
\oint_{\partial P}K(z)\,dz=-\int_a^{a+1}f(z)\,dz.
\]

If the conditional roots are simple, separate their complete translate orbits from all other poles to obtain

\[
\boxed{
\sum_{r\in\{\chi=1\}/(\mathbb Z+\omega\mathbb Z)}
\frac{G(r)}{\chi'(r)}
=\frac{1}{2\pi i}\int_a^{a+1}f(z)\,dz
+\sum_{p\in\mathcal P_{\rm other}}\operatorname{Res}_{z=p}K(z).
}
\tag{14}
\]

Repeated roots require the corresponding higher residue, not the displayed simple-root quotient. Formula (14) is a genuine balance of complete cyclic sums; it does not express one chosen cyclic sum independently of the others.

For several free coordinates, let \(E_i\) shift \(z_i\) by \(-\omega\), and set \(\mathcal T_i=1+E_i+\cdots+E_i^{49}\). Every \(\chi_j\) is invariant under every \(E_i\). Therefore

\[
(E_i-1)\prod_{j\in A}\mathcal T_j f
=(\chi_i-1)\prod_{j\in A\setminus\{i\}}\mathcal T_j f,
\tag{15}
\]

and, equivalently,

\[
(1-E_i^{50})\frac{f}{\prod_{j\in A}(1-\chi_j)}
=\frac{f}{\prod_{j\in A\setminus\{i\}}(1-\chi_j)}.
\tag{16}
\]

Equations (11), (15), and (16) give an exact iterated residue kernel. At an isolated transverse common root, summing the residues over its complete translate orbit produces the complete partial color trace divided by the corresponding conditional Jacobian. Iteration must also retain any other pole intersections and nonisolated components; it is not justified to replace them by a list containing only the original cyclic root.

## Chiral pole and promotion of a spectator

A fixed spectator at \(w_j=v_j-m_j\omega\) gives a chiral pole at

\[
z=w_j+\Delta.
\tag{17}
\]

Generically, \(f(z)\) has a cubic pole there, from \(\Gamma(\Delta-(z-w_j))^3\), whereas \(\chi_i(z)\) has a cubic zero because \(S(\Delta)=0\). Thus \(1-\chi_i\) does not cancel the pole. Suitable allowed spectator colors place this pole inside a strip of height \(50\omega\). These are explicit members of \(\mathcal P_{\rm other}\) in (14).

Promotion of the spectator to a free particle explains how the hierarchy changes. Near a generic collision \(z_i-z_j=\Delta\),

\[
f\sim(z_i-z_j-\Delta)^{-3},\qquad
\chi_i\sim(z_i-z_j-\Delta)^3,\qquad
\chi_j\sim(z_i-z_j-\Delta)^{-3}.
\]

Consequently \(f/[(1-\chi_i)(1-\chi_j)]\) is regular there. The corresponding free-free fusion pole cancels, while a free-spectator pole remains. This local statement assumes a single cubic chiral pole with all other factors regular; higher coincidences must be treated separately. It identifies concrete extra terms that prevent a one-coordinate Bethe-root-only iteration.

## Three-particle fusion jet

Gamma reflection and \(3\Delta=\omega+50\omega\pmod{\mathbb Z}\) give

\[
W(z)=\frac{\Gamma(z+\Delta)^3\Gamma(z+3\Delta)}
{\Gamma(z+2\Delta)^3\Gamma(z)},
\qquad
J(z):=\frac{\Gamma(z+3\Delta)}{\Gamma(z)}
=-e^{-2\pi iz}\theta_0(z;\omega)\theta_0(z;50\omega).
\tag{18}
\]

In particular,

\[
W(z)W(z+\Delta)W(z+2\Delta)
=\frac{J(z)J(z+2\Delta)}{J(z+\Delta)^2}.
\tag{19}
\]

Three fused particles therefore interact with a spectator through a pure theta factor. This identity alone is not a summation or cancellation theorem.

For the internal triangle, write

\[
W(\Delta+a)=A_0a^{-3}(1+a_1a+O(a^2)),\qquad
W(2\Delta+t)=B_0t^3(1+b_1t+O(t^2)),
\]

where \(A_0,B_0\ne0\). Then

\[
W(\Delta+a)W(\Delta+b)W(2\Delta+a+b)
=C(a,b)\frac{(a+b)^3}{a^3b^3},
\]

\[
C(a,b)=C_0\bigl[1+c(a+b)+O((|a|+|b|)^2)\bigr],
\quad C_0=A_0^2B_0,\quad c=a_1+b_1.
\tag{20}
\]

Let \(\psi(z)=\partial_z\log\Gamma(z)\) and \(j(z)=\partial_z\log J(z)\). Reflection implies \(\psi(2\Delta)=\psi(\Delta)\), and shifting by \(3\Delta\) adds \(j\). The finite part of \(\psi\) at zero cancels between \(a_1\) and \(b_1\), leaving the exact expression

\[
\boxed{c=j(2\Delta)-2j(\Delta).}
\tag{21}
\]

For any analytic external factor \(A_{\rm ext}(s,a,b)\), the double residue is therefore

\[
\boxed{
\operatorname{Res}_{a=0}\operatorname{Res}_{b=0}
\left[C(a,b)\frac{(a+b)^3}{a^3b^3}A_{\rm ext}(s,a,b)\right]
=3C_0\left[(\partial_a+\partial_b)A_{\rm ext}+2cA_{\rm ext}\right]_{a=b=0}.
}
\tag{22}
\]

Only the first Taylor jet contributes: the coefficient of \(a^2b^2\) in \((a+b)^3\) times a linear function is three times the sum of its two linear coefficients. In particle coordinates

\[
(z_1,z_2,z_3)=(s,s+\Delta+a,s+2\Delta+a+b),
\]

the derivative \(\partial_a+\partial_b\) has weights \((0,1,2)\). The regular-factor term \(2cA_{\rm ext}\) is equally necessary. For orientation, direct high-precision evaluation gives \(c\approx46.19517-99.77358i\) at \(\theta=1.3\), and \(c\approx59.24122-77.92604i\) at \(\theta=2\); these numerical values are diagnostic, not part of a pressure certificate.

## Exact nome carry

Cycling the anchor of a three-string moves one particle by \(3\Delta=51\omega+2\). The integer 2 is harmless, but the extra \(50\omega\) is harmless only on a reduced Bethe root. Off that locus, (12)–(13) give the exact identity

\[
G(z+3\Delta)
=\chi(z)^{-1}G(z)
-\bigl(1-\chi(z)^{-1}\bigr)f(z+\omega),
\tag{23}
\]

or

\[
G(z+3\Delta)-G(z)
=\bigl(\chi(z)^{-1}-1\bigr)\bigl[G(z)+f(z+\omega)\bigr].
\tag{24}
\]

The identities are meromorphic and follow by shifting the finite fifty-term sum; no asymptotic argument is involved. They continue to hold after tracing over any spectator colors, because \(\chi\) is invariant under those shifts.

At \(\chi=1\), the carry term vanishes. At a fusion pole, however, \(\chi\) has a zero or pole, so it cannot be dropped during residue extraction. Even a formal identification of the three cyclic derivative weights would leave the internal term (21); the actual cyclic comparison additionally requires (23). A plain center derivative, and hence a telescoping cancellation of the coherent fusion sum, has not been derived.

## Status

The exact progress is the isogeny formula (10), the several-particle conditional operator (11), the complete cyclic-sum balance (14), the free-spectator fusion mechanism, and the residue and carry formulas (22)–(24). They specify what a valid iterative summation must retain. Neither the selected root block at \(\theta=1.3\) nor the selected root block at the confined control point has been evaluated. The zero pressure of the full index at \(\theta=2\) does not by itself bound either root block.
