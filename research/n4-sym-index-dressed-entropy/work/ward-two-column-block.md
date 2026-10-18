# Uniform Ward bound on the two-column block

This note proves an arbitrary-order bound on a complete invariant sector of the Ward resolvent. Every Schur matrix entry between partitions with at most two columns has a single radius-dependent prefactor and a base independent of the two Macdonald radii. The estimate retains the full grand variable. It does not yet bound the full character trace in [ward-physical-character.md](ward-physical-character.md).

## Statement

Write $a=qu$, and let the Ward operator be diagonal on the modified Macdonald basis:

\[
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^ju^i}{1-a\xi q^ju^i},
\tag{1}
\]

where cell coordinates start at zero. Let $\mathsf T p_m=p_m/(1-u^{-m})$, and put $\widehat{\mathsf R}_\xi=\mathsf T^{-1}\mathsf R_\xi\mathsf T$. Its eigenvectors are the ordinary Macdonald polynomials $P_\lambda(q,u^{-1})$. This diagonal change in the power basis commutes with every Kronecker character operator $\mathsf K_\mu$.

For a fixed degree $d$, set

\[
\lambda_j=(2^j,1^{d-2j}),
\qquad 0\le j\le\lfloor d/2\rfloor.
\tag{2}
\]

The span of $s_{\lambda_j}$ is invariant. For $0<\rho\le1/4$, $0\le Q\le1$, and $0\le U<1$, there is a finite $A(\rho,U)$, independent of $Q,d,i,j$, such that

\[
\boxed{
\left\|[s_{\lambda_i}]
\widehat{\mathsf R}_\xi s_{\lambda_j}\right\|_{\rho,Q,U}
\le A(\rho,U)(1+16\rho)^{j-i}
\quad(0\le i\le j).
}
\tag{3}
\]

Entries with $i>j$ vanish. The norm is the joint coefficient Wiener norm in $(\xi,q,u)$. The prefactor is allowed to diverge as $U\uparrow1$. In particular the estimate has no degree cost other than the actual distance $j-i$ inside this sector.

## Spectral matrix

The usual modified-Macdonald vertex operator is

\[
\mathscr D_0F[X]
=[z^0]\Omega[-zX]F[X+(1-q)(1-u)/z],
\qquad
\mathscr D_0\widetilde H_\lambda
=(1-(1-q)(1-u)B_\lambda)\widetilde H_\lambda,
\tag{4}
\]

with $B_\lambda=\sum_{(i,j)\in\lambda}q^ju^i$. These are the conventions used in [ward-character-test.md](ward-character-test.md). Conjugation gives the exact formula

\[
\widehat{\mathscr D}_0F[X]
=[z^0]\Omega[(u^{-1}-1)zX]
F[X-u(1-q)/z].
\tag{5}
\]

The apparent negative powers of $u$ will cancel in the invariant sector. Define $E(v)=\Omega[-vX]=\sum_{n\ge0}(-v)^ne_n[X]$. The shift factor in (5) is

\[
\frac{1-quv/z}{1-uv/z}
\frac{1-quw/z}{1-uw/z}.
\]

Its partial-fraction expansion and the constant-term operation yield

\[
\begin{aligned}
\widehat{\mathscr D}_0(E(v)E(w))
={}&q^2E(v)E(w)\\
&+(1-q)\left(
\frac{v-qw}{v-w}E(uv)E(w)
+\frac{qv-w}{v-w}E(v)E(uw)
\right).
\end{aligned}
\tag{6}
\]

The quotient at $v=w$ is interpreted polynomially. Consequently

\[
\mathsf L=\frac{\widehat{\mathscr D}_0-q^2I}{1-q}
\tag{7}
\]

acts on this sector without a pole at $q=1$. The dual Cauchy identity is

\[
E(v)E(w)
=\sum_{d\ge0}(-1)^d
\sum_{j=0}^{\lfloor d/2\rfloor}
s_{\lambda_j}[X]s_{(d-j,j)}[v,w].
\tag{8}
\]

Thus the Schur matrix of $\mathsf L$ is the transpose of the matrix of

\[
\mathcal L
=\frac{v-qw}{v-w}T_{u,v}
+\frac{qv-w}{v-w}T_{u,w}
\tag{9}
\]

on two-variable Schur polynomials. Here $T_{u,v}$ replaces $v$ by $uv$.

For completeness, using $s_{(d-j,j)}=(vw)^jh_{d-2j}(v,w)$ gives

\[
\mathcal Ls_{(d-j,j)}
=X_js_{(d-j,j)}
+(1-qu)\sum_{\ell>j}
\bigl(u^{d-\ell}-u^{\ell-1}\bigr)s_{(d-\ell,\ell)},
\quad
X_j=qu^j+u^{d-j}.
\tag{10}
\]

Indeed, the coefficient of $(vw)^rh_{n-2r}$ in $\mathcal Lh_n$ is the difference of two consecutive monomial coefficients, namely $(1-qu)(u^{n-r}-u^{r-1})$ for $r\ge1$. Transposing (10) proves

\[
\boxed{
L_{jj}=X_j,
\qquad
L_{ij}=(1-qu)\bigl(u^{d-j}-u^{j-1}\bigr)
\quad(i<j).
}
\tag{11}
\]

Every strict upper-triangular entry therefore has Wiener norm at most $4$, and $\|X_j\|_{Q,U}\le2$. The eigenvalue calculation agrees directly with (4):

