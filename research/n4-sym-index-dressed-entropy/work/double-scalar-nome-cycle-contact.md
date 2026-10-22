# Complete diagonal nome contact

Date: 2026-10-23. The simultaneous diagonal contact of any number of minimal nome rows has an exact permutation-cycle current. It includes every row–row paired pole and every one-sided row–core contact. The completed current is analytic in its normal parameter at the wall on an analytic closed-torus source, although its individual pointwise factors are not. At normal order \(r\), at most \(r\) additional core roots are exposed. A supplied signed marginal-source bound then gives a contact-jet cost of order \(r\log N\), with no diagonal pole gap.

This is an actual contact-current estimate, rather than a guarded estimate of separate theta denominators. It resolves the all-order version of the isolated diagonal normal operation. Non-diagonal theta contacts, the lower Young classes of a complete scalar residue, and inherited relative endpoint currents remain separate. No complete Abel-tail bound is claimed. The deduction awaits independent review.

The physical normal factors and their first-order two-row current are [two-row nome contact](double-scalar-nome-diagonal-contact.md). The full minimal-row activity, source, scalar Jacobian and highest pure-wall coefficient are [successive nome layer](double-scalar-nome-layer-row.md). The Cauchy determinant normalization is also used in [mixed-chamber row current](double-scalar-mixed-chamber-row-current.md).

## Physical normal operation

At a primitive pure wall, use

$$
t_0^\ell=p^{-A},\qquad x=p^At^\ell=1-h,\qquad
k\ell+n=N,\qquad k\ge1.
\tag{1}
$$

There are \(k\) minimal row anchors \(V=(v_1,\ldots,v_k)\) and \(n\) retained core roots \(Y=(y_1,\ldots,y_n)\). The full pair kernel has the exact local factorizations

$$
\mathfrak R_{\ell,\ell}(v_i/v_j;h)
=U_{ij}(h)Q_x(v_i/v_j),\qquad
\mathfrak S_\ell(v_i/y_j;h)
=S_{ij,\mathrm{reg}}(h)B_x(v_i/y_j),
\tag{2}
$$

with

$$
Q_x(z)=\frac{(1-z)(1-z^{-1})}{(1-xz)(1-x/z)},\qquad
B_x(z)=\frac{1-z}{1-xz}
=1-hD_x(z),\qquad D_x(z)=\frac z{1-xz}.
\tag{3}
$$

Every remaining theta and gamma factor stays in the literal regular amplitude \(H(V,Y;h)\). In particular,

$$
\begin{aligned}
H={}&h^k\mathfrak A_\ell(t,u)^k\mathfrak c(t,u)^n
\prod_{a<b}\mathfrak K(y_a/y_b;t,u)\\
&\times\prod_{i<j}U_{ij}(h)
\prod_{i,j}S_{ij,\mathrm{reg}}(h)\,
B_N\!\left(
\bigsqcup_{i=1}^k\{v_i,tv_i,\ldots,t^{\ell-1}v_i\}
\sqcup Y\right).
\end{aligned}
\tag{4}
$$

The physical exponential source is already in these full gamma factors. If central and diffuse filters have been paired on this same stratum, their sum replaces \(B_N\) by one, including all normal jets. Otherwise the displayed original insertion is retained.

The closed diagonal normal period is

$$
\boxed{
J_{k,n}(h)
=\int_{\mathbb T^{k+n}}
H(V,Y;h)\,
\prod_{i<j}Q_x(v_i/v_j)
\prod_{i,j}B_x(v_i/y_j)\,d\mu(V,Y).
}
\tag{5}
$$

Its row contribution to the physical period is \(h^{-k}J_{k,n}(h)/(k!\,n!)\). The theorem below assumes that the other polar factors have been put into their actual regular signed-source input on a stated tube. It does not declare \(H\) regular across an additional theta contact. Such a contact has its own current.

The integration in (5) is the restored full original-root torus. A selected compact mean chart is not identified with it. The branch sum, original trace normalization and relative-face completion required to obtain this closed period must precede this operation.

## Exact cycle current

Let \(c(\sigma)\) be the number of cycles of a permutation \(\sigma\in S_k\), including fixed points, and put

$$
d(\sigma)=k-c(\sigma),\qquad
[l]_x=1+x+\cdots+x^{l-1}.
\tag{6}
$$

