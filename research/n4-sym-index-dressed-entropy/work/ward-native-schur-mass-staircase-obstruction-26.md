# Character contraction and staircase Schur mass

Date: 2026-10-23. Character orthogonality improves the bath factor in the HHL creation bound: it replaces the dimension-weighted transformed Macdonald mass by its ordinary total Schur coefficient mass, with a common degree-independent constant at strict radii. That smaller mass still has positive quadratic rank pressure when the determinant-reduced bath degree is unrestricted. An explicit staircase calculation on the Schur line $h=u=x\in(0,1)$ proves the lower bound; coefficient positivity transfers it to every positive strict native radius pair, including the physical monomial image. Its degree dependence is essential: the example does not obstruct a thermally weighted contraction, nor does it lower-bound the signed physical source. The derivation awaits separate review.

## Character Cauchy–Schwarz estimate

Use the normalization of [the HHL creation bound](ward-native-hhl-vacuum-endpoint-bound.md):

$$
\mathcal H_\nu[X;h,u]
=J_\nu[X/(1-u);h,u]
=\sum_{\kappa\vdash n}K_{\kappa\nu}(h,u)s_\kappa[X],
\qquad n=|\nu|.
\tag{1}
$$

The coefficients $K_{\kappa\nu}$ are nonnegative polynomials by [Haiman's Macdonald positivity theorem](https://arxiv.org/abs/math/0010246). Write

$$
\mathcal K_\nu(H,U)=\sum_{\kappa\vdash n}K_{\kappa\nu}(H,U),
\qquad
P_\nu=\sum_{\rho\vdash n}d_{\nu\rho}p_\rho,
$$

and retain the bath factor from the earlier endpoint estimate,

$$
R_\nu(H,U)
=\sum_{\rho\vdash n}\|d_{\nu\rho}\|_{H,U}
\prod_{m\in\rho}(1+H^m).
\tag{2}
$$

Since $P_\nu=\mathcal H_\nu[X(1-u)]/c_\nu$, the Frobenius formula gives

$$
R_\nu
\le\|c_\nu^{-1}\|_{H,U}
\sum_\kappa K_{\kappa\nu}(H,U)
\sum_{\rho\vdash n}\frac{|\chi^\kappa(\rho)|}{z_\rho}
\prod_{m\in\rho}(1+H^m)(1+U^m).
\tag{3}
$$

Set $w_\rho=\prod_{m\in\rho}(1+H^m)(1+U^m)$. Character orthogonality is

$$
\sum_{\rho\vdash n}\frac{|\chi^\kappa(\rho)|^2}{z_\rho}=1.
$$

Cauchy–Schwarz therefore bounds the inner sum in (3) by

$$
\left(\sum_{\rho\vdash n}\frac{w_\rho^2}{z_\rho}\right)^{1/2}.
\tag{4}
$$

The cycle-index generating function is exact:

$$
\begin{aligned}
\sum_{n\ge0}z^n\sum_{\rho\vdash n}\frac{w_\rho^2}{z_\rho}
&=\exp\left(\sum_{m\ge1}
\frac{(1+H^m)^2(1+U^m)^2}{m}z^m\right)\\
&=\prod_{a,b=0}^2
(1-H^aU^bz)^{-\binom2a\binom2b}.
\end{aligned}
\tag{5}
$$

Only the factor $(a,b)=(0,0)$ has monomial weight one, and its multiplicity is one. Every other monomial has weight strictly below one. Consequently every degree-$n$ coefficient in (5) is bounded by the same finite constant

$$
C_*(H,U)=\prod_{\substack{0\le a,b\le2\\(a,b)\ne(0,0)}}
(1-H^aU^b)^{-\binom2a\binom2b}.
$$

For $\ell(\nu)\le N$, the row hook bound $\|c_\nu^{-1}\|_{H,U}\le(U;H)_\infty^{-N}$ now gives

$$
\boxed{
R_\nu(H,U)
\le \sqrt{C_*(H,U)}\,(U;H)_\infty^{-N}
\mathcal K_\nu(H,U).
}
\tag{6}
$$

Unlike the pointwise bound $|\chi^\kappa(\rho)|\le f^\kappa$, this estimate does not replace $\mathcal K_\nu$ by $\sum_\kappa f^\kappa K_{\kappa\nu}=n!E_\nu$.

For completeness, inserting (6) into the earlier complete creation argument yields

$$
\boxed{
\sum_{\substack{\lambda\vdash n+r\\\ell(\lambda)\le N}}
\|(M_N^r)_{\lambda\nu}\|_{H,U}
\le \sqrt{C_*(H,U)}\,C(H,U)^{2N}\mathcal K_\nu(H,U)
\left(\frac N{1-H}\right)^n
\left(\frac{N(1+H)}{1-H}\right)^r,
}
\tag{7}
$$

where $C(H,U)^2=((U;H)_\infty(H;H)_\infty)^{-1}$. One degree-dependent factor $[N/(1-H)]^n$ remains from summing the straight endpoint mass. Thus (6) improves the bath estimate, but does not on its own make the unrestricted thermal sum converge at its original radius.

## Schur line and separated row strip

Fix $0<x<1$ and set $h=u=x$. The native scalar product then equals the Hall scalar product, so the monic Macdonald basis is the Schur basis. Consequently

$$
\mathcal H_\nu[X;x,x]
=c_\nu(x,x)s_\nu[X/(1-x)],
\qquad
c_\nu(x,x)=\prod_{s\in\nu}(1-x^{a(s)+l(s)+1})>0.
\tag{8}
$$

The alphabet $X/(1-x)=X+xX+x^2X+\cdots$ is a sum of positive scalar multiples of $X$. The Littlewood–Richardson expansion therefore implies coefficientwise Schur domination at the fixed real value $x$:

$$
s_\nu[X/(1-x)]\ \ge_{\mathrm{Schur}}\ s_\nu[X+xX].
\tag{9}
$$

Let

$$
\nu=M\delta_N,
\qquad
\delta_N=(N-1,N-2,\ldots,1,0),
\qquad L=N-1,
\qquad R=\lfloor M/3\rfloor.
\tag{10}
$$

Choose vectors $t,s\in\{0,1,\ldots,R\}^L$ with $|t|=|s|$, and pad them with zero in row $N$. Define

$$
\alpha=\nu-t,
\qquad
\kappa=\alpha+s.
\tag{11}
$$

Both are partitions. For example, the adjacent gap in $\kappa$ is at least $M-2R>0$. The row strips of $\nu/\alpha$ occupy pairwise disjoint column intervals, as do those of $\kappa/\alpha$: every row strip has length at most $R$, while consecutive reference row ends are separated by $M$. There is no column condition linking distinct strips. Hence their skew Schur functions factor as

$$
s_{\nu/\alpha}=\prod_{i=1}^Lh_{t_i}=:h_t,
\qquad
s_{\kappa/\alpha}=\prod_{i=1}^Lh_{s_i}=:h_s.
\tag{12}
$$

The coefficient of $s_\kappa$ in the two-alphabet specialization is

$$
[s_\kappa]s_\nu[X+xX]
=\sum_{\alpha,\beta}
x^{|\beta|}c_{\alpha\beta}^{\nu}c_{\alpha\beta}^{\kappa}.
\tag{13}
$$

For the selected $\alpha$ in (11), its contribution to (13) is

$$
x^{|t|}\sum_\beta
c_{\alpha\beta}^{\nu}c_{\alpha\beta}^{\kappa}
=x^{|t|}\langle h_t,h_s\rangle_{\mathrm{Hall}}.
\tag{14}
$$

There is no overcount in summing these contributions: the pair $(\alpha,\kappa)$ uniquely determines $(t,s)$. Distinct pairs may contribute to the same final $\kappa$, and (13) explicitly adds those nonnegative terms.

## Matrix enumeration and quadratic pressure

The Hall inner product $\langle h_t,h_s\rangle$ counts nonnegative integer $L\times L$ matrices with row sums $t$ and column sums $s$. This follows directly by taking the coefficient of $a^tb^s$ in the Cauchy identity

$$
\left\langle\prod_i\operatorname{Exp}[a_iX],
\prod_j\operatorname{Exp}[b_jX]\right\rangle
=\prod_{i,j=1}^L\frac1{1-a_ib_j}.
\tag{15}
$$

Summing (14) over $t,s$ therefore gives the lower bound

$$
\mathcal K_{M\delta_N}(x,x)
\ge c_{M\delta_N}(x,x)
\sum_{\substack{A\in\mathbb Z_{\ge0}^{L\times L}\\
\text{each row and column sum}\le R}}
x^{\sum_{i,j}A_{ij}}.
\tag{16}
$$

At fixed $N$, the positive matrix sum increases to

$$
\sum_{A\in\mathbb Z_{\ge0}^{L\times L}}
x^{\sum_{i,j}A_{ij}}
=(1-x)^{-L^2}
\qquad(M\longrightarrow\infty).
\tag{17}
$$

The hook factor has a separate rank-linear limit:

$$
\lim_{M\to\infty}c_{M\delta_N}(x,x)=(x;x)_\infty^L.
\tag{18}
$$

For each nonzero row, every fixed arm length eventually lies in its last $M$ cells, where the leg is zero. These factors converge to one copy of $(x;x)_\infty$. The total logarithmic contribution of factors with arm at least $M$ is bounded by a fixed-$N$ multiple of $\sum_{a\ge M}x^{a+1}$, and tends to zero. This proves (18).

Combining (16)–(18) proves

$$
\boxed{
\liminf_{M\to\infty}\mathcal K_{M\delta_N}(x,x)
\ge (x;x)_\infty^{N-1}(1-x)^{-(N-1)^2}.
}
\tag{19}
$$

In particular,

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\left(\sup_{M\ge1}\mathcal K_{M\delta_N}(x,x)\right)
\ge-\log(1-x)>0.
}
\tag{20}
$$

