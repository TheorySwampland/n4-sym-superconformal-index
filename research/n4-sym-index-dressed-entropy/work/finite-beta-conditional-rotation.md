# Exponential amplification in the five-class root operator

Date: 2026-10-20. The periodic occupation operator at the fifth root has a bounded, five-valued spectrum, but its Bessel conjugate has operator norm $\exp(5.656953365\sqrt y\,N+O(1))$ on the physical conditional-field ray $w=g_1(0)N^2y$. This holds at a fixed charge fugacity away from every occupation pole. An exact periodic perturbation of size $N^{-1}$ can therefore become exponentially large after the same conjugation. This is a quantitative obstruction to replacing the finite-temperature occupation by its five-class limit using an absolute operator-norm error estimate.

The result concerns the scalar linear-field kernel. It is not a lower bound on the projected Fredholm determinant, the complete higher-source average, or the index. In particular, the large norm does not change the root operator's spectrum. The signed compression and charge projection may cancel it.

## Bilateral root operator

Use the Bessel representation in [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md). Write

$$
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
\kappa=e^{i\alpha/2},\qquad
\kappa^5=-1.
\tag{1}
$$

On the bilateral half-integer Fourier lattice, identify a vector with $v^{1/2}f(v)$, where $f\in L^2(\mathbb T)$. Define

$$
(Rf)(v)=f(\zeta v),\qquad
D_0=\kappa R,\qquad
D_0^5=-I.
\tag{2}
$$

Thus $D_0$ multiplies the Fourier mode $n=j+1/2$ by $\zeta^n=\kappa\zeta^j$. Fix a charge fugacity $z\ne0$ with $z^5\ne1$. The root occupation is the bounded operator

$$
F^0_z=\frac{zD_0}{1+zD_0}.
\tag{3}
$$

Its spectrum consists of the five finite values $z\kappa\zeta^j/(1+z\kappa\zeta^j)$, $0\le j<5$. Polynomial division gives the exact five-class decomposition

$$
F^0_z=d_0I+\sum_{k=1}^4d_kR^k,
\qquad
d_0=-\frac{z^5}{1-z^5},\qquad
d_k=\frac{(-1)^{k+1}z^k\kappa^k}{1-z^5}.
\tag{4}
$$

For the complex Bessel parameter $L$, let $B_L$ be multiplication by

$$
E_L(v)=\exp[L(v-v^{-1})].
\tag{5}
$$

Its matrix in Fourier modes is $B_L(x,n)=J_{x-n}(2L)$, and $B_L^{-1}=B_{-L}$. Both are bounded at every finite $L$. Put

$$
A_z(L)=B_LF^0_zB_L^{-1}.
\tag{6}
$$

This is a bounded bilateral operator, introduced solely as a reference. Its positive-half-line compression is not trace class at the exact root. No Fredholm determinant of that unregularized compression is being asserted.

## Exact norm exponent

For $1\le k\le4$,

$$
B_LR^kB_L^{-1}
=M_{E_L(v)/E_L(\zeta^kv)}R^k.
\tag{7}
$$

Since $R^k$ is unitary, its norm is the supremum of the displayed multiplier. On $|v|=1$,

$$
\operatorname{Re}\log\frac{E_L(v)}{E_L(\zeta^kv)}
=\operatorname{Re}\left[(L-\overline L)(1-\zeta^k)v\right].
$$

Consequently

$$
\boxed{
\|B_LR^kB_L^{-1}\|
=\exp\bigl(2|\operatorname{Im}L|\,|1-\zeta^k|\bigr).}
\tag{8}
$$

The sum in (4) cannot cancel this norm exponent. Decompose the circle into the five-orbits $v,\zeta v,\ldots,\zeta^4v$, with the base point in any fundamental arc. This identifies $L^2(\mathbb T)$ with a direct integral of five-dimensional spaces. In the corresponding matrix, the term with $R^k$ occupies the $k$th cyclic off-diagonal, and no other term occupies that matrix entry. The operator norm is at least the modulus of each entry. Thus

$$
\max_{1\le k\le4}
|d_k|e^{2|\operatorname{Im}L||1-\zeta^k|}
\le\|A_z(L)\|
\le |d_0|+\sum_{k=1}^4
|d_k|e^{2|\operatorname{Im}L||1-\zeta^k|}.
\tag{9}
$$

The largest distance is $|1-\zeta^2|=|1-\zeta^3|=2\sin(2\pi/5)$. All the corresponding coefficients are nonzero. For fixed $z\ne0$, $z^5\ne1$, and any fixed complex $\ell$,

$$
\boxed{
\log\|A_z(N\ell)\|
=4\sin\!\left(\frac{2\pi}{5}\right)
|\operatorname{Im}\ell|\,N+O_z(1).}
\tag{10}
$$

