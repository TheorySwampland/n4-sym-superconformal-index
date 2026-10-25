# Binary cycle allocation and exact normal valuation

Date: 2026-10-25. Batch 45, starting from baseline `fd973bf`. At \(u=p^2\), the intrinsic completed cycle block on \(1-p^Kqt^L=0\) is normal-regular at \(t=-p^{-1}\), whenever \(L\) is even and \(\ell=L-K\ge2\). Its exact normal valuation is the number of cyclic even-to-odd transitions among selected-run lengths. In particular, no binary block allocation has negative valuation, even when \(K\) grows with rank or is odd.

For full rank, this proves normal regularity of all \(N-1\) complete physical source families \(1-p^Kqt^N=0\), \(0\le K\le N-2\), and invisibility of their whole polar subtractions to every required scalar normal coefficient. No long-cycle assumption or parity restriction on \(K\) is needed for this full-rank conclusion. For a shorter block, spectator interactions and divisors merging under the terminating specialization must still be completed; the block calculation alone does not establish the valuation of the ambient residue or a projected source pole.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The physical input is the completed [primitive full-cycle residue](antipodal-source-cycle-family-36.md). This extends the [two-selected-edge valuation](macdonald-depth-one-confluent-source-44.md) analytically. No numerical computation or old calculation is rerun.

## Parameter and completed block

Let \(N\) be even and take

\[
\ell\ge2,\qquad K\ge0,\qquad
L=\ell+K\le N\text{ even},
\qquad \ell,K\text{ integers}.
\tag{1}
\]

Take \(0<|p|<1\) and

\[
u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2,
\qquad D_K=1-p^Kqt^L.
\]

On \(D_K=0\),

\[
q=p^{-K}t^{-L}=p^\ell s^{-L},
\qquad q_0=p^\ell.
\tag{2}
\]

First regard this as a full cycle in rank \(L\). The completed formula sums all allocations

\[
\sum_{i=1}^{L}r_i=K,\qquad
\sum_{i=1}^{L}n_i=1,
\qquad
x_{i+1}=tp^{r_i}q^{n_i}x_i,
\quad x_1=x_{L+1}=1.
\tag{3}
\]

Its uninserted allocation weight is

\[
W_\alpha(h)
=\prod_{i,v=1}^{L}
\frac{E_{r_i,n_i}(p^2x_{i+1}/x_v)}
{E_{r_i,n_i}(x_{i+1}/x_v)},
\qquad
E_{R,S}(x)
=\prod_{a=1}^{R}\theta(p^{-a}x;q)
\prod_{b=1}^{S}\theta(p^{-R}q^{-b}x;p).
\tag{4}
\]

For any finite symmetric common-rotation-invariant Laurent insertion \(F_L\), the complete rank-\(L\) residue is \(L^{-1}\sum_\alpha F_L(x_\alpha)W_\alpha\).

If any \(r_i\ge2\), the numerator at first-nome step \(a=2\) and column \(v=i+1\) contains \(\theta(1;q)\). Its denominator is generically nonzero on the primitive divisor. Such an allocation therefore vanishes identically as a meromorphic residue, before taking \(h=0\). Every potentially nonzero allocation has a binary selected set

\[
E=\{i:r_i=1\},\qquad |E|=K.
\tag{5}
\]

The original completed formula includes its normalization and all gamma factors. No additional gamma prefactor is omitted from (4).

## Independence of the single second-nome allocation

Let the sole second-nome shift lie on edge \(k\), and write

\[
R_i=\#\{e\in E:e<i\},\qquad
\bar x_i=t^{i-1}p^{R_i},\qquad
J_E=\sum_{e\in E}e.
\tag{6}
\]

Use \(\bar x_{L+1}=t^Lp^K=q^{-1}\); this reduced orbit has no explicit second-nome jump. The actual orbit is \(x_i=\bar x_iq^{\mathbf1_{i>k}}\).

The theta factors with nome \(p\) in (4) reduce by quasi-periodicity to

\[
p^{L(2r_k-1)}q^{2L}
x_{k+1}^{-2L}\left(\prod_{v=1}^{L}x_v\right)^2.
\tag{7}
\]

