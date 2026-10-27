# Vertex-circle completion of a contact cycle

Batch 59, starting from d809b33. An actual chronological forest contact cycle can be replaced by a finite signed sum of vertex-circle cycles. The replacement is made inside the same small contact neighborhood, with the original component anchor, monomial shifts, remaining periods, and carrier fixed. A rank-\(r\) contact needs at most \(r!\) cycles, with coefficients \(0,1,-1\).

On the new cycles, the complete rational wall factor of \(v\) original even chains of total length \(n\) has norm \(\exp(Cnv)\). This includes dependent divisors and signed products of normalized pair-bath differences. The chronological depth no longer appears in the exponent. The [actual coefficient theorem](macdonald-sublinear-deficit-current-bound-59.md) combines this identity with the finite-jet source estimate and signed inactive-center projection from batch 58.

The distinction from a better estimate on the old cycle is substantive. The companion [six-type example](macdonald-six-type-wall-tube-obstruction-59.md) has cubic modulus on its actual chronological tube even after every original numerator cancellation. The present result changes the complete local cycle before applying an absolute norm.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The configuration-space bundle used in the dimension argument is the elementary forgetful fibration of [Fadell and Neuwirth, Configuration Spaces](https://journals.msp.org/mscand/article/view/2674). Its local trivialization and the required dimension bound are described below; the cycle basis, its coefficients, and its application to the inherited current are derived here. No numerical calculation, old rerun, or independent review was used.

## Original local coordinates

Keep the actual inherited recursion and complete residue realization from [batch 57](macdonald-growing-inherited-chain-band-57.md). In one contact component, choose its surviving original anchor \(Z\). There are \(m=r+1\) original chains in the component. Label its root by \(0\) and write

\[
X_i=p^{B_i}\tau^{A_i}Z\,e^{\nu v_i},
\qquad v_0=0,\qquad
\tau=-e^\nu,\quad q=-e^\nu z.
\tag{1}
\]

The integers \(A_i,B_i\) are the actual forest potentials. They are not changed by the construction below. The original label \(a\) in chain \(i\) still has letter \(\tau^aX_i\), and the complete original Ward carrier is evaluated on these letters.

The chronological edge coordinates \(u_e\) give \(v_i\) as the signed sum on the unique root-to-\(i\) forest path. Their distinct geometric radii have ratio \(1/32\). Therefore every difference \(v_i-v_j\) is nonzero on that cycle: its largest-radius edge dominates the sum of the smaller ones.

After the exact normal zero cancellation, an original pair divisor inside this component has linear form

\[
a+v_i-v_j,\qquad a\in2\mathbb Z.
\tag{2}
\]

The case \(a=0\) is the central diagonal. A nonzero \(a\) has modulus at least two. Work in the polydisk

\[
|v_i|<\tfrac14,\qquad i=1,\ldots,r.
\tag{3}
\]

Every nonzero-offset divisor in (2) stays outside this domain. The chronological cycle lies inside it, since the sum of all its edge radii is less than \(1/31\).

Nonzero-height and nonzero-nome divisors remain separated by the existing parameter and root-contour margins. Equivalently, after taking a finite normal jet, their denominators are functions of \(p,z\) and the surviving root ratios; their \(v\)-dependence is polynomial. They introduce no additional local divisor in (3). The remaining component roots keep their original nested circles throughout.

For the topology argument, delete every diagonal \(v_i=v_j\), including pairs that are not actual poles of the integrand. The integrand is still holomorphic off its actual poles, so an identity in this smaller complement is sufficient.

## A vertex-circle basis

Let

\[
\mathcal X_r
=\{(v_1,\ldots,v_r)\in\mathbb C^r:
v_i\ne0,\ v_i\ne v_j\},
\qquad v_0=0.
\tag{4}
\]

For a permutation \(\pi\in S_r\), define the positively oriented product cycle

\[
\boxed{
\mathcal C_\pi:
|v_{\pi(j)}|=\frac{j}{8(r+1)},
\qquad j=1,\ldots,r,
}
\tag{5}
\]

oriented in the order \(v_{\pi(1)},\ldots,v_{\pi(r)}\). All these cycles lie in (3).

The closed logarithmic \(r\)-forms

\[
\boxed{
\omega_\pi
=\frac1{(2\pi i)^r}
d\log v_{\pi(1)}
\wedge
d\log(v_{\pi(2)}-v_{\pi(1)})
\wedge\cdots\wedge
d\log(v_{\pi(r)}-v_{\pi(r-1)})
}
\tag{6}
\]

are dual to (5):

\[
\boxed{
\int_{\mathcal C_\sigma}\omega_\pi=\delta_{\pi\sigma}.
}
\tag{7}
\]

To prove this, on a product of strictly ordered vertex circles, the map \(v_i-v_j\) is homotopic through nonzero values to the variable with larger radius, up to an irrelevant constant sign. Thus its logarithmic cohomology class on the product torus is that variable's circle class. Read the sequence \(\pi(1),\ldots,\pi(r)\) in the radius order \(\sigma\). If it has a first descent, the corresponding logarithmic factor repeats the preceding larger-variable class, and their wedge is zero. If there is no descent, \(\pi=\sigma\), and the ordered wedge integrates to one. This proves (7) without a pointwise approximation of a differential form.

There are no further top-dimensional classes. Forgetting \(v_r\) maps \(\mathcal X_r\) to \(\mathcal X_{r-1}\), with fiber a plane punctured at \(0,v_1,\ldots,v_{r-1}\). Local triviality follows by moving the labeled punctures in disjoint small disks using plane isotopies. The fiber has cohomology only in degrees zero and one, with first cohomology of dimension \(r\). Its monodromy fixes the homology class of a small positive loop around each labeled puncture. The bundle cochain filtration therefore gives, inductively,

\[
H^k(\mathcal X_r;\mathbb C)=0\quad(k>r),
\qquad
\dim H^r(\mathcal X_r;\mathbb C)
\le r\,\dim H^{r-1}(\mathcal X_{r-1};\mathbb C)
\le r!.
\tag{8}
\]

The \(r!\) independent pairings (7) attain this upper bound. Consequently the cycles \(\mathcal C_\pi\) form a basis of top homology over \(\mathbb C\), with dual basis (6).

This basis also holds inside the small domain (3). The arrangement in (4) is central: multiplying every \(v_i\) by the same positive scalar preserves its complement. A continuous radial compression into (3), together with its radial homotopy, shows that the inclusion of the small complement into \(\mathcal X_r\) is a homotopy equivalence. Thus the resulting homology identity can be realized without approaching a nonzero-offset divisor.

## Coefficients of the actual forest cycle

Let \(\mathcal C_{\mathcal F}\) be the actual chronological contact torus, with the inherited orientation. On it,

\[
v_i-v_j=\sum_{e\in\operatorname{path}(i,j)}\sigma_eu_e,
\qquad \sigma_e\in\{1,-1\}.
\tag{9}
\]

The largest-radius edge on that path dominates the rest. The map in (9) is therefore homotopic through nonzero values to its dominant signed \(u_e\). Pulling each logarithmic factor in (6) back to the edge torus replaces its cohomology class by one coordinate-circle class. The resulting top period is the determinant of a matrix with one entry \(1\) in each row and all other entries zero. Hence

\[
n_\pi:=\int_{\mathcal C_{\mathcal F}}\omega_\pi
\in\{0,1,-1\}.
\tag{10}
\]

By (7)--(8),

\[
\boxed{
[\mathcal C_{\mathcal F}]
=\sum_{\pi\in S_r}n_\pi[\mathcal C_\pi],
\qquad
\sum_\pi|n_\pi|\le r!.
}
\tag{11}
\]

The signs in (10) retain the actual orientation. No positivity is assigned to the completed residue.

For several contact components, apply (11) to each component while fixing all other variables. If their ranks are \(r_1,\ldots,r_s\), the total number of cycles is at most \(\prod_\alpha r_\alpha!\le r!\), where \(r=\sum_\alpha r_\alpha\). The full original form can couple those components through its carrier and spectator factors; the homology identity is applied to that entire form.

The complete logarithmic measure is still \(\nu^r\) times the vertex volume form and the unchanged surviving-root measure, up to its retained orientation sign. The edge-to-vertex incidence matrix is unimodular. No anchor is integrated out or renamed in (11), and no surviving circle is reset.

## Pairwise spacing costs only quadratic size

On a cycle (5), include the root as radius zero and give the \(m=r+1\) vertices ranks \(0,\ldots,m-1\). Then

\[
|v_i-v_j|
\ge \frac{|\operatorname{rank}(i)-\operatorname{rank}(j)|}{8m}.
\tag{12}
\]

Therefore

\[
\boxed{
\prod_{0\le i<j<m}\frac1{|v_i-v_j|}
\le
\frac{(8m)^{\binom m2}}{\prod_{j=1}^{m-1}j!}
\le e^{Cm^2}.
}
\tag{13}
\]

For the last bound, write its logarithm as
\[
\binom m2\log8
+\sum_{d=1}^{m-1}(m-d)\log(m/d).
\]
The sum is at most \(m\sum_{d=1}^{m}\log(m/d)\le Cm^2\), by the elementary factorial lower bound. This estimates the product of all gaps together; using only the smallest gap for every pair would introduce an unnecessary \(\log m\).

Every \(|v_i-v_j|\) here is less than \(1/4\). Thus the product over any subset of denominator edges is bounded by the product over all pairs in (13).

## One exact central denominator per original pair

For an original pair of even lengths \(k\ge l\), the complete bath has height classes \(b=0,1,-1\). Its height-zero denominator slopes are \(-l,k\); its two colored denominator lists have distinct slopes \(-a\) and \(k+1-a\), \(1\le a\le l\).

After fixing the two forest potentials, only one of these height classes can become zero height. In that class, at most one denominator slope has exact integer offset zero. The two height-zero endpoint slopes cannot both do so, and each colored list has no repeated slope. Hence the leading wall quotient of this original pair has the form

\[
\boxed{
R_{ij}
=(v_i-v_j)^{e_{ij}}\,U_{ij}(v_i-v_j),
\qquad e_{ij}\ge-1,
}
\tag{14}
\]

where \(U_{ij}\) contains only nonzero integer-offset factors. If the parity does not reach the even class, its contribution is one. Several different original pairs may meet at a dependent contact, but they remain different vertex pairs in (14). This is why the central denominator graph is simple on the original chains, even when a reduced one-variable residue has higher order.

## Uniform nonzero-offset bound

For \(|w|\le1/4\), the nonzero-offset part in (14) satisfies

\[
\boxed{
|U_{ij}(w)|\le e^{C(k+l)},
}
\tag{15}
\]

uniformly in the integer forest offsets.

The endpoint class has only four linear factors. If its integer shift is farther than twice \(k+l\) from zero, every ratio is bounded by a fixed constant. Otherwise each numerator is \(O(k+l)\), and every retained denominator is separated from zero by a fixed constant. Its quotient is polynomial in \(k+l\), hence bounded by (15).

For a colored class, parity extraction and division by two give a ratio of two translated consecutive-integer intervals:

\[
\prod_{j=1}^{L}
\frac{A+K-j+w'}{A-j+w'},
\qquad K=k/2,\quad L=l/2,\quad A\in\mathbb Z,\quad |w'|\le1/8,
\tag{16}
\]

or the analogous quotient with shift \(-K\). Exact zero-offset factors are removed into (14).

If \(|A|>2(K+L+1)\), the logarithm of the quotient is \(O(L)\). In the complementary region every numerator is \(O(K+L+1)\). The nonzero entries in a length-\(L\) consecutive integer interval have product bounded below by the product of two factorials of sizes at least \(\lfloor(L-1)/2\rfloor\), up to a fixed exponential factor. The perturbation \(w'\) changes each retained factor by at most a fixed multiplicative constant. It follows that the logarithm of (16), with its zero entries removed, is at most

\[
CL\left[1+\log\left(1+\frac KL\right)\right]
+C\log(K+L+2)
\le C(K+L).
\tag{17}
\]

The possible imbalance from removing one zero factor changes only a fixed scale factor and the last logarithmic term. The same proof handles the opposite shift. This proves (15). In particular, a large integer forest offset does not create a \(\log N\) cost per original theta occurrence.

## Complete wall norm

Consider \(v\) active original chains of total length \(n\), distributed among the actual contact components. For every product of normalized original pair baths, (14)--(15) and (13) give

\[
\begin{aligned}
\log\sup_{\text{vertex cycles}}|R|
&\le
C\sum_{\{i,j\}}(k_i+k_j)
+C\sum_{\text{contact components }C}|C|^2\\
&\le Cnv.
\end{aligned}
\tag{18}
\]

Positive central zero powers have modulus at most one and cause no adverse factor. Each original pair contributes at most one central denominator. The sum in the first line is over a subset of the original pairs and is at most \((v-1)n\). Also \(|C|^2\le n_C|C|/2\), because every original chain has length at least two.

The same bound holds for the wall factors needed in a signed product of differences \(D_{ij}=\widehat B_{ij}-1\). One may use \(|R_{ij}-1|\le1+|R_{ij}|\), or expand the differences into products of the original pair factors. The extra \(2^{O(v^2)}\) cost is absorbed in \(e^{Cnv}\). Scalar marks have wall value zero or one and add no local diagonal pole.

Consequently the actual complete contact cycle, including its signed replacement count, has wall contribution bounded by

\[
\boxed{
\exp(Cnv+Cr\log(r+2)).
}
\tag{19}
\]

The normalized vertex-circle volume is at most one per variable, so it adds no adverse factor to this estimate.

## Full jet and inherited data

The finite-jet argument of batch 58 factors each normalized bath as its rational wall part times the exponential of positive-order Lambert kernels. On the new cycles, every path variable is replaced by a bounded vertex difference; the kernel slopes remain \(O(N)\), and scalar normal slopes remain polynomial in \(N\). The exact acyclic flow bound for the surviving component roots is unchanged, because their radii, anchors, and monomial shifts have not moved.

Thus every normal coefficient through \(O(N)\), every retained source and nome coefficient, and the full original Ward carrier can be included inside (11) before any norm. The contact form is closed in the local vertex variables away from its divisors, so the homology identity applies to the complete meromorphic coefficient form, including higher poles and all carrier derivatives.

The global inherited decomposition and its side labels are those already proved in batch 57. The new local identity neither chooses a different side of a fixed pole nor changes the surviving-root contours. Both signs of nonzero nome translate remain excluded from those global deformation annuli by the same separator inequality; their complete source contribution remains in the original integrand. Inside (3), nonzero integer-offset divisors are outside the homology region. This accounts for the possible extra divisors rather than treating the braid arrangement as an auxiliary replacement for the physical bath.

Equation (19) is therefore an estimate of an exact signed completion of the actual contact functional. It does not assert a smaller supremum on the chronological tube. The application note gives the resulting sublinear-deficit and sublinear-component bounds for the original current.
