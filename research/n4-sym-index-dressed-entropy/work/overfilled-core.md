# Overfilled analytic core

Date: 2026-10-17. A periodic-plus-semilinear Chern–Simons completion vanishes exactly when its integer level \(K\) is smaller than its rank. The statement is realized by absolutely convergent bounded-strip contours, with the inverse Jacobian and the full hyperbolic Vandermonde retained. It requires neither vanishing of the vector field at a quadrature node nor scale invariance of the external source.

For ranks at most \(K\), the same construction gives finite-FI and fixed-center bounds with no global \(N^2\varepsilon_\beta\) loss. The coefficient of an unbounded external tail is controlled separately: it is \(C(d+h+1)\varepsilon_\beta\), where \(d=K-n\) is the hole count and \(h\) the number of external sources. It is not multiplied by another factor of \(N\).

These are analytic-completion statements. A compact contribution still requires a contour decomposition and its exact scalar action. The present results supply the analytic core estimate for [far-wall-compact.md](far-wall-compact.md) and the mixed-cell action analysis in [chamber-action.md](chamber-action.md); they do not identify a compact integral with a vanishing completion by themselves.

## Analytic functional

Write

\[
\Delta_h(\lambda)=\prod_{i<j}2\sinh\pi(\lambda_i-\lambda_j),
\qquad
\mathcal S_M=\{\lambda\in\mathbb C^n:
|\operatorname{Re}\lambda_i|<M\}.
\tag{1}
\]

Let \(A\) be a symmetric periodic holomorphic function on \(\mathcal S_M\), and \(B=(B_i)\) a permutation-equivariant periodic holomorphic vector field there. Periodic means invariant under each \(\lambda_i\mapsto\lambda_i+i\). A periodic holomorphic test \(P\) may contain external hyperbolic vectors, Laurent polynomials, or any other holomorphic factor on the same strip. Define

\[
\mathcal I_{n,K}[A,B;P]
=\frac1{n!}\int_{\Gamma^n}
e^{-\pi iK\sum_i\lambda_i^2}
\Delta_h(\lambda)^2
e^{A(\lambda)+\lambda\cdot B(\lambda)}
P(\lambda)\,d^n\lambda.
\tag{2}
\]

The explicit Gaussian contour

\[
\Gamma_a:\quad \lambda=-a\tanh t+it,\qquad t\in\mathbb R,
\tag{3}
\]

lies in a bounded real strip and has
\(\operatorname{Re}(-\pi iK\lambda^2)=-2\pi Ka\,t\tanh t\).
Choose nested strips with a fixed spare margin and assume

\[
\frac{\|B\|_\infty}{2\pi K}\le\epsilon_0,\qquad
\frac{\|DB\|_{\infty\to\infty}}{2\pi K}\le\frac14,
\tag{4}
\]

where \(\epsilon_0\) is smaller than one eighth of both that margin and \(a\). These assumptions can be uniform in rank even though \(\|B\|_\infty=O(n)\). The periodic factors are bounded at each fixed rank, and the semilinear term grows at most \(\|B\|_\infty\sum_i|\operatorname{Im}\lambda_i|\). Thus (2) is absolutely convergent after decreasing \(\epsilon_0\), independently of any formal-series interpretation.

## Exact normal form

The map

\[
\Phi(\lambda)=\lambda-\frac{B(\lambda)}{2\pi iK}
\tag{5}
\]

has a holomorphic inverse \(\lambda=\Psi(\mu)\) on the smaller strip. Indeed, the fixed-point equation
\(\lambda=\mu+B(\lambda)/(2\pi iK)\) is a contraction in a uniform small polydisk. Uniqueness makes the inverse periodic and permutation equivariant.

Completing the square gives

\[
-\pi iK\sum_i\lambda_i^2+\lambda\cdot B(\lambda)
=-\pi iK\sum_i\mu_i^2+
\frac{\sum_iB_i(\lambda)^2}{4\pi iK}.
\tag{6}
\]

The transformed periodic insertion is

\[
\boxed{
G(\mu)=
e^{A(\Psi(\mu))+B(\Psi(\mu))^2/(4\pi iK)}
P(\Psi(\mu))
\frac{\Delta_h(\Psi(\mu))^2}{\Delta_h(\mu)^2}
\det\left(I-\frac{DB(\Psi(\mu))}{2\pi iK}\right)^{-1}.
}
\tag{7}
\]

All apparent collision poles in (7) are removable, including collisions modulo \(i\). If \(\mu_i-\mu_j=im\), periodicity and equivariance imply
\(\Psi_i(\mu)-\Psi_j(\mu)=im\). The numerator hyperbolic sine therefore vanishes on the same smooth divisor as its denominator. Dividing each pair factor holomorphically proves removability also at intersections of collision divisors. The resulting \(G\) is symmetric and periodic.