For the remaining theta quotient, shifting an argument by \(q^d\) multiplies
\(\theta(px;q)/\theta(p^{-1}x;q)\) by \(p^{-2d}\). Combining those monomials with (7), and using \(q=p^{-K}t^{-L}\), gives the exact identity

\[
\boxed{
W_{E,k}(h)
=p^{-L-2J_E}t^{-L(L+1)}
\prod_{e\in E}\prod_{v=1}^{L}
\frac{\theta(p\bar x_{e+1}/\bar x_v;q)}
{\theta(p^{-1}\bar x_{e+1}/\bar x_v;q)}.
}
\tag{8}
\]

Thus the complete uninserted weight is independent of \(k\), not merely of its position for purposes of zero counting. The original insertion \(F_L(x_\alpha)\) may still depend on that position and must remain in the allocation sum. The monomial in (8) is a holomorphic nonzero function of \(h\) near zero.

## Exact zero location and slope

Lift the reduced orbit cyclically by
\(\bar x_{i+L}=q^{-1}\bar x_i\). For a selected edge \(e\), use the column \(v=e+1-d\), with \(0\le d\le L-1\). Let

\[
z_e(d)=\#\{\text{unselected edges among the }d
\text{ consecutive edges ending at }e\}.
\tag{9}
\]

The two theta arguments, up to powers of \(q\) that only change normal units, are

\[
(-1)^d p^{1-z_e(d)}s^d,
\qquad
(-1)^d p^{-1-z_e(d)}s^d.
\tag{10}
\]

There are exactly \(\ell\) unselected edges. Thus \(0\le z_e(d)\le\ell\). At \(s=1\), a zero requires \(d\) even and the first-nome exponent in (10) to be an integral multiple of \(\ell\). Since \(\ell\ge2\), the complete lists are

\[
\boxed{
\begin{array}{c|c}
\text{numerator zero}&d\text{ even and }z_e(d)=1,\\
\text{denominator zero}&d\text{ even and }z_e(d)=\ell-1.
\end{array}
}
\tag{11}
\]

The numerator argument in (11) is exactly \(s^d\). The denominator argument is
\(p^{-\ell}s^d=q^{-1}s^{d-L}\). Put
\(\Theta=(q_0;q_0)_\infty^2\). Every listed zero is simple, with explicit slope

\[
\boxed{
\theta(s^d;q(h))=\frac d2\Theta h+O(h^2),
}
\tag{12}
\]

and

\[
\boxed{
\theta(q^{-1}s^{d-L};q(h))
=\frac{L-d}{2}\,q_0^{-1}\Theta h+O(h^2).
}
\tag{13}
\]

Here the numerator case has \(d\ge2\), and the denominator case has \(L-d\ge2\). Both slopes are nonzero. Equation (13) follows from
\(\theta(q^{-1}y;q)=-q^{-1}y\theta(y;q)\), with
\(y=s^{d-L}=(1-h)^{-(L-d)/2}\).

In particular, if \(A_E\) and \(B_E\) denote the sets of numerator and denominator positions in (11), then

\[
\operatorname{ord}_{h=0}W_{E,k}
=|A_E|-|B_E|.
\tag{14}
\]

After removing the listed zero factors, all remaining theta factors are normal units. The leading coefficient is therefore a nonzero unit times

\[
\Theta^{|A_E|-|B_E|}q_0^{|B_E|}
\frac{\prod_{(e,d)\in A_E}(d/2)}
{\prod_{(e,d)\in B_E}((L-d)/2)}.
\tag{15}
\]

This supplies exact slopes as well as the valuation; no vanishing denominator slope is hidden in the count.

## Run formula

List the \(\ell\) unselected edges cyclically. Let \(a_i\ge0\) be the number of selected edges between unselected edge \(i\) and unselected edge \(i+1\). Thus

\[
\sum_{i=1}^{\ell}a_i=K.
\tag{16}
\]

Take a selected endpoint at offset \(b\in\{1,\ldots,a_i\}\) in run \(i\). A backward interval ending there contains exactly one unselected edge precisely when it consists of \(b\) edges of run \(i\), that preceding unselected edge, and \(t\in\{0,\ldots,a_{i-1}\}\) edges of run \(i-1\). Its length is \(b+1+t\). Hence its numerator count is

