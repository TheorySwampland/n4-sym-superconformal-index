# Squashed central core

Date: 2026-10-17. The pure saturated squashed Chern–Simons integral has an exact two-alphabet character formula and factorizes on separately symmetric Laurent polynomials. Its framing also gives a concrete obstruction to extending the equal-angular bounded-annulus mechanism to an open complex angular neighborhood: one alphabet has quadratic growth in Fourier degree. This obstruction persists for scale-invariant characters and for the actual pair modes of the modular source.

The unequal-angular modular remainder is recorded below. Away from coinciding periods it consists of two Fourier ladders; their confluent limit produces the affine-eigenvalue source of [cardy-lower.md](cardy-lower.md). The source is analytic on the actual compact central domain. Its ordinarily convergent Fourier expansion cannot, in general, be completed term by term using the squashed Chern–Simons functional. No off-slice central asymptotic is claimed.

## Gaussian determinant

For \(b\ne0\), define

\[
Z_{N,b}[F]=\frac1{N!}\int_{\Gamma^N}
e^{-\pi iN\sum_i x_i^2}\,
\Delta_b(x)\Delta_{1/b}(x)\,F(x)\,d^Nx,
\qquad
\Delta_b(x)=\prod_{i<j}2\sinh\pi b(x_i-x_j).
\tag{1}
\]

For every finite exponential polynomial \(F\), a fixed Gaussian decay ray, for example \(e^{-i\pi/4}\mathbb R\), defines an absolutely convergent integral. It is holomorphic in \(b\) near \(1\). All normalized formulas below use the same Gaussian orientation. Put

\[
\rho_j=\frac{N+1-2j}{2},\qquad
z_i=e^{2\pi bx_i},\qquad w_i=e^{2\pi x_i/b},
\qquad
\langle F\rangle_b=\frac{Z_{N,b}[F]}{Z_{N,b}[1]}.
\tag{2}
\]

The one-body Gaussian identity is

\[
\int_\Gamma e^{-\pi iNx^2+2\pi ax}\,dx
=c_Ne^{-\pi ia^2/N}.
\tag{3}
\]

Expanding the two Weyl determinants and using Andreief gives the matrix

\[
\mathsf A_{jk}
=c_N
\exp\left[-\frac{\pi i}{N}
\left(b^2\rho_j^2+b^{-2}\rho_k^2\right)\right]
\exp\left[-\frac{2\pi i}{N}\rho_j\rho_k\right].
\tag{4}
\]

Thus its middle factor is a discrete Fourier matrix independent of \(b\). Since
\(\sum_j\rho_j^2=N(N^2-1)/12\),

\[
\boxed{
\frac{Z_{N,b}[1]}{Z_{N,1}[1]}
=\exp\left[-\frac{\pi i}{12}(N^2-1)
\left(b^2+b^{-2}-2\right)\right].
}
\tag{5}
\]

In particular the pure integral is nonzero throughout the neighborhood. For complex \(b\), the right side need not have modulus one.

## Two-alphabet character formula

Let \(\lambda,\mu\) be decreasing integer signatures, allowing negative parts, and write

\[
C_2(\lambda)=\sum_{j=1}^N
\left[(\lambda_j+\rho_j)^2-\rho_j^2\right].
\tag{6}
\]

The Weyl formula replaces the row exponents by
\(\lambda+\rho\) and the column exponents by \(\mu+\rho\).
Consequently

\[
\boxed{
\begin{aligned}
\langle s_\lambda(z)s_\mu(w)\rangle_b
={}&
\exp\left[-\frac{\pi i}{N}
\left(b^2C_2(\lambda)+b^{-2}C_2(\mu)\right)\right]\\
&\times
\frac{\det\left[
e^{-2\pi i(\lambda_j+\rho_j)(\mu_k+\rho_k)/N}
\right]}
{\det\left[e^{-2\pi i\rho_j\rho_k/N}\right]}.
\end{aligned}
}
\tag{7}
\]

If either shifted signature has repeated residues modulo \(N\), the determinant vanishes. Otherwise write

