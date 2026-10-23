# A complete degree-one resonant Pieri cancellation

Date: 2026-10-23. The first power-sum insertion already has singular individual Macdonald-basis terms at the antipodal parameter. An explicit pair of terms with the same thermal partition cancels its extra double pole. This supplies a small exact example of the cancellation that must precede a pole estimate for positive-second-nome insertions.

The calculation uses the full finite-variable norm and the original thermal sum in [the Macdonald insertion identity](slab.md#macdonald-insertion). It does not prove a uniform pole theorem or a joint analytic continuation in the second nome. The separate basis-free pole-clearing theorem is the appropriate input for those questions.

## Exact physical insertion

At the Macdonald face, let

\[
\mathcal L_{N,(1)}(t,u;p)
=\int_{U(N)}dZ\,
\exp\!\left[\sum_{n\ge1}\frac{f_0(t^n,u^n;p^n)}n
p_n(Z)p_{-n}(Z)\right]p_1(Z)p_{-1}(Z),
\qquad
f_0=\frac{t+u-tu-p}{1-p}.
\tag{1}
\]

This is the actual paired insertion occurring at first order in the second nome. The complete identity is

\[
\mathcal L_{N,(1)}
=H_N\sum_{\ell(\nu)\le N}u^{|\nu|}
\sum_{\substack{\kappa/\nu\text{ one box}\\\ell(\kappa)\le N}}
\left(\psi'_{\kappa/\nu}\right)^2
\frac{b_\nu}{b_\kappa}R_{N,\kappa}.
\tag{2}
\]

The square is algebraic. Both the hook ratio and finite-rank norm ratio remain inside each summand. No infinite-rank replacement is made.

At first order in the second nome \(q\), the original single-letter correction is

\[
f-f_0
=q\,g(t,u;p)+O(q^2),
\qquad
g(t,u;p)=
\frac{(1-t)(1-u)}{1-p}
\left(\frac{p}{tu}-1\right).
\tag{3}
\]

Hence the \(U(N)\) coefficient is exactly \(g\,\mathcal L_{N,(1)}\). The original \(SU(N)\) abelian division instead gives
\[
[q]I_N^{SU}
=\frac{g}{I_1^U(t,u;p)}
\left(\mathcal L_{N,(1)}-I_N^U(t,u;p)\right).
\tag{4}
\]
This keeps the abelian subtraction at its original place.

## The first double-pole pair

Take rank \(N=3\), depth \(a=1\), and the thermal partition
\(\nu=(2,1,0)\). Denote by \(W_j\) the summand in (2) obtained by adding a box in row \(j\), before multiplying by \(H_3u^3\). The two weights with \(j=1,3\) are exactly

\[
\begin{aligned}
W_1={}&
\frac{
(1-t^2)(1-t^3)(1-pt^3)(1-p^2)(1-p^2t^3)(1-p^3t)}
{(1-pt)^2(1-p^2t)(1-p^2t^2)^2(1-p^3t^2)},\\
W_3={}&
\frac{
(1-t^2)^2(1-t^3)(1-p)(1-pt^3)^2(1-p^2t)}
{(1-t)(1-pt)^2(1-pt^2)^2(1-p^2t^2)^2}.
\end{aligned}
\tag{5}
\]

These formulas follow by inserting the one-box Pieri coefficient, the complete hook ratio, and \(R_{3,\kappa}\), then canceling identical elementary factors. In particular, their apparent double poles are not obtained by discarding a norm factor.

Set \(t_0=-p^{-1}\) and \(h=1-p^2t^2\). Direct evaluation gives

\[
\boxed{
\begin{aligned}
\lim_{h\to0}h^2W_1
&=-C(p),\\
\lim_{h\to0}h^2W_3
&=+C(p),\\
C(p)&=
\frac{(1-p)(1+p)^2(1+p^3)(1+p^2)^2}{4p^8}>0.
\end{aligned}
}
\tag{6}
\]

Thus \(W_1+W_3\) has at most a simple pole at this wall. The cancellation occurs between two outgoing partitions from the same thermal background, before summing different powers of \(u\). Replacing the algebraic squares or the complete sum by absolute values would retain a false double pole.

The other one-box weight from \(\nu=(2,1,0)\) has at most a simple pole. The remaining partitions of thermal degree three, \((3,0,0)\) and \((1,1,1)\), also contribute at most simple poles after their exact weights are formed. Therefore the entire \(u^3\) coefficient of the insertion (2) has at most a simple antipodal pole, as required at rank three.

## Exact rational specialization

At \(p=1/2\), use the local coordinate \(\varepsilon=t+2\). The complete singular contributions to \([u^3](\mathcal L_{3,(1)}/H_3)\) are

| Thermal partition | Added row | \(\varepsilon^{-2}\) coefficient | \(\varepsilon^{-1}\) coefficient |
|---|---:|---:|---:|
| \((3,0,0)\) | \(1\) | \(0\) | \(-540\) |
| \((2,1,0)\) | \(1\) | \(-2025/16\) | \(1215/2\) |
| \((2,1,0)\) | \(2\) | \(0\) | \(135/32\) |
| \((2,1,0)\) | \(3\) | \(2025/16\) | \(-4995/32\) |

Every omitted term at this thermal degree is regular. The exact sum therefore has

\[
\boxed{
[u^3]\frac{\mathcal L_{3,(1)}}{H_3}
=-\frac{675}{8}\,\varepsilon^{-1}+O(1).
}
\tag{7}
\]

Here \(H_3\) is regular and nonzero at \(t=-2\). This is an exact coefficient calculation, not a truncation within the displayed thermal degree.

The file [resonant_pieri_34.py](resonant_pieri_34.py) constructs all elementary Pieri, hook, and finite-norm factors and evaluates rational Laurent jets. Its [output](resonant-pieri-34.json) records complete thermal degrees through twelve at ranks three, four, and five. Those additional finite calculations illustrate the same need for grouping; they are not used as proof of a general pole ceiling.

## Scope

The example identifies a precise extra term missed by a naive argument: the first-row transition from \((2,1,0)\), whose finite norm and hook factors carry the opposite double-pole coefficient to the explicitly resonant third-row Pieri transition. Bounding only the latter, or estimating multiplication coefficients before their norm pairing, loses the cancellation.

Equation (4) records the original physical and abelian factors needed to use this insertion in the first \(q\)-coefficient. Higher insertion degree requires the complete grouped moment or a basis-free pole-clearing identity. This note makes no inference from finite \(q\)-degree control to joint holomorphy at positive \(q\).
