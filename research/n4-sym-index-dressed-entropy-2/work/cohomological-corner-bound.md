# Quantitative obstruction for a Koszul corner bound

Date: 2026-10-28. Status: analytic obstruction for a defined family of coefficient upper estimators; the original local entropy question remains unresolved. The entry was reread in full for this batch. No numerical calculation or independent review was performed.

Every coefficient upper estimator obtained from disjoint scalar-pair Koszul contractions has a corner cost at least

\[
(2+k)\epsilon\log(1/\epsilon)+O_{a,b,k}(\epsilon)
\quad\text{at}\quad
\alpha_\epsilon=(a,b,\epsilon,k\epsilon),
\qquad a,b>0,\quad k>-1.
\tag{1}
\]

The bound holds after optimizing both the pair matching and every admissible fugacity radius. The fixed gravitational comparison is at most \(2\pi\epsilon\sqrt{1+k}\). Thus this entire estimator family cannot yield the proposed strict corner upper bound for sufficiently small fixed \(\epsilon\).

A second result covers more general scalar-only Koszul complexes: the untouched vector tower forces their positive majorant pressure to grow at least linearly along the coupled tangent approach of the old positive-pressure criterion. Both results concern upper estimators. Neither is a lower bound on the original signed coefficients.

## Exact contraction family

Write the original physical radii as

\[
t=|x_1|,\qquad u=|x_2|,\qquad z=|x_3|,
\qquad p=|y|,\qquad q=\frac{tuz}{p},
\qquad 0<t,u,z,p,q<1.
\tag{2}
\]

The complete bosonic scalar derivative alphabet has weights

\[
b_{i,r,s}=x_i p^r q^s,
\qquad i=1,2,3,\quad r,s\ge0.
\]

At positive radii its total weight, and that of the negative letter alphabet, are

\[
B=\frac{t+u+z}{(1-p)(1-q)},
\qquad
F=\frac{tu+tz+uz}{(1-p)(1-q)}
+\frac p{1-p}+\frac q{1-q}.
\tag{3}
\]

Thus the exact signed letter is \(B-F\). The vector towers are included in \(F\).

Consider any collection of the regular two-matrix Koszul blocks used in the old [resolved-letter majorant](../../n4-sym-index-dressed-entropy/work/resolved-letter-majorant-35.md). A block pairs two distinct scalar derivative generators of weights \(b_i,b_j\), with an available odd relation of weight \(b_ib_j\). Its differential is \(d\Psi=XY-\kappa YX\), with generic \(\kappa\), and its cohomology is the even quantum-plane coordinate ring. Each scalar generator is used at most once and each selected odd generator is used at most once. All unselected odd generators are retained.

Let

\[
D=\sum_{\text{selected pairs }(i,j)}b_ib_j.
\tag{4}
\]

After this exact contraction and then forgetting the remaining parity, the positive gauge-invariant model has Adams coefficients

\[
a_m^{\mathrm{res}}=B_m+(-1)^{m+1}F_m
-2\mathbf 1_{m\ \mathrm{odd}}D_m.
\tag{5}
\]

Its original-coefficient norm bound is

\[
\sum_a|c_N(a)|X^a
\le C_{\mathrm{ab}}(X)Z_N^{\mathrm{res}}(X),
\tag{6}
\]

where the rank-independent factor \(C_{\mathrm{ab}}\) transfers the full-matrix construction to the specified \(SU(N)\) index. Equation (6), exact block regularity, and the positive gauge-integral representation are the imported results of the linked note. The estimates below apply to every admissible matching, not only its displayed grid.

## A universal first-mode obstruction

Disjointness alone implies

\[
2D\le\sum_{\text{used scalar generators }i}b_i^2
\le\sum_{\text{all scalar generators }i}b_i=B.
\tag{7}
\]

The first inequality is \(2b_ib_j\le b_i^2+b_j^2\); the second uses \(0<b_i<1\). All sums converge at every fixed strict radius tuple. Consequently

\[
\boxed{
a_1^{\mathrm{res}}=B+F-2D\ge F\ge tu+p+q.}
\tag{8}
\]

This inequality retains all derivative letters and is independent of rank and of the matching.

