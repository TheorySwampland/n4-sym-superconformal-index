# Long source reduction after analytic divisor removal

Date: 2026-10-25. Batch 46, starting from `91b79cd`. The [thermal analytic completion](macdonald-thermal-analytic-source-completion-46.md) removes the entire mixed divisor \(pt^{\ell+1}z=1\) in the assembled physical current, including shared-vertex graphs and confluent flags. Identifying the remaining source residue on \(qt^\ell=1\), at \(u=p^2\), with the proposed rank-\(N-\ell\) current requires an additional continuity statement for the relative period. That statement is not proved here.

The proposed reduction retains all normal coefficients, the literal original finite filter, and the complete special-unitary quotient. Its algebraic value and highest normal coefficient are explicit, but their identification with the actual rank-\(N\) residue is conditional. Even after that step, survival of a projected source pole would require completing the distinct companion families at the normal wall.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The exact generic telescope and earlier scope are preserved in the [batch-45 note](macdonald-long-source-rank-reduction-45.md). This note separates the completed divisor-removal result from the remaining specialization issue, without rewriting that earlier record. No numerical calculation is used.

## Analytic removal of the mixed divisor

Let

\[
N=2m,\qquad \ell=N-2j>N/2,\qquad r=2j,
\qquad u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2.
\tag{1}
\]

Before specializing \(u\), retain physical balance \(tuz=pq\). A critical scalar cycle with counts \(L,B,c\) and nome budgets \(J,K\ge0\) obeys

\[
t^{L-c}u^{B-c}p^{J+c}q^{K+c}=1,
\qquad L+B+c\le N.
\tag{2}
\]

On \(u=p^2\), \(q=t^{-\ell}\), generic independent \(p,t\) give

\[
L=(\ell+1)c+\ell K,
\qquad J+2B=c.
\tag{3}
\]

Since \(\ell>N/2\), the only extra nonempty cycle type, besides the original pure \(\ell\)-cycle, is
\(c=1\), \(K=B=0\), \(J=1\), \(L=\ell+1\).
Its generic parameter divisor is

\[
C=1-pt^{\ell+1}z
=1-\frac{p^2}{u}qt^\ell.
\tag{4}
\]

Cycle-type uniqueness was insufficient in batch 45: different allocations could share vertices. The analytic completion proves that the entire assembled physical current is holomorphic through (4) at a nonempty open subset of this divisor and hence that the whole irreducible divisor is removable meromorphically. This removes every principal coefficient along \(C\), rather than merely one isolated cycle residue.

For clarity, the ingredients of that proof are as follows. At \(q=0\), with \(t,z\) retained and \(u=pq/(tz)\), the Macdonald thermal current is holomorphic for \(0<|z|<1\) at generic fixed \(p,t\). Uniform boundedness of the finitely many elementary multiplication and lowering operators gives an exponential bound in highest-weight size for inserted characters. The character estimate uses Jacobi–Trudi of fixed size \(N\) in the complete symmetric functions, and the recurrence for those functions in \(e_1,\ldots,e_N\); it does not use a determinant whose size grows with the insertion degree.

That exponential character bound makes the current continuous on insertions analytic on a sufficiently wide gauge annulus. The exact first-letter deformation from the \(q=0\) face is

\[
\delta f
=\frac{(1-t)(1-z)}{1-p}\,
\frac{q\bigl(p/(tz)-1\bigr)}{1-q}.
\tag{5}
\]

Its plethystic exponential is analytic on any fixed such annulus when \(q\) is sufficiently small, uniformly on a compact set of nonzero generic \(t,z\). Thus the whole continued current, not only its separate finite \(q\)-coefficients, is jointly holomorphic near that Macdonald face.

On (4), choose generic \(|t|\) sufficiently large that
\(z=p^{-1}t^{-(\ell+1)}\) has modulus below one. The same choice can ensure \(|tz|=|p^{-1}t^{-\ell}|<1\). This gives the required open set through (4). The identity theorem then removes the entire divisor for each finite insertion. The literal filter \(B_N(1-X_1/N^2)\), of its original quadratic degree, and all finite marks are included.

