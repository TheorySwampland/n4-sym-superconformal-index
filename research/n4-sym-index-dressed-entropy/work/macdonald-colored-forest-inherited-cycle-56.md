# A colored forest with a genuine inherited-contour pole

Date: 2026-10-27. Batch 56, starting from cedfce7. A fixed pole on the remaining unit contour appears after two actual colored captures of four original even chains. The example is a growing family with chain lengths \((d,d,d,2)\), for every even \(d\ge4\). Its completed bath contains a genuine \(\theta(w;q)^{-1}\) factor. The inherited side of that pole is determined by the original generic root radii and cannot be recovered by resetting the remaining contour to the unit circle.

Both inherited sides admit an exact separator-plus-contact formula. Their difference is a nonzero complete residue of order \(h\); in the complete captured current it changes the simple normal pole. This is an obstruction to a fresh-contour recursion, not to a possible global contour construction that retains side data and complete contact tubes.

The [entry](../ENTRY.md) and current batch-55 result were read in full. The style-markdown skill is used. No numerical calculation, additional worker, old rerun, or independent review was used.

## Two actual colored captures

Use

\[
u=p^2,\qquad \tau=pt=-s,\qquad
s=(1-h)^{1/2},\qquad q=-sz,
\qquad d=2\ell\ge4,\quad N=3d+2.
\tag{1}
\]

The complete abelian factor is
\(c=(q;q)_\infty^2\theta(p;q)/[\theta(\tau/p;q)\theta(\tau;q)]\).

The four forward chains have anchors \(X_1,X_2,Y,Z\) and lengths \(d,d,d,2\). Put

\[
v_1=X_1/Y,\qquad v_2=X_2/Y,\qquad w=Y/Z.
\tag{2}
\]

After the four internal chain flags, their complete cross bath is

\[
\begin{aligned}
&B_{d,d}(v_1)B_{d,d}(v_2)B_{d,d}(v_1/v_2)\\
&\hspace{12mm}\times
B_{d,2}(v_1w)B_{d,2}(v_2w)B_{d,2}(w).
\end{aligned}
\tag{3}
\]

Take the ordinary completed contacts

\[
\boxed{v_1=\tau/p,\qquad v_2=\tau^2/p.}
\tag{4}
\]

They are inside poles in a defining chamber

\[
0<|\tau|<|p|^2<1,
\tag{5}
\]

with sufficiently small \(q\) and generic nearby root radii.

Let \(r_1^{d,d},r_2^{d,d}\) be the exact colored residues from batch 54. The first capture supplies \(r_1^{d,d}\). Since
\(B_{d,d}(v)=B_{d,d}(v^{-1})\),
the remaining interaction between the two long branches can be written \(B_{d,d}(pv_2/\tau)\). At the second capture it is \(B_{d,d}(\tau)\). Thus the complete internal scalar after (4) is

\[
\boxed{
\mathcal P_d
=G_d^3G_2\,
r_1^{d,d}r_2^{d,d}B_{d,d}(\tau).
}
\tag{6}
\]

Every factor is nonzero for generic defining parameters. In particular \(B_{d,d}(\tau)\) has no identically vanishing theta argument or pole: its zero-color arguments are odd nonzero powers of \(\tau\), and the other arguments contain generic \(p^{\pm1}\).

Equivalently, the second capture can be checked from the batch-55 interval table. For \(k=l=m=d\), \(a=1\), the reciprocal coordinate \(Y/X_2\) has the surviving exponent \(E_{-1}(2)=-1\). Its pole is \(Y/X_2=p\tau^{-2}\), exactly the second contact in (4). It is an inside capture in \(X_2/Y\), though outside in that reciprocal coordinate. This orientation explains why the inside-only attachment in batch 55 did not exhibit the present fixed pole.

## Completed spectator bath

The remaining bath, with the length-two spectator still present, is

\[
\boxed{
\mathcal L_d(w)
=B_{d,2}(w)B_{d,2}(\tau w/p)B_{d,2}(\tau^2w/p).
}
\tag{7}
\]

Combining all identical theta factors gives the exact quotient

