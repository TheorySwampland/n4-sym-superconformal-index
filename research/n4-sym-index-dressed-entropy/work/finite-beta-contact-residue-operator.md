# Signed mass of a shrinking contact strip

Date: 2026-10-20. An isolated contact strip in the shortest-path cycle has an exact conditional residue identity, including its orientation and Jacobian. Its width can tend to zero while its signed integral stays nonzero. The identity retains arbitrary fixed spectator variables and the complete physical pair source. It does not estimate a dense contact component or the remaining signed spectator integral. These deductions are new and await independent review.

The cycle and the edge cost $\gamma/2+C\,d_{\mathbb T}$ are those of [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md). The physical meromorphic source is the product in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md).

## Isolated contact

Fix an oriented denominator base

$$
a=e^{-\gamma+i\phi},\qquad \gamma>0,
$$

an anchor $z_i=e^{h(\theta_i)+i\theta_i}$, and every spectator variable. Near the resonant angle, use

$$
\varepsilon=\theta_j-\theta_i+\phi.
$$

Assume there is one active contact edge $i\to j$ in this patch, so that the corrected heights are

$$
v_i=h(\theta_i),\qquad
v_j=\min\{h(\theta_i-\phi+\varepsilon),
h(\theta_i)+\gamma/2+C|\varepsilon|\}.
\tag{1}
$$

The anchor and spectators are unchanged. Put

$$
D=h(\theta_i-\phi)-h(\theta_i).
\tag{2}
$$

Suppose first that $D>\gamma$, with a fixed strict margin. For sufficiently large $C$, the corrected path and the desired product path have the same endpoints on a patch of width $O(C^{-1})$. The difference of the two oriented paths, corrected minus product, is a clockwise loop about

$$
z_j^*=\frac{z_i}{a}.
\tag{3}
$$

Here the angular coordinate increases from the negative side of the contact to the positive side. The corrected path passes radially inside the pole, while the product path passes outside it. Assume the loop encloses no other pole. The local winding statement is exact at finite $C$.

For a function $\widehat F$ holomorphic on the enclosed region, the normalized conditional identity is therefore

$$
\boxed{
\int_{\Gamma_C-\Gamma_h}
\frac{\widehat F(z_j)}{(1-a z_j/z_i)^m}
\frac{dz_j}{2\pi i z_j}
=
-\mathop{\rm Res}_{z_j=z_i/a}
\left[
\frac{\widehat F(z_j)}{(1-a z_j/z_i)^m}
\frac{dz_j}{z_j}
\right].
}
\tag{4}
$$

All other variables are fixed parameters in this statement. The clockwise orientation supplies the minus sign.

If $\gamma/2<D<\gamma$, the correction is active but the loop encloses no selected pole; its integral is zero when there is no other enclosed pole. If $D<\gamma/2$, the profile is unchanged near the contact. At $D=\gamma$, the naive product path meets the divisor, so a separate boundary-value prescription is needed. These cases distinguish an actual crossed pole from the larger geometric contact set.

## Exact contact operator

Let $D_j=z_j\partial_{z_j}$. The residue in (4) can be written as a finite differential operator:

$$
\boxed{
\mathcal T_m\widehat F
=
\left.
\frac1{(m-1)!}
\prod_{r=1}^{m-1}(r-D_j)\widehat F
\right|_{z_j=z_i/a}.
}
\tag{5}
$$

The empty product is one. In particular,

$$
\mathcal T_1\widehat F=\widehat F|_*,
\qquad
\mathcal T_2\widehat F=(\widehat F-D_j\widehat F)|_*,
\tag{6}
$$

and

$$
\mathcal T_3\widehat F
=
\left(\widehat F-\frac32D_j\widehat F
+\frac12D_j^2\widehat F\right)\Big|_*.
\tag{7}
$$

For example, set $w=a z_j/z_i$. The residue of
$\widehat F(z_iw/a)\,dw/[w(1-w)^m]$ at $w=1$ is