No common prefactor of logarithm $o(N^2)$ can therefore bound the total Schur mass uniformly over all determinant-reduced bath shapes. The smaller mass obtained by character Cauchy–Schwarz still has this obstruction; it is not solely an artifact of the symmetric-group dimension factor.

The restriction to the Schur line is unnecessary for this positive mass conclusion. For any $0<H,U<1$, put $x=\min(H,U)$. Macdonald coefficient positivity gives $\mathcal K_\nu(H,U)\ge\mathcal K_\nu(x,x)$ term by term. Consequently (20) implies

$$
\liminf_{N\to\infty}\frac1{N^2}
\log\left(\sup_{M\ge1}\mathcal K_{M\delta_N}(H,U)\right)
\ge-\log(1-\min(H,U))>0.
\tag{20a}
$$

In particular, take positive original fugacities $q=Q$, $u=U$, $w=W$ with $0<Q,U,W<1$, and native $h=quw=H=QUW$. Then $H<QU<U$, so $x=H$ in (20a). This realizes the mass obstruction inside the strict physical monomial image; it does not require the equal-modulus Schur line itself to lie in that image.

The capacity cutoff in (16) should not be discarded when the bath degree matters. Write its matrix sum as $S_{L,R}(x)$. Ignoring the column cutoff but retaining every row cutoff gives

