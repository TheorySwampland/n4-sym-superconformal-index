# Uniform approach to a scalar onset

Date: 2026-10-18. The scalar border identity in [scalar-border.md](scalar-border.md) closes the approach to the scalar boundary at one fixed sufficiently small temperature. Its marked-core factorization preserves the original mixed action and reduces the scalar singularity cost to $O(h\log(N/(1-|x_1|)))$. This note supplies the remaining action and normalization bookkeeping, uniform diffuse and phase exclusion, and geometric compactness. The resulting exact coefficient theorem reaches the scalar onset. It also gives the matching geometric upper bound along the outward scalar-dressed ray, but no coefficient lower bound beyond the onset. These new deductions await independent review.

## Domain

Let $t_1,t_2,t_3,t_p$ be independent normalized decay rates, and put $t_q=t_1+t_2+t_3-t_p$. Fix a sufficiently small compact tube around the path (2), restricted to $t_1\ge0$, with

$$
0\le t_1\le L,
\qquad
c\le t_2,t_3,t_p,t_q\le L,
\tag{1}
$$

where $c,L>0$. It contains the path

$$
(t_1,t_2,t_3,t_p)
=(\eta,1-\eta/2,1-\eta/2,1),
\qquad 0\le\eta\le2/3,
\tag{2}
$$

and independent nearby rates on the side $t_1\ge0$. The actual logarithmic radii are $\boldsymbol\beta=\beta t$. The small temperature $\beta$ will be chosen independently of the positive value of $t_1$.

For the scalar fugacity and the other four fugacities write

$$
x=x_1,\quad z=x_2,\quad w=x_3,\quad p=y,\quad q=xzw/p.
$$

Thus $|x|=e^{-\beta t_1}$, and all of $z,w,p,q$ retain decay at least $c\beta$. Additive potentials obey $\sum_i\Delta_i-\sigma-\tau=1$ in the dominant minus box, with the conjugate lift used in the other box.

## Scalar-regular Fourier remainder

Set

$$
g_m=f_m-x^m=(1-x^m)h_m,
\qquad
h_m=\frac{z^m+w^m-p^m-q^m+(x^m-1)(zw)^m}
{(1-p^m)(1-q^m)}.
\tag{3}
$$

The last identity uses $pq=xzw$. Since every term in the numerator of $h_m$ contains at least one of the four uniformly decaying fugacities,

$$
|g_m|\le
\frac{C e^{-c\beta m}}{(1-e^{-c\beta m})^2}
\le\frac{C}{\beta^2m^2}.
\tag{4}
$$

Both constants are uniform down to $t_1=0$ and over the full phase torus. Consequently

$$
\beta^2\sum_{m>M}\frac{|g_m|}{m}\le\frac{C}{M^2}.
\tag{5}
$$

At every fixed rank the scalar-regular factor is

$$
R_N(U)=\sum_{m\ge1}\frac{g_m}{m}p_m(U)p_{-m}(U).
$$

It is analytic on a fixed small gauge annulus of width proportional to $\beta$, uniformly as $t_1\downarrow0$. Its exact scalar Cauchy representation is

$$
\mathcal I_{U(N)}
=\frac{x^{-N(N-1)/2}}{N!}
\int_{\mathbb T^N}
\det\left[\frac1{1-xu_i/u_j}\right]
e^{R_N(U)}\,dU.
\tag{6}
$$

For $r=|x|<1$, Hadamard gives the elementary bound

$$
\left|\det\left[\frac1{1-xu_i/u_j}\right]\right|
\le N^{N/2}(1-r)^{-N}.
\tag{7}
$$

This bound will be used only in regions already separated from the sharp dominant contribution by a fixed action gap. It is not a replacement for the compact central determinant estimate.

Removing the abelian factor costs no further singular power. Indeed

$$
\mathcal I_{U(1)}=(1-x)^{-1}
\exp\left(\sum_{m\ge1}\frac{g_m}{m}\right),
$$

so (4) implies $|\mathcal I_{U(1)}^{-1}|\le2e^{C/\beta^2}$ uniformly in $t_1$. The factor $x^{-N(N-1)/2}$ in (6) has logarithmic modulus at most $C\beta N^2$.

