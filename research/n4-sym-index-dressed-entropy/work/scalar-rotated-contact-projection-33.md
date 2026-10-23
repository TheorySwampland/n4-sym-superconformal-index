# Rotated contact projection and forced cancellation

Date: 2026-10-23. Batch 33, with the coefficient-chamber correction of batch 34. The small-nome antipodal contact in the auxiliary \(U(N)\) convention cannot transmit its coefficient excess intact to the complete \(U(N)\) index. A quarter-turn of the remaining scalar flavor gives a rigorous three-charge local rate for its highest coefficient, bounded away from zero as the second nome tends to zero. The established \(SU(N)\) facet estimate transfers to the complete \(U(N)\) index and tends uniformly to zero on the entire relevant compact four-charge interval. For a sufficiently small fixed positive nome, an assembly retaining this contact must therefore cancel its excess, either at the same wall or through the remaining contribution. The limits are taken with that nome fixed before rank tends to infinity.

The coefficient theorem concerns the highest coefficient of the existing closed physical contact in the auxiliary \(U(N)\) convention. As explained in [the abelian chamber correction](scalar-abelian-chamber-34.md), dividing it on an exterior flavor annulus does not prove a theorem about the original \(SU(N)\) component coefficients. The complete-filter implication applies to a cyclotomic polar assembly only when its **aggregate** antipodal highest coefficient is this coefficient. Its component rate exceeds a gravitational upper bound, but the complete-index facet estimate prevents a smaller-remainder counterexample in this regime. The new deductions await independent review.

The [entry](../ENTRY.md) was read in full for this batch. The exact contact formula is from [polygon pressure](double-scalar-polygon-pressure.md), the scalar charge polynomial is from [signed residue charge window](double-scalar-signed-residue-charge-window-32.md), and the complete filter is from [cyclotomic annihilator](double-scalar-cyclotomic-annihilator-32.md).

## Positive rotated physical kernel

Fix a nome depth \(a\ge1\), take \(N=2m\), and put

\[
0<p,q<1,\qquad u=iU,\qquad U>1,\qquad pU<1,\qquad qU<p^{2a},
\qquad t_0=-p^{-a}.
\tag{1}
\]

Retain the original balanced flavor \(w=pq/(tu)\), and exclude the other physical divisor coincidences. Write \(P=p^2\), \(Q=q^2\), and \(\mathcal U=u^2=-U^2\). The complete powered-polygon kernel is

\[
K(z)=\mathcal U^{2a}\prod_{j=1}^a
\frac{\theta(P^jz/\mathcal U;Q)\theta(P^j/(\mathcal U z);Q)}
{\theta(P^jz;Q)\theta(P^j/z;Q)}.
\tag{2}
\]

Since \(\mathcal U^{2a}=U^{4a}>0\), its exact theta product is

\[
K(z)=U^{4a}\prod_{j=1}^a\prod_{\epsilon=\pm1}
\frac{
\displaystyle\prod_{n\ge0}(1+P^jU^{-2}Q^n z^\epsilon)
\prod_{n\ge1}(1+Q^nU^2P^{-j}z^\epsilon)
}{
\displaystyle\prod_{n\ge0}(1-P^jQ^n z^\epsilon)
\prod_{n\ge1}(1-Q^nP^{-j}z^\epsilon)
}.
\tag{3}
\]

Every Laurent coefficient in \((p,q,U,z)\) is nonnegative. At (1), all denominator monomials have modulus below one on \(|z|=1\), and the infinite numerator products converge absolutely. Thus the positivity and constant-term operations below hold for an absolutely convergent Laurent series of the original canceled kernel.

The physical highest coefficient has the exact representation

\[
H_{2m}(p,q,iU)=A_m(p,q,U)Z_m(p,q,U),
\qquad
Z_m=\operatorname{CT}_{A_1,\ldots,A_m}
\prod_{i<j}K(A_i/A_j)^2.
\tag{4}
\]

