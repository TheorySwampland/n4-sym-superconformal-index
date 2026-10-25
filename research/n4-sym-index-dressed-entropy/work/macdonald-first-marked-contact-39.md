# Antipodal contact classification for one marked insertion

Date: 2026-10-25. Batch 39, starting from baseline \(\texttt{87fecb8}\). For the complete first-marked spectral current at depth one and even rank \(N=2m\), a mixed \(Q/Q(p\,\cdot\,)\) contact can affect the highest antipodal coefficient only at one of the six centers
\[
-p^{-1},\ -1,\ -p,\ p^{-1},\ 1,\ p.
\]
This is a classification of potential leading contacts, not a prescription to take their absolute values separately. A contact can require up to \(m-1\) subleading normal orders of the remaining row product.

A concrete rank-four partition has a genuine excess pole even after its entire one-box sum is performed. Thus the complete thermal partition sum, or an identity that performs that sum implicitly, is necessary. The companion thermal Ward argument supplies the successful assembly; the present note records the local classification and the obstruction to a termwise leading-row argument.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact [first-marked current](macdonald-first-marked-trace-38.md) and the [unmarked paired-row factorization](macdonald-antipodal-aggregate-factorization-34.md). The deductions below are exact algebra and elementary counting, and have not undergone independent review.

## Shifted row coordinate

Fix \(0<p<1\), \(N=2m\), and
\[
t=-p^{-1}(1-h)^{1/2}.
\]
For a partition \(\nu\) with \(N\) rows after zeros are appended, put
\[
r_i=\nu_i-(N-i),
\qquad
x_i=p^{\nu_i}t^{N-i}
=(-1)^i p^{r_i}(1-h)^{(N-i)/2}.
\tag{1}
\]
The partition inequality implies
\[
r_{i+1}\le r_i+1.
\tag{2}
\]
In particular every odd row can be paired with the following even row, and the pair obeys
\[
r_{2j}\le r_{2j-1}+1.
\tag{3}
\]

Let
\[
n_k^-=\#\{i\text{ odd}:r_i=k\},
\qquad
n_k^+=\#\{i\text{ even}:r_i=k\}.
\]
Define the nonnegative defect count
\[
\boxed{
D(\nu)=
\sum_{k\ge2}n_k^-
+\sum_{k\le-1}n_k^+.
}
\tag{4}
\]
It counts odd rows above their unmarked upper threshold and even rows below their unmarked lower threshold.

The finite Macdonald row product is
\[
R_{N,\nu}(t;p)
=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\nu_i}}
{(pt^{N-i};p)_{\nu_i}}.
\]
At the stated wall its exact \(h\)-valuation is
\[
\boxed{
\operatorname{val}_{h=0}R_{N,\nu}
=D(\nu)-(m-1).
}
\tag{5}
\]
To check (5), an odd row contributes one numerator zero precisely when \(r_i\ge2\). An even row other than the last contributes one denominator zero precisely when \(r_i\ge0\). The last row has no denominator resonance and satisfies \(r_N=\nu_N\ge0\). Thus the number of even denominator zeros is \(m-1-\sum_{k\le-1}n_k^+\), giving (5). Every resonant factor has a simple zero; its derivative is nonzero because its relevant positive power of \(t\) is nonzero.

The common normalization \(H_N\) has a simple pole. Hence the unmarked complete partition summand has pole order \(m-D(\nu)\). The sector \(D=0\) is exactly the finite paired-row sector of the unmarked factorization.

## Local mixed-contact multiplicity

The summed first-marked multiplier is
\[
W_N(\nu)=
\frac{c(p,t)}{2\pi i}\oint_{\mathcal C}
\frac{Q(tz)Q(pz/t)}
{zQ(z)Q(pz)}\,dz,
\qquad
Q(z)=\prod_i(z-x_i),
\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\tag{6}
\]
Its auxiliary contour includes the roots of \(Q\), and excludes zero and the roots of \(Q(pz)\). The equality with the complete one-box sum holds before continuation. Equal-root singularities within either root set cancel in the summed current, while contacts between the two sets can remain.

