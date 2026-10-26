# An actual outer band from positive moment certificates

Date: 2026-10-27. Batch 52, baseline `8e830f4`. The exploration entry was reread in full. The complete positive-moment method now proves an actual exponentially suppressed band around the previously unresolved center radius $r=9/10$:

$$
\boxed{
\operatorname{TV}\!\left(\frac{8999999}{10000000}\le r\le\frac{9000001}{10000000}\right)
\le C N^6e^{-N^2/10},\qquad N\ge3.
}
\tag{1}
$$

The constant is independent of $N$. Every physical source, every moment mode, the original trace constraint, and the actual coarea measure are retained. The proof uses 37 finite trial vectors of moment order 24, complete analytic support functions on the circle, and a 25-cell auxiliary cover with reflection. It certifies a new radial band; it does not cover the remaining radial gaps or establish the full one-nome pressure limit. The result awaits separate review.

The outward [point and auxiliary certificate](one-nome-positive-moment-band-certificate-52.py), its [data](one-nome-positive-moment-band-certificate-52.json), and the separate [radial derivative certificate](one-nome-positive-moment-radial-extension-52.py) with [data](one-nome-positive-moment-radial-extension-52.json) contain the reproducible arithmetic. The exact finite-rank implications used below are [the single-moment reduction](one-nome-single-moment-positive-shape-reduction-51.md), [the positive-moment dual lift](one-nome-positive-moment-certificate-hierarchy-51.md), and [the auxiliary convex cover](one-nome-auxiliary-convex-cover-52.md).

## Actual point problem

Set $c_0=c(9/10)$ on the established actual phase profile. Its outward image-circle height lies in

$$
0.48897846576946197\le Y(c_0)\le0.48897846576946210.
\tag{2}
$$

Use the exact reference decomposition $c=M_a(d)$, the real unitary $U_a$, and the rational vector $u$ from the [complete rank-one spectral certificate](one-nome-chiral-rank-one-certificate-51.md). Write

$$
u_c=U_au,\qquad B=u^*\beta,\qquad \beta_k=\frac{a^k}{\sqrt{k}},\qquad
Q_c=H(c)-6u_cu_c^*,\qquad A_c=I-Q_c.
\tag{3}
$$

The full operator gap $A_c\ge I/10$ follows from that certificate. After compression to the original centered coordinates $k\ge2$, the fixed-auxiliary data can equivalently be written directly at $c$ as

$$
\begin{aligned}
b_{c,\zeta}&=\tau(c)+(\sqrt6\,\zeta-6B)u_c,\\
\sigma_{c,\zeta}&=\operatorname{Re}S(c)-|\zeta|^2
+2\sqrt6 B\operatorname{Re}\zeta-6B^2.
\end{aligned}
\tag{4}
$$

These identities are the expansion of the complete reference action under $z=\beta+U_a^*y$. Here $B$, $u_c$, $\tau(c)$, and $H(c)$ are real. Their reality concerns the coefficients of the absolute insertion; $c$ itself is complex.

The numerical discovery solved the strictly concave Toeplitz-positive moment problem of batch 51 at $J=24$. A few auxiliary iterations located a candidate maximum near $\zeta=2.31788344$, with finite value $-0.51810639$. The direct complete analytic support evaluation at that candidate gave a sampled value $-0.50181715$. These computations selected useful vectors; they are not used as upper certificates.

The subsequent coarse auxiliary grid produced 37 trial vectors. Their largest finite candidate value was $-0.55090036$, at $\zeta=5/2$. The rigorous proof below accepts every saved vector as an arbitrary finite vector. It does not require numerical feasibility, a solver status, or a proved optimizer. Discovery is recorded in [the initial run](one-nome-positive-moment-discovery-52.json), [the grid](one-nome-positive-moment-grid-52.json), and [the complete sampled support evaluation](one-nome-positive-moment-circle-grid-52.json).

## Complete analytic support function

In (5)–(7), $A_c$ and $b_{c,\zeta}$ denote their compression to modes $k\ge2$. The generating functions below can retain a first harmonic, whose integral against the centered shape is zero.

