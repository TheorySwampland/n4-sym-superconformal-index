# Clipped cluster jet

Date: 2026-10-20. Endpoint Vandermonde zeros and Weyl normalization give a regulator-uniform norm for a simple bipartite corner kernel, with no quadratic rank logarithm. Normalized confluent Cauchy determinants also cancel every derivative factorial exactly. Neither fact gives a regulator-uniform wall-jet norm on the full clipped domain: for every equal cluster size, the first common wall derivative has an explicit nonzero logarithmic boundary term, even after exact determinant grouping. Such a uniform norm requires cancellation or subtraction on the critical partial faces; a growing-deficit norm may instead retain a controlled number of their logarithms. Complete-cluster degree alone does not settle either task. These are exact results for the displayed local model; identifying the corresponding factors and face terms in the full physical kernel remains necessary. The deduction awaits independent review.

The local completed simple fiber is [double-scalar-damped-endpoint-completion.md](double-scalar-damped-endpoint-completion.md). Its full axis coefficient and first color confluence are treated in [double-scalar-axis-endpoint-contraction.md](double-scalar-axis-endpoint-contraction.md). The original coupled-source domain and normalized source jets are specified in [double-scalar-mixed-core-source.md](double-scalar-mixed-core-source.md). The present note does not replace that source or assert a new factorization of the complete \(K\)-current.

## Positive clipped norm

Let \(P=(P_1,\ldots,P_p)\), \(Q=(Q_1,\ldots,Q_q)\), with every variable in \([0,L]\). Write

$$
\Delta(P)=\prod_{i<i'}(P_{i'}-P_i),
\qquad
\Delta(Q)=\prod_{j<j'}(Q_{j'}-Q_j).
\tag{1}
$$

For arbitrary regulators \(\varepsilon_{ij}\ge0\), a bounded coupled amplitude \(|H|\le H_0\), and the inherited Weyl normalization, define

$$
\mathcal N_{p,q}[H]
=\frac1{p!q!}
\int_{[0,L]^{p+q}}
\left|
\frac{\Delta(P)^2\Delta(Q)^2H(P,Q)}
{\prod_{i,j}(P_i+Q_j+i\varepsilon_{ij})}
\right|\,dP\,dQ.
\tag{2}
$$

Then

$$
\boxed{
\mathcal N_{p,q}[H]
\le H_0\binom{p+q}{p}
L^{p^2+q^2-pq}
\le H_0\,2^{p+q}L^{p^2+q^2-pq}.
}
\tag{3}
$$

No regulator ratios enter this bound.

To prove it, order all \(p+q\) endpoint distances as \(t_1\le\cdots\le t_{p+q}\). For a same-color pair, \(|t_j-t_i|^2\le t_j^2\) when \(i<j\). For an opposite-color pair,

$$
|t_i+t_j+i\varepsilon|\ge t_i+t_j\ge t_j.
\tag{4}
$$

The resulting monomial majorant is \(\prod_jt_j^{\kappa_j}\). If the first \(h\) variables contain \(r_h\) positive and \(s_h\) negative endpoint distances, its cumulative exponent including measure is

$$
E_h=\sum_{j=1}^h(\kappa_j+1)
=r_h^2+s_h^2-r_hs_h\ge1.
\tag{5}
$$

Successive integration over the ordered simplex gives exactly

$$
\int_{0\le t_1\le\cdots\le t_{p+q}\le L}
\prod_jt_j^{\kappa_j}\,dt
=\frac{L^{E_{p+q}}}{\prod_{h=1}^{p+q}E_h}
\le L^{p^2+q^2-pq}.
\tag{6}
$$

There are \((p+q)!\) orderings. Dividing by \(p!q!\) yields the binomial coefficient in (3), rather than a remaining factorial in the total rank. The normalization is an assumption of this statement and must come from the physical current; it is not inserted to improve a different measure.

For \(p+q=O(D)\), the logarithmic cost of (3) is \(O(D)+O(D^2|\log L|)\). On a fixed scaled endpoint chart this is \(O(D^2)\). A polynomial temperature dependence of the chart size likewise fits the allowed \(O(D^2/\beta^2)\) allowance and creates no \(D^2\log N\) term.

## Partial-face degree

The same proof gives a useful criterion with additional endpoint zeros and higher pole orders. Consider

$$
\frac{
\Delta(P)^2\Delta(Q)^2
\prod_i P_i^{a_i}\prod_jQ_j^{b_j}}
{\prod_{i,j}(P_i+Q_j+i\varepsilon_{ij})^{\mu_{ij}}},
\qquad a_i,b_j,\mu_{ij}\in\mathbb Z_{\ge0}.
\tag{7}
$$

