# Quantitative compact twist average

Date: 2026-10-20. The full physical kernel admits an explicit, rank-uniform estimate for a centered twist average on the original gauge torus. At the balanced regulator, the difference between the physical index and the averaged full annular boundary integral is at most \(\exp[-cN^2\log N]\) when the twist radius is \(\exp[-L N^3\log N]\), for any fixed \(L>3\) and sufficiently large \(N\).

This is a quantitative bridge to the original compact integral. It does not identify the averaged bare boundary prescription with one analytically continued Bethe current, and it does not estimate the signed sum outside the basic sector. Those two distinctions remain necessary when applying localization. The deductions below await independent review.

## Physical quantity

Use the full source and normalization of [the Bethe current closure](finite-beta-bethe-current-closure.md):

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\\
v=pe^{4\pi i/5+\delta/2},\qquad
tv^2=p^2,\qquad \delta=\frac{\beta}{N^2}.
\end{gathered}
\tag{1}
$$

Here \(N\ge2\), \(d=N-1\), \(z_N=1\), and

$$
\mathcal W(\mathbf z)=\prod_{i<j}W(z_i/z_j),\qquad
\mathcal A=\mathbb T^d,\qquad
c_N=\frac{\mathcal I_1^d}{N!}.
$$

Write \(d\mu\) for normalized Haar measure on \(\mathcal A\). Thus

$$
\mathcal I_N=c_N\int_{\mathcal A}\mathcal W\,d\mu.
\tag{2}
$$

The exact multiplier is

$$
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j),\qquad
\mathcal R(x)=
-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2}.
\tag{3}
$$

For independent angles \(\phi_i\), set

$$
\kappa_i=1+s e^{i\phi_i},\qquad 0<s<1,
$$
$$
q_i(\mathbf z,\phi_i)
=\frac{\kappa_i(1-A_i)}{1-\kappa_iA_i}.
\tag{4}
$$

The pullback of the full annular boundary current, including its coefficient \(\prod_i\kappa_i\), has integrand \(\mathcal W\prod_iq_i\). Define its centered bare boundary average by

$$
P_{N,s}
=c_N\int_{\mathcal A}\mathcal W(\mathbf z)
\left\langle\prod_{i=1}^dq_i(\mathbf z,\phi_i)\right\rangle_{\boldsymbol\phi}
d\mu(\mathbf z).
\tag{5}
$$

The twist integral is initially taken before the gauge integral. The joint absolute integrability established in [the compact circle-average note](finite-beta-compact-twist-average.md) also permits the reverse order. Thus (5) is an actual average of the bare boundary integrals, including their integrable divisor intersections. The prescription in (5) does not independently choose an analytic continuation path from \(\boldsymbol\kappa=0\).

For

$$
a_i=A_i^{-1},\qquad
B_i(s)=\{\mathbf z\in\mathcal A:|a_i-1|<s\},
\qquad U_s=\bigcup_{i=1}^d B_i(s),
$$

the elementary one-variable twist residue gives

$$
\langle q_i\rangle_{\phi_i}
=1-a_i\mathbf1_{B_i(s)}.
\tag{6}
$$

At points outside \(U_s\), the product of (6) equals one. Inside \(U_s\), each included factor has modulus \(|1-a_i|<s\), and every other factor is one. Consequently

$$
\boxed{
|\mathcal I_N-P_{N,s}|
\le |c_N|(1+s)\int_{U_s}|\mathcal W|\,d\mu.
}
\tag{7}
$$

The factor \(1+s\) is independent of dimension. The estimate has not replaced the original index by the modulus of the full integral; the modulus occurs only on the shrinking correction set.

The same average of the full annular current without its coefficient \(\prod_i\kappa_i\) has an even simpler interpretation. Indeed,

$$
\left\langle\frac{1-A_i}{1-\kappa_iA_i}\right\rangle_{\phi_i}
=\left\langle\frac{a_i-1}{a_i-\kappa_i}\right\rangle_{\phi_i}
=1-\mathbf1_{B_i(s)}.
$$

Consequently the unweighted average \(Q_{N,s}\) satisfies

