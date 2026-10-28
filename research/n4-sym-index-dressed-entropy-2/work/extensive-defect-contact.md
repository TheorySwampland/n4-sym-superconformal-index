# Extensive old defects removed by an additional contact move

Date: 2026-10-28. Eleventh analytic batch. Status: evaluated additional family inside the old extensive-defect current, with complete crossing endpoints and an exact new complement. The universal entropy equality remains unresolved. The full entry and tenth continuation were reread. No tests, numerical scans, or independent review were performed.

A legal further contact deformation removes a new family whose **old defect is exactly \(N\)**. Its newly fused defect can be as small as six through every integer rank, and an explicit macroscopic branch has new defect fraction tending to \(1/36\). The whole new family with new defect at most \(N/18\) has the same evaluated raw upper cap \(4/243\), with every original radial Gaussian mask retained.

This is not an enlargement of the previous numerical cutoff. The old family was entirely inside \(R>N/18\); new length-three/length-one and length-two/length-two contacts create an extensive number of quartets. Every other branch remains in one exact complementary current.

## Original setting

Use the complete current, source, and mask convention of [complete-quarter-contact.md](complete-quarter-contact.md):

\[
x=e^{-\delta+i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad f_m=x^m+(1-x^m)h_m.
\tag{1}
\]

Take \(\delta=\delta_N=1/\log(N+e)\), with the finite contour identities used once \(\delta\le1/100\). The source words are

\[
w_L(z)=\prod_{j=0}^{L-1}w(x^jz),
\tag{2}
\]

with \(w\) the original Gaussian one-body source. The mask \(\chi\) is any bounded measurable function of the original Gaussian radii, \(|\chi|\le1\). It may depend on rank and external fugacities.

Write \(\mathcal F_N(\boldsymbol L,\boldsymbol h;\chi)\) for the exact mixed Cauchy current of equation (5) in [quarter-contact-defect.md](quarter-contact-defect.md). Its global normalization remains

\[
\frac{(1-x)e^{-G}x^{-E_N}}{N!},
\qquad E_N=N(N-1)/2.
\tag{3}
\]

No new singlet subtraction is assigned to fused strings.

For matching multiplicities, retain

\[
C(P,Q,j)=\binom Pj\binom Qj j!.
\tag{4}
\]

A forward wall has coefficient \((-1)^jC(P,Q,j)\), with the same grouped boundary-value convention as the old hierarchy.

## One old history with defect \(N\)

Set

\[
a=\lceil N/2\rceil,\quad b=\lfloor N/2\rfloor,\quad
k=\lfloor a/3\rfloor,
\]
\[
d_0=a-3k\in\{0,1,2\},\qquad
d_1=b-3k\in\{-1,0,1,2\},\qquad S=k+d_1.
\tag{5}
\]

Select the old history

\[
(m,j_1,j_2,j_3)=(2k,k,0,0).
\tag{6}
\]

It is allowed through every rank. Its center content is

| Length and height | Multiplicity |
| --- | --- |
| \(1,0\) | \(d_0\) |
| \(1,3/2\) | \(S\) |
| \(2,0\) | \(k\) |
| \(3,0\) | \(k\) |

There are no quartets. Thus its old defect is \(R_{\mathrm{old}}=N\), and its exact coefficient in the old hierarchy is

\[
\boxed{
c_* =(-1)^k C(a,b,2k)\,C(a-2k,k,k).
}
\tag{7}
\]

Let \(\mathcal C_N^*[\chi]\) denote this coefficient times its assigned current. It is an actual summand of the old extensive-defect current, with all its source interactions retained.

## Move the inner singletons

Move all \(S\) singleton centers from height \(3/2\) to height \(13/4\).

There are exactly two forward walls:

| Moving height | Stationary row | New string |
| --- | --- | --- |
| \(2\) | Pair at height \(0\) | Triple at height \(0\) |
| \(3\) | Triple at height \(0\) | Quartet at height \(0\) |

Let their matching counts be \(\alpha,\beta\). The complete ranges are

\[
0\le\alpha\le\min(k,S),\qquad
0\le\beta\le\min(k+\alpha,S-\alpha).
\tag{8}
\]

The triples created at the first wall are included among the \(k+\alpha\) eligible rows at the second wall. Their omission would lose a genuinely extensive part of the current.

The matching factor is

\[
(-1)^{\alpha+\beta}
C(k,S,\alpha)\,C(k+\alpha,S-\alpha,\beta).
\tag{9}
\]

After this move the current has

\[
P=k-\alpha\quad\text{pairs at height }0,
\]
\[
k+\alpha-\beta\quad\text{triples at height }0,
\qquad
\beta\quad\text{quartets at height }0,
\]
\[
s=S-\alpha-\beta\quad\text{singletons at height }13/4,
\qquad
d_0\quad\text{singletons at height }0.
\tag{10}
\]

There is no reverse wall in this first move: all stationary columns have height zero. The new quartets have their next inward pole at height four, beyond the endpoint \(13/4\).

## Pair move and the reverse wall

Split the remaining \(P\) pair centers into

\[
U=\lceil P/2\rceil,\qquad V=\lfloor P/2\rfloor.
\tag{11}
\]

Keep \(U\) stationary and move \(V\) from height zero to height \(9/4\). The split is a chosen split of identical centers and introduces no extra multiplicity.

This move has three walls, in the following order:

| Moving height | Wall type | Other center | Result |
| --- | --- | --- | --- |
| \(1\) | Forward | Singleton at height \(0\) | Triple at height \(0\) |
| \(5/4\) | Reverse | Singleton at height \(13/4\) | Triple at height \(5/4\) |
| \(2\) | Forward | Pair at height \(0\) | Quartet at height \(0\) |

Call the matching counts \(\gamma,c,d\). Their ranges are

\[
0\le\gamma\le\min(d_0,V),\qquad
0\le c\le\min(s,V-\gamma),
\]
\[
0\le d\le\min(U,V-\gamma-c).
\tag{12}
\]

The reverse wall must be retained. There the moving row has length two, the stationary column has height \(13/4\), and the contact equation is

\[
z_{\mathrm{single}}=x^2z_{\mathrm{pair}}.
\tag{13}
\]

The new triple root is \(x^{-2}z_{\mathrm{single}}\), so its height is \(5/4\). Its entire source is

\[
w_2(z_{\mathrm{pair}})
w_1(x^2z_{\mathrm{pair}})
=w_3(z_{\mathrm{pair}}).
\]

The logarithmic residue in the moving variable is \(-1\). The determinant contraction also contributes \(-1\). Consequently a reverse \(c\)-matching has **positive** coefficient \(C(s,V-\gamma,c)\). Equivalently, the crossing Cauchy block goes from its exterior boundary value to its interior value, so its delta jump has the opposite sign from a forward wall. No power of \(x\) arises when the retained stationary coordinate is changed to the new root; logarithmic measure is invariant under the constant rescaling.

The complete factor from this pair move is therefore

\[
(-1)^{\gamma+d}
C(d_0,V,\gamma)\,
C(s,V-\gamma,c)\,
C(U,V-\gamma-c,d).
\tag{14}
\]

A new triple at height \(5/4\) has its next inward pole at \(17/4\), beyond the endpoint \(9/4\). New triples at height zero have their next pole at three; new quartets have theirs at four. There are no other forward walls.

The only possible reverse wall comes from the singletons at height \(13/4\), already listed in (13). Other stationary columns have height zero, or the newly created height \(5/4\), and cannot satisfy \(h_{\mathrm{column}}=H+2\) during the remaining motion. Ratios inside the moving block stay fixed. This exhausts every scalar crossing in the second move.

## Complete new branch formula

Let \(\nu=(\alpha,\beta,\gamma,c,d)\) satisfy (8) and (12). Its final center content is

| Length and height | Multiplicity |
| --- | --- |
| \(1,0\) | \(d_0-\gamma\) |
| \(1,13/4\) | \(s-c\) |
| \(2,0\) | \(U-d\) |
| \(2,9/4\) | \(V-\gamma-c-d\) |
| \(3,0\) | \(k+\alpha-\beta+\gamma\) |
| \(3,5/4\) | \(c\) |
| \(4,0\) | \(\beta+d\) |

The total color length is still \(N\). Denote the current with this table by \(\mathcal F_{\nu,N}^{\mathrm{new}}[\chi]\), with the original normalization (3).

Its complete additional matching coefficient is

\[
\boxed{
\begin{aligned}
b_\nu={}&(-1)^{\alpha+\beta+\gamma+d}
C(k,S,\alpha)\,
C(k+\alpha,S-\alpha,\beta)\\
&\times C(d_0,V,\gamma)\,
C(s,V-\gamma,c)\,
C(U,V-\gamma-c,d).
\end{aligned}
}
\tag{15}
\]

The exact replacement of the selected old current is

\[
\boxed{
\mathcal C_N^*[\chi]
=\sum_\nu c_*b_\nu
\mathcal F_{\nu,N}^{\mathrm{new}}[\chi].
}
\tag{16}
\]

Every zero-matching branch and every partial matching is present. The new defect is

\[
\boxed{R_{\nu}^{\mathrm{new}}
=N-4(\beta+d).}
\tag{17}
\]

The grouped identity is proved at fixed Gaussian fields by the same determinant jump algebra as the old hierarchy, now with the reverse orientation (13) made explicit. The unmatched moving contours use their post-wall boundary values. Contracted roots keep the stationary circle, or its exact rescaling in (13), and are not moved through any unlisted wall.

## Clearance and complete source

The final column heights are

\[
0,\quad5/4,\quad9/4,\quad13/4.
\]

The possible row endpoints \(L+h\) are

\[
1,\quad2,\quad3,\quad4,\quad17/4.
\]

Therefore every scalar denominator has

\[
|L_a+h_a-h_b|\ge1/4.
\tag{18}
\]

The entire determinant obeys the same Hadamard bound

\[
|\det K|\le(8\sqrt N/\delta)^N
\tag{19}
\]

as before, including entries on their exterior side. No interior positive-kernel assumption is made for these mixed rows.

Throughout both moves, every actual source particle has a logarithmic height in \([0,13/4]\). For \(\delta\le1/100\), the complete physical Gaussian source is normally convergent on this band. No regular-source pole is crossed. The scalar walls have all been listed above.

All quartet roots remain at height zero. For \(4\nmid m\), their four phases cancel with the same \(O(m\delta)\) bound as in the previous source theorem. The nonquartet particles are counted by (17). Thus, with the conservative old exponent \(a=23/4\),

\[
|P_m^+|\le R_\nu^{\mathrm{new}}+\frac{15}{8}Nm\delta,
\]
\[
|P_m^-|\le e^{am\delta}
\left(R_\nu^{\mathrm{new}}+\frac{15}{8}Nm\delta\right).
\tag{20}
\]

For \(4\mid m\), retain the complete factor
\(|1-x^m|\le5m\delta/4\), together with the full \(N\)-particle moment bound. These are precisely the sufficient inequalities used in [quarter-contact-source.md](quarter-contact-source.md). Its proof, including integration of the original Gaussian angles before any source modulus, therefore gives on the new contours

\[
\left|
\mathbb E\left[\chi\prod_aw_{L_a}(z_a)\right]
\right|
\le
\exp\left[
\frac{16}{3}(R_\nu^{\mathrm{new}})^2
+60\delta N^2
\right].
\tag{21}
\]

Every original Gaussian mode, radial mask, source interaction, and \(SU(N)\) term remains. The old height table itself is not assumed: the new ranges and the sufficient moment bounds have been checked explicitly.

There are at most \((N+1)^5\) new grouped branches. The two factors in \(c_*\) and five factors in \(b_\nu\) give the conservative coefficient-variation bound

\[
\sum_\nu|c_*b_\nu|
\le(N+1)^5N^{14N}.
\tag{22}
\]

No new radial normalization factor is introduced. Equations (19), (21), (22), and the old scalar prefactor therefore prove

\[
\boxed{
R_\nu^{\mathrm{new}}\le\rho N+o(N)
\quad\Longrightarrow\quad
\text{raw upper pressure of the complete selected sum}
\le\frac{16}{3}\rho^2.
}
\tag{23}
\]

The bound is uniform on both quarter-root arcs, every transverse phase at \(t\le1/4\), and every original bounded radial mask. Replacing \(i\) by \(-i\) preserves the four-phase cancellation directly.

## An extensive family through every rank

The new family is not confined to a negligible old defect sector.

First choose

\[
\alpha=0,\quad
\beta=\min(k,S),\quad
\gamma=c=0,\quad
d=\lfloor k/2\rfloor.
\tag{24}
\]

This branch is allowed through every rank. If \(d_1\ge0\), its new defect is

\[
R_{\mathrm{new}}=d_0+d_1+2(k\bmod2)\le6.
\]

If \(d_1=-1\), then \(d_0=0\) and

\[
R_{\mathrm{new}}=3+2(k\bmod2)\le5.
\tag{25}
\]

The old defect was \(N\) in every case. At \(N=12K\), (24) produces exactly \(3K\) quartets. Its coefficient is nonzero, and its full-source current is the genuine interior quartet period already evaluated in [signed-joint-contact.md](signed-joint-contact.md), multiplied by its new explicit combinatorial coefficient. No nonvanishing assertion for a sum of different branches is needed for the upper bound.

There is also a macroscopic-defect branch through all sufficiently large integer ranks. Take

\[
\alpha=\lfloor k/36\rfloor,\quad
\beta=S-\alpha,\quad
\gamma=c=0,\quad
d=\lfloor(k-\alpha)/2\rfloor.
\tag{26}
\]

It is eventually allowed because \(d_1\le2\alpha\). Its exact defect is

\[
R_{\mathrm{new}}
=6\alpha+d_0-3d_1
+2((k-\alpha)\bmod2),
\]

so

\[
\boxed{
R_{\mathrm{old}}/N=1,\qquad
R_{\mathrm{new}}/N\longrightarrow1/36.
}
\tag{27}
\]

Thus the selected near-quartet family includes genuinely extensive matching and defect counts. It is not merely a finite-rank endpoint or a different numerical version of the old \(R\le N/18\) cutoff.

## Exact replacement inside the old complement

Let \(\mathcal D_N^{\mathrm{old}}[\chi]\) be the old \(R>N/18\) current from [complete-quarter-contact.md](complete-quarter-contact.md). The selected current \(\mathcal C_N^*\) is one of its actual terms, since its old defect is \(N\).

Split the complete new sum (16) by its new defect:

\[
\mathcal U_N^{\le}[\chi]
=\sum_{R_\nu^{\mathrm{new}}\le N/18}
c_*b_\nu\mathcal F_{\nu,N}^{\mathrm{new}}[\chi],
\]
\[
\mathcal U_N^{>}[\chi]
=\sum_{R_\nu^{\mathrm{new}}>N/18}
c_*b_\nu\mathcal F_{\nu,N}^{\mathrm{new}}[\chi].
\tag{28}
\]

Define one exact retained current

\[
\boxed{
\mathcal D_N^{\mathrm{new}}
=\mathcal D_N^{\mathrm{old}}
-\mathcal C_N^*
+\mathcal U_N^{>}.
}
\tag{29}
\]

Then

\[
\mathcal D_N^{\mathrm{old}}
=\mathcal U_N^{\le}+\mathcal D_N^{\mathrm{new}}.
\tag{30}
\]

Every unselected old history and every high-defect new branch remains in (29). No contact endpoint or separated bulk is omitted.

Equation (23) gives

\[
\boxed{\text{raw upper pressure of }\mathcal U_N^\le
\le4/243.}
\tag{31}
\]

Combining the old near-quartet error with this new error keeps the cap \(4/243\), since the logarithmic rate of their finite sum is bounded by the maximum, not the sum, of the two rates. It therefore fits within the previously assembled allowance \(12/625\).

## Original coefficient consequence and remaining current

At the small target
\(\alpha_\star=(1,544/3375,544/3375,0)\),
the same original four-variable Cauchy estimate gives the additional selected family's local error gap

\[
S_\star-
\left(\frac{1088}{3375}\log4+\frac4{243}\right)
>\frac{2561}{243000}.
\tag{32}
\]

The full-lattice Gaussian transfer adds
\(3\log^24/(4\kappa)\), while the scalar regulator term tends to zero. The complete four-charge Gaussian gap is greater than \(1/250\) for \(\kappa\ge256\), exactly as for the previous cap. Every charge tail is retained.

The original radial mask \(\chi\) remains unchanged in (16), (28), and (29). The hard original gauge-moment mask is not inserted into this deformation. Its previously bounded original-cycle contribution must remain a separate error.

The new result evaluates an additional family originating at the maximal old defect \(R=N\), through every integer rank. It preserves a complete signed complement and the existing below-gravity error allowance. The retained current (29), including its other extensive-defect histories, still has no pressure bound below the gravitational comparison. No full-index equality region or counterexample is claimed.