The complete row–row normal density satisfies

$$
\boxed{
\prod_{i<j}Q_x(v_i/v_j)
=x^{-\binom k2}h^k
\det\!\left[\frac1{1-xv_i/v_j}\right]_{i,j=1}^k.
}
\tag{7}
$$

This is the ordinary Cauchy double alternant with its exact Cartan factor. Expand its determinant by permutations, but keep every cycle together.

For a cycle \(C=(i_1,\ldots,i_l)\), define the normalized cycle kernel

$$
\mathcal P_{C,x}(V)
=(1-x^l)\prod_{a=1}^l
\frac1{1-xv_{i_a}/v_{i_{a+1}}},
\qquad i_{l+1}=i_1.
\tag{8}
$$

For a fixed point, (8) equals one. It is initially a distribution paired from \(|x|<1\), not a pointwise kernel at \(x=1\). Then

$$
\prod_{i<j}Q_x(v_i/v_j)
=x^{-\binom k2}
\sum_{\sigma\in S_k}
(-h)^{d(\sigma)}
\prod_{C\in\sigma}\frac{\mathcal P_{C,x}}{[|C|]_x}.
\tag{9}
$$

Equation (9), understood as a current on the entire root torus, contains the collision cancellation before any norm is taken.

Its Fourier action is explicit. For a monomial \(\prod_{i\in C}v_i^{a_i}\), the pairing with (8) vanishes unless \(\sum_{i\in C}a_i=0\). In that case put

$$
s_b=-\sum_{a=1}^b a_{i_a},\qquad
L_C(a)=\sum_{b=1}^l(s_b-\min_c s_c).
\tag{10}
$$

Then

$$
\boxed{
\left\langle\mathcal P_{C,x},
\prod_{i\in C}v_i^{a_i}\right\rangle
=x^{L_C(a)},\qquad
0\le L_C(a)\le\frac l2\sum_{i\in C}|a_i|.
}
\tag{11}
$$

Indeed, the geometric-series edge powers satisfy \(m_b-m_{b-1}=-a_{i_b}\). All solutions are \(m_b=M+s_b\), with \(M\ge-\min s_b\). Their sum is \(x^{L_C(a)}/(1-x^l)\), exactly canceled by the factor in (8).

At \(x=1\), (11) is the normalized diagonal current

$$
\mathcal P_{C,1}:\quad v_i=v_C\quad(i\in C).
\tag{12}
$$

A cycle of length \(l\) first contributes at order \(h^{l-1}\), with coefficient \((-1)^{l-1}/l\) times that diagonal. Summing the \((l-1)!\) oriented cycles on a fixed set gives

$$
\frac{(-1)^{l-1}(l-1)!}{l}\,h^{l-1}\delta_C
\tag{13}
$$

as its leading full-collapse term. Thus higher contact orders are organized by cycles, not by multiplying separately expanded two-point distributions.

## Include the row–core contact

Expand the finite product in (3) exactly:

$$
\prod_{i,j}B_x(v_i/y_j)
=\sum_{E\subset[k]\times[n]}(-h)^{|E|}
\prod_{(i,j)\in E}D_x(v_i/y_j).
\tag{14}
$$

Let \(J(E)\subset[n]\) be the set of core endpoints used by \(E\). Define the literal signed marginal

$$
G_J(V,Y_J;h)
=\int_{\mathbb T^{n-|J|}}
H(V,Y;h)\,d\mu(Y_{J^c}).
\tag{15}
$$

All physical core interactions, the original source, and any source-field expectation remain inside this marginal. It is not a source chosen at rank \(n-|J|\).

For \(\sigma,E\), let \(\mathcal L_{\sigma,E;x}\) pair a source with the product of normalized cycle kernels (8) and the selected \(D_x\) factors. Combining (9), (14), and (15) gives the exact completed-current formula

$$
\boxed{
J_{k,n}(h)
=x^{-\binom k2}
\sum_{\sigma,E}
\frac{(-h)^{d(\sigma)+|E|}}
{\prod_{C\in\sigma}[|C|]_x}
\mathcal L_{\sigma,E;x}[G_{J(E)}(h)].
}
\tag{16}
$$

There is no inverse signed partition function in (16).

