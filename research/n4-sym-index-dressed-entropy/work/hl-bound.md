# Hall–Littlewood trace bound

The Hall–Littlewood expansion gives a positive trace contraction on the real scalar radius. It yields an explicit rank-uniform bound near the scalar boundary, an exact boundary crossover, and a probability description of the rank cutoff. These statements do not control absolute coefficients in the scalar fugacity, because their positivity requires that fugacity to be real.

The exact finite-rank identity used below is [Huang, arXiv:2610.18452v1, Section 2](https://arxiv.org/html/2610.18452v1#S2). The trace-norm estimate and probability bounds are deductions from that identity. They remain subject to the research unit's usual subsequent review.

## Operator

Fix a real scalar parameter \(0<t<1\), and write

\[
f_m=t^m+(1-t^m)g_m.
\]

On symmetric functions, use the positive Hall–Littlewood inner product

\[
\langle p_\rho,p_\sigma\rangle_t
=\delta_{\rho\sigma}n_\rho(t),
\qquad
n_\rho(t)=z_\rho\prod_{i=1}^{\ell(\rho)}(1-t^{\rho_i})^{-1}.
\]

The normalized power sums \(v_\rho=p_\rho/\sqrt{n_\rho}\) and normalized Hall–Littlewood functions \(e_\lambda=\sqrt{b_\lambda(t)}P_\lambda\) are two orthonormal bases. All coefficients are real, so

\[
U_{\lambda\rho}(t)=\langle e_\lambda,v_\rho\rangle_t
\]

is a real orthogonal matrix on each homogeneous degree. The operator

\[
\mathcal T p_\rho=g_\rho p_\rho,
\qquad g_\rho=\prod_i g_{\rho_i},
\]

has Hall–Littlewood diagonal

\[
a_\lambda
=\langle e_\lambda,\mathcal T e_\lambda\rangle_t
=\sum_{\rho\vdash|\lambda|}B_{\lambda\rho}(t)g_\rho,
\qquad B_{\lambda\rho}=U_{\lambda\rho}^2\geq0.
\]

Each degree block of \(B\) has every row sum and column sum equal to one. In particular, each \(a_\lambda\) is a nonnegative linear combination of the monomials \(g_\rho\), and

\[
\sum_\lambda a_\lambda=R(g),
\qquad R(g)=\prod_{m\geq1}(1-g_m)^{-1}.
\]

Define the scalar-normalized \(U(N)\) index

\[
F_N^U(t,g)=(t;t)_N Z_N[f].
\]

The finite-rank identity becomes

\[
F_N^U=\sum_\lambda w_N(\ell(\lambda))a_\lambda,
\qquad
w_N(l)=
\begin{cases}
\displaystyle\prod_{j=N-l+1}^{N}(1-t^j),&0\leq l\leq N,\\
0,&l>N.
\end{cases}
\]

Equivalently, \(F_N^U=\operatorname{Tr}(W_N\mathcal T)\), where \(W_Ne_\lambda=w_N(\ell(\lambda))e_\lambda\). The empty-partition eigenvalue is one. Every nonempty-partition eigenvalue lies in \([0,1-t^N]\).

## Trace estimate

Let \(h_m\geq|g_m|\), with \(0\leq h_m<1\), and assume

\[
R(h)=\prod_{m\geq1}(1-h_m)^{-1}<\infty.
\]

The operator \(\mathcal T\) is then trace class, even for complex \(g_m\), and

\[
\|\mathcal T\|_1=\sum_\rho|g_\rho|\leq R(h).
\]

Let \(P_0\) project onto the empty partition. Since \(W_NP_0=\mathcal TP_0=P_0\), the preceding spectral bound gives

\[
\boxed{
\left|F_N^U(t,g)-1\right|
\leq(1-t^N)\bigl(R(h)-1\bigr)
\leq N(1-t)\bigl(R(h)-1\bigr).}
\]

The proof is either the trace inequality applied to \((W_N-P_0)(\mathcal T-P_0)\), or termwise positivity after replacing \(g_m\) by \(h_m\). There is no requirement that \(N(1-t)\) be small for the inequality itself. The right side tends to zero whenever \(N(1-t)\to0\), provided a single \(h\) works uniformly along the sequence.

This applies to signed physical residual letters in a sufficiently small transverse fugacity chamber. For example, before imposing balance,

\[
g_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

If \(|u|,|v|,|p|,|q|\leq r\), then

\[
|g_m|\leq h_m(r):=
\frac{4r^m+2r^{2m}}{(1-r^m)^2}.
\]

For \(0<r<\sqrt{10}-3\), all \(h_m<1\), they decay geometrically, and \(R(h)<\infty\). This is a sufficient chamber, not a claimed optimal one. For the balanced slice \(q=tuv/p\), it is enough that the four transverse quantities admit the same bound uniformly in the real \(t\)-interval under consideration.

The trace estimate is therefore a genuine cancellation-preserving bound for the physical signed index. Its limitation is the transverse trace-class condition. It does not extend this argument to arbitrary compact transverse chambers with \(|g_1|\geq1\).

## Interacting sector

Put \(G=\sum_{m\geq1}h_m<\infty\). The abelian factor is

\[
Z_1[f]=(1-t)^{-1}e^{A(t,g)},
\qquad A(t,g)=\sum_{m\geq1}\frac{(1-t^m)g_m}{m},
\]

so \(|A|\leq(1-t)G\). The scalar-normalized \(SU(N)\) index is

\[
F_N^{SU}
=\left[\prod_{j=2}^{N}(1-t^j)\right]\mathcal I_{SU(N)}
=e^{-A}F_N^U.
\]

Consequently,

\[
\boxed{
|F_N^{SU}-1|
\leq e^{(1-t)G}
\left[(1-t^N)(R(h)-1)+(1-t)G\right].}
\]

This also gives convergence to one under \(N(1-t)\to0\). It improves the elementary \(N^2(1-t)\) estimate in [scalar-boundary.md](scalar-boundary.md) on the stated transverse chamber. It is complementary to estimates using the scalar determinantal measure, which can cover larger transverse chambers.

## Boundary crossover

Let \(t_N\in(0,1)\) tend to one, and suppose

\[
N(1-t_N)\longrightarrow c\in[0,\infty].
\]

Allow the residual parameters to depend on rank, with \(g_m^{(N)}\to g_m^*\) for each fixed \(m\). Assume a common majorant

\[
|g_m^{(N)}|\leq h_m<1,
\qquad R(h)=\prod_{m\geq1}(1-h_m)^{-1}<\infty.
\]

Put \(\kappa_c=1-e^{-c}\), with \(e^{-\infty}=0\). Then both scalar-normalized indices have the same limit:

\[
\boxed{\displaystyle
\lim_{N\to\infty}F_N^U(t_N,g^{(N)})
=\lim_{N\to\infty}F_N^{SU}(t_N,g^{(N)})
=\prod_{m\geq1}\frac1{1-\kappa_c g_m^*}.}
\]

In particular, the limit is one for \(c=0\), while for \(c=\infty\) it is the stable residual factor \(R(g^*)\). Every finite positive \(c\) gives the displayed interpolation. The product converges absolutely and is nonzero under the common majorant.

The key fixed-degree fact is

\[
U_{\lambda\rho}(t)\longrightarrow\delta_{\lambda\rho},
\qquad B_{\lambda\rho}(t)\longrightarrow\delta_{\lambda\rho}
\quad(t\uparrow1).
\]

Here is a proof that does not require estimates for individual off-diagonal coefficients. Write \(d_\lambda=\prod_{r\geq1}m_r(\lambda)!\). Hall–Littlewood symmetrization at \(t=1\) gives \(P_\lambda(X;1)=m_\lambda(X)\), the monomial symmetric function: every rational symmetrization factor becomes one, and the normalization divides out repeated parts. Expanding \(p_\lambda\) by the ways in which its factors use distinct or coinciding variables gives

\[
m_\lambda
=\frac{p_\lambda}{d_\lambda}
+\text{a linear combination of power sums of smaller length}.
\]

Also, for fixed \(\lambda\),

\[
b_\lambda(t)\sim(1-t)^{\ell(\lambda)}d_\lambda,
\qquad
n_\lambda(t)\sim(1-t)^{-\ell(\lambda)}d_\lambda.
\]

If \([p_\lambda]P_\lambda(t)\) denotes the coefficient in the power-sum basis, then

\[
U_{\lambda\lambda}(t)
=\sqrt{b_\lambda(t)n_\lambda(t)}\,[p_\lambda]P_\lambda(t)
\longrightarrow d_\lambda\,d_\lambda^{-1}=1.
\]

At each fixed degree, \(U(t)\) is a finite real orthogonal matrix. Its row norm is one, so every off-diagonal entry tends to zero. This proves the fixed-degree assertion.

Next, \(t_N^N\to e^{-c}\). For finite \(c\), this follows from \(\log t_N=-(1-t_N)+O((1-t_N)^2)\); for \(c=\infty\), use \(t_N^N\leq e^{-N(1-t_N)}\). Consequently, for every fixed length \(l\),

\[
w_N(l)\longrightarrow\kappa_c^l.
\]

Rearrange the exact finite-rank formula in the power-sum partition label:

\[
F_N^U
=\sum_\rho g_\rho^{(N)}
\underbrace{\sum_{\lambda\vdash|\rho|}
B_{\lambda\rho}(t_N)w_N(\ell(\lambda))}_{v_{N,\rho}}.
\]

For fixed \(\rho\), the inner sum is finite and converges to \(\kappa_c^{\ell(\rho)}\). Its value lies in \([0,1]\) for every rank, so

\[
|g_\rho^{(N)}v_{N,\rho}|\leq h_\rho,
\qquad \sum_\rho h_\rho=R(h)<\infty.
\]

Dominated convergence therefore gives

\[
\lim_NF_N^U
=\sum_\rho\kappa_c^{\ell(\rho)}g_\rho^*
=\prod_{m\geq1}(1-\kappa_c g_m^*)^{-1}.
\]

Finally, the abelian correction obeys \(|A(t_N,g^{(N)})|\leq(1-t_N)\sum_mh_m\to0\), so the same limit holds for \(SU(N)\). This completes the crossover proof. It is an analytic boundary statement with fixed transverse fugacity data, not a simultaneous coefficient asymptotic at transverse order \(N^2\).

### Scalar fluctuation

The same argument describes the scalar ensemble itself without any transverse-majorant hypothesis. Under normalized scalar expectation \(\mathbb E_{N,t_N}\), define, for each fixed positive mode \(m\),

\[
Y_{N,m}=\sqrt{\frac{1-t_N^m}{m}}\,p_m(U).
\]

For any finite collection of modes, these variables converge jointly to independent centered circular complex Gaussians of variance \(\kappa_c\); when \(c=0\), the limit is identically zero.

To prove this, the finite scalar inner product in the normalized power-sum basis is

\[
\frac{\mathbb E_{N,t}[p_\rho\overline{p_\sigma}]}{\sqrt{n_\rho(t)n_\sigma(t)}}
=\sum_{\lambda\vdash|\rho|}U_{\lambda\rho}(t)U_{\lambda\sigma}(t)w_N(\ell(\lambda))
\]

when \(|\rho|=|\sigma|\). For unequal degrees it vanishes by the common eigenvalue rotation symmetry. The fixed-degree limit just proved makes this expression tend to \(\delta_{\rho\sigma}\kappa_c^{\ell(\rho)}\). If \(\rho\) has mode multiplicities \(j_m\) and \(\sigma\) has multiplicities \(k_m\), then

\[
\mathbb E_{N,t_N}\prod_mY_{N,m}^{j_m}\overline{Y_{N,m}}^{k_m}
\longrightarrow
\mathbf1_{j=k}\,\kappa_c^{\sum_mj_m}\prod_mj_m!.
\]

These are the moments of the stated independent Gaussian variables. Norm contraction bounds the moments uniformly; equivalently, for any finite mode set and \(0<\eta<1\), the residual contraction bounds \(\mathbb E\exp(\eta\sum_m|Y_{N,m}|^2)\) by \((1-\eta)^{-M}\), where \(M\) is the number of selected modes. Thus the moments determine the limiting law and justify joint convergence. The product in the crossover theorem is the corresponding limiting exponential moment, with its infinite-mode passage supplied by the common trace-class majorant.

## Probability

Assume now that the residual parameters themselves are real and nonnegative, \(0\leq g_m<1\), and \(R(g)<\infty\). Then

\[
\mathbb P_{t,g}(\lambda)=a_\lambda/R(g)
\]

is a probability distribution, and

\[
\frac{F_N^U}{R(g)}
=\mathbb E_{t,g}[w_N(L)],
\qquad L=\ell(\lambda).
\]

It has an explicit sampling description. First choose independent geometric multiplicities

\[
\mathbb P(M_m=k)=(1-g_m)g_m^k,
\]

form \(\rho=(1^{M_1}2^{M_2}\cdots)\), and then choose \(\lambda\) from the column \(B_{\lambda\rho}(t)\). Thus the size

\[
D=|\lambda|=|\rho|=\sum_{m\geq1}mM_m
\]

has a distribution independent of \(t\), although the length generally does depend on \(t\). Whenever the product on the right converges,

\[
\mathbb E[s^D]
=\prod_{m\geq1}\frac{1-g_m}{1-s^mg_m}.
\]

For \(s>1\), this gives the rigorous cutoff bound

\[
\mathbb P(L>k)
\leq\mathbb P(D>k)
\leq s^{-k-1}\prod_{m\geq1}\frac{1-g_m}{1-s^mg_m}.
\]

For \(0\leq k\leq N\), monotonicity of \(w_N\) and a product union bound also give

\[
0\leq1-\frac{F_N^U}{R(g)}
\leq\mathbb P(L>k)+\frac{t^{N-k+1}}{1-t}.
\]

Choosing \(k\) proportional to \(N\) proves exponential rank convergence at fixed \(t<1\), provided a size exponential moment exists. The same bounds majorize complex residual parameters by replacing \(g\) with \(h\) and bounding \(|F_N^U-R(g)|\) termwise.

These are canonical bounds at fixed transverse fugacities. The deterministic estimate \(L\leq D\) becomes weak when conditioning on transverse order \(D=O(N^2)\); it supplies no concentration result on the length scale \(N\) in that regime.

## Coefficient obstruction

The real-radial contraction does not bound the absolute coefficient norm in \(t\). Its operator Hilbert space and orthogonality depend on real \(t\). Under non-real continuation, the algebraic transpose identity for \(U\) does not become a unitary identity, so the nonnegative coefficients \(B_{\lambda\rho}\) and the trace contraction are unavailable.

This loss already appears in degree two. In compatible row and column orders, the transition matrix contains the entries \(\sqrt{(1+t)/2}\) and \(\sqrt{(1-t)/2}\). At \(t=i\), the sum of the absolute values of the algebraic squares in either column is \(\sqrt2>1\). Thus replacing the positive scalar radius by a scalar Cauchy circle is an additional estimate, not a consequence of this argument.

For clarity, the degree-two coefficients in the normalized index are

\[
[g_1^2]F_N^U
=(1-t^N)\left[1-\frac{1+t}{2}t^{N-1}\right],
\]

\[
[g_2]F_N^U
=(1-t^N)\left[1-\frac{1-t}{2}t^{N-1}\right].
\]

They are between zero and one on the real interval, but they already have signed scalar coefficients. These examples establish the distinction; they do not rule out a stronger coefficient theorem.

More generally, boundedness of a polynomial on a real interval alone permits large absolute coefficient mass, as the shifted Chebyshev polynomial \(T_d(2t-1)\) demonstrates. The known degree \(O(NH)\) at transverse order \(H\) therefore cannot turn this real-axis estimate into the desired scalar coefficient bound at \(H=O(N^2)\). A separate estimate on complex scalar circles, or additional structure controlling coefficient signs, remains necessary. No concentration of scalar numerator mass at degree \(O(N^2)\) has been proved here.
