# Top outgoing triangle

Date: 2026-10-20. The maximal outgoing family has an exact packet description. For \(p=2k,q=3k\), every occupied original root carries a six-slot triangle. For \(p=2k+1,q=3k+1\), the configuration has \(k\) triangles and one length-three axis. All physical source slots, pair interactions, factorials and original Fourier marks are retained.

The full triangle–triangle kernel has no central pole. Its central numerator contains six factors: the double equality zero and four shifted zeros. The triangle–spectator kernel has a simple equality zero and four one-sided cubic-return poles. These exact factors, rather than a pointwise bound which discards the shifted zeros, are the appropriate input to an integrated estimate. This note does not establish that general detuned estimate. It also gives a complete-pool complement formula and an exact source-preserving cancellation for the one-hole outgoing operator. The deduction awaits independent review.

## Physical current and capacity

Use the full pair kernel

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\qquad
R_s=\operatorname*{Res}_{Z=s}Q(Z)\frac{dZ}{Z}.
\tag{1}
$$

The current \(\mathcal J_{p,q}(V)\), its full four-sided positive and negative outgoing contours, and its normalization \(1/(p!q!)\) are those of [provider outgoing capacity](double-scalar-provider-outgoing-capacity.md). The original roots are \(V=(v_1,\ldots,v_r)\); all positive and negative auxiliaries remain physical arguments of \(F_N=e^{R_N}B_N\). The original-original factor is

$$
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j).
\tag{2}
$$

Positive-first evaluation permits at most the two colours at each original root. A single positive provider at a root supplies one negative outgoing node, while a positive fork supplies three. If \(f\) roots support a fork and \(s\) support one positive provider, then

$$
p=2f+s,\qquad q\le3f+s=p+f.
\tag{3}
$$

At \(p=2k,q=3k\), equality forces \(f=k,s=0\), with every outgoing node occupied. At \(p=2k+1,q=3k+1\), it forces \(f=k,s=1\), again with every outgoing node occupied. This is a capacity argument for the complete physical current, including the root wheel zeros.

## Triangle activity

Write

$$
\mathcal T=\{1,t,u,t^2,tu,u^2\}.
\tag{4}
$$

A triangle at the original root \(v\) has the physical slots

$$
\{v;\ tv,uv;\ t^2v,tuv,u^2v\}.
\tag{5}
$$

The positive fork coefficient is

$$
P_f=R_tR_uQ(t/u).
\tag{6}
$$

Its complete negative factor is \(Q(Z)Q(Z/t)Q(Z/u)\). The mixed node \(Z=tu\) survives because its two scalar poles meet only one root wheel zero. With the positive \(1/2!\) and negative \(1/3!\) already canceled by the orders of distinct labels, the exact triangle activity is

$$
\boxed{
\mathcal A_\triangle
=-
\frac{
(t-1)^5(t+1)(u-1)^5(u+1)(tu+1)
(tu^2-1)(tu^3-1)(t^2u-1)(t^3u-1)}
{
(t-u^2)^2(t^2-u)^2(t^2-u^3)(t^3-u^2)(tu-1)^3
}.
}
\tag{7}
$$

Its sign is the sign of the actual outgoing logarithmic residues. There is no extra sign from a contour subtraction in the complete outgoing annulus.

Every denominator in (7) is separated near the cubic phase, including under general sufficiently small \(O(\beta)\) angular detuning. Thus the activity has no inverse scalar-gap or colour-gap loss. The factors \(tu^2-1\) and \(t^2u-1\) must remain in it; at aligned cubic resonance they supply two small factors.

## Exact even top family

For finite multiplier sets \(A,B\), define the complete cross interaction

$$
K_{A,B}(U)=\prod_{a\in A}\prod_{b\in B}Q(aU/b).
\tag{8}
$$

For \(I\subset\{1,\ldots,r\}\), assign the root multipliers

$$
A_i(I)=
\begin{cases}
\mathcal T,&i\in I,\\
\{1\},&i\notin I.
\end{cases}
\tag{9}
$$

