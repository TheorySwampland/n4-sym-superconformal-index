# Reflection of the higher-sheet matching condition

For a real endpoint parameter \(0<q<1\), complex conjugation exchanges the two higher target characters \((3,1,3)\) and \((3,1,2)\). It does not preserve either marked target separately. Consequently a matched value of \(h\) in either class must be nonreal, and any such solution has its conjugate in the other class. This is a conditional pairing statement; it does not establish that either class has a solution.

The upper detour is essential. This note uses the corrected column-value convention of [complex-gap-sheet-braid.md](complex-gap-sheet-braid.md): the peripheral matrices satisfy \(DCBA=I\), the positive central boundary matrix is \(P=CB\), and the two higher matching conditions are

$$
\begin{array}{c|c}
n\bmod3&\text{condition in addition to }4\pi^2hD_{\rm c}^2+1=0\\
\hline
1&D_{\rm s}=0\\
2&D_{\rm r}+2\pi iD_{\rm c}D_{\rm s}=0.
\end{array}
\tag{1}
$$

## Conjugation of the canonical determinant

Use the connection and normalized analytic columns from [complex-gap-soft-matching.md](complex-gap-soft-matching.md). The right and central determinants use real intervals, so uniqueness of the local analytic column and of its continuation gives

$$
D_{\rm r}(q,\bar h)=\overline{D_{\rm r}(q,h)},
\qquad
D_{\rm c}(q,\bar h)=\overline{D_{\rm c}(q,h)}.
\tag{2}
$$

Write \(f_{-q}^{+}\) and \(f_{-q}^{-}\) for continuation to the right-interval basepoint using the upper and lower detour around \(q\), respectively. Follow the reverse upper detour from right to left and then the lower detour from left to right. This is one positive loop around \(q\), hence

$$
f_{-q}^{-}=Cf_{-q}^{+}
=f_{-q}^{+}+2\pi i hD_{\rm c}f_q.
\tag{3}
$$

Here

$$
C=I-2\pi i h f_qf_q^{\mathsf T}\Omega,
\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\det[f_{-q}^{+},f_q]=D_{\rm c}.
$$

The sign can also be read from the local logarithm: passage from left to right changes its argument by \(-\pi\) on the upper semicircle and by \(+\pi\) on the lower semicircle. Thus the lower continuation exceeds the upper continuation by the positive \(2\pi i\) monodromy.

Conjugation exchanges the two detours. Taking the determinant with the real-interval column \(f_1\) therefore gives the exact formula

$$
\boxed{
D_{\rm s}(q,\bar h)
=\overline{D_{\rm s}(q,h)}
-2\pi i\bar h\,
\overline{D_{\rm c}(q,h)D_{\rm r}(q,h)}.
}
\tag{4}
$$

In particular

$$
G(q,h)=D_{\rm s}(q,h)+\pi i hD_{\rm c}(q,h)D_{\rm r}(q,h)
\tag{5}
$$

satisfies \(G(q,\bar h)=\overline{G(q,h)}\). For real \(h\), both \(D_{\rm r},D_{\rm c}\) and \(G\) are real, whereas

$$
\boxed{
\operatorname{Im}D_{\rm s}
=-\pi hD_{\rm c}D_{\rm r}.
}
\tag{6}
$$

The upper-detour determinant itself does not have real Taylor coefficients in \(h\).

## Reflected peripheral tuple

Let a prime denote the same upper-stem monodromy evaluated at \((q,\bar h)\). Reflection reverses the orientation of each peripheral loop. The adjacent right columns give

$$
C'=\bar C^{-1},\qquad D'=\bar D^{-1}.
$$

For the left central pole, the lower positive peripheral matrix is \(CBC^{-1}\), by (3). Reflection of the upper positive loop is the lower negative loop. Consequently

$$
B'=\bar C\bar B^{-1}\bar C^{-1}.
$$

The relation \(D'C'B'A'=I\) then determines

$$
A'=\bar C\bar B\bar D
=\bar D^{-1}\bar A^{-1}\bar D.
\tag{7}
$$

Put

$$
x=\operatorname{tr}(AB)=\operatorname{tr}(CD),\qquad
y=\operatorname{tr}(BC),\qquad
z=\operatorname{tr}(AC).
$$