\[
\boxed{
\begin{aligned}
\mathcal L_d(w)
={}&t^{-12d}
\frac{\theta(p\tau^{d-2}w)\theta(p\tau^{d-1}w)}
{\theta(p\tau^{-2}w)\theta(p\tau^{-1}w)}\\
&\times
\frac{\displaystyle\prod_{j=d-2}^{d+1}\theta(\tau^jw)}
{\displaystyle\prod_{j=-2}^{1}\theta(\tau^jw)}\\
&\times
\frac{\theta(\tau w/p)\theta(\tau^2w/p)}
{\theta(\tau^{d+1}w/p)\theta(\tau^{d+2}w/p)}\\
&\times
\frac{\theta(w/p^2)\theta(\tau w/p^2)^2\theta(\tau^2w/p^2)}
{\theta(\tau^dw/p^2)\theta(\tau^{d+1}w/p^2)^2
\theta(\tau^{d+2}w/p^2)}.
\end{aligned}
}
\tag{8}
\]

Here \(\theta(x)=\theta(x;q)\). The zero-height exponents are \(+1\) at
\(d-2,d-1,d,d+1\) and \(-1\) at \(-2,-1,0,1\). Since \(d\ge4\), these intervals are disjoint. In particular

\[
\boxed{\mathcal L_d(w)\text{ has a genuine simple pole at }w=1.}
\tag{9}
\]

All other factors in (8) are nonzero and finite there for generic \(p,\tau,q\). This pole remains after completing every zero/pole cancellation. The same quotient also displays a genuine double pole at \(w=p^2\tau^{-d-1}\); complete higher residues, rather than a list of uncanceled simple pair factors, are needed in general.

The fixed divisor has a direct original-center explanation. After (4), both original hyperplanes
\(X_1/Z=\tau/p\) and \(X_2/Z=\tau^2/p\)
become \(Y/Z=1\). The zero supplied by \(B_{d,2}(Y/Z)\) cancels only one of these two poles. A spanning forest therefore lies inside an exact dependent arrangement of four original pair hyperplanes. The remaining pole/zero factors cannot be discarded when forming its contact tube.

## The inherited side is actual data

Choose generic original anchor radii \(e^{\epsilon_1},e^{\epsilon_2},
e^{\epsilon_Y},e^{\epsilon_Z}\), all sufficiently close to one in the defining chamber. Before the colored captures, the pure-chain cross bath has no pole near the unit root torus, so either strict ordering \(\epsilon_Y>\epsilon_Z\) or \(\epsilon_Y<\epsilon_Z\) is a legitimate deformation of that original cycle.

Take the same two contacts (4), keeping the remaining root cycle inherited. After these residues, its relative radius is

\[
|w|=e^{\epsilon_Y-\epsilon_Z}.
\tag{10}
\]

Let \(\mathcal C_+\) and \(\mathcal C_-\) denote the two resulting germs, with this radius respectively just above and just below one. The remaining completed pole (9) prevents identifying them by returning both radii to one.

For a finite Laurent insertion \(F_d(w)\) obtained from the original labels after (4), the ordinary residue theorem gives

\[
\boxed{
\int_{\mathcal C_+}\mathcal L_d(w)F_d(w)\frac{dw}{2\pi i w}
-
\int_{\mathcal C_-}\mathcal L_d(w)F_d(w)\frac{dw}{2\pi i w}
=\operatorname{Res}_{w=1}
\mathcal L_d(w)F_d(w)\frac{dw}{w}.
}
\tag{11}
\]

Choose the nearby radii so that no other completed pole lies between them. Equation (11) is first an identity in the defining chamber; the complete currents and the residue then continue meromorphically in the physical parameters. The cycles on the left are transported germs, not fixed circles silently reused after wall continuation.

The full original current is independent of the harmless initial choice of generic root radii. Other flag contributions compensate the difference (11). An individual selected flag is not independently invariant under that choice. There is no basis for assigning it a fresh unit contour or an unproved half-residue prescription.

## Exact side-prescribed completion

The inside zero-nome poles of (8), apart from the fixed pole, are exactly

