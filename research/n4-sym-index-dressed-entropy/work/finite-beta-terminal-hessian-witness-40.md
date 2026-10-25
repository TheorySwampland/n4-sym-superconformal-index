# Negative real Hessian at the exact terminal mass contour

Date: 2026-10-25. Batch 40. The exact terminal positive-mass equilibrium has a bounded, even, zero-mass perturbation whose real energy second variation satisfies

\[
\boxed{\qquad Q(\nu)<-0.00719385174138417007.\qquad}
\tag{1}
\]

The perturbation preserves the trace constraint and is admissible with both signs. Thus positive real coercivity fails at this exact equilibrium of the complete conditional product. The computation includes the infinite product tail and the original regulator by qualitative continuation. It does not locate a crossing along the entire batch-39 path or determine the complex Schur complement.

The [script](finite-beta-terminal-hessian-witness-40.py), [node enclosure](finite-beta-terminal-hessian-node-40.json), and [aggregate certificate](finite-beta-terminal-hessian-witness-40.json) record the explicit perturbation and every numerical bound. Four single-thread interval calculations partition the finite quadrature. The aggregate verifies their contiguous coverage and their common node and engine hashes.

## Exact equilibrium and convention

Fix the endpoint

\[
b=0.7444828430811031-0.7302720623697617i.
\tag{2}
\]

The [endpoint continuation](finite-beta-linear-endpoint-continuation-39.md), [terminal CDF certificate](finite-beta-terminal-cdf-40.md), and [contour-transfer lemma](finite-beta-terminal-contour-transfer-40.md) establish an exact normalized conditional equilibrium at its corresponding source \(g_*\). Its angular support is parametrized by an odd holomorphic transport \(\chi\) from

\[
d\mu_{\rm sc}(x)=\frac2\pi\sqrt{1-x^2}\,dx,
\qquad -1\le x\le1.
\tag{3}
\]

The map is injective on a neighborhood of the filled ellipse \(E_r\), \(r=1.005\), and satisfies

\[
\operatorname{Re}\chi'>m=0.4671457380,
\qquad |\chi'|<M=2.639060173.
\tag{4}
\]

Let \(\mathcal P\) be the complete conditional pair factor, after removing the first regular Gaussian mode as in batch 39. Write its consistently continued logarithm as

\[
\log\mathcal P(\chi(x)-\chi(y))
=2\log(x-y)+K_\chi(x,y)+C,
\]

\[
K_\chi(x,y)=2\log D_\chi(x,y)+L_{\rm reg}(\chi(x)-\chi(y)),
\quad D_\chi(x,y)=\frac{\chi(x)-\chi(y)}{x-y},
\quad L_{\rm reg}(0)=0.
\tag{5}
\]

