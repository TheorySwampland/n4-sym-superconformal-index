# Scalar root and macroscopic rank

This note connects the exact nonreal-root Hall–Littlewood identities in [hl-root.md](hl-root.md) to the radial scale on which a macroscopic residual rank can contribute. The estimates concern the exact rank weights, and preserve the distinction between these weights and the signed sum they multiply. They do not prove a local coefficient entropy bound.

## Exact rank weight

Write the scalar-normalized unitary index as

$$
F_N(t,g)=(t;t)_N Z_N[f]
=\sum_{\ell(\lambda)\le N}a_\lambda(t,g)w_N(\ell(\lambda);t),
\qquad
w_N(l;t)=\prod_{j=N-l+1}^{N}(1-t^j).
$$

Here $f_m=t^m+(1-t^m)g_m$, and $a_\lambda$ is the diagonal of the power-sum scaling operator in the Hall–Littlewood basis. At each fixed transverse order this is a finite identity. The coefficient $a_\lambda$ is polynomial in $t$: the Hall–Littlewood-to-monomial transition is a unitriangular polynomial matrix in each finite degree, whose inverse is also polynomial.

Let $\zeta$ have fixed order $d$, write $N=dM+r$ with $0\le r<d$, and put $x=1-t^d$. The exact vanishing order is

$$
\operatorname{ord}_{t=\zeta}w_N(l;t)
=\max\!\left(0,\left\lceil\frac{l-r}{d}\right\rceil\right).
$$

Thus a root jet of order $q$ can involve only partition lengths $l\le r+dq$. The zeroth jet has bounded residual rank, while jets of order proportional to $N$ can retain a macroscopic rank. The all-jet interpolation and the complete polar-principal-part formula in hl-root.md make this statement exact without discarding signed terms.

## Radial estimate

Take $t=\zeta\rho$, with $0<\rho<1$, and write $\delta=1-\rho$. There is a positive constant

$$
\eta_d=\min_{1\le a<d}\min_{0\le u\le1}|1-\zeta^a u|>0
$$

for $d>1$. Set $\eta_1=1$ and, if necessary, replace $\eta_d$ by $\min(\eta_d,1)$. Every nonresonant factor has modulus at least $\eta_d$, while every resonant factor satisfies $1-\rho^j\ge\delta$. There are at most $\lceil N/d\rceil$ resonant factors in any length-$l$ interval. Therefore, uniformly for $0\le l\le N$,

$$
\boxed{\displaystyle
\eta_d^N\delta^{\lceil N/d\rceil}
\le |w_N(l;\zeta\rho)|\le2^N.}
$$

In particular, if $\rho_N\uparrow1$ with

$$
-\log(1-\rho_N)=o(N),
$$

then

$$
\sup_{0\le l\le N}\frac{|\log|w_N(l;\zeta\rho_N)||}{N^2}
\longrightarrow0.
$$

This includes every approach at an inverse power of $N$. Thus the factors that vanish exactly at the root impose only a subexponential cost at speed $N^2$ throughout every such radial layer, even for $l$ proportional to $N$. Bounded-rank root reduction is consequently not a uniform approximation at the entropy scale on these layers.

Taking $l=N$ gives the same statement for the scalar normalization $(t;t)_N$. Hence $Z_N$ and $F_N$ have the same pointwise $N^2$ logarithmic modulus up to $o(1)$ along these sequences, whenever the logarithms are finite. This does not give the modulus of either one: cancellation remains entirely inside $F_N$.

## Crossover of the weight

The radial scale $\rho_N=e^{-c/N}$, with fixed $c>0$, admits a sharper formula. If $l_N/N\to\theta\in[0,1]$, then

$$
\boxed{\displaystyle
\frac1N\log|w_N(l_N;\zeta e^{-c/N})|
\longrightarrow
\frac1d\int_{1-\theta}^{1}\log(1-e^{-dc u})\,du.}
$$

For each nonzero residue class modulo $d$, the function $\log|1-\zeta^a e^{-cu}|$ is continuous on $[0,1]$, so the corresponding sums are ordinary Riemann sums. The resonant function $\log(1-e^{-cu})$ has only an integrable logarithmic singularity at zero. Its sum converges as an improper Riemann sum, for example by separating $u\le\varepsilon$, comparing there with $\log(cu)$, and using the factorial product. Summing all residue classes gives the formula because

$$
\prod_{a=0}^{d-1}(1-\zeta^a e^{-cu})=1-e^{-dc u}.
$$

The phase of this rank weight also has a bounded continuous lift at fixed $c,d$, uniformly in $N$ and $l$. Pairing complete blocks of $d$ factors cancels the phase when their radial arguments are equal. Shifting those arguments by at most $d/N$ changes each nonresonant phase by $O_{c,d}(N^{-1})$, since its derivative is bounded on $[0,1]$. The resonant factor is positive real. Summing the complete blocks and the at most two incomplete endpoint blocks leaves an $O_{c,d}(1)$ phase. This controls the weight's own phase only; $a_\lambda$ remains complex and can cancel between partitions.

An exponential radial approach produces an actual $N^2$ penalty. If

$$
-\frac1N\log(1-\rho_N)\longrightarrow a>0,
\qquad l_N/N\longrightarrow\theta,
$$

then

$$
\boxed{\displaystyle
\frac1{N^2}\log|w_N(l_N;\zeta\rho_N)|
\longrightarrow-\frac{a\theta}{d}.}
$$

Indeed, uniformly for $j\le N$, $1-\rho_N^j=j(1-\rho_N)(1+o(1))$. The number of resonant factors is $l_N/d+O(1)$; their $\log j$ terms sum to $O(N\log N)$, and the nonresonant factors contribute $O(N)$. Their common $\log(1-\rho_N)$ term gives the displayed limit. This is a precise distinction between the exact root, an approach at an inverse power of $N$, and an exponentially fine approach. It is not a license to replace $a_\lambda(t_N,g(t_N))$ by its root value uniformly at transverse order $N^2$.

## Fifth-root benchmark

At the formal plateau fugacity point, write

$$
\zeta=e^{-2\pi i/5},\qquad
p=q=R e^{\pi i/5},\qquad
z=w=p\zeta^2,\qquad R=e^{-\pi/\sqrt{15}}.
$$

Then $g_{5k}(\zeta)=0$ for every $k\ge1$. Along the physical radial scalar path, keeping $z,w,p$ fixed and imposing $q=(t/\zeta)p$, one has

$$
g_{5k}(t)
=\frac{p^{5k}[1-(1-x)^k]}{1-p^{5k}(1-x)^k},
\qquad x=1-t^5.
$$

Thus $g_{5k}=O(x)$ and the original interaction coupling $(1-t^{5k})g_{5k}$ is $O(x^2)$. The root trace and the extra jet vanishing in hl-root.md isolate the interaction into the nonresonant modes, whose first residual coupling already has modulus greater than one at the benchmark. Real-scalar positivity therefore supplies no estimate here.

The useful conclusion is that two exact descriptions retain the missing macroscopic information: the complete polar part in hl-root.md retains rank $N-5$, and the nonresonant commutator determinant developed in [fermion-root.md](fermion-root.md) retains every Fourier level. The radial estimates above show why those contributions cannot be omitted merely because they vanish at the exact scalar root. Their signed sum and its four-charge coefficient extraction remain unresolved.
