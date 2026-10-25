# Finite Gram phase compression

Date: 2026-10-25. Batch 43. The finite native Cauchy kernel is an exact plethystic transform of the finite Macdonald Gram matrix in the polynomial Schur space. Its finite length cutoff does not reduce the norm of that complete Gram operator: determinant shifts turn localized Laurent tests into polynomial tests. More quantitatively, homogeneous polynomial tests of degree proportional to $N^2$ recover the absolute density norm, with a proportionality constant depending on the fixed parameters. Thus an estimate that takes this full Gram norm before the remaining native contractions must pay a genuine quadratic rank cost at some phases inside the required parameter polydisk. This concerns the actual signed finite Gram matrix, not an arbitrary positive envelope. It does not obstruct the complete signed source packet.

The entry was reread in full. No endpoint cone, previous certificate, symbolic computation, or numerical scan was repeated. The new deductions below await separate review.

## Exact finite kernel

Use the native hook products, transformed polynomial, and normalized finite pairing

$$
\mathsf H_\lambda[X]=c_\lambda P_\lambda[X/(1-u)],
\qquad
\langle P_\lambda,P_\mu\rangle_{N;h,u}
=\delta_{\lambda\mu}D_{N,\lambda}\frac{c'_\lambda}{c_\lambda}.
\tag{1}
$$

The finite boundary factor is $B_{N,\lambda}=W_ND_{N,\lambda}$, with

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
$$

Define the complete endpoint kernel

$$
\mathcal K_N[X,Y]
=\sum_{\ell(\lambda)\le N}
B_{N,\lambda}
\frac{\mathsf H_\lambda[X]\mathsf H_\lambda[Y]}{c_\lambda c'_\lambda}.
\tag{2}
$$

The full source coefficient from [the exact endpoint identity](ward-native-second-thermal-one-source-33.md#complete-endpoint-norm-reduction) is obtained by applying $r$ ordinary $p_1$ derivatives to both alphabets in (2) and then taking the residual degree-$m$ star contraction. Thus (2) retains the finite rank and boundary before the Hall comparison in [the batch-42 estimate](ward-native-fixed-thermal-coherent-radius-42.md).

Ordinary Macdonald Cauchy gives

$$
\Omega\!\left[\frac{XZ}{1-h}\right]
=\sum_{\ell(\lambda)\le N}
\frac{\mathsf H_\lambda[X]}{c'_\lambda}P_\lambda[Z]
\qquad(|Z|=N).
$$

Taking the complete finite pairing in $Z$ proves the exact signed identity

$$
\boxed{\quad
\mathcal K_N[X,Y]
=W_N\left\langle
\Omega\!\left[\frac{XZ}{1-h}\right],
\Omega\!\left[\frac{YZ}{1-h}\right]
\right\rangle_{N;h,u}.
\quad}
\tag{3}
$$

Let $\mathsf G_{N,d}(h,u)$ be the degree-$d$ finite Gram matrix in the Schur basis $\{s_\alpha:\alpha\vdash d,\ \ell(\alpha)\le N\}$. Ordinary Schur Cauchy now rewrites (3) as

$$
\boxed{\quad
\mathcal K_N[X,Y]
=W_N\sum_{d\ge0}
\sum_{\substack{\alpha,\beta\vdash d\\\ell(\alpha),\ell(\beta)\le N}}
(\mathsf G_{N,d})_{\alpha\beta}
s_\alpha[X/(1-h)]s_\beta[Y/(1-h)].
\quad}
\tag{4}
$$

In operator notation, this is the finite Schur cutoff, its actual Gram matrix, and the plethystic map $p_j\mapsto p_j/(1-h^j)$ on both sides. The Gram matrix is not replaced by an identity or a scalar projector. Formula (4) also shows where the native metric and the polynomial cutoff cease to be a commuting scalar operation.

## Actual density and polynomial Gram operator

Fix complex $h,u$ with $0<|h|,|u|<1$. Put

$$
b_j=\frac{u^j-h^j}{1-h^j},\qquad
V_N(Z)=\sum_{j\ge1}\frac{b_j}{j}p_j(Z)p_j(Z^{-1}),
\qquad
Z_N=\frac{(h;h)_\infty}{(u;u)_N(u^Nh;h)_\infty}.
\tag{5}
$$

The exact normalized finite Macdonald density relative to probability Haar measure is

$$
w_N(Z)=Z_N^{-1}e^{V_N(Z)}.
\tag{6}
$$

In particular $\int w_N\,dU=1$. This is the $q=0$ case of [the complete native Haar contraction](ward-native-accretive-thermal-packet.md#complete-cauchy-contraction), with $Z_N=(h;h)_\infty W_N$. Its diagonal factors are included. At rank one, $p_jp_{-j}=1$ and (6) is identically one, as required.

All series in (5) converge uniformly on the unitary torus. The product $Z_N$ is nonzero and, at these fixed parameters,

$$
Z_N\longrightarrow\frac{(h;h)_\infty}{(u;u)_\infty}\ne0.
\tag{7}
$$

For coefficient vectors of homogeneous symmetric polynomials $f,g$, the ordinary Hall inner product on the finite Schur space is Haar inner product, and

$$
\langle f,\mathsf G_{N,d}g\rangle_{\rm Hall}
=\int_{U(N)}\overline{f(U)}g(U)w_N(U)\,dU.
\tag{8}
$$

The conjugation in (8) is only the usual Hilbert structure on the coefficient vectors and gauge torus. The parameters of $w_N$ are not conjugated. Thus this is exactly the bilinear Macdonald Gram matrix represented as an operator in a fixed positive Hilbert metric.

Let $\mathsf G_N=\bigoplus_{d\ge0}\mathsf G_{N,d}$. Since multiplication by $w_N$ has norm $\|w_N\|_\infty$, compression gives the upper bound in

$$
\boxed{\quad
\sup_{d\ge0}\|\mathsf G_{N,d}(h,u)\|_{\rm op}
=\|w_N\|_{L^\infty(U(N))}.
\quad}
\tag{9}
$$

For the reverse inequality, choose continuous conjugation-invariant, central-charge-zero test functions localized near an orbit where $|w_N|$ is maximal, and absorb the phase of $w_N$ into one test. Symmetric charge-zero Laurent polynomials approximate these tests. Multiplying both Laurent polynomials by a sufficiently large common power of $\det Z$ turns them into homogeneous symmetric polynomials of the same degree; their Haar norms and the pairing in (8) are unchanged. This proves (9).

The mechanism in (9) is specific to the actual finite polynomial space. The length cutoff is already present in every test. Full-column shifts make that space rich enough to recover the entire multiplication-symbol norm, so a full Gram operator norm discards any further benefit expected from that cutoff.

## Quantitative phase approximation

Equation (9) alone allows arbitrarily high test degree. A weaker density norm can already be recovered in degree proportional to $N^2$.

Choose a fixed strip width

$$
0<\delta< -\log\max(|h|,|u|),
\qquad
C_\delta=2\sum_{j\ge1}\frac{|\operatorname{Im}b_j|}{j}\sinh(j\delta)<\infty.
\tag{10}
$$

The inverse phase of the actual density on the real torus is

$$
\gamma_N(Z)=\frac{Z_N}{|Z_N|}
\exp\!\left[-i\sum_{j\ge1}
\frac{\operatorname{Im}b_j}{j}p_j(Z)p_j(Z^{-1})\right],
\qquad
w_N\gamma_N=|w_N|.
\tag{11}
$$

It is symmetric and has central charge zero. It has modulus one on the real torus. If one coordinate is moved radially by at most $\delta$ while all other coordinates stay on the circle, then

$$
|p_j(Z)p_j(Z^{-1})-p_j(Z_0)p_j(Z_0^{-1})|
\le2(N-1)\sinh(j\delta).
$$

Here $Z_0$ has that coordinate returned to the circle with the same phase. Therefore

$$
|\gamma_N(Z)|\le e^{C_\delta N}
\tag{12}
$$

on every such one-coordinate strip. The convergence in (10) follows directly from $|b_j|\le(|u|^j+|h|^j)/(1-|h|^j)$.

Let $\mathsf V_K$ be the one-variable de la Vallée-Poussin Fourier cutoff. It fixes frequencies $|k|\le K$, has support in $|k|<2K$, and has $L^\infty$ operator norm at most three; one may use twice the Fejér mean of order $2K-1$ minus the Fejér mean of order $K-1$. Cauchy estimation on (12) bounds the omitted one-coordinate Fourier tail by

$$
\frac{2e^{C_\delta N-\delta K}}{1-e^{-\delta}}.
$$

Apply the same cutoff to every coordinate and set

$$
p_N=\mathsf V_K^{\otimes N}\gamma_N.
$$

A telescoping product of the $N$ cutoff operators gives

$$
\|p_N-\gamma_N\|_\infty
\le\frac{3^N e^{C_\delta N-\delta K}}{1-e^{-\delta}}.
\tag{13}
$$

Consequently the choice

$$
K_N=\left\lceil
\frac{(C_\delta+\log3+1)N+\log(1/(1-e^{-\delta}))}{\delta}
\right\rceil
\tag{14}
$$

ensures $\varepsilon_N:=\|p_N-\gamma_N\|_\infty\le e^{-N}$. The identical coordinate cutoffs preserve permutation symmetry. They also preserve central charge, since they act diagonally on the Laurent monomials. Thus every monomial of $p_N$ has total exponent zero and each individual exponent lies between $-2K_N$ and $2K_N$.

## Homogeneous critical-degree test

Define two actual symmetric polynomials by

$$
f_N(Z)=(\det Z)^{2K_N},\qquad
g_N(Z)=(\det Z)^{2K_N}p_N(Z),\qquad
d_N=2K_NN.
\tag{15}
$$

Both are homogeneous of degree $d_N$. Their Schur expansions automatically have length at most $N$, and

$$
\|f_N\|_{\rm Hall}=1,\qquad
\|g_N\|_{\rm Hall}\le1+\varepsilon_N.
$$

Equations (8), (11), and (13) imply

$$
\begin{aligned}
|\langle f_N,\mathsf G_{N,d_N}g_N\rangle_{\rm Hall}|
&=\left|\int p_Nw_N\,dU\right|\\
&\ge(1-\varepsilon_N)\int|w_N|\,dU.
\end{aligned}
$$

Therefore

$$
\boxed{\quad
\|\mathsf G_{N,d_N}(h,u)\|_{\rm op}
\ge\frac{1-e^{-N}}{1+e^{-N}}\,
\|w_N\|_{L^1(U(N))},
\qquad
\frac{d_N}{N^2}\longrightarrow
\frac{2(C_\delta+\log3+1)}{\delta}.
\quad}
\tag{16}
$$

This is a degree-controlled lower bound on the actual complex Gram matrix. It does not arise by taking an absolute value of each matrix coefficient. Any coefficient-majorant operator norm that dominates evaluation at $(h,u)$ must obey the same lower bound.

The proportionality constant in (16) depends on the fixed parameters and on $\delta$. No uniform bound on that constant is asserted when the radii approach one. In particular, (16) does not establish the obstruction at every prescribed, parameter-independent value of $d/N^2$.

## Quadratic pressure at actual parameter phases

The standard Haar logarithmic-energy lower bound used in [the absolute-bath analysis](ward-native-accretive-thermal-packet.md#sharp-scope-of-the-absolute-bath) applies to (6). For any smooth probability density $\mu$ on the circle it gives

$$
\liminf_{N\to\infty}\frac1{N^2}\log\|w_N\|_{L^1}
\ge\sum_{j\ge1}\frac{\operatorname{Re}b_j-1}{j}|\widehat\mu_j|^2.
\tag{17}
$$

The normalization (7) has zero quadratic pressure. Formula (17) can also be obtained by the same elementary quantile-box restriction of the Weyl integral: the Vandermonde contributes $-\sum_j|\widehat\mu_j|^2/j$, while the density contributes $\sum_j\operatorname{Re}b_j|\widehat\mu_j|^2/j$. No phase of the original Gram matrix was discarded in obtaining (16); the absolute density appears there through an explicit approximating test vector.

Take $d\mu_s=(1+2s\cos\theta)d\theta/(2\pi)$, with $0\le s<1/2$, and then let $s\uparrow1/2$. Since $\|w_N\|_1\ge|\int w_N|=1$, equations (16)--(17) prove

$$
\boxed{\quad
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathsf G_{N,d_N}(h,u)\|_{\rm op}
\ge\frac{(\operatorname{Re}b_1-1)_+}{4}.
\quad}
\tag{18}
$$

There are actual phases at the native corner moduli for which the right side is large. Let

$$
h_\beta=e^{-\beta+i\sqrt3\beta},\qquad
u_\beta=U_\beta e^{-i\pi/3},\qquad
0<U_\beta<1,\qquad 1-U_\beta=o(\beta).
\tag{19}
$$

These lie inside the independent parameter polydisk with radii $H=e^{-\beta}$ and $U=U_\beta$. Direct expansion gives

$$
\operatorname{Re}\frac{u_\beta-h_\beta}{1-h_\beta}-1
=\operatorname{Re}\frac{u_\beta-1}{1-h_\beta}
=\frac1{4\beta}+O(1).
\tag{20}
$$

Indeed $(e^{-i\pi/3}-1)/(1-i\sqrt3)=(1-i\sqrt3)/4$. For every fixed sufficiently small $\beta$, the construction (14)--(16) therefore supplies a degree sequence $d_N=O_\beta(N^2)$ such that

$$
\boxed{\quad
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathsf G_{N,d_N}(h_\beta,u_\beta)\|_{\rm op}
\ge\frac1{16\beta}+O(1).
\quad}
\tag{21}
$$

The $O(1)$ in (20)--(21) is as $\beta\downarrow0$, after the rank limit at each fixed parameter pair. The allowed localization constant $d_N/N^2$ can diverge in this subsequent limit.

## Consequence for finite compression

The exact identity (4) is a finite-rank formulation of the native endpoint kernel, but its Gram factor cannot be assigned a common $e^{o(N^2)}$ operator norm throughout these strict parameter polydisks. Equation (9) explains the failure of unrestricted polynomial compression, and (16)--(21) place an actual obstruction in a homogeneous degree proportional to $N^2$ at each fixed parameter pair.

This does not obstruct the complete source packet. The plethystic maps, star contraction, boundary weight, and thermal summation in (2)--(4) remain to be combined; they can cancel the large Gram directions. The complete vacuum already has a rank-independent coefficient bound, demonstrating that an isolated Gram norm can lose relevant cancellation. Nor does (21) decide a source estimate with a degree-dependent cost, since that cost may absorb a quadratic rank factor when $d$ itself is proportional to $N^2$.

A further finite-rank improvement must therefore estimate the specific contracted kernel, or a source subspace smaller than the complete homogeneous Schur block, before taking a full Gram norm. The present result identifies that necessary restriction and provides the exact signed kernel in which it must be implemented. It supplies no new pressure upper bound or entropy conclusion.