## Uniform diffuse bound

In a dominant phase box write

$$
\Delta_i=d_i+\beta e_i,
\quad \sum_i d_i=1,
\quad \sigma=\beta v_1,\quad\tau=\beta v_2,
\tag{8}
$$

with real $d_i$ in a fixed small neighborhood of $1/3$. The scaled parameters stay in a compact set satisfying (1); the first electric decay may vanish. Let

$$
a_{\sigma,\tau}
=\frac1{2\pi^2}\operatorname{Re}\frac{-i}{\sigma\tau}.
$$

The letter expansion used in squashed-global.md remains uniform for the regular remainder:

$$
\operatorname{Re}g_m
=a_{\sigma,\tau}\frac{\sum_i\sin(2\pi m d_i)}{m^2}
+r_m^{\rm reg},
\qquad
\sum_{m\ge1}\frac{|r_m^{\rm reg}|}{m}\le\frac C\beta.
\tag{9}
$$

For $\beta m\le1$, the same numerator and denominator Taylor expansion gives error $O((\beta m)^{-1})$; subtracting $x^m$ adds at most one. For $\beta m>1$, use the first bound in (4), whose constants do not depend on the first decay. The tail of the displayed leading term is summable. This proves (9) without a tail estimate involving $e^{-\beta t_1m}$.

The Bernoulli gap in squashed-global.md depends on the real $d_i$, not on the lower first decay. It therefore gives

$$
\operatorname{Re}R_N(U)
\le N^2\operatorname{Re}F_0
-\frac c{\beta^2}\sum_{i,j}d_{\mathbb T}(u_i-u_j)^2
+\frac{CN^2}{\beta},
\quad
F_0=-\frac{\pi i d_1d_2d_3}{\sigma\tau}.
\tag{10}
$$

The difference between $F_0$ and the exact cubic $\mathcal F$ is $O(\beta^{-1})$ uniformly on (8). Equations (6)–(7), the exact cover's variance gap, and (10) imply

$$
\boxed{
\begin{aligned}
\log|I_{N,\mathrm{diffuse}}|
\le{}&(N^2-1)\operatorname{Re}\mathcal F
-c\frac{\kappa D^2}{\beta^2}N^2
+\frac{C(N^2+1)}\beta\\
&+CN\log\frac{CN}{1-|x|}+\frac C{\beta^2}.
\end{aligned}}
\tag{11}
$$

The estimate is for the actual diffuse subset. Its constants are independent of $t_1>0$. First fix $D,\kappa$ and choose $\beta\le c'\kappa D^2$. For every fixed positive $t_1$, the last line is subexponential on the rank-squared scale and the diffuse contribution has a strict gap. The same conclusion holds along any sequence with $\log(1/(1-|x_N|))=o(N)$, including polynomially small first decays.

## Uniform exterior phase gap

At fixed rates and phases define the continuous regular energy

$$
\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|\rho_m|^2,
\qquad \rho\in\operatorname{Prob}(\mathbb T).
\tag{12}
$$

Unlike the Haar energy, this series converges absolutely. Equation (5) gives a uniform temperature-normalized tail. Its fixed-mode limits are the same as those of the original letter: $g_m=f_m-x^m$ and $\beta^2x^m\to0$. Hence the complete angular-root classification and Bernoulli variational bound in cardy-bound.md and cardy-torus-variational.md apply to (12), now uniformly over the compact set (1).

More explicitly, every nonzero limiting energy has the previously established form

$$
\frac1{k^3}A(U,V)\mathcal F_{\rm per}(\delta,\rho),
\qquad
A(U,V)=-\frac{2(U+V)}{(1+U^2)(1+V^2)}.
\tag{13}
$$

The maximum is $C_0=\pi^3/(6\sqrt3)$ and its only phase locations are the two conjugate Cardy configurations. The scalar representative is $\delta_i=1/3$ with negative angular offsets $U=V=-1/\sqrt3$, or its conjugate. Joint angular roots of order $k\ge2$ have a strict smaller bound. The leading expression contains no electric decay ratios.

