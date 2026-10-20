# Spectral scale at infinite modulus

Date: 2026-10-20. An elementary estimate on the shrinking same-residue interval gives an explicit restriction on every higher target near \(m=\infty\). With

$$
\varepsilon=1+q,\qquad
m=\left(\frac{1-q}{1+q}\right)^2,
$$

neither higher target can occur when

$$
\boxed{
0<|\varepsilon|\le\frac1{16},
\qquad
|h|\,|\varepsilon|^2\le\frac1{16}.
}
\tag{1}
$$

Equivalently, in the reference doubly slit modulus domain, every higher target with \(|1+\sqrt m|\ge32\) must satisfy

$$
\boxed{|h|>\frac{|1+\sqrt m|^2}{64}.}
\tag{2}
$$

In particular, bounded-\(h\) target sequences cannot approach \(m=\infty\). The result still allows the natural growing scale \(h\) of order \(m\), or a larger scale. It does not claim a bound on those regimes.

## Short-interval system

The two \(E_{12}\)-residue poles are \(u=-q=1-\varepsilon\) and \(u=1\). For \(|\varepsilon|\le1/16\), their direct connecting segment stays far from the two \(E_{21}\)-residue poles near \(-1\). Set

$$
u=1-\varepsilon t,\qquad 0<t<1.
$$

The canonical connection becomes

$$
Y'=\frac{V}{t(1-t)},
\qquad
V'=-\eta\,a_\varepsilon(t)Y,
\qquad
\eta=h\varepsilon^2,
\tag{3}
$$

where

$$
a_\varepsilon(t)
=\frac1{[2-\varepsilon(t+1)][2-\varepsilon t]}.
\tag{4}
$$

Start with the analytic column at \(u=1\), so \(Y(0)=1\) and \(V(0)=0\). Define the direct short-interval determinant by

$$
S_{\rm loc}
=\det[f_{-q}^{\rm loc},f_1],
\tag{5}
$$

where the two normalized columns are continued along this segment to a common ordinary point. The analytic \(f_{-q}^{\rm loc}\)-column tends to \(e_1\) at \(t=1\), while the \(f_1\)-column has an integrable logarithmic first component. Therefore

$$
S_{\rm loc}
=V(1)
=-\eta J,\qquad
J=\int_0^1a_\varepsilon(t)Y(t)\,dt.
\tag{6}
$$

The determinant normalization is fixed by the canonical endpoint vectors.

## Uniform Volterra estimate

For \(e=|\varepsilon|\le1/16\),

$$
|[2-\varepsilon(t+1)][2-\varepsilon t]|
\ge(2-2e)(2-e)\ge\frac{465}{128}.
$$

Consequently,

$$
\sup_{0\le t\le1}|a_\varepsilon(t)|<\frac13,
\qquad
\sup_{0\le t\le1}
\left|a_\varepsilon(t)-\frac14\right|
\le\frac e2\le\frac1{32}.
\tag{7}
$$

For the second inequality, expand the denominator as

$$
4-2\varepsilon(2t+1)+\varepsilon^2t(t+1).
$$

Its difference from \(4\) has modulus at most \(6e+2e^2\), which gives (7) with the preceding denominator bound.

Integrating (3) twice gives

$$
Y(t)=1-\eta(T_\varepsilon Y)(t),
$$
$$
(T_\varepsilon f)(t)
=\int_0^t
\frac{du}{u(1-u)}
\int_0^u a_\varepsilon(s)f(s)\,ds.
\tag{8}
$$

Use the logarithmic weight

$$
\varphi(t)=1-\log(1-t),
\qquad
\|f\|_\varphi=\sup_{0\le t<1}\frac{|f(t)|}{\varphi(t)}.
$$

Since

$$
\int_0^u\varphi(s)\,ds
=2u+(1-u)\log(1-u)\le2u,
$$

one has

$$
\|T_\varepsilon\|_\varphi\le\frac23.
\tag{9}
$$

For \(|\eta|\le1/16\), the Neumann series is convergent and

$$
\|Y-1\|_\varphi
\le\frac{(2/3)|\eta|}{1-(2/3)|\eta|}
\le\frac1{23}.
\tag{10}
$$

