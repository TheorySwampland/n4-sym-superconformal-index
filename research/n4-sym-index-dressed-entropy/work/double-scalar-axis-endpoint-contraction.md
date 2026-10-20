# Axis contraction at a compact endpoint

Date: 2026-10-20. The pure scalar-axis ladder responsible for the endpoint bow obstruction has an explicit local residue completion. Contracting its interior chain in the Fourier damping direction leaves a two-endpoint Cauchy fiber. At the endpoint resonance that fiber is integrable, although its first parameter derivative has a logarithmic regulator cost. The complete \(L\)-slot axis activity has only a simple color-confluence pole for every \(L\); its paired-color completion therefore uses one divided difference. These statements retain the full pair kernel and the original source. They do not estimate interactions between several completed ladders or prove the global mixed-current norm.

The actual ladder and its fixed-endpoint obstruction are in [double-scalar-mixed-endpoint-ladder.md](double-scalar-mixed-endpoint-ladder.md). The underlying full-kernel telescoping identity is in [squashed-boundary-light.md](squashed-boundary-light.md). The independent endpoint-curtain completion is recorded in [double-scalar-damped-endpoint-completion.md](double-scalar-damped-endpoint-completion.md).

## Full axis coefficient

Let \(K\) be the complete supersymmetric pair kernel, including all three chirals and the vector factor, with \(tuw=pq\). Use logarithmic residues

$$
R_t=\operatorname*{Res}_{z=t}K(z)\frac{dz}{z}.
\tag{1}
$$

For a labeled axis with \(L\) physical slots

$$
\mathcal A_{L,t}(v)=\{v,tv,\ldots,t^{L-1}v\},
\tag{2}
$$

take the successive adjacent residues, retaining every nonadjacent pair. Their exact scalar coefficient is

$$
\boxed{
A_{L,t}
=R_t^{L-1}
\prod_{h=2}^{L-1}K(t^h)^{L-h}.
}
\tag{3}
$$

For \(L=1\) the coefficient is one. Formula (3) follows directly by counting the \(L-h\) pairs at distance \(h\) along the axis. Each adjacent pair supplies one logarithmic residue. It is the coefficient of a labeled residue operation; the Weyl and label factors of the original current remain outside it.

If \(Y\) denotes every unaffected physical slot, the residue retains

