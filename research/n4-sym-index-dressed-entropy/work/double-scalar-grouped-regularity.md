# Double scalar grouped regularity

Date: 2026-10-18. Summing the exact Young-cluster weights at a fixed size removes every mixed hook divisor. The resulting insertion functional has only simple poles at roots of $t^\ell=1$ or $u^\ell=1$, and its residue on either scalar axis is regular on the other axis. Thus one cluster has no genuine mixed scalar principal part. This statement extends from Laurent-polynomial insertions to locally analytic insertions by finite-jet interpolation. It does not remove poles in ratios of different cluster centers. These deductions await independent review.

Use the exact weight and continuation convention in the frozen [double-scalar-grouping.md](double-scalar-grouping.md). No previous file is modified here.

## Same-size functional

For $\lambda\vdash\ell$, write $\chi_{ij}=t^iu^j$, and put

$$
\mathcal E_\lambda
=\prod_{s\in\lambda}
(1-t^{a(s)+1}u^{-l(s)})(1-t^{-a(s)}u^{l(s)+1}),
$$

$$
A_\lambda=c(t,u)^\ell C_\lambda
=\frac{(1-tu)\prod_{s\ne(0,0)}(1-\chi_s^{-1})(1-tu\chi_s)}
{\mathcal E_\lambda}.
\tag{1}
$$

The factor $c^\ell$ is part of the original global normalization. Keeping it here avoids artificial poles at $tu=1$ from the definition of $C_\lambda$. For a symmetric Laurent polynomial $F$ in $\ell$ variables, define

$$
\mathcal S_\ell[F](t,u)
=\sum_{\lambda\vdash\ell}A_\lambda(t,u)F(\chi_\lambda).
\tag{2}
$$

Laurent-polynomial coefficients in $t,u$, auxiliary external variables, and a common center $v$ are allowed; replace $F(Z)$ by $F(vZ)$ when needed. The result is

$$
\boxed{
\mathcal G_\ell[F]
:=(1-t^\ell)(1-u^\ell)\mathcal S_\ell[F]
\in\mathbb C[t^{\pm1},u^{\pm1}],
\qquad
\mathcal G_\ell[F]\in(1-t^\ell,1-u^\ell).
}
\tag{3}
$$

The coefficient ring in (3) includes any permitted external Laurent variables. In particular, mixed factors $1-t^a u^b$ with $ab\ne0$ disappear, and there is no double principal part at any pair of scalar roots. On the diagonal $t=u$, the denominator divides $1-t^\ell$, rather than its square.

## Mixed hook cancellation

Introduce the symmetric Laurent polynomial

$$
J_\ell(Z;t,u)
=-\left.\frac\partial{\partial\kappa}
\prod_{i=1}^\ell(1-\kappa/Z_i)(1-tuZ_i)
\right|_{\kappa=1}.
\tag{4}
$$

At a generic fixed-point alphabet $\chi_\lambda$, the root box is the unique entry equal to one. In (4), only the derivative of that entry survives. Therefore

$$
J_\ell(\chi_\lambda;t,u)
=(1-tu)\prod_{s\ne(0,0)}(1-\chi_s^{-1})(1-tu\chi_s),
$$

