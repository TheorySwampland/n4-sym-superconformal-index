# A six-type obstruction to a smaller chronological tube norm

Batch 59, starting from `d809b33`. The complete original even-chain wall quotient can have cubic growth on the chronological logarithmic tubes, even after every numerator zero is included. A family with \(6M\) chains of fixed length ten has net exact-offset pole order \(3M^2+6M\), and its full wall quotient has modulus \(\exp(\Theta(M^3))\) on the standard tubes. Its ordered contact functional is nonzero on an explicit finite Laurent carrier.

This rules out a uniform \(\exp(O(nv\log n))\) estimate for that complete-integrand tube supremum, where \(n\) is active physical length and \(v\) is active chain count. It does not give a lower bound for an integrated coefficient or for the original central or diffuse filter. Cancellation after integration, a different cycle representation, or vanishing at low polar deficit can still improve the final bound.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The construction uses the exact pair formula and the actual inherited tubes, rather than repeating the batch-58 finite-jet estimate. No numerical calculation, old rerun, or independent review was used.

## Exact-offset exponent of a pair

Assign chain \(i\) length \(k_i\in2\mathbb N\) and a forest position

\[
X_i=p^{b_i}\tau^{a_i}Y,
\qquad b_i,a_i\in\mathbb Z.
\tag{1}
\]

After normal scaling, a theta factor whose height is zero and whose integer offset is zero contributes a linear tube factor. Let \(E_{ij}\) be its net exponent in the complete normalized bath \(\widehat B_{ij}=p^{-2k_i k_j}B_{k_i,k_j}\). A numerator zero counts positively and a denominator zero negatively. Parameters are generic, so no nonzero nome translate coincides with this divisor.

For chains of the same height,

\[
\begin{aligned}
E_{ij}={}&\mathbf1_{a_i=a_j}
+\mathbf1_{a_i+k_i=a_j+k_j}\\
&-\mathbf1_{a_i=a_j+k_j}
-\mathbf1_{a_i+k_i=a_j}.
\end{aligned}
\tag{2}
\]

For a lower-height chain \(i\), with \(b_j=b_i+1\),

\[
E_{ij}
=\mathbf1_{a_i+k_i\in(a_j,a_j+k_j]}
-\mathbf1_{a_i\in(a_j,a_j+k_j]}.
\tag{3}
\]

For height separation larger than one, \(E_{ij}=0\). Formula (3) also covers cancellation when both endpoints lie in the displayed interval.

These identities follow directly from the exact pair formula. At equal heights its relevant factor is

\[
\frac{\theta(v)\theta(\tau^{k_i-k_j}v)}
{\theta(\tau^{-k_j}v)\theta(\tau^{k_i}v)}.
\]

At height difference \(-1\), the relevant color product is

\[
\prod_{d=1}^{k_j}
\frac{\theta(p\tau^{k_i-d}v)}{\theta(p\tau^{-d}v)}.
\]

Substituting \(v=p^{b_i-b_j}\tau^{a_i-a_j}\) gives (2)--(3). In particular, each pair has at most one exact-offset denominator zero. Its other integer-offset factors contribute bounded rational units on a sufficiently small tube. This improves the raw count of dangerous factors, but does not bound their signed cumulative order linearly in the active length.

## Endpoint identity

For a collection \(C\) of chains, define the integer occupancy and discrete derivative

\[
f_b(a)=\sum_{i\in C:\,b_i=b}\mathbf1_{[a_i,a_i+k_i)}(a),
\qquad
\Delta f_b(a)=f_b(a)-f_b(a-1).
\tag{4}
\]

Each chain contributes \(\delta_{a_i}-\delta_{a_i+k_i}\) to \(\Delta f_b\). Let \(c_C=|C|\), and let

\[
q(C)=\sum_{\{i,j\}\subset C}E_{ij}
\tag{5}
\]

be the complete net exact-offset exponent. Summing (2) at each height and (3) between adjacent heights gives

\[
\boxed{
q(C)
=\frac12\sum_b\|\Delta f_b\|_2^2-c_C
+\sum_b\langle f_b,\Delta f_{b+1}\rangle.
}
\tag{6}
\]

For the adjacent-height term, discrete summation by parts gives

\[
-\sum_a\Delta f_b(a)f_{b+1}(a-1)
=\sum_a f_b(a)\Delta f_{b+1}(a).
\tag{7}
\]