Let \(F_I(V)\) be the original \(F_N\) evaluated with the five auxiliary slots
\((tv_i,uv_i,t^2v_i,tuv_i,u^2v_i)\) at every \(i\in I\). All original roots, all remaining physical slots, and the original normalization of the collective statistic remain in this evaluation.

Then the exact top current is

$$
\boxed{
\mathscr Q_r(V)\mathcal J_{2k,3k}(V)
=\mathcal A_\triangle^k
\sum_{\substack{I\subset\{1,\ldots,r\}\\|I|=k}}
\left[
\prod_{i<j}K_{A_i(I),A_j(I)}(v_i/v_j)
\right]F_I(V).
}
\tag{10}
$$

The sum uses unordered root subsets. There is no additional \(k!\): the \(p!\) positive and \(q!\) negative label orders have already canceled their original normalizations. The formula replaces the complete pair product, including (2), by the complete expanded-cluster pair product; it does not divide by a raw root zero.

The source in (10) remains coupled across every triangle and every spectator. Neither the cross interaction nor the source is replaced by a product of independent triangle weights.

## Triangle–spectator interaction

For a triangle at \(v\) and a spectator original root \(w\), put \(U=v/w\). The full cross interaction is

$$
K_{\triangle,1}(U)=
\prod_{a\in\mathcal T}Q(aU).
\tag{11}
$$

Direct cancellation gives

$$
\boxed{
K_{\triangle,1}(U)=
\frac{
(tu-U)(U-1)(Ut^2-1)(Uu^2-1)(Utu-1)
(Utu^3-1)(Ut^2u^2-1)(Ut^3u-1)}
{
(Ut-1)(Uu-1)(Ut^2-u)(t-Uu^2)
(Ut^3-1)(Uu^3-1)(Utu^2-1)(Ut^2u-1)
}.
}
\tag{12}
$$

The only central poles are

$$
\boxed{
U=t^{-3},\quad t^{-2}u^{-1},\quad t^{-1}u^{-2},\quad u^{-3}.
}
\tag{13}
$$

They are all one-sided cubic returns. The central numerator has one factor \(U-1\). More precisely, on a sufficiently small original-root phase component,

$$
K_{\triangle,1}(U)
=H_{\triangle,1}(U;t,u)
\frac{U-1}
{(Ut^3-1)(Ut^2u-1)(Utu^2-1)(Uu^3-1)},
\tag{14}
$$

where \(H_{\triangle,1}\) is the exact quotient of the remaining factors in (12), a holomorphic unit with uniform phase-scale bounds. Equation (14) retains every central factor; it is not a pole truncation.

At \(t=u=a\), the four return poles coalesce at \(U=a^{-3}\). Under aligned cubic scaling \(a^3-1=O(\delta)\), \(U-1=O(\delta)\), this factor can have scale \(\delta^{-3}\). It therefore cannot be absorbed into a pointwise bounded physical source.

## Triangle–triangle interaction

For two triangles, use

$$
K_{\triangle,\triangle}(U)
=\prod_{a,b\in\mathcal T}Q(aU/b).
\tag{15}
$$

Introduce the multiset

$$
\mathcal B=
\{t^2,u^2,tu,tu,tu^2,tu^3,t^2u,t^2u^2,t^3u\}.
\tag{16}
$$

The exact factorization is

$$
\boxed{
K_{\triangle,\triangle}(U)
=-\frac{(U-1)^2\displaystyle\prod_{b\in\mathcal B}(b-U)(Ub-1)}
{D_{\triangle,\triangle}(U)},
}
\tag{17}
$$

where

$$
\begin{aligned}
D_{\triangle,\triangle}(U)
={}&
(t-U)^2(u-U)^2(Ut-1)^2(Uu-1)^2\\
&\times
(Ut-u^2)^2(Ut^2-u)^2(t^2-Uu)^2(t-Uu^2)^2\\
&\times
(Ut^2-u^3)(Ut^3-u^2)(t^3-Uu^2)(t^2-Uu^3).
\end{aligned}
\tag{18}
$$

Every denominator is in phase \(1/3\) or \(-1/3\), away from the original-root ratio \(U\approx1\). There is no central triangle–triangle pole, including at unequal angular detunings of order \(O(\beta)\).

The complete central zero inventory is