The tuple formulas give \(x'=\bar x\), \(y'=\bar y\), and

$$
z'=\operatorname{tr}(\bar C\bar B\bar D\bar C^{-1})
=\overline{\operatorname{tr}(BD)}.
$$

For four trace-two matrices with \(DCBA=I\), the elementary \(SL_2\) trace identity is

$$
\operatorname{tr}(BD)=8-xy-z.
$$

It can be obtained from the usual \(ABCD=I\) identity by transposing all four matrices, which preserves every pair trace. Thus

$$
\boxed{
(x,y,z)(q,\bar h)
=\bigl(\bar x,\bar y,8-\bar x\bar y-\bar z\bigr).
}
\tag{8}
$$

At real \(h\), this requires \(2\operatorname{Re}z=8-xy\). For \(x=3,y=1\), it gives \(\operatorname{Re}z=5/2\), excluding both real target values \(z=3\) and \(z=2\).

## Exchange of the unsquared condition

On the central trace-one locus, let

$$
Q=D_{\rm r}+2\pi iD_{\rm c}D_{\rm s}.
$$

Here \(D_{\rm c}\ne0\) and \(4\pi^2hD_{\rm c}^2=-1\). Equations (2) and (4) imply

$$
\boxed{
D_{\rm s}(q,\bar h)
=-\frac{\overline{Q(q,h)}}{2\pi i\,\overline{D_{\rm c}(q,h)}},
\qquad
Q(q,\bar h)
=2\pi i\,\overline{D_{\rm c}(q,h)}
\,\overline{D_{\rm s}(q,h)}.
}
\tag{9}
$$

Thus conjugation exchanges precisely the two zero conditions in (1). The plus sign in \(Q\) is required by the specified upper detour.

There is also a direct real-\(h\) contradiction. Both higher characters have \(x=3,y=1\), so

$$
hD_{\rm c}^2=hD_{\rm r}^2=-\frac1{4\pi^2},
\qquad D_{\rm r}=\pm D_{\rm c}\ne0.
$$

If \(h\) is real, it is negative. Equation (6) becomes

$$
\operatorname{Im}D_{\rm s}
=\frac{D_{\rm r}}{4\pi D_{\rm c}}\ne0,
\qquad
\operatorname{Re}Q=\frac12D_{\rm r}\ne0.
\tag{10}
$$

Neither higher condition can hold.

## Stronger restriction on the real slice

The same normalized columns give an exact determinant identity. Set \(R=D_{\rm r}\), \(C_0=D_{\rm c}\), and \(S=D_{\rm s}\) in this paragraph. Expanding \(\operatorname{tr}(DCB)=\operatorname{tr}(A^{-1})=2\) with the rank-one local monodromy formulas gives

$$
0=-4\pi^2\bigl[h(R^2-C_0^2)+S^2\bigr]
-8\pi^3i hRC_0S.
$$

Equivalently,

$$
S^2+2\pi i hC_0RS=h(C_0^2-R^2),
$$

and the centered quantity (5) obeys

$$
G^2=h(D_{\rm c}^2-D_{\rm r}^2)
-\pi^2h^2D_{\rm c}^2D_{\rm r}^2.
\tag{11}
$$

On \(y=1\), using \(x=2-4\pi^2hD_{\rm r}^2\), this becomes

$$
G^2=\frac{3x-10}{16\pi^2}.
$$

Since \(G\) is real for real \(h\), any real-\(h\) point on the central trace-one locus must satisfy

$$
\boxed{x\ge\frac{10}{3}.}
\tag{12}
$$

This excludes \(x=3\) without needing a Riemann–Hilbert uniqueness statement. A uniqueness theorem for a fixed marked character would not itself force \(h\) real here: conjugation changes the prescribed character, as (8) shows. The [joined transmission energy identity](complex-gap-dissipative-transmission.md) further fixes the signs on the real-\(q\) slice: class \(n=1\) requires \(\operatorname{Im}h>0\), and class \(n=2\) requires \(\operatorname{Im}h<0\). The remaining question is whether either nonreal match exists and satisfies the additional moment and contour requirements.