\[
\lambda_j+\rho_j=\rho_{\pi_\lambda(j)}+Nk_j,
\qquad
\varepsilon_\lambda
=\operatorname{sgn}(\pi_\lambda)
(-1)^{(N-1)\sum_jk_j},
\tag{8}
\]
and define \(\varepsilon_\mu\) similarly. Every row or column winding contributes a constant sign because all \(\rho_j\) have the same fractional part. The mixed winding product is an integer in the exponential. Hence the determinant ratio in (7) is precisely
\(\varepsilon_\lambda\varepsilon_\mu\).

Define a linear functional on Laurent characters by

\[
\mathcal T_b(s_\lambda)=
\begin{cases}
\varepsilon_\lambda
e^{-\pi ib^2C_2(\lambda)/N},
&\lambda+\rho\text{ has distinct residues modulo }N,\\
0,&\text{otherwise}.
\end{cases}
\tag{9}
\]

Then

\[
\boxed{
\langle f(z)g(w)\rangle_b
=\mathcal T_b(f)\,\mathcal T_{1/b}(g)
}
\tag{10}
\]

for every pair of symmetric Laurent polynomials. More generally the two-alphabet functional is the tensor product
\(\mathcal T_b\otimes\mathcal T_{1/b}\) on every separately symmetric Laurent polynomial. This is an algebraic identity for finite insertions; it does not assert convergence on an arbitrary analytic completion of that algebra.

Nor is \(\mathcal T_b\) multiplicative within one alphabet. For \(N\ge2\),

\[
\mathcal T_b(p_1)=\mathcal T_b(p_{-1})=0,\qquad
\mathcal T_b(p_1p_{-1})=1-e^{-2\pi ib^2}.
\tag{11}
\]

The last quantity follows from the adjoint signature
\((1,0,\ldots,0,-1)\): its two endpoint residues are exchanged, its sign is \(-1\), and its quadratic Casimir is \(2N\).

For real positive \(b\), every nonzero character value in (9) has modulus one. Thus the finite character-coefficient norm
\[
\left\|\sum_{\lambda,\mu}c_{\lambda\mu}
s_\lambda(z)s_\mu(w)\right\|_{\rm char}
=\sum_{\lambda,\mu}|c_{\lambda\mu}|
\]
is contracted by (10). This does not provide a uniform analytic norm for the physical Fourier exponential, and does not extend to a complex neighborhood by the same norm.

## Scale-invariant obstruction

Fix \(N\ge2\), and choose

\[
\lambda^{(m)}=(m,0,\ldots,0,-m),\qquad
m=\ell N,\quad \ell\ge1.
\tag{12}
\]

The shifted residues are unchanged, so
\(\varepsilon_{\lambda^{(m)}}=1\).
Also

\[
C_2(\lambda^{(m)})
=2m^2+2(N-1)m.
\tag{13}
\]

Equation (9) therefore gives the exact value

\[
\boxed{
\mathcal T_b(s_{\lambda^{(m)}})
=\exp\left[-\frac{2\pi ib^2}{N}
\left(m^2+(N-1)m\right)\right].
}
\tag{14}
\]

The signature has total charge zero, so this insertion is invariant under a common translation of all \(x_i\). The center Gaussian factors from both numerator and denominator of (1). Its normalized \(SU(N)\) and \(U(N)\) expectations are consequently identical. The obstruction is not an abelian-center effect.

On any fixed product annulus
\(R^{-1}\le|z_i|\le R\), \(R>1\), the character satisfies

\[
\|s_{\lambda^{(m)}}\|_\infty
\le \dim(\lambda^{(m)})R^{2m},
\qquad
\dim(\lambda^{(m)})
=
\binom{m+N-2}{N-2}^{\!2}
\frac{2m+N-1}{N-1}.
\tag{15}
\]

Indeed its weights have total absolute exponent at most \(2m\), and the sum of their multiplicities is its dimension. For each fixed \(N\), the dimension is polynomial in \(m\). If
\(\delta=\operatorname{Im}(b^2)>0\), (14)–(15) imply

\[
\frac{|\mathcal T_b(s_{\lambda^{(m)}})|}
{\|s_{\lambda^{(m)}}\|_\infty}
\ge
\exp\left[
\frac{2\pi\delta}{N}m^2
-O_{N,R,b}(m+\log m)\right]
\longrightarrow\infty.
\tag{16}
\]

If \(\operatorname{Im}(b^2)<0\), use the other alphabet, since
\[
\operatorname{Im}(b^{-2})
=-\frac{\operatorname{Im}(b^2)}{|b^2|^2}>0.
\]

