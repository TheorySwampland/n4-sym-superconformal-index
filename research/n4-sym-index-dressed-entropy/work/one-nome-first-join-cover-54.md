# A connected cover of the actual first phase join

Date: 2026-10-27. The complete operator certificate now extends from \(r=0.36\) through \(r=0.45\) on the actual \(\psi_{47}\) center cycle. It includes the entire smooth phase transition on \([0.36,0.37]\), then the original \(\psi_{45}\) profile. At the unchanged physical source,

\[
\boxed{
 I-\mathsf H(c(r))\ge\frac3{25}I,\qquad
 \mathfrak R(c(r))\le-\frac15,\qquad
 \mathfrak R(c(r))\le-r^2,\qquad
 |1+ir\psi_{47}'(r)|<9,
 \quad0.36\le r\le0.45.
}
\tag{1}
\]

Here \(\mathfrak R=\operatorname{Re}S+\tau^*(I-\mathsf H)^{-1}\tau\) uses the full operator and every source mode. There is no covariance correction. All centered complex moment directions are retained.

The [successful output](one-nome-first-join-certificate-54.json) supplies the outward margins:

| Quantity | Certified value |
| --- | ---: |
| Minimum full gap | \(0.124\) |
| Largest rate upper bound | \(-0.2079130016398017\) |
| Minimum coefficient in \(\mathfrak R\le-\kappa r^2\) | \(1.031309376639013\) |
| Maximum actual center Jacobian factor | \(8.244614750146868\) |

The new deductions and numerical error model await separate review. The unestimated center region outside \(0.45\) remains explicit.

## Actual interval and computation

The [first-join driver](one-nome-first-join-certificate-54.py) imports the already-developed complete-tail machinery of [the inner certificate](one-nome-connected-inner-certificate-54.py). Its actual point input is

\[
 c(r)=r e^{i\psi_{47}(r)},\qquad
 \psi_{47}(r)=
 \left(1-s\!\left(\frac{r-0.36}{0.01}\right)\right)\phi+
 s\!\left(\frac{r-0.36}{0.01}\right)\psi_{45}(r)
\]

on the blend, and \(c(r)=r e^{i\psi_{45}(r)}\) thereafter. The step is exactly
\(s(t)=e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})\)
inside \((0,1)\), with its smooth constant extensions.

The driver covers the blend with 51 adjoining cells and the continuation with 81 adjoining cells. Of these 132 cells, 130 are new; the [two earlier new-batch interval witnesses](one-nome-first-join-assessment-54.json) on \([0.3649,0.3651]\) and \([0.4498,0.45]\) are reused. No passed inner cell is recalculated.

The same compact data size suffices throughout: 512-bit Arb, 64 moment rows, 16 positive vector columns, 220 \(p\)-vector factors, and 60 remaining source coefficients. The complete moment and source remainders are bounded, not discarded. The connected run took about 87.5 seconds on one thread; new point input totaled about 82 seconds. No covariance optimization or particle-rank scan was performed.

The largest complete point errors are:

| Quantity | Upper bound |
| --- | ---: |
| Retained vector-column row tail | \(4.8600\times10^{-5}\) |
| Omitted \(p\)-factor operator | \(7.5360\times10^{-7}\) |
| Full vector Nyström error | \(0.008709187\) |
| Remaining moment-compression tail | \(0.000211735\) |
| Remaining physical-source tail | \(4.464\times10^{-9}\) |
| Complete point linear-source error | \(0.000026769\) |

Every finite gap proposal is checked by an outward Arb LDL factorization. Every inverse entering the rate is enclosed in Arb. The numerical gap tests concern the complete upper operator, including its scalar infinite tail.

## The curved path and its Jacobian

The [path theorem](one-nome-first-join-path-54.md) proves \(0\le s'\le2\), hence \(0\le\chi'\le200\) for the actual blend. On each radial cell \(I=[a,b]\), it encloses

\[
 |\psi_{47}'|
 \le200|\psi_{45}-\phi|+|\psi_{45}'|,
 \qquad
 |c'|\le V_I=\sqrt{1+b^2\sup_I|\psi_{47}'|^2}
\tag{2}
\]

on the blend, with the first term omitted afterward. Thus a half-width \(h\) gives a certified complex displacement \(hV_I\). The driver uses an outward scalar upper endpoint for this displacement; it does not insert an interval-valued speed into a nearly sharp matrix pivot.

The complex control disk is checked independently of the radial path. Its largest enclosed height is below \(0.495346\), strictly below
\[
 Y_*=\frac{\sinh(13/340)}{\sin(5\pi/204)}>0.497175.
\]
The path itself has the conservative height upper bound \(0.475586\). Both the actual full logarithmic expansion and the positive vector Harnack inequality therefore apply.

Harnack transport uses the full positive vector operator, while the remaining source operator, linear source, and scalar are varied by \(hV_I\) times their complete complex derivative bounds. In particular the scalar bound uses \(|S'(c)|\); a constant-phase directional derivative is not substituted through the transition.

The same factor \(V_I\) is exactly what the original center measure requires:

\[
 -\frac{da\wedge db}{2i}
 =r e^{2i\psi_{47}(r)}(1+ir\psi_{47}'(r))\,dr\,d\varphi.
\tag{3}
\]

Consequently the transition has no missing Jacobian or center direction. These cells subdivide the already-established complete transported cycle; they are not separately pasted contours.

## Complete shape and signed inner contribution

The [inner cover](one-nome-connected-inner-cover-54.md) proves the stronger rate \(-2r^2\) through \(r=0.36\), including its match to the old origin estimate. Combining it with (1) and applying the complete negative-quadratic Haar/coarea theorem yields

\[
\boxed{
 \int|\Phi_G(c(r),c(r);w)|\,d\sigma_N(w)
 \le C N^4e^{-N^2r^2},
 \qquad0\le r\le0.45,\quad N\ge3.
}
\tag{4}
\]

The determinant in this theorem belongs to the actual trace-class \(\mathsf H\). The auxiliary upper operator's scalar identity tail is used only for a gap and inverse estimate.

Including (3) and the entire common center angle gives

\[
\boxed{
 \operatorname{TV}(a\le r\le b)
 \le9\pi C N^2
       \left(e^{-N^2a^2}-e^{-N^2b^2}\right),
 \qquad0\le a<b\le0.45.
}
\tag{5}
\]

The sharper fixed-annulus rate in (1) also gives
\(\operatorname{TV}(0.36\le r\le0.45)\le C'N^4e^{-N^2/5}\).

The original normalized origin-core result and the completed inner annulus already give \(R_N^{\le0.36}=1+O(N^{-1})\). Adding the actual exponentially small first join proves

\[
\boxed{
 R_N^{\le0.45}=1+O(N^{-1}),\qquad
 Z_N^{\le0.45}=C_{\rm st}^{-1}+O(N^{-1}),\qquad
 \mathcal I_N^{\le0.45}=(\mathcal C C_{\rm st})^{-1}+O(N^{-1}).
}
\tag{6}
\]

The fixed factors and their phases are exactly those in [the normalization theorem](one-nome-connected-annulus-theorem-54.md):
\(R_N=C_{\rm st}Z_N\) and \(\mathcal I_N=\mathcal C^{-1}Z_N\).
There is no fixed-radius Gaussian approximation here; the signed origin value extends because the added annuli have bounded actual total variation.

The exact decomposition remains
\[
 R_N=1+R_N^{>0.45}+O(N^{-1}).
\tag{7}
\]
The present branch does not bound the remaining center contribution. In particular it does not turn the local signed normalization into a global integral conclusion.
