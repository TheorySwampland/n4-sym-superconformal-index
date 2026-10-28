# Signed amplitude of the reflected covariant quotient

Date: 2026-10-28. Tenth analytic batch. Status: complete reflected and torsion-channel amplitudes and a wider pressure bound, awaiting independent review. The entry and ninth continuation were reread in full. No numerical calculation, report edit, or commit was performed.

The complete shifted torsion channel now has the evaluated signed amplitude
\[
\boxed{
D_N(e^{-z/N^2})\,\mathcal T_N
=\frac{z\bigl(e^{z\mathcal H}-1-z\mathcal H\bigr)}{N^2}
+O_{K,t_+}\!\left(\frac{\sqrt{\log(N+1)}}{N^{5/2}}\right).}
\tag{0}
\]
The domain and the convergent physical function \(\mathcal H\) are specified below. The leading factor is strictly positive on the explicit family \(z>0\), \(u=v=t\), \(p=-t\). Hence the entire torsion contribution is eventually nonzero there and has zero quadratic pressure.

The proof computes the complete reflected quotient to second order and compares it with the ordinary scalar reference at the same physical source. The original scalar denominator remains intact. A legal nested gauge contour and a uniform \(L^2\) bound control the complete Borel kernel; neither reference is replaced by an incorrect unit-torus expansion.

For
\[
x=e^{-z/N^2},\qquad
z\in K\Subset\{\operatorname{Re}z>0\},\qquad
|u|=|v|=|p|=t\le t_+<1,\qquad q=xuv/p,
\]
define the reflected quotient exactly as in the single Gauss-law cokernel:
\[
\mathcal S_N(X)
=\frac{x^{-1}}{D_N(x)}\mathcal H_N(x^{-1};X),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{1}
\]
Then
\[
\boxed{
\mathcal H_N(x^{-1};X)
=1+\frac zN\mathcal H(u,v,p)
+O_{K,t_+}\!\left(\frac{\sqrt{\log(N+1)}}{N^{3/2}}\right),}
\tag{2}
\]
where
\[
\mathcal H(u,v,p)
=\sum_{m\ge1}
\left[
1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-(uv/p)^m)}
\right].
\tag{3}
\]
Every transverse phase is allowed. The sum in (3) is uniformly convergent.

In particular, \(\mathcal S_N\) is eventually nonzero and has zero quadratic pressure on this family. The second-order calculation below strengthens (2) and gives (0). A separate reflected-only estimate reaches scalar arcs of width \(c/(128N)\) for a fixed \(c>0\), with zero upper pressure. Neither assertion controls a fixed nonzero scalar phase or the full coefficient window at either unresolved interior target.

## Physical source and prescribed reflection

Write
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m(x),\qquad
h_m(x)=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G_N=\sum_{m\ge1}\frac{g_m}{m}.
\tag{4}
\]
The auxiliary scalar-reference polynomial is
\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}[(s+g(X))\chi_{\rm adj}(U)].
\tag{5}
\]
At each fixed transverse degree it is polynomial in \(s\). Reflection changes only \(s\) in (5); the complete physical \(g(X)\), its scalar dependence, and \(pq=xuv\) remain fixed.

The exact Borel formula from [centralizer-orbit-resolution.md](centralizer-orbit-resolution.md) gives
\[
\mathcal H_N(s;X)
=\operatorname{CT}_{w}
\left[
R_N(s;w)\,e^{A_N(w)}
\right],
\tag{6}
\]
\[
R_N(s;w)
=\prod_{i<j}\frac{1-w_i/w_j}{1-s\,w_i/w_j},
\qquad
A_N(w)
=\sum_{m\ge1}\frac{g_m}{m}
\left(P_m(w)P_{-m}(w)-1\right),
\tag{7}
\]
with \(P_m(w)=\sum_iw_i^m\). The \(-1\) is the original \(SU(N)\) subtraction.

The positive-root expansion in (6) requires
\(|s\,w_i/w_j|<1\) for \(i<j\). At \(s=x^{-1}\), the ordinary unit gauge torus does not satisfy this requirement when \(|x|<1\). The nested contour below does.

## A legal contour with fixed total spread

