# The basic Bethe sector at the balanced regulator

Date: 2026-10-20. The actual rank-\(N\) basic Bethe residue has a uniform nonzero signed asymptotic on the balanced approach \(\delta_N=\beta/N^2\). Its quadratic action is \(3\beta/2+7\pi i/10\), and the regulator contributes the finite factor \(e^{-\beta}\). After scalar vacuum normalization, this isolated sector starts at root-jet order \(\lfloor N/5\rfloor\), rather than at any fixed or sublinear order.

This is a theorem about one specified isolated Bethe sector, including its known center and Weyl multiplicity. It does not control the rest of the Bethe representation, including continuous solution families, or establish that this sector survives in the signed total. The benchmark specialization and uniform estimates below are new deductions awaiting independent review.

## Physical parameter

Use the angular nome and balanced flavor parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},
$$
$$
\Delta_1(\delta)=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2(\delta)=\Delta_3(\delta)
=\frac3{10}+\frac{i(\beta-\delta/2)}{2\pi},
\tag{1}
$$

so that

$$
\sum_{a=1}^3\Delta_a=2\tau+1,\qquad
t=e^{2\pi i\Delta_1}=\zeta e^{-\delta},
\qquad
v=e^{2\pi i\Delta_2}=p\zeta^2e^{\delta/2}.
\tag{2}
$$

All formulas retain the complete elliptic-gamma integrand. The field \(c\) from the auxiliary first-mode representation is not introduced.

The basic Hong--Liu configuration is

$$
u_j=\bar u+\frac{j\tau}{N},\qquad j=0,\ldots,N-1,
\tag{3}
$$

with \(\bar u\) chosen to satisfy the \(SU(N)\) constraint. Let \(\mathcal B_N(\delta)\) denote its isolated Bethe-residue contribution, including the \(N\cdot N!\) center and Weyl multiplicity and the original \(SU(N)\) fugacity prefactor.

