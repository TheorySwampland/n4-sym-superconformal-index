# Penultimate source cycle and the first merging contact

Date: 2026-10-25. Batch 44, starting from baseline `3ee47cb`. On the terminating slice \(u=p^{a+1}\), the completed physical divisor \(1-qt^{N-1}=0\), \(N\ge3\), has a residue holomorphic at the antipodal scalar wall. Its block–spectator interaction collapses to a Laurent monomial, and the one remaining spectator contributes a regular abelian factor. The entire source-pole family is therefore invisible to every normal coefficient needed for the scalar principal part, including the unchanged original quadratic-degree filter and arbitrary finite marks.

The argument also locates the first merging candidate for shorter cycles: at rank \(N=\ell+2\), a different mixed scalar cycle becomes algebraically coincident with \(qt^\ell=1\) after the terminating specialization. The generic partial-cycle factorization cannot simply be specialized without completing that candidate. The companion [first merged-cycle calculation](macdonald-first-merged-source-cycle-44.md) supplies that additional calculation; the safe penultimate subtraction below does not require it.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the completed [full-cycle residue](antipodal-source-radius-obstruction-35.md), its [primitive-cycle classification](antipodal-source-cycle-family-36.md), and the [normal-regular subtraction](macdonald-terminating-regular-source-pole-43.md). All deductions are analytic; no numerical computation is used. They await independent review.

## Generic partial-cycle residue

Initially keep \(u\) generic and independent of \(p,t\). Let \(N=\ell+1\), \(\ell\ge2\), and consider

\[
S_\ell=1-qt^\ell=0,\qquad q_*=t^{-\ell}.
\tag{1}
\]

At a generic point the critical configuration is one \(t\)-colored cycle of length \(\ell\), with one spectator. Its block orbit is \(x(1,t,\ldots,t^{\ell-1})\). A mixed scalar cycle with numbers \(L,b,c\) of the three flavors and nome shifts \(j,k\ge0\) satisfies

\[
t^{L-c}u^{b-c}p^{j+c}q^{k+c}=1,
\qquad L+b+c\le N.
\tag{2}
\]

For generic independent \(u,p,t\) on (1), this forces \(b=c=j=0\) and \(L=\ell k\). Since \(\ell>N/2\), only \(k=1,L=\ell\) is possible. Thus there is one simple parameter cycle, with no second critical cycle at a generic point. Its unit incidence is the one fixed by the completed full-cycle formula. Choosing the \(\ell\) labels and the block labeling, together with the spectator, cancels the original \(1/N!\) Weyl factor; no extra \(1/\ell\) remains.

Write \(\Gamma(x)=\Gamma_e(x;p,q_*)\) and

\[
K(r)=\frac{\Gamma(tr)\Gamma(ur)}{\Gamma(r)\Gamma(tur)}.
\tag{3}
\]

For the ratio \(r=x/y\) between the block anchor and its spectator, the complete cross interaction telescopes:

\[
\prod_{j=0}^{\ell-1}K(t^jr)
=\frac{\theta(ur/q_*;p)}{\theta(r/q_*;p)},
\qquad
\prod_{j=0}^{\ell-1}K(t^{-j}/r)
=\frac{\theta(ut/r;p)}{\theta(t/r;p)}.
\tag{4}
\]

The first identity uses \(t^\ell=q_*^{-1}\) and \(\Gamma(q_*x)=\theta(x;p)\Gamma(x)\); the second uses \(t^{1-\ell}=tq_*\). Put

\[
C_\ell(r;u)=\frac{\theta(ur/q_*;p)\theta(ut/r;p)}
{\theta(r/q_*;p)\theta(t/r;p)},
\qquad
B_\ell(u)=\prod_{j=1}^{\ell}\frac{\theta(ut^j;p)}{\theta(t^j;p)}.
\tag{5}
\]

The completed generic residue for a symmetric common-rotation-invariant finite insertion \(F_N\) is

\[
\boxed{
\left.S_\ell\mathcal I_N^U[F_N]\right|_{S_\ell=0}
=B_\ell(u)\mathcal I_1^U(t,u;p,q_*)
\operatorname{CT}_{w,\mathrm{phys}}
\left[C_\ell(w^{-1};u)
F_N(1,t,\ldots,t^{\ell-1},w)\right].
}
\tag{6}
\]

