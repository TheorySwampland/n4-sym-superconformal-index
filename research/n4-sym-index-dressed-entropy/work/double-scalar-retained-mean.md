# Double scalar retained mean

Date: 2026-10-18. A geometric cut made after the pointwise broad-contour identity gives an exact retained-mean chart with a fixed real trace-zero core and an independent marked interval. This note proves its injectivity, measure, and three-box normalization. The signed boundary-pole estimate then gives exponential suppression of this compact inverse-axis contribution for the physical regular source. It does not identify this chart with the pushforward of an earlier compact box, prove a sparse cover of its complement, or deform the complete integration cycle.

The pointwise identity and inverse three-box term are (10)–(11) of [double-scalar-deficit-two-cycle.md](double-scalar-deficit-two-cycle.md). The source below is the full ratio-dependent source, including its scalar dependence and all interactions with the external boxes. The coarea calculation does not replace that source by its regular part or its modulus.

## Chart

Let $n\ge1$, $N=n+3$, and $r=n+1=N-2$. There are $n$ retained singleton roots and one marked root. Fix $0<L<1/4$ and put

$$
I=[-L,L],\qquad
H=\left\{\xi\in\mathbb R^n:\sum_{i=1}^n\xi_i=0\right\},
\qquad T_0=H\cap I^n.
\tag{1}
$$

The real chart is

$$
c\in\mathbb R/\mathbb Z,\qquad \xi\in T_0,\qquad a\in I,
\qquad
v_i=e^{2\pi i(c+\xi_i)},\quad
v_0=e^{2\pi i(c+a)}.
\tag{2}
$$

Here $c$ is the retained mean modulo one. It is unrelated to the scalar activity

$$
c_{\mathrm{sc}}=\frac{1-tu}{(1-t)(1-u)}.
\tag{3}
$$

The map (2) is injective. Indeed, for two representations choose real lifts of $c,c'$. Equality of the retained roots gives integers $k_i$ with $c'-c+\xi_i'-\xi_i=k_i$. Their differences have absolute value at most $4L<1$, so all $k_i$ are equal. Summing the trace-zero coordinates gives $c'-c=k_i\in\mathbb Z$ and then $\xi'=\xi$. Equality of the marked roots gives $a'-a\in\mathbb Z$; its absolute value is at most $2L<1$, so $a'=a$. No rank-dependent multiplicity occurs.

For each possible marked label $j$, let $\chi_j$ be the indicator of this image, using the other $n$ roots as the retained roots. These indicators are permutation equivariant and independent of the scalar color $q\in\{t,u\}$. First apply the pointwise broad identity with the full symmetric source, then isolate the marked $E_{j,q}$ summand, and only then split that summand exactly as

$$
\sum_{j,q}\int E_{j,q}
=\sum_{j,q}\int\chi_j E_{j,q}
+\sum_{j,q}\int(1-\chi_j)E_{j,q}.
\tag{4}
$$

The second integral is retained. The indicator distinguishes the marked root and is not symmetric under an exchange of a root and an auxiliary box; it is therefore not promoted to a new fully symmetric source in the preceding current identity. The direct split in (4) requires no such symmetry. A sparse cover or estimate of the complement remains to be supplied. The cut does not by itself justify moving a translated root contour or discarding an outgoing merger.

## Measure and trace

Let $dH_{n-1}(\xi)$ be Euclidean Hausdorff measure on $H$, with counting measure at its single point when $n=1$. For $y_0=c+a$ and $y_i=c+\xi_i$, the exact measure is

$$
dy_0\cdots dy_n
=\sqrt n\,dc\,dH_{n-1}(\xi)\,da
=n\,dc\,\delta\!\left(\sum_i\xi_i\right)d^n\xi\,da.
\tag{5}
$$

To compute the Jacobian, use an orthonormal basis of $H$. Its columns are orthogonal to the $c$ and $a$ columns. The remaining Gram block is $\left[\begin{smallmatrix}n+1&1\\1&1\end{smallmatrix}\right]$, whose determinant is $n$. The second equality uses $dH_{n-1}=\sqrt n\,\delta(\sum_i\xi_i)d^n\xi$. Equivalently, after eliminating $\xi_n$, the measure is $n\,dc\,da\,d\xi_1\cdots d\xi_{n-1}$.

Since $d\mu(v)=dv/(2\pi iv)=dy$ on an oriented unit circle, (5) already has the normalized logarithmic measure. For a ratio-dependent integrand, simultaneous rotation removes $c$, and its integral over $\mathbb R/\mathbb Z$ is exactly one. Thus the chart integral is

