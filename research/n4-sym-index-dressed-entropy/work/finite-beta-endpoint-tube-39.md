# Complete-force geometry on an endpoint tube

Date: 2026-10-25. Batch 39. A single Arb calculation certifies a common complex neighborhood of the full endpoint segment from the batch-36 reference to the batch-37 point beyond the observed real-coercivity crossing. The complete force is holomorphic on an endpoint tube of radius \(0.005\), with all six separated Cauchy branches retained. The smooth force has uniform majorant less than \(598.849723\). No equilibrium, force quadrature, or matrix inverse was recomputed for this geometry certificate.

The [script](finite-beta-endpoint-tube-39.py), [radius-0.002 certificate](finite-beta-endpoint-tube-39.json), and [radius-0.005 certificate](finite-beta-endpoint-tube-wide-39.json) use 160-bit complex ball arithmetic with one numeric thread. All endpoint decimals are interpreted as exact rationals. The two radii are the requested narrow tube and one additional wider trial; there is no parameter scan.

## Endpoint domain

Put

\[
b_0=0.8732287215143614-0.6160069996394419i,
\qquad
b_1=0.7444828430811031-0.7302720623697617i,
\]

\[
\mathcal B_d=\{b_0+t(b_1-b_0)+e:\ 0\le t\le1,\ |e|\le d\}.
\tag{1}
\]

Use the Bernstein ellipse \(E_r\), including its interior, with semiaxes

\[
A_r=\frac{r+r^{-1}}2,
\qquad B_r=\frac{r-r^{-1}}2.
\tag{2}
\]

The fixed radii are

\[
\rho=1.08,\qquad r_o=1.13,\qquad r_y=1.4,\qquad r_s=1.45.
\tag{3}
\]

The force is evaluated for \(x\in E_{r_o}\); the smooth density integral is analytic for \(y\in E_{r_y}\). Convexity and central symmetry give \((x-y)/2\in E_{r_y}\subset\operatorname{int}E_{r_s}\). Thus a uniform smooth-kernel bound on \(2bE_{r_s}\) controls every required force argument.

Split the segment in (1) into 64 equal pieces. Each piece has midpoint \(b_c\). Its radius-\(d\) enlargement is covered both by an axis-aligned complex interval and by the disk

\[
|b-b_c|\le r_c:=d+\frac{|b_1-b_0|}{128}.
\tag{4}
\]

The interval is used for the smooth-product estimates. The disk is used for the shifted Cauchy branches, where independent rectangular endpoint errors would lose unnecessary accuracy. Every minimum and maximum in the final certificate is computed by interval arithmetic; floating-point sorting does not determine a claimed lower bound.

## Physical force and branch margin

At zero regulator retain

\[
\beta=\frac\pi{\sqrt{15}},\quad \gamma=\frac\pi5,
\quad \alpha=2\gamma,\quad b_v=\gamma-i\beta,
\]

\[
p=e^{-\beta-i\gamma},\quad q=e^{2i\gamma},\quad
v=pq^2,\quad
c_1=\frac{(1-q)(v-p)(2-v-p)}{(1-p)^2}.
\tag{5}
\]

As in the [complete residual formula](finite-beta-one-cut-residual-enclosure-35.md), separate the diagonal Hilbert transform and the six poles

\[
(a,\operatorname{res}_a)
=(\pm\alpha,-1),\quad(\pm b_v,2),\quad(\pm2b_v,2).
\tag{6}
\]

For each pole and subsegment, the elementary reciprocal estimate gives

\[
\left|\frac ab-\frac a{b_c}\right|
\le\frac{|a|r_c}{|b_c|(|b_c|-r_c)}.
\tag{7}
\]

Consequently the certificate bounds

\[
\left|\operatorname{Im}\frac ab\right|-B_{r_o}
\ge
\left|\operatorname{Im}\frac a{b_c}\right|-B_{r_o}
-\frac{|a|r_c}{|b_c|(|b_c|-r_c)}.
\tag{8}
\]

Every right side is strictly positive. Therefore \(z=x-a/b\) stays in one open half-plane for \(x\in E_{r_o}\), and its physical Cauchy branch

\[
Q(z)=z-\sqrt{z^2-1},\qquad |Q(z)|<1,
\tag{9}
\]

remains holomorphic throughout the entire endpoint tube. The branch cannot switch on a different subsegment: (9) selects it uniquely and the subsegment domains overlap.

The rigorously rounded results are:

| Quantity | \(d=0.002\) | \(d=0.005\) |
| --- | ---: | ---: |
| Uniform upper bound for \(|b|\) | \(1.072459\) | \(1.076642\) |
| Uniform lower bound for \(|b|\) | \(1.038779\) | \(1.034537\) |
| Margin in (8), \(a=\pm\alpha\) | \(>0.55300305\) | \(>0.54966982\) |
| Margin in (8), \(a=\pm b_v\) | \(>0.00892551\) | \(>0.00606922\) |
| Margin in (8), \(a=\pm2b_v\) | \(>0.14037315\) | \(>0.13466057\) |