Fix
\[
0<c\le\min\{1/4,-\tfrac14\log t_+\}.
\tag{8}
\]
Let \(n=N^2\), \(|z|\le Z\), and \(s=e^{z/n}\). On the gauge contour put
\[
w_i=\rho_i e^{i\theta_i},\qquad
\rho_i=\exp\!\left[
\frac cN\left(i-\frac{N+1}{2}\right)
\right].
\tag{9}
\]
The radii multiply to one, and their largest ratio is at most \(e^c\). For \(i<j\), with \(d=j-i\),
\[
|w_i/w_j|=e^{-cd/N},
\qquad
|s\,w_i/w_j|
\le e^{Z/N^2-cd/N}<1
\tag{10}
\]
once \(N>2Z/c\).

The source also converges on this entire contour. For example, if \(Z/N^2\le c\), then
\[
\frac{|g_m|}{m}e^{mc}
\le\frac Z{N^2}\,b_m,
\qquad
b_m=
\frac{6(t_+e^{3c})^m}
{(1-(t_+e^c)^m)^2}.
\tag{11}
\]
The series \(B=\sum_m b_m\) is finite by (8). This controls both derivative directions and all source modes.

At each fixed transverse degree, (6) is the exact formal constant term. Uniform source convergence on (9) then identifies its complete sum with that contour integral. No deformation through a scalar pair pole is used.

We integrate the \(\theta_i\) as independent uniform variables. All integrands depend only on their differences, so the redundant common angle contributes one. This is the same root-lattice constant term; it adds no abelian index factor.

## Complete Borel-kernel \(L^2\) bound

Let
\[
H_{N-1}=\sum_{d=1}^{N-1}\frac1d.
\]
For an edge \(i<j\), set \(a_d=e^{-cd/N}\) and define
\[
Y_{ij}
=\log\left|
\frac{1-a_de^{i(\theta_i-\theta_j)}}
{1-sa_de^{i(\theta_i-\theta_j)}}
\right|^2.
\tag{12}
\]
Both numerator and denominator have their zero outside the unit circle of the relative angle. Hence
\[
\mathbb E Y_{ij}=0.
\tag{13}
\]
The Fourier expansion and \(|s^m-1|\le m|s-1|\max(1,|s|)^{m-1}\) give
\[
\mathbb E Y_{ij}^2
=2\sum_{m\ge1}
\frac{|s^m-1|^2a_d^{2m}}{m^2}
\le\frac{16Z^2}{cN^3d},
\tag{14}
\]
for all sufficiently large \(N\), uniformly on \(|z|\le Z\). The same denominator clearance gives the one-sided bound
\[
Y_{ij}\le \frac{16Z}{cNd}.
\tag{15}
\]
For (14)–(15), put
\(b=cd/N-\max(\operatorname{Re}z,0)/N^2\ge cd/(2N)\), use
\(|s-1|\le2Z/N^2\), and use
\(1-e^{-2b}\ge b\), \(1-e^{-b}\ge b/2\).

Choose edge exponents
\[
p_{ij}=2(j-i)H_{N-1}.
\tag{16}
\]
At each vertex, the sum of the incident \(p_{ij}^{-1}\) is at most one. Thus Finner's fractional Hölder inequality applies to the edge functions. The inequality is stated, with its product-space hypotheses, in [Pelekis–Ramon–Wang, arXiv:1511.07204v1, Theorem 2.1](https://arxiv.org/html/1511.07204v1#S2.SS1), citing Finner's original result. It is applied here to functions of independent gauge angles, not to the original dependent eigenvalue measure.

For a centered real variable \(Y\le M\),
\[
\log\mathbb E e^{pY}
\le\frac{p^2}2e^{pM}\mathbb E Y^2.
\tag{17}
\]
This follows from
\(e^u-1-u\le u^2e^{\max(u,0)}/2\).
Combining (14)–(17) yields the explicit complete bound
\[
\boxed{
\|R_N(s;\rho e^{i\theta})\|_2^2
\le e^{\Lambda_N(Z)},\qquad
\Lambda_N(Z)=
\frac{8Z^2H_{N-1}}{cN}
\exp\!\left[\frac{32ZH_{N-1}}{cN}\right].}
\tag{18}
\]
Indeed, each edge contributes at most
\(16Z^2H_{N-1}e^{32ZH_{N-1}/(cN)}/(cN^3)\)
to the logarithm, and there are fewer than \(N^2/2\) edges.

