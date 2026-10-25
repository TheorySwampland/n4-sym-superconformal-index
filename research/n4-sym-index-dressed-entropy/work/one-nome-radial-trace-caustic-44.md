# Exact radial current and the first-trace caustic

Date: 2026-10-25. Batch 44, baseline `3ee47cb`. The complete bath-weighted first-trace distribution obeys an exact scalar current equation with a conditional diffusion coefficient and a full cubic bath drift. The coefficients retain transverse trace correlations; they are not determined by the first trace alone.

The radial map also has a geometric obstruction to a naive contour rotation. At every rank $N\ge3$, its interior critical values include

$$
y_k=\left(\frac{2k-N}{N}\right)^2,
\qquad \frac N2<k<N.
$$

Each comes from one connected family of antipodal spectra. Its transverse Hessian is nondegenerate, and the complete complex bath is constant and nonzero on that critical family. A localized stationary-phase calculation therefore proves that the actual radial density is not $C^\infty$ at any of these values. These values become dense in $[0,1]$ as rank grows, while the singularity's differentiability order grows proportionally to $N^2$.

This is a finite-rank geometric statement about the full signed integral. It is not a large-rank estimate at physical frequency, a new restricted saddle ansatz, or a pressure determination. The entry was reread in full. No numerical computation or separate review was performed.

## Full radial measure

Use probability Haar measure on $U(N)$ and the complete physical bath

$$
P_m(U)=\frac1N\operatorname{Tr}U^m,\qquad
P_{-m}=\overline{P_m},\qquad P_0=1,
$$
$$
\mathcal H_N=\sum_{m\ge2}\frac{f_m}{m}|\operatorname{Tr}U^m|^2,
\qquad y(U)=|P_1(U)|^2\in[0,1].
$$

The source coefficients decay exponentially, so the bath is a smooth analytic class function on the compact group. Define the complex measure

$$
\mu_N(E)=\mathbb E\left[e^{\mathcal H_N}\mathbf1_{\{y\in E\}}\right].
$$

The physical first coefficient enters only as a scalar tilt:

$$
\boxed{
Z_N(z)=\int_0^1 e^{N^2zy}\,\mu_N(dy),\qquad
\mathcal I_N=\mathcal C^{-1}Z_N(f_1).
}
\tag{1}
$$

No bath mode has been removed from $\mu_N$. For $N\ge2$ it has a Lebesgue density, smooth on intervals of regular values of $y$. The distributional identities below do not require a density and remain valid at critical values.

## Unitary geometry and exact current

For class functions, use the Haar-symmetric unitary Brownian generator

$$
\mathscr L=\sum_{j=1}^N\partial_{\theta_j}^2+
\sum_{j=1}^N\sum_{\ell\ne j}
\cot\frac{\theta_j-\theta_\ell}{2}\,\partial_{\theta_j},
\qquad
\Gamma(F,G)=\sum_j\partial_{\theta_j}F\,\partial_{\theta_j}G.
$$

Its eigenangle expression is interpreted as the radial part of the smooth group operator. Haar integration by parts has no collision-boundary term. If $p_m=NP_m$, direct differentiation gives

$$
\mathscr Lp_1=-Np_1,\qquad
\Gamma(p_1,p_{-1})=N,\qquad
\Gamma(p_1,p_1)=-p_2.
$$

Introduce the real geometric factor and the complex full bath drift

$$
\mathfrak a(U)=y-\operatorname{Re}(P_2P_{-1}^{,2}),
$$
$$
\mathfrak b(U)=\sum_{m\ge2}f_m\operatorname{Re}
\left(P_{m-1}P_{-m}P_1-P_{m+1}P_{-m}P_{-1}\right).
\tag{2}
$$

Here $\operatorname{Re}$ acts only on the trace products, not on $f_m$. Thus the complete complex bath phases remain in $\mathfrak b$. The convergent sum differentiates termwise. The preceding identities imply

