# Exact cancellation in a resolved letter majorant

Date: 2026-10-23. Batch 35. An explicit charge-preserving Koszul resolution retains a positive-density family of boson–fermion cancellations before taking an ordinary dimension bound. It uses every scalar derivative letter in disjoint matrix pairs, preserves the complete four-charge Euler character, and applies at every rank. The resulting certified upper bound at $(4,3,3,0)$ is $10.380$, improving the preceding $10.959$ certificate at the same radii. The fixed gravitational value is $6.083668\ldots$, so this improvement does not decide the entropy equality.

The differential below is auxiliary. It is not identified with a physical supercharge or an exactly marginal deformation, and no Donaldson–Thomas invariant replaces the index. Its role is to give an exact resolution of part of the actual graded letter algebra. All unselected letters, both derivative directions, the gauge projection, and the final $SU(N)$ abelian subtraction are retained.

## A regular matrix block

Let $V=\mathbb C^N$ and choose $\kappa\in\mathbb C^\times$ not a root of unity, for example $\kappa=2$. For two matrix variables $X,Y\in\operatorname{End}V$, the $N^2$ equations

$$
XY-\kappa YX=0
\tag{1}
$$

form a regular sequence for every $N$. The dimension input is [Etingof–Ginzburg, Proposition 5.3.1](https://arxiv.org/pdf/math/0603272#page=27), or the component formula in [Chen–Lu, Theorem 1.1](https://arxiv.org/html/1910.02198#S1.SS3): the matrix variety has dimension $N^2$. Its ideal therefore has height $N^2$ in a polynomial ring of dimension $2N^2$. The Cohen–Macaulay height criterion proves regularity; reducedness is not required. This is the same zero-mode algebraic fact recorded in [the rational-face construction](ward-native-skew-current-complex-31.md#complete-rational-face-interpretation).

Give $X,Y$ respective charge monomials $u,v$, and an odd matrix $\Psi$ the monomial $uv$. Define

$$
dX=dY=0,\qquad d\Psi=XY-\kappa YX.
\tag{2}
$$

This is an equivariant differential of charge zero. Regularity implies that its cohomology is concentrated in degree zero and equals the even coordinate ring

$$
R_{N,\kappa}=\mathbb C[X,Y]/(XY-\kappa YX).
$$

In particular its ordinary equivariant character is

$$
\boxed{
\operatorname{ch}R_{N,\kappa}
=\operatorname{PE}[(u+v-uv)\operatorname{End}V].
}
\tag{3}
$$

The negative term in (3) is a retained relation in an actual even coordinate ring. It need not be replaced by an exterior factor with positive coefficients. At the identity its Hilbert series is

$$
\left[\frac{1-uv}{(1-u)(1-v)}\right]^{N^2}
=\left[1+\frac u{1-u}+\frac v{1-v}\right]^{N^2}.
\tag{4}
$$

This displays ordinary positivity while keeping the exact cancellation. Tensoring independent blocks preserves exactness. Taking $GL_N$ invariants also preserves exactness in each finite charge degree because the group is reductive over $\mathbb C$.

## Disjoint pairing of the complete derivative array

Temporarily use the $U(N)$ letter presentation, with every matrix transforming in $\operatorname{End}V$. Denote the three scalar letters by

$$
X_i^{r,s},\qquad \operatorname{wt}X_i^{r,s}=x_i p^r q^s,
\qquad r,s\ge0,\quad i=1,2,3.
$$

The pair fermion $\Psi_{ij}^{r,s}$ has weight $x_ix_jp^rq^s$. For every $k,s\ge0$ make the following three independent blocks:

| Even matrix pair | Odd relation matrix |
| --- | --- |
| $X_1^{2k,s},X_2^{2k,s}$ | $\Psi_{12}^{4k,2s}$ |
| $X_3^{2k,s},X_1^{2k+1,s}$ | $\Psi_{13}^{4k+1,2s}$ |
| $X_2^{2k+1,s},X_3^{2k+1,s}$ | $\Psi_{23}^{4k+2,2s}$ |

On each block use (2), with the displayed matrix order. Set the differential to zero on every unselected fermion, including all vector letters. Every scalar derivative letter appears exactly once, and no selected odd letter is repeated. Each relation weight is the product of its two scalar weights. Therefore the differential preserves the original four charges, including $pq=x_1x_2x_3$.

This is a tensor product of regular zero-mode matrix blocks, not a coupled jet equation. The two derivative directions label independent generators; the auxiliary differential is not required to commute with the physical derivative operators. Its charge preservation is what makes its Euler character the exact index character.

The positive physical grading makes every fixed charge calculation involve only finitely many generators. Thus the infinite tensor product is handled degree by degree, and the regularity argument applies without a finite-mode approximation.

The selected fermion series is

$$
\boxed{
D(x,p,q)
=\frac{x_1x_2+p x_1x_3+p^2x_2x_3}
{(1-p^4)(1-q^2)}.
}
\tag{5}
$$

It is literally a subseries of the full negative letter series

$$
F=\frac{x_1x_2+x_1x_3+x_2x_3}{(1-p)(1-q)}
+\frac p{1-p}+\frac q{1-q}.
$$

Let $B=(x_1+x_2+x_3)/[(1-p)(1-q)]$. After taking cohomology, the even coordinate-ring character is $\operatorname{PE}[(B-D)\operatorname{End}V]$. The remaining odd letters have series $F-D$. Counting them with signs recovers

$$
\operatorname{PE}[(B-D-(F-D))\operatorname{End}V]
=\operatorname{PE}[(B-F)\operatorname{End}V],
\tag{6}
$$

the exact original Euler character. No index coefficient has been changed.

## Majorant after the exact cancellation

At positive radii define $B_m,F_m,D_m$ by the usual Adams substitution. Forget only the parity of the unselected odd letters after the contraction. The resulting ordinary invariant character is

$$
Z_N^{\rm res}(\beta)
=\int_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{a_m^{\rm res}}m|\operatorname{Tr}U^m|^2
\right]d\mu(U),
\tag{7}
$$