The image \(\Phi(\Gamma_a^n)\) is a bounded periodic perturbation of \(\Gamma_a^n\). Interpolate linearly between them inside the spare strip. The quadratic exponent changes by at most \(C K\epsilon_0\sum_i|\operatorname{Im}\lambda_i|+C_n\), while (3) supplies a negative slope of order \(Ka\). Every interpolating integral is absolutely convergent, and its boundary at infinity vanishes. Cauchy's theorem therefore identifies the transformed contour integral with the ordinary bounded-strip Chern–Simons integral of \(G\).

This proves the exact analytic identity

\[
\mathcal I_{n,K}[A,B;P]=\mathcal Z_{n,K}^{-}[G].
\tag{8}
\]

No evaluation condition such as \(B(\zeta)=0\) is used.

## Overfilled zero

The finite Gaussian quadrature of [cardy-lower.md, equations (27)–(30)](cardy-lower.md) has \(K\) one-body nodes

\[
z_r=\exp\frac{2\pi i(r+\delta_K)}K,\qquad
\delta_K=
\begin{cases}
0,&K\ \text{even},\\
1/2,&K\ \text{odd},
\end{cases}
\quad 0\le r<K.
\tag{9}
\]

The Weyl denominator eliminates repeated nodes. For \(n\le K\), the unordered-subset weights satisfy

\[
|W_S|=K^{-n}|\Delta(z_S)|^2,\qquad
\sum_{|S|=n}|W_S|=1.
\tag{10}
\]

For \(n>K\), no subset remains. Uniform Laurent approximation on a slightly smaller annulus extends the finite formula to the holomorphic \(G\) in (7). The approximation is at each rank and uses the convergent contour above; it does not require a rank-uniform bound on that contour's total variation. Consequently,

\[
\boxed{\mathcal I_{n,K}[A,B;P]=0,\qquad n>K.}
\tag{11}
\]

For \(n\le K\),

\[
\boxed{
|\mathcal I_{n,K}[A,B;P]|
\le\max_{|S|=n}|G(i\theta_S)|.
}
\tag{12}
\]

The full periodic test is retained in both statements. The conclusion includes a semilinear elliptic modular remainder whenever its exact Fourier representation satisfies (4).

## Fixed-center trace

On \(H_n=\{\lambda:\sum_i\lambda_i=0\}\), replace \(B\) by
\[
B_H=B-\frac1n\left(\sum_iB_i\right)\mathbf1.
\tag{13}
\]
This leaves \(\lambda\cdot B\) unchanged on \(H_n\), and the normal form now maps \(H_n\) to itself. The inverse determinant in (7) is restricted to \(H_n\).

One explicit convergent contour is

\[
\lambda_i(y)=
-\frac a2\left(\tanh y_i-\frac1n\sum_j\tanh y_j\right)+iy_i,
\qquad y\in H_n.
\tag{14}
\]

Its real parts lie in \([-a,a]\), and

\[
\operatorname{Re}\left(-\pi iK\sum_i\lambda_i(y)^2\right)
=-\pi Ka\sum_i y_i\tanh y_i
\le-\pi Ka\|y\|_1+C_n.
\tag{15}
\]

The same small perturbation and homotopy proof applies. The root-lattice quadrature of [contour-tail.md, equations (3)–(9)](contour-tail.md) has total absolute weight \(\sqrt n\) for \(n\le K\) and vanishes for \(n>K\). Therefore

\[
\boxed{
\mathfrak I_{n,K}^{H}[A,B;P]=0\quad(n>K),\qquad
|\mathfrak I_{n,K}^{H}[A,B;P]|
\le\sqrt n\,\max|G_H|\quad(n\le K).
}
\tag{16}
\]

The measure is induced Euclidean measure, with the same \(1/n!\) convention as (2). Scale invariance of \(A,B,P\) is unnecessary. An affine trace \(\sum\lambda_i=-T\) is treated by \(\lambda_i=x_i-T/n\), retaining the exact scalar

\[
\exp\left(-\frac{\pi iK T^2}{n}\right).
\tag{17}
\]

Every external source must be shifted with that center. Projecting \(B\) on the final remaining trace hyperplane is valid; silently dropping the center component of an internal subgroup before all compensating terms are included is not.

## Finite FI

Add \(-\pi iL\sum_i\lambda_i\) to (2), and put

\[
s=-\frac{L}{2K},\qquad \lambda_i=s+x_i.
\tag{18}
\]

