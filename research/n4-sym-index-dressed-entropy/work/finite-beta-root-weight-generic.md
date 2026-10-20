# Generic signed lower bound for a frozen-root length weight

Date: 2026-10-20. The growing homogeneous trace cannot be canceled throughout an interval of radial length-weight arguments approaching the physical root. More precisely, the complete physical source frozen at the root gives a signed polynomial of degree $O(\sqrt H)$ in the length argument. Its value at zero is the known trace $C_*h_1^H+O(1)$. Factoring this polynomial shows that a quadratic loss on the near-root radial interval is confined to exponentially small neighborhoods of only $O(N)$ zeros when $H\asymp N^2$. For almost every fixed radial parameter, the signed weighted homogeneous coefficient retains at least the trace's quadratic rate.

This is a lower bound for the frozen-root homogeneous coefficient, with all physical modes retained there. It is not a pressure lower bound for the finite-regulator index: the special benchmark parameter could follow an exceptional zero, the source and length basis still need to be deformed, and the homogeneous degrees must subsequently be summed. The derivation has not received an independent review.

## Full-source polynomial

Keep the physical numerical root source of [finite-beta-root-trace-band.md](finite-beta-root-trace-band.md), and use its notation

$$
a_{l,H}=\sum_{\substack{\lambda\vdash H\\\ell(\lambda)=l}}
a_\lambda(\zeta,\mathbf h),\qquad
T_H=\sum_l a_{l,H}=C_*h_1^H+O(1),
\quad C_*\ne0,\quad |h_1|>1.
\tag{1}
$$

All source coefficients in (1) are actual complex numerical values, after their internal cancellations. At this root only partitions with part multiplicities below five survive. Hence

$$
a_{l,H}=0\quad(l>L_H),\qquad
L_H=\sqrt{8H}+O(1),
\tag{2}
$$

where $L_H$ is defined exactly by the minimum-degree formula in that note. Form the finite polynomial

$$
\Phi_H(v)=\sum_{l=0}^{L_H}a_{l,H}P_l(v;\zeta),\qquad
P_l(v;\zeta)=\prod_{a=0}^{l-1}(1-v\zeta^{-a}).
\tag{3}
$$

It obeys

$$
\deg\Phi_H\le L_H,\qquad \Phi_H(0)=T_H.
\tag{4}
$$

For large $H$, (1) makes $T_H$ nonzero. The argument below uses the already signed value (1), not an absolute partition norm.

Fix a compact real interval $J=[b_0,b_1]$ with $0<b_0<b_1$, a rank residue $0\le r<5$, and define the near-root radial argument

$$
v_{N,r}(b)=\zeta^r e^{-b/N},\qquad b\in J.
\tag{5}
$$

At the physical regulator $t_N=\zeta e^{-\beta/N^2}$ and rank $N=5K+r$, its endpoint argument is $t_N^N=v_{N,r}(\beta)$. The basis in (3) is nevertheless still evaluated at $\zeta$, rather than at $t_N$.

## Elementary zero exclusion

Let $p$ be a polynomial of degree $D$ with $p(0)\ne0$. Factor it as

$$
p(v)=p(0)\prod_{j=1}^{D}(1-v/z_j).
\tag{6}
$$

For $|v|\le1$ and $0<\varepsilon\le1$, suppose that $|v-z_j|\ge\varepsilon$ for every zero with $|z_j|<2$. A zero with $|z_j|\ge2$ contributes a factor of modulus at least $1/2$; every other zero contributes at least $\varepsilon/2$. Therefore

$$
\boxed{|p(v)|\ge|p(0)|(\varepsilon/2)^D.}
\tag{7}
$$

The preimage under (5) of a disk of radius $\varepsilon$ has length at most $2Ne^{b_1/N}\varepsilon$. Indeed, after rotation the curve is the real interval $e^{-b/N}$, and the inverse derivative is $Ne^{b/N}$. Consequently the subset on which the condition for (7) fails has Lebesgue measure at most

$$
2e^{b_1}ND\varepsilon.
\tag{8}
$$

Multiplicity does not cause a problem: counting repeated zeros only increases this bound.

Apply this to (3). Given a rate tolerance $\epsilon>0$, set

$$
\varepsilon_{N,H}=\exp\left[-\frac{\epsilon N^2}{L_H+1}\right].
\tag{9}
$$

There is a measurable exceptional set $\mathfrak B_{N,H,r}(\epsilon)\subset J$ with

$$
\boxed{
|\mathfrak B_{N,H,r}(\epsilon)|
\le2e^{b_1}NL_H
\exp\left[-\frac{\epsilon N^2}{L_H+1}\right],}
\tag{10}
$$

such that, for every $b\in J\setminus\mathfrak B_{N,H,r}(\epsilon)$,