where

$$
\boxed{
a_m^{\rm res}
=B_m-D_m+(-1)^{m+1}(F_m-D_m)
=a_m-2\mathbf1_{m\ {m odd}}D_m.
}
\tag{8}
$$

Here $a_m=B_m+(-1)^{m+1}F_m$ is the unreduced majorant from [batch 34](gauge-projected-majorant-34.md). The integrand in (7) is positive: each regular block contributes the ratio of root-paired products prescribed by (3), and every other exterior factor is counted ordinarily. All $a_m^{\rm res}$ decay geometrically at fixed chamber radii.

For the exact $U(N)$ coefficient series, equivariant Euler invariance and the ordinary-dimension bound give

$$
\boxed{\|\mathcal I_{U(N)}\|_\beta\le Z_N^{\rm res}(\beta).}
\tag{9}
$$

The full gauge projection is inside the bound. This is stronger than merely bounding the coordinate-ring dimension before projection.

## Exact transfer to physical $SU(N)$

The use of full matrix blocks in (1) is necessary. No regularity of a trace-projected $SU(N)$ relation is assumed. Instead use the exact identity

$$
\mathcal I_{U(N)}=\mathcal I_1\,\mathcal I_{SU(N)},
\qquad \mathcal I_1=\operatorname{PE}[f].
$$

At every fixed chamber radius the coefficient norm of the abelian inverse is finite. An explicit sufficient bound is

$$
C_{\rm ab}(\beta):=\|\mathcal I_1^{-1}\|_\beta
\le\prod_{b\in\mathcal B}(1+b)
\prod_{v\in\mathcal F}(1-v)^{-1}<\infty,
\tag{10}
$$

where $\mathcal B,\mathcal F$ are the actual positive and negative letter monomials evaluated at the radii. The products converge by the geometric derivative weights. Weighted coefficient convolution therefore yields, for every $N\ge2$,

$$
\boxed{
\sum_a|c_N(a)|e^{-\beta\cdot a}
\le C_{\rm ab}(\beta)Z_N^{\rm res}(\beta).
}
\tag{11}
$$

The prefactor is independent of $N$ and disappears after division by $N^2$. This transfers the bound to precisely the interacting $SU(N)$ index in the question; no traceless scalar quotient is silently replaced by a full-matrix relation.

## Pressure and local rate

The positive-pressure proof from batch 34 applies directly to (7):

$$
P_{m res}(\beta)
=\lim_{N\to\infty}N^{-2}\log Z_N^{\rm res}(\beta)
=\sup_\mu\sum_{m\ge1}\frac{(a_m^{\rm res}-1)|\mu_m|^2}{m}.
\tag{12}
$$

