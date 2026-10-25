# Full-shape origin bound on the constant-phase center cycle

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. At the actual physical source, take the constant center phase $\phi=\arctan(2/3)$. The complete scalar, linear, and quadratic interaction obeys

$$
\boxed{\mathscr E_{re^{i\phi}}(\rho)\le-5r^2,
\qquad 0\le r\le\frac1{770},}
$$

for every centered shape, including complex moments. The proof is analytic and retains every physical factor and moment. The corresponding complete shape integral is bounded by $CN^4e^{-5N^2r^2}$, and the actual center disk has total variation $O(N^2)$.

The scalar and linear estimates are substantially wider: $\operatorname{Re}S\le-(26/5)r^2+16r^4$ and $\|\tau\|\le20r^2$ hold throughout $r\le1/20$. They can be combined with the companion operator interval certificate without losing the quadratic margin at the origin. A single admissible global profile below is constant on $r\le0.36$, so both estimates refer to the same complete cycle. The entry was reread in full. No new computation, numerical worker, or separate review was used.

## Complete center form

Use the full coefficients from the [global center identity](one-nome-global-center-transport-45.md):

$$
M_c(u)=\frac{u+c}{1+cu},\qquad
S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_mc^{2m}}m,
$$
$$
\sum_{k\ge0}L_k(c)u^k
=-\log(1+cu)+F(cM_c(u)),\qquad
F(z)=\sum_{m\ge1}\frac{f_mz^m}{m}.
\tag{1}
$$

Only coefficients $k\ge2$ of the displayed generating function are used. Put $\tau_k=\sqrt{k}\operatorname{Re}L_k$ and let $\mathsf H$ be the Hermitian real part of the complete normalized quadratic matrix on those modes. For centered shape moments $y_k=\rho_k/\sqrt{k}$,

$$
\mathscr E_c(\rho)=\operatorname{Re}S(c)
+2\tau\cdot\operatorname{Re}y+y^*(\mathsf H-I)y.
$$

Thus $\mathsf H\le\beta I< I$ gives the full-shape bound

$$
\boxed{\mathscr E_c(\rho)
\le\operatorname{Re}S(c)+\frac{\|\tau(c)\|^2}{1-\beta}.}
\tag{2}
$$

The relaxation includes both real and imaginary components of every moment.

## Elementary physical coefficient bound

Let $P=|p|=e^{-13/170}$, $Q=|q|=P^{50}$, and $X=|\xi|=P^{17}$. In the exact physical factor expansion of $F$, the absolute sum of factor parameters with multiplicity is

$$
W=\frac P{1-P}+\frac Q{1-Q}
+\frac{3(X+X^2)}{(1-P)(1-Q)}.
$$

The elementary estimates $X<3/10$, $Q<1/40$, $P/(1-P)<170/13$, and $(1-P)^{-1}<183/13$ give

$$
\boxed{W<\frac{5849}{195}<30,
\qquad |f_m|\le W<30\quad(m\ge1).}
\tag{3}
$$

For instance, the exponential Taylor polynomial through degree four gives $e^{5/4}>69/20$, hence $e^{65/17}>e^{15/4}>40$ and $Q<1/40$. The other bounds follow from the same elementary exponential inequalities. No absolute value has been inserted into the actual coefficients; (3) only bounds remainders.

The existing [first-mode enclosure](one-nome-clock-hessian-41.json) implies

$$
|f_1|<8,\qquad
\operatorname{Re}[(1-f_1)e^{2i\phi}]>\frac{26}{5},
\qquad e^{2i\phi}=\frac{5+12i}{13}.
\tag{4}
$$

A useful bound for the next mode is $|f_2|<5$. Here is an elementary derivation rather than a new computation. Taylor bounds give

$$
X<\frac7{25},\qquad \frac{17}{20}<P^2<\frac{43}{50},\qquad
\sin\frac{5\pi}{102}>\frac{1533}{10000}.
$$

For the sine inequality use $157/50<\pi<22/7$ and $\sin u\ge u-u^3/6$. Consequently

$$
|1-p^2|^2=(1-P^2)^2+4P^2\sin^2\frac{5\pi}{102}
>\left(\frac{63}{200}\right)^2.
$$

