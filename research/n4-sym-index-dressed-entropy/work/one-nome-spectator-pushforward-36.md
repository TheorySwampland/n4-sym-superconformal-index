# Spectator pushforward of the exceptional fusion current

Date: 2026-10-23. Hesse rigidity gives an exact elimination of the independent spectator Bethe equations near a three-string with regular HL spectators. The resulting three-variable kernel exists as a meromorphic germ over the entire punctured center elliptic curve. Its collective monodromy is the inverse of the remaining anchor operator, and is not identically one. Its first normal jet is explicit and survives the spectator elimination unchanged. This supplies a precise lower-rank correction that must be retained when transporting an exceptional cap.

The construction pushes forward a chosen complete spectator cap. It does not determine the coefficient with which the physical common cycle carries that cap or its remaining normal cycle. In particular, it does not convert the complete-normal-sphere cancellation into physical cancellation.

## Common-cycle kernel and short lift

Set $L=50$, $a_*=1/3\in E=\mathbb C/(\mathbb Z+\omega\mathbb Z)$, and $\Delta=17\omega+2/3$. Use the physical pair functions and normalized Bethe operators of [batch 35](one-nome-global-wall-pairing-35.md). On the common short-strip cycle, define the complete color numerator

$$
G_N(z)=\sum_{m\in\mathbb Z_L^{N-1}}f_N(z-m\omega),\qquad m_{\rm anchor}=0,
$$

$$
K_N=\frac{G_N(z)\,d^{N-1}z}{\prod_{i\ne\rm anchor}(1-\chi_i(z))}.
\tag{1}
$$

Every color has the same denominator, so one common relative-cycle decomposition can be used before taking any residues. This is the color-independent incidence theorem of batch 35. The actual cap incidences remain part of that decomposition.

There are $M=N-3\ge1$ spectators. Choose one of them as the anchor at zero, and write the three free string particles in the actual short-strip lift as

$$
(z_0,z_1,z_2)
=\left(s,s+\frac23+a,s+\frac43+a+b\right),\qquad t=a+b.
\tag{2}
$$

The Bethe operators are identical to those at the physical $\Delta,2\Delta$ lift, because they are $\omega$-periodic. The color numerator is not identical off the Bethe locus: changing lifts by $17\omega$ and $34\omega$ has finite carry terms. Equation (1) is evaluated at (2), so these terms are retained rather than dropped.

Let the spectator divisor at $a=b=0$ be a regular order-$M$ subgroup $H\subset E$, with the anchored element zero. Keep the center away from the points where a string particle meets a spectator or one of its third-period translates. Denote this punctured center curve by $B_H\subset\mathbb C/(\mathbb Z+L\omega\mathbb Z)$.

## Exact spectator elimination

Let $w=(w_1,\ldots,w_{M-1})$ be the free spectator coordinates. At the exact string, the order-three identity for $S$ cancels the rank-parity change, giving

$$
\chi_j^{(N)}(s,0,0,w)=\chi_j^{(M)}(w),\qquad j=1,\ldots,M-1.
\tag{3}
$$

Its derivative in $w$ is exactly the rank-$M$ anchored derivative. By [Hesse rigidity](one-nome-hesse-rigidity-35.md), it is invertible at every regular $H$. The holomorphic implicit-function theorem therefore gives a unique germ

$$
w=w_H(s,a,b),\qquad w_H(s,0,0)=H\setminus\{0\},
\qquad \chi_j^{(N)}(s,a,b,w_H)=1
\tag{4}
$$

for every independent spectator equation.

These germs glue over $B_H$ by uniqueness. On every compact subset of $B_H$, the same nonzero rank-$M$ determinant gives a sufficiently small common normal neighborhood. The spectator equations are unchanged by $s\mapsto s+1$ or $s-L\omega$, so uniqueness also gives

$$
w_H(s+1,a,b)=w_H(s,a,b),\qquad
w_H(s-L\omega,a,b)=w_H(s,a,b).
\tag{5}
$$

The germ is independent of every nome color, since the Bethe operators and their derivatives are periodic under those shifts. This is a global germ over the punctured center curve; collision punctures have not been filled in.

Let

$$
J_H(s,a,b)=\frac1{2\pi i}
\left[\frac{\partial\log\chi_j^{(N)}}{\partial w_k}\right]_{w=w_H},
\qquad
\widehat\chi_r=\chi_r^{(N)}(s,a,b,w_H),\quad r=0,1,2.
$$

With the usual normalized Bethe cap orientation, the exact spectator pushforward is

$$
\boxed{
\mathscr P_H K_N
=\frac{G_N(s,a,b,w_H)}{\det J_H(s,a,b)}
\frac{ds\,da\,db}{(1-\widehat\chi_0)(1-\widehat\chi_1)(1-\widehat\chi_2)}.
}
\tag{6}
$$

All colors remain inside $G_N$. At $a=b=0$, the determinant is the explicit rank-$M$ Fourier cofactor from [the regular trace](one-nome-regular-physical-trace-35.md). Formula (6) is a residue identity for a complete spectator cap; multiplying it by the actual spectator-cap incidence is necessary in a physical assembly.