$$
\boxed{
\log|\Phi_H(v_{N,r}(b))|
\ge\log|T_H|-\epsilon N^2-L_H\log2.}
\tag{11}
$$

Thus a loss of order $N^2$ in the signed polynomial requires the radial argument to lie exponentially close to one of its zeros. The statement permits such zeros and does not identify their locations.

## Almost-everywhere radial lower bound

Let $H_N/N^2\to\eta>0$. Then $L_{H_N}/N\to\sqrt{8\eta}$. The right side of (10) is $O(N^2e^{-c_\epsilon N})$ for some $c_\epsilon>0$, so its sum over $N$ is finite. The elementary Borel–Cantelli implication shows that almost every $b\in J$ belongs to only finitely many exceptional sets. Applying (11), then (1), and finally taking a countable sequence $\epsilon\downarrow0$, proves

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log|\Phi_{H_N}(\zeta^{r_N}e^{-b/N})|
\ge\eta\log|h_1|
\quad\text{for almost every }b\in J.}
\tag{12}
$$

Here $r_N$ may be any sequence in $\{0,1,2,3,4\}$. Taking the union of the five exceptional sets in (10) makes the claim simultaneous for all residue choices. No probabilistic property of the source or zero locations is assumed; “almost every” refers only to ordinary Lebesgue measure in the auxiliary parameter $b$.

There is a useful version uniform over a quadratic degree window. Fix $0<\eta_-<\eta_+<\infty$. There are only $O(N^2)$ integers $H$ in $[\eta_-N^2,\eta_+N^2]$. Taking the union of (10) over those degrees and the five residues gives a summable upper bound $O(N^4e^{-c_\epsilon N})$. Hence for almost every fixed $b\in J$ and every $\epsilon>0$, all sufficiently large $N$ obey

$$
\boxed{
\log|\Phi_H(\zeta^r e^{-b/N})|
\ge H\log|h_1|-\epsilon N^2,
\quad
\eta_-N^2\le H\le\eta_+N^2,\quad0\le r<5.}
\tag{13}
$$

The fixed factor $C_*$, the exponentially small relative error in (1), and the $O(N)$ loss in (11) are absorbed by first using a smaller tolerance. In particular, the frozen signed length weighting cannot suppress the trace rate throughout any fixed radial interval, even when one requires this simultaneously for all homogeneous degrees in a quadratic window.

## Rank cutoff and physical gap

If $H_N/N^2\to\eta<1/8$, then $L_{H_N}<N$ eventually. In this range (3) includes only lengths that fit the physical rank cutoff. Thus (12) is a signed lower bound after applying a near-physical length weight to a full-source homogeneous coefficient with no omitted root partitions.

For larger $\eta$, the degree bound alone permits lengths above $N$. The polynomial in (3) then need not agree with the root expression truncated to physical rank. A lower bound for its unweighted truncated value would be needed before applying the same zero-exclusion argument to that polynomial.

Numerically $\log|h_1|=1.14845254305\ldots$, so the lower bound supplied in the simple no-tail range $\eta<1/8$ is below $0.143556568\ldots$. Reaching the proposed pressure $3\beta/2=1.216733603\ldots$ through the trace rate $\eta\log|h_1|$ would require $\eta\approx1.05945484$, where (2) permits lengths up to approximately $2.91N$. These numbers diagnose the scope of the lower bound; they are not upper bounds on the weighted coefficient. The physical rank truncation is therefore substantive at the degree scale where this trace rate could match the target.

Even in the range $\eta<1/8$, the actual homogeneous index coefficient uses

$$
\sum_{l\le N}a_{l,H}(t_N,\mathbf h(t_N))
P_l(t_N^N;t_N),
\tag{14}
$$

where both the source diagonal and the length basis vary with the regulator. Equations (12)–(13) concern (3), not (14). Small relative changes in individual complex summands do not control a cancellation after summation, so an absolute or coefficientwise deformation estimate is insufficient unless its error is below the signed lower bound. Also, a specified point such as $b=\beta$ is not certified by an almost-everywhere statement.

[finite-beta-length-phase.md](finite-beta-length-phase.md) isolates this issue for the actual weights: they lie in a common sector of opening $2\pi/5+O(N^{-1})$, but the physical weighted length coefficients already fail to lie in any common half-plane at homogeneous degree three. Consequently the scalar-weight sector cannot replace the zero analysis or supply a general positive-sum transfer.

The present result changes the frozen-root diagnosis: cancellation of the macroscopic homogeneous trace under the near-root length weight is constrained to very thin parameter sets, rather than being unconstrained at every parameter. The remaining route is to determine whether the physical deformation preserves this finite-degree zero structure, or whether the benchmark path approaches its exceptional zeros. Summation over homogeneous degrees is a further signed step; no index pressure or charge-window entropy follows from this result alone.
