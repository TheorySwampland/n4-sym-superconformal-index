# Root Gaussian entropy bound

This note gives a phase-sensitive upper estimate for the exact normalized rank coefficients at the fifth scalar root. It improves the benchmark bound in [fermion-root.md](fermion-root.md) from $4.388662009$ to $3.531896315$. It also proves an exact zero-$N^2$-rate region for arbitrarily large complex comparison couplings: every nonresonant coupling may lie in the closed left half-plane. The single-mode Gaussian average reduces to one complex Laplace integral, whose contour rotation explains that region. A matching positive-rate lower bound, including for the benchmark's first mode, remains unavailable.

## Coupling and normalization

Let $\zeta=e^{-2\pi i/5}$ and consider geometrically decaying, rank-independent couplings $\gamma_m$ with

$$
\gamma_{5k}=0,\qquad
G_{a_0}:=\sum_{m\ge1}|\gamma_m|e^{2a_0m}<\infty
\tag{1}
$$

for some fixed $0<a_0\le1/10$. Near $\zeta$, freeze these couplings and put

$$
f_m(t)=t^m+\gamma_m,\qquad
R_j(U)=\sum_{m\ge1}\frac{\gamma_m}{m}p_m(U)p_{-m}(U).
$$

Write $J_j(t)=t^{j(j-1)/2}I_{U(j)}(t)$ and define

$$
Q_N(t;\gamma)=\sum_{j=0}^N
\frac{(-1)^{N-j}J_j(t;\gamma)}{(t;t)_{N-j}}.
\tag{2}
$$

The scalar-root singularity of this combination is removable. For finitely many modes, the connected-cycle cancellation in [scalar-cycle.md](scalar-cycle.md) applies with $h_m(t)=\gamma_m/(1-t^m)$ on nondivisible modes and $h_{5k}=0$. Each of these finitely many functions is analytic near the root. To extend the conclusion to (1), use the cycle formula on a fixed small scalar circle that avoids the finitely many poles $t^\ell=1$, $1\le\ell\le N$. The common gauge annulus gives uniform convergence of the mode truncations on this circle, while each truncated $Q_N$ is holomorphic inside after cancellation. Cauchy's formula therefore defines a holomorphic limit inside the circle and proves removability for the full sequence. This argument does not require a common neighborhood of analyticity for all the individual quotients $\gamma_m/(1-t^m)$.

The resulting value is denoted $Q_N(\zeta;\gamma)$. It is the polynomial-rank normalization, not the original meromorphic $I_{U(N)}$ and not the scalar-normalized $F_N=(t;t)_NI_{U(N)}$.

At the physical benchmark, put $\gamma_m=(1-\zeta^m)h_m(\zeta)$. Its nondivisible values satisfy (1), and its divisible physical couplings vanish quadratically in $1-t^{5k}$. The ordinary Gaussian identity in fermion-root.md therefore identifies the physical benchmark value with this frozen nonresonant model. Merely assuming $\gamma_{5k}(\zeta)=0$ would not suffice for an arbitrary physical path: a nonzero first-order resonant germ can leave the additional factor described there.

## Uniform phase-sensitive estimate

Define

$$
C_+(\gamma)=\sum_{m\ge1}\frac{(\operatorname{Re}\gamma_m)_+}{m}.
$$

There is a constant $C=C(a_0,\zeta)$, independent of $N$ and of the coupling magnitudes, such that

$$
\boxed{
|Q_N(\zeta;\gamma)|
\le\left[C N^5(1+G_{a_0})^2\right]^N
\exp\{N^2C_+(\gamma)\},\qquad N\ge1.
}
\tag{3}
$$

In particular,

$$
\limsup_{N\to\infty}\frac1{N^2}
\log(1+|Q_N(\zeta;\gamma)|)\le C_+(\gamma).
\tag{4}
$$

The polynomial factor in (3) is deliberately conservative. Its role is to remain uniform in rank and in a fixed geometric coupling norm while preserving the real parts in the leading exponential.

