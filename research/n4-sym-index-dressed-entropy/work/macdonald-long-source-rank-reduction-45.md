# Long source cycle and the spectator contact gap

Date: 2026-10-25. Batch 45, starting from `fd973bf`. The generic partial-cycle telescope on \(qt^\ell=1\), with even \(\ell>N/2\), has a terminating integrand equal to an explicit monomial times the complete rank-\(N-\ell\) current. This gives a precise proposed rank reduction retaining every normal coefficient, the original quadratic-degree filter, and the complete source dependence. For more than two spectators, a remaining contact issue prevents identifying that terminating integrand with the completed specialized residue here.

The highest normal coefficient of the proposed reduced current is explicit for arbitrary growing \(N-\ell=2j\). Isolated mixed-cycle allocations have two cancelling fermionic zeros, but shared-vertex unions of critical allocations require a further argument. Even after that specialization issue is closed, other source families meet at the normal wall, so an iterated residue would not by itself establish a projected-current pole.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the completed [cycle residue](antipodal-source-cycle-family-36.md), the [partial-cycle telescope](macdonald-penultimate-source-cycle-44.md), and the [terminating highest-current theorem](macdonald-terminating-complete-source-bound-42.md). This is an analytic argument; no numerical calculation or old computation is rerun.

## Parameter and exact insertion

Let

\[
N=2m,\qquad \ell=N-2j>N/2,\qquad r=N-\ell=2j,
\qquad u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2.
\tag{1}
\]

Assume \(0<|p|<1\), \(\ell\ge2\), and retain physical balance \(q=tuz/p\). The source divisor and its location are

\[
S_\ell=1-qt^\ell=1-z/z_\ell(h,p),
\qquad
z_\ell=-p^\ell s^{-(\ell+1)}.
\tag{2}
\]

For a symmetric common-rotation-invariant finite Laurent insertion \(F_N\), define

\[
\mathcal B_{\ell,t}F_N(Y)
=\operatorname{CT}_x
F_N(x,xt,\ldots,xt^{\ell-1},Y_1,\ldots,Y_r).
\tag{3}
\]

This is a finite Laurent polynomial in the spectator variables, with holomorphic normal coefficients. Its degree is not truncated or replaced. In particular, (3) retains exactly an insertion
\(F_N=f_N(X_1)\), including \(f_N(X)=B_N(1-X/N^2)\) for either original filter and every product with finite marks.

## The specialization contact and isolated cancellation

Before specializing \(u\), a critical scalar cycle with counts \(L,B,c\) of the \(t,u,z\) colors and nome shifts \(J,K\ge0\) has equation

\[
t^{L-c}u^{B-c}p^{J+c}q^{K+c}=1,
\qquad L+B+c\le N.
\tag{4}
\]

At \(u=p^2\), \(q=t^{-\ell}\), with generic independent \(p,t\), this becomes

\[
L=(\ell+1)c+\ell K,
\qquad J+2B=c.
\tag{5}
\]

The long-cycle assumption implies \(K+c\le1\). Apart from the original pure \(\ell\)-cycle, the only nonempty solution is

\[
c=1,\quad K=B=0,\quad J=1,\quad L=\ell+1.
\tag{6}
\]

Thus the only extra generic divisor that can merge into \(S_\ell\) is

\[
C=1-pt^{\ell+1}z
=1-\frac{p^2}{u}qt^\ell.
\tag{7}
\]

Its critical block has \(\ell+2\) vertices; the remaining \(r-2\) variables are spectators. If \(r<2\), this block does not fit and there is no extra contact.

At a generic point of \(C=0\), use independent \(p,t,q\) and write

\[
u=\frac{p^2qt^\ell}{1-C}.
\tag{8}
\]

Substituting this into (4) gives the exponent conditions

\[
K+B=0,\qquad
L=(\ell+1)c,\qquad
J=c.
\tag{9}
\]

Since \(\ell+2>N/2\), the only critical cycle type at a generic point of this divisor is precisely (6). In particular, there is no same-divisor three-color enlargement and no second disjoint critical block. This classification of cycle types does not exclude connected unions of cycles that share vertices.

Take the first-scalar chain residues in this block. Up to a common scale its orbit is

\[
Z_i=t^ip^{a_i},\qquad 0\le i\le\ell+1,
\qquad 0=a_0\le a_1\le\cdots\le a_{\ell+1}\le1.
\tag{10}
\]

The unassigned first-nome shift lies on the closing third-scalar edge. For the two distinct pairs \((i,i+\ell)=(0,\ell),(1,\ell+1)\), the actual second-scalar factors are

\[
\Gamma_e(uZ_i/Z_{i+\ell};p,q)
=\Gamma_e\!\left(
\frac{p^{2-(a_{i+\ell}-a_i)}q}{1-C};p,q
\right).
\tag{11}
\]