\[
1-(1-q)(1-u)B_{\lambda_j}
=q^2+(1-q)X_j.
\tag{12}
\]

## One analytic function for every eigenvalue

Use $(b;u)_n=\prod_{r=0}^{n-1}(1-bu^r)$. Formula (1) on (2) is

\[
R_j
=\frac{(\xi;u)_{d-j}(q\xi;u)_j}
{(a\xi;u)_{d-j}(aq\xi;u)_j}.
\tag{13}
\]

Put $c=qu^d$ and

\[
C=
\frac{(\xi;u)_\infty(q\xi;u)_\infty}
{(a\xi;u)_\infty(aq\xi;u)_\infty},
\qquad
f(z)=\prod_{n\ge0}
\frac{1-a\xi u^nz+a^2\xi^2u^{2n}c}
{1-\xi u^nz+\xi^2u^{2n}c}.
\tag{14}
\]

Since $X_j=qu^j+u^{d-j}$ and $c=(qu^j)u^{d-j}$, the two factors at each $n$ give exactly

\[
R_j=Cf(X_j).
\tag{15}
\]

For generic parameters the triangular matrix has distinct eigenvalues, hence

\[
\widehat{\mathsf R}_\xi\big|_{\operatorname{span}\{s_{\lambda_j}\}}
=Cf(\mathsf L).
\tag{16}
\]

The right side is defined by the holomorphic functional calculus below. Equality extends through every node collision by analytic continuation. In particular factors such as $q-u^{d-j-\ell}$ never require a separate norm estimate.

## Wiener estimate

Set

\[
R=2+\frac1{4\rho},
\qquad \delta=R-2=\frac1{4\rho},
\qquad b=\rho R=\frac14+2\rho.
\tag{17}
\]

For $0<\rho\le1/4$, $b+\rho^2\le13/16<1$. The following explicit product is finite:

\[
A_0(\rho,U)
=\prod_{n\ge0}
\left(\frac{1+\rho U^n}{1-\rho U^n}\right)^2
\frac{1+bU^n+\rho^2U^{2n}}
{1-bU^n-\rho^2U^{2n}}.
\tag{18}
\]

Direct geometric-series estimates in (14) prove

\[
\|C\|_{\rho,Q,U}
\sup_{|z|=R}\|f(z)\|_{\rho,Q,U}
\le A_0(\rho,U).
\tag{20}
\]

For any list of nodes $X_{i_0},\ldots,X_{i_r}$, including coincident nodes, the contour formula for the divided difference gives

\[
\left\|C f[X_{i_0},\ldots,X_{i_r}]\right\|
\le \frac{R A_0}{\delta^{r+1}}.
\tag{21}
\]

This argument works directly in the coefficient Wiener algebra: $\|(z-X_j)^{-1}\|\le1/(R-2)$ on the contour. A finite triangular matrix needs no degree-independent matrix norm for its functional calculus.

For $i<j$, the standard triangular path expansion is

\[
[f(\mathsf L)]_{ij}
=\sum_{i=i_0<i_1<\cdots<i_r=j}
\left(\prod_{\alpha=1}^rL_{i_{\alpha-1},i_\alpha}\right)
f[X_{i_0},\ldots,X_{i_r}].
\tag{22}
\]

It follows either by expanding the strictly triangular part of $(zI-\mathsf L)^{-1}$, which is a finite expansion, or by induction. There are $\binom{j-i-1}{r-1}$ paths of length $r$. Combining (11), (21), and (22), and writing $k=j-i\ge1$, gives

\[
\begin{aligned}
\left\|[Cf(\mathsf L)]_{ij}\right\|
&\le \frac{R A_0}{\delta}
\sum_{r=1}^k\binom{k-1}{r-1}(4/\delta)^r\\
&=(1+8\rho)A_0\,16\rho(1+16\rho)^{k-1}\\
&\le (1+8\rho)A_0(1+16\rho)^k.
\end{aligned}
\tag{23}
\]

The same final bound for $k=0$ follows from (21). Thus (3) holds with $A=(1+8\rho)A_0$.

## Character interface

For the one-step sector $j=1,i=0$, let $\eta=(1^{d-1})$ and $w=u^{d-1}$. Formula (22) reduces to

\[
[s_{(1^d)}]\widehat{\mathsf R}_\xi s_{(2,1^{d-2})}
=-\frac{[d-1]_u(1-qu)^2\xi R_\eta}
{(1-qu\xi q)(1-qu\xi w)}.
\tag{24}
\]

This is the exact cancellation of the apparent pole at $q=u^{d-1}$, now extended by (23) to every order in the whole two-column block.

The block is particularly relevant to near-row characters because $\mathsf K_\mu e_d=s_{\mu'}$. For $\mu=(d-k,k)$ this lands at $s_{\lambda_k}$. However, the full trace $\operatorname{Tr}(\mathsf K_\mu\widehat{\mathsf R}_\xi)$ contains contributions from every partition. The two-column invariant sector does not exhaust it, and (3) is not a proof of the global tail bound hypothesized in [ward-physical-character.md](ward-physical-character.md).

The new mechanism is the use of one bounded triangular spectral matrix and one analytic scalar function before taking norms. It avoids estimates on separate eigenprojectors and permits all spectral collisions. Extending this mechanism to general shape sectors, or assembling it into the complete character trace, remains open.
