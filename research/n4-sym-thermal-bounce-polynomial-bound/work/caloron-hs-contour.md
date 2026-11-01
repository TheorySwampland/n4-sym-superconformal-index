# Harrington–Shepard denominator contour model

## Result

There is an explicit, convergent model built from the exact Harrington–Shepard prepotential denominator and the rank weight in [caloron-determinant.md](caloron-determinant.md) whose continuation along the problem's prescribed arc grows exponentially. The center integral and its monodromy are exact; the resulting saddle dominance has an analytic local proof and a reproducible Arb interval certificate on the rest of the contour.

This is a denominator model, not the saturated caloron contribution to the specified SYM correlator. It establishes that suppression of the real-size rank weight does not prevent exponential amplification on this continued collective-coordinate cycle. It does not establish that this cycle, residue, or exponent survives the full insertion, Grassmann integral, thermal normalization, and sum of sectors.

Put

\[
W_N(y)=(1+2y)^{2N}e^{-4Ny},\qquad
C(a,y)=\cosh a+\frac{2y}{a}\sinh a,
\qquad a,y\geq0.
\tag{1}
\]

The limits at $a=0$ are understood analytically. Here $a=2\pi r/\beta$ and $y=(\pi\rho/\beta)^2$. Let

\[
I_N(z)=\int_0^\infty a^2\,da\int_0^\infty dy\,W_N(y)
\frac1{2\pi}\int_0^{2\pi}
\frac{d\theta}{[C(a,y)-\cos\theta]
[C(a,y)-\cos(\theta-2\pi z)]}
\tag{2}
\]

initially for real $0<z<1$. The inner factors use the HS denominator at two times; their numerator and the size measure are deliberately specified as part of this model. The spatial radial factor is $a^2da$. No physical scalar or fermion profile is identified with these simple poles.

For integer $N\geq1$, the analytically continued value obeys

\[
\boxed{
I_N^\gamma(z_b)
\sim
-\frac{\pi^{3/2}A^3}{8\cosh(\pi/2)K^{3/2}}
N^{-3/2}e^{Nh_0},
}
\tag{3}
\]

where

\[
\begin{gathered}
S=\sinh(\pi/2),\qquad A=\frac{\pi}{2}(1+i),\\
K=\frac{\pi^2}{6}\left(S+\frac2S-i\right),\qquad
h_0=2+2\log S+i(\pi-2S).
\end{gathered}
\tag{4}
\]

The square root defining $K^{3/2}$ is the one with positive real part. In particular,

\[
\lim_{N\to\infty}\frac1N\log|I_N^\gamma(z_b)|
=2+2\log\sinh(\pi/2)
=3.666947407326027\ldots.
\tag{5}
\]

Equation (5) is an exact asymptotic result for (2), with the computer-assisted component of its proof specified below. It is not a counterexample to problem 117.

## Center integral

For $C=\cosh b>1$, the absolutely convergent Fourier expansion on real $\theta$ is

\[
\frac1{C-\cos\theta}
=\frac1{\sinh b}\sum_{k\in\mathbb Z}e^{-|k|b}e^{ik\theta}.
\]

Multiplying two copies and integrating the center gives

\[
\frac1{2\pi}\int_0^{2\pi}
\frac{d\theta}{(C-\cos\theta)(C-\cos(\theta-2\pi z))}
=\frac{C}{\sqrt{C^2-1}(C^2-c^2)},\qquad c=\cos\pi z.
\tag{6}
\]

Initially $\sqrt{C^2-1}>0$. This evaluation defines the center-integrated physical germ; one must continue that germ, rather than insert a complex endpoint into the original real center integral.

The $y\mapsto C$ change of variables is monotone on the real integration region and gives

\[
I_N(z)=\int_1^\infty
\frac{C\,R_N(C)}{\sqrt{C^2-1}(C^2-c^2)}\,dC,
\tag{7}
\]

with

\[
R_N(C)=\int_0^{\operatorname{arcosh}C}
\frac{a^3}{2\sinh a}
W_N\!\left(\frac a2\frac{C-\cosh a}{\sinh a}\right)da.
\tag{8}
\]

