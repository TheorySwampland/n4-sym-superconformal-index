# Conditional clipped-core global interface

Date: 2026-10-17. This note gives the action and geometric interface for a proposed clipped-root estimate. The proposed analytic estimate is not proved here. Its essential new feature would be a quadratic mass cost proportional to the number \(w\) of physical light-wall labels, rather than the total external or released rank. Under that explicit hypothesis, the exact external action has enough suppression to cover all wall displacements in one fixed geometric chart. No empty-band selection is required.

The weighted action inequality and the contour-chain identities below are derived independently of that analytic hypothesis. The common complement-factor estimate in [clipped-complement.md](clipped-complement.md) alone does not provide the full inserted compact estimate, the needed FI range, or all completion boundaries. Those inputs are now established in [wall-chamber.md](wall-chamber.md) and [clipped-boundary.md](clipped-boundary.md), and assembled with this interface in [cardy-global.md](cardy-global.md). Thus the hypothesis is discharged for the fixed equal-angular Cardy ray considered there; this note preserves the conditional formulation of the interface.

## Fixed physical chart

Write \(D=\delta_2\) for the wide-cover scale of [clump-decomposition.md](clump-decomposition.md), and choose \(D\le1/96\). In one noncentral sparse conditional term, let \(h\ge1\) be the number of physical external labels, \(n=N-h\), and \(c\) the core mean fixed by the external coordinates and trace branch. Its exact core interval satisfies
\[
[-D/2,D/2]\subset J-c\subset[-2D,2D].
\tag{1}
\]
Every physical external label is separated from \(c\) by at least \(D/2\). Choose external lifts with signed displacements
\[
D_e=t_e-c,\qquad d_e=|D_e|\le\frac59,\qquad
r_e=d_e-\frac13.
\tag{2}
\]
The bound \(5/9\) permits the representative conventions and small recentering of the existing decomposition. No absolute-location condition on the translated \(t_e\) is needed.

Classify the original external labels once:
\[
W=\{e:|r_e|\le4D\},\qquad w=|W|,\qquad
F=\{e:r_e>4D\}.
\tag{3}
\]
The remaining labels are heavy on the central side. This rule covers every external parameter, including the boundary \(|r_e|=4D\), which is assigned to \(W\). Put \(\Gamma=4D\).

Use an enlarged core bracket strip of width \(3D\). Every heavy label then has a wall margin at least \(D\). Core–core pairs have margin \(1/3-6D\); the unextracted opposite factor of a light pair has margin at least \(1/3-7D\); the upper far branch has margin at least \(1/9-3D\). With \(D\le1/96\), all these margins are at least a positive constant times \(D\). Thus the exact heavy remainder has a weighted norm of the form
\[
\epsilon_{\beta,D}\le C\beta^{-P}e^{-cD/\beta}.
\tag{4}
\]
Here the light hyperbolic factors are retained exactly. Formula (4) does not estimate their completed functional.

At every auxiliary completion step below, the original center \(c\) is kept fixed and the trace is imposed by the outer FI integral. Released coordinates are former core coordinates, with real physical brackets in \([-2D,2D]\). Their interactions with the remaining core stay central on the enlarged strip. They therefore introduce no new light families. The number \(w\) and the original light masses remain fixed even though the remaining electric rank decreases.

## Weighted scalar

Let
\[
Q=\sum_{e=1}^{h}d_e^2,\qquad
U=\sum_{e=1}^{h}D_e,\qquad
\mathcal A_{\rm heavy}=NQ-U^2
-3n\sum_e(r_e)_+^2.
\tag{5}
\]
For \(h\le\kappa N\), \(\kappa\le1/10\), the elementary inequality from [chamber-action.md](chamber-action.md) gives
\[
\mathcal A_{\rm heavy}
\ge\left(\frac12-\frac hN\right)NQ
\ge\frac25NQ.
\tag{6}
\]
Its finite-\(\beta\) linear term is favorable. With
\[
c_H=\frac{3\sqrt3\pi^3}{5},
\]
the full all-heavy scalar therefore satisfies
\[
\operatorname{Re}E_{\rm heavy}
\le-\frac{c_HNQ}{\beta^2}.
\tag{7}
\]
No minimum-separation substitution has been made in this estimate.

