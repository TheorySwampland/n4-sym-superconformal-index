# Exponential grand-fugacity zero scale at the physical field

Date: 2026-10-20. At the actual balanced regulator and a macroscopic scalar field, the grand determinant has a zero at an exponentially small rank fugacity. Its nearest-zero modulus has a sharp exponential rate, uniformly over the physical field interval $0.6\le y\le6.6$. There is also an explicit zero-free disk with the same exponential rate. Consequently the convergent rank expansion of the Toda cumulant cannot have a neighborhood of the origin independent of rank on this field scale.

This is a theorem about zeros in the auxiliary grand fugacity. It neither gives nor rules out a zero-free region for the canonical rank-$N$ function as a function of its source. The finite Bell recurrence remains valid coefficientwise outside the cumulant's convergence disk. No canonical pressure or higher-mode average is evaluated here. The derivation has not received an independent review.

## Operator and determinant

Put

$$
q_N=\zeta e^{-\beta/N^2},\qquad r_N=|q_N|,
\qquad \zeta=e^{2\pi i/5},\qquad \beta=\frac\pi{\sqrt{15}}.
\tag{1}
$$

On $\ell^2(\mathbb Z_{\ge0})$, let $D_{q_N}e_j=q_N^je_j$ and let $T(\varphi)$ denote the Toeplitz operator with symbol $\varphi$ on the unit circle. For $c$ in a fixed compact set $\mathcal C\subset\{\operatorname{Re}c>0\}$, define

$$
\varphi_{N,c}(z)=\exp[Nc(z+z^{-1})],\qquad
A_{N,c}=D_{q_N}T(\varphi_{N,c}),\qquad
M_{N,c}=e^{2N\operatorname{Re}c}.
\tag{2}
$$

The exact scalar grand determinant from [root-recurrence.md](root-recurrence.md) is

$$
\Xi_N(s;c)=\det(1+sA_{N,c}),\qquad
B_N(s;c)=\frac{\Xi_N(s;c)}{(-s;q_N)_\infty}.
\tag{3}
$$

The subscript $N$ here fixes the regulator and the field. The determinant still generates all canonical ranks:

$$
\Xi_N(s;c)=\sum_{n\ge0}s^nq_N^{n(n-1)/2}
\mathcal H_n^0(N^2c^2;q_N).
\tag{4}
$$

In particular, $N$ is not the rank degree of every term in (4). This distinction matters when interpreting the zero theorem.