Then

\[
-\pi iK\sum_i\lambda_i^2-\pi iL\sum_i\lambda_i
=-\pi iK\sum_ix_i^2+\frac{\pi inL^2}{4K}.
\tag{19}
\]

The data for the normal form in \(x\) are

\[
A_s(x)=A(s+x)+s\sum_iB_i(s+x),\quad
B_s(x)=B(s+x),\quad P_s(x)=P(s+x).
\tag{20}
\]

In particular, the term \(s\sum_iB_i\) must be retained unless that sum vanishes for the remaining core. After conditioning on external coordinates, it need not vanish even if the original larger field was projected.

Let \(G_s\) be (7) constructed from (20). If the shifted contour and its spare strip remain in the analytic cell, the exact finite-FI formula is

\[
\boxed{
\mathcal I_{n,K}(L)
=e^{\pi inL^2/(4K)}
\sum_{|S|=n}W_S G_s(i\theta_S).
}
\tag{21}
\]

For \(n>K\), its right side is zero. For the convention
\[
L=e^{i\theta}\ell,\qquad \ell\in\mathbb R,\quad 0<\theta<\pi/2,
\]
the explicit scalar has modulus

\[
\left|e^{\pi inL^2/(4K)}\right|
=\exp\left[-\frac{\pi n}{4K}\sin(2\theta)\ell^2\right].
\tag{22}
\]

The band restriction is geometric, not a loss in the Gaussian estimate: it suffices that \(|\operatorname{Re}s|\) fit inside the reserved real-strip margin. For example, a product completion with real endpoints \(\pm M\) can be deformed to \(s+\Gamma_{M/2}\) when \(|\operatorname{Re}s|\le M/4\), within the original strip. The Gaussian after completion of the square decays on the whole homotopy. This avoids translating a full-width contour outside its analytic cell.

## Pair and source norm

Equivariance alone proves (11), but a bound depending on holes needs the pair/source structure of the modular remainder. Here is a sufficient class. Set \(z_i=e^{2\pi\lambda_i}\), \(p_m=\sum_i z_i^m\), and write

\[
\begin{aligned}
A(\lambda)
={}&A_c+\sum_{m\ge1}a_m(p_mp_{-m}-c_n)\\
&+\sum_{e=1}^h\sum_{m\ne0}
(a_{e,m}-\Xi_e b_{e,m})p_m,\\
B_i(\lambda)
={}&\sum_{m\ge1}b_m
(z_i^{-m}p_m-z_i^mp_{-m})
+\sum_{e=1}^h\sum_{m\ne0}b_{e,m}z_i^m .
\end{aligned}
\tag{23}
\]

Harmless fixed numerical factors may be absorbed in the coefficients. The constant \(c_n\) is \(O(n)\), or a constant with the equivalent \(O(n)\) scalar restored in \(A_c\). The exact polynomial Cardy action is not included in \(A_c\). The parameters \(\Xi_e\) are external coordinates; their unbounded imaginary parts occur explicitly in the first line of (23), not in the small vector field.

For a strip containing all centers and contours, require a differentiated weighted norm such as

\[
\begin{aligned}
\varepsilon={}&
\sum_{m\ge1}(1+m)^4(|a_m|+|b_m|)
e^{4\pi(M+1)m}\\
&+\max_e\sum_{m\ne0}(1+|m|)^4
(|a_{e,m}|+|b_{e,m}|)
e^{2\pi(M+1)|m|}
\end{aligned}
\tag{24}
\]

to be small, with \(|A_c|\le Cn\varepsilon\). Source coefficients already contain the external Fourier phases. Their modulus depends on the fixed real brackets, but not on the unbounded imaginary parts of \(\Xi_e\). Equivalent weighted norms adapted to a translated strip give the same estimates.

All constants below follow directly from (24) and a fixed spare strip. There is no additional \(e^{CM}\) constant multiplying \(\varepsilon\). Suppose \(n+h\le C_0K\), and put \(d=K-n\ge0\). The global bounds are

\[
\|B\|_\infty+\|DB\|
\le C(n+h)\varepsilon.
\tag{25}
\]

Thus the normal form is uniformly invertible for sufficiently small \(\varepsilon\).

At an occupied \(K\)-root subset,
\[
|p_m|\le d\quad(K\nmid m),\qquad |p_m|=n\quad(K\mid m),
\tag{26}
\]
up to the common center factor already accounted for in the weighted source norm. The internal \(B\) cancels identically on multiples of \(K\). Therefore its inverse-node displacement \(t=\Psi(i\theta_S)-i\theta_S\) satisfies