For the actual mixed factorization, only labels in \(F\) receive the heavy far correction; labels in \(W\) retain their exact light gamma factors. If \(E_{\rm light}\) is the scalar extracted with those gamma factors, [mixed-action.md, equation (35)](mixed-action.md) gives the exact identity
\[
\begin{aligned}
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light}-E_{\rm heavy})
={}&\frac{9\sqrt3\pi^3n}{4\beta^2}
\sum_{e\in W}\bigl[(r_e)_-^2-(r_e)_+^2\bigr]\\
&+\frac{3\pi^2n}{2\beta}\sum_{e\in W}|r_e|.
\end{aligned}
\tag{8}
\]
In particular,
\[
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light})
\le-\frac{c_HNQ}{\beta^2}
+\frac{9\sqrt3\pi^3}{4}\frac{Nw\Gamma^2}{\beta^2}
+\frac{3\pi^2}{2}\frac{Nw\Gamma}{\beta}.
\tag{9}
\]
Only inward light displacements weaken the exact quadratic comparison. The upper bound retains \(w\); it does not replace it by \(h\).

Suppose every external label has \(d_e\ge d_0\), where \(0<d_0\le1/4\), and \(\Gamma\le1/12\). Then
\[
\boxed{
Q\ge(h-w)d_0^2+w(1/3-\Gamma)^2
\ge(h-w)d_0^2+\frac w{16}
\ge h d_0^2.
}
\tag{10}
\]
Thus a wall label has a fixed action budget of order \(N/\beta^2\), while an ordinary escaped label has the smaller budget \(Nd_0^2/\beta^2\).

## Conditional analytic input

Let \(\mathcal J_{\rm cmp}\) be the exact compact chiral core on (1), including its heavy modular insertion and physical cross vectors, with \(E_{\rm mix,pol}\), \(E_{\rm light}\), and the exact external–external pair factor separated. The proposed input is an actual compact estimate
\[
\boxed{
\log\frac{|\mathcal J_{\rm cmp}|}{\sqrt n}
\le
A_0\frac{Nw\Gamma^2}{\beta^2}
+B_0\frac{h^2}{\beta^2}
+C_0\frac{N(h+1)}{\beta}
+C_\epsilon N(h+1)\epsilon_{\beta,D}.
}
\tag{11}
\]
It must hold for both signs of the physical light displacements, including \(|a_e|\) larger than a chosen electric cutoff. It must include the exact insertion, all ranks, and every compact-completion term. The constants must be uniform as \(D\) is chosen sufficiently small with the geometric ratios below fixed. An unspecified coefficient diverging as \(D\downarrow0\) would not justify the parameter choice later.

Equation (11) is an assumption in this note. The existing \(Nh\Gamma^2/\beta^2\) compact allowance, or a magnetic allowance proportional to the remaining magnetic rank, does not imply it. Likewise the common complement-factor estimate alone does not control the remaining hole functional or its insertion.

Restoring (9), the exact external–external pair bound \(O(h^2/\beta^2+h^2/\beta)\), and the exact physical measure yields a sufficient combined hypothesis of the form
\[
\begin{aligned}
\log|\rho_h|-\log\frac{|\tau|^{-h}}{h!}
\le{}&
-\frac{c_HNQ}{\beta^2}
+A\frac{Nw\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}\\
&+C\frac{Nh}{\beta}
+C'Nh\epsilon_{\beta,D}.
\end{aligned}
\tag{12}
\]
Here \(h\ge1\), so \(h+1\le2h\). The constants include the explicit extraction allowance in (9). If the analytic input is instead stated for \(e^{E_{\rm light}}\mathcal J_{\rm cmp}\), that scalar must not be added a second time.

The factor \(|\tau|^{-h}/h!\) is the label-summed measure relative to the central pure normalization; the induced compact core has already been divided by \(\sqrt n\). It is the same shape-independent measure as in [far-wall-compact.md, equations (49)–(50)](far-wall-compact.md). The outer variables remain the chosen physical external lifts, not the differences \(D_e\).