For any finite vector $y_0$ supported on $2,\ldots,J$, choose the complete stable source $t=A_cy_0$. The actual finite-rank Gaussian comparison has exact quadratic rate

$$
t^*A_c^{-1}t=y_0^*A_cy_0.
\tag{5}
$$

For an analytic vector $\ell$, put

$$
h_\ell(w)=\sum_{k\ge1}\frac{\bar\ell_kw^k}{\sqrt{k}}.
$$

Since the actual empirical measure is positive and centered, every $\lambda\in\mathbb C$ gives

$$
2\operatorname{Re}(\ell^*y)
\le\max_{|w|=1}2\operatorname{Re}\{h_\ell(w)-\bar\lambda w\}.
\tag{6}
$$

Consequently a complete point certificate is an upper bound for

$$
\boxed{
\sigma_{c,\zeta}+y_0^*A_cy_0
+\max_{|w|=1}2\operatorname{Re}
\{h_{b_{c,\zeta}-A_cy_0}(w)-\bar\lambda w\}.
}
\tag{7}
$$

This is the actual centered Haar bound with an $O(N^4)$ prefactor. It uses a complete analytic source, so no unestimated moment tail remains in (7).

The complete functions in (7) are evaluated directly. For a physical factor $A$, define

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2},\qquad
T_A(w)=-d_A+\frac{t_Aw}{1+d_Aw}.
\tag{8}
$$

The exact Dirichlet-column identity is

$$
\sum_{k\ge1}\frac{(D_A)_{k\ell}w^k}{\sqrt{k}}
=\frac{T_A(w)^\ell-T_A(0)^\ell}{\sqrt\ell}.
\tag{9}
$$

It follows either from the composition definition of $D_A$ or by summing its binomial coefficient formula. In particular, it includes every output moment $k$ while the trial index $\ell$ remains finite.

For the non-$p$-vector source, use

$$
g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}-\frac{q^m}{1-q^m},
\qquad
M_c(w)^m=c^m+\sum_{k\ge1}C_{mk}(c)w^k,
\qquad v_{m\ell}=\sqrt\ell C_{m\ell}(c).
\tag{10}
$$

Its complex column generating function is

$$
\sum_{m\ge1}\frac{g_m}{m}
\bigl(M_c(w)^m-c^m\bigr)v_{m\ell}.
\tag{11}
$$

The complete complex linear generating function is

$$
\begin{aligned}
L_c(w)={}&-\log(1+cw)
+\sum_{n\ge1}\{\log(1+d_{p^n}w)-\log(1+cw)\}\\
&+\sum_{m\ge1}\frac{g_mc^m}{m}\bigl(M_c(w)^m-c^m\bigr).
\end{aligned}
\tag{12}
$$

For an analytic function define coefficient real part by

$$
\mathfrak R f(w)=\frac{f(w)+\overline{f(\bar w)}}2.
\tag{13}
$$

Apply (13) to (12) to obtain $h_{\tau(c)}$, and to the sum of the negative $p$-columns (9) and the remainder (11) to obtain each real-operator column $\Phi_\ell(w)=\sum_kH(c)_{k\ell}w^k/\sqrt{k}$. This is a real part of coefficients, not a pointwise real part on the circle.

Finally,

$$
h_{u_c}(w)=h_u(M_a(w))-h_u(a),\qquad
h_u(w)=\sum_{k=1}^{15}\frac{u_kw^k}{\sqrt{k}}.
\tag{14}
$$

Thus the full residual in (7) is

$$
\begin{aligned}
h_{b-A_cy_0}(w)={}&h_{\tau(c)}(w)
+\sum_{\ell=2}^J\overline{(y_0)_\ell}
\left(\Phi_\ell(w)-\frac{w^\ell}{\sqrt\ell}\right)\\
&+\left(\sqrt6\bar\zeta-6B-6\overline{u_c^*y_0}\right)h_{u_c}(w).
\end{aligned}
\tag{15}
$$