The remaining constant term is the transported relative anchor cycle, not a new unit contour. Formula (6) takes the completed \(\ell\)-block residue, retains both cross interactions (4), and integrates the untouched spectator and relative block anchor. It holds at a generic point of the physical divisor and then meromorphically continues.

## Legitimate terminating specialization

Set

\[
u=p^{a+1},\qquad d=a+1,\qquad A=a(a+1),
\qquad t=-p^{-a}s,\qquad h=1-s^2.
\tag{7}
\]

Theta quasi-periodicity gives

\[
\boxed{
B_\ell(p^d)=(-1)^{d\ell}p^{-A\ell/2}t^{-d\ell(\ell+1)/2},
\qquad
C_\ell(r;p^d)=p^{-A}t^{-d(\ell+1)}.
}
\tag{8}
\]

The cross interaction is constant on the entire source divisor, not merely at the scalar wall. A pointwise cancellation alone would not justify replacing the transported anchor current in (6). One must exclude an additional physical divisor merging into (1).

Substitute \(u=p^d,q=t^{-\ell}\) into (2), keeping generic independent \(p,t\). A relation that becomes identical on this specialized divisor must satisfy

\[
L=(\ell+1)c+\ell k,
\qquad j+d b=a c,
\qquad L+b+c=(\ell+2)c+\ell k+b.
\tag{9}
\]

At \(N=\ell+1\), the last expression excludes \(c\ge1\). Then \(j=b=0\), and only the original \(\ell\)-cycle remains. No distinct mixed scalar divisor merges into (1) at this specialization. The generic residue therefore remains the actual specialized residue.

At generic \(p,t\), the relative anchor contour can consequently be transported through the specialization without a new parameter pinch. After (8), the integrand is a Laurent polynomial times a constant, so its continuation is the ordinary Laurent constant term. Its winding around the anchor origin is inherited from (6). This includes previously crossed anchor poles; it does not retain only a fixed-torus component.

Define the finite Laurent polynomial

\[
\overline F_\ell(t)=\operatorname{CT}_{w}
F_N(1,t,\ldots,t^{\ell-1},w).
\tag{10}
\]

Equations (6)–(10) give

\[
\boxed{
\begin{aligned}
R_{N,F}^{\mathrm{pen}}(t;p)
&:=\left.S_{N-1}\mathcal I_N^U[F_N]\right|_{S_{N-1}=0,\,u=p^d}\\
&=(-1)^{d(N-1)}p^{-A(N+1)/2}t^{-dN(N+1)/2}
\mathcal I_1^U(t,p^d;p,t^{-(N-1)})\,
\overline F_{N-1}(t).
\end{aligned}
}
\tag{11}
\]

## Holomorphy at the scalar wall

The abelian factor has the exact terminating form

\[
\mathcal I_1^U(t,p^d;p,q)
=(q;q)_\infty^2
\frac{\prod_{j=1}^{a}\theta(p^j;q)}
{\prod_{j=0}^{a}\theta(tp^j;q)}.
\tag{12}
\]

At \(q=t^{-\ell}\), a denominator zero requires \(tp^j=q^n\), or \(t^{1+\ell n}p^j=1\). At \(t=-p^{-a}\), the modulus condition is \(j=a(1+\ell n)\). With \(0\le j\le a\) and \(\ell\ge2\), only \(n=0,j=a\) could satisfy it, but its argument is \(-1\), not one. No denominator vanishes. A numerator zero would require \(j=a\ell n\), impossible for \(1\le j\le a\). Also \(|q|=|p|^{a\ell}<1\).

Thus (12) is a holomorphic unit near \(h=0\) on this divisor. Every other factor in (11) is a finite Laurent expression in the nonzero variable \(t\). It follows that

\[
\boxed{R_{N,F}^{\mathrm{pen}}(h;p)\text{ is holomorphic at }h=0.}
\tag{13}
\]

The insertion remains unchanged, with no bound on its degree needed for this holomorphy statement.

