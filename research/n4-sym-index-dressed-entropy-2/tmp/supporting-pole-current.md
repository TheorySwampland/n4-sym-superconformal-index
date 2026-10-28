# Complete auxiliary-pole cap cancellation

Date: 2026-10-28. Tenth analytic batch. Status: an evaluated complete transported cap packet, with a uniform finite-jet error. No full-index pressure estimate is claimed. New derivations await independent review.

The unit entry and ninth continuation were read in full. The candidate may be the rational supporting phase or the exact optimizing phase. The proof uses only the balanced radii

\[
|u|=|v|=t=\frac14,\qquad u=v,\qquad p=q,
\qquad x u^2=p^2,\qquad |x|=e^{-\delta},
\quad |p|=t e^{-\delta/2}.
\tag{1}
\]

In particular it applies to $\delta_N=1/\log(N+e)$ through every sufficiently large integer rank.

Move one original gauge circle from radius one to $R_\delta=e^{3\delta/4}$. The complete transported Bethe cap contains all $2(N-1)$ nearby zeros for the explicit auxiliary twist below. Its translated counterpart is exactly $1/\kappa_i$ times it. Their prescribed signed combination is therefore zero, before spectator integration and before summing any other face. The same zero holds for the entire weighted period-and-face packet when any subset of original circles undergoes this pole-free physical deformation.

This removes the approaching auxiliary double pole from that completed transport at exactly zero error. It does not replace the remaining physical period by the rational Bethe reference or the basic residue.

## Full physical form

Let $n=N-1$, fix the quotient coordinate $z_N=1$, and use the complete pair kernel and multiplier

\[
W(z)=\frac{\Gamma_e(xz;p,p)\Gamma_e(x/z;p,p)
\Gamma_e(uz;p,p)^2\Gamma_e(u/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)},
\]
\[
R(z)=-z\frac{\theta_p(xz)\theta_p(uz)^2}
{\theta_p(x/z)\theta_p(u/z)^2},
\qquad W(pz)=R(z)W(z).
\tag{2}
\]

Put

\[
\mathcal W(\mathbf z)=\prod_{a<b}W(z_a/z_b),
\quad A_i=\prod_{j\ne i}R(z_i/z_j),
\quad \mathcal I_1=(p;p)_\infty^2\Gamma_e(x;p,p)\Gamma_e(u;p,p)^2.
\]

The original SU index is

\[
I_N=\frac{\mathcal I_1^n}{N!}
\int_{\mathbb T^n}\mathcal W(\mathbf z)
\prod_{j=1}^n\frac{dz_j}{2\pi i z_j}.
\tag{3}
\]

The quotient normalization is the original one; no decoupled U(1) is added. Equivalently, common rescaling lifts every ratio contour below to a determinant-one contour.

Let $T_i$ multiply $z_i$ by $p$. Exact ellipticity gives

\[
T_jA_i=A_i,\qquad T_i\mathcal W=A_i\mathcal W.
\]

For nonzero auxiliary parameters $\kappa_j$, define

\[
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W}{\prod_{j=1}^n(1-\kappa_jA_j)}
\prod_{j=1}^n\frac{dz_j}{2\pi i z_j}.
\tag{4}
\]

All modes and the full SU factor remain present.

## A physical homotopy crossing the auxiliary divisor

Set

\[
R_\delta=e^{3\delta/4}.
\tag{5}
\]

For a subset $S\subset\{1,\ldots,n\}$, let $\gamma_s^S$ have gauge-circle radius $R_\delta^s$ in the coordinates of $S$ and radius one elsewhere, $0\le s\le1$. Every pair ratio throughout this homotopy obeys

\[
e^{-3\delta/4}\le |z_a/z_b|\le e^{3\delta/4}.
\tag{6}
\]

This is a pole-free homotopy for the full physical form in (3). The nearest scalar poles have ratio moduli $e^{-\delta}$ and $e^{\delta}$, strictly outside (6). The nearest other electric poles have moduli $t$ and $t^{-1}$; their descendants are farther away. The complete reciprocal vector pair is a theta product and has zeros, not additional poles, in this band. Equivalently the scalar and regular plethystic pair series converge absolutely because

\[
|x|R_\delta=e^{-\delta/4}<1,
\qquad tR_\delta<1
\]

for sufficiently small $\delta$.

