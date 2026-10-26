# Exact polar assembly at fixed deficit

Date: 2026-10-27. Batch 50, continuing the clean batch-49 state. At terminating depth one, every fixed polar deficit admits an exact finite assembly of decorated continued currents on at most \(2d\) variables, where \(d\) is the deficit. The number of current types depends on \(d\), not on the original rank. All normal contacts, the complete source, the physical nome translations, and the unitary or special-unitary normalization are retained.

The assembly also includes the scalar baseline. Terms with no remaining core variables contribute \(f(0)\) and are kept explicitly. For \(SU(N)\), their complete abelian inverse remains inside the normal extraction; no physical \(SU(0)\) current is introduced.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. Inputs are the completed [cycle split](macdonald-zero-depth-carrier-bound-46.md), the full-source [paired dressing identity](macdonald-paired-color-defect-47.md), and the [second-deficit contact assembly](macdonald-second-deficit-polar-reduction-49.md). The quantitative consequence uses the companion [active-carrier bound](macdonald-fixed-deficit-active-carrier-bound-50.md). No numerical computation, old calculation, scan, or independent review is used.

## Current and deficit

Fix

\[
N=2m,\qquad 0\le d<m,\qquad j=m-d,
\qquad t=-p^{-1}s,\qquad u=p^2,
\qquad h=1-s^2,\qquad v=1-h,\qquad q=-sz.
\tag{1}
\]

The integer \(d\) is fixed as \(N\) varies. Let \(f\) be any finite polynomial and write

\[
\mathcal L^\star_{N,m-d}(f;p,z)
=[h^{-(m-d)}]\mathcal I_N^\star[f(X_N)],
\qquad X_N=p_1(Z)p_{-1}(Z),
\qquad \star=U,SU.
\tag{2}
\]

The source \(z\) is complete and is initially interpreted coefficientwise. Every constant term and normal coefficient below uses the defining-chamber continuation.

Use the face Cauchy representation

\[
\mathcal I_N^U[F]
=\frac{(-s)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\mathrm{phys}}
\left[
F\,\mathcal W_N(h,p,z;Z)
\prod_i(1+sZ_i/Z_{\sigma(i)})^{-1}
\right].
\tag{3}
\]

The insertion \(\mathcal W_N\) is the full depth-one relative factor times the complete Schur relative source. Let \(\mathcal A(h,p,z)\) be the full abelian current, so that

\[
\mathcal I_N^{SU}=\mathcal A^{-1}\mathcal I_N^U.
\tag{4}
\]

The scalar \(\mathcal A^{-1}\) will always remain inside the required finite normal jet.

## Singular cycle type

For an even cycle of length \(2\ell\), use the complete operator identity

\[
\mathcal P_{2\ell}(h)
=\frac{\mathcal D_{2\ell}}{1-v^\ell}
+\mathcal H_{2\ell}(h).
\tag{5}
\]

The operator \(\mathcal D_{2\ell}\) evaluates the cycle on
\((y,-y,\ldots,y,-y)\), with \(\ell\) copies of each sign, and takes the center constant term. Odd cycles and the remainders \(\mathcal H_{2\ell}\) are regular in their cycle parameters after completion.

This regularity concerns the rational colored insertion, not only finite Fourier polynomials. Give the even zero-color cycles independent parameters before taking residues. The directed-flow denominator has one resonant factor for each such cycle. Every simple cycle using a positive-color edge is nonresonant at the wall. The alternating evaluation removes exactly the zero-color residue. The remaining expression is jointly regular before those parameters are set equal to the physical \(s\). At fixed source degree the extra numerator is finite Laurent, so the same continuation argument applies. This includes connected colored contacts.

Suppose the selected singular cycles have counts \(c_\ell\), where \(c_\ell\) counts cycles of length \(2\ell\). Set

\[
a=\sum_{\ell\ge1}c_\ell,\qquad
q_c=\sum_{\ell\ge1}(\ell-1)c_\ell,\qquad
n=N-2\sum_{\ell\ge1}\ell c_\ell.
\tag{6}
\]

Here \(a\) is their pole order before normal extraction, \(q_c\) is their excess length over transpositions, and \(n\) is the remaining regular core rank. To contribute to (2), put

