# Rational thermal resummation of the complete p1 packet

Date: 2026-10-23. At native $h=0$, the full thermally contracted scalar $p_1$ packet has nonnegative Taylor coefficients in both remaining parameters. Its joint coefficient norm is bounded by $N^{2r}$ times a rank-independent partition product on every strict $(q,u)$ bidisk. This includes nonaccretive complex parameter points. The proof resums the forward and inverse heat factors of the rational fermionic cofactor into a complete Hall–Littlewood hopping trace with its finite Gram normalization and bath retained. It does not bound the full mixed Schur source matrix or the geometric deformation at $h\ne0$. The derivation awaits separate review.

## Complete scalar packet

Keep the actual native normalization

$$
\mathcal S_{N,r}(q,h,u)
=W_N\operatorname{Tr}\bigl(q^{\mathsf D}D_NA_N^rM_N^r\bigr),
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},
\tag{1}
$$

where $M_N$ is multiplication by $p_1$, and $A_N$ is its adjoint for the finite bilinear Macdonald Gram form. At $h=0$, the full bath contraction gives

$$
\mathcal S_{N,r}(q,0,u)
=\int_{U(N)}p_1(Z)^r p_1(Z^{-1})^r
\exp\left(\sum_{m\ge1}
\frac{q^m+u^m-(qu)^m}{m}|p_m(Z)|^2\right)dU.
\tag{2}
$$

The minus sign in the mixed activity is retained. For $0<Q,U<1$, let $\|\cdot\|_{Q,U}$ denote the joint Taylor coefficient norm in $q,u$. The result is

$$
\boxed{
[q^au^b]\mathcal S_{N,r}(q,0,u)\ge0,
\qquad
\|\mathcal S_{N,r}(q,0,u)\|_{Q,U}
\le\frac{N^{2r}}{(Q;Q)_\infty(U;U)_\infty},
\quad N\ge1,\quad r\ge0.
}
\tag{3}
$$

No enlargement of the parameter radii occurs in (3), and no factorial source loss occurs. This statement is for the complete scalar $p_1$ insertion, not for arbitrary independent Schur sources.

## Finite Hall hopping matrix

Pad every partition $\nu$ to $N$ rows, and write

$$
m_a(\nu)=\#\{i:\nu_i=a\},\qquad a\ge0,
\qquad \sum_{a\ge0}m_a=N.
\tag{4}
$$

The zero-part population $m_0=N-\ell(\nu)$ is included. Set $[k]_u=(1-u^k)/(1-u)=1+u+\cdots+u^{k-1}$ for $k\ge1$.

Adding a box to a row of length $a$ moves one particle from site $a$ to site $a+1$. The legal row is the first row in its equal-part block. The exact Hall–Littlewood Pieri coefficient is

$$
(M_N)_{\lambda\nu}=[m_{a+1}(\nu)+1]_u,
\qquad
\lambda=\nu+\text{one box in a row of length }a.
\tag{5}
$$

This follows directly from the [finite paired Pieri formula](ward-node-paired-pieri-amplification.md): at $h=0$ its row interaction is

$$
F(a,d)=
\begin{cases}
(1-u^{d+1})/(1-u^d),&a=1,\\
1,&a\ge2.
\end{cases}
\tag{6}
$$

Only the contiguous upper block whose length is one greater than the row being extended contributes. Its product telescopes to (5). This calculation applies equally to adding a new nonzero row from the zero block.

The finite Gram coefficient is especially simple on this axis. With $b_\nu$ the usual Hall–Littlewood inverse stable norm,

$$
\begin{aligned}
b_\nu(0,u)&=\prod_{a\ge1}(u;u)_{m_a},\\
D_{N,\nu}(0,u)&=\frac{(u;u)_N}{(u;u)_{m_0}},\\
g_{N,\nu}(0,u)=\frac{D_{N,\nu}}{b_\nu}
&=\frac{(u;u)_N}{\prod_{a\ge0}(u;u)_{m_a}}.
\end{aligned}
\tag{7}
$$

For the edge in (5), the ratio of the two Gram coefficients is

$$
\frac{g_{N,\lambda}}{g_{N,\nu}}
=\frac{1-u^{m_a(\nu)}}{1-u^{m_{a+1}(\nu)+1}}.
\tag{8}
$$

Using finite bilinear adjunction before taking any norm gives

$$
\boxed{
(A_N)_{\nu\lambda}
=(M_N)_{\lambda\nu}\frac{g_{N,\lambda}}{g_{N,\nu}}
=[m_a(\nu)]_u.
}
\tag{9}
$$

In the current occupation configuration, a reverse hop from site $a+1$ to site $a$ therefore has weight $[m_a+1]_u$. Equations (5) and (9) are polynomials with nonnegative coefficients. The finite zero-part factor in (7) is essential: it makes the reverse hop into site zero obey the same rule.

Thus the complete forward matrix and its complete finite adjoint can be realized as hopping of $N$ indistinguishable particles on sites $a\ge0$: a permitted hop receives the $u$-integer of the destination population after the hop. No choice of a single history has replaced either full matrix power.

## Positive thermal resummation

At $h=0$, $W_N=(u;u)_N^{-1}$, so the density and the finite scalar normalization combine exactly:

$$
W_ND_{N,\nu}=\frac1{(u;u)_{m_0(\nu)}}.
\tag{10}
$$

Consequently the original packet (1) is the full occupation trace

$$
\boxed{
\mathcal S_{N,r}(q,0,u)
=\sum_{\substack{m_a\ge0\\\sum_a m_a=N}}
\frac{q^{\sum_a a m_a}}{(u;u)_{m_0}}
\bigl(A_N^rM_N^r\bigr)_{m,m},
}
\tag{11}
$$

