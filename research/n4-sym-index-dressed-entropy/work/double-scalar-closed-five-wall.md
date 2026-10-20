# Closed five-wall scalar current

Date: 2026-10-20. The exact one-core scalar integral has a removable mixed product wall and genuine same-scalar composite and outgoing walls. A positively oriented external contour enclosing precisely these five sites has a nonzero integral already for the constant symmetric source. Thus there is no universal cancellation of these five scalar currents. This does not decide the full physical source or a sum containing further sector currents. The deduction awaits independent review.

The wall interpretation comes from [Mixed external wall](double-scalar-mixed-external-wall.md). The two-core product-wall capture is treated separately in [Closed scalar square current](double-scalar-closed-square-current.md). This note fixes one global meromorphic branch for the one-core integral, rather than combining local residues from unrelated contour prescriptions.

## Convention

Let $t,u$ be generic complex scalars with $|t|,|u|>1$, and put
$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$
Here generic excludes coincident pole sites and the vanishing denominators in the formulas below. The individual scalar residues assume $t\ne u$. With the convention $r_s=\operatorname{Res}_{z=s}Q(z)\,dz/z$,
$$
\begin{aligned}
r_t&=\frac{(1-t)(1-u)(1-t^2u)}{(1+t)(u-t)(1-tu)},\\
r_u&=\frac{(1-t)(1-u)(1-tu^2)}{(1+u)(t-u)(1-tu)},\\
r_{1/t}&=-r_t,\qquad r_{1/u}=-r_u.
\end{aligned}
\tag{2}
$$
The inverse relation follows from $Q(z^{-1})=Q(z)$. Every core circle and external boundary circle below has positive, counterclockwise orientation. External residues refer to the differential $H(w)\,dw/w$.

For a symmetric polynomial $F(z_1,z_2,z_3)$, define the physical initial germ by
$$
H_F(w)=Q(w)\oint_{|x|=1}Q(x)Q(x/w)F(1,w,x)\frac{dx}{2\pi i x},
\qquad |w|=1.
\tag{3}
$$
Take generic $w$ on this circle. Polynomiality gives a transparent global branch formula. The local contour identities also hold for sources holomorphic on the neighborhoods swept by their contours.

## Global branch

On the initial core circle, the four nonzero enclosed poles are $t^{-1},u^{-1},w/t,w/u$. The poles $t,u,wt,wu$ are outside. Since $Q(0)=1$, the origin contributes $F(1,w,0)$. Therefore
$$
\boxed{
\begin{aligned}
H_F(w)=Q(w)\bigl[&F(1,w,0)\\
&-r_t\{Q(tw)F(1,w,t^{-1})+Q(w/t)F(1,w,w/t)\}\\
&-r_u\{Q(uw)F(1,w,u^{-1})+Q(w/u)F(1,w,w/u)\}\bigr].
\end{aligned}
}
\tag{4}
$$
The right side is rational in $w$ for polynomial $F$ and specifies a single global meromorphic continuation of (3). It continues the moving inner poles even when a fixed geometric unit circle would cease to enclose them. Replacing this continuation by an unmodified geometric circle after a crossing would define a different quantity.

For a source known only on an annulus, the origin evaluation in (4) is not justified. One instead retains a residual bulk contour and the finitely many crossed-pole evaluations. The constant source used below avoids this issue.

The apparent quotient poles at $w=t/u,u/t$ cancel in (4). For example, at $w=t/u$, the potentially singular terms with $Q(uw)$ and $Q(w/t)$ evaluate the source at the same tuple $(1,t/u,u^{-1})$ and have opposite residues $-r_ur_t$ and $+r_tr_u$. This cancellation does not require source symmetry.

## Circle deformation

