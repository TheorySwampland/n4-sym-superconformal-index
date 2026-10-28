# Macroscopic joint collision and normal complexity

Date: 2026-10-28. Sixth analytic batch. Status: exact signed-sector exclusion and geometric support refinement, awaiting independent review. The unit entry was read in full. The universal dressed coefficient-window equality remains unresolved.

At the benchmark \(\alpha_*=(5,3,3,0)\), one actual subspace of the complete classical cohomology now carries every signed rate above \(6.071\). It is supported on a joint three-scalar eigenvalue point of multiplicity greater than \(N/14\), and its classes have closed representatives with more than \(N^2/10\) off-block factors for every block partition whose Levi color dimension is at most \(N^2/24\). The complete discarded coefficient array has local rate below \(6.071\) and full Gaussian rate below \(6.082\) for \(\kappa\ge16\), both below \(S_*=\pi\sqrt{15}/2\).

This improves the earlier collision cutoff \(N/180\) and the earlier normal-order band \(N^2/512,N^2/50\). The improvement comes from a sharp analytic alphabet bound and from retaining exterior generators in the actual cochain dimension. Joint support follows from a finite scalar projection cover. The two exclusions are combined by an exact intersection of cohomology subspaces; no compatibility of unrelated signed currents is presumed.

The signed entropy of the retained subspace is not evaluated. In particular, this note does not improve the existing upper bound for the complete benchmark coefficient array or supply a benchmark lower bound. No quantum survival of individual classical classes is assumed.

## Original finite complex

Use the exact relative complex and its cohomology

\[
C_N=C^\bullet\!\left(
\mathfrak{sl}_N[\mathbb C[z_+,z_-]\otimes
\Lambda(\theta_1,\theta_2,\theta_3)],
\mathfrak{sl}_N;\mathbb C\right),
\qquad H_N=H^\bullet(C_N).
\tag{1}
\]

The original four-charge coefficients obey

\[
c_N(a)=\operatorname{sdim}(H_N)_a,
\qquad j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{2}
\]

Every physical grade is finite. Equation (2), including the traceless adjoint and all derivative modes, is established in [signed-cohomology-complex.md](signed-cohomology-complex.md).

For a partition \(\lambda=(n_1,\ldots,n_k)\vdash N\), let \(H_\lambda\) be the complete relative cohomology of

\[
\mathfrak l_\lambda
=\mathfrak s(\mathfrak{gl}_{n_1}\oplus\cdots\oplus
\mathfrak{gl}_{n_k}),
\qquad
m_\lambda=\dim\mathfrak l_\lambda=\sum_i n_i^2-1.
\tag{3}
\]

Define the ordinary restriction kernel and its common image by

\[
K_{N,>M}
=\bigcap_{\substack{\lambda\vdash N\\\max\lambda\le M}}
\ker(H_N\longrightarrow H_\lambda),
\qquad
V_{N,\le M}=H_N/K_{N,>M}.
\tag{4}
\]

The [finite spectral-restriction theorem](torsion-finite-stratum.md) identifies (4) with scalar collision support while retaining every normal order, internal nilpotent direction, and gluing condition. Its complementary image embeds in the direct sum of the displayed ordinary Levi cohomologies. All dimension estimates below apply to this unlocalized finite-graded image. No localized Euler series is formed.

## Sharp one-color estimate

Let \(t=e^{-s}\), \(s>0\). For one color direction, the even and odd coefficient-generator series are

\[
b_{\mathrm e}(t)=\frac{3t^2+t^6}{(1-t^3)^2},
\qquad
b_{\mathrm o}(t)
=\frac{1+3t^4}{(1-t^3)^2}-1
=\frac{2t^3+3t^4-t^6}{(1-t^3)^2}.
\tag{5}
\]

The subtraction of one removes the constant current ghost. The ordinary total generator series is

\[
b(t)=b_{\mathrm e}(t)+b_{\mathrm o}(t)
=\frac{3t^2+2t^3+3t^4}{(1-t^3)^2},
\qquad
b(e^{-s})=\frac{6\cosh s+2}{4\sinh^2(3s/2)}.
\tag{6}
\]

The earlier \(10/s^2\) majorant can be replaced globally by

\[
\boxed{
b(e^{-s})\le\frac8{9s^2}-\frac13e^{-3s}
<\frac8{9s^2}.}
\tag{7}
\]

