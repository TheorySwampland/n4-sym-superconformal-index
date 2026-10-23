# Joint pole clearing for the physical second-nome deformation

Date: 2026-10-23. At every fixed rank \(N\), the actual physical index, with either original polynomial filter retained, has a jointly holomorphic cleared germ at the antipodal wall and the two-scalar axis. The clearing power is exactly the universal finite-insertion ceiling \(m=\lfloor N/2\rfloor\). This closes the analytic-resummation condition left in [the universal-denominator note](macdonald-universal-insertion-denominator-34.md). The neighborhood and its bounds may depend on \(N\); no quadratic-rank entropy estimate follows.

## Physical coordinate

Fix \(0<p<1\), an integer \(a\ge1\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
t=t_0(1-h)^{1/2}.
\tag{1}
\]

Use the original scalar coordinates

\[
t=x_1,\qquad u=x_2,\qquad z=x_3,\qquad
q=\frac{tuz}{p}.
\tag{2}
\]

The symbol \(z\) in this note is a scalar fugacity; gauge eigenvalues are denoted \(Z_i\). The complete physical single-letter function is

\[
f(t,u,z;p)
=1-\frac{(1-t)(1-u)(1-z)}
{(1-p)(1-tuz/p)}.
\tag{3}
\]

Its difference from the physical Macdonald axis is the exact holomorphic expression

\[
\begin{aligned}
\delta f(t,u,z;p)
&=f(t,u,z;p)-\frac{t-p}{1-p}\\
&=\frac{1-t}{1-p}
\left[
u+\frac{z(1-u)(1-tu/p)}{1-tuz/p}
\right].
\end{aligned}
\tag{4}
\]

In particular, there is no \(q/u\) singularity in these coordinates. Working directly in a bidisc in \((q,u)\) at the origin would obscure this property.

For \(G=U(N)\) or \(SU(N)\), put

\[
X_n^{U}=p_n(Z)p_{-n}(Z),\qquad
X_n^{SU}=p_n(Z)p_{-n}(Z)-1
\tag{5}
\]

and define the complete source insertion

\[
\mathcal A_N^G(t,u,z;Z)
=F_N(Z)\exp\left[
\sum_{n\ge1}\frac{
\delta f(t^n,u^n,z^n;p^n)}{n}X_n^G(Z)
\right],
\tag{6}
\]

where \(F_N\) is the unchanged original central or diffuse polynomial filter, or \(1\). All Adams operations in (6) act on every fugacity, including \(p\).

## Source analyticity on an arbitrary fixed annulus

Fix any finite \(T\ge1\) and \(R\ge1\). On a gauge polyannulus with

\[
R^{-1}\le |Z_i/Z_j|\le R,
\tag{7}
\]

one has \(|X_n^G|\le (N^2+1)R^n\). Choose

\[
0<\epsilon<
\min\left\{\frac12,\frac{p}{2T},\frac{1}{2TR}\right\}.
\tag{8}
\]

For \(|t|\le T\) and \(|u|,|z|\le\epsilon\), equation (4) gives the convenient bound

\[
|\delta f(t^n,u^n,z^n;p^n)|
\le \frac{18}{1-p}(T\epsilon)^n.
\tag{9}
\]

Indeed, \(T\epsilon/p\le1/2\), \(T\epsilon^2/p\le1/4\), and the denominator in (4), after the \(n\)-th Adams operation, is bounded away from zero. Equations (7)–(9) make the logarithm in (6) normally convergent. Consequently \(\mathcal A_N^G\) is jointly holomorphic in \((t,u,z,Z)\) throughout this domain. The fixed polynomial \(F_N\) changes its finite norm but not this conclusion.

The annulus can be chosen as wide as needed before \(\epsilon\) is chosen. This order is useful: the analytic-moment theorem below requires a sufficiently wide annulus, whose width may depend on the rank and on the chosen \(t\)-disk. That theorem uses individual eigenvalue bounds \(R_{\mathrm{ind}}^{-1}\le |Z_i|\le R_{\mathrm{ind}}\); take \(R=R_{\mathrm{ind}}^2\) in (7)–(9).

## Analytic moment theorem

The [analytic-insertion continuation theorem](macdonald-analytic-insertion-continuation-34.md) proves the following fixed-rank statement. There is a finite annulus width, depending on \(N,p,T\), such that for every invariant analytic insertion on that annulus,

\[
\mathcal D_N^G(t;p)\,
\mathcal M_N^G[\mathcal A](t;p)
\tag{10}
\]

is holomorphic for \(|t|<T\), jointly with any holomorphic parameters of \(\mathcal A\). Here \(\mathcal M_N^G\) is the physical axis moment and

\[
\mathcal D_N^{SU}(t;p)=\prod_{j=2}^{N}(t^j;p)_\infty,
\qquad
\mathcal D_N^{U}(t;p)=\prod_{j=1}^{N}(t^j;p)_\infty.
\tag{11}
\]

