# Sublinear deficit bound for the actual chain current

Batch 59, starting from d809b33. Exact local cycle replacement reduces the remaining active contact cost from cubic to quadratic size. Together with the signed inactive-center projection and finite-normal-jets-before-source estimate, this proves

\[
\boxed{
\log\|\text{actual original deficit packet through }d\|
\le C_A\!\left[N^{3/2}+N\log(N+2)+(d+1)^2\right].
}
\tag{1}
\]

Every prescribed \(d=o(N)\) therefore has subquadratic cost. More generally, every even-chain population and chain-length profile has a subquadratic band of relative width \(o(N)\) above its own leading pole. The full \(O(N)\)-jet packet also has subquadratic cost whenever the original component count is \(c=o(N)\).

These are bounds for the actual inherited even-chain current, retaining the original Ward carrier and threshold, all source coefficients through cubic windows, the complete \(SU\) quotient, both nome directions, fixed-pole sides, and the original normal projection. A uniform quadratic upper envelope is obtained for macroscopic packets; its constant is not the gravitational entropy or a sharp physical rate. The complete index and the universal entropy assertion remain unresolved.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The new input is the [vertex-circle contact-cycle theorem](macdonald-vertex-circle-contact-cycle-59.md). It applies to the exact [batch-57 inherited recursion](macdonald-inherited-nested-separator-recursion-57.md), and is combined with the [batch-58 signed active-chain projection](macdonald-polar-deficit-active-chain-projection-58.md) and [finite-jet root-flow estimate](macdonald-finite-jet-root-flow-band-58.md). The [chronological-tube obstruction](macdonald-six-type-wall-tube-obstruction-59.md) explains why the previous contour supremum cannot simply be improved. No numerical calculation, old rerun, or independent review was used.

## Original current and finite coefficient norm

Let the original even chains have lengths \(k_1,\ldots,k_c\), total length \(N\), and \(m=N/2\). Keep

\[
\tau=-e^\nu,\qquad q=-e^\nu z,\qquad
h=1-e^{2\nu},\qquad
\delta_0=m-c.
\tag{2}
\]

Write the actual current as

\[
\begin{aligned}
\mathcal J_{\boldsymbol k,\mathfrak h}^{U}
&=\left(\prod_iG_{k_i}\right)
\operatorname{CT}_{\Gamma_{\rm inherited}}
\left[
\prod_{i<j}B_{k_i,k_j}(X_i/X_j)\,
\mathcal O_{\mathfrak h}F_0
\right],\\
\mathcal J_{\boldsymbol k,\mathfrak h}^{SU}
&=c_{\rm ab}^{-1}\mathcal J_{\boldsymbol k,\mathfrak h}^{U}.
\end{aligned}
\tag{3}
\]

The operator \(\mathcal O_{\mathfrak h}\) acts on the original labels before chain restriction or contact. Its original filter-plus-mark degree is \(B\). The original incidence and Weyl normalization may be included; the complete abelian inverse is applied once before coefficient extraction.

For a normal-holomorphic regularization \(R\), use the finite joint norm

\[
\|R\|_{J;P,D}
=\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|[h^jp^az^b]R\right|.
\tag{4}
\]

Throughout, for a fixed \(A\),

\[
P,D\le AN^3,\qquad B\le AN^2,\qquad J\le AN.
\tag{5}
\]

No source or normal cutoff is replaced by its first coefficient.

## Actual cycle and its new norm

The inherited recursion processes an original root by either freezing it on its assigned nested circle or taking a complete contact with an unprocessed root. Its original side label is retained. The universal separator inequality \(|q|\Lambda r_{\max}^0<R_{\min}\) places every positive nome translate below all target circles and every negative translate above all original circles. Thus the recursion crosses only zero-nome constraints while retaining all nome factors in its integrand.

For \(v\) active chains of total physical length \(n\), it has at most \((1+O(nv))^v\) terminal histories. Each complete rank-\(r\) terminal residue is the actual chronological forest tube, with all dependent poles and all carrier derivatives.

The new theorem replaces this local cycle by at most \(r!\) vertex-circle cycles with coefficients \(0,1,-1\). The component's surviving original anchor and its monomial potentials remain fixed, and the remaining root periods are unchanged. The replacement is an equality in the local homology of the actual meromorphic form, inside a region containing no nonzero integer-offset divisor. It applies to the entire original carrier, not only to an unmarked wall scalar.

On each new cycle:

* Every original pair has at most one exact central denominator.
* The product of all central inverse gaps is bounded by \(\exp(Cv^2)\), using the factorial product of the ordered radial gaps.
* The nonzero integer-offset part of a pair of lengths \(k_i,k_j\) is bounded by \(\exp(C(k_i+k_j))\).

Hence the complete wall factor costs

\[
\boxed{\exp(Cnv)}
\tag{6}
\]

before the signed cycle count. The factors \(r!\) and \((1+O(nv))^v\) add at most \(Cv\log(N+2)\) to its logarithm. Since \(v\le N\), this is absorbed by the original \(O(N\log N)\) history and carrier budget.

This step estimates a signed replacement of the complete contact functional. The old chronological supremum may still have cubic logarithmic size, as the six-type example shows.

## The complete source and carrier remain unchanged

After height-and-parity cancellation, each normalized pair bath has a rational wall factor independent of \(p,z\), multiplied by the exponential of positive-order normal Lambert kernels. Normalized internal factors \(hG_{k_i}/[h^0](hG_{k_i})\) have wall value one. The new vertex circles preserve the bounded normal slopes in these kernels and introduce no new source degree.

The batch-58 finite-jet argument therefore applies with (6) as its wall norm. It retains the exact acyclic root-flow bound

\[
\sum m_e\le(v-1)(B+D),
\tag{7}
\]

and the sufficient positive nome window

\[
P_{\rm eff}=P+N^2+CN^2(B+D+1).
\tag{8}
\]

The surviving component-root ordering in (7) is unchanged by the local vertex-cycle replacement. The original carrier, including inactive-chain \(\tau\)-height jets, remains inside these constant terms and residue integrals.

Every retained positive-source logarithmic kernel has source exponent \(a\ell\le D\). Every internal source-free nome kernel has nonnegative powers after its prescribed inversion. No negative source band is introduced: the forward-chain constraints have nome exponent zero, and a negative Ward charge is rewritten as \(-q^k/(1-q^k)\). Thus the source and nome truncations in (7)--(8) still contain every possible translation.

The complete assembled Fourier factor, Ward source coefficients, and finite normal jets have cost \(\exp(O_A(N\log(N+2)))\). The single \(SU\) wall Euler product adds \(\exp(O(\sqrt{D+1}))\), with all its higher normal coefficients retained. Consequently all costs outside the new wall norm are

\[
\boxed{
\exp\!\left(C_A N^{3/2}+C_A N\log(N+2)\right).
}
\tag{9}
\]

This estimate takes finite normal coefficients before source recovery. It does not assert a whole-germ contour bound with an active-population-independent source radius.

## Whole-current component bound

Apply (6)--(9) directly to the original full even-chain bath in (3), with \(n=N\) and \(v=c\). The exact wall normalization is

\[
p^{N^2}\prod_i\frac{(-1)^{k_i/2+1}}{k_i/2},
\tag{10}
\]

whose numerical coefficient has modulus at most one. The internal factors are regularized by \(h^c\), and a rank-\(r\) contact contributes an additional \(h^r\), as in the inherited recursion.

Summing the actual terminal histories and the signed vertex-circle replacements gives

\[
\boxed{
\left\|h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right\|_{J;P,D}
\le
\exp\!\left(
C_A N^{3/2}+C_A N\log(N+2)+C_A Nc
\right),
\qquad G=U,SU.
}
\tag{11}
\]

This holds uniformly over all even chain lengths, \(1\le c\le N/2\), and the full \(O(N)\)-order packet (5). In particular, every prescribed component band \(c=o(N)\) is subquadratic. This extends the batch-57 \(c=o(\sqrt N)\) whole-current band.

For macroscopic \(c\), (11) is a finite quadratic upper envelope. No cancellation is inferred that would turn its \(Nc\) term into \(o(N^2)\).

## Signed active-chain profile

For a sharper finite-order packet, keep the batch-58 signed expansion

\[
A_i=\frac{hG_{k_i}}{[h^0](hG_{k_i})}-1,
\qquad
D_{ij}=\frac{B_{k_i,k_j}}{p^{2k_i k_j}}-1.
\tag{12}
\]

The expansion is taken in the original defining period before contact or norm. A graph \(\mathcal G\) and scalar subset \(S\) have cost

\[
w(S,\mathcal G)=|S|+\rho(\mathcal G),
\qquad
\rho(\mathcal G)=|V(\mathcal G)|-\kappa(\mathcal G).
\tag{13}
\]

The exact inherited functional is divisible by \(h^{w(S,\mathcal G)}\). Hence a relative normal packet through order \(t\) retains only \(w\le t\). Its active chain set has size at most \(2t\); every inactive center remains the exact flat projector on the full original Ward carrier.

