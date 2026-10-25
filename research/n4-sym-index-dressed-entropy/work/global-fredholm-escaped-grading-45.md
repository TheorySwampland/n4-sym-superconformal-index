# Exact escaped-fermion grading of the complete physical jet

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The exploration entry was reread in full. This note identifies the precise reverse-degree cost of crossing the wall in the charged periodic Schur representation. The cost survives the actual self heat insertion and both complete source profiles. Consequently the entire $24N^2$ physical jet has a finite expansion in escaped-fermion counts, even though each count retains its full complex thermal bath.

This is an exact support statement with a sharp first block. It does not by itself bound the amplitudes at higher reverse excess or remove a new complete sector interval.

## Unrestricted prefix and its wall

Retain the [complete periodic Schur kernel](global-fredholm-charged-periodic-schur-43.md), after the Hall involution in both alphabets:

$$
\mathcal K_{m,N}(X,Y;p)
=\sum_{\substack{\mu\subseteq\nu\\\nu_1\le m}}
p^{|\mu|}s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y),
\qquad m,N\ge1.
\tag{1}
$$

Put $d=mN$. Extend (1) to every partition $\nu$, using the ordinary Bernstein straightening rule for the prefix $(m^N,\nu)$. Denote the extended kernel by $\mathcal U_{m,N}$ and its escaped part by

$$
\mathcal R_{m,N}=\mathcal U_{m,N}-\mathcal K_{m,N}.
\tag{2}
$$

For a fixed $\nu$, a prefix collision occurs precisely when some
$\nu_i-i$ lies in $\{m,m+1,\ldots,m+N-1\}$. Such a summand is zero. In every nonzero escaped summand there is a unique $k\ge1$ such that

$$
\nu_k\ge m+N+k,\qquad
\nu_{k+1}\le m+k.
\tag{3}
$$

Here $k$ counts the old fermions above the inserted block of $N$ fermions. The straightened partition and its sign are exactly

$$
\boxed{
\lambda=
(\nu_1-N,\ldots,\nu_k-N,(m+k)^N,\nu_{k+1},\nu_{k+2},\ldots),
\qquad
s_{(m^N,\nu)/\mu}=(-1)^{Nk}s_{\lambda/\mu}.
}
\tag{4}
$$

Indeed, the $k$ old fermions move through the entire new block, producing $Nk$ transpositions. Each corresponding row moves up $N$ positions and loses $N$ boxes; each new row moves down $k$ positions and gains $k$ boxes. The remaining old rows stay in their original positions. Conditions (3) give the required partition inequalities in (4).

Let $\mathcal R^{(k)}$ denote the sum of these $k$-escaped terms. Then

$$
\mathcal R=\sum_{k\ge1}\mathcal R^{(k)}.
\tag{5}
$$

The sign $(-1)^{Nk}$ is retained in each summand, as is the complex thermal weight $p^{|\mu|}$.

## Sharp reverse-degree cost

Both skew Schur functions in a nonzero term require
$\mu\subseteq\nu\cap\lambda$. The first $k$ rows of $\lambda$ are shorter than those of $\nu$ by exactly $N$. Every later row of $\lambda$ is at least as long as the corresponding row of $\nu$. Therefore

$$
|\nu|-|\nu\cap\lambda|=Nk.
\tag{6}
$$

The reverse degree is $j=|\nu|-|\mu|$, so

$$
\boxed{
\mathcal R^{(k)}_{d+j,j}=0\qquad(j<Nk).
}
\tag{7}
$$

This bound is sharp. At $j=Nk$, choose

$$
\nu=(m+N+k)^k,
\mu=(m+k)^k,
\lambda=(m+k)^{N+k}.
\tag{8}
$$

The resulting least-thermal-degree contribution is

$$
\boxed{
(-1)^{Nk}p^{k(m+k)}
s_{((m+k)^N)}(X)s_{(N^k)}(Y).
}
\tag{9}
$$

It is nonzero. In particular, the first escaped block starts at reverse degree $N$, independently of how large $m$ is.

The thermal exponent must be distinguished from the size of $\nu$. Conditions (3) imply

$$
|\nu|\ge k(m+N+k),
\qquad
\boxed{
|\mu|\ge\max\{0,k(m+N+k)-j\}.
}
\tag{10}
$$

The weight in (1) is $p^{|\mu|}$, not $p^{|\nu|}$. At the first block $j=Nk$, (10) gives the sharp thermal onset $p^{k(m+k)}$. At a larger reverse degree the thermal onset decreases; it cannot be replaced by the first-block exponent without a further argument.

