# Signed reduction with a retained regular-source tail

Date: 2026-10-28. Status: complete analytic reduction; no evaluation of the remaining signed assembly at the gravitational entropy. The entry and current report were reread in full before this continuation. No numerical search or independent review was performed.

## Result

The logarithmic cutoff from [the phase analysis](signed-phase.md) can be used in a reduction with an actual signed remainder. Keep the entire scalar reference and the regular modes below \(M_N\asymp\log N\). Expand the exponential of all remaining regular modes through

\[
K_N=\left\lceil cN^2/\log N\right\rceil
\]

insertions, keeping every retained insertion inside the signed Haar integral. For a sufficiently large fixed \(c\), the difference from the original index is exponentially small in every prescribed quadratic charge prefix and in the complete four-charge Gaussian norm, with any prescribed negative exponential rate. This retains the all-integer-rank limits and the add-one convention.

There is also an exact coefficient version. On transverse degree \(D=O(N^2)\), the full index is a sum over partitions with parts at least \(M_N\), total size at most \(D\), and length at most \(D/M_N\). There are \(\exp[O(N)]\) such partitions. After normalizing each adjoint-character insertion by \(N^2-1\), the aggregate coefficient norm of their external source factors is \(\exp[o(N^2)]\).

These results do not replace the index by the bare low-mode integral. The retained subextensive number of high-mode insertions can affect the signed pressure and can move charges by \(O(N^2)\). Their exact signed assembly remains part of the reduced target.

## Definition

Set \(n=N^2\), and use the original variables \((x,u,v,p)\), with \(q=xuv/p\). Define

\[
\chi_m(U)=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1,
\qquad
f_m=x^m+g_m,
\]
\[
g_m=(1-x^m)
\frac{u^m+v^m-u^mv^m-p^m-q^m+p^mq^m}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

All source functions in this note use these full physical expressions. In particular, each source mode preserves the same balance relation, and the \(-1\) in \(\chi_m\) retains the complete SU factor.

Let

\[
S_N(U)=\sum_{m\ge1}\frac{x^m}{m}\chi_m(U),
\qquad
H_{N,M}(U)=\sum_{m<M}\frac{g_m}{m}\chi_m(U),
\]
\[
R_{N,M}(U)=\sum_{m\ge M}\frac{g_m}{m}\chi_m(U).
\tag{2}
\]

The auxiliary retained-tail integral is

\[
\mathcal J_{N,M,K}
=\int_{SU(N)}dU\,e^{S_N+H_{N,M}}
\sum_{k=0}^{K}\frac{R_{N,M}^k}{k!}.
\tag{3}
\]

No individual gauge character, source order, or partition term has been replaced by its modulus in (3). The Taylor marker counts occurrences once; it does not undergo Adams substitution.

## Uniform signed remainder on the scalar contour

Fix \(\tau>0\) and \(0<t<1\). On the legal physical torus

\[
|x|=r_N=e^{-\tau/n},\qquad
|u|=|v|=|p|=t,\qquad |q|=r_Nt,
\tag{4}
\]

put

\[
D_t=\frac6{(1-t)^2},\qquad
\ell=-\log t,\qquad
B_t=-2D_t\log(1-t).
\]

The complete source estimates are

\[
|g_m|\le2D_tt^m,
\qquad
\sum_{m\ge1}\frac{|g_m|}{m}\le B_t,
\]
\[
|R_{N,M}(U)|\le
\eta_{N,M}:=\frac{2D_t(n-1)t^M}{M(1-t)}.
\tag{5}
\]

Choose \(M_N\ge2\) as the cutoff in (8) of [the phase note](signed-phase.md), enlarged to two if necessary. Then

\[
M_N=\frac{\log N}{\ell}+O_{t,\tau}(1),
\qquad
\eta_{N,M_N}=O_{t,\tau}(N/\log N).
\tag{6}
\]

The pure scalar factor has only subquadratic total variation on this contour. More explicitly,

\[
\int dU\,|e^{S_N(U)}|
\le\frac2{(r_N;r_N)_N},
\qquad
\log\frac2{(r_N;r_N)_N}=O_\tau(N\log N).
\tag{7}
\]

To obtain the first inequality, separate the singlet factor \(e^{-\sum x^m/m}=1-x\), bound its modulus by two, and replace \(\operatorname{Re}x^m\) by \(r_N^m\) in the remaining nonnegative \(|\operatorname{Tr}U^m|^2\) term. The pure-scalar unitary integral is \(1/(r_N;r_N)_N\), by the Cauchy identity and Haar orthogonality. The same identity applies to the ratio-dependent SU integrand. For the second inequality, use

\[
1-e^{-\tau j/n}\ge\frac{\tau j}{n+\tau j},
\qquad 1\le j\le N.
\]

The exact exponential-series remainder obeys

\[
\left|e^R-\sum_{k=0}^K\frac{R^k}{k!}\right|
\le e^{|R|}\frac{|R|^{K+1}}{(K+1)!}.
\]

Consequently, for the difference of the **signed** integrals,

\[
\boxed{
\sup_{\mathbb T^4}
|\mathcal I_N-\mathcal J_{N,M,K}|
\le\frac2{(r_N;r_N)_N}
e^{(n-1)B_t+\eta_{N,M}}
\frac{\eta_{N,M}^{K+1}}{(K+1)!}.
}
\tag{8}
\]

This bound is additive. Its factorial remainder, rather than a relative comparison of signed integrals, is what makes it useful.

For every fixed \(c>0\), set

\[
K_N=\left\lceil\frac{cn}{\log N}\right\rceil.
\tag{9}
\]

Equations (6)–(8), together with \((K+1)!\ge[(K+1)/e]^{K+1}\), give

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\sup_{\mathbb T^4}
|\mathcal I_N-\mathcal J_{N,M_N,K_N}|
\le B_t-c.
}
\tag{10}
\]