### Gauge annulus

Set

$$
a=\frac{a_0}{N^2(1+G_{a_0})},\qquad
\delta=\frac{a}{8N}.
$$

On the gauge polyannulus $u_i=e^{s_i+i\theta_i}$, $|s_i|\le a$, compare $R_j(u)$ to its value at $s_i=0$. For $j\le N$,

$$
\begin{aligned}
|R_j(e^{s+i\theta})-R_j(e^{i\theta})|
&\le j^2\sum_m\frac{|\gamma_m|}{m}(e^{2ma}-1)\\
&\le2aj^2\sum_m|\gamma_m|e^{2ma}
\le2a_0.
\end{aligned}
$$

On the unit gauge torus, $p_{-m}=\overline{p_m}$, so

$$
\operatorname{Re}R_j(e^{i\theta})
=\sum_m\frac{\operatorname{Re}\gamma_m}{m}|p_m|^2
\le j^2C_+(\gamma).
$$

Thus $F_j=e^{R_j}$ satisfies

$$
\sup_{|\log|u_i||\le a}|F_j(u)|
\le e^{j^2C_+(\gamma)+2a_0}.
\tag{5}
$$

If $F_j=\sum_{n\in\mathbb Z^j}F_{j,n}u^n$, multivariable Cauchy bounds on the independently chosen inner or outer gauge circles imply

$$
\sum_n|F_{j,n}|e^{a\sum_i|n_i|/2}
\le e^{j^2C_+(\gamma)+2a_0}
\left(\sum_{k\in\mathbb Z}e^{-a|k|/2}\right)^j
\le e^{j^2C_+(\gamma)+2a_0}(C/a)^j.
\tag{6}
$$

This step preserves the sign of $\operatorname{Re}\gamma_m$. Replacing the residual exponential by its absolute power-series coefficients would lose that information.

### Scalar circle

On $|t-\zeta|=\delta$, every $1\le\ell\le N$ obeys $|1-t^\ell|\ge c\delta$ for a fixed $c>0$. For $5\mid\ell$, write $t=\zeta(1+w)$ and use $|(1+w)^\ell-1|\ge\ell\delta/2$. For the remaining lengths, the fixed distances $|1-\zeta^\ell|$ are bounded below and $N\delta$ is small.

For a Fourier vector balanced separately on each permutation cycle, the exact cycle multiplier satisfies

$$
0\le\sum_{\text{cycle}}M(n)\le\frac N2\sum_i|n_i|.
$$

Since $|\log|t||\le2\delta$, its absolute value is at most $e^{a\sum_i|n_i|/2}$ with the chosen constants. Equation (6), followed by the determinant permutation sum, therefore gives

$$
|J_j(t;\gamma)|
\le(C/\delta)^j(C/a)^j
e^{j^2C_+(\gamma)+2a_0}.
\tag{7}
$$

The inverse-vacuum denominator in (2) costs at most $(C/\delta)^{N-j}$. Summing over $j$ and applying Cauchy's inequality to the removable scalar singularity yields

$$
|Q_N(\zeta;\gamma)|
\le(N+1)(C/\delta)^N(C/a)^N
e^{N^2C_+(\gamma)+2a_0}.
$$

Because $\delta=a/(8N)$ and $a^{-1}=N^2(1+G_{a_0})/a_0$, this is (3), after enlarging its constant. The proof uses a gauge annulus shrinking as $N^{-2}$ and a scalar circle shrinking as $N^{-3}$; it does not infer a root value from a fixed radial estimate.

## One-mode Gaussian calculation

Take $\gamma_1=\gamma$ and every other coupling zero. For the sample field $V=a u+b/u$, rotational invariance and entire dependence on $a,b$ imply

$$
[s^N]\mathcal D_\zeta(s;a,b)=T_N(ab)
$$

