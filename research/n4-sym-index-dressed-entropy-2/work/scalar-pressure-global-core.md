# Global reduction of the scalar pressure comparison

Date: 2026-10-28. Sixth analytic batch. Status: an analytic deduction from the fixed gravitational functional, the [positive maximizing-core and electric-majorization theorem](geometry-structure.md), and the pinned exact scalar plateau. It supplies no signed-index pressure estimate. The derivation awaits independent review.

The full unit entry was read. The pinned plateau was read directly with git show at commit fa83ee2114784bf15feb4deebdc192b9a7d71d37 from [the old geometry note](../../n4-sym-index-dressed-entropy/work/geometry.md), equations (9)–(11), including its global optimization and open-phase argument. No numerical scan or new algebra computation was needed. The Markdown style skill was applied.

## Result

For an interior index charge, write

\[
h(\alpha)=\alpha_2+\alpha_3+\alpha_4.
\]

For \(s>1\), define

\[
h_s=s^3-s,\qquad
S_s=\frac{\pi}{2}(s-1)\sqrt{(s+1)(3s-1)}.
\tag{1}
\]

Then for every \(\beta>0\),

\[
\boxed{
\sup_{\alpha\in\mathscr D}
\left[\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)\right]
=\sup_{s>1}\left[S_s-\beta h_s\right].
}
\tag{2}
\]

The same supremum is obtained if the left side is restricted to the strict first-electric dressed phase. In particular, unequal electric charges and nonzero spin difference cannot increase the tolerance available from the symmetric scalar plateau. The unpenalized first charge does not create an infinite supremum when \(\beta>0\).

This is a statement about the fixed gravitational comparison over its entire prescribed domain. It does not assume the index entropy conjecture.

## Spin comparison

Fix \(\alpha\in\mathscr D\). Choose a globally maximizing core \(b\) and a nonnegative physical dressing \(r\). By the positive maximizing-core theorem,

\[
q_1,q_2,q_3,j_1,j_2>0.
\tag{3}
\]

Put

\[
\mathcal H=q_1+q_2+q_3+\tfrac12,\quad
K=q_1q_2+q_1q_3+q_2q_3,\quad
T=q_1q_2q_3,
\]
\[
j=\tfrac12(j_1+j_2),\qquad e=\tfrac12(j_1-j_2).
\]

The sheet equation is

\[
T+\tfrac12(j^2-e^2)=\mathcal H(K-j).
\tag{4}
\]

Keep all three electric charges and replace the two spins by

\[
j'=-\mathcal H+
\sqrt{(\mathcal H+j)^2-e^2}
=-\mathcal H+\sqrt{\mathcal H^2+2\mathcal HK-2T}.
\tag{5}
\]

Since \(\mathcal HK>T\), equation (5) gives \(j'>0\). Also \(j'\le j\), with strict inequality if \(j_1\ne j_2\). The resulting core

\[
b'=(q_1,q_2,q_3,j',j')
\]

lies on the regular sheet: all charges and all pair sums are positive, its area

\[
A'=K-j'\ge K-j=A>0
\]

is positive, and (4) holds with \(e=0\). Hence

\[
s_{\rm BH}(b')\ge s_{\rm BH}(b)
=\widehat s_{\rm dress}(\alpha).
\tag{6}
\]

The transverse charge cost of the original dressing is exactly

\[
h(\alpha)
=q_2+q_3+j_1+j_2+r_2+r_3+r_{j_1}+r_{j_2}.
\tag{7}
\]

Consequently

\[
h(\alpha)\ge q_2+q_3+2j'.
\tag{8}
\]

Neither negative spin difference nor a different choice of representative of the index line changes (7). The first-electric dressing contributes zero to this linear functional.

## Electric comparison

Set

\[
B_2=q_2+j',\qquad B_3=q_3+j',
\qquad B=\tfrac12(B_2+B_3)>0.
\tag{9}
\]

There is a unique \(s>1\) with

\[
2B=s^3-s.
\tag{10}
\]

Choose the auxiliary first budget \(L\) so large that

\[
L\ge q_1+j',\qquad L\ge s^3/2.
\tag{11}
\]

The core \(b'\) is feasible at \((L,B_2,B_3,0)\), so

\[
s_{\rm BH}(b')
\le\widehat s_{\rm dress}(L,B_2,B_3,0).
\tag{12}
\]

The electric-majorization theorem permits equalizing the second and third index charges while keeping their sum, the first charge, and spin difference fixed. Thus

\[
\widehat s_{\rm dress}(L,B_2,B_3,0)
\le\widehat s_{\rm dress}(L,B,B,0).
\tag{13}
\]

By the pinned exact plateau formula and (11), the final value is \(S_s\). Combining (6), (8), and (10) therefore gives, for this particular \(s>1\),

\[
\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)
\le S_s-\beta(s^3-s).
\tag{14}
\]

This proves the upper bound in (2). No concavity of the full gravitational envelope, uniqueness of the original maximizing core, or global inversion of the sheet projection is assumed. In particular, the free first-charge limit is handled by an ordinary finite auxiliary \(L\), not by a noncompact maximum.

## Sharpness and range

Conversely, for every fixed \(s>1\), choose any \(L>s^3/2\) and set

\[
\alpha_s=\left(L,\frac{s^3-s}{2},
\frac{s^3-s}{2},0\right).
\tag{15}
\]

This lies in a genuine open first-electric dressed phase by the pinned plateau theorem. Its exact gravitational entropy is \(S_s\), and \(h(\alpha_s)=s^3-s\). It therefore attains every value on the right side of (2), proving equality of the suprema and the strict-phase claim.

The right side is finite for every \(\beta>0\), since

\[
S_s=\frac{\pi\sqrt3}{2}s^2+O(s),
\qquad h_s=s^3-s.
\tag{16}
\]

The endpoint \(s\downarrow1\) contributes the limiting value zero. At \(\beta=0\), the supremum is infinite; it is also infinite for \(\beta<0\). These latter cases do not correspond to the strict transverse radii used in the signed-pressure test.

The construction also proves a pointwise geometric bound at fixed transverse charge. Let \(s_h>1\) solve \(s_h^3-s_h=h(\alpha)\). Equation (8) gives \(h_s\le h(\alpha)\); since \(S_s\) is strictly increasing,

\[
\boxed{
\widehat s_{\rm dress}(\alpha)\le S_{s_h}.
}
\tag{17}
\]

This bound is sharp for every \(h>0\), attained by the family (15). It provides the complete gravitational envelope seen by the scalar boundary torus, without assuming any symmetry of the original charge.