Indeed, \(\log(\eta_{N,M_N}/K_N)\le-\log N+O_{t,\tau,c}(1)\), so the logarithm of the factorial remainder is at most \(-cn+o(n)\). Every estimate is uniform in all four physical phases and holds through all sufficiently large integer ranks.

## Original coefficient window

Let \(e_N(a)\) be the coefficients of the difference in (10). Cauchy's inequality on (4) gives

\[
|e_N(a)|\le
\sup_{\mathbb T^4}|\mathcal I_N-\mathcal J_N|
\exp\left(\frac\tau n a_1+\ell d(a)\right),
\qquad
d(a)=a_2+a_3+a_4.
\tag{11}
\]

Both arrays are supported on the physical semigroup

\[
C\cap\mathbb Z^4
=\{a:a_i\ge0,\ a_i+a_4\ge0\ \text{for }i=1,2,3\}.
\]

On this cone, with \(h(a)=2\sum_i a_i+3a_4\),

\[
0\le a_1\le h(a)/2,
\qquad
0\le d(a)\le h(a)/2.
\tag{12}
\]

For example, the cone is generated by the three scalar monomials and \(p,q\), on each of which (12) holds; the inequalities then follow by addition. There are \(O(n^4)\) points with \(h(a)\le Hn\), for every fixed \(H\). Therefore

\[
\limsup_N\frac1n\log
\sum_{h(a)\le Hn}|e_N(a)|
\le B_t-c+\frac{H\ell}{2}.
\tag{13}
\]

Given \(H,A>0\), choosing \(c>B_t+H\ell/2+A\) makes the entire prefix error smaller than \(e^{-An+o(n)}\). Every fixed sufficiently small window about a specified intensive charge is contained in such a prefix. Thus replacing the index by (3), with this retained jet, preserves both original local rates. The error is bounded before taking either the rank limit or the shrinking-window limit.

## Complete Gaussian norm

For any coefficient array \(e\), define

\[
\mathfrak N_{N,\kappa,\alpha}(e)
=\left(\sum_{a\in\mathbb Z^4}|e(a)|^2
e^{-2\kappa|a-n\alpha|_2^2/n}\right)^{1/2}.
\]