\[
\|t\|_\infty\le C\frac{d+h}{K}\varepsilon.
\tag{27}
\]

The collision-sensitive estimate is stronger:

\[
\boxed{
\max_{i\ne j}
\frac{|t_i-t_j|}{|\zeta_i-\zeta_j|}
\le C\frac{d+h}{K}\varepsilon,
}
\tag{28}
\]

where \(\zeta_i=e^{2\pi i\theta_{S,i}}\). To prove it, use full-grid cancellation to replace the internal field at the unperturbed node by the negative hole sum. Its divided-difference norm is \(O(d\varepsilon)\). Taylor expansion of the antisymmetric pair kernel gives
\[
\operatorname{Lip}\bigl(B_{\rm int}(t)-B_{\rm int}(0)\bigr)
\le Cn\varepsilon(\|t\|_\infty+\operatorname{Lip}t),
\]
while a common one-body source contributes
\[
\operatorname{Lip}B_{\rm ext}(t)
\le Ch\varepsilon(1+\operatorname{Lip}t).
\]
The fixed-point equation absorbs \(C(n+h)\varepsilon/K\). The second Fourier derivatives needed here are included in (24). This proof includes the aliases; it never divides a rough \(O(\varepsilon)\) error by a root separation \(O(K^{-1})\).

Consequently, the logarithmic Vandermonde-ratio cost in (7) is \(Cn(d+h)\varepsilon\), and the inverse Jacobian costs \(Cn\varepsilon\). The internal periodic scalar costs \(C(d+h)^2\varepsilon+Cn^2\varepsilon e^{-\gamma K}\), for a fixed \(\gamma>0\) from the spare Fourier margin. The completed-square correction costs \(Cn(d+h)^2\varepsilon^2/K\).

## External tail coefficient

The source term containing \(\Xi_e\) in (23) must be summed over the core before taking absolute values. At inverse nodes, the nonalias moments remain \(O(d+h)\), with their Fourier-degree factors absorbed by (24). Aliases contribute at most \(Cn\varepsilon e^{-\gamma K}\), which is uniformly bounded by \(C\varepsilon\). Therefore

\[
\boxed{
\left|
\sum_{e,m\ne0}\Xi_e b_{e,m}p_m(\Psi(i\theta_S))
\right|
\le C(d+h+1)\varepsilon\sum_e|\Xi_e|.
}
\tag{29}
\]

The same estimate, without \(|\Xi_e|\), bounds the other nonconstant external scalar terms. External–external semilinear pair factors, when present, have at most \(h\) partners per external coordinate, so they contribute \(Ch\varepsilon\sum_e(1+|\Xi_e|)\). They fit the same scale.

This is the bound needed for growing boundary sets. In particular, it is not replaced by \(Cn(d+h)\varepsilon\sum_e|\Xi_e|\). The latter would lose a factor of \(N\) in the normal-direction estimate.

A convenient combined bound for the transformed insertion, with all polynomial scalars still separate, is

\[
\begin{aligned}
\log|G_s|
\le{}&\log|P(\Psi_s(i\theta_S)+s)|\\
&+C\varepsilon\left[
n(d+h+1)+(d+h)^2
+(d+h+1)\sum_e(1+|\Xi_e|)
\right]\\
&+Cnh\varepsilon|s|
+C\frac{n(d+h)^2}{K}\varepsilon^2 .
\end{aligned}
\tag{30}
\]

The exponentially small internal aliases have been absorbed in \(Cn\varepsilon\). The center term in (20) was bounded conservatively by \(Cnh\varepsilon|s|\); it could also be estimated using moments, but that improvement is unnecessary for finite FI.

For \(L=e^{i\theta}\ell\), the term involving \(|s|=|\ell|/(2K)\) is absorbed into a fixed fraction of (22), costing at most
\[
C\frac{nh^2}{K}\varepsilon^2.
\tag{31}
\]
Thus the finite-FI bound retains Gaussian decay in \(\ell\), uniformly throughout its allowed band.

## Periodic test and minor

Exact external hyperbolic vector factors need no character expansion. At an inverse node, with \(|\operatorname{Re}s|\le qM\) and \(|\operatorname{Re}\Xi_e|\le M_e\),

\[
\left|
\prod_{i,e}4\sinh^2\pi(\lambda_i-\Xi_e)
\right|
\le\exp\left[
Cn\sum_e(1+M_e+|\operatorname{Re}s|)
\right].
\tag{32}
\]

The small displacement (27) only changes the constant. This factor remains an exact periodic test in (7), including its zeros.