The Fourier formula makes its analytic content transparent. Write a source monomial as \(V^\alpha Y_J^\beta\). A selected edge \((i,j)\) carries an integer \(m_{ij}\ge1\). It must satisfy

$$
\beta_j=\sum_{i:(i,j)\in E}m_{ij},
\qquad
a_i=\alpha_i+\sum_{j:(i,j)\in E}m_{ij},
\qquad
\sum_{i\in C}a_i=0\quad(C\in\sigma).
\tag{17}
$$

For every such assignment its contribution to \(\mathcal L\) is

$$
x^{\,\sum_{(i,j)\in E}(m_{ij}-1)+\sum_{C\in\sigma}L_C(a)}.
\tag{18}
$$

For a fixed source monomial there are only finitely many assignments: each core vertex is a sink, so its nonnegative incoming flow is fixed by \(\beta_j\). No additional geometric denominator comes from the row–core contacts. The only cycle denominators were already canceled in (8).

In particular, a coefficient of order \(h^r\) in (16) uses only

$$
d(\sigma)+|E|\le r,\qquad |J(E)|\le|E|\le r.
\tag{19}
$$

Thus its exact source interface exposes at most \(r\) additional core roots. This holds at every normal order, not just at the first jet.

## Analytic current norm

For a Banach-valued source on the exposed torus, use the analytic Wiener norm

$$
\|G\|_\rho
=\sum_{\alpha,\beta}
\|\widehat G_{\alpha,\beta}\|\,
e^{\rho(\|\alpha\|_1+\|\beta\|_1)},
\qquad \rho_*=\min(1,\rho).
\tag{20}
$$

The Banach norm can retain further signed parameters or the remaining Abel operation, provided its own analytic marginal-source bound is supplied. No such norm for an uncompleted Abel tail is inferred from (20).

For \(|h|\le c\rho_*/k\), equations (11), (17), and (18) give

$$
\boxed{
\|\mathcal L_{\sigma,E;1-h}[G]\|
\le(C/\rho_*)^{|E|}\|G\|_\rho.
}
\tag{21}
$$

Here \(\mathcal L_{\sigma,E;1-h}\) is holomorphic through \(h=0\). To prove the bound, use \(\sum m_{ij}=\sum_j\beta_j\) and

$$
\sum_C L_C(a)
\le \frac k2(\|\alpha\|_1+\|\beta\|_1).
\tag{22}
$$

A fixed fraction of the exponential weight in (20) absorbs (18). The remaining weighted sum over positive edge flows is bounded by

$$
\prod_{e\in E}\sum_{m_e\ge1}e^{-c\rho_*m_e}
\le(C/\rho_*)^{|E|}.
\tag{23}
$$

This proof uses Fourier summation of the whole current; it does not assign a lower bound to any \(1-xv_i/v_j\) or \(1-xv_i/y_j\).

For the analytic-current statement, the regular amplitude is holomorphic on a neighborhood of the closed root torus and \(h=0\). Thus every fixed normalized summand has an analytic continuation through the diagonal wall by (17)–(23). A quantitative common bound is needed only for the marginals that can enter the desired coefficient. Suppose the signed marginals with \(|J|\le r\) are holomorphic for \(|h|<r_h\), with

$$
\mathcal M_r
=\max_{|J|\le\min(r,n)}
\sup_{|h|\le r_h/2}\|G_J(h)\|_\rho<\infty.
\tag{24}
$$

Set

$$
a_*=\min\left(\frac{r_h}{2},
\frac{c\rho_*}{k(k+n)}\right).
\tag{25}
$$

Taking only the terms allowed by (19) does not change the order-\(r\) coefficient. On \(|h|=a_*\), their total operator norm is bounded by a universal constant times \(\mathcal M_r\). Indeed,

$$
|[l]_{1-h}|\ge l/2,\qquad
|1-h|^{-\binom k2}\le e^{Ck^2|h|},
\tag{26}
$$

and the permutation and edge sums obey

$$
\sum_{\sigma\in S_k}|h|^{d(\sigma)}
=\prod_{j=0}^{k-1}(1+j|h|)
\le e^{Ck^2|h|},
\tag{27}
$$

$$
\sum_E(C|h|/\rho_*)^{|E|}
=(1+C|h|/\rho_*)^{kn}
\le e^{Ckn|h|/\rho_*}.
\tag{28}
$$