The implementation subtracts fixed first harmonics from its analytic basis before selecting $\lambda$. Any such subtraction integrates to zero against the centered shape measure and is absorbed by the free first-harmonic term in (6). The finite quadratic uses the actual complete operator independently of that harmless normalization.

## Complete physical tail

The outward run retains $p^n$ for $1\le n\le K=180$ and the source (10) for $1\le m\le L=80$. Neither cutoff discards an uncontrolled physical contribution.

For the omitted $p$ factors, put $P=|p|$, $r=|c|$, $E=|1-c^2|$, and

$$
\begin{gathered}
\alpha=P^{K+1},\qquad \omega=\frac{P^{K+1}}{1-P},\qquad
d_* =\frac{r(1+\alpha)}{1-\alpha r^2},\\
t_* =\frac{E^2}{(1-\alpha r^2)^2},\qquad
R_* =d_*+\frac{\alpha t_*}{1-d_*}<1.
\end{gathered}
\tag{16}
$$

The omitted column in (9), summed over all $n>K$, is bounded by

$$
\omega\frac{t_*}{1-d_*}\sqrt\ell R_*^{\ell-1}.
\tag{17}
$$

Indeed $|T_A(w)-T_A(0)|\le |A|t_* /(1-d_*)$, both arguments lie in $|z|\le R_*$, and the derivative of $z^\ell/\sqrt\ell$ has modulus at most $\sqrt\ell R_*^{\ell-1}$. The corresponding complete scalar, linear-function, and operator tails are bounded respectively by

$$
\omega\frac{r^2}{1-\alpha r^2},\qquad
\omega\frac{rE}{(1-\alpha r^2)(1-d_*)},\qquad
\omega\frac{t_*}{(1-d_*^2)(1-R_*^2)}.
\tag{18}
$$

For the last bound, the image radius of $T_A$ is at most $|A|t_* /(1-d_*^2)$, and the Dirichlet evaluation estimate bounds its composition norm by that radius divided by $1-R_*^2$.

For the remaining source, let $a_0=\sqrt{1+Y(c)^2}$ and $b_0=a_0+Y(c)$. The exact image-disk Dirichlet norm gives

$$
\|v_m\|\le ma_0b_0^{m-1}.
\tag{19}
$$

Define the outward geometric sums $G_j(z)\ge\sum_{m>L}m^j|g_m|z^m$, $j=0,1$, using

$$
|g_m|\le
\frac{3(|\xi|^m+|\xi|^{2m})}{(1-P^{L+1})(1-|q|^{L+1})}
+\frac{|q|^m}{1-|q|^{L+1}}.
\tag{20}
$$

The omitted column, linear function, scalar, and operator are bounded by

$$
\frac{2a_0}{b_0}G_0(b_0^2),\qquad
\frac2{L+1}G_0(rb_0),\qquad
\frac1{L+1}G_0(r^2),\qquad
\frac{a_0^2}{b_0^2}G_1(b_0^2),
\tag{21}
$$

respectively. All controlling geometric ratios are strictly below one. Combining (17)–(21), the outward point bounds are:

| Quantity | Upper bound |
| --- | ---: |
| Complete omitted operator norm | $0.000016405267450$ |
| Complete omitted scalar | $0.000010723682086$ |
| Complete omitted linear function | $0.000025200843965$ |
| Largest omitted column function | $0.000008688380270$ |
| Largest support-tail cost among the 37 vectors | $0.000100928429637$ |

The actual coefficient arithmetic is enclosed by 192-bit Arb balls. In the finite quadratic, the operator tail is multiplied by $\|y_0\|^2$. In (15), each column tail is multiplied by $|(y_0)_\ell|$ and the complete linear tail is added. No moment bound is assumed for a numerical trial vector.

## Outward circle and auxiliary cover

For every saved vector and slope, the script evaluates (15) on closed angular intervals by complex Arb arithmetic. It subdivides an interval until the complete rate in (7), including every bound above, is strictly below $-1/4$. The final dyadic partition of $[0,\pi]$ contains 13,864 accepted intervals; an exact rational adjacency check proves that they cover that half-circle with no gap. The largest subdivision depth is nine relative to the initial 64 intervals. There are 27,664 interval evaluations in total.