The positive-root expansion has constant term one:
\[
\mathbb E R_N(s;\rho e^{i\theta})=1.
\tag{19}
\]
A nonzero nonnegative combination of positive roots cannot have total weight zero. Therefore
\[
\boxed{
\|R_N-1\|_2
\le\sqrt{e^{\Lambda_N(Z)}-1}
=O_{Z,c}\!\left(\sqrt{\frac{\log(N+1)}N}\right).}
\tag{20}
\]

This controls the whole correlated Borel product. Bounding each factor only by its maximum would lose the centered angular cancellation used in (13).

## Every physical mode in the source

For independent uniform angles and any complex numbers \(a_i\),
\[
\mathbb E\left|\sum_i a_ie^{im\theta_i}\right|^{2p}
\le p!\left(\sum_i|a_i|^2\right)^p.
\tag{21}
\]
The multinomial expansion proves (21) directly; it is uniform in the positive integer mode \(m\). Applying it to \(P_m\) and \(P_{-m}\), and then using Hölder, gives
\[
\|P_mP_{-m}-1\|_p
\le(p!)^{1/p}Ne^{mc}+1,
\qquad p=2,4,6.
\tag{22}
\]
The elementary supremum bound is
\(|P_mP_{-m}-1|\le N^2e^{mc}+1\).

Using (11) in the complete sum (7), one obtains
\[
\boxed{
\|A_N\|_\infty\le2BZ,\qquad
\|A_N\|_p\le C_pBZ/N,\quad p=2,4,6,}
\tag{23}
\]
where one may take \(C_p=(p!)^{1/p}+1\). No mode cutoff or Gaussian-field cutoff is involved.

The diagonal terms of \(P_mP_{-m}\) are exactly one, while all off-diagonal terms have mean zero. Hence
\[
\boxed{\mathbb E A_N=(N-1)G_N.}
\tag{24}
\]
The radial deformation does not change this identity.

## Evaluated reflected amplitude

By (6) and (19),
\[
\begin{aligned}
\mathcal H_N(x^{-1};X)
={}&1+(N-1)G_N\\
&+\mathbb E[(R_N-1)A_N]
+\mathbb E[R_N(e^{A_N}-1-A_N)].
\end{aligned}
\tag{25}
\]
Equations (18), (20), and (23) give
\[
\begin{aligned}
\left|\mathcal H_N(x^{-1};X)-1-(N-1)G_N\right|
\le{}&
\sqrt{e^{\Lambda_N(Z)}-1}\,
\frac{C_2BZ}{N}\\
&+\frac12e^{\Lambda_N(Z)/2+2BZ}
\left(\frac{C_4BZ}{N}\right)^2.
\end{aligned}
\tag{26}
\]
This is a relative signed estimate around one for the entire quotient numerator. For fixed \(Z\), its right side is
\(O_{Z,t_+}(\sqrt{\log(N+1)}/N^{3/2})\).

The physical dependence \(q=xuv/p\) gives
\[
G_N=\frac z{N^2}\mathcal H(u,v,p)+O_{Z,t_+}(N^{-4}),
\tag{27}
\]
by a uniformly convergent expansion of every mode in (4). Equations (25)–(27) prove (2). They retain the exact source signs and the full special-unitary subtraction.

Restoring the scalar denominator gives
\[
\boxed{
\mathcal S_N(X)
=\frac{x^{-1}}{D_N(x)}
\left[
1+\frac zN\mathcal H(u,v,p)
+O_{K,t_+}\!\left(
\frac{\sqrt{\log(N+1)}}{N^{3/2}}
\right)
\right].}
\tag{28}
\]
For \(K\Subset\{\operatorname{Re}z>0\}\), \(D_N(x)\ne0\), and the bracket is eventually nonzero uniformly. The exact normalization has
\[
D_N(e^{-z/N^2})
=N!\left(\frac z{N^2}\right)^{N-1}
e^{-z/4}[1+O_K(N^{-1})].
\tag{29}
\]
Thus the signed quotient itself has
\[
\boxed{
\mathcal S_N(X)
=\frac{e^{z/4}}{N!}
\left(\frac{N^2}{z}\right)^{N-1}
[1+O_{K,t_+}(N^{-1})].}
\tag{30}
\]
The integer power fixes the phase without a logarithmic branch choice. Its logarithmic modulus is \(O(N\log(N+1))\) in both directions, so its quadratic pressure is zero on this complete family.