## Full source-family subtraction and filter

On the physical chart \(q=tuz/p=-sz\), the source location is

\[
z_\ell(h,p)=p^{-a}t^{-(\ell+1)}
=(-1)^{\ell+1}p^{a\ell}s^{-(\ell+1)}.
\tag{14}
\]

Define the whole polar family

\[
\mathcal Q_{N,F}^{\mathrm{pen}}(h,p,z)
=\frac{R_{N,F}^{\mathrm{pen}}(h;p)}{1-z/z_{N-1}(h,p)}.
\tag{15}
\]

It has the actual generic residue (11). Every coefficient of its inherited \(z\)-series is holomorphic in \(h\), being \(R_{N,F}^{\mathrm{pen}}z_{N-1}^{-D}\). Hence, with \(m=\lfloor N/2\rfloor\),

\[
\boxed{\operatorname{pr}_{<m}\bigl(h^m\mathcal Q_{N,F}^{\mathrm{pen}}\bigr)=0.}
\tag{16}
\]

Subtracting (15) leaves every scalar principal-part coefficient and the full scalar residue unchanged. No norm bound on this normal-regular family is required.

For the original filter \(F_N=B_N(1-X_1/N^2)\), put

\[
P_\ell(t)=\sum_{j=0}^{\ell-1}t^j,
\qquad Y_\ell(t)=P_\ell(t)P_\ell(t^{-1}).
\]

The literal filter value in (10) is

\[
\overline F_\ell(t)=\operatorname{CT}_w
B_N\!\left(1-\frac{(P_\ell(t)+w)(P_\ell(t^{-1})+w^{-1})}{N^2}\right).
\tag{17}
\]

For every nonnegative integer \(n\), its exact finite moment is

\[
\operatorname{CT}_w
\bigl((P_\ell(t)+w)(P_\ell(t^{-1})+w^{-1})\bigr)^n
=\sum_{j=0}^{n}\binom nj^2Y_\ell(t)^j.
\tag{18}
\]

Thus the threshold, degree and rank normalization are retained. Additional finite marks only change the finite polynomial in (18). No small-norm assertion for these values is needed for (16).

For \(SU(N)\), divide (15) by the complete abelian factor \(\mathcal I_1^U(t,p^d,z;p)\), before normal projection. Near the source origin it is a holomorphic unit in \(h\), coefficientwise in \(z\), so (16) persists. Its value on the divisor cancels the rank-one spectator factor in (11); this residue-level cancellation does not replace the full abelian quotient in the source family.

## First merging contact

At \(N=\ell+2\), (9) admits

\[
c=1,\quad b=k=0,\quad L=\ell+1,\quad j=a.
\tag{19}
\]

This cycle has \(\ell+1\) first-scalar edges, one third-scalar edge, and total first-nome shift \(a\). Before specializing \(u\), its divisor is

\[
1-t^{\ell+1}zp^a
=1-qt^\ell\frac{p^{a+1}}u.
\tag{20}
\]

It becomes the same divisor as (1) when \(u=p^{a+1}\). A generic \(\ell\)-cycle residue with two spectators therefore cannot be identified with the actual slice residue merely from (8). The additional physical cycle and its theta zeros and chords must be completed first.

The companion [first merged-cycle calculation](macdonald-first-merged-source-cycle-44.md) shows why (20) is removable: after the consecutive first-scalar residues are taken, two second-scalar gamma factors have simple zeros that kill the possible simple closing pole. This removes that specialization ambiguity, but does not itself imply that the ensuing partial-cycle residue survives the normal projection. At \(h=0\), it meets a different actual source divisor, \(1-p^{2a}qt^N=0\), whose contribution must still be combined with it.

The subtraction proved here is \(\ell=N-1\). It extends the full-cycle normal-regular subtraction from batch 43. At depth \(a=1\), the companion [confluent-source calculation](macdonald-depth-one-confluent-source-44.md) additionally proves that the \(p^2qt^N\) partner is normal-regular, thereby completing the first normal collision and establishing the surviving projected pole. General depths, shorter cycles, and a bound on the remaining normal projection require further work.