Here is a direct proof, without a small-\(s\) approximation. Put \(c=\cosh s\) and \(F=4c^2+4c+1\). The numerator of \(8/(9s^2)-b(e^{-s})\), over its positive denominator \(36s^2\sinh^2(3s/2)\), is

\[
\begin{aligned}
16(c-1)F-9s^2(6c+2)
&\ge
2s^2(c-1)(16c+5)+\frac23s^4F\\
&\ge27s^4.
\end{aligned}
\tag{8}
\]

The first inequality uses \(c-1\ge s^2/2+s^4/24\); the second uses \(c-1\ge s^2/2\), \(c\ge1\), and \(F\ge9\). Therefore the difference in (7) is at least

\[
\frac{3s^2}{4\sinh^2(3s/2)}
\ge\frac13e^{-3s},
\tag{9}
\]

using \(\sinh u\le ue^u\). The leading constant \(8/9\) is sharp as \(s\downarrow0\).

Replacing all exterior variables by polynomial variables gives the useful general bound

\[
\log Z(\beta)
\le\sum_{r\ge1}\frac{b(e^{-r\beta})}{r}
\le\frac{A}{\beta^2},
\qquad
A=\frac89\zeta(3).
\tag{10}
\]

Here \(Z(\beta)\) is the actual ordinary dimension generating function for one complete cochain color. Keeping the exterior variables improves (10) exactly:

\[
\log Z(\beta)
=\sum_{r\ge1}\frac{
b(e^{-r\beta})-b_{\mathrm o}(e^{-2r\beta})}{r}.
\tag{11}
\]

This follows from \(\log(1+t^d)=\log(1-t^{2d})-\log(1-t^d)\) for every odd generator. The subtracted series is positive; its signs are a device for bounding an ordinary dimension, not a replacement of the physical signed Euler coefficient.

Combining (7) and the first two terms of this positive subtraction gives

\[
\boxed{
\log Z(\beta)\le\Gamma(\beta):=
\frac{A}{\beta^2}
+\frac13\log(1-e^{-3\beta})
-b_{\mathrm o}(e^{-2\beta})
-\frac12b_{\mathrm o}(e^{-4\beta}).}
\tag{12}
\]

Every derivative mode and every exterior occupation remains accounted for in (11). The omitted terms only improve the upper bound.

## Complete small-block image

There are at most \(2^{N-1}\) partition types, and \(m_\lambda\le NM-1\) when \(\max\lambda\le M\). Taking invariant cohomology cannot increase the total cochain dimension. If

\[
v_{N,M}(a)=\operatorname{sdim}(V_{N,\le M})_a,
\tag{13}
\]

then (10) and (12) imply, respectively,

\[
\begin{aligned}
\sum_a|v_{N,M}(a)|e^{-\beta j(a)}
&\le2^{N-1}\exp\!\left[\frac{A(NM-1)}{\beta^2}\right],\\
\sum_a|v_{N,M}(a)|e^{-\beta j(a)}
&\le2^{N-1}\exp[(NM-1)\Gamma(\beta)].
\end{aligned}
\tag{14}
\]

These are complete charge-tail estimates for the actual error in the signed decomposition \(c_N=k_{N,M}+v_{N,M}\).

Optimizing the first bound in (14) on a physical prefix gives the particularly simple constant

\[
\boxed{
\sum_{j\le L}\dim(V_{N,\le M})_j
\le2^{N-1}
\exp\!\left[(6\zeta(3))^{1/3}(NM-1)^{1/3}L^{2/3}\right].}
\tag{15}
\]

Thus the original local-rate error for \(M_N/N\le\delta+o(1)\) has cap

\[
\inf_{\beta>0}\left[
\beta j(\alpha)+\frac{A\delta}{\beta^2}\right]_+
=\left[6\zeta(3)\delta\,j(\alpha)^2\right]^{1/3}
\tag{16}
\]

when \(j(\alpha)>0\). The complete Gaussian error has cap

\[
\boxed{
\inf_{\beta>0}\left[
\beta j(\alpha)+\delta\Gamma(\beta)
+\frac{21\beta^2}{4\kappa}\right]_+,}
\tag{17}
\]

or the same expression with \(\Gamma(\beta)\) replaced by \(A/\beta^2\).

For completeness, the last term uses

