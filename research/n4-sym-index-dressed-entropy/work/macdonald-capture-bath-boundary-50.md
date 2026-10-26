# Capture bath boundary and winding cost

Date: 2026-10-27. Batch 50, starting from `798924b`. The complete bath of a capture forest has an exact theta-boundary description. Integer nome windings disappear from that bath by ellipticity, while remaining in the insertion. At the normal wall, signed height profiles cancel all antipodal pairs. A consecutive second-color chain also has a closed internal residue factor with only one possible normal pole.

These identities retain the full source and complement the [complete inherited-current hierarchy](macdonald-component-annular-hierarchy-50.md). They do not assign the remaining neutral fused period norm one. Its joint coefficient norm, including confluent jets, remains the analytic gap.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The starting current is the [actual annular exchange](macdonald-q-annular-current-49.md). No numerical calculation or old check is rerun.

## Forest coordinate

At \(u=p^2\), let \(\tau=pt\) and

\[
w(v)=\frac{\theta(v;q)\theta(v^{-1};q)\theta(pv;q)\theta(p/v;q)}
{\theta(tv;q)\theta(t/v;q)\theta(\tau v;q)\theta(\tau/v;q)}.
\tag{1}
\]

The complete gauge weight is \(W_N=\prod_{i<j}w(Z_i/Z_j)\), with \(w(qv)=w(v)=w(v^{-1})\). A simple capture forest partitions the original labels into components \(C\), with

\[
Z_i=\lambda_i x_C,\qquad
\lambda_i=p^{b_i}t^{a_i}q^{c_i},\qquad a_i,b_i,c_i\in\mathbb Z.
\tag{2}
\]

The centers and cycles are inherited. Rerooting can reverse edges, and fundamental-strip representatives can carry integer nome translates. Neither is discarded in (2). Along a tree, the non-nome path exponents obey \(|a_i|,|b_i|\le N-1\) after its root exponents are set to zero.

Between two components,

\[
\boxed{
\mathscr B_{CD}(v)
=\prod_{i\in C,j\in D}w(\lambda_i\lambda_j^{-1}v)
=\prod_{i\in C,j\in D}w(p^{b_i-b_j}t^{a_i-a_j}v),
\quad v=x_C/x_D.
}
\tag{3}
\]

Only the bath loses \(c_i\). The carrier still retains it. A simple residue form is its internal cluster coefficient times the evaluated carrier and the product of (3) over all component pairs. In a confluent flag, derivatives act on this full expression; they are retained in the completed current.

## Discrete theta boundary

Let \(m_C(a,b)\) count the labels at heights \((a,b)\), ignoring nome winding. Put

\[
m_{CD}(a,b)=\sum_{a',b'}m_C(a+a',b+b')m_D(a',b'),
\qquad m^\vee(a,b)=m(-a,-b),
\]

and

\[
e_m(a,b)=m(a,b)+m(a,b-1)-m(a-1,b)-m(a-1,b-1).
\tag{4}
\]

Then the whole paired bath is

\[
\boxed{
\mathscr B_{CD}(v)
=\prod_{a,b}\theta(p^bt^av;q)^{e_{m_{CD}}(a,b)}
\prod_{a,b}\theta(p^bt^a/v;q)^{e_{m_{CD}^\vee}(a,b)}.
}
\tag{5}
\]

Indeed, the directed factor \(d(v)=\theta(v)\theta(pv)/[\theta(tv)\theta(ptv)]\) has \(w(v)=d(v)d(v^{-1})\); collecting theta exponents in \(\prod d(p^bt^av)^{m(a,b)}\) gives (4). This is an identity of meromorphic forms before absolute values, source truncation, or normal differentiation.

The exponent (4) is a first difference in the \(t\)-direction of \(m(a,b)+m(a,b-1)\). A rectangular occupancy \(0\le a<A\), \(0\le b<B\) therefore has \(\|e_m\|_1=4B\), independent of \(A\). If a nonnegative occupancy is a sum of \(R\) vertical intervals with multiplicity, \(\|e_m\|_1\le4R\). Convolution also gives

\[
\|e_{m_{CD}}\|_1
\le\min\{|D|\,\|e_{m_C}\|_1,
|C|\,\|e_{m_D^\vee}\|_1\}.
\tag{6}
\]

These count surviving theta factors; they do not bound the continued coefficient norm of their quotient. Its denominators and contact derivatives remain present.

## Exact wall profile

At \(\tau=-1\), \(t=-p^{-1}\), with the entire source \(q=-z\) retained, theta doubling and inversion give

\[
\boxed{w(v)w(-v)=p^4.}
\tag{7}
\]

The doubled zero-color factors cancel, and the remaining quotient is
\(\theta(p^2v^2;q^2)\theta(p^2/v^2;q^2)/
[\theta(p^{-2}v^2;q^2)\theta(p^{-2}/v^2;q^2)]=p^4\).

Define

\[
\delta_C(d)=\sum_{b-a=d}(-1)^a m_C(a,b),\qquad
Q_C=\sum_d\delta_C(d),\qquad k_C=|C|,
\]

and \(\delta_{CD}(d)=\sum_h\delta_C(d+h)\delta_D(h)\). Counting odd-parity pairs in (3) yields

\[
\boxed{
\left.\mathscr B_{CD}(v)\right|_{h=0}
=p^{2(k_Ck_D-Q_CQ_D)}
\prod_d w(p^dv)^{\delta_{CD}(d)}.
}
\tag{8}
\]

If \(\delta_C=0\) at every height, its entire interaction with any other component is the constant \(p^{2k_Ck_D}\). Arbitrary clusters leave the signed profile (8). Negative multiplicities mean inverse weights and carry no inferred positive-measure interpretation. Full normal dependence remains (5); a wall cancellation is not a normal-disk bound.