## First response and the collective anchor mode

For each spectator, including the anchor, put

$$
V_{rj}(s)=\partial_z\log S\left(s+\frac{2r}{3}-w_j\right),
\qquad r=0,1,2.
\tag{7}
$$

The order-three identity gives $V_{0j}+V_{1j}+V_{2j}=0$. Let

$$
\mathsf J_M=\left[\partial_{w_k}\log\chi_j^{(M)}\right]_{H},
$$

the unnormalized invertible spectator matrix. Differentiating (4) gives the exact first response

$$
\boxed{
\partial_a w_H=-\mathsf J_M^{-1}(V_{0j})_{j\ne\rm anchor},\qquad
\partial_b w_H=\mathsf J_M^{-1}(V_{2j})_{j\ne\rm anchor}.
}
\tag{8}
$$

The signs follow from the direct forcing terms
$\partial_a\log\chi_j^{(N)}=V_{0j}$ and
$\partial_b\log\chi_j^{(N)}=-V_{2j}$ at the string.

There are only $M-1$ independent spectator equations in (4). The anchored spectator's operator is not an additional equation that can be imposed for free. Since the product of all $N$ operators is one,

$$
\boxed{
\widehat\chi_0\widehat\chi_1\widehat\chi_2
=\widehat\chi_{\rm anchor}^{-1}.
}
\tag{9}
$$

This is the collective mode that would be lost by replacing the left side by one.

Define the external string factors at the undeformed spectator root by

$$
u=(-1)^{N-1}\prod_{j=1}^{M}S(s-w_j),\qquad
v=(-1)^{N-1}\prod_{j=1}^{M}S\left(s+\frac23-w_j\right),
\quad U=\partial_s\log u,\quad V=\partial_s\log v.
\tag{10}
$$

The anchored row of the rank-$M$ derivative is minus the sum of its free rows. Substitution of (8) therefore gives

$$
\partial_a\log\widehat\chi_{\rm anchor}
=\sum_{j=1}^M V_{0j}=U,
\qquad
\partial_b\log\widehat\chi_{\rm anchor}
=-\sum_{j=1}^M V_{2j}=U+V.
\tag{11}
$$

Equivalently, the collective string monodromy is

$$
\boxed{
\widehat\Phi:=\widehat\chi_0\widehat\chi_1\widehat\chi_2
=1-Ua-(U+V)b+O((a,b)^2).
}
\tag{12}
$$

It is the same first jet as before spectator elimination. An alternative proof is that $\Phi(s,0,0,w)=1$ for every spectator divisor, so its derivative with respect to $w$ vanishes on the exact string; the first spectator response cannot change its first normal jet.

## Exact denominator defect

Write the solved string operators as

$$
\widehat\chi_0=-\mathcal U\frac{t^3}{a^3},\qquad
\widehat\chi_1=\mathcal V\frac{a^3}{b^3},\qquad
\widehat\chi_2=-\mathcal W\frac{b^3}{t^3},
$$

where the three units have constants $u,v,(uv)^{-1}$. Clear their denominators:

$$
D_0=a^3+\mathcal U t^3,\qquad
D_1=b^3-\mathcal V a^3,\qquad
D_2=t^3+\mathcal W b^3.
$$

The exact identity is

$$
\boxed{
D_2-\frac{D_0}{\mathcal U}
-\frac{D_1}{\mathcal U\mathcal V}
=\frac{b^3}{\mathcal U\mathcal V}(\widehat\Phi-1).
}
\tag{13}
$$

The leading cubics satisfy a linear dependence, but its first failure occurs at normal degree four, with coefficient given explicitly by (12). The missing anchor equation is precisely this defect. Nonvanishing of the spectator Jacobian does not remove it.

## Retained center current of the effective kernel

Because (5) and the spectator determinant are periodic, shifting the center of (6) by $-L\omega$ multiplies its numerator by $\widehat\Phi$. Thus the center-current formula survives the entire spectator pushforward.

Put $a=\rho x$, $b=\rho$, and let $H_H^{\rm short}(x;s)$ denote the degree-six leading cleared numerator of the actual common-color expression (6), including the zeroth spectator determinant. This polynomial is defined from the short lifts in (2); it cannot be replaced by the canonical-$\Delta$ numerator without its carry terms. Set

$$
d_0=x^3+u(x+1)^3,\quad
d_1=1-vx^3,\quad
d_2=(x+1)^3+(uv)^{-1},\quad D=d_0d_1d_2.
$$

Then the exact exceptional-divisor change is

$$
\boxed{
\Delta\operatorname{Res}_{\rho=0}\mathscr P_HK_N
=-H_H^{\rm short}(x;s)
\frac{(x+1)U+V}{D(x;s)}\,dx\,ds.
}
\tag{14}
$$

For a selected direction cycle, integrate (14) over that cycle. It depends only on the leading complete-color numerator and the explicit Bethe derivatives; no unknown logarithmic gamma first jet occurs in this correction. The full-sphere integral is zero under the already stated generic assumptions, but the physical direction cycle is not replaced by that sphere.