Consider a nonzero center
\[
z_0=\varepsilon p^k,
\qquad
\varepsilon\in\{+,-\},\quad k\in\mathbb Z.
\]
At \(h=0\), the multiplicities of the two denominator groups and the numerator groups near \(z_0\) are
\[
\begin{aligned}
A&=n_k^\varepsilon+n_{k+1}^\varepsilon,\\
B&=n_{k-1}^{-\varepsilon}+n_{k+2}^{-\varepsilon}.
\end{aligned}
\tag{7}
\]
The first identity uses the roots of \(Q(z)\) at \(z_0\) and of \(Q(pz)\) at \(z_0\). For the second, \(t_0z_0=-\varepsilon p^{k-1}\) and \((p/t_0)z_0=-\varepsilon p^{k+2}\).

A genuine mixed contact requires both
\[
n_k^\varepsilon>0,
\qquad
n_{k+1}^\varepsilon>0.
\tag{8}
\]
Otherwise all poles in that local cluster have the same contour incidence; a fixed enclosing contour shows that their sum is analytic in \(h\).

For a mixed contact, scale \(z=z_0(1+h\xi)\). The roots of the two denominator sets separate linearly in \(h\): their slopes are indexed by distinct row numbers in (1). The local integrand has \(A\) denominator zeros, \(B\) numerator zeros, and \(dz\) contributes one power of \(h\). A contour separating the two finite groups in the \(\xi\)-plane therefore gives
\[
\boxed{
\operatorname{val}_{h=0} W_{N;\varepsilon,k}
\ge B-A+1.
}
\tag{9}
\]
Additional numerator cancellation can improve (9); it cannot worsen it. The estimate already includes higher residues of coincident contents, since it is made on the summed rational current.

Combining (5), the simple pole of \(H_N\), and (9), a necessary condition for this local contact to affect the coefficient of \(h^{-m}\) is
\[
\boxed{
A-B-1\ge D(\nu).
}
\tag{10}
\]
This condition is not asserted sufficient. Its failure makes the cleared local term vanish at \(h=0\), including all its subleading normal terms.

## Six possible contact centers

Condition (10) is impossible when \(k\notin\{-1,0,1\}\).

For \(\varepsilon=+\) and \(k\le-2\), every even row counted by \(A\) has level at most \(-1\), so it is counted by \(D\). Hence \(A\le D\), contradicting (10).

For \(\varepsilon=+\) and \(k\ge2\), assign each even row counted by \(A\) to its preceding odd row. This map is injective. By (3), the odd level is at least \(k-1\). If \(k\ge3\), that odd row is counted by \(D\). If \(k=2\), its only possibility not counted by \(D\) is level one, which is counted by \(B=n_1^-+n_4^-\). Thus in both cases
\[
A\le D+B,
\]
again contradicting (10).

For \(\varepsilon=-\) and \(k\ge2\), every odd row counted by \(A\) has level at least two and is already counted by \(D\), so \(A\le D\).

Finally, for \(\varepsilon=-\) and \(k\le-2\), assign each odd row counted by \(A\) to its following even row. This is injective, and (3) bounds the even level above by \(k+2\). If \(k\le-3\), that row is counted by \(D\). If \(k=-2\), its only possibility not counted by \(D\) is level zero, which is counted by \(B=n_{-3}^++n_0^+\). Thus \(A\le D+B\) in this last case as well.

Consequently
\[
\boxed{
k\in\{-1,0,1\},
\qquad
z_0\in\{-p^{-1},-1,-p,p^{-1},1,p\}
}
\tag{11}
\]
for every mixed contact that can survive in the highest coefficient.

