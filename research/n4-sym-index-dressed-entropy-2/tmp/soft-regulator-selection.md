# Quantitative common flavour regulator

Date: 2026-10-28. Thirteenth analytic batch. Status: a new quantitative regulator-selection theorem, conditional only on the explicitly stated rational-centre hard-spectrum and deep-cusp bounds. The exploration entry and specified input were read in full. No parameter scan or unchanged-proof review was used. The argument supplies a single physical phase at every sufficiently large integer rank; it does not estimate nonstandard Bethe components or the original coefficient current.

The small-value problem can be separated from arithmetic nonvanishing. At a torsion centre, retain the known hard spectrum and its polylogarithmic exceptional set. As a function of the physical flavour, every exceptional eigenvalue has degree at most $4N$ on the fixed original torus and a pole residue of fixed positive size. This gives its missing analytic anchor. A sufficiently small common real phase shift keeps every hard mode controlled and avoids all exceptional zero divisors quantitatively. The already controlled deep determinants admit an anchored analytic estimate on the same interval.

## Input and conclusion

Keep

\[
L=\log4,\qquad \log^2N\le Q\le2\log^2N,
\qquad Q>53\text{ prime},\qquad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{1}
\]

The preferred rational centre is

\[
\alpha_* =\alpha_0+\frac1Q,
\qquad T=144Q,
\qquad T\alpha_*=(-68Q+159)+72\tau.
\tag{2}
\]

Its nonzero $Q$-primary component survives quotienting by every standard subgroup of order $N$. The alternative centre $\alpha_0+Q^{-2}$ also fits the theorem with $T=144Q^2$. The following argument uses $T$ generically and does not require the final selected phase to remain torsion.

Let $\mathcal H_N$ be the full standard Hong–Liu family, with

\[
J_N:=|\mathcal H_N|=\sum_{n\mid N}n
\le N(1+\log N).
\tag{3}
\]

Partition it at a reduced quotient-height cutoff $Y_*$. The two required inputs at the centre (2) are as follows.

* For every transition label $Y_H\le Y_*$, there is an intrinsic set $S_H$ of at most $T$ actual nontrivial characters, and every other character satisfies

    \[
    |\Lambda_{H,\chi}(\alpha_*)|
    \ge c\sqrt{NY_H}\,e^{-E_N},
    \qquad
    E_N=C\{T^2Y_*+T\log(NTY_*+e)\}.
    \tag{4}
    \]

* Every deep label $Y_H>Y_*$ satisfies the complete product bound

    \[
    \log|\mathscr D_H(\alpha_*)|\ge-A_N,
    \qquad
    A_N=C\left(\frac{N^2}{Q}+N\log(NQ+e)\right).
    \tag{5}
    \]

The compact-symbol argument proving (4) uses only the torsion identity, nonzero $Q$-primary part, and unchanged original base torus; it therefore applies at (2). The deep-cusp route supplies (5) after elimination of the distinguished real wall. The selection proof below is independent of how (4) and (5) are proved.

There is a constant $c_0>0$ such that, with

\[
r_N=c_0N^{-4}T^{-2}e^{-2E_N},
\tag{6}
\]

one can choose a single real

\[
t_N\in[r_N/2,r_N],\qquad
\widetilde\alpha_N=\alpha_*+t_N,
\tag{7}
\]

for which every standard determinant is nonzero and

\[
\boxed{
\begin{aligned}
Y_H\le Y_*:\quad
-\log|\mathscr D_H(\widetilde\alpha_N)|
&\le CN T(E_N+\log(NT+e)),\\
Y_H>Y_*:\quad
-\log|\mathscr D_H(\widetilde\alpha_N)|
&\le C\{A_N+N\log(NT+e)\}\log(NT+e).
\end{aligned}}
\tag{8}
\]

The uniform upper bound is

\[
\log|\mathscr D_H(\widetilde\alpha_N)|
\le CN\log(NT+e).
\tag{9}
\]

For the preferred centre, use $Y_*=576Q\log(N+e)$ and $T=144Q$. Then $E_N=O(\log^7N)$, and (8) gives

\[
\boxed{
\max_H|\log|\mathscr D_H(\widetilde\alpha_N)||
\le C\left(N\log^9(N+e)+\frac{N^2}{\log(N+e)}\right)
=o(N^2).}
\tag{10}
\]