\[
\mathscr A_{\rm in}
=\{\tau,\tau^2,\tau/p,\tau^2/p\}
\tag{12}
\]

in (5). Every other zero-nome pole is strictly outside. Take \(q\) sufficiently small and choose a separator \(R\) between all positive nome translates and all zero-nome representatives. The usual logarithmically convex separator domain continues the following identity to the common coefficient contours:

\[
\boxed{
\begin{aligned}
\Psi_\sigma[F_d]
={}&\operatorname{CT}_{|w|=R}\mathcal L_d(w)F_d(w)\\
&+\sum_{\xi\in\mathscr A_{\rm in}}
\operatorname{Res}_{w=\xi}
\mathcal L_d(w)F_d(w)\frac{dw}{w}\\
&+\eta_\sigma\operatorname{Res}_{w=1}
\mathcal L_d(w)F_d(w)\frac{dw}{w},
\end{aligned}
\qquad
\eta_+=1,\quad\eta_-=0.
}
\tag{13}
\]

Thus a complete separator formula still exists, but its fixed-pole incidence is inherited data. The side indicator in (13) is
\(\mathbf1_{\epsilon_Y>\epsilon_Z}\).
All positive nome translates remain inside the base term, and every displayed crossing residue is complete.

## Nonzero normal jump

Let \(Q=(q;q)_\infty\), and define

\[
\mathscr R_d(h,p,z)
=\operatorname{Res}_{w=1}\mathcal L_d(w)\frac{dw}{w}
=-\frac1{Q^2}\left[\theta(w;q)\mathcal L_d(w)\right]_{w=1}.
\tag{14}
\]

It is not identically zero, by the completed quotient (8). Its normal order can also be read exactly. After removing \(\theta(w)\), the zero-height part at \(w=1\) is

\[
\frac{\prod_{j=d-2}^{d+1}\theta(\tau^j)}
{\theta(\tau^{-2})\theta(\tau^{-1})\theta(\tau)}.
\tag{15}
\]

Its even numerator zeros have first coefficients \(\ell-1,\ell\), while the even denominator zero has coefficient \(-1\):
\(\theta(\tau^{2r};q)=rh\,Q(0)^2+O(h^2)\).
The odd theta factors cancel in the wall limit. Every other height class in (8) is balanced at each parity and tends to one. Consequently

\[
\boxed{
\mathscr R_d(h,p,z)
=\ell(\ell-1)p^{12d}h+O(h^2).
}
\tag{16}
\]

This is a complete \(O(h)\) contact, consistent with the batch-55 moving-logarithmic-circle lemma. Its nonzero coefficient shows why that local order does not permit discarding its inherited incidence.

For a normal-holomorphic insertion, the right side of (11) is
\(\mathscr R_d F_d(1)\). Both side choices have the same wall scalar period, but their first normal coefficients differ.

The two first colored residues satisfy

\[
\frac{r_1^{d,d}}h,\frac{r_2^{d,d}}h
\longrightarrow(-1)^\ell\ell\,p^{2d^2},
\qquad
B_{d,d}(\tau)\longrightarrow p^{2d^2}.
\]

Together with
\([h^{-1}]G_d=(-1)^{\ell+1}p^{d^2}/\ell\) and
\([h^{-1}]G_2=p^4\), this gives

\[
h^2\mathcal P_d
\longrightarrow
\frac{(-1)^{\ell+1}}{\ell}p^{9d^2+4}.
\]

Therefore the complete selected unitary flag currents obey the exact simple-pole jump

\[
\boxed{
[h^{-1}]
\left(\mathcal J_+^U[F]-\mathcal J_-^U[F]\right)
=(-1)^{\ell+1}(\ell-1)p^{N^2}F_d(1;0,p,z),
\qquad N=3d+2.
}
\tag{17}
\]

The original incidence and \(1/N!\) are separate. For the special-unitary current, divide (17) by \(c(0,p,z)\), as follows from applying the full abelian quotient before extraction. At the smallest example \(d=4,N=14\), the unitary coefficient is \(-p^{196}F_d(1;0,p,z)\).