In contrast, the auxiliary doubled-flavor poles have modulus

\[
\left|\frac up\right|=e^{\delta/2},
\]

strictly between one and $R_\delta$. They are crossed between every moved and unmoved gauge block. Their approaching location therefore causes no physical pole in this homotopy.

## Uniform twist and complete one-circle zero group

For $0<\delta\le1/4$, put

\[
C_\delta=2^{32}\delta^{-3},\qquad
M_{N,\delta}=C_\delta^{N-1},\qquad
0<|\kappa_j|\le\frac1{4M_{N,\delta}}.
\tag{7}
\]

These explicit small twists identify a complete cap group without assuming that a subset of roots dominates.

The full pair multiplier obeys

\[
\boxed{|R(z)|,\ |R(z)|^{-1}\le C_\delta
\quad\text{on }|z|=1\text{ and }|z|=R_\delta.}
\tag{8}
\]

Here is a phase-independent bound. Put $s=u/p$, so $x=s^{-2}$ and $|s|=e^{\delta/2}$. Theta quasiperiodicity rewrites (2) as

\[
R(z)=-z^{-3}
\frac{\theta_p(xz)\theta_p(sz)^2}
{\theta_p(x/z)\theta_p(s/z)^2}.
\tag{9}
\]

Every theta argument on either boundary has modulus between $e^{-2\delta}$ and $e^{2\delta}$; its distance in modulus from one is at least $\delta/8$. For such arguments the theta product gives

\[
\frac18|1-w|<|\theta_p(w)|<4|1-w|,
\qquad |p|\le\frac14.
\tag{10}
\]

Indeed the remaining product is bounded between
$\prod_{k\ge1}(1-2\cdot4^{-k})^2>1/8$ and
$\prod_{k\ge1}(1+2\cdot4^{-k})^2<4$.
Thus each theta factor is at least $\delta/64$ and at most $12$ on these boundaries. The prefactor in (9), and its inverse, cost less than two. The conservative constant in (8) follows.

Now move only coordinate $i$, with all spectator circles still original. In its annulus

\[
\mathfrak A_i=\{1<|z_i|<R_\delta\},
\]

$A_i$ has precisely the $N-1$ poles

\[
z_i=(u/p)z_j,\qquad j\ne i,
\tag{11}
\]

each of order two, counted with multiplicity when spectator positions coincide. It has no zero in this annulus. The scalar zero lies at modulus $e^\delta>R_\delta$; the inverse doubled-flavor zero lies at modulus $e^{-\delta/2}<1$; all other theta lifts are farther away.

For $j\ne i$, $A_j$ is holomorphic throughout $\mathfrak A_i$. Its varying factor is $R(z_j/z_i)=R(z_i/z_j)^{-1}$, which has no pole there. The maximum principle and (8) give

\[
|A_j|\le M_{N,\delta}\quad(j\ne i)
\quad\text{throughout }\overline{\mathfrak A_i},
\]
\[
|A_i|\le M_{N,\delta}\quad\text{on }\partial\mathfrak A_i.
\tag{12}
\]

Consequently every other denominator in (4) is nonzero on the whole annulus. On both boundary circles, $|\kappa_iA_i|\le1/4$. The meromorphic argument principle gives

\[
\boxed{1-\kappa_iA_i\text{ has exactly }2(N-1)
\text{ zeros in }\mathfrak A_i,\text{ counted with multiplicity}.}
\tag{13}
\]

Its boundary winding is zero, and it has exactly $2(N-1)$ poles. Thus (13) includes every ordinary or confluent Bethe cap crossed by this one-circle transport. The original multiplier poles themselves are removable zeros of (4), not additional residues.

The logarithm of the auxiliary scale (7) is $O(N\log\log N)$ at the stipulated slow scalar regulator. Its role is to specify and compute the local cap group; it is not used as a bound on the full index.

## Exact paired cap evaluation

For $U\subset\{1,\ldots,n\}\setminus\{i\}$, let $K_U$ be the integral of (4) on

\[
(T_U)_*(\gamma_1^{\{i\}}-\gamma_0^{\{i\}}),
\qquad T_U=\prod_{j\in U}T_j.
\]

It is the complete assigned cap sum (13), integrated over the original spectator circles. Pulling back the translated form gives the one-coordinate carrier