\[
R=a-(m-d)\ge0.
\]

Then

\[
\boxed{
n=2(d-R-q_c),\qquad R+q_c\le d.
}
\tag{7}
\]

Consequently, every selected cycle has \(\ell\le d+1\). The type is specified by

\[
\bigl(R,c_2,\ldots,c_{d+1}\bigr),
\qquad
q_c=\sum_{\ell=2}^{d+1}(\ell-1)c_\ell,
\]

\[
R+q_c\le d,\qquad
c_1=m-d+R-\sum_{\ell=2}^{d+1}c_\ell\ge0.
\tag{8}
\]

Let \(\mathcal T_d(N)\) denote this finite type set. Its cardinality is bounded in terms of \(d\) alone. The only count that can grow with \(N\) is \(c_1\).

If \(f(0)=0\), every \(n=0\) type vanishes identically, including all its normal derivatives. The effective condition is then \(R+q_c\le d-1\), recovering the first two deficit calculations.

## Weighted pair center

For a type \(\mathbf c\), introduce one center \(y_\alpha\) for each selected singular cycle. Give it the weight \(\ell_\alpha\) equal to that cycle's half-length. Thus the selected alphabet has \(\ell_\alpha\) copies each of \(y_\alpha\) and \(-y_\alpha\).

Write

\[
B=\sum_\alpha\ell_\alpha=\frac{N-n}{2},
\qquad S_2(\mathbf c)=\sum_\alpha\ell_\alpha^2
=\sum_{\ell=1}^{d+1}\ell^2c_\ell.
\tag{9}
\]

Define the normalized collapsed dressing

\[
\mathcal E_{\mathbf c,n}(h;Y,W)
=p^{-(N^2-n^2)}
\frac{\mathcal W_N(h;\text{weighted paired alphabet},W)}
{\mathcal W_n(h;W)}.
\tag{10}
\]

For the unitary empty-core convention, \(\mathcal W_0=1\). The full-source paired identity gives

\[
\mathcal E_{\mathbf c,n}(0;Y,W)=1.
\tag{11}
\]

The same ratio is obtained from the special-unitary weights because their common abelian factor cancels. This does not remove that factor from the residual current.

For an explicit expression, put

\[
\Theta_\alpha(h)
=\frac{\vartheta(p^{-2}\alpha;vz^2)}
{\vartheta(vp^{-2}\alpha;vz^2)},
\qquad
b_\nu(h,z)
=\frac{z^\nu(1-(-s)^\nu)^2}
{\nu(1-(-sz)^\nu)}.
\tag{12}
\]

Each \(\Theta_\alpha(0)=1\). The color denominators retain the original orientation \(vp^{-2}\alpha\). For even \(\nu\), \(b_\nu=O(h^2)\).

The scalar loop factor is

\[
\boxed{
\Lambda_{\mathbf c}(h;p,z)
=\Theta_1(h)^{2S_2(\mathbf c)}
\exp\!\left[
4S_2(\mathbf c)
\sum_{\nu\ \mathrm{even}}b_\nu(h,z)
\right].
}
\tag{13}
\]

For any subset \(S\) of the selected centers, define the nonloop factor

\[
\begin{aligned}
\mathcal E_{\mathrm{nl}}(S)
={}&
\prod_{\alpha\in S}\prod_{i=1}^{n}
\prod_{\epsilon=\pm1}
\Theta_{(y_\alpha/W_i)^{2\epsilon}}^{\ell_\alpha}\\
&\times
\prod_{\substack{\alpha<\beta\\\alpha,\beta\in S}}
\prod_{\epsilon=\pm1}
\Theta_{(y_\alpha/y_\beta)^{2\epsilon}}^{2\ell_\alpha\ell_\beta}\\
&\times\exp\!\left[
\sum_{\nu\ \mathrm{even}}b_\nu
\left\{
2\sum_{\alpha\in S}\ell_\alpha
\bigl(y_\alpha^\nu p_{-\nu}(W)
+y_\alpha^{-\nu}p_\nu(W)\bigr)
+4\sum_{\substack{\alpha,\beta\in S\\\alpha\ne\beta}}
\ell_\alpha\ell_\beta(y_\alpha/y_\beta)^\nu
\right\}
\right].
\end{aligned}
\tag{14}
\]

