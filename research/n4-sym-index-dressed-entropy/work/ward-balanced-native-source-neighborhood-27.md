# Balanced native source and its accretive neighborhood

Date: 2026-10-23. On the balanced native surface $h=qv$, the complete Haar bath has a rank-independent estimate for every finite collection of power-sum marks throughout the strict complex $(q,v)$ bidisk. Its joint Taylor coefficient norm has only a quadratic loss in the number of marks, and its exponential source cost is the sum of two thermal gap inverses. The same complete signed integral remains controlled in an explicit neighborhood of $w=1$ after the physical substitution $h=quw$, while retaining the original bath variable $q$. That neighborhood does not contain the physical corner contour. These deductions await separate review.

## Complete marked integral

For a finite multiindex $\mathbf j=(j_m)_{m\ge1}$ of nonnegative integers, set

$$
R=\sum_mj_m,\qquad
X_m(U)=\frac{|p_m(U)|^2}{m},
$$
$$
\mathcal M_{N,\mathbf j}(q,v)
=\mathbb E_{U(N)}\left[
\prod_mX_m(U)^{j_m}
\exp\left(\sum_{m\ge1}f_m(q,v)X_m(U)\right)
\right],
$$
$$
f_m=1-a_m,\qquad
a_m(q,v)=\frac{(1-q^m)(1-v^m)}{1-(qv)^m}.
\tag{1}
$$

This retains the full bath and every endpoint. In the normalization of [the complete native packet](ward-native-accretive-thermal-packet.md), its marked version is

$$
\mathcal S_{N,\mathbf j}(q,v)
=\frac{\mathcal M_{N,\mathbf j}(q,v)}{(qv;qv)_\infty}.
\tag{2}
$$

For $j_1=r$ and all other marks zero, (2) is exactly that note's $\mathcal S_{N,r}(q,h,u)$ restricted to $(h,u)=(qv,v)$. The normalization $X_m=|p_m|^2/m$ in higher modes is explicit; no source-degree factorial has been absorbed into (1).

## Sharp balanced accretivity

Fix $0<Q,V<1$ and define

$$
\delta_m(Q,V)
=\frac{(1-Q^m)(1-V^m)}{1-(QV)^m}.
\tag{3}
$$

Then, for all $|q|\le Q$, $|v|\le V$,

$$
\boxed{\operatorname{Re}a_m(q,v)\ge\delta_m(Q,V)>0.}
\tag{4}
$$

The bound is sharp, with equality at $q=Q,v=V$. To prove it, put $C(z)=(1+z)/(1-z)$. Direct algebra gives

$$
a_1(q,v)=\frac{2}{C(q)+C(v)}.
\tag{5}
$$

The image of $|z|\le Q$ under $C$ is the disk with real center $(1+Q^2)/(1-Q^2)$ and radius $2Q/(1-Q^2)$. The sum of the two Cayley disks is a disk with center $A>0$ and radius $B<A$. Inversion maps it to another disk; the minimum real part of $2/z$ on the original disk is $2/(A+B)$. Since

$$
A+B=\frac{1+Q}{1-Q}+\frac{1+V}{1-V},
$$

this minimum is precisely $\delta_1$. Applying the same argument to $q^m,v^m$ proves (4).

The source gap has the useful exact form

$$
\boxed{
\delta_m^{-1}
=\frac1{1-Q^m}+\frac1{1-V^m}-1.
}
\tag{6}
$$

Thus there is a sum of gap inverses, rather than their product.

## Every finite mark

The exact stable Haar moment inequality is

$$
\mathbb E_{U(N)}\prod_mX_m^{k_m}\le\prod_m k_m!.
\tag{7}
$$

Indeed, for the power partition $\rho=(1^{k_1}2^{k_2}\cdots)$, Haar orthogonality gives
$\mathbb E|p_\rho|^2=\sum_{\ell(\lambda)\le N}\chi^\lambda(\rho)^2\le z_\rho=\prod_m m^{k_m}k_m!$.

Since $0<\delta_m\le1$, (4) bounds the modulus of the exponential in (1) by $\exp(\sum_m(1-\delta_m)X_m)$. Expanding this nonnegative majorant and applying (7) proves

$$
\boxed{
\sup_{|q|\le Q,|v|\le V}|\mathcal M_{N,\mathbf j}|
\le\mathcal P(Q,V)\prod_mj_m!\,\delta_m^{-j_m},
}
\tag{8}
$$
$$
\mathcal P(Q,V)=\prod_{m\ge1}\delta_m^{-1}
=\frac{(QV;QV)_\infty}{(Q;Q)_\infty(V;V)_\infty}.
\tag{9}
$$

