# A growing strip next to a support facet

This record extends the exact-facet estimate in [coefficient.md](coefficient.md) to a strip whose width grows with rank. The result does not determine the prescribed four-dimensional local envelope: its fixed positive windows have width proportional to \(N^2\), whereas the strip proved here has width \(o(N^2/\log N)\). The derivation is new exploration and has not undergone a separate independent review.

The subsequent all-mode theorem in [macdonald-cycle.md](macdonald-cycle.md) removes this width restriction for the boundary limit: it proves zero absolute four-charge coefficient entropy when \(N\to\infty\) is taken first at fixed relative strip width and that width then tends to zero. The explicit finite-grading estimate below remains useful independently of that stronger limiting statement.

The later [corner estimate](corner-insertion.md) also proves the cycle-preserving insertion bound identified below as missing, giving a rank-independent absolute convergence region. The [normalized edge estimate](normalized-pieri.md) improves its quantitative facet bounds. The loss described in this earlier record is therefore a limitation of its factorial proof, rather than the current best estimate.

## Result

Put \(t=x_1\), \(u=x_2\), \(z=x_3\), and \(v=y\). For fixed \(k\geq0\), define the Laurent coefficient norm

\[
\|[z^k]\mathcal I_N\|_{T,U,V}
=\sum_{a,b,d}|c_N(a,b,k,d)|T^aU^bV^d,
\qquad 0<T,U,V<1.
\]

The support theorem gives \(a,b\geq0\) and \(d\geq-k\), so this is a Laurent norm with finitely many possible negative powers of \(v\). There are finite constants \(M,C\), depending only on \(T,U,V\), such that

\[
\boxed{
\sup_{N\geq2}\|[z^k]\mathcal I_N\|_{T,U,V}
\leq M C^k k!\qquad(k\geq0).
}
\]

In particular, if \(K_N\log(K_N+2)=o(N^2)\), then for each fixed \(L<\infty\),

\[
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{\substack{0\leq a_3\leq K_N\\
0\leq a_1,a_2\leq LN^2\\-K_N\leq a_4\leq LN^2}}
|c_N(a)|\right)=0.
\]

The condition is equivalent to \(K_N=o(N^2/\log N)\). The exact symmetries in [coefficient.md](coefficient.md) carry this conclusion to the other five facets, with corresponding transformed coordinate bounds.

A quantitative form is useful. Define

\[
S_N(J,K)=\sum_{\substack{0\leq a_3\leq K\\a_1+a_2+a_4\leq J}}|c_N(a)|.
\]

The sum is finite by the support cone. Uniformly in rank, for \(J\geq1\) and integers \(0\leq K\leq J\),

\[
\boxed{\quad
\log(1+S_N(J,K))
=O\!\left(J^{2/3}+\sqrt{KJ}+K\log(K+2)\right).
\quad}
\]

The implicit constant is absolute. At \(K=0\), this recovers the \(J^{2/3}\) facet bound.

## Macdonald insertion

