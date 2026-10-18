# Finite-temperature holonomy energy

Date: 2026-10-18. This note evaluates the exact real-gauge Fourier energy at the $s=2$ scalar onset, without a Cardy expansion. The scalar-regular kernel has a certified global clumping gap. The full Haar-plus-letter modulus energy nevertheless exceeds the formal black-hole pressure on an explicit bounded-density clump whose pair differences avoid every scalar pole. This obstructs an absolute-value proof of that pressure at the benchmark; it is not a counterexample to the signed-index entropy or a proof of a competing complex saddle. These new deductions await independent review.

The earlier three-mode witness in [root-entropy.md](root-entropy.md) already established a larger global modulus-energy excess. The additional points here are the complete finite-temperature regular-kernel coercivity certificate and a witness supported entirely inside one scalar-pair-pole-free clump.

## Benchmark and convention

Use additive potentials

$$
\beta_* = \frac{\pi}{\sqrt{15}},\qquad
\Delta_1=\frac15,\qquad
\Delta_2=\Delta_3=\frac3{10}+\frac{i\beta_*}{2\pi},\qquad
\sigma=\tau=-\frac1{10}+\frac{i\beta_*}{2\pi}.
\tag{1}
$$

With fugacities defined by $e^{2\pi i\Delta}$, put

$$
r=e^{-\beta_*},\qquad
\alpha=\frac{2\pi}{5},\qquad
t=e^{i\alpha},\qquad
z=w=re^{3\pi i/5},\qquad
p=q=re^{-\pi i/5}.
\tag{2}
$$

This is the conjugate of the representative in [plateau-potential.md](plateau-potential.md), so every real energy below is the same in both conventions. Balancing gives $pq=tzw$. The formal canonical pressure at the plateau supporting the dressed charge $(5,3,3,0)$ is

$$
P_* = \operatorname{Re}\left(-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}\right)
=\frac{3\pi}{2\sqrt{15}}
=1.216733602792083569\ldots.
\tag{3}
$$

Write the exact letter and its scalar-regular remainder as

$$
f_m=t^m+g_m,\qquad
g_m=(1-t^m)h_m,\qquad
h_m=1-\frac{(1-z^m)^2}{(1-p^m)^2}.
\tag{4}
$$

In particular $g_{5k}=0$ exactly. Gauge angles in this note are radians, $	heta=2\pi u$ with $u\in\mathbb R/\mathbb Z$.

## Full-mode certificate

The exact elementary majorant

$$
|g_m|\le B_m:={8r^m+4r^{2m}\over(1-r^m)^2}
\tag{5}
$$

follows by expanding the numerator of $h_m$ and using $|1-t^m|\le2$. For $m>M$, it gives $B_m\le12r^m/(1-r^{M+1})^2$. Consequently

$$
\begin{aligned}
T_0(M)&:={12r^{M+1}\over(M+1)(1-r)(1-r^{M+1})^2}
\ge\sum_{m>M}{|g_m|\over m},\\
T_1(M)&:={12r^{M+1}[(M+1)-Mr]\over(1-r)^2(1-r^{M+1})^2}
\ge\sum_{m>M}m|g_m|.
\end{aligned}
\tag{6}
$$

These are bounds for the complete omitted series at the fixed temperature, rather than asymptotic error symbols. The finite arithmetic and tail bounds are reproduced by [finite_beta_arc.py](finite_beta_arc.py), using Arb balls through `uv run work/finite_beta_arc.py` from the research unit. At $M=60$, $T_0<1.148\times10^{-22}$ and $T_1<4.328\times10^{-19}$.

Put $b_m=\operatorname{Re}g_m$ and

$$
K(\theta)=\sum_{m\ge1}{b_m\over m}\cos(m\theta).
\tag{7}
$$

Finite sums through $M=60$, with (6), certify

$$
\begin{aligned}
3.19320781031355&<K(0)<3.19320781031357,\\
-2.87730983472555&<K''(0)<-2.87730983472553,\\
c_{\rm gap}:=b_1-\sum_{\substack{m\ge2\\b_m<0}}m|b_m|
&>1.8441593686,\\
c_{\rm mon}:=b_1-\sum_{m\ge2}m|b_m|
&>0.8110089025.
\end{aligned}
\tag{8}
$$