## Absorption

The precise sufficient conditions are
\[
A\Gamma^2\le\frac{c_H}{64},\qquad
B\kappa+C\beta+C'\beta^2\epsilon_{\beta,D}
\le\frac{c_Hd_0^2}{4}.
\tag{13}
\]
Indeed, by (10), the light quadratic allowance is at most \(c_HNQ/(4\beta^2)\). Since \(h^2\le\kappa Nh\), the remaining three allowances in (12) are together at most another \(c_HNQ/(4\beta^2)\). Therefore
\[
\boxed{
|\rho_h|
\le\frac{|\tau|^{-h}}{h!}
\exp\left[-\frac{c_HN}{2\beta^2}\sum_ed_e^2\right]
\le\frac{|\tau|^{-h}}{h!}
\exp\left[-\frac{c_H}{32}
\frac{N[(h-w)d_0^2+w]}{\beta^2}\right].
}
\tag{14}
\]
This is the desired weighted action gap.

The order of choice is important. First fix the constants in the proposed analytic estimate uniformly over the fixed geometric ratios. Next choose \(D\) small enough that \(\Gamma\le5D\) satisfies the first inequality in (13). Then fix the geometric separation \(d_0\), choose the sparse fraction \(\kappa\ll d_0^2\), and finally choose \(\beta\ll d_0^2\), with (4) supplying the remaining smallness. There is no need for \(\Gamma\ll d_0\). In particular, \(\Gamma\asymp D\) and \(d_0=D/8\) are compatible.

This is precisely where retaining \(w\) matters. A cost proportional to \(Nh\Gamma^2/\beta^2\) would charge ordinary annular labels the same quadratic mass allowance as labels near \(d_e=1/3\). With \(\Gamma\) and \(d_0\) fixed multiples of the same width, making that width smaller would not improve their ratio.

## Auxiliary clip inside the fixed domain

A physical refinement is not necessary if the proposed analytic theorem accepts an auxiliary clip inside the actual wide core. Fix
\[
\alpha\in[D/8,D/4],\qquad
R_\alpha=\frac{\alpha}{|\tau|},\qquad
A_\alpha=R_\alpha\cos\theta,\qquad\theta=\frac\pi6.
\tag{15}
\]
Let \(\mathcal S_D\) denote the actual asymmetric segment corresponding to \(J-c\). It contains the symmetric segment
\(\mathcal S_\alpha=\sigma[-R_\alpha,R_\alpha]\).
Let \(\mathcal C_\alpha\) be the vertical-tail completion of \(\mathcal S_\alpha\), and define the oriented chain
\[
\mathcal E_\alpha=\mathcal C_\alpha-\mathcal S_D.
\tag{16}
\]
Thus \(\mathcal E_\alpha\) consists of the two vertical tails minus the two finite physical bridges between the auxiliary endpoints and the actual endpoints. The exact identity is
\[
\mathcal S_D=\mathcal C_\alpha-\mathcal E_\alpha.
\tag{17}
\]
It does not change the actual compact domain.

Using these chains as convergent integrals requires an admissible clip, with no pole on a tail and with the required strict tail margins. Existence of such good clips with the stated norm is part of the proposed analytic input.

Every bridge lies on the physical tilted line \(x=\sigma v\), at \(|v|\ge R_\alpha\). Its FI modulus is one for \(L=\sigma^{-1}\ell\). On a tail
\[
X_\varepsilon(v)=\varepsilon\left[
R_\alpha\cos\theta-i(R_\alpha\sin\theta+v)\right],
\]
the endpoint FI modulus is also one, and the exact pure Gaussian has
\[
\operatorname{Re}[-\pi iKX_\varepsilon(v)^2]
=-\pi K\sin(2\theta)R_\alpha^2
-2\pi K\cos\theta R_\alpha v.
\tag{18}
\]
For a low-frequency window fixed using the minimum allowed clip,
\[
|\ell|\le qN\frac{D}{8|\tau|},
\tag{19}
\]
a sufficiently small \(q\) retains the bare Gaussian tail slope uniformly in \(\alpha\). Each released bridge or tail coordinate consequently has a Gaussian endpoint loss on the scale \(ND^2/\beta^2\). This statement concerns the Gaussian; control of the full chiral density is part of the analytic input.