\[
H_U=\frac{\mathcal W\prod_{j\in U}A_j}
{\prod_{j\ne i}(1-\kappa_jA_j)}.
\tag{14}
\]

For each fixed spectator configuration this is holomorphic throughout the annulus, including the points (11). Therefore

\[
K_U=
\int_{\mathbb T^{n-1}}\oint_{\partial\mathfrak A_i}
\frac{H_U}{1-\kappa_iA_i}
\prod_j\frac{dz_j}{2\pi i z_j},
\]
\[
K_{U\cup\{i\}}=
\int_{\mathbb T^{n-1}}\oint_{\partial\mathfrak A_i}
\frac{A_iH_U}{1-\kappa_iA_i}
\prod_j\frac{dz_j}{2\pi i z_j}.
\tag{15}
\]

Their difference is the contour integral of the holomorphic carrier $H_U$. Hence the complete signed cap packet evaluates exactly:

\[
\boxed{K_U-\kappa_iK_{U\cup\{i\}}=0.}
\tag{16}
\]

This holds before any spectator integration, with arbitrary spectator positions, including confluent limits. Every source factor and every phase remains in $H_U$. It is not a cancellation asserted between selected simple roots.

Summing all other corners with their actual weights simplifies the carrier further:

\[
\sum_{U\not\ni i}(-\boldsymbol\kappa)^U H_U
=\mathcal W.
\tag{17}
\]

The complete half-packet is consequently the single full-source current

\[
\boxed{\mathcal K_i(\kappa_i)=
\frac{\mathcal I_1^n}{N!}
\int_{\mathbb T^{n-1}}\oint_{\partial\mathfrak A_i}
\frac{\mathcal W}{1-\kappa_iA_i}
\prod_j\frac{dz_j}{2\pi i z_j}.}
\tag{18}
\]

The translated half-packet equals $\mathcal K_i/\kappa_i$. Their weighted sum is zero through every rank, at every allowed regulator, without an asymptotic error.

## Physical descendant formula

The entire cap (18) also has an explicit convergent signed expansion. Since $|\kappa_iA_i|\le1/4$ on both annular boundaries and the zeroth integral vanishes,

\[
\mathcal K_i(\kappa_i)=\sum_{m\ge1}\kappa_i^m\mathcal C_{i,m},
\tag{19}
\]
\[
\mathcal C_{i,m}=
\frac{\mathcal I_1^n}{N!}
\int_{\mathbb T^{n-1}}\oint_{\partial\mathfrak A_i}
\mathcal W A_i^m\prod_j\frac{dz_j}{2\pi i z_j}.
\]

Exact ellipticity gives $\mathcal W A_i^m=T_i^m\mathcal W$. Thus

\[
\boxed{\mathcal C_{i,m}=
\frac{\mathcal I_1^n}{N!}
\int_{\mathbb T^{n-1}}\oint_{\partial(p^m\mathfrak A_i)}
\mathcal W\prod_j\frac{dz_j}{2\pi i z_j}.}
\tag{20}
\]

The shifted annulus contains precisely the physical doubled-flavor descendants

\[
z_i=u p^{m-1}z_j,\qquad j\ne i,
\tag{21}
\]

of order $2m$. The equal angular nomes give order $m$ to each gamma factor; the two identical electric flavors double it. No scalar pole lies in this annulus. The reciprocal vector pair is entire on $\mathbb C^*$ and contributes no additional pole.

Therefore (20) is the complete sum of the specified physical descendant residues, with the original spectator integration and its orientation retained. It is also a finite local derivative formula of order $2m-1$ at every distinct point in (21), with the ordinary higher-order formula at coincidences. Equation (19) sums all such descendants with their exact twist weights. The opposite half-packet has the same series divided by $\kappa_i$, proving (16) coefficient by coefficient as well.

This identifies the actual electric pole currents accompanying the auxiliary-pole transport. Their completed signed combination is evaluated; no termwise vanishing of the electric residues is assumed.

## Uniform finite-jet error

Let $\mathcal K_i^{[L]}$ keep $1\le m\le L$ in (19). Define the complete endpoint total variation

\[
\mathcal T_{N,\delta}=
\frac{|\mathcal I_1|^n}{N!}
\left(
\int_{\gamma_0^{\{i\}}}|\mathcal W|\,|d\mu|
+\int_{\gamma_1^{\{i\}}}|\mathcal W|\,|d\mu|
\right).
\]