The companion [escaped-block amplitude result](global-fredholm-escaped-block-amplitude-45.md) resums the entire thermal bath at $j=Nk$, beyond the single term (9). That amplitude theorem is separate from the support argument here.

## Full self insertion preserves the cost

The physical self factor is

$$
F_x(U)=W_{m,p}(U)
\exp\left[-\sum_{r\ge1}\frac{\delta_r(x)}r
|\operatorname{Tr}U^r|^2\right],
\qquad
\delta_r(x)=O(x^r).
\tag{11}
$$

It acts on the kernel by the exact heat operator

$$
\mathsf H_\delta(x)
=\exp\left[-\sum_{r\ge1}r\delta_r(x)
\partial_{p_r(X)}\partial_{p_r(Y)}\right].
\tag{12}
$$

Write the output of $\mathsf H_\delta\mathcal R^{(k)}$ in output reverse degree $j$ and physical degree $\ell$. A differential monomial of weighted order $b$ lowers both alphabet degrees by $b$ and has physical degree at least $b$. Its input reverse degree is $j+b$. By (7), $j+b\ge Nk$, while $b\le\ell$. Hence

$$
\boxed{
[x^\ell]\bigl(\mathsf H_\delta(x)\mathcal R^{(k)}\bigr)_{d+j,j}
=0\qquad(j+\ell<Nk).
}
\tag{13}
$$

This is a statement about the actual complete self multiplier. No mode is deleted and no modulus is taken in deriving it.

Now insert the kernel into the original signed sector contraction. Its source profiles are

$$
\alpha_r(x)=x^{-r}\delta_r(x),\qquad
\beta_r(x)=x^r[\delta_r(x)+\eta_r],
\qquad \eta_r=2-p^r-p^{-r}.
\tag{14}
$$

The forward multiplier is analytic at zero and has no negative physical powers. A reverse block of degree $j$ contributes at least $x^j$ through $\beta$. Together with the sector onset $x^d$, equation (13) proves:

$$
\boxed{
\text{Any sector term containing the $k$-escaped kernel has physical surplus at least }Nk.
}
\tag{15}
$$

If both copies of the kernel are escaped, with counts $k_1,k_2$, their common reverse degree $j$ and heat orders satisfy

$$
J\ge j+(Nk_1-j)_++(Nk_2-j)_+
\ge N\max(k_1,k_2).
\tag{16}
$$

Thus the same cutoff applies separately to both escaped counts. No assertion that their costs add is needed.

## Exact finite physical decomposition

Let $D\ge d$ and $J=D-d$. Before forming the complete signed bilinear contraction, replace each heat-integrated physical kernel by

$$
\mathsf H_\delta\mathcal U
-\sum_{k=1}^{\lfloor J/N\rfloor}
\mathsf H_\delta\mathcal R^{(k)}.
\tag{17}
$$

Then apply the complete forward and reverse source multipliers and truncate the resulting sector at physical degree $D$. Equations (13)–(16) prove that this gives exactly $T_DG_N^{(m)}$. Every discarded escaped count has physical onset above $D$.

For the actual reconstruction cutoff $D=24N^2$,

$$
\boxed{
K_{m,N}=\left\lfloor\frac{24N^2-mN}{N}\right\rfloor=24N-m,
\qquad m\le24N.
}
\tag{18}
$$

Thus the complete finite polynomial has an exact decomposition using the [rank-$N$ bulk kernel](global-fredholm-bath-integrated-bulk-45.md) and only the escaped counts $1\le k\le24N-m$ in each factor. Each count still contains its full thermal sum and the complete allowed self heat action. The finite count in (18) does not imply that these remaining amplitudes are small.

For a smaller surplus cutoff $J<N$, no escaped kernel contributes at all. The unrestricted bulk expression is then exact through that surplus. The first escaped block (9) shows why this conclusion cannot be extended to arbitrary $J$ by dropping the wall.

## Scope

This result improves the description of the full physical jet from a large set of allowed boundary configurations to a finite hierarchy of escaped counts with exact onset $Nk$. The first count already contributes within the $24N^2$ cutoff throughout almost all of the unresolved corridor. Its thermal suppression at onset is only $p^{m+1}$ when $k=1$, rather than an extra physical factor $x^{mN}$.

The phase-preserving first-block amplitude theorem and the rank-$N$ bulk contraction provide additional quantitative tools, but higher reverse excess remains uncontrolled. The [interior covariance pole](global-fredholm-bulk-pole-45.md) also shows why an estimate of the analytically continued bulk value alone cannot replace the joint finite-polynomial contraction with its escaped part. No new complete physical-sector interval or entropy equality is asserted here.
