# Normalized full-bath positivity conjecture

Date: 2026-10-23. The complete native $p_1$ packet has a natural normalization whose joint coefficient positivity would imply an all-rank, all-source-degree bound with a polynomial parameter-gap cost. This positivity is proved on the two thermal faces and the rational face, and exact finite-box computations below find no counterexample in the specified generic boxes. Generic positivity remains open. A negative coefficient in a complete fixed-bath endpoint sum rules out proving it bath by bath. The conditional implication, exact computation, and distinction between these claims are recorded separately below; new deductions await independent review.

## Packet and conjecture

Use the full packet and normalization from [the complete Cauchy contraction](ward-native-accretive-thermal-packet.md#complete-cauchy-contraction):

$$
\begin{aligned}
\mathcal S_{N,r}(q,h,u)
&=\frac1{(h;h)_\infty}\int_{U(N)}
X_1^r\exp\!\left(\sum_{m\ge1}\frac{f_m}{m}X_m\right)dU,\\
X_m&=p_m(U)p_m(U^{-1}),\\
f_m&=1-\frac{(1-q^m)(1-u^m)}{1-h^m}.
\end{aligned}
\tag{1}
$$

Haar measure has total mass one. There is no factorial attached to $X_1^r$. In the finite Macdonald presentation with parameters $(h,u)$, this is equivalently

$$
\mathcal S_{N,r}
=W_N\sum_{\ell(\nu)\le N}q^{|\nu|}D_{N,\nu}
(A_N^rM_N^r)_{\nu\nu},
\tag{2}
$$

where $M_N$ multiplies by $p_1$, $A_N$ is its finite bilinear adjoint, and

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
D_{N,\nu}=\prod_{i=1}^N
\frac{(u^{N-i+1};h)_{\nu_i}}
{(hu^{N-i};h)_{\nu_i}}.
\tag{3}
$$

The proposed full-bath positivity statement is

$$
\boxed{\quad
\mathcal F_{N,r}(q,h,u)
:=\frac{\mathcal S_{N,r}(q,h,u)}{(1-h)^{2r}}
\in\mathbb R_{\ge0}[[q,h,u]]
\quad(N\ge1,\ r\ge0).
\quad}
\tag{C}
$$

This is a conjecture for generic nonzero $q,h,u$. The complete sum over bath partitions of a given thermal degree is inside (C).

Several special cases are already rigorous. At $u=0$, [the finite Whittaker Pieri argument](ward-native-whittaker-thermal-axis-30.md) proves (C) for every $N,r$; the $q=0$ face follows by the exact $q\leftrightarrow u$ symmetry of (1). At $h=0$, [the rational Schur contraction](ward-native-rational-schur-contraction-30.md) proves positivity for the stronger class of Schur-positive paired sources. For $r=0$, the complete boundary product below proves positivity termwise in the bath. At rank one, $X_1^r=1$ and the $q$-binomial theorem gives

$$
\mathcal S_{1,r}
=\frac{(qu;h)_\infty}{(q;h)_\infty(u;h)_\infty}
=\sum_{n\ge0}\frac{u^n}{(h;h)_n(qh^n;h)_\infty},
\tag{4}
$$

which is already coefficientwise nonnegative before the normalization in (C).

## Conditional estimate

For strict radii $0<Q,H,U<1$, write

$$
\|F\|_{Q,H,U}
=\sum_{a,b,c\ge0}|[q^ah^bu^c]F|Q^aH^bU^c,
\qquad
L(H)=\frac{1+H}{1-H},
$$

and set

$$
\mathcal A(Q,H,U)
=\frac1{(Q;Q)_\infty(H;H)_\infty(U;U)_\infty}.
\tag{5}
$$

The complete boundary-product bound is

$$
\|W_ND_{N,\nu}\|_{H,U}
=W_N(H,U)D_{N,\nu}(H,U)
\le\frac1{(H;H)_\infty(U;U)_\infty}.
\tag{6}
$$

For completeness, padding $\nu$ by zeros to length $N$ gives its exact positive product:

$$
W_ND_{N,\nu}
=\frac1{(h;h)_{\nu_N}}
\prod_{d=1}^{N-1}\prod_{a=\nu_{N-d+1}}^{\nu_{N-d}}
\frac1{1-h^au^d}
\prod_{a=\nu_1}^{\infty}\frac1{1-h^au^N}.
\tag{7}
$$

The finite intervals in (7) are inclusive. Separate their lower-end factors, and also the first factor of the infinite interval. These separated factors have the distinct exponents $u^1,\ldots,u^N$ and are bounded by $(U;U)_N^{-1}$. The remaining factors, together with $(h;h)_{\nu_N}^{-1}$, cover each positive exponent of $h$ exactly once and are bounded by $(H;H)_\infty^{-1}$. This proves (6), including the empty partition, and agrees with [the earlier boundary-product estimate](ward-hall-bath-boundary-product.md#boundary-product).

Consequently the complete vacuum obeys

$$
0\le\mathcal S_{N,0}(Q,H,U)
\le\frac{\sum_{\ell(\nu)\le N}Q^{|\nu|}}
{(H;H)_\infty(U;U)_\infty}
\le\mathcal A(Q,H,U).
\tag{8}
$$

At the positive real point, the finite Macdonald pairing is a positive Hilbert pairing and multiplication by $p_1$ has norm at most $N$, since $|p_1(U)|\le N$ on the unitary torus. Thus

$$
0\le(A_N^rM_N^r)_{\nu\nu}(H,U)\le N^{2r},
\qquad
\mathcal S_{N,r}(Q,H,U)
\le N^{2r}\mathcal S_{N,0}(Q,H,U).
\tag{9}
$$

If (C) holds, the holomorphy supplied by (1) throughout the strict polydisk allows evaluation of its positive Taylor series at $(Q,H,U)$, giving

$$
\begin{aligned}
\|\mathcal S_{N,r}\|_{Q,H,U}
&\le(1+H)^{2r}\|\mathcal F_{N,r}\|_{Q,H,U}\\
&=\left(\frac{1+H}{1-H}\right)^{2r}
\mathcal S_{N,r}(Q,H,U)\\
&\le\boxed{\mathcal A(Q,H,U)\,[N^2L(H)^2]^r}.
\end{aligned}
\tag{10}
$$

Only the middle equality in (10) uses the unproved generic positivity. The prefactor is independent of $N,r$. If $H=e^{-c/\theta}$, then $L(H)=2\theta/c+O(\theta^{-1})$, so the source cost in this conditional bound is polynomial in the native parameter scale. Equation (10) is not asserted unconditionally away from the proved faces.

## Exact finite-box evidence

The reproducible [integer-arithmetic script](ward_native_normalized_packet_probe_30.py) expands the full Haar product in (1), with scalar normalization $(h;h)_\infty^{-1}$ and Weyl division by $N!$ retained. For each ordered pair of torus variables, its product is

$$
\prod_{k\ge0}
\frac{1-quh^kz_i/z_j}{(1-qh^kz_i/z_j)(1-uh^kz_i/z_j)}
\prod_{k\ge1}(1-h^kz_i/z_j).
\tag{11}
$$

All exponents of $q,u,h$ in every factor are nonnegative. Discarding a monomial above one of the three degree bounds therefore cannot affect a retained coefficient. The source $p_1^rp_{-1}^r$ and the full Weyl density are Laurent polynomials; their constant term is divided by $N!$, with exact divisibility checked. A final binomial convolution implements $(1-h)^{-2r}$. There are no floating-point operations and no cutoff on the bath independent of the specified thermal degree.

The [compact result file](ward-native-normalized-packet-probe-30.json) records coefficient counts, minima, maxima, negative coefficients if any, and a SHA-256 digest of each complete checked list. The focused batch is:

| Rank | Source degree $r$ | Checked coefficient set | Count per source | Negative coefficient count |
| --- | --- | --- | --- | --- |
| $2$ | $1,2,3,4$ | $0\le\deg_q,\deg_u\le8$, $0\le\deg_h\le10$ | $891$ | $0$ |
| $3$ | $3,4$ | $\deg_q=6$, $0\le\deg_u,\deg_h\le6$ | $49$ | $0$ |

The rank-three slice includes bath partitions with a nonempty determinant layer. Its minimum coefficient is $337$ for $r=3$ and $1970$ for $r=4$. These are finite exact computations supporting (C); they do not prove a statement for unbounded rank, source degree, or fugacity degree.

To reproduce the saved batch from the repository root:

```sh
uv run research/n4-sym-index-dressed-entropy/work/ward_native_normalized_packet_probe_30.py --output research/n4-sym-index-dressed-entropy/work/ward-native-normalized-packet-probe-30.json
```

## Fixed-bath obstruction

Take $N=2$, $r=1$, and the bath partition $\nu=(4,2)$. Formula (7) becomes

$$
W_2D_{2,(4,2)}
=\frac1{(h;h)_2
\prod_{a=2}^{4}(1-h^au)
\prod_{a=4}^{\infty}(1-h^au^2)}.
\tag{12}
$$

The exact complete diagonal endpoint sum is

$$
(A_2M_2)_{(4,2),(4,2)}=F_3+F_2,
\qquad
F_d=\frac{(1-h^d)(1-h^{d-1}u^2)}
{(1-h^du)(1-h^{d-1}u)}.
\tag{13}
$$

Equations (12)–(13) give

$$
\frac{W_2D_{2,(4,2)}(F_3+F_2)}{(1-h)^2}
=2+6h+hu-hu^2+O(h^2),
\qquad
[hu^2]\frac{W_2D_{2,(4,2)}(F_3+F_2)}{(1-h)^2}=-1.
\tag{14}
$$

The script checks (14) using the same exact truncated multiplication. Thus summing all endpoints at a fixed bath does not produce normalized positivity. The term belongs to thermal degree $q^6$, where other bath partitions can cancel it; the first row of the table includes this complete degree and remains nonnegative. A proof of (C), if true, must retain this further bath cancellation. The calculation does not refute the full-bath conjecture and does not establish the generic source bound or the original entropy claim.