Here \(A_m=\mathfrak a_2(p,q,iU)^m/m!\), with no abelian division. In particular \(Z_m\) has nonnegative Laurent coefficients in all three remaining variables. The exact activity telescopes to \(C_a(p,q)\prod_{j=1}^a\theta(p^{-2j}u^2;q^2)^2\). Absorbing its flavor-dependent theta product into \(Z_m\) preserves nonnegative rotated Laurent coefficients and changes its logarithm by only \(O(N)\). The remaining multiplier depends only on \(p,q\); it and its inverse have coefficient norms \(\exp[O(N\log N)]\) on a fixed common annulus at generic parameters. This exact reorganization, proved in [the chamber correction](scalar-abelian-chamber-34.md), avoids transporting a flavor expansion through an abelian pole.

The original diffuse filter gives the same \(H_{2m}\), since it is exactly one on the highest polygon alphabet. This does not replace the filter at lower normal orders.

## Pressure and strict convexity

The Fourier expansion of (2) is real on the unit circle. Its nonconstant coefficient is

\[
b_n=\frac{\mathcal U^n-1}{1-Q^n}
\sum_{j=1}^a\left(\frac{P^{jn}}{\mathcal U^n}-\frac{Q^n}{P^{jn}}\right)>0.
\tag{5}
\]

For odd \(n\), both factors in each product are negative. For even \(n\), both are positive, using \(Q|\mathcal U|<P^{2a}\). Therefore the complete positive-anchor argument in polygon pressure applies: \(K\) has its unique maximum at coincident anchor phases, and restricting every anchor to an interval of width \(m^{-1/2}\) gives a matching integrated lower bound. Uniformly on compact subsets of (1),

\[
\log Z_m=N^2s_a+O(N\log N),
\qquad
\boxed{
s_a(p,q,U)=a\log U+
\frac12\sum_{j=1}^a
\log\frac{\theta(-p^{2j}/U^2;q^2)}{\theta(p^{2j};q^2)}.
}
\tag{6}
\]

All factors in the theta ratio are positive. This is the real pressure of the rotated Laurent series; an arbitrary complex branch of \(a\log u\) may differ by a constant phase.

Put \(v=(\log p,\log q,\log U)\). The Hessian \(D_v^2s_a\) is positive definite throughout (1). Indeed, the logarithm of (3) at \(z=1\), divided by four, is a sum of \(\log(1+e^{\nu\cdot v})/2\) and \(-\log(1-e^{\nu\cdot v})/2\), apart from its affine term. Each has positive semidefinite Hessian. Three present factors have exponent vectors

\[
(2,0,-2),\qquad(2,0,0),\qquad(-2,2,0).
\tag{7}
\]

They span \(\mathbb R^3\), and their Hessian coefficients are positive. Define

\[
D=p\partial_ps_a,\qquad C=q\partial_qs_a,\qquad
B=U\partial_Us_a,\qquad
\mathfrak h_a=s_a-D\log p-C\log q-B\log U.
\tag{8}
\]

Here \(D\) is a transverse charge, not a normal derivative order.

## Three-charge local coefficient theorem

Expand the actual highest \(U(N)\) coefficient in the inherited Laurent chamber as

\[
H_N(p,q,u)=\sum_{b,c,d}h_N(b,c,d)u^bq^cp^d.
\]

For the box \(\mathcal V_{N,\epsilon}=\{(b,c,d):\|(b,c,d)/N^2-(B,C,D)\|_\infty<\epsilon\}\), one has

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\left(1+\sum_{\mathcal V_{N,\epsilon}}|h_N(b,c,d)|\right)
=
\lim_{\epsilon\downarrow0}\limsup_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\left(1+\sum_{\mathcal V_{N,\epsilon}}|h_N(b,c,d)|\right)
=\max(0,\mathfrak h_a).
}
\tag{9}
\]

For proof, the nonnegative coefficients of \(Z_m\), weighted by the chosen radii and divided by \(Z_m(p,q,U)\), define a probability distribution. Equation (6) holds on a fixed logarithmic neighborhood, and \(s_a\) is differentiable. The exponential Markov bound at the six radii \(v\pm\delta e_i\), with sufficiently small fixed \(\delta\), makes the probability outside each fixed \(\epsilon N^2\) box about \(N^2(D,C,B)\) exponentially small. The weighted coefficient mass inside the box has rate \(s_a\). Removing the weights and shrinking the box gives \(\mathfrak h_a\).

