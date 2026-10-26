# Long-chain current with one singleton

Date: 2026-10-27. Batch 52, starting from 8e830f4. One forward even second-color chain together with one external singleton admits an exact inherited-period formula with two contact residues. Both contacts are retained. This gives a subquadratic joint coefficient bound for this actual captured family, including the original filter, the full source, all required normal coefficients, and the complete abelian quotient.

The chain has length \(k=2m\), and the total rank is \(N=k+1\). Thus the result extends the [full-chain bound](macdonald-full-chain-current-bound-51.md) to a genuine remaining gauge period at growing rank. It does not reconstruct the complete physical current or bound monomial-dependent Ward inverses acting on the filter.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The exact endpoint bath comes from batch 51. The cubic-window consequence uses the common-contour estimate in the companion [paired-chain bound](macdonald-paired-chain-cubic-band-52.md). No numerical calculation, old rerun, additional worker, or independent review was used.

## Captured current and insertion

Use

\[
u=p^2,\qquad \tau=pt=-s,\qquad s=(1-h)^{1/2},
\qquad q=-sz,\qquad k=2m,\quad N=k+1,
\tag{1}
\]

with the germ \(s(0)=1\). Write \(\theta(a)=\theta(a;q)\), \(Q=(q;q)_\infty\), and

\[
c=\frac{Q^2\theta(p)}{\theta(\tau/p)\theta(\tau)}.
\tag{2}
\]

Capture the chain \(Z_j=\tau^jX\), \(0\le j<k\), and leave the singleton \(Y\). Its internal factor is

\[
G_k=c^kC_k
=-Q^2p^{k^2}\tau^{-(3k^2-k)/2}
\frac{\displaystyle\prod_{d=0}^{k-1}\theta(p\tau^d)}
{\displaystyle\theta(\tau^k)\prod_{d=1}^{k}\theta(p\tau^{-d})}.
\tag{3}
\]

Set \(v=X/Y\). The complete chain-singleton bath is

\[
\boxed{
B_k(v)=t^{-2k}
\frac{\theta(v)\theta(\tau^{k-1}v)
\theta(p\tau^{k-1}v)\theta(v/p)}
{\theta(v/\tau)\theta(\tau^kv)
\theta(pv/\tau)\theta(\tau^kv/p)}.
}
\tag{4}
\]

There are exactly eight endpoint theta factors, independently of \(k\). No source or normal specialization has been made in (3)--(4).

For \(X_N=p_1(Z)p_{-1}(Z)\), put

\[
A_k=P_k(\tau)=\frac{1-\tau^k}{1-\tau},
\qquad
\widehat A_k=P_k(\tau^{-1})=\tau^{1-k}A_k.
\]

The normalized insertion on the captured alphabet is

\[
\boxed{
x_N(v,h)=\frac{1+A_k\widehat A_k+A_kv+\widehat A_kv^{-1}}{N^2}.
}
\tag{5}
\]

For any finite polynomial \(f\), let \(F(v)=f(x_N(v,h))\). Define the actual inherited relative period

\[
\Psi_{k,F}(h,p,z)
=\operatorname{CT}_{v,\mathrm{phys}} B_k(v)F(v).
\tag{6}
\]

Up to the ordinary flag incidence \(\varepsilon\) and the original \(1/N!\), the captured currents are exactly

\[
\boxed{
\mathcal J_N^U[F]=cG_k\Psi_{k,F},
\qquad
\mathcal J_N^{SU}[F]=G_k\Psi_{k,F}.
}
\tag{7}
\]

The second formula divides the complete first formula by \(c(h,p,z)\) once, before taking any coefficient or normal jet.

## Defining inherited contour

Begin in a defining chamber

\[
0<|\tau|<|p|<1,\qquad
0<|q|\ll|\tau|^{k+1},
\tag{8}
\]

with generic parameters. The chain flag can be taken with generic nearby radii for the remaining roots \(X,Y\). After completing that flag, its surviving endpoint poles have representatives

\[
a_1=\tau,\qquad a_2=\tau/p,\qquad
a_3=\tau^{-k},\qquad a_4=p\tau^{-k};
\tag{9}
\]

their full families are \(v=a_iq^n\), \(n\in\mathbb Z\).

