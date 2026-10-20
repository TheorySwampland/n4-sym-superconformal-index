# Period transversality and an open exclusion neighborhood

Continuation: [collision waves](complex-gap-collision-wave-asymptotic.md), [finite-lip continuation](complex-gap-negative-modulus-boundary-spectrum.md), and [the infinite-modulus scale](complex-gap-infinite-modulus-scale.md) strengthen compact-modulus finiteness to global finiteness at every bounded spectral scale. The remaining joint collision and unbounded-spectral regime is not excluded.

Date: 2026-10-20. The two complementary elliptic periods are transverse throughout the doubly slit modulus domain. Together with the uniform Bessel estimate proved in [the companion note](complex-gap-uniform-bessel-growth.md), this prevents simultaneous bounded right and central traces at arbitrarily large spectral parameter on a compact modulus set. Consequently the established real-modulus and vertical-modulus exclusions extend to open neighborhoods. The neighborhoods are proved to exist; this note does not give numerical widths.

The argument also strengthens the previous isolation statement: the possible higher-target moduli form a locally finite set in the principal domain. It does not prove that this set is empty away from the excluded neighborhoods. The new deductions await independent review.

## Parameter domain and period

Let

$$
\mathcal D
=\mathbb C\setminus\bigl((-\infty,0]\cup[1,\infty)\bigr).
$$

This is the image of the principal endpoint domain
\(\mathcal Q=\{0<|q|<1,\ -\pi<\arg q<\pi\}\) under

$$
m=\left(\frac{1-q}{1+q}\right)^2,
\qquad
q=\frac{1-\sqrt m}{1+\sqrt m},
$$

with the square root of positive real part.

Use the **parameter** convention for the complete elliptic integral:

$$
\mathsf K(m)=\int_0^{\pi/2}
\frac{d\theta}{\sqrt{1-m\sin^2\theta}},
\qquad
L(m)=2\mathsf K(m).
\tag{1}
$$

The root is continued from \(0<m<1\). This notation distinguishes the parameter \(m\) from the modulus \(k=\sqrt m\) used in some earlier elliptic formulas. Both \(L(m)\) and \(L(1-m)\) are holomorphic and nonzero on \(\mathcal D\).

Suppose first that \(\operatorname{Im}m>0\). The values \(1-m\sin^2\theta\) lie on the segment from \(1\) to \(1-m\). Integration of the corresponding positive-sector reciprocals gives the strict argument bounds

$$
0<\arg\mathsf K(m)<-\frac12\arg(1-m),
$$
$$
-\frac12\arg m<\arg\mathsf K(1-m)<0.
\tag{2}
$$

Strictness follows because the integrand is not concentrated at either endpoint of its argument sector. Since \(m\) is in the upper half-plane,

$$
0<\arg m-\arg(1-m)
=\pi+\arg m-\arg(m-1)<\pi.
\tag{3}
$$

Indeed, translating an upper-half-plane point left by one increases its argument. Equations (2)–(3) imply

$$
0<
\arg\mathsf K(m)-\arg\mathsf K(1-m)
<\frac\pi2.
$$

Conjugation gives the corresponding negative argument difference in the lower half-plane. On \(0<m<1\), both periods are positive real. Therefore

$$
\boxed{
\operatorname{Re}
\frac{\mathsf K(1-m)}{\mathsf K(m)}>0,
\qquad m\in\mathcal D.
}
\tag{4}
$$

In particular, \(L(m)\) and \(iL(1-m)\) are linearly independent over \(\mathbb R\). This elementary integral argument does not assume a particular branch of a modular inverse function.

## Uniform transverse growth direction

For \(g=u+iv\), consider

$$
T_m(g)=
\begin{pmatrix}
\operatorname{Im}(L(m)g)\\
\operatorname{Im}(iL(1-m)g)
\end{pmatrix}.
$$

As a real linear map on \((u,v)\), it has matrix

