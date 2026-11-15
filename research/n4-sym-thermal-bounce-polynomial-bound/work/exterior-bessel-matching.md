# Exterior Bessel matching at fixed frequency

## Result

For the actual classical dimension-three scalar, the incoming horizon condition selects the recessive boundary Bessel solution at large complex spatial momentum. This statement is uniform for

\[
\omega\in\Omega\Subset\{\operatorname{Im}\omega>0\},
\qquad -\pi/4\leq\arg k\leq0,
\qquad |k|\longrightarrow\infty.
\tag{1}
\]

More precisely, replacing the part of the radial potential outside any fixed boundary collar by a bounded cutoff changes the source/response quotient by an exponentially small amount. All fixed-order frequency derivatives obey the same conclusion. The proof below retains the incoming Frobenius condition and gives its nonzero boundary source coefficient; it does not assume an operator product expansion.

Combining this matching with the local Bessel Green estimate in [kk-fixed-frequency-uv.md](kk-fixed-frequency-uv.md) proves

\[
\boxed{\partial_\omega^5G_R(\omega,k)=O_\Omega(|k|^{-4}).}
\tag{2}
\]

Thus the large spatial-momentum arc for the fifth frequency derivative has size $O(|k|^{-1})$ and vanishes. This closes the fixed-frequency noncompact arc identified in [local-momentum-cycle.md](local-momentum-cycle.md). Uniformity when $|\omega|$ also tends to infinity, including $k/\omega=O(1)$, is a separate problem. The estimate does not complete the high-frequency core-to-local transfer or the finite-rank problem.

## Spatial Liouville coordinate

Start with the full exterior equation, without a near-boundary truncation,

