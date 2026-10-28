# Rational scalar phases and the completed physical pressure

Date: 2026-10-28. Sixth analytic batch. Status: complete exact-root bounds and physical representation tests; the required full-transverse quarter-root arc pressure remains open. The entry was reread in full. No shared report or source record was edited, and no numerical scan or independent review was performed.

## Outcome

No uniform signed pressure bound below the gravitational tolerance has been established on a quarter-root arc at \(t=2/9\), nor on a complete rational-phase cover. The completed results distinguish four facts that cannot be substituted for one another:

* The full scalar-normalized physical index has exact rank reduction at every rational root. Its value has subquadratic pressure uniformly for root denominator \(d=o(N)\).
* The actual regulated rank multipliers can be small by only a subquadratic exponent. Their small eigenvalues do not bound the completed nonnormal product trace; an explicit physical degree-two calculation already violates naive spectral multiplication.
* A complete original-index estimate on the fixed transverse tube \(|\arg u+\arg v|\le1/50\) has pressure below \(21/10000\), with every scalar and angular phase unrestricted. This rigorous partial domain comes from [the signed resummation note](macdonald-product-resummation.md), but its transverse complement has not been controlled.
* The stronger scalar regulator is admissible for the full phase supremum. It removes the previously large stable and wrapping-transport costs, but it does not transfer one fixed-root value or one patch estimate to the original physical circle.

The actual-nome trace still requires a completed signed estimate on the remaining physical phases. Neither a counterexample to the entropy proposition nor a signed deconfinement obstruction at these small radii is claimed.

## Concrete pressure tolerance

The [sharp gravitational optimization](scalar-pressure-tolerance.md) supplies a stronger fixed-charge target than the previous batch. At \(t=2/9\), an actual full-phase upper pressure below

\[
\frac{191}{62500}=0.003056
\tag{1}
\]

would refute the proposed equality at

\[
\alpha_\dagger=
\left(1,\frac{1035}{21296},\frac{1035}{21296},0\right),
\qquad
\widehat s_{\rm dress}(\alpha_\dagger)
=\frac{\pi\sqrt{2115}}{968}.
\tag{2}
\]

At \(t=1/4\), the target \((1,544/3375,544/3375,0)\) has a certified pressure tolerance \(27/1000\). These are positive tolerances; a zero-pressure theorem is not necessary.

A negative solution would also follow from such a full-phase upper bound along one infinite rank subsequence. Indeed, the original all-rank lower limit is at most the upper limit along that subsequence, and Cauchy extraction has only the stated transverse chemical cost. Divisibility restrictions on rank are therefore allowed in a prospective proof. The scalar phase cover must still be complete at each selected rank.

## Actual angular-nome reference

Use \(x,u,v,p\), impose \(q=xuv/p\), and choose the actual complex \(p\) as the Macdonald derivative parameter. The [exact reference](scalar-uniform-projection.md) is

\[
f_m=b_m+a_mH_m,
\qquad b_m=\frac{x^m-p^m}{1-p^m},
\qquad a_m=\frac{1-x^m}{1-p^m},
\]
\[
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{3}
\]

At \(|u|=|v|=|p|=2/9\), \(|x|<1\), it gives the all-phase bound

\[
|H_m|\le(58/63)^m.
\tag{4}
\]

The complete physical index is a scalar normalization times
\(\operatorname{Tr}^{\rm comp}(C_N(p,x)T_H)\). Every rank multiplier obeys \(|d_{N,\lambda}|\le K_t^N\), and the reference and SU factors have subquadratic logarithmic cost. The trace is completed by the original matrix integral; no absolute convergence of the individual Macdonald shape sum at its physical activities is assumed.

The scalar phase is the second Macdonald parameter. Root-period formulas therefore concern that parameter, while the derivative parameter retains the actual phase of \(p\). Replacing it by \(|p|\), or treating the two diagonalizations as a common orthonormal basis, would change the missing problem.

## Exact root value at every denominator

Let

\[
P_N(x)=D_N(x)I_N(x),\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\]

