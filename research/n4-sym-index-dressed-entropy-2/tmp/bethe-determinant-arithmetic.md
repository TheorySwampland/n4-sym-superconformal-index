# Quantitative arithmetic bound for the standard determinant

Date: 2026-10-28. Status: a new uniform but insufficient arithmetic lower bound, awaiting independent review. The full exploration entry and required input were read. This terminal arithmetic branch did not perform a parameter scan or rerun the numerator or isolation calculation.

The exact arithmetic isolation theorem can be made quantitative through every rank, including the moving prime regulator. A rational pullback reduces every physical eigenvalue to a modular form evaluated at one fixed algebraic nome. Nesterenko's published quantitative theorem then gives a bound of the form

\[
\boxed{
-\log\left|\prod_{\chi\ne1}\Lambda_\chi(\tau_Q)\right|
\le C N^{17}Q^{48}\bigl[\log(NQ+e)\bigr]^{28}.}
\tag{1}
\]

The constant is independent of the standard label, character, rank, and prime. This is a genuine rate bound for the actual normalized determinant, but it is much too weak to prove a subquadratic inverse-Jacobian cost. In particular, it gives no dominance over the positive basic pressure. Its purpose is to identify exactly what generic arithmetic descent can certify and where its complexity is lost.

There is also a direct algebraic theta-product truncation. Its certified Liouville separation is exponentially smaller than its certified truncation error at every usable truncation length. Thus that elementary alternative does not improve (1) into the required bound.

## Physical normalization

Use the eigenvalues and modular deformation from [the complete spectrum note](tall-standard-spectrum.md):

\[
\Lambda_\chi(\tau)
=\sum_{h\in H_{m,n,r}(\tau)}
\mathcal K(h,\alpha(\tau);\tau)[1-\chi(h)^{-1}],
\qquad N=mn,
\]
\[
\alpha(\tau)=\frac{15-68Q}{144Q}+\frac{\tau}{2Q},
\qquad
\mathcal K(h,\alpha;\tau)
=\frac{\ell(h+2\alpha)+2\ell(h-\alpha)-\ell(h-2\alpha)-2\ell(h+\alpha)}{2\pi i}.
\tag{2}
\]

The subgroup and character in (2) retain the original shear carry. The inherited result is that each nontrivial character gives a nonzero form in $M_1(\Gamma(\mathfrak L))$, where

\[
\mathfrak L=\operatorname{lcm}(144Q,N),\qquad Q>5\text{ prime},\qquad Q\nmid N.
\tag{3}
\]

All cusp expansions are algebraic. The physical point is

\[
\tau_Q=-\frac5{24}+\frac{i\log4}{2\pi}\frac{2Q}{2Q-1},
\qquad
\delta_Q=\frac{2\log4}{2Q-1}.
\tag{4}
\]

No normalization is absorbed into the determinant in (1). The complete grouped residue and the raw Jacobian are, respectively,

\[
\mathcal B_{m,n,r}=(-1)^{N-1}
\frac{\mathcal Z_{m,n,r}}{\prod_{\chi\ne1}\Lambda_\chi},
\qquad
H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi.
\tag{5}
\]

The extra raw factor $N$ changes the logarithmic bound by only $\log N$.

## Fixed evaluation point

Set

\[
\tau_\infty=-\frac5{24}+\frac{i\log4}{2\pi},
\qquad q_\infty=e^{2\pi i\tau_\infty}=\frac{e^{-2\pi i5/24}}4.
\]

The moving point has the exact rational relation

\[
\tau_Q=\frac{2Q\tau_\infty+5/24}{2Q-1}
=M_Q\tau_\infty,
\qquad
M_Q=\begin{pmatrix}48Q&5\\0&48Q-24\end{pmatrix}.
\tag{6}
\]

Write

\[
D_Q=\det M_Q=1152Q(2Q-1),\qquad
\kappa=\mathfrak L D_Q.
\tag{7}
\]

For a fixed actual eigenvalue $f(\tau)=\Lambda_\chi(\tau)$, define

\[
g(\tau)=f(M_Q\tau).
\]

Then

\[
\boxed{g\in M_1(\Gamma(\kappa)),\qquad
g(\tau_\infty)=\Lambda_\chi(\tau_Q).}
\tag{8}
\]

Here (8) needs no quantitative isogeny theorem. If $\gamma=I+\kappa A\in\Gamma(\kappa)$, then

