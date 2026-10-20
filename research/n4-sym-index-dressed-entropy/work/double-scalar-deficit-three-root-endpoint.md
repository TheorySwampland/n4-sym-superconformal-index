# Deficit-three root endpoint branch

Date: 2026-10-20. The complete deficit-three current has an explicit central-return merger residue that survives the sum over all Young lists. Integrating one root over its physical relative arc converts this residue into a genuine logarithmic endpoint branch in the other root. This gives a concrete obstruction to inserting the complete fixed-deficit current into a fixed-width holomorphic retained-core source space without a merger or endpoint correction. It does not rule out an enlarged current that includes those corrections, and it does not determine the final integral after all roots and endpoints have been combined.

The general residue theorem is [double-scalar-positive-merger.md](double-scalar-positive-merger.md); the earlier deficit-two central merger is in [double-scalar-deficit-two-cycle.md](double-scalar-deficit-two-cycle.md). The completed annular signed norm in [double-scalar-annular-signed-block.md](double-scalar-annular-signed-block.md) requires precisely the holomorphic source that the branch below prevents one from assuming automatically.

## Complete residue

Take total physical rank $N=5$, root count $r=2$, and deficit $D=3$. Write the two roots as $(v,w)$. Use the full fixed-deficit density

$$
\mathcal G_{5,2}(v,w;F)
=\sum_{\substack{\lambda,\mu\ne\varnothing\\|\lambda|+|\mu|=5}}
A_\lambda A_\mu\,
K_{\lambda,\mu}(v/w)\,
F(v\chi_\lambda\cup w\chi_\mu).
\tag{1}
$$

Every scalar normalization $c^5$ is already inside the activities. The source $F$ is symmetric and holomorphic near all displayed alphabets. By the exact annular-current identity, (1) is the density obtained from the entire $P_3$ auxiliary current; it is not an isolated shape contribution.

At generic scalar parameters, the central-return divisor is $w=t^3v$. A merged Young diagram of size five containing the marked box $(3,0)$ has first row of length at least four. Exactly two diagrams satisfy this condition: $(5)$ and $(4,1)$. The principal-filter split therefore gives

$$
\boxed{
\operatorname*{Res}_{w=t^3v}
\mathcal G_{5,2}(v,w;F)\frac{dw}{w}
=\mathcal R_t(v),
}
\tag{2}
$$

where

$$
\begin{aligned}
\mathcal R_t(v)={}&
A_{(5)}F(v,tv,t^2v,t^3v,t^4v)\\
&+A_{(4,1)}F(v,tv,t^2v,t^3v,uv).
\end{aligned}
\tag{3}
$$

For $(5)$, the unique surviving split is a three-box row at $v$ and a horizontal pair at $w=t^3v$. For $(4,1)$, it is a $(3,1)$ diagram at $v$ and a singleton at $w$. All overlapping collision families have zero principal part by the complete positive-merger theorem. Thus the two coefficients in (3) are both $+1$, with no missing auxiliary labeling factor. The $u^3$ divisor has the transposed formula.

For an explicit activity check, put

$$
\alpha_t=\operatorname*{Res}_{z=t}Q(z)\frac{dz}{z},\qquad
\alpha_u=\operatorname*{Res}_{z=u}Q(z)\frac{dz}{z}.
$$

Then

$$
A_{(5)}=c^5\alpha_t^4 Q(t^2)^3Q(t^3)^2Q(t^4),
\tag{4}
$$

$$
A_{(4,1)}
=c^5\alpha_t^3\alpha_u Q(t^2)^2Q(t^3)
Q(t/u)Q(t^2/u)Q(t^3/u).
\tag{5}
$$

These are canceled rational identities at generic parameters, continued meromorphically at colored collisions. They retain the complete five-point alphabet.

The residue functional is nonzero. At a generic parameter point its two alphabets are distinct, so symmetric polynomial interpolation can isolate either value in (3). It is nonzero even for $F=1$ at generic parameters: $A_{(5)}+A_{(4,1)}$ cannot vanish as a rational function. At a primitive fifth root of $t$, with $u$ generic, the first activity has nonzero residue

$$
\lim_{t\to\zeta_5}(1-t^5)A_{(5)}=1,
$$

whereas the second activity is regular there. Hence the sum is not identically zero. In particular, it is nonzero on a dense open subset of every sufficiently small generic parameter neighborhood near the cubic point. This argument does not claim nonvanishing at every special scalar point or for every physical insertion.

## Complete first-return list at general rank

