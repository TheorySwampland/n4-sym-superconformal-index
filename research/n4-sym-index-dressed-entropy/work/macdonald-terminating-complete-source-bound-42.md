# Complete source bound for the highest terminating current

Date: 2026-10-25. Batch 42, starting from baseline \(\texttt{7e217b7}\). On the exact scalar slice \(u=p^{a+1}\), the **complete highest antipodal current** has a nonperturbative bound for every transverse degree in a quadratic window. The same bound controls the actual finite damped coherent current through a quadratic number of marks, together with the unfiltered current in the identical coefficient norm. The original central filter vanishes at even rank and is superquadratically small at odd rank.

The key input is the companion [complete contact theorem](macdonald-terminating-highest-current-42.md). Its directed-flow proof includes the transported contour and all connected contacts; it establishes a value-only antipodal-pair current for arbitrary finite insertions. Thus the conclusions here concern the actual completed current, rather than an isolated paired integrand.

The result is restricted to the **highest normal coefficient on the terminating scalar slice**. It does not estimate the independent \(u\)-coefficients or the lower normal coefficients needed for the complete scalar residue. Those two limitations remain substantive. The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. The deductions are analytic and await independent review; no numerical computation is used.

## Exact all-source current

Fix \(a\ge1\), and set

\[
t=-p^{-a}s,\qquad u=p^{a+1},\qquad
h=1-s^2,\qquad q=-sz.
\tag{1}
\]

Write

\[
N=2m+\varepsilon,\qquad \varepsilon\in\{0,1\},
\qquad A=a(a+1),\qquad
E_N=\frac{A(N^2-\varepsilon)}2.
\tag{2}
\]

For the complete physical index, let

\[
\mathcal T_N^G[F](p,z)
=\lim_{h\to0}h^m
\mathcal I_N^G[F](t,p^{a+1},z;p),
\qquad G\in\{U,SU\}.
\tag{3}
\]

The limit is first coefficientwise in \(z\), with the defining-chamber continuation retained. Every coefficient has a finite Laurent-polynomial gauge insertion, so the companion contact theorem applies.

At the wall, the relative physical source contains only odd modes:

\[
\exp\!\left[
\sum_{\substack{n\ge1\\n\ {\rm odd}}}
\frac{2z^n}{n(1+z^n)}
\left(2+\sum_{k=1}^a(p^{kn}+p^{-kn})\right)X_n
\right],
\quad X_n=p_n(Z)p_n(Z^{-1}).
\tag{4}
\]

On the paired alphabet from the complete contact theorem, \(X_n=\varepsilon\) for every odd \(n\). In particular \(X_1=\varepsilon\), identically in every pair center and in the singleton variable. Define the complete abelian index on this slice by

\[
\mathcal A_a(p,z)
:=\mathcal I_1^U(-p^{-a},p^{a+1},z;p).
\]

The exact highest-current formula is therefore

\[
\boxed{
\mathcal T_N^U[F(X_1)X_1^r](p,z)
=
\frac{p^{E_N}}{2^m m!}\,
\mathcal A_a(p,z)^\varepsilon
F(\varepsilon)\varepsilon^r,
}
\tag{5}
\]

for every polynomial \(F\) and every \(r\ge0\), with \(0^0=1\). The prescribed degree of \(F\) and the number of marks can depend arbitrarily on \(N\). No low-order truncation has entered (5).

Use the complete physical identity \(\mathcal I_N^{SU}[F]=\mathcal I_N^U[F]/\mathcal I_1^U\) before continuation. The abelian factor is a holomorphic unit in the normal variable at a generic point of this slice. Taking the highest normal coefficient gives

\[
\boxed{
\mathcal T_N^{SU}[F(X_1)X_1^r](p,z)
=
\frac{p^{E_N}}{2^m m!}\,
\mathcal A_a(p,z)^{\varepsilon-1}
F(\varepsilon)\varepsilon^r.
}
\tag{6}
\]

The filter still uses the original \(X_1=p_1p_{-1}\). If an independent physical first-mode source is differentiated, its \(SU(N)\) insertion is \(X_1-1\); the corresponding factor in (6) is \((\varepsilon-1)^r\). These conventions must not be interchanged.

For clarity, the unfiltered formulas are

\[
\begin{array}{c|c|c}
&N=2m&N=2m+1\\ \hline
\mathcal T_N^U&
\displaystyle\frac{p^{2Am^2}}{2^m m!}&
\displaystyle\frac{p^{2Am(m+1)}}{2^m m!}\mathcal A_a\\[2mm]
\mathcal T_N^{SU}&
\displaystyle\frac{p^{2Am^2}}{2^m m!\mathcal A_a}&
\displaystyle\frac{p^{2Am(m+1)}}{2^m m!}.
\end{array}
\tag{7}
\]