The exact isolated-residue normalization and the basic configuration are described in [Aharony--Benini--Mamroud--Milan, Section 3](https://arxiv.org/abs/2104.13932). That representation also has additional sectors; continuous Bethe families cannot be discarded when reconstructing the full index.

## Uniform modular chamber

Define

$$
Q=e^{-2\pi i/\tau},\qquad
X_a(\delta)=e^{-2\pi i\Delta_a(\delta)/\tau},
\qquad
Y_a(\delta)=Q/X_a(\delta).
\tag{4}
$$

Then \(X_1X_2X_3=Q\). The inverse angular potential and transformed moduli are explicit:

$$
\frac1\tau=-\frac{15}{4}-\frac{5\sqrt{15}}4\,i,
\qquad
Q=-i\,e^{-5\pi\sqrt{15}/2},
\tag{5}
$$
$$
|X_1(\delta)|=e^{-\pi\sqrt{15}/2-15\delta/4},
\qquad
|X_2(\delta)|=|X_3(\delta)|
=e^{-\pi\sqrt{15}+15\delta/8}.
\tag{6}
$$

For \(0\le\delta\le10^{-2}\),

$$
|X_a(\delta)|<\rho,\qquad
|Y_a(\delta)|<\rho,\qquad \rho=0.003.
\tag{7}
$$

The second bound also follows from \(Y_a=X_bX_c\). In particular, the chemical potentials stay inside one fixed modular strip with a positive margin as the scalar nome reaches its fifth root. In the bracket convention used for Bethe asymptotics,

$$
[\Delta_a]_\tau=\Delta_a-1,\qquad
[\Delta_a]'_\tau=\Delta_a.
\tag{8}
$$

This is the second modular chamber. The scalar boundary \(|t|=1\) is not a boundary of this transformed chamber.

## Isolated-residue asymptotic

Write the abelian prefactor as

$$
\mathcal I_1(\delta)
=(p;p)_\infty^2
\prod_{a=1}^3\Gamma_e(e^{2\pi i\Delta_a(\delta)};p,p).
\tag{9}
$$

It is holomorphic and nonzero on a neighborhood of the closed interval in (7): none of its flavor arguments reaches a gamma zero or pole there. Define

$$
\mathcal C(\delta)
=-\frac{e^{-\pi i/12}}{\tau\,\mathcal I_1(\delta)}
\prod_{m\ge1}
\left[
\frac{1-Q^m}
{(1-X_1(\delta)^m)(1-X_2(\delta)^m)(1-X_3(\delta)^m)}
\right]^2.
\tag{10}
$$

The product converges normally and is nonzero. Thus \(\mathcal C\) is bounded above and away from zero on the interval in (7).

The exact Fourier diagonalization of the basic Bethe Jacobian and the corresponding elliptic product reduction yield

$$
\boxed{
\mathcal B_N(\delta)
=N\,\mathcal C(\delta)\,
\exp\!\bigl[N^2\mathcal S(\delta)\bigr]
\left[1+O(N^2\rho^N)\right],
\qquad
\mathcal S(\delta)
=-\frac{\pi i\,\Delta_1(\delta)\Delta_2(\delta)\Delta_3(\delta)}{\tau^2}.
}
\tag{11}
$$

The estimate is uniform for \(0\le\delta\le10^{-2}\). Formula (11) specializes the basic-sector formula and exact Jacobian eigenvalues in [Mamroud, *The SUSY Index Beyond the Cardy Limit*, equation (3.12) and Appendix B.2](https://arxiv.org/abs/2212.11925). The following bounds explain why its use here is uniform in the moving regulator, rather than a substitution into a fixed-parameter asymptotic.

Set

$$
a_m(\delta)
=\sum_{a=1}^3\frac{Y_a(\delta)^m-X_a(\delta)^m}{1-Q^m},
\qquad m\ge1.
\tag{12}
$$

The exact discrete Fourier eigenvalue calculation uses the aliases

$$
d_N=1-2\sum_{\ell\ge1}a_{\ell N},
\qquad
b_{n,N}
=\sum_{k\ge0}a_{n+kN}
+\sum_{k\ge1}a_{kN-n},
\quad 1\le n<N.
\tag{13}
$$

With the second-chamber sign, the normalized Jacobian determinant is

$$
\mathcal D_N
=\prod_{n=1}^{N-1}
\left(1+\frac{b_{n,N}}{d_N}\right).
\tag{14}
$$

Equation (7) gives the elementary uniform bound

$$
|a_m|\le \frac{6\rho^m}{1-|Q|}.
\tag{15}
$$

Hence \(d_N=1+O(\rho^N)\), while

$$
b_{n,N}=a_n+a_{N-n}+O(\rho^{N+n}+\rho^{2N-n}).
\tag{16}
$$

For all sufficiently large \(N\), every factor in (14) stays in a fixed disk centered at one with radius less than \(1/10\). Comparing it with \((1+a_n)(1+a_{N-n})\), the cross term is \(O(\rho^N)\). Summing logarithmic errors therefore proves

$$
\mathcal D_N
=\prod_{m\ge1}(1+a_m)^2
\left[1+O(N\rho^N)\right].
\tag{17}
$$

The limiting factors are explicitly

$$
1+a_m
=\frac{\prod_{a=1}^3(1-X_a^m)}{1-Q^m}.
\tag{18}
$$

In particular, the basic Jacobian is nonzero for all sufficiently large \(N\), uniformly on the regulator interval. This isolated residue does not become one of the vanishing-Jacobian sectors on the balanced approach.

For the remaining modular product factors, their logarithms are convergent sums of \(Q^{N\ell}\), \(X_a^{N\ell}\), and \(Y_a^{N\ell}\), multiplied by at most polynomial factors in \(N\) and \(\ell\). Equation (7) bounds those sums uniformly by \(O(N^2\rho^N)\). The diagonal abelian gamma factor is (9), which is retained exactly. Together with (17), this gives the stated uniform remainder in (11).

The constant sign in (10) is part of the second-chamber signed formula. Taking absolute values before the modular reduction would lose this information.

## Balanced limit

Direct expansion of the cubic polynomial gives

$$
\begin{aligned}
\mathcal S(\delta)
={}&\frac{3\beta}{2}+\frac{7\pi i}{10}-\delta\\
&+\frac{65\sqrt{15}+225i}{128\pi}\,\delta^2
+\frac{75(1-i\sqrt{15})}{256\pi^2}\,\delta^3.
\end{aligned}
\tag{19}
$$

Let \(\mathcal C_0=\mathcal C(0)\ne0\). At the actual balanced regulator,

$$
\boxed{
\mathcal B_N(\beta/N^2)
=N\,\mathcal C_0\,e^{-\beta}
\exp\!\left[
N^2\left(\frac{3\beta}{2}+\frac{7\pi i}{10}\right)
\right]
\left[1+O(N^{-2})\right].
}
\tag{20}
$$

Thus this specified signed rank-\(N\) sector has

$$
\lim_{N\to\infty}\frac1{N^2}
\log|\mathcal B_N(\beta/N^2)|
=\frac{3\beta}{2}.
\tag{21}
$$

Its phase, including the \(N^2\)-dependent phase, is retained in (20). No positivity or dominance of the full index is used.

## Extensive root-jet order

The scalar vacuum normalization can be restored without obscuring which Taylor orders carry this sector. Write \(N=5K+r\), \(0\le r<5\), and set

$$
C_r=\prod_{j=1}^r(1-\zeta^j),\qquad C_0=1,
\qquad
\mathcal E_N^{\rm basic}(\delta)
=(t;t)_N\,\mathcal B_N(\delta).
\tag{22}
$$

Here the finite product \(C_r\) is unrelated to the prefactor \(\mathcal C_0\) in (20). The basic sector is analytic and nonzero at \(\delta=0\) for all sufficiently large \(N\). Directly separating the resonant factors of the Pochhammer product gives

$$
(t;t)_N
=C_r\,25^K K!\,\delta^K[1+O_N(\delta)].
\tag{23}
$$

Indeed, every complete nonresonant block contributes \(5\), and its resonant factor contributes \(5j\delta\). Therefore

$$
\boxed{
[\delta^j]\mathcal E_N^{\rm basic}=0\quad(j<K),
\qquad
[\delta^K]\mathcal E_N^{\rm basic}
=C_r\,25^K K!\,\mathcal B_N(0)\ne0.
}
\tag{24}
$$

This explicitly locates the sector at an extensive root-jet order. It is consistent with the earlier exclusion of every sublinear jet truncation as a source of positive quadratic pressure.

Using the uniform product asymptotic in [balanced-root-factorial.md](balanced-root-factorial.md), equation (20) sharpens to

$$
\boxed{
\mathcal E_N^{\rm basic}(\beta/N^2)
=C_r\,\mathcal C_0\,N
\left(\frac{25\beta}{N^2}\right)^K K!\,
\exp\!\left[
N^2\left(\frac{3\beta}{2}+\frac{7\pi i}{10}\right)
-\frac{5\beta}{4}
\right]
\left[1+O(N^{-1})\right].
}
\tag{25}
$$

The additional logarithmic cost is \(O(N\log N)\), so the quadratic rate remains \(3\beta/2\). The Taylor coefficient of this individual sector must not be identified with the corresponding coefficient of the complete index: other Bethe sectors can contribute and cancel at the same order.

## Raw grid weight

The same calculation supplies the raw full-source density needed for a small contour patch. For any rank \(K\), put

$$
\mathcal W_K(\delta)
=\prod_{0\le i<j<K}W_\delta(p^{(i-j)/K}),
\tag{26}
$$

with the complete pair kernel of [finite-beta-triangular-core-obstruction.md](finite-beta-triangular-core-obstruction.md). The exact residue normalization is

$$
\mathcal B_K(\delta)
=K\,\mathcal I_1(\delta)^{K-1}
\frac{\mathcal W_K(\delta)}{H_K(\delta)}.
\tag{27}
$$

The basic Jacobian has

$$
H_K=K^K b_K^{K-1}\mathcal D_K,
\qquad
b_K=-\frac{d_K}{\tau}.
\tag{28}
$$

Equations (13)--(18) bound \(b_K\) and \(\mathcal D_K\) above and away from zero, uniformly in the regulator interval. Therefore

$$
\boxed{
\log|\mathcal W_K(\delta)|
=K^2\operatorname{Re}\mathcal S(\delta)+O(K\log K),
\qquad 0\le\delta\le10^{-2}.
}
\tag{29}
$$

In particular, for \(K/N\to\kappa>0\) and the common physical regulator \(\delta=\beta/N^2\),

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal W_K(\beta/N^2)|
=\kappa^2\,\frac{3\beta}{2}.}
\tag{30}
$$

This is a pointwise density statement, not an integral lower bound. Every factor in (26) is finite and nonzero: distinct grid points do not differ by a full elliptic period, and the chiral divisors stay off these ratios.

There is also exact phase alignment among integer lifts of the grid. The multiplier \(R_\delta\) obeys \(R_\delta(px)=R_\delta(x)\) and \(R_\delta(x^{-1})=R_\delta(x)^{-1}\). Hence

$$
A_i=\prod_{j\ne i}R_\delta(p^{(i-j)/K})
=\prod_{j=1}^{K-1}R_\delta(p^{j/K})=1.
\tag{31}
$$

For odd \(K\), pair \(j\) with \(K-j\). For even \(K\), the remaining factor is \(R_\delta(\sqrt p)=1\); theta quasiperiodicity and \(tv^2=p^2\) give this value directly. The exact lift identity then makes the raw grid weight identical, including phase, for every choice \(z_i=p^{k_i}p^{i/K}\) with integer \(k_i\). Applying this to a physical contour patch still requires the patch's orientation and boundary.

## Fixed standard-sector action

One can compare the cubic part of other fixed Hong--Liu labels without evaluating another saddle. Let \(m\ge1\), \(r\in\mathbb Z\) be fixed, put

$$
w=m\tau+r=x+iy,\qquad
x=r-\frac m{10},\qquad y=\frac m{2\sqrt{15}},
\tag{32}
$$

and assume \(5\nmid m\). At zero regulator, the modular bracket fractions are

$$
\left\{\frac m5\right\},\qquad
\left\{\frac{2m}5\right\},\qquad
\left\{\frac{2m}5\right\}.
\tag{33}
$$

The integer \(r\) drops out of these fractions. The two modular branches consequently give the cubic action

$$
\mathcal S_{m,r}
=-\frac{\pi i c_m}{m}\left(1+\frac{d_m}{w}\right)^2,
\tag{34}
$$

with

| \(m\bmod5\) | \(c_m\) | \(d_m\) |
| --- | --- | --- |
| \(1\) | \(1/5\) | \(2/5\) |
| \(2\) | \(-3/5\) | \(-1/5\) |
| \(3\) | \(3/5\) | \(1/5\) |
| \(4\) | \(-1/5\) | \(-2/5\) |

The general fixed-label cubic expressions are given in equations (3.47)--(3.49) of the Aharony--Benini--Mamroud--Milan source cited above. The benchmark simplification (33)--(34) follows by writing the bracketed second flavor as \(w+\{2m/5\}-1\).

Taking the real part yields

$$
\boxed{
\operatorname{Re}\mathcal S_{m,r}
=-\frac{\pi c_md_m}{\sqrt{15}}\,
\frac{x^2+d_mx+y^2}{(x^2+y^2)^2}.}
\tag{35}
$$

Since \(c_md_m>0\), positivity requires \(y<|d_m|/2\), or \(m<\sqrt{15}|d_m|\). The table leaves only \(m=1\). For \(m=1\), the quadratic \(x^2+(2/5)x+1/60\) is negative at the integer label \(r=0\) and positive at every other integer \(r\). Thus the basic label \((1,0)\) is the only fixed nonwall standard label with positive cubic action.

This algebra is not a bound on the complete complementary sum. Labels \(5\mid m\) meet a modular wall at zero regulator, labels growing with \(N\) are outside a fixed-label asymptotic, and even fixed \(m>1\) require their own Jacobian control to turn the cubic comparison into a residue estimate. These distinctions prevent (35) from being used as a dominance proof.

## Remaining signed sum

The configuration (3) is a full-source, isolated, actual-rank-\(N\) Bethe contribution with a nonzero uniform Jacobian. Equations (20) and (25) do not rely on the existence of a regular triangular-core fluctuation theorem.

The original gauge integral is reconstructed from a signed sum of isolated residues and additional grouped contributions from nonisolated Bethe loci. Establishing (21) for one term does not establish it for that sum. In particular, a bound on the number of sectors alone would not preclude cancellation with a term of the same exponential size and opposite phase. The remaining task is a uniform control of the complementary physical Bethe current, or a signed grouping identity that retains (20). The period-transfer and dense-capture calculations address that separate question.