Fixed-point denominators in (26) equal one; a nontrivial cycle has reciprocal bound \(2/l\le1\). All three exponentials are bounded at (25). Cauchy coefficient extraction therefore proves

$$
\boxed{
\|[h^r]J_{k,n}(h)\|
\le C a_*^{-r}\mathcal M_r.
}
\tag{29}
$$

For a supplied sup norm on the larger \(2\rho\) tube, Fourier coefficient extraction gives

$$
\mathcal M_r
\le(C/\rho_*)^{k+r}\,
\max_{|J|\le r}\sup_{|h|\le r_h/2}\|G_J(h)\|_{\sup,2\rho}.
\tag{30}
$$

Only the \(k\) already exposed row anchors and at most \(r\) new core roots appear in this conversion. No absolute norm of all \(n\) core coordinates is introduced.

For the scalar residue of \(k\) minimal rows, \(r\le k-1\). If the supplied normal and angular radii are bounded below by inverse powers of the physical rank, (29) costs \(O(k\log N)\) in the logarithm. That is a condition on the remaining analytic source, not on the coalescing diagonal divisors: those divisors are exactly on the limiting current and have already been summed.

## Physical residue and mark

The single logarithmic scalar measure is

$$
\frac{dt}{t}=-\frac{dh}{\ell(1-h)}.
$$

Consequently the complete diagonal normal contribution of these \(k\) minimal rows is

$$
\boxed{
-\frac1{k!\,n!\,\ell}
[h^{k-1}]\frac{J_{k,n}(h)}{1-h}.
}
\tag{31}
$$

Equations (16) and (29) retain every lower normal coefficient needed by (31). Independent multiplication of \(k\) simple row residues would not produce this expression.

When a cycle collapses \(l\) row anchors, the resulting anchor carries \(l\) original Fourier marks and \(l\) complete physical rows. A row–core contact keeps the mark of its exposed core root as well. Every original monomial in (4), the original \(N\)-normalization of the insertion, and the physical rank of the remaining source stay unchanged.

The cycle and edge kernels depend only on ratios and commute with common rotation. The closed period can therefore be paired with its original complete compact trace projection, followed by the single abelian division. A local real-Fourier chart must retain its original trace branches, coarea and endpoint faces when it is reassembled into this period. Formula (16) is not a license to replace that chart by a full torus or to discard its endpoint currents.

For \(k=2\), expansion of (16) reproduces

$$
J_1=\langle H_1+H_0\rangle
-\frac12\langle\delta_{v_1=v_2},H_0\rangle
-\sum_{i=1}^2\sum_{j=1}^n
\langle \mathcal C_+(v_i/y_j),H_0\rangle,
\tag{32}
$$

with the original one-sided Cauchy prescription. Thus the new operation extends, rather than omits, the contact term that pointwise differentiation misses.

## Remaining theta stratum

At a pure nome wall, (2) isolates the diagonal sheets exactly. The result proves their all-order completed current and their finite-border source interface. The remaining \(U_{ij}\) and \(S_{ij,\mathrm{reg}}\) contain non-diagonal theta divisors. When one of those meets the original-root torus, the marginal-source hypothesis (24) is no longer supplied by the present argument. The even-depth antipodal pinch is a known example; its extra negative power cannot be removed by applying (29) to a singular \(G_J\).

Similarly, the complete fixed-deficit scalar residue includes Young classes whose frozen-root pole order is smaller than \(k\). Their normal currents are not contained in the selected \(k\)-minimal-row expression (31). Relative mean-chart boundaries can also generate logarithmic terms, whereas the analytic current theorem here concerns the closed torus.

The concrete reduction is now finite: the isolated diagonal part needs only signed marginals exposing at most \(k-1\) additional core roots, with the explicit contact cost (29). The next missing operation is the completed non-diagonal theta stratum and its inherited boundary, or a proof that it supplies the same marginal norm. The coupled residual Abel operation cannot be replaced by a scalar multiplier in that step.

The companion [nome_cycle_contact.py](nome_cycle_contact.py) evaluates the exact cycle/flow formula on Laurent sources and retains [nome-cycle-contact.json](nome-cycle-contact.json). It checks the new current algebra, not the unproved non-diagonal marginal norm.