It follows that for every \(b\) near \(1\) with nonreal \(b^2\), there is no bounded functional on any fixed two-alphabet analytic-annulus norm agreeing with the finite squashed Chern–Simons integrals. The failure occurs already at fixed \(N\), on scale-invariant Laurent polynomials. Replacing the supremum norm by a Fourier coefficient norm with only exponential degree weights does not cure it. The positive quadratic exponent in (16) is the obstruction.

Equivalently, the framing acts like a quadratic-Casimir heat evolution of the equal-angle character values. For nonreal \(b^2\), one of the two evolutions has the sign that amplifies large Casimirs. A Gaussian degree weight could compensate this growth, but ordinary analyticity on a fixed annulus supplies only exponential degree weights.

## Exact pair-mode growth

The physical modular source uses

\[
P_m^{(b)}=p_m(z)p_{-m}(z)
=\sum_{i,j}e^{2\pi bm(x_i-x_j)}.
\tag{17}
\]

Its expectation can be computed without a character decomposition. In the Gaussian biorthogonal determinant, let \(\mathsf A_m\) denote the one-body matrix with an extra \(z^m\), and set \(\mathsf T_m=\mathsf A_m\mathsf A^{-1}\). Differentiating the one-body generating determinant gives

\[
\langle P_m^{(b)}\rangle_b
=\operatorname{Tr}\mathsf T_m\operatorname{Tr}\mathsf T_{-m}
+N-\operatorname{Tr}(\mathsf T_m\mathsf T_{-m}).
\tag{18}
\]

Write \(m=\ell N+r\), \(0\le r<N\). In the Fourier basis, multiplication by \(z^m\) is a cyclic row shift. Its wrap count is \(\ell\) on \(N-r\) rows and \(\ell+1\) on \(r\) rows. For \(r>0\), each individual trace vanishes, and (18) becomes

\[
\boxed{
\langle P_m^{(b)}\rangle_b
=N-(N-r)e^{-2\pi ib^2m\ell}
-r e^{-2\pi ib^2m(\ell+1)}.
}
\tag{19}
\]

In particular,
\[
\langle P_m^{(b)}\rangle_b
=m\left(1-e^{-2\pi ib^2m}\right),
\qquad 0<m<N.
\tag{20}
\]

When \(m=\ell N\), the individual traces need not vanish. The exact answer is

\[
\boxed{
\langle P_m^{(b)}\rangle_b
=N+e^{-2\pi ib^2m^2/N}
\sum_{\substack{0\le j,k<N\\j\ne k}}
e^{-2\pi ib^2m(j-k)/N}.
}
\tag{21}
\]

For \(\delta=\operatorname{Im}(b^2)>0\), the unique term with \(j-k=N-1\) dominates the finite sum as \(m=\ell N\to\infty\):

\[
|\langle P_m^{(b)}\rangle_b|
=
\exp\left[\frac{2\pi\delta}{N}
\left(m^2+(N-1)m\right)\right]
\left[1+O_{N,\delta}\left(e^{-2\pi\delta m/N}\right)\right].
\tag{22}
\]

Thus the difficulty is present in the Fourier generators of the actual source, not only in specially chosen high-degree characters. Low fixed modes remain controlled near \(b=1\); that observation does not control the full Fourier tail.

## Unequal-angular modular source

Use independent angular parameters \(\sigma,\tau\), initially in their convergent upper-half-plane domain, and choose

\[
s=\sqrt{\sigma\tau},\qquad
b=\sqrt{\sigma/\tau},\qquad
u_{ij}=-isx_{ij},\qquad
3\Delta=1+\sigma+\tau.
\tag{23}
\]

The square-root branches are continued from \(b=1\). For \(\omega=\sigma,\tau\), define

\[
H_\omega=e^{-2\pi i/\omega},\qquad
T_\omega=e^{-2\pi i\Delta/\omega},\qquad
R_\omega=H_\omega/T_\omega,
\]
\[
A_\sigma=e^{2\pi i\tau/\sigma}=e^{2\pi i/b^2},
\qquad
A_\tau=e^{2\pi i\sigma/\tau}=e^{2\pi ib^2},
\qquad
P_c=\sum_{i,j}e^{2\pi c(x_i-x_j)}.
\tag{24}
\]