Equation (7) retains every physical transverse degree, including the full abelian correction in even special-unitary rank.

## Abelian source in the inherited Laurent completion

The complete abelian factor has the exact form

\[
\mathcal A_a(p,z)=c_a(p)\Psi_a(p,z),
\qquad
c_a(p)=
\frac{p^{A/2}}2
\prod_{k=1}^a\frac{1-p^k}{1+p^k}.
\tag{8}
\]

Introduce the finite multiset of Laurent monomials

\[
\mathcal B_a=\{1,1,p^{-a},\ldots,p^{-1},p,\ldots,p^a\}.
\]

Expansion of \(z^n/(1+z^n)\) in (4), followed by
\(2\sum_{n\ {\rm odd}}x^n/n=\log((1+x)/(1-x))\), gives

\[
\boxed{
\Psi_a(p,z)
=\prod_{j\ge1}\prod_{b\in\mathcal B_a}
\left(\frac{1+bz^j}{1-bz^j}\right)^{(-1)^{j-1}}.
}
\tag{9}
\]

This identity begins as a \(z\)-series. At each \(z\)-degree its negative nome powers are bounded below, so it defines the inherited joint Laurent completion. Both \(\Psi_a\) and its inverse are included in (7).

Fix \(\beta>0\), and use the radii

\[
\rho_N=e^{-\beta/(N+1)},\qquad
R_N=\rho_N^{a+1}.
\tag{10}
\]

Let \(\|\cdot\|_{\rho_N,R_N}\) be the absolute Laurent coefficient norm in \(p,z\), with the nonnegative inherited \(z\)-grading. For each \(b=p^k\), \(-a\le k\le a\),

\[
\|bz^j\|_{\rho_N,R_N}
=\rho_N^{k+(a+1)j}\le\rho_N^j<1.
\tag{11}
\]

The two rational factors \((1+x)/(1-x)\) and \((1-x)/(1+x)\) have the same coefficient majorant \((1+|x|)/(1-|x|)\). Thus (9) yields

\[
\begin{aligned}
\log\|\Psi_a^{\pm1}\|_{\rho_N,R_N}
&\le(2a+2)\sum_{j\ge1}
\log\frac{1+\rho_N^j}{1-\rho_N^j}\\
&\le\frac{(2a+2)\pi^2}{4\beta}(N+1).
\end{aligned}
\tag{12}
\]

The second inequality follows by comparing the positive decreasing summand with its integral. That integral is \(\pi^2/4\), obtained from its positive odd-power expansion.

The finite factors in (8) satisfy

\[
\|c_a^{\pm1}\|_{\rho_N}
\le C_{a,\beta}(N+1)^a
\tag{13}
\]

for fixed \(a,\beta\). In particular,

\[
\boxed{
\|\mathcal A_a^{\pm1}\|_{\rho_N,R_N}
\le
C_{a,\beta}(N+1)^a
\exp\!\left[
\frac{(a+1)\pi^2}{2\beta}(N+1)
\right].
}
\tag{14}
\]

Every negative nome power in the abelian source has been retained in (11). No exterior-annulus expansion or pointwise replacement of the abelian index was used.

## Uniform quadratic coefficient window

Let

\[
\mathfrak U_N^G
=\|\mathcal T_N^G[1]\|_{\rho_N,R_N}.
\]

The monomial \(p^{E_N}\) has norm \(\rho_N^{E_N}\le1\), and the factorial in (7) can only improve the upper bound. Consequently

\[
\boxed{
\log(1+\mathfrak U_N^G)=O_{a,\beta}(N+\log N).
}
\tag{15}
\]

This controls the entire source series in the weighted norm, rather than a fixed transverse band. In any fixed window

\[
|\ell|\le L_pN^2,\qquad
0\le D\le L_zN^2
\]

for the \(p^\ell z^D\) coefficients, removing the weights in (10) costs at most

\[
\rho_N^{-L_pN^2}R_N^{-L_zN^2}
=\exp[O_{a,\beta,L_p,L_z}(N)].
\]

Therefore

\[
\boxed{
\log\!\left(
1+
\sum_{\substack{|\ell|\le L_pN^2\\0\le D\le L_zN^2}}
\left|[p^\ell z^D]\mathcal T_N^G[1]\right|
\right)=O_{a,\beta,L_p,L_z}(N+\log N).
}
\tag{16}
\]