where both matrices use the exact destination-population rule above. Every coefficient in every factor of (11) is nonnegative. For any fixed $q$ degree there are finitely many bath partitions, and every matrix word has finite length. Hence (11) proves the coefficientwise assertion in (3) as a formal series. It also identifies the cancellation of the signed rational Haar weight (2) after the complete finite pairing and thermal trace have been retained.

For real $q=Q,u=U\in(0,1)$, the finite Hall–Littlewood pairing is a positive probability pairing on the unitary torus. Multiplication by $p_1$ has operator norm at most $N$, since $|\operatorname{Tr}U|\le N$. Its finite adjoint is the usual Hilbert adjoint at these real parameters. Therefore, in every orthogonal Hall–Littlewood state,

$$
0\le(A_N^rM_N^r)_{\nu\nu}
=\frac{\|p_1^rP_\nu\|_{N;0,U}^2}{\|P_\nu\|_{N;0,U}^2}
\le N^{2r}.
\tag{12}
$$

Combining (11), (12), and coefficient positivity yields

$$
\|\mathcal S_{N,r}\|_{Q,U}
=\mathcal S_{N,r}(Q,0,U)
\le N^{2r}\mathcal S_{N,0}(Q,0,U).
\tag{13}
$$

The vacuum trace is an explicit positive sum:

$$
\mathcal S_{N,0}(Q,0,U)
=\sum_{\ell=0}^N
\frac{Q^\ell}{(Q;Q)_\ell(U;U)_{N-\ell}}.
\tag{14}
$$

Here $Q^\ell/(Q;Q)_\ell$ is the generating function for partitions with exactly $\ell$ positive parts. Extending the sum and using the elementary $q$-binomial identity gives

$$
\mathcal S_{N,0}(Q,0,U)
\le\frac1{(U;U)_\infty}
\sum_{\ell\ge0}\frac{Q^\ell}{(Q;Q)_\ell}
=\frac1{(Q;Q)_\infty(U;U)_\infty}.
\tag{15}
$$

This proves (3) and absolute convergence of the full joint coefficient sum. The proof takes a positive-real Hilbert norm only after the actual Taylor coefficients have been proved nonnegative; it does not infer an independent complex majorant from real-radial positivity alone.

## Two-factor heat cofactor

The result is also an exact bounded test of the signed heat factorization in [the fermionic coherent source](ward-native-fermi-coherent-source-27.md). At $w=0$ one has $v=h=0$, $P=1$, and

$$
d_m=u^m(1-q^m),
\qquad
\mathsf H_{\mathbf d}=\mathsf T_u\mathsf T_{qu}^{-1},
\qquad
\mathsf T_t=\exp\left(\sum_{m\ge1}\frac{t^m}{m}
\partial_{x_m}\partial_{y_m}\right).
\tag{16}
$$

The balanced reference has the rational kernel

$$
K_a(z,z')
=\frac{1-aqz/z'}{(1-a)(1-qz/z')},
$$

with eigenvalue $(1-a)^{-1}$ at level zero, eigenvalue $q^n$ at positive level $n$, and zero eigenvalues at negative levels. Let $K_+e_n=q^ne_n$ for $n\ge1$ and $K_+e_n=0$ for $n\le0$, and let $\Pi_0$ project onto level zero. For $V(z)=\sum_m(x_mz^m+y_mz^{-m})$, define the entire rank-one cofactor

$$
\mathfrak C_0(\kappa;V)
=\left.\frac{\partial}{\partial t}
\det\bigl(1+\kappa M_{e^V}K_++tM_{e^V}\Pi_0\bigr)
\right|_{t=0}.
\tag{17}
$$

The exact full rational packet is

$$
\boxed{
\mathcal S_{N,r}(q,0,u)
=\frac{q^{-N(N-1)/2}}{1-q^N}
\left.\partial_{x_1}^{\,r}\partial_{y_1}^{\,r}
\mathsf T_u\mathsf T_{qu}^{-1}
[\kappa^{N-1}]\mathfrak C_0(\kappa;V)
\right|_{V=0}.
}
\tag{18}
$$

For $q=0$, (18) means its removable continuation after the rank coefficient is formed. The lowest selected positive levels supply the cancelling power $q^{N(N-1)/2}$. Equality of (18) and the complete positive trace (11) follows from the exact heat insertion and finite Hall pairing, so it resums both heat factors before coefficient majorization. The inverse factor in (18) has not been discarded or replaced by positive heat. Formula (3) is the resulting all-order scalar estimate for this cofactor contraction.

## Scope of the rational limit

The bound holds on every strict independent $(q,u)$ bidisk. In particular, it crosses the Gaussian accretivity restriction of the rational Haar integral: at $q=u=1/2+2i/3$, both fugacity moduli equal $5/6<1$, while $\operatorname{Re}[(1-q)(1-u)]=-7/36<0$. The theorem controls that point through the complete coefficient series, without bounding the modulus of its Haar integrand.

The scalar packet inserts the same power $p_1^r$ on both sides. General independent Schur sources, including their original plethystic factors, are not represented by the two nonnegative hopping matrices alone. The full mixed source matrix problem therefore remains open.

At $h\ne0$, the row interaction in the paired Pieri formula no longer reduces to the telescoping $u$-integer rule (6). Correspondingly, the geometric heat product contains all four factors at every level, rather than the two factors in (16). No coefficient positivity or qualifying source bound for that geometric deformation is established here. The exact rational resummation supplies the bounded signed test at $w=0$; continuing it toward the fixed-radius physical corner still requires control of the complete deformed contraction.