$$
Q_{N,s}=c_N\int_{\mathcal A\setminus U_s}\mathcal W\,d\mu,
\qquad
|\mathcal I_N-Q_{N,s}|
\le |c_N|\int_{U_s}|\mathcal W|\,d\mu.
\tag{7a}
$$

All quantitative estimates below hold for \(Q_{N,s}\) as well, with the factor \(1+s\) removed. This identity makes explicit that centered twist averaging alone is a cutoff of the compact integral; a subsequent Bethe localization remains a separate operation.

## Uniform sublevel estimate

There is a constant \(C\), depending only on the fixed \(p\), such that

$$
\boxed{
\mu(B_i(s))
\le \min\!\left\{1,\,
C(N-1)\delta^{-1}s^{1/[3(N-1)]}\right\}.
}
\tag{8}
$$

The bound is uniform in \(N\ge2\), in \(i\), and in all other unit-modulus gauge variables, including coincidences.

Fix these other variables, write \(z=z_i\) and \(n=N-1\), and use the holomorphic theta sections

$$
\begin{aligned}
B(z)&=\prod_{j\ne i}
\left[-\frac z{z_j}
\theta(tz/z_j;p)\theta(vz/z_j;p)^2\right],\\
C(z)&=\prod_{j\ne i}
\theta(tz_j/z;p)\theta(vz_j/z;p)^2.
\end{aligned}
\tag{9}
$$

Then \(A_i=B/C\), \(a_i-1=(C-B)/B\). Constants denoted by \(b,B_0,C_0,\ldots\) below are positive and independent of \(n,\delta\), and the fixed variables. Since \(\delta\le\beta/4\), normal convergence of the theta products gives, for every \(|x|=1\),

$$
b\delta\le|\theta(tx;p)|,\ |\theta(vx;p)|\le B_0.
\tag{10}
$$

For the \(t\)-factor the possibly small product factor is \(1-tx\). For the \(v\)-factor it is \(1-p/(vx)\). Their moduli are bounded below by \(1-e^{-\delta}\) and \(1-e^{-\delta/2}\), respectively; every remaining factor is uniformly separated from zero. Therefore

$$
(b\delta)^{3n}\le |B(z)|,\ |C(z)|\le B_0^{3n},
\qquad |z|=1.
\tag{11}
$$

Every theta factor in (9) has winding number zero on \(|z|=1\), because both \(|t|\) and \(|v|\) lie strictly between \(|p|\) and one. The explicit factor \(-z/z_j\) has winding number one. Hence

$$
\operatorname{wind}_{|z|=1}A_i=n.
\tag{12}
$$

In particular \(a_i\) has winding number \(-n\), so it cannot remain in the open disk \(\{|w-1|<1\}\). There exists \(z_0\in\mathbb T\) such that \(|a_i(z_0)-1|\ge1\). For \(G=C-B\), (11) implies

$$
|G(z_0)|\ge(b\delta)^{3n}.
\tag{13}
$$

The common automorphy is

$$
G(pz)
=(-1)^n p^{-n}
\left(\prod_{j\ne i}z_j^3\right)z^{-3n}G(z).
\tag{14}
$$

Thus \(G\), which is nonzero by (13), is a theta section of degree \(D=3n\). Counting multiplicity, it has exactly \(D\) zeros on \(\mathbb C^*/p^{\mathbb Z}\). Choose representatives \(u_1,\ldots,u_D\) satisfying

$$
|p|^{1/2}\le |u_\ell|\le |p|^{-1/2}.
\tag{15}
$$

Theta factorization gives

$$
G(z)=\gamma z^m\prod_{\ell=1}^D\theta(z/u_\ell;p)
\tag{16}
$$

for a nonzero constant \(\gamma\) and an integer \(m\). For completeness, dividing \(G\) by the displayed theta product removes all zeros and yields a holomorphic function on \(\mathbb C^*\) with constant multiplicative automorphy. Its Laurent expansion has only one nonzero exponent, proving the factor \(z^m\). The chosen representatives can change \(m\); its modulus on the unit circle is always one.