This is an actual zero-entropy coefficient bound for the complete highest current on the terminating slice.

## Joint damped-current estimate

Keep the original filter degree \(K=K_N\), and set
\(\alpha_N^2=2K_N/N^2\), as in the [Gaussian reduction](macdonald-damped-coherent-current-41.md). At highest normal order define its finite radial projection by the actual marked moments:

\[
\mathcal D_{N,\alpha}^{[K],G}(r)
=\sum_{n=0}^K
\frac{(-\alpha^2)^n}{n!}L_n(r)
\mathcal T_N^G[X_1^n].
\tag{17}
\]

Equation (6), or (5) for \(U(N)\), gives the exact factorization

\[
\boxed{
\mathcal D_{N,\alpha}^{[K],G}(r)
=\mathcal T_N^G[1]\,
\sum_{n=0}^K
\frac{(-\alpha^2\varepsilon)^n}{n!}L_n(r).
}
\tag{18}
\]

All marked coefficient vectors are collinear with the unfiltered one. Laguerre orthogonality therefore gives, in the very same \(p,z\) coefficient norm,

\[
\boxed{
\mathfrak H_N^G(\alpha,K)
=\mathfrak U_N^G
\left(\sum_{n=0}^K
\frac{\alpha^{4n}\varepsilon^{2n}}{(n!)^2}\right)^{1/2}
\le e^{\alpha^2\varepsilon}\mathfrak U_N^G.
}
\tag{19}
\]

Here \(\mathfrak H_N^G\) is the coefficientwise Hilbert norm of the finite projection, exactly as in the batch-41 criterion, with the highest current replacing the full normal germ. There is no triangle estimate across separately continued path or contact contributions.

For \(K_N=O(N^2)\), the extra factor in (19) is bounded independently of rank. Combining (15) and (19) proves

\[
\boxed{
\log(1+\mathfrak H_N^G)=O_{a,\beta,K_N/N^2}(N+\log N).
}
\tag{20}
\]

Thus both the joint damped-current norm and the same-window unfiltered norm meet the batch-41 pressure threshold on this slice. The inequality does not postulate the subquadratic Hilbert condition: it proves it from the complete contact theorem.

## Original filter at its full degree

Retain the original integer threshold \(J=J_N<K_N\), put \(L=K-J\), and use

\[
C_K(Q)=\sum_{j=0}^J\binom KjQ^j(1-Q)^{K-j},
\qquad D_K(Q)=1-C_K(Q).
\]

The filter argument remains \(Q_N=1-X_1/N^2\). Equations (5)–(6) give exactly

\[
\boxed{
\mathcal T_N^G[C_K(Q_N)]
=C_K(1-\varepsilon/N^2)\mathcal T_N^G[1],
\qquad
\mathcal T_N^G[D_K(Q_N)]
=D_K(1-\varepsilon/N^2)\mathcal T_N^G[1].
}
\tag{21}
\]

At even rank the central current is identically zero. At odd rank the original binomial tail obeys

\[
0\le C_K(1-N^{-2})
=\sum_{r=L}^K\binom{K}{r}N^{-2r}(1-N^{-2})^{K-r}
\le2^K N^{-2L}.
\tag{22}
\]

If \(K/N^2\to\kappa>0\) and \(L/K\to\ell>0\), its logarithm is at most

\[
-2\kappa\ell N^2\log N+O(N^2).
\tag{23}
\]

The diffuse factor is between zero and one. Hence the original filters are controlled at every prescribed mark degree and every transverse degree in (16), without altering their threshold or normalization. This exact evaluation is stronger than the sufficient Gaussian symbol estimate on the same slice.

## Exact limitation

The result uses the complete physical contact current, including the contributions that were missing from the earlier paired-alphabet calculation. Its remaining restrictions arise elsewhere:

* The substitution \(u=p^{a+1}\) combines independent original scalar coefficients. If \(G(p,u)=\sum_{\ell,b}g_{\ell,b}p^\ell u^b\), then the coefficient after substitution is a signed sum over \(\ell+(a+1)b\). A bound for that sum does not bound \(\sum|g_{\ell,b}|\) in an original two-variable window.
* Only \([h^{-m}]\) is evaluated. Every lower normal coefficient can involve derivatives of the insertion and contributions from permutation cycles with fewer even components. The scalar residue at charge \(O(N^2)\) requires those coefficients when \(m>1\). Neither (19) nor (21) is a bound on a normal disk.

Thus (16), (20), and (21) establish a nonperturbative complete-source and unchanged-filter theorem on a specific highest-current slice. They do not yet establish the independent-source, all-normal estimate required for the original entropy proposition.