The sign and the opposite-side pinch can also be seen without closing the contour through the origin. Suppose first that $|t|=|u|=r>1$ and $|w|$ is just below $r^2$. Choose actual circle radii satisfying
$$
\frac{|w|}{r}<\rho<r<R<|w|r.
\tag{5}
$$
The moving poles $w/t,w/u$ are inside both circles. The fixed poles $t,u$ lie between them, and $wt,wu$ remain outside. Continuing the physical germ to the inner circle and expanding it gives
$$
\begin{aligned}
H_F(w)={}&Q(w)\oint_{|x|=R}Q(x)Q(x/w)F(1,w,x)\frac{dx}{2\pi i x}\\
&-r_tE_t(w)F(1,w,t)-r_uE_u(w)F(1,w,u),
\end{aligned}
\tag{6}
$$
where
$$
E_t(w)=Q(w)Q(t/w)
=\frac{(w-1)(w-t)(w-t^2u)(w-(tu)^{-1})}{(w-u)(w-t/u)(w-t^2)(w-t^{-1})},
\tag{7}
$$
and $E_u$ is obtained by exchanging $t,u$. The minus signs follow from $\oint_\rho=\oint_R-\sum\operatorname{Res}$.

Thus one core gives a bulk term and two possible single captures; it cannot give a double capture. The bulk contour stays away from the pinching locations as $w\to tu$. Each capture remains finite there because the zero of $Q(w)$ cancels its simple pole. Unequal scalar moduli can require sequential contour deformations; equation (4) fixes that continuation directly.

## Local residue

Put
$$
\kappa=\frac{(t-1)(u-1)(t^2u^2-1)}{(t+1)(u+1)(t-u)^2}.
\tag{8}
$$
At the mixed product wall,
$$
\operatorname{Res}_{w=tu}H_F(w)\frac{dw}{w}=0,\qquad
H_F(tu)=\kappa\{F(1,tu,t)+F(1,tu,u)\}.
\tag{9}
$$
A finite nonzero product-wall value is therefore not a product-wall residue.

The two same-scalar composite residues are
$$
\begin{aligned}
\mathcal R_{t^2}&=-r_t^2Q(t^2)F(1,t^2,t),\\
\mathcal R_{u^2}&=-r_u^2Q(u^2)F(1,u^2,u).
\end{aligned}
\tag{10}
$$
For example, the moving factor $Q(w/t)$ in (4) has logarithmic residue $r_t$ at $w=t^2$ and coefficient $-r_tQ(w)$, fixing the sign.

For the outgoing walls, choose a common core radius with
$$
\max(|t|^{-1},|u|^{-1})<\rho_0<\min(1,|t/u|,|u/t|).
\tag{11}
$$
Such a radius exists in the example below. Then
$$
\begin{aligned}
\mathcal R_{1/t}&=-r_t\oint_{|x|=\rho_0}Q(x)Q(tx)F(1,t^{-1},x)\frac{dx}{2\pi i x},\\
\mathcal R_{1/u}&=-r_u\oint_{|x|=\rho_0}Q(x)Q(ux)F(1,u^{-1},x)\frac{dx}{2\pi i x}.
\end{aligned}
\tag{12}
$$
The exact fused kernel is
$$
Q(x)Q(tx)=\frac{(x-1)(x-tu)(tx-1)(t^2u x-1)}{(x-t)(tx-u)(t^2x-1)(ux-1)}.
\tag{13}
$$
Its nonzero inner poles under (11) are $t^{-2}$ and $u^{-1}$; $t$ and $u/t$ are outside. For polynomial sources, closing this contour also gives
$$
\mathcal R_{1/t}
=-r_t\bigl[F(1,t^{-1},0)-r_tQ(t^2)F(1,t^{-1},t^{-2})-r_uQ(t/u)F(1,t^{-1},u^{-1})\bigr],
\tag{14}
$$
with the exchanged formula for $\mathcal R_{1/u}$. This agrees directly with the residue of (4), so all five formulas concern the same global branch.

## Constant source

