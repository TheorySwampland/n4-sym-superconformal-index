# Full kernel character of a fused cluster

Date: 2026-10-20. A complete positive Young residue compresses the full elliptic kernel to two hook gamma factors per box. This compression does not extend to arbitrary mixed-direction capture clusters. An explicit connected skew ribbon has quadratically many uncanceled gamma factors, and a second ribbon has a color-confluence pole of quadratic order even after every pair interaction is retained. These are exact local residue statements. They neither identify those ribbons with a nonzero coefficient of the completed clipped mean current nor disprove a bound for that current.

The positive Young normalization is from [double-scalar-common-circle.md](double-scalar-common-circle.md). The actual clipping and Fourier prescription remain those of [double-scalar-adaptive-damping-current.md](double-scalar-adaptive-damping-current.md). The corresponding endpoint and normalized-jet distinction is developed in [double-scalar-clipped-cluster-jet.md](double-scalar-clipped-cluster-jet.md).

## Complete physical coefficient

Write

$$
\Gamma(z)=\Gamma_e(z;p,q),\qquad
\kappa=(p;p)_\infty(q;q)_\infty,\qquad
tuw=pq.
$$

Reflection expresses the full pair kernel as

$$
K(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)}.
\tag{1}
$$

The physical one-slot Cartan factor is

$$
\mathfrak c
=\kappa\,\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)}.
\tag{2}
$$

For a finite lattice alphabet \(S\), define

$$
B=\sum_{(i,j)\in S}t^iu^j,\qquad
B^*=\sum_{(i,j)\in S}t^{-i}u^{-j},\qquad
P=(1-t)(1-u).
$$

For a Laurent character \(H=\sum_\gamma h_\gamma\gamma\) with zero constant coefficient, use the multiplicative notation

$$
\Gamma[H]=\prod_\gamma\Gamma(\gamma)^{h_\gamma}.
\tag{3}
$$

Consider a labeled, nondegenerate capture tree producing \(M=|S|\) distinct generic contents. Suppose that its \(M-1\) internal scalar poles are simple and that no additional internal pole or zero remains at generic \(t,u\). In particular,

$$
\operatorname{CT}(PBB^*)=1.
\tag{4}
$$

After taking all its logarithmic residues, the exact internal physical coefficient is

$$
\boxed{
\mathfrak A_S
=\epsilon_S\,\kappa\,\Gamma[C_S],
\qquad
C_S=1-PBB^*.
}
\tag{5}
$$

Here \(\epsilon_S\) is the product of the elementary residue orientation signs. A forward attachment \(x=tv\) or \(uv\) contributes \(+1\); an inverse attachment \(x=v/t\) or \(v/u\) contributes \(-1\), with the logarithmic variable \(x\) integrated positively.

To prove (5), include the \(M\) Cartan factors before taking a residue. The complete internal product has character

$$
\mathfrak c^M\prod_{\{x,y\}\subset S}K(\chi_x/\chi_y)
=\kappa^M\,\Gamma[-PBB^*+M].
\tag{6}
$$

Each of the \(M-1\) scalar residues removes one \(\Gamma(1)\) factor and contributes \(\pm\kappa^{-1}\), since

$$
\lim_{z\to1}(1-z)\Gamma(z)=\kappa^{-1}.
$$

Removing those constant characters changes \(-PBB^*+M\) to \(-PBB^*+1\), proving the formula. This calculation uses the full pair product; estimating only the tree edges would lose its cancellations.

There are two equivalent ways to keep the original physical source. In the rational \(Q\)-kernel representation, the same residue is

$$
\epsilon_S\,\Lambda[PBB^*-1],
\qquad
\Lambda[H]=\prod_\gamma(1-\gamma)^{h_\gamma},
\tag{7}
$$

with the original \(e^{R_N}B_N\) evaluated on the complete captured alphabet and every spectator interaction retained. Formula (5) instead combines (7) with precisely the internal contribution of \(R_N\), including the \(M\) diagonal terms. The remaining source is exactly \(e^{R_N-R_{\mathrm{int},S}}B_N\), with every original cross term unchanged. One must not multiply (5) by an additional copy of \(e^{R_{\mathrm{int},S}}\).

Thus neither formula replaces the original collective filter, reconstructs a smaller-rank source, or changes the original-root Fourier trace.

## Positive Young compression

For a positive Young diagram \(\lambda\), the arm-leg identity gives