The geometric remainder gives the exact bound

\[
\boxed{|\mathcal K_i-\mathcal K_i^{[L]}|
\le\frac43\,4^{-L-1}\mathcal T_{N,\delta}.}
\tag{22}
\]

This bounds the complete cap after summing the other faces with their signs, rather than their separate total variations.

A conservative full-source estimate suffices to quantify (22). On either endpoint, each ratio $w$ has modulus in $[R_\delta^{-1},R_\delta]$. The exact scalar and regular split is

\[
W(w)=\frac{(1-w)(1-w^{-1})}
{(1-xw)(1-x/w)}
\exp\left[\sum_{m\ge1}\frac{g_m}{m}(w^m+w^{-m})\right].
\tag{23}
\]

For $\delta\le1/4$, the scalar denominator factors are at least $\delta/8$ in modulus, and the numerator is below six. The complete regular series has modulus below $18$ in its exponent: use $|g_m|\le12t^m/(1-t^m)^2$, $tR_\delta<1/3$, and $\log(3/2)<5/12$. Hence

\[
|W(w)|\le384e^{18}\delta^{-2},
\qquad
\log\mathcal T_{N,\delta}
\le N^2\left(12+\log\frac1\delta\right)
+O\!\left(N\left[1+\log\frac1\delta\right]\right).
\tag{24}
\]

The Cartan factor costs at most $O(N[1+\log(1/\delta)])$ because $|\mathcal I_1|\le C/\delta$. Every physical mode is included in (23)–(24).

At $\delta_N=1/\log(N+e)$, for any prescribed $A>0$, choose

\[
L_N=\left\lceil
\frac{N^2}{\log4}
\left(13+A+\log\frac1{\delta_N}\right)
\right\rceil.
\tag{25}
\]

Then (22)–(24) give

\[
\boxed{\limsup_N N^{-2}
\log|\mathcal K_i-\mathcal K_i^{[L_N]}|\le-A.}
\tag{26}
\]

Thus the actual cap has an explicit finite full-source descendant representation with any negative quadratic error rate. The length is $O(N^2\log\log N)$. The completed paired cap itself is exactly zero, independently of this approximation.

## Full period-and-face completion

For any subset $S$ in the physical homotopy (6), form the complete weighted corner packet

\[
\mathcal P_{\boldsymbol\kappa}(\gamma)
=\sum_{T\subset[n]}(-\boldsymbol\kappa)^T(T_T)_*\gamma.
\]

Pullback of the meromorphic forms gives

\[
\int_{\mathcal P_{\boldsymbol\kappa}(\gamma)}\Psi_{\boldsymbol\kappa}
=\int_\gamma\mathcal W\,d\mu.
\tag{27}
\]

Apply this to the two ends of the pole-free physical homotopy. Every crossed cap in every translated corner is included with the transported orientation, and the complete result is

\[
\boxed{
\int_{\mathcal P_{\boldsymbol\kappa}(\gamma_1^S-
\gamma_0^S)}\Psi_{\boldsymbol\kappa}=0.}
\tag{28}
\]

Equivalently, expanding $1-\kappa_jT_j=\kappa_j(1-T_j)+(1-\kappa_j)$ gives the same zero after summing all annular-period and proper-face terms with their physical coefficients. For one moved circle, (13)–(20) give its explicit complete cap resolution.

The identities first hold at the explicit small twist (7). They continue at fixed rank under a common meromorphic continuation of the entire packet, with every new crossing and cap retained. They do not assert that the particular small-twist root labels remain the whole packet at $\boldsymbol\kappa=\mathbf1$.

## Scope of the remaining current

The auxiliary double-pole transport is now evaluated as a complete signed current, uniformly in rank and at the prescribed slow scalar regulator. It can be repaired by the actual physical homotopy (6) with no residual cap error. The full electric-descendant sums that cancel in this repair are explicitly (19)–(21).

The physical period left on $\gamma_1^S$ still has its complete source and approaching scalar-contact geometry. It has not been shown to equal the rational-reference completion or the basic Bethe sector. Moving a circle beyond radius $e^\delta$ would cross genuine scalar poles, which are deliberately outside the homotopy proved here. Their signed current, and any subsequent global competition estimate, remain necessary for an original-index pressure theorem. No fourth-charge extraction or entropy conclusion is inferred from this evaluated auxiliary packet.