\[
\sup_{a\in\mathbb R^4}
\left\{\beta j(a)-\frac{\kappa}{N^2}|a-N^2\alpha|_2^2\right\}
=N^2\left[\beta j(\alpha)+\frac{21\beta^2}{4\kappa}\right].
\tag{18}
\]

The weighted \(\ell^1\) bound in (14) therefore bounds the entire weighted \(\ell^2\) norm; no Gaussian tail cutoff is used. For \(M_N=o(N)\), (15) and (18) recover equality of both original local rates and every fixed-\(\kappa\) Gaussian rate with those of the retained kernel.

## Evaluated benchmark cutoff

Set

\[
\beta=\frac2{11},\qquad
M_N=\max\{1,\lfloor N/14\rfloor\}.
\tag{19}
\]

The following short rational bounds evaluate (12):

\[
\zeta(3)
<\sum_{r=1}^6\frac1{r^3}+\frac2{169}
=\frac{4875823}{4056000}<\frac{1203}{1000}.
\tag{20}
\]

The tail estimate follows by integrating the convex function \(x^{-3}\) over the intervals centered at integers \(r\ge7\), starting at \(13/2\).

For \(u>1\), put \(y=(u-1)/(u+1)\). The positive expansion
\(\log u=2(y+y^3/3+y^5/5+\cdots)\) gives

\[
e^{-4/11}>\frac{25}{36},
\qquad e^{-6/11}>\frac47,
\qquad
\frac13\log\frac73>\frac{316}{1125}.
\tag{21}
\]

For the first inequality, the first two terms at \(u=36/25\) exceed \(4/11\) by \(6956/7490373\). For the second, the first term at \(u=7/4\) equals \(6/11\), and all remaining terms are positive. The last uses the first two terms at \(u=7/3\).

The series \(b_{\mathrm o}\) has positive coefficients. At \(r=25/36\), direct rational cross-multiplication gives

\[
b_{\mathrm o}(r)
=\frac{2732609375}{962922961}>\frac{2837}{1000},
\qquad
\frac12b_{\mathrm o}(r^2)
=\frac{253163506103515625}{1067172566599145006}
>\frac{237}{1000}.
\tag{22}
\]

Consequently

\[
\Gamma(2/11)
<
\frac{242}{9}\frac{1203}{1000}
-\frac{316}{1125}
-\frac{2837}{1000}
-\frac{237}{1000}
=\frac{65233}{2250}.
\tag{23}
\]

Since \(j(\alpha_*)=22\), the complete small-block image satisfies

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
L^V_{N,\epsilon}(\alpha_*)
\le4+\frac1{14}\frac{65233}{2250}
=\frac{27319}{4500}<6.071<S_*.}
\tag{24}
\]

Its complete Gaussian bound is

\[
\boxed{
\limsup_NG^V_{N,\kappa}(\alpha_*)
\le\frac{27319}{4500}+\frac{21}{121\kappa}
<6.082<S_*,\qquad\kappa\ge16.}
\tag{25}
\]

For an elementary strict comparison, \(\pi>6283/2000\) and \(\sqrt{15}>38729/10000\) give \(S_*>6.083357675\). No numerical approximation is needed in (20)–(25); the displayed decimals are rational bounds.

The simpler bound (10), without the exterior improvement, also permits \(M_N=\lfloor N/16\rfloor\) with the earlier cap \(4+121\zeta(3)/72<6.026\), and Gaussian cap below \(6.07\) for \(\kappa\ge4\). Equation (24) uses the larger collision cutoff.

## Joint scalar support

The companion [joint support proof](collision-rank-stratification.md) identifies an actual scalar subring of \(H_N\):

\[
\mathcal S_N=
\left[
\mathbb C[(\mathbb C^3)^N]/
\left(\sum_a z_{a,1},\sum_a z_{a,2},\sum_a z_{a,3}\right)
\right]^{S_N}.
\tag{26}
\]

The invariant commuting-scheme theorem identifies the pure-scalar cohomology with (26); the height-one boundaries are precisely the invariant commutator ideal. Independent derivative bookkeeping proves that imposing \(pq=x_1x_2x_3\) introduces no additional scalar boundary.

Let \(\mathcal Z_{N,>M}\) be the closed locus in the centered symmetric product where one joint point of \(\mathbb C^3\) has multiplicity greater than \(M\). Then

