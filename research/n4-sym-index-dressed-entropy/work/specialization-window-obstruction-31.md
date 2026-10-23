# Exact specialization and coefficient-window obstruction

Exact Schur restrictions, exact Macdonald facet data, and any prescribed subquadratic number of normal derivatives do not determine the interior absolute coefficient-window entropy. This remains true after imposing integral signed coefficients, the physical support cone, all exact electric and angular permutations, the vacuum and stable low-degree coefficients, and positivity on the whole positive real fugacity chamber. The obstruction has a quantitative canonical-pressure criterion: a perturbation of local entropy \(s\) at an interior orbit \(G\alpha\) has torus pressure \(s-\min_{g\in G}\beta\cdot g\alpha\).

This is a theorem about inference from those data. The altered series are not claimed to satisfy the defining SU(\(N\)) matrix integral. It gives neither a counterexample to the specified physical proposition nor an entropy formula for its coefficients.

## Semigroup and specialization

Put \(n=N^2\), and use the semigroup algebra

\[
\mathcal R=\mathbb Z[x_1,x_2,x_3,p,q]/(pq-x_1x_2x_3)
\hookrightarrow
\mathbb Z[x_1,x_2,x_3,p,p^{-1}].
\]

Its monomials have precisely the physical cone exponents

\[
C\cap\mathbb Z^4
=\{a\in\mathbb Z^4:a_i\ge0,\ a_i+a_4\ge0\}.
\]

The finite symmetry group \(G=S_3\times\mathbb Z_2\) permutes the three \(x_i\) and interchanges \(p,q\). It preserves \(C\), its interior \(\mathscr D\), and physical grading \(h(a)=2\sum_i a_i+3a_4\).

The six Schur hypersurfaces are \(x_i=p\) and \(x_i=q\). Their simplifying property follows directly from the specified single-letter expression. For example, at \(x_1=p\), the relation gives \(q=x_2x_3\), and

\[
f=1-\frac{(1-x_2)(1-x_3)}{1-x_2x_3}
=\frac{x_2+x_3-2x_2x_3}{1-x_2x_3},
\]

which is independent of \(p\). The equal-angular hypersurface is \(p=q\).

Define the nonzero polynomial

\[
R=(p-q)\prod_{i=1}^3(x_i-p)(x_i-q)\in\mathcal R.
\tag{1}
\]

Electric permutations fix \(R\), and angular interchange changes its sign. Hence every even power of \(R\) is \(G\)-invariant. Its coefficient norm is at most \(2^7\), and its support has bounded diameter independently of rank.

## Concentrated perturbation

Fix any \(\alpha\in\mathscr D\), any \(s>0\), and any nonnegative integers \(J_N=o(n)\). Choose \(a_N\in C\cap\mathbb Z^4\) with \(a_N/n\to\alpha\), and put

\[
m_N=\left\lceil\frac{J_N+1}{2}\right\rceil,
\qquad
Q_N=R^{2m_N}\sum_{g\in G}X^{ga_N},
\qquad
M_N=\lceil e^{sn}\rceil.
\tag{2}
\]

Here \(X^a=x_1^{a_1}x_2^{a_2}x_3^{a_3}p^{a_4}\), understood as a semigroup monomial. There is no need to choose a particular expression for it in the five generators.

The following properties hold.

* \(Q_N\) is a nonzero \(G\)-invariant polynomial in \(\mathcal R\) with integral signed coefficients.
* Its support lies within \(O(J_N+1)=o(n)\) of the finite orbit \(\{ga_N:g\in G\}\).
* Its coefficient norm obeys \(1\le\|Q_N\|_1\le |G|2^{14m_N}=\exp(o(n))\).
* On every Schur hypersurface and on \(p=q\), the polynomial and every ambient derivative of total order at most \(J_N\) vanish exactly.
* Every support exponent has all six facet coordinates bounded below by a positive constant times \(n\), for sufficiently large \(N\). Thus all coefficients in any prescribed \(o(n)\)-thick facet slab are unchanged when \(Q_N\) is added to another series.
* The entire positive real fugacity chamber has \(Q_N\ge0\): its monomial sum is positive there, and \(R^{2m_N}\ge0\).

The facet assertion uses \(g\alpha\in\mathscr D\), uniformly over the finite orbit, and addition of supports in \(C\). It preserves exact facet specializations, all their fixed jets, the proved boundary-window zero rates, and the exact \(O(N)\) coefficient stability range.

If needed, set the perturbation to zero for the finitely many initial ranks before these support separations hold. This makes preservation of the vacuum and stable low-degree data valid at every rank, without changing any limit.

The local coefficient mass of \(M_NQ_N\) has rate exactly \(s\) at every point of \(G\alpha\):

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}
\frac1n\log\!\left(1+
\sum_{\|a/n-\alpha\|_\infty<\epsilon}
|[X^a](M_NQ_N)|\right)
=s,
}
\tag{3}
\]

and the same holds with \(\limsup\).

For completeness, cancellation cannot make an orbit cluster vanish. Let \(H=\{g:g\alpha=\alpha\}\). For a sufficiently small fixed window about \(\alpha\), its full perturbation polynomial is, at large rank,

\[
R^{2m_N}\sum_{g\in H}X^{ga_N}.
\tag{4}
\]

The semigroup algebra embeds in a Laurent polynomial domain, and both factors in (4) are nonzero. Hence (4) has a nonzero integer coefficient. Its support is inside the window, proving the lower bound \(M_N\); the norm bound in (2) proves the matching upper rate. This works for every sufficiently large integer rank and does not select a favorable subsequence.

