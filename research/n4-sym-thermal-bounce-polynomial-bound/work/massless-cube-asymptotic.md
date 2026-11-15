# Widening-cube thermal covariance asymptotic

For a fixed inner cube and fixed positive temperature, the leading difference between the massless full-space thermal covariance and the Dirichlet-cube reference comes entirely from the zero Matsubara frequency. It is a positive constant-profile term of order $L^{-1}$. The first correction is a positive three-dimensional linear-profile term of order $L^{-3}$; nonzero Matsubara contributions decay exponentially in $L$.

This is an unweighted covariance asymptotic, with an additional uniform relative-covariance trace statement. It does not by itself give a local Rényi convergence rate. The latter also uses the fractional local-purity estimates. The new derivation remains subject to independent review.

## Fixed inner geometry

Keep $I=(-R,R)^3$ and $\beta>0$ fixed, and let the reference cube $J_L=(-L,L)^3$ expand with $L>R$. Use the conventions and mode normalization of [massless-cube-resolvent.md](massless-cube-resolvent.md). Let

\[
D_L(x,y)=G_{\mathbb R^3}(x,y;0)-G_{J_L,D}(x,y;0)
\tag{1}
\]

be the zero-frequency Green-function difference. Its coincident singularities cancel, leaving a smooth separately harmonic kernel on every compact subset of $J_L\times J_L$. Laplacian scaling gives the exact identity

\[
D_L(x,y)=L^{-1}D_1(x/L,y/L).
\tag{2}
\]

Write $\mathbf1$ for the constant function on $I$, and $x_a$ for its three coordinate functions. There are shape constants $A>0$ and $B>0$ such that

\[
\boxed{
D_L=\frac A L|\mathbf1\rangle\langle\mathbf1|
+\frac B{L^3}\sum_{a=1}^3|x_a\rangle\langle x_a|
+\mathcal E_L,
\qquad \|\mathcal E_L\|_1=O(L^{-5}).
}
\tag{3}
\]

The trace norm here is the ordinary operator trace norm on $L^2(I)$. In particular, keeping only the constant profile leaves an $O(L^{-3})$ trace remainder.

## Shape coefficient

The leading coefficient is

\[
A=D_1(0,0).
\tag{4}
\]

The successive-wall formula supplies an absolutely convergent positive expression. Let

\[
\kappa_\ell(k)=\sqrt{k^2+(\pi\ell/2)^2},\qquad
\kappa_{\ell_1,\ell_2}=\frac\pi2\sqrt{\ell_1^2+\ell_2^2}.
\]

Then

\[
\boxed{
\begin{aligned}
A={}&\frac{\log2}{4\pi}\\
&+\sum_{\substack{\ell\geq1\\\ell\ {\rm odd}}}
\int_{\mathbb R}\frac{dk}{2\pi}
\frac1{\kappa_\ell(k)[e^{2\kappa_\ell(k)}+1]}\\
&+\sum_{\substack{\ell_1,\ell_2\geq1\\\ell_1,\ell_2\ {\rm odd}}}
\frac1{\kappa_{\ell_1,\ell_2}[e^{2\kappa_{\ell_1,\ell_2}}+1]}.
\end{aligned}
}
\tag{5}
\]

Only even normal profiles survive at the origin. Every normalized transverse Dirichlet factor has squared value $\sin^2(\pi\ell/2)$, selecting odd indices. At the first wall step, the transverse radial integral is

\[
\int_{\mathbb R^2}\frac{d^2k}{(2\pi)^2}
\frac1{|k|(e^{2|k|}+1)}
=\frac1{2\pi}\int_0^\infty\frac{dk}{e^{2k}+1}
=\frac{\log2}{4\pi}.
\tag{6}
\]

The two remaining terms in (5) have a positive transverse Dirichlet gap and exponential tails. Thus $A>\log2/(4\pi)>0$. Direct truncation gives the illustrative value

\[
A\simeq0.0695333859.
\tag{7}
\]

The exact definition is (5). For evaluation, the middle term can also be written as $\pi^{-1}\sum_{\ell\ {m odd}}\sum_{r\geq1}(-1)^{r-1}K_0(\pi r\ell)$ by expanding its denominator and setting $k=(\pi\ell/2)\sinh u$. No conditionally summed image series is needed.

The second coefficient is

\[
B=\partial_{x_1}\partial_{y_1}D_1(0,0),
\tag{8}
\]

and the same value applies to all three directions. Differentiating the positive profile expansion gives $B\geq0$. The first-wall odd-normal channel alone gives the strict lower bound

\[
B\geq\frac1{2\pi}\int_0^\infty\frac{k^2\,dk}{e^{2k}-1}
=\frac{\zeta(3)}{8\pi}>0.
\tag{9}
\]

## Symmetry and trace remainder

