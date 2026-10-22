# Core with a fixed marked fraction

Date: 2026-10-22. The physical mixed marked-core estimate extends to every fixed positive fraction of original trace marks. The unmarked central population may then be macroscopic. Its size does not become a light-flavor count or a source-field coefficient. Constants depend on the chosen marked fraction. An exact Gaussian calculation also identifies why this result cannot be continued uniformly to a vanishing marked fraction: the residual two-Fourier Gaussian widths grow, even when their saddle locations remain in a bounded physical box.

The starting current, normalization, source, and actual contour hypotheses are those of [physical core with a marked subset](double-scalar-mixed-mark-physical-core.md). The finite-symbol, source-corner, and true boundary-row estimates are those of [compact light core](squashed-geronimus.md) and [cleared contour core](double-scalar-cleared-contour-core.md). This deduction does not construct a missing contour completion or remove an inherited boundary. It awaits independent review.

## Exact Gaussian at arbitrary marked rank

Let \(r\ge1\), \(h\ge0\), \(n=r+h\), and \(M>0\). Set
\[
q=M-n,\qquad k=M-h=r+q.
\tag{1}
\]
The actual original trace is \(\sum_{i=1}^r x_i=0\). Keep the physical Gaussian
\[
\exp\!\left[-\pi iM\sum_{a=1}^{n}w_a^2
+\pi i\left(\sum_{a=1}^{n}w_a\right)^2\right],
\tag{2}
\]
the original coarea \(\sqrt r\), the normalization \(1/(r!h!)\), and both vector determinants. An inherited affine linear term and external scalar stay in the physical source and its stated allowance.

For \(\rho_a=(n+1-2a)/2\) and subsets \(I,J\) of size \(r\), write
\[
R_I=\sum_{a\in I}\rho_a,\quad R_J=\sum_{a\in J}\rho_a,
\qquad S_{I,J}=bR_I+b^{-1}R_J.
\]
The sharp elementary subset bound is
\[
|R_I|,|R_J|\le\frac{rh}{2}.
\tag{3}
\]
It follows by summing the largest \(r\) centered indices. It remains useful when \(r\) is small and \(h\) is close to \(n\).

For \(k>0\), the two Fourier saddles and their exact contracted multiplier are
\[
\begin{gathered}
L_A^*=-\frac{2iS_{I,J}}r,\qquad
L_B^*=-\frac{2iS_{I,J}}k,\qquad
\Delta L^*=-\frac{2iqS_{I,J}}{rk},\\
\exp\!\left[\frac{\pi iqS_{I,J}^2}{Mrk}\right].
\end{gathered}
\tag{4}
\]
These formulas use the total-trace square in (2). Deleting that square changes both the saddle and its charge dependence.

Let \(\delta_b=|\operatorname{Im}b^2|+|\operatorname{Im}b^{-2}|\). Since \(2R_IR_J\) is real, (3) gives
\[
\log\left|\exp\!\left[\frac{\pi iqS_{I,J}^2}{Mrk}\right]\right|
\le\frac{\pi\delta_b|q|rh^2}{4M k}.
\tag{5}
\]
For \(q\ge0\), \(r/k\le1\), so this is at most \(C\delta_b Mq\) when \(n\asymp M\). For \(q<0\) and \(r\ge2|q|\), it is at most \(C\delta_b M|q|\). The estimate is not uniform in \(r/k\) when \(q<0\) and \(k\) is small.

For completeness, put
\[
P_{ab}=M^{-1/2}e^{-2\pi i\rho_a\rho_b/M},\quad
E_n=\exp\!\left[-\frac{\pi i(b^2+b^{-2})}{M}
\frac{n(n^2-1)}{12}\right].
\]
Let \(\mathscr L\) be the signed Laplace sum of
\(\det P_{I,J}\det P_{I^c,J^c}\) times the multiplier in (4). The exact whole-line Gaussian calculation, for \(k>0\), gives
\[
\frac{\mathcal J^{\rm Gauss}_{r,h}}{Z_{SU,M,b}^{\infty}}
=\sqrt{\frac Mk}\,
e^{-\pi i(n-M)/4}\frac{E_n}{E_M}
\frac{\mathscr L}{\det P_M},
\qquad \det P_M=e^{-\pi iM(M-1)/4}.
\tag{6}
\]
No possibly singular rank-\(n\) determinant is divided out. The exterior Cauchy--Schwarz bound is still
\[
\sum_{I,J}|\det P_{I,J}\det P_{I^c,J^c}|
\le\binom nr\left(\frac nM\right)^{n/2}.
\tag{7}
\]
At \(q=0\), (6) reduces exactly to \(\binom Mr\sqrt{M/r}\), with no subset-phase loss.

When \(k<0\), the nondegenerate formal Fresnel calculation has the same multiplier with its signed \(k\), the denominator \(\sqrt{|k|}\), and one additional phase \(i\). At \(k=0\), the unmarked mean is a zero mode and that whole-line Gaussian formula is unavailable. The original compact integral is nevertheless defined. None of these formal whole-line calculations replaces a finite-arc estimate in the regimes where its Gaussian deformation has not been justified.

