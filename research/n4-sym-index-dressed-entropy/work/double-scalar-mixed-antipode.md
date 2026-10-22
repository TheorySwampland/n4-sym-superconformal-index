# Mixed scalar antipode period

Date: 2026-10-23. The deficit-zero mixed scalar period has an exact Hall–Littlewood expansion with the Hopf antipode on one leg. It retains the physical wheel and an arbitrary analytic insertion. Its finite-rank operator is a compression of the antipode, rather than an involution. Already at rank two the signed closed period has a genuine pole at a generic common scalar phase. The length-two row cancels that pole with the same complete insertion. These deductions have direct arguments below; no rank-uniform norm or all-deficit estimate is asserted.

The physical current and its normalization are those of [mixed-chamber row current](double-scalar-mixed-chamber-row-current.md). The inside/inside Hall–Littlewood functional is [signed two-scalar functional](double-scalar-functional.md). The distinction between signed and absolute behavior matters because [mixed complement obstruction](double-scalar-mixed-complement-obstruction.md) proves a quadratic-rank divergence of total variation, which by itself does not determine the signed pole order.

The companion [small-rank constant term](double-scalar-mixed-constant-term.md) supplies reproducible exact rank-three calculations and two rank-four specializations. It exhibits further signed cancellation as well as surviving disconnected-pair poles; it does not establish an all-rank pole-order bound.

## Exact change of variable

Assume

$$
|t|>1,\qquad |u|<1,\qquad |tu|>1,
\qquad a=t^{-1},\quad b=u,\quad c=(tu)^{-1}.
\tag{1}
$$

Thus $|a|,|b|,|c|<1$ and $a=bc$. Write

$$
V(z)=(1-z)(1-z^{-1}),\qquad
D_d(z)=(1-dz)(1-d/z).
$$

Inverting a whole pair, rather than one oriented factor, gives

$$
Q_{t,u}(z)=u^2\frac{V(z)D_c(z)}{D_a(z)D_b(z)},\qquad
\frac{1-tu}{(1-t)(1-u)}
=u\frac{1-c}{(1-a)(1-b)}.
\tag{2}
$$

Define

$$
\mathfrak J_N(F;b,c)
=\int_{U(N)}F(Z)
\exp\!\left[\sum_{m\ge1}
\frac{b^m+(bc)^m-c^m}{m}p_m(Z)p_{-m}(Z)\right]dU.
\tag{3}
$$

The complete deficit-zero term is exactly

$$
\boxed{\mathcal T_{N,0}^{\,t|u}[F]
=u^{N^2}\mathfrak J_N(F;u,(tu)^{-1}).}
\tag{4}
$$

The factor $u^{N^2}$ includes the original diagonal factors. In particular, no wheel is transferred to a purportedly holomorphic quotient and no original physical slot is removed. For the physical application, $F=e^{R_N}B_N$ is evaluated with $q=tuw/p$ throughout.

## Antipode expansion

Let $P_\lambda(Z;b)$ and $Q_\lambda(Z;b)=b_\lambda(b)P_\lambda(Z;b)$ be the ordinary Hall–Littlewood symmetric functions, where

$$
b_\lambda(b)=\prod_{j\ge1}(b;b)_{m_j(\lambda)}.
$$

Let $S$ be the Hopf antipode on the infinite symmetric-function algebra, defined by $S(p_m)=-p_m$. It acts before specialization to $N$ variables. The Cauchy identity and this definition imply

$$
\begin{aligned}
\prod_{i,j=1}^N\frac{1-cz_i/z_j}{1-bc z_i/z_j}
&=\exp\!\left[-\sum_{m\ge1}
\frac{(1-b^m)c^m}{m}p_m(Z)p_{-m}(Z)\right]\\
&=\sum_{d\ge0}c^d
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}
P_\lambda(Z;b)(S Q_\lambda)(Z^{-1};b).
\end{aligned}
\tag{5}
$$

