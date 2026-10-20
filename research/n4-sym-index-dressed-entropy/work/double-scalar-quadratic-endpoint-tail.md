# Quadratic endpoint Fourier tail

Date: 2026-10-20. A compact core with both vector Vandermondes retained has a Fourier tail of degree $\lceil m^2/2\rceil$. The degree comes from the zeros between variables approaching the same interval endpoint. For the physical Gaussian core its normalized scale is $(CM/|\ell|)^{\lceil m^2/2\rceil}$ with prefactor $\exp[mB+CN^2]$, where $mB$ is the inherited deterministic light and analytic-numerator allowance. The constant $C$ is independent of interval length and temperature; there is no additional $N^{m^2}$ loss. Pairing this tail with an admissible endpoint-fixed graph bow at height $(1+|\ell|/M)^{-1}$ permits pole degree $P=O(D^2)$ when $D\ll N$, at no quadratic regulator logarithm. This removes the linear Fourier-degree limitation of the earlier graph estimate. It does not supply the missing mixed-current deformation or cancel its capture periods. The deduction awaits independent review.

The original compact Fourier lift and contour strips are in [squashed-geronimus.md](squashed-geronimus.md). The graph deformation used conditionally below is [double-scalar-cauchy-graph.md](double-scalar-cauchy-graph.md). The physical two-orientation source and its retained rank are specified in [double-scalar-mixed-core-source.md](double-scalar-mixed-core-source.md).

## Analytic core statement

Let $I=[-R_-,R_+]$, $\zeta=e^{-i\theta}$, and $x_i=\zeta u_i$. Let $a>0$ be fixed, and assume a symmetric amplitude $H_m(u_1,\ldots,u_m)$ is holomorphic on a neighborhood of the product rectangle

$$
\mathcal R^m,
\qquad \mathcal R=\{u:-R_-\le\Re u\le R_+,\ |\Im u|\le a\},
\qquad \sup_{\mathcal R^m}|H_m|\le e^{A_m}.
\tag{1}
$$

The amplitude may be coupled in all its variables. Include its Gaussian, original regular source, light weights and analytic numerators in $H_m$. Its two vector Vandermondes are left explicit:

$$
V_b(x)=\prod_{i<j}2\sinh[\pi b(x_j-x_i)],
\qquad V_{1/b}(x)=\prod_{i<j}2\sinh[\pi(x_j-x_i)/b].
$$

Define the original product-contour Fourier integral

$$
U_m(\ell)=\frac1{m!}\int_{I^m}
 e^{-\pi i\ell\sum_i u_i}
 V_b(\zeta u)V_{1/b}(\zeta u)H_m(u)\,d^mu.
\tag{2}
$$

The transported factor $\zeta^m$ has unit modulus and can be restored without changing the estimates. Periods vary in the fixed compact neighborhood used by the core theorem. Put

$$
K_m=\left\lceil\frac{m^2}{2}\right\rceil.
$$

There are constants depending only on that period neighborhood, $I$, and $a$ such that

$$
\boxed{
|U_m(\ell)|\le
\exp[A_m+Cm^2]
\left(\frac{Cm}{|\ell|}\right)^{K_m},
\qquad |\ell|\ge Cm.
}
\tag{3}
$$

If $m\asymp M\asymp N$, $A_m\le C_\beta N^2$, and the prescribed pure reference has logarithmic modulus bounded in absolute value by $C M^2$, then

$$
\boxed{
\left|\frac{U_m(\ell)}{Z_{U,M,b}^{\infty}}\right|
\le \exp[C_\beta N^2]
\left(\frac{C_\beta M}{|\ell|}\right)^{K_m},
\qquad |\ell|\ge C_\beta M.
}
\tag{4}
$$

Constants in the generic corollary (4) may depend on the fixed temperature and geometric widths. They do not grow with $N,m,D$, or the scalar regulator. The factor $M^{K_m}$ is precisely inside the ratio in (4); there is no second power $N^{m^2}$ multiplying that ratio. This generic compact-supremum bound alone does **not** justify a temperature-independent Fourier cutoff. The physical strengthening (12) below is used for that purpose.

## Endpoint cluster calculation

Take $\ell>0$ and set $\lambda=\pi\ell$. Move each interval down by imaginary height $a$. The original interval equals its shifted horizontal segment plus the two oriented vertical endpoint curtains. In the $m$-fold product, retain all terms. A term has $s$ horizontal variables, $k$ left-curtain variables and $l$ right-curtain variables, with

$$
s+k+l=m.
\tag{5}
$$

