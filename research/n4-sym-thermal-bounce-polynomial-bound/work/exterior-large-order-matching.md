# Exterior matching with a large horizon index

## Result and remaining connection problem

The fixed-frequency proof in [exterior-bessel-matching.md](exterior-bessel-matching.md) has constants depending on the horizon Bessel order. Those constants can be replaced by a uniform estimate on the limiting coupled ray

\[
\omega=We^{i\pi/4},\qquad k=sWe^{-i\pi/4},\qquad
W\longrightarrow\infty,\qquad s\geq1.
\tag{1}
\]

This includes $s\to\infty$ at an arbitrary rate. Work in horizon units $r_h=1$, and write $K=|k|=sW$. For the exact classical incoming solution normalized by $h\sim y^{1/2+\mu}$ at the horizon, where $\mu=-i\omega/2=k/(2s)$, its boundary source is

\[
\boxed{
A_{\rm in}(\omega,k)
=\frac{e^{kS_s(\ell)}}{\sqrt{\pi s k}\sqrt{1+s^{-2}}}
\left[1+O\!\left(W^{-1}+K^{-2/3}\right)\right].}
\tag{2}
\]

The phase $S_s$ is the explicit regularized exterior integral in (6) below, with its real exterior branch fixed there. The error and the threshold for nonvanishing are uniform for every $s\geq1$. A moving boundary Bessel matching point supplies the second term in the error. The angular extension below also covers a fixed small neighborhood of the limiting coupled ray and gives frequency derivative bounds for the factored remainder. This is an incoming-to-source estimate for the complete differential equation, not an estimate obtained by extending the core approximation into the large-momentum region.

The result still does not identify or bound the extracted one-bounce connection coefficient. Its relative error is algebraic, while that coefficient can be exponentially small. The complex turning point controlling a possible connection coalesces with the horizon at the Debye locations $2sy=\pm i$; the proof here stays on the real exterior and does not cross that Stokes problem. The exact missing identification is described at the end.

## Exact exterior phase

Retain the spatial Liouville coordinate and scalar normalization

\[
x=\int_r^\infty\frac{du}{u^2\sqrt{f(u)}},\qquad
\ell=x(1),\qquad y=\ell-x,\qquad
\psi=r^{3/2}f^{1/4}\varphi,\qquad f=1-r^{-4}.
\tag{3}
\]

The exact equation is

\[
\psi_{yy}=\left[k^2q_s(y)^2+V_g(y)\right]\psi,
\qquad
q_s(y)=\sqrt{1+\frac1{s^2f(y)}},
\qquad
V_g=\frac34r^2f-\frac1{r^6f}.
\tag{4}
\]

Here $\omega^2=-k^2/s^2$, and the square root $q_s$ is positive on $0<y<\ell$. There is no turning point on this exterior interval. Near the horizon,

\[
f(y)=4y^2[1+O(y^2)],\qquad
q_s(y)\sim\frac1{2sy},\qquad
V_g(y)=-\frac1{4y^2}+O(1).
\tag{5}
\]

Set $a=1/(2s)$ and define

\[
\boxed{
S_s(y)=a\log y+\int_0^y\left[q_s(v)-\frac av\right]dv.}
\tag{6}
\]

The subtraction makes the integral convergent. This convention fixes the otherwise important additive constant in the phase: $S_s(y)-a\log y\to0$ as $y\to0$. The leading incoming expression is consequently

\[
h_{\rm lead}(y)=\sqrt a\,q_s(y)^{-1/2}e^{kS_s(y)}
\sim y^{1/2+\mu},\qquad \mu=ka.
\tag{7}
\]

Keeping the full $q_s$ rather than its inverse-square horizon model is essential in a joint limit. The difference of the two phases is $O(s^{-2})$ at a fixed interior point, but its exponent is $O(W/s)$ and need not be small.

## Uniform Volterra remainder

Use $t=S_s(y)$ as a new coordinate; $t\to-\infty$ at the horizon and $dt=q_sdy$. Set $\psi=q_s^{-1/2}U$. Direct differentiation gives

\[
U_{tt}=(k^2+v_s)U,\qquad
v_s=\frac{R_s}{q_s^2},\qquad
R_s=V_g-\frac{(q_s^{-1/2})_{yy}}{q_s^{-1/2}}.
\tag{8}
\]

The leading horizon singularity in $V_g$ cancels the transport term. The useful quantitative estimate, for fixed $b<\ell$, is

\[
\boxed{
\int_{-\infty}^{S_s(b)}|v_s(t)|dt
=\int_0^b\frac{|R_s(y)|}{q_s(y)}dy
\leq C_b s.}
\tag{9}
\]