For every primitive \(d\)-th root \(\zeta\), write \(N=dL+s\), \(0\le s<d\). The completed Hall–Littlewood root identity gives

\[
\boxed{P_N(\zeta,u,v,p)=P_s(\zeta,u,v,p).}
\tag{5}
\]

The algebraic endpoint conventions are

\[
P_0=e^{-G_{\rm phys}},\qquad P_1=1,
\qquad G_{\rm phys}=\sum_{m\ge1}\frac{g_m}{m}.
\tag{6}
\]

In particular, rank divisible by \(d\) collapses the appropriate rank trace to its vacuum, but the full normalized SU function still retains the regular singlet in (6). It is not silently replaced by one.

The full proof and normalization are in [rational-block-control.md](rational-block-control.md). The identity is first finite at each transverse degree; the entire completed-current Wiener norm then permits the full physical transverse sum to be taken at \(|x|=1\). Thus (5) is a statement about the complete signed normalized index, not merely a fixed-degree formal limit.

With

\[
G(t)=\sum_{m\ge1}\frac{4t^m+2t^{2m}}{m(1-t^m)^2},
\]

the current norm gives, for \(s\ge1\),

\[
|P_s(\zeta)|\le
2^{s-1}s!\exp[(2s^2+2)G(t)].
\tag{7}
\]

For \(s=0\), the singlet is bounded by \(e^{2G(t)}\). The estimates are uniform over the full transverse torus. Hence

\[
\boxed{
\log(1+|P_N(\zeta)|)
\le O_t(d^2+d\log(d+1)),}
\tag{8}
\]

with the sharper residual rank \(s\) available in (7). No hypothesis \(d=O(\log N)\) is required for the exact value or bound. Every family with \(d=o(N)\) consequently has subquadratic normalized center values. If \(d>N\), (5) is simply the rank-\(N\) identity and supplies no reduction.

Taking \(N_k\) divisible by every integer through \(k\) makes all those center values the same complete rank-zero singlet. This is valid, but it is not an estimate on the intervening scalar phases or their regulated root neighborhoods.

## The missing jet scale

The physical contour is \(x=r_N\zeta e^{i\delta}\), not \(x=\zeta\). The full normalized function is analytic on \(|x|\le e^{c/N}\), with growth \(\exp[A_tN^2+O(N\log N)]\), as established in [scalar-uniformity-cover.md](scalar-uniformity-cover.md). Cauchy's derivative estimate from that disk gives only

\[
|P_N(x)-P_N(\zeta)|
\le O_t(N|x-\zeta|)
\exp[A_tN^2+O(N\log N)]
\tag{9}
\]

on a sufficiently small root neighborhood. At distance \(O(N^{-2})\), the polynomial prefactor in (9) does not remove the quadratic exponential. Exact small values therefore do not supply the requested arc theorem.

The root-period multiplier calculation in the companion notes is quantitative but has the same limitation. The first column in the Macdonald rank product contributes one vanishing factor per complete period of rows. On a quarter-root arc of width \(O(N^{-2})\), the resulting upper suppression is of the form

\[
K_t^{\ell(\lambda)}
\left(\frac{C_{\tau}}N\right)^{{\lceil(\ell(\lambda)-s)_+/4\rceil}}.
\tag{10}
\]

Actual column and rectangular rank multipliers realize only a subquadratic logarithmic suppression of order \(-(N/d)\log(N/d)\), with the corresponding regulator factors retained. In particular, the degree-\(N^2\) rectangle \((N^N)\) has the same root-zero count as the degree-\(N\) column. That scale cannot, by itself, dominate an unevaluated \(e^{cN^2}\) completed source trace. This is a failure of the proposed eigenvalue-only inference, not evidence that the original signed trace has positive pressure.

