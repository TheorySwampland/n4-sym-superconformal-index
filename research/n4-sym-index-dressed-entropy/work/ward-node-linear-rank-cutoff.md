# Linear rank cutoff for the complete node source

Date: 2026-10-20. For each fixed strict bidisk in the two tangential parameters, the positive-degree part of the normalized node source decays exponentially in native rank once rank exceeds a constant times source degree. The estimate controls the full Schur matrix in a dimension-weighted joint Taylor coefficient norm. It also implies exponential convergence of the original source matrix to its stable scalar identity in this range. The proof below is complete at the level of the stated input identities and awaits independent review. It leaves the critical regime \(N\asymp\sqrt r\) open.

## Statement

Use the original node convention from [the finite source recursion](ward-node-source-recursion.md):

\[
\begin{aligned}
P_N(F,G;q,u)
&=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right],\\
\Phi_N(F,G;q,u)
&=\operatorname{Exp}[-FG]P_N(F,G;q,u).
\end{aligned}
\tag{1}
\]

The alphabets in this note are stable symmetric-function alphabets. Write their bidegree-\((r,r)\) components as

\[
\Phi_{N,r}
=\sum_{\alpha,\beta\vdash r}
(\Phi_{N,r})_{\alpha\beta}(q,u)
s_\alpha(F)s_\beta(G),
\tag{2}
\]

and similarly for \(P_{N,r}\). Let \(f^\alpha=\dim[\alpha]\), the dimension of the irreducible symmetric-group representation labelled by \(\alpha\). For a scalar series \(h=\sum_{i,j\ge0}h_{ij}q^iu^j\), put

\[
\|h\|_{Q,U}=\sum_{i,j\ge0}|h_{ij}|Q^iU^j.
\]

The dimension-weighted source norm and the operator norm of the entrywise joint coefficient majorant are

\[
\begin{aligned}
\|T\|_{\dim\otimes\dim;Q,U}
&=\sum_{\alpha,\beta\vdash r}
f^\alpha f^\beta\,
\|T_{\alpha\beta}\|_{Q,U},\\
\|T\|_{\mathrm{op};Q,U}
&=\|\mathfrak M_{Q,U}(T)\|_{\mathrm{op}(\Lambda_r)},
\qquad
\mathfrak M_{Q,U}(T)_{\alpha\beta}
=\|T_{\alpha\beta}\|_{Q,U}.
\end{aligned}
\tag{3}
\]

Here \(\Lambda_r\) has the Hall inner product, with the Schur basis orthonormal. In particular,
\(\|T\|_{\mathrm{op};Q,U}\le\|T\|_{\dim\otimes\dim;Q,U}\).

**Theorem.** Fix \(0\le Q,U<1\). There are constants \(A,c,K>0\), depending only on \(Q,U\), such that

\[
\boxed{
\|\Phi_{N,r}\|_{\dim\otimes\dim;Q,U}
\le A e^{-cN},
\qquad r\ge1,\quad N\ge Kr.
}
\tag{4}
\]

There are also constants \(A',c',K'>0\), depending only on the same radii, for which

\[
\boxed{
\|P_{N,r}-Z_\infty I_{\Lambda_r}\|_{\mathrm{op};Q,U}
\le A'e^{-c'N},
\qquad r\ge1,\quad N\ge K'r,
}
\tag{5}
\]

where

\[
Z_\infty(q,u)
=\prod_{m\ge1}\frac1{(1-q^m)(1-u^m)}.
\tag{6}
\]

The estimate (4) excludes the vacuum \(r=0\), whose nonzero limit is \(Z_\infty\). Neither constant in (4) depends on alphabet size or the partition labels.

## Spectral input