Fix nested phase boxes around these two configurations. Compactness, the strict equality classification, and the uniform tail (5) give a fixed $\gamma>0$ and a sufficiently small $\beta_0>0$, independent of $t_1$, such that on their exterior

$$
\sup_\rho\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
\le\frac{C_0-\gamma}{\beta^2t_pt_q}.
\tag{14}
$$

The unique formal central-cell maximum extends over (1), including $t_1=0$, by the same compact limiting-phase argument as in compact-eta-upper.md. That argument uses bounded electric ratios, not a positive lower bound for every one of them. It gives

$$
P(\beta t)=\frac{C_0}{\beta^2t_pt_q}+O(\beta^{-1})
\tag{15}
$$

uniformly, with a strictly negative phase Hessian. Reduce $\beta_0$ so that (14) lies below (15) by a fixed multiple of $\beta^{-2}$. Applying (7) in (6) proves the corresponding exact-index exterior gap for every fixed $t_1>0$. Its additional logarithmic cost is the last line of (11). The first decay can thus approach zero without changing the temperature threshold; only the rank threshold may depend on that decay.

## Uniform geometric compactness

The global geometric argument in positive-scalar-entropy.md also admits a temperature threshold independent of the first decay. It does not require the physical canonical cost to control $|q_1|$ directly.

Write $j=(j_1+j_2)/2$. Choose a small fixed $c_*>0$ so that the vector

$$
(t_1,t_2,t_3,t_p-c_*,t_q-c_*)
\tag{16}
$$

lies in the dual of the pairwise-sum cone, uniformly on a sufficiently small compact neighborhood of (2). This can be checked without a cone theorem. Its entries are nonnegative, and each is at most half their sum: for an electric entry the complementary two electric rates have a uniform positive sum, while for either spin entry the other spin rate is positive. If one physical component is $-a<0$, the other four are at least $a$; the resulting cost is nonnegative precisely by these sum inequalities. If all components are nonnegative the claim is immediate. Therefore

$$
\sum_i t_iq_i+t_pj_1+t_qj_2\ge2c_*j
\tag{17}
$$

uniformly down to $t_1=0$.

Retain $Q=\sum_iq_i$, $K=\sum_{i<j}q_iq_j$, and $T=q_1q_2q_3$. The exact sheet inequality established in positive-scalar-entropy.md is

$$
\frac12j^2+(Q+1/2)j\ge\frac89QK,
\qquad Q\ge\sqrt{3K}.
\tag{18}
$$

For $K\ge1$ it gives $j\ge c\min(\sqrt{QK},K)\ge c'K^{3/4}$. A symmetric trial core has canonical value at least $c\beta^{-2}$ uniformly on (1). At any maximizing sequence, (17), $S\le2\pi\sqrt K$, and (18) imply

$$
K\asymp\beta^{-4},\qquad
j=O(\beta^{-3}),\qquad
Q=O(\beta^{-2}),
\tag{19}
$$

with uniform constants. The last implication follows exactly as before: $Q\ge K$ would force $j\ge cK$, a contradiction for small $\beta$, while $Q<K$ gives $j\ge c\sqrt{QK}$. Pair inequalities then bound every $q_i$ and both spins. Thus all maximizing cores lie in the same compact set after the rescaling $\bar q_i=\beta^2q_i$, $\bar j_a=\beta^3j_a$.

The limiting constrained objective and its unique nondegenerate maximizer are unchanged. The smooth finite-temperature perturbation and implicit-function argument therefore prove, uniformly through $t_1=0$, that the global geometric maximizing core is the formal branch and

$$
\mathcal G_{\rm geom}(\boldsymbol\beta)=P(\boldsymbol\beta).
\tag{20}
$$

At $t_1=0$, a nonnegative dressing in $q_1$ has zero canonical cost. This creates a dressing degeneracy but does not change the unique maximizing core or invalidate (19).

## Marked mixed action

Apply the scalar-border expansion to an exact sparse cell from clump-decomposition.md. Retain its original external count $h$, original core rank $n=N-h$, original core mean $c$, and actual interval $J-c$. Let $\ell\le2h$ core coordinates be marked in one border term. The remaining principal core has