$$
\boxed{
\begin{array}{c|c}
\text{zero location}&\text{multiplicity}\\ \hline
1&2\\
tu^2&1\\
t^2u&1\\
(tu^2)^{-1}&1\\
(t^2u)^{-1}&1 .
\end{array}
}
\tag{19}
$$

Equivalently,

$$
\boxed{
K_{\triangle,\triangle}(U)
=H_{\triangle,\triangle}(U;t,u)
(U-1)^2(tu^2-U)(t^2u-U)(Utu^2-1)(Ut^2u-1),
}
\tag{20}
$$

where the exact remaining quotient \(H_{\triangle,\triangle}\) is a uniformly bounded holomorphic unit on the central phase component. At \(t=u=a\), the shifted zeros are \(U=a^3,a^{-3}\), each of multiplicity two, in addition to the double zero at \(U=1\).

In particular, at aligned cubic scaling these are six small factors. Replacing (20) by only the double equality zero loses four factors relevant to the dense triangle–spectator estimate. Uniform boundedness of the remaining unit does not authorize dropping the displayed zeros.

## Exact odd top family

Let

$$
\mathcal A_s=\{1,s,s^2\},\qquad
C_{3,s}=R_s^2Q(s^2),\qquad s=t,u.
\tag{21}
$$

For \(I\subset\{1,\ldots,r\}\), \(|I|=k\), choose \(j\notin I\) and colour \(s\). Give roots in \(I\) the multiplier set \(\mathcal T\), give \(j\) the set \(\mathcal A_s\), and leave other roots at \(\{1\}\); denote these sets by \(A_i(I,j,s)\). Let \(F_{I,j,s}\) be the full source evaluated on those physical slots.

Then

$$
\boxed{
\begin{aligned}
\mathscr Q_r(V)\mathcal J_{2k+1,3k+1}(V)
={}&
\mathcal A_\triangle^k
\sum_{\substack{I\subset\{1,\ldots,r\}\\|I|=k}}
\sum_{j\notin I}\sum_{s=t,u}C_{3,s}\\
&\quad{}\times
\left[
\prod_{a<b}
K_{A_a(I,j,s),A_b(I,j,s)}(v_a/v_b)
\right]F_{I,j,s}(V).
\end{aligned}
}
\tag{22}
$$

The colour sum, root assignment sum, source and cross interactions stay grouped through collisions. There is only one axis packet, but (22) is not a pointwise estimate of its individual colour branches.

## Complete-pool regular source

For fixed positive providers \(X=(x_1,\ldots,x_p)\), write \(H=2p\) and

$$
\Pi_X(y)=\prod_{i=1}^p(y-tx_i)(y-ux_i)
=\prod_{\alpha=1}^{H}(y-a_\alpha).
\tag{23}
$$

The full negative density can be put in the exact form

$$
\mathcal P(X;V)\,
\Delta(Y)^2\mathcal C_q(Y;X,V)
\prod_{\alpha=1}^{q}
\frac{dy_\alpha}{2\pi i\,\Pi_X(y_\alpha)},
\tag{24}
$$

where

$$
\mathcal P(X;V)=
\prod_{i<j}Q(x_i/x_j)\prod_{i,j}Q(x_i/v_j),
\tag{25}
$$

and the complete regular source is

$$
\begin{aligned}
\mathcal C_q(Y;X,V)
={}&F_N(V,X,Y)
\prod_{\alpha<\beta}
\frac{Q(y_\alpha/y_\beta)}{(y_\alpha-y_\beta)^2}\\
&\times
\prod_{\alpha=1}^{q}
\left[
\frac{\Pi_X(y_\alpha)}{y_\alpha}
\prod_{i=1}^pQ(y_\alpha/x_i)
\prod_{j=1}^rQ(y_\alpha/v_j)
\right].
\end{aligned}
\tag{26}
$$

The quotient at \(y_\alpha=y_\beta\) is interpreted by its holomorphic continuation. All mixed wheel zeros, all regular scalar factors, every spectator interaction, the logarithmic measure and the full coupled physical source are retained in (26). At finite regulator it is holomorphic in the actual outgoing contour interior: the outgoing poles have been canceled by \(\Pi_X\), and the inverse original-root poles remain outside the annulus.