\[
M_Q\gamma M_Q^{-1}
=I+\mathfrak L M_QA\operatorname{adj}(M_Q)\in\Gamma(\mathfrak L).
\]

Because $M_Q$ is upper triangular, comparison of the automorphy factors in $M_Q\gamma=(M_Q\gamma M_Q^{-1})M_Q$ gives precisely $c_\gamma\tau+d_\gamma$. Thus $g(\gamma\tau)=(c_\gamma\tau+d_\gamma)g(\tau)$. Rational pullback preserves holomorphy at every cusp and the algebraicity of cusp expansions.

This removes a genuine uniformity issue in a direct application of a fixed-nome transcendence measure. The quantitative constant below depends on $q_\infty$ and a fixed transcendence basis, not on $q_Q$ or $Q$.

## Cusp coefficient control

The following elementary estimates supply the degree and height dependence needed for a quantitative norm argument. Put $K=\mathbb Q(\zeta_\kappa)$ and $d=[K:\mathbb Q]\le\kappa$.

For every $\gamma_1\in\mathrm{SL}_2(\mathbb Z)$, write the cusp expansion of $f|_1\gamma_1$ in $q^{1/\mathfrak L}$. Its coefficients lie in $\mathbb Q(\zeta_\mathfrak L)$. Multiplication by $\mathfrak L$ makes every coefficient an algebraic integer. Uniformly over every embedding of that cyclotomic field, its coefficient of index $t\ge0$ has magnitude at most

\[
C N(t+\mathfrak L).
\tag{9}
\]

To see this directly, reduce each torsion argument to $u+v\tau$ with $0\le v<1$. For $0<v<1$, the two theta logarithmic-derivative series have terms $q^{\ell(v+j)}$ and $q^{\ell(1-v+j)}$, multiplied by roots of unity. At index $t$ in $q^{1/\mathfrak L}$ there are at most $2t$ contributing pairs. At $v=0$, the constant is a sum of a bounded integer and a rational expression with denominator $1-\zeta$ for a nontrivial root of unity of order dividing $\mathfrak L$. Its conjugates are $O(\mathfrak L)$, and $\mathfrak L/(1-\zeta)$ is an algebraic integer. The finite sum (2), including its character coefficients, has $O(N)$ terms. The two balancing identities in the spectrum note cancel the modular anomalies and allow the period representatives to be chosen before this estimate.

For any $\gamma\in\mathrm{SL}_2(\mathbb Z)$ there is a decomposition

\[
M_Q\gamma=\gamma_1
\begin{pmatrix}a'&b'\\0&d'\end{pmatrix},
\qquad
a'd'=D_Q,\qquad a',d'>0,
\]

with integral entries. Consequently

