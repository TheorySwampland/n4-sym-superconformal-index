# Mixed source with a controlled rank cutoff

Date: 2026-10-20. A complete rank-truncated paired source has one thermal denominator per source box, a universal exponential source base, and a background cost quadratic in the rank cutoff. In particular, any cutoff polynomial in $(1-H)^{-1}$ has a single background of the form $\exp[C(1-H)^{-a}]$. This holds in the joint coefficient norm of the independent complex parameters and retains the external Cauchy factor and the full grand prefactor.

The estimate controls every source degree simultaneously. It does not bound the unrestricted rank sum: extending the cutoff beyond a fixed power of $(1-H)^{-1}$ is the remaining issue. This new derivation awaits review.

## Statement

Use the exact paired source and normalization from [the generic retained bath](ward-generic-growing-tail.md):

$$
\widehat{\mathcal A}_h
=R_\infty\sum_{N\ge0}\xi^NW_N\Pi_hK_N,
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad
\Pi_h=\operatorname{Exp}\!\left[\frac{AB}{1-h}\right].
\tag{1}
$$

Let $\eta\vdash r$, let $M\ge0$ be an integer rank cutoff, and put

$$
\mathcal C_{\eta}^{\le M}
=R_\infty\sum_{N=0}^{M}\xi^NW_N
\langle\Pi_hK_N,s_\eta[AB]\rangle_{A,B}.
\tag{2}
$$

For strict radii $0\le\rho,Q,U<1$, write

$$
\delta=1-H,\qquad
\mathcal Z(H)=(H;H)_\infty^{-1},
\qquad
B(Q,U)=\frac1{(1-Q)(1-U)(1-QU)}.
\tag{3}
$$

Then, for all $H<1$, $M,r\ge0$, and all $\eta\vdash r$,

$$
\boxed{
\|\mathcal C_\eta^{\le M}\|_{\rho,H,Q,U}
\le
A(\rho,Q,U)\,32^r f^\eta\delta^{-r}
[eB(Q,U)]^{M^2}\mathcal Z(H)^{5M^2+1}.
}
\tag{4}
$$

One possible prefactor is

$$
A(\rho,Q,U)
=\frac8{7(1-\rho)}
(-\rho;Q)_\infty(-\rho U;U)_\infty.
\tag{5}
$$

Thus, for any fixed $k\ge0$ and $L\ge1$, the restriction
$M\le L\delta^{-k}$ gives

$$
\boxed{
\|\mathcal C_\eta^{\le M}\|_{\rho,H,Q,U}
\le
A(\rho,Q,U)\,32^r f^\eta\delta^{-r}
\exp\!\left[
C(Q,U,L)\delta^{-(2k+1)}
\right].
}
\tag{6}
$$

The exponent and constant inside the last background do not depend on the source degree or shape. In particular, there is no additional $\delta^{-r}$ hidden in that background.

## Finite-rank cycle majorant

Write

$$
v_m=\frac{q^m+u^m-(qu)^m-h^m}{1-h^m},
\qquad
M_m=(1-q^m)(1-u^m).
$$

The exact Haar form of the native source is

$$
W_NK_N(A,B)=
\mathcal Z(h)
\left\langle
\exp\!\left(
\sum_{m\ge1}\frac{v_m}{m}p_m(Z)p_m(Z^{-1})
\right)
\operatorname{Exp}\!\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)BZ^{-1}}{1-h}\right]
\right\rangle_{U(N)}.
\tag{7}
$$

For $N=0$, the right side is simply $\mathcal Z(h)$.
The joint coefficient norm of the bath in (7), at each unitary eigenvalue configuration, is at most

$$
\begin{aligned}
P_N
&=\mathcal Z(H)
\exp\!\left[
N^2\sum_{m\ge1}
\frac{Q^m+U^m+(QU)^m+H^m}{m(1-H^m)}
\right]\\
&=
\mathcal Z(H)
\left[
\frac1{(Q;H)_\infty(U;H)_\infty(QU;H)_\infty(H;H)_\infty}
\right]^{N^2}\\
&\le B(Q,U)^{N^2}\mathcal Z(H)^{4N^2+1}.
\end{aligned}
\tag{8}
$$

Here $|p_m(Z)|\le N$ was used before taking the Haar average. The final inequality follows from

$$
(a;H)_\infty^{-1}
\le(1-a)^{-1}\mathcal Z(H),
\qquad 0\le a<1.
$$