In (8), \(a_1,a_2\) lie strictly inside the unit circle and \(a_3,a_4\) lie strictly outside it. The exact endpoint quotient is regular in an annulus around \(|v|=1\). In particular, apparent intermediate chain-singleton collisions such as \(X=Y\) have already canceled in (4). The generic root radii can therefore return to the physical unit contour without crossing a surviving endpoint pole. This obtains (6) from the actual captured flag; it does not assign a new contour after restricting the kernel.

Consider the open modulus domain

\[
\boxed{
|q|\max_i|a_i|<\min_i|a_i|.
}
\tag{10}
\]

It contains a defining subchamber of (8). The logarithms of its modulus conditions are linear inequalities in \(\log|q|,\log|p|,\log|\tau|\); their intersection is convex. For every point in (10), choose a separating radius \(R\) with

\[
|q|\max_i|a_i|<R<\min_i|a_i|.
\tag{11}
\]

The circle \(|v|=R\) encloses all representatives with \(n\ge1\) and excludes all with \(n\le0\). In the defining chamber, deforming the unit circle to (11) crosses precisely \(v=a_1,a_2\). The ordinary residue theorem gives

\[
\boxed{
\Psi_{k,F}
=\operatorname{CT}_{|v|=R}B_k(v)F(v)
+r_\tau F(\tau)+r_tF(\tau/p),
}
\tag{12}
\]

where

\[
\boxed{
r_\tau
=-\frac{t^{-2k}}{Q^2}
\frac{\theta(\tau)\theta(\tau^k)\theta(p\tau^k)\theta(\tau/p)}
{\theta(\tau^{k+1})\theta(p)\theta(\tau^{k+1}/p)}
}
\tag{13}
\]

and

\[
\boxed{
r_t
=-\frac{t^{-2k}}{Q^2}
\frac{\theta(\tau/p)\theta(\tau^k/p)\theta(\tau^k)\theta(\tau/p^2)}
{\theta(1/p)\theta(\tau^{k+1}/p)\theta(\tau^{k+1}/p^2)}.
}
\tag{14}
\]

Here \(\operatorname{Res}_{v=a}\theta(v/a)^{-1}dv/v=-Q^{-2}\). Both contact terms have their positive residue-theorem sign in (12); the minus signs in (13)--(14) are the theta derivatives.

The base period is independent of the choice of \(R\) in (11). It defines an analytic period on this connected modulus domain, while (13)--(14) are meromorphic. Therefore (12), initially proved in the defining chamber, is the meromorphic continuation of the inherited physical period throughout (10). It is not a contour identity asserted only after taking the wall limit. Coincident parameter divisors are interpreted by this same complete meromorphic identity.

## Contact cancellation and wall value

Each of (13)--(14) contains the factor \(\theta(\tau^k)\). For generic \(p,z\), their remaining denominators are nonzero at \(h=0\): \(k+1\) is odd, so \(\tau^{k+1}=-1\) there. Consequently

\[
r_\tau=O(kh),\qquad r_t=O(kh)
\tag{15}
\]

as germs, with parameter-dependent coefficients. Their products with \(G_k\) have no normal pole, because the factor \(\theta(\tau^k)\) cancels its occurrence in (3) exactly. This does not discard those contacts: they contribute to the regular normal coefficients of the captured current and remain in every estimate below.

At the wall, (4) becomes \(B_k(v)=p^{2k}\), and (5) becomes \(x_N=1/N^2\). Thus the actual inherited period has the exact value

\[
\boxed{
\Psi_{k,F}(0,p,z)=p^{2k}f(N^{-2}).
}
\tag{16}
\]

This follows from the complete formula (12), whose two contacts vanish at the wall. In particular, it is stronger than evaluating the restricted bath while leaving its contour unspecified.

## Common-contour bound

The estimate will be used with

\[
M=N+\sqrt{P+D+1},\qquad
|p|=e^{-\beta/M},\quad |z|=e^{-\gamma/M},
\quad |h|\le\rho=\frac{\eta}{NM},
\tag{17}
\]

where fixed constants satisfy \(\gamma\gg\beta\gg\eta>0\). Choose

\[
R=e^{-\gamma/(4M)}.
\tag{18}
\]

Since \(k\le N\),

\[
|\tau^{\pm d}|\le e^{C\eta/M}\quad(0\le d\le k+1).
\tag{19}
\]

With these constant choices, (18) obeys (11) uniformly for every phase of \(p,z\) and every \(h\) in (17). It therefore realizes the exact continuation formula (12) on the coefficient contours.

