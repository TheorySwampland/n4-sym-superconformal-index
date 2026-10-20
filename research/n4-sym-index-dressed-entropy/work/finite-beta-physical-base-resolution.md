# Resolution of a physical Bethe base cluster

Date: 2026-10-20. This note resolves the actual three-point common-zero cluster of the full physical Bethe multiplier, including its embeddings at higher rank. Every arc with finite nonzero Bethe values approaching an isolated cluster is covered by a weighted chart in which the full physical top form is holomorphic. The same cancellation holds for several disjoint clusters. Consequently, a complete proper trace supported in these resolved charts has no Laurent pole of either parity in the twist.

The properness condition is essential. A single chart does not establish a complete proper group of the original gauge current, and the physical source is not globally an elliptic top form. Applying the scalar trace statement also requires one holomorphic source form on the chosen proper lifted space, or a justified gluing and trivialization. Local transitions by analytic units alone do not supply that form. The result supplies a local mechanism that removes potential even poles; it does not prove the all-rank twist limit or determine contour incidence. The deductions below await independent review.

## Physical local datum

Use precisely the source of [the current-closure note](finite-beta-bethe-current-closure.md):

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)},
\qquad
\mathcal W=\prod_{i<j}W(z_i/z_j),
$$
$$
\Omega=\mathcal W\bigwedge_{i=1}^{N-1}d\log z_i,
\qquad
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j),
\qquad z_N=1,
\tag{1}
$$

where all gamma nomes are the physical \(p\), \(tv^2=p^2\), and

$$
a=\frac pv,\qquad t=a^2.
\tag{2}
$$

The normalized factor \((2\pi i)^{-(N-1)}\) can be restored throughout and does not affect regularity. The precise balanced benchmark is

$$
p=e^{-\beta-i\pi/5},\qquad
a=e^{-4\pi i/5-\delta/2},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta=\frac{\beta}{N^2}.
\tag{3}
$$

The local identities already used in the current-closure note are

$$
\mathcal R(ae^\xi)=c_a\xi^2\,r_a(\xi),
\qquad
\mathcal R(te^\xi)=\frac{c_t}{\xi}\,r_t(\xi),
\tag{4}
$$
$$
W(ae^\xi)=w_a(\xi),
\qquad
W(te^\xi)=\frac{K_t}{\xi}\,w_t(\xi),
\tag{5}
$$

where \(c_a,c_t,K_t\ne0\), the functions \(r_a,r_t,w_t\) are analytic units with value one at zero, and \(w_a(0)\ne0\). Put \(c=c_ac_t\). Inversion gives the corresponding expansions at \(a^{-1}\) and \(t^{-1}\). These are expansions of the actual elliptic-gamma source, not of a truncation or a rational substitute.

An isolated three-point cluster means that three eigenvalues have the local form

$$
z_0=b,\qquad z_1=ab e^w,\qquad z_2=a^2b e^u,
\tag{6}
$$

and every pair involving a remaining eigenvalue has a finite nonzero \(W\)-factor and a finite nonzero \(\mathcal R\)-factor in the chosen neighborhood. In particular, this excludes another physical divisor or a vector collision meeting the cluster. The cluster center \(b\) and the remaining quotient coordinates are collectively denoted by \(\zeta\). If one cluster vertex is the fixed vertex, omit the redundant center coordinate.

Let \(E_j(\zeta,u,w)\) be the product of the external \(\mathcal R\)-factors in \(A_j\), for \(j=0,1,2\). Each \(E_j\) is an analytic unit. Equations (4) and inversion give exact local factorizations

$$
\begin{aligned}
A_0&=E_0\,\frac{u}{c\,w^2}\,U_0(u,w),\\
A_1&=E_1\,\frac{w^2}{(u-w)^2}\,U_1(u,w),\\
A_2&=E_2\,c\,\frac{(u-w)^2}{u}\,U_2(u,w),
\end{aligned}
\tag{7}
$$

where the \(U_j\) are analytic units with \(U_j(0,0)=1\). They satisfy \(U_0U_1U_2=1\). The three internal pairs cancel from \(A_0A_1A_2\), so

$$
A_0A_1A_2=E_0E_1E_2
\tag{8}
$$

exactly.

The scalar pair between \(z_0\) and \(z_2\) is the only pole of the physical source in this neighborhood. Therefore, after a fixed choice of orientation,