This estimate can be proved explicitly. Take

\[
q_0(y)=\sqrt{1+\frac1{4s^2y^2}},\qquad z=2sy.
\]

For the inverse-square model,

\[
R_0=-\frac1{4y^2}-\frac{(q_0^{-1/2})_{yy}}{q_0^{-1/2}}
=s^2\frac{4-z^2}{(1+z^2)^2}.
\tag{10}
\]

In particular,

\[
\int_0^\infty\frac{|R_0|}{q_0}dy
=\frac s2\int_0^\infty\frac{z|4-z^2|}{(1+z^2)^{5/2}}dz
=s\left(\frac13+\frac{2}{3\sqrt5}\right)<s.
\tag{11}
\]

For the actual geometry write $f=4y^2c(y)$ on $[0,b]$, where $c>0$ and $c=1+O(y^2)$. Then

\[
\frac{q_s^{-1/2}}{q_0^{-1/2}}
=\left[\frac{c(y)(1+z^2)}{1+c(y)z^2}\right]^{1/4}.
\tag{12}
\]

Its logarithmic first derivative is $O_b(y/(1+s^2y^2))$, and its second derivative is bounded uniformly for $s\geq1$. Also $(q_0^{-1/2})_y/q_0^{-1/2}=O(1/y)$. Thus $R_s-R_0=O_b(1)$, while $q_s\asymp_b q_0$. These facts and (11) prove (9), with a constant independent of the horizon order.

Normalize $U=\sqrt a\,e^{kt}F$. The exact incoming solution satisfies

\[
F(t)=1+\frac1{2k}\int_{-\infty}^t
\left[1-e^{-2k(t-u)}\right]v_s(u)F(u)du.
\tag{13}
\]

Because $t,u$ are real and $\operatorname{Re}k>0$, the kernel in square brackets has modulus at most two. Ordered iteration or Gronwall therefore yields

\[
\boxed{
\sup_{0<y\leq b}|F(S_s(y))-1|
\leq e^{C_bs/K}-1=e^{C_b/W}-1.}
\tag{14}
\]

This establishes a relative $O_b(W^{-1})$ incoming approximation without requiring $s\gg W$. The direct inverse-square Bessel perturbation would instead treat terms of size $W^2$ as a bounded potential and produce an insufficient $O(W/s)$ error. Equation (8) moves those terms into the exact phase before estimating the remainder.

At a fixed interior point there is also a sharper derivative estimate,

