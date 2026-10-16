# Fixed-scale selection with a recenter margin

Date: 2026-10-17. A finite family of cutoffs, all in a fixed interval independent of rank, can force the number of ambiguous wall offsets below a fixed fraction of their total number. A shifted-geometric family makes this statement robust under conditional-mean recentering. The fractional bound is sharp in the relative-margin model: with arbitrarily many offsets, no cutoff in the entire allowed interval need have zero ambiguity.

The light/heavy analytic estimate used in this note requires zero ambiguity. Thus the selection result supplies a conditional interface and a clean sector when the number of offsets is smaller than the number of separated scales. It does not establish a compact estimate for configurations with a nonempty ambiguous set. The later fixed-chart proof in [cardy-global.md](cardy-global.md) controls those configurations and the signed remainder retained below; it does not require the empty-band condition.

## Relative-margin theorem

Fix $0<a<b$, $0<\delta_{\min}<\delta_{\max}$, and positive offsets $r_1,\ldots,r_q$. At cutoff $\delta$, call an offset ambiguous if

$$
a\delta\le r_e\le b\delta.
\tag{1}
$$

The endpoints belong to the ambiguous set because the desired clean inequalities are strict. Put

$$
D=\log\frac{\delta_{\max}}{\delta_{\min}},\qquad
w=\log\frac ba,\qquad
L_* =\max\left(1,\left\lceil\frac Dw\right\rceil\right).
\tag{2}
$$

If $L_*\ge2$, choose

$$
\delta_j=\delta_{\min}
\exp\left(\frac{j-1}{L_*-1}D\right),
\qquad 1\le j\le L_*.
\tag{3}
$$

Because $L_*-1<D/w$, consecutive ratios are strictly greater than $b/a$. The closed ambiguity intervals $[a\delta_j,b\delta_j]$ are therefore disjoint. For $L_*=1$, choose any allowed cutoff.

For arbitrary nonnegative weights $w_e$, there is a selected scale with

$$
\boxed{
\sum_{e:\,a\delta_j\le r_e\le b\delta_j}w_e
\le\frac1{L_*}\sum_{e=1}^q w_e.
}
\tag{4}
$$

For unit weights this improves to the integer statement

$$
\boxed{\#\{e:a\delta_j\le r_e\le b\delta_j\}
\le\left\lfloor\frac q{L_*}\right\rfloor.}
\tag{5}
$$

The proof is just disjointness: summing the ambiguous weight over all scales counts each offset at most once. All cutoffs are fixed before inspecting the offsets and are independent of $N$.

## Sharp no-go statement

The constant $1/L_*$ in (4) cannot be improved uniformly, even if the cutoff can be chosen anywhere in the continuous interval. In logarithmic coordinates, let

$$
s_j=\log\delta_{\min}+jD/L_*,\qquad
r_j=a e^{s_j},\qquad 1\le j\le L_*.
\tag{6}
$$

For every $u=\log\delta\in[\log\delta_{\min},\log\delta_{\max}]$, some $s_j$ lies in $[u,u+w]$, because $D/L_*\le w$. Hence every cutoff has at least one of these offsets in its ambiguity interval. Give the $L_*$ offsets equal weight. Every cutoff then has ambiguous weight at least $1/L_*$ of the total, matching (4). Repeating each offset equally gives the same sharp count fraction whenever $q$ is a multiple of $L_*$.

In particular, fixed margins and a fixed cutoff range do not guarantee zero ambiguity once $q$ is large, and do not guarantee an $o(q)$ ambiguous count uniformly in rank. Conversely, (5) gives a genuinely clean sector when $q<L_*$. No cutoff tending to zero with $N$ is needed for that statement.

## Robust physical band

Take $a=1-\eta$, with $0<\eta<1$, and let $\gamma\ge0$ be the required additive outer buffer. Suppose conditional recentering changes each offset by at most $\Delta$:

$$
|r_e'-r_e|\le\Delta.
\tag{7}
$$

The physical inner and outer widths after refinement are $\delta-\Delta$ and $\delta+\Delta$. The conservative ambiguity band

$$
\boxed{A(\delta)=[a\delta-2\Delta,\ \delta+\gamma+2\Delta]}
\tag{8}
$$

