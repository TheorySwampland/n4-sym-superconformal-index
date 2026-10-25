# Quadratic onset and finite nome layer of the marked coefficient

Date: 2026-10-25. Batch 39. The exploration entry was reread in full. On the actual one-nome curve, the marked coefficient has an exact quadratic onset in its order: its first nome power is $p^{r^2+17Nr}$. The leading scalar is positive up to an explicit phase and sign, and grows only polynomially in $r$ at fixed gauge rank. More generally, every fixed surplus above this quadratic onset has polynomial coefficient growth. Consequently each finite collection of nome-surplus layers defines an entire function of the Fredholm mark. The estimate is not uniform in the surplus, so it does not prove a positive mark radius at the physical nome. These deductions await separate review.

## One-nome variable

Write $\omega=e^{2\pi i/3}$. The complete physical point of [the Gaussian contour](one-nome-gaussian-contour-35.md) lies on

$$
x=\omega^2p^{17},\qquad q=p^{50},\qquad |p|<1.
\tag{1}
$$

Indeed, for the prescribed $p=e^{-\theta/17-5\pi i/102}$, equation (1) gives $x=ie^{-\theta}$. Here $p$ is allowed to vary in the unit disk; the physical point is recovered at $\theta=13/10$. Retain every source mode:

$$
f_k=1-\frac{(1-x^k)^3}{(1-p^k)(1-q^k)},\qquad
\gamma_k=-p^k+\delta_k,
$$

$$
\delta_k=(1-p^k)
\left[\frac{1-p^{50k}}{(1-\omega^{2k}p^{17k})^3}-1\right]
=3\omega^{2k}p^{17k}+O(p^{18k}).
\tag{2}
$$

The $O$ statement is a convergent Taylor statement at $p=0$ for each mode. In particular, after its displayed leading term is removed, mode $k$ costs at least $k$ additional nome degrees.

Let $G_N^{(m)}$ be the complete original Fredholm sector, with $G_N^{(0)}=1$, and let $a_{N,r}$ be the averaged Taylor coefficient at the physical mark from [batch 37](marked-gaussian-hook-coefficient-37.md). Both are holomorphic in $p$ on $|p|<1$ at each fixed rank and order. For $a_{N,r}$ this follows from the complete fixed-hook character formula, uniformly on strict nome disks. The sector contour below gives the corresponding assertion for $G_N^{(m)}$. No common Gaussian contour over this whole complex disk is asserted or needed.

## Signed sector onset

The exact pure-vector subtraction from [batch 35](global-fredholm-pure-vector-subtraction-35.md) gives

$$
G_N^{(m)}
=p^{m^2}\rho^{mN}
\int_{U(m)^2}\det(VU^{-1})^N
W_{m,p}(U)W_{m,p}(V)
\prod_{i,j}L_\rho(v_j/u_i)E_\delta(U,V;\rho)\,dU\,dV,
\tag{3}
$$

where

$$
W_{m,p}(U)=\exp\sum_{k\ge1}\frac{p^k}{k}|\operatorname{Tr}U^k|^2,
\qquad
L_\rho(y)=\frac{(1-\rho y/p)(1-p\rho y)}{(1-\rho y)^2},
$$

$$
E_\delta=
\exp\left[-\sum_{k\ge1}\frac{\delta_k}{k}
\left(|U_k|^2+|V_k|^2-\rho^{-k}U_k\overline V_k
-\rho^kV_k\overline U_k\right)\right].
\tag{4}
$$

Here $U_k=\operatorname{Tr}U^k$, and Haar measure has mass one. To expand at $p=0$, keep any fixed $0<\rho<1$ and take $|p|$ sufficiently small. The factor $\prod(1-\rho v_j/(pu_i))$ is a polynomial in $p^{-1}$ of degree at most $m^2$; it is not expanded as an infinite logarithmic series in $p^{-1}$. Every other factor has a convergent Taylor expansion. The prefactor $p^{m^2}$ cancels all its possible poles. This is also the analytic continuation of (3) from the annulus used in its original derivation.

Under the central rotation $V\mapsto e^{i\varphi}V$, the insertion has charge $mN$. A term using $j$ factors of $-\rho v_j/(pu_i)$ has charge $j$ and nome degree $-j$. Let $K\ge j$ be the total positive charge from all the $L_\rho$ factors, let $B$ be the positive charge from $E_\delta$, and let $A$ be its negative charge. Nonzero Haar projection requires

$$
A=mN+K+B.
\tag{5}
$$

Every unit of either sign of charge from $E_\delta$ costs at least $17$ nome degrees by (2). Its charge-zero terms have nonnegative nome degree, and the $W$ factors do as well. Thus the total nome degree of a surviving term is at least

$$
m^2-j+17(A+B)
=m^2+17mN+17K-j+34B
\ge m^2+17mN.
\tag{6}
$$

Equality forces $K=B=j=0$, the constant terms of the $W$ factors and the charge-zero factors, and only the leading term in (2) in the negative-charge exponential. Put