$$
\sqrt n\int_{T_0}\int_I
\mathcal F(\xi,a)\,da\,dH_{n-1}(\xi).
\tag{6}
$$

The domain is the actual product $T_0\times I$. In the delta convention it is $I^{n+1}$ with the single constraint $\sum_i\xi_i=0$: the retained trace offset is $\kappa=0$ and is independent of $a$. A Fourier representation of this delta therefore has no marked-coordinate trace shift. This is a real coarea identity; a subsequent complex FI-contour deformation requires its own analytic justification.

For the inverse axis triple of color $q$, reanchor at $z_0=q^{-2}v_0$. Its alphabet is

$$
\{z_0,qz_0,q^2z_0\}
=\{q^{-2}v_0,q^{-1}v_0,v_0\}.
\tag{7}
$$

These possibly complex offsets belong to the external triple. They do not change $T_0$, the interval $I$, the retained trace, or the Jacobian. In particular, no full-alphabet mean is substituted for the retained mean.

For a nonzero physical scale $s$, set $\xi=-isx$ and $a=-is a_h$. The complexified measure with transported orientation is

$$
\sqrt n\,dH_{n-1}(\xi)\,da
=\sqrt n\,(-is)^n\,dH_{n-1}(x)\,da_h.
\tag{8}
$$

Here the notation on the right denotes the transported holomorphic volume form. The transported chain is $x\in(i/s)T_0$, $a_h\in(i/s)I$, with $\sum_i x_i=0$. Equation (8) is not an assertion that this complex chain already equals a real $x$ contour, and its factor is not replaced by $|s|^n$ in the signed integral.

## Three-box normalization

The marked-label integrals on the cuts (2) agree by permutation symmetry, including their color-independent indicators. Hence

$$
\frac{r}{r!}=\frac1{n!},\qquad
c_{\mathrm{sc}}^N C_{3,q}
=c_{\mathrm{sc}}^n A_{3,q},\qquad
A_{3,q}=c_{\mathrm{sc}}^3C_{3,q}.
\tag{9}
$$

Writing $\mathcal K_{3,q}(\xi,a)$ for the full cross-kernel between the triple (7) and the retained singletons, and $F_{3,q}$ for the full source on that alphabet, the cut contribution is exactly

$$
\frac{\sqrt n\,c_{\mathrm{sc}}^n}{n!}
\sum_{q=t,u}A_{3,q}
\int_{T_0}\int_I
\left[\prod_{i<j}Q_{t,u}(e^{2\pi i(\xi_i-\xi_j)})\right]
\mathcal K_{3,q}(\xi,a)F_{3,q}(\xi,a)
\,da\,dH_{n-1}(\xi).
\tag{10}
$$

There is no additional auxiliary-label factor or orbit multiplicity. The marked triple contributes three boxes, so the physical rank in the source is still $N=n+3$. The complement from (4) must accompany (10) in the full identity.

## Return divisor

On the equal-angular physical geometry, with $1<v<3$ and $d=(v-1)/(2v)$, the nonzero cubic return is

$$
c_{\mathrm{ret}}=1-3d=\frac{3-v}{2v},\qquad
r_{\mathrm{phys}}=|\sigma|=\frac{3-v}{2v\sqrt{v+1}},\qquad
\frac{c_{\mathrm{ret}}}{r_{\mathrm{phys}}}=\sqrt{v+1}\in(\sqrt2,2).
\tag{11}
$$

Thus the real divisor $\xi_i-a=c_{\mathrm{ret}}$ has a nonzero fixed displacement in the scaled physical coordinates $u_i=\xi_i/r_{\mathrm{phys}}$, $u_0=a/r_{\mathrm{phys}}$. The scaled interval has half-length $L/r_{\mathrm{phys}}\to\infty$ as the temperature tends to zero.

At a vertex of $T_0$, every coordinate is $\pm L$ when $n$ is even; when $n$ is odd, exactly one coordinate can be zero and the others are $\pm L$. Therefore the values of $\xi_i-a$ at product vertices lie in $\{0,\pm2L\}$, with $\pm L$ also possible for odd $n$. Equation (11) stays a fixed scaled distance from all these vertex values for sufficiently small temperature. It does not separate the return divisor from the interior of the chain, where its prescribed residue or lateral treatment remains necessary.

At fixed positive temperature, sufficiently small phase perturbations preserve this margin. A temperature-uniform perturbation neighborhood must control changes of the return displacement on the $O(\beta)$ scale; a phase box of fixed unscaled width does not follow from (11).