for an entire function $T_N$. Indeed rotation sends $(a,b)$ to $(ae^{i\theta},be^{-i\theta})$, so its entire Taylor series contains only equal powers of $a$ and $b$. With the Gaussian field $a=\sqrt\gamma\xi$, $b=\sqrt\gamma\overline\xi$, the angular variable drops out and the exact ordinary expectation becomes

$$
\boxed{
Q_N(\zeta;\gamma)=\int_0^\infty e^{-x}T_N(\gamma x)\,dx.
}
\tag{8}
$$

This does not remove the complex phase of $T_N(\gamma x)$. For example, already

$$
T_1(w)=\frac{I_0(2\sqrt w)-1}{1-\zeta},\qquad
Q_1(\zeta;\gamma)=\frac{e^\gamma-1}{1-\zeta}.
\tag{9}
$$

There is a useful uniform sample estimate. Choosing $a=b=\sqrt w$ in the sample cycle proof and taking the gauge annulus width proportional to $[N(1+\sqrt{|w|})]^{-1}$ gives

$$
\boxed{
|T_N(w)|\le
\left[C N^3(1+\sqrt{|w|})^2\right]^N
e^{2N|\operatorname{Re}\sqrt w|}.
}
\tag{10}
$$

To check the leading exponent, on $u=e^{s+i\theta}$ the real part of $\sqrt w(u+u^{-1})$ is at most $2|\operatorname{Re}\sqrt w|+2\sqrt{|w|}\sinh|s|$. The total annular error over at most $N$ variables is bounded with that choice of width. The weighted Fourier sum and scalar denominators give the displayed polynomial factor exactly as in (6)–(7). For a sample field of size $N$, this gives the explicit deterministic upper action

$$
\limsup_{N\to\infty}\frac1{N^2}\log|T_N(N^2w)|
\le2|\operatorname{Re}\sqrt w|.
\tag{11}
$$

The estimate is uniform on compact $w$ sets after allowing the $O(N\log N)$ remainder. It controls the phase through the direction of $w$, without claiming the upper action is attained.

### Radial contour rotation

For every fixed $N$, (10) gives order at most one half in the radial argument. The integrand in (8) is entire, so the contour may be rotated through any $|\phi|<\pi/2$:

$$
Q_N(\zeta;\gamma)
=e^{i\phi}\int_0^\infty e^{-e^{i\phi}y}
T_N(\gamma e^{i\phi}y)\,dy.
\tag{12}
$$

The connecting arc tends to zero because its linear exponential decay dominates the $O_N(\sqrt y)$ sample growth. Taking absolute values only after this exact deformation, and using (10), gives

$$
\limsup_N\frac1{N^2}\log(1+|Q_N|)
\le
\frac{|\gamma|+\operatorname{Re}(\gamma e^{i\phi})}{2\cos\phi}.
$$

Here $y=N^2v$ reduces the leading integral to the maximum of $-v\cos\phi+2\sqrt v\,|\operatorname{Re}\sqrt{\gamma e^{i\phi}}|$; the polynomial factor in (10) contributes only $O(N\log N)$. Optimizing the rotation yields

$$
\inf_{|\phi|<\pi/2}
\frac{|\gamma|+\operatorname{Re}(\gamma e^{i\phi})}{2\cos\phi}
=(\operatorname{Re}\gamma)_+.
\tag{13}
$$

For $\operatorname{Re}\gamma\ne0$, the optimum has $\sin\phi=\operatorname{Im}\gamma/|\gamma|$ and $\cos\phi=|\operatorname{Re}\gamma|/|\gamma|$; a purely imaginary coupling follows by a limiting rotation. Thus the one-dimensional complex average agrees with the full-mode bound (4). Taking an absolute Gaussian expectation on the original contour would instead give $(|\gamma|+\operatorname{Re}\gamma)/2$, or $|\gamma|$ if the field phases were also discarded.

### Exact zero-rate region

For every fixed one-mode coupling with $\operatorname{Re}\gamma\le0$,

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log(1+|Q_N(\zeta;\gamma)|)=0.
}
\tag{14}
$$