and (2) is the equivariant Euler characteristic of the tautological $K$-class $J_\ell(\mathcal V)F(\mathcal V)$ on $\operatorname{Hilb}^\ell(\mathbb C^2)$. A symmetric Laurent polynomial defines such a class because the tautological bundle $\mathcal V$ has rank $\ell$ and its determinant is invertible. The fixed-point alphabet and tangent factors are the standard localization data; see [Felder and Müller-Lennert, Section 2](https://arxiv.org/html/1709.05232v2#S2).

Here is the denominator argument, including the finiteness input. The Hilbert–Chow map

$$
\pi:\operatorname{Hilb}^\ell(\mathbb C^2)
\longrightarrow\operatorname{Sym}^\ell(\mathbb C^2)
$$

is projective; see [Haiman, Section 4, page 16](https://math.berkeley.edu/~mhaiman/ftp/nfact/msri.pdf#page=16). Every derived pushforward of a coherent equivariant sheaf is therefore coherent over the affine symmetric product. Its global sections form a finite module over

$$
\mathcal A=\mathbb C[x_1,\ldots,x_\ell,y_1,\ldots,y_\ell]^{S_\ell}.
$$

This ring is finite over the polynomial subring

$$
\mathcal B=
\mathbb C[e_1(x),\ldots,e_\ell(x),e_1(y),\ldots,e_\ell(y)].
$$

Indeed, each $x_i$ and $y_i$ satisfies its monic characteristic polynomial over $\mathcal B$, so the full polynomial ring is a finite $\mathcal B$-module; its submodule $\mathcal A$ is finite because $\mathcal B$ is Noetherian. The $\mathcal B$ generators have weights $t^j,u^j$. The graded Hilbert–Serre formula now gives

$$
\boxed{
\prod_{j=1}^\ell(1-t^j)(1-u^j)\,
\mathcal S_\ell[F]
\in\mathbb C[t^{\pm1},u^{\pm1}].
}
\tag{5}
$$

Finite virtual sums and the finite alternating sum of higher direct images preserve this conclusion. No vanishing theorem for higher cohomology is used. Equation (5) already eliminates every mixed hook divisor within a fixed cluster size; cancellation between different sizes or deficits is unnecessary.

## Sharp scalar denominator

Take $t=\zeta_d$ of exact order $d$, with $u$ generic. Write the row lengths of $\lambda$ as $\lambda_1\ge\lambda_2\ge\cdots$, eventually zero. The numerator in (1) has scalar-root order

$$
\left\lfloor\frac{\lambda_1-1}{d}\right\rfloor.
$$

Only the first tangent factors with zero leg contribute to the scalar-root denominator. Their order is

$$
\sum_{j\ge1}\left\lfloor
\frac{\lambda_j-\lambda_{j+1}}d\right\rfloor.
\tag{6}
$$

Since the row differences sum to $\lambda_1$, the denominator order minus the numerator order is at most one. It equals one only if $d\mid\lambda_1$ and every row difference is divisible by $d$. Equivalently, every row length is divisible by $d$; in particular $d\mid\ell$. Thus each summand separately has at most a simple scalar $t$ pole, and it has none when $d\nmid\ell$. Transposition gives the same statement for $u$.

Combining this valuation with (5) proves the first assertion in (3): the reduced scalar denominator divides $(1-t^\ell)(1-u^\ell)$. This argument also covers $d=1$.

## Explicit scalar residue

Let $\ell=dm$ and $\lambda=d\mu$, meaning that every row length is stretched horizontally by $d$. Then

$$
\boxed{
\lim_{t\to\zeta_d}(1-t^d)A_{d\mu}(t,u)
=r_\mu,
\qquad
r_\mu=
\frac{(-1)^{\mu_1-1}(\mu_1-1)!}
{\prod_{j\ge1}(\mu_j-\mu_{j+1})!}.
}
\tag{7}
$$

The answer is independent of $u$ and of the particular primitive root. All other diagrams have zero residue.

To see the cancellation explicitly, group the boxes of $d\mu$ into horizontal blocks of $d$. The nonresonant $t$ factors on the top row give $d^{\mu_1}$ in both numerator and denominator. With $x=1-t^d$, the resonant numerator contributes

$$
(-1)^{\mu_1-1}(\mu_1-1)!x^{\mu_1-1},
$$

and the zero-leg denominator contributes

$$
x^{\mu_1}\prod_j(\mu_j-\mu_{j+1})!.
$$

The remaining numerator factors are

$$
\prod_{j\ge1}(1-u^{-dj})^{\mu_{j+1}}
\prod_{j\ge0}(1-u^{d(j+1)})^{\mu_{j+1}}.
$$

They cancel the remaining tangent factors block by block: the number of boxes in $\mu$ with leg $k$ is $\mu_{k+1}$. This proves (7) first at generic $u$ and hence as a rational identity.

Let $\mathcal X_{\mu,d}(u)$ be the alphabet containing each $\zeta_d^r u^j$, $0\le r<d$, with multiplicity $\mu_{j+1}$. It has $\ell$ entries. Therefore

$$
\boxed{
\lim_{t\to\zeta_d}(1-t^d)\mathcal S_\ell[F]
=\sum_{\mu\vdash m}r_\mu F(\mathcal X_{\mu,d}(u)).
}
\tag{8}
$$

For a parameter-dependent insertion, its $t$ parameter is also set to $\zeta_d$. The right side is Laurent polynomial in $u$. Hence no $t$-axis residue has a $u$-axis pole. Transpose for the opposite axis. This proves that the numerator in (3) vanishes on every pair of $\ell$th roots. The ideal $(1-t^\ell,1-u^\ell)$ is radical, so the second assertion of (3) follows.

Equivalently, $\mathcal S_\ell[F]$ is a sum of separate-axis simple principal parts and a Laurent-polynomial remainder. The term at $t=\zeta_d$ is the right side of (8) divided by $d(1-t/\zeta_d)$. There is no product of scalar pole factors in a single principal part. In the complete Young expansion, one pole in each scalar therefore requires two clusters.

The residue norm has a particularly simple bound:

$$
\sum_{\mu\vdash m}r_\mu=\frac1m,
\qquad
\sum_{\mu\vdash m}|r_\mu|=\frac{2^m-1}{m}.
\tag{9}
$$

For proof, put $a_j=\mu_j-\mu_{j+1}$. Then $\mu_1=\sum a_j$ and $m=\sum ja_j$. Summing the multinomial weights gives $-\log(1-z)$ in the signed case and $\log((1-z)/(1-2z))$ in the absolute case. Thus (8) has operator norm at most $(2^{\ell/d}-1)/(\ell/d)$ against the supremum of the insertion on its displayed root alphabets. The separate vacuum identity is

$$
\mathcal S_\ell[1]
=\frac{1-(tu)^\ell}{(1-t^\ell)(1-u^\ell)}
=\frac1{1-t^\ell}+\frac1{1-u^\ell}-1.
\tag{10}
$$

For completeness, its Laurent-polynomial remainder is fixed by the exact peeling identity, not by the residues alone. For $F=1$, every intercluster integral in double-scalar-grouping.md, equation (8), equals one in the tiny inward chamber. Expand each pair factor in the smaller center divided by the larger center: it has constant term one and only positive powers, and an ordered acyclic collection of such ratios has no nonconstant joint constant term. With $B_\ell=\mathcal S_\ell[1]$, the ordered-size weights consequently give $N\mathcal Z_N[1]=\sum_{\ell=1}^N B_\ell\mathcal Z_{N-\ell}[1]$, with $\mathcal Z_0[1]=1$. Hence $\log\sum_N\mathcal Z_N[1]\xi^N=\sum_\ell B_\ell\xi^\ell/\ell$. Comparing with the exact node vacuum logarithm in [double-scalar-pole.md, equation (8)](double-scalar-pole.md#leading-joint-pole) gives (10), including its remainder $-1$.

## Analytic insertion and center pole

The regularity and residue statements remain valid locally when $F(t,u;Z)$ is holomorphic near the finitely many content configurations under consideration and symmetric in $Z$. The neighborhoods must include all colliding configurations and their parameter-dependent images.

Here is the finite-jet justification. Along a generic point of a candidate mixed divisor, the possible principal part of (2) depends on only finitely many derivatives of $F$ at finitely many points of $(\mathbb C^*)^\ell$. Include the finite permutation orbit of each point. Polynomial Hermite interpolation followed by permutation averaging matches any compatible finite collection of those jets by a symmetric Laurent polynomial. If $F$ depends on parameters, interpolate the finitely many parameter Taylor coefficients as well. The principal part agrees with that of the interpolating insertion and therefore vanishes by (5). The scalar valuation bounds hold at generic points of the axis divisors by the same argument. After multiplying by $(1-t^\ell)(1-u^\ell)$, no divisorial pole remains; holomorphy across intersections follows because the parameter domain is smooth. Formula (8), initially valid off other collisions, extends holomorphically and has no pole in the other scalar.

This applies to a fixed-size group in the packed-center expansion: its source and its interaction with other clusters are symmetric functions of the cluster members and holomorphic in neighborhoods of all content configurations because the packed radial slabs are disjoint. The cancellation can be performed one size group at a time, retaining the original external variables.

It does not cancel a pole of the insertion itself. For example, interact a size-two cluster with a singleton of relative center $w$. Its grouped kernel contains

$$
A_{(2)}P_{(2)}(w)+A_{(1,1)}P_{(1,1)}(w).
$$

At generic $t,u$, the first term has a nonzero pole at $w=t/u$, whereas the second is regular there. This follows directly from the reverse corner of the two-box row. Consequently the grouped kernel still has an intercenter pole. If $|t|=|u|$, it lies on common unit center circles. The analytic-insertion hypothesis fails there, so mixed-hook cancellation does not authorize moving packed centers through that pole.

## A quantitative regularized bound

There is also a finite norm estimate which avoids evaluating individual hook denominators at a collision. Let $|t_0|=|u_0|=1$, $0<a<a_0$ for a fixed small constant, and suppose the insertion is analytic along

$$
t(z)=t_0e^z,\qquad u(z)=u_0e^{\sqrt2z},
\qquad |z|\le\frac{a}{4\ell}.
$$

Let $M_a$ bound its values on every corresponding size-$\ell$ content configuration. Then, for a numerical constant $C$,

$$
\boxed{
|\mathcal G_\ell[F](t_0,u_0)|
\le\exp\!\left[C\ell\log\frac{\ell+1}{a}\right]M_a.
}
\tag{11}
$$

Indeed, the distinct hook factors have the form $1-e^{i\phi+(A+\sqrt2B)z}$ with $|A|,|B|\le\ell$. There are $O(\ell^2)$ such factors, each with at most one zero in the displayed small disk. Choose a radius between $a/(16\ell)$ and $a/(8\ell)$ separated from all their zero moduli by at least $ca/\ell^3$. The elementary quadratic-irrational estimate $|A+\sqrt2B|\ge c/\ell$ then bounds every hook factor on this circle below by $ca/\ell^4$. The numerator is at most $C^\ell$, there are $p(\ell)\le e^{C\sqrt\ell}$ diagrams, and the regularizing factors are bounded. Apply Cauchy's formula to the holomorphic function $\mathcal G_\ell[F]\bigl(t(z),u(z)\bigr)$ to obtain (11).

The member displacements on this auxiliary circle are $O(a)$. For an external kernel, $a$ must be chosen inside its actual holomorphy neighborhood; a fixed width is not automatic when distinct packed centers are only $O(N^{-1})$ apart. Thus (11) is a regularity norm, not a substitute for a signed core estimate.

## Consequence for further continuation

At fixed deficit $D=\sum(\ell_\alpha-1)$, at most $2D$ vertices belong to nonsingleton clusters, and every such cluster has size at most $D+1$. Their mixed parameter singularities can now be removed before any contour estimate, and their scalar-root residues have the explicit finite bounds (8)–(9). The remaining continuation problem is a contour problem in the free centers: moving the full ordered expression to common center circles may cross the genuine intercenter poles just described. One must group those crossing terms with their exact ordering weights, or prove a suitable signed estimate directly on the packed cycles.

The existing packed construction has scalar width $O(N^{-1})$ and can incur an $O(hN^2)$ displacement of the full source. Neither limitation is removed by (3). A fixed exterior annulus for the finite-deficit sector remains an additional task.