## Exact linear source moment

To resolve the torsion contribution, use both reference signs
\[
s_\sigma=e^{\sigma z/N^2},\qquad \sigma\in\{-1,+1\},
\tag{30a}
\]
while keeping the physical \(x=e^{-z/N^2}\) and \(g(X)\) fixed. The same contour and bounds apply to both signs.

Define the complete one-mode scalar moment
\[
M_{N,m}(s)=\operatorname{CT}\!\left[
R_N(s;w)P_m(w)P_{-m}(w)
\right],
\qquad S_N(s)=\sum_{j=0}^{N-1}s^j.
\tag{30b}
\]
The normalized finite Hall–Littlewood norm is
\[
\mathfrak n_{N,\lambda}(s)
=\frac{(s;s)_N}
{(s;s)_{N-\ell(\lambda)}
\prod_{a\ge1}(s;s)_{m_a(\lambda)}}.
\tag{30c}
\]
This is the finite norm used in [extensive-trace.md](extensive-trace.md). Every expression in (30b) is polynomial in \(s\); the apparent singularities of (30c) at \(s=1\) are removable in the finite norm.

The Hall–Littlewood Cauchy identity and principal specialization give the one-cycle expansion
\[
p_m=\sum_{\lambda\vdash m}X_m^\lambda(s)P_\lambda,
\qquad
X_m^\lambda(s)
=s^{n(\lambda)}
\prod_{j=1}^{\ell(\lambda)-1}(1-s^{-j}).
\tag{30d}
\]
For completeness, the specialization is
\[
Q_\lambda\!\left[\frac{1-u}{1-s};s\right]
=s^{n(\lambda)}
\prod_{i=1}^{\ell(\lambda)}(1-us^{1-i}).
\]
Differentiate the Cauchy identity at \(u=1\) and take its homogeneous degree \(m\) to obtain (30d). The finite geometric specialization and the Cauchy identity are stated in [Van Peski, arXiv:2112.02147v2, Propositions 2.2–2.3](https://arxiv.org/html/2112.02147v2#S2); the displayed specialization is their polynomial continuation in \(u\).

Finite orthogonality consequently gives the exact signed identity
\[
M_{N,m}(s)
=\sum_{\substack{\lambda\vdash m\\\ell(\lambda)\le N}}
\bigl(X_m^\lambda(s)\bigr)^2\mathfrak n_{N,\lambda}(s).
\tag{30e}
\]
These are ordinary squares, not absolute squares. The one-row term is exactly \(S_N(s)\).

The rest can be bounded after summing every mode. Fix \(0<T<1\). For \(s=s_\sigma\), \(|z|\le Z\), and large \(N\), the inequalities
\[
\frac j2\le
\left|\frac{1-s^j}{1-s}\right|\le2j
\qquad(1\le j\le N)
\]
bound the length-\(\ell\) summands in (30e) by
\[
C_Z^{} C^\ell N^\ell|s-1|^{2\ell-2}
\frac{((\ell-1)!)^2}{\prod_a m_a(\lambda)!}
e^{2Z|\lambda|/N}.
\tag{30f}
\]
The partition sum is explicit:
\[
\sum_{\ell(\lambda)=\ell}
\frac{T^{|\lambda|}}{\prod_a m_a(\lambda)!}
=\frac1{\ell!}\left(\frac{T}{1-T}\right)^\ell.
\tag{30g}
\]
Absorb \(e^{2Z|\lambda|/N}\) by replacing \(T\) with a slightly larger fixed number below one. The ratio of successive length bounds, for \(2\le\ell<N\), is at most
\(C_{Z,T}N|s-1|^2\ell=O_{Z,T}(N^{-2})\).
The first retained length is two and has size \(O(N^2|s-1|^2)=O(N^{-2})\). Thus
\[
\boxed{
\sum_{m\ge1}T^m
|M_{N,m}(s_\sigma)-S_N(s_\sigma)|
=O_{Z,T}(N^{-2}).}
\tag{30h}
\]
This includes modes \(m\) of every size, not merely fixed \(m\).

Since \(|g_m|/m\le C_{Z,t_+}T^m/N^2\) for one fixed \(T<1\), (30h) evaluates the entire linear source term:
\[
\mathbb E[R_N(s_\sigma)A_N]
=G_N\bigl(S_N(s_\sigma)-1\bigr)+O(N^{-4}).
\tag{30i}
\]
Using
\[
S_N(s_\sigma)=N+\frac{\sigma z}{2}+O_Z(N^{-1})
\]
and (27) gives
\[
\boxed{
\mathbb E[R_N(s_\sigma)A_N]
=\frac{z\mathcal H}{N}
+\frac{-z\mathcal H+\sigma z^2\mathcal H/2}{N^2}
+O_{Z,t_+}(N^{-3}).}
\tag{30j}
\]

## Complete second-order amplitude

Put
\[
\mathcal J(u,v,p)=\sum_{m\ge1}\bigl(h_m(1)\bigr)^2,
\tag{30k}
\]
again an ordinary complex square. The uniform-angle covariance is exact:
\[
\mathbb E[
(P_mP_{-m}-1)(P_\ell P_{-\ell}-1)]
=(N-1)^2+\mathbf1_{m=\ell}N(N-1).
\tag{30l}
\]
Only opposite off-diagonal edges of the same mode survive in the additional term. Their radial factors cancel. Hence
\[
\mathbb E A_N^2
=(N-1)^2G_N^2
+N(N-1)\sum_m(g_m/m)^2
=\frac{z^2(\mathcal H^2+\mathcal J)}{N^2}
+O(N^{-3}).
\tag{30m}
\]

The replacement of \(R_N\) by one in this quadratic term is now small enough:
\[
|\mathbb E[(R_N-1)A_N^2]|
\le\|R_N-1\|_2\|A_N\|_4^2
=O\!\left(\frac{\sqrt{\log(N+1)}}{N^{5/2}}\right).
\tag{30n}
\]
The complete cubic Taylor remainder is bounded by
\[
\frac16e^{\|A_N\|_\infty}
\|R_N\|_2\|A_N\|_6^3=O(N^{-3}).
\tag{30o}
\]
Together with (30j), these estimates prove, for both signs and all transverse phases,
\[
\boxed{
\begin{aligned}
\mathcal H_N(s_\sigma;X)
={}&1+\frac{z\mathcal H}{N}\\
&+\frac{-z\mathcal H+
\tfrac12z^2(\mathcal H^2+\mathcal J+\sigma\mathcal H)}{N^2}
+O_{K,t_+}\!\left(
\frac{\sqrt{\log(N+1)}}{N^{5/2}}
\right).
\end{aligned}}
\tag{30p}
\]
For \(\sigma=-1\), this is the original normalized index \(D_N(x)I_N\). For \(\sigma=+1\), it is the reflected numerator. Thus the comparison uses the same contour proof and the same complete physical source on both sides.

## Evaluated entire torsion channel

Let \(\mathcal T_N=x^{-1}\operatorname{sch}H_Q(T_A)\) denote the complete shifted torsion channel in the single-operator cokernel. The exact decomposition from [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) and [gauss-law-degree-localization.md](gauss-law-degree-localization.md) is
\[
I_N=\mathcal E_N^{(1)}+\mathcal S_N+\mathcal T_N.
\tag{31}
\]
The ordinary reference in (30p) strengthens the previously evaluated [original unit-layer amplitude](small-source-signed-saddle.md) to the second order needed in (31).

The single-ghost factor is
\(\mathcal E_N^{(1)}=(1-x^{-1})\operatorname{sch}\mathscr B_N\).
Its full principal-slice cochain character satisfies
\[
D_N(x)\operatorname{sch}\mathscr B_N
=
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\left(
\sum_{i,j=0}^{N-1}x^{m(i-j)}-1
\right)
\right].
\tag{33}
\]
The linear term in the principal color sum cancels between \(i,j\). Therefore the logarithm in (33) equals \(z\mathcal H+O_{K,t_+}(N^{-2})\), with every mode summed. Since \(1-x^{-1}=-z/N^2+O_K(N^{-4})\),
\[
D_N(x)\mathcal E_N^{(1)}
=-\frac{ze^{z\mathcal H}}{N^2}
+O_{K,t_+}(N^{-4}).
\tag{34}
\]
In the reflected term one must additionally retain \(x^{-1}=1+z/N^2+O(N^{-4})\). Subtract both cases of (30p) and (34) in the exact identity (31):
\[
\boxed{
D_N(x)\mathcal T_N(X)
=\frac{z(e^{z\mathcal H}-1-z\mathcal H)}{N^2}
+O_{K,t_+}\!\left(
\frac{\sqrt{\log(N+1)}}{N^{5/2}}
\right).}
\tag{35}
\]