$$
\boxed{
\Omega=\frac{H(\zeta,u,w)}{u}\,
d\zeta\wedge dw\wedge du,
\qquad H(\zeta,0,0)\ne0.
}
\tag{9}
$$

Here \(d\zeta\) is the wedge of the remaining logarithmic coordinate differentials. All external physical factors, the two regular \(a\)-pairs, and the nonzero scalar coefficient have been retained in \(H\).

## The chart forced by finite Bethe value

Consider an analytic or Puiseux arc of ordinary configurations approaching (6), such that every independent \(A_i\) has a finite nonzero limit. The omitted multiplier has the same property because \(\prod_iA_i=1\). Let \(\operatorname{ord}\) denote order along the arc. Equation (7) forces

$$
\operatorname{ord}u=2\operatorname{ord}w,
\qquad
\operatorname{ord}(u-w)=\operatorname{ord}w.
\tag{10}
$$

In particular, \(u/w^2\) has a finite nonzero limit. The relevant birational chart is thus

$$
\boxed{u=w^2q,\qquad q\in\mathbb C^*.}
\tag{11}
$$

This is the smooth chart of the weighted blowup with weights \((2,1)\) on \((u,w)\). It can also be described directly as the closure of the graph of \(u/w^2\), restricted to finite nonzero values of that ratio. No assertion about the unused charts is needed to cover the arcs in (10).

In (11), the multipliers become

$$
\begin{aligned}
\widetilde A_0&=E_0\,\frac q c\,U_0(w^2q,w),\\
\widetilde A_1&=E_1\,(1-wq)^{-2}\,U_1(w^2q,w),\\
\widetilde A_2&=E_2\,\frac c q\,(1-wq)^2\,U_2(w^2q,w).
\end{aligned}
\tag{12}
$$

The external factors are evaluated at \((\zeta,w^2q,w)\). The remaining multipliers also extend as analytic units by the isolated-cluster hypothesis. Thus the entire Bethe map extends holomorphically into \((\mathbb C^*)^{N-1}\) in this chart. On the exceptional set \(w=0\),

$$
\boxed{
\widetilde A_0=E_0(\zeta,0,0)\frac q c,\qquad
\widetilde A_1=E_1(\zeta,0,0),\qquad
\widetilde A_2=E_2(\zeta,0,0)\frac c q.
}
\tag{13}
$$

The physical form transforms just as explicitly. Since

$$
dw\wedge du=w^2\,dw\wedge dq,
$$

equation (9) becomes

$$
\boxed{
\widetilde\Omega=
\frac{H(\zeta,w^2q,w)}q\,
d\zeta\wedge dw\wedge dq.
}
\tag{14}
$$

It is holomorphic and nonzero at every point of this exceptional chart with \(q\ne0,\infty\). The cancellation is exact: the scalar pole contributes \(w^{-2}\), and the coordinate Jacobian contributes \(w^2\). It is independent of the spectator equations and does not assume that the exceptional value in (13) equals the physical target.

Equations (10)--(14) establish the local result:

> Every finite nonzero Bethe-value arc approaching an isolated actual three-point cluster is covered by a chart in which both the Bethe map and the full physical top form are holomorphic.

At rank four or five, this applies whenever the remaining one or two eigenvalues satisfy the external-unit condition. It does not assert the existence of an ordinary root at every such limiting cluster.

## Period representative and annular reflection

The holomorphy in (14) is preserved when another period representative of the same cluster is used. For integer shifts \(z_i\mapsto p^{n_i}z_i\), the exact source transport is

$$
\Omega\longmapsto
\left(\prod_{i=1}^{N-1}A_i^{n_i}\right)\Omega,
\tag{15}
$$

because all the multipliers are invariant under every period shift. On a chart where the \(A_i\) extend as units, the factor in (15) is an analytic unit. Thus this operation cannot create a polar divisor of the resolved physical form.

The annular reflection of [the continuous-branch grouping note](finite-beta-continuous-branch-grouping.md),

$$
J(z_1,\ldots,z_d)=(p/z_1,\ldots,p/z_d),
$$

satisfies

$$
J^*\Omega=(-1)^d\left(\prod_{i=1}^dA_i\right)^{-1}\Omega.
\tag{16}
$$