Since $\xi^2=-X^2$,

$$
\boxed{
|f_2|\le1+\frac{(1+X^2)^3}{|1-p^2|(1-Q^2)}
<1+\frac{(674/625)^3}{(63/200)(1599/1600)}<5.
}
\tag{5}
$$

## Scalar and linear bounds through radius one twentieth

For $c=re^{i\phi}$, equations (3)--(4) give

$$
\boxed{
\operatorname{Re}S(c)
\le-\frac{26}{5}r^2+
\frac{31r^4}{2(1-r^2)}
\le-\frac{26}{5}r^2+16r^4,
\qquad r\le\frac1{20}.
}
\tag{6}
$$

To bound the linear vector, use the Dirichlet norm
$\|g\|_{\mathcal D}^2=\sum_{k\ge1}k|[u^k]g|^2$ and let $\Pi_{\ge2}$ remove its constant and first coefficient. Set

$$
E(r)=\frac{1+r^2}{1-r^2},\qquad Q(r)=\frac{1+r}{1-r}.
$$

The exact first-mode coefficients and the area formula give

$$
\|\Pi_{\ge2}[-\log(1+cu)]\|_{\mathcal D}
\le\frac{r^2}{\sqrt{2(1-r^2)}},
$$
$$
\|\Pi_{\ge2}[f_1cM_c]\|_{\mathcal D}
\le |f_1|E(r)\sqrt{2-r^2}\,r^2,
$$
$$
\|M_c^m\|_{\mathcal D}
\le mQ(r)^{m-1}\|M_c\|_{\mathcal D}
\le mQ(r)^{m-1}E(r).
$$

Split $F(cM_c)$ into its first mode, second mode, and the complete tail $m\ge3$. Equations (3)--(5) yield

$$
\frac{\|\tau(c)\|}{r^2}
\le\frac1{\sqrt{2(1-r^2)}}
+8E(r)\sqrt2+5Q(r)E(r)
+\frac{30E(r)rQ(r)^2}{1-rQ(r)}.
\tag{7}
$$

The complex Dirichlet coefficient norm bounds its real part, so (7) applies to the actual vector $\tau$. For $r\le1/20$, one has $E(r)\le401/399$ and $Q(r)\le21/19$. The four terms in (7) are respectively below $0.71$, $11.5$, $5.6$, and $2$. Therefore

$$
\boxed{\|\tau(c)\|\le20r^2,\qquad r\le1/20.}
\tag{8}
$$

This bound contains all higher physical modes. It avoids dividing a small radial pressure margin by an unscaled coefficient error.

## Analytic operator bound at the origin

The full factor operator from the [all-shape shell estimate](one-nome-all-shape-center-shell-46.md) is

$$
\mathsf K(c)=-\sum_{n\ge1}(\mathsf D_{p^n}+\mathsf D_{q^n})
+3\sum_{a,b\ge0}(\mathsf D_{\xi p^aq^b}-\mathsf D_{\xi^2p^aq^b}).
\tag{9}
$$

For $|c|\le1/5$, the image-circle height is at most $5/12$, strictly below the certified full nesting threshold $273/550$. Thus every $\mathsf D_A(c)$ is an analytic Dirichlet composition operator with norm at most one.

One also has the uniform estimate $\|\mathsf D_A(c)\|\le4|A|$. For $|A|>1/4$ this follows from contractivity. For $a=|A|\le1/4$, use the exact parameters

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2}.
$$

They satisfy $|d_A|\le25/99$ and $|t_A|\le(104/99)^2a$. The image radius is below $(6/5)a$ and its outer radius is below $311/495<2/3$. The Dirichlet area bound therefore gives

$$
\|\mathsf D_A\|\le\frac{(6/5)a}{1-(2/3)^2}
=\frac{54}{25}a<4a.
$$

The full factor sum is uniformly analytic in operator norm, and (3) proves

$$
\sup_{|c|\le1/5}\|\mathsf K(c)\|<4W<120.
$$

At the origin, its centered compression is $\operatorname{diag}(f_2,f_3,\ldots)$, with Hermitian real part at most $(21/100)I$. The Banach-valued Cauchy estimate thus yields