## Fixed-fraction theorem

Fix \(\eta>0\). Assume
\[
M\asymp n\asymp N,\qquad
r\ge\eta N,\qquad
|q|\le\frac r2,
\tag{8}
\]
and retain the same actual marked and completed unmarked paths as in mixed-mark-physical-core. In particular, retain their true endpoints and connectors, their pole guards, the common clearing row space, and the original physical Fourier trace. Let \(f\) be the light-flavor count, \(d=O(f)\) the common clearing degree, \(B\) the inherited deterministic symbol allowance, \(X=F+G\) the original source-field norm, and \(R\) the actual scaled interval bound. The flavor fraction is sufficiently small, with threshold allowed to depend on \(\eta\).

For the physical inherited linear factor \(e^{2\pi CT}\), retain \(|C|=O(f/\beta)\) and the exact coupled affine scalar below. Choose the active fraction so that \(f/N\ll\eta L_1\), where \(L_1\) is the fixed physical central width. The resulting affine saddle has real physical displacement \(O(f/(\eta N))\) and normal displacement \(O(\beta f/(\eta N))\), so the enlarged analytic box contains it. This is a condition on the cleared saddle construction; the true original endpoints and all of their connectors are still present.

The signed compact current then satisfies
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal J_{r,h}}{Z_{SU,M,b}^{\infty}}\right|
\le{}&\log\binom nr+nB+C_\eta Md
+C_\eta\delta_bM|q|+C_\eta|q|+C_\eta q^2\\
&+C_\eta n|q|R^2
+C_\eta(1+F^2+G^2)
+C_\eta(d+|q|)X.
\end{aligned}
}
\tag{9}
\]
The conservative common-mean allowance \(n|q|R^2\) is displayed. The nonnegative-\(q\) refinement of [active family source](double-scalar-active-family-source.md), equations (10)--(12), can be retained when its physical damping-line hypotheses hold. Equation (9) displays the allowance before adding the affine factor, unless that factor has already been included in \(B\). Its exact coupled-contraction multiplier is
\[
\exp\!\left[\frac{2\pi iCS_{I,J}}{r+q}
-\frac{\pi i hC^2}{r+q}\right].
\tag{9a}
\]
Apply the physical affine bound of active-family-source (12a)--(12c) to this multiplier once. Since \(r+q\ge\eta N/2\), that bound has only the corresponding \(C_\eta Nf\), \(C_\eta f^2/\beta^2\), and allocated far-action allowances. No factor proportional to \(Nh\) is introduced. The common source reserve is enlarged for the same affine saddle before its Fourier estimate is applied.

The parameter order is essential: fix \(\eta\), then the Fourier cutoff, enlarged symbol box and source-width reserve, and finally take the temperature sufficiently small. In a physical application the unused modular analytic width is of order \(1/\beta\), so it contains any fixed reserve chosen in this order. Equation (9) is not uniform as \(\eta\downarrow0\).

## Low-Fourier source proof

From (3), (4), and \(k\ge r/2\),
\[
\frac{|L_A^*|}{M}\le C\frac hM,\qquad
\frac{|L_B^*|}{M}\le C\frac{rh}{kM}\le C\frac hM,
\qquad
|\Delta L^*|\le C_\eta|q|.
\tag{10}
\]
Thus both physical saddle translations lie in one fixed box even if \(h\) is macroscopic. A small value of \(h/N\) was sufficient for the old box, but it is unnecessary after that fixed box and its analytic reserve are enlarged. This concerns the cleared analytic symbol; no original path endpoint is moved without its connector.

The Gaussian fluctuations after the two squares are completed have widths
\[
\sqrt{M/r},\qquad \sqrt{M/k}.
\tag{11}
\]
They are bounded by constants depending on \(\eta\). Their opposite damping rotations therefore have the same bounded normalized Gaussian integral after reserving a sufficiently large fixed source width.

Factor the common cyclic source matrices from the entire two-measure pencil before taking its marked coefficient. Strip the common Fourier translation first. The only wrapped-index displacement is the relative one in (10), while the bounded fluctuations in (11) are integrated with their Gaussian factors. The periodic-corner estimate gives
\[
C_\eta(1+F^2+G^2+q^2)+C_\eta|q|X.
\tag{12}
\]
The uncleared boundary rows still occupy the common \(O(d)\) row space and cost \(C_\eta Md+C_\eta dX\) on their actual paths. Increasing the central population creates no new such row.

The subset-dependent symbol can be parametrized by \(R_I/(Mr)\) and \(R_J/(Mr)\), both lying in a fixed real square. The extra coefficient \(r/k\) in its second saddle is bounded. The same fixed holomorphic neighborhood and Fourier extension used in the marked-core proof apply. Equations (5)--(7) then give the binomial normalization and the \(C_\eta\delta_bM|q|\) allowance. This proves the low-Fourier part of (9), including all source and factorial factors.

## Actual Fourier tail