The same conclusion holds on the finite-value chart: the reflected form differs by an analytic unit and a fixed orientation sign. Relabeling eigenvalues similarly preserves holomorphy. These statements prove local regularity, not global scalar descent. In particular, analytic-unit transition factors can still encode nontrivial monodromy, so they do not by themselves glue the source to one scalar holomorphic top form on a compact resolved elliptic group.

## Disjoint cluster

Suppose there are \(r\) disjoint three-point clusters of type (6), with coordinates \((u_\ell,w_\ell)\), and every pair between distinct clusters or with the remaining eigenvalues is an analytic unit for both \(W\) and \(\mathcal R\). Locally,

$$
\Omega=
\frac{H}{u_1\cdots u_r}\,
d\zeta\wedge
\bigwedge_{\ell=1}^r(dw_\ell\wedge du_\ell),
\qquad H\ne0.
\tag{17}
$$

Finite nonzero Bethe values force \(u_\ell=w_\ell^2q_\ell\) with \(q_\ell\in\mathbb C^*\) for every cluster. Consequently,

$$
\boxed{
\widetilde\Omega=
\frac{\widetilde H}{q_1\cdots q_r}\,
d\zeta\wedge
\bigwedge_{\ell=1}^r(dw_\ell\wedge dq_\ell).
}
\tag{18}
$$

All multipliers again extend as units. Thus taking products of separated rank-three base clusters does not by itself produce an exceptional polar top form at finite Bethe values. This remains true when two or more flat directions could produce even negative powers in an ungrouped twist expansion. Intersections between clusters, repeated vertices, and spectator physical divisors violate the hypothesis and require another analysis.

## What a complete proper trace implies

The following local trace fact states the precise consequence of (14) and (18).

Let \(f:X\to U\) be a proper holomorphic map from a smooth complex \(d\)-fold to a smooth \(d\)-dimensional target neighborhood, with every relevant component dominant and generically finite. Let \(\omega\) be one scalar holomorphic top form on the whole preimage group under consideration. This is a global hypothesis on that group, stronger than local representatives related by analytic units. Over regular target values, write

$$
\operatorname{Tr}_f\omega
=T(y)\,dy_1\wedge\cdots\wedge dy_d
=\sum_{x\in f^{-1}(y)}(f|_x^{-1})^*\omega.
\tag{19}
$$

Then \(T\) is holomorphic across the critical value set.

A local proof suffices here. A positive-dimensional fiber can occur only over a subset of codimension at least two: otherwise its preimage would have dimension at least \(d\) and contain a component whose image is a proper hypersurface, contrary to dominance. Properness therefore makes the map finite away from a subset of codimension at least two. At a generic point of a branch divisor, local coordinates reduce each ramified sheet to

$$
y_1=s^e,\qquad y_j=x_j\quad(j>1).
$$