This is the complete-source operator of [fusion capacity](finite-beta-fusion-capacity.md), equations (21b)–(21h), on the physical contour. A large common polydisk, or a regulator-uniform norm on (26), does not follow merely from its holomorphy on this thin outgoing domain.

## Complement-of-nodes formula

Let

$$
\mathfrak R_{\Pi,q}[\mathcal C]
=\frac1{q!}
\int_{\Gamma^q}\Delta(Y)^2\mathcal C(Y)
\prod_{\alpha=1}^{q}\frac{dy_\alpha}{2\pi i\Pi(y_\alpha)}.
\tag{27}
$$

The physical source is symmetric in the negative labels; otherwise replace \(\mathcal C\) by its exact symmetrization. For distinct nodes, the normalized residue formula is

$$
\mathfrak R_{\Pi,q}[\mathcal C]
=
\sum_{\substack{S\subset\{1,\ldots,H\}\\|S|=q}}
\frac{\Delta(a_S)^2}
{\prod_{i\in S}\Pi'(a_i)}
\mathcal C(a_S).
\tag{28}
$$

Put \(h=H-q\). Since

$$
\prod_{\alpha=1}^{H}\Pi'(a_\alpha)
=(-1)^{H(H-1)/2}\Delta(a)^2,
\tag{29}
$$

the exact complementary form is

$$
\boxed{
\mathfrak R_{\Pi,q}[\mathcal C]
=(-1)^{H(H-1)/2}
\sum_{\substack{C\subset\{1,\ldots,H\}\\|C|=h}}
\frac{\Delta(a_C)^2}
{\prod_{j\in C}\Pi'(a_j)}
\mathcal C(a_{C^c}).
}
\tag{30}
$$

This is a source-preserving complement operation. Its source always has the actual \(q\) negative slots. The missing nodes are labels of the complete pole pool, not additional physical slots at which a new \(F_N\) may be evaluated.

At one hole, \(q=H-1=2p-1\), equation (30) becomes

$$
\boxed{
\mathfrak R_{\Pi,H-1}[\mathcal C]
=(-1)^p
\sum_{\alpha=1}^{H}
\frac{\mathcal C(a_1,\ldots,\widehat a_\alpha,\ldots,a_H)}
{\Pi'(a_\alpha)}.
}
\tag{31}
$$

Thus it is the order-\(H-1\) divided difference of the deleted-node data, with the displayed sign. For a polynomial symmetric source one can represent those data by evaluating that source on the virtual alphabet \(a_1+\cdots+a_H-w\). For an actual holomorphic physical source, the finite data or the defining contour are the safe definitions; a controlled holomorphic norm of such a virtual-alphabet extension is an additional hypothesis.

The grouped contour extends (28)–(31) through repeated nodes. The source derivatives in a confluent limit act on the complete \(\mathcal C_q\) in (26), including all regular pair and measure factors, and not only on \(F_N\).

## Small-pool lowering

For \(p=2\), the complete outgoing pool has \(H=4\). Formula (28) gives the exact one- and two-capture operators

$$
\begin{aligned}
\mathfrak R_{\Pi,1}[\mathcal C_1]
&=\sum_{\alpha=1}^4\frac{\mathcal C_1(a_\alpha)}{\Pi'(a_\alpha)},\\
\mathfrak R_{\Pi,2}[\mathcal C_2]
&=\sum_{\alpha<\beta}
\frac{(a_\alpha-a_\beta)^2
\mathcal C_2(a_\alpha,a_\beta)}
{\Pi'(a_\alpha)\Pi'(a_\beta)}.
\end{aligned}
\tag{32}
$$

The first is a third divided difference. At full confluence \(a_\alpha=a\), put \(w_j=y_j-a\). The normalized complete-source jets are

$$
\boxed{
\begin{aligned}
\mathfrak R_{\Pi,1}[\mathcal C_1]
&=[s_{(3)}]\mathcal C_1(a+w_1),\\
\mathfrak R_{\Pi,2}[\mathcal C_2]
&=-[s_{(2,2)}]\mathcal C_2(a+w_1,a+w_2),\\
\mathfrak R_{\Pi,3}[\mathcal C_3]
&=-[s_{(1,1,1)}]\mathcal C_3(a+w_1,a+w_2,a+w_3).
\end{aligned}
}
\tag{33}
$$

The required total degrees are \(3,4,3\). At separated nodes these are the corresponding rectangular Schur-lowering operators evaluated on the full node alphabet, whenever that analytic expansion is justified. Equations (28) and (32) require no such expansion.

For general \(p,q\), the confluence degree is

$$
q(2p-q).
\tag{34}
$$

One-hole extraction therefore has linear degree \(2p-1\), but the actual nonzero top family has \(q\approx3p/2\), where (34) is quadratic in \(p\). Complete-pool lowering alone consequently does not supply a linear scalar-gap cost for the growing top family.

## One-hole physical packet and cancellation

The one-hole negative period also has a direct physical packet form. If the missing node belongs to provider \(x_i\), and the retained colour there is \(c\), that provider has multiplier set

$$
C_i=\{1,c\},
\tag{35}
$$

while every other provider has \(C_j=\{1,t,u\}\). Its internal coefficient is \(R_cP_f^{p-1}\). Its cross interactions are exactly

$$
\prod_{j<\ell}K_{C_j,C_\ell}(x_j/x_\ell)
\prod_{j,b}\prod_{\alpha\in C_j}Q(\alpha x_j/v_b),
\tag{36}
$$

and its source is \(F_N\) evaluated on \(X\), the one retained negative node \(cx_i\), and the two negative nodes \(tx_j,ux_j\) for every \(j\ne i\). Summing over \(i\) and \(c=t,u\) is the complete one-hole operator. The negative factorial has already canceled the orders of the distinct selected nodes; the original positive \(1/p!\) stays outside the sum.

For example,

$$
\boxed{
K_{\{1,t,u\},\{1,t\}}(U)
=-
\frac{(tu-U)(t^2u-U)(U-1)(Utu^2-1)(Ut^2u-1)}
{(u-U)(Ut-u)(Ut^2-1)(t^2-Uu)(t-Uu^2)}.
}
\tag{37}
$$

Its only central pole is \(U=u/t\). This is an artificial pole of an individual missing-node term. At

$$
u x_i=t x_j,
\tag{38}
$$

the term omitting \(ux_i\) and the term omitting \(tx_j\) have exactly the same remaining negative-slot multiset. Their sources, all spectator factors, and all other physical slots therefore agree at the collision. Their simple node-collision residues have opposite signs by (31), so the pole cancels in the complete one-hole operator. No independent-source approximation is involved.

The defining negative contour also proves this cancellation directly: with the full outgoing boundary clear, its integrand is holomorphic in the provider ratios throughout the positive phase component except for the original-root capture poles. Individual terms such as (37) must not be assigned separate unprescribed contour integrals across (38).

After the full positive current is taken, the actual capacity (3) gives

$$
\boxed{
p\ge3\quad\Longrightarrow\quad
\mathcal J_{p,\,2p-1}(V)=0.
}
\tag{39}
$$

The remaining cases are the \(p=1,q=1\) axis and the \(p=2,q=3\) triangle. Thus the linear-degree one-hole source jet belongs mostly to a family that vanishes after complete positive capture; it is not a substitute for the growing top packet (10).

## Trace, face and remaining norm

Every identity above uses the complete positive and outgoing annular boundaries, including their angular sides and all product intersections. No original root is moved. If \(v_j=e^{2\pi i\xi_j}\), the Fourier factor remains

$$
\exp\!\left(2\pi i\lambda\sum_{j=1}^{r}\xi_j\right)
\tag{40}
$$

with exactly those original marks. The triangle and axis slots change source evaluations and pair factors, not this trace.

The top formula has removed central triangle–triangle poles and exposed the exact one-sided triangle–spectator return divisor. It has also retained the shifted triangle zeros which can compensate dense return behavior in an integrated estimate. Proving the required norm for general \(O(\beta)\) detuning still requires the actual signed original-core and full-source estimate on a valid contour or real-current representation. Equations (10), (20), (22) and (30) do not replace that input by a pointwise supremum or by an assumed holomorphic physical core.