Both vanish simply at \(C=0\), since their first-nome exponents are either one or two. At generic \(p,t,q\), the only scalar poles on (10) are the first-scalar chain poles and its closing third-scalar pole. There is no extra scalar chord. The full paired vector factor has no poles:

\[
\frac1{\Gamma_e(v;p,q)\Gamma_e(v^{-1};p,q)}
=-v^{-1}\theta(v;p)\theta(v;q).
\tag{12}
\]

For an isolated block allocation, after the chain residues the closing pole has order one in \(C\). The two zeros (11) therefore leave that allocation at least \(O(C)\).

When the block uses all \(N\) vertices, this is the complete cancellation proved in [batch 44](macdonald-first-merged-source-cycle-44.md). With additional spectators, the preceding argument does not yet justify commuting the cancellation with their continued integration. In particular, (9) does not exclude shared-vertex unions of the same cycle type with different first-nome allocations. Such a union can use extra spectator vertices without containing two disjoint long cycles. A local zero can be accompanied by an additional contact denominator or a derivative in a confluent residue.

Thus (5) classifies the only possible extra divisor and (11) cancels its isolated cycle allocations. Complete removal of that divisor for arbitrary spectators remains unproved in this note. The finite insertion itself contributes no new poles on the nonzero orbit coordinates.

## Exact telescope and proposed rank reduction

On the generic \(\ell\)-cycle divisor \(q=t^{-\ell}\), the block factor and its cross interaction with one spectator ratio \(v\) are

\[
B_\ell(t;p,u)
=\prod_{a=1}^{\ell}\frac{\theta(ut^a;p)}{\theta(t^a;p)},
\qquad
C_\ell(v;t,p,u)
=\frac{\theta(uv/q;p)\theta(ut/v;p)}
{\theta(v/q;p)\theta(t/v;p)}.
\tag{13}
\]

The second expression includes both orientations of every block-spectator interaction. At \(u=p^2\), theta quasi-periodicity gives identities on the whole divisor,

\[
B_\ell=p^{-\ell}t^{-\ell(\ell+1)},
\qquad
C_\ell(v)=p^{-2}t^{-2(\ell+1)}.
\tag{14}
\]

In particular the cross interaction is independent of the spectator. At generic \(u\), the completed partial-cycle formula has the block factor \(B_\ell\), the product of the cross interactions in (13), and the actual spectator current, with the original insertion averaged over the common block anchor. The choice of block labels, cyclic incidence, and spectator labels cancels the original Weyl normalization. Algebraically substituting (14) into that integrand gives a normalized rank-\(r\) current. The remaining issue is whether every transported contact has the same limit.

Define the resulting reduced current by the exact meromorphic expression

\[
\boxed{
\widetilde R_{N,\ell}[F_N](h,p)
:=p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,z_\ell;p\bigr).
}
\tag{15}
\]

Equivalently, since \(\ell\) and \(r\) are even,