If \(\omega=h(s,x')\,ds\wedge dx'\), the trace coefficient is the sum of \(h(s,x')/(e s^{e-1})\) over the \(e\) roots. Expanding \(h=\sum_{k\ge0}h_k(x')s^k\), the root sum keeps only \(k-e+1\) divisible by \(e\). Its smallest surviving value is zero, so it has no negative power of \(y_1\). The trace therefore extends across every codimension-one branch divisor. Holomorphic extension across the remaining codimension-two set follows from Hartogs' theorem. The same argument applies to a finite integer combination of complete proper components.

Apply this fact to the resolved Bethe map

$$
f_i=\log\widetilde A_i,\qquad
y_i=-\log\kappa_i,
\tag{20}
$$

using local logarithms around a finite nonzero target. At an ordinary twisted root, the residue of

$$
\frac{\widetilde\Omega}
{\prod_{i=1}^d(1-\kappa_i\widetilde A_i)}
\tag{21}
$$

is \((-1)^d\) times the corresponding inverse-Jacobian summand in (19), up to the fixed differential normalization. Hence:

$$
\boxed{
\begin{gathered}
\text{A complete proper group contained in the holomorphic}\\
\text{resolved region has a holomorphic grouped twist trace.}
\end{gathered}
}
\tag{22}
$$

This removes all Laurent poles, including even ones, for such a group. No inversion parity argument is needed. The conditions in (22) are stronger than having one resolved chart, a finite set of selected roots, or equal multiplicity within a single inversion pair. In particular, the chart calculation does not prove that a group stays compact when the twist approaches its physical value. If the group is formed on an elliptic quotient, one must additionally construct a legitimate scalar source by gluing or trivializing the quasiperiodic physical form. Alternatively, one may work on a proper lifted space on which the physical form is already a single-valued holomorphic top form. Neither construction is established here. The chart calculation also does not assign the weights inherited from the original gauge contour.

## Ordinary blowup can retain a polar form

The finite-value restriction cannot be dropped. It is useful to see this directly in the actual rank-four and rank-five kernel.

Consider first the distinct chain

$$
z_k=a^k e^{x_k},\qquad 0\le k\le N-1,\qquad x_0=0,
\tag{23}
$$

for \(N=4\) or \(5\). At (3), the only singular internal multiplier classes among these pair differences are \(\pm a,\pm a^2\). The remaining classes are regular and nonzero. All moving points lie in the physical one-period annulus.

There is no arc of ordinary roots with finite nonzero multipliers approaching this whole chain. To prove it, write \(\nu_{ij}=\operatorname{ord}(x_i-x_j)>0\). Balance of the multiplier at vertex zero requires

$$
\nu_{02}=2\nu_{01}.
\tag{24}
$$

The ultrametric rule for orders then gives \(\nu_{12}=\nu_{01}\): the differences \(x_2-x_0\) and \(x_1-x_0\) have unequal orders. Balance at vertex one would require

$$
2\nu_{01}-2\nu_{12}+\nu_{13}=0,
\tag{25}
$$

so \(\nu_{13}=0\), a contradiction. Additional regular pairs do not enter these valuations. The argument applies more generally to any distinct chain for which no further difference meets a multiplier divisor.

For the original representatives (23), the physical source has precisely the \(N-2\) simple scalar poles at distance two along the chain. Blowing up the chain point in \(d=N-1\) quotient dimensions gives exceptional order

$$
(d-1)-(N-2)=0.
\tag{26}
$$

Now use the reflected annulus representatives

$$
z_k=\frac p{a^k}e^{x_k},\qquad 1\le k\le N-1,\qquad z_0=1.
\tag{27}
$$

There is a doubled physical \(v\)-pole at \(k=1\), together with \(N-3\) scalar poles between moving vertices whose labels differ by two. All other physical pair factors are finite and nonzero. Thus

$$
\Omega=
\frac{U(\mathbf x)}
{x_1^2\prod_{k=1}^{N-3}(x_k-x_{k+2})}
\bigwedge_{k=1}^{N-1}dx_k,
\qquad U(0)\ne0.
\tag{28}
$$

In the ordinary blowup chart \(x_1=r\), \(x_k=r y_k\) for \(k>1\), put \(y_1=1\). Then

$$
\Omega=
\frac{U(r,r\mathbf y)}r\,
dr\wedge
\frac{dy_2\wedge\cdots\wedge dy_{N-1}}
{\prod_{k=1}^{N-3}(y_k-y_{k+2})}.
\tag{29}
$$

The exceptional Poincaré residue is the nonzero meromorphic form

$$
\boxed{
U(0)\,
\frac{dy_2\wedge\cdots\wedge dy_{N-1}}
{\prod_{k=1}^{N-3}(y_k-y_{k+2})}.
}
\tag{30}
$$

This is a polar divisor of the actual pulled-back physical form. It does not imply a nonzero integrated residue, an even twist pole, or an obstruction to (22). By (24)--(25), this whole-chain point is not accessible by ordinary finite-value Bethe arcs, and reflection preserves that inaccessibility. The ordinary blowup does not impose the finite-value constraints that produced the regular chart (11).

## Scope

The new local mechanism is the cancellation in (14), together with its disjoint-cluster version (18). It uses the full physical source, resolves the actual multiplier map near the relevant finite-value exceptional set, and is invariant under the period representatives needed for the physical annulus. If such charts cover a complete proper group carrying one scalar holomorphic source form, (22) eliminates even as well as odd twist poles.

The next unresolved case is a finite-value exceptional component where clusters overlap, eigenvalues collide, or an external physical divisor meets a cluster. One must determine the resolved physical top form there and then prove that the resulting group is proper with its actual contour incidence. The raw polar form in (30) shows why a global claim that every resolution makes \(\Omega\) holomorphic would be too strong; the correct issue is holomorphy on the complete resolved region lying over the finite physical Bethe target.