## Earlier box distinction

For the different starting domain $y_0,\ldots,y_n\in[-L,L]$, take $c=n^{-1}\sum_{i=1}^ny_i$, $\xi_i=y_i-c$, and $a=y_0-c$. The same Jacobian (5) holds, but its exact domain at fixed $c$ is

$$
c\in[-L,L],\qquad a\in I_c=[-L-c,L-c],\qquad
\xi\in H\cap I_c^n.
\tag{12}
$$

Integrating $c$ gives the pushforward

$$
\sqrt n\,[2L-\operatorname{range}\{a,\xi_1,\ldots,\xi_n\}]_+
\,da\,dH_{n-1}(\xi),
\tag{13}
$$

since its fiber is $[-L-\min(a,\xi),\,L-\max(a,\xi)]$. This weighted polytope is not the product in (6).

For a real return $\delta$ with $0<|\delta|<2L$, the fixed-$c$ domain (12) can have a pole at a clipping vertex. For $\delta>0$, such vertices have $y_0=-L$, $y_i=-L+\delta$, all other retained coordinates at $\pm L$, and

$$
c=\frac{(2k-n)L+\delta}{n},\qquad k=0,\ldots,n-1.
\tag{14}
$$

For $\delta<0$, they have $y_0=L$, $y_i=L+\delta$, and $c=((2k-n+2)L+\delta)/n$. These moving clipping vertices prevent importing a uniform fixed-product vertex argument into the old box. The new chart avoids this change-of-domain error by making the geometric cut (4) only after the pointwise identity; it supplies no estimate of the omitted complement.

## Compact physical estimate

Take the physical regular source $F(Z)=e^{R_N(Z)}$, with the notation of [double-scalar-one-current.md](double-scalar-one-current.md), and set the additional insertion $B_N=1$. Define $I_{E,\chi}^{SU}$ by dividing the complete two-color expression (10) by the exact abelian factor

$$
I_1^U=c_{\mathrm{sc}}e^{S_0},\qquad
S_0=\sum_{m\ge1}\frac{g_m}{m}.
\tag{15}
$$

Thus (10) is an expression for the $U$ functional, whereas the estimate below uses its physical $SU(N)$ normalization. The full source, both colors, and their common indicator remain inside this division.

Fix a sufficiently small neighborhood of the diagonal geometry (11) on the scaled phase variables. In particular, for both colors $q=t,u$, require

$$
\operatorname{Re}\Delta_q=\frac13+O(\beta),\qquad
|1-q^3|\ge c_0\beta,
\qquad
0<\log|q|\ll\min(\operatorname{Im}\sigma,\operatorname{Im}\tau).
\tag{16}
$$

The neighborhood is chosen so that the scaled return displacement remains in a fixed compact subset of $(0,\infty)$, as in (11), and the other nome layers retain the separation in [squashed-boundary-light.md, equation (5)](squashed-boundary-light.md). It is a neighborhood of width $O(\beta)$ in the unscaled electric phases. The exterior radial logs tend to zero at fixed positive temperature; all bounds below are uniform in that one-sided limit and through $t=u$.

For a color $q$, put $d_q=\operatorname{Re}\Delta_q$. The three real external representatives relative to the retained mean are

$$
D_0=a,\qquad D_1=a-d_q,\qquad D_2=a+1-2d_q,
\qquad |a|\le L.
\tag{17}
$$

Choose $L<1/12$ and then take $\beta$ small. The two latter representatives remain near $-1/3$ and $1/3$, and therefore

$$
Q=\sum_{e=0}^2D_e^2
\ge 2\left(\frac13-L-C\beta\right)^2\ge q_0>0,
\qquad U^2\le3Q,\quad U=\sum_{e=0}^2D_e.
\tag{18}
$$

The heavy action identity of [squashed-light-interface.md, equations (25) and (28)](squashed-light-interface.md), and the quadratic inequality [squashed-global.md, equations (13)–(14)](squashed-global.md), apply with $h=3$. They give

$$
\operatorname{Re}E_{\mathrm{mix}}
\le-\frac{cN}{\beta^2}+\frac{CN}{\beta}.
\tag{19}
$$

This uses the leading heavy polynomial and its exact modular contacts. Those identities and the regular-source bounds persist as the scalar normal margins vanish. Their use here does not invoke the strict positive light-mass strip of the ordinary physical theorem: the light factor with zero normal margin is instead treated by squashed-boundary-light.md. Omitting a heavy branch correction assigned to a retained light factor only improves the leading inequality. The complex displacements of the external representatives are $o(\beta)$ under (16). The mixed regular-source estimate of double-scalar-one-current.md (6) and the corresponding polynomial scalar estimate change (19) by at most $CN/\beta$.