Empty products have value one. With \(S_{\mathrm{all}}\) the full selected-center set, the exact identity is

\[
\boxed{
\mathcal E_{\mathbf c,n}
=\Lambda_{\mathbf c}\,
\mathcal E_{\mathrm{nl}}(S_{\mathrm{all}}).
}
\tag{15}
\]

The color loop multiplicity in (13) is \(2\sum_\alpha\ell_\alpha^2\), including the repeated pairs inside a longer alternating cycle. The Schur scalar loop multiplicity is \(4\sum_\alpha\ell_\alpha^2\). The other terms in (14) retain every center-core and distinct-center interaction. Thus (15) does not impose independence of the selected pairs.

## Exact active-center assembly

Define the support-exact nonloop factor by the finite Möbius sum

\[
\boxed{
\mathcal E_{\mathrm{act}}(S)
=\sum_{T\subseteq S}(-1)^{|S|-|T|}
\mathcal E_{\mathrm{nl}}(T).
}
\tag{16}
\]

Here \(\mathcal E_{\mathrm{nl}}(T)\) means that the interactions involving a center outside \(T\) are omitted, not that those centers are assigned a new contour value. The subset identity gives

\[
\mathcal E_{\mathrm{nl}}(S_{\mathrm{all}})
=\sum_{S\subseteq S_{\mathrm{all}}}
\mathcal E_{\mathrm{act}}(S).
\tag{17}
\]

Every nonconstant color factor starts at order \(h\) and touches at most two centers. Each Schur cross term starts at order \(h^2\) and also touches at most two centers. Expanding the products and exponential shows that the Möbius sum removes every term that does not touch all centers of \(S\). Therefore

\[
\boxed{
\mathcal E_{\mathrm{act}}(S)
=O\!\left(h^{\lceil |S|/2\rceil}\right).
}
\tag{18}
\]

Only subsets with \(|S|\le2R\) can enter a normal jet of order \(R\). This conclusion follows from the exact finite identity (17). It is not a factorization assumption for unexamined spectator interactions.

Group the active centers by weight. Write

\[
\mathbf b=(b_1,\ldots,b_{d+1}),\qquad
0\le b_\ell\le c_\ell,\qquad
|\mathbf b|=\sum_\ell b_\ell\le2R.
\tag{19}
\]

For each \(\mathbf b\), use one representative set \(S_{\mathbf b}\) with \(b_\ell\) centers of weight \(\ell\). All choices of that set give the same continued center constant term, since the original selected centers of the same weight are interchangeable. Their exact multiplicity is

\[
\binom{\mathbf c}{\mathbf b}
=\prod_{\ell=1}^{d+1}\binom{c_\ell}{b_\ell}.
\tag{20}
\]

After (17) is formed, a center outside the selected support appears only in the constant function one, so its constant term is exactly one. All active center interactions remain coupled to the core.

The number of integration variables in a surviving decorated term is bounded by

\[
\boxed{
n+|\mathbf b|
\le n+2R
=2(d-q_c)
\le2d.
}
\tag{21}
\]

This count includes the core coordinates and every active center, including a center representing a longer alternating cycle.

## Decorated regular core

Let \(\mathcal Q_\sigma(h)\) be the product of regular operators \(\mathcal H_C\) for the even cycles of \(\sigma\), and the original regular operators \(\mathcal P_C\) for its odd cycles. Define

\[
\begin{aligned}
\mathfrak F^\star_{n,\mathbf b}(h;f)
={}&
\mathcal A(h,p,z)^{-\epsilon_\star}
\frac{(-s)^{-\binom n2}}{n!}
\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\\
&\quad\times
\operatorname{CT}_{Y_{\mathbf b},\mathrm{phys}}
\mathcal Q_\sigma(h)
\left[
f(X_n)\mathcal W_n(h;W)
\mathcal E_{\mathrm{act}}(S_{\mathbf b};h,Y,W)
\right],
\end{aligned}
\tag{22}
\]

where \(\epsilon_U=0\) and \(\epsilon_{SU}=1\). Every constant term in (22) is the continuation of the common original expansion. An iterated notation does not select a new chamber or omit a contact.