If a determinant-minor representation instead introduces two Schur polynomials with partitions contained in \(r\times n\) rectangles, then on \(|z_i|\le e^{2\pi M_*}\),

\[
|s_\lambda(z)s_\nu(z)|
\le\exp[C rn(1+M_*)].
\tag{33}
\]

Indeed each Schur representation embeds into a tensor product of at most \(r\) exterior powers of \(\mathbb C^n\), giving dimension at most \(2^{rn}\); its degree is at most \(rn\). No \(\log n\) loss is required.

A determinant factor shifts \(L\) to \(L-2ir\). It does not change \(\operatorname{Re}s\), and its exact scalar modulus is

\[
\exp\left[
-\frac{\pi n}{4K}\sin(2\theta)\ell^2
+\frac{\pi nr}{K}\cos\theta\,\ell
\right].
\tag{34}
\]

Absorbing the linear term retains a fixed Gaussian fraction and costs \(Cnr^2/K\). In the sparse regime \(n\asymp K\asymp N\), \(r,h,d=O(H)\), \(H\le\kappa N\), this is \(O(NH)\).

Equations (21), (30), and (32) or (33) therefore give the requested finite-FI/minor estimate. In a physical strip of width \(O(\beta^{-1})\), a convenient form is

\[
\boxed{
|\mathcal I_{n,K}(e^{i\theta}\ell-2ir)|
\le
\exp\left[
CN(H+1)(1+\beta^{-1})
+C(H+1)\varepsilon_\beta\sum_e|\Xi_e|
\right]e^{-c\ell^2},
}
\tag{35}
\]

provided \(n\asymp K\asymp N\), \(d,h,r=O(H+1)\), the shifted contours stay in the common analytic strip, and \(H\le\kappa N\). Constants are independent of \(N,\ell\) and the imaginary external tails. The small \(\varepsilon_\beta\) terms not involving tails have been included in the first exponent. The fixed-center trace version has the additional explicit factor \(\sqrt n\) and the affine scalar (17), but needs no FI integration.

## Physical pole-free chamber

For an actual equal-angular clump, let its total holonomies stay in a strip of bracket width \(\delta'\), with \(2\delta'<1/3\). Require every core–external chiral bracket to stay at least \(\gamma>0\) from its chamber boundary. For one positive far outlier, sufficient margins are

\[
r-\delta'\ge\gamma,\qquad
\frac13-r-\delta'\ge\gamma,\qquad
\frac13-2\delta'\ge\gamma,
\tag{36}
\]

where \(r=t-c-1/3\). Negative far outliers and near outliers use the corresponding reflected bracket inequalities.

The exact modular Fourier coefficients in [cardy-lower.md, equation (19)](cardy-lower.md), and their conditional one-body versions, then have a weighted norm of the form

\[
\boxed{
\varepsilon_\beta
\le C\beta^{-P}\exp[-c\gamma/\beta],
\qquad 0<c<3\pi^2.
}
\tag{37}
\]

The constants and the power \(P\) do not grow with the rank or the number of external sources. Differentiating the coefficient series adds only Fourier-degree factors and powers of \(\beta^{-1}\). The factors linear in external coordinates are separated as in (23). Vertical external tails change the Fourier phases but not their moduli, since their real brackets remain fixed. Thus no \(e^{C/\beta}\) transport constant is omitted from (37).

The conditional polynomial supplies the exact signed level

\[
K=N-3h_{\rm far},
\tag{38}
\]

as derived in [contour-tail.md, equations (10)–(13)](contour-tail.md). For a final core with \(H\) external particles, \(n=N-H\):

\[
\begin{cases}
H<3h_{\rm far}:&
\text{the full semilinear analytic completion is exactly zero},\\
H\ge3h_{\rm far}:&
d=K-n=H-3h_{\rm far}\le H,
\text{ and the bounds above apply}.
\end{cases}
\tag{39}
\]

For one far outlier and \(j\) further released core particles,
\[
n=N-1-j,\quad K=N-3,\quad
j=0,1:\ \mathcal I=0,\qquad
j\ge2:\ d=j-2,\quad h=j+1.
\tag{40}
\]

The resulting external-tail coefficient is \(C(j+1)\varepsilon_\beta\), while the non-tail vector and analytic costs are at most \(CN(j+1)(1+\beta^{-1})\). These scales can be compared with the exact Gaussian boundary loss before integrating the normal variables.

The completed zero in (39) does not imply that a compact far-wall contribution is zero. It means that a justified compact-to-completed decomposition starts with boundary terms. Pole crossings invalidate the analytic strip hypotheses and must be treated separately; (37) is deliberately restricted to chambers with a positive margin.