$$
S_{L,R}(x)
\le\left(\sum_{j=0}^R\binom{L+j-1}{j}x^j\right)^L
\le\left((R+1)\binom{L+R}{R}\right)^L.
\tag{21}
$$

For fixed $R$, its logarithm is only $O_R(L\log(L+1))$. A concrete sequence attaining the quadratic rate in (17) takes $R=\lceil a_xL\rceil$, where

$$
a_x>\frac{2\log(1+\sqrt x)}{-\log x},
\qquad M=3R.
$$

Indeed, after normalizing the unrestricted matrix sum by $(1-x)^{-L^2}$, the entries are independent geometric variables with $\mathbb P(A_{ij}=k)=(1-x)x^k$. Markov's inequality applied to $x^{-A_{ij}/2}$ gives

$$
\mathbb P\{\text{a specified row sum}>R\}
\le(1+\sqrt x)^Lx^{R/2},
$$

and the same estimate holds for a column. A union bound over $2L$ rows and columns tends to zero. Thus $S_{L,R}(x)=(1-o(1))(1-x)^{-L^2}$ on this sequence. Also $c_{M\delta_N}(x,x)\ge(x;x)_\infty^L$ for every $M$, by bounding each hook factor from below using its arm alone. This supplies a simultaneous-rank witness for (20) with $M=O_x(N)$ and reduced degree $O_x(N^3)$. It is not a lower bound at degree $O(N^2)$.

## Thermal limitation

The staircase in (10) already has last part zero, so determinant translation does not remove its degree:

$$
|\nu|-N\nu_N=M\frac{N(N-1)}2.
\tag{22}
$$

The limit in (19) first sends this degree to infinity at fixed rank. For the actual thermal radius $Q<1$, the factor $Q^{M N(N-1)/2}$ tends to zero in that same limit. Thus (19)–(20) do not give a positive-pressure lower bound on the thermally weighted mass, and leave open a bound that retains the bath degree and its original weight.

The example lies on a particularly benign line for the actual source. At $h=u=x$, the finite Macdonald Gram is the finite Schur Gram, $D_{N,\lambda}=1$, and $W_N=(x;x)_\infty^{-1}$. Multiplication by $p_1$ on the finite Schur Hilbert space has norm at most $N$, because its unitary-group realization multiplies by $\operatorname{Tr}U$. For real $0<q<1$, the actual paired thermal trace therefore satisfies

$$
0\le\mathcal S_{N,r}(q,x,x)
\le\frac{N^{2r}}{(x;x)_\infty(q;q)_N}.
\tag{23}
$$

Equation (23) makes the scope of the obstruction explicit: a transformed-basis positive mass may have quadratic rank growth even where the evaluated signed source is already controlled. The remaining task is to contract that mass with the endpoint and the thermal weight before taking a norm; neither (6) nor (19) carries out that contraction. No general subexponential-in-area upper bound on $\mathcal K_\nu$, or thermally weighted upper bound for the complete staircase mass, is asserted here.