The upper bound is (3) or (13), and the lower bound is the nonnegativity of the logarithm. More generally (14) holds for every fixed geometric nonresonant sequence with $\operatorname{Re}\gamma_m\le0$ for all $m$. This permits arbitrarily large coupling magnitude and does not use $|h_m|<1$. It is a complete entropy-rate conclusion for these normalized-root comparison models, not a lower bound on their nonzero values and not a statement about the target microcanonical coefficients.

## Benchmark and mode error

At the benchmark, $r=e^{-\pi/\sqrt{15}}$, $z=r e^{-3\pi i/5}$, and $p=r e^{\pi i/5}$. For $5\nmid m$ one may compute

$$
h_m=\frac{2z^m-2p^m+p^{2m}-z^{2m}}{(1-p^m)^2},\qquad
\gamma_m=(1-\zeta^m)h_m.
$$

The first coupling is

$$
\gamma_1\simeq3.426135948-1.415266519i.
$$

The three relevant majorant values are

$$
\sum_m\frac{|\gamma_m|}{m}\simeq4.388662009,\qquad
\sum_m\frac{|\gamma_m|+\operatorname{Re}\gamma_m}{2m}\simeq3.790934910,\qquad
\boxed{C_+(\gamma)\simeq3.531896315.}
\tag{15}
$$

The single-mode upper is $3.426135948$; the additional positive-real contribution of all higher modes is about $0.105760367$. These sums have elementary geometric tail bounds, for example $|\gamma_m|\le(8r^m+4r^{2m})/(1-r^m)^2$. None of the values in (15) reaches the formal canonical action $3\pi/(2\sqrt{15})\simeq1.21673360$. They concern $Q_N$; separate radial bounds for the original index may be sharper because they retain Haar repulsion.

There is a rigorous additive perturbation estimate, but it does not justify transferring a hypothetical one-mode lower bound. For two frozen nonresonant sequences $\gamma,\gamma'$, put

$$
G_* =\max(G_{a_0}(\gamma),G_{a_0}(\gamma')),
\qquad
T_* =\sum_m\frac{|\gamma_m-\gamma'_m|}{m}e^{2a_0m}.
$$

Differentiate $e^{R_j}$ along the straight coupling segment, use $|R_j(\gamma-\gamma')|\le j^2T_*$ on the same gauge annulus, and repeat the proof of (3). Convexity of $C_+$ gives

$$
\boxed{
|Q_N(\gamma)-Q_N(\gamma')|
\le N^2T_*\,[C N^5(1+G_*)^2]^N
\exp\{N^2\max(C_+(\gamma),C_+(\gamma'))\}.
}
\tag{16}
$$

For a cutoff after mode $M$, the physical tail in $T_*$ is $O((re^{2a_0})^M/M)$. Formula (16) is a uniform full-mode error bound, but its exponential scale is the absolute upper scale. A fixed one-mode or finite-mode truncation therefore cannot be promoted to a lower bound when its proposed rate is below $C_+(\gamma)$. Suppressing this particular error below such a rate would require a cutoff of order $N^2$, not a fixed solvable family. A relative bound cannot hold uniformly at all couplings: (9) already has zeros at nonzero $\gamma=2\pi i k$.

## Remaining estimate

The one-mode reduction is exact and its complex contour is controlled. What is missing on the benchmark ray is a matching lower estimate for $T_N(N^2w)$, uniform along a contour on which (12) can be evaluated, together with an estimate showing that its phase does not cancel the dominant part of the radial integral. The necessary range has $w=\gamma y$ with $y$ of order one after the $N^2$ radial rescaling. The positive real part of $\gamma_1$ places the benchmark outside the zero-rate theorem.

Even a solution of that one-mode problem would need a relative perturbation estimate for the higher physical modes, stronger than (16), before it could establish a full root-coefficient rate. Scalar rank convolution and four-charge localization would remain after that. No positive lower rate or counterexample to the original proposition is inferred.