\[
\boxed{
\widetilde R_{N,\ell}[F_N]
=p^{N^2-r^2}s^{-(\ell+1)(N+r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F_N]
\bigl(t,p^2,z_\ell;p\bigr).
}
\tag{16}
\]

For \(r=0\), the convention is the ordinary constant term of (3), and (16) is the actual pure full-cycle residue. For \(r=2\), it is the actual [first merged source residue](macdonald-first-merged-source-cycle-44.md). For \(r>2\), the equality
\(\widetilde R_{N,\ell}=\left.S_\ell\mathcal I_N^U\right|_{S_\ell=0,u=p^2}\)
is conditional on completing the spectator contacts described above.

The right side of (16) contains the actual rank-\(r\) period and its full normal dependence, including every lower normal coefficient and contact. The unresolved point concerns its identification with the rank-\(N\) specialized residue, not the meaning of that rank-\(r\) current.

## Highest normal coefficient of the reduced current

At \(h=0\), the spectator source value is \(q=p^\ell\). It is away from every source-dependent rank-\(r\) pinch because \(\ell>r\). Indeed, a source-dependent cycle at this point would satisfy

\[
L=2B+J+\ell(K+c),\qquad
L-c\text{ even},\qquad L+B+c\le r,
\tag{17}
\]

and \(K+c\ge1\) forces its length to exceed \(r\). The ordinary antipodal spectator poles remain and have order at most \(j=r/2\). Thus the terminating highest-current identity applies to (16) at the actual exterior source value.

Define

\[
Y_\ell(t)
=\left(\sum_{a=0}^{\ell-1}t^a\right)
\left(\sum_{a=0}^{\ell-1}t^{-a}\right).
\tag{18}
\]

For \(F_N=f_N(X_1)\), every paired spectator alphabet has vanishing first power sums. The block average (3) therefore reduces there to \(f_N(Y_\ell(t))\). Since the highest complete rank-\(2j\) current is \(p^{r^2}/(2^j j!)\) times paired evaluation, (16) yields

\[
\boxed{
\operatorname{ord}_{h=0}\widetilde R_{N,\ell}[f_N(X_1)]\ge-j,
\qquad
[h^{-j}]\widetilde R_{N,\ell}[f_N(X_1)]
=\frac{p^{N^2}}{2^j j!}\,
f_N\!\left(Y_\ell(-p^{-1})\right).
}
\tag{19}
\]

The statement is uniform in the algebraic degree of the finite insertion: no fixed-degree assumption is used. It therefore includes the original \(K_N=\Theta(N^2)\) binomial filter and all prescribed finite marks.

## Normal confluence and retained scope

The other pure source families meeting (2) at \(h=0\) are

\[
D_k=1-p^{2k}qt^{\ell+2k},\qquad 0\le k\le j,
\qquad
D_k=1-(1-h)^k(1-S_\ell).
\tag{20}
\]

The companion [binary allocation theorem](macdonald-binary-cycle-normal-valuation-45.md) proves that the intrinsic cycle block on every \(D_k\) has nonnegative normal valuation and that the full-rank endpoint \(D_j\) is wholly normal-regular. More generally, it proves the same actual full-rank conclusion for all \(N-1\) families \(1-p^Kqt^N=0\), \(0\le K\le N-2\), including odd \(K\), without the assumption \(\ell>N/2\). Their whole polar subtractions, individually and in their finite sum, are invisible to \(\operatorname{pr}_{<m}(h^m\,\cdot)\), also after complete special-unitary division. This actual family theorem is independent of the unresolved partial-cycle rank reduction. For \(0<k<j\) in (20), the spectator current and generic mixed contacts must still be completed before assigning a normal order to the actual ambient residue.

In particular, (19) alone does not show that the coefficient \([h^{-j}]\mathcal I_N^U\) has the suggested simple source pole. First the rank-\(N\) spectator contact gap must be closed; then separate iterated residues can still cancel after the exact confluence (20). A proof of survival needs a strict normal-order bound for every completed companion family, or a direct joint calculation. Equation (16) specifies the proposed recursion interface and retains all lower spectator coefficients without asserting those two missing steps.

The complete special-unitary current is obtained only after forming the full physical quotient

\[
\mathcal I_N^{SU}[F_N]
=\mathcal I_N^U[F_N]/\mathcal A(h,p,z),
\qquad
\mathcal A=\mathcal I_1^U(t,p^2,z;p).
\tag{21}
\]

The abelian factor is a normal-holomorphic unit coefficientwise at the source origin and at \(z=z_\ell(0,p)\). Any established actual source residue must therefore be divided by \(\mathcal A(h,p,z_\ell(h,p))\). A finite-window norm or normal projection must use the full quotient (21); replacing it by one exterior value would discard source dependence. Abelian division does not resolve the spectator contact gap.

## Additional mixed-cycle scope

For a general companion \(D_k\), put \(L=\ell+2k\). The terminating merger equations, at generic independent \(p,t\), are

\[
\lambda=(L+1)c+LK,
\qquad 2B+J=(2k+1)c+2kK,
\qquad \lambda+B+c\le N.
\tag{22}
\]

The long-cycle condition allows only \(K+c=1\). The extra generic divisors can be represented by two-color cycles, but cycle counting alone does not prove their completed removability. In particular, a generic two-color divisor

\[
t^Au^Bp^Jq=1,
\qquad A>N/2,\quad B\ge1,\quad J\ge1,
\tag{23}
\]

also supports a three-color cycle with counts \((A+1,B+1,1)\), first-nome budget \(J-1\), and second-nome budget zero whenever its \(A+B+3\) vertices fit. This is the same generic divisor after balance, rather than a distinct divisor that only merges on the terminating slice.

For an isolated such three-color cycle, cutting its unique third-color edge gives a binary word with \(A+1\) first-color letters and \(B+1\) second-color letters. The actual candidate scalar zeros occur at contiguous subword counts

\[
(1,1),\quad (A+1,B),\quad (A,B+1),\quad (A-1,B-1),
\]

and extra scalar chord poles at

\[
(A-1,B),\quad (A,B-1).
\]

The [binary-word lemma](macdonald-binary-cycle-normal-valuation-45.md) proves that the stated zero count exceeds the stated extra chord-pole count by at least two, with multiplicities retained even when \(B=1\). This is the useful local cancellation count. It does not establish completeness of the ambient residue graph or control connected branching unions of different critical paths. The paired vector identity (12) also shows why counting an isolated vector pole without its opposite orientation would be incorrect.

No universal mixed-divisor removal or all-partial-\(D_k\) completion is asserted in this batch. The proven intrinsic binary-cycle valuation and actual \(N-1\)-member full-rank family theorem, the bounded word count, the exact generic telescope, and the explicit reduced-current formula are retained separately from that unresolved global contact step.
