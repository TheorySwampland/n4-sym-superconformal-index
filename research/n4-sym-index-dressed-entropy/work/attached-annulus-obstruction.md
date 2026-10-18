# Attached annulus obstruction

Date: 2026-10-18. A product of ordinary annular contour differences does not isolate the fully attached residue current, even for two auxiliary variables and one retained root in the one-scalar model. The discrepancy depends on the symmetric source and cannot be repaired by a universal normalization. This is a counterexample to that particular cycle proposal, not to the canonical attached current in [double-scalar-attached-current.md](double-scalar-attached-current.md).

## Exact test

Set the scalar parameter to $q=2$, fix the retained root at $1$, and use

$$
Q(z)=\frac{(1-z)(1-z^{-1})}{(1-2z)(1-2z^{-1})}
=\frac{(z-1)^2}{(2z-1)(z-2)},
\qquad
K(x,y)=Q(x/y)Q(x)Q(y).
$$

Let $T_i$ and $T_o$ be the positively oriented circles of radii $11/10$ and $10$. Define

$$
I_{ab}[F]=\oint_{T_a}\oint_{T_b}
K(x,y)F(1,x,y)\frac{dx}{2\pi ix}\frac{dy}{2\pi iy},
\qquad a,b\in\{i,o\}.
$$

All four product tori avoid poles. Their radii also separate every depth-two positive content from the inner and outer boundaries. The proposed annular product is

$$
\Delta^{\otimes2}[F]=I_{oo}[F]-I_{io}[F]-I_{oi}[F]+I_{ii}[F].
$$

The desired fully attached, auxiliary-labeled current is

$$
J_+[F]=
\underset{y=4}{\operatorname{Res}}\,
\underset{x=2}{\operatorname{Res}}
K(x,y)F(1,x,y)\frac{dx}{x}\frac{dy}{y}
+
\underset{x=4}{\operatorname{Res}}\,
\underset{y=2}{\operatorname{Res}}
K(x,y)F(1,x,y)\frac{dy}{y}\frac{dx}{x}.
$$

There is one positive three-box chain, with two auxiliary label assignments. Since

$$
\underset{z=2}{\operatorname{Res}}Q(z)\frac{dz}{z}=\frac16,
\qquad Q(4)=\frac9{14},
$$

its unlabeled coefficient is $C_3=1/56$ and $J_+[F]=F(1,2,4)/28$ for symmetric $F$.

Consider the two symmetric sources $F_0=1$ and
$F_1(z_0,z_1,z_2)=(\sum_a z_a)(\sum_a z_a^{-1})$. Both are homogeneous of total degree zero and holomorphic on the required product annulus. Direct residues give

| Source | $I_{ii}$ | $I_{io}=I_{oi}$ | $I_{oo}$ | $\Delta^{\otimes2}$ | $J_+$ |
| --- | --- | --- | --- | --- | --- |
| $F_0$ | $1/28$ | $1/12$ | $1/12$ | $-1/21$ | $1/28$ |
| $F_1$ | $1/16$ | $13/48$ | $13/48$ | $-5/24$ | $7/16$ |

Thus the two ratios $\Delta^{\otimes2}/J_+$ are $-4/3$ and $-10/21$. Dividing both currents by $2!$, or reversing the orientation of both contour differences, does not alter this failure.

## Residue verification

The values in the table require only ordinary rational residues. Integrating $x$ first, the enclosed poles are

| Product torus | Enclosed $x$ poles |
| --- | --- |
| $ii$ | $0,1/2,y/2$ |
| $io$ | $0,1/2$ |
| $oi$ | $0,1/2,2,2y,y/2$ |
| $oo$ | $0,1/2,2,y/2$ |

After summing these residues, integrate the resulting rational function of $y$ on the stated inner or outer circle. For example, the $ii$ functions, including the remaining $1/y$ factor, are

$$
H_{ii,0}(y)=
\frac{(y-1)^2(2y^2-11y+2)}{6y(y-4)(y-2)(2y-1)(4y-1)},
$$

$$
H_{ii,1}(y)=
-\frac{5(y-1)^2(y^2+8y+1)}{12y(y-4)(y-2)(2y-1)(4y-1)}.
$$

Their residues at $y=0,1/4,1/2$ give the first column of the table. The other columns follow from the same listed pole rule; in particular, mixed inner/outer tori introduce auxiliary inverse poles. Those poles are the reason that the free-component cancellation heuristic does not identify this product cycle with the selected attached current.

The calculation does not decide whether the separate maximal-codimension sector of a simultaneous outward frontier deformation is jointly holomorphic. A proof of that property needs an intrinsic projection or an explicit correction class beyond the ordinary product of annular differences.