$$
b_m=m^2+17Nm,\qquad R=(N^m).
$$

The equality contribution in (6), after its central charge and the factors of $\rho$ are removed, is the degree-$mN$ part of the three-copy Cauchy kernel. Schur orthogonality gives

$$
\boxed{
G_N^{(m)}(p)=\omega^{2mN}A_{m,N}p^{b_m}+O(p^{b_m+1}),
}
\tag{7}
$$

$$
\begin{aligned}
A_{m,N}
&=\int_{U(m)}\det(U)^{-N}s_{(N^m)}[3U]\,dU\\
&=\sum_{\alpha,\beta,\gamma}
\bigl(c^{(N^m)}_{\alpha\beta\gamma}\bigr)^2
=\sum_{\mu\vdash mN}\frac{\chi^{(N^m)}(\mu)^2}{z_\mu}\,3^{\ell(\mu)}.
\end{aligned}
\tag{8}
$$

Here $3U$ means three copies of the eigenvalue alphabet, and $c^R_{\alpha\beta\gamma}$ is an iterated Littlewood–Richardson coefficient. Formula (8) follows by expanding the product of three ordinary Cauchy kernels and integrating each species. It is a positive integer, at least $3$ when $m,N\ge1$, because the three placements of $R$ with two empty partitions contribute. In particular the onset in (7) is exact, rather than only a lower bound.

## Marked onset and polynomial leading scalar

For every finite nome degree $D$, the change of mark $z=1-u$ is the finite identity

$$
\boxed{
T_Da_{N,r}(p)
=(-1)^r\sum_{\substack{m\ge r\\b_m\le D}}
\binom mr\,T_DG_N^{(m)}(p).
}
\tag{9}
$$

This follows first in a small-source disk from the Fredholm expansion and then coefficientwise from (6). The sum is finite because $b_m\to\infty$. Equivalently, it follows by specializing the locally finite physical-source identity of [batch 38](marked-supergroup-contour-38.md) and retaining the stronger nome order. No infinite binomial transform at a fixed nonzero nome is used.

Since $b_{r+1}-b_r=2r+17N+1>0$, equations (7)–(9) imply

$$
\boxed{
a_{N,r}(p)=(-1)^r\omega^{2rN}A_{r,N}
p^{r^2+17Nr}+O(p^{r^2+17Nr+1})\qquad(r\ge1).
}
\tag{10}
$$

The squared-character expression in (8) is invariant under transposition, so $A_{r,N}=A_{N,r}$. Evaluate the transposed expression in $U(N)$; its rectangle is now $(r^N)$ and equals $\det(U)^r$. The character dimension bound on the compact unitary group gives

$$
\boxed{
3\le A_{r,N}\le s_{(r^N)}(1^{3N})
=\prod_{i=1}^N\prod_{j=N+1}^{3N}\frac{r+j-i}{j-i}
=O_N(r^{2N^2}).
}
\tag{11}
$$

For $N=1$, this is an equality: $A_{r,1}=\binom{r+2}{2}$. The first marked coefficient provides a normalization check independent of the rectangular argument. The exact rank-one ratio has first activity coefficient $ph_1/(1-p)$, so the first marked coefficient has its negative; on (1) this starts at $-3\omega^2p^{18}$, as (10) requires.

Character orthogonality in the last expression of (8) also gives the rank-uniform bound $A_{r,N}\le3^{rN}$. Hence the modulus of the leading term is at most

$$
|p|^{r^2}\bigl(3|p|^{17}\bigr)^{rN}.
\tag{11a}
$$

At the physical point, $3|p|^{17}=3e^{-13/10}<1$. Thus this leading collection is exponentially small in $N$, uniformly after summation over all marked orders on any fixed compact mark set. For example, put $s=|p|$, $Q=3e^{-13/10}$ and $U=\sup|u|$. Once $UsQ^N<1$, its absolute sum for $r\ge1$ is at most $UsQ^N/(1-UsQ^N)$, using $r^2\ge r$. This estimate concerns the leading nome term at each order only.

The complete collection of those leading terms, summed over $r$, is entire in $u$ at every fixed $|p|<1$, even when $3|p|^{17}\ge1$. Its quadratic nome factor dominates the polynomial bound (11) and every fixed exponential factor $|u|^r$.

## Every fixed nome surplus

The preceding conclusion extends beyond the first coefficient. Define

$$
g_{N,r,K}=[p^{b_r+K}]G_N^{(r)}(p),\qquad
c_{N,r,K}=[p^{b_r+K}]a_{N,r}(p),\qquad K\ge0.
$$

For every fixed $N\ge1$ and $K\ge0$, there are constants $C_{N,K}<\infty$ and $B_{N,K}<\infty$ such that

$$
\boxed{
|g_{N,r,K}|+|c_{N,r,K}|
\le C_{N,K}(1+r)^{B_{N,K}}\qquad(r\ge1).
}
\tag{12}
$$