Let \(P_{\mathrm{res}}\) be the upper quadratic pressure of the positive model in (6). A one-mode eigenvalue density gives

\[
\boxed{
P_{\mathrm{res}}
\ge\frac{(a_1^{\mathrm{res}}-1)_+}{4}
\ge\frac{(tu+p+q-1)_+}{4}.}
\tag{9}
\]

For clarity, take \(\rho_h(\theta)=(1+2h\cos\theta)/(2\pi)\), with \(0<h<1/2\). Its only positive Fourier mode is \(\mu_1=h\). The normalized logarithmic Haar energy plus the positive-model action is therefore \((a_1^{\mathrm{res}}-1)h^2\). Integrating over small neighborhoods of its eigenangle quantiles costs only \(O(N\log N)\), and gives this lower rate for the positive integral. Sending \(h\uparrow1/2\), or using the uniform density when the coefficient is negative, proves (9). The strict-radius Fourier series is absolutely summable. No higher-mode sign is assumed: those modes vanish on the trial density.

## Optimized coefficient cost

For \(\alpha_\epsilon=(a,b,\epsilon,k\epsilon)\), the Cauchy cost at (2) is exactly

\[
\begin{aligned}
\ell(\alpha_\epsilon)
&=-a\log t-b\log u-\epsilon\log z-k\epsilon\log p\\
&=(a-\epsilon)\log(1/t)+(b-\epsilon)\log(1/u)
+\epsilon\bigl((1+k)\log(1/p)+\log(1/q)\bigr).
\end{aligned}
\tag{10}
\]

This uses the original balance relation \(z=pq/(tu)\). Suppose

\[
0<\epsilon<\frac12\min(a,b),
\qquad
\gamma=\min\left(\frac a2,\frac b2,\frac14\right)>0,
\qquad \delta=1-tu.
\tag{11}
\]

The first two terms of (10) are at least \(\min(a-\epsilon,b-\epsilon)\delta\), since \(-\log(tu)\ge1-tu\). Combining this with (9), and distinguishing \(\delta\le p+q\) from \(\delta\ge p+q\), yields

\[
\boxed{
\ell(\alpha_\epsilon)+P_{\mathrm{res}}
\ge\gamma(p+q)
+\epsilon\bigl((1+k)\log(1/p)+\log(1/q)\bigr).}
\tag{12}
\]

The rank-independent abelian factor has zero quadratic pressure and does not change this estimator cost.

Minimizing the right side over the larger independent domain \(0<p,q<1\) can only decrease it. For

\[
\epsilon<\frac{\gamma}{\max(1,1+k)},
\]

the minimizing values are \(p=(1+k)\epsilon/\gamma\), \(q=\epsilon/\gamma\). Hence every matching and every legal radius tuple satisfy

\[
\boxed{
\ell(\alpha_\epsilon)+P_{\mathrm{res}}
\ge (2+k)\epsilon\log(1/\epsilon)
+\epsilon\left[(2+k)(1+\log\gamma)
-(1+k)\log(1+k)\right].}
\tag{13}
\]

The bound therefore also holds for the infimum over those choices, and for any larger certified upper bound substituted for the exact positive-model pressure.

The unconditional geometric result in [corner-threshold.md](../../n4-sym-index-dressed-entropy/work/corner-threshold.md) is

\[
\widehat s_{\mathrm{dress}}(a,b,\epsilon,k\epsilon)
\le 2\pi\epsilon\sqrt{1+k},
\qquad
\widehat s_{\mathrm{dress}}
=2\pi\epsilon\sqrt{1+k}+O(\epsilon^{3/2}).
\tag{14}
\]

Since \(2+k>0\), (13) exceeds even the upper value in (14) for every sufficiently small fixed \(\epsilon\). This proves that optimizing the disjoint matrix-pair contraction cannot produce a strict corner counterexample. In particular, changing its derivative matching cannot convert its upper estimator to a linear \(C\epsilon\) law. This does not prove that the physical index has the logarithmic rate in (13).

## Broader scalar-only obstruction