The exponent $9$ is a convenient uniform bound, not an optimized exponent. For the alternative $Q^{-2}$ centre with a cutoff $Y_*=O(Q^2\log N)$, the transition term is $O(N\log^{17}N)$ and still subquadratic. All original characters remain in the determinants throughout.

## Actual eigenvalue as a flavour function

Use $E_1(z;\tau)=\theta_1'(z;\tau)/\theta_1(z;\tau)$, and put

\[
K_\alpha(h)=E_1(h+2\alpha)-E_1(h-2\alpha)
+2E_1(h-\alpha)-2E_1(h+\alpha).
\]

The physical eigenvalue, with the original multiplicative derivative normalization, is exactly

\[
\Lambda_{H,\chi}(\alpha)
=\frac1{2\pi i}\sum_{h\in H}(1-\chi(h)^{-1})K_\alpha(h).
\tag{11}
\]

Replacing the multiplicative theta by $\theta_1$ changes only constants that cancel in this balanced combination. The quasi-periods of $E_1$ also cancel under $\alpha\mapsto\alpha+1$ and $\alpha\mapsto\alpha+\tau$. Thus (11) is a meromorphic elliptic function of $\alpha$ on the original torus $E_\tau$.

Its possible poles are simple and lie in

\[
P_H=[2]^{-1}H=\{a\in E_\tau:2a\in H\},
\qquad |P_H|=4N.
\tag{12}
\]

The terms with $\alpha\in H$ are already included because $2H\subset H$. Cancellation can remove poles, but cannot increase their number or order. In particular the pole and zero degrees of every nonzero eigenvalue are at most $4N$.

For $a\in H$, write $\chi(a)=e^{i\theta}$. The residue in the coordinate $\alpha-a$ is

\[
\boxed{
2\pi i\operatorname{Res}_{\alpha=a}\Lambda_{H,\chi}
=1-\cos(2\theta)-4+4\cos\theta
=-8\sin^4(\theta/2).}
\tag{13}
\]

Indeed the two $2\alpha$ terms contribute $1-\cos(2\theta)$, while the two $\alpha$ terms contribute $-4+4\cos\theta$. The formula includes order-two characters and includes every collision of these pole families. At $a\notin H$ with $2a\in H$, the residue is instead

\[
2\pi i\operatorname{Res}_{\alpha=a}\Lambda_{H,\chi}
=1-\operatorname{Re}\chi(2a).
\tag{14}
\]

For every nontrivial character, its image is $\mu_k$ with $k\ge2$. Some image root has real part at most $-1/2$. Equation (13) then supplies an actual pole with

\[
|\operatorname{Res}\Lambda_{H,\chi}|
\ge\frac9{4\pi}.
\tag{15}
\]

Consequently no nontrivial eigenvalue is identically zero as a flavour function. This is an explicit uniform analytic anchor, stronger than qualitative nonvanishing at one arithmetic point.

## Fixed-torus divisor bound

The original $\tau$ in (1) stays in a fixed compact part of the upper half-plane. Every pole of (11) is a $2N$-torsion point, so distinct poles have physical torus separation at least $c/N$.

Let $\gamma_\tau$ be the periodic Green logarithm normalized by