guarantees the desired alternatives outside it. Namely,

$$
r_e<a\delta-2\Delta
\ \Longrightarrow\quad
r_e'<a(\delta-\Delta),
$$

$$
r_e>\delta+\gamma+2\Delta
\ \Longrightarrow\quad
r_e'>\delta+\Delta+\gamma.
\tag{9}
$$

For the first implication, $r_e'\le r_e+\Delta<a\delta-\Delta\le a\delta-a\Delta$; the second is immediate. A useful inner width requires $\delta_{\min}>\Delta$. If $a\delta_{\min}\le2\Delta$, the robust inner class can be empty at the smallest scales; the theorem does not conceal that loss.

Define

$$
c=\frac{\gamma+4\Delta}{1-a},\qquad
\widetilde D=\log\frac{\delta_{\max}+c}{\delta_{\min}+c},\qquad
L=\max\left(1,\left\lceil\frac{\widetilde D}{\log(1/a)}\right\rceil\right).
\tag{10}
$$

For $L\ge2$, select the fixed shifted-geometric cutoffs

$$
\boxed{
\delta_j+c=(\delta_{\min}+c)
\exp\left(\frac{j-1}{L-1}\widetilde D\right),
\qquad 1\le j\le L.
}
\tag{11}
$$

Their closed bands (8) are disjoint. Indeed the ratio in (11) is strictly larger than $1/a$, giving

$$
a\delta_{j+1}-2\Delta>\delta_j+\gamma+2\Delta.
$$

For $L=1$, choose any cutoff in the allowed interval. Equivalently, the changes $t=\delta+c$ and $y=r+ac+2\Delta$ turn (8) into the purely relative condition $at\le y\le t$. The selection bounds (4)–(5) therefore hold with $A(\delta_j)$ and $L$ in place of the original bands and $L_*$. In particular, $q<L$ guarantees a cutoff with no ambiguous offset and with the recentered clean inequalities (9).

The quantity $L$ is controlled by the available fixed range and the buffer. Increasing $\gamma$ or $\Delta$ increases $c$, shrinks $\widetilde D$, and may leave only one scale. One cannot request an arbitrarily large $L$ at fixed margins and fixed endpoints.

## Conditional-mean control

If an old core has mean $c_0$, size $m$, and lies within $2\delta_2$ of that mean, removing $s$ of its particles changes the mean to

$$
c_1-c_0=-\frac{\sum_{e\text{ removed}}(x_e-c_0)}{m-s}.
$$

Thus the sparse-refinement hypothesis $s/m\le\kappa<1$ gives the rank-independent bound

$$
\boxed{|c_1-c_0|\le\Delta_\kappa:=\frac{2\kappa\delta_2}{1-\kappa}.}
\tag{12}
$$

For offsets that are distances from the core center, the reverse triangle inequality gives (7) with $\Delta=\Delta_\kappa$. This is the envelope used in (8)–(11). It is uniform over all admissible removed subsets, so the subset selected by the cutoff does not create a circular choice of the cutoff and the recentering bound. The relevant removed fraction is that of the old core; if a hypothesis is instead stated relative to a larger ambient rank, its conversion to this fraction must be retained.

More generally, a first-moment bound gives $|c_1-c_0|\le\sum_{\mathrm{removed}}|x_e-c_0|/(m-s)$. A cardinality bound alone, for arbitrary unbounded positive offsets, does not imply a fixed recenter margin.

## Exact external selection

For the count version, partition the positive offset axis at the finitely many endpoints of the disjoint bands (8). There are at most $2L+1$ cells. On each external occupancy profile, choose the least index minimizing the ambiguous count. This makes the scale choice single-valued and permutation invariant; it partitions the external domain exactly into at most $(2L+1)^q$ labeled cell patterns, with no condition on a remaining core variable.

The weighted version uses the least index minimizing the band weight, or the least index meeting (4). Its extra comparisons are explicit inequalities involving only the external offsets and their weights. If both a count bound and another weighted bound are required at one cutoff, apply (4) to the sum of their normalized weights; the resulting simultaneous bounds have factor $2/L$, not automatically $1/L$ for each objective.