$$
\mathscr Ly=2N(N^{-2}-y),\qquad
\Gamma(y,y)=\frac2N\mathfrak a,\qquad
\Gamma(\mathcal H_N,y)=2N\mathfrak b.
\tag{3}
$$

For every smooth test function $\varphi$,

$$
0=\mathbb E\left[e^{\mathcal H_N}
\bigl(\mathscr L\varphi(y)+\Gamma(\mathcal H_N,\varphi(y))\bigr)\right]
$$

therefore becomes

$$
\boxed{
\mathbb E\left[e^{\mathcal H_N}
\left((N^{-2}-y+\mathfrak b)\varphi'(y)
+N^{-2}\mathfrak a\varphi''(y)\right)\right]=0.
}
\tag{4}
$$

Define two further compactly supported complex measures

$$
A_N(E)=\mathbb E[e^{\mathcal H_N}\mathfrak a\mathbf1_{\{y\in E\}}],
\qquad
B_N(E)=\mathbb E[e^{\mathcal H_N}\mathfrak b\mathbf1_{\{y\in E\}}].
$$

Equation (4) first says that the derivative of the current vanishes. Since every measure has compact support on the real line, the constant current is zero. In distributional form the exact result is

$$
\boxed{N^{-2}A_N'=(N^{-2}-y)\mu_N+B_N.}
\tag{5}
$$

After tilting each measure by $e^{N^2zy}$, write $\mu_{N,z},A_{N,z},B_{N,z}$. The same identity is

$$
\boxed{
N^{-2}A_{N,z}'=(N^{-2}-y)\mu_{N,z}+B_{N,z}+zA_{N,z}.
}
\tag{6}
$$

This equation includes the actual physical coefficient $z=f_1$. It is an identity of complex measures, not a positive stationary-diffusion interpretation.

## Conditional scalar equation and its missing data

On a regular interval where the density $\rho_N$ of $\mu_N$ is nonzero, write the densities of $A_N,B_N$ as $a_N\rho_N,b_N\rho_N$. These are conditional complex ratios. Both are independent of the first coupling $z$, because the scalar tilt cancels in the ratio. Wherever also $a_N\ne0$, equation (6) gives

$$
\boxed{
\frac{d}{dy}\log\rho_{N,z}(y)
=N^2\left[z-\frac{y-b_N(y)}{a_N(y)}\right]
+\frac{1-a_N'(y)}{a_N(y)}.
}
\tag{7}
$$

Thus an exact local phase derivative is $(y-b_N)/a_N$. A proposed macroscopic radial saddle would require control of these conditional functions and their analytic continuation, followed by the equation $za=y-b$. Equation (7) does not supply that control and must not be read as a closed large-rank rate equation. Zeros of the conditional densities are additional obstructions to taking their logarithm.

The underlying pointwise geometry illustrates why a universal closure is unavailable. If $P_1=\sqrt y\,e^{i\alpha}$, then

$$
\mathfrak a
=2y\,\frac1N\sum_j\sin^2(\theta_j-\alpha),
\qquad
0\le\mathfrak a\le2y(1-y).
\tag{8}
$$

The upper bound uses $N^{-1}\sum_j\cos(\theta_j-\alpha)=\sqrt y$ and Jensen's inequality. There is no positive lower bound of the same form: antipodal spectra make $\mathfrak a$ vanish at interior radial values. Moreover, positivity of the pointwise factor does not imply positivity of its conditional ratio after the complex bath is inserted.

Even among smooth positive limiting densities, fixing $P_1$ does not fix either coefficient. For $0<r<1/2$ and $2r+2|s|<1$, the circle density $(1+2r\cos\theta+2s\cos2\theta)/(2\pi)$ has $P_1=r$, $P_2=s$, and all other positive moments zero. Its pointwise limiting factors are $\mathfrak a=r^2(1-s)$ and $\mathfrak b=f_2r^2s$, although $y=r^2$ is unchanged. This is an obstruction to a closure based only on $y$, not a restriction of the physical integral to that family.

## Complete interior critical set

Suppose $p_1\ne0$. Vary $U$ through $Ue^{i\varepsilon X}$ for arbitrary Hermitian $X$. Vanishing of the differential of $y$ is equivalent to $\overline{p_1}U$ being Hermitian. Hence $e^{-i\arg p_1}U$ is a Hermitian unitary matrix and has only the eigenvalues $+1,-1$.

Choose the majority multiplicity $k>N/2$ and put $\ell=N-k$, $d=k-\ell>0$. The entire critical component is

$$
\mathcal M_k=
\left\{e^{i\alpha}V\operatorname{diag}(I_k,-I_\ell)V^{-1}
:\alpha\in\mathbb R/2\pi\mathbb Z,\ V\in U(N)\right\}.
\tag{9}
$$

For $k<N$ its critical value is strictly interior:

$$
\boxed{
y_k=\frac{d^2}{N^2},\qquad
\dim\mathcal M_k=2k\ell+1,\qquad
c_k:=\operatorname{codim}\mathcal M_k=k^2+\ell^2-1.
}
\tag{10}
$$

The component is connected. The apparent component with multiplicities exchanged is the same family after shifting $\alpha$ by $\pi$. Apart from the zero-trace critical set at $y=0$ and the endpoint $k=N$ at $y=1$, this exhausts the critical set. Those two endpoint cases are not needed for the interior argument.

## Transverse Hessian

Use Hermitian block perturbations $A\in\operatorname{Herm}(k)$ and $B\in\operatorname{Herm}(\ell)$ transverse to the conjugacy orbit. Near a point of $\mathcal M_k$,

$$
U=e^{i\alpha}\operatorname{diag}(e^{iA},-e^{iB})
$$

gives

$$
y(U)=y_k+\frac1{N^2}
\left[(\operatorname{Tr}A-\operatorname{Tr}B)^2
-d(\operatorname{Tr}A^2-\operatorname{Tr}B^2)\right]
+O(\|(A,B)\|^3).
$$

Decompose $A=aI_k+A_0$, $B=bI_\ell+B_0$, with traceless $A_0,B_0$. The quadratic term is

$$
\boxed{
\frac1{N^2}\left[k\ell(a-b)^2
-d\operatorname{Tr}A_0^2+d\operatorname{Tr}B_0^2\right].
}
\tag{11}
$$

The common block phase $a=b$ is tangent to $\mathcal M_k$. Every remaining block direction is nondegenerate. Therefore $\mathcal M_k$ is a Morse--Bott critical manifold, with

$$
\boxed{
n_+=\ell^2,\qquad n_-=k^2-1,\qquad
\sigma_k=n_+-n_-=\ell^2-k^2+1.
}
\tag{12}
$$

In particular, the vanishing of the eigenangle Vandermonde at each cluster does not remove the critical manifold from the smooth group geometry. It is accounted for by its large transverse dimension.

## Nonvanishing full-bath singularity

On $\mathcal M_k$, every bath trace is fixed up to common phase:

$$
|p_m|^2=\begin{cases}N^2,&m\text{ even},\\d^2,&m\text{ odd}.
\end{cases}
$$

Hence the complete bath is constant there,

$$
H_{N,k}=N^2\sum_{\substack{m\ge2\\m\text{ even}}}\frac{f_m}{m}
+d^2\sum_{\substack{m\ge3\\m\text{ odd}}}\frac{f_m}{m},
\qquad e^{H_{N,k}}\ne0.
\tag{13}
$$

Choose a smooth radial cutoff $\chi$ equal to one near $y_k$, supported in an interval containing no other critical value. The localized Fourier transform of the actual complex radial measure is

$$
\widehat\mu_{N,k}(\tau)=
\int\chi(y)e^{i\tau y}\,\mu_N(dy)
=\mathbb E[e^{\mathcal H_N}\chi(y)e^{i\tau y}].
$$

The clean stationary-phase formula integrates a nondegenerate normal Gaussian over each critical manifold. Its leading power is one half of the codimension, and its phase is determined by the normal signature; see [Guillemin--Sternberg, Section 15.6.3, equation (15.10)](https://people.math.harvard.edu/~shlomo/docs/Semi_Classical_Analysis_Start.pdf#page=442). Applying it to (10)--(13) yields, at fixed $N$ as $\tau\to+\infty$,

$$
\boxed{
\widehat\mu_{N,k}(\tau)
=e^{H_{N,k}}e^{i\tau y_k}e^{i\pi\sigma_k/4}
\left(\frac{2\pi}{\tau}\right)^{c_k/2}
\left[C_{N,k}+O_N(\tau^{-1})\right],
\qquad C_{N,k}>0.
}
\tag{14}
$$

Here $C_{N,k}$ is the integral over $\mathcal M_k$ of the positive Haar density divided by the square root of the absolute normal Hessian determinant. Compactness and normal nondegeneracy make it finite and strictly positive. Regular points in the support of $\chi$ contribute a term decreasing faster than every inverse power, by repeated integration by parts.

There is only one connected critical family at $y_k$. Its bath phase is constant, and its positive geometric coefficient cannot cancel internally. The leading coefficient in (14) is therefore nonzero for the actual complex bath, regardless of the signs of its Fourier coefficients. The first-mode physical tilt also multiplies this coefficient only by the nonzero number $e^{N^2f_1y_k}$.

If the radial density were $C^\infty$ near $y_k$, the Fourier transform after this smooth compact cutoff would decrease faster than every inverse power. Equation (14) contradicts that conclusion. Thus

$$
\boxed{\rho_N\text{ is not }C^\infty\text{ at every interior }y_k.}
\tag{15}
$$

In particular it cannot be the restriction of one holomorphic density across these values. The precise local representative may involve different power or logarithmic branches according to the signature and parity; that classification is not needed for (15).

The same stationary-phase estimate for negative $\tau$ gives $|\widehat\mu_{N,k}(\tau)|=O_N((1+|\tau|)^{-c_k/2})$. Fourier inversion therefore also proves that the localized density is $C^r$ for every nonnegative integer $r<c_k/2-1$. Thus the singularity is genuinely of high differentiability order; it is not a low-order cusp hidden by notation.

## Consequence for the signed radial contour

The family of interior values $y_k$ becomes dense in $[0,1]$ as $N\to\infty$. Their Fourier singularity exponent is

$$
\frac{c_k}{2}=\frac{k^2+(N-k)^2-1}{2},
$$

which is at least $N^2/4-O(1)$ and can be much larger. These singularities can therefore be invisible to every fixed differentiability order or fixed-field expansion while still obstructing a global holomorphic continuation of the exact finite-rank density.

A radial complex saddle method must specify continuations of the regular-interval densities around these singularities and preserve the resulting branch and cycle data. The original real interval in (1) remains exact; what fails is the assumption that its density can automatically be rotated as one holomorphic amplitude. This obstruction is separate from zeros or poles of the continued pair kernel in particle coordinates.

Equation (14) is a fixed-rank, large-frequency theorem. It is not uniform when $\tau$ is set equal to $N^2\operatorname{Im}f_1$: both the transverse dimension and higher fluctuation coefficients grow with rank. It supplies no bound on the contribution of the critical families at that physical frequency. Such a joint estimate, or a full complex continuation with the necessary cycle data, remains required to decide the actual signed macroscopic tail.

The companion [radial heat and source-zero equation](one-nome-radial-heat-zero-flow-44.md) gives an exact alternative in the source variable, where the transform is entire and the remaining information is encoded in its zeros. Neither formulation presently determines the physical pressure.