$$
m=n-\ell\ge N-3h.
\tag{21}
$$

Write the original external differences as $d_e=t_e-c$, and let

$$
Q=\sum_{e=1}^h d_e^2,\qquad U=\sum_{e=1}^h d_e,
\qquad S_X=\sum_{a=1}^{\ell}\xi_a,\qquad Q_X=\sum_{a=1}^{\ell}\xi_a^2.
$$

All marked coordinates remain on the original core interval, so $|\xi_a|\le2D$. They create no light or crossed-heavy wall. Thus the original frozen lists $\mathscr L,\mathscr H$, their counts $f\le3h,v\le3h$, and the effective level

$$
M=N-v
\tag{22}
$$

remain unchanged. Only the integrated rank changes. In particular $|M-m|=|h+\ell-v|\le3h$.

Use the physical variables $x=i\xi/s$, with $P=s^2$ and $S=\sigma+\tau$. The marked coordinates impose the exact affine target

$$
T'=-\frac{iS_X}{s}.
\tag{23}
$$

For the enlarged external list, $U'=U+S_X$ and $Q'=Q+Q_X$. Hence

$$
U'-isT'=U.
\tag{24}
$$

There is no recentering error in this identity. Substituting it into the general affine scalar formula of squashed-light-interface.md, equation (27), gives

$$
\begin{aligned}
E_{\rm mix}'={}&\frac{\pi i}{P}\left[N(Q+Q_X)-U^2\right]
+m\sum_{(e,i)\in\mathscr H}j_i(r_e)\\
&-\frac{2\pi iS_X}{P}
\sum_{(e,i)\in\mathscr H}\varepsilon_e
\left(r_e+\frac S2-\Delta_i\right),
\end{aligned}
\tag{25}
$$

where $r_e=|d_e|$ and $j_i$ is the exact branch difference in that interface. Every baseline constant $K_{\rm pair}$ is retained for every original pair. Dividing a cross pair by its scalar Cauchy factor, as required by scalar-border.md, places the remaining physical scalar multiplier in its analytic numerator and does not change (25).

The real coefficient of $Q_X$ is negative in the fixed angular sector, so that term can be discarded in an upper estimate. The leading positive heavy correction has coefficient $m\le n$, and therefore is no larger than in the original coercivity estimate. The last line of (25) has modulus at most $Ch^2D/\beta^2$, because $|S_X|\le4hD$, $v\le3h$, and the other factors stay bounded. The bounded scaled subleading potentials contribute $O(Nh/\beta)$ as before. Consequently

$$
\boxed{\operatorname{Re}E_{\rm mix}'
\le-c\frac{NQ}{\beta^2}
+C\frac{Nh}{\beta}+C\frac{h^2}{\beta^2}.}
\tag{26}
$$

The coercive quantity is the original $Q$; it has not been replaced by a distance condition on the promoted coordinates.

## Uniform sparse density

The remaining analytic and scalar factors have the following bounds.

* Every original light first-flavor factor has its matching physical scalar zero $1-e^{2\pi s y}$. The first-pole removal lemma of scalar-border.md therefore gives the compact Geronimus bound with fixed strip constants and the original allowance $CN\sum_e(1+a_e^2)\le CNf\Gamma^2/\beta^2+CNf$. The other light flavors already have fixed strip margins.
* The principal-intersection factor $v_{P,Q}$ has analytic logarithmic norm $O(h)$. Original near-core pairs and all promoted pairs have the removable vector/Haar quotient described in scalar-border.md, equations (19)–(21), with one-body cost $Ch/\beta$. For original separated external pairs the Haar denominator is uniformly bounded. Heavy and central modular remainders retain their common analytic-width and exponentially small source bounds. The total additional one-body cost is at most $Ch/\beta+Ch\epsilon_{\beta,D}$.
* The marked-only regular factor involves at most $3h$ variables. Equation (4) gives logarithmic modulus $O(h^2/\beta^2)$. Dividing it by the baseline constants and Gaussian factors already retained in (25) has the same bound. The change in the diagonal Cartan factor has only $O(h)$ terms and fits this allowance for $h\ge1$. Pair constants involving the remaining core were retained in (25); none is estimated by an $O(Nh/\beta^2)$ error.
* The pure reference change from level $M$ to level $N$ is still the exact one in squashed-light-interface.md, equation (33), with integrated rank $m$. Its logarithmic modulus is $O(Nh)$. The compact determinant deficit satisfies $|M-m|\le3h$ and has the same order of cost. The scalar power $x^{-b_N+b_m+am}$ in scalar-border.md has logarithmic modulus $O(\beta Nh)$.
* The marked coarea factor is exactly $\sqrt{n/m}\,m!/n!$. It is bounded above by a fixed constant and introduces no missing factorial. The marked integrations have total dimension at most $2h$ and actual hyperbolic side lengths $O(D/\beta)$. Together with the original external scale factors this costs at most $(C/\beta)^{3h}$. The original external factor $1/h!$ remains. The block expansion and unmatched determinants cost $\exp[Ch\log(N+1)]$, and every approaching scalar entry is confined to a factor $(1-|x|)^{-2h}$.