\[
(r^5f\varphi')'
+\left(\frac{\omega^2r}{f}-k^2r+3r^3\right)\varphi=0,
\qquad f=1-\frac{r_h^4}{r^4}.
\tag{3}
\]

Set

\[
x(r)=\int_r^\infty\frac{ds}{s^2\sqrt{f(s)}},
\qquad \ell=x(r_h),
\qquad \psi=r^{3/2}f^{1/4}\varphi.
\tag{4}
\]

The interval $0<x<\ell$ is finite. Direct differentiation gives

\[
-\psi_{xx}+V_\omega(x)\psi=-k^2\psi,
\qquad
\boxed{V_\omega=\frac34r^2f-\frac{r_h^8/r^6+\omega^2}{f}.}
\tag{5}
\]

For example, writing $z=1/r$, $a=r_h^4$, and $\rho=z^{-3/2}f^{1/4}$ gives $V_\omega=\rho_{xx}/\rho-3/z^2-\omega^2/f$ and $d/dx=\sqrt f\,d/dz$. This fixes both singular endpoint coefficients.

At the boundary,

\[
x=z+\frac{a}{10}z^5+O(z^9),
\qquad
V_\omega=\frac{3}{4x^2}-\omega^2+U_\omega(x),
\qquad
U_\omega(x)=-\frac{3a}{5}x^2-a\omega^2x^4+O_\Omega(x^6).
\tag{6}
\]

At the horizon, put $y=\ell-x$. Then

\[
r-r_h=r_h^3y^2+O(y^4),\qquad
V_\omega=\frac{\mu^2-1/4}{y^2}+W_\omega(y),
\qquad \mu=-\frac{i\omega}{2r_h}.
\tag{7}
\]

For every $b<\ell$, $W_\omega$ is bounded on $0\leq y\leq b$, uniformly on a slightly enlarged compact frequency set. The even expansion of $r-r_h$ in $y$ leaves no $1/y$ term. The incoming condition $\varphi\sim(r-r_h)^{-i\omega/(4r_h)}$ is exactly the branch

\[
h(y)\sim y^{\mu+1/2},\qquad \operatorname{Re}\mu>0,
\tag{8}
\]

after an irrelevant nonzero scalar normalization. This choice depends holomorphically on $\omega$ in the upper half-plane. Resonant integer differences of endpoint exponents cause no ambiguity for the branch with positive-real-part exponent.

## Uniform horizon Volterra estimate

Fix a compact set slightly larger than $\Omega$. Write $K=|k|$, $\sigma=\operatorname{Re}k$, and $\alpha=\operatorname{Re}\mu\geq\delta>0$. In the sector (1), $\sigma\geq K/\sqrt2$. The unperturbed incoming solution and the forward Volterra kernel are

\[
h_0(y)=2^\mu\Gamma(1+\mu)k^{-\mu}\sqrt y\,I_\mu(ky),
\]

\[
\mathcal V(y,t)=\sqrt{yt}\left[I_\mu(ky)K_\mu(kt)-K_\mu(ky)I_\mu(kt)\right],
\qquad 0<t<y.
\tag{9}
\]

The exact solution satisfies

\[
h(y)=h_0(y)+\int_0^y\mathcal V(y,t)W_\omega(t)h(t)\,dt.
\tag{10}
\]

The sign and normalization follow from $\mathcal W(K_\mu,I_\mu)=1/z$, as in [DLMF 10.28.2](https://dlmf.nist.gov/10.28.E2). The needed endpoint and sectorial Bessel estimates are [DLMF 10.30.1–2](https://dlmf.nist.gov/10.30) and [10.40.1–4](https://dlmf.nist.gov/10.40). Only these special-function inputs are used; the perturbation remainder is estimated here.

Use the envelope

\[
E(y)=y^{\alpha+1/2}(1+Ky)^{-\alpha-1/2}e^{\sigma y}.
\tag{11}
\]

The Bessel bounds, uniform for $\mu$ in the indicated compact set, give

\[
|h_0(y)|\leq CE(y),\qquad
\boxed{\frac{|\mathcal V(y,t)|E(t)}{E(y)}\leq C\frac{t}{1+Kt}.}
\tag{12}
\]

One can check (12) separately for each product in (9). Relative to the first product, the second has the additional bounded factor

\[
\left[\frac{t(1+Ky)}{y(1+Kt)}\right]^{2\alpha}e^{-2\sigma(y-t)}\leq1.
\]

Consequently the Volterra operator on $0\leq y\leq b$ has weighted norm at most $Cb/K$. Its convergent Neumann series gives $h-h_0=O(K^{-1})E$. At any fixed $b>0$, the leading coefficient is therefore nonzero and

\[
\boxed{
h(b)=\frac{2^\mu\Gamma(1+\mu)}{\sqrt{2\pi}}k^{-\mu-1/2}e^{kb}
\left[1+O_\Omega(K^{-1})\right].}
\tag{13}
\]

The derivative estimate needed for matching is stronger than merely differentiating a relative error without justification:

\[
\boxed{\frac{h_y(b)}{h(b)}=k+O_\Omega(K^{-1}).}
\tag{14}
\]

To prove it, apply $\partial_y-k$ to (10) at $y=b$. There is no lower-limit term because $\mathcal V(y,y)=0$. For the first product in (9), the Bessel derivative expansion supplies an extra $O(K^{-1})$ at fixed $b$. For the second product, the derivative costs $O(K)$, but the factor $e^{-2\sigma(b-t)}$ survives. Split its integral at $b/2$: the first part is exponentially small, while the second has an exponential boundary layer of width $O(K^{-1})$. Its integral is $O(K^{-1})E(b)$. The same estimate holds for $h_0'-kh_0$. Divide by (13) to obtain (14). In the original coordinate, at $d=\ell-b$,

\[
\frac{h_x(d)}{h(d)}=-k+O_\Omega(K^{-1}).
\tag{15}
\]

This proves that the horizon condition arrives at every fixed exterior matching point with a recessive logarithmic derivative. It also prevents a cancellation of the leading incoming-to-boundary source amplitude.

## Cutoff problem and exact matching

Choose $0<d<d_1<d_2<\ell$ and a smooth cutoff equal to one on $[0,d_1]$ and zero beyond $d_2$. Extend $U_\omega$ in (6) by this cutoff and call the result $U_\omega^c$. The cutoff equation on $x>0$ is

\[
-D''+\left[\frac{3}{4x^2}+U_\omega^c(x)\right]D=-\lambda^2D,
\qquad \lambda=\sqrt{k^2-\omega^2}=k+O_\Omega(k^{-1}),
\tag{16}
\]

where the branch is fixed by $\lambda/k\to1$. It agrees with the actual equation for $x\leq d_1$. Its recessive solution, normalized to boundary source one, will be denoted by $D$. Let $N$ be its regular boundary solution, normalized by $N=x^{3/2}(1+O(x^2))$.

For completeness, the Bessel comparison pair is

\[
d_0=\lambda\sqrt x\,K_1(\lambda x),\qquad
n_0=\frac2\lambda\sqrt x\,I_1(\lambda x),\qquad
\mathcal W(d_0,n_0)=2.
\tag{17}
\]

The forward Volterra construction for $N$ is the preceding endpoint proof with order one. For the recessive solution use the reverse Volterra equation

\[
\widetilde D(x)=d_0(x)+\frac12\int_x^\infty
\left[d_0(x)n_0(t)-n_0(x)d_0(t)\right]U_\omega^c(t)\widetilde D(t)\,dt.
\tag{18}
\]

On the support of $U_\omega^c$, the envelope $x^{-1/2}(1+|\lambda|x)^{1/2}e^{-\operatorname{Re}\lambda x}$ gives an operator norm $O(K^{-1})$. The product of the regular and recessive envelopes is $O(x/(1+Kx))$; the other kernel product carries the additional decaying factor for $t>x$. The source of $\widetilde D$ is consequently $1+O(K^{-1})$, and division by this number defines $D$. Applying $\partial_x+\lambda$ to (18) gives the reverse version of the derivative refinement above. Thus at fixed $d$,

\[
\begin{aligned}
D(d)&=\sqrt{\frac{\pi\lambda}{2}}e^{-\lambda d}[1+O_\Omega(K^{-1})],
&\frac{D'(d)}{D(d)}&=-\lambda+O_\Omega(K^{-1}),\\
N(d)&=\sqrt{\frac2\pi}\lambda^{-3/2}e^{\lambda d}[1+O_\Omega(K^{-1})],
&\frac{N'(d)}{N(d)}&=\lambda+O_\Omega(K^{-1}).
\end{aligned}
\tag{19}
\]

Write the exact incoming solution on the common interval as $h=A D+B N$. This is an identity between exact solutions. If $L_h=h'/h$, then

\[
\frac BA=\frac{D(d)}{N(d)}
\frac{L_h(d)-D'(d)/D(d)}{N'(d)/N(d)-L_h(d)}.
\tag{20}
\]

The numerator in the second factor is $O(K^{-1})$, its denominator is $2k+O(K^{-1})$, and $D/N=(\pi/2)\lambda^2e^{-2\lambda d}[1+O(K^{-1})]$. Hence

\[
\boxed{\left|\frac BA\right|\leq C_{\Omega,d}e^{-2d\operatorname{Re}k}.}
\tag{21}
\]

A weaker polynomial times this exponential would already suffice. Because $D$ has source one and $N$ has response one, (21) is exactly the difference of the incoming and cutoff source/response quotients, not just an estimate of an interior solution. In particular, the full incoming source cannot vanish for sufficiently large $|k|$ in (1).

Its leading value is explicit. With the horizon normalization (8), equations (13), (19), and (20) give

\[
\boxed{
A_{\rm in}(\omega,k)=\frac{2^\mu\Gamma(1+\mu)}{\pi}
k^{-\mu-1}e^{k\ell}[1+O_\Omega(K^{-1})].}
\tag{22}
\]

The small difference between $\lambda$ and $k$ at the fixed matching point is absorbed into the displayed error. A different nonzero horizon normalization multiplies (22) by the same scalar and leaves (21) unchanged.

All constructions are holomorphic in $\omega$ on the slightly enlarged compact set. Cauchy's formula therefore applies to (21): every fixed number of frequency derivatives has the same exponentially small bound, with a different constant. No differentiation of an uncontrolled asymptotic remainder is being assumed. The solution outside a fixed boundary collar also has an exponentially small source-normalized amplitude, times a polynomial in $|k|$ and the regular horizon factor $y^{\operatorname{Re}\mu+1/2}$; this follows directly by dividing the horizon Volterra bound by (22).

## Consequence for the ultraviolet response

Define the renormalized quotient $m$ by

\[
\psi=x^{-1/2}+\frac{\lambda^2}{2}x^{3/2}\log x+m\,x^{3/2}+\cdots.
\tag{23}
\]

Since $x-z=O(z^5)$ and $f^{-1/4}=1+O(z^4)$, this is also the response coefficient in the physical scalar expansion $\varphi=z+(\lambda^2/2)z^3\log z+mz^3+\cdots$. The Liouville change does not shift its source or response.

The source-normalized Dirichlet Bessel Green estimate of [kk-fixed-frequency-uv.md](kk-fixed-frequency-uv.md), applied to (6), gives the cutoff quotient

\[
m_c=\frac{\lambda^2}{2}\left[\log\frac\lambda2+\gamma_E-\frac12\right]
+\frac{a}{5\lambda^2}+O_\Omega(|\lambda|^{-4}).
\tag{24}
\]

The leading correction can also be read directly from the Wronskian identity

\[
m_c-m_0=-\frac12\int_0^\infty U_\omega^c(x)d_0(x)D(x)\,dx.
\tag{25}
\]

The first term of (6) and $\int_0^\infty t^3K_1(t)^2dt=2/3$ give $a/(5\lambda^2)$. The Green estimate bounds the replacement of $D$ by $d_0$ and the Taylor remainder uniformly on the complex momentum sector. The Bessel moment may be rotated from the positive real ray because the integrand is analytic between the rays and decays there. Equation (21) transfers the same controlled expansion to the full incoming response.

Expanding (24) at fixed $k$ gives

\[
\begin{aligned}
m(\omega,k)={}&\frac{k^2-\omega^2}{2}
\left[\log\frac k2+\gamma_E-\frac12\right]
-\frac{\omega^2}{4}\\
&+\frac{\omega^4/8+a/5}{k^2}+O_\Omega(|k|^{-4}).
\end{aligned}
\tag{26}
\]

The remainder is holomorphic and uniform on the enlarged frequency compact set. Five frequency derivatives annihilate every displayed term, and Cauchy's estimate bounds the differentiated remainder by $C_\Omega|k|^{-4}$. In the unit's normalization, $G_R=-(\pi^2/2)m$ up to the common local subtraction, as fixed in [kk-boundary-resonance.md](kk-boundary-resonance.md). The allowed local terms are also annihilated by these derivatives. This proves (2).

For a circular arc of radius $K$ in (1),

\[
\left|\int_{\rm arc}k^2\partial_\omega^5G_R(\omega,k)\,dk\right|
\leq C_\Omega K^{-1}\longrightarrow0.
\tag{27}
\]

Where the finite-pole cone of [local-momentum-cycle.md](local-momentum-cycle.md) also excludes poles in the enclosed sector, its finite contour identity therefore extends to the complete spatial-momentum contour. This includes the coupled cycle used there, whose angle lies between $-\pi/4$ and zero. For a general compact upper-half-plane frequency set, (27) remains valid but does not independently rule out residues from finite spatial poles.

## Scope

The proof is for the exact classical radial equation at each fixed compact upper-half-plane frequency set. It supplies a uniform incoming-to-source lower bound, exponentially small sensitivity to the distant horizon in the ultraviolet quotient, and an integrable differentiated ultraviolet tail. The companion note treats the formal first eight-derivative insertion. Constants here depend on the frequency compact set and are not estimates for a moving set with $|\omega|\to\infty$. In particular, (27) alone cannot justify replacing the full exterior response by a core connection coefficient over the whole unbounded momentum contour.

This is a new exploration derivation, pending the separate review prescribed by the research entry.