$$
\boxed{
\mathsf H(c)\le
\left[\frac{21}{100}+\frac{120r}{1/5-r}\right]I,
\qquad |c|=r<1/5.
}
\tag{10}
$$

In particular, for $r\le1/770$,

$$
\frac{21}{100}+\frac{120r}{1/5-r}
\le\frac{21}{100}+\frac{40}{51}<\frac{199}{200}.
$$

Combining (2), (6), and (8), and using $80016/770^2<1/5$, proves

$$
\boxed{
\mathscr E_{re^{i\phi}}(\rho)
\le-\frac{26}{5}r^2+80016r^4
\le-5r^2,
\qquad 0\le r\le\frac1{770}.
}
\tag{11}
$$

This is an unconditional full-operator, full-shape origin interval. For the wider companion cover, the same scalar and linear bounds give $\mathscr E_c\le-(9/5)r^2$ wherever $r\le1/20$ and $\mathsf H\le(7/10)I$; the stronger operator bound $\mathsf H\le I/2$ gives $\mathscr E_c\le-3r^2$ there. These latter extensions require the companion operator enclosure and are not inferred from (10).

## Actual centered-shape integral

Let $B(c)=\mathsf H(c)_+$. On the compact origin interval, it is positive trace class, has norm below $199/200$, and has the weighted coefficient summability required by the complete centered-shape Gaussian estimate. These facts follow from the uniformly nested analytic factor kernel, exactly as in the [full-shape shell proof](one-nome-all-shape-center-shell-46.md). In particular its determinant and weighted comparison constants are uniformly finite.

That estimate gives

$$
\int e^{X^*B(c)X+2N\operatorname{Re}(\tau(c)^*X)}\,d\sigma_N
\le C N^4
e^{N^2\tau(c)^*(I-B(c))^{-1}\tau(c)}.
$$

Use $\mathsf H\le B$ and $(I-B)^{-1}\le200I$, then combine with the exact scalar and the bounded factor $|1-c^2|^{-2}$. Equation (11) proves

$$
\boxed{
\int|\Phi(re^{i\phi},re^{i\phi};w)|\,d\sigma_N(w)
\le C'N^4e^{-5N^2r^2},
\qquad 0\le r\le1/770,\quad N\ge3.
}
\tag{12}
$$

The bound is uniform over the common center angle as well. On a constant-phase plateau the center Jacobian has modulus $r$. Integration over that angle and the origin disk therefore gives

$$
\boxed{\operatorname{TV}(0\le r\le1/770)\le C''N^2.}
\tag{13}
$$

Every fixed annulus inside this interval is exponentially suppressed. Equation (13) keeps both collective first-mode directions and the complete centered-shape measure; it is not only a formal mean-field estimate.

## One admissible profile for the matching cover

Let $\psi_{45}$ be the explicit full-disk phase with height cap $0.49$ from batch 45. Use the smooth step $\mathfrak s$ of the batch-46 shell note, with $0\le\mathfrak s\le1$ and $|\mathfrak s'|\le8$, and define

$$
\chi(r)=\mathfrak s\left(\frac{r-0.36}{0.01}\right),\qquad
\boxed{\psi_{47}(r)=(1-\chi(r))\phi+\chi(r)\psi_{45}(r).}
\tag{14}
$$

Here the step is extended by zero and one outside $[0,1]$. This profile is constant for $r\le0.36$ and equals the complete boundary profile for $r\ge0.37$. The constant phase has height

$$
\frac{2r\sin\phi}{1-r^2}<0.48\qquad(r\le0.37),
$$

as follows from $\sin\phi=2/\sqrt{13}$ and $\sqrt{13}>18/5$. Both phases in the transition have height below $0.49$; their interpolation remains below that cap because both lie in $(0,\pi/2)$. Thus the full pole-free, nested transport theorem applies to this single global cycle.

Using the established $|\psi_{45}'|<32$ and the displayed step bound gives

$$
\boxed{
\sup_{0\le r<1}|1+ir\psi_{47}'(r)|
\le1+32+0.37\cdot800\cdot\frac\pi2<500.
}
\tag{15}
$$

The origin estimate and any constant-phase interval certificate below $0.36$ therefore belong to the same exact complete cycle. The remaining center interval is retained; no global bound on the physical index is asserted here.