For example, the lower certificate for $c_{\rm gap}$ subtracts $T_1(M)$ from the corresponding finite sum. No sign decision on an omitted coefficient is needed. The same finite criteria, with the actual value of $r$, give explicit sufficient finite-temperature conditions for the following conclusions.

## Regular clumping gap

The inequality $1-\cos(m\theta)\le m^2(1-\cos\theta)$ gives

$$
\boxed{K(0)-K(\theta)\ge c_{\rm gap}(1-\cos\theta).}
\tag{9}
$$

Indeed, retain the positive first mode, discard the other positive contributions, and bound every negative contribution by that inequality. Also $|\sin(m\theta)|\le m\sin\theta$ for $0\le\theta\le\pi$, so

$$
-K'(\theta)\ge c_{\rm mon}\sin\theta>0
\qquad(0<\theta<\pi).
\tag{10}
$$

Thus the exact regular pair kernel decreases strictly with angular separation. For any probability measure $\rho$ on the gauge circle,

$$
\mathcal E_{\rm reg}(\rho)
:=\sum_{m\ge1}{b_m\over m}|\rho_m|^2
\le K(0)-c_{\rm gap}(1-|\rho_1|^2).
\tag{11}
$$

Its maximum is attained only by a point mass, up to a common rotation. In particular there is no competing multiclump maximizer of this regular energy at the benchmark.

The result also supplies a quantitative external penalty for the regular exponent. Since $1-\cos(2\pi u)\ge8d_{\mathbb T}(u,0)^2$,

$$
K(0)N^2-\operatorname{Re}R_N(U)
\ge8c_{\rm gap}\sum_{i,j}d_{\mathbb T}(u_i,u_j)^2.
\tag{12}
$$

If $n$ core points lie within normalized distance $\varepsilon$ of a center $u_0$, the core-external pairs alone give

$$
K(0)N^2-\operatorname{Re}R_N(U)
\ge16c_{\rm gap}n\sum_{v\in U_{\rm ext}}
\bigl(d_{\mathbb T}(v,u_0)-\varepsilon\bigr)_+^2.
\tag{13}
$$

The reference level in (11)–(13) is $K(0)$, which exceeds $P_*$ by $1.9764742075\ldots$. These estimates therefore do not by themselves supply a pressure bound at $P_*$. They concern the regular source; the exact scalar determinant and the signed compact integral still need their own treatment.

## Full real pair energy

For a smooth probability density, including the Haar factor and the scalar letter gives the exact modulus energy

$$
\mathcal E(\rho)
=\sum_{m\ge1}{\operatorname{Re}(f_m-1)\over m}|\rho_m|^2.
\tag{14}
$$

The scalar-plus-Haar pair kernel is explicitly

$$
K_{\rm sc}(\theta)
=\log|1-e^{i\theta}|
-\frac12\log\bigl|(1-te^{i\theta})(1-te^{-i\theta})\bigr|
=\log\left(2\left|\sin\frac\theta2\right|\right)
-\frac12\log\left(2|\cos\alpha-\cos\theta|\right).
\tag{15}
$$

Thus $\mathcal E(\rho)=\iint(K_{\rm sc}+K)(\theta-\phi)\,d\rho(\theta)d\rho(\phi)$ wherever these logarithmic integrals exist. The Haar coincidence singularity and the scalar pair singularities at $\theta=\pm\alpha$ are displayed exactly. The scalar boundary is understood through its interior Abel limit; on a pair-pole-free support, (15) is an ordinary finite pair logarithm away from coincidences.

At this benchmark the full Fourier coefficients have the sign pattern

$$
\operatorname{Re}(f_1-1)>0,\qquad
\operatorname{Re}(f_m-1)<0\quad(m\ge2,\ 5\nmid m),\qquad
f_{5k}-1=0.
\tag{16}
$$