The exact dual Macdonald expansion from [the finite source recursion](ward-node-source-recursion.md#dual-macdonald-kernel) gives

\[
\Phi_{N,r}
=(-1)^r\sum_{\lambda\vdash r}
a_{N,\lambda}(q,u)
P_\lambda(F;q,u^{-1})
P_{\lambda'}(G;u^{-1},q),
\tag{7}
\]

with

\[
\sum_{N\ge0}\xi^Na_{N,\lambda}
=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}
     {1-\xi q^ju^i}.
\tag{8}
\]

The external sign in (7) is part of the source identity. It will disappear only after taking absolute values.

Let \(D=D(\lambda)\) be the Durfee side. The [boundary product estimate](ward-node-boundary-eigenvalue.md#boundary-and-durfee-rank-decay) states that for \(0<R,S<1\) and nonempty \(\lambda\),

\[
\|a_{N,\lambda}\|_{R,S}
\le \mathcal B(\sqrt R,\sqrt S)
\max(R,S)^{ND/2},
\tag{9}
\]

where

\[
\mathcal B(R,S)
=\prod_{\substack{a,b\ge0\\a+b>0}}
(1-R^aS^b)^{-1}<\infty.
\tag{10}
\]

This bound uses the complete eigenvalue, including the vacuum grand factor in (8). Its joint Taylor coefficients are nonnegative.

Each Schur coefficient of the complete source (2) is holomorphic on \(|q|,|u|<1\), by the [finite source pole theorem](ward-node-finite-source-pole.md). One may recover any fixed stable coefficient using sufficiently many finite alphabet letters. The apparent mixed poles of individual terms in (7) cancel in the complete finite sum. We use holomorphy only after summing that expression.

## Modified Macdonald numerator

The modified Macdonald polynomial is

\[
\widetilde H_\lambda[X;q,u]
=u^{n(\lambda)}
c_\lambda(q,u^{-1})
P_\lambda\!\left[\frac{X}{1-u^{-1}};q,u^{-1}\right],
\qquad
c_\lambda(q,t)
=\prod_{s\in\lambda}(1-q^{a(s)}t^{\ell(s)+1}).
\tag{11}
\]

Here \(a(s)\) and \(\ell(s)\) are the arm and leg lengths. Since

\[
c_\lambda(q,u^{-1})
=u^{-n(\lambda)-r}
\prod_{s\in\lambda}
(u^{\ell(s)+1}-q^{a(s)}),
\]

substitution of \(X=(u-1)F\) into (11) and homogeneity give

\[
P_\lambda(F;q,u^{-1})
=
\frac{\widetilde H_\lambda[(u-1)F;q,u]}
{\displaystyle\prod_{s\in\lambda}
(u^{\ell(s)+1}-q^{a(s)})}.
\tag{12}
\]

Ordinary Macdonald polynomials are unchanged by simultaneous parameter inversion. Combining
\(P_{\lambda'}(G;u^{-1},q)=P_{\lambda'}(G;u,q^{-1})\)
with
\(\widetilde H_{\lambda'}[G;u,q]=\widetilde H_\lambda[G;q,u]\)
gives the second identity

\[
P_{\lambda'}(G;u^{-1},q)
=
\frac{\widetilde H_\lambda[(q-1)G;q,u]}
{\displaystyle\prod_{s\in\lambda}
(q^{a(s)+1}-u^{\ell(s)})}.
\tag{13}
\]

Thus the product of the two ordinary Macdonald functions in (7) is

\[
\frac{
\widetilde H_\lambda[(u-1)F;q,u]\,
\widetilde H_\lambda[(q-1)G;q,u]
}{w_\lambda(q,u)},
\qquad
w_\lambda
=\prod_{s\in\lambda}
(u^{\ell(s)+1}-q^{a(s)})
(q^{a(s)+1}-u^{\ell(s)}).
\tag{14}
\]

We next bound the numerator uniformly in \(\lambda\). For a homogeneous symmetric function \(h=\sum_\alpha h_\alpha s_\alpha\), use the one-alphabet norm
\(\|h\|_{\dim;R,S}=\sum_\alpha f^\alpha\|h_\alpha\|_{R,S}\).
The Garsia–Haiman module is the span of all derivatives of the lattice determinant \(\Delta_\lambda\) in \(r\) variables of each of two kinds. Its bigraded Frobenius characteristic is \(\widetilde H_\lambda\). This is Haiman's representation-theoretic form of Macdonald positivity; see [Haiman, “Hilbert schemes, polygraphs, and the Macdonald positivity conjecture”](https://arxiv.org/abs/math/0010246) and the explicit derivative-module formulation in [Garsia–Haglund, “A New Recursion in the Theory of Macdonald Polynomials,” introduction](https://www2.math.upenn.edu/~jhaglund/preprints/garsiarec.pdf).

As a bigraded subspace of the polynomial ring in these \(2r\) variables, the module has bidegree-\((i,j)\) dimension at most

\[
\binom{i+r-1}{r-1}\binom{j+r-1}{r-1}.
\]

Its Schur coefficients have nonnegative Taylor coefficients. Consequently the dimension-weighted Schur norm equals its bigraded Hilbert series, and the ambient polynomial ring gives

\[
\boxed{
\|\widetilde H_\lambda\|_{\dim;R,S}
\le [(1-R)(1-S)]^{-r}.
}
\tag{15}
\]

This deduction uses strict parameter radii and does not replace the Hilbert series by the total module dimension \(r!\).

For completeness, the source substitution has the elementary bound

\[
\|s_\alpha[(1-v)X]\|_{\dim;V}
\le (1+V)^r f^\alpha,
\qquad \alpha\vdash r,\quad |v|\text{ weighted at }V.
\tag{16}
\]

Indeed, the addition rule and plethystic negation give

\[
s_\alpha[(1-v)X]
=\sum_{k=0}^r
\sum_{\substack{\beta\vdash r-k\\\delta\vdash k}}
c^\alpha_{\beta\delta}(-v)^k
s_\beta(X)s_{\delta'}(X).
\tag{17}
\]

Induction of symmetric-group representations gives

\[
\sum_{\eta\vdash r}
c^\eta_{\beta,\delta'}f^\eta
=\binom rk f^\beta f^\delta,
\]

while restriction of \([\alpha]\) to
\(\mathfrak S_{r-k}\times\mathfrak S_k\) gives

\[
\sum_{\beta,\delta}
c^\alpha_{\beta\delta}f^\beta f^\delta=f^\alpha
\]

for each fixed \(k\). Taking the dimension norm in (17) proves (16). The same bound holds with \(v-1\) in place of \(1-v\), because
\(s_\alpha[-X]=(-1)^r s_{\alpha'}[X]\)
and \(f^{\alpha'}=f^\alpha\).

Applying (16) to the Schur expansion in (15), and using the triangle inequality in the shared parameters \(q,u\), yields

\[
\left\|
\widetilde H_\lambda[(u-1)F;q,u]\,
\widetilde H_\lambda[(q-1)G;q,u]
\right\|_{\dim\otimes\dim;R,S}
\le C_0(R,S)^r,
\tag{18}
\]

where

\[
C_0(R,S)
=\frac{(1+R)(1+S)}
{(1-R)^2(1-S)^2}.
\tag{19}
\]

In particular, (18) bounds the pointwise dimension-weighted source norm everywhere on \(|q|=R,\ |u|=S\).

## Nonresonant outer torus

Choose radii

\[
Q<Q_*<1,\qquad U<U_*<1
\tag{20}
\]

such that, with
\(\alpha=-\log Q_*\) and \(\beta=-\log U_*\),
the ratio \(\alpha/\beta\) is a positive quadratic irrational. Such a choice is possible in any strict outer rectangle because quadratic irrationals are dense in the positive real numbers.

There is a constant \(c_{\mathrm D}>0\) such that

\[
|\alpha a-\beta b|
\ge \frac{c_{\mathrm D}}{a+b},
\qquad a,b\ge1.
\tag{21}
\]

Here is a direct proof. Write \(\theta=\alpha/\beta\), and let \(f\in\mathbb Z[x]\) be an irreducible quadratic polynomial with \(f(\theta)=0\). For rational \(b/a\), \(f(b/a)\ne0\) and
\(|f(b/a)|\ge a^{-2}\).
On \(|b/a-\theta|\le1\), the mean value theorem and a bound for \(|f'|\) on this interval imply
\(|b/a-\theta|\ge c_0a^{-2}\).
Outside that interval the same lower bound holds after decreasing \(c_0\). Hence
\(|\alpha a-\beta b|\ge\beta c_0/a\),
which implies (21).

We claim that on the entire torus \(|q|=Q_*,|u|=U_*\),

\[
\boxed{
|q^a-u^b|^{-1}
\le \exp\!\bigl(C[1+\min(a,b)]\bigr),
\qquad a,b\ge0,\quad a+b>0,
}
\tag{22}
\]

for a constant \(C\) depending only on the chosen outer radii.

If \(a=0,b\ge1\), the reverse triangle inequality bounds the inverse by \((1-U_*)^{-1}\). If \(b=0,a\ge1\), it bounds the inverse by \((1-Q_*)^{-1}\). These are covered by enlarging \(C\).

For \(a,b\ge1\), put \(d=|\alpha a-\beta b|\). Again by the reverse triangle inequality,

\[
|q^a-u^b|
\ge |Q_*^a-U_*^b|
=e^{-\min(\alpha a,\beta b)}(1-e^{-d}).
\tag{23}
\]

The first inverse factor is at most
\(\exp(\max(\alpha,\beta)\min(a,b))\).
If \(d\ge1\), the second inverse factor is bounded by \((1-e^{-1})^{-1}\), which proves (22) in that case.

If \(d<1\), the inequalities
\(\beta b<\alpha a+1\) and \(\alpha a<\beta b+1\) give

\[
a+b\le C_2(1+\min(a,b)).
\]

Moreover \(1-e^{-d}\ge d/2\) for \(0<d<1\), so (21) bounds the second inverse factor in (23) by
\(2(a+b)/c_{\mathrm D}\).
Its logarithm is at most a constant times \(1+\min(a,b)\). This proves (22), including its uniformity in both angular variables.

## Hook denominator

For a partition \(\lambda\vdash r\) of Durfee side \(D\ge1\),

\[
\sum_{s\in\lambda}\min(a(s),\ell(s))\le2rD.
\tag{24}
\]

To prove this, split the cells into the first \(D\) rows and all lower rows. In the first part, use \(\min(a,\ell)\le\ell\). Summing these legs counts each cell below them at most \(D\) times, so the contribution is at most \(Dr\). Every row below the first \(D\) has length at most \(D\), and hence \(a\le D-1\) there. Its contribution is also at most \(Dr\).

Apply (22) to both factors per cell in (14). Since

\[
\min(a,\ell+1)+\min(a+1,\ell)
\le 2\min(a,\ell)+2,
\]

we obtain on the outer torus

\[
\begin{aligned}
\log|w_\lambda(q,u)|^{-1}
&\le
C\sum_{s\in\lambda}
\left[
2+\min(a(s),\ell(s)+1)
+\min(a(s)+1,\ell(s))
\right]\\
&\le C(4r+4rD)
\le8CrD.
\end{aligned}
\tag{25}
\]

In particular,

\[
|w_\lambda(q,u)|^{-1}\le e^{8CrD}.
\tag{26}
\]

The Diophantine choice controls all individual denominators on this torus. It does not assert that individual spectral summands are holomorphic inside it.

## Complete source estimate

Set

\[
M_*=\max(Q_*,U_*),\qquad
\gamma=-\tfrac12\log M_*>0,\qquad
B_*=\mathcal B(\sqrt{Q_*},\sqrt{U_*}),
\]

and let

\[
C_1=8C+\log C_0(Q_*,U_*).
\]

Combining (9), (18), and (26), the pointwise dimension-weighted norm of the \(\lambda\)-summand in (7) is at most

\[
B_*\exp(-\gamma ND+8CrD)C_0(Q_*,U_*)^r
\le B_*\exp[-D(\gamma N-C_1r)].
\tag{27}
\]

The number \(p(r)\) of partitions of \(r\ge1\) is at most \(2^r\), for example by comparison with compositions. Choose

\[
K\ge\max\left\{1,\frac{2(C_1+\log2)}{\gamma}\right\}.
\tag{28}
\]

When \(N\ge Kr\), we have
\(\gamma N-C_1r\ge\gamma N/2+r\log2\).
Since every \(\lambda\vdash r\) has \(D\ge1\), summing (27) proves

\[
\sup_{\substack{|q|=Q_*\\|u|=U_*}}
\sum_{\alpha,\beta\vdash r}
f^\alpha f^\beta
|(\Phi_{N,r})_{\alpha\beta}(q,u)|
\le B_*e^{-\gamma N/2}.
\tag{29}
\]

We now transfer from the outer torus to the joint Taylor coefficient norm at \(Q,U\). For each coefficient of the complete source, the two-variable Cauchy formula gives

\[
\begin{aligned}
&\sum_{\alpha,\beta\vdash r}
f^\alpha f^\beta
\bigl|[q^iu^j](\Phi_{N,r})_{\alpha\beta}\bigr|\\
&\qquad\le
Q_*^{-i}U_*^{-j}
\frac1{(2\pi)^2}
\int_0^{2\pi}\!\!\int_0^{2\pi}
\sum_{\alpha,\beta\vdash r}
f^\alpha f^\beta
\left|(\Phi_{N,r})_{\alpha\beta}
(Q_*e^{it},U_*e^{is})\right|
\,dt\,ds.
\end{aligned}
\tag{30}
\]

The sum is finite at each source degree. Multiplying by \(Q^iU^j\), summing \(i,j\ge0\), and using (29) yields

\[
\|\Phi_{N,r}\|_{\dim\otimes\dim;Q,U}
\le
\frac{B_*}
{(1-Q/Q_*)(1-U/U_*)}\,
e^{-\gamma N/2}.
\tag{31}
\]

This proves (4) with \(c=\gamma/2\) and the displayed prefactor as \(A\). Applying Cauchy's formula to the complete source is essential: the mixed poles of its individual Macdonald summands lie inside the outer torus and are removable only after summation.

## Original source corollary

Write

\[
B_N(q,u)=\Phi_{N,0}(q,u)=a_{N,\varnothing}(q,u).
\tag{32}
\]

Since \(P_N=\operatorname{Exp}[FG]\Phi_N\), the degree-\(r\) matrix satisfies

\[
P_{N,r}
=B_NI_{\Lambda_r}
+\sum_{s=1}^r
\sum_{\alpha,\beta\vdash s}
(\Phi_{N,s})_{\alpha\beta}\,
M_\alpha M_\beta^\perp\big|_{\Lambda_r},
\tag{33}
\]

where \(M_\alpha\) is multiplication by \(s_\alpha\) and \(M_\beta^\perp\) is its Hall adjoint.

For \(\alpha\vdash s\), the multiplication map
\(M_\alpha:\Lambda_{r-s}\to\Lambda_r\)
has norm at most \(\binom rs^{1/2}\). To see this, use the orthogonal change of basis between Schur functions and normalized power sums:

\[
\sum_{\alpha\vdash s}M_\alpha M_\alpha^\perp
=\sum_{\mu\vdash s}\frac1{z_\mu}M_{p_\mu}M_{p_\mu}^\perp.
\tag{34}
\]

On a power sum \(p_\nu\), \(\nu\vdash r\), the right side has eigenvalue

\[
\sum_{\substack{\mu\subseteq\nu\\|\mu|=s}}
\prod_{k\ge1}\binom{m_k(\nu)}{m_k(\mu)}.
\tag{35}
\]

This counts choices of cycles of total size \(s\) in a permutation of cycle type \(\nu\). Each is a subset of \(s\) elements, so (35) is at most \(\binom rs\). Every summand on the left of (34) is positive, proving the asserted norm bound. Therefore

\[
\|M_\alpha M_\beta^\perp\|_{\mathrm{op}(\Lambda_r)}
\le\binom rs.
\]

The Schur matrix of \(M_\alpha M_\beta^\perp\) has nonnegative entries, by the Littlewood–Richardson rule. Taking the entrywise joint coefficient majorant in (33) therefore gives

\[
\mathfrak M_{Q,U}(P_{N,r}-B_NI)
\le
\sum_{s=1}^r
\sum_{\alpha,\beta\vdash s}
\|(\Phi_{N,s})_{\alpha\beta}\|_{Q,U}
M_\alpha M_\beta^\perp
\]

entrywise. Operator norm is monotone under entrywise comparison of nonnegative matrices. Applying the preceding multiplication bound, using \(f^\alpha,f^\beta\ge1\), and then applying (4) for every \(1\le s\le r\) gives

\[
\boxed{
\|P_{N,r}-B_NI_{\Lambda_r}\|_{\mathrm{op};Q,U}
\le A(2^r-1)e^{-cN},
\qquad N\ge Kr.
}
\tag{36}
\]

The vacuum grand series is

\[
\sum_{N\ge0}\xi^NB_N
=\frac1{1-\xi}
\prod_{m\ge1}
\frac1{(1-\xi q^m)(1-\xi u^m)}.
\tag{37}
\]

Thus \(B_N\) counts pairs of positive-part partitions whose combined length is at most \(N\), whereas \(Z_\infty\) counts every such pair. In particular \(Z_\infty-B_N\) has nonnegative coefficients. For any
\(\max(Q,U)<\theta<1\), every omitted pair has total degree at least \(N+1\), giving

\[
\|Z_\infty-B_N\|_{Q,U}
\le
\theta^{N+1}Z_\infty(Q/\theta,U/\theta).
\tag{38}
\]

Choose
\[
K'\ge\max\{K,2\log2/c\}.
\]
For \(N\ge K'r\), the right side of (36) is at most \(Ae^{-cN/2}\). Combining it with (38) proves (5), for example with
\[
c'=\min\{c/2,-\log\theta\},\qquad
A'=A+Z_\infty(Q/\theta,U/\theta).
\tag{39}
\]

## Scope

The result controls the full original source, not only eigenvalues or a fixed Schur label, throughout the linear range \(N\ge K'r\). It complements [labelwise coefficient stability](ward-node-label-stability.md), which gives exact vanishing in a parameter-degree-dependent range.

The denominator estimate costs \(\exp(CrD)\), while the boundary eigenvalue supplies \(\exp(-\gamma ND)\). Their competition is resolved here by \(N\) of order \(r\). It does not resolve the critical range \(N\asymp\sqrt r\), nor does it prove the global source-degree estimate needed for the remaining thin or mixed entropy problem.