These are decorated bounded-rank currents, not in general ordinary \(\mathcal I_r\). Their active alphabet is bounded by (21), and their normal order in the final expression is at most \(d\). The complete abelian inverse stays inside their normal jet.

For \(n=0\), take the empty permutation, \(\mathcal Q_\varnothing=1\), and \(\mathcal W_0=1\). Thus the definition is explicitly

\[
\boxed{
\mathfrak F^\star_{0,\mathbf b}(h;f)
=\mathcal A(h,p,z)^{-\epsilon_\star}
f(0)\,
\operatorname{CT}_{Y_{\mathbf b},\mathrm{phys}}
\mathcal E_{\mathrm{act}}(S_{\mathbf b};h,Y).
}
\tag{23}
\]

For \(SU\), (23) is the external abelian factor of the original rank-\(N\) current multiplying a zero-core decorated term. It is not a definition of a physical \(SU(0)\) index.

## Exact fixed-deficit formula

Put

\[
U_\ell(h)=\frac{h}{1-(1-h)^\ell},
\qquad U_\ell(0)=\frac1\ell,
\qquad U_1=1,
\]

\[
\Delta_{N,n}=\binom N2-\binom n2.
\tag{24}
\]

The complete assembly is

\[
\boxed{
\begin{aligned}
\mathcal L^\star_{N,m-d}(f)
={}&
\sum_{\mathbf c\in\mathcal T_d(N)}
\frac{(-1)^{q_c}p^{N^2-n^2}}
{\displaystyle\prod_{\ell=1}^{d+1}
(2\ell)^{c_\ell}c_\ell!}\\
&\times[h^R]\left[
v^{-\Delta_{N,n}/2}
\prod_{\ell=2}^{d+1}U_\ell(h)^{c_\ell}
\Lambda_{\mathbf c}(h)
\sum_{\substack{\mathbf b\le\mathbf c\\|\mathbf b|\le2R}}
\binom{\mathbf c}{\mathbf b}\,
\mathfrak F^\star_{n,\mathbf b}(h;f)
\right],
\qquad \star=U,SU.
\end{aligned}
}
\tag{25}
\]

Here \(R,q_c,n,c_1\) are determined by (7)--(8). Every type and every active-center pattern belongs to a finite list depending only on \(d\).

To verify the coefficient, a selected cycle of length \(2\ell\) contributes its sign \(-1\), combinatorial denominator \(2\ell\), and
\((1-s^{2\ell})^{-1}=h^{-1}U_\ell(h)\). Cycles of equal length have the additional denominator \(c_\ell!\). Passing from the rank-\(N\) Cauchy scalar to the residual rank-\(n\) scalar produces \(s^{-\Delta_{N,n}}\). Since both ranks are even, the total sign is

\[
(-1)^{a+\binom n2-\binom N2}=(-1)^{q_c}.
\]

The selected cycle evaluations remove every selected first-mode letter, leaving exactly \(f(X_n)\). Their full wall factor is \(p^{N^2-n^2}\), and their remaining normal dressing is (15). The required Taylor order is \(R=a-(m-d)\). Substituting the exact support assembly (17)--(20) proves (25).

This construction exhausts the finite Cauchy permutation sum before bounding anything. Regular-cycle subtraction, selected-center evaluation, source extraction, and colored-flow continuation are kept in the same identity.

## Scalar baseline and highest coefficient

The zero-core types are precisely \(R+q_c=d\). They use at most \(2R\le2d\) active center variables and are therefore within the same bounded-alphabet assembly. Their only dependence on the insertion is \(f(0)\).

For \(d=0\), the unique type has \(c_1=m\), \(n=R=q_c=0\), and no active center. Equation (25) reduces to

\[
\boxed{
\mathcal L^U_{N,m}(f)
=\frac{p^{N^2}}{2^m m!}f(0),
\qquad
\mathcal L^{SU}_{N,m}(f)
=\frac{p^{N^2}}{2^m m!}
\mathcal A(0,p,z)^{-1}f(0).
}
\tag{26}
\]

This keeps the full source dependence of the special-unitary scalar baseline. For \(d\ge1\), its required abelian normal derivatives are already present in (22)--(25).