Use the reorganized positive core and the multiplier depending only on the nomes described after (4). Its analytic activity preserves the conclusion despite possible signs. Write \(\|\cdot\|_{1,v}\) for the weighted Laurent coefficient norm. Its norm and inverse norm are \(e^{O(N\log N)}\). A slightly larger annulus gives an inverse coefficient tail outside each fixed \(\epsilon N^2\) box bounded by \(e^{-c_\epsilon N^2+O(N\log N)}\). With \(A_m,Z_m\) denoting these reorganized factors in this paragraph,

\[
\|H_N\|_{1,v}\le \|A_m\|_{1,v}Z_m(v)
=e^{N^2s_a+O(N\log N)}.
\tag{10}
\]

Apply \(Z_m=A_m^{-1}H_N\) to its concentrated coefficient box. Inverse coefficients with displacement larger than half the target-box width contribute exponentially less than \(Z_m(v)\), using (10). The others involve only a slightly larger local box of \(H_N\), at subquadratic coefficient cost. This gives the local lower bound; (10) gives the upper bound. Finally \(u=iU\) multiplies an original coefficient by \(i^b\), preserving its absolute value.

This proves a coefficient statement for the actual highest closed \(U(N)\) contact, with all three remaining charge projections. It needs no positivity of the remaining nome activity or lower normal coefficients. It does not identify these coefficients with coefficients of the full \(U(N)\) index or the \(SU(N)\) closed component.

## Directional gravitational bound

For a regular gravitational core, put \(Q_e=q_1+q_2+q_3\) and \(H_e=Q_e+1/2\). Substitute \(j_1=2K-2A-j_2\) into the prescribed sheet equation. It gives the exact identity

\[
\boxed{
(A+j_2^2)(H_e+j_2)
=(q_1+j_2)(q_2+j_2)(q_3+j_2).
}
\tag{11}
\]

Every cross sum is positive on the regular sheet. Moreover

\[
H_e+j_2=(q_1+j_2)+(q_2+q_3+1/2)>q_1+j_2.
\]

Thus \(A<(q_2+j_2)(q_3+j_2)\). Feasibility implies \(q_i+j_2\le\alpha_i\). Taking the supremum over every feasible core, including zero-entropy closure points, proves

\[
\boxed{\widehat s_{\mathrm{dress}}(\alpha)\le2\pi\sqrt{\alpha_2\alpha_3}.}
\tag{12}
\]

Scalar permutations give the other electric-pair bounds. Spin exchange also gives \(2\pi\sqrt{(\alpha_2+\alpha_4)(\alpha_3+\alpha_4)}\). No symmetry restriction on the maximizing core is used.

## Strict gap at small positive nome

Fix \(p\in(0,1)\), \(1<U<p^{-1}\), and \(a\ge1\), and write \(P_j=p^{2j}\). The theta products give, as \(q\downarrow0\),

\[
\begin{aligned}
s_a&=s_0+\frac{q^2}{2}T+O(q^4),\\
s_0&=a\log U+\frac12\sum_{j=1}^a
\log\frac{1+P_j/U^2}{1-P_j},\\
T&=\sum_{j=1}^a\left[(1+U^{-2})P_j+\frac{1+U^2}{P_j}\right]>0.
\end{aligned}
\tag{13}
\]

Consequently

\[
\begin{aligned}
C&=q^2T+O(q^4)>0,\\
B&\longrightarrow B_0=a-\sum_{j=1}^a\frac{P_j/U^2}{1+P_j/U^2}>0,\\
D&\longrightarrow D_0=\sum_{j=1}^a j\left[
\frac{P_j/U^2}{1+P_j/U^2}+\frac{P_j}{1-P_j}\right]>0.
\end{aligned}
\tag{14}
\]

Since \(C\log q\to0\),

\[
\mathfrak h_a\longrightarrow
(a-B_0)\log U+
\frac12\sum_{j=1}^a\log\frac{1+P_j/U^2}{1-P_j}
-D_0\log p>0.
\tag{15}
\]

Every term in the last expression is positive. Therefore all sufficiently small fixed positive \(q\) satisfy

\[
\boxed{\mathfrak h_a>2\pi\sqrt{(B+C)C}.}
\tag{16}
\]

This is an analytic existence statement, independent of numerical precision. Illustratively, \(a=1,p=1/50,q=10^{-6},U=3\) gives