Every horizontal variable supplies $e^{-a\lambda}$. Write curtain variables as $-R_--it_i$ or $R_+-it_i$, $0\le t_i\le a$. For two variables on the same curtain, the product of the two vector factors satisfies

$$
\left|2\sinh[\pi b\zeta(-i(t_i-t_j))]
\,2\sinh[\pi\zeta(-i(t_i-t_j))/b]\right|
\le C|t_i-t_j|^2.
\tag{6}
$$

All remaining vector factors are bounded on the fixed rectangle. Thus their combined loss is at most $e^{Cm^2}$, while the same-endpoint factors retain $|\Delta(t_{\rm left})|^2|\Delta(t_{\rm right})|^2$.

For $j\ge0$, with the empty integral equal to one,

$$
\int_{[0,\infty)^j}e^{-\lambda\sum_i t_i}\Delta(t)^2\,d^jt
=j!\prod_{h=0}^{j-1}(h!)^2\lambda^{-j^2}.
\tag{7}
$$

For a direct verification, Andréief reduces the left side to $j!$ times the determinant of moments $(p+q)!\lambda^{-p-q-1}$. Factoring $p!q!$ leaves the Pascal matrix $[\binom{p+q}{p}]$, whose determinant is one by its factorization as a lower Pascal matrix times its transpose. This proves (7), including its factorial normalization.

The original $1/m!$ in (2) cancels the contour-assignment multinomial, leaving $1/(s!k!l!)$. Applying (7) to both curtain groups therefore gives

$$
|U_m(\ell)|\le
 e^{A_m+Cm^2}
\sum_{s+k+l=m}
\frac{C_I^s}{s!}e^{-a\lambda s}
\frac{\prod_{h=0}^{k-1}(h!)^2
      \prod_{h=0}^{l-1}(h!)^2}
{\lambda^{k^2+l^2}}.
\tag{8}
$$

There is no factorial denominator omitted in this formula. Since $k,l\le m$,

$$
\prod_{h=0}^{k-1}(h!)^2\le m^{k^2},
\qquad
\prod_{h=0}^{l-1}(h!)^2\le m^{l^2}.
\tag{9}
$$

This is the origin of the natural rank scale in (3), rather than an extra rank-dependent prefactor.

Set $\tau=\lambda/m\ge1$. For fixed $s$,

$$
k^2+l^2\ge K_{m-s},\qquad
K_m-K_{m-s}\le ms.
\tag{10}
$$

Choose a fixed threshold $\tau_a$ so that $a\tau\ge\log\tau$ for all $\tau\ge\tau_a$. Then

$$
e^{-a\lambda s}=e^{-am\tau s}
\le\tau^{-ms}
\le\tau^{-(K_m-K_{m-s})}.
\tag{11}
$$

Every summand in (8) is consequently bounded by $C_I^s\tau^{-K_m}/s!$. Summing the at most $(m+1)^2$ triples and enlarging $C$ proves (3). For $\ell<0$, shift upward instead. This requires the other half of the same pole-free rectangle and gives the identical estimate.

Keeping only the all-curtain contribution already exposes the endpoint degree $k^2+(m-k)^2$. Equations (10)–(11) show that the horizontal pieces do not reduce the final degree: their exponential decay supplies the missing powers. No endpoint face has been discarded.

## Physical amplitude and filter

The needed product rectangle is the narrow physical tube of the **uncleared** shifted light weights, not their enlarged saddle box. After the two-orientation Cauchy expansion, the remaining $m\ge N-3D$ core variables have the strict shifted-mass margins described in mixed-core-source (4)–(6). Choose $a$ below those fixed margins. Every first-layer core–auxiliary pole then lies in the raw determinants, outside $H_m$; all retained shifted light weights are holomorphic on (1). The third family has a fixed positive pole margin. The other core and external analytic multipliers have the same property.

For the physical conclusion, do not bound the Gaussian and the long-interval vector growth separately by their compact suprema. At fixed original Gaussian source fields of norm $X$, the shifted light asymptotics and analytic numerator bound give, for $u_i=v_i+iy_i$ with $|y_i|\le a$,

$$
|H_m(u)|\le
\exp[mB+mX+CMm]
\exp[-cM\sum_i v_i^2],
\tag{12a}
$$

after making the flavor fraction $f/M$ sufficiently small. Here the Gaussian first supplies $-c_1M\sum v_i^2+CMm$, while the $f=O(D)$ light factors supply at most $Cf\sum v_i^2$ and their constant part $mB$. The latter is precisely the inherited deterministic allowance

$$
B=C\sum_{e=1}^f(1+|a_e|^2)+B_V,
$$