The quadratic expression in (6) can be negative for nonnegative interval occupancies. Therefore positivity of the same-height Vandermonde contribution alone does not establish \(q(C)\ge-O(c_C)\) or \(q(C)\ge-O(\sum_{i\in C}k_i)\).

## Six fixed chain types

Take \(M\) copies of each of the following six types, all of length ten:

| Type | Height \(b\) | Start \(a\) |
| --- | ---: | ---: |
| \(L_1\) | 0 | 6 |
| \(L_2\) | 0 | 8 |
| \(L_3\) | 0 | 10 |
| \(U_0\) | 1 | 0 |
| \(U_1\) | 1 | 2 |
| \(U_2\) | 1 | 4 |

Thus

\[
v=6M,\qquad n=60M.
\tag{8}
\]

Two copies of the same type have \(E=+2\). Distinct types at the same height have \(E=0\), since their starts and ends do not coincide. Every lower/upper pair has \(E=-1\): each lower start lies in every upper interval \((a,a+10]\), and each lower end lies beyond all those intervals.

Consequently

\[
\boxed{
q(C)=6M(M-1)-9M^2=-3M^2-6M.
}
\tag{9}
\]

The first term includes every exact numerator zero. In (6), the endpoint square contributes \(6M^2\), the adjacent-height term contributes \(-9M^2\), and the subtraction of the chain count contributes \(-6M\). Since \(n=60M\), (9) disproves any universal linear lower bound \(q(C)\ge-Cn\) for these complete pair quotients.

## An actual inward contact order

Choose one \(U_0\) copy as the final root. Relative to it, the target anchor ratios are

\[
\frac{X_{L_1}}{X_{U_0}}=\frac{\tau^6}{p},\quad
\frac{X_{L_2}}{X_{U_0}}=\frac{\tau^8}{p},\quad
\frac{X_{L_3}}{X_{U_0}}=\frac{\tau^{10}}p,
\qquad
\frac{X_{U_1}}{X_{U_0}}=\tau^2,\quad
\frac{X_{U_2}}{X_{U_0}}=\tau^4.
\tag{10}
\]

All nonunit ratios are inside the original root circles in a strong defining chamber. Every additional \(U_0\) copy has target ratio one. Give those active original roots radii larger than the final root's original radius, so their unit contacts carry the inherited inside indicator. Assign the processing labels in the order below, with the final root last. Sufficiently small nome excludes every nonzero nome translate by the actual separator construction.

In round \(m=1,\ldots,M\), append the \(m\)-th copies in the order

\[
L_1,L_2,L_3,U_1,U_2,
\tag{11}
\]

then append the \((m+1)\)-st \(U_0\) copy if \(m<M\). The initial root is the first \(U_0\) copy. There are \(r=6M-1\) captures. A newly added lower chain has an original pole against the root. A newly added upper chain has its pole through the previously captured lower chains. The latter are inherited multiple contacts, with all numerator zeros retained.

Let \(u_j\) be the centered displacement of the \(j\)-th appended vertex from its target position, and set the root displacement to zero. The exact-offset part of the complete wall quotient is, up to a nonzero sign,

\[
H(\boldsymbol u)
=\frac{\displaystyle\prod_{\text{six types }T}\Delta(\boldsymbol u_T)^2}
{\displaystyle\prod_{i\text{ lower},\,j\text{ upper}}(u_i-u_j)}.
\tag{12}
\]

The root is included among the \(U_0\) variables in this formula. On the chronological hierarchy, the leading exponent associated with a newly added vertex is

\[
e_j=2\,\#\{\text{earlier copies of its type}\}
-\#\{\text{earlier vertices at the opposite height}\}.
\tag{13}
\]

In round \(m\), these exponents are

\[
(-m,-m,-m,-m-2,-m-2,-m),
\tag{14}
\]

with the final \(-m\) omitted in round \(M\). Every exponent is at most \(-1\).

The contact functional is nonzero, not merely a formal pole count. To see this at generic nonzero \(h\), use finite local coordinates

\[
t_j=\frac{X_j}{a_jX_{U_0}}-1,
\]

where \(a_j\) is its target ratio in (10), or one for another \(U_0\) copy. The complete local meromorphic form has factor \(H(\boldsymbol t)\) times an analytic unit \(V_h(\boldsymbol t)\), with \(V_h(0)\ne0\). The logarithmic Jacobians are included in this unit. Choose the finite Laurent carrier