\[
\begin{aligned}
(D,C,B)&\approx(0.0004445775332501,\ 2.49999999445\times10^{-8},\
0.999955580030776),\\
\mathfrak h_1&\approx0.002010617488666,\\
2\pi\sqrt{(B+C)C}&\approx0.000993436772945.
\end{aligned}
\tag{17}
\]

These values are evaluations of the exact formulas, not interval certificates; (13)–(16) prove the strict gap for a sufficiently small nome.

## Exact four-charge direction

The balanced chart is \(x_1=t,x_2=u,x_3=pq/(tu),y=p\). An original coefficient has chart exponents

\[
k=a_1-a_3,\qquad b=a_2-a_3,\qquad c=a_3,\qquad
d_{\rm tot}=a_3+a_4.
\tag{18}
\]

A depth-\(a\) residue is

\[
R_{\omega,N}(k;p,q,u)=p^{ak}\omega^{-k}P_{\omega,N}(k;p,q,u).
\tag{19}
\]

The polynomial source is independent of \(k\). After transverse extraction, the exact finite-difference operation therefore keeps \((b,c,d_{\rm tot}-ak)\) fixed. Keeping \(d_{\rm tot}\) fixed would change the extracted source at each shift and need not preserve polynomial dependence on \(k\).

The original coefficient sequence to which the filter applies is consequently

\[
\boxed{
(a_1,a_2,a_3,a_4)=(k+c,b+c,c,d+ak-c).
}
\tag{20}
\]

Its direction is \((1,0,0,a)\), combining a scalar and an angular dressing. Along this direction the radial factor in (19) cancels exactly after extraction. It does not cause an additional quadratic filter-norm loss. Equivalently, \(\log|t_0|+a\log p=0\) on this direction.

At the transverse charges (8), the intensive interval is

\[
\alpha(\kappa)=(\kappa+C,B+C,C,D+a\kappa-C),
\qquad 1\le\kappa\le3/2.
\tag{21}
\]

For sufficiently small fixed \(q\), every displayed coordinate is positive, so the entire interval lies in \(\mathscr D\). The gravitational comparison has the uniform gap

\[
\widehat s_{\mathrm{dress}}(\alpha(\kappa))
\le2\pi\sqrt{(B+C)C}<\mathfrak h_a.
\tag{22}
\]

Continuity gives the same strict gap on a sufficiently small compact neighborhood of the interval.

## Implication of the complete filter

Suppose a physical same-depth polar assembly has (19) at every allowed cyclotomic root, with pole order at most \(\lfloor N/d\rfloor\), and suppose its aggregate antipodal highest coefficient is \(H_N\) in (4). All same-wall currents must be included before imposing this premise. It is not established for the original index.

Set \(r=m-1\) and

\[
Q_N(z)=\frac{\prod_{j=1}^N(z^j-1)}{(z+1)^m},
\qquad T_N=\frac{N(N+1)}2-1.
\]

The normalized operator

\[
\frac{Q_N(E)}{Q_N(-1)}(E+1)^r
\tag{23}
\]

annihilates every other cyclotomic frequency and extracts the highest antipodal coefficient. Its support diameter is \(T_N\), and its coefficient norm is at most \(2^r\). The exact residue formula makes its output have absolute value \(|h_N(b,c,d)|/2^{r+1}\), up to a unit sign. In the coefficient direction (20), this is an identity among projected four-charge polar coefficients with no residual radial weight. Therefore some \(k\) in every block of length \(T_N+1\) has polar coefficient at least

\[
|h_N(b,c,d)|/2^{2r+1}.
\tag{24}
\]

Equation (9) supplies transverse labels approaching \((B,C,D)\) with coefficient rate \(\mathfrak h_a\), through all sufficiently large even ranks. Start the scalar block at \(k=N^2\); its intensive range is \([1,3/2+o(1)]\). Compactness selects an even-rank subsequence and a fixed \(\kappa_*\in[1,3/2]\) for which the projected polar coefficients have local limsup at least \(\mathfrak h_a\) at \(\alpha(\kappa_*)\). This exceeds the gravitational comparison by (22).

Thus the quadratic support of the exact filter does not obstruct an existential fixed interior mismatch for this polar assembly. Only polynomially many transverse labels are involved, so passing to a local maximum has zero quadratic-rank cost. An even-rank subsequence suffices to violate a limsup equality if the same statement can be transferred to the full index.

## Forced cancellation from the actual facet estimate