The Haar measure is normalized and positive, so averaging does not enlarge this upper bound.

For a cycle partition $\alpha$, let $F_{N,\alpha}$ be the complete bath integral in (7) with the insertion

$$
\frac{M_\alpha\,p_\alpha(Z)p_\alpha(Z^{-1})}
{z_\alpha(1-h)_\alpha^2},
\qquad
M_\alpha=\prod_{m\in\alpha}M_m,
\qquad
(1-h)_\alpha=\prod_{m\in\alpha}(1-h^m).
\tag{9}
$$

The plethystic source sign $(-1)^{\ell(\alpha)}$ is omitted in this definition because it does not affect the norm. Define

$$
L_{N,a}=\sum_{\alpha\vdash a}
\|F_{N,\alpha}\|_{H,Q,U}.
$$

Retaining the original cycle centralizers gives the positive generating majorant

$$
L_{N,a}\le
P_N[z^a]\exp\!\left[
N^2\sum_{m\ge1}
\frac{(1+Q^m)(1+U^m)z^m}
{m(1-H^m)^2}
\right].
\tag{10}
$$

At $z=\delta/16$, its exponent is at most

$$
4N^2\delta^{-2}\sum_{m\ge1}\frac{z^m}{m}
\le
\frac{4N^2}{15\delta}.
\tag{11}
$$

The elementary lower bound

$$
\log\mathcal Z(H)\ge\frac{H}{1-H}=\delta^{-1}-1
$$

implies

$$
\exp\!\left(\frac{4N^2}{15\delta}\right)
\le e^{N^2}\mathcal Z(H)^{N^2}.
$$

Cauchy extraction from the positive series in (10), combined with (8), therefore gives the simultaneous all-degree estimate

$$
\boxed{
L_{N,a}
\le
16^a\delta^{-a}
[eB(Q,U)]^{N^2}\mathcal Z(H)^{5N^2+1}.
}
\tag{12}
$$

The extra thermal pressure has absorbed the whole exponential source generating function at one universal radius. No source-degree factorial was bounded separately.

## Restoring the complete paired source

The exact cycle convolution with $\Pi_h$ is the same as in [the mixed rank-one source](ward-mixed-rank-one-moment.md), equation (25), with $F_{N,\alpha}$ replacing its rank-one cycle factor:

$$
W_N\langle\Pi_hK_N,s_\eta[AB]\rangle
=
\sum_{\substack{\alpha,\kappa\\|\alpha|+|\kappa|=r}}
(-1)^{\ell(\alpha)}
\chi^\eta(\alpha\cup\kappa)
\frac{z_{\alpha\cup\kappa}}{z_\alpha z_\kappa}
\frac{F_{N,\alpha}}{(1-h)_\kappa}.
\tag{13}
$$

Although the uncontracted native source has off-diagonal cycle terms, the identical $\kappa$ in the two Cauchy alphabets forces the two remaining cycle partitions to agree. Thus (13) retains exactly one original finite-source centralizer.

Use

$$
|\chi^\eta(\alpha\cup\kappa)|\le f^\eta,
\qquad
\frac{z_{\alpha\cup\kappa}}{z_\alpha z_\kappa}\le2^r,
$$

and

$$
\sum_{\kappa\vdash b}
\|(1-h)_\kappa^{-1}\|_H
\le p(b)\delta^{-b}
\le2^b\delta^{-b}.
$$

Equation (12) then gives

$$
\begin{aligned}
\left\|W_N\langle\Pi_hK_N,s_\eta[AB]\rangle\right\|
&\le
f^\eta[eB]^{N^2}\mathcal Z(H)^{5N^2+1}
\delta^{-r}\,2^r\sum_{a+b=r}16^a2^b\\
&\le
\frac87\,32^r f^\eta\delta^{-r}
[eB]^{N^2}\mathcal Z(H)^{5N^2+1}.
\end{aligned}
\tag{14}
$$

Finally,

$$
\|R_\infty\|_{\rho,Q,U}
=(-\rho;Q)_\infty(-\rho U;U)_\infty,
$$

and the background on the right side of (14) increases with $N$. Summing $\rho^N$ for $0\le N\le M$ proves (4).

## Background pressure

For $0<H<1$, the standard positive series gives

$$
\log\mathcal Z(H)
\le\frac{A_0}{-\log H}
\le\frac{A_0}{1-H},
\qquad A_0=\frac{\pi^2}{6}.
$$

Thus the background in (4) is bounded by