Every torsion source and scalar normal order is included in (35). It is a complete pointwise signed amplitude, not a positive norm for selected torsion strata. On any compact parameter family with
\[
|z(e^{z\mathcal H}-1-z\mathcal H)|\ge\varepsilon>0,
\tag{35a}
\]
it gives eventual nonvanishing and zero quadratic pressure for \(\mathcal T_N\), with relative error
\(O(\sqrt{\log(N+1)/N})\).

There is an explicit physical family satisfying this margin. Take
\[
z\in[z_-,z_+]\subset(0,\infty),\qquad
t\in[t_-,t_+]\subset(0,1),\qquad
u=v=t,\qquad p=-t,\qquad q=-xt.
\tag{35b}
\]
Then
\[
\mathcal H
=4\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{t^m}{(1+t^m)^2}>0,
\]
and
\[
z(e^{z\mathcal H}-1-z\mathcal H)
\ge
\frac{z_-^3}{2}
\left(\frac{4t_-}{(1+t_-)^2}\right)^2>0.
\tag{35c}
\]
All quantities in (35b) are real, and \(D_N(x)>0\). Thus the full shifted torsion channel is strictly positive for sufficiently large \(N\) on this family. Its prefactor is of order \(N^{-2}D_N(x)^{-1}\), which has zero \(N^2\) rate. This is not a positive microcanonical entropy or an extension of the original-index equality region.

