# The actual phase path through the first join

Date: 2026-10-27. This note proves the path and Jacobian bounds used by [the first-join driver](one-nome-first-join-certificate-54.py). The path is the existing complete \(\psi_{47}\) cycle, including its transition on \([0.36,0.37]\), followed by \(\psi_{45}\). No constant-phase extrapolation is used beyond the completed [inner cover](one-nome-connected-inner-cover-54.md).

The path estimates are analytic. The [completed first-join certificate](one-nome-first-join-certificate-54.json) supplies the connected cover \([0.36,0.45]\): its 132 passing cells give a complete Gaussian gap greater than \(3/25\), rate at most \(-r^2\), and center Jacobian factor below \(9\). The final section applies the existing Gaussian theorem to those certified inputs.

## The smooth step

Define
\[
 \eta(t)=
 \begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
 \qquad
 s(t)=\frac{\eta(t)}{\eta(t)+\eta(1-t)}.
 \tag{1}
\]
Extend \(s\) by zero and one outside \([0,1]\). It is smooth, and all endpoint derivatives match the constant extensions.

For \(0<t<1\), set \(z=2t-1\). Then
\[
 s(t)=\frac12\left[1+\tanh\frac{2z}{1-z^2}\right],\qquad
 s'(t)=\frac{2(1+z^2)}{(1-z^2)^2}
       \operatorname{sech}^2\frac{2z}{1-z^2}.
 \tag{2}
\]
Since \(\cosh^2u=1+\sinh^2u\ge1+u^2\),
\[
 \cosh^2\frac{2z}{1-z^2}
 \ge\frac{(1+z^2)^2}{(1-z^2)^2}.
\]
Consequently
\[
 \boxed{0\le s'(t)\le\frac2{1+z^2}\le2.}
 \tag{3}
\]
This bound includes the endpoint limits. For
\(\chi(r)=s((r-0.36)/0.01)\), it gives \(0\le\chi'\le200\).

## Phase and speed on a panel

Let \(Y=49/100\),
\(\phi=\arctan(2/3)\),
\(s_0=\sin[-\tfrac12\arg(1-f_1)]\), and
\[
 k=\frac{4s_0^2}{Y^2},\qquad
 D(r)=(1-r^2)^2+kr^2,\qquad
 u(r)=\frac{s_0(1-r^2)}{\sqrt{D(r)}}.
\]
The original boundary-compatible phase is
\[
 \psi_{45}(r)=\arcsin u(r),\qquad
 u'(r)=-\frac{s_0kr(1+r^2)}{D(r)^{3/2}},
 \qquad
 \psi_{45}'(r)=\frac{u'(r)}{\sqrt{1-u(r)^2}}.
 \tag{4}
\]
All denominators are positive on the panels under consideration.

The actual phase is
\[
 \psi_{47}(r)=
 \begin{cases}
 \phi,&r\le0.36,\\
 (1-\chi(r))\phi+\chi(r)\psi_{45}(r),
                                      &0.36\le r\le0.37,\\
 \psi_{45}(r),&r\ge0.37.
 \end{cases}
 \tag{5}
\]
Thus on a blend panel \(I=[r_-,r_+]\subset[0.36,0.37]\),
\[
 \sup_I|\psi_{47}'|
 \le 200\sup_I|\psi_{45}-\phi|+\sup_I|\psi_{45}'|
 =:D_\psi.
 \tag{6}
\]
On a panel to its right use simply \(D_\psi=\sup_I|\psi_{45}'|\). Interval evaluation of (4) encloses both quantities in (6), without differentiating the exponentially flat step numerically.

Put \(c(r)=re^{i\psi_{47}(r)}\). Its exact speed is
\[
 |c'(r)|=|1+ir\psi_{47}'(r)|
             =\sqrt{1+r^2|\psi_{47}'(r)|^2}.
\]
Therefore
\[
 \boxed{
 \sup_I|c'|\le V_I:=\sqrt{1+r_+^2D_\psi^2},\qquad
 |c(r)-c(r_0)|\le h_{\rm pan}V_I,
 }
 \tag{7}
\]
where \(r_0=(r_-+r_+)/2\) and \(h_{\rm pan}=(r_+-r_-)/2\). The same proof applies to panels ending exactly at a join, since the phase is smooth there. A panel crossing \(0.37\) can be split at that point.

The driver first encloses \(V_I\), then rounds its upper endpoint outward to a scalar before using \(h_{\rm pan}V_I\). This supplies a single certified displacement radius for every point of the curved path.

## Height and the protected disk

The blend height is bounded by the constant-phase height. Here is an analytic phase-ordering check. The expression \(s_0/\sqrt{A+Bs_0^2}\) increases in \(s_0\), so \(0<s_0\le1\) gives
\[
 \sin\psi_{45}(r)
 \le\frac{1-r^2}{\sqrt{(1-r^2)^2+(2r/Y)^2}}.
\]
At \(r=9/25\), the exact rational inequality
\[
 9Y^2(1-r^2)^2<16r^2
\]
makes this upper bound smaller than \(2/\sqrt{13}=\sin\phi\). The bound decreases with \(r\), so \(\psi_{45}<\phi\) throughout the blend. Hence
\[
 \boxed{
 y(r)=\frac{2r\sin\psi_{47}(r)}{1-r^2}
 \le\frac{4r_+}{\sqrt{13}(1-r_+^2)}<0.48
 \quad(I\subset[0.36,0.37]).
 }
 \tag{8}
\]

On the original profile to the right, the exact height is
\[
 y_{45}(r)=
 \frac{Y}{\sqrt{1+\left(\frac{Y}{2s_0}\right)^2(r^{-1}-r)^2}}.
 \tag{9}
\]
It increases with \(r\in(0,1)\). Thus \(y_{45}(r_+)\) is a uniform panel bound and remains below \(Y<Y_*\), the full vector-nesting threshold.

A Harnack application also needs a protected **complex** disk around \(c(r_0)\). Its nesting bound is checked separately by the driver; a bound on the real radial path alone would not suffice. If the disk has radius \(R_{\rm ctl}\) and
\[
 \delta_I=h_{\rm pan}V_I<R_{\rm ctl},
\]
positivity and harmonicity of the full vector operator
\(B(c)=\tfrac12I-\operatorname{Re}V_p(c)\) give
\[
 \boxed{
 B(c(r))\ge\vartheta_I B(c(r_0)),\qquad
 \vartheta_I=\frac{R_{\rm ctl}-\delta_I}
                  {R_{\rm ctl}+\delta_I}>0.
 }
 \tag{10}
\]
This is the scalar Harnack inequality applied to every quadratic form, before removing mode one.

The analytic remainder operator, linear vector, and scalar vary by at most
\(\delta_I D_{\rm rem}\), \(\delta_I D_\tau\), and \(\delta_I D_S\), respectively, where the derivative bounds hold along the entire path. Through the blend these use the complex derivatives, including \(|S'(c)|\); the constant-phase directional scalar formula is not substituted there. Complete source and moment tails remain in the point data and derivative bounds, as in [the connected-annulus theorem](one-nome-connected-annulus-theorem-54.md).

## The same factor is the original center Jacobian

The exact center form on the transported cycle is
\[
 -\frac{da\wedge db}{2i}
 =r e^{2i\psi_{47}(r)}(1+ir\psi_{47}'(r))\,dr\,d\varphi.
 \tag{11}
\]
Its modulus on a panel is at most \(rV_I\,dr\,d\varphi\). Thus the speed factor used to enclose the operator path is also the factor required in the actual total-variation integral. The transition term is retained.

The completed [interval certificate](one-nome-first-join-certificate-54.json) covers \([0.36,0.45]\) with 132 cells, comprising 130 new cells and the two endpoint witnesses. Its outward bounds give
\[
 I-H\ge\frac3{25}I,\qquad
 \mathfrak R(c(r))\le-r^2,\qquad
 |1+ir\psi_{47}'(r)|<9
 \quad(0.36\le r\le0.45).
 \tag{12}
\]
The corresponding recorded margins are a gap at least \(0.124\), a normalized quadratic-rate lower bound above \(1.031\), and a Jacobian upper bound below \(8.245\). All physical-factor and moment tails are included in the certificate.

The completed inner cover supplies the stronger rate \(-2r^2\) through \(0.36\), and the origin certificate treats zero. The complete negative-quadratic/coarea theorem therefore gives, with one constant independent of \(r\) and \(N\),
\[
 \boxed{
 \int|\Phi_G(c(r),c(r);w)|\,d\sigma_N(w)
       \le C N^4e^{-N^2r^2},
 \qquad 0\le r\le0.45,\quad N\ge3.
 }
 \tag{13}
\]
Using the original center form (11), including the whole center angle, yields
\[
 \boxed{
 \operatorname{TV}(a\le r\le b)
 \le9\pi C N^2
       \left(e^{-N^2a^2}-e^{-N^2b^2}\right),
 \qquad 0\le a<b\le0.45.
 }
 \tag{14}
\]
This is a bound for the actual full-shape integral, not only the mean-field functional or a finite principal matrix.

The completed inner cover and the existing signed origin theorem give the normalized contribution through \(0.36\) as \(1+O(N^{-1})\). Equation (14) makes its addition through \(0.45\) exponentially small. Consequently
\[
 \boxed{
 R_N^{\le0.45}=1+O(N^{-1}),\qquad
 Z_N^{\le0.45}=C_{\rm st}^{-1}+O(N^{-1}),\qquad
 \mathcal I_N^{\le0.45}=(\mathcal C C_{\rm st})^{-1}+O(N^{-1}).
 }
 \tag{15}
\]
The constants \(C_{\rm st}\) and \(\mathcal C\), the positive coarea measure, and the exact signed center normalization are those recorded in the [normalization corollary](one-nome-connected-annulus-theorem-54.md). Their complex phases are retained. No fixed-radius Gaussian approximation is used for the join; its actual total variation is what permits the signed origin value to extend.

The exact outer contribution remains:
\[
 R_N=1+R_N^{>0.45}+O(N^{-1}).
 \tag{16}
\]
The connected first-join certificate does not discard or estimate this remaining region.