$$
\exp\!\left[
M^2\log(eB)
\frac{A_0(5M^2+1)}{\delta}
\right],
$$

which proves (6); $H=0$ follows directly.

## Uniform degree consequence

The degree cutoff can be substantially larger than a fixed power of $\delta^{-1}$. Put

$$
\ell_d=\log(d+2),
\qquad
M_d=\left\lfloor\frac{\sqrt d}{\ell_d^2}\right\rfloor.
\tag{15}
$$

For a valid partition $\mu=(d-b,\tau)$, define its rank-truncated character contribution by the exact extended source

$$
X_\mu^{\le M_d}
=[h^d]\left\langle
R_\infty\sum_{N=0}^{M_d}\xi^NW_N\Pi_hK_N,\,
s_\tau[hAB-1]
\right\rangle_{A,B}.
\tag{16}
$$

This is the native rank decomposition of the complete character, with the full grand prefactor retained.
There is one common sequence $a_d(\rho,Q,U)=\exp(o(d))$ such that

$$
\boxed{
\|X_\mu^{\le M_d}\|_{\rho,Q,U}
\le
a_d(\rho,Q,U)\,f^\mu\,512^b
\le
a_d(\rho,Q,U)\,f^\mu\,512^{\kappa_*(\tau)}
}
\tag{17}
$$

simultaneously for every valid $\mu$ satisfying

$$
b>\frac{d}{\log^2(d+2)}.
\tag{18}
$$

Here $\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j)\ge b$. The exponential base is independent of the strict parameter radii, of $d$, and of the shape.

To prove the claim, use the exact Bernstein source

$$
s_\tau[hV-1]
=\sum_{k=0}^b(-1)^k h^{b-k}s_{\tau/(1^k)}[V].
$$

The skew Schur function in the $k$th term is Schur-positive of degree $r=b-k$, and its representation dimension is at most $f^\tau$. Thus (4) implies

$$
\left\|
\left\langle\widehat{\mathcal A}_h^{\le M},
s_\tau[hAB-1]\right\rangle
\right\|_{\rho,H,Q,U}
\le
\frac{32}{31}A(\rho,Q,U)\,
f^\tau\left(\frac{32}{\delta}\right)^b
[eB]^{M^2}\mathcal Z(H)^{5M^2+1}.
\tag{19}
$$

Indeed,
$\sum_{r=0}^b(32/\delta)^r\le(32/31)(32/\delta)^b$.
The bound uses the already completed paired source, so no additional heat operator or thermal source cost is needed.

For $b\ge1$, choose

$$
H=\frac{d}{d+b},
\qquad
\delta=\frac{b}{d+b}.
\tag{20}
$$

The all-shape dimension comparison is

$$
f^\mu\ge2^{-b}\binom db f^\tau.
$$

Moreover,

$$
\begin{aligned}
\frac{H^{-d}\delta^{-b}}{\binom db}
&\le
\left(1+\frac bd\right)^d
\left(1+\frac bd\right)^b\\
&\le(2e)^b,
\end{aligned}
\tag{21}
$$

where $\binom db\ge(d/b)^b$ and $b\le d$ were used.
Coefficient extraction from (19) therefore costs at most
$(128e)^b<512^b$, apart from its background.

Under (18), $\delta^{-1}<1+\ell_d^2$. Since $M_d^2\le d/\ell_d^4$, the logarithm of that background is bounded by

$$
\begin{aligned}
M_d^2\log(eB)
+\frac{A_0(5M_d^2+1)}{\delta}
&\le
C(Q,U)\left(
\frac d{\ell_d^2}+\ell_d^2+1
\right)\\
&=o(d).
\end{aligned}
\tag{22}
$$

The same right side works for every $b,\tau$ in (18). Combining it with the fixed prefactor in (19) proves (17).

## Remaining rank

The cutoff is essential. Sending $M$ to infinity in (4) destroys convergence of the grand rank sum. Conversely, the available off-axis stabilization estimate starts only at rank of order $r\log(r+1)$. The intermediate interval between a cutoff polynomial in $\delta^{-1}$ and that source-dependent stabilization scale is not controlled by this note. Bounding that interval requires an additional cancellation or a stronger rank-stability estimate.

At fixed external degree, (17) controls all native ranks through $\sqrt d/\log^2(d+2)$ throughout the remaining dense-tail shape sector. The corresponding intermediate interval begins above this larger degree cutoff. Neither version of the low-rank estimate closes the unrestricted character bound by itself.