The proof uses two separate properties of the character moments. The universal denominator makes each cleared character moment entire in \(t\). A triangular recurrence bounds its magnitude exponentially in the character height on a sufficiently large circle. The maximum principle transfers that bound to the disk, and the analytic character expansion then converges normally on a sufficiently wide annulus. These are fixed-rank estimates; their constants are not claimed to be uniform in \(N\).

Because the disk contains an original domain \(|t|<1\), the continued moment in (10) agrees there with the original physical Haar integral. The identity theorem identifies its continuation with that of the physical integral. This identification retains every crossed residue and captured current; no post-crossing fixed-torus prescription is substituted.

Apply (10) to (6), choosing \(T>p^{-a}\), an annulus allowed by the theorem, and then \(\epsilon\) from (8). On the original inside domain,

\[
\mathcal I_N^G[F_N](t,u,z;p)
=\mathcal M_N^G[\mathcal A_N^G](t;p),
\tag{12}
\]

simply by adding the axis and source exponents. Thus the normally convergent continuation proves that

\[
\mathcal D_N^G(t;p)\mathcal I_N^G[F_N](t,u,z;p)
\tag{13}
\]

is jointly holomorphic for \(|t|<T\) and sufficiently small \(|u|,|z|\).

## Joint antipodal theorem

At (1), exactly the even factors in (11) vanish, each to first order:

\[
\mathcal D_N^G(t(h);p)
=h^m d_N^G(h;p),\qquad
m=\lfloor N/2\rfloor,\qquad d_N^G(0;p)\ne0.
\tag{14}
\]

Combining (13) and (14) proves

\[
\boxed{
h^{\lfloor N/2\rfloor}
\mathcal I_N^G[F_N](t(h),u,z;p)
\text{ is jointly holomorphic near }(h,u,z)=(0,0,0).
}
\tag{15}
\]

This is a theorem about the actual signed physical period with the full source and every normal contraction present. It holds for each fixed \(N\), for the original polynomial filters of any finite degree, and with the full \(SU(N)\) subtraction \(X_n^{SU}=X_n^U-1\). Equivalently, the complete physical abelian factor is divided out exactly once. The recurrence proof assumes \(N\ge2\); at \(N=1\), the \(SU(1)\) integral is constant and the \(U(1)\) factor is holomorphic at the negative wall, so (15) holds directly with \(m=0\).

In particular, all Taylor coefficients in \(u,z\) of the Laurent terms \(h^{-j}\), \(j>m\), vanish, and their resummation vanishes on the common neighborhood. Equation (15) is stronger than merely checking those formal coefficients separately: it supplies the common neighborhood and normal convergence that exclude a hidden moving polar divisor at the origin.

For any sufficiently small fixed \(u_*\ne0\), the change of variable

\[
z=\frac{pq}{tu}
\tag{16}
\]

is holomorphic near \((h,u,q)=(0,u_*,0)\). Therefore (15) gives an actual nonzero-second-nome neighborhood in which

\[
\operatorname{pole}_{h=0}
\mathcal I_N^G[F_N](t,u;p,q)
\le \lfloor N/2\rfloor.
\tag{17}
\]

It includes positive real \(q\) and sufficiently small positive real \(u\), with \(t\) near its negative wall and the corresponding \(z\) given by (16).

For the unfiltered index the bound is attained generically on this neighborhood. The [exact Macdonald aggregate](macdonald-antipodal-aggregate-factorization-34.md) gives a nonzero highest coefficient at \(q=0\) for generic small \(u\ne0\). The coefficient is holomorphic in the source parameters by (15), so it remains nonzero away from a proper analytic zero set. This proves generic pole order exactly \(m\) in the stated local region. Saturation is not asserted for each filter.

The analytic-moment theorem also gives local uniformity in complex \(p\) near any \(p_0\in(0,1)\). Its recurrence bound uses a finite set of potentially small diagonal factors and a uniformly decaying tail; both remain controlled on a sufficiently small \(p\)-neighborhood. In (8)–(9), replace \(p\) in the numerator bound by \(\inf|p|>0\) and \(1-p\) in the denominator bound by \(1-\sup|p|>0\). With \(t=-p^{-a}(1-h)^{1/2}\), the same proof therefore makes \(h^m\mathcal I_N^G[F_N]\) jointly holomorphic in \((h,p,u,z)\). This fixed-rank complex neighborhood does not imply a uniform transverse-coefficient bound as \(N\) grows.

## Continuation and quantitative boundary

If the physical family is continued meromorphically from this neighborhood to another regular point of the same irreducible antipodal divisor, the divisorial ceiling (17) continues with it. A meromorphic coefficient that vanishes on a nonempty open set remains zero on that connected continuation. This statement concerns generic points of the divisor; intersections with other polar divisors require their own local analysis. The local nonzero-\(q\) theorem (15)–(17) does not depend on assuming this further continuation.

The result removes the analytic pole-order obstruction to summing all finite insertions. It does not control the size or charge support of the surviving coefficients \(h^{-1},\ldots,h^{-m}\). The annulus width, source radius, and continuation bounds may deteriorate with \(N\). A uniform estimate at charges proportional to \(N^2\), and any resulting index-entropy equality, remain unresolved.