These partitions introduce no inclusion–exclusion coefficient and no rank-dependent cutoff. They identify a clean $q<L$ sector and a general sector with at most $\lfloor q/L\rfloor$ ambiguous offsets. The present analytic light/heavy estimate does not accept those remaining ambiguous offsets. A separate estimate for them, or an additional exact decomposition, is required before the selection theorem can contribute to a full compact-wall bound.

## Conditional action interface

The selection can be performed before the narrow-core refinement, using the old external variables and the robust bands. For this paragraph, let $q$ count only old positive-wall offsets lying in the union of the candidate bands; offsets outside that union contribute to no ambiguous count. Suppose $a\delta_{\min}>2\Delta$ and $\Delta\le1/12$. The first condition keeps all candidate bands on the positive side of the wall.

Write $d_e$ for an external displacement from the old core mean, so the positive-wall offset is $r_e=|d_e|-1/3>0$. After recentering, every such original external particle satisfies

$$
|d_e'|\ge|d_e|-\Delta\ge\frac14.
$$

The newly externalized annular particles satisfy $|d_e'|\le2\delta_2+\Delta$. Under the fixed core condition $2\delta_2+\Delta<1/3$, they add no ambiguous positive-wall offset. With

$$
W'=\sum_{\text{all new external }e}(d_e')^2,
$$

one obtains