## Fixed-deficit coefficient consequence

The companion [active-carrier theorem](macdonald-fixed-deficit-active-carrier-bound-50.md) bounds the normalized dressing jets and the decorated continued graphs occurring in (25). It retains the original color orientation. When a denominator contains a squared ratio, the identity

\[
1-\xi^2r^2=(1-\xi r)(1+\xi r)
\]

is used with the same original auxiliary color parameter \(\xi\) until after continuation. Thus the graph remains an ordinary directed-incidence graph with edge signs; a new nonunimodular flow estimate is not required.

For fixed \(d\), only polynomial dependence on the original rank remains outside these bounded graphs:

* \(\binom{\mathbf c}{\mathbf b}\) is polynomial in \(N\) because \(|\mathbf b|\le2d\).
* \(S_2(\mathbf c)=m+O_d(1)\), while \(\log\Lambda_{\mathbf c}\) is \(S_2(\mathbf c)\) times a universal series vanishing at \(h=0\). Its normal jet through order \(d\) therefore has polynomial rank cost.
* The jet of \(v^{-\Delta_{N,n}/2}\) has polynomial cost in \(N^2\). The nontrivial \(U_\ell\) have \(\ell\le d+1\) and bounded multiplicities.
* The explicit physical nome shift is \(p^{N^2-n^2}\). A target window of radius \(P\) is contained in a core window of radius \(P+N^2+(2d)^2\).

The full residual source and abelian inverse have fixed-rank Euler-product cost. The sparse dressing jets add only polynomial source and bandwidth factors. Applying the companion estimate to the finite assembly gives constants depending only on \(d\) such that

\[
\boxed{
\left\|\mathcal L^\star_{N,m-d}(f)\right\|_{P,D}
\le
C_d(1+N^2+P+D+K)^{C_d}
e^{C_d\sqrt{D+1}}\,
M_{2d}(f),
\qquad \star=U,SU,
}
\tag{27}
\]

where \(K=\deg f\),

\[
\|H\|_{P,D}
=\sum_{e=0}^{D}\sum_{|\nu|\le P}
|[p^\nu z^e]H|,
\qquad
M_{2d}(f)=
\sup_{0\le x\le(2d)^2}|f(x)|
\quad(d\ge1),
\]

and \(M_0(f)=|f(0)|\). The norm is taken after the complete prescribed continuation.

For \(d\ge1\), the ordinary uncentered carrier

\[
\Phi_{d,k}(X)
=T_k\!\left(\frac{2X}{(2d)^2}-1\right)
\]

has \(M_{2d}(\Phi_{d,k})\le1\). It is bounded on every residual core alphabet \(n\le2d\), and its Fourier bandwidth is at most \(k\). Equation (27) therefore bounds the actual carrier, including its scalar baseline. For \(P,D,k=O(N^2)\), its logarithmic cost is \(O_d(N)\).

The same estimate applies directly to the original literal insertion

\[
g(X)=\left(\frac X{N^2}\right)^r
B_K\!\left(1-\frac X{N^2}\right),
\qquad r\ge0,
\]

with the original central or diffuse filter. Set \(\lambda=(2d/N)^2\). Its compact bound is

\[
M_{2d}(g)\le\lambda^r
\begin{cases}
\min\{1,2^K\lambda^{K-J}\},&B_K=C_K,\\
1,&B_K=D_K.
\end{cases}
\tag{28}
\]

The degree in (27) is \(K+r\). Thus no change of the original filter, its normalization, its degree, or the unmarked diffuse baseline is needed. At \(d=0\), use the scalar value \(g(0)\) in (26).

## Scope

Equations (25) and (27) complete every fixed-deficit polar layer at depth one, for the full source and both physical normalizations. The exact assembly retains all normal contacts and reduces them to a finite family of decorated continued currents with at most \(2d\) active variables. It also controls the scalar baseline at each fixed deficit.

Every constant in the quantitative estimate may depend on \(d\). No uniform control is asserted when the deficit grows with \(N\), and summing all polar layers is not justified by this fixed-deficit result. Independent parameters away from the terminating slice and the original entropy assertion remain open.