Take $F=1$. This source is symmetric, entire, and invariant under common scaling of all three roots. Equation (13) gives
$$
I_t=1-r_tQ(t^2)-r_uQ(t/u),\qquad
I_u=1-r_uQ(u^2)-r_tQ(t/u).
\tag{15}
$$
Thus the sum of the five positively oriented local residues is
$$
\begin{aligned}
\mathcal S
&=\mathcal R_{1/t}+\mathcal R_{1/u}+\mathcal R_{t^2}+\mathcal R_{tu}+\mathcal R_{u^2}\\
&=-r_t-r_u+2r_tr_uQ(t/u)\\
&=\frac{(t-1)(u-1)(tu+1)}{(t+1)(u+1)(tu-1)}\\
&\quad+\frac{2(t-1)^2(u-1)^2(t^2u-1)(tu^2-1)}{(t^2-u)(u^2-t)(tu-1)^2}.
\end{aligned}
\tag{16}
$$
The same-scalar composite contributions cancel the corresponding terms in the outgoing residues, but the terms on the last two lines remain. The simplification uses
$$
Q(t/u)=-\frac{(t-u)^2(t+1)(u+1)}{(t^2-u)(u^2-t)}.
$$
Equation (16) is not identically zero: it equals $9221/1050$ at $t=2,u=3$. Its grouped rational continuation also has the nonzero cubic limit
$$
\lim_{t,u\to\omega}\mathcal S=-i\sqrt3,\qquad \omega=e^{2\pi i/3}.
\tag{17}
$$
This is a limit of the grouped expression; it does not assign the separate divergent scalar residues at color confluence.

## Concrete closed cycle

For scalars strictly outside the unit circle in the cubic phase region, set
$$
t=\frac{11}{10}\omega,\qquad u=\frac{23}{20}\omega,\qquad
\rho_0=\frac{47}{50}=0.94.
\tag{18}
$$
Condition (11) holds because
$$
\frac{10}{11}<\frac{47}{50}<\frac{22}{23}<1<\frac{23}{22}.
$$
Choose the positively oriented external circle
$$
\Gamma:\quad w=\frac{11}{10}\omega^2+\frac14e^{i\theta},\qquad 0\le\theta\le2\pi.
\tag{19}
$$
Its interior contains the five candidate wall sites
$$
t^{-1}=\frac{10}{11}\omega^2,\quad
u^{-1}=\frac{20}{23}\omega^2,\quad
t^2=\frac{121}{100}\omega^2,\quad
tu=\frac{253}{200}\omega^2,\quad
u^2=\frac{529}{400}\omega^2.
$$
All five have distance less than $1/4$ from the center. The other possible denominator sites of (4) lie on the positive real ray or the $\omega$ ray, outside $\Gamma$. In particular, the quotient sites are near $1$ and cancel as explained above. The mixed product site inside $\Gamma$ is removable by (9). There are no other poles in this external neighborhood.

Consequently the residue theorem gives the exact closed-contour result
$$
\begin{aligned}
\oint_\Gamma H_1(w)\frac{dw}{2\pi i w}
=\mathcal S
={}&-\frac{76118244956932835846409819}{116563336085240803238534600}\\
&-i\sqrt3\,\frac{104301258395659299454569269}{116563336085240803238534600}\\
\simeq{}&-0.6530204737900505-1.549844787408468\,i\ne0.
\end{aligned}
\tag{20}
$$
The exact real part and imaginary part divided by $\sqrt3$ are the two rational coefficients in (20). They follow by substitution into (16); rational symbolic simplification used SymPy through the command uv run --with sympy python.

## Scope

This is a noncancellation theorem for the explicitly defined one-core scalar functional and the positively oriented five-site contour (19). It also gives the five local residue formulas with a general polynomial source retained.

An arbitrary symmetric holomorphic source need not be invariant under common scaling. A counterexample drawn only from that larger source class would not settle a scaling-invariant subclass. The present witness $F=1$ does satisfy common-scaling invariance, so both symmetry alone and symmetry together with that invariance are insufficient to force the five-current sum to vanish.

The physical source contains additional analytic factors and trace information. This result does not establish noncancellation for that special physical source, does not exclude cancellation after further sector currents are added, and does not provide a growing-rank estimate. A proposed physical cancellation must specify its full source, contour orientation, and additional sector terms; it cannot follow solely from the scalar kernel and source symmetry used here.