The regular part of \(W_N\) can contribute when \(D=0\); it is not discarded by (11). The theorem classifies potentially leading mixed contacts, rather than replacing the full current by six unsigned pole weights.

## Required normal order

There are \(m\) rows of each parity. Therefore \(A\le m\), while \(B\ge0\), so every local contact in (6) has pole order at most \(m-1\). Equations (5) and (9) give the general ceiling
\[
\operatorname{pole}_{h=0}
\bigl(H_NR_{N,\nu}W_{N;\varepsilon,k}\bigr)
\le 2m-1-D(\nu).
\tag{12}
\]
To extract the desired order \(h^{-m}\) from an individual contact, subleading normal coefficients of total order as large as
\[
m-1-D(\nu)\le m-1
\tag{13}
\]
can therefore be needed.

This bound is compatible with the source-jet control in the [paired-source coefficient note](macdonald-paired-source-coefficient-36.md). It does not bound the completed current's norm: the separate contact terms in (12) can still require cancellations across different thermal partitions.

## A partition with an actual excess pole

Take
\[
N=4,\qquad
p=\frac12,\qquad
\nu=(4,2,2,1),
\qquad
t=-2(1+\delta).
\]
Then
\[
(r_1,r_2,r_3,r_4)=(1,0,1,1),
\qquad
D(\nu)=0.
\]
The positive contact at \(k=0\) has
\[
A=n_0^++n_1^+=2,
\qquad
B=n_{-1}^-+n_2^-=0.
\]
It is allowed one pole in \(W_N\), beyond the simple pole of \(R_{4,\nu}\).

Exact rational expansion of the full allowed-row sum gives
\[
\boxed{
R_{4,\nu}(t;1/2)W_4(\nu;t,1/2)
=
\frac{14175}{64\,\delta^2}
+\frac{163755}{32\,\delta}
+O(1).
}
\tag{14}
\]
The three allowed added rows contribute
\[
\begin{array}{c|c|c}
\text{added row}&[\delta^{-2}]&[\delta^{-1}]\\ \hline
1&0&-6615/8\\
2&14175/64&178875/32\\
4&0&2835/8 .
\end{array}
\tag{15}
\]
Row three is forbidden. Thus the excess pole in (14) survives the complete one-box sum for this partition. Since \(m-1=1\), the rational thermal coefficient needs only a simple pole after the **full** degree-nine partition sum. Other partitions at that same \(u\)-degree must cancel the double pole.

The [pinpoint script](macdonald-first-marked-contact-39.py) and [exact output](macdonald-first-marked-contact-39.json) reproduce (14)–(15). This is a single diagnostic of the proposed per-partition proof step, not another rank scan.

The witness excludes the shortcut
\[
\operatorname{pole}\bigl(R_{N,\nu}W_N(\nu)\bigr)\le m-1
\quad\text{for each }\nu.
\]
It also excludes discarding subleading row-product jets before summing the thermal partitions. The thermal Ward assembly avoids this shortcut by combining neighboring partitions before the highest antipodal limit.

## Scope

All statements concern the complete unfiltered first-marked \(U(N)\) moment and its exact spectral representation. The original polynomial filters are neither removed nor reweighted; the present scalar multiplier does not supply their matrix insertion. No filtered current norm is inferred.

For the original \(SU(N)\) index, the physical source uses \(p_np_{-n}-1\). The complete abelian subtraction is made in the original chamber \(|t|,|u|,|z|,|p|,|tuz/p|<1\), before continuation or coefficient extraction. In particular the first-marked group correction is the one in [the batch-38 note](macdonald-first-marked-trace-38.md#scope-and-original-group), and all lower scalar normal orders require the full \(h\)-dependent abelian factor. The local \(U(N)\) contact terms above are not individually transferred to the original \(SU(N)\) charge chamber.

The contact classification explains the limited set of singular centers and the necessary normal derivatives. It does not establish a separate-pole entropy bound or the macroscopic-source statement.