All claims in this list refer to the original cube section with the exact target (23). Its compact norm permits this affine target. The contact factors cancel in the natural light-block convention, including the affine factor, exactly as in squashed-light-interface.md, equation (26).

Choose the sparse fraction so that $m\asymp M$, $m\le2M$, and the original light count meets the fixed compact-theorem flavor threshold. Gaussian source integration retains the same quadratic field norm and $f$-linear source allowance. Combining these estimates with (26) gives

$$
\begin{aligned}
\log|\rho_h|-\log\frac{(C/\beta)^{Ch}}{h!}
\le{}&-c\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}
+C\frac{Nh}{\beta}\\
&+C'Nh\epsilon_{\beta,D}
+Ch\log\frac{CN}{1-|x|}.
\end{aligned}
\tag{27}
$$

All constants in (27) are independent of the first positive decay. They are fixed before $D$ is decreased. In particular the $f^2\log(1/\eta)$ term of the ungrouped conditional estimate is absent. The additional singular cost is on the original external count, not on all pairs of approaching flavors.

## Fixed-temperature closure

Use the same light-distance inequality as in the original cover:

$$
Q\ge\frac{D^2}{4}(h-w)+\frac w{16},\qquad w\le f\le3w.
\tag{28}
$$

First choose the fixed analytic-margin ratio $C_*$, then $D$ small enough to absorb $ANf\Gamma^2/\beta^2$ by (28), then a fixed $\kappa$ small enough to absorb $Bh^2/\beta^2$. Finally choose sufficiently small fixed $\beta$ to absorb $CNh/\beta+C'Nh\epsilon_{\beta,D}$ and to satisfy the diffuse condition in (11). All these choices are independent of $t_1$.

For every fixed positive $t_1$, eventually

$$
C\log\frac{CN}{1-|x|}\le c\frac{ND^2}{\beta^2}.
\tag{29}
$$

The label and scalar-border term in (27) is therefore absorbed by a remaining fraction of the same external action. More quantitatively, the complete sparse sum has the form

$$
e^{-(N^2-1)\operatorname{Re}\mathcal F}|I_{N,\rm sparse}|
\le C_\beta N^p\sum_{h\ge1}\frac h{h!}
\left[
\left(\frac C\beta\right)^C
\left(\frac{CN}{1-|x|}\right)^C
e^{-cND^2/\beta^2}
\right]^h.
\tag{30}
$$

At fixed $t_1>0$ the bracket tends to zero exponentially in $N$. Thus the sparse contribution is exponentially smaller than the exact Cardy scalar. The zero-external central cubes have fixed real bracket margins and the original sharp bound $C_\beta N$ uniformly down to $t_1=0$. Equation (11) controls the diffuse complement. On each compact subset of the positive-decay physical domain, enlarging the prefactor to cover finitely many small ranks gives

$$
\boxed{
|I_N(w)|\le C_{\beta,K}N
e^{(N^2-1)\operatorname{Re}\mathcal F(w)}.
}
\tag{31}
$$