The largest physical light displacement satisfies
\[
|a_e|=\frac{3\pi|r_e|}{2\beta},\qquad
\frac{|a_e|}{A_\alpha}=\frac{|r_e|}{\alpha}\le32
\tag{20}
\]
in the unrefined chart. Allowing the recentering described below only enlarges the fixed ratio to at most \(40\). Thus the proposed estimate needs a fixed finite mass-to-clip range, not an unbounded ratio as rank increases.

At fixed original external parameters and fixed FI frequency, the auxiliary clip may depend on that frequency: (17) is an exact chain identity for each such choice. No derivative of the clip selector is taken. A single product expansion requires the same chosen clip for all of its subsets at that frequency. A statement giving a different good clip only after each future released configuration is specified does not directly justify that single expansion.

## Adaptive completion identity

There is a sequential version that removes the last common-clip requirement. Keep the actual segment \(\mathcal S_D\) fixed. At a node with current external data \(p\), including the already released complex coordinates and FI parameter, write
\[
T_m(p)=\frac1{m!}\int_{\mathcal S_D^m}f_p,\qquad
A_m^\alpha(p)=\frac1{m!}\int_{\mathcal C_\alpha^m}f_p.
\]
For any admissible clip at that node, expansion of
\(\mathcal C_\alpha^m=(\mathcal S_D+\mathcal E_\alpha)^m\) gives exactly
\[
\boxed{
T_m(p)=A_m^\alpha(p)
-\sum_{r=1}^{m}\frac1{r!}
\int_{\mathcal E_\alpha^r}T_{m-r}(p,X)\,d^rX.
}
\tag{21}
\]
The density inside \(T_{m-r}\) is the original density with \(X\) fixed; no new approximation or action factor is introduced.

The remaining compact domain is still \(\mathcal S_D\). One can therefore choose a new good clip \(\alpha(p,X,\ell)\) at the next node and apply (21) again. If the good clips form a nonempty open set defined by jointly Borel strict inequalities, selecting the first good rational clip in the allowed interval is measurable. The identity is applied at fixed current parameters; it does not differentiate the selector.

For a history with batch sizes \(r_1,\ldots,r_k\), its coefficient is
\(\prod_{\nu=1}^k1/r_\nu!\). At total release count \(j\), their absolute sum is
\[
\sum_{\substack{k\ge1,\ r_\nu\ge1\\r_1+\cdots+r_k=j}}
\frac1{r_1!\cdots r_k!}
=[z^j]\frac1{2-e^z}
\le C_0^j.
\tag{22}
\]
The last inequality follows, for example, by evaluating the positive-coefficient series at any fixed \(0<z_0<\log2\). Thus adapting the clip does not create a factorial rank loss.

This gives a concrete sufficient route to (11), still conditional on analytic estimates. At every node the completed inserted minor must be bounded uniformly for all current complex released coordinates, with quadratic mass allowance \(ANw\Gamma^2/\beta^2\) independent of \(j\), and remaining rank costs at most
\[
B\frac{(h+j)^2}{\beta^2}
+C\frac{N(h+j+1)}{\beta},
\tag{23}
\]
together with the Gaussian frequency and released-coordinate decay. The original scalar is factored only once, and the \(Nw\Gamma^2\) allowance is not multiplied by the number of recursion steps: every terminal completed term is a bound on the same original density at its own remaining rank.

Stop when the cumulative release count reaches a fixed small fraction \(\kappa_1N\). If the released-coordinate decay is uniform on all bridges and tails, choose \(\kappa_1\ll D^2\) and then \(\beta\ll D^2\). The \(j\)-dependent parts of (23), the cross-vector cost, and (22) can then be absorbed by the endpoint losses. The stopped partly compact term requires its own direct dense bound on these mixed chains. It is not the physical dense-annulus subset in clump-decomposition.md, so the variance lemma for that subset cannot simply be substituted. The high-frequency part of the fixed actual segment likewise remains a finite-rectangle estimate with every endpoint curtain retained.

