# Deficit-three endpoint fiber

Date: 2026-10-20. The complete Abel–Goncharov current has a nonzero endpoint-fiber jump under common outward auxiliary translation. At deficit three, its first inner-circle slice is exactly a normalized deficit-two current; the polynomial coefficients do not cancel that slice. A four-box row gives an explicit nonzero simple endpoint residue. Independently, the full endpoint-fiber period starts nonzero and becomes zero after every root pole lies below the translated inner circle. These are statements about the complete current, including its signed coefficients and Haar zeros. They do not imply that two oppositely oriented endpoint contributions remain nonzero after a physical core integral. The deductions await independent review.

The annular polynomial is defined in [double-scalar-annular-current.md](double-scalar-annular-current.md), and the relative endpoint issue arises in the common auxiliary translation of [double-scalar-cubic-current.md](double-scalar-cubic-current.md#common-auxiliary-translation).

## Endpoint fiber

Use

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad c=\frac{1-tu}{(1-t)(1-u)},
\qquad R_q=\operatorname{Res}_{z=q}Q(z)\frac{dz}{z}.
\tag{1}
$$

Fix a root endpoint $\zeta$ with $|\zeta|=1$. Initially take generic exterior scalars and radii satisfying

$$
1<q_{\min}\le|t|,|u|\le q_{\max},\qquad
q_{\min}^{-1}<R_-<1<R_0,\qquad
R_j>q_{\max}R_{j-1}\quad(1\le j\le3).
\tag{2}
$$

Let $b_s$ be the positively oriented circle of radius $e^sR_-$, let $c_{j,s}$ have radius $e^sR_j$, and put $A_{j,s}=c_{j,s}-b_s$. The common translation parameter lies in $0\le s\le H$, where

$$
e^HR_->q_{\max}.
\tag{3}
$$

Assume the symmetric source $F(z_0,z_1,z_2,z_3)$ is holomorphic on a neighborhood of every required source configuration from the initial to the terminal product annulus. In particular it is holomorphic with $z_0=\zeta$ and $e^sR_-\le|z_j|\le e^sR_3$. At small scalar radial gaps, (2)–(3) fit in a fixed source annulus of width proportional to $\beta$, with $H$ of that order.

The raw endpoint-fiber period is

$$
E(s;\zeta,F)=\frac1{3!}
\int_{P_3(A_{1,s},A_{2,s},A_{3,s})}
\prod_{i<j}Q(x_i/x_j)
\prod_{i=1}^3Q(x_i/\zeta)
F(\zeta,X)\,d\mu(X),
\qquad d\mu(x)=\frac{dx}{2\pi ix}.
\tag{4}
$$

At the initial endpoint, the complete annular-current identity gives

$$
E(0;\zeta,F)=a_3^{(1)}[F](\zeta)
=\sum_{\lambda\vdash4}C_\lambda F(\zeta\chi_\lambda),
\qquad A_\lambda=c^4C_\lambda.
\tag{5}
$$

Here $\chi_\lambda$ includes the root content $1$, and the canonical $3!$ auxiliary labelings have already canceled the factor in (4).

At the terminal endpoint, all root poles $t\zeta,u\zeta,\zeta/t,\zeta/u$ lie strictly below the inner circle. Therefore

$$
G_\zeta(X)=\prod_iQ(x_i/\zeta)F(\zeta,X)
\tag{6}
$$

is a symmetric holomorphic auxiliary source on the terminal annulus. Apply the complete annular identity with no original root. Its attached current at positive deficit is zero: there is no root to which a positive Young diagram can attach. Consequently

$$
\boxed{\quad E(H;\zeta,F)=0.\quad}
\tag{7}
$$

The conclusion uses the whole polynomial $P_3$, not a claim that its individual annular products vanish.

Under common translation, every auxiliary ratio is fixed, so no free-pair scalar divisor crosses a product torus. The outer circles start outside every root pole and move farther out. Thus the change from (5) to (7) is supplied by the root-pole crossings of the inner-circle factors. If (5) is nonzero, the endpoint fiber has a nonzero total Leray-residue jump. In particular, the whole translated current cannot be transported relative to this fixed endpoint without the corresponding correction current.

## First endpoint slice

For formal contour symbols $b,c_1,\ldots,c_D$, the Abel–Goncharov translation identity implies

$$
\boxed{
\frac{\partial}{\partial b}
P_D(c_1-b,\ldots,c_D-b)
=-D\,P_{D-1}(c_1-b,\ldots,c_{D-1}-b).
}
\tag{8}
$$

Indeed, apply the translation formula from the annular-current note to an additional common shift $h$ and differentiate at $h=0$. At deficit three, this can also be checked directly from

$$
P_3=6A_1A_2A_3-3A_1A_3^2-3A_2^2A_3+A_3^3,
\qquad
P_2=2A_1A_2-A_2^2.
\tag{9}
$$

After the original normalization $1/3!$, the coefficient of one inner-circle crossing is therefore $-P_2/2!$.

For an explicit simple crossing, assume $1<|t|<|u|$, with generic phases and no coincident pole values. The first forward root pole encountered by the inner circle is $x=t\zeta$, at

$$
s_t=\log(|t|/R_-).
\tag{10}
$$

Taking its residue in (4), and retaining the full remaining source and kernel, gives the jump

$$
\boxed{
\begin{aligned}
E(s_t+;\zeta,F)-E(s_t-;\zeta,F)
={}&-\frac{R_t}{2!}
\int_{P_2(A_{1,s_t},A_{2,s_t})}
Q(y_1/y_2)\\
&\times\prod_{j=1}^2Q(y_j/\zeta)Q(y_j/(t\zeta))
F(\zeta,t\zeta,Y)\,d\mu(Y).
\end{aligned}
}
\tag{11}
$$

The remaining circles at $s_t$ have their limiting pole-free interpretation. At $y=t\zeta$, the double diagonal zero of $Q(y/(t\zeta))$ cancels the simple root pole of $Q(y/\zeta)$, so this point is removable. Terms capturing two auxiliaries at the same simple root pole vanish for the same reason. Equation (8) therefore supplies the complete crossing coefficient, without an omitted multiple-occupancy term.

The seed after the residue is the two-box row $\{\zeta,t\zeta\}$. Its positive addable corners are $t^2\zeta$ and $u\zeta$, both outside the remaining inner circle. Its inverse candidates are inside that circle or are canceled occupied points. The outer levels in (2) still have the required strict forward nesting. Thus the remaining $P_2$ is exactly the positive two-box completion current of this seed, and the complete jump is

$$
E(s_t+;\zeta,F)-E(s_t-;\zeta,F)
=-\sum_{\substack{\lambda\vdash4\\\lambda_1\ge2}}
C_\lambda F(\zeta\chi_\lambda).
\tag{11'}
$$

Equivalently, after this crossing and before the $u\zeta$ crossing, the only surviving positive diagram is the pure $u$ column. The excluded first $t$ box prevents every other positive diagram; a proposed mixed descendant without that southwest box is canceled by the wheel zero. In particular, the four-box row term in the jump has the coefficient

$$
-C_{(4)}F(\zeta,t\zeta,t^2\zeta,t^3\zeta),
\qquad
C_{(4)}=R_t^3Q(t^2)^2Q(t^3).
\tag{12}
$$

To verify the coefficient, the first child contributes $R_t$; the next child contributes $R_tQ(t^2)$; and the final child contributes $R_tQ(t^2)Q(t^3)$. The minus sign in (12) is the inner-boundary sign in (11). At generic scalars the product is nonzero. This is a simple endpoint crossing with a nonzero completed auxiliary residue, rather than an isolated unanchored auxiliary pole.

## Nonzero source

The five size-four Young alphabets are

$$
\begin{array}{c|c}
\lambda&\chi_\lambda\\\hline
(4)&(1,t,t^2,t^3)\\
(3,1)&(1,t,t^2,u)\\
(2,2)&(1,t,u,tu)\\
(2,1,1)&(1,t,u,u^2)\\
(1,1,1,1)&(1,u,u^2,u^3).
\end{array}
\tag{13}
$$

For generic fixed scalars, the five sums $h_\lambda=\sum_{\chi\in\chi_\lambda}\chi$ are distinct. The symmetric polynomial

$$
F_\zeta(Z)=
\prod_{\substack{\lambda\vdash4\\\lambda\ne(4)}}
\frac{p_1(Z)-\zeta h_\lambda}
{\zeta h_{(4)}-\zeta h_\lambda}
\tag{14}
$$

equals one on the row alphabet at $\zeta$ and zero on every other alphabet in (13). It is an allowed holomorphic source at the fixed generic parameter point. Equations (5), (11), and (12) give

$$
E(0;\zeta,F_\zeta)=C_{(4)}\ne0,
\qquad
E(s_t+;\zeta,F_\zeta)-E(s_t-;\zeta,F_\zeta)=-C_{(4)}.
\tag{15}
$$

Thus the nonzero slice survives the complete $P_3$ combination. No cancellation with another size-four shape can remove it for arbitrary symmetric holomorphic sources.

Even the constant source has a nonzero full endpoint fiber. The exact activity sum is

$$
\boxed{
\sum_{\lambda\vdash4}A_\lambda
=\frac{1-t^4u^4}{(1-t^4)(1-u^4)}
=c(t^4,u^4).
}
\tag{16}
$$

One finite algebraic verification retains every canceled corner factor as follows. Put $R=R_t$, $S=R_u$, and

$$
D_0=\left.\frac{d}{d\log z}Q(z)\right|_{z=tu}
=\frac{(1-tu)(1-(tu)^{-1})(1-t^2u^2)}
{(1-t^2u)(1-u^{-1})(1-tu^2)(1-t^{-1})}.
\tag{17}
$$

The five raw activities are

$$
\begin{aligned}
C_{(4)}&=R^3Q(t^2)^2Q(t^3),\\
C_{(3,1)}&=R^2S\,Q(t^2)Q(u/t)Q(u/t^2),\\
C_{(2,2)}&=R^2S^2Q(t/u)D_0,\\
C_{(2,1,1)}(t,u)&=C_{(3,1)}(u,t),\\
C_{(1,1,1,1)}(t,u)&=C_{(4)}(u,t).
\end{aligned}
\tag{18}
$$

The square uses the single zero of $Q(z)$ at $tu$ against the two parent poles, giving $D_0$. Substitution of (1) into $c^4\sum C_\lambda$ and cancellation gives (16). Therefore

$$
E(0;\zeta,1)=c^{-4}c(t^4,u^4)\ne0
\tag{19}
$$

at generic exterior parameters near the cubic phase, independently of $\zeta$. With the physical auxiliary factor $c^3$, the value is $c^{-1}c(t^4,u^4)$; its rational continuation tends to one at $t=u=\omega$. This last observation concerns the summed rational activity, not a specialization of singular individual contour terms at the cubic point.

## Relative endpoint scope

Equations (7), (11), and (15) show that the complete annular polynomial does not remove the fixed-endpoint obstruction in the common auxiliary translation. The missing term is a genuine relative endpoint current. Moving the endpoint, retaining its crossing tube, or providing a closed-core completion are possible repairs; the present calculation does not choose among them.

An arc has two endpoints with opposite boundary orientations. For one retained root and a common-scale-invariant source, the endpoint-fiber values can agree; in particular (19) is independent of the endpoint. Such paired contributions can cancel after additional integration. Therefore a nonzero one-endpoint fiber alone is not a proof of a nonzero net physical correction. For unrestricted symmetric holomorphic sources, interpolation as in (14), applied to the finite alphabet sets at both endpoints, can isolate the row at one endpoint and annihilate every alphabet at the other. There is consequently no universal two-endpoint cancellation as an operator on that source class.

With an additional retained root, even a ratio-dependent constant source has a nonconstant endpoint fiber through the genuine near-central root-merger divisor described in [double-scalar-deficit-three-root-endpoint.md](double-scalar-deficit-three-root-endpoint.md). That separate fact prevents a pointwise extension of the one-root cancellation to arbitrary retained-core data. Neither calculation proves that the final integrated physical endpoint correction is nonzero, or supplies its required uniform norm. The unresolved task is to retain and regroup these endpoint currents with the signed core and its physical source.