\[
F_{\rm witness}=\prod_{j=1}^{r}t_j^{-e_j-1}.
\tag{15}
\]

All exponents are nonnegative. In the ordered Laurent expansion \(|t_1|\ll\cdots\ll|t_r|\), the leading monomial of \(H\) is a nonzero constant times \(\prod_jt_j^{e_j}\). Every other term differs by a nonzero flow from an earlier variable to a later one. Such an acyclic flow cannot have zero divergence. Homogeneity also excludes a positive-degree Taylor term of \(V_h\) from contributing to the same coefficient. Hence the complete iterated residue against (15) is a nonzero constant times \(V_h(0)\).

The carrier degree is

\[
\sum_j(-e_j-1)=-q(C)-r=3M^2+1.
\tag{16}
\]

It can be lifted to a finite original-label Laurent carrier by using each chain's first label as its anchor. It is normal-holomorphic with fugacity-dependent coefficients. This proves that the ordered contact geometry is an actual nonzero meromorphic functional; it does not identify the witness with the original central or diffuse filter.

## Cubic modulus on the complete tube

Use the fixed separation ratio \(\delta=1/32\) and chronological radii

\[
|u_j|=\delta^{r-j+1}=\delta^{6M-j},
\qquad 1\le j\le r.
\tag{17}
\]

For any pair, its displacement difference is comparable to the later radius, with comparison constants independent of \(M\). The same statement holds on the original-edge forest tube: each vertex coordinate is its newest edge coordinate plus a signed sum of earlier coordinates, whose geometric tail is smaller than the newest coordinate. The batch-57 triangular homotopy therefore preserves these estimates and the actual ordered residue.

The exact signed power of \(\delta\) in (12) is

\[
S_M=\sum_{j=1}^{r}(6M-j)e_j.
\tag{18}
\]

In a full round \(m\), the contribution is

\[
-m\bigl(36(M-m)+15\bigr)-24(M-m)-6.
\]

The same formula applies to the final round because its omitted sixth radius would have exponent zero. Summing gives

\[
\boxed{
S_M=-6M^3-\frac{39M^2-9M}{2}.
}
\tag{19}
\]

All other factors in the complete wall quotient have nonzero integer offsets. Here the six positions and all chain lengths are fixed, so the modulus of each such rational factor is bounded above and below by positive constants on (17). There are \(O(M^2)\) factors. The comparison errors in replacing displacement differences by their later radii also contribute only \(\exp(O(M^2))\).

Writing \(R_M\) for the complete original normalized pair wall quotient, including all numerator factors, therefore gives the uniform estimate

\[
\boxed{
\log|R_M|
=|\log\delta|\left(6M^3+\frac{39M^2-9M}{2}\right)+O(M^2)
\quad\text{on the chronological tube.}
}
\tag{20}
\]

In particular, its supremum cannot satisfy \(\log\sup|R_M|=O(nv\log n)\), since \(nv\log n=O(M^2\log M)\). The product in (20) is already the full bath \(\prod\widehat B_{ij}\); resumming the signed graph expansion to that product does not remove this pointwise obstruction.

## Consequence for the remaining estimate

The new obstruction is specific. A factorwise estimate on the standard chronological tube is not merely wasting a cubic power by overlooking numerator zeros: the complete modulus can itself be cubic. The exact endpoint identity (6) explains why a proposed linear cumulative pole-order bound fails, and (15) verifies that the geometry is not excluded by an identically zero contact functional.

Neither (9) nor (20) is a coefficient lower bound. The witness degree in (16) is quadratic in the active population; it can consume substantially more normal order than the contact rank. This argument does not determine the first nonzero normal coefficient for the original filter, nor does it prove that a low-deficit packet realizes the large tube norm. The complete residue integral can have cancellations that its modulus cannot capture.

A further improvement therefore needs an estimate after that integration, a different cycle with smaller complete norm, or an exact structural vanishing statement for the relevant low-deficit carrier. The batch-58 finite-jet source and Ward bounds remain unaffected.

The companion [vertex-circle construction](macdonald-vertex-circle-contact-cycle-59.md) supplies such a different cycle representation, with signed coefficients and the original anchor retained. Its [actual current bound](macdonald-sublinear-deficit-current-bound-59.md) uses that exact local completion before taking a norm. This does not alter the chronological supremum obstruction proved here.