Here the elementary sum in each marked mode is
$\sum_{k\ge0}(1-\delta)^k(k+j)!/k!=j!\delta^{-j-1}$.
All products converge at strict radii, and every bound is independent of $N$.

The scalar in (2) costs at most $(QV;QV)_\infty^{-1}$. Consequently its complete marked bound simplifies to

$$
\boxed{
\sup_{|q|\le Q,|v|\le V}|\mathcal S_{N,\mathbf j}|
\le\frac{\prod_mj_m!\,\delta_m^{-j_m}}
{(Q;Q)_\infty(V;V)_\infty}.
}
\tag{10}
$$

No absolute value has been taken in a Macdonald edge or spectral-projector expansion. The only positive comparison is for the already-contracted Haar integral on the balanced surface, where (4) supplies accretivity for every parameter phase.

## Joint coefficient norm

Write $\|F\|_{Q,V}=\sum_{a,b\ge0}|[q^av^b]F|Q^aV^b$. Set

$$
Q_*=(1+Q)/2,\qquad V_*=(1+V)/2,
$$
$$
\mathcal C(Q,V)=
\frac{e^2}
{(1-Q)(1-V)(Q_*;Q_*)_\infty(V_*;V_*)_\infty}.
\tag{11}
$$

Then

$$
\boxed{
\|\mathcal S_{N,\mathbf j}\|_{Q,V}
\le\mathcal C(Q,V)(R+2)^2
\prod_mj_m!\,\delta_m(Q,V)^{-j_m}.
}
\tag{12}
$$

To obtain a single prefactor for every source multiindex, use Cauchy radii

$$
Q_R=Q+\frac{1-Q}{R+2},\qquad
V_R=V+\frac{1-V}{R+2},\qquad
t_R=\frac{R+1}{R+2}.
$$

Concavity of $x\mapsto1-(1-x)^m$ gives
$1-Q_R^m\ge t_R(1-Q^m)$, and similarly for $V$. The denominator in (3) decreases as the radii increase. Hence

$$
\delta_m(Q_R,V_R)\ge t_R^2\delta_m(Q,V)
\quad\hbox{for every }m,
\qquad t_R^{-2R}\le e^2.
\tag{13}
$$

The two Cauchy geometric sums cost at most $(R+2)^2/[(1-Q)(1-V)]$, while the product prefactor at $(Q_R,V_R)$ is bounded by its value at $(Q_*,V_*)$. This proves (12). The power $R$ is the number of paired marks, not the total mode degree $\sum_m m j_m$.

For the first-mode exponential source, put

$$
\mathcal E_N(q,v;s)
=\sum_{r\ge0}\frac{s^r}{r!}\mathcal S_{N,r}(q,v),
\qquad x=\frac{S}{\delta_1(Q,V)}.
$$

The full three-variable Wiener norm therefore satisfies

$$
\boxed{
\|\mathcal E_N\|_{Q,V,S}
\le\mathcal C(Q,V)\frac{4-3x+x^2}{(1-x)^3},
\qquad 0\le x<1.
}
\tag{14}
$$

This explicitly sums every source degree and every bath degree on the balanced surface. At $Q=V=e^{-\eta/2}$, the source gap is $\delta_1=\tanh(\eta/4)\sim\eta/4$, so the source cost is polynomial in the inverse tangential gap.

## Physical residual with the bath retained

Now set $h=quw$ and keep the physical second electric variable $u$ independent of $q$. Let $v=uw$, so $h=qv$. The actual baseline coefficient splits exactly as

$$
1-\frac{(1-q^m)(1-u^m)}{1-h^m}
=f_m(q,uw)+d_m(q,u,w),
$$
$$
\boxed{
d_m=\frac{u^m(1-q^m)(1-w^m)}{1-(quw)^m}.
}
\tag{15}
$$

In particular, the original bath $q$ is unchanged. At the pair-kernel level, with

$$
B_{\rm act}(z)
=\frac{(z;h)_\infty(quz;h)_\infty}
{(qz;h)_\infty(uz;h)_\infty},\qquad
B_{\rm bal}(z)
=\frac{(z;h)_\infty(hz;h)_\infty}
{(qz;h)_\infty(uwz;h)_\infty},
$$

the exact quotient is

