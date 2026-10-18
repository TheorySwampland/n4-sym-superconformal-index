# Finite Schur-source commutator on the Hall boundary

The operator and source convention throughout this note is

\[
\boxed{
\widetilde R_\xi=J R^{\mathrm{modified}}_\xi(0,u)J,
\qquad Jp_m=-p_m,
\qquad J^2=I.
}
\tag{1}
\]

Thus multiplication by \(e_r\) below belongs to the Bernstein-conjugated realization. In the modified-Macdonald realization it corresponds to \((-1)^r h_r\), because \(J M_{e_r}J=(-1)^rM_{h_r}\). This distinction is essential: \(\widetilde R_\xi e_r=(1-\xi)e_r\) for \(r>0\), whereas the original operator on \(e_r\) need not have degree one in \(\xi\).

The full Hall Ward operator has an exact finite current commutator with every elementary source, and dual Jacobi–Trudi extends it to every finite Schur source. The source expansion has exponential formal coefficient mass, with no factorial determinant cost. A bound on the remaining current correlations is still missing. These deductions have not undergone independent review.

## Current convention

Work in the symmetric-function algebra with ordinary Hall pairing, so Schur functions are orthonormal and \(p_m^\perp=m\partial_{p_m}\). Write \(M_f\) for multiplication by \(f\), with multiplication symbols suppressed in operator products when unambiguous. Define

\[
\begin{aligned}
V_u(z)
&=\exp\!\left(\sum_{m\ge1}\frac{p_mz^m}{m}\right)
  \exp\!\left(\sum_{m\ge1}(u^m-1)z^{-m}\partial_{p_m}\right)
 =\sum_{\ell\in\mathbb Z}J_\ell(u)z^\ell,\\
D_u&=J_0(u).
\end{aligned}
\tag{2}
\]

The letter \(J\) without a subscript denotes the involution in (1); \(J_\ell(u)\) denotes a current mode. If \(B_\ell=J_\ell(0)\) is the ordinary Bernstein mode, then

\[
J_\ell(u)=\sum_{j\ge0}u^jB_{\ell+j}h_j^\perp,
\qquad
D_u=\sum_{j\ge0}u^jB_jh_j^\perp.
\tag{3}
\]

These sums truncate on each homogeneous input. The current \(J_\ell(u)\) has degree shift \(\ell\).

For generic \(u\), let \(P_\lambda(X;t)\) be the ordinary Hall–Littlewood polynomial, put \(t=u^{-1}\), and define the plethystic map

\[
\Phi_u f(X)=f\!\left[\frac{X}{1-u}\right],
\qquad
p_m\!\left[\frac{X}{1-u}\right]=\frac{p_m(X)}{1-u^m}.
\tag{4}
\]

The modified Hall specialization gives the precise change of eigenbasis

\[
J\widetilde H_\lambda(X;0,u)
=u^{n(\lambda)+|\lambda|}b_\lambda(u^{-1})
 \Phi_uP_\lambda(X;u^{-1}),
\qquad
b_\lambda(t)=\prod_{a\ge1}(t;t)_{m_a(\lambda)}.
\tag{5}
\]

In particular, \(D_u\) has eigenvalue \(u^{\ell(\lambda)}\) on \(\Phi_uP_\lambda\), with \(\ell(\varnothing)=0\). The scalar in (5) changes eigenvector normalization, not eigenvalues.

## Full Ward function

The complete Hall Ward operator has eigenvalue \((\xi;u)_{\ell(\lambda)}\), so

\[
\boxed{
\widetilde R_\xi=F_{\xi,u}(D_u),
\qquad
F_{\xi,u}(v)=\frac{(\xi;u)_\infty}{(\xi v;u)_\infty}.
}
\tag{6}
\]

For \(|u|<1\), the displayed ratio has its usual convergent product meaning near \(\xi=0\). Equivalently one may use the coefficientwise rational expansion

\[
\widetilde R_\xi
=(\xi;u)_\infty
\sum_{n\ge0}\frac{\xi^nD_u^n}{(u;u)_n}.
\tag{7}
\]

On each fixed symmetric-function degree the spectral definition is polynomial in \(\xi\). It has polynomial continuation in \(u\); the divided-power argument in [the Hall-axis note](ward-axis-resolvent.md), with the two Macdonald parameters exchanged, establishes removability of the apparent cyclotomic denominators. All identities below first hold at generic \(u\), then extend by that continuation.

Only at \(u=0\) does (6) reduce to the single resolvent

\[
\widetilde R_\xi\big|_{u=0}
=(1-\xi)(1-\xi D_0)^{-1}.
\tag{8}
\]

At general \(u\), the correct one-step relation retains a second complete Ward operator:

\[
\widetilde R_\xi
=(1-\xi)(1-\xi D_u)^{-1}\widetilde R_{u\xi}.
\tag{9}
\]

## Length-increment identity

Set \(g_r(X;t)=h_r[(1-t)X]\), the ordinary one-row Hall–Littlewood \(Q\)-function for \(r>0\), and \(g_0=1\). Elementary multiplication in the frame (4) becomes

\[
\Phi_u^{-1}M_{e_r}\Phi_u
=M_{e_r[(1-u)X]}
=(-u)^rM_{g_r(X;u^{-1})}.
\tag{10}
\]

Indeed,

\[
\sum_{r\ge0}e_r[(1-u)X]w^r
=\exp\!\left(
\sum_{m\ge1}\frac{(-1)^{m-1}(1-u^m)p_mw^m}{m}
\right)
=\sum_{r\ge0}(-u)^rg_r(X;u^{-1})w^r.
\]

The Hall–Littlewood \(g_r\) Pieri rule adds a horizontal \(r\)-strip. Such a strip changes partition length by either zero or one: two new rows would both contain a newly added cell in column one and hence violate horizontality. No normalization of the Pieri coefficients is needed for this support statement.

Consequently, \(C_r=[D_u,M_{e_r}]\) has only length-increment-one matrix blocks. On any such block, with source length \(a\), its target and source \(D_u\)-eigenvalues are \(u^{a+1}\) and \(u^a\), respectively. Therefore

\[
\boxed{D_uC_r=uC_rD_u.}
\tag{11}
\]

The corresponding Ward spectral difference is

\[
(\xi;u)_{a+1}-(\xi;u)_a
=-\xi u^a(\xi;u)_a.
\]

Dividing this by \(u^{a+1}-u^a=(u-1)u^a\), at generic parameters, proves

\[
\boxed{
[\widetilde R_\xi,M_{e_r}]
=\frac{\xi}{1-u}[D_u,M_{e_r}]\widetilde R_\xi.
}
\tag{12}
\]

There is also a direct resummation. Equation (11) implies

\[
[D_u^n,M_{e_r}]
=[n]_uC_rD_u^{n-1}.
\]

Substituting this into (7) and using
\([n]_u/(u;u)_n=1/((1-u)(u;u)_{n-1})\)
gives (12), with the entire Ward operator retained on the right.

## Denominator-free current closure

Let \(E(w)=\sum_{r\ge0}M_{e_r}w^r\). The translation part of (2) gives

\[
V_u(z)E(w)
=E(w)\frac{1+uw/z}{1+w/z}V_u(z).
\tag{13}
\]

Taking the coefficient of \(z^0w^r\) yields

\[
[D_u,M_{e_r}]
=(u-1)\sum_{\ell=1}^r
(-1)^{\ell-1}M_{e_{r-\ell}}J_\ell(u).
\tag{14}
\]

The apparent denominator in (12) cancels before any estimate:

\[
\boxed{
[\widetilde R_\xi,M_{e_r}]
=\xi\sum_{\ell=1}^r
(-1)^\ell M_{e_{r-\ell}}J_\ell(u)\widetilde R_\xi.
}
\tag{15}
\]

Equivalently, with \(J_+(z)=\sum_{\ell\ge1}z^\ell J_\ell(u)\),

\[
\boxed{
\widetilde R_\xi E(w)
=E(w)\bigl[I+\xi J_+(-w)\bigr]\widetilde R_\xi.
}
\tag{16}
\]

Every term contains one complete Ward operator. There is no residual \(1-u\) denominator, no spectral-projector norm, and no truncation in the external homogeneous degree.

## Finite Schur dressing

Define, for \(r\ge0\),

\[
\mathcal E_r
=M_{e_r}
+\xi\sum_{\ell=1}^r
(-1)^\ell M_{e_{r-\ell}}J_\ell(u),
\qquad
\mathcal E_0=I,\quad \mathcal E_r=0\ (r<0).
\tag{17}
\]

As a formal power series at \(\xi=0\), \(\widetilde R_\xi\) is invertible and (15) says \(\mathcal E_r=\widetilde R_\xi M_{e_r}\widetilde R_\xi^{-1}\). Hence all \(\mathcal E_r\) commute, even though their individual current summands need not commute.

For a nonempty partition \(\alpha\), let \(b=|\alpha|\) and \(w=\alpha_1\). Dual Jacobi–Trudi gives