Every real-coefficient analytic basis satisfies $f(e^{-i\theta})=\overline{f(e^{i\theta})}$. The interval calculation evaluates both reflected values for every trial vector, so it covers the whole shape circle even when that vector and $\zeta$ are complex.

The largest certified vertex rate is

$$
U_{\max}\le-0.2500200511581131<-\frac14.
\tag{22}
$$

This bound comes from interval verification on whole arcs, not from positivity or optimization on an angular grid.

The exact centering localization from batch 52 places the conditional auxiliary mean inside a disk of center

$$
z_c=\frac{\sqrt6u_1a}{1+a^2}
$$

and radius $|z_c|+\sqrt6\sum_{k\ge2}|u_k|/\sqrt{k}$. At $c_0$, the rational disk

$$
D=\{\zeta:|\zeta-121/100|\le167/100\}
\tag{23}
$$

contains this mean disk with outward clearance at least $0.25995912775215685>1/4$. Together with the original disk-$3$ localization, the retained domain is

$$
\Omega=D\cap\{|\zeta|\le3\},
\tag{24}
$$

and its omitted conditional Gaussian fraction is at most $e^{-N^2/16}+e^{-N^2/8}$. This is a pointwise relative bound for every empirical shape before integration.

Use half-unit squares whose exact rational distance to each disk in (24) is no greater than its radius. All squares meeting the intersection are therefore included. The upper-half-plane selection contains 25 cells and 37 vertices. The exact rational enumeration is checked in the certificate.

The reflection needed to cover the lower auxiliary half-plane is also exact. By (3)–(4),

$$
b_{c,\bar\zeta}=\overline{b_{c,\zeta}},\qquad
\sigma_{c,\bar\zeta}=\sigma_{c,\zeta},\qquad Q_c=\overline{Q_c}.
\tag{25}
$$

Shape reflection $w_j\mapsto\bar w_j$ preserves Haar measure, $P_1=0$, and the coarea factor $N^2-|P_2|^2$, while sending the moment vector to its conjugate. Hence the actual positive fixed-auxiliary integrals at $\zeta$ and $\bar\zeta$ are equal. A reflected certificate uses $\bar y_0,\bar\lambda$.

The actual Hölder cell bound of batch 52 adds at most $(h_x^2+h_y^2)/4=1/8$ to the largest vertex rate of a half-unit square. Thus the whole retained auxiliary domain has certified rate

$$
U_{\mathrm{cell}}\le-0.12502005115811307<-\frac18.
\tag{26}
$$

Integrating the exact positive Hubbard–Stratonovich identity over (24), and retaining the original coarea measure, proves

$$
\boxed{
\mathcal J_N(c_0)
\le\frac{C N^6e^{-N^2/8}}
{1-e^{-N^2/16}-e^{-N^2/8}},\qquad N\ge3.
}
\tag{27}
$$

The denominator is positive and bounded away from zero for $N\ge3$. The $N^6$ consists of the centered Haar factor $N^4$ and the auxiliary factor $N^2$. Finite trial data, the actual trace-class stable operator, and its gap supply a common finite prefactor over the finitely many vertices. No scalar infinite-dimensional majorant is used as a determinant.

## Radial extension of the actual insertion

The extension uses a pointwise estimate of the original physical action, so it does not require transporting interval moment coefficients or auxiliary optimizers.

For any empirical probability measure $\rho$, the complete complex exponent divided by $N^2$, apart from the rank-independent factor already excluded from $\mathcal J_N$, is

$$
\begin{aligned}
\mathscr A(c;\rho)={}&\log(1-c^2)
-\int\{\log(1+cw)+\log(1+cw^{-1})\}\,d\rho(w)\\
&+\iint\left\{
\sum_{n\ge1}\log\bigl(1-p^nM_c(u)M_c(v^{-1})\bigr)
+\sum_{m\ge1}\frac{g_m}{m}M_c(u)^mM_c(v^{-1})^m
\right\}\,d\rho(u)d\rho(v).
\end{aligned}
\tag{28}
$$