This is an inverse Cauchy kernel. In particular, replacing $S Q_\lambda$ by $Q_\lambda$ changes the physical wheel. The antipode convention is also given in Proposition 10 of [Konvalinka–Lauve, *Skew Pieri Rules for Hall–Littlewood Functions*](https://webpages.math.luc.edu/~lauve/papers/SkewRules.pdf).

Use the finite Hall–Littlewood pairing

$$
\langle A,B\rangle_b
=\frac1{N!}\operatorname{CT}
\left[A(Z)B(Z^{-1})
\prod_{i\ne j}\frac{1-z_i/z_j}{1-bz_i/z_j}\right].
\tag{6}
$$

For every insertion bounded on the unit torus, equations (3) and (5) give the exact signed representation

$$
\boxed{
\mathfrak J_N(F;b,c)
=\frac1{(1-b)^N}\sum_{d\ge0}c^d
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}
b_\lambda(b)
\langle F P_\lambda,S P_\lambda\rangle_b.
}
\tag{7}
$$

The degree blocks in (5) and (7) are summed as written. At fixed $|b|<1$, the left side of (5), as a function of $c$, is analytic on $|c|<|b|^{-1}$ uniformly on the gauge torus. Its Taylor series therefore converges normally on each smaller disk. Each degree block is a finite Cauchy identity, which justifies integration against bounded $F$. No absolute convergence assertion for an ungrouped antipode matrix is needed.

For the vacuum, expand the specialized antipode in the finite Hall–Littlewood basis:

$$
(S P_\lambda)(Z;b)
=\sum_{\substack{\mu\vdash |\lambda|\\\ell(\mu)\le N}}
\sigma^{(N)}_{\mu\lambda}(b)P_\mu(Z;b).
\tag{8}
$$

Finite Hall–Littlewood orthogonality gives

$$
\boxed{
\mathfrak J_N(1;b,c)
=\sum_{d\ge0}c^d
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}
\frac{\sigma^{(N)}_{\lambda\lambda}(b)}
{(b;b)_{N-\ell(\lambda)}}.
}
\tag{9}
$$

Indeed,

$$
\langle P_\lambda,P_\lambda\rangle_b
=\frac{(1-b)^N}
{b_\lambda(b)(b;b)_{N-\ell(\lambda)}}.
$$

The superscript $N$ in (8) is essential. Specialization to $N$ variables does not commute with the antipode: $e_{N+1}$ specializes to zero, whereas $S(e_{N+1})=(-1)^{N+1}h_{N+1}$ does not. The operation in (8) uses the distinguished lift $P_\lambda$ to infinite symmetric functions and then specializes after applying $S$. It cannot be treated as an involution on the finite-variable quotient.

For example, at $N=1$ and $k\ge1$,

$$
\sigma^{(1)}_{(k),(k)}(b)=-b^{k-1}.
\tag{10}
$$

To see this, apply $S$ to the one-row generating function
$\sum_{k\ge0}Q_{(k)}v^k=\exp[\sum_{m\ge1}(1-b^m)p_m v^m/m]$ and specialize to one variable. Its inverse is $(1-zv)/(1-bzv)$. Formula (9) then reproduces

$$
\mathfrak J_1(1;b,c)=\frac{1-c}{(1-b)(1-bc)}.
\tag{11}
$$

Thus the exact signed spectral form exists, but its finite-rank coefficients require analysis. The root-cone estimate for the ordinary positive Cauchy expansion does not directly bound (7).

There is one useful distinction within this obstruction. Once $\ell(\lambda)\le N$, the diagonal coefficient $\sigma^{(N)}_{\lambda\lambda}$ is independent of $N$: specialization only removes the infinite-basis terms whose length exceeds $N$. In the infinite Hall–Littlewood scalar product,

$$
\sigma_{\lambda\lambda}(b)
=b_\lambda(b)\langle S P_\lambda,P_\lambda\rangle_{b,\infty}.
\tag{11a}
$$

For real $0<b<1$, this scalar product is positive and $S$ is an isometry, since it only changes the signs of power-sum basis vectors. Thus $|\sigma_{\lambda\lambda}(b)|\le1$ in that real parameter range, and the vacuum obeys $|\mathfrak J_N(1;b,c)|\le Z_N(b,|c|)$ with the ordinary two-scalar partition function of the functional note. This observation does not give the required bound at physical complex scalar phases. For instance,

$$
\sigma_{(2,1),(2,1)}(b)=-1+b^2+b^3,
\qquad
|\sigma_{(2,1),(2,1)}(i)|=\sqrt5.
\tag{11b}
$$

The polynomial follows by using $P_{(2,1)}=s_{(2,1)}-(b+b^2)s_{(1,1,1)}$ and $S=(-1)^3\omega$ in degree three. A rank-controlled complex-phase estimate for these diagonal and off-diagonal coefficients remains a possible route, rather than an established consequence of the real isometry.