\[
\boxed{
K_{N,>M}
=\Gamma_{\mathcal Z_{N,>M}}H_N.}
\tag{27}
\]

An explicit finite family proves this support refinement: use
\(\Phi(t)=\Phi_1+t\Phi_2+t^2\Phi_3\) for
\(t=0,1,\ldots,N(N-1)\). A pair of distinct joint points has coincident projections for at most two values of \(t\). Hence one of these \(N(N-1)+1\) directions separates every distinct point of any length-\(N\) joint cycle. Intersecting the corresponding one-scalar supports gives exactly \(\mathcal Z_{N,>M}\). The elementwise finite ideal-power argument retains arbitrary module thickness and does not require finite generation of the full \(H_N\).

Thus (24) removes the full complement of cohomology supported on a joint point of multiplicity greater than \(N/14+O(1)\). It does not replace that cohomology by the reduced collision variety.

## Enlarged normal-order band

There is a second controlled quotient of the original finite complex. For a set partition \(\pi\), let \(J_\pi\) be the differential ideal generated by all off-block matrix coefficient variables. For a selected family \(\mathcal P_N\), put

\[
F_N=C_N\cap\bigcap_{\pi\in\mathcal P_N}J_\pi^{R_N+1},
\qquad Q_N=C_N/F_N.
\tag{28}
\]

The [thickened block proof](torsion-sector-bound.md) establishes this exact quotient, including every lower normal coupling and compatibility condition. The image in a standard target embeds in the unprojected block algebra with at most \(R_N\) normal factors. At most \(2^{N-1}\) standard composition targets suffice on the invariant source.

Let \(\delta_N=\max_\pi m_\pi/N^2\), \(\rho_N=R_N/N^2\), and \(0<z<1\). Replacing exterior variables by polynomial variables only for this bound, (7) gives

\[
\boxed{
\sum_a|\operatorname{sdim}(Q_N)_a|e^{-\beta j(a)}
\le2^{N-1}\exp\!\left[
N^2\left(
\frac{A(\delta_N+z)}{\beta^2}
+\rho_N\log(1/z)\right)\right].}
\tag{29}
\]

Indeed, the normal marker contributes \(z^r\) in the \(r\)-th plethystic term, and \(z^r\le z\). The off-block color dimension is at most \(N^2\). All normal derivative modes are retained.

Select

\[
\mathcal P_N=\{\pi:m_\pi\le N^2/24\},
\qquad R_N=\lfloor N^2/10\rfloor,
\qquad \beta=2/11,\quad z=1/400.
\tag{30}
\]

The family is nonempty for all sufficiently large \(N\). Since \(\log400<6\), (20) and (29) give

\[
\begin{aligned}
\lim_{\epsilon\downarrow0}\limsup_N
L^Q_{N,\epsilon}(\alpha_*)
&\le
4+\frac{242}{9}\frac{1203}{1000}
\left(\frac1{24}+\frac1{400}\right)+\frac35\\
&=\frac{10851613}{1800000}<6.029.
\end{aligned}
\tag{31}
\]

The complete Gaussian bound is therefore

\[
\boxed{
\limsup_NG^Q_{N,\kappa}(\alpha_*)
\le\frac{10851613}{1800000}+\frac{21}{121\kappa}
<6.073<S_*,\qquad\kappa\ge4.}
\tag{32}
\]

These are estimates of an actual additive signed cochain quotient. They do not assert that this quotient equals a geometric collision stratum.

## One combined cohomology remainder

Define an actual graded subspace of the original cohomology by

\[
\mathcal J_N
=K_{N,>M_N}
\cap\operatorname{im}\!\left[H^\bullet(F_N)
\longrightarrow H_N\right],
\tag{33}
\]

with (19), (28), and (30). The long exact sequence of
\(0\to F_N\to C_N\to Q_N\to0\) gives

\[
H_N/\operatorname{im}H^\bullet(F_N)
\hookrightarrow H^\bullet(Q_N).
\tag{34}
\]

For any two subspaces \(A,B\subset H\), the quotient
\(H/(A\cap B)\) embeds in \(H/A\oplus H/B\). Applied to (33),

\[
\boxed{
\dim(H_N/\mathcal J_N)_a
\le\dim(V_{N,\le M_N})_a+\dim H^\bullet(Q_N)_a
\le\dim(V_{N,\le M_N})_a+\dim(Q_N)_a.}
\tag{35}
\]