Set \(\lambda_N=(\tau/n,\ell,\ell,\ell)\). Completing the square in (11) gives

\[
\mathfrak N_{N,\kappa,\alpha}(e_N)
\le\sup_{\mathbb T^4}|\mathcal I_N-\mathcal J_N|
\exp\left[n\lambda_N\cdot\alpha
+\frac{n|\lambda_N|_2^2}{4\kappa}\right]
\left(1+\sqrt{\frac{\pi n}{2\kappa}}\right)^2.
\tag{14}
\]

The sum was enlarged to the full lattice, so this bound controls the entire charge tail. It follows that

\[
\boxed{
\limsup_N\frac1n\log
\mathfrak N_{N,\kappa,\alpha}(e_N)
\le B_t-c+\ell d(\alpha)+\frac{3\ell^2}{4\kappa}.
}
\tag{15}
\]

The estimate is uniform for \(\alpha\) in any fixed compact set and \(\kappa\ge\kappa_0>0\). In particular, choosing

\[
c>B_t+\sup_{\alpha\in K}\ell d(\alpha)
+\frac{3\ell^2}{4\kappa_0}+A
\tag{16}
\]

makes the complete localized error exponentially small with rate at most \(-A\). Increase \(c\) to be positive if necessary.

The map \(v\mapsto\sqrt{1+\|v\|_2^2}\) is 1-Lipschitz. Equation (15) therefore preserves the Gaussian logarithmic rate with its add-one convention, including when that rate is zero. This establishes the requested signed remainder for the equivalent four-charge target in [the localization proof](four-charge-localization.md), not just a bound on a selected fugacity or one saddle action.

## Exact finite partition assembly

The preceding analytic jet retains all tail modes. On any fixed quadratic transverse prefix, it can instead be written as a finite, exact partition assembly.

Let \(\lambda=(1^{\nu_1}2^{\nu_2}\cdots)\), with

\[
z_\lambda=\prod_m m^{\nu_m}\nu_m!,
\quad |\lambda|=\sum_m m\nu_m,
\quad \ell(\lambda)=\sum_m\nu_m.
\]

For partitions with every part at least \(M\), put

\[
A_{N,\lambda}(U)
=\prod_m\left(\frac{\chi_m(U)}{n-1}\right)^{\nu_m},
\qquad
a_{N,\lambda}(X)
=\frac{(n-1)^{\ell(\lambda)}}{z_\lambda}
\prod_m g_m(X)^{\nu_m},
\]
\[
\mathcal W_{N,M,\lambda}(X)
=\int dU\,e^{S_N+H_{N,M}}A_{N,\lambda}(U).
\tag{17}
\]

On the original unitary cycle, \(|A_{N,\lambda}|\le1\). This inequality is not used to replace \(\mathcal W_{N,M,\lambda}\) by the uninserted signed integral.

Every monomial in \(g_m\) has transverse degree at least \(m\). The scalar reference has degree zero and the remaining sources have nonnegative degree. Expanding the exact tail exponential therefore gives, for the coefficient projection \(\mathsf P_{d\le D}\),

\[
\boxed{
\mathsf P_{d\le D}\mathcal I_N
=\mathsf P_{d\le D}
\sum_{\substack{\lambda:\min\lambda\ge M\\|\lambda|\le D}}
a_{N,\lambda}\mathcal W_{N,M,\lambda}.
}
\tag{18}
\]

The empty partition is included. This is a formal coefficient identity at each finite rank, preserving every original charge. The number of tail insertions is bounded by

\[
\ell(\lambda)\le D/M.
\tag{19}
\]

The number of partitions in (18) is at most

\[
(D+1)\exp\left(\pi\sqrt{2D/3}\right).
\tag{20}
\]

For completeness, the elementary partition bound follows from

\[
\log\prod_{j\ge1}(1-e^{-\beta j})^{-1}
=\sum_{k\ge1}\frac1{k(e^{\beta k}-1)}
\le\frac{\pi^2}{6\beta},
\]