For real $0<z<1$, every integrand in (2), (6), and (7) is nonnegative. Convergence and these changes of order follow either directly or from the finite $N=0$ upper bound, since $0<W_N(y)\leq1$ for $y\geq0$. At large $a$, the integrated bound behaves as a polynomial times $e^{-2a}$; at the joint origin the $a^2da\,dy$ measure makes the square-root singularity integrable.

## Monodromy and actual cycle

Along $\gamma(s)=2^{-1/2}e^{3\pi is/4}$, $c=\cos\pi z$ crosses the real interval $(1,\infty)$ from below to above at $z=i/\sqrt2$. Equivalently, $c^2$ crosses the Stieltjes cut $[1,\infty)$ from below to above. There is only one such crossing on this arc. The continued $C$ contour keeps the moving pole $C=c$ on its original side. Comparing that contour to the undeformed real contour gives

\[
I_N^\gamma(z)=I_{N,\mathrm{pr}}(z)
-\frac{\pi i\,R_N(c)}{\sqrt{c^2-1}}
\tag{9}
\]

after the crossing. The sign follows also from the Stieltjes boundary values: the value below the cut is the principal value minus its $i\pi$ residue, while the undeformed value above the cut is the principal value plus that residue. The residue of the integrand of (7) at $C=c$ is $R_N(c)/(2\sqrt{c^2-1})$.

At and after the crossing, continue $\operatorname{arcosh}c$ from its positive real value. The path then lies in $\operatorname{Re}\operatorname{arcosh}c>0$, $0\leq\operatorname{Im}\operatorname{arcosh}c\leq\pi/2$. Formula (8) continues by taking the segment

\[
a=v\operatorname{arcosh}c,\qquad 0\leq v\leq1.
\tag{10}
\]

The apparent singularity at $a=0$ is removable, and no zero $a=n\pi i$ of $\sinh a$ is crossed. The weight $W_N$ is entire in its argument. Thus (10) is an actual analytic continuation of the real density integral, with no additional assumption about a proposed integration cycle.

At the endpoint,

\[
c_b=iS,\qquad \operatorname{arcosh}c_b=A=-i\pi z_b,
\qquad \sqrt{c_b^2-1}=i\cosh(\pi/2)=-i\sin(\pi z_b).
\tag{11}
\]

Consequently the residue cycle is exactly $a=Av$, and

\[
y(v)=\frac{Av}{2}\frac{iS-\cosh(Av)}{\sinh(Av)},
\quad
y(0)=\frac{-1+iS}{2},\quad y(1)=0.
\tag{12}
\]

These are the profile-pinch points discussed in [caloron-insertion.md](caloron-insertion.md), now supplied with an actual contour derivation for the model (2).

The principal endpoint value in (9) is positive and uniformly bounded. More explicitly, writing $T=\cosh(\pi/2)$,

\[
0<I_{N,\mathrm{pr}}(z_b)\leq
\int_0^\infty\frac{a^3}{2T\sinh a}
\left[\frac\pi2-\arctan\frac{\sinh a}{T}\right]da<\infty.
\tag{13}
\]

This follows by replacing $W_N$ by one and integrating $C$ using $t=\sqrt{C^2-1}$. Therefore a nonzero exponentially large residue cannot be canceled by the principal term in this model.

## Saddle and dominance certificate

Define $g(v)=1+2y(v)$ and choose a local logarithm at $v=0$ so that

\[
h(v)=2\log g(v)-2g(v)+2,
\qquad h(0)=h_0.
\tag{14}
\]

Only $e^{Nh}$ and $\operatorname{Re}h$ enter the calculation, so continuation of the logarithm away from zero creates no ambiguity for integer $N$.

The expansion at $a=0$ is

\[
y(a)=\frac{c_b-1}{2}-\frac{c_b+2}{12}a^2+O(a^4),
\qquad
h(v)=h_0-Kv^2+O(v^4).
\tag{15}
\]

In particular $\operatorname{Re}K>0$. There is a strict global maximum of $\operatorname{Re}h$ at $v=0$ on the segment (12). Its verification uses the following analytic estimate near zero and a finite interval calculation away from zero.

