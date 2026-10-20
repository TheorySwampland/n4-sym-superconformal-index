# Elliptic candidate for the macroscopic scalar spectrum

Date: 2026-10-20. The exact finite-regulator spectral flow leads to an explicit candidate for the rank-\(N\) eigenvalue, its local spacing, and the scalar canonical action. The candidate first moment agrees with the independent numerical critical curve to about \(10^{-16}\) at the compared fields, without fitting a parameter. Its action agrees to the earlier action quadrature error. This identifies a concrete spectral version of the same scalar saddle.

The finite-\(N\) flow is exact. Its continuum limit and the selection of this particular branch are not proved here. In particular, this note does not establish that the actual \(N\)th eigenvalue has the predicted size or spacing. Those are precisely the inputs still needed to turn the existing occupation theorem into a canonical asymptotic.

## Actual spectral equation

Use the scalar operator and physical field

$$
A_{N,c}=D_{q_N}T\!\left(e^{Nc(z+z^{-1})}\right),
\qquad q_N=\zeta e^{-\beta/N^2},
\qquad \zeta=e^{2\pi i/5},
\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{1}
$$

Write its nonzero eigenvalues as \(\lambda_{j,N}(Nc)\). For each fixed \(N\), the source variable is \(t=Nc\), while \(q_N\) remains fixed. The direct displacement calculation in [spectral zero flow](finite-beta-spectral-zero-flow.md) proves, at a simple eigenvalue,

$$
\left(\partial_t\log\lambda_j(t)\right)^2
=4\prod_{k\ne j}
\frac{(\lambda_j-q_N\lambda_k)(\lambda_j-q_N^{-1}\lambda_k)}
{(\lambda_j-\lambda_k)^2}.
\tag{2}
$$

The product is a Fredholm spectral product. In particular, (2) concerns the actual radial regulator. It does not replace \(q_N\) by \(\zeta\) before deriving the equation. The same note gives the source germ that distinguishes the physical eigenvalue motion from the stationary vacuum solution of (2).

Let

$$
f_q(z)=\frac{(1-qz)(1-q^{-1}z)}{(1-z)^2}.
\tag{3}
$$

The useful symmetry is \(f_q(z^{-1})=f_q(z)\). Suppose, conditionally, that eigenvalues near a macroscopic index \(j=[Nx]\) can be labeled so that

$$
\frac1N\log\lambda_{[Nx],N}(Nc)\longrightarrow S(x,c),
\qquad
\frac{\lambda_{j+k,N}}{\lambda_{j,N}}\longrightarrow r(x,c)^k,
\qquad |r(x,c)|<1,
\tag{4}
$$

locally in the field. The derivative limit in \(c\) is needed as well. A sufficient tail condition for passing the product in (2) to the limit is uniform summability of

$$
\sum_{|k|>K}
\min\left(
\left|\frac{\lambda_{j+k,N}}{\lambda_{j,N}}\right|,
\left|\frac{\lambda_{j,N}}{\lambda_{j+k,N}}\right|
\right),
\tag{5}
$$

with its limit superior tending to zero as \(K\to\infty\). Indices outside the spectrum's chosen labeling are omitted. Separation from collisions at each fixed offset is also required. These assumptions allow the finitely many central factors to converge and control the remaining logarithms using \(f_q(z)=1+O(z)\) near zero.

Under these hypotheses, positive and negative offsets contribute the same factors:

$$
\prod_{k\ne j}f_{q_N}(\lambda_k/\lambda_j)
\longrightarrow F(r)^2,
\qquad
F(r)=\prod_{k\ge1}
\frac{(1-\zeta r^k)(1-\zeta^{-1}r^k)}
{(1-r^k)^2}.
\tag{6}
$$

Thus a differentiable limit satisfies

$$
S_c=\pm2F(r),\qquad S_x=\log r.
\tag{7}
$$

The second identity requires compatibility of the logarithm branches in (4). The candidate below uses the positive analytic branch, matched to the already proved top spectral exponent \(S(0,c)=2c\). The squared equation alone does not select this sign through a zero of the velocity.

## Homogeneous branch

Seek a homogeneous solution \(S(x,c)=c\Psi(x/c)\) of (7). This is an additional continuum ansatz, rather than a consequence of the existing estimates on the actual spectrum. Euler's identity gives

$$
S=cS_c+xS_x=2cF(r)+x\log r.
\tag{8}
$$