The same calculation classifies the central positive mergers for any deficit-three group with $r\ge2$ roots. A positive merger content has degree at most $D+1=4$. Near the cubic phase, the central candidates have degree three. A merged diagram has at most $D+2=5$ boxes, so it cannot contain $(2,1)$ or $(1,2)$: their downward closures already have six boxes. Thus the only positive central-return divisors are $v_j=t^3v_i$ and $v_j=u^3v_i$, at generic sufficiently narrow phase parameters.

For a specified pair $(i,j)$ and the $t^3$ divisor, the complete residue contains exactly the following shape patterns, with every original spectator interaction and source value retained:

* A five-box row or a $(4,1)$ hook at $i$, with every other remaining diagram a singleton.
* A four-box row at $i$, one horizontal or vertical pair at a spectator root $k\ne i,j$, and all other remaining diagrams singletons.

Each specified pattern has coefficient $+1$ by the principal-filter split. There are $2+2(r-2)$ patterns before summing equal source data. The $u^3$ list is obtained by transposition. These patterns involve at most three original root labels together with the original three auxiliaries, hence at most six exceptional physical slots. They give the explicit first-return endpoint correction family at deficit three, with a retained core of rank at least $N-6$. No union of mark sets at a later confluence is used in that count.

This finite list is a residue identity in the original full current. Its members may be retained as Leray currents before their original-variable kernels are collapsed. It does not supply the missing closed cycles or a fixed-width holomorphic source for those members.

## Relative root integral

Let $C$ be a compact oriented root arc from $a$ to $b$ in the central chart. Retain its endpoints. Define the partial period

$$
\mathcal E(v)=\int_C\mathcal G_{5,2}(v,w;F)\frac{dw}{2\pi i w}.
\tag{6}
$$

Choose a generic parameter neighborhood and a short final segment of $C$ such that the pole $w=t^3v$ is the only pole meeting that segment. All other source and kernel divisors remain separated. Near

$$
v_*=b/t^3,
\tag{7}
$$

the singular part of the differential in (6) is exactly

$$
\frac{\mathcal R_t(v)}{2\pi i}\frac{dw}{w-t^3v}.
\tag{8}
$$

Subtracting (8) leaves a jointly holomorphic differential locally. Integrating the short final segment gives

$$
\boxed{
\mathcal E(v)
=\frac{\mathcal R_t(v)}{2\pi i}\log(b-t^3v)
+\mathcal H(v),
}
\tag{9}
$$

where $\mathcal H$ is holomorphic on the local continuation neighborhood, after the noncolliding part of the arc has been fixed. A positively oriented loop of $v$ around $v_*$ consequently changes the continued period by $+\mathcal R_t(v)$. At the initial endpoint $a$, the corresponding coefficient has the opposite sign. Multiplying by the physical root Weyl factor $1/2!$ does not remove either local branch; that factor must simply be retained in the subsequent root integral.

Write $t=\omega e^{\eta+i\sigma}$ with $\omega^3=1$. Then

$$
\frac{b}{t^3}=b\,e^{-3\eta-3i\sigma}.
\tag{10}
$$

The branch point is therefore within logarithmic distance $3|\eta+i\sigma|$ of the actual core endpoint. When both scalar detuning and radial displacement are small compared with the proposed fixed source width, it lies inside that neighborhood. In particular, on the exact cubic phase ray $\sigma=0$, it approaches the endpoint radially as $\eta\downarrow0$. No enlargement to a fixed-width holomorphic tube can follow merely from keeping the initial $O(\eta)$ contour clearance.

## What endpoint completion must retain

Equation (9) is a branch of the complete fixed-deficit current. Recollecting its auxiliary monomials into $P_3$ cannot cancel it: that recollection already equals (1), whose residue is (3). A compensating endpoint or merger current must have the opposite local monodromy. Its alphabet is the size-five merged diagram, so its center count is one and its deficit is four. This is the specific next-current contribution forced by the return divisor; it is not a relabeling of a deficit-three term.

Adding a root closure path may cancel the logarithms, but its period then includes the enclosed merger pole when the endpoint is crossed. Such a path is additional current data. A closure inside a contractible central domain with a genuinely holomorphic insertion and no poles would instead have zero integral by Cauchy's theorem, so it cannot reproduce a nonzero physical core arc on its own.

The local nonzero branch does not imply that all endpoint contributions remain nonzero after the other root integration, both endpoint orientations, trace projection, and sector sum. Those operations can cancel periods. The precise conclusion is narrower: neither the full $P_3$ identity nor marked-root rank counting supplies a holomorphic retained-core source or closed physical root cycles by itself. Any deficit-three interface using the signed annular block theorem must explicitly incorporate the branch (9), through a justified endpoint continuation, a merger remainder, or a source space that records its monodromy.