$$
\frac{B_{\rm act}(z)}{B_{\rm bal}(z)}
=\frac{(quz;h)_\infty(uwz;h)_\infty}
{(hz;h)_\infty(uz;h)_\infty}.
\tag{16}
$$

Multiplying (16) in both orientations, together with the diagonal factor of the Haar exponential, recovers (15). The diagonal factor must be retained when using only unordered eigenvalue pairs.

## A uniform neighborhood

Fix $0<Q,U<1$. Suppose

$$
|q|\le Q,\quad |u|\le U,\quad |w|\le1,
\quad |1-w|\le\epsilon.
$$

Define

$$
s_m=
\frac{\epsilon mU^m(1+Q^m)}{(1-Q^m)(1-U^m)},
\qquad
s=\frac{\epsilon U(1+Q)}{(1-Q)(1-U)}.
\tag{17}
$$

Then $s_m\le s$ for every $m$, and $\sum_ms_m<\infty$. Indeed,
$mU^m/(1-U^m)\le U/(1-U)$ and $(1+Q^m)/(1-Q^m)\le(1+Q)/(1-Q)$.
Since $|1-w^m|\le m\epsilon$, (15) gives

$$
|d_m|\le s_m\delta_m(Q,U).
\tag{18}
$$

The balanced comparison uses $|uw|\le U$ in (4). If $s<1$, the actual coefficient consequently satisfies

$$
\operatorname{Re}\frac{(1-q^m)(1-u^m)}{1-(quw)^m}
\ge\Delta_m:=(1-s_m)\delta_m(Q,U)>0.
\tag{19}
$$

Define $\mathcal S^{\rm act}_{N,\mathbf j}$ by (1)–(2), replacing $f_m$ by the left-hand side of (15) and the scalar by $(quw;quw)_\infty^{-1}$. Exactly the same Haar moment calculation proves the complete signed-integral bound

$$
\boxed{
|\mathcal S^{\rm act}_{N,\mathbf j}|
\le\mathcal A(Q,U,\epsilon)
\prod_mj_m!\left[(1-s)\delta_m(Q,U)\right]^{-j_m},
}
\tag{20}
$$
$$
\mathcal A(Q,U,\epsilon)
=\frac1{(QU;QU)_\infty}\prod_{m\ge1}\Delta_m^{-1}<\infty.
\tag{21}
$$

The product is finite because $1-\delta_m$ and $s_m$ are summable. It is essential to keep the modewise $s_m$ in (21): replacing every $s_m$ there by the constant $s$ would produce a divergent product. Equation (20) is uniform in rank and in the entire stated neighborhood, and it concerns the exact actual kernel after the full thermal contraction.

For a fixed $w$ in a smaller such neighborhood, the estimate also gives a joint $(q,u)$ Wiener bound with one quadratic source-count loss. One explicit sufficient choice is to impose (17) with $s_*<1$ at the fixed midpoint radii $Q_*=(1+Q)/2$, $U_*=(1+U)/2$. Cauchy radii as in (13) then give

$$
\|\mathcal S^{\rm act}_{N,\mathbf j}(\cdot,\cdot,w)\|_{Q,U}
\le\frac{e^2\mathcal A(Q_*,U_*,\epsilon)}{(1-Q)(1-U)}
(R+2)^2\prod_mj_m!\left[(1-s_*)\delta_m(Q,U)\right]^{-j_m}.
\tag{22}
$$

This is not a Taylor coefficient norm in $w$ about zero. Its $w$ domain is the neighborhood $|w|\le1$, $|1-w|\le\epsilon$.

## Remaining physical scale

At the corner radii of [the positive-pressure criterion](corner-positive-pressure-criterion.md),

$$
Q=U=e^{-\eta/2},\qquad
|w|=W=e^{-c/\theta+\eta},\qquad
\eta=\theta^{-\kappa},\quad\kappa>1,
$$

the sufficient neighborhood width in (17) is

$$
\epsilon<\frac{(1-Q)(1-U)}{U(1+Q)}
\sim\frac{\eta^2}{8}.
\tag{23}
$$

Even the positive radial point $w=W$ has $|1-W|\sim c/\theta$, which is much larger than this sufficient width. The full $w$ coefficient contour also contains phases far from $1$. Thus neither (20) nor (22) establishes the full physical coefficient estimate. This comparison is a limitation of the proved neighborhood, not a claim that the signed kernel becomes large at its boundary.

The balanced all-mode bound (12), the summed source estimate (14), and the actual-kernel neighborhood estimate (20) are the positive results. Extending them to the full independent $w$ contour still requires a signed estimate for the residual in (15).