\[
\mathsf N(a_i,a_{i-1})
=\sum_{b=1}^{a_i}\sum_{t=0}^{a_{i-1}}
\mathbf1_{b+t\ \mathrm{odd}}.
\tag{17}
\]

A denominator interval contains \(\ell-1\) unselected edges. Its complementary forward interval starts just after the selected endpoint and contains one unselected edge. Since \(L\) is even, the complement has even length exactly when the original interval does. Writing \(u=a_i-b\), its count is

\[
\mathsf D(a_i,a_{i+1})
=\sum_{u=0}^{a_i-1}\sum_{t=0}^{a_{i+1}}
\mathbf1_{u+t\ \mathrm{odd}}.
\tag{18}
\]

After cyclic reindexing, (14) is the sum of
\(\mathsf N(a_i,a_{i-1})-\mathsf D(a_{i-1},a_i)\).
The common rectangular part of these two counts cancels. Its boundary difference is

\[
\mathsf N(x,y)-\mathsf D(y,x)
=\left\lfloor\frac x2\right\rfloor
-\left\lfloor\frac y2\right\rfloor
+\mathbf1_{x\ \mathrm{odd},\ y\ \mathrm{even}}.
\tag{19}
\]

The floor terms telescope around the cycle. Therefore

\[
\boxed{
\operatorname{ord}_{h=0}W_{E,k}
=\nu(E)
:=\#\{i:a_i\text{ is odd and }a_{i-1}\text{ is even}\}
\ge0.
}
\tag{20}
\]

The right side counts cyclic even-to-odd transitions among run lengths. When both parities occur, it equals the number of cyclic clusters of odd run lengths. It includes zero-length runs as even runs. Without any long-cycle assumption, \(\nu(E)=0\) exactly when all run lengths have the same parity; the all-odd case is allowed.

Under the additional long-cycle assumption \(\ell>N/2\), one has \(K\le N-\ell<\ell\), so at least one run length is zero. Consequently, in this range,

\[
\boxed{
\nu(E)=0
\quad\Longleftrightarrow\quad
\text{every selected run has even length}.
}
\tag{21}
\]

If both parities occur, the valuation is the positive number of odd-run clusters. For \(K=2\) in the long-cycle range, this recovers valuation zero for adjacent selected edges, one for distance two, and two when both cyclic distances are at least three. Equation (20), rather than a rank-dependent bound, controls arbitrary growing \(K\).

The proof of (20) needs only even \(L\) and \(\ell\ge2\); neither \(K\) nor \(\ell\) needs to be even. In particular, even when \(K\ge\ell\), the range \(0\le z_e(d)\le\ell\) leaves exactly the zero lists (11), their slopes stay nonzero, and the same cyclic cancellation proves (20). Complementary interval parity in (18) uses only that \(L\) is even. The stricter long-cycle condition is used only for (21) and the final ambient rank discussion.

## Intrinsic current and complete full-rank family

There is no additional divisor merging into the intrinsic rank-\(L\) full-cycle divisor when \(u=p^2\). A general critical cycle has

\[
t^{\lambda-c}u^{B-c}p^{J+c}q^{k+c}=1,
\qquad \lambda+B+c\le L.
\]

At \(u=p^2\), \(q=p^{-K}t^{-L}\), and generic independent \(p,t\), its exponent equations are

\[
\lambda=(L+1)c+Lk,
\qquad 2B+J=(K+1)c+Kk.
\tag{22}
\]

The rank bound excludes \(c\ge1\). The only nonempty solution is
\(c=B=0\), \(k=1\), \(\lambda=L\), \(J=K\), the original cycle. This argument imposes no upper bound on \(K\) relative to \(\ell\). There are no spectator vertices for a shared-vertex enlargement in intrinsic rank \(L\). Thus specializing the completed formula (4) is legitimate there.

Every finite orbit insertion is holomorphic in \(h\) because all orbit coordinates and their inverses are nonzero Laurent monomials near the wall. Equations (20) and (22) therefore prove that the complete intrinsic rank-\(L\) source residue is holomorphic in \(h\), with the original finite filter and all finite marks retained. Cancellation among allocations can increase its vanishing order but cannot create a pole.