## Addition to the exact index

Write \(c_N\) for the actual index coefficients and \(d_N=[X^{b_N}]Q_N\ne0\) for one coefficient in the cluster (4). For every rank, at least one \(t_N\in\{1,2\}\) satisfies

\[
|c_N(b_N)+t_NM_Nd_N|\ge M_N/2.
\tag{5}
\]

Indeed, the two quantities differ by \(M_Nd_N\), whose absolute value is at least \(M_N\). Define

\[
\widetilde{\mathcal I}_N
=\mathcal I_N+t_NM_NQ_N.
\tag{6}
\]

Then all exact identities and constraints enumerated above are preserved, while the modified local liminf envelope is at least \(s\). This avoids any assumption about the baseline coefficient size or its sign.

The actual index is strictly positive on the positive real chamber: its Haar integrand is a positive exponential because every \(f(x_1^m,x_2^m,x_3^m,p^m)\) is real. Equation (6) preserves that positivity because \(t_NM_NQ_N\ge0\). The vacuum and stable low-degree coefficients also remain unchanged.

If \(S_+(\alpha)\) denotes the baseline local limsup envelope, the triangle inequality gives

\[
\widetilde S_+(\alpha)\le\max\{S_+(\alpha),s\},
\qquad
\widetilde S_-(\alpha)\ge s.
\tag{7}
\]

Thus choosing \(s>S_+(\alpha)\) makes both modified rates exactly \(s\). Finite elementary canonical bounds guarantee that such an \(s\) exists at any fixed interior point. More generally, (5) already proves an arbitrary lower-rate insertion without needing to know the baseline rate.

## Compatibility with canonical upper certificate

For a fixed real chamber weight

\[
\beta_i>0,\qquad\beta_4>0,\qquad
\beta_1+\beta_2+\beta_3-\beta_4>0,
\]

the perturbation has the exact weighted coefficient-norm rate

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\sum_a|[X^a](t_NM_NQ_N)|e^{-\beta\cdot a}
=s-\min_{g\in G}\beta\cdot g\alpha.
}
\tag{8}
\]

The upper bound follows from the coefficient norm of \(R^{2m_N}\), the \(o(n)\) displacement, and the finite monomial sum. For the lower bound, select a cluster minimizing \(\beta\cdot g\alpha\) and use its nonzero integer coefficient as in (4).

The same rate holds for the supremum of the perturbation on the complete radius torus. Cauchy's inequality bounds every weighted coefficient by that supremum, and the converse bound is the weighted coefficient norm. The polynomial has only \(O(n^4)\) possible lattice exponents, so this comparison costs \(o(n)\) in the logarithm. Equation (8) is locally uniform in \(\beta\).

Consequently, suppose the known input consists of upper certificates \(U(\beta)\) for the baseline torus pressure at weights in a set \(K_0\). The modification retains every one of those certificates whenever

\[
s\le
\inf_{\beta\in K_0}
\left[U(\beta)+\min_{g\in G}\beta\cdot g\alpha\right].
\tag{9}
\]

This makes the obstruction quantitative. A specialization-based argument supplemented by those upper bounds cannot exclude any added rate allowed by (9). If their dual ceiling exceeds the proposed gravitational value, the exact specialization data do not close that gap. No claim that the presently available numerical ceiling has a particular gap is made here.

## Every fixed rational ray

The obstruction can preserve substantially more than a fixed finite family of specializations. Enumerate all primitive integral chamber weights \(w^{(1)},w^{(2)},\ldots\). The monomial ray

\[
x_i=t^{w_i},\qquad p=t^{w_4},
\qquad q=t^{w_1+w_2+w_3-w_4}
\tag{10}
\]

is annihilated, for example, by

\[
B_w=x_1^{w_2}-x_2^{w_1}.
\tag{11}
\]

Take the product of all \(G\)-transforms of \(B_w\), so the product is invariant and vanishes along the ray and its symmetry orbit. Multiply \(R\) by the corresponding orbit products for the first \(L_N\) rays. Choose \(L_N\to\infty\) sufficiently slowly, and an even multiplicity tending to infinity, so the total polynomial degree remains \(o(n)\). This is possible because each fixed initial product has finite degree.

The resulting replacement for \(R^{2m_N}\) has integral coefficients, is nonnegative on the positive real chamber, has coefficient norm \(\exp(o(n))\), and has support displacement \(o(n)\). Equations (3)–(8) therefore remain unchanged. For every fixed rational ray and every fixed ambient jet order, the altered series and the actual index agree exactly on that ray for all sufficiently large \(N\).

One can also retain any prescribed \(J_N=o(n)\) jets on the original finite Schur family: increase \(L_N\) slowly enough that the product of its degree and \(J_N+1\) is still \(o(n)\), and use even multiplicity at least \(J_N+1\).

There is no identity-theorem contradiction. At each rank only finitely many rays are imposed, and the rank after which a particular ray agrees can grow with its arithmetic complexity. Thus even complete asymptotic information on every fixed rational ray requires additional uniformity in the ray and rank to control the absolute four-charge window.

## Consequence

The missing information is quantitatively transverse and uniform in rank. Exact lower-dimensional characters, their subquadratic jets, and pointwise limits along every fixed rational ray leave an entropy-sized kernel concentrated inside \(\mathscr D\). A useful proof or counterexample must exploit a stronger property of the actual integral, a sufficiently sharp complete torus bound, or uniform specialization estimates whose complexity reaches the quadratic charge scale.
