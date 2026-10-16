# Derived exterior power of the nodal sheaf

The reversed McKay formula for exterior powers of tautological line bundles does not extend unchanged to the nodal sheaf. It fails already in exterior degree two on the distinct-point locus of the two-point Hilbert scheme. The full repeated-selection formula does extend to derived objects. For two points, its missing term can be identified by an exact triangle.

## Literature scope

Put $X=\mathbb A^2$, $H_d=X^{[d]}$, and let $\Xi\subset H_d\times X$ be the universal family. In [Krug, §3](https://arxiv.org/pdf/1612.04348), Lemma 3.1 applies to every $F\in D(X)$ and every $r\geq 0$:

$$
\mathbb L\Lambda^r(F^{[d]})
\simeq
\left(Re_{r*}Lf_r^*(F^{\boxtimes r}\otimes\operatorname{sgn}_r)\right)^{S_r},
\qquad
\Xi(d,r)=\underbrace{\Xi\times_{H_d}\cdots\times_{H_d}\Xi}_{r\text{ factors}}.
$$

Here $e_r:\Xi(d,r)\to H_d$ and $f_r:\Xi(d,r)\to X^r$ are the projections. The tensor-power identity preceding the sign projector is $S_r$-equivariant, with graded permutation action. This is an exact derived statement, including $r>d$.

For $r\leq d$, Proposition 3.5 describes $\Psi(W^r(F))$ using the smaller incidence space $\Xi\binom dr$, whose selected multiplicity at each point cannot exceed its Hilbert–Chow multiplicity. Lemma 3.7 compares the sign components of the two structure sheaves. Corollary 3.8 and Theorem 3.9 identify the resulting transforms for a line bundle. They do not make this identification for arbitrary $F$. The general tensor formula in Proposition 5.1 uses both McKay equivalences; it does not say that $\Psi$ preserves tensor products.

## Obstruction within the stated exterior range

Write $a=qu$, $D=(xy=0)$, and $F=\mathcal O_D$. The equivariant resolution is $[a\mathcal O_X\xrightarrow{xy}\mathcal O_X]$, in degrees $-1,0$. Its $m$th derived exterior power, for $m\geq1$, is the two-term complex

$$
[a^m\mathcal O_X\xrightarrow{xy}a^{m-1}\mathcal O_X]
\quad\text{in degrees }-m,-m+1,
$$

after harmless nonzero scalar normalization of the differential. Hence

$$
\boxed{\quad\mathbb L\Lambda^mF\simeq a^{m-1}F[m-1].\quad}
$$

This calculation is a specialization of the standard divided-power resolution for a two-term complex; a primary reference displaying that resolution is [Flach–Morin, p. 1658, equations (19)–(20)](https://ems.press/content/serial-article-files/26635?nt=1#page=26).

On the ordered distinct-point cover of $H_2$, put $F_i=\operatorname{pr}_i^*F$. There $F^{[2]}=F_1\oplus F_2$, and the derived direct-sum decomposition gives

$$
\mathbb L\Lambda^2(F^{[2]})
\simeq aF_1[1]\oplus(F_1\otimes^{\mathbb L}F_2)\oplus aF_2[1].
$$

The pullback of $\Psi(W^2(F))$ is only the middle summand. On the open set where the second point lies outside $D$, that summand vanishes, but $aF_1[1]$ remains nonzero along the first-point incidence divisor. Thus the naive extension fails with $r=d=2$, away from the Hilbert–Chow exceptional divisor. This is a repeated-selection Tor contribution, not just the elementary problem that $r>d$ is outside the subset formula.

## Exact two-point correction

The following triangle is derived here. Let $B=\mathcal O_X^{[2]}$ and $L=\det B$. For every perfect $F$ on $X$ there is a natural triangle

$$
\boxed{\quad
L\otimes(\mathbb L\Lambda^2F)^{[2]}
\longrightarrow\mathbb L\Lambda^2(F^{[2]})
\longrightarrow\Psi(W^2(F))
\longrightarrow .
\quad}
$$

To see the correction, the normalized trace splits the quadratic universal algebra as $B=\mathcal O_{H_2}\oplus L$. Locally write $B=A[t]/(t^2-c)$, with $t$ a frame for the trace-free line. The full repeated-selection algebra is

$$
B\otimes_A B=A[t_1,t_2]/(t_1^2-c,t_2^2-c).
$$

The smaller incidence space $\Xi\binom22$ is the graph of the residual involution $t\mapsto-t$; this also follows from Krug's identification $\Xi\simeq Z/S_1=Z$. Restriction to this graph sends $t_1\mapsto t$ and $t_2\mapsto-t$. Its kernel has $A$-basis

$$
t_1+t_2,\qquad t_1t_2+c.
$$

The kernel is annihilated by $t_1-t_2$, so it lies on the repeated-selection diagonal. The change-of-frame rule identifies it with $\delta_*(\pi^*L)$, where $\delta:\Xi\to\Xi(2,2)$ is that diagonal and $\pi:\Xi\to H_2$. The swap acts trivially on this kernel. Tensor the resulting short exact sequence of incidence kernels with $F\boxtimes F$, derive the tensor product, push to $H_2$, and take the sign projector. The diagonal term becomes $L\otimes(\mathbb L\Lambda^2F)^{[2]}$, proving the triangle.

For the nodal sheaf, put $\mathcal K=F^{[2]}=[aB\xrightarrow{xy}B]$. The triangle's left term is $aL\otimes\mathcal K[1]$. Consequently

$$
[\mathbb L\Lambda^2\mathcal K]-[\Psi(W^2(F))]
=-aL[\mathcal K]=-a(1-a)LB.
$$

One can also check this directly. The external tensor resolution with its sign projector gives

$$
[\Psi(W^2(F))]=L-aB+a^2,
\qquad
[\mathbb L\Lambda^2\mathcal K]
=L-aB^{\otimes2}+a^2\operatorname{Sym}^2B.
$$

Using $B=1\oplus L$ yields the displayed difference. The global correction includes a determinant twist that disappears after pullback to the ordered distinct-point cover.

## Repeated occupancy and the remaining estimate

On the ordered distinct-point locus for arbitrary $d$, the full derived exterior power has the exact decomposition

$$
\mathbb L\Lambda^r(F^{[d]})
\simeq
\bigoplus_{\substack{m_1,\ldots,m_d\geq0\\m_1+\cdots+m_d=r}}
a^{r-|J(m)|}
\left(\bigotimes_{i\in J(m)}^{\mathbb L}F_i\right)[r-|J(m)|],
\qquad J(m)=\{i:m_i>0\}.
$$

The tensor factors here depend on different point coordinates, so their tensor product has no additional cross-coordinate Tor. Descent must retain the permutation of occupancy vectors and the graded signs associated with the individual shifts $m_i-1$. Replacing this by ordinary subset induction discards the terms with repeated occupation; forgetting the graded action also changes the character.

Krug's full fibre-product formula preserves these data globally and is compatible with the Koszul polygraph description in [ward-procesi.md](ward-procesi.md). The two-point triangle exhibits the first correction needed to shorten that formula. Neither statement bounds the normalized matching-cycle Euler character after the second Procesi factor and the output polynomial fibre. No exponential estimate for that character follows here. In particular, the number of occupancy vectors or the size of a one-sided representation is not a bound for the contracted matching-cycle character.