The logarithmic weight is integrable, with \(\int_0^1\varphi(t)\,dt=2\). Equations (7) and (10) therefore imply

$$
\left|J-\frac14\right|
\le
\left|\int_0^1\left(a_\varepsilon-\frac14\right)dt\right|
+\int_0^1|a_\varepsilon|\,|Y-1|\,dt
\le\frac1{32}+\frac2{69}
<\frac1{16}.
\tag{11}
$$

In particular,

$$
\boxed{
\frac3{16}<|J|<\frac5{16}.
}
\tag{12}
$$

Thus the direct determinant is nonzero whenever \(h\ne0\), and throughout (1),

$$
0<|S_{\rm loc}|
<\frac5{256}<\frac1{2\pi}.
\tag{13}
$$

The construction controls both endpoints directly and is uniform in the arguments of \(\varepsilon\) and \(h\). No large-spectral or elliptic asymptotic is used.

## Marked target value

Write

$$
R=D_{\rm r},\qquad C_0=D_{\rm c},\qquad
S=D_{\rm s},\qquad \sigma=2\pi i.
$$

The finite-detour chart in [the cut transition](complex-gap-cut-transition.md#finite-detour-chart-on-the-cut) gives the direct short-pair determinant near \(q=-1\):

$$
\boxed{
S_{\rm loc}=
\begin{cases}
S,&\operatorname{Im}q<0,\\[2mm]
S+\sigma hC_0R,&\operatorname{Im}q>0.
\end{cases}}
\tag{14}
$$

At a negative-real \(q\), this is exactly the displayed upper/lower boundary relation in that chart. The direct short-pair path and the continued marked paths are all nonsingular near each finite point of the cut, so the same identities extend to the corresponding half-neighborhoods by holomorphic continuation. The upper formula cannot be replaced by the lower formula: the additional term records the pole crossed when the stems are reset.

At either higher target,

$$
R^2=C_0^2,\qquad
hC_0^2=-\frac1{4\pi^2},
\tag{15}
$$

and

$$
S=0
\quad\text{or}\quad
S=-\sigma hC_0R.
\tag{16}
$$

The first alternative is \(\chi_1\). The second is \(\chi_2\), using the corrected upper-detour condition \(R+\sigma C_0S=0\) and the central normalization. Moreover,

$$
|\sigma hC_0R|=\frac1{2\pi}.
\tag{17}
$$

Equations (14)–(17) force the direct determinant of a higher target to have one of only two moduli:

$$
|S_{\rm loc}|=0
\quad\text{or}\quad
|S_{\rm loc}|=\frac1{2\pi}.
\tag{18}
$$

Both contradict (13). The case \(h=0\) is already impossible by (15), proving (1).

Finally, the reference square root satisfies

$$
\varepsilon=1+q=\frac2{1+\sqrt m}.
$$

Substitution into the contrapositive of (1) proves (2).

## Global bounded-spectral consequence

Combine this estimate with [the bounded-\(h\) collision exclusion at zero and one](complex-gap-collision-wave-asymptotic.md), [local extension across finite slit lips](complex-gap-negative-modulus-boundary-spectrum.md), and [target isolation and compact-modulus control](complex-gap-period-transversality.md). For each \(H<\infty\), there are only finitely many higher target pairs

$$
(m,h)\in\mathcal D\times\mathbb C,
\qquad |h|\le H,
$$

in the principal marking.

Indeed, an infinite sequence would have a subsequence with \(m\) converging on the compactified modulus sphere and \(h\) converging in the closed disk. The three collision limits \(m=0,1,\infty\) are excluded by the bounded-spectral estimates. An interior finite limit contradicts isolatedness. A finite slit-lip limit also contradicts isolatedness after continuation to that local lip germ; a target on the lip is itself isolated and cannot be approached by distinct target pairs.

Therefore every infinite sequence of distinct principal higher targets, if such a sequence exists, must have \(|h|\to\infty\) along a subsequence and approach one of the three modulus collisions. The compact-modulus large-\(h\) theorem excludes every other limiting configuration, and (2) gives an explicit scale restriction at infinity. This reduces the possible accumulation mechanism; it does not establish existence or nonexistence of any interior target.