Now take \(L=N=2m\). For every \(K\in\{0,\ldots,N-2\}\), set \(\ell=N-K\ge2\). The corresponding actual full-rank family is
\[
D_K=1-p^Kqt^N,
\qquad z_K(h)=-p^{N-K}s^{-(N+1)},
\]
on the physical chart \(q=-sz\). Its complete residue \(R_K[F_N](h)\) is holomorphic, so its whole polar subtraction

\[
\mathcal Q_K(h,z)
=\frac{R_K[F_N](h)}{1-z/z_K(h)}
\tag{23}
\]

is holomorphic in \(h\), coefficientwise in the source. Therefore

\[
\boxed{
\operatorname{pr}_{<m}\bigl(h^m\mathcal Q_K\bigr)=0
\quad(0\le K\le N-2),
\qquad
\operatorname{pr}_{<m}\left(h^m\sum_{K=0}^{N-2}\mathcal Q_K\right)=0.
}
\tag{24}
\]

The complete abelian factor at \(u=p^2\) is
\[
\mathcal I_1^U
=\frac{(q;q)_\infty^2\theta(p;q)}
{\theta(t;q)\theta(pt;q)}.
\]
It is finite and nonzero at \(t=-p^{-1}\), \(q=p^\ell\), for \(\ell\ge2\). Its full source inverse is also a normal-holomorphic unit coefficientwise at the source origin. Complete \(SU(N)\) division consequently preserves (24).

This removes a linearly growing collection of complete physical source families from the required normal projection. It is an exact algebraic statement with the original finite filter and all finite marks retained. It asserts neither a uniform norm estimate for the normal-regular remainder nor removal of partial-cycle families. At \(K=N-1\), one has \(\ell=1\), for which the zero lists (11) acquire additional entries. At \(K=N\), one has \(\ell=0\) and \(q_0=1\). Both values are outside this argument.

## Binary-word contact count

The following is a separate finite combinatorial lemma for a proposed three-color contact. It counts the stated gamma-zero and extra scalar-chord lists; it does not establish that those lists exhaust a completed ambient residue, its gauge flags, or its incidence multiplicities.

Let \(A\ge4\), \(B\ge1\), and let \(W\) be a linear binary word with \(A+1\) letters \(t\) and \(B+1\) letters \(u\). Its length is \(n=A+B+2\ge7\). For \(a,b\ge0\), let \(N_{a,b}(W)\) count contiguous nonempty subword occurrences with exactly \(a\) letters \(t\) and \(b\) letters \(u\). Occurrences at different positions are counted separately, including when their words or count vectors agree.

For the stated three-color contact, consider the candidate zero count

\[
\mathsf Z(W)
=N_{1,1}+N_{A+1,B}+N_{A,B+1}+N_{A-1,B-1}
\]

and extra scalar-chord pole count

\[
\mathsf P(W)=N_{A-1,B}+N_{A,B-1}.
\]

Then

\[
\boxed{\mathsf Z(W)-\mathsf P(W)\ge2.}
\tag{25a}
\]

The claim includes \(B=1\), where some long subwords have no \(u\) letters. In particular it does not replace their occurrence count by the number of distinct count vectors.

For the proof, let \(\tau=N_{1,1}(W)\) be the number of adjacent color changes. The two subwords of length \(n-1\), obtained by deleting the first or the last letter, always contribute
\[
N_{A+1,B}+N_{A,B+1}=2.
\]
For \(0\le k\le d\), let \(E_k^{(d)}\) consist of the first \(k\) and last \(d-k\) letters of \(W\). These are the letters outside the subword obtained by deleting that prefix and suffix. Set
\[
P=\#\{0\le k\le3:E_k^{(3)}\text{ contains both colors}\},
\]
\[
Z=\#\{0\le k\le4:E_k^{(4)}\text{ has two letters of each color}\}.
\]
The complement counts give exactly
\[
\mathsf P(W)=P,\qquad N_{A-1,B-1}=Z,
\qquad \mathsf Z(W)-\mathsf P(W)=\tau+2+Z-P.
\tag{25b}
\]

Since \(P\le4\), every word with \(\tau\ge4\) satisfies (25a). It remains to consider one, two, or three changes.