There is a separate obstruction even when the scalar relations are allowed to share variables. Suppose a charge-preserving auxiliary Koszul differential keeps the scalar derivative generators closed and sends its odd relation generators to polynomials in those scalars. The pure vector generator of weight \(q^L\), \(L\ge1\), cannot have such an image.

Indeed, a nonconstant product of scalar derivative letters has weight

\[
x_1^{n_1}x_2^{n_2}x_3^{n_3}p^Rq^S,
\qquad n_i,R,S\ge0,\quad n_1+n_2+n_3>0.
\]

Equality with \(q^L\) in the original four-charge lattice would require

\[
n_i+S=L\quad(i=1,2,3),\qquad R-S=-L.
\tag{15}
\]

The second condition gives \(S\ge L\), while the first gives \(S\le L\). Hence \(S=L\), \(R=0\), and all \(n_i=0\), a contradiction. The same argument excludes a scalar polynomial of weight \(p^L\).

Thus the whole vector exterior algebra remains a tensor factor of such a complex. Its cohomology contains its tensor product with the nonzero scalar unit class. After parity is forgotten and gauge invariants are taken, the resulting positive model contains the vector-invariant partition function

\[
Z_N^{\mathrm{vec}}(q)
=\int_{SU(N)}dU\,
\exp\left[
\sum_{m\ge1}\frac{(-1)^{m+1}}m
\frac{q^m}{1-q^m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right].
\tag{16}
\]

The integrand is positive: for each vector level, its non-Cartan factors pair into \(|1+q^r z_i/z_j|^2\). Applying the same one-mode argument gives

\[
\boxed{
\liminf_N\frac1{N^2}\log Z_N^{\mathrm{vec}}(q)
\ge\frac14\left(\frac q{1-q}-1\right)_+.}
\tag{17}
\]

Along the coupled tangent approach in [corner-positive-pressure-criterion.md](../../n4-sym-index-dressed-entropy/work/corner-positive-pressure-criterion.md), one has \(q=e^{-c/\theta}\), with fixed \(0<c<\pi^2\). Then

\[
\frac14\left(\frac q{1-q}-1\right)
=\frac{\theta}{4c}-\frac38+O_c(\theta^{-1}).
\tag{18}
\]

The exact geometric surplus in that criterion is \(O(\theta^{-1})\). Therefore this broader scalar-only family cannot establish the required pressure estimate along that approach, independently of whether its scalar relations form a regular sequence. The ordinary cohomology may keep more states, which only increases the positive majorant.

Canceling finitely many vector levels does not cure this problem. If all levels through \(L\) are removed but the remaining tower is parity-forgotten, (17) becomes

\[
\liminf_N\frac1{N^2}\log Z_N^{\mathrm{vec},>L}(q)
\ge\frac14\left(\frac{q^{L+1}}{1-q}-1\right)_+.
\tag{19}
\]

To make this lower bound compatible with a pressure \(O(\theta^{-1})\), it is necessary that

\[
L+1\ge\frac{\theta}{c}
\left[\log\frac1{1-e^{-c/\theta}}-O(\theta^{-1})\right]
=\frac{\theta}{c}\log\frac\theta c+O_c(1).
\tag{20}
\]

Thus a fixed finite collection of additional vector cancellations is also insufficient for this limit.

## Where the needed cancellation remains

The positive growth in (17) is not a feature of the signed pure-vector index. Its complete signed integral is exactly

\[
\int_{SU(N)}dU\,
\exp\left[-\sum_{m\ge1}\frac1m
\frac{q^m}{1-q^m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right]=1.
\tag{21}
\]

This is the \(x=0\) specialization of the exact Macdonald reference identity in [cohomological-assembly.md](cohomological-assembly.md). The vector face is a legal boundary specialization of the original physical chamber. Equation (21) exhibits the complete cancellation that the scalar-only positive model loses.

A useful corner estimate must therefore retain the vector/current differential together with its scalar matter, or another exact signed assembly with equivalent effect. The bounds above do not rule out such a construction. They do rule out the disjoint scalar-pair family quantitatively throughout the small-charge corner, and the broader scalar-only family along the proposed coupled tangent approach. No new coefficient upper rate, gravitational mismatch, or nonreal trace lower pressure is obtained in this note.