$$
\begin{pmatrix}
\operatorname{Im}L(m)&\operatorname{Re}L(m)\\
\operatorname{Re}L(1-m)&-\operatorname{Im}L(1-m)
\end{pmatrix},
$$

whose determinant is

$$
-\operatorname{Re}\bigl(L(m)\overline{L(1-m)}\bigr)<0.
$$

An explicit positive lower bound for its maximum-component norm is

$$
\max\left\{
|\operatorname{Im}(L(m)g)|,\,
|\operatorname{Im}(iL(1-m)g)|
\right\}
\ge c(m)|g|,
$$

$$
c(m)=
\frac{\operatorname{Re}\bigl(L(m)\overline{L(1-m)}\bigr)}
{\sqrt{2\bigl(|L(m)|^2+|L(1-m)|^2\bigr)}}>0.
\tag{5}
$$

For example, (5) follows by bounding the largest singular value by the Frobenius norm and the maximum-component norm below by the Euclidean norm divided by \(\sqrt2\).

Thus every compact set \(K\subset\mathcal D\) has a constant \(c_K>0\) such that

$$
\boxed{
\max\left\{
|\operatorname{Im}(L(m)g)|,\,
|\operatorname{Im}(iL(1-m)g)|
\right\}
\ge c_K|g|,
\qquad m\in K.
}
\tag{6}
$$

The two determinant functions cannot simultaneously remain in their oscillatory large-\(g\) directions.

## Uniform spectral bound for bounded traces

Use the canonical Fredholm pair

$$
\Delta_m(h)=-D_{\rm r}(q,h),\qquad
C_m(h)=D_{\rm c}(q,h)=\Delta_{1-m}(-h).
$$

The [uniform Bessel estimate](complex-gap-uniform-bessel-growth.md) gives, locally uniformly in \(m\in\mathcal D\), with \(h=g^2\),

$$
\Delta_m(g^2)
=\frac{\sin(L(m)g)}{\pi g}
+O_K\left(
\frac{e^{|\operatorname{Im}(L(m)g)|}}{|g|^2}
\right).
\tag{7}
$$

Apply the same estimate to \(1-m\) and the square root \(ig\):

$$
C_m(g^2)
=\frac{\sin(iL(1-m)g)}{\pi i g}
+O_K\left(
\frac{e^{|\operatorname{Im}(iL(1-m)g)|}}{|g|^2}
\right).
\tag{8}
$$

The notation \(O_K\) in (7)–(8) uses a common constant for the compact set \(K\cup(1-K)\). Each formula is unchanged by changing the sign of its square root.

The elementary identity

$$
|\sin(a+ib)|^2=\sin^2a+\sinh^2b
$$

and (6) show that at least one leading sine in (7)–(8) has modulus bounded below by a positive constant times \(e^{c_K|g|}\), once \(|g|\) is sufficiently large. Its relative error in the corresponding formula is \(O_K(|g|^{-1})\). Consequently there are constants \(b_K>0\) and \(R_K<\infty\) such that

$$
\boxed{
\max\{|\Delta_m(g^2)|,|C_m(g^2)|\}
\ge b_K\frac{e^{c_K|g|}}{|g|},
\qquad
m\in K,\quad |g|\ge R_K.
}
\tag{9}
$$

The two pair traces are

$$
x=2-4\pi^2h\Delta_m(h)^2,\qquad
y=2+4\pi^2hC_m(h)^2.
$$

If \(|x|,|y|\le M\), they give

$$
|\Delta_m(g^2)|,\ |C_m(g^2)|
\le\frac{\sqrt{M+2}}{2\pi|g|}.
\tag{10}
$$

Equations (9)–(10) are incompatible for large \(|g|\). We have therefore proved:

**Uniform spectral bound.** For each compact \(K\subset\mathcal D\) and each finite \(M\), there exists \(H(K,M)<\infty\) such that

$$
m\in K,\qquad |x|,|y|\le M
\quad\Longrightarrow\quad
|h|\le H(K,M).
\tag{11}
$$