\[
\frac{h_y(b)}{h(b)}
=kq_s(b)-\frac{q_s'(b)}{2q_s(b)}+O_b(K^{-1}).
\tag{15}
\]

Indeed, differentiating (13) gives

\[
F_t(t)=\int_{-\infty}^t e^{-2k(t-u)}v_s(u)F(u)du.
\tag{16}
\]

At $y=b$, the portion with $y\geq b/2$ is $O_b(K^{-1})$ because $v_s$ is uniformly bounded there. The earlier portion is bounded by $C_bs e^{-b\operatorname{Re}k}$, also $O_b(K^{-1})$ uniformly for $s\geq1$ and sufficiently large $W$. This proves (15).

## Relation to the Debye solution

For $q_0$ in (10), the exact regularized phase is

\[
S_0(y)=\frac{\eta(2sy)-1-\log s}{2s},\qquad
\eta(z)=\sqrt{1+z^2}+\log\frac{z}{1+\sqrt{1+z^2}}.
\tag{17}
\]

The corresponding incoming solution of the model equation is

\[
h_0(y)=2^\mu\Gamma(1+\mu)k^{-\mu}\sqrt y\,I_\mu(ky)
=2^\mu\Gamma(1+\mu)k^{-\mu}\sqrt y\,I_\mu(\mu z).
\tag{18}
\]

The phase and leading amplitude in [DLMF 10.41.3 and 10.41.7](https://dlmf.nist.gov/10.41), together with [Stirling's formula](https://dlmf.nist.gov/5.11.E3), give exactly $\sqrt a\,q_0^{-1/2}e^{kS_0}$ after the displayed horizon normalization. The needed complex-order leading estimate on $\arg\mu=-\pi/4$ is independently proved by (10)–(14), so no unqualified extension of a real-order statement is required. The uniform coordinate $z=2sy$ resolves the transition between the Frobenius and large-argument regimes.

From $q_s^2-q_0^2=O_b(s^{-2})$ and $q_s+q_0\geq2$,

\[
S_s(b)-S_0(b)=O_b(s^{-2}),\qquad
k[S_s(b)-S_0(b)]=O_b(W/s).
\tag{19}
\]

Thus inserting the fixed-frequency Gamma-factor asymptotic alone can miss a large phase. Formula (7) retains it, while (14) still has a small uniform error.

## Moving boundary match

The estimate extends toward the boundary with a quantified loss. For $d=\ell-y$ small, $q_s$ remains bounded above and below, $q_s'=O(d^3/s^2)$, and $V_g=3/(4d^2)+O(d^2)$. Splitting the residual integral into a fixed horizon interval, a fixed middle interval, and the boundary collar gives

\[
\int_0^{\ell-d}\frac{|R_s|}{q_s}dy\leq C(s+d^{-1}).
\tag{20}
\]

Choose

\[
d=K^{-1/3},\qquad
q_b=\sqrt{1+s^{-2}},\qquad \lambda=kq_b=\sqrt{k^2-\omega^2}.
\tag{21}
\]

Equations (13) and (20) then yield $F=1+O(W^{-1}+K^{-2/3})$ at the matching point. The crude derivative bound from (16) is sufficient here: $|F_t|\leq C(s+d^{-1})$ for large $W$.

Near the boundary, with the spatial coordinate $x$, the exact equation is

\[
\psi_{xx}=\left[\lambda^2+\frac{3}{4x^2}+U_\omega(x)\right]\psi,
\qquad |U_\omega(x)|\leq C(x^2+W^2x^4).
\tag{22}
\]

Let $N$ be the exact normalizable solution with $N\sim x^{3/2}$. Its comparison solution is

\[
n_0(x)=\frac2\lambda\sqrt x\,I_1(\lambda x).
\]

The forward Bessel Volterra kernel used in the fixed-frequency note gives, on $0<x\leq d$, the weighted operator bound

\[
\|\mathcal V_B U_\omega\|
\leq C\int_0^d\frac{t}{1+Kt}(t^2+W^2t^4)dt
\leq\frac{C(d^3+W^2d^5)}K
\leq CK^{-2/3}.
\tag{23}
\]

The differentiated kernel has the corresponding bound at $x=d$. Since $|\lambda|d\asymp K^{2/3}$, the Bessel large-argument error is also $O(K^{-2/3})$. Therefore

\[
N(d)=\sqrt{\frac2\pi}\lambda^{-3/2}e^{\lambda d}[1+O(K^{-2/3})],
\qquad
N'(d)=\lambda N(d)[1+O(K^{-2/3})].
\tag{24}
\]

The phase has a regular boundary endpoint:

\[
q_s(\ell-d)=q_b+O(d^4/s^2),\qquad
S_s(\ell-d)=S_s(\ell)-q_bd+O(d^5/s^2).
\tag{25}
\]

The last error in the exponent is $O(Kd^5/s^2)=O(K^{-2/3})$. Combining (7), (20), and (25), with $E=W^{-1}+K^{-2/3}$, gives

\[
h(d)=\sqrt a\,q_b^{-1/2}e^{kS_s(\ell)-\lambda d}[1+O(E)],
\qquad h_x(d)=-\lambda h(d)[1+O(E)].
\tag{26}
\]

Here $h(d)$ denotes the incoming solution evaluated at boundary coordinate $x=d$. For the derivative, the errors from $F_t$, $q_s'$, and $q_s-q_b$, divided by $K$, are bounded by $C E$.

The source coefficient is an exact Wronskian, so no subtraction of exponentially large nearly equal numbers is needed. Since $N$ has normalizable coefficient one, while the source branch is $x^{-1/2}$,

\[
A_{\rm in}=\frac12\mathcal W_x(h,N)
=\frac12(hN'-h_xN).
\tag{27}
\]

Substitute (24) and (26). The two derivative terms add and give

\[
A_{\rm in}
=\sqrt{\frac{2a}{\pi k}}\,q_b^{-1}e^{kS_s(\ell)}[1+O(E)],
\tag{28}
\]

which is (2). The physical scalar is $\varphi=r^{-3/2}f^{-1/4}\psi$, and $x=r^{-1}+O(r^{-5})$, so this coefficient is also its boundary source in the stated horizon normalization. A different nonzero normalization of the incoming Frobenius solution multiplies both sides by the same factor.

## Angular neighborhood and frequency derivative

The argument extends directly to a fixed angular neighborhood; it does not merely appeal to analyticity to extend an estimate from one ray. Fix $0<\delta<\pi/12$ and suppose

\[
\left|\arg k+\frac\pi4\right|\leq\delta,
\qquad
\left|\arg\omega-\frac\pi4\right|\leq\delta,
\qquad s=|k/\omega|\geq1.
\tag{29}
\]

Define

\[
\zeta=-\frac{i\omega}{k},\qquad a=\frac\zeta2,\qquad
q_\zeta(y)=\sqrt{1+\frac{\zeta^2}{f(y)}},\qquad
S_\zeta(y)=a\log y+\int_0^y\left[q_\zeta(v)-\frac av\right]dv.
\tag{30}
\]

All branches continue from the positive-real $\zeta$ ray. Since $|\arg\zeta|\leq2\delta$, one has $|\arg q_\zeta|\leq2\delta$. Thus $\operatorname{Re}(kq_\zeta)\geq c_\delta K|q_\zeta|>0$ along the real exterior. Although $t=S_\zeta(y)$ now traces a complex curve, every forward interval obeys $\operatorname{Re}(k[t(y)-t(v)])>0$. The kernel in (13) remains bounded by two in modulus.

The residual estimate is uniform as well. For the complex model $q_0=\sqrt{1+a^2/y^2}$, the denominator obeys $|y^2+a^2|\geq c_\delta(y^2+|a|^2)$. The explicit residual in (10) therefore has weighted integral $O_\delta(|a|^{-1})=O_\delta(s)$. The amplitude comparison (12) has the same uniform derivative bounds. The full residual integral is at most $C_\delta(s+d^{-1})$. Boundary Bessel arguments remain in a closed sector of the right half-plane. Every step of the moving match consequently yields

\[
\boxed{
A_{\rm in}(\omega,k)
=P(\omega,k)[1+\mathcal E(\omega,k)],\qquad
P=\sqrt{\frac{2a}{\pi k}}\,\frac{e^{kS_\zeta(\ell)}}{\sqrt{1+\zeta^2}},\qquad
|\mathcal E|\leq C_\delta(W^{-1}+K^{-2/3}).}
\tag{31}
\]

The actual coupled approach $\arg\omega=\pi/4+\varepsilon$, $\arg k=-\pi/4+\varepsilon/3$ lies in (29) for sufficiently small positive $\varepsilon$. Hence this large-$s$ denominator estimate is uniform up to the reconstruction wall approached by that cycle.

Both $A_{\rm in}$ and the nonzero prefactor $P$ are holomorphic in this joint domain. For angles in a smaller closed neighborhood and $s\geq2$, a circle of radius $c_\delta W$ in the frequency plane, at fixed $k$, stays in the larger domain. Cauchy's estimate gives, for every fixed $j$,

\[
\boxed{
|\partial_\omega^j\mathcal E(\omega,k)|
\leq C_{j,\delta}W^{-j}(W^{-1}+K^{-2/3}).}
\tag{32}
\]

This is a derivative estimate on the incoming source after its explicit phase and prefactor have been removed. It is not an estimate on the extracted bounce remainder.

## What the estimate does not identify

The complex turning point satisfies $f(r_t)=-s^{-2}$, hence

\[
r_t=\left(\frac{s^2}{1+s^2}\right)^{1/4}<1.
\tag{33}
\]

It approaches the horizon from the interior. On the analytically continued horizon coordinate, $r-1=y^2+O(y^4)$, so its two local lifts are

\[
y_t=\pm\frac{i}{2s}+O(s^{-3}),\qquad 2sy_t=\pm i+O(s^{-2}).
\tag{34}
\]

These are the turning locations of the large-order Bessel problem. They do not obstruct the positive-real exterior proof, but a bounce connection is determined by continuation between specified complex WKB sectors, including the treatment of these locations and the inherited horizon monodromy. Equations (13)–(28) do not perform that continuation.

In particular, the exponentially growing or decaying factor in (2) belongs to the incoming source amplitude. It is not, by itself, the one-bounce multiplier appearing after the ultraviolet quotient and its lateral asymptotic sector have been extracted. Algebraic relative control of a dominant solution leaves its exponentially smaller component undetermined. To turn the present estimate into a bounce tail bound, one still needs a globally specified recessive/dominant basis on the inherited complex contour, the corresponding Stokes matrix, and an error estimate on the extracted coefficient itself. Bounding the full retarded Green function, or simply dividing an error bound for it by the presumed bounce exponential, does not supply those data.

The established advance is a uniform large-order endpoint and boundary match, including the exact branch, prefactor, nonvanishing source, and a controlled remainder. The turning-point connection and the extraction of the actual bounce remain separate. This new derivation is pending the separate review prescribed by the research entry.