The present note proves the exact recursion and its combinatorics. It does not prove the required clipped-minor norm, its semilinear insertion extension, the dense chiral bound, or the unrestricted FI estimate. Pointwise existence of a good clip for every current node is useful only with those uniform estimates and justified iterated integration.

## Optional physical refinement

For completeness, the classification also remains stable if a cutoff is used to refine the physical core. Start with (1), choose a cutoff
\(\delta\in[D/4,D/2]\) using only already fixed external parameters, and partition each original core coordinate between
\([c-\delta,c+\delta]\) and its actual annulus in \(J\). Retain every annular coordinate as a new physical external label. If the total external count remains at most \(\kappa N\), the new core mean \(c'\) obeys
\[
e:=c'-c
=-\frac{\sum_{\rm ann}(y_e-c)}{N-h_{\rm total}},
\qquad
|e|\le\Delta_\kappa:=\frac{2\kappa D}{1-\kappa}.
\tag{24}
\]
For \(\kappa\le1/17\), \(\Delta_\kappa\le D/8\). The exact recentered core interval is
\[
[-\delta-e,\delta-e],\qquad
D/8\le\delta-|e|\le\delta+|e|\le5D/8,
\tag{25}
\]
and every original or newly annular external label has separation at least
\[
d_0=D/8
\tag{26}
\]
from \(c'\). There is no enlargement of the signed core domain.

Retain the original light set \(W\), rather than reclassifying it at its old threshold. The reverse triangle inequality gives
\[
|r'_e-r_e|\le\Delta_\kappa.
\]
Hence the retained light set has
\[
|r'_e|\le\Gamma':=4D+\Delta_\kappa\le5D,
\tag{27}
\]
and each original heavy label remains on the same side of its wall with margin at least \(4D-\Delta_\kappa\). The enlarged strip \(3D\) leaves a positive heavy margin at least \(D-\Delta_\kappa\). The original light orientations also remain unchanged, since their physical distances from zero are at least \(1/3-4D\).

Every newly annular external label obeys
\[
|D'_e|\le2D+\Delta_\kappa,\qquad
\left||D'_e|-\frac13\right|
\ge\frac13-2D-\Delta_\kappa>\Gamma'.
\tag{28}
\]
It is heavy on the central side and introduces no new light family. Its interactions with the remaining core have a fixed central margin. Thus the same \(w\) is used in (9)–(14), with \(\Gamma'\) replacing \(\Gamma\).

This physical refinement requires its cutoff to be fixed before declaring the annular external set. An arbitrary selection depending on that yet-undefined set is circular and need not give a partition. The auxiliary fixed-domain construction (16)–(22) avoids this problem and is the simpler interface when its analytic hypotheses can be proved.

## Conditional global consequence

Assume the actual compact estimate (11), or sufficient clipped-minor estimates establishing it by the preceding exact recursion, holds uniformly for all the fixed wide charts. Use (3) in every sparse cover term. There is then no residual ambiguous wall band: every physical external label is either one of the retained light labels or a heavy label with a fixed strip margin. In the unrefined chart one may use \(d_0=D/2\); the weaker value \(D/8\) works for both constructions.

Choose the constants in the order following (14). The exact cover multiplicity is a fixed constant to the external count, with factorial denominators and the existing polynomial trace and shell factors. After a small reduction of the rate, the sparse sum is bounded by
\[
\sum_{h\ge1}\frac{h}{h!}
\left(\frac C\beta\right)^h
e^{-cNh d_0^2/\beta^2}
=x_Ne^{x_N},\qquad
x_N=\frac C\beta e^{-cNd_0^2/\beta^2}.
\tag{29}
\]
At each fixed sufficiently small \(\beta\), this is exponentially small in rank. Combined with the independently established central and macroscopic estimates, it would remove the blocked wall contribution from the existing clump decomposition and give its corresponding equal-angular global asymptotic.

That conclusion is conditional. The unresolved part is the uniform inserted clipped-core estimate with the light count \(w\), together with its full FI and completion-boundary control. This note supplies the weighted action, stable classification, exact geometry, and parameter order needed to use such a result; it does not replace that result or establish the original four-charge claim.