In particular, a sequence matching either higher target cannot escape through \(h\to\infty\) while its modulus remains in a compact subset of \(\mathcal D\). Escape toward the slit or collision boundary is outside (11).

## Open exclusion neighborhood

Either higher target necessarily satisfies

$$
F(m,h)=
\begin{pmatrix}
\Delta_m(h)^2-C_m(h)^2\\
hC_m(h)^2+\kappa
\end{pmatrix}
=0,
\qquad
\kappa=\frac1{4\pi^2}.
\tag{12}
$$

There are already two complete exclusions of (12):

* The [real spectral-product theorem](complex-gap-real-spectral-product.md) excludes every \(m\in(0,1)\), for all \(h\).
* The [vertical complementary-modulus theorem](complex-gap-vertical-modulus.md) excludes every \(m=\tfrac12+it\), \(t\in\mathbb R\), for all \(h\).

Let

$$
E=(0,1)\cup\left(\frac12+i\mathbb R\right),
$$

and fix a compact subset \(K_0\subset E\). Choose a compact neighborhood \(K_1\subset\mathcal D\) of \(K_0\). By (11), every zero of (12) with \(m\in K_1\) has \(|h|\le H\) for one finite \(H\).

On \(K_0\times\{|h|\le H\}\), the continuous function \(\|F(m,h)\|\) has a strictly positive minimum: the set is compact and neither prior theorem permits a zero. Uniform continuity therefore supplies a neighborhood \(U\) of \(K_0\), contained in \(K_1\), on which \(F(m,h)\ne0\) for all \(|h|\le H\). Equation (11) excludes the remaining \(h\).

Thus:

$$
\boxed{
\text{Every compact }K_0\subset E
\text{ has an open neighborhood }U\subset\mathcal D
\text{ containing no higher-target modulus.}
}
\tag{13}
$$

Taking the union over compact pieces gives an open neighborhood of the entire cross \(E\), with widths allowed to shrink toward its noncompact ends and the slit boundary. Equivalently, for every finite \(T\) there is an \(\varepsilon_T>0\) such that

$$
\left|\operatorname{Re}m-\frac12\right|<\varepsilon_T,
\qquad
|\operatorname{Im}m|\le T
$$

contains no higher target, provided the neighborhood is chosen inside \(\mathcal D\).

This is an exclusion for genuinely nonconjugate complex moduli, rather than only for the exact conjugate line. It does not claim a fixed numerical width, a uniform strip for all \(T\), or exclusion throughout \(\mathcal D\). The biholomorphic map between \(m\) and \(q\) carries these neighborhoods to open endpoint regions. Together with the existing first-class theorem, all three physical classes are excluded there and on every corresponding logarithmic lift of \(a\).

## Local finiteness of the remaining target set

The earlier [canonical-extension argument](complex-gap-canonical-extension.md#infinitesimal-isolation) proves that each prescribed physical character is attained only at isolated \((q,h)\). The higher equations (12) impose \(x=3,y=1\); the Fricke relation then gives \(z=2\) or \(z=3\), so every solution is one of those isolated higher-character points.

For a compact \(K\subset\mathcal D\), (11) confines all these points to \(K\times\{|h|\le H(K,3)\}\). This is compact, and the zero set is closed. An infinite collection would have an accumulation point in that set, contradicting local isolation. Therefore

$$
\boxed{
\text{Only finitely many higher-target pairs }(m,h)
\text{ lie over any compact }K\subset\mathcal D.
}
\tag{14}
$$

In particular the projection of the target set to the modulus plane is closed and locally finite. Possible target moduli cannot accumulate on the excluded curves or anywhere else inside \(\mathcal D\). The statement still permits isolated targets elsewhere and sequences approaching the boundary.

The remaining problem is to exclude or construct those possible isolated nonconjugate target points. The period argument controls large spectral parameters and validates an open extension of the established exclusions; it does not determine the full central-trace image of a transmission eigenbranch.