\[
(g|_1\gamma)(\tau)
=\frac{48Q-24}{d'}
(f|_1\gamma_1)\left(\frac{a'\tau+b'}{d'}\right).
\tag{10}
\]

In the uniform variable $z=q^{1/\kappa}$, an original index $t$ becomes index $t(a')^2$, and the new phase has order dividing $\mathfrak Ld'$. Equations (9)–(10) show that all coefficients of $g|_1\gamma$ lie in $K$, are integral after multiplication by $\kappa$, and satisfy

\[
\left|[z^t](g|_1\gamma)^\sigma\right|
\le C N\kappa(t+1),
\qquad \sigma:K\hookrightarrow\mathbb C.
\tag{11}
\]

At any fixed nome modulus in a compact subinterval of $(0,1)$, summing (11) gives

\[
\left|(g|_1\gamma)^\sigma(\tau)\right|
\le\frac{CN\kappa}{(1-|q|^{1/\kappa})^2}
\le C_qN\kappa^3.
\tag{12}
\]

This estimate applies in particular at $\tau_\infty$. It also applies uniformly on the fixed small-nome circles used below. It is an upper estimate for the complete form; it does not lower-bound a sum by lower-bounding its summands.

## Quantitative modular norm

Let

\[
\mu=[\mathrm{SL}_2(\mathbb Z):\Gamma(\kappa)]
=\kappa^3\prod_{\ell\mid\kappa\atop\ell\text{ prime}}(1-\ell^{-2})
\le\kappa^3.
\tag{13}
\]

Take the finite modular norm

\[
F=\prod_{\gamma\in\Gamma(\kappa)\backslash\mathrm{SL}_2(\mathbb Z)}g|_1\gamma.
\]

The inherited nonidentity theorem makes $F$ nonzero. It is a full-level holomorphic modular form of weight $\mu$, so

\[
\frac{F^{12}}{\Delta_{\mathrm{mod}}^{\mu}}=P(j),
\qquad P\in K[X]\setminus\{0\},\qquad \deg P\le\mu.
\tag{14}
\]

Every coefficient of

\[
cP,\qquad c=\kappa^{12\mu},
\]

is an algebraic integer. Indeed $cF^{12}$ has integral cusp coefficients; $\Delta_{\mathrm{mod}}^{-\mu}$ has integral Laurent coefficients; and removal of the principal part using the integral Laurent series $j=q^{-1}+744+\cdots$ preserves integrality.

Let $H_\infty(P)$ be the largest modulus of a coefficient of any conjugate polynomial $P^\sigma$. Then

\[
\log H_\infty(P)\le C\mu\log(N\kappa+e).
\tag{15}
\]

A fixed contour proves (15) without a growing-dimensional linear-system estimate. Choose once and for all a sufficiently large circle $|X|=R$ on which the inverse branch $q=q(X)$ of $j(q)$ at infinity is defined. Its nome modulus stays in a fixed compact subinterval of $(0,1)$, and $\Delta_{\mathrm{mod}}(q(X))$ is bounded away from zero. Apply (12) to every factor and every embedding in (14), then use Cauchy's coefficient inequality for the polynomial $P^\sigma$.

The field norm

\[
\mathscr R(X)=\operatorname{Norm}_{K/\mathbb Q}(cP(X))\in\mathbb Z[X]\setminus\{0\}
\]

therefore satisfies

\[
\deg\mathscr R\le d\mu\le\kappa^4,
\qquad
\log H(\mathscr R)\le C d\mu\log(N\kappa+e).
\tag{16}
\]

The latter estimate follows by multiplying the coefficient $\ell^1$ norms of the $d$ conjugate factors.

The primary result used here is [Nesterenko, *Modular functions and transcendence questions*, Theorem 2, p. 1322](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=158&what=fullteng). At fixed $0<|q|<1$, if $q,E_2(q),E_4(q),E_6(q)$ are algebraic over a field generated by three fixed complex numbers $\theta_i$, then every nonzero integer polynomial $A$ satisfies

\[
|A(\theta_1,\theta_2,\theta_3)|
>\exp\{-C_\theta t(A)^4[\log t(A)]^{24}\},
\qquad t(A)=\deg A+\log H(A),
\tag{17}
\]

with the harmless convention $t\ge2$. The constant depends on the fixed nome and the three numbers. Use $q=q_\infty$ and the fixed triple $(J(q_\infty),\vartheta J(q_\infty),\vartheta^2J(q_\infty))$, where $\vartheta=q\,d/dq$. The rational identities in that paper's §1 verify the algebraic-over-field hypothesis; its Corollary 2 excludes the exceptional vanishing denominators. Taking $A(X_1,X_2,X_3)=\mathscr R(X_1)$ is therefore within the theorem's scope.

By (16)–(17),

\[
-\log|\mathscr R(j(\tau_\infty))|
\le C\kappa^{16}[\log(N\kappa+e)]^{28}.
\tag{18}
\]

To recover the actual factor $g(\tau_\infty)$, use (14), remove the other field conjugates of $P$ with (15), and remove the other $\mu-1$ modular-norm factors with (12). Those removals cost at most $C d\mu\log(N\kappa+e)$ in the logarithm, including the denominator $c$ and the fixed discriminant factor. Thus

\[
\boxed{
-\log|\Lambda_\chi(\tau_Q)|
\le C\kappa^{16}[\log(N\kappa+e)]^{28}.}
\tag{19}
\]

Finally $\kappa\le C NQ^3$, and summing (19) over the actual $N-1$ nontrivial characters proves (1). For $Q\asymp\log^2N$, its right side is $O(N^{17}\log^{124}N)$.

This calculation does not claim these large powers are optimal. The principal-level norm, the cyclotomic norm, and the transcendence measure deliberately use only the currently established modularity and explicit cusp coefficients. Their certified loss is vastly larger than $N^2$. Smaller actual stabilizers or a special factorization could reduce it, but they are additional structure rather than consequences of qualitative nonvanishing.

## Algebraic truncation route

There is a simpler direct arithmetic construction at the physical point. Put

\[
S=(2Q-1)n,\qquad \rho=4^{-1/S},\qquad
\mathbb F=\mathbb Q(\zeta_{72N},\rho).
\]

Then

\[
[\mathbb F:\mathbb Q]\le\varphi(72N)S\le C QNn,
\qquad h(\rho)=\frac{\log4}{S},
\tag{20}
\]

where $h$ denotes absolute logarithmic height. Every multiplicative grid point, character, and physical theta argument lies in $\mathbb F$, because

\[
p=\zeta_{24}^{-5}\rho^{2Qn},\qquad
a=\zeta_{36}^{-17}\rho^n,\qquad
p^{1/n}=\zeta_{24n}^{-5}\rho^{2Q}.
\]

Reduce each theta argument by an integral nome shift to $y=\zeta\rho^e$ with $0<e<2Qn$. Such an $e$ always exists: a wall would require $Q\mid n$, since the four exponents have the form $2Qk+sn$ with $s\in\{\pm1,\pm2\}$. Retain the exact integer winding term produced by the shift.

For the reduced argument,

\[
y\partial_y\log\theta_p(y)
=-\sum_{j\ge0}\frac{yp^j}{1-yp^j}
+\sum_{j\ge0}\frac{p^{j+1}/y}{1-p^{j+1}/y}.
\tag{21}
\]

Truncate each series after $j=J-1$, retain every grid point and character, and call the resulting exact algebraic eigenvalue $\Lambda_{\chi,J}\in\mathbb F$. Since $|p|<1/4$, the complete tail obeys, uniformly for $J\ge1$,

\[
|\Lambda_\chi-\Lambda_{\chi,J}|\le C N4^{-J}.
\tag{22}
\]

For example, the tail of either series in (21) is at most $|p|^J/[(1-|p|)(1-|p|^J)]$. This bound is unaffected by how close the retained $j=0$ term is to a strip wall.

The height of a summand $\beta/(1-\beta)$ at nome index $j$ is $O(j+1)$: $h(\beta)\le C(j+1)$ and $h(1-\beta)\le h(\beta)+\log2$. There are $O(N)$ such summands at each index, so

\[
h(\Lambda_{\chi,J})\le C N(J+1)^2.
\tag{23}
\]

If the truncant is nonzero, the elementary height inequality $\log|\beta|\ge-[\mathbb F:\mathbb Q]h(\beta)$ gives

\[
|\Lambda_{\chi,J}|\ge
\exp\{-C QN^2n(J+1)^2\}.
\tag{24}
\]

The lower bound (24) decays quadratically in the truncation length with a large rank factor, whereas the error bound (22) decays only linearly in that length. These two certified estimates cannot establish $|\Lambda_\chi|\ge\tfrac12|\Lambda_{\chi,J}|$ by increasing $J$. The truncant may also vanish at some lengths, which qualitative nonvanishing of the infinite sum does not rule out. This is a failure of the stated truncation-and-Liouville argument, not evidence that the actual eigenvalue is unusually small.

## Remaining requirement

The [all-label numerator theorem](tall-standard-numerator.md) leaves only inverse-determinant pressure in the nonbasic standard family. Equations (1) and (19) do not supply

\[
\sup_{mn=N,\,0\le r<n}
-\log\left|\prod_{\chi\ne1}\Lambda_\chi\right|=o(N^2).
\]

Nor do they supply a bound below the basic positive pressure after using a label-dependent numerator gap. The zero-pressure numerator subsequences still require a genuinely subquadratic determinant estimate or another cancellation-aware mechanism. A product factorization into theta or elliptic units with explicit torsion separation would avoid the generic norm loss; this arithmetic branch did not assume or duplicate such a factorization.

The 1997 follow-up [*On the measure of algebraic independence of the values of Ramanujan functions*](https://www.mathnet.ru/eng/tm965) was located, but its primary full text could not be retrieved in this branch. No sharper theorem from that source is used in the proof above. Bounds for elliptic logarithms on elliptic curves over algebraic number fields also cannot be imported merely from torsion of the arguments: the physical curve has transcendental $j$ at its algebraic nome.

No complete standard-residue sum, nonstandard or continuous contribution, original-cycle incidence, or four-charge coefficient conclusion follows from this note.