For the raw unmarked diffuse filter, every even block has zero first trace at the wall, so \(F_d(1;0,p,z)=1\). The jump is then nonzero even with that literal insertion. A history-transformed filter retains its own value in (17); it is not replaced by the raw value after the Ward operator.

## Bound for both prescribed continuations

The exact side-prescribed formula (13) also gives a completed coefficient bound for this actual family. Its bath (8) has bounded \(p\)-height, a fixed number of theta occurrences, slopes \(O(N)\), and exact balance at every wall height and parity. The batch-55 complete logarithmic-circle estimate therefore controls every contact in (13), including the fixed pole, with its carrier retained. The genuine double pole displayed in (8) is covered by the same complete-contact lemma whenever it is required in another continuation.

The internal scalar satisfies \(\mathcal P_d=O(h^{-2})\). Its regularization is bounded using the paired-chain estimates, the completed \(r_1/h,r_2/h\) bounds, and the regular paired quotient \(B_{d,d}(\tau)\). The latter has odd zero-height wall arguments, so no additional normal pole appears. At the separating circle, every contact, and the corresponding moving logarithmic circles, the original letters have radial spread \(O(1/M)\). Thus the full batch-53 Ward-filter estimate applies before taking each complete residue.

Consequently, with
\(M=N+\sqrt{P+D+1}\), \(|h|\le\eta/(NM)\), and the established common \(p,z\) contours, both actual prescribed continuations obey

\[
\boxed{
\sum_{j=0}^{J}\sum_{|b|\le P}\sum_{e=0}^{D}
\left|
[h^jp^bz^e]\,
h^2\mathcal J_\sigma^G[\mathcal O_{\mathfrak h}F_{\rm original}]
\right|
\le
\exp\!\left(C_A N^{3/2}+C_A N\log N\right),
\quad G=U,SU,\quad \sigma=\pm,
}
\tag{18}
\]

for \(P,D\le AN^3\), \(J\le AN\), and original filter and mark degrees at most \(AN^2\). The full source, original threshold, all normal derivatives, complete abelian quotient, and the inherited \(\eta_\sigma\) are retained. This corollary concerns the explicitly completed family (13); it does not remove the side choice or bound every colored forest.

For the original rank-\(N\) polar projection, \(m_N=N/2\), the same normal coordinate gives

\[
\operatorname{pr}_{<m_N}(h^{m_N}\mathcal J_\sigma^G)
=h^{m_N-2}\left(
[h^0](h^2\mathcal J_\sigma^G)
+h\,[h^1](h^2\mathcal J_\sigma^G)
\right).
\]

Both coefficients are covered by (18); the second retains the nonzero side-dependent contact (17). Their finite projection has the established coefficient bound on the original \(O(N^{-2})\) disk. The whole cubic-window germ only has the smaller \(O(N^{-5/2})\) normal disk used in (18).

## Reusable cycle prescription and limit

A colored-forest record must retain the original generic anchor radii, or equivalent side labels, through its captures. For a fixed pole \(x_C/x_D=1\) between surviving anchors, the relevant label is the inherited sign of their log-radius difference. If the anchor has been redefined by a fugacity monomial, that monomial must also remain in the radius comparison.

Whenever a subsequent fiber deformation crosses this divisor, the update is the full signed residue, as in (11). For a multiple pole, use its complete residue functional; do not split the constituent pair factors or reset the other anchor contours. In the example, this rule is exactly (13). Fixing an initial strict radius ordering supplies a deterministic prescription, but changing that ordering changes individual flag pieces and requires the compensating contact sum.

This supplies an actual zero-slope counterexample, a bound for its two completed continuations, and the missing local side datum for a recursive construction. The companion [balanced-forest tube theorem](macdonald-balanced-forest-contact-tube-56.md) keeps every original pair factor in its complete cycle blocks, so the dependent arrangement and higher pole above are compatible with that theorem. A uniformly controlled decomposition of the full physical current into those blocks remains separate. It must keep all side changes and every spectator period. The nonzero jump is not a lower bound for the full physical coefficient, whose other history contributions may cancel it.