\[
\gamma_\tau(z)
=\log\left|\frac{\theta_1(z;\tau)}{\theta_1'(0;\tau)}\right|
-\frac{\pi(\operatorname{Im}z)^2}{\operatorname{Im}\tau}.
\]

Uniformly on this compact base family,

\[
\log\operatorname{dist}_{E_\tau}(z,0)-C
\le\gamma_\tau(z)\le C,
\qquad
\gamma_\tau(z)=\log|z|+O(|z|^2)\quad(z\to0).
\tag{16}
\]

For the actual zero divisor $Z_{H,\chi}$ and actual simple pole divisor $P_{H,\chi}$, each of degree $d\le4N$, the elliptic divisor identity is

\[
\log|\Lambda_{H,\chi}(\alpha)|
=b_{H,\chi}
+\sum_{z\in Z_{H,\chi}}\gamma_\tau(\alpha-z)
-\sum_{p\in P_{H,\chi}}\gamma_\tau(\alpha-p).
\tag{17}
\]

At the pole in (15), the residue, the lower separation $c/N$ from every other pole, and the upper Green bound at every zero give

\[
b_{H,\chi}\ge-CN\log(N+e).
\tag{18}
\]

Hence, for $0<\eta\le c$,

\[
\boxed{
\operatorname{dist}_{E_\tau}(\alpha,Z_{H,\chi})\ge\eta
\quad\Longrightarrow\quad
\log|\Lambda_{H,\chi}(\alpha)|
\ge-CN\log\frac{N+e}{\eta}.}
\tag{19}
\]

The zero locations need not be torsion. Equation (19) controls the entire elliptic function, including its multiplicative normalization. Its dependence on $N$ and $\eta$ is explicit.

## Pole clearance and hard continuity

The torsion centre has order dividing $T$, with nonzero $Q$-primary part. Every point of $P_H$ has order dividing $2N$. Since $Q\nmid2N$, the centre is not a pole. Moreover, $\alpha_*-p$ is a nonzero point of $(2NT)^{-1}(\mathbb Z+\tau\mathbb Z)$ for every possible pole $p$. Therefore

\[
\operatorname{dist}_{E_\tau}(\alpha_*,P_H)
\ge\frac{c}{NT}
\tag{20}
\]

uniformly over all standard labels.

On the disk $|\alpha-\alpha_*|\le c/(4NT)$, the theta logarithmic derivative and its first derivative are bounded by their simple-pole estimates. Equation (11) consequently gives

\[
|\Lambda_{H,\chi}(\alpha)|\le CN^2T,
\qquad
|\partial_\alpha\Lambda_{H,\chi}(\alpha)|\le CN^3T^2.
\tag{21}
\]

The fixed powers of $N$ here are deliberately coarse. They suffice because (6) is much smaller than every inverse polynomial. Taking $c_0$ sufficiently small makes $4r_N$ lie inside this pole-free disk and ensures

\[
4r_N\,CN^3T^2\le\frac14c\sqrt N\,e^{-E_N}.
\]

Thus every transition character outside $S_H$ obeys, throughout $|\alpha-\alpha_*|\le4r_N$,

\[
|\Lambda_{H,\chi}(\alpha)|
\ge\frac c2\sqrt{NY_H}\,e^{-E_N}.
\tag{22}
\]

The hard inverse cost is at most $CN(E_N+1)$. Multiplying the first estimate of (21) proves (9) on the whole disk.

## Simultaneous soft separation

The total zero degree of every retained soft eigenvalue over all transition labels is at most

\[
Z_N\le4N\sum_{H:Y_H\le Y_*}|S_H|
\le4N J_NT.
\tag{23}
\]

Remove from the real interval $I_N=[r_N/2,r_N]$ the intersections with torus disks around these zeros, each of radius

\[
\eta_N=\frac{r_N}{128(1+4NJ_NT)}.
\tag{24}
\]

Multiplicity is retained in (23); repeated disks only improve the bound. Since $r_N$ is smaller than a fixed torus injectivity radius, each disk has at most one relevant lift near $\alpha_*+I_N$. The removed real length is at most $2Z_N\eta_N<r_N/64$.

At every remaining $t\in I_N$, (19) gives simultaneously for every transition soft character

\[
\log|\Lambda_{H,\chi}(\alpha_*+t)|
\ge-CN\{E_N+\log(NT+e)\}.
\tag{25}
\]

There are at most $T$ such characters in a given determinant. Combining (25) with (22) proves the transition line of (8). This is a lower bound on each actual complete determinant, not a measure statement without an amplitude estimate.

## Anchored analytic estimate

The following elementary one-variable lemma is sufficient for the deep labels. It includes the necessary anchor explicitly.

Let $f$ be holomorphic on a neighborhood of $|z|\le4$, with

\[
\log\sup_{|z|\le4}|f(z)|\le B,\qquad
\log|f(0)|\ge-A,
\qquad A,B\ge0.
\]

Put $M=A+B+1$. For every $0<\epsilon<1/4$, there is a union of disks with sum of radii at most $\epsilon$ such that on $|z|\le1$ outside those disks,

\[
\boxed{\log|f(z)|\ge-CM\log\frac{M+2}{\epsilon}.}
\tag{26}
\]

Here is a proof with all dependence retained. Jensen's formula on radius $3$ bounds the number $k$ of zeros in $|z|\le2$, with multiplicity, by $k\log(3/2)\le A+B$. For those zeros $a_j$, divide by the radius-four Blaschke product

\[
b_{a_j}(z)=\frac{4(z-a_j)}{16-\overline{a_j}z},
\qquad
g(z)=\frac{f(z)}{\prod_{j=1}^k b_{a_j}(z)}.
\]

The function $g$ is holomorphic in the radius-four disk, satisfies $|g|\le e^B$ there by the maximum principle, and has no zeros in $|z|\le2$. Moreover, $|g(0)|\ge|f(0)|$. The positive harmonic function $B-\log|g|$ therefore has central value at most $A+B$; Harnack's inequality gives

\[
\log|g(z)|\ge B-3(A+B)\quad(|z|\le1).
\]

For these $z$ one has $|b_{a_j}(z)|\ge2|z-a_j|/9$. Remove the $k$ disks $|z-a_j|<\epsilon/\max(k,1)$, whose summed radii are at most $\epsilon$. Multiplying the remaining distances and using $k\le C M$ gives (26). This proof permits a harmless extra $\log M$ relative to the usual Cartan estimate; here $M$ is polynomially bounded, so that loss is $O(\log N)$.

For comparison, [Goldstein–Schlag–Voda, *Cartan Covers and Doubling Bernstein Type Inequalities on Analytic Subsets of $\mathbb C^2$*, Lemma 2.2](https://arxiv.org/pdf/1609.09164), states the sharper anchored Cartan estimate: the lower logarithmic bound depends on the difference between an upper bound on the disk and a lower bound at its centre, and the exceptional disks have prescribed exponentially small total radii. The direct proof above is enough for the present exponents; no unanchored sampling assertion is used.

## Deep determinant on the same interval

For each deep label define

\[
f_H(z)=\mathscr D_H(\alpha_*+r_Nz).
\tag{27}
\]

It is holomorphic on $|z|\le4$ by (20). Its upper bound from (21) is

\[
B_N=C N\log(NT+e),
\tag{28}
\]

and its centre lower bound is precisely the proved deep input $-A_N$ in (5). Apply (26) with

\[
\epsilon_N=\frac1{128(1+J_N)}.
\tag{29}
\]

For all deep labels together, the exceptional disks in the physical $t$ plane have total radii at most $r_N/128$. Their intersections with $I_N$ consequently remove at most $r_N/64$ of real length. Since

\[
M_N=A_N+B_N+1\le C N^2\operatorname{polylog}N,
\]

the right side of (26) is at least

\[
-C\{A_N+N\log(NT+e)\}\log(NT+e).
\tag{30}
\]

This is the second line of (8). The two removed real lengths, from soft zero separation and deep anchored estimates, sum to less than $r_N/32$, whereas $I_N$ has length $r_N/2$. Their common complement is nonempty. Select any $t_N$ in this complement. Equations (8)–(10) follow.

The argument does not try to preserve each deep eigenvalue by continuity. A deep soft eigenvalue can be exponentially smaller than $r_N$; the complete product is instead controlled by its centre anchor, its pole-free analytic neighborhood, and the quantified exclusion estimate.

## Physical scope

The selected perturbation is real. Thus

\[
a_N=e^{2\pi i\widetilde\alpha_N},\qquad
x_N=a_N^2,\qquad u_N=v_N=p_N/a_N,\qquad p_N=q_N=e^{2\pi i\tau_N}
\]

retains exactly the original radii and the physical balance $x_Nu_Nv_N=p_N^2$. Both $Q^{-1}$ and $t_N$ tend to zero, so the limiting physical point is unchanged. The same selected phase works for every standard label at each rank; no rank subsequence is discarded.

The proof is an existence construction with explicit size bounds. It does not require a scan or assert that an arbitrary phase in the interval works. One can, for example, fix an enumeration of rational numbers and choose the first member of the surviving open subset of $I_N$; the exact finite-rank spectral lower bounds then supply its nonvanishing without an additional transcendence theorem.

The gamma numerator and basic amplitude must be transported to this regulator by their own phase-uniform estimates. Once those estimates hold, (10) removes the complete standard inverse-Jacobian obstruction and transfers their quadratic rates to the actual grouped standard residues. Nonstandard Bethe components, scalar contacts, the global original cycle, and four-charge coefficient extraction remain separate obligations.
