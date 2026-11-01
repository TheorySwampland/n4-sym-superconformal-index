# A bounded Borel source with a large radial response

The analytic-source condition in [radial-source-kernel.md](radial-source-kernel.md) cannot be replaced by a bound on the real exterior source, even if its curvature expansion is Borel summable and every fixed correction is small. This note gives an exact example for the same classical scalar radial operator. Its normalizable response is finite at each nonresonant mass but has a calculable exponential enhancement in a joint large-mass limit.

This is a source model, not an interaction derived from string theory and not a SYM counterexample. Its expansion at the conformal boundary is smooth but nonanalytic. The example isolates an additional analytic-control requirement on any proposed level-uniform thermal-source estimate.

## Source and boundary expansion

Let $a=L^2>0$ be a dimensionless source scale and define, for $w\geq0$,

\[
j_L(w)=\int_0^\infty\frac{e^{-t}}{1+tw/a}\,dt,
\qquad J_L(w)=w^2j_L(w).
\tag{1}
\]

The symbol $L$ here is a dimensionless scale, not the AdS radius. In the eventual comparison with the retained string mass formula it will be set equal to $\Lambda=\lambda^{1/4}$.

The source obeys $0<j_L(w)\leq1$ on the entire positive radial axis, including the physical exterior $0\leq w\leq1$. For $w>0$, substitution in (1) gives

\[
j_L(w)=\frac aw e^{a/w}E_1(a/w),
\qquad E_1(x)=\int_x^\infty\frac{e^{-u}}u\,du.
\]

Its right derivatives at zero exist to every order:

\[
j_L^{(m)}(0)=(-1)^m\frac{(m!)^2}{a^m}.
\]

The exact finite geometric-series remainder is

\[
j_L(w)-\sum_{m=0}^{M-1}(-1)^m m!\left(\frac wa\right)^m
=\left(-\frac wa\right)^M
\int_0^\infty\frac{e^{-t}t^M}{1+tw/a}\,dt,
\tag{2}
\]

so its magnitude is at most $M!(w/a)^M$ for $w\geq0$. The formal coefficient series has Borel transform $(1+\xi)^{-1}$, and (1) is its unambiguous positive-direction Borel sum. At any fixed order its corrections vanish as $a\to\infty$.

Nevertheless, the Taylor series has zero radius of convergence. The poles $w=-a/t$ of the resolvents in (1) accumulate toward zero on the negative axis, producing the cut of the summed function. There is no complex disk around $w=0$ of the kind assumed in the analytic-source theorem.

## Exact response and its domain

Use $h=\Delta/4>1$, $H=h(h-1)$, and the normalized radial response $\mathscr I_h$ of the earlier note. Its resolvent identity extends from $|x|<1$ to the negative real $x$ axis:

\[
\mathscr I_h\!\left[\frac{w^2}{1-xw}\right]
=K_h(x)=\frac{1-P_{h-1}(1-2x)}{Hx}.
\tag{3}
\]

To justify using it in (1), start with $1<h<2$. The horizon-regular response integral converges at the boundary for any source bounded by a constant times $w^2$. The resolvent source is analytic in $x\in\mathbb C\setminus[1,\infty)$, as is the right side of (3); continuation from the disk proves (3) for every $x\leq0$. The positive $e^{-t}$ average is dominated by the response of $w^2$, so the source integral may be interchanged there. It follows that

\[
\boxed{
R_{h,L}:=\mathscr I_h[J_L]
=\frac aH\int_0^\infty e^{-t}
\frac{P_{h-1}(1+2t/a)-1}{t}\,dt.
}
\tag{4}
\]

The apparent singularity at $t=0$ is removable. On compact sets of $h$, the Legendre factor grows at most as a fixed power of $t$ at infinity, so (4) is analytic in $h$ after the removable zeros at $H=0$ are treated. In particular it gives the meromorphic continuation of the normalized response to every real $h>1$.

This continuation also has a direct boundary interpretation. For each fixed noninteger $h$, subtract only the finitely many local source powers whose dimensions lie below $h$. Equation (2) makes the remaining boundary integral convergent. Each subtraction involves a finite moment of $t$ against $e^{-t}$, so it commutes with the source average. A fractional $w^h$ coefficient is thus well defined despite the absence of a convergent all-order Taylor series. At integer $h$, the normalized limit (4) is finite, but the separated normalizable coefficient and its mixing dictionary have the usual resonance qualification.