For example, the argument below permits the deliberately coarse exponent $B_{N,K}=10(N+4K+1)^2$. The important quantifier is that $K$ is fixed. No useful uniform estimate on $C_{N,K}$ or on its growth with $K$ is asserted.

To prove (12), factor the leading negative-charge kernel from (4):

$$
\mathscr C_3(t;U,V)
=\exp\sum_{k\ge1}\frac{3t^k}{k}U_k\overline V_k,
\qquad t=\omega^2p^{17}/\rho.
\tag{13}
$$

After charge balance is used, every nonconstant choice outside (13) costs positive surplus:

* A $W$ term of mode $k$ costs $k$.
* A correction to the leading negative-charge term of mode $k$ costs at least $k$, by (2).
* A positive-charge $L_\rho$ term of charge $k$ costs at least $16k$, including its worst possible $p^{-k}$ factor and the compensating charge from (13).
* A charge-zero residual term costs at least $17k$, and a positive-charge residual term costs at least $34k$ after compensation.

Thus for surplus at most $K$ only finitely many mode choices and multiplicities occur, independently of $r$. After scalar coefficients and phases are removed, they are Laurent power-sum words of total degree at most $4K$ in the two unitary species, multiplying a homogeneous component of (13) of degree $rN+t_0$ with $|t_0|\le4K$. The generous constant $4$ allows charge compensation and both species simultaneously. Expanding the finite polynomial numerator of $L_\rho$ to the allowed bounded charge gives the same finite collection of trace words; its power-sum expressions have coefficients independent of $r$.

Insert these words by the Murnaghan–Nakayama rule around the rectangle $(N^r)$ in each Haar integral. Each word makes at most $4K$ additions or removals in total weighted size. Consequently the only Schur labels $\alpha,\beta$ left in (13) have width at most $N+4K$, length at most $r$, and bounded box distance from the rectangle. There are at most a constant times $(r+4K+1)^{4K}$ signed transitions, including multiplicity. The same statement for intermediate Laurent signatures follows by a common determinant shift before the rule is applied.

The remaining Cauchy coefficient is

$$
M_{\alpha\beta}^{(3)}
=\sum_{\mu\vdash|\alpha|}
\frac{\chi^\alpha(\mu)\chi^\beta(\mu)}{z_\mu}3^{\ell(\mu)},
\qquad |\alpha|=|\beta|.
\tag{14}
$$

Transpose both labels. The signs of the conjugate characters cancel. With $d_0=N+4K+1$, both transposes have at most $d_0$ rows and largest part at most $r$. Therefore the ordinary finite-variable Schur pairing gives

$$
|M_{\alpha\beta}^{(3)}|
\le s_{\alpha'}(1^{d_0})s_{\beta'}(1^{3d_0})
\le(r+3d_0)^{5d_0^2}.
\tag{15}
$$

The last inequality is the Weyl dimension product, with every numerator bounded by $r+3d_0$ and every denominator at least one. Combining the finite scalar expansion, the transition count, and (15) proves the polynomial bound for $g_{N,r,K}$.

For $K<2r+17N+1$, equation (9) contains only $m=r$ at degree $b_r+K$. Hence

$$
c_{N,r,K}=(-1)^r g_{N,r,K}
\qquad\text{whenever }K<2r+17N+1.
\tag{16}
$$

For fixed $N,K$, the omitted values of $r$ form a finite set. Their finite coefficients can be absorbed into $C_{N,K}$. This proves (12) for the marked coefficient as well.

For any finite $K_0$, equation (12) now gives the entire mark function

$$
\boxed{
\sum_{r\ge1}u^r p^{r^2+17Nr}
\sum_{K=0}^{K_0}c_{N,r,K}p^K,
\qquad |p|<1.
}
\tag{17}
$$

Convergence is locally uniform in $u$ and on strict nome disks. This is an exact statement about finite nome-surplus layers, not a claim that truncating the surplus approximates the physical marked determinant uniformly in $r$.

## Remaining estimate

The quadratic factor in (10) and (17) is a signed cancellation already present inside each complete sector. It is stronger than the $s^{rN}$ locality at fixed nome, and the proof never takes the modulus of the complete circular supergroup density. It also shows that a physical failure of mark analyticity, if present, cannot be attributed to any fixed number of nome powers above the quadratic onset.

The full physical value requires summing $K$ without a cutoff. The constants and polynomial degrees in (12) grow with $K$, and nothing here allows the $K$ and $r$ sums to be interchanged at the physical $p$. In particular (17) does not prove that $\sum_r a_{N,r}(p)u^r$ has positive radius there. A uniform estimate when the surplus grows with $r$, or a direct signed resummation over that surplus, remains necessary. The separate [rank-transfer obstruction](marked-rank-transfer-obstruction-39.md) explains why ordinary gauge-rank indices alone do not supply this information through a universal scalar linear recurrence.