The first rectangular test at \(d=0.005\) did not certify the Cauchy margin. Replacing that enclosure by (7) proves the displayed positive margin at the same radius. This was enclosure loss, not a detected divisor crossing.

## Complete smooth product

Let

\[
r_0(z)=\cot(z/2)-2/z.
\tag{10}
\]

After the six Cauchy terms in (6) are removed, the smooth force is

\[
\begin{aligned}
R(d)={}&r_0(d)-\tfrac12r_0(d+\alpha)-\tfrac12r_0(d-\alpha)\\
&+\sum_{n=1}^2\bigl[r_0(d-nb_v)+r_0(d+nb_v)\bigr]
+2c_1\sin d\\
&-i\sum_{(a,e)}e\left[\frac{ae^{id}}{1-ae^{id}}-
\frac{ae^{-id}}{1-ae^{-id}}\right].
\end{aligned}
\tag{11}
\]

The complete grouped factor list in the last line is

\[
(a,e)=(p^n,2),\quad n\ge3,
\]

\[
(a,e)=(Ap^k,e_A(k+1)),\quad k\ge0,
\]

\[
(A,e_A)=
(v^2,1),\ (qv,2),\ (qp^2,1),\ (v,-2),\ (qp,-2).
\tag{12}
\]

This is the exact telescoped product, with every physical mode retained. The force is meromorphic before subtraction and holomorphic after subtraction on the certified domains.

For each endpoint interval define

\[
D=2|b|_{\mathrm{up}}A_{r_s},
\qquad
Y=2\sqrt{(|\operatorname{Im}b|_{\mathrm{up}}A_{r_s})^2
+(|\operatorname{Re}b|_{\mathrm{up}}B_{r_s})^2}.
\tag{13}
\]

Then \(|d|\le D\) and \(|\operatorname{Im}d|\le Y\) on \(2bE_{r_s}\). The cotangent partial fraction expansion gives

\[
\sup_{|z|\le r}|r_0(z)|
\le\frac{r}{6[1-(r/(2\pi))^2]},\qquad r<2\pi.
\tag{14}
\]

All arguments needed in (14), including \(D+2|b_v|\), remain strictly below \(2\pi\).

For a product factor with modulus \(|a|=e^{-n\beta}\), first use the geometric bound

\[
\left|\frac{ae^{\pm id}}{1-ae^{\pm id}}\right|
\le\frac{|a|e^Y}{1-|a|e^Y}
\quad\text{if }|a|e^Y<1.
\tag{15}
\]

When this estimate is insufficient, the script separates every logarithmic divisor

\[
d=\vartheta\gamma-in\beta+2\pi l
\tag{16}
\]

from \(2bE_{r_s}\). Dividing by \(2b\), the enclosing rectangle for \(E_{r_s}\) supplies a rigorous distance for \(-2\le l\le2\); all other lifts are bounded by the enclosing disk and the triangle inequality. If the resulting distance is \(d_{\min}>0\), then

\[
\left|\frac{ae^{\pm id}}{1-ae^{\pm id}}\right|
\le\frac\pi{2d_{\min}}e^{(Y+n\beta)/2}.
\tag{17}
\]

This follows from \(|\sin(z/2)|\ge\operatorname{dist}(z,2\pi\mathbb Z)/\pi\), after reducing the real part to \([-\pi,\pi]\). The factors requiring this explicit separation have \(d_{\min}>0.20551346\) on the narrow tube and \(d_{\min}>0.19805041\) on the wider tube. Factors handled by the early geometric estimate have \(|ae^{\pm id}|<0.9\), hence denominator modulus greater than \(0.1\). These are different bounds; the displayed Euclidean divisor distance is not asserted for every factor of the infinite product.

Combining (11)--(17), the exact head term, and a geometric product tail proves

\[
\boxed{\quad
\sup_{b\in\mathcal B_{0.002},\ d\in2bE_{1.45}}|R(d)|
<583.744933,
\quad
\sup_{b\in\mathcal B_{0.005},\ d\in2bE_{1.45}}|R(d)|
<598.849723.
\quad}
\tag{18}
\]

## Product and operator tail

For \(r=|p|\), \(E=e^Y\), and a product cutoff \(K\), the omitted pure-\(p\) force is bounded by

\[
\frac{4Er^{K+1}}{(1-r)(1-Er^{K+1})}.
\tag{19}
\]

Each base \((A,e_A)\) in (12) contributes at most

\[
\frac{2|e_A||A|E}{1-|A|Er^{K+1}}
\frac{r^{K+1}[(K+2)-(K+1)r]}{(1-r)^2}.
\tag{20}
\]

The script includes these tails first at \(K=20\) to certify (18), and then at \(K=48\) for later force evaluations. At cutoff 48, the complete omitted force is less than \(1.644\times10^{-14}\) on the narrow tube and \(1.655\times10^{-14}\) on the wider tube.

Write the force equation multiplied by \(b/2\) as