$$
\frac{(-1)^m}{(m-1)!}
\left.
\frac{d^{m-1}}{dw^{m-1}}
\left[\frac{\widehat F(z_iw/a)}w\right]
\right|_{w=1}.
$$

The negative of this expression is (5). Equivalently, it is enough to check monomials $\widehat F(z_j)=z_j^k$ and then use the convergent local expansion. For a double pole, replacing the contact by the pole-cleared value alone misses the derivative in (6).

## Jacobian and shrinking limit

Use logarithmic coordinates

$$
w=\log z_i,\qquad
r=\log(a z_j/z_i).
$$

Then

$$
d\log z_i\wedge d\log z_j=dw\wedge dr.
\tag{8}
$$

On the active part of (1),

$$
r=-\gamma/2+C|\varepsilon|+i\varepsilon,\qquad
dw=(h'(\theta_i)+i)\,d\theta_i.
$$

Consequently

$$
dw\wedge dr
=(h'(\theta_i)+i)(C\,\operatorname{sgn}\varepsilon+i)
\,d\theta_i\wedge d\varepsilon.
\tag{9}
$$

Terms involving derivatives of the corrected height in the anchor direction cancel in the wedge product. The $C$ in (9) compensates the $C^{-1}$ strip width.

More precisely, put $t=C|\varepsilon|$. The two radial legs have

$$
r_\pm(t)=t-\gamma/2\pm it/C.
\tag{10}
$$

The negative leg is traversed from its outer endpoint towards zero; the positive leg is traversed in the opposite radial direction. After subtracting the vanishing product arc, the simple-pole part has the local distribution kernel

$$
\begin{aligned}
&-\frac{1+i/C}{t-\gamma/2+it/C}
+\frac{1-i/C}{t-\gamma/2-it/C}
\\
&\hspace{2em}=
\frac{i\gamma/C}
{(t-\gamma/2)^2+t^2/C^2}
\ \longrightarrow\
2\pi i\,\delta(t-\gamma/2).
\end{aligned}
\tag{11}
$$

The equality in (11) is exact for the displayed principal parts. Replacing $(1-e^r)^{-1}$ by $-r^{-1}$ changes the integrand by a holomorphic function near the pole. The exact residue theorem (4) controls the complete form without interchanging a singular limit and an integral.

The angular pole layers are centered near

$$
|\varepsilon|=\frac{\gamma}{2C},
$$

and have width of order $\gamma/C^2$. For the scalar scale $\gamma=\beta/N^2$ and $C\asymp N^4$, the full contact strip has width $O(N^{-4})$, while the residue layer has width $O(N^{-10})$. Its pulled-back simple-pole height is of order $N^{10}$, leaving finite signed mass.

For smooth test forms extending across the divisor, the oppositely oriented radial legs cancel in the limit. A meromorphic form with a pole on the limiting radial segment is not such a test form. Thus convergence of the geometric cycle as an ordinary current does not imply convergence of its pairing with the physical meromorphic integrand. The surviving object in that pairing is the residue current (4).

A double pole gives the holomorphic derivative in $\mathcal T_2$. Its separate absolute contributions can grow as the inverse distance of a leg from the pole, even though the signed sum is the finite expression (6). This derivative acts on the pole-cleared holomorphic integrand; it should not be confused with an angular derivative of a contact delta function. In the angular pushforward, the limit against a smooth test function is the residue coefficient times $\delta(\varepsilon)$. At fixed parameters, integration by parts on a pure $r^{-2}$ term leaves cancelling endpoint terms and an $O(C^{-1}\log C)$ remainder involving the angular test-function derivative. The $r^{-1}$ coefficient supplies the contact mass.

## Complete physical source

Suppress only fugacity-dependent factors that are common to both sides of the contour identity, and define the full symmetric pair factor

$$
W_\delta(x)
=
\frac{(1-x)(1-x^{-1})}
{(1-tx)(1-t/x)}
K_\delta^{>1}(x)K_\delta^{>1}(x^{-1}).
\tag{12}
$$

The source $K_\delta^{>1}$ is its exact meromorphic product, not a Fourier series outside its convergence annulus. With arbitrary complex linear fields $A,B$, the conditional density is

$$
\mathcal F_N(\mathbf z)
=
\exp\!\left(A\sum_jz_j+B\sum_jz_j^{-1}\right)
\prod_{i<j}W_\delta(z_j/z_i).
\tag{13}
$$

The omitted common factors include the diagonal regular factors, scalar self-factor, and Weyl normalization; they must be retained in an identity for the normalized integral.

The selected families in the contact-cycle construction have generic orders

$$
m_t=1,\qquad m_v=2,\qquad m_{tp}=2.
\tag{14}
$$

For one selected oriented pair, put

$$
\widehat{\mathcal F}_{a,ij}
=(1-a z_j/z_i)^{m_a}\mathcal F_N.
\tag{15}
$$

Whenever the selected pole is isolated from the remaining divisors, the exact contact contribution is

$$
\boxed{
\mathcal T_{m_a}\widehat{\mathcal F}_{a,ij}.
}
\tag{16}
$$

This is a meromorphic identity in the fixed spectator variables. No spectator average or absolute value has been inserted.

For a simple pole, define

$$
U_a(x)=(1-ax)W_\delta(x).
$$

The surviving two-particle block has one-body factor

$$
\exp\!\left[
A(1+a^{-1})z_i
+B(1+a)z_i^{-1}
\right],
\tag{17}
$$

pair prefactor $U_a(a^{-1})$, and interaction with every retained spectator $z_s$ equal to

$$
W_\delta(z_i/z_s)
W_\delta(z_i/(a z_s)).
\tag{18}
$$

Every pair among the spectators remains unchanged. The result is a fused insertion into the original spectator integral, not the original model at rank $N-1$.

At the scalar pole,

$$
U_t(t^{-1})
=
-\frac{1-t}{t(1+t)}
K_\delta^{>1}(t^{-1})K_\delta^{>1}(t).
\tag{19}
$$

For a double regular pole, use
$U_a(x)=(1-ax)^2W_\delta(x)$ instead. Where the pole-cleared factor is nonzero, the extra multiplier from (6) is

$$
1-\left[
\frac{Az_i}{a}-\frac{Ba}{z_i}
+D_x\log U_a(a^{-1})
+\sum_{s\ne i,j}D_x\log W_\delta(z_i/(a z_s))
\right],
\tag{20}
$$

with $D_x=x\partial_x$. At a zero of the pole-cleared factor, the nonsingular formula $\widehat{\mathcal F}-D_j\widehat{\mathcal F}$ in (6), rather than a logarithmic derivative, defines the answer.

If a spectator causes another pole to enter the local loop, the exact conditional identity contains the sum of all enclosed residues. If poles collide, they must be grouped on a common contour before taking the spectator limit. The local formula does not authorize separate absolute bounds for singular residue terms at such an intersection.

## Disjoint contact composition

Consider $M$ disjoint isolated pairs $(i_r,j_r)$, with all anchors and remaining spectators fixed. Assume their local fiber paths are independent and that, on a common product neighborhood of all their loops, the only poles are the selected coordinate divisors

$$
1-a_r z_{j_r}/z_{i_r}=0.
$$

In particular, no additional cross-pair divisor enters when another selected variable moves to its residue value. This joint assumption is stronger than checking the fibers only at one spectator configuration.

Write $\Gamma_{C,r}=\Gamma_{h,r}+\Delta\Gamma_r$ as oriented one-chains. Multilinearity of the product chain gives an exact sum indexed by subsets $E\subseteq\{1,\ldots,M\}$. For each $r\in E$, integrate the difference loop and apply its contact operator; the other fibers remain on their product paths. In formulas, define

$$
\widehat{\mathcal F}_E
=
\mathcal F_N
\prod_{r\in E}
(1-a_r z_{j_r}/z_{i_r})^{m_r}.
$$

The term for $E$ has residue integrand

$$
\boxed{
\left.
\left[
\prod_{r\in E}
\frac1{(m_r-1)!}
\prod_{\ell=1}^{m_r-1}(\ell-D_{j_r})
\right]
\widehat{\mathcal F}_E
\right|_{z_{j_r}=z_{i_r}/a_r,\ r\in E},
}
\tag{21}
$$

integrated over the remaining product fibers, anchors, and spectators with their original measures. Pairs that do not cross their pole have zero difference operator. The operators in (21) commute because the pair variable sets are disjoint and each residue location depends only on its own anchor.

Equation (21) retains every cross term. Two simple fused pairs with constituent sets

$$
\{z_i,z_i/a\},\qquad \{z_k,z_k/b\}
$$

interact through all four original factors

$$
W_\delta(z_i/z_k)\,
W_\delta(z_i/(b^{-1}z_k))\,
W_\delta((a^{-1}z_i)/z_k)\,
W_\delta((a^{-1}z_i)/(b^{-1}z_k)).
\tag{22}
$$

For two double poles, $(1-D_j)(1-D_l)$ acts on the complete pole-cleared integrand, including the mixed derivative of their cross-pair factor. Replacing (21) by a product of separately computed scalar cluster weights would omit that interaction.

If the joint pole-isolation assumption fails, the affected pairs belong to a larger analytic component even if the angular contact graph appeared disjoint at the original configuration. The correct operation is then a grouped local contour integral. No composition rule for that case is asserted here.

There is a useful conditional bound on the derivative cost. Let $k$ disjoint contacts be selected, of which $d$ are double poles, and set

$$
q_r=\log(a_r z_{j_r}/z_{i_r}).
$$

Suppose the simultaneously cleared full integrand extends holomorphically to a neighborhood of the closed polydisk $|q_r|\le r_N$, with supremum $M_N$ there. In these coordinates $D_{j_r}=\partial_{q_r}$. Cauchy's estimate for each mixed first derivative and the expansion of the product give

$$
\boxed{
\left|
\prod_{\text{double }r}(1-D_{j_r})
\widehat{\mathcal F}_{\{1,\ldots,k\}}
\right|_{q_1=\cdots=q_k=0}
\le (1+r_N^{-1})^d M_N.
}
\tag{23}
$$

Simple contacts require evaluation only and introduce no derivative factor. If $r_N\ge N^{-K}$ for a fixed $K$ and $d\le N/2$, the logarithm of the derivative overhead in (23) is $O(N\log N)$. This estimate is independent of the contact-strip parameter $C$.

The residue identities above are fixed-rank statements under local isolation. Equation (23) is uniform in rank only when its polydisk radius and boundedness assumptions are supplied uniformly. In particular, it does not assert such a radius for arbitrary moving spectators or bound $M_N$ by the value at the fused point. The complete fused-source action remains in $M_N$.

## Pressure implication

Increasing $C$ changes the width and derivative of a contact strip, but it does not reduce the residue (16). This is an exact obstruction to estimating contact contributions by their ordinary angular volume.

For a fixed number of isolated contacts, with the spectators kept uniformly away from every additional divisor, the derivative multiplier at a double pole is at most polynomial in $N$ when the linear fields are $O(N)$. The fused weight itself is different from the original product weight: it contains (17)--(18), including the complete source. A family of order $N$ fused particles can therefore change an order-$N^2$ action. No sign or suppression follows from the shrinking strip.

The useful reduction is to a signed fused-component problem. One needs the action and phase of the residues, together with the remaining spectator integral. For a component with intersecting contact divisors, the relevant object is a grouped multivariable residue determined by its local contour, rather than a product of independently bounded strip volumes. Its coefficient and any cancellation between possible fusion orders have not been derived here.