$$
A_{L,t}
\prod_{y\in Y}\prod_{j=0}^{L-1}K(t^jv/y)\,
\prod_{\substack{y,y'\in Y\\y<y'}}K(y/y')\,
F\bigl(\mathcal A_{L,t}(v),Y\bigr).
\tag{4}
$$

Here \(F=e^{R_N}B_N\) is the original source, and \(B_N\) can be the original collective filter. No new rank-dependent source is reconstructed. Factors involving any other exceptional slots are also retained in \(Y\), with their inherited current prescription.

For the endpoint ladder with \(D=2k\), the full axis has \(L=3k+1\). Every third slot is an original raw root; the other \(2k\) slots are auxiliary. Taking all \(3k\) adjacent residues reproduces (3), including the interactions at distances two and greater.

## One color pole at every length

Away from additional scalar and nome resonances, \(R_t\) has one simple pole at \(u=t\). The factor responsible is \(\Gamma(u/t)\). Reflection gives a reciprocal factor \(1/\Gamma(u/t)\) in \(K(t^2)\), since

$$
\Gamma(wt^2)=\Gamma(pq\,t/u)=\Gamma(u/t)^{-1}.
\tag{5}
$$

All other factors are regular there under the stated exclusion. Consequently \(R_tK(t^2)\) is regular at \(u=t\), and

$$
A_{L,t}
=R_t\,[R_tK(t^2)]^{L-2}
\prod_{h=3}^{L-1}K(t^h)^{L-h},
\qquad L\ge2.
\tag{6}
$$

Thus the pole order of the full axis activity is one, independently of \(L\). Estimating the \(L-1\) adjacent residues before the distance-two factors would miss this cancellation.

Write \(\alpha_t=\log t\), \(\alpha_u=\log u\). The two axes are exchanged by \(\alpha_t\leftrightarrow\alpha_u\). Their principal parts have opposite signs, and their complete alphabets, inherited interactions and source values coincide at \(\alpha_t=\alpha_u\). Their paired principal part is therefore a first divided difference of the complete current. It is one scalar-parameter derivative, not one derivative at each captured slot.

This statement applies to the two completed axis currents with the same inherited normalization and compatible contour completion. It does not claim that an arbitrary partial residue term has only one color pole. A partial decomposition into several independently estimated axes can conceal further cancellations.

The interaction of the complete axis with the surviving endpoint must also be telescoped before taking confluence. With \(\Gamma=\Gamma_e(\,\cdot\,;p,q)\), reflection gives

$$
\prod_{j=0}^{L-1}K(t^jz)
=
\frac{\Gamma(t^Lz)\Gamma(uz)\Gamma(t/z)
\Gamma(ut^{1-L}/z)}
{\Gamma(z)\Gamma(ut^Lz)\Gamma(t^{1-L}/z)\Gamma(tu/z)}.
\tag{6a}
$$

For \(L\ge2\), in the generic neighborhood of the row tip \(z=t^{-L}\), the only tip pole is \(\Gamma(t^Lz)\). The apparent extra \(u\)-pole of the last individual pair has canceled against the other axis factors. Under the same exclusion of additional resonances, the coefficient of this simple tip pole is holomorphic through \(u=t\). Thus the paired complete-axis currents have the first divided difference of a simple endpoint pole, rather than an independently doubled last-pair pole.

## Local return chain

Use real coordinates scaled by \(|s_{\mathrm{phys}}|\), so the original raw interval is \([-A,A]\), where \(A=L_0/|s_{\mathrm{phys}}|\). Put

$$
c=\frac{1-3d_t}{|s_{\mathrm{phys}}|}>0,\qquad
\varepsilon=\frac{3\delta_t}{2\pi|s_{\mathrm{phys}}|}>0.
\tag{7}
$$

After the two intermediate auxiliary attachments of a step have been retained with their full kernel, its return divisor is

$$
x_j-x_{j+1}-c-i\varepsilon.
\tag{8}
$$

At the resonant geometry \(kc=2A\), set

$$
y_j=x_j+jc,\qquad
y_0=A-p,\qquad y_k=A+q,\qquad p,q\ge0.
\tag{9}
$$

The \(k\) return denominators become \(y_j-y_{j+1}-i\varepsilon\). The internal contact points lie a positive distance from their actual raw endpoints. The auxiliary contact points likewise lie inside their actual phase arcs in the ladder construction.

Choose a sufficiently small endpoint neighborhood \(0\le p,q\le a\), with \(a<c/4\), and a local complex tube avoiding every other pole of the full kernel. This is possible at the generic ladder considered in mixed-endpoint-ladder. The resulting local polar form is

$$
\frac{H(y_0,\ldots,y_k;\ell)}
{\prod_{j=0}^{k-1}(y_j-y_{j+1}-i\varepsilon)}
\,dy_1\cdots dy_{k-1},
\tag{10}
$$

with all regular kernel factors and the actual source retained in \(H\). Formula (10) can be obtained by first taking the intermediate auxiliary residues, or by factoring the adjacent poles in the complete local ladder and contracting its interior vertices directly. The second description keeps the full \(3k\)-edge chain until its orientation is chosen.

The residue theorem gives two exact local decompositions. Closing the interior contours upward produces the right-anchored residue

$$
\frac{(2\pi i)^{k-1}
H\bigl(y_0,y_k+i(k-1)\varepsilon,\ldots,
y_k+i\varepsilon,y_k;\ell\bigr)}
{y_0-y_k-ik\varepsilon}.
\tag{11}
$$

Closing them downward produces the left-anchored residue

$$
\frac{(2\pi i)^{k-1}
H\bigl(y_0,y_0-i\varepsilon,\ldots,
y_0-i(k-1)\varepsilon,y_k;\ell\bigr)}
{y_0-y_k-ik\varepsilon}.
\tag{12}
$$

The contour remainders include the roofs and every endpoint connector. They are part of the identities, not discarded error terms. In the local tube, their other divisors have a fixed tangential margin from the simultaneous endpoint contact. The displayed term is the coupled endpoint singular fiber. With normalized logarithmic measures, the elementary \(2\pi i\) factors are absorbed into the corresponding residue normalization; (3) is the full physical coefficient.

At resonance the remaining denominator is exactly

$$
y_0-y_k-ik\varepsilon
=-(p+q+ik\varepsilon).
\tag{13}
$$

Thus the failure of a uniformly separated same-side bow does not itself imply a nonintegrable endpoint current.

## Fourier direction and the original trace

Keep the original real Fourier phase

$$
\exp\left(-\pi i\ell\sum_{j=0}^k x_j\right)
\tag{14}
$$

before taking any residue. For \(\ell>0\), use the downward, left-anchored contraction. The captured original raw roots are

$$
x_j=A-p-jc-ij\varepsilon,
\qquad 1\le j\le k-1.
\tag{15}
$$

The two endpoint variables stay real. Since \(kc=2A\),

$$
\sum_{j=0}^k x_j
=-kp+q-i\varepsilon\,\frac{k(k-1)}2.
\tag{16}
$$

For \(\ell<0\), use the upward, right-anchored contraction. It gives

$$
\sum_{j=0}^k x_j
=-p+kq+i\varepsilon\,\frac{k(k-1)}2.
\tag{17}
$$

In both cases the nonreal part of (14) is the damping factor

$$
\boxed{
\exp\left[-\pi|\ell|\varepsilon\,\frac{k(k-1)}2\right]\le1.
}
\tag{18}
$$

The remaining endpoint phase is real: it is \(-kp+q\) or \(-p+kq\). Every unaffected original coordinate remains in its original Fourier sum. This is an identity at real \(\ell\); it does not impose a complex affine trace or replace the original trace by the sum of all attached physical slots.

For the full ladder, the auxiliary contractions can be oriented toward the same damping anchor. On the positive half-line they leave one forward axis and the right endpoint; on the negative half-line they leave one inverse axis and the left endpoint. The single-axis coefficient and its complete interaction with the surviving endpoint are retained. Further taking the last return residue gives the full \(3k+1\)-slot coefficient (3). Auxiliary slots have no independent coefficient in the original-root Fourier trace.

The analytic core still supplies the large-\(|\ell|\) integrability. Equation (18) is nonexpansion of this capture term, not a fixed regulator-independent exponential tail for the whole completed endpoint current.

## Endpoint integrability and one jet

For \(E=k\varepsilon>0\),

$$
\int_0^a\int_0^a\frac{dp\,dq}{|p+q+iE|}
\le2a\log2,
\tag{19}
$$

and

$$
\int_0^a\int_0^a
\frac{dp\,dq}{|p+q+iE|^2}
\le C+\log(1+a/E).
\tag{20}
$$

For (20), use the cross-section length \(s\) for \(s=p+q\le a\), and at most \(a\) above \(a\). These bounds hold for a coupled holomorphic amplitude in any supplied Banach norm; they do not require factorization over the endpoint variables.

One scalar-parameter derivative can hit the full coefficient, the source, the real Fourier phase, or (13). The last possibility raises the endpoint order from one to two and costs only (20). The Fourier derivative is polynomial in \(|\ell|\), with the explicit captured-coordinate coefficient of order \(k^2\). Along the common-real-phase exterior color interpolation, the return normals stay positive, so the damping factor remains nonexpanding throughout the divided difference.

Consequently the paired pure-axis color completion introduces at most a logarithmic endpoint regulator loss, plus one Fourier/source derivative, in this local model. For \(\delta_t,\delta_u\asymp N^{-2}\), the logarithmic endpoint factor is \(O_{k,\beta}(\log N)\). This is consistent with the signed-core allowance and the quadratic endpoint Fourier tail once their actual coupled amplitude hypotheses are supplied.

The conclusion is restricted to the complete single-axis color pair. Several overlapping ladders retain their complete mutual \(K\)-factors; their interaction cannot be replaced by a product of the bounds (19)–(20). General captured jets can have higher order, and this note supplies no bound for that larger current.

## Scope

The full axis coefficient, its simple color pole, the FI-directed residue locations and the endpoint estimates above are explicit. They explain how the resonant pure-axis ladder can be completed without an exponentially growing captured Fourier phase.

The global step remains the sum of all roof, curtain, merger and capture pieces on the original mean current. Their external interaction and coefficient norm must be controlled together. The original cuts, source and real trace have not been replaced, but a bound for this one completed local endpoint mechanism is not a bound for the full dense mixed sector.