Joint cube reflections $(x_a,y_a)\mapsto(-x_a,-y_a)$ eliminate all terms with odd total degree in any coordinate pair. Permutation symmetry leaves, at quadratic order, only multiples of $|x|^2$, $|y|^2$, and $x\cdot y$. Separate harmonicity eliminates the first two. Joint inversion eliminates every odd total degree. Therefore

\[
D_1(x,y)=A+B\,x\cdot y+O((|x|+|y|)^4)
\tag{10}
\]

near the origin, which establishes the powers in (3).

To strengthen the pointwise remainder to trace norm, use the analytic mode expansion on a small fixed complex polydisc about the origin. For example, choose its radius $a>0$ so that $a(1+\sqrt2)<1$. Normal growth costs at most $e^{a\kappa}$, while the two transverse complex displacements cost at most $e^{\sqrt2a\kappa}$. The boundary coefficient $e^{-2\kappa}$ controls both kernel variables. The zero-frequency infrared corner remains integrable. Hence the Taylor series in $x$ and $y$ converges absolutely with coefficient bounds $C a^{-|\alpha|-|\gamma|}$.

Each Taylor monomial is a rank-one kernel $x^\alpha y^\gamma$, whose trace norm on $I$ is $\|x^\alpha\|_2\|x^\gamma\|_2\leq|I|R^{|\alpha|+|\gamma|}$. After (2), summing the terms of degree at least four yields $O(L^{-5})$ for sufficiently large $L$. This proves the asserted nuclear remainder without inferring trace norm from a pointwise estimate alone.

The same remainder estimate holds after reference position normalization:

\[
\boxed{
\|X_{\sigma,L}^{-1/2}\mathcal E_LX_{\sigma,L}^{-1/2}\|_1=O(L^{-5}).
}
\tag{11}
\]

Indeed, fix once and for all $R<s<L_0$ and restrict to $L\geq L_0$. Dirichlet domain monotonicity, applied to each Matsubara resolvent, gives $X_{\sigma,L}\geq X_{\sigma,L_0}$ on the inner space. The fixed-cutoff extension of a monomial through $(-s,s)^3$ therefore gives

\[
\|X_{\sigma,L}^{-1/2}x^\alpha\|
\leq C(1+|\alpha|)s^{|\alpha|},
\tag{12}
\]

uniformly in $L$. The additional polynomial Taylor-degree factor is absorbed by the convergent geometric series. This also bounds the normalized constant and linear profiles uniformly.

## Nonzero Matsubara contribution

Let $\nu_1=2\pi/\beta$. The positive wall representation gives, for every fixed $L_0>s>R$, uniform mode bounds with transverse normalization $L^{-(j-1)}$ and coefficients

\[
e^{-2L\kappa}\,[\kappa^{-1}+1+\kappa],\qquad\kappa\geq|\nu_n|.
\tag{13}
\]

The normalized mixed-mode count is uniform for $L\geq L_0$:

\[
L^{-(j-1)}\mathcal N_j(K)\leq C_{\beta,L_0}(1+K)^3.
\tag{14}
\]

On $n\ne0$, factor the exponential as

\[
e^{-2(L-s)\kappa}
=e^{-2(L-L_0)\kappa}e^{-2(L_0-s)\kappa}
\leq e^{-2\nu_1(L-L_0)}e^{-2(L_0-s)\kappa}.
\tag{15}
\]

The remaining mode integral is uniformly finite by (14), including the extra $\nu_n^2$ factor for momentum. The fixed-cube extension used in (12) supplies the same uniform inverse-position normalization. Thermal positivity supplies $P_{\sigma,L}^{-1}\leq\beta I$. Thus, both in ordinary trace norm and in the corresponding reference-normalized trace norm,

\[
\boxed{
\frac1\beta\sum_{n\ne0}\mathcal D_{n,L}=O_1(e^{-4\pi L/\beta}),
\qquad K_{P,L}=O_1(e^{-4\pi L/\beta}).
}
\tag{16}
\]

The constants absorb the fixed $L_0$ factor. The notation $O_1$ specifies trace norm; it is not an entrywise matrix estimate.

Combining the zero and nonzero frequencies gives

\[
\boxed{
X_\rho-X_{\sigma,L}
=\frac A{\beta L}|\mathbf1\rangle\langle\mathbf1|
+\frac B{\beta L^3}\sum_{a=1}^3|x_a\rangle\langle x_a|
+O_1(L^{-5})+O_1(e^{-4\pi L/\beta}),
}
\tag{17}
\]

with the same order statements after inverse-reference normalization. The position relative trace is consequently $O(L^{-1})$, the momentum relative trace is exponentially small, and the relative covariance lower bound approaches one exponentially through $b_L=(1+\beta\|K_{P,L}\|)^{-1}$. These quantify the covariance input for the widening-collar fractional-gap argument; they do not replace its modular-weighted estimate.
