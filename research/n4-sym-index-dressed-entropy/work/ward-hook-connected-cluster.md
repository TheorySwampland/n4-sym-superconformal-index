# Signed hook cluster expansion

The complete hook source admits an exact connected Young-cluster representation after the entire unmarked grand factor is removed. The representation retains the ordered center contours and all signed cluster weights. It follows from the existing inward peeling formula by an ordered shuffle identity; it does not replace the contours by fixed-point evaluation. The connected activities still require a uniform estimate. This derivation is new and awaits review.

## Kernel and source

Use the notation of [the full hook trace](ward-hook-resummation.md):

$$
A_m=h^m(1-(-z)^m),\qquad
M_m=(1-q^m)(1-u^m),\qquad
v_m=\frac{M_mA_m}{1-A_m},
\qquad
Z_A=\prod_{m\ge1}(1-A_m)^{-1}.
\tag{1}
$$

Put

$$
W(x)=\frac{(1-x)(1-qux)}{(1-qx)(1-ux)},\qquad
c=\frac{1-qu}{(1-q)(1-u)},\qquad
F_N(X)=\exp\left[-\sum_{m\ge1}\frac{v_m}{m}p_m[X]p_{-m}[X]\right].
$$

The finite-rank coefficient in the Haar formula is

$$
I_N=\frac{c^N}{N!}\operatorname{CT}_{X}
\left[\prod_{i\ne j}W(x_i/x_j)F_N(X)\right],
\qquad I_0=1.
\tag{2}
$$

In particular the complete trace is

$$
1+(1+z)\mathcal H
=Z_A G(\xi;q,u)^{-1}\sum_{N\ge0}\xi^NI_N,
\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{3}
$$

The formulas below are coefficientwise in \(h,z,\xi\). For each fixed rank they are also analytic identities wherever every displayed content substitution lies inside the source annulus. The original \(I_N\) is analytic on the larger natural domain \(H(1+T)<1\), with \(H=|h|\), \(T=|z|\). Continuation to that whole domain is performed after the finitely many signed terms defining a coefficient of \(\xi\) are recombined. No convergence of the infinite grand sum is assumed.

## Cluster factor

For \(\lambda\vdash\ell\), let \(X_\lambda(v)=v\{q^iu^j:(i,j)\in\lambda\}\), with the root at \((0,0)\). Write \(B_{\lambda,m}=p_m[X_\lambda(1)]\), for positive or negative \(m\), and let

$$
A_\lambda(q,u)
=\frac{(1-qu)\displaystyle\prod_{s\ne(0,0)}
(1-\chi_s^{-1})(1-qu\chi_s)}
{\displaystyle\prod_{s\in\lambda}
(1-q^{a(s)+1}u^{-l(s)})(1-q^{-a(s)}u^{l(s)+1})}.
\tag{4}
$$

This is \(c^\ell C_\lambda\) in [the ordered peeling formula](double-scalar-grouping.md), with its original normalization. Define the internal source and the complete intercluster factor by

$$
f_\lambda
=\exp\left[-\sum_{m\ge1}\frac{v_m}{m}
B_{\lambda,m}B_{\lambda,-m}\right],
\tag{5}
$$

$$
\begin{aligned}
\Gamma_{\lambda\mu}(v,w)
={}&
\prod_{s\in\lambda,\ t\in\mu}
W\left(\frac{v\chi_s}{w\chi_t}\right)
W\left(\frac{w\chi_t}{v\chi_s}\right)\\
&\times
\exp\left[-\sum_{m\ge1}\frac{v_m}{m}
\left(
(v/w)^mB_{\lambda,m}B_{\mu,-m}
+(w/v)^mB_{\mu,m}B_{\lambda,-m}
\right)\right].
\end{aligned}
\tag{6}
$$

The reused letter \(v_m\) in (1) is a mode coefficient; \(v,w\) in (6) are center variables. These factors retain the entire source, without a truncation in its mode or tail.

For an ordered list \(\boldsymbol\lambda=(\lambda_1,\ldots,\lambda_k)\), put \(\ell_\alpha=|\lambda_\alpha|\), \(N=\sum_\alpha\ell_\alpha\), \(n_\alpha=\sum_{\beta\ge\alpha}\ell_\beta\), and

$$
w(\boldsymbol\ell)=\frac1{\prod_{\alpha=1}^k n_\alpha}.
\tag{7}
$$

Let \(\langle\cdot\rangle_{\boldsymbol\ell}^{\rm ord}\) denote the center integral on the packed, ordered circles of double-scalar-grouping.md, equation (7). In particular it is not a common-center-circle integral. The exact peeling result becomes

$$
I_N
=\sum_{k=1}^N
\sum_{\substack{\lambda_1,\ldots,\lambda_k\ne\varnothing\\
\sum|\lambda_\alpha|=N}}
w(\boldsymbol\ell)
\left(\prod_\alpha A_{\lambda_\alpha}f_{\lambda_\alpha}\right)
\left\langle
\prod_{\alpha<\beta}\Gamma_{\lambda_\alpha\lambda_\beta}
\right\rangle_{\boldsymbol\ell}^{\rm ord}.
\tag{8}
$$

All mixed hook collisions in the cluster weights retain the grouping convention of [grouped regularity](double-scalar-grouped-regularity.md).

## Connected formula

For \(k\ge2\), write

$$
\mathcal U_k(\boldsymbol\lambda;v)
=\sum_{\substack{\mathfrak g\ {\rm connected}\\
{\rm on}\ \{1,\ldots,k\}}}
\prod_{\{\alpha,\beta\}\in E(\mathfrak g)}
\bigl(\Gamma_{\lambda_\alpha\lambda_\beta}(v_\alpha,v_\beta)-1\bigr).
\tag{9}
$$