For subsets \(S\subset\{1,\ldots,p\}\), \(T\subset\{1,\ldots,q\}\), define

$$
E(S,T)
=|S|^2+|T|^2
+\sum_{i\in S}a_i+\sum_{j\in T}b_j
-\sum_{i\in S,j\in T}\mu_{ij}.
\tag{8}
$$

Uniform absolute integrability at zero regulator holds if

$$
\boxed{
E(S,T)>0
\quad\text{for every nonempty union }S\sqcup T.
}
\tag{9}
$$

Conversely, if (9) fails, the unregulated absolute integral diverges for a generic source which does not vanish on the corresponding partial face. Thus (9) is sharp for this model with its stated numerator.

Sufficiency follows from (6), whose prefix exponents now equal (8). Since the data are integers, every positive prefix exponent is at least one. The Weyl-normalized bound is consequently

$$
\frac1{p!q!}\int |(7)|
\le \binom{p+q}{p}\,
L^{E(\{1,\ldots,p\},\{1,\ldots,q\})}.
\tag{10}
$$

For necessity, scale exactly the variables in \(S,T\) to zero at a common rate, keeping their ratios distinct and all other variables separated from zero and each other. The two internal Vandermondes contribute degrees \(|S|(|S|-1)\) and \(|T|(|T|-1)\); precisely the displayed internal pole factors become small. The radial integral has the form \(\int_0 t^{E(S,T)-1}\,dt\), proving the claim.

The simple kernel has \(\mu_{ij}=1\), \(a_i=b_j=0\), and all partial-face degrees are positive. A normalized wall jet of multiorder \(\alpha=(\alpha_{ij})\) gives

$$
\left(\prod_{i,j}\frac{\partial_{z_{ij}}^{\alpha_{ij}}}{\alpha_{ij}!}\right)
\prod_{i,j}(P_i+Q_j+z_{ij})^{-1}
=(-1)^{|\alpha|}
\prod_{i,j}(P_i+Q_j+z_{ij})^{-1-\alpha_{ij}}.
\tag{11}
$$

Its singleton-pair face has degree

$$
E(\{i\},\{j\})=1-\alpha_{ij}.
\tag{12}
$$

Already \(\alpha_{ij}=1\) is critical. The other \(p+q-2\) variables may remain away from zero, so their Vandermonde factors do not supply any zero on this face. A favorable complete-collapse degree \(p^2+q^2-pq-|\alpha|\) does not repair (12).

Additional zeros in the full kernel or in a completed source can change (8). Alternatively, a boundary subtraction can remove the critical face functional. Either mechanism must be shown on the actual partial face; a count of all cluster variables is insufficient.

## Exact determinant obstruction

The logarithm is not an artifact of expanding determinants. For every \(n\ge1\), put

$$
I_n(z)
=\frac1{(n!)^2}
\int_{[0,L]^{2n}}
\frac{\Delta(P)^2\Delta(Q)^2}
{\prod_{i,j=1}^n(P_i+Q_j+z)}\,dP\,dQ,
\tag{13}
$$

initially for \(\operatorname{Re}z>0\), with continuation to \(z=i\varepsilon\), \(\varepsilon>0\). The Cauchy determinant identity and two applications of Andréief give the exact formula

$$
\boxed{
I_n(z)=\det[M_{ij}(z)]_{i,j=0}^{n-1},
\qquad
M_{ij}(z)=\int_0^L\int_0^L
\frac{P^iQ^j}{P+Q+z}\,dP\,dQ.
}
\tag{14}
$$

Both integration factorials cancel the two inherited Weyl factorials. There is no determinant coefficient estimate in this identity.

Only the derivative of the entry \(M_{00}\) is singular:

$$
M_{00}'(z)
=-\log\frac{(L+z)^2}{z(2L+z)}
=-\log(1/z)+O_L(1).
\tag{15}
$$