## Relative-period continuity remains necessary

Removal of an entire divisor does not alone justify substituting a pointwise simplified kernel inside a relative period. For example, with a specialization parameter \(\delta\),

\[
\frac{\delta}{S(S+\delta)}+\frac1{S+\delta}=\frac1S.
\tag{5a}
\]

The divisor \(S+\delta=0\) is absent from the complete expression. Nevertheless the residue at generic \(S=0\) contains the finite product \(\delta\cdot\delta^{-1}\). Substituting \(\delta=0\) into the separate numerator before computing the relative contact would lose that contribution.

In the actual partial-cycle formula, the denominators of the cross theta quotient below are independent of \(u\), but spectator gamma poles move with \(u\). They can collide with those fixed cross poles when \(u=p^2\). The analytic proof that (4) is removable rules out a pole of the assembled current along that divisor; it does not, by itself, rule out a finite transported-contact term in the specialized \(S_\ell\) residue.

A sufficient additional statement would be a nonempty open domain on \(S_\ell=0\) where the physical relative period has a fixed contour representative through \(u=p^2\), avoiding all moving spectator and cross poles. Then specialization would commute there and the desired identity would extend meromorphically. No such domain or equivalent continuity theorem is established in this note. The complete mixed-divisor removal remains valid independently of this issue.

## Exact telescope and conditional reduction

Define the source divisor and its location on the terminating slice by

\[
S_\ell=1-qt^\ell=1-z/z_\ell(h,p),
\qquad z_\ell=-p^\ell s^{-(\ell+1)}.
\tag{6}
\]

For a symmetric common-rotation-invariant finite Laurent insertion \(F_N\), retain the exact block average

\[
\mathcal B_{\ell,t}F_N(Y)
=\operatorname{CT}_x
F_N(x,xt,\ldots,xt^{\ell-1},Y_1,\ldots,Y_r).
\tag{7}
\]

The generic completed partial-cycle residue contains the block factor

\[
B_\ell(t;p,u)
=\prod_{a=1}^{\ell}\frac{\theta(ut^a;p)}{\theta(t^a;p)}
\]

and, for each spectator ratio \(v\), the full cross interaction

\[
C_\ell(v;t,p,u)
=\frac{\theta(uv/q;p)\theta(ut/v;p)}
{\theta(v/q;p)\theta(t/v;p)},
\qquad q=t^{-\ell}.
\tag{8}
\]

At \(u=p^2\), these become exact identities on the entire source divisor,

\[
B_\ell=p^{-\ell}t^{-\ell(\ell+1)},
\qquad
C_\ell(v)=p^{-2}t^{-2(\ell+1)}.
\tag{9}
\]

Equation (4) is now known to be removable in the assembled current, and (3) excludes every other distinct generic divisor that could merge in this specialization. Those facts do not yet permit using (9) inside every transported relative contact. Substituting it into the integrand gives the following well-defined reduced current, built from the complete physical rank-\(r\) period.

With the standard unit incidence and Weyl normalization, define

\[
\boxed{
\begin{aligned}
\widetilde R_{N,\ell}[F_N](h,p)
&:=p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,z_\ell;p\bigr)\\
&=p^{N^2-r^2}s^{-(\ell+1)(N+r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,z_\ell;p\bigr).
\end{aligned}
}
\tag{10}
\]

This expression is meromorphic in the full normal variable; no lower spectator normal coefficient has been discarded, and the original finite insertion remains exactly (7). For the actual source residue

\[
R_{N,\ell}[F_N]
:=\left.S_\ell\mathcal I_N^U[F_N]\right|_{S_\ell=0,u=p^2},
\tag{10a}
\]