The centered radial range (15) is useful. For \(|z|=1\), every factor other than \(1-z/u_\ell\) in the defining product of \(\theta(z/u_\ell;p)\) is uniformly bounded above and away from zero. Therefore

$$
b_1|z-u_\ell|
\le |\theta(z/u_\ell;p)|\le B_1.
\tag{17}
$$

Combining (13), (16), and the upper bound in (17) gives \(|\gamma|\ge(b\delta/B_1)^D\). Dividing (16) by the upper bound on \(B\) in (11) then yields

$$
|a_i(z)-1|
\ge (b_2\delta)^D
\prod_{\ell=1}^D |z-u_\ell|,
\qquad |z|=1.
\tag{18}
$$

If the left side is smaller than \(s\), at least one distance satisfies

$$
|z-u_\ell|<b_2^{-1}\delta^{-1}s^{1/D}.
\tag{19}
$$

For any \(u\) in the fixed annulus (15), the normalized length of \(\{z\in\mathbb T:|z-u|<r\}\) is at most a constant times \(r\). Taking the union of the \(D\) sets in (19) proves the one-variable version of (8). Integrating the other gauge variables proves (8) as stated.

In particular,

$$
\boxed{
\mu(U_s)\le C N^4s^{1/[3(N-1)]}
}
\tag{20}
$$

at \(\delta=\beta/N^2\). No lower bound on the separation of the other eigenvalues is used.

## Weighted error at the balanced scale

The actual full pair kernel on the unit circle satisfies

$$
\sup_{|x|=1}|W(x)|\le \frac{C_1}{\delta}.
\tag{21}
$$

To see this directly, separate the first denominator factor from each scalar gamma:

$$
|\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)|
\le
\frac{C_2}{|1-tx|\,|1-t/x|}.
$$

The potential small factors are at angles separated by \(2\arg t=4\pi/5\). At least one is uniformly bounded below, while the other is at least \(1-e^{-\delta}\). The doubled \(v\)-flavor gamma factors and the two reciprocal vector gamma factors are uniformly bounded on this compact radial range. This proves (21). The abelian prefactor also satisfies \(|\mathcal I_1|\le C_3\), because its scalar argument approaches a nontrivial fifth root of unity.

Equations (7), (20), and (21) give

$$
|\mathcal I_N-P_{N,s}|
\le
C_3^N(1+s)
\left(\frac{C_1}{\delta}\right)^{N(N-1)/2}
C N^4s^{1/[3(N-1)]}.
\tag{22}
$$

Choose

$$
s_N=\exp[-L N^3\log(N+1)],\qquad L>3.
\tag{23}
$$

Then

$$
\log|\mathcal I_N-P_{N,s_N}|
\le
\left(1-\frac L3+o(1)\right)N^2\log N.
\tag{24}
$$

Equivalently, for every \(0<c<L/3-1\), sufficiently large \(N\) satisfy

$$
\boxed{
|\mathcal I_N-P_{N,s_N}|
\le \exp[-cN^2\log N].
}
\tag{25}
$$

The known nonzero basic weight has logarithmic modulus of order \(N^2\). Thus (25) also makes this compact-average error negligible relative to that weight. This conclusion does not state that \(P_{N,s_N}\) itself is asymptotic to the basic weight.

## Remaining localization question

The operation proved here is a centered average of the explicit boundary pullback. It suppresses the total contribution of the proper-face terms in the exact twist identity at an explicit rank-dependent radius. It handles the original full source and allows arbitrary eigenvalue collisions on the gauge torus.

There are still auxiliary divisor intersections with the fixed corner tori as \(\boldsymbol\kappa\) moves. A current transported analytically from \(\boldsymbol\kappa=0\) must include the associated correction currents. Their averaged contribution is not determined merely by the algebraic pullback in (5). Likewise, replacing (5) by a sum of isolated twisted roots requires a localization prescription for the intersecting boundary, the common zero loci of the cleared equations, and the induced incidence coefficients.

Consequently, (25) isolates the next question: evaluate or bound the averaged, physically assigned Bethe current with its boundary correction. The estimate removes an uncontrolled large-\(N\) interchange of twist removal with the compact integral, but it does not remove the signed complementary current or establish the proposed full-index pressure.