## A wider zero-pressure arc

The explicit estimate (18) also gives a larger domain without claiming a relative amplitude. Fix \(\tau>0\), put
\[
x=e^{-\tau/N^2+i\theta},\qquad
|\theta|\le\frac{c}{128N},
\tag{36}
\]
and set \(z=\tau-iN^2\theta\). Then
\[
|z|\le Z_N=\tau+cN/128.
\]
For large \(N\), the nested contour remains legal and the source estimates hold. Equation (18) gives
\[
\Lambda_N(Z_N)=O_{\tau,c}(N^{5/4}\log(N+1))=o(N^2).
\tag{37}
\]
The source supremum is \(O_{t_+}(Z_N)=O(N)\), so
\[
|\mathcal H_N(x^{-1};X)|
\le\|R_N\|_2\,\|e^{A_N}\|_2
\le\exp[o(N^2)].
\tag{38}
\]
Finally,
\[
|D_N(x)|\ge D_N(e^{-\tau/N^2}),
\]
whose reciprocal has logarithm \(O_\tau(N\log N)\). Hence
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\sup_{\substack{|\theta|\le c/(128N)\\
\text{all transverse phases}}}
|\mathcal S_N(X)|\le0.}
\tag{39}
\]
An added-one pressure therefore equals zero on (36). Equation (39) is an upper estimate only; the relative nonzero amplitude (28) is established on compact \(z\)-sets.

## Scope and remaining phase

The nested-contour representation computes the prescribed reflected polynomial before the original \(D_N(x)^{-1}\) expansion. It avoids the invalid unit-torus substitution, and all source modes, scalar factors, and SU terms are retained. The second-order comparison evaluates the entire torsion channel and proves nonvanishing on (35b), rather than only expressing a covariant duality or bounding a selected stratum.

The compact amplitude and the wider arc both shrink with rank. They do not control the complement of the scalar phase circle and do not yield a new local coefficient entropy at \(\alpha_\star\) or \((5,3,3,0)\). In particular, the proof does not cover the unstable quarter-root family. For a fixed nonzero scalar phase, \(|s-1|\) is order one; the centered pair variance in (14) then loses the small \(N^{-3}\) scale that makes (18) effective.

The reflected quotient and deeper-supported torsion must still be combined or separately bounded on those remaining phases. The [torsion companion](cokernel-torsion-asymptotic.md) addresses actual support and bounded-pole block restriction, independently of the pointwise amplitude proved here.

No index-modulus lower bound, unproved contour incidence, change of the physical source, or omission of the scalar inverse is used in this result.