the identification \(R_{N,\ell}=\widetilde R_{N,\ell}\) remains conditional on the relative-period continuity statement above. Equivalently, a possible finite contact discrepancy \(R_{N,\ell}-\widetilde R_{N,\ell}\) has not been shown to vanish for growing spectator rank. No normal-order reduction or norm estimate for the actual residue is promoted from (10) alone.

## Highest normal coefficient and retained confluence

At the wall, the spectator source value is \(q=p^\ell\). Since \(\ell>r\), it lies on no source-dependent rank-\(r\) pinch. Indeed such a cycle would satisfy

\[
L=2B+J+\ell(K+c),\qquad
L-c\text{ even},\qquad L+B+c\le r,
\]

with \(K+c\ge1\), which is impossible. The remaining spectator normal pole has order at most \(j=r/2\).

Write

\[
Y_\ell(t)=
\left(\sum_{a=0}^{\ell-1}t^a\right)
\left(\sum_{a=0}^{\ell-1}t^{-a}\right).
\tag{11}
\]

For \(F_N=f_N(X_1)\), paired evaluation of every spectator first power sum is zero. The terminating highest-current identity in rank \(r\), applied to (10), gives the reduced-current statement

\[
\boxed{
\operatorname{ord}_{h=0}\widetilde R_{N,\ell}[f_N(X_1)]\ge-j,
\qquad
[h^{-j}]\widetilde R_{N,\ell}[f_N(X_1)]
=\frac{p^{N^2}}{2^j j!}\,
f_N\!\left(Y_\ell(-p^{-1})\right).
}
\tag{12}
\]

It includes either literal original binomial filter, without replacing its threshold or quadratic degree.

The distinct pure companion divisors still meet at the normal wall:

\[
D_k=1-p^{2k}qt^{\ell+2k}
=1-(1-h)^k(1-S_\ell),
\qquad 0\le k\le j.
\tag{13}
\]

Their normal confluence is a separate issue from both the generic mixed divisor (4) and the relative-period continuity step. The [full-rank theorem](macdonald-binary-cycle-normal-valuation-45.md) removes the entire endpoint family \(D_j\) from the required normal projection, and more generally removes all full-rank families \(1-p^Kqt^N\), \(0\le K\le N-2\). The intermediate partial families in (13) are not completed by the argument above. No actual iterated-residue value, projected-current pole survival, or full finite-window norm estimate is inferred from (12) until the continuity step is proved.

## Complete special-unitary quotient

The physical quotient remains

\[
\mathcal I_N^{SU}[F_N]
=\mathcal I_N^U[F_N]/\mathcal A(h,p,z),
\qquad \mathcal A=\mathcal I_1^U(t,p^2,z;p).
\tag{14}
\]

At the large-\(|t|\) points used in the analytic completion, the abelian \(q=0\) factor is a generic nonzero unit, with \(|tz|<1\). Hence it creates no generic pole along (4), and complete special-unitary division preserves its removability meromorphically.

On the terminating slice the abelian factor is a normal-holomorphic unit coefficientwise at the source origin and at \(z=z_\ell(0,p)\). In terms of the actual residue (10a), the special-unitary source residue is

\[
R_{N,\ell}^{SU}[F_N]
=\frac{R_{N,\ell}[F_N]}{\mathcal A(h,p,z_\ell(h,p))}.
\tag{15}
\]

For a whole polar subtraction, however, retain the entire quotient

\[
\mathcal Q_{N,\ell}^{SU}(h,p,z)
=\frac{R_{N,\ell}[F_N](h,p)}
{\mathcal A(h,p,z)\,[1-z/z_\ell(h,p)]}.
\tag{16}
\]

This has the correct residue (15) and preserves all source and normal dependence. Replacing \(\mathcal A(h,p,z)\) by its value at one exterior source pole would not give the same normal projection or finite-window current. Replacing \(R_{N,\ell}\) by \(\widetilde R_{N,\ell}\) in (15) or (16) is likewise conditional on the unproved continuity step; abelian division does not remove that gap.