Since $a_m^{\rm res}\le a_m$, this pressure is at most the previous invariant-majorant pressure. The four-charge upper local rate satisfies

$$
\boxed{
s_+(\alpha)\le\inf_{\beta\in K}
\{\beta\cdot\alpha+P_{m res}(\beta)\}.
}
\tag{13}
$$

For a computable certificate, retain the first-moment function

$$
P_1(t)=
\begin{cases}
0,&t\le1,\\
t r_t^2-\tfrac14+\tfrac12\log\bigl(2(1-r_t)\bigr),&t>1,
\end{cases}
\qquad r_t=\frac{1+\sqrt{1-t^{-1}}}{2}.
$$

If $0\le s<1$ bounds every $a_m^{\rm res}$ with $m\ge2$, the exact same Haar-energy comparison gives

$$
\boxed{
P_{m res}(\beta)
\le(1-s)P_1\!\left(\frac{a_1-2D_1-s}{1-s}\right).
}
\tag{14}
$$

In particular, any previously certified stable-tail bound remains valid, because the cancellation only decreases the odd Adams coefficients.

## Fixed-point comparison

Keep the exact batch-34 radii and charge point

$$
x_1=\frac58,\quad x_2=x_3=\frac7{20},\quad
p=q=\frac7{20}\sqrt{\frac58},\qquad
\alpha_*=(4,3,3,0).
\tag{15}
$$

Then

$$
D_1=0.314432658082442\ldots,\qquad
a_1^{\rm res}=3.739313660175953\ldots.
$$

The even second mode remains

$$
s=a_2^{\rm res}=a_2=0.449745162204643\ldots<1.
$$

As already certified at these radii, $g_3=(B+F)(x^3,p^3,q^3)=0.411381367738112\ldots<s$. Since $a_m^{\rm res}\le a_m\le g_m\le g_3$ for all $m\ge3$, this single comparison controls every omitted mode.

Equations (13) and (14) give

$$
\boxed{
s_+(4,3,3,0)
\le4\log\frac85+6\log\frac{20}7
+(1-s)P_1\!\left(\frac{a_1-2D_1-s}{1-s}\right)
<10.380.
}
\tag{16}
$$

The [60-digit interval calculation](resolved-letter-certificate-35.py) gives the [saved enclosure](resolved-letter-certificate-35.json)

$$
10.37916883384418454322128461715
<\text{right side of (16)}
<10.37916883384418454322128461717.
$$

At identical radii the previous certificate was $10.958902615645227\ldots$. The gain is therefore rigorously greater than $0.5797$ at the $N^2$ entropy scale. The fixed gravitational comparison is still

$$
\widehat s_{\rm dress}(4,3,3,0)=\frac{\pi\sqrt{15}}2
=6.083668013960418\ldots.
$$

Thus this exact cancellation improves the global coefficient upper bound, but is not enough to decide this interior point. No numerical charge scan was performed in this batch.

## Size of the retained cancellation

Before gauge projection, the resolved logarithmic dimension bound is

$$
H_{m res}=H_{\rm BF}
-2\sum_{m\ {m odd}}\frac{D_m}{m}.
\tag{17}
$$

It is nonnegative because it is the logarithm of an ordinary coordinate-ring/exterior-algebra character. At fixed positive chemical-potential direction, scale all potentials by $\tau\downarrow0$. Writing the unscaled angular potentials as $\Omega_1,\Omega_2>0$, the grid in (5) gives

$$
D_m\sim\frac{3}{8m^2\tau^2\Omega_1\Omega_2}.
$$

The exponentially decaying numerator supplies a uniform summable bound after multiplication by $\tau^2/m$, so dominated convergence applies. Using $\sum_{m\ {m odd}}m^{-3}=7\zeta(3)/8$ and the previously derived $H_{\rm BF}$ asymptotic gives

$$
\boxed{
H_{m res}(\tau\beta)
\sim\frac{147\zeta(3)}{32\tau^2\Omega_1\Omega_2}
=\frac78\,
\frac{21\zeta(3)}{4\tau^2\Omega_1\Omega_2}.
}
\tag{18}
$$

Hence the retained cancellation changes the leading two-derivative bulk constant by one eighth, rather than merely changing a finite collection of zero-mode factors. Equation (18) is a chemical-potential asymptotic of the rigorous upper model. It is not an index asymptotic or a new exchange of the rank and intensive-charge limits.