For (16), the first three values are respectively $2.73515294233726\ldots$, $-2.46011119151371\ldots$, and $-1.49742328972633\ldots$. For every $m\ge4$ not divisible by five, use

$$
\operatorname{Re}(f_m-1)
\le-B_*+B_4<0,
\qquad B_*:=1-\cos(2\pi/5),\qquad B_4<B_*.
$$

This follows because $B_m$ decreases with $m$ and $1-\cos(2\pi m/5)\ge B_*$ outside the zero residue class. The numerical margin is $B_*-B_4>0.3467203554$. In particular a first-harmonic perturbation of the uniform density increases its real modulus energy. Every smooth fivefold-invariant density has energy zero, since only the modes $5k$ survive in its Fourier transform. These are statements about the real modulus functional, not dominance statements for a signed integral.

## Pole-free arc obstruction

Take the uniform density on $[-a,a]$ in radian angles, with

$$
a=\frac12,\qquad
d\rho_a(\theta)={\mathbf 1}_{[-a,a]}(\theta)\over2a}\,d\theta,
\qquad
(\rho_a)_m={\sin(ma)\over ma}.
\tag{17}
$$

Every pair difference has magnitude at most $2a=1<2\pi/5$. This support avoids the scalar pair poles by the fixed angular margin $2\pi/5-1=0.2566370614\ldots$. Its normalized half-width is $a/(2\pi)=1/(4\pi)=0.0795774715\ldots$.

Write $C_3(x)=\operatorname{Re}\operatorname{Li}_3(e^{ix})$. The scalar-plus-Haar contribution can be summed exactly:

$$
\mathcal E_{\rm sc}(\rho_a)
={C_3(\alpha)-\zeta(3)
-\tfrac12C_3(\alpha+2a)-\tfrac12C_3(\alpha-2a)+C_3(2a)
\over2a^2}.
\tag{18}
$$

For the regular contribution, the finite sum and its entire omitted tail obey

$$
\left|\mathcal E_{\rm reg}(\rho_a)
-\sum_{m=1}^M{b_m\sin^2(ma)\over a^2m^3}\right|
\le {8r^{M+1}+4r^{2(M+1)}
\over a^2(M+1)^3(1-r^{M+1})^2(1-r)}.
\tag{19}
$$

Arb evaluation of (18) and the first sixty regular modes, with (19), gives

$$
\begin{aligned}
\mathcal E_{\rm sc}(\rho_a)&=-1.59948790428639214372\ldots,\\
\mathcal E_{\rm reg}(\rho_a)&=2.96316859933399103340\ldots,\\
1.36368069504759888967
&<\mathcal E(\rho_a)<1.36368069504759888968,\\
0.14694709225551532058
&<\mathcal E(\rho_a)-P_*<0.14694709225551532060.
\end{aligned}
\tag{20}
$$

The tail radius in (19) at $M=60$ is less than $8.228\times10^{-26}$. Distinct equally spaced gauge configurations on this arc converge to the energy (20); the logarithmic coincidence term is integrable, and every scalar pair denominator remains uniformly separated from zero. The density can also be mollified on a sufficiently small fixed angular scale: dominated convergence of (14) preserves the strict energy gap, and the scalar pole margin remains positive. Consequently the full real integrand modulus admits configurations above the proposed pressure by a fixed $N^2$ gap. This does not depend on exploiting a scalar-pair resonance.

If a diffuse set is defined by the failure of any normalized arc of half-width $D$ to contain mass $1-\kappa$, this witness belongs to that set whenever $D<(1-\kappa)/(4\pi)$. Thus such a diffuse absolute-value estimate with ceiling $P_*$ is false at this fixed temperature. A larger compact region can include the witness, but its signed integral must then account for the excess in (20).

The calculation establishes a limitation of absolute real-gauge action bounds. It neither evaluates the signed canonical pressure nor refutes the dressed entropy at $(5,3,3,0)$. No new complex saddle or surviving signed phase has been identified here. A finite-temperature proof must control the cancellation in the compact integral and its coupling to exterior variables, rather than substituting the modulus energy for the signed pressure.