with $B_V$ the analytic-numerator bound. In particular, its possible $D L_1^2/\beta^2$ and $D/\beta$ dependence stays in $mB$ and is not used to choose a Fourier cutoff. The original modular quadratic source has been decoupled before any estimate; $mX$ retains its original fields and diagonal scalar.

For vector pairs not already used in the same-endpoint zeros (6), use the global bound

$$
|2\sinh[\pi b\zeta(u_i-u_j)]
\,2\sinh[\pi\zeta(u_i-u_j)/b]|
\le C e^{C(|v_i|+|v_j|)}.
$$

Their complete growth is at most $e^{Cm^2+C m\sum_i|v_i|}$. Completing this linear term against half the Gaussian in (12a) costs $Cm^3/M=O(M^2)$ and leaves a negative Gaussian. Each horizontal integral is then at most $C/\sqrt M$, independently of $R_\pm$. The curtain coordinates have fixed $v_i=\pm R_\pm$; their remaining Gaussian only improves the bound. Their same-endpoint zero estimate (6) is also independent of $R_\pm$.

Consequently the proof of (8)–(11) now has prefactor $\exp[mB+mX+CM^2]$ and $C^s$ in place of $C_I^s$, with constants independent of interval length. Dividing by the actual pure reference costs at most another $e^{CM^2}$. Integrating the original fields uses $\mathbb E e^{mX}\le C e^{C\epsilon_\beta m^2}$; for the fixed sufficiently small source norm this is again absorbed in $e^{CM^2}$. Thus the physical tail is

$$
\boxed{
\left|\frac{U_m(\ell)}{Z_{U,M,b}^{\infty}}\right|
\le \exp[mB+CM^2]
\left(\frac{CM}{|\ell|}\right)^{K_m},
\qquad |\ell|\ge CM.
}
\tag{12}
$$

Here $C$ depends on the fixed period neighborhood, pole-free scaled tube width, rank ratios, and an upper bound on the small original quadratic-source norm. It is independent of $\beta,R_\pm,N,D$, and the scalar regulator. The temperature and tangential-width dependence in the deterministic light/source estimates remains in $mB$. The high-Fourier use of $mX$ does not replace the sharper $O(D)X$ coefficient in the signed low-Fourier estimate.

This is a local compact-tube estimate with both vector zero sets retained. It is not a total-variation estimate of the full torus kernel or of the mixed external light interaction. Additional analytic raw/external factors may multiply (12) with their already established deterministic allowance; they are likewise kept outside the constant determining the Fourier cutoff.

The actual central filter is uniformly bounded on the same product rectangle. Include every raw and auxiliary slot among at most $3D$ exceptional physical coordinates. On the core rectangle their normalized collective coordinates satisfy

$$
|A_\pm|\le C(L_0+\beta+D/N).
\tag{13}
$$

Choose $L_0$, $\kappa$, and then $\beta$ so that $2r+r^2\le c_0/(2A_0)$ and the right side of (13) is at most $r$. The complex plateau estimate gives $|D_K(Q_N)|\le e^{-c_0K/2}$ and $|C_K(Q_N)|\le1+e^{-c_0K/2}$ pointwise on this tube. Hence the physical estimate (12) holds uniformly in $K$, with the corresponding exponentially small factor for the filter-removal difference. No polynomial coefficient norm of the high-degree filter is used.

The Fourier representation is performed before reconstructing the real affine trace. Its raw coordinates and the $m$ remaining coordinates initially range over independent real intervals, with the original trace in the real Fourier phase. A permitted raw contour bow is executed at fixed real $\ell$ on this product representation. This does not assert that an affine core section is holomorphic in complex raw marks. The integrable tail below is what permits the final Fourier reconstruction and its exchanges of integration.

## Rank-scaled graph bow

Suppose the remaining raw current admits an endpoint-fixed holomorphic deformation with the following quantitative properties. It has $v$ variables, total pole order $P$, total absolute real Fourier coefficient

$$
\Gamma=\sum_{j=1}^{v}|\alpha_j|,
\tag{14}
$$

and a bow parameter $0<\eta\le\eta_0$. Along the entire homotopy no pole is crossed; on the terminal bow every pole denominator has modulus at least $c\eta$. Its Jacobians and lengths have fixed bounds, and the source remains in a fixed product tube on which the analytic core estimate is uniform.

These properties are proved for the common-oriented bipartite graph with its endpoint margins in cauchy-graph (1)–(7). They are an additional geometric hypothesis for any completed mixed graph. Choose