$$
T_\lambda
=\sum_{s\in\lambda}
\left(t^{a(s)+1}u^{-l(s)}
+t^{-a(s)}u^{l(s)+1}\right)
=B^*+tuB-PBB^*.
\tag{8}
$$

Consequently

$$
\boxed{
\mathfrak A_\lambda
=\kappa\,
\frac{\displaystyle\prod_{s\in\lambda}
\Gamma(t^{a(s)+1}u^{-l(s)})
\Gamma(t^{-a(s)}u^{l(s)+1})}
{\displaystyle
\Gamma(tu)
\prod_{s\ne(0,0)}
\Gamma(\chi_s^{-1})\Gamma(tu\chi_s)}.
}
\tag{9}
$$

All products are canceled algebraically before specialization. Formula (9) has \(2M\) numerator gamma factors and \(2M-1\) denominator gamma factors. It is the full-kernel counterpart of the rational hook activity.

Suppose the actual content annulus stays a fixed-temperature distance from reciprocal-gamma poles and every relevant hook numerator is separated from its first gamma pole by at least \(\epsilon_*\). Standard local gamma factorization then gives a regulator contribution of at most

$$
2M\log(1/\epsilon_*).
\tag{10}
$$

For \(\epsilon_*\ge N^{-c}M^{-c'}\), this is \(O(M\log N+M\log M)\). The remaining fixed-temperature gamma contribution must still be included in the physical source and kernel estimate.

The separation condition is substantive. At \(u=t\), individual hook factors can collide; the positive Young current must be grouped as prescribed in common-circle and outward-current. Equation (9) does not supply a termwise estimate at that collision and does not identify the cycle of a clipped mixed capture cluster.

## A skew ribbon with quadratic factor count

Let

$$
S_n=\{(n-j-1,j),(n-j,j):0\le j<n\},
\qquad M=2n.
\tag{11}
$$

This connected skew ribbon is generated from one endpoint by alternating inverse-\(t\) and forward-\(u\) attachments. Every new point has exactly one occupied scalar neighbor. The displacement between any two distinct points has opposite coordinate signs or lies on one axis, so no pair has displacement \((1,1)\) or \((-1,-1)\). There is no internal wheel zero, and every prescribed generic attachment residue is nonzero.

Set \(v=u/t\) and

$$
T_n(v)=\sum_{j=-n+1}^{n-1}(n-|j|)v^j.
$$

The irrelevant translation of the alphabet cancels in \(BB^*\), and

$$
BB^*=(1+t)(1+t^{-1})T_n(v).
$$

Direct multiplication gives

$$
C_{S_n}
=1+
\left[
-t^{-1}+(v-1)+t(1+v)+t^2(1-v)-t^3v
\right]T_n(v).
\tag{12}
$$

The five \(t\)-degree layers in (12) are disjoint Laurent layers in the independent variables \(t,v\). The \(t^1\) layer has positive coefficient mass \(2n^2\). Each of the \(t^0\) and \(t^2\) layers has positive mass \(n\), after the added constant cancels the constant character. Hence

$$
\boxed{
\sum_\gamma(C_{S_n})_\gamma^+
=2n^2+2n=\frac{M^2}{2}+M,
}
\tag{13}
$$

while its negative coefficient mass is \(2n^2+2n-1\). Thus no linear bound on the total gamma-factor count holds for all connected skew residues.

This first example does not give a quadratic light-pole loss at the common cubic phase. Its quadratic numerator layer tends to \(\Gamma(t)^{2n^2}\), which is heavy there. The near-identity layer is

$$
(v-1)T_n(v)+1
=\sum_{j=1}^{n}v^j-\sum_{j=1}^{n-1}v^{-j},
\tag{14}
$$

and has net color-confluence pole order only one. Total factor count and light-divisor order must therefore be distinguished.

## A skew ribbon with quadratic color order

A different ribbon removes that possible generalization. Start at \((0,0)\) and repeat the step sequence

$$
u,\quad u,\quad t^{-1},\quad t^{-1}
\tag{15}
$$

exactly \(a\) times, including the final endpoint. Its character is

$$
B_a
=\left(1+u+u^2+t^{-1}u^2\right)
\sum_{r=0}^{a-1}(u/t)^{2r}
+(u/t)^{2a},
\qquad M=4a+1.
\tag{16}
$$

After a lattice translation, this is the connected skew diagram

$$
\lambda=(2a+1,2a+1,2a+1,2a-1,2a-1,\ldots,3,3),
$$

$$
\mu=(2a,2a,2a-2,2a-2,\ldots,2,2,0).
\tag{17}
$$

Adjacent rows overlap in one box and the shape contains no \(2\times2\) square. The monotone path argument used for (11) again shows that every generic attachment is a nonzero simple scalar residue. There are \(2a\) inverse steps, so its total logarithmic orientation sign is \(+1\).

For an arbitrary lattice alphabet, let

$$
n_j=\#\{(i,k)\in S:i+k=j\}.
$$

At \(u=t=s\), the gamma factors which approach argument one are precisely the degree-zero part of \(C_S\), provided \(s\) avoids the additional finite set of scalar resonances. Their net pole order is

$$
h_S
=1-\sum_jn_j^2
+2\sum_jn_jn_{j+1}
-\sum_jn_jn_{j+2}.
\tag{18}
$$

The generic constant coefficient of \(C_S\) is already zero by (4); thus no factor in this calculation was identically \(\Gamma(1)\) before confluence. Each nonconstant degree-zero monomial approaches one linearly in \(u/t-1\).

For (16), the three nonzero diagonal populations are

$$
(n_0,n_1,n_2)=(a+1,\,2a,\,a).
$$

Substitution into (18) yields

$$
\boxed{
h_{S_a}=a^2+a=\Theta(M^2).
}
\tag{19}
$$

At generic \(s\) and generic spectator data, the leading coefficient is nonzero. The full internal physical activity therefore has a pole of exactly this order at \(u=t\). The physical exponential source does not remove it termwise: it is holomorphic and nonvanishing on the thin ratio annulus.

The phase support of this example is compatible with three short physical arcs near the cubic phase. Its original level-zero sites are \((u/t)^{2r}\), \(0\le r\le a\), while the other levels lie near the positive and negative scalar phases. Choosing the color-phase difference sufficiently small places all these sites within the arcs. A common real rotation centers the level-zero angles and gives zero sum of their real representatives. This observation prevents exclusion by phase support alone. It does not prove that the specified iterated residue has a nonzero coefficient in the completed clipped mean current.

## Implication for the completed current

The examples establish the following distinctions.

* Positive Young grouping yields the exact linear hook count (9), but it needs the corresponding grouped cycle.
* A nonzero mixed-direction residue need not be positive Young. Even a connected skew ribbon can have a quadratic color pole after full-kernel cancellation.
* Consequently a claim of one color derivative per general fused cluster is false at the level of individual mixed residue activities.
* Normalized source jets of order \(O(D^2)\) still cost only \((C/\beta)^{O(D^2)}\) on the actual fixed source tube, as in mixed-core-source. The number and coefficients of the current's jets, and their action on clipping faces, are separate requirements.

A simple complete axis and one color derivative do give a local endpoint pole of order at most two. Several such axes retain their full mutual interaction; independent axis estimates do not show that every endpoint pair remains of order at most two after the complete color grouping.

There is also a precise issue with the same-side Vandermonde. For two \(t\)-axes of lengths \(A,B\), first specialize the meromorphic cross interaction to \(u=t=s\), away from its divisors. Double telescoping gives

$$
\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}K(s^{i-j}z)
=
\frac{
\Gamma(zs^{A+1-B})\Gamma(zs)
\Gamma(z^{-1}s^{B+1-A})\Gamma(z^{-1}s)}
{
\Gamma(zs^{1-B})\Gamma(zs^{A+1})
\Gamma(z^{-1}s^{1-A})\Gamma(z^{-1}s^{B+1})}.
\tag{20}
$$

For \(A=B=L\ge2\) and generic \(s\), the right side has a finite nonzero limit at \(z=1\). For \(L=1\), in contrast, the two reciprocal factors \(\Gamma(z)^{-1}\Gamma(z^{-1})^{-1}\) supply the usual quadratic zero. Thus the fused row anchors do not retain an automatic Vandermonde square uniformly through color confluence. The specializations \(z\to1\) and \(u\to t\) need not commute for an ungrouped row pair.

Equation (20) is not a statement about the fully color-grouped current. Such grouping might restore an appropriate numerator or boundary cancellation. It shows why that restoration needs proof: retaining all pair factors of each individual axis is insufficient. The squared-Cauchy packet estimate applies once its actual numerator and pair-pole factor have been established.

No contour identity has been altered here. The original \(e^{R_N}B_N\), all remaining pair factors, the actual clipped faces and the real original-root Fourier variable are retained. The unresolved global step is whether the completed clipped current recombines the mixed ribbons into a controlled Young or determinant current, or whether their higher normalized jets admit a direct signed endpoint estimate with the required coefficient bound.