The temperature threshold is independent of the compact set's lower first decay. The rank threshold and the finite prefactor may depend on it. There is no assertion that (31) has a finite prefactor at an actual scalar pole.

Use the fixed-period chart of compact-eta-upper.md, which holds $\Delta_1$ fixed while varying the period ratio. The pole-cleared estimates above hold on its fixed good circle; the original index is holomorphic throughout the disk for every positive first decay. Maximum modulus extends (31) to the disk. Its positive-decay interior is connected and contains four independent complex directions around every point of (2) with $\eta>0$, together with the equal-decay anchor. On compact subsets, the prefactor in (31) is rank independent. Equation (14) and its conjugate complement the two physical boxes, giving

$$
\limsup_{N\to\infty}\frac1{N^2}
\log\max_{\theta\in\mathbb T^4}
|I_N(e^{-\boldsymbol\beta+i\theta})|
\le P(\boldsymbol\beta)
\tag{32}
$$

for all positive rates in the open tube, at one fixed sufficiently small temperature.

The explicit upper estimates also allow any sequence with $\log(1/(1-|x_N|))=o(N)$. This is an upper-bound statement. A rank-dependent lower bound is unnecessary for the endpoint coefficient conclusion below and is not inferred from unquantified propagation constants.

## Onset coefficient rate

Connected analytic propagation from the known equal-decay anchor, followed by the four-radius squared-norm and eight-tilt argument, now proves

$$
s_-(\alpha_\eta)=s_+(\alpha_\eta)
=P(\beta t^\eta)+\beta t^\eta\cdot\alpha_\eta,
\qquad
\alpha_\eta=-\nabla P(\beta t^\eta),
\tag{33}
$$

for every fixed $\eta>0$, with the same temperature threshold. The global geometric identification is (20). The order remains $N\to\infty$ first at each fixed positive radius, followed by the window limit.

Let

$$
\alpha_0=\lim_{\eta\downarrow0}\alpha_\eta,
\qquad
S_0=P(\beta t^0)+\beta t^0\cdot\alpha_0.
\tag{34}
$$

The finite-dimensional branch is continuous at zero. For every prescribed window around $\alpha_0$, a sufficiently small window around some fixed $\alpha_\eta$ lies inside it. Equation (33), with the rank limit taken before $\eta$ is decreased, therefore gives $s_-(\alpha_0)\ge S_0$. Conversely, (32) at positive radii gives the local coefficient upper bound $s_+(\alpha_0)\le P(\beta t^\eta)+\beta t^\eta\cdot\alpha_0$. Letting $\eta\downarrow0$ proves

$$
\boxed{s_-(\alpha_0)=s_+(\alpha_0)=S_0
=\widehat s_{\rm dress}(\alpha_0).}
\tag{35}
$$

On the symmetric angular and transverse slice, the explicit onset family is

$$
\alpha_0=(a_*,B,B,0),\qquad
B=\frac{s^3-s}{2},\qquad a_* =\frac{s^3}{2},
\qquad
\beta=\frac{\pi}{\sqrt{(s+1)(3s-1)}},
\tag{36}
$$

with $s$ sufficiently large. Its entropy is the regular core entropy specified by (34), equivalently the formal endpoint value in plateau-approach.md. This does not reach the finite benchmark $B=3$ unless its temperature is separately shown to lie below the proved threshold.

For every $a\ge0$, put $\alpha_a=\alpha_0+a(1,0,0,0)$. Since the first radius vanishes at the limiting canonical point, the same positive-radius upper bound gives

$$
\boxed{s_+(\alpha_a)\le S_0.}
\tag{37}
$$

The geometric dressed entropy on this ray is exactly $S_0$: adding nonnegative first-scalar dressing to the maximizing core achieves it, while the zero-first-radius canonical bound (20) gives the reverse inequality. Thus (37) is the sharp geometric upper bound throughout this high-density dressed ray. Neither the scalar denominator nor the onset window argument alone supplies its matching lower bound. The subsequent retained-residue, filter, and global-continuation argument now establishes that lower bound for every $a>0$ and an open four-dimensional neighborhood; see [scalar-dressed-region.md](scalar-dressed-region.md).