The operator facts used below are Weyl's eigenvalue majorization, Lidskii's trace identity, and the Fredholm determinant zero criterion; see [Dyatlov–Zworski, Appendix B.5–B.6, Propositions B.25 and B.31 and Lemma B.32](https://math.mit.edu/~dyatlov/res/res_final.pdf). Weyl majorization applies to $f(x)=x^p$ for every $p>0$, including the value $p=1/2$ used here. All subsequent estimates are deductions for the specific operator (2).

## Singular value and trace

On the unit circle,

$$
|\varphi_{N,c}(e^{i\theta})|
=e^{2N\operatorname{Re}c\cos\theta}
\le M_{N,c}.
$$

Compression of multiplication by this symbol gives $\|T(\varphi_{N,c})\|\le M_{N,c}$. The singular values of $D_{q_N}$ are exactly $r_N^j$, $j\ge0$. Hence

$$
\boxed{s_j(A_{N,c})\le M_{N,c}r_N^j,\qquad
\|A_{N,c}\|\le M_{N,c}.}
\tag{5}
$$

In particular the operator belongs to every Schatten class with positive exponent. Its diagonal is $q_N^jI_0(2Nc)$, so its actual complex trace is

$$
\boxed{\operatorname{Tr}A_{N,c}=\frac{I_0(2Nc)}{1-q_N}.}
\tag{6}
$$

Uniformly for $c\in\mathcal C$, the elementary saddle estimate gives

$$
I_0(2Nc)=\frac{e^{2Nc}}{\sqrt{4\pi Nc}}[1+O_{\mathcal C}(N^{-1})].
\tag{7}
$$

One can obtain (7) directly from $I_0(2Nc)=\pi^{-1}\int_0^\pi e^{2Nc\cos\theta}\,d\theta$. The part bounded away from zero is exponentially smaller uniformly because $\operatorname{Re}c$ has a positive lower bound. At the remaining endpoint, rescale $\theta=N^{-1/2}u$, expand the cosine, and use the uniformly integrable complex Gaussian with positive real quadratic coefficient. The square root in (7) is the branch with positive real part.

Since $|1-q_N|$ is bounded above and below, (6)–(7) imply constants $c_0,C_0>0$, independent of $N,c$, such that for all sufficiently large $N$,

$$
c_0N^{-1/2}M_{N,c}
\le|\operatorname{Tr}A_{N,c}|
\le C_0N^{-1/2}M_{N,c}.
\tag{8}
$$

Thus the trace retains the same exponential rate as the operator-norm upper bound, despite the complex scalar parameter.

## Spectral radius lower bound

Let $R_{N,c}$ be the spectral radius of $A_{N,c}$. List its nonzero eigenvalues with algebraic multiplicity as $\lambda_j$. Weyl majorization and (5) give, for every $0<p<1$,

$$
\sum_j|\lambda_j|^p
\le\sum_j s_j(A_{N,c})^p
\le\frac{M_{N,c}^p}{1-r_N^p}.
\tag{9}
$$

Lidskii's identity and $|\lambda_j|\le R_{N,c}$ then give

$$
|\operatorname{Tr}A_{N,c}|
\le\sum_j|\lambda_j|
\le R_{N,c}^{1-p}\frac{M_{N,c}^p}{1-r_N^p}.
\tag{10}
$$

This step uses the complex trace only through its nonzero lower bound (8); it makes no assumption about eigenvalue phases or normality. Taking $p=1/2$ yields the explicit inequality

$$
R_{N,c}\ge
\frac{(1-\sqrt{r_N})^2|I_0(2Nc)|^2}
{|1-q_N|^2M_{N,c}}.
\tag{11}
$$

Since $1-\sqrt{r_N}\asymp N^{-2}$, equations (5), (8), and (11) prove

$$
\boxed{c_1N^{-5}e^{2N\operatorname{Re}c}
\le R_{N,c}\le e^{2N\operatorname{Re}c}}
\tag{12}
$$

uniformly on $\mathcal C$. The power five is a convenient sufficient loss, not a claimed sharp prefactor. Any fixed $p\in(0,1)$ in (10) gives a loss $N^{-5/[2(1-p)]}$ instead. The exponential rate is already exact in (12).

## Nearest grand zero and cumulant radius

The compact operator has a nonzero eigenvalue of modulus $R_{N,c}$, so $\Xi_N$ has a zero at $s=-1/\lambda_j$ of minimum modulus $R_{N,c}^{-1}$. Its vacuum divisor in (3) has zeros only at $s=-q_N^{-j}$, all of modulus at least one. The zero identified from (12) lies strictly inside that circle for large $N$, so it is not canceled by the vacuum divisor.

Let $\rho_N(c)$ be the nearest-zero modulus of $B_N$. Then

$$
\boxed{
e^{-2N\operatorname{Re}c}
\le\rho_N(c)
\le C_1N^5e^{-2N\operatorname{Re}c}.}
\tag{13}
$$

In particular $B_N$ is zero-free on the open disk $|s|<e^{-2N\operatorname{Re}c}$. It nevertheless has a zero at the same exponential fugacity scale, uniformly over the prescribed field set. The logarithm selected by $\log B_N(0;c)=0$ therefore has Taylor radius exactly $\rho_N(c)$ for sufficiently large $N$: there is neither a zero nor a pole closer to zero, and a genuine zero obstructs analytic continuation of that logarithm across it.

For the actual physical scalar field, set

$$
c_N(y)=\sqrt{y\,g_1(\beta/N^2)},\qquad 0.6\le y\le6.6,
\tag{14}
$$

using the square-root branch with positive real part and the exact physical $g_1$ of [finite-beta-scalar-toda.md](finite-beta-scalar-toda.md). These fields lie in one compact subset of the open right half-plane for large $N$. Thus (13) applies without freezing the source, and gives the uniform limit

$$
\boxed{
-\frac1N\log\rho_N(c_N(y))
\longrightarrow2\operatorname{Re}\sqrt{y\,g_1(0)},
\qquad 0.6\le y\le6.6.}
\tag{15}
$$

The error in replacing the right side at finite $N$ by $2\operatorname{Re}c_N(y)$ is $O(N^{-2})$; the spectral estimate contributes $O(\log N/N)$.

## Consequence for the Toda route

The rank cumulants $\ell_n(w)$ used by the exact Bell recurrence are the Taylor coefficients of $\log B_q(s,w)$. Equation (13) proves that their convergent rank series at $w=N^2c^2$ has an exponentially shrinking disk. A zero-free disk in the source variable at a few fixed canonical ranks does not address this obstruction. Likewise, a fixed-$s$ large-field formula cannot be combined with an analytic logarithm on a rank-independent disk containing the origin.

The natural scale for such a zero-free cumulant neighborhood is $s=e^{-N\sigma}$, with its boundary exponent $\operatorname{Re}\sigma=2\operatorname{Re}c$. This is not a proof that the canonical coefficient saddle sits on that boundary. The entire numerator $\Xi_N$ can still be integrated on larger Cauchy contours, and the formal finite-rank Bell algorithm remains exact; what fails is a uniform convergent logarithmic expansion around $s=0$ on a fixed disk.

The balanced resonant operator limit in [finite-beta-toda-resonant-block.md](finite-beta-toda-resonant-block.md) supplies a separate constraint: after scaling the source, the divisible-rank Toda channels retain finite feedback that is absent when the regulator is set to zero first. Together these two results identify where a uniform Toda analysis must work. Neither controls the signed canonical coefficient or the full higher-mode Gaussian average.