\[
\mathcal F(b,a,g)(x)=
\sum_{j\ge0}a_jT_{2j+1}(x)
+\sum_{j\ge0}a_jK_j(b,x)-bg\sin(bx),
\qquad a_0=2.
\tag{21}
\]

The total absolute residue in (6) is 10. Since \(|Q|<1\) and the mass of \(\sqrt{1-y^2}\,dy/\pi\) is \(1/2\), (18) gives

\[
\sup_{E_{r_o}}|K_j(b,\cdot)|
\le5+\frac{B M_R(2j+1)}4,
\qquad B=\sup_{\mathcal B_d}|b|.
\tag{22}
\]

Here \(M_R\) denotes the corresponding bound in (18). The source column has the independent uniform bound

\[
\sup_{\mathcal B_d,E_{r_o}}|b\sin(bx)|
<\begin{cases}1.428463,&d=0.002,\\1.437565,&d=0.005.
\end{cases}
\tag{23}
\]

For odd Chebyshev coefficients and output norm \(\sum_{l\ge0}|f_l|\rho^{2l}\), the analytic coefficient factor is

\[
C_Y=\frac{2}{r_o[1-(\rho/r_o)^2]}<20.452489.
\tag{24}
\]

Dividing each input column by its weight \(\rho^{2j}\), all unrepresented inputs \(j\ge J\) therefore satisfy the operator-tail estimate

\[
\boxed{\quad
\sup_{j\ge J}\frac{\|K_j(b,\cdot)\|_Y}{\rho^{2j}}
\le C_Y\frac{5+B M_R(2J+1)/4}{\rho^{2J}},\qquad J\ge6.
\quad}
\tag{25}
\]

The right side decreases with \(J\): the ratio \((2J+3)/(2J+1)\) is below \(\rho^2\) from this point onward. The useful certified values are:

| First unrepresented input \(J\) | \(d=0.002\) | \(d=0.005\) |
| ---: | ---: | ---: |
| 64 | \(<21.764389\) | \(<22.414467\) |
| 96 | \(<0.236352\) | \(<0.243412\) |
| 128 | \(<0.002284524\) | \(<0.002352769\) |
| 160 | \(<0.000020713\) | \(<0.000021332\) |

These are raw compact-operator tail bounds. A preconditioned inverse argument must account for its preconditioner norm and represented-column defect separately.

For a second-kind Gauss--Chebyshev rule with \(n_y\) nodes, the smooth part of input column \(j\), divided by its input weight, has sample error at most

\[
\frac{BM_R(2j+1)}{1-1/r_y}
\left(\frac{r_y}{\rho}\right)^{2j}r_y^{-2n_y}.
\tag{26}
\]

The product truncation adds at most \(B(2j+1)\operatorname{Tail}_{48}/(4\rho^{2j})\). For example, the wider tube gives a quadrature error below \(8.613\times10^{-30}\) for \(j=95,n_y=192\), and below \(3.710\times10^{-41}\) for \(j=127,n_y=256\). No quadrature values were computed to obtain these analytic error bounds.

## Holomorphic linear family and regulator

The strict branch margins, complete smooth-product separation, and normally convergent tail show that the compact part of (21) is jointly holomorphic in \(b\) and \(x\) on an open neighborhood of the stated closed tube. Equation (25) makes its map from the weighted density space to the weighted force space compact, uniformly in \(b\). The source column is holomorphic and finite rank. Thus at fixed \(b\), (21) is a holomorphic linear operator family in \((a_j)_{j\ge1}\) and \(g\), with an exact fixed normalization \(a_0=2\).

At every center on the real endpoint segment, the radius-\(d\) Cauchy estimate also gives

\[
\|\partial_b^nK_j(b,\cdot)\|_Y
\le\frac{n!C_Y}{d^n}
\left[5+\frac{BM_R(2j+1)}4\right].
\tag{27}
\]

The analogous estimate applies to the source column using (23). These coarse derivative bounds are available without an endpoint Newton system; sharper preconditioned differences can still be used for an inverse certificate.

For the original regulator, replace \(q\) by \(q_\delta=e^{2i\gamma-\delta}\), \(v\) by \(v_\delta=pe^{4i\gamma+\delta/2}\), and the scalar poles by \(\pm(\alpha+i\delta)\). The vector poles stay fixed. Compactness of the certified endpoint tube, strict margins, and uniform convergence of the full product imply a common complex \(\delta\)-neighborhood of zero in which the same holomorphic-family conclusion holds, after slightly weakening the constants. This establishes a qualitative collar containing \(\delta_N=\beta/N^2\) for all sufficiently large ranks. No explicit regulator radius or threshold rank is claimed.

The remaining task is a validated inverse and continuation for this linear density/source family, followed by regularity and signed-cycle control. Geometry and compactness alone do not supply that inverse or solve the outer stationary equation.

Reproduce the two certificates with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-endpoint-tube-39.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-endpoint-tube-39.py --radius 0.005 --output finite-beta-endpoint-tube-wide-39.json
~~~