## Consecutive second-color chain

Consider the labeled chain \(Z_j=\tau^jX\), \(0\le j<k\), formed by successive ordinary second-color residues at generic parameters. Its internal coefficient is

\[
C_k=\kappa_\tau^{k-1}\prod_{d=2}^{k-1}w(\tau^d)^{k-d},
\qquad C_1=1,
\quad \kappa_\tau=\operatorname{Res}_{v=\tau}w(v)\frac{dv}{v}.
\tag{9}
\]

The logarithmic Jacobian is one. The external bath and insertion remain unevaluated. With \(\theta(x)=\theta(x;q)\), inversion gives

\[
w(\tau^d)=t^{-2}
\frac{\theta(\tau^d)^2}{\theta(\tau^{d-1})\theta(\tau^{d+1})}
\frac{\theta(p\tau^d)}{\theta(p\tau^{d-1})}
\frac{\theta(\tau^d/p)}{\theta(\tau^{d+1}/p)}.
\tag{10}
\]

The weighted product telescopes. Restoring \(c=Q^2\theta(p)/[\theta(t)\theta(\tau)]\), \(Q=(q;q)_\infty\), gives

\[
\boxed{
c^kC_k=(-1)^{k-1}Q^2t^{-k(k-1)}
\frac{\theta(p)\prod_{d=1}^{k-1}\theta(p\tau^d)}
{\theta(\tau^k)\prod_{d=1}^{k}\theta(\tau^d/p)}.
}
\tag{11}
\]

Each adjacent pole contributes \(-Q^{-2}\). At \(k=1\), (11) is precisely \(c\); Weyl and label-count factors are separate. For \(\tau=-s\), \(h=1-s^2\), and generic \(p,z\), the only possible normal pole in (11) is \(\theta(\tau^k;q)^{-1}\). It is simple for even \(k\) and absent for odd \(k\). This is an actual internal-chain normal-order statement for growing \(k\), not a bound on its external bath or complete captured period.

## Finite carrier and winding

For a monomial,

\[
Z^{\mathbf k}
=p^{\sum b_i k_i}t^{\sum a_i k_i}q^{\sum c_i k_i}
\prod_C x_C^{\sum_{i\in C}k_i}.
\tag{12}
\]

This integer exponent map cannot increase a finite unweighted joint Laurent coefficient norm. When all component charges vanish, only the parameter monomial remains; the terminal object in the hierarchy is a scalar fused partition-current or jet period.

Let \(K_1=\max_{\mathbf k}\sum_i|k_i|\) over the carrier and \(H=\max_i|a_i+c_i|\). In full physical coordinates \(t=-p^{-1}s\), \(q=-sz\), its normal factor is \(s^{\sum_i(a_i+c_i)k_i}\). On \(\rho_h=c_0/N^2\), \(\Sigma=(1-\rho_h)^{-1/2}\), its cost is bounded by

\[
\boxed{\Sigma^{K_1H}.}
\tag{13}
\]

The source band shifts by at most \(K_1\max_i|c_i|\), and the nome band by at most \(K_1\max_i|b_i-a_i|\). These bands must be retained. For a simple defining-chamber forest using only the four initial representatives \(t,pt,q/t,q/(pt)\), path exponents are \(O(N)\), so \(K_1=O(N^2)\) costs \(e^{O(N)}\) normally and can create \(O(N^3)\) bandwidth. Other histories use their actual winding in (13); it is not silently reset. Confluent differential operators remain in the neutral jet current and are not bounded by a monomial-map estimate.

## Wall-first obstruction

A long backward chain has \(Z_j=z^jX\), \(0\le j\le d\), where \(z=q/(pt)\). These are honest successive simple poles at generic parameters, with no nonadjacent resonance. A defining-chamber open set with \(|z|^d>|q|\) places the entire finite chain in the relevant annuli, and its internal residue is generically nonzero.

The unit-coefficient carrier \((Z_d/Z_0)^K\) becomes \(z^{dK}\), with coefficient norm one and no normal factor. After imposing the even exterior source wall \(z=-p^\ell s^{-(\ell+1)}\), it becomes
\((-1)^{dK}p^{\ell dK}(1-h)^{-(\ell+1)dK/2}\).
Its exact normal Wiener norm is

\[
\boxed{(1-\rho_h)^{-(\ell+1)dK/2}.}
\tag{14}
\]

For \(d\sim\delta N\), \(\ell\sim\lambda N\), \(K\sim\kappa N^2\), its logarithm is
\(c_0\delta\lambda\kappa N^2/2+o(N^2)\).
The example also occurs inside the symmetric carrier \(p_Kp_{-K}/N^2\), with only a polynomially smaller extreme coefficient.

This is not a lower bound on the filtered physical current in the quadratic output window. The intermediate source degree is \(O(N^3)\), and the wall-substituted nome degree is \(O(N^4)\). The fused bath may move those degrees back into the window or cancel them. The example rules out a generally cheap bound on the separately treated, unprojected wall-substituted carrier. It shows why the full source, shifted bands, and bath must be estimated jointly.

## Remaining neutral estimate

The companion hierarchy sums actual inherited currents, merges components, and terminates in neutral fused periods. Equations (5), (8), and (11) give exact kernels and cancellations for those periods; (13) retains the finite carrier cost. Its scalar inverse factors and history count have subquadratic bookkeeping cost in a retained polynomial window.

The unresolved quantity is the joint norm of the resulting neutral bath and jet periods, including contour incidence and parameter-cycle poles. The wall profile does not supply that norm, and (14) prevents bounding arbitrary intermediate wall-shifted carriers separately. No full positive-depth source bound, lower-rank identity, or independent per-current norm promotion is claimed.