For all four theta arguments in the denominator of (4), evaluated on (18), the modulus lies strictly between \(|q|\) and \(1\), at a logarithmic distance at least \(b/M\) from both endpoints. Their zero-source inverses are \(O(M)\), and their source-positive factors are bounded by a fixed power of

\[
\prod_{n\ge1}(1-e^{-b n/M})^{-1}\le e^{CM}.
\tag{20}
\]

The last inequality is the elementary Euler-product estimate already used in batch 51. Numerator factors obey the same upper bound. Also
\(|t^{-2k}|=|p^{2k}\tau^{-2k}|\le C\).
There are only eight theta factors, so

\[
\sup_{|v|=R}|B_k(v)|\le C M^{b_0}e^{CM}
\tag{21}
\]

for a fixed integer \(b_0\).

For the contacts, invert the arguments containing \(p^{-1}\) or \(p^{-2}\) when estimating their zero-source denominators. The relevant differences are \(1-p\), \(1-p/\tau^{k+1}\), and \(1-p^2/\tau^{k+1}\), together with \(1-\tau^{k+1}\). The first three stay a radial distance at least \(b/M\) from zero on (17), and the last stays near \(2\). Their positive-source factors again cost \(e^{CM}\). Thus, uniformly on the same contours,

\[
|r_\tau|+|r_t|\le C M^{b_1}e^{CM}.
\tag{22}
\]

One can retain their extra \(k|h|\) factor from (15), but it is unnecessary for the norm bound.

If a finite insertion satisfies

\[
|F(v)|\le \mathfrak F
\quad\text{for }|v|=R,\ v=\tau,\ v=\tau/p,
\tag{23}
\]

then the actual full period satisfies

\[
\boxed{
|\Psi_{k,F}|\le C M^{b_2}e^{CM}\mathfrak F.
}
\tag{24}
\]

The bound includes both contact residues, rather than replacing the continued period by the base-circle integral alone. The complete scalar \(c\), and its inverse if needed, add only a fixed number of theta factors and obey the same type of bound on (17).

## Coefficient chamber

The coefficient contours above compute the physical Laurent coefficients, not a newly chosen expansion of a meromorphic function in \(p\). To see this directly for the base term, expand its positive-source products first. At every fixed \(z\)-degree, the negative \(v\)-bandwidth is finite: it comes from the finite Laurent insertion and the finitely many source factors of that degree. The zero-source inverse factors of (4) have their geometric expansions at \(v=0\). Only finitely many of their terms can contribute to the constant coefficient against that finite negative bandwidth. The resulting coefficient is a finite Laurent polynomial in \(p\), with holomorphic normal coefficients.

For each contact term, inversion rewrites its zero-source factors with negative powers of \(p\) into monomials times denominators of the forms

\[
1-p,\qquad
1-p/\tau^{k+1},\qquad
1-p^2/\tau^{k+1}.
\tag{25}
\]

Their roots lie outside the chosen \(p\)-circle. Fixed-source coefficients of the remaining products have finite Laurent bandwidth. Equations (3) and (2) have the corresponding physical Laurent expansions from batch 51. All these expansions converge normally on the common contours; \(\gamma\gg\beta\) in particular ensures \(|q|<|p|^2\) with the required normal margins.

Thus the meromorphic identity (12), the inherited coefficient expansion, and the common-contour estimate can be used together before any absolute coefficient norm. No exterior source-wall substitution or unrecorded bandwidth translation is made.

## Literal filter and coefficient consequence

On the base circle and at both contact points, the even-chain sums obey

\[
|A_k|+|\widehat A_k|\le Ck|h|\le C/M.
\]

The three values of \(v\) in (23) and their inverses are uniformly bounded. Hence

\[
\boxed{|x_N(v,h)|\le\delta_N=\frac{C}{N^2}.}
\tag{26}
\]

Keep the original \(K,J\), put \(L=K-J\ge1\), and let

\[
f(x)=x^r B_K(1-x),\qquad B_K=C_K\ \text{or}\ D_K,
\qquad r\ge0.
\]

The unchanged binomial filter obeys

\[
\begin{aligned}
\mathfrak F_C&\le\delta_N^r A_N,\\
\mathfrak F_D&\le\delta_N^r(1+A_N),\\
A_N&=2^K(1+\delta_N)^K\delta_N^L.
\end{aligned}
\tag{27}
\]