Order the original chain lengths decreasingly and set

\[
v_t=\min(c,2t),\qquad
M_{\boldsymbol k}(t)=\sum_{i=1}^{v_t}k_{(i)},
\qquad v_0=M_{\boldsymbol k}(0)=0.
\tag{14}
\]

Every retained term has \(v\le v_t\) and \(n\le M_{\boldsymbol k}(t)\). Its wall norm is bounded by (6). The number of signed graph and scalar choices is at most
\[
\sum_{v\le v_t}\binom cv\,2^v\,2^{\binom v2}.
\]
Its logarithm is \(O(v_t\log(N+2)+v_t^2)\). Since every chain has length at least two, \(M_{\boldsymbol k}(t)\ge2v_t\) when \(v_t>0\), so its quadratic term is absorbed into \(CM_{\boldsymbol k}(t)v_t\).

Combining the actual active contact recursion, its signed vertex-cycle replacement, and the unchanged source/carrier bound gives the profile theorem

\[
\boxed{
\left\|h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right\|_{t;P,D}
\le
\exp\!\left(
C_A N^{3/2}+C_A N\log(N+2)
+C_A M_{\boldsymbol k}(t)v_t
\right).
}
\tag{15}
\]

It is valid for every \(0\le t\le AN\), including all higher residues, dense signed interaction graphs, and original-label spectator jets. The case \(t=0\) is the complete carrier projected on every center, with no active wall factor.

Since \(M_{\boldsymbol k}(t)\le N\) and \(v_t\le2t\), every prescribed relative band \(t=o(N)\) is subquadratic for every chain-length profile and every original component population. A bounded-length assumption is no longer required.

If all \(k_i\le L\), (15) additionally gives a quadratic relative-deficit envelope \(C_{A,L}t^2\) in place of its profile term. It applies even when the band's original deficit location \(\delta_0=N/2-c\) is macroscopic.

## Original deficit packet

The unchanged rank-\(N\) coordinate gives

\[
h^{N/2}\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
=h^{\delta_0}
\left(h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right).
\tag{16}
\]

Thus the original packet through deficit \(d\) vanishes if \(d<\delta_0\), and otherwise is the relative packet through \(t=d-\delta_0\), shifted by \(h^{\delta_0}\).

The chain excess gives

\[
M_{\boldsymbol k}(t)
\le2v_t+2\delta_0
\le4t+2\delta_0
\le4d,
\qquad v_t\le2d.
\tag{17}
\]

Consequently (15) implies the announced uniform original-deficit theorem:

\[
\boxed{
\begin{aligned}
&\sum_{j=0}^{d}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|
[h^jp^az^b]\,
h^{N/2}\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
\right|\\
&\qquad\le
\exp\!\left(
C_A N^{3/2}+C_A N\log(N+2)+C_A(d+1)^2
\right),
\qquad G=U,SU.
\end{aligned}
}
\tag{18}
\]

The statement is valid through every \(d\le AN\), with its finite displayed cost. Its subquadratic conclusion holds for every \(d=o(N)\). This replaces the cubic \(d^3\) cost and the \(o(N^{2/3})\) restriction in batch 58.

For a fixed macroscopic fraction \(d/N\to\alpha\), (18) gives a logarithmic upper rate at most \(C_A\alpha^2\). The constant is a bound from this construction; it is neither optimized nor identified with the physical entropy.

## Original projection and assembly limit

The complete original polar projection is obtained by retaining only deficits \(j<N/2\) in (16). A leading-pole band of relative width \(t\) corresponds to original deficits \(\delta_0,\ldots,\delta_0+t\); restrict \(t<c\) to remain entirely polar. The current has not been replaced by an active-rank current, and the full \(SU\) inverse precedes this extraction.

The finite projected polynomials inherit (15) or (18) on the original \(O(N^{-2})\) normal disk. The estimates are finite-jet statements and do not enlarge a whole-germ disk.

All bounds are uniform over the chain lengths and the actual original Ward history. The established \(\exp(O(N\log N))\) count of those histories and of the chain choices can be included in the same exponent. Each history retains its own original-label carrier.

This closes every sublinear original-deficit band, every sublinear relative band above a chain family's leading pole, and the full finite-jet packet for every sublinear even-chain component population. A macroscopic-width band with macroscopic component count still has only a quadratic upper envelope. Other terminal neutral geometries and the remaining full-index signed assembly are outside this theorem. No conclusion about the universal entropy equality is claimed.