The argument keeps the exact facet cancellations before bounding coefficients. It uses the Macdonald Cauchy identity, orthogonality, norm formula, and elementary Pieri rule appearing in [Hatsuda, arXiv:2503.03952v1](https://arxiv.org/html/2503.03952v1#S2.SS2). The explicit pair form of the elementary Pieri coefficient is also given in [Tsymbaliuk's presentation](https://www.math.purdue.edu/~otsymbal/Talks/T02.%20Talk_at_MIT_2010.pdf). The estimates below are deductions from those identities, not claims quoted from either source.

For a partition \(\lambda\), write \(p_\lambda(X)=\prod_i p_{\lambda_i}(X)\), \(h=|\lambda|\), and

\[
\mathcal L_{N,\lambda}(t,u,v)
=\int_{U(N)}dX\,
\exp\!\left[\sum_{m\geq1}\frac{f_0(t^m,u^m;v^m)}m
p_m(X)p_m(X^{-1})\right]
p_\lambda(X)p_\lambda(X^{-1}),
\]

where \(f_0=(t+u-tu-v)/(1-v)\). The empty insertion is the U(N) facet index.

Use Macdonald polynomials \(P_\nu(X;v,t)\), with \(Q_\nu=b_\nu P_\nu\), and define multiplication coefficients by

\[
p_\lambda P_\nu=\sum_\kappa a_{\lambda,\nu}^{\kappa}P_\kappa.
\]

The Cauchy identity and finite-variable norm formula give the exact identity

\[
\mathcal L_{N,\lambda}
=H_N\sum_{\ell(\nu)\leq N}u^{|\nu|}
\sum_{\ell(\kappa)\leq N}
(a_{\lambda,\nu}^{\kappa})^2
\frac{b_\nu}{b_\kappa}R_{N,\kappa},
\]

where

\[
H_N=\frac{(v;v)_\infty}{(t;t)_N(t^Nv;v)_\infty},
\qquad
R_{N,\kappa}
=\prod_{i=1}^{\ell(\kappa)}
\frac{(t^{N-i+1};v)_{\kappa_i}}
{(t^{N-i}v;v)_{\kappa_i}}.
\]

All parameters in this identity are formal; the square of the multiplication coefficient is an algebraic square, not a complex modulus. Norm inequalities are applied afterward. The existing facet product bounds give

\[
\sup_{N,\kappa}\|H_N\|_{T,V}\|R_{N,\kappa}\|_{T,V}
\leq H(T,V)R(T,V)<\infty.
\]

## Pieri estimate

If \(\kappa/\nu\) is a vertical \(r\)-strip, the coefficient of \(P_\kappa\) in \(e_rP_\nu\) is a product over pairs \(i<j\) for which row \(i\) is unchanged and row \(j\) gains a box:

\[
\psi'_{\kappa/\nu}
=\prod_{\substack{i<j\\\kappa_i=\nu_i,\ \kappa_j=\nu_j+1}}
\frac{(1-v^{\nu_i-\nu_j}t^{j-i-1})
(1-v^{\kappa_i-\kappa_j}t^{j-i+1})}
{(1-v^{\nu_i-\nu_j}t^{j-i})
(1-v^{\kappa_i-\kappa_j}t^{j-i})}.
\]

For each pair, \(\delta=\nu_i-\nu_j\geq1\), because adding a box below an unchanged row of equal length would violate the partition condition. Put \(d=j-i\). The norm of this factor is at most

\[
\frac{(1+VT^{d-1})(1+T^{d+1})}
{(1-VT^d)(1-T^d)}.
\]

Each added row encounters each distance \(d\) at most once. Thus

\[
\|\psi'_{\kappa/\nu}\|_{T,V}\leq A^r,
\qquad
A=\prod_{d\geq1}
\frac{(1+VT^{d-1})(1+T^{d+1})}
{(1-VT^d)(1-T^d)}<\infty.
\]

Newton's identity in the elementary basis is

\[
p_m=\sum_{r=1}^{m}\frac mr(-1)^{m-r}
\sum_{\substack{r_1+\cdots+r_r=m\\r_i\geq1}}
e_{r_1}\cdots e_{r_r}.
\]

Its total absolute elementary coefficient is \(2^m-1\). Each product of elementary functions of total degree \(m\) is dominated coefficientwise in the Schur basis by \(p_1^m\): every sequence of vertical-strip additions injects into a sequence of single-box additions by ordering each strip from top to bottom. Applying the bounded Macdonald Pieri rule along the same paths gives

\[
\|a_{\lambda,\nu}^{\kappa}\|_{T,V}
\leq(2A)^h f^{\kappa/\nu},
\]

where \(f^{\kappa/\nu}\) is the number of standard Young tableaux of the skew shape, equivalently the coefficient of \(s_\kappa\) in \(p_1^h s_\nu\).

## Norm ratio and thermal trace

For a box with arm \(a\) and leg \(l\), the Macdonald hook factor is

\[
b(a,l)=\frac{1-v^at^{l+1}}{1-v^{a+1}t^l},
\qquad
b_\nu=\prod_{s\in\nu}b(a_\nu(s),l_\nu(s)).
\]

The norms of both \(b(a,l)\) and its reciprocal are bounded by

\[
R_{a,l}=
\frac{(1+V^aT^{l+1})(1+V^{a+1}T^l)}
{(1-V^aT^{l+1})(1-V^{a+1}T^l)}.
\]

On adding one box, the changed hooks lie in its row and column, together with the new hook. The row's arm lengths are distinct and the column's leg lengths are distinct. Since \(R_{a,l}\leq R_{a,0}\) and \(R_{a,l}\leq R_{0,l}\), the quotient of the hook products in either direction is bounded by

\[
B=R_{0,0}
\prod_{a\geq0}R_{a,0}^{\,2}
\prod_{l\geq0}R_{0,l}^{\,2}<\infty.
\]

Chaining \(h\) one-box additions yields \(\|b_\nu/b_\kappa\|\leq B^h\).

The Schur Hall inner product makes multiplication by \(p_1\) a bosonic creation operator with adjoint \(\partial/\partial p_1\). Its exact thermal trace is

\[
\sum_\nu U^{|\nu|}\sum_\kappa(f^{\kappa/\nu})^2
=Z(U)\frac{h!}{(1-U)^h},
\qquad
Z(U)=\prod_{j\geq1}(1-U^j)^{-1}.
\]

For example, in the occupation basis of the mode \(p_1\), the relevant diagonal element is \((n+h)!/n!\), and
\(\sum_{n\geq0}U^n(n+h)!/n!=h!/(1-U)^{h+1}\). The other modes supply the remaining factors of \(Z(U)\).

Taking norms in the exact insertion formula and then removing its rank restrictions proves

\[
\boxed{
\|\mathcal L_{N,\lambda}\|_{T,U,V}
\leq H R Z(U)
\left(\frac{4A^2B}{1-U}\right)^h h!.
}
\]

This is uniform in the background partition, insertion partition, and rank.

## Transverse expansion

The exact difference of single-letter functions is

\[
\delta f=f-f_0
=\sum_{r\geq1}z^r h_r(t,u,v),
\qquad
h_r=\frac{(1-t)(1-u)(1-tu/v)}{1-v}
\left(\frac{tu}{v}\right)^{r-1}.
\]

Set

\[
R_0=\max(1,TU/V),
\qquad D_0=\frac{(1+T)(1+U)(1+TU/V)}{1-V}.
\]

For every \(m,r\geq1\), the Laurent norm satisfies

\[
\|h_r(t^m,u^m,v^m)\|_{T,U,V}
\leq D_0 R_0^{mr}.
\]

Expand the transverse exponential in the U(N) integral. A term is specified by multiplicities \(n_{m,r}\) and has transverse degree \(k=\sum_{m,r}mr n_{m,r}\). Its power-sum insertion has size \(h=\sum_{m,r}m n_{m,r}\leq k\); its factorial weight is \(\prod_{m,r}(m^{n_{m,r}}n_{m,r}!)^{-1}\). The insertion estimate is therefore bounded by \(M_0\max(1,C_0)^k k!\), independently of the multiplicities.

The remaining scalar majorant is

\[
E(z)=\exp\!\left[\sum_{m,r\geq1}\frac{D_0}{m}(R_0z)^{mr}\right]
=\prod_{r\geq1}(1-(R_0z)^r)^{-D_0}.
\]

It is finite at \(z=(2R_0)^{-1}\), so its \(k\)-th coefficient is at most \(E((2R_0)^{-1})(2R_0)^k\). This proves the factorial coefficient bound for U(N). The inverse abelian factor \(\operatorname{PE}[-f]\) has finite Laurent coefficient norm at the same positive radii with a possibly smaller transverse radius. Multiplying its exponentially bounded transverse coefficients into the U(N) bound preserves a bound \(MC^k k!\). Hence the result holds for the exact SU(N) coefficient problem.

For the strip limit, take \(T=U=V=\rho<1\). On the stated coordinate box, \(a_1+a_2+a_4\leq3LN^2\), so the sum is at most

\[
\rho^{-3LN^2}M\sum_{k=0}^{K_N}C^k k!.
\]

After dividing the logarithm by \(N^2\), the factorial term vanishes under the stated hypothesis. Letting \(\rho\uparrow1\) proves the zero rate; nonnegativity of \(\log(1+\cdot)\) supplies the opposite inequality.

## Quantitative optimization

For equal radii \(\rho=e^{-\beta}\), \(0<\beta\leq1\), the products above obey

\[
\log M=O(\beta^{-2}),
\qquad \log C=O(\beta^{-1}).
\]

The double product in \(R\) accounts for \(\beta^{-2}\); the one-dimensional products in \(A,B,H,Z\) have logarithm \(O(\beta^{-1})\). Also \(D_0=O(\beta^{-1})\), and \(\log E(1/2)=O(D_0)\). The abelian factor contributes at most \(O(\beta^{-1})\) at a fixed transverse radius. These bounds are uniform in rank and insertion order.

Consequently

\[
\log(1+S_N(J,K))
\leq \beta J+O\!\left(\beta^{-2}+K\beta^{-1}
+K\log(K+2)\right).
\]

For \(0\leq K\leq J\), take \(\beta=\max(J^{-1/3},\sqrt{K/J})\), which lies in \((0,1]\). This gives the displayed quantitative bound.

## Single-cycle refinement

For a single power sum, the factorial loss can be removed. At every fixed \(T,U,V<1\), there are finite rank-independent constants \(M_1,C_1\) such that

\[
\boxed{\quad
\|\mathcal L_{N,(m)}\|_{T,U,V}\leq M_1C_1^m
\qquad(m\geq1).
\quad}
\]

Here is a proof that uses both Pieri rules. Let

\[
G(w;X)=\sum_{r\geq0}g_r(X;v,t)w^r
=\exp\!\left[\sum_{n\geq1}\frac{1-t^n}{1-v^n}
\frac{p_n(X)w^n}{n}\right],
\]

and let \(H(w;X)=\sum h_r(X)w^r\), \(E(w;X)=\sum e_r(X)w^r\) denote the ordinary complete and elementary generating functions. Directly comparing logarithms gives the exact identity

\[
H(w;X)=\prod_{j\geq0}G(t^jw;X)
\prod_{l\geq1}E(-v^lw;X).
\]

Macdonald duality converts the elementary Pieri rule at swapped parameters into the horizontal rule for \(g_rP_\nu\), with a factor \(b_\kappa/b_\nu\). The previous hook-ratio bound therefore gives a horizontal-strip coefficient norm at most \(A_h^r\), where

\[
A_h=B A(V,T).
\]

Applying these two bounded Pieri rules to the product for \(H\), the coefficient norm of multiplication by \(h_r\), in the Macdonald basis, is dominated by multiplication in the Schur basis by the coefficient of \(w^r\) in

\[
\mathsf H(w;X)=\prod_{j\geq0}H(A_hT^jw;X)
\prod_{l\geq1}E(AV^lw;X).
\]

Newton's identity \(p_m=\sum_{r=0}^{m-1}(-1)^r(m-r)e_rh_{m-r}\) then gives

\[
\|a_{(m),\nu}^{\kappa}\|_{T,V}
\leq m\,[s_\kappa]\big(\mathsf F_m s_\nu\big),
\qquad
\sum_{m\geq0}\mathsf F_m w^m
=\prod_{j\geq0}H(A_hT^jw)
\prod_{l\geq0}E(AV^lw).
\]

All \(\mathsf F_m\) are Schur-positive. Writing this last generating function as \(\exp[\sum_{n\geq1}\gamma_np_nw^n/n]\), its coefficients are

\[
\gamma_n=\frac{A_h^n}{1-T^n}
+(-1)^{n-1}\frac{A^n}{1-V^n}.
\]

The Hall norm satisfies the exact generating identity

\[
\sum_{m\geq0}\|\mathsf F_m\|_{\rm Hall}^2s^m
=\exp\!\left[\sum_{n\geq1}\frac{\gamma_n^2s^n}{n}\right].
\]

This series has positive radius of convergence: putting \(D=\max(A,A_h)\), the bound \(|\gamma_n|\leq D^n((1-T)^{-1}+(1-V)^{-1})\) proves convergence at \(s=(2D^2)^{-1}\). Thus \(\|\mathsf F_m\|_{\rm Hall}^2\leq M_F C_F^m\).

For any homogeneous symmetric function \(F\) of degree \(m\), the Schur thermal trace is at most

\[
\sum_\nu U^{|\nu|}\|F s_\nu\|_{\rm Hall}^2
\leq Z(U)(1-U)^{-m}\|F\|_{\rm Hall}^2.
\]

This follows by expanding \(F\) in power sums: the trace multiplies the norm of each \(p_\lambda\) by \(\prod_i(1-U^{\lambda_i})^{-1}\leq(1-U)^{-m}\). Applying this inequality to \(\mathsf F_m\) in the insertion formula, together with \(\|b_\nu/b_\kappa\|\leq B^m\), gives

\[
\|\mathcal L_{N,(m)}\|
\leq HRZ(U)M_F\,m^2
\left(\frac{BC_F}{1-U}\right)^m.
\]

Absorbing \(m^2\) into an exponential proves the refinement.

## Remaining loss

The proof used for the growing strip replaces every power sum \(p_m\) by elementary products and then by \(p_1^m\). It therefore loses the cycle structure of \(\lambda\): for the single cycle \(\lambda=(m)\), that argument has \(m!\), whereas the ordinary Schur thermal norm has only \(m/(1-U^m)\). The single-cycle refinement avoids this particular loss, but its positive Schur majorant mixes power-sum modes. Repeating a degree-\(m\) majorant \(n\) times can have a \(p_1^{mn}\) component and hence a thermal factorial \((mn)!\). It does not give the \(n!\) behavior needed to cancel the repeated-mode plethystic denominator. Neither estimate therefore sums to a rank-uniform analytic neighborhood of the facet.

A bound of the form \(\|\mathcal L_{N,\lambda}\|\leq MC^{|\lambda|}z_\lambda\), with \(z_\lambda=\prod_m m^{n_m}n_m!\), would preserve enough cycle structure to remove this obstruction. Neither the Pieri argument here nor fixed-order elliptic-Macdonald expansions prove that stronger estimate. The present result therefore gives a controlled growing strip but no conclusion for \(k=\epsilon N^2\) at fixed \(\epsilon>0\), and no proof or counterexample for an interior point of the original proposition.