The established [Macdonald cycle bound](macdonald-cycle.md), together with [the original-chamber abelian transfer](scalar-abelian-chamber-34.md), rules out transferring this small-\(q\) contact excess intact to the complete \(U(N)\) index. Write \(c_N^U\) for those complete auxiliary coefficients. For every fixed \(L<\infty\), define

\[
F_L(\eta)=
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{\substack{0\le a_3\le\eta N^2\\
0\le a_1,a_2\le LN^2\\
-\eta N^2\le a_4\le LN^2}}
|c_N^U(a)|\right).
\tag{25}
\]

The \(SU(N)\) theorem and rank-independent abelian coefficient growth give \(F_L(\eta)\to0\) as \(\eta\downarrow0\), retaining the nonoptimal bound \(F_L(\eta)=O_L(\eta^{1/4})\). This concerns absolute values of already-signed complete \(U(N)\) coefficients in the original chamber. It makes no assumption about the gravitational comparison.

Fix \(a,p,U\) as above, and write \(\mathfrak h_0>0\) for (15). Choose \(L\) large enough to contain every interval (21), and a small fixed neighborhood of those intervals, for all sufficiently small \(q\). The bounded limits in (14) make this possible. Choose \(\eta>0\) so small that

\[
F_L(\eta)<\mathfrak h_0/4.
\]

Next choose **one fixed positive \(q\)** sufficiently small that

\[
C(q)<\eta/4,\qquad
\mathfrak h_a(q)>3\mathfrak h_0/4,
\tag{26}
\]

and that all the strict component-domain conditions hold. No dependence of \(q\) on rank is used. Only after making these choices is \(N\to\infty\) taken.

For this fixed \(q\), let \(\mathcal K_q\) be the compact interval (21). Choose a fixed positive tube radius \(\delta_q\) so small that its closed tube stays in \(\mathscr D\), has \(a_3/N^2<\eta\), and stays inside the remaining bounds in (25). Then the actual full-index coefficients obey the uniform estimate

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{a/N^2\in(\mathcal K_q)_{\delta_q}}|c_N^U(a)|\right)
\le F_L(\eta)<\mathfrak h_0/4<\mathfrak h_a(q).
}
\tag{27}
\]

Meanwhile (9) and (23)–(24), under the stated aggregate premise, give a polar filtered output of rate \(\mathfrak h_a(q)\) supported inside this same tube. The filter has norm at most \(2^r=e^{O(N)}\), so (27) bounds its output on the complete index by a strictly smaller rate.

Suppose the actual contour identity writes that polar assembly plus its remaining contribution. Apply the filter to this identity and use transverse labels selected by (9). The remaining filtered contribution is necessarily the negative of the polar filtered contribution up to a relative error \(e^{-cN^2+o(N^2)}\), for some fixed \(c>0\). In particular the remaining coefficient array has rate at least \(\mathfrak h_a(q)\) somewhere in the same compact interval. A uniform remainder bound below that rate is impossible in this regime.

If the aggregate premise fails because other physical currents cancel the highest closed coefficient at the antipodal wall itself, that is the earlier location of the same obstruction. The present calculation does not decide between same-wall cancellation and cancellation by the subsequent physical remainder. It does show that **the small-nome remainder-small route cannot work**: the established full-index bound is already below the projected contact rate.
## Remaining physical cancellation

The calculation supplies both the three-charge projection and a uniform interior comparison gap that were absent from the earlier fixed-interval proposal. It does not supply the aggregate-incidence premise above. The known nonzero \(H_N\) belongs to one closed physical component; other captured-state currents may meet the same wall and change its highest coefficient. The full continuation also contains other nome depths, mixed divisors, and a remaining analytic or exterior-contour contribution which is not a cyclotomic charge polynomial.

In the sufficiently small fixed-nome regime of (26), the actual full-index estimate (27) already forces cancellation; it does not depend on the proposed gravitational equality. If the aggregate highest coefficient survives, the remaining physical contribution cannot have a smaller coefficient rate on the interval. If it does not survive, the cancellation occurs in the same-wall aggregate. Identifying that exact incidence remains useful, but it cannot restore a remainder-small counterexample from this regime.

The result is therefore an actual obstruction to this lower-transport route, together with a fully charge-projected contact excess whose cancellation must be explained by any complete physical assembly.