For the high original Fourier parameter, retain the original finite marked path and the entire completed unmarked path. Their endpoint curtains are included in the product expansion. The rank-one Gaussian remains intact. As in the original marked-core proof, a common damping shift gives the possible mean allowance \(C n|q|R^2\), while the relative Gaussian absorbs vector growth with cost \(CN^2\).

Only the marked variables supply the original Fourier damping. If at least half of them lie on shifted roofs, that damping has size \(e^{-c|\ell|r}\). Otherwise at least \(r/2\) marked variables lie on endpoint curtains. Keeping both vector zeros within each marked endpoint cluster gives a Laplace degree at least \(cr^2\), with the natural scale \(N/|\ell|\). Unmarked endpoint factors remain in the amplitude and do not reduce this degree. Since
\[
r\ge\eta N,\qquad r^2\ge\eta^2N^2,
\tag{13}
\]
a fixed cutoff \(|\ell|\ge\Lambda_\eta N\) absorbs the \(CN^2\) vector allowance. It also absorbs the temporary \(nX\) tail bound by the same Gaussian-field completion as the original proof. The inherited \(nB\) and \(n|q|R^2\) allowances remain explicit; they are not absorbed by choosing the cutoff.

Every true endpoint curtain stays in this estimate. An internal angular seam can be canceled only by the existing full-source matching identity. No vanishing original mark is assigned to an auxiliary slot, and no broad loop with uncontrolled original Fourier growth is introduced. These observations complete the passage from the low-Fourier bound to the actual current in (9), under its stated contour hypotheses.

## Physical active-degree consequence

Decouple the original full-\(N\) quadratic modular source before row exposure and the marked split. Suppose \(e\) physical slots remain exceptional, \(d+|q|=O(e)\), and its original field expectation satisfies
\[
\mathbb E e^{C_\eta X^2+tX}
\le C_\eta e^{C_\eta\epsilon_\beta(1+t^2)}.
\tag{14}
\]
The exceptional slots add \(eX\), so (9) costs only \(C_\eta\epsilon_\beta(1+e^2)\) after this expectation. The large common unmarked population adds neither \(hX\) nor \(Nh\). The original collective filter still uses all \(N\) physical slots and its original \(N^2\) denominator.

In particular, if \(e=O(f)\), a physical far action \(-cNf/\beta^2\) is compared with the same deterministic terms as before, now with constants depending on \(\eta\): \(C_\eta NfL_1^2/\beta^2\), the retained affine allowance, \(C_\eta Nf/\beta\), \(C_\eta Nf\), \(C_\eta f^2/\beta^2\), and coefficient entropy. The binomial factor is at most \(2^n\). For \(f\ge1\), it is an allowed rank-linear term. This supplies the source estimate needed to extend a separately guarded root-only construction to \(r\ge\eta N\). Its raw-current norm and contour equality must still be supplied by that construction.

## Vanishing marked fraction

The exact formulas above also locate a limitation of a tempting small-\(r\) argument. For \(q\ge0\), (5) already gives \(O(Mq)\), and
\[
|\Delta L^*|\le C\frac{qh}{r+q},\qquad
\min\left(r^2,\frac{q^2h^2}{(r+q)^2}\right)\le C Mq.
\tag{15}
\]
The last inequality follows from \(\min(a^2,b^2)\le ab\) and \(rq/(r+q)\le q\). It controls saddle values only.

The residual difference has Gaussian width of order
\[
\left(\frac Mr+\frac M{r+q}\right)^{1/2}.
\tag{16}
\]
A periodic-corner allowance of the form \(\exp[C|\Delta L|^2/h_{\rm an}]\), followed by absolute Gaussian integration, requires an analytic width comparable to \(M/r+M/(r+q)\). At fixed temperature that width is unavailable when \(r/N\to0\). Capping the correction by exterior degree \(r\) instead gives a linear fluctuation allowance whose Gaussian completion can cost \(CMr\). That is acceptable when \(r=O(f)\), but does not establish an active \(Nf\) bound for intermediate \(f\ll r\ll N\). Consequently (15) is not an integrated source theorem.

For \(q<0\), the regime \(r\ge2|q|\) still has the regular Gaussian geometry, with the same residual-width issue. In the complementary regime \(r<2|q|=O(f)\), all original marks can be exposed as \(O(f)\) actual raw coordinates. Their trace can be imposed directly. This includes \(r+q\le0\), where a whole-line Fresnel reference would be singular or indefinite. It leaves a genuine finite-interval unmarked-mean problem; it does not prove that problem by changing the reference.

For \(r=1\), the original fixed-arc Fourier transform generically has a nonzero \(1/\ell\) endpoint term and need not be absolutely integrable. The exact trace instead evaluates the remaining full current at the marked coordinate zero. [Sparse original mark and actual endpoint](double-scalar-sparse-mark-endpoint.md) gives this exact trace elimination, the finite unmarked-mean domain, and an explicit incomplete-Gaussian symbol in the extreme-mean endpoint band. Thus no proof for vanishing marked fraction may infer a large-rank Fourier tail from the number of unmarked variables alone. A bound for that actual signed unmarked current remains an additional requirement.