## Rank-two signed pinch

For arbitrary $|a|,|b|,|c|<1$, put

$$
K_2(a,b,c)=\frac12\operatorname{CT}_z
\frac{V(z)D_c(z)}{D_a(z)D_b(z)}.
$$

Taking the residues at $z=0,a,b$, or expanding the two scalar denominators, gives

$$
\boxed{
K_2(a,b,c)
=\frac{1+c+c^2-c(a+b+ab)}{(1+a)(1+b)(1-ab)}.
}
\tag{12}
$$

Under $c=a/b$, the coefficient at the mixed divisor $ab=1$ is

$$
\lim_{b\to a^{-1}}(1-ab)K_2(a,b,a/b)
=\frac{a(a-1)^2(a^2+a+1)}{(a+1)^2}.
\tag{13}
$$

This is nonzero at a generic phase on $|a|=1$. In physical variables the divisor is $t=u$, since $ab=u/t$. Along $t=e^{\delta+i\alpha}$, $u=e^{-\varepsilon+i\alpha}$, one has $1-u/t\asymp\delta+\varepsilon$. The pole is therefore present in the actual signed closed period, rather than only in its total variation. At the exact cubic phases its leading coefficient vanishes; a nearby fixed generic phase still has the pole.

The same residue can be computed with the complete analytic insertion. Let $t,u\to s$, where $|s|=1$, $s\ne1$, $s^2\ne1$, and all source divisors remain separated. Write $F_s$ for the limiting source, including its physical parameter dependence. If $F$ is symmetric and holomorphic on a neighborhood of the required collision tori, then

$$
\boxed{
\lim_{t,u\to s}(1-u/t)\mathcal T_{2,0}^{\,t|u}[F]
=\frac{1+s+s^2}{s}
\oint_{|v|=1}F_s(v,sv)\frac{dv}{2\pi i v}.
}
\tag{14}
$$

For a direct verification, define $G(z)=\oint F(v,zv)d\mu(v)$. Symmetry gives $G(z)=G(z^{-1})$. The inside poles $z=u$ and $z=t^{-1}$ collide respectively with the outside poles $z=t$ and $z=u^{-1}$. After multiplying by the physical diagonal factor and $1/2$, the first residue has singular part

$$
\frac{(1-tu)(1-tu^2)}
{2t(1-t)(1-u^2)(1-u/t)}G(u).
\tag{15}
$$

Its coefficient tends to $(1-s^3)G(s)/[2s(1-s)]$. The reciprocal collision contributes the same coefficient; all other local terms are regular along this divisor. This proves (14) without replacing the insertion by a supremum.

## Exact row recombination

The rank-two length-two row is

$$
\mathcal T_{2,1}^{\,t|u}[F]
=A_2(t,u)\oint F(v,tv)d\mu(v),
\qquad
A_2=-t^{-1}
\frac{(1-ut)(1-ut^2)}{(1-t^2)(1-u)(1-u/t)}.
\tag{16}
$$

Hence

$$
\boxed{
\lim_{t,u\to s}(1-u/t)\mathcal T_{2,1}^{\,t|u}[F]
=-\frac{1+s+s^2}{s}
\oint F_s(v,sv)d\mu(v).
}
\tag{17}
$$

Equations (14) and (17) cancel before any estimate is taken. They use the same two original physical slots and the same limiting source. For the actual regular source, the remaining nome is $q=s^2w/p$ in both terms. A nonzero finite abelian division merely rescales the two equal and opposite residues.

In particular, with $B_2=1$, the ratio-dependent physical source gives $\oint F_s(v,sv)d\mu(v)=\exp R_2(1,s)\ne0$ on its normal-convergence domain. Thus the generic signed pole is present with the full physical source, not only with the scalar vacuum insertion.

This identifies a concrete requirement for a boundary-uniform mixed estimate: it must allow cancellation between different deficits, already $D=0$ and $D=1$ at rank two. A separate bound may still keep an explicit linear-rank scalar singularity cost; equations (12)–(17) do not rule that out. They also do not establish a quadratic-rank signed obstruction. The absolute three-cluster degree and the signed pole order must remain distinct until the normal signed integrals or the compressed antipode are evaluated.