The exact modular identity of [Narukawa, equation (1)](https://arxiv.org/pdf/math/0306164) is

\[
\Gamma(z/\sigma;\tau/\sigma,-1/\sigma)
=e^{\pi iQ_{\!N}(z;\tau,\sigma)}
\Gamma((z-\sigma)/\tau;-\sigma/\tau,-1/\tau)
\Gamma(z;\sigma,\tau),
\tag{25}
\]
where the subscript on \(Q_{\!N}\) denotes Narukawa's polynomial, not gauge rank:
\[
\begin{aligned}
Q_{\!N}(z;\tau,\sigma)
={}&\frac{z^3}{3\sigma\tau}
-\frac{(\sigma+\tau-1)z^2}{2\sigma\tau}\\
&+\frac{\sigma^2+\tau^2+1+3\sigma\tau-3\sigma-3\tau}
{6\sigma\tau}z\\
&-\frac{(\sigma+\tau-1)(\sigma\tau-\sigma-\tau)}
{12\sigma\tau}.
\end{aligned}
\tag{26}
\]

Apply (25) at \(z-1\) and expand the two transformed gamma functions in their annuli. The symmetric nonpolynomial part of one chiral factor is

\[
\sum_{\omega=\sigma,\tau}\sum_{m\ge1}
\frac{R_\omega(z)^m-A_\omega^mT_\omega(z)^m}
{m(1-A_\omega^m)(1-H_\omega^m)}.
\tag{27}
\]

Combining the three chirals with the vector, Cartan, and transformed Pochhammer factors gives the exact remainder after extracting the Cardy polynomial and the squashed density:

\[
\boxed{
\mathcal R_N=
\sum_{m\ge1}\left[
a_{\sigma,m}(P_{m/b}-1)
+a_{\tau,m}(P_{mb}-1)\right],
}
\tag{28}
\]
\[
\boxed{
a_{\omega,m}
=
\frac{
3(R_\omega^m-A_\omega^mT_\omega^m)/(1-A_\omega^m)-H_\omega^m
}
{m(1-H_\omega^m)}.
}
\tag{29}
\]

These formulas are initially used in the common transformed annulus with nonreal \(\sigma/\tau\). If \(|A_\omega|>1\), divide its numerator and denominator by \(A_\omega^m\) before estimating convergence. Fixed sufficiently small independent complex perturbations of the central Cardy parameters retain the relevant strict annular gaps. The equal-flavor notation is only for brevity: distinct chiral potentials replace the factor \(3\) by the sum of their corresponding terms.

For each fixed nonreal \(b^2\) near \(1\), the coefficients have geometric decay in \(m\) at small \(s\). A representative sufficient estimate on a strict central annulus is

\[
|a_{\omega,m}|
\le
\frac{C e^{-cm/|s|}}
{m\min\{1,m|\operatorname{Im}b^2|\}}.
\tag{30}
\]

The denominator records a real issue: separate absolute coefficient norms are not uniform as the periods coalesce. For generic parameters the numerator in (29) is a nonzero finite combination of geometric sequences. Its decay is exponential in mode number, not Gaussian.

The exact scalar in the equal-flavor central reduction is
\[
\frac{\chi}{\sqrt N}
\exp\left[
(N^2-1)\left(
-\frac{\pi i\Delta^3}{\sigma\tau}
+\frac{\pi i}{12}(b^2+3+b^{-2})
\right)\right],
\tag{31}
\]
where \(\chi\) depends on the fixed orientation and branch conventions. This multiplies the induced trace integral of the squashed density and \(e^{\mathcal R_N}\) over the chosen transformed central domain. It is a pointwise modular reduction; replacing that domain by a completed cycle is a separate step.

The \(b\)-dependent part of (31) is not a phase for complex \(b\). If only the pure completed integral is inserted, its exact framing (5) cancels that dependence:
\[
\frac{\pi i}{12}(b^2+3+b^{-2})
-\frac{\pi i}{12}(b^2+b^{-2}-2)
=\frac{5\pi i}{12}.
\tag{32}
\]
This cancellation fixes the pure central normalization. It supplies no estimate for the inserted completion.

## Confluent affine term

Hold \(s\) fixed and set \(b=e^\varepsilon\), so
\(\sigma=se^\varepsilon\), \(\tau=se^{-\varepsilon}\).
At \(\varepsilon=0\), put
\[
h=e^{-2\pi i/s},\qquad
t=e^{-2\pi i\Delta/s},\qquad r=h/t,\qquad
\mathfrak b_m=\frac{3(r^m-t^m)}{m(1-h^m)}.
\tag{33}
\]

Expanding the two denominators and their numerators gives

\[
a_{\sigma,m}=\frac{\mathfrak b_m}{4\pi im\varepsilon}+O(1),
\qquad
a_{\tau,m}=-\frac{\mathfrak b_m}{4\pi im\varepsilon}+O(1).
\tag{34}
\]

The two arguments move in opposite directions:
\(P_{m/b}=P_m-\varepsilon m\partial_mP_m+O(\varepsilon^2)\) and
\(P_{mb}=P_m+\varepsilon m\partial_mP_m+O(\varepsilon^2)\).
Their combined finite limit is

\[
\boxed{
\mathfrak a_m(P_m-1)
-\frac{\mathfrak b_m}{2\pi i}\partial_mP_m
=\mathfrak a_m(P_m-1)+\mathfrak b_mL_m,
}
\tag{35}
\]
where
\[
\mathfrak a_m=
\frac{3(r^m+t^m)-2h^m}{m(1-h^m)}
-\frac1{2\pi i}\partial_m\mathfrak b_m,
\qquad
L_m=-\frac1{2\pi i}\partial_mP_m.
\tag{36}
\]

The derivative continues the displayed exponentials in \(m\) with their fixed local logarithms. With \(v_{ij}=-ix_{ij}\), the last definition equals
\(\sum_{i,j}v_{ij}e^{-2\pi imv_{ij}}\), after exchanging \(i,j\).
Thus (35) is exactly the affine source appearing on the equal-angular slice.

Generic unequal parameters have two Fourier scales and no separate affine \(x\) term. The affine term is created by their confluence. At a positive rational ratio \(b^2=p/q\), the modes \(pk\) in the \(\sigma\) ladder and \(qk\) in the \(\tau\) ladder also collide and must be grouped. At real irrational ratios, separate coefficient estimates encounter the small divisors \(1-e^{2\pi imb^{\pm2}}\). None of these regimes permits assuming the single-period normal form unchanged.

## Limit of termwise completion

Suppose \(\operatorname{Im}(b^2)>0\). The \(\tau\) ladder in (28) multiplies \(P_m^{(b)}\), whose exact completed expectation grows as (22). For generic parameters with a unique dominant geometric term in the numerator of (29), the terms
\[
a_{\tau,\ell N}
\left(\langle P_{\ell N}^{(b)}\rangle_b-1\right)
\tag{37}
\]
do not tend to zero. The positive quadratic exponent from (22) dominates the negative linear exponent from (30). The other alphabet has \(\operatorname{Im}(b^{-2})<0\); its corresponding large-mode expectations do not supply a compensating quadratic growth. If the sign of \(\operatorname{Im}(b^2)\) is reversed, the roles are exchanged.

Thus even the normally convergent first variation of the compact source cannot generically be passed through this noncompact completion term by term. A physical exponential's factorial denominators do not fix a divergent first variation. Nor does a finite Fourier truncation by itself justify a limit of the completed integrals. Exceptional coefficient cancellations would need a specific proof.

There is a matching geometric obstruction. The map
\[
x\longmapsto
\left(\operatorname{Re}(bx),\operatorname{Re}(x/b)\right)
\tag{38}
\]
is an invertible real linear map precisely when
\(\operatorname{Im}(b^2)\ne0\).
Therefore the intersection of strips
\[
|\operatorname{Re}(bx)|\le A,\qquad
|\operatorname{Re}(x/b)|\le B
\tag{39}
\]
is bounded. No unbounded completed contour keeps both Fourier alphabets inside fixed annuli. The bounded-strip completion used at equal angles has no direct two-period analogue in a genuinely complex neighborhood.

The original compact central contour has neither problem: both alphabets are bounded there, and the grouped modular source is analytic. A viable off-slice argument must therefore control that compact integral directly, construct and justify a resummation preserving the exact correlated source, or add a suitable noncompact contour decomposition with its crossed divisors and remainder. Equations (7), (14), (22), and (28) give exact constraints on such an argument; they do not decide whether the desired compact central asymptotic itself is true.