For the regular HL spectator branch, the Hesse relation still gives

$$
(u+uv-2)U+(2uv-u-1)V=0.
\tag{15}
$$

It annihilates the center anomaly of a complete two-denominator Grothendieck current, as proved in batch 34. It does not set the polynomial current (14) to zero on an arbitrary cycle. In particular, a nonzero leading pole of $G_N$ alone is insufficient to prove a nonzero exceptional residue: the radial leading term has order $\rho^{-2}$, and the correction must be tested through (14) or the full first jet.

## Complete direction-family reduction with short-lift carries

The actual short-lift leading polynomial can have all six sextics generated by
$X=a^3$, $Y=b^3$, and $Z=(a+b)^3$. Write it as

$$
H_H^{\rm short}
=c_{XX}X^2+c_{YY}Y^2+c_{ZZ}Z^2
+c_{XY}XY+c_{XZ}XZ+c_{YZ}YZ.
\tag{16}
$$

These six binary sextics are linearly independent. Define the scalar linear functional

$$
\boxed{
\mathcal Q_H
=u^2c_{XX}+u^2v^2c_{YY}+c_{ZZ}
+u^2v c_{XY}-u c_{XZ}-uv c_{YZ}.
}
\tag{17}
$$

This is the formal evaluation $H_H^{\rm short}(-u,-uv,1)$ in the three cubic generators. It is not evaluation at a physical normal direction: $R\ne0$ forbids a common projective direction of the two normal Bethe equations.

Let $\Gamma_i$ encircle all three projective roots of $d_i$, retaining a root at infinity if necessary. On the HL center curve put

$$
U=h(2uv-u-1),\qquad V=-h(u+uv-2).
$$

The complete direction-family changes of (14) are

$$
\boxed{
(\Delta J_0,\Delta J_1,\Delta J_2)
=h\mathcal Q_H\frac{9u}{R}
\bigl(v(u-1),\ v-1,\ -(uv-1)\bigr)\,ds.
}
\tag{18}
$$

Thus all short-lift carry coefficients enter through the one scalar (17), when a complete three-root direction family is taken. No restriction of (16) to the three canonical-$\Delta$ sextics is used.

Here is an algebraic proof. The leading cubics satisfy $D_2=D_0/u+D_1/(uv)$. In the three-dimensional cubic-generator space, $D_0,D_1,Z$ form a basis. The kernel of the functional (17) on its symmetric square is spanned by

$$
D_0^2,\quad D_0D_1,\quad D_1^2,\quad D_0Z,\quad D_1Z.
$$

For the first three generators, use the displayed linear relation to write them as combinations of pair products $D_0D_1,D_0D_2,D_1D_2$. In (14) each pair product cancels two denominator factors. The remaining rational current has a linear numerator and a cubic denominator, so its complete three-root residue is zero. For $D_0Z$ or $D_1Z$, the current reduces to a complete two-denominator normal residue with numerator $Z$ times the collective linear jet. The Hesse identity (15) makes that residue zero by the batch-34 formula; constant linear transformations between the denominator pairs preserve zero. The remaining basis element $Z^2$ has exactly the three coefficients computed in [the center-current table](one-nome-fusion-center-current-34.md). This proves (18).

Equation (18) concerns the whole root family $\Gamma_i$. It does not equate the residues of individual directions or identify the physical direction incidence. Its three entries sum to zero, while a nonzero $h\mathcal Q_H$ produces a retained family current. In particular, an exact test of automatic color annihilation should evaluate (17), rather than merely the leading pole of the numerator at one arbitrary normal direction.

The companion [short-strip current certificate](one-nome-short-fusion-current-36.md) performs this test at $N=4$, $\theta=2$, $s=3/25-(2/5)\omega$, retaining all $125{,}000$ internal colors. Its finite-theta formula and Arb tail enclosure prove that $\mathcal Q_H\ne0$ and that every entry of (18) is nonzero, while their sum is zero. Thus automatic annihilation of the exceptional current by the complete color sum is false even at $3\nmid N$. This does not prove that the actual physical incidence selects a nonzero combination.

## Physical scope

For $3\nmid N$, every regular rank-$M$ spectator endpoint is HL, so (4)–(14) cover every such spectator cap. The residue has reduced the spectator equations exactly and retained the collective anchor correction. It has not integrated the collision punctures of $B_H$, selected the physical normal direction cycle, or supplied its incidence. At $3\mid N$, regular continuous spectator families must instead retain their [excess normal current](one-nome-regular-family-normal-form-36.md); they are not covered by the invertible spectator cap used here.

Thus the current has a concrete global germ and an exact lower-rank pushforward, with its remaining obstruction displayed in (13)–(14). Eliminating it from the physical common cycle requires either a relative-cycle identity or a cancellation of the actual short-lift color polynomial on that cycle. Neither follows solely from transversality, absence of regular continuous families, or local complete-sphere cancellation.