Define the connected coefficient

$$
\begin{aligned}
\mathcal C_N={}&
\frac1N\sum_{\lambda\vdash N}A_\lambda(f_\lambda-1)\\
&+\sum_{k=2}^N
\sum_{\substack{\lambda_1,\ldots,\lambda_k\ne\varnothing\\
\sum|\lambda_\alpha|=N}}
w(\boldsymbol\ell)
\left(\prod_\alpha A_{\lambda_\alpha}f_{\lambda_\alpha}\right)
\left\langle\mathcal U_k(\boldsymbol\lambda;v)\right\rangle_{\boldsymbol\ell}^{\rm ord}.
\end{aligned}
\tag{10}
$$

Then

$$
\boxed{
G^{-1}\sum_{N\ge0}\xi^NI_N
=\exp\left(\sum_{N\ge1}\xi^N\mathcal C_N\right),
\qquad
1+(1+z)\mathcal H
=Z_A\exp\left(\sum_{N\ge1}\xi^N\mathcal C_N\right).
}
\tag{11}
$$

Thus the normalization by \(G^{-1}\) removes exactly the isolated unmarked cluster components. It does not discard the center-boundary terms in the original integral.

Here is a proof that keeps the ordering weights. Expand

$$
f_\lambda=1+(f_\lambda-1),\qquad
\Gamma_{\lambda\mu}=1+(\Gamma_{\lambda\mu}-1).
$$

This gives graphs on the ordered vertices, with a chosen subset of vertices carrying an internal source mark. When a graph separates into components, its center integral factors into the component integrals with the induced relative orders. Indeed, in the small inward chamber used to prove (8), the component centers can be deformed independently to their own packed circles. Centers from different components may pass each other because their integrand has no cross factor. Within each component the order and the pole-avoiding gaps are preserved. This proves the factorization first in that open chamber and then coefficientwise by continuation.

The required shuffle rule is

$$
\sum_{\text{order-preserving shuffles of }\boldsymbol\ell,\boldsymbol m}
w(\text{shuffle})
=w(\boldsymbol\ell)w(\boldsymbol m).
\tag{12}
$$

It follows directly from

$$
w(\boldsymbol\ell)
=\int_{1>t_1>\cdots>t_k>0}
\prod_{\alpha=1}^kt_\alpha^{\ell_\alpha-1}\,dt_1\cdots dt_k.
\tag{13}
$$

The product of two such simplices is the disjoint union, up to measure-zero boundaries, of the shuffle simplices. The same statement holds for any finite collection of components. Consequently the usual exponential decomposition by connected components is valid with the actual ordered weights and contours. For a component with one vertex, the unmarked contribution is

$$
\frac1N\sum_{\lambda\vdash N}A_\lambda
=\frac{B_N}{N},\qquad
B_N=\frac{1-(qu)^N}{(1-q^N)(1-u^N)}.
$$

Since \(\exp(\sum_{N\ge1}B_N\xi^N/N)=G\), removing these components gives (10)–(11).

At \(h=0\), all coefficients \(\mathcal C_N\) vanish. Besides \(f_\lambda-1=0\), the remaining connected graph integrals vanish in the inward chamber: each rational intercluster factor minus one has only strictly positive powers of the smaller center divided by the larger center. A nonempty graph oriented by a total order has an extremal vertex with an unbalanced power, so its joint constant term is zero. This is also a direct normalization check on (11).

## Root-cycle decoupling

A useful local cancellation is visible before estimating (10). Let \(q=\zeta_d\) have exact order \(d\), and consider a shape \(\lambda=d\mu\), with every row length divisible by \(d\). These are precisely the shapes supporting a \(q\)-axis residue of \(A_\lambda\). Their content alphabet is a union of complete \(d\)-cycles. Therefore

$$
B_{\lambda,m}=0\quad(d\nmid m),\qquad
M_m=0\quad(d\mid m).
\tag{14}
$$

It follows coefficientwise in the full source that

$$
f_\lambda=1,\qquad
\Gamma_{\lambda\eta}(v,w)=1
\tag{15}
$$

for every external cluster at a generic nonsingular center ratio. The rational part of the second equality telescopes as well:

$$
\prod_{r=0}^{d-1}W(\zeta_d^r x)=1,
\qquad
\prod_{r=0}^{d-1}W(\zeta_d^{-r}/x)=1.
$$

The known residue formula is

$$
\lim_{q\to\zeta_d}(1-q^d)A_{d\mu}
=r_\mu,\qquad
\sum_{\mu\vdash m}r_\mu=\frac1m.
\tag{16}
$$

Hence a single marked vertex or an incident factor \(\Gamma-1\) kills the corresponding grouped vertex residue when the other weights are held outside that grouping.

This local statement must not be multiplied into an unsupported global pole cancellation. If two vertices are simultaneously resonant at the same scalar root, their shared edge generally supplies only one first-order zero, while their weights may supply two poles. A connected tree can therefore retain a scalar principal part before the complete signed sum. Formula (15) identifies the cancellation mechanism and its limitation; it is not an absolute bound on individual graphs.

## Scope

Equation (11) is an exact signed representation of the entire hook source. It preserves the rank, the full scalar normalization, the internal source, and every boundary center integral. Each fixed coefficient of \(\xi\) is a finite graph and shape sum, and after recombination it is analytic throughout the original scalar source domain. There is no division by a finite-rank integral that might vanish.

The remaining problem is to estimate the connected coefficients in a norm strong enough to sum \(\xi\), with a source radius that remains useful as \(q,u\) approach their unit circles. Taking absolute values of the graph expansion, using single-cluster fixed-point evaluations outside their source annulus, or replacing the ordered cycles by one common cycle would not establish that estimate.