For \(i+j>0\), \(M_{ij}'(z)\) has a finite zero-regulator limit, because \(P^iQ^j/(P+Q)^2\) is integrable. Differentiating (14) therefore yields

$$
\boxed{
I_n'(z)=-C_n\log(1/z)+O_{n,L}(1),
\qquad
C_n=\det[M_{ij}(0)]_{i,j=1}^{n-1}>0.
}
\tag{16}
$$

The empty determinant for \(n=1\) is one. The branch of the logarithm is continued from the right half-plane; on \(z=i\varepsilon\), its imaginary part stays bounded and its real part is \(\log(1/\varepsilon)\).

For positivity, write

$$
M_{ij}(0)=\int_0^\infty f_i(\tau)f_j(\tau)\,d\tau,
\qquad
f_i(\tau)=\int_0^L P^ie^{-\tau P}\,dP.
\tag{17}
$$

The functions \(f_i\), \(i=1,\ldots,n-1\), are linearly independent: a vanishing linear combination is the Laplace transform of a polynomial vanishing on \([0,L]\). Their Gram matrix is therefore positive definite. In particular, the coefficient in (16) cannot disappear through determinant antisymmetry.

For the first nontrivial pair of clusters,

$$
C_2=M_{11}(0)
=\frac23(1-\log2)L^3.
\tag{18}
$$

This gives an explicit four-variable example with both Vandermonde squares present and both Weyl factorials retained. Its first normalized common-wall jet still has a nonzero logarithmic regulator term.

The example uses the holomorphic source \(H=1\). It proves that a bound based only on a holomorphic source norm, intact endpoint Vandermonde zeros and determinant grouping cannot uniformly control these wall jets. It does not prove that the full physical \(K\)-current has coefficient \(C_n\): that current may contain additional zeros or boundary terms absent from (13).

## Normalized confluence and source jet

Confluence does cancel the apparent factorial growth. For a single \(n\)-fold row and column cluster, the normalized Cauchy jet matrix is

$$
\frac1{i!j!}
\partial_P^i\partial_Q^j
(P+Q+z)^{-1}\big|_{P=Q=0}
=(-1)^{i+j}\binom{i+j}{i}z^{-i-j-1},
\quad 0\le i,j<n.
\tag{19}
$$

The Pascal factorization gives \(\det[\binom{i+j}{i}]=1\). Hence

$$
\boxed{\det[(19)]=z^{-n^2}.}
\tag{20}
$$

More generally, normalized row multiplicities \(r_a\) and column multiplicities \(s_b\), with equal total size, give the confluent Cauchy product

$$
\frac{
\prod_{a<a'}(P_{a'}-P_a)^{r_ar_{a'}}
\prod_{b<b'}(Q_{b'}-Q_b)^{s_bs_{b'}}}
{\prod_{a,b}(P_a+Q_b+z)^{r_as_b}},
\tag{21}
$$

with no derivative factorial prefactor. This is an exact algebraic gain. It leaves the quadratic pole order and the clipped partial-face question intact.

Source jets have a different norm. If the complete physical source \(H\), with its original fields and all captured slots, is holomorphic and bounded by \(H_0\) on a coordinate polydisk of radius \(\rho\), then

$$
\left|\frac{\partial^\gamma H}{\gamma!}\right|
\le H_0\rho^{-|\gamma|}.
\tag{22}
$$

With \(v=O(D)\) physical coordinates and total order \(J=O(D^2)\), the number of possible multiindices is

$$
\binom{J+v-1}{v-1}
=\exp[O(D\log(D+2))].
\tag{23}
$$

Thus summing normalized source jets of a fixed total order, with unit coefficient bounds, costs

$$
H_0\exp\!\left[
O(D^2|\log\rho|)
+O(D\log(D+2))
\right].
\tag{24}
$$

For a physical width proportional to \(\beta\), this fits the stated \(O(D^2/\beta^2)+O(D\log N)\) allowance. It contains no \(D^2\log N\) term. A particular residue or divided-difference operator must still retain its actual coefficient mass; (24) does not bound an operator that has acquired unnormalized factorials or many large chain-rule coefficients.

The collective filter is included in \(H\) on its proved complex plateau. Its degree is not estimated through polynomial coefficients. Likewise the original quadratic source and its fields are retained before applying (22), rather than reconstructed after a capture.

## Physical interface

The positive result (3) applies if the completed physical endpoint density has the displayed simple cross poles and retains the two endpoint Vandermonde squares, multiplied by a bounded inherited amplitude. If residue evaluation has already consumed those zeros, that hypothesis must be replaced by the actual numerator.

For high-order confluence, the required further evidence is the coefficient of every critical partial face. Equation (16) shows that exact determinant grouping alone need not cancel it. A full-kernel zero, a source zero on that face, or an endpoint-current subtraction can do so, but must be retained before taking the regulator limit or estimating the jet.

The logarithm in (16) is not by itself a violation of the allowed growing-deficit budget. For \(\varepsilon\asymp N^{-2}/\beta\), a product of \(O(D)\) such logarithms has logarithmic cost \(O(D\log\log N)\), below the permitted \(O(D\log N)\) allowance. A completed packet norm may therefore keep those critical faces explicitly. Negative partial-face exponents or an uncontrolled number of iterated wall jets are a different quantitative issue; the regulator-uniform obstruction proved here must not be promoted to a failure of that broader packet estimate.

Accordingly, factorial normalization and source analyticity are not the remaining obstruction in this model. The unresolved physical step is a grouped norm that includes all clipped face terms together with the full \(K\)-kernel. No separate current norm or real-trace reconstruction follows by replacing that step with complete-cluster scaling.