Differentiating in \(x\) and using \(S_x=\log r\) then yields the parametric relation

$$
\boxed{
x=-2c\,rF'(r),
\qquad
S(x,c)=2cF(r)+x\log r.
}
\tag{9}
$$

Put

$$
a=2-\zeta-\zeta^{-1}=4\sin^2(\pi/5).
\tag{10}
$$

Since \(F(r)=1+ar+O(r^2)\), the strong-field branch is specified by

$$
r=-\frac{x}{2ac}+O((x/c)^2),
\qquad x/c\longrightarrow0.
\tag{11}
$$

The negative sign follows from the actual scalar Cauchy interaction. It also agrees with the local Gaussian kernel, whose first spacing contains
\(\zeta/(1-\zeta)^2=-1/a\). Thus replacing this spacing by a positive modulus would lose its physical phase.

Equation (9) is a complex implicit equation. A local solution continues while \(F'(r)+rF''(r)\ne0\) and \(|r|<1\). Neither this analytic continuation criterion nor a numerical continuation proves that the actual eigenvalues follow it.

The function in (6) is explicitly elliptic. With \(r=e^{2\pi i\tau}\), \(\operatorname{Im}\tau>0\), the Jacobi product gives

$$
\boxed{
F(r)=
\frac{\vartheta_1(\pi/5\mid\tau)}
{\sin(\pi/5)\,\vartheta_1'(0\mid\tau)}.
}
\tag{12}
$$

The derivative in the denominator is with respect to the theta function's first argument. The convention has
\(\vartheta_1(z\mid\tau)=2r^{1/8}\sin z\prod_{k\ge1}(1-r^k)(1-2r^k\cos2z+r^{2k})\).
This explains the elliptic character of the spectral candidate directly from the exact zero flow. The independent saddle formulation is also elliptic, as discussed in [scalar resolvent gluing](finite-beta-scalar-resolvent-gluing.md) and in [Hoppe–Kazakov–Kostov, Section 4 and Appendix A](https://arxiv.org/abs/hep-th/9907058). An algebraic identification of the two elliptic parametrizations is not claimed here.

## Canonical action and moment

Let \(r_1(c)\) denote the branch of (9) at \(x=1\):

$$
-2c\,r_1F'(r_1)=1.
\tag{13}
$$

If the macroscopic logarithmic spectrum converges with enough control to sum its first \(N\) levels, its filled-product action would be

$$
P(c)=\int_0^1 S(x,c)\,dx.
\tag{14}
$$

This integral can be evaluated without finding the whole profile. Define the analytic primitive

$$
I(r)=\int_0^r uF'(u)^2\,du,\qquad |r|<1.
\tag{15}
$$

Integration by parts, using \(S_x=\log r\) and \(x=-2crF'(r)\), gives

$$
\boxed{
P(c)=2cF(r_1)+\frac12\log r_1+2c^2I(r_1).
}
\tag{16}
$$

Indeed,
\(\int_0^1x\log r\,dx=\frac12\log r_1-2c^2I(r_1)\);
the endpoint at zero vanishes because \(x^2\log r\to0\). Differentiating (16) cancels every term proportional to \(r_1'(c)\) by (13), so its candidate first moment is

$$
\boxed{
m(c)=\frac12P'(c)=F(r_1)+2cI(r_1).
}
\tag{17}
$$

The strong-field expansion is

$$
P(c)=2c-\frac34+\frac12\log\!\left(-\frac1{2ac}\right)+O(c^{-1}).
\tag{18}
$$

On the physical ray, choose the logarithm by continuing from (11), with \(\arg(-1/c)\in(0,\pi)\). Equations (16) and (18) are the actions of the spectral product associated with
\(\Xi_N(s)=\det(1+sA_{N,c})\).
The exact scalar normalization is

$$
[s^N]\Xi_N(s)
=q_N^{N(N-1)/2}\mathcal H_N^0(N^2c^2;q_N).
\tag{19}
$$

Consequently, a continued complex action for \(\mathcal H_N^0\) differs from (16) by \(-i\pi/5\), with this choice of \(\log q_N\). Its real action and first moment agree with those of (16). Multiplication by \((q_N;q_N)_N\) to obtain \(F_N\) also changes the real logarithm by only \(O(N\log N)\). These facts do not replace the signed coefficient by its filled product; that further step requires the occupation estimate.

## Numerical mechanism check

The script [finite_beta_elliptic_spectral_candidate.py](finite_beta_elliptic_spectral_candidate.py) computes (13), (16), and (17). It contains no finite-\(N\) spectral data and fits no parameter. Run

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite_beta_elliptic_spectral_candidate.py
```

The [saved output](finite_beta_elliptic_spectral_candidate.json) records two precisions and truncation lengths, a separate product-versus-series check, and comparison with the existing critical-curve output. For an efficient evaluation, the script uses

$$
\log F(r)
=\sum_{d\ge1}\frac{2-2\cos(2\pi d/5)}d\,\frac{r^d}{1-r^d}.
\tag{20}
$$

This gives the power series for \(F\) recursively and the primitive \(I\) by coefficient convolution. The 40-digit/140-term and 65-digit/220-term computations differ by at most \(1.19\times10^{-40}\) in the recorded sample. This is a numerical resolution check, not an interval certificate.

The physical limiting field is

$$
c(y)=\sqrt{y\,g_1(0)},
\qquad
\sqrt{g_1(0)}=1.888527682255445+0.374701025729578i.
\tag{21}
$$

Representative results are:

| \(y\) | Candidate local ratio \(r_1\) | \(\operatorname{Re}S(1,c)\) | \(\operatorname{Re}P(c)\) |
| --- | --- | --- | --- |
| \(0.25\) | \(0.057870379+0.304967551i\) | \(0.059398408\) | \(0.772525904\) |
| \(0.6\) | \(-0.015325226+0.256596011i\) | \(0.780044787\) | \(1.619273915\) |
| \(1\) | \(-0.046683097+0.219609635i\) | \(1.420767159\) | \(2.346503416\) |
| \(2\) | \(-0.073628246+0.167155746i\) | \(2.667595466\) | \(3.727333334\) |
| \(4\) | \(-0.086916350+0.117161471i\) | \(4.519954894\) | \(5.740425128\) |
| \(6.6\) | \(-0.089712774+0.081637737i\) | \(6.378074233\) | \(7.739612235\) |

At the independently available comparison fields \(y=0.25,1,2,4\), the moment (17) differs from the Chebyshev critical-curve moment by at most \(1.59\times10^{-16}\). The real action differs by \(6.20\)–\(8.35\times10^{-10}\), consistent with that calculation's action quadrature error. The comparison uses [scalar critical curve](finite-beta-scalar-critical-curve.md) without changing its equations, data, or parameters. Thus the agreement is stronger than fitting an action constant: the complex derivative agrees as well.

A continuation through 61 logarithmically spaced points in \(0.6\le y\le6.6\) gives

$$
\min\operatorname{Re}S(1,c(y))=0.7800447865\ldots,
\qquad
\max|r_1(c(y))|=0.2570532544\ldots.
\tag{22}
$$

These extrema describe the sampled candidate, not certified continuous bounds or bounds on the actual spectrum.

## Remaining spectral step

The candidate addresses exactly the missing data in the earlier [local spectral occupation theorem](finite-beta-local-spectral-occupation.md). If the actual balanced spectrum has

$$
\log|\lambda_{N,N}|=N\operatorname{Re}S(1,c)+o(N)
\tag{23}
$$

and its local ratios converge to \(r_1\) with the logarithmic-window and tail control stated there, then

$$
\frac{e_N(\lambda_{0,N},\lambda_{1,N},\ldots)}
{\lambda_{0,N}\lambda_{1,N}\cdots\lambda_{N-1,N}}
\longrightarrow
\frac1{(r_1;r_1)_\infty}\ne0.
\tag{24}
$$

An index shift of one does not affect the \(N^2\) action. In the candidate band (22), the ratio is also well inside the sufficient modulus threshold \(0.3705997\ldots\), so even the stronger absolute occupation bound would establish noncancellation after the actual spacing estimate is proved.

The unproved work is not the evaluation of the elliptic product. It is the passage from the actual eigenvalue dynamics (2), with its physical initial germ and \(q_N\)-dependent near resonances, to a labeled macroscopic branch obeying (4), (5), and (23), followed by uniform control of the logarithmic edge window. Neither the nearest-zero theorem nor the \(O(N)\) large-spectrum count proves that passage. The agreement with the independent critical curve supports this particular candidate but does not exclude branch changes or collisions in the finite-\(N\) dynamics.

Even a completed scalar spectral theorem would remain a conditional-field statement. The physical higher-mode source and its signed Gaussian average are separate parts of the full index problem.