The diagonal divided difference is \(\chi'\). The irrelevant constant \(C\) vanishes against a zero-mass perturbation in both variables. For a real signed measure \(\nu\) in the mass parameter, define

\[
Q(\nu)=-\iint\operatorname{Re}\log\mathcal P(\chi(x)-\chi(y))\,d\nu(x)d\nu(y).
\tag{6}
\]

This is the second variation of the negative real conditional action. The real action itself has second variation \(-Q\). The one-body source contributes only linearly to a measure variation. The exact Euler–Lagrange identity makes that first variation vanish at (3).

## Admissible perturbation

Take

\[
q(x)=\sum_{j=1}^{15}c_jU_{2j}(x),
\qquad d\nu(x)=q(x)d\mu_{\rm sc}(x).
\tag{7}
\]

The fifteen real coefficients are the exact dyadic numbers represented by `bounded_variation_U_coefficient_exact_float` in the node certificate. A previous approximate eigenvector supplies this one fixed candidate; all acceptance bounds below are interval calculations for the explicitly stored polynomial.

Orthogonality gives \(\int q\,d\mu_{\rm sc}=0\). Since \(q\) is even and \(\chi\) is odd,

\[
\int\chi(x)q(x)\,d\mu_{\rm sc}(x)=0.
\tag{8}
\]

Thus both total mass and the angular trace constraint are preserved. The endpoint bound \(|U_n(x)|\le n+1\) on the real interval yields

\[
\|q\|_{[-1,1]}<76.108556115.
\tag{9}
\]

Consequently \((1+\varepsilon q)d\mu_{\rm sc}\) is a probability measure with density at least half the original density for

\[
|\varepsilon|\le0.0065695636013597668.
\tag{10}
\]

Put \(d\alpha(x)=dx/(\pi\sqrt{1-x^2})\). The identity \(2(1-x^2)U_n=T_n-T_{n+2}\) gives

\[
d\nu=\widetilde q\,d\alpha,
\qquad \widetilde q(x)=\sum_{j=1}^{16}d_{2j}T_{2j}(x),
\]

\[
d_2=c_1,\qquad d_{2j}=c_j-c_{j-1}\ (2\le j\le15),
\qquad d_{32}=-c_{15}.
\tag{11}
\]

This telescoping construction makes the perturbation bounded relative to semicircle mass, including at both endpoints. The universal logarithmic contribution is exact:

\[
-\iint2\log|x-y|\,d\nu(x)d\nu(y)
=\sum_{j=1}^{16}\frac{d_{2j}^2}{2j}
=0.9988823381072969377\ldots.
\tag{12}
\]

It remains to enclose the integral of \(\operatorname{Re}K_\chi\) against \(\widetilde q(x)\widetilde q(y)d\alpha(x)d\alpha(y)\).

## Complete physical kernel

Use

\[
\beta=\frac\pi{\sqrt{15}},\quad \gamma=\frac\pi5,
\quad \alpha_0=2\gamma,\quad p=e^{-\beta-i\gamma},\quad \zeta=e^{2i\gamma}.
\tag{13}
\]

The exact depth-one and depth-two factor exponents from the batch-39 force calculation are

\[
(e_{1,0},\ldots,e_{1,4})=(2,-2,-2,2,0),
\qquad(e_{2,0},\ldots,e_{2,4})=(2,-3,-4,4,1).
\tag{14}
\]

For \(z=p^m\), \(w=\zeta^m\), the remaining Fourier coefficient is

\[
c_m^{\rm tail}
=\frac{(1-w)(w^2-1)z^3[(4-2w^2)+(w^2-3)z]}
{m(1-z)^2}.
\tag{15}
\]

It vanishes when \(5\mid m\). The full normalized regular logarithm can therefore be evaluated on the fixed branch as

\[
\begin{aligned}
\operatorname{Re}L_{\rm reg}(d)
={}&2\log\left|\frac{\sin(d/2)}{d/2}\right|
-\log\left|1-\frac{\sin^2(d/2)}{\sin^2(\alpha_0/2)}\right|\\
&+\sum_{\ell=1}^{2}\sum_{s=0}^{4}
e_{\ell,s}\log\left|1+
\frac{2p^\ell\zeta^s(1-\cos d)}{(1-p^\ell\zeta^s)^2}\right|\\
&+\operatorname{Re}\left[
2\sum_{m\ge1}c_m^{\rm tail}(\cos(md)-1)
-2c_1(\cos d-1)\right],
\end{aligned}
\tag{16}
\]

where \(c_1\) is the exact first full regular coefficient already used by the endpoint-force engine. Factors with zero exponent are omitted. The apparent value at \(d=0\) is removable and equals zero. Formula (16) differentiates to the same full regular force, with the same first-mode subtraction.

The finite evaluation includes \(m\le64\). On the complete certified difference domain let

\[
\eta=|p|^3e^{Y_G},\qquad
C_p=\frac{8(6+4|p|)}{(1-|p|)^2},
\qquad Y_G=1.673781.
\tag{17}
\]

The omitted logarithmic tail is bounded by

\[
\frac{2C_p\eta^{65}}{65(1-\eta)}.
\tag{18}
\]

The aggregate multiplies (18) by the square of the finite quadrature's absolute weight norm. Its resulting error is less than \(4.111\times10^{-21}\). Thus the finite sum evaluates an enclosure for the complete physical product; it does not replace that product by a truncated model.

## Analytic quadrature bound

The CDF and mixed-homotopy certificates imply that normalized differences lie in the convex domain

\[
2E_{1.11}\cap\{|\operatorname{Im}z|\le2I\},
\qquad I<0.065706218115.
\tag{19}
\]

This domain contains zero. Along every straight segment from zero to a difference, the angular distances to the scalar, first vector, and second vector divisor pairs are respectively at least

\[
\Delta_s>0.7429289261,
\qquad \Delta_1>0.002042658832,
\qquad \Delta_2>0.1411297764.
\tag{20}
\]

The complete smooth force remainder is bounded by 599 on the enclosing batch-39 domain. The six explicit pole residues have total absolute weights 2, 4, and 4 in these three groups. Hence integration of the regular force gives

\[
|L_{\rm reg}(d)|
\le |b|(1.11+1/1.11)
\left(599+\frac2{\Delta_s}+\frac4{\Delta_1}+\frac4{\Delta_2}\right).
\tag{21}
\]

Convexity and (4) place every divided difference in the right half-plane, with modulus between \(m\) and \(M\). Thus

\[
|2\log D_\chi|\le
2\left(\max\{|\log m|,|\log M|\}+\frac\pi2\right).
\tag{22}
\]

Together these bounds give

\[
\|K_\chi\|_{E_r^2}<5432.893542774,
\qquad \|\widetilde q\|_{E_r}<2.981873320.
\tag{23}
\]

For complex arguments, the real kernel means its holomorphic reflection extension

\[
K_R(z,w)=\frac12\left(K_\chi(z,w)+
\overline{K_\chi(\bar z,\bar w)}\right).
\tag{24}
\]

The symmetric ellipse and (23) give the same bound for this extension. Therefore \(f=K_R\widetilde q\otimes\widetilde q\) is holomorphic on a neighborhood of \(E_r^2\), with \(\|f\|\le M_f\), where \(M_f\) is the product of the first bound in (23) and the square of the second.

At the \(N=2048\) Chebyshev–Gauss nodes

\[
x_j=\cos\frac{(2j+1)\pi}{2N},\qquad 0\le j<N,
\tag{25}
\]

only the Chebyshev indices divisible by \(2N\) alias to a nonzero mean. Bounding the two axis contributions and the double tail gives

\[
\left|\iint f\,d\alpha d\alpha
-\frac1{N^2}\sum_{i,j=0}^{N-1}f(x_i,x_j)\right|
\le\frac{4M_f r^{-2N}}{(1-r^{-2N})^2}
<0.000259346631257.
\tag{26}
\]

This is an analytic continuum error bound, not a comparison between two quadrature resolutions.

## Exact node enclosure and result

For node evaluation, the [density refinement](finite-beta-terminal-density-bootstrap-40.md) produces a degree-766 reference with

\[
\|A_*-A^{\rm refined}\|_{E_{1.11}}
<2.247353491\times10^{-9}.
\tag{27}
\]

It reuses the certified terminal infinite-dimensional inverse. At each positive node, an interval Newton calculation for the exact CDF equation, including (27), encloses the root within \(9.039412\times10^{-10}\) of its chosen center. Each enclosure lies in the corresponding previously proved global CDF uniqueness disk, with identification margin greater than \(0.0040646778\). Thus these are values of the same exact global transport \(\chi\).

The diagonal uses \(K_R(x_i,x_i)=2\log|\chi'(x_i)|\), since \(L_{\rm reg}(0)=0\). The derivative is enclosed directly by the exact CDF derivative formula, including the density error. No singular difference quotient is evaluated on the diagonal. Oddness of \(\chi\), evenness of \(\widetilde q\), and symmetry reduce the complete quadrature to

\[
\frac2{N^2}\sum_{0\le i\le j<N/2}
m_{ij}\widetilde q(x_i)\widetilde q(x_j)
\bigl[K_R(x_i,x_j)+K_R(x_i,-x_j)\bigr],
\quad m_{ii}=1,\quad m_{ij}=2\ (i<j).
\tag{28}
\]

Every summand is evaluated in 128-bit ball arithmetic. The four row ranges are \([0,137)\), \([137,300)\), \([300,512)\), and \([512,1024)\). The final aggregate gives:

| Quantity | Certified enclosure or bound |
| --- | ---: |
| Universal logarithmic energy | \(0.9988823381072969377\ldots\) |
| Finite regular-kernel integral | \([1.00634\pm4.47\times10^{-6}]\) |
| Energy before analytic errors | \([-0.00745\pm5.51\times10^{-6}]\) |
| Continuum quadrature error | \(<0.000259346631257\) |
| Complete product-tail error | \(<4.111\times10^{-21}\) |
| Final exact second variation | \(<-0.00719385174138417007\) |

The aggregate retains its unrounded interval endpoints when adding the errors; the displayed rounded intervals are for reading. Equations (6), (12), (26), and (28) prove (1).

All required transport, divisor, and negativity margins are strict. They therefore persist on a sufficiently small local endpoint and regulator neighborhood. In particular, after continuation of the equilibrium and mass contour, the original \(\delta_N=\beta/N^2\) has the same instability for all sufficiently large ranks. No explicit rank threshold is claimed, and this statement does not by itself construct a discrete finite-rank negative mode.

The exact terminal equilibrium cannot satisfy the positive real coercivity hypothesis used for the earlier stable core. It remains a regular exact conditional equilibrium, and its outer Gaussian stationarity was already excluded by the batch-39 residual. The complex Schur gap, transport along the entire connecting endpoint path, and the signed contribution of the full physical gauge cycle remain unresolved.

Reproduce the finite calculation after the existing terminal CDF and homotopy certificates with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-density-bootstrap-40.py --refine
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --prepare
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --start 0 --stop 137
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --start 137 --stop 300
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --start 300 --stop 512
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --start 512 --stop 1024
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-hessian-witness-40.py --aggregate
~~~