These are estimates of the original polynomial after evaluation inside the actual captured current. They do not take separate norms of its monomial coefficients. If \(K=O(N^2)\) and \(L\asymp N^2\), then

\[
\log A_N\le-2L\log N+O(K+L).
\tag{28}
\]

Define

\[
\|H\|_{P,D}
=\sum_{a=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^a]H|.
\tag{29}
\]

The companion paired-chain theorem bounds \(hG_k\) on the same contours by \(\exp(O(N\log(NM)))\); its proof pairs the numerator and denominator theta factors before estimating them. Combining that common-contour bound with (7) and (24) gives a bound for the complete regularized captured current before coefficient extraction. Cauchy recovery costs
\(\exp((\beta P+\gamma D)/M)\), and normal jets through \(J_h\) cost at most \(\rho^{-J_h}\). Since
\((P+D)/M\le M\), for \(P,D\le AN^3\) and \(J_h\le AN\) one obtains

\[
\boxed{
\sum_{j=0}^{J_h}
\left\|[h^j]\bigl(h\mathcal J_N^G[F]\bigr)\right\|_{P,D}
\le
\exp\!\left(C_A\{M+N\log(NM)\}\right)\mathfrak F_B,
\quad G=U,SU,
}
\tag{30}
\]

where \(\mathfrak F_B\) is the corresponding right side of (27). The ordinary incidence and \(1/N!\) can be restored without increasing this bound. The statement concerns the full \(h\)-germ on (17), not only its wall value.

Before normal coefficient extraction the same argument also gives

\[
\boxed{
\sup_{|h|\le\rho}
\left\|h\mathcal J_N^G[F](h)\right\|_{P,D}
\le
\exp\!\left(C_A\{M+N\log(NM)\}\right)\mathfrak F_B.
}
\tag{30a}
\]

For quadratic \(K,r\), the original threshold regime, and cubic \(P,D\), the logarithm of the bound for either sector, after adding one, is
\(O(N^{3/2}+N\log N)=o(N^2)\).
The normal disk is \(O(N^{-5/2})\) at a cubic window and \(O(N^{-2})\) at a quadratic window. The extra normal Cauchy cost is included in (30).

There is also an independent quadratic-window route: use the batch-51 full-chain estimate on \(|h|\le c_0/N^2\), \(|p|=e^{-\beta/N}\), \(|z|=e^{-\gamma/\sqrt N}\), and take \(|v|=e^{-\gamma/(4\sqrt N)}\). The same exact contact formula and fixed-factor Euler bound give
\(\exp(O(N^{3/2}+N\log N))\)
through quadratic \(P,D\) and \(O(N)\) normal jets. This consequence does not require the improved paired-theta estimate.

## Exact polar contribution and limit

From (3), the full-chain coefficient is

\[
[h^{-1}]G_k=\frac{(-1)^{m+1}}{m}p^{k^2}.
\]

Combining it with the actual period value (16) gives

\[
\boxed{
\begin{aligned}
[h^{-1}]\mathcal J_N^U[F]
&=\frac{(-1)^{m+1}}{m}\,
p^{N^2-1}c(0,p,z)\,f(N^{-2}),\\
[h^{-1}]\mathcal J_N^{SU}[F]
&=\frac{(-1)^{m+1}}{m}\,
p^{N^2-1}f(N^{-2}).
\end{aligned}
}
\tag{31}
\]

There are no more singular normal powers in this family. Both contacts are normal-holomorphic after multiplication by \(G_k\), and are already controlled in (30). The actual flag carries the common factor \(\varepsilon/N!\).

Unlike the full even chain, this odd-rank family has \(X_N=1\) at the wall. Its literal central polar coefficient is therefore generally nonzero, but contains the superquadratically small factor \(C_K(1-N^{-2})\). A normalized \(X_N^r\) mark multiplies (31) by \(N^{-2r}\). If an additional adjoint mark \(((X_N-1)/N^2)^r\) is used instead, positive \(r\) kills this family's polar part; its norm follows by replacing \(\delta_N^r\) with the corresponding bound for \(|x_N-N^{-2}|^r\). The complete adjoint source is already handled by the single abelian quotient in (7).

For \(N=2m+1\), this family contributes only at degree \(m-1\) of \(\operatorname{pr}_{<m}(h^m\mathcal I)\). Equation (31) does not identify the complete physical coefficient at that degree. Other capture geometries, their monomial-dependent Ward weights, and their signed assembly remain outside this theorem.