For real $h>1$, $P_{h-1}(x)>1$ when $x>1$, so $R_{h,L}>0$. One proof uses the Legendre equation: starting from $P_{h-1}(1)=1$, the identity

\[
(x^2-1)P_{h-1}'(x)
=H\int_1^xP_{h-1}(y)\,dy
\]

precludes a first loss of positivity and makes the derivative strictly positive.

## A modified-Bessel representation

The response has another exact representation useful for calculation. Put $\nu=h-1$ and

\[
F_\nu(s)=\int_1^\infty e^{-sx}P_\nu(x)\,dx.
\]

Twice integrating the Legendre equation gives

\[
s^2F_\nu''+2sF_\nu'
-[s^2+\nu(\nu+1)]F_\nu=0.
\]

Its decaying solution, normalized by $F_\nu(s)\sim e^{-s}/s$ as $s\to\infty$, is

\[
\boxed{
F_\nu(s)=\sqrt{\frac2{\pi s}}\,K_{\nu+1/2}(s).
}
\tag{5}
\]

Here $K_\mu$ denotes the modified Bessel function, not the radial kernel $K_h(x)$ in (3). Its differential equation and decaying normalization are [DLMF, equations 10.25.1 and 10.25.3](https://dlmf.nist.gov/10.25). Setting $s=a/2$ and integrating the Laplace parameter once yields

\[
\boxed{
R_{h,L}=\frac aH\int_{a/2}^\infty
\left[
\sqrt{\frac2{\pi v}}e^vK_{h-1/2}(v)-\frac1v
\right]dv.
}
\tag{6}
\]

The subtraction is essential for convergence at large $v$. Equations (4) and (6) are exact; they do not truncate the factorial curvature series.

## Fixed-scale large mass

For integer $\nu=m\geq1$, the Legendre polynomial makes (4) a finite positive sum:

\[
R_{m+1,L}
=\frac a{m(m+1)}
\sum_{k=1}^m\frac{(m+k)!}{(m-k)!\,k\,k!\,a^k}.
\tag{7}
\]

Although these integer values are normalized resonance limits, their positivity allows a transparent asymptotic derivation. Relative to the $k=m$ summand, the $k=m-j$ summand is

\[
\frac{a^j}{j!}\frac m{m-j}
\prod_{r=0}^{j-1}\frac{m-r}{2m-r}
\longrightarrow\frac{(a/2)^j}{j!}.
\]

For $j\leq m/2$ this is bounded by $2(a/2)^j/j!$. The remaining sum is bounded by $m$ times the corresponding Poisson tail, which vanishes. Thus the full sum divided by its final term tends to $e^{a/2}$.

The result extends to real $\nu\to\infty$ using the positive integral for $P_\nu$ in [DLMF, equation 14.12.7](https://dlmf.nist.gov/14.12.E7). In (4), the dominant region is $t/\nu\to1$ and an angular interval of width $O(\nu^{-1/2})$. Uniformly near that region,

\[
P_\nu(1+2t/a)
=\frac{\Gamma(\nu+1/2)}{\sqrt\pi\Gamma(\nu+1)}
\left(\frac{4t}a\right)^\nu
e^{a\nu/(2t)}[1+O(\nu^{-1})].
\]

Integration contributes $e^{a/2}\Gamma(\nu)$. The bound $P_\nu(x)\leq(2x)^\nu$ controls the distant tails; near zero the Legendre equation bounds the divided difference in (4) by $H P_\nu(1+2t/a)/a$. Consequently, for every fixed $a>0$,

\[
\boxed{
R_{h,L}\sim
\frac{a e^{a/2}}{\sqrt\pi\,\nu^2(\nu+1)}
\left(\frac4a\right)^\nu\Gamma(\nu+1/2)
\sim\sqrt2\,a e^{a/2}\nu^{-3}
\left(\frac{4\nu}{ea}\right)^\nu,
\qquad\nu=h-1\to\infty.
}
\tag{8}
\]

Thus a fixed bounded exterior source can have a response growing faster than $e^{Ch}$ for every fixed $C$. The statement concerns the normalized response (4), not the entire physical thermal OPE coefficient.

## Fixed level at large source scale

The fixed-level regime is finite and provides another exact comparison. Set $h=L\sqrt n/2$, with fixed real $n>0$, and let $L\to\infty$. The positive angular integral for the Legendre function gives

\[
P_{h-1}(1+2t/L^2)\longrightarrow I_0(\sqrt{nt}),
\]

because its integrand tends to $\exp(\sqrt{nt}\cos\phi)$. The bound $P_{h-1}(1+2t/L^2)\leq\exp[2(h-1)\sqrt t/L]$, together with the divided-difference bound near zero used above, supplies an integrable majorant in (4). Hence, writing $y=n/4$,

\[
\boxed{
\lim_{L\to\infty}R_{L\sqrt n/2,L}
=\frac1y\int_0^\infty e^{-t}
\frac{I_0(2\sqrt{yt})-1}{t}\,dt
=\frac1y\sum_{k\geq1}\frac{y^k}{k\,k!}
=\frac{\operatorname{Ei}(y)-\gamma-\log y}{y}.
}
\tag{8a}
\]

The series equality follows directly from the positive series for $I_0$ and $\int e^{-t}t^{k-1}dt=(k-1)!$. The last equality can equally be taken as the definition of this regular combination of exponential integrals. It is finite at every fixed $n$. Its subsequent large-$n$ behavior is

\[
\frac{\operatorname{Ei}(n/4)-\gamma-\log(n/4)}{n/4}
\sim\frac{16}{n^2}e^{n/4}.
\tag{8b}
\]

Thus fixed-level convergence does not imply an $e^{O(\sqrt n)}$ bound uniform in level. Equations (8a)–(8b) are an iterated limit; the next calculation treats simultaneous growth without interchanging those limits.

## Joint source-scale and mass limit

There is a more relevant simultaneous limit. Let $a=L^2\to\infty$ and $h=\alpha a$ with fixed $\alpha>0$. Define

\[
d=\sqrt{1+4\alpha^2},\qquad
u_* =\frac{d-1}{2},\qquad
\eta_* =\operatorname{arsinh}(2\alpha),
\]

\[
\mathcal F(\alpha)=\alpha\eta_*-u_*.
\tag{9}
\]

Putting $t=au$ in (4), the Legendre integral has the large parameter $a$ and phase

\[
f(u)=-u+2\alpha\operatorname{arsinh}\sqrt u.
\]

It has a unique nondegenerate maximum at $u_*(1+u_*)=\alpha^2$, with
$f''(u_*)=-d/(2\alpha^2)$. Angular integration first gives
$P_{h-1}(\cosh\eta)\sim e^{(h-1/2)\eta}/\sqrt{2\pi(h-1)\sinh\eta}$ near this saddle. The remaining one-dimensional Laplace integral yields

\[
\boxed{
R_{\alpha L^2,L}
=\frac{\exp[L^2\mathcal F(\alpha)-\eta_*/2]}
{\alpha^2u_*\sqrt d\,L^4}
\,[1+O(L^{-2})].
}
\tag{10}
\]

The error is uniform for $\alpha$ in any compact subset of $(0,\infty)$. Changing $h$ by a bounded amount changes the displayed prefactor but not the exponential rate. Therefore one may choose a sequence bounded away from integer resonances without changing this conclusion.

For comparison with the restricted heavy-scalar envelope, put $\kappa=\log(4/\pi)>0$. Multiplying (10) by $e^{-4\kappa h}$ gives exponential growth precisely when

\[
\mathcal F(\alpha)>4\kappa\alpha.
\]

Since $u_*/\alpha=\tanh(\eta_*/2)$, the unique threshold solves

\[
\eta_c-\tanh(\eta_c/2)=4\log(4/\pi).
\]

Numerical solution gives

\[
\eta_c=1.641823799958978\ldots,\qquad
\alpha_c=\tfrac12\sinh\eta_c
=1.242738376290395\ldots.
\tag{11}
\]

At equality the residual behavior is $L^{-4}$; above it the product grows exponentially in $L^2$. In the retained relation $h=L\sqrt n/2$, the criterion becomes

\[
\frac n{L^2}>4\alpha_c^2
=6.177594687619546\ldots.
\tag{12}
\]

This comparison tests the strength of a source-bound hypothesis. It does not establish that the flat-string mass relation, the remaining vacuum coefficient, or this invented source describes exact SYM at these growing levels. In particular, no heavy-sector lower bound follows from it.

## The short-string boundary and a subcritical bound

The competition threshold (12) lies outside the regime in which the retained flat mass formula can be used uniformly over the spins at a level. For the leading Regge trajectory, $S\asymp n$ and the short folded-string solution has size $\rho_*\asymp\sqrt{S/\sqrt\lambda}$. With $L=\lambda^{1/4}$, this is $\rho_*\asymp\sqrt n/L$. The actual semiclassical expansion is in $S/\sqrt\lambda\ll1$, with energy beginning as $\lambda^{1/4}\sqrt{2S}$ and curvature corrections in powers of that ratio. These statements follow from [Tirziu–Tseytlin, equations (1.1)–(1.5) and section 2](https://arxiv.org/html/0806.4758#S2). Thus $n\ll L^2$ is the short-string condition for this high-spin part of a level. It is a necessary limitation on a claim uniform over spin; it is not a statement that every state at a given level has the same size.

The model itself has a simple exact bound throughout that subcritical window. The Legendre equation and positivity give

\[
\frac{P_{h-1}(1+2t/a)-1}{t}
\leq\frac Ha P_{h-1}(1+2t/a).
\]

The positive angular integral further gives

\[
P_{h-1}(1+2t/a)
\leq e^{2(h-1)\operatorname{arsinh}\sqrt{t/a}}
\leq e^{2b\sqrt t},\qquad b=\frac{h-1}{L}.
\]

Consequently, completing the square after $t=u^2$ proves

\[
R_{h,L}\leq\int_0^\infty e^{-t+2b\sqrt t}\,dt
=1+\sqrt\pi b e^{b^2}[1+\operatorname{erf}b]
\leq(1+2\sqrt\pi b)e^{b^2}.
\tag{13}
\]

In the retained mass relation $h=L\sqrt n/2>1$, this implies the all-$n$ model estimate

\[
\boxed{
R_{L\sqrt n/2,L}e^{-2\kappa L\sqrt n}
\leq(1+\sqrt{\pi n})
\exp\!\left[\frac n4-2\kappa L\sqrt n\right].
}
\tag{14}
\]

For every fixed $\epsilon<(8\kappa)^2$, the window $1\leq n\leq\epsilon L^2$ therefore has the uniform bound

\[
R_{L\sqrt n/2,L}e^{-2\kappa L\sqrt n}
\leq(1+\sqrt{\pi n})
e^{-(2\kappa-\sqrt\epsilon/4)L\sqrt n}.
\tag{15}
\]

In particular, on any window $n\leq\epsilon(L)L^2$ with $\epsilon(L)\to0$, the source's $e^{n/4}$ cost is subleading to $e^{-2\kappa L\sqrt n}$. This conclusion does not require extrapolating the fixed-$\alpha$ saddle expansion toward $\alpha=0$.

The dangerous-model threshold $n/L^2=6.1775\ldots$ is therefore not evidence for a dangerous actual high-level string contribution. It occurs after the uniformly short leading-Regge sector has ceased to justify its flat-space mass law. The example still rules out an unrestricted inference from exterior source size to an all-mass radial-response bound; within the short-string window, its explicit response preserves the favorable exponential suppression.

## Consequence for the source program

The source (1) has a uniform positive exterior bound, an unambiguous Borel sum, and arbitrarily accurate fixed-order inverse-$L^2$ asymptotics. Those facts are consistent with the large response (8)–(10). A real exterior calculation or a finite curvature expansion therefore cannot replace the complex analytic-source norm in the radial-source theorem.

The example does not exclude a useful Borel-based string estimate. It indicates what that estimate would have to control: the Borel singularity and growth data after application of the radial kernel, uniformly in level. Equivalently, the large-$t$ source components in (1), which are exponentially rare before applying the response, cannot be discarded solely from their source measure. Their Legendre amplification shifts the dominant region to $t=O(L^2)$ in (10).

The actual string source, its kinetic mixing, the complete resonant packet, and the finite-rank remainder remain unknown. The result is a precise obstruction to one proposed inference within a solvable radial source model, not a determination of problem 117.