There is also an exact all-order statement: the normal root jet of order \(k\) in the Hall–Littlewood assembly uses only lengths \(\ell\le s+dk\). Thus macroscopic length first enters at order \(\Theta(N/d)\), while total symmetric-function degree can already be quadratic there. The companion proves nonzero leading jets of the actual rectangular rank multipliers at that order. It does not identify a full moving-basis shape-trace jet with the product of its limiting source and rank jets; source and basis derivatives remain in the complete assembly.

A sufficient root theorem would need to control the full normal packet and the source completion jointly, uniformly in the rational denominator and in the required arc width. Finite root values and any fixed number of derivatives do not meet that requirement. The previous [phase uniformizer](scalar-uniformity-cover.md) then specifies how such genuine patch estimates could be assembled, but it does not produce the missing derivatives.

## A physical spectral-product failure

The [quarter-root calculation](quarter-root-pressure.md) gives a concrete failure of naive spectral multiplication in the actual physical model. Take

\[
t=2/9,
\quad \omega=\frac{2-i\sqrt5}{3},
\quad x=i,\quad u=v=t,\quad q=t\omega,
\quad p=it/\omega.
\tag{11}
\]

All transverse moduli equal \(t\), and \(pq=xuv\). In symmetric-function degree two, along \(N\equiv1\pmod4\), the root rank operator has eigenvalues \(d,0\), where

\[
d=\frac{(1-i)(1-ip)}{(1-p)(1-p^2)}.
\]

The exact physical source eigenvalues and complete degree-two trace satisfy

\[
|H_1|^4-|H_2|^2
=\frac{1041152}{887023143}>0,
\]
\[
|\mathcal T_2|^2-|d|^2|H_1|^4
=\frac{18816(-999626+870801\sqrt5)}{3432501734945}>0.
\tag{12}
\]

Thus the trace is larger than the product of the two separate spectral radii in this actual physical degree block. The strict inequality persists at the original regulator for sufficiently large ranks in that residue class. It is not a generic nonnormal-matrix counterexample substituted for the index.

This observation must not be promoted to a signed-pressure obstruction. The point (11) has \(u=v=t\), so it belongs to the central conjugate-electric family of the completed tube estimate below, where the full index has zero upper pressure. Nonnormal finite-degree amplification and complete confinement can therefore coexist. The calculation invalidates only the unproved termwise spectral replacement, and does not rule out a coarser subquadratic completed-trace estimate or a different rank subsequence.

## Root jets do not bound individual endpoint mass

The suggested connection between normal root jets and departures from complete root strings would require a new signed grouping. It is false term by term for the existing scalar-string partitions.

At transverse source degree zero, the complete normalized index is \(P_N=1\). The all-singleton exterior current, however, is

\[
\boxed{\mathscr J_{N,(1^N)}^{[H=0]}(x)=x^{-E_N},
\qquad E_N=N(N-1)/2.}
\tag{13}
\]

For a direct proof, on \(|x|>1\) the pure scalar U integral is

\[
(-1)^N x^{-N^2}(x^{-1};x^{-1})_N^{-1}.
\]

Using
\((x^{-1};x^{-1})_N=(-1)^Nx^{-N(N+1)/2}(x;x)_N\), restoring the scalar SU factor \(1-x\), and multiplying by \(D_N\) gives (13).

This partition has endpoint mass \(\mathfrak c((1^N))=N^2\), and (13) is nonzero at every scalar root, already at normal jet order zero. The other complete currents cancel it to produce the full scalar result. Consequently root-jet order cannot be identified with a bound on the endpoint mass of the individual terms in the existing crossing formula. A grouping that first performs those cancellations could still have a useful defect filtration; no such quantitative grouping is proved here.

## Admissible stronger regulator

The [complete regulator transfer](giant-small-source-pressure.md) permits

\[
\rho_N=e^{-\tau_N/N^2},
\qquad \tau_N\to\infty,\qquad \tau_N=o(N),
\tag{14}
\]

without changing either limiting full signed torus-sup pressure. For the normalized radial maximum \(F_N\), the exact comparison is

\[
0\le F_N(e^{-\tau/N^2})-F_N(\rho_N)
\le N^2 A_N\frac{\tau_N-\tau}{cN+\tau_N}=o(N^2).
\tag{15}
\]