For $0\leq v\leq1/100$, put $w=a^2=iLv^2$ with $L=\pi^2/2<5$. The entire functions $s(w)=\sinh a/a$ and $d(w)=\cosh a$ obey

\[
\begin{aligned}
|s-1|&\leq |w|e^{\sqrt{|w|}}/6,\\
|s-1-w/6|&\leq |w|^2e^{\sqrt{|w|}}/120,\\
|d-1-w/2|&\leq |w|^2e^{\sqrt{|w|}}/24.
\end{aligned}
\tag{16}
\]

Since $g=1+(c_b-d)/s$, $2<S<3$, $|w|\leq1/2000$, and $e^{\sqrt{|w|}}<2$, these bounds give

\[
g=c_b-\frac{c_b+2}{6}w+R_g,\qquad |R_g|\leq |w|^2<25v^4,
\qquad |g-c_b|<6v^2.
\tag{17}
\]

Applying $|2\log(1+q)-2q|\leq |q|^2/(1-|q|)$ to $q=(g-c_b)/c_b$ gives

\[
|h-h_0+Kv^2|\leq85v^4.
\tag{18}
\]

Here $2|1/c_b-1|<3$ bounds the linear remainder by $75v^4$, and $|q|<3v^2$ bounds the logarithmic remainder by $10v^4$. As $\operatorname{Re}K>4$,

\[
\operatorname{Re}(h-h_0)\leq-4v^2+85v^4<0
\quad(0<v\leq1/100).
\tag{19}
\]

For the compact remaining interval, [caloron-hs-contour.py](caloron-hs-contour.py) uses 128-bit Arb real/complex balls to enclose

\[
\operatorname{Re}h_0-\operatorname{Re}h(v)
=2\log\frac{S}{|g(v)|}+2\operatorname{Re}g(v)
\tag{20}
\]

on rational interval cells covering $[1/100,1]$. It recursively subdivides any cell until its entire enclosure is strictly positive, and fails if an uncertified cell remains at the depth limit. This is an interval certificate, rather than a sampled plot or floating-point extremum search. The recorded run returned:

```text
Certified Re h(v) < Re h(0) on [1/100, 1]: 13427 intervals
Maximum subdivision depth: 21
Smallest certified interval gap lower bound: 1.8661355265007625e-8
Endpoint exponential rate: 3.6669474073260271867811503641678693905
```

Run it with `UV_CACHE_DIR=/tmp/n4-caloron-uv-cache uv run --with python-flint python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-hs-contour.py` from the repository root. The elementary bounds (16)–(19) cover the origin, where direct interval evaluation would otherwise lose accuracy through removable singularities.

Finally,

\[
R_N(c_b)=\int_0^1\frac{A^4v^3}{2\sinh(Av)}e^{Nh(v)}dv
=\frac{A^3\sqrt\pi}{8K^{3/2}}N^{-3/2}e^{Nh_0}
\bigl[1+O(N^{-1})\bigr].
\tag{21}
\]

This is the endpoint Gaussian expansion: the amplitude is $A^3v^2/2+O(v^4)$, the Gaussian has $\operatorname{Re}K>0$, and the certified strict maximum suppresses the rest of the cycle. The coefficient is nonzero. Equations (9), (11), and (13) give (3).

## Scope

The demonstrated mechanism combines a fixed real-side bound $W_N\leq1$ with an exponentially large residue of its continued integral. The full HS geometry changes the BPST model's exponent and supplies a concrete relative cycle ending at $a=-i\pi z_b$. Positivity of the real integrand does not identify this model with a physical thermal spectral measure; thermal reflection positivity or the physical-strip bounds of the exact SYM observable have not been inferred for it.

It remains essential to establish the corresponding singularity and residue in the actual four-term cubic insertion, including its color contraction, Grassmann saturation, core factors, rank-independent determinant, and thermal normalization. A cancellation of the simple-pole model residue in that expression is possible. Even a completed weak-coupling caloron result would not by itself control the exact sequence at $\lambda_N=\sqrt N$ or rule out cancellation with other contributions. No statement here supplies those missing steps.