The product interpretation fixes the continued logarithms. Their derivatives are unambiguous on the zero-free control domain. The original centered coarea measure is independent of $c$.

Take the complex rectangle of half-width $10^{-6}$ in each coordinate about $c_0$. The outward derivative calculation bounds its center modulus by $R<0.900001050904394$ and its image-circle outer radius by $b<1.602149285074875$. Also

$$
\sup_{|w|=1}|\partial_cM_c(w)|\le\frac2{(1-R)^2}=:D_0.
\tag{29}
$$

For a retained vector factor $A=p^n$, write

$$
1-AM_c(u)M_c(v)
=\frac{N_A(c;u,v)}{(1+cu)(1+cv)},
$$
$$
N_A=1-Ac^2+c(1-A)(u+v)+(c^2-A)uv
=(1-Ac^2)(1+d_Av)(1-T_A(v)u).
\tag{30}
$$

The image of $T_A$ has center $-d_A-t_A\bar d_A/(1-|d_A|^2)$ and radius $|t_A|/(1-|d_A|^2)$. Its outward outer radius $R_A$ is below one throughout the control rectangle. The smallest certified clearance $1-R_A$ over the 180 factors exceeds $0.0058003810991067$.

Consequently

$$
|N_A|\ge |1-Ac^2|(1-|d_A|)(1-R_A),\qquad
|\partial_cN_A|\le2|A|R+2|1-A|+2R.
\tag{31}
$$

Equations (30)–(31) bound the logarithmic derivative by the ratio of these bounds plus $2/(1-R)$. The omitted $p$ factors have $|A|b^2<1$, and their total derivative is bounded by

$$
\frac{P^{K+1}}{1-P}\frac{2bD_0}{1-P^{K+1}b^2}.
\tag{32}
$$

The complete nonvector derivative is bounded by

$$
\frac{2D_0}{b}\sum_{m\ge1}|g_m|b^{2m},
\tag{33}
$$

with the first 80 terms evaluated outward and the remainder summed using (20). The Haar scalar and one-body terms add at most $2R/(1-R^2)+2/(1-R)$. The resulting complete bound is

$$
\boxed{
|\partial_c\mathscr A(c;\rho)|\le L_c<184774.662254144
}
\tag{34}
$$

for every shape and every point in the control rectangle. Its components are approximately $29.4740$ from Haar transport, $178849.4340$ from retained vector factors, $0.008485$ from their complete tail, and $5895.7458$ from the complete remaining source.

The actual phase profile gives, outward on $|r-9/10|\le10^{-7}$,

$$
|c'(r)|\le1.113730192570252,
\qquad
L_c|c(r)-c_0|\le0.020578912017442<\frac1{40}.
\tag{35}
$$

The whole center segment lies in the control rectangle. Integrating (34) along it, then integrating the positive original shape insertion, yields the actual finite-rank comparison

$$
\mathcal J_N(c(r))\le
e^{N^2L_c|c(r)-c_0|}\mathcal J_N(c_0).
\tag{36}
$$

Combining (26) and (35) gives the complete band rate upper bound

$$
-0.12502005115811307+0.020578912017441213
<-0.1044411391406718<-\frac1{10}.
\tag{37}
$$

The bounded physical normalization, $|1-c^2|^{-2}$, center Jacobian, radial interval length, and denominator in (27) are absorbed into $C$. This proves (1).

## Reproduction and scope

The final certificate uses the saved numerical vectors and slopes only as exact finite proposals. It runs without a numerical optimizer:

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-radial-extension-52.py
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-band-certificate-52.py
```

The circle certificate completed in about 217 seconds with one computation thread. Its JSON retains the entire accepted angular partition, every vertex upper bound, every cell upper bound, and the physical tail bounds. The complete support-function identities were checked against the retained physical coefficients during discovery; the final upper proof is the outward interval calculation itself.

No broader radius scan or higher moment order was needed. The known origin, earlier interior bands, and boundary annulus remain separate pieces of the center argument. The interval (1) is a new proved piece; a complete finite radial cover and the physical pressure conclusion remain unresolved.