Both directions of the scalar normalization cost remain \(O(N\log N)\). The complete infinite wrapping/rank transform, stable index, and stable boundary correction have subquadratic variation at this regulator. No infinite tail or physical source was discarded to obtain that conclusion.

Examples are \(\tau_N=N^a\), \(0<a<1\), or \(N/\log N\). These choices may be useful for a whole rational-plus-generic cover. They do not make each individual phase patch invariant under a radius move. In particular, (15) cannot transfer the exact boundary values (5) to a regulated quarter-root arc. Moving inward also does not strengthen the vanishing root multiplier in (10); its small parameter becomes \(\tau_N/N\), which is larger.

## Actual signed partial domain

The [complete resummation estimate](macdonald-product-resummation.md) now controls

\[
|\arg u+\arg v|_{\mathbb T}\le1/50,
\qquad |u|=|v|=|p|=2/9,
\tag{16}
\]

with the scalar phase and every other phase unrestricted. It proves

\[
\limsup_N N^{-2}\log\left(1+\sup_{(16)}|I_N|\right)
<\frac{21}{10000}<\frac{191}{62500},
\tag{17}
\]

through all integer ranks and also under (14). At the central family \(v=\overline u\), the complete real mode energy is nonpositive at every scalar phase; the independent phase deviation gives a quadratic error with its full Haar and SU costs retained.

This is an actual signed original-index estimate, including the quarter-root phase. The tube also contains the phases maximizing the first actual-nome residual activity, so it confirms that maximal \(|H_1|\) does not mean deconfinement. Its transverse complement has fixed positive measure. Therefore (17) does not satisfy the full-transverse hypothesis of the scalar phase-completion theorem and cannot establish the conditional counterexample (1)–(2).

## Anisotropic activity option

At spin-difference charge zero, the angular Cauchy radius has no leading charge cost. A legal alternative is

\[
|u|=|v|=1/4,
\qquad |p|=4/5,
\qquad |q|=5r_N/64.
\tag{18}
\]

The exact residual in (3) then obeys

\[
|H_m|
\le\frac{2(1/4)^m+(1/16)^m+(5/64)^m}{1-(5/64)^m}
\le(41/59)^m.
\tag{19}
\]

The last inequality is the power-sum inequality for the positive geometric alphabet in the displayed majorant. The rank multipliers still have only \(K_{4/5}^N\) spectral cost. This is a stronger contraction of that particular residual source, but no bound for the completed product trace follows from it.

The [exact angular-radius comparison](angular-radius-convexity.md) prevents misinterpreting (19). For the complete signed torus supremum \(\mathcal M_N(r,a,b,c)\), logarithmic convexity and \(p\leftrightarrow q\) symmetry give

\[
\mathcal M_N(r,a,b,\sqrt{rab})
\le\mathcal M_N(r,a,b,c).
\]

In particular,

\[
\mathcal M_N(r_N,1/4,1/4,1/4)
\le\mathcal M_N(r_N,1/4,1/4,4/5).
\tag{20}
\]

The exact balanced radius and the first torus in (20) have the same upper and lower limiting pressures. Thus the improved residual activity comes with an actual supremum that is at least as large; it is not a pressure improvement by itself. Nevertheless, a completed bound below \(27/1000\) on the anisotropic torus would still give the same strict zero-spin-difference coefficient counterexample.

## Remaining signed obligation

The rational center theorem is uniform in all transverse phases and every denominator, and the exact counterexamples above identify two unjustified shortcuts. Neither closes the actual normal packets. What remains is a bound on the full physical product trace on regulated quarter-root neighborhoods and the general rational catalog, with constants sufficient for a complete scalar cover or for an exceptional set of length \(o(1/N)\).

A single rank subsequence may be used, and a stronger regulator may be used for the completed phase supremum. Neither permission removes the need to control the entire scalar circle at each chosen rank. The present batch closes with that obligation explicit; it does not close the research goal.