The estimate is uniform for $\ell$ in compact sets. For real $\ell$, $B_{N\ell}$ is unitary, so $\|A_z(N\ell)\|=\|F^0_z\|$ exactly. The exponential growth is therefore controlled by the direction of the Bessel field, rather than its magnitude alone.

## Physical ray

At the benchmark,

$$
g_1(0)=(1-\zeta)
\left[1-\frac{(1-p\zeta^2)^2}{(1-p)^2}\right],
\qquad p=e^{-\beta-i\pi/5},\qquad
\beta=\frac\pi{\sqrt{15}}.
\tag{11}
$$

Choose the square root with positive real part and set

$$
\ell_*:=\frac{\sqrt{g_1(0)}}{1-\zeta}
=0.68639798242962\ldots
+1.48701819194765\ldots i.
\tag{12}
$$

For $w=g_1(0)N^2y$ the Bessel parameter is $L=N\sqrt y\,\ell_*$. Equation (10) becomes

$$
\boxed{
\log\|A_z(N\sqrt y\,\ell_*)\|
=\gamma_*\sqrt y\,N+O_z(1),\qquad
\gamma_*=4\sin\!\left(\frac{2\pi}{5}\right)
|\operatorname{Im}\ell_*|
=5.65695336520500\ldots.}
\tag{13}
$$

The same exponent holds if $L$ is evaluated at the balanced $t_{\delta_N}$ and $g_1(\delta_N)$: their change in $L$ is $O(N\delta_N)=O(N^{-1})$, uniformly for $y\in[1/4,16]$.

Already at $y=1/4$, the growth in (13) is $\exp(2.8284766826\ldots N)$. One may take $z=2$ throughout, so this amplification is present a fixed distance from the five limiting charge poles. It is separate from the $O(\delta_N^{-1})$ occupation factor identified in the earlier gap note.

## Consequence for a thermal perturbation argument

For $t_\delta=\zeta e^{-\delta}$, the exact diagonal occupation is

$$
F_{z,\delta}(n)
=\frac{z\zeta^ne^{-\delta n}}{1+z\zeta^ne^{-\delta n}},
\qquad n\in\mathbb Z+\frac12.
\tag{14}
$$

Fix $z^5\ne1$ and $C>0$. On $|n|\le CN$, the denominators stay uniformly separated for sufficiently large $N$ along $\delta_N=\beta/N^2$. Writing $f_j=z\kappa\zeta^j/(1+z\kappa\zeta^j)$ on the corresponding congruence class, Taylor expansion gives

$$
F_{z,\delta_N}(n)
=f_j-\delta_Nn\,f_j(1-f_j)
+O_{z,C}(\delta_N^2n^2)
=f_j+O_{z,C}(N^{-1}).
\tag{15}
$$

Equation (15) is a valid local occupation estimate. It is not an estimate after the Bessel conjugation or after determinant compression.

There is a sharp counterexample to transferring an arbitrary error of that size through the conjugation. The bounded periodic perturbation

$$
\Delta_N=N^{-1}R^2
$$

has $\|\Delta_N\|=N^{-1}$, while (8) gives exactly

$$
\boxed{
\|B_{N\sqrt y\,\ell_*}\Delta_N
B_{N\sqrt y\,\ell_*}^{-1}\|
=N^{-1}e^{\gamma_*\sqrt y\,N}.}
\tag{16}
$$

This perturbation is diagonal in the Fourier basis and constant on the same five residue classes. Thus even that structural information plus an $O(N^{-1})$ bound is insufficient. A generic estimate treating the input error only through its norm would require exponentially small precision, on the scale $e^{-\gamma_*\sqrt y N}$, to produce a small output error. Equation (16) is a comparison perturbation, not a claim that the actual error in (15) attains this lower bound; its special dependence on $n$ could retain further cancellations.

The uncut operator has an additional issue: $F_{z,\delta}$ tends to zero at one end of the Fourier lattice and to one at the other, whereas $F^0_z$ remains periodic. There is no global operator-norm convergence even before conjugation. Any approximation must therefore retain the thermal tails or remove their determinant explicitly, in addition to treating the field-sensitive boundary region.

## Remaining route

Despite (13), the spectrum of $A_z(L)$ is exactly the bounded spectrum of $F^0_z$, because (6) is a genuine similarity at each finite $L$. An uncompressed spectral argument therefore sees none of the exponential norm. The finite-rank gap enters through a compression that does not commute with $B_L$, followed by the theta-weighted charge coefficient. A useful asymptotic must keep those operations together or derive a representation whose estimates preserve their cancellations.

This obstruction complements the fixed-regulator-jet result: a fixed Taylor order does not generate an $N^2$ rate, while an error estimate that discards the structured five-class conjugation is exponentially ill-conditioned already on the $N$ scale. Neither fact determines the actual macroscopic gap. The complete physical higher-mode Gaussian average remains an additional signed operation beyond this scalar-kernel calculation.