$$
\boxed{
q\le16W',\qquad
k_{\mathrm{amb}}\le\frac qL\le\frac{16W'}L.
}
\tag{13}
$$

Here $k_{\mathrm{amb}}$ is the actual ambiguity count after recentering, which is bounded by the count in the selected robust band by (9).

Consequently, suppose a future estimate for the actual compact conditional integral retains the scalar suppression $-c_0NW'/\beta^2$ and charges ambiguity by at most $C_0Nk_{\mathrm{amb}}/\beta^2$, with constants uniform over the chosen scales. If the fixed geometric parameters permit $L\ge32C_0/c_0$, then

$$
-\frac{c_0NW'}{\beta^2}
+\frac{C_0Nk_{\mathrm{amb}}}{\beta^2}
\le-\frac{c_0NW'}{2\beta^2}.
\tag{14}
$$

The available $L$ must still satisfy (10); this conditional statement does not enlarge the permitted cutoff range. If the total new external count is $h\le\kappa N$ and every new external displacement obeys $|d_e'|\ge d_{\min}>0$, then $W'\ge h d_{\min}^2$. Further exponent costs $C_1h^2/\beta^2+C_2Nh/\beta$ are absorbed by choosing $\kappa$ and $\beta$ sufficiently small compared with $d_{\min}^2$. An error $O(N^2\epsilon)$ is not covered by this argument.

This is an interface, not the missing analytic estimate. In particular, the currently available completion cost proportional to $N r_{\mathrm{release}}\delta^2$ does not satisfy the assumed ambiguity bound: the released rank need not be controlled by $k_{\mathrm{amb}}$. Replacing that rank cost by a cost assigned to the ambiguous wall flavors remains a distinct unresolved step.

## Bounded wall-count corollary

Fix an integer $w_0\ge0$. Within one term of the exact cover, compute each original external wall distance from its conditional core mean:

$$
s_e=\left||d_e|-\frac13\right|.
\tag{15}
$$

This version treats both sides of the wall. The conditional core mean is determined by that term's external variables, so these distances are external-only data.

Let $c_{\mathrm{action}}>0$ be the scalar-action coefficient, and let $C_{\mathrm{comp}}$ be a compact-comparison coefficient uniform over light ratios $a\le1/16$. Uniformity over this range is part of the analytic input: the light-to-core margin stays uniformly positive and the outer-to-inner width ratio stays bounded. Choose a fixed ratio

$$
0<a\le\frac1{16},\qquad
4C_{\mathrm{comp}}a^2<\frac{c_{\mathrm{action}}}{4}.
\tag{15a}
$$

Set $b=3$, $L=w_0+1$, and take $R>2b/a=6/a$, for example $R=8/a$. Choose a sufficiently small fixed $0<\delta_{\max}\le\delta_2/4$ and define

$$
\delta_j=\delta_{\max}R^{j-L},\qquad
1\le j\le L,\qquad
\delta_{\min}=\delta_1.
\tag{16}
$$

The closed candidate bands

$$
B_j=\left[\frac a2\delta_j,\ b\delta_j\right]
\tag{17}
$$

are pairwise disjoint, since $(a/2)\delta_{j+1}>b\delta_j$. In particular, the smallest cutoff is fixed once $w_0$ and the geometric constants are fixed; it does not shrink with $N$.

The explicit condition $\delta_{\max}\le\delta_2/4$ also ensures that every selected narrow interval $K_c=[c-\delta_j,c+\delta_j]$ lies inside the old conditional core interval $J$, which contains $[c-\delta_2/2,c+\delta_2/2]$ by the exact cover construction.

Let $q$ be the number of original externals with $s_e\in\bigcup_jB_j$. A sufficient, slightly smaller subset is obtained by counting all original externals with $s_e\le b\delta_{\max}$ instead. On the external subset $q\le w_0<L$, choose the least $j$ with no $s_e\in B_j$. This is an exact finite external selection of the kind described above.

Choose the sparse-refinement fraction after fixing (16), so its recenter envelope obeys

$$
\Delta\le\frac a2\delta_{\min}\le\frac{\delta_{\min}}{32},
\qquad
\gamma\le\frac{\delta_{\min}}4,
\qquad
2\delta_2+\Delta+b\delta_{\max}<\frac13.
\tag{18}
$$

For the ambient sparse-refinement convention, let $h_0$ be the original external count and $r_{\mathrm{ann}}$ the released annular count. If $h_0+r_{\mathrm{ann}}\le\kappa N$, the recenter numerator is at most $2r_{\mathrm{ann}}\delta_2\le2\kappa N\delta_2$ and the new core rank is at least $(1-\kappa)N$. Hence the same envelope $\Delta_\kappa=2\kappa\delta_2/(1-\kappa)$ follows directly, and the first inequality in (18) holds by choosing $\kappa$ small enough. An independent fixed buffer $\gamma$ can be chosen at this stage; if it depends on temperature, the second inequality is imposed when choosing the sufficiently small temperature range. By the reverse triangle inequality, $|s_e'-s_e|\le\Delta$. Every original external particle is therefore classified at the selected scale:

$$
s_e<\frac a2\delta_j
\quad\Longrightarrow\quad
s_e'<a\delta_j,
\tag{19}
$$

$$
s_e>b\delta_j
\quad\Longrightarrow\quad
s_e'>b\delta_j-\Delta
>2(\delta_j+\Delta)+\gamma.
\tag{20}
$$

For (20), use $b=3$ and $3\Delta+\gamma<\delta_j$, which follows from (18). For (19), the strict inequality comes from the empty closed band. The actual inner core width is at least $\delta_j-\Delta>\delta_j/2$, while the light wall scale is at most $a\delta_j\le\delta_j/16$. Thus the light scale is uniformly separated from the core width. Particles below every candidate band are always light; particles above every candidate band are always heavy.

Each newly externalized annular particle obeys

$$
|d_e'|\le2\delta_2+\Delta,\qquad
s_e'\ge\frac13-2\delta_2-\Delta>b\delta_{\max}.
\tag{21}
$$

It is heavy on the central side and introduces no new candidate near a wall. This remains true even if the number of annular particles is much larger than $w_0$, provided the sparse-refinement and total-defect hypotheses remain valid.

The analytic input is the actual physical conditional-density corollary in [mixed-action.md, equations (46)–(53)](mixed-action.md), for a conditional core with the strict light/heavy margins (19)–(20), together with its remaining rank, level, scalar-action, and Fourier hypotheses. It includes either sign of the magnetic rank excess. In particular, a comparison cost $C_{\mathrm{comp}}Nh\gamma_{\mathrm{light}}^2/\beta^2$, where $\gamma_{\mathrm{light}}\le a\delta_j$, is absorbed relative to a scalar gap $c_{\mathrm{action}}Nh d_{\mathrm{sep}}^2/\beta^2$ with $d_{\mathrm{sep}}\ge\delta_j/2$ by (15a). The numerical ratio $a=1/16$ alone would not establish that absorption without a bound on $C_{\mathrm{comp}}$.

These analytic estimates are not reproved here. Subject to those inputs, every refined conditional term arising from the external subset $q<L$ is a clean term to which they apply. The order of choice is the analytic constants and light ratio, fixed geometry and $w_0$, then the sparse fraction and recenter envelope, then the temperature range.

This corollary is applied separately inside each term of [the exact cover decomposition](clump-decomposition.md). The condition $q<L$ defines an external-only subset of that term; it is not automatically a globally disjoint configuration region independent of the cover chart. The finite sum of its controlled conditional terms gives a rigorous partial contribution, with complementary terms explicitly retained. The following refinement identifies the exact residual condition more sharply than $q\ge L$ alone.

## Retained blocked remainder

In each cover term, choose a clean band whenever one exists, regardless of the total number $q$ of candidate wall labels. Write

$$
n_j=\#\{e:s_e\in B_j\}.
$$

The external-only partition is

$$
E_{\mathrm{clean}}=\{\min_jn_j=0\},\qquad
E_{\mathrm{blocked}}=\{n_j\ge1\text{ for every }j\}.
\tag{22}
$$

On $E_{\mathrm{clean}}$, take the least index with $n_j=0$ and use the preceding refinement. The same proof applies. Because the bands are disjoint, every blocked term has at least $L$ distinct original wall labels, one in each separated scale band. Thus $q<L$ is a sufficient condition for the clean sector, and every blocked term satisfies $q\ge L$. Newly released annular labels remain outside the candidate window by (21).

The asymmetric widths after recentering lie between $\delta_j-\Delta$ and $\delta_j+\Delta$, with a fixed ratio bound. The external separation is at least $d_0\ge\delta_j/2\ge\delta_{\min}/2$. Choose the sparse fraction to satisfy the additional condition $\kappa\ll d_0^2/(1+\delta_{\max}^2)$ required by the local corollary. With sufficiently small fixed temperature and its stated heavy-branch and Fourier margins, that corollary gives

$$
|\rho_h(t)|\le\frac{|\tau|^{-h}}{h!}
\exp\left[-c\,\frac{Nh\delta_{\min}^2}{\beta^2}\right]
\qquad(1\le h\le\kappa N),
\tag{23}
$$

where $h$ denotes the total number of original and newly released external particles. The density has the all-clumped scalar normalization used in the local note. Its exact trace and label factor is $|\tau|^{-h}/(h!\sqrt n)$; (23) discards $1/\sqrt n\le1$. The signed core integration is already included, and the remaining exact cover multiplicity is retained below.

The occupancy coefficient and annular refinement in [clump-decomposition.md](clump-decomposition.md) contribute at most a fixed power $C^h$ and an $O(h)$ shell factor multiplying the factorial denominator. There are $O(N)$ trace branches, compared with the $N$ equal-phase central copies. The fixed number of selected scales changes only geometric constants. After any remaining polynomial trace and cover factors are absorbed into a smaller exponential rate, the clean sparse sum is controlled by

$$
\sum_{h\ge1}\frac{h}{h!}
\left(\frac C\beta\right)^h
e^{-cNh\delta_{\min}^2/\beta^2}
=x_Ne^{x_N},
\qquad
x_N=\frac C\beta e^{-cN\delta_{\min}^2/\beta^2}.
\tag{24}
$$

For fixed sufficiently small $\beta$, this is $O(e^{-c'N})$. Combining it with the single-center comparison and the diffuse and dense remainder bounds from the exact decomposition gives the conditional global reduction

$$
\boxed{
I_{SU(N)}
=N I_{N,\mathrm{an}}^{(1)}
\left[1+O(e^{-c'N})\right]
+R_{\mathrm{blocked}}.
}
\tag{25}
$$

Here $I_{N,\mathrm{an}}^{(1)}$ is the single-center analytic sector with the physical SU measure, and $R_{\mathrm{blocked}}$ retains the exact signed contributions of the remaining blocked external domains, after any independently controlled dense part has been removed. Equation (25) retains the hypotheses of the local compact corollary and the single-center and macroscopic comparisons. It gives no bound on $R_{\mathrm{blocked}}$, no complete-index nonvanishing, and no complete-index asymptotic by itself. Its content is an exact residual characterization: the remaining coverage obstruction occupies every one of the fixed wall-scale bands.