and optimization in \(\beta\). At \(D=O(n)\) and \(M=M_N\), (19) is \(O(n/\log N)\) and (20) is \(\exp[O(N)]\).

## Aggregate source-factor cost

For a tail factor, let \(\|F\|_{d\le D}\) denote the sum of the absolute values of all its original four-variable coefficients of transverse degree at most \(D\). These sums are finite: each \(g_m\) has positive transverse degree, and its scalar degree is bounded at each fixed transverse degree.

For \(0<z<1\), direct expansion of (1), followed by the triangle inequality only for this external source factor, gives

\[
\sum_a|[X^a]g_m|z^{d(a)}
\le G_m(z)
:=\frac{2(4z^m+2z^{2m})}{(1-z^m)^2}.
\tag{21}
\]

This bound is taken after the physical substitution \(q=xuv/p\); possible collisions of original monomials only decrease the coefficient norm. Summing the partition weights gives

\[
\sum_{\substack{\lambda:\min\lambda\ge M\\|\lambda|\le D}}
\|a_{N,\lambda}\|_{d\le D}
\le z^{-D}
\exp\left[(n-1)\sum_{m\ge M}\frac{G_m(z)}m\right].
\tag{22}
\]

Choose \(z=M^{-1/M}\), for \(M\ge2\). Then \(z^m\le1/M\le1/2\) for \(m\ge M\), so \(G_m(z)\le48z^m\). Also

\[
\sum_{m\ge M}\frac{z^m}{m}
\le\frac1{M^2(1-z)}
\le\frac2{M\log M}.
\]

Thus

\[
\boxed{
\log\sum_{\substack{\lambda:\min\lambda\ge M\\|\lambda|\le D}}
\|a_{N,\lambda}\|_{d\le D}
\le\frac{D\log M}{M}
+\frac{96(n-1)}{M\log M}.
}
\tag{23}
\]

For \(D=O(n)\), any \(M\to\infty\) makes this cost \(o(n)\); the logarithmic cutoff yields the explicit cost \(O(n\log\log N/\log N)\).

The normalized insertions in (17) are essential for (23). Bounding each unnormalized character by \(n-1\) and then treating each ordered insertion separately loses the factorial and partition structure that produces this bound.

## Scope of the reduced target

Equations (10), (13), and (15) give a genuine exponentially small signed error after the tail jet is retained. Equation (18) is exact on every prescribed quadratic transverse prefix, and (23) controls the aggregate external source factor without an extensive entropy cost. These are alternatives for retaining the high-mode source, rather than assumptions that it is negligible.

Three features of the remaining problem matter.

* The complete sum of \(a_{N,\lambda}\mathcal W_{N,M,\lambda}\) remains signed. A large term is not a lower bound on the sum, despite the subexponential number of partitions.
* An external factor at \(d\le D\) can have scalar degree as large as \(2D\) and can shift the other index charges by \(O(D)\). Subexponential coefficient norm therefore does not make this a local convolution at the intensive-charge scale. The original four-charge extraction in (18) must be retained.
* A bounded insertion \(A_{N,\lambda}\) need not have a signed integral bounded by the uninserted signed integral. Any further reduction must control the whole inserted family or its exact assembly. Applying \(|A_{N,\lambda}|\le1\) before integration returns a modulus estimate and loses this information.

After the already established subtraction of subextensive *total* regular-source order, (19) also implies that every retained entropy-producing term in a quadratic charge prefix has extensive source order among the modes below \(M_N\). The tail has only a subextensive number of insertions, but it remains attached to that extensive head. This is compatible with the earlier source-order theorem and does not justify discarding the attached tail.

The next analytic object is therefore explicit: the completed low-mode Haar integral with the partition family of normalized adjoint insertions in (17), retaining its physical convolution. Its localized norm or a uniform signed bound could be inserted directly into the original entropy problem through (13)–(18). Neither such a bound at the gravitational target nor a lower-pressure estimate has been obtained here.