$$
\boxed{\eta(\ell)=\frac{\eta_0}{1+|\ell|/M}.}
\tag{15}
$$

The Fourier modulus costs at most $e^{C\Gamma|\ell|\eta}\le e^{C\Gamma M}$, while the pole product costs $C^P(1+|\ell|/M)^P$. Thus the raw factor has the bound

$$
\boxed{
C^{P+v}e^{C\Gamma M}
(1+|\ell|/M)^P,
}
\tag{16}
$$

times its supplied holomorphic amplitude bound. If $\Gamma,v=O(D)$, the new exponential is $e^{O(ND)}$. There is no factor $M^P$. In particular, replacing (15) by the older scale $(1+|\ell|)^{-1}$ would unnecessarily manufacture precisely that forbidden rank power.

Formula (16) concerns the actual pole product with its given coefficient. If high orders arise from derivatives or from a residue expansion, its true coefficient and factorial normalization must still be retained. The normalized source-jet estimates in mixed-core-source (18) do not by themselves bound those external coefficients.

## Dense degree and Fourier integration

Assume the preceding graph deformation and physical source conditions, with $m\asymp M\asymp N$. Combining the physical tail (12) and (16), the high-Fourier integral outside $|\ell|\ge\Lambda M$, $\Lambda\ge\max(C,1)$, has upper bound

$$
\begin{aligned}
&\exp[mB+CM^2+C\Gamma M+C_{\rm geom}(P+v)]\,
C^{K_m}2^P M
\int_\Lambda^\infty t^{P-K_m}\,dt\\
&\qquad=
\exp[mB+CM^2+C\Gamma M+C_{\rm geom}(P+v)]
C^{K_m}2^P
\frac{M\Lambda^{P-K_m+1}}{K_m-P-1},
\end{aligned}
\tag{17}
$$

provided $P<K_m-1$. This uses $t=|\ell|/M$; a quadratic factor $P\log M$ never appears.

For any fixed $\vartheta<1$, suppose

$$
P\le\vartheta K_m-2.
\tag{18}
$$

Since $K_m\asymp M^2$, choose the fixed threshold $\Lambda$ sufficiently large using only the constant $C$ in (12), the fixed rank ratios, and $\vartheta$. The integral (17) is then at most

$$
\exp[mB+C\Gamma M+C_{\rm geom}(P+v)-cM^2],
\tag{19}
$$

or the same bound with any prescribed $-A M^2$ after enlarging that fixed threshold. Neither $B$ nor the geometry-dependent per-pole constant $C_{\rm geom}$ is absorbed by choosing $\Lambda$; their deterministic allowances remain explicit in (19), just as in the signed low-Fourier estimate. Thus the cutoff is independent of temperature, interval length, $N$, and the scalar regulators under the physical tube conditions. It can be chosen before the local saddle radius and source-width reserve in the original compact theorem. If $P\le C_0D^2$ and $m\ge N-3D$, condition (18) holds for sufficiently small fixed $D/N$.

On $|\ell|\le\Lambda M$, the same bow has a fixed positive minimum height. Its cost is only $e^{C\Gamma M+C_{\Lambda,\rm geom}(P+v)}$, namely $e^{O(ND)+O_\beta(D^2)}$ for the indicated degree. The remaining core may still be estimated by the signed fixed-FI finite-matrix bound, including its original Gaussian Fourier factor and source decoupling, as long as the supplied bowed amplitude satisfies that theorem's mass and numerator hypotheses. The fixed threshold and enlarged saddle/source constants must be selected in the original order of that theorem. This note supplies the high-Fourier improvement; it does not replace a missing low-Fourier signed-core interface by absolute values.

The resulting analytic rank condition is quadratic, $P<\lceil m^2/2\rceil-1$, in place of a condition comparing $P$ only with the number $m$ of analytic variables. A dense pole graph can therefore be analytically admissible at growing deficit without first reducing its degree to $O(D)$.

## Remaining mixed-current requirement

The endpoint zeros and the rank-scaled bow do not solve an opposite-prescription pinch. The actual completed mixed current must still supply an exact graph or more general contour deformation with its endpoint margins, capture periods, and coefficient mass. The product, two outgoing mixed walls, and the captured-square kernel cannot be dropped in obtaining that deformation. Nor does the tail estimate license continuation of a hard angular indicator or a complexified real trace.

What is proved here is the quadratic Fourier tail for a genuine retained analytic core, its physical coupled-source and filter applicability on the stated tube, and the absence of a $D^2\log N$ loss when it is paired with an admissible dense graph deformation at scale (15). Those analytic facts leave the mixed capture topology and external-current coefficient norm explicit.