\[
\mathcal S_\alpha
=\det_{1\le i,j\le w}
\mathcal E_{\alpha'_i-i+j},
\qquad
\Delta_\alpha=\mathcal S_\alpha-M_{s_\alpha}.
\tag{18}
\]

Conjugating the determinant proves the finite identity

\[
\boxed{
\widetilde R_\xi M_{s_\alpha}
=\mathcal S_\alpha\widetilde R_\xi,
\qquad
[\widetilde R_\xi,M_{s_\alpha}]
=\Delta_\alpha\widetilde R_\xi.
}
\tag{19}
\]

The final identity has no inverse and therefore also holds at fugacities where \(\widetilde R_\xi\) is singular. The operator \(\Delta_\alpha\) has zero constant term in \(\xi\), degree at most \(w\) in \(\xi\), and at most \(w\) positive current modes in any expanded word. Each word has total source degree \(b\), and the sum of its current-mode indices is at most \(b\).

There is no factorial cost from the determinant. A nonzero permutation term corresponds injectively to a weak composition

\[
\beta_i=\alpha'_i-i+\sigma(i)\ge0,
\qquad
\sum_{i=1}^w\beta_i=b.
\]

This already bounds the number of potentially nonzero terms by
\(\binom{b+w-1}{w-1}<4^b\), but the partition condition gives the stronger exact count

\[
N_\alpha=\prod_{i=1}^w\min(i,\alpha'_i+1)\le2^b.
\]

To see this, the allowed columns in row \(i\) satisfy
\(\sigma(i)\ge\max(1,i-\alpha'_i)\).
These are nested suffix sets because \(i-\alpha'_i\) strictly increases. Fill the rows in descending order. The \((w-i)\) previously used columns all lie in the current allowed set, leaving exactly \(\min(i,\alpha'_i+1)\) choices. Finally, \(\alpha'_i+1\le2^{\alpha'_i}\).

Give each displayed word in (17) its absolute coefficient weight, evaluate the fugacity weight at \(|\xi|=\rho\), and assign unit weight to each unestimated multiplication or current factor. The product associated with a composition \(\beta\) then has mass

\[
\prod_{i=1}^w(1+\rho\beta_i)
\le(1+\rho)^{\sum_i\beta_i}
=(1+\rho)^b.
\]

Therefore the full formal current-word mass satisfies

\[
\boxed{
\operatorname{mass}_\rho(\mathcal S_\alpha)
\le N_\alpha(1+\rho)^b
\le[2(1+\rho)]^b.
}
\tag{20}
\]

For \(\Delta_\alpha\), the determinant terms with no current cancel exactly against \(M_{s_\alpha}\); retain only words containing a current. This gives the sharper bound
\(\operatorname{mass}_\rho(\Delta_\alpha)
\le N_\alpha((1+\rho)^b-1)\).
These are coefficient-counting bounds, not operator-norm bounds.

## Complete source

Let \(H(v)=\sum_{r\ge0}M_{h_r}v^r\). Since \(E(-v)H(v)=I\), taking the inverse of the conjugated identity (16) gives

\[
\boxed{
\widetilde R_\xi H(v)\widetilde R_\xi^{-1}
=\bigl[I+\xi J_+(v)\bigr]^{-1}H(v).
}
\tag{21}
\]

The operator order is essential: the current inverse precedes \(H(v)\). At degree \(r\), its finite coefficient is

\[
\mathcal H_r
=\sum_{k=0}^r(-\xi)^k
\sum_{\substack{\ell_1,\ldots,\ell_k\ge1\\
\ell_1+\cdots+\ell_k\le r}}
J_{\ell_1}(u)\cdots J_{\ell_k}(u)
M_{h_{r-\ell_1-\cdots-\ell_k}}.
\tag{22}
\]

For \(k=0\) the inner expression is \(M_{h_r}\). The number of index lists for a given \(k\) is \(\binom rk\), so

\[
\operatorname{mass}_\rho(\mathcal H_r)
\le\sum_{k=0}^r\rho^k\binom rk
=(1+\rho)^r.
\]

This treats a long-row source directly. Ordinary Jacobi–Trudi applied to the commuting \(\mathcal H_r\) gives the same Schur dressing as (18), now using a determinant of size \(\ell(\alpha)\). Its exact nonzero-term count is
\(\prod_{i=1}^{\ell(\alpha)}\min(i,\alpha_i+1)\le2^b\),
so either determinant representation gives the same exponential bound.

## Finite cyclic consequence

Let \(L\) be the symmetric-function degree operator, let \(h\) be a formal thermal variable distinct from the complete symmetric functions \(h_r\), and take \(|\alpha|=|\beta|=r>0\). Set

\[
T_{\alpha\beta}
=\operatorname{Tr}\!\left(
h^L M_{s_\alpha}s_\beta^\perp\widetilde R_\xi
\right).
\]

Degreewise cyclicity and \(h^LM_{s_\alpha}=h^rM_{s_\alpha}h^L\) give

\[
T_{\alpha\beta}
=h^r\operatorname{Tr}\!\left(
h^L s_\beta^\perp\widetilde R_\xi M_{s_\alpha}
\right).
\]

Insert (19) and the Schur skewing identity
\(s_\beta^\perp M_{s_\alpha}
=\sum_\rho M_{s_{\alpha/\rho}}s_{\beta/\rho}^\perp\).
The result is

\[
\boxed{
\begin{aligned}
(1-h^r)T_{\alpha\beta}
={}&h^r\sum_{\rho\ne\varnothing}
\operatorname{Tr}\!\left(
h^L M_{s_{\alpha/\rho}}s_{\beta/\rho}^\perp
\widetilde R_\xi
\right)\\
&+h^r\operatorname{Tr}\!\left(
h^L s_\beta^\perp\Delta_\alpha\widetilde R_\xi
\right).
\end{aligned}
}
\tag{23}
\]

The skew sum is finite, and the second term is the finite current-source determinant above. This is a formal trace identity; its analytic convergence requires a separate estimate.

## Adjoint pairing

The adjoint Schur source can be commuted through a finite current product without an additional \(u\)-dependent coefficient. The creation part of each \(V_u(z)\) is \(H(zX)\), while all its annihilation exponentials commute with Schur adjoints. Thus

\[
\boxed{
s_\beta^\perp V_u(z_1)\cdots V_u(z_k)
=\sum_{\gamma\subseteq\beta}
s_{\beta/\gamma}[z_1+\cdots+z_k]\,
V_u(z_1)\cdots V_u(z_k)s_\gamma^\perp.
}
\tag{24}
\]

For the elementary adjoint generating series
\(E^\perp(w)=\sum_{r\ge0}e_r^\perp w^r\),
this specializes to

\[
E^\perp(w)V_u(z)
=(1+wz)V_u(z)E^\perp(w),
\qquad
e_r^\perp J_\ell(u)
=J_\ell(u)e_r^\perp+J_{\ell-1}(u)e_{r-1}^\perp.
\tag{25}
\]

These identities retain current products but can introduce zero or negative current indices after contraction. They therefore do not by themselves close or bound the remaining current traces.

The first complete adjoint crossing nevertheless has an exponential coefficient bound. Let \(b=|\beta|\), let \(f^\beta\) be the number of standard tableaux of shape \(\beta\), and suppose \(0\le k\le b\). Since skew Schur polynomials have nonnegative coefficients, their total coefficient weight in (24) is

\[
\boxed{
\sum_{\gamma\subseteq\beta}s_{\beta/\gamma}[1^k]
\le f^\beta\binom{b+k}{b}
\le f^\beta4^b.
}
\tag{26}
\]

For \(k\ge1\), standardization of a semistandard tableau of skew size \(r=b-|\gamma|\) records a standard skew tableau and a weakly increasing sequence of \(r\) entries in \(\{1,\ldots,k\}\). Hence

\[
s_{\beta/\gamma}[1^k]
\le f^{\beta/\gamma}\binom{r+k-1}{r}.
\]

The tableau branching identity is

\[
f^\beta
=\sum_{\substack{\gamma\subseteq\beta\\|\gamma|=b-r}}
f^\gamma f^{\beta/\gamma}.
\]

Since \(f^\gamma\ge1\), the sum of \(f^{\beta/\gamma}\) at each fixed \(r\) is at most \(f^\beta\). Summing the previous bound over \(r=0,\ldots,b\) and applying the hockey-stick identity gives the first inequality in (26). The second follows from \(k\le b\) and \(\binom{2b}{b}\le4^b\). For \(k=0\), only \(\gamma=\beta\) survives, and the bound is immediate.

Thus the entire first adjoint/current crossing costs at most a dimension factor \(f^\beta\) times a universal exponential in the source size, independently of \(u\). This coefficient bound assigns no norm to the remaining current words and supplies no analytic estimate of their traces.

## Remaining estimate

The dressing reduces a source of size \(b\) to exponentially many weighted current words whose total positive current degree is at most \(b\), while retaining the full Ward cancellation. It does not yet control traces of these words uniformly in the unbounded external homogeneous degree. In particular, the annihilation sum in \(J_\ell(u)=\sum_{j\ge0}u^jB_{\ell+j}h_j^\perp\) truncates according to that external degree, not according to \(b\).

An all-tail analytic bound therefore still requires a uniform estimate of the paired current correlations appearing in (23), with exponential cost in \(b\). The finite determinant, its coefficient mass bound, and polynomial continuation alone do not establish such an estimate or the original entropy proposition.