The regular-source remainder can also be checked directly at the double onset from [double-scalar-functional.md, equation (23)](double-scalar-functional.md). For $\beta m\le1$, its weighted Taylor error is $O((\beta m)^{-1})$ before the factor $1/m$; for $\beta m>1$, exponential decay and the summable leading tail give $\sum_m|r_m^{\mathrm{reg}}|/m\le C/\beta$. Apply this estimate only to the mixed and external terms, of which there are $O(N)$ at $h=3$, retaining the exact signed core. It therefore supplies $CN/\beta$, not a quadratic-rank remainder. The rational scalar factors remain explicit, including the outgoing Cauchy factor.

There are only a fixed number of light factors, with tangential masses bounded by $C(1+L/\beta)$. The outgoing factor is the exact fused symbol in squashed-boundary-light.md (3). Its degree-one clearing identity gives a pole-free factor with a fixed normal margin and one raw boundary moment. Equations (6), (11), and (16) supply the fixed product domain, real trace with $\kappa=0$, and return separation needed by that note's joint estimate (24). Consequently the analytic light and vector insertion cost, including the fixed rank change, is bounded by

$$
\frac{CNL^2}{\beta^2}+\frac{CN}{\beta}+CN.
\tag{20}
$$

The ordinary analytic numerator and the resummed core source have exactly the bounds used in squashed-light-interface.md (22) and (34). Thus no absolute norm of the retained rank-$n$ core enters (20). The global color divided difference is taken once, after forming the full determinant functional. Its derivative introduces only a fixed power of $N/\beta$, in addition to the source costs already allowed in the boundary theorem.

The external activity also has a uniform finite-temperature bound. Use its full gamma expression in squashed-boundary-light.md (6), removing the simple mixed-color pole before forming the two-color divided difference. There are only finitely many remaining gamma factors. Their modular polynomial parts have logarithmic modulus $O(\beta^{-2})$; the arguments at a light wall, after the prescribed finite pole clearing, lie in fixed scaled compact sets separated from the remaining divisor, while the other arguments remain in the heavy sectors. Condition (16) keeps the cubic scalar denominator at distance at least $c_0\beta$. Fixed derivatives therefore add only fixed powers of $\beta^{-1}$. The activity, the external–external factors, and the marked interval together cost

$$
\frac C{\beta^2}+C\log\frac N\beta.
\tag{21}
$$

Equations (5), (8), (9), and (15) retain the exact coarea, Weyl, scale, and abelian factors. The comparison of the pure level-$M$ reference with the full-rank reference is the explicit formula in squashed-light-interface.md (33), with $|M-N|=O(1)$, and costs $O(N)$. All remaining dimensional powers have fixed degree and fit the logarithmic allowance in (21). In particular no independent light contact is appended to the modular light convention.

Relative to the full Cardy scalar

$$
\mathcal M_N=\exp\left[(N^2-1)\mathcal F\right],
\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\tag{22}
$$

the new compact chart therefore obeys the bound

$$
\boxed{
\begin{aligned}
\log\left|\frac{I_{E,\chi}^{SU}}{\mathcal M_N}\right|
\le{}&-\frac{cN}{\beta^2}
+\frac{CNL^2}{\beta^2}
+\frac{CN}{\beta}
+CN\left(1+\log\frac1\beta\right)\\
&+\frac C{\beta^2}+C\log\frac N\beta.
\end{aligned}}
\tag{23}
$$

The extra $CN(1+\log(1/\beta))$ is a harmless allowance for the fixed finite-temperature scalar factors, as in [double-scalar-inverse-current.md, equation (13)](double-scalar-inverse-current.md). It is not obtained by taking the modulus of the outgoing Cauchy pole. First choose $L$ small enough to absorb (20) into the leading action, then choose the fixed temperature small, and finally take $N$ large. The right side of (23) is then at most $-c'N/\beta^2$.

This conclusion concerns only the new compact marked contribution $\chi_jE_j$ with $B_N=1$. The complement $(1-\chi_j)E_j$ in (4) and the complete deficit-two current remain open. In particular, this estimate does not remove an analytic central cutoff: the outgoing Cauchy pole has no regulator-uniform total variation, so the bounded-denominator leakage argument for the separate inverse current cannot be imported here.