If \(\tau=1\), the word is \(t^{A+1}u^{B+1}\) or its reverse. Counting the four and five possible cuts gives
\[
P=2+\mathbf1_{B=1},\qquad
Z=1+2\mathbf1_{B=1}.
\]
Thus the difference is \(2+\mathbf1_{B=1}\). The two additional balanced four-letter cuts at \(B=1\) are separate occurrences and must both be retained.

If \(\tau=2\), write \(W=X^aY^bX^c\), where \(X,Y\) are opposite colors, \(a,c\ge1\), and \(b\ge2\). Directly counting the prefix/suffix cuts gives
\[
P=(3-a)_++(3-c)_+,
\]
\[
Z=\mathbf1_{a\le2}+\mathbf1_{c\le2}
+\mathbf1_{a=c=1}
+\mathbf1_{b=2}\bigl(\mathbf1_{a=1}+\mathbf1_{c=1}\bigr).
\]
For example, the last term records the additional cuts after the entire middle run of length two has been removed. Since \(n\ge7\), the case \(b=2\) excludes \(a=c=1\). Consequently
\[
P-Z=
\begin{cases}
1,&b\ge3\text{ and }\min(a,c)=1,\\
0,&\text{otherwise}.
\end{cases}
\]
The difference in (25b) is therefore three or four.

If \(\tau=3\), the endpoints have opposite colors. When \(P\le3\), equation (25b) immediately gives the required lower bound. Suppose \(P=4\). Reverse the names of the colors if necessary so that the first letter is \(t\) and the last letter is \(u\). The first and last triples are both mixed. Let \(f(k)\) be the number of \(t\) letters in \(E_k^{(4)}\). Then
\[
f(1)=1+\#\{t\text{ in the last triple}\}\ge2,
\qquad
f(3)=\#\{t\text{ in the first triple}\}\le2.
\]
Increasing \(k\) by one replaces one removed suffix letter by one prefix letter, so \(|f(k+1)-f(k)|\le1\). At least one of \(f(1),f(2),f(3)\) therefore equals two. Hence \(Z\ge1\), and (25b) again gives a difference of at least two. This completes the proof.

The lower bound is sharp. For \(B\ge2\), the one-change word gives equality. At \(B=1\), the family \(W=t^2ut^{A-1}u\), \(A\ge4\), has \(\tau=3\), \(P=4\), \(Z=1\), and also gives equality. Thus the coincidence of a zero-count entry with a pure-color long subword at \(B=1\) does not weaken the bound.

Conditional on the proposed zero and chord lists being complete with their stated multiplicities, (25a) leaves at least two excess zeros before the closing simple circuit pole is included. That would remove that candidate pole. The lemma itself supplies only the finite word count; it does not assert removal of every ambient \(D_r\) family.

## Spectator boundary

For this section alone, specialize to \(\ell=N-2j>N/2\), \(K=2r\), and \(r<j\), and write \(D_r=1-p^{2r}qt^{\ell+2r}\). The ambient rank is \(N>L\). Equation (22) now has the bound \(\lambda+B+c\le N\), so extra cycles can merge with \(D_r\) under \(u=p^2\). Since \(L>N/2\), only \(k+c=1\) can occur. The two possible classes are

\[
\begin{array}{c|c|c}
(k,c)&\lambda&\text{remaining condition}\\ \hline
(1,0)&L&2B+J=K,\quad B\le N-L,\\
(0,1)&L+1&2B+J=K+1,\quad B\le N-L-2.
\end{array}
\tag{25}
\]

In the first row, \(B\ge1\) gives additional second-scalar cycles; the second row gives mixed third-scalar cycles. These are cycle types, not necessarily distinct divisors: when \(B=1\) in the second row, balance reduces its equation to the original generic divisor \(D_r\). More generally its balanced equation is \(t^Lu^{B-1}p^{J+1}q=1\). Some additional candidates can be removable by fermionic zeros, but that removal is not established by the intrinsic block count.

There are also \(N-L=2(j-r)\) spectator variables and their complete interactions with the cycle. Their current may have negative normal order even though the intrinsic cycle weight is regular. Equations (20) and (24) therefore do not identify the complete ambient \(D_r\) residue for \(r<j\), nor prove survival of a pole in any projected normal coefficient after all \(D_0,\ldots,D_j\) and mixed families coalesce. The exact run formula isolates the cycle's contribution. The complete full-rank family theorem above remains independent of this unresolved spectator problem.