This is the required overlap control. It does not add independent signed sector contributions or assume that two unrelated projections commute.

Writing \(j_N(a)=\operatorname{sdim}(\mathcal J_N)_a\), the exact quotient sequence gives
\(c_N(a)=j_N(a)+e_N(a)\), where \(e_N\) is the signed coefficient of \(H_N/\mathcal J_N\). Equations (24), (25), (31), and (32) imply

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_NL^e_{N,\epsilon}(\alpha_*)<6.071,
\qquad
\limsup_NG^e_{N,\kappa}(\alpha_*)<6.082
\quad(\kappa\ge16).}
\tag{36}
\]

Every class in \(\mathcal J_N\) has both properties:

* It lies in cohomology supported on a joint three-scalar point of multiplicity greater than \(M_N\), with all nilpotent module thickness retained.
* It admits a closed representative in \(F_N\). Each monomial in that representative has more than \(R_N\) off-block factors for every allowed partition in (30). In the color graph, deleting at most \(R_N\) edge occurrences cannot reach any of the allowed block partitions.

The second statement is existence of such representatives, not a claim that no equivalent representative has lower complexity. The first is a support condition on the full cohomology module, not an identification of a color graph with an eigenvalue partition.

Since the error rates in (36) lie below \(S_*\), proving both benchmark local rates equal \(S_*\) for the original coefficient array is equivalent to proving that statement for \(j_N\). The triangle inequality gives this equivalence with the original added one and all integer ranks. It supplies no lower bound for \(j_N\).

## Derived-critical interpretation and its limit

The second companion, [collision-dt-identification.md](collision-dt-identification.md), identifies the derivative-free complex with coherent functions on the derived critical locus of

\[
W=\operatorname{Tr}X_1[X_2,X_3]
\quad\text{on}\quad[\mathfrak{sl}_N^3/SL_N].
\tag{37}
\]

The full original complex is its restricted double-jet/BV quotient, with the positive derivative-current ghosts retained. This is an exact identification of the coherent function complex; it is not an identification with ordinary vanishing-cycle cohomology, a framed DT partition function, or an unsigned BPS count.

The companion gives concrete tests of the distinction. Dropping the derivative modes changes the physical coefficient at \(a=(1,1,1,0)\) by one at every \(N\ge2\). The flavor action on the actual low-grade coherent cohomology is nontrivial, whereas the connected potential-preserving torus acts trivially on the corresponding ordinary topological vanishing-cycle cohomology. Cyclic framing also removes a stabilizer-antifield factor already visible in the rank-one comparison. Thus no standard purity or DT integrality statement has been transferred to the signed macroscopic kernel.

The joint support has codimension \(3M\), but its scalar base has only \(\exp[O_K(N\log N)]\) prefix growth. What remains uncontrolled is the number, normal thickness, and parity of scalar-module generators. The companion constructs finite modules supported at the punctual collision with arbitrarily prescribed quadratic signed rate, showing why support alone is insufficient. A useful next geometric result must control these actual generator multiplicities or their completed Euler imbalance.

## Source and scope

* [signed-cohomology-complex.md](signed-cohomology-complex.md) supplies the exact index/cohomology equality and original completion.
* [torsion-finite-stratum.md](torsion-finite-stratum.md) supplies the complete Levi restriction theorem and unlocalized common image.
* [torsion-sector-bound.md](torsion-sector-bound.md) supplies the finite normal-order ideal, quotient, and representative interpretation.
* [collision-rank-stratification.md](collision-rank-stratification.md) supplies the joint scalar ring, finite direction cover, and support identity. Its commuting-scheme input is pinned to Vaccarino and Procesi's primary theorems.
* [collision-dt-identification.md](collision-dt-identification.md) supplies the exact derived-critical interpretation and finite-grade no-substitution tests, with primary source versions recorded there.
* Equations (7), (12), (15), (23)–(25), (29)–(32), and the combined estimate (36) are the new evaluated bounds of this note. The rational certificates were checked by exact fraction arithmetic; no numerical search or unchanged proof rerun was used.

The retained signed macroscopic collision entropy remains open. All conclusions concern the specified original \(SU(N)\), four-charge completion and its signed Euler coefficients.
