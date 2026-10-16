# Fixed-level wall minor

Date: 2026-10-17. Consider the three-fundamental hyperbolic wall model at fixed level \(K=N-3/2\), and reduce its electric rank from \(N-1\) to \(m=N-h\). Its magnetic rank is \(h\); the number of flavors remains three. This differs from the physical multi-outlier model with \(3h\) flavors in [wall-rank.md](wall-rank.md).

This note proves the complementary-alphabet insertion identity for these minors, retains both zero and affine trace constraints, and bounds the completed signed minor uniformly for \(h\le\kappa N\). For the Schur insertions produced by compact-tail cofactors, it gives the small-stratum estimate needed in [wall-contour.md](wall-contour.md). The result applies to the pure hyperbolic model. The finite-\(\tau\) elliptic insertion is not included in the compact-tail estimate.

## Fixed-level duality

Let

\[
m+h=N,\qquad K=N-\frac32,\qquad
S=\sum_{a=1}^3\mu_a,\qquad Q_2=\sum_{a=1}^3\mu_a^2,
\qquad a_a=e^{-2\pi\mu_a}.
\tag{1}
\]

Write \(\Gamma_h(z)=\Gamma_h(z;i,i)\), \(\zeta=e^{\pi i/12}\), and

\[
\begin{aligned}
w_L(x)&=e^{-\pi iKx^2-\pi iLx}\prod_a\Gamma_h(x+\mu_a),\\
M_L(y)&=e^{\pi iKy^2-\pi i(3i-L)y}
\prod_a\Gamma_h(i-\mu_a-y),\\
D_k(x)^2&=\prod_{j<\ell}4\sinh^2\pi(x_j-x_\ell).
\end{aligned}
\tag{2}
\]

Use \(\mathcal C_e=e^{-i\theta}\mathbb R\), \(\mathcal C_m=e^{i\theta}\mathbb R\), with \(0<\theta<\pi/4\), and masses in a fixed compact pole-free neighborhood of \(i[r_0,r_1]\subset i(0,1)\). The one-sided compact domain \(0\le\operatorname{Re}\mu_a\le M\), \(r_0\le\operatorname{Im}\mu_a\le r_1<1\) is also suitable for the straight contours.

Define the electric functional

\[
Z_{m,N}[F](L)=\frac1{m!}\int_{\mathcal C_e^m}
\prod_jw_L(x_j)D_m(x)^2
F(e^{2\pi x_1},\ldots,e^{2\pi x_m})\,d^mx.
\tag{3}
\]

The scalar duality is

\[
Z_{m,N}[1](L)
=\mathcal P_{m,h}(L)\frac1{h!}
\int_{\mathcal C_m^h}\prod_\alpha M_L(y_\alpha)
D_h(y)^2\,d^hy,
\tag{4}
\]

where

\[
\begin{aligned}
\mathcal P_{m,h}(L)&=\zeta^{(N-1)(N-2)}e^{\pi iA_{m,h}(L)/2},\\
A_{m,h}(L)&=-NQ_2+\frac12S^2+(2m-3)iS
-m^2-h^2+3m-\frac92\\
&\hspace{12mm}+\frac12L^2+L(S-3i).
\end{aligned}
\tag{5}
\]

Equation (4) follows by inverting [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373), with source rank \(h\), dual rank \(m\), source level \(-K\), three antifundamentals of masses \(i-\mu_a\), and source FI variable \(3i-L\). The \(\zeta\) exponent depends on the fixed level \(N\), not on the changing electric rank. Setting \(h=1\) recovers [wall-insertion.md, equations (3)–(4)](wall-insertion.md).

## Complementary insertion

Set

\[
R=e^{-\pi(L+S)},\qquad
P_0(z)=z^{N-3}\prod_a(z-a_a),\qquad
Q_R(z)=P_0(z)-(-1)^{N+1}R.
\tag{6}
\]

The polynomial still has degree \(N\), independently of \(m\). Its complete root product is \(R\). For a magnetic alphabet \(V=(v_1,\ldots,v_h)\), write \(V_\times=\prod_\alpha v_\alpha\), and define

\[
b_j(V)=[t^j]\frac{\prod_{a=1}^3(1+ta_a)}
{\prod_{\alpha=1}^h(1+tv_\alpha)},\qquad 1\le j\le m.
\tag{7}
\]

For any symmetric Laurent polynomial written as

\[
F=D_e^{-q}P(e_1,\ldots,e_m),\qquad
D_e=\prod_{j=1}^mz_j,\quad q\ge0,
\tag{8}
\]

choose the representative

\[
\Phi_F(R,V)=\left(\frac{V_\times}{R}\right)^q
P(b_1(V),\ldots,b_m(V)).
\tag{9}
\]

The exact inserted identity is

\[
\boxed{
Z_{m,N}[F](L)
=\mathcal P_{m,h}(L)\frac1{h!}
\int_{\mathcal C_m^h}\prod_\alpha M_L(y_\alpha)D_h(y)^2
\Phi_F(R,(e^{2\pi y_\alpha})_\alpha)\,d^hy.
}
\tag{10}
\]

As before, this is a quotient-algebra map. Different presentations can give different polynomials that have the same magnetic functional. Unlike the rank-one proof, determinant shifts alone do not determine the whole rank-\(h\) functional. The following residue argument proves (10) without making that assumption.

For generic parameters let \(z_1,\ldots,z_N\) be the distinct roots of \(Q_R\), and choose logarithmic representatives \(x_j\). With \(C_N=(-1)^{N+1}/R\), the electric and magnetic one-body quadrature weights are

\[
W_j=\frac{\alpha_j}{Q_R'(z_j)},\qquad
\widetilde W_j=\frac{\beta_j}{Q_R'(z_j)},\qquad
\alpha_j=-\frac{i\,w_L(x_j)}{C_Nz_j},\qquad
\beta_j=\frac{i\,M_L(x_j)}{C_Nz_j}.
\tag{11}
\]

These follow from the pole-free electric upward and magnetic downward strip integrals in [wall-insertion.md, equations (34)–(35)](wall-insertion.md). The one-body functions do not depend on the rank of the eventual many-body determinant. Reflection gives

\[
\alpha_j\beta_j=\gamma z_j^{N-2},\qquad
\gamma=-\frac{i e^{-\pi S}}{C_N}.
\tag{12}
\]

For an electric subset \(E\) of size \(m\), let \(H\) be its complement of size \(h\). The squared Vandermonde identity gives

\[
\frac{
\displaystyle\prod_{j\in E}W_j
\prod_{j<k\in E}\frac{(z_j-z_k)^2}{z_jz_k}}
{
\displaystyle\prod_{j\in H}\widetilde W_j
\prod_{j<k\in H}\frac{(z_j-z_k)^2}{z_jz_k}}
=(-1)^{N(N-1)/2}
\frac{\gamma^m R^{h-1}}{\prod_{j=1}^N\beta_j}.
\tag{13}
\]

The right side is independent of the subset. Both Weyl factors are already included: they cancel the permutations of the chosen distinct nodes. The scalar identity (4) fixes the common factor in (13) to \(\mathcal P_{m,h}\). This comparison is valid on an open set where the magnetic partition function is nonzero, and then by meromorphic continuation. Non-identical vanishing is also seen from a real-mass decoupling limit to the nonzero pure \(U(h)\) level-\(N\) Chern–Simons integral for \(h<N\).

The complete root generating polynomial is

\[
\prod_{Q_R(z)=0}(1+tz)
=\prod_a(1+ta_a)+Rt^N.
\tag{14}
\]

For complementary subsets, division by the magnetic root polynomial proves (7)–(9), including \(D_e=R/V_\times\). Equation (13) therefore proves (10). The root-free representative (9) continues through colliding roots. Equivalently, one may group all residues in a colliding cluster before taking the limit; no norm of the individual weights is required.

## Affine trace projection

Let \(T\) be the sum of fixed external electric coordinates. Define \(Z_{m,N}^{(-T)}[F]\) by the affine condition \(\sum_jx_j=-T\), with the delta-coordinate measure and \(1/m!\) normalization. For \(T\in e^{-i\theta}\mathbb R\), this is the direct affine section of the electric ray. Its Fourier representation is

\[
Z_{m,N}^{(-T)}[F]
=\frac12\int e^{-\pi iLT}Z_{m,N}[F](L)\,dL,
\qquad L\in e^{i\theta}\mathbb R.
\tag{15}
\]

Put \(Y=\sum_\alpha y_\alpha\) and \(E_T=e^{2\pi T}\). The FI Gaussian depends on \(L\) through

\[
\frac{\pi i}{4}L^2+\pi iL\left[Y-T+\frac{S-3i}{2}\right].
\tag{16}
\]

For every integer \(k\), inserting \(R^k=e^{-\pi k(L+S)}\) changes this Gaussian by

\[
\left(V_\times/E_T\right)^k e^{\pi i(k^2-3k)}
=\left(V_\times/E_T\right)^k.
\tag{17}
\]

Thus the full affine trace rule is

\[
\boxed{R\longmapsto V_\times/E_T.}
\tag{18}
\]

In particular it sends \(D_e=R/V_\times\) to \(E_T^{-1}\), exactly as the affine trace constraint requires. For zero trace it reduces to \(R\mapsto V_\times\).

Let

\[
\mathcal C_{m,h}
=\zeta^{(N-1)(N-2)}e^{i\pi/4}
\exp\left\{\pi i\left[-\frac N2Q_2+miS
-\frac12(m^2+h^2-3m)\right]\right\}.
\tag{19}
\]

The affine inserted identity becomes

\[
\boxed{
\begin{aligned}
Z_{m,N}^{(-T)}[F]
={}&\frac{\mathcal C_{m,h}}{h!}
\int_{\mathcal C_m^h}
e^{\pi i[K\sum_\alpha y_\alpha^2-(Y-T)^2-SY+(S-3i)T]}\\
&\quad\times D_h(y)^2\prod_{\alpha,a}\Gamma_h(i-\mu_a-y_\alpha)
\Phi_F(V_\times/E_T,V)\,d^hy.
\end{aligned}
}
\tag{20}
\]

For the direct FI/Fubini proof assume \(m\ge4\). After rotating \(L/2\) and the magnetic variables upward together, the worst joint quadratic form is

\[
(\xi+Y)^2+(N-3)\sum_\alpha y_\alpha^2-Y^2.
\tag{21}
\]

Its Schur-complement minimum eigenvalue is \(N-3-h=m-3>0\). Every fixed Laurent insertion adds only linear exponential growth, so Fubini applies. When \(T=e^{-i\theta}U\), the extra Fourier factor in (15) has modulus one. The same proof therefore gives the affine formula directly, rather than by a contour translation through chiral poles.

## Bounded root alphabet

For zero trace and magnetic variables in \(\mathbb A_a^h\), the substituted constant term obeys \(e^{-2\pi ah}\le|R|=|V_\times|\le e^{2\pi ah}\). If \(h\le\kappa N\), every root of the substituted polynomial \(Q_{V_\times}\) lies in a fixed annulus \(c\le|z|\le C\), uniformly for sufficiently large \(N\). The constants depend on \(a\), \(\kappa\), and the mass compact set.

Indeed, outside twice the flavor radius, \(|P_0(z)|\ge|z|^N/8\), giving a uniform upper bound from \(|P_0(z)|=|R|\). Once that upper bound is known, \(\prod_a|z-a_a|\le C_0\), so \(|z|^{N-3}\ge e^{-2\pi ah}/C_0\), giving the lower bound. This estimate does not require separated roots.

The low-mode representatives are

\[
p_\ell\longmapsto\sum_a a_a^\ell-\sum_{\alpha=1}^hv_\alpha^\ell
\quad(1\le\ell<N),\qquad
p_{-\ell}\longmapsto-\sum_{\alpha=1}^hv_\alpha^{-\ell}
\quad(1\le\ell<N-3).
\]

All higher virtual power sums are bounded by \((N+h)C^\ell\). After FI projection the integration variables need not be pointwise roots of \(Q_{V_\times}\): this is the formal complete-root alphabet minus the magnetic alphabet, interpreted through the insertion identity. The root-annulus estimate remains valid for that representative. It supplies the elementary high-mode control, without itself proving a compact comparison for an analytic elliptic insertion.

## Completed minor bound

Fix \(\kappa<1\) and \(1\le h\le\kappa N\), with \(N\) sufficiently large. For zero trace choose the bounded magnetic contour

\[
y=x(t)+it,\qquad
x(t)=\operatorname{clip}(\alpha t,-a,a),\quad \alpha=\cot\theta.
\tag{22}
\]

The mass neighborhood may be chosen so that all deformations remain pole-free; for example it suffices to require
\(|\operatorname{Re}\mu_a|<\frac12\min\{a,\alpha(1-r_1)\}\).
Monotonicity of \(x(t)\) gives the exact coercivity identity

\[
\begin{aligned}
\frac12\operatorname{Im}\left[K\sum_\alpha y_\alpha^2-Y^2\right]
={}&(K-h)\sum_\alpha x(t_\alpha)t_\alpha\\
&+\sum_{\alpha<\beta}
[x(t_\alpha)-x(t_\beta)](t_\alpha-t_\beta)\\
\ge{}&(K-h)\sum_\alpha x(t_\alpha)t_\alpha.
\end{aligned}
\tag{23}
\]

The trace coupling therefore costs exactly \(h\) units of quadratic coercivity. Bounded real parts give \(|D_h(y)^2|\le e^{Ch^2}\). Gamma recurrence contributes at most \(Ce^{B|t|}\) per coordinate, as in [wall-insertion.md](wall-insertion.md). The remaining one-dimensional integral is \(O((K-h)^{-1/2})\).

The common homotopy from the straight ray to (22) is \(x_s(t)=(1-s)\alpha t+sx(t)\). It remains monotone and pole-free. During that homotopy the gamma asymptotic leaves the positive margin \(K-h-3/2=m-3\); the Vandermonde's linear growth is absorbed with cost \(O(h^3/(N-h))=O_\kappa(h^2)\). This gives a convergent homotopy majorant and vanishing boundary faces.

Consequently, for a magnetic insertion \(f\) holomorphic near the product annulus \(\mathbb A_a^h\),

\[
\boxed{
|Z_{m,N}^{(0)}[F]|
\le |\mathcal C_{m,h}|
\frac{e^{C_\kappa h^2}C_\kappa^h}
{h!(K-h)^{h/2}}\,
\|f\|_{\mathbb A_a^h},
\qquad f(V)=\Phi_F(V_\times,V).
}
\tag{24}
\]

The magnetic functional itself extends by uniform Laurent approximation. Identifying an electric analytic insertion requires convergence on its electric contour as well, just as in [wall-insertion.md](wall-insertion.md).

For fixed compact masses, \(|\mathcal C_{m,h}|\le e^{CN}\); all rank-square terms in (19) are phases. For the same masses and \(n=N-1\),

\[
\left|\frac{\mathcal C_{m,h}}{\mathcal C_{n,1}}\right|
=e^{\pi(h-1)\operatorname{Re}S}.
\tag{25}
\]

Using the nonzero rank-one asymptotic from [wall-insertion.md, equation (30)](wall-insertion.md), the uninserted induced-measure minors obey

\[
\boxed{
\frac{|\sqrt m\,Z_{m,N}^{(0)}[1]|}
{|\sqrt n\,Z_{n,N}^{(0)}[1]|}
\le e^{C_\kappa h^2}
\frac{C_\kappa^h\sqrt N}{h!(K-h)^{h/2}}
\le e^{C_\kappa h^2}.
}
\tag{26}
\]

The factors \(\sqrt m\) and \(\sqrt n\) convert the delta-coordinate measures to induced trace-hyperplane measures. Allowing unrelated masses within the fixed compact set gives the weaker bound \(e^{C_\kappa(N+h^2)}\le e^{C_\kappa Nh}\). Mass changes of size \(O(h/N)\) cost only \(e^{Ch}\) in the contact-factor comparison.

## Cofactor Schur insertion

Now set \(n=N-1\), let \(r\) electric coordinates escape the compact segment, and put

\[
h=r+1,\qquad m=n-r=N-h.
\tag{27}
\]

The relevant partitions satisfy \(\lambda,\nu\subset r^m\). An effective magnetic representative for the cofactor insertion is

\[
s_\lambda(z)s_\nu(z)
\longmapsto
s_\lambda[A-V]s_\nu[A-V],\qquad A=(a_1,a_2,a_3),
\tag{28}
\]

where the right side uses supersymmetric Schur functions. This representative is essential for the useful degree bound below.

To justify (28), use the dual Jacobi–Trudi determinant. Its elementary indices are at most

\[
\lambda'_1+\lambda_1-1\le m+r-1=N-2.
\tag{29}
\]

For a magnetic subset of roots of \(Q_R\), every coefficient of
\(\prod_a(1+ta_a)/\prod_\alpha(1+tv_\alpha)\)
between degrees \(m+1\) and \(N-1\) vanishes: the occupied polynomial has degree \(m\), and the term \(Rt^N\) in (14) has not yet entered. Thus replacing the zero elementary functions of rank \(m\) by the corresponding virtual coefficients does not change their values on any magnetic subset. The inserted identity (10) proves (28). Its representative is independent of \(R\), so affine FI projection leaves it unchanged.

The supersymmetric expansion is

\[
s_\lambda[A-V]
=\sum_{\rho\subset\lambda}
(-1)^{|\lambda|-|\rho|}
s_\rho(A)s_{\lambda'/\rho'}(V).
\tag{30}
\]

Only \(\ell(\rho)\le3\) contributes. Since \(\rho\subset r^3\), the flavor factor and the number of such \(\rho\) cost at most \(e^{Ch}\) on a fixed mass compact set. Each skew shape \(\lambda'/\rho'\) has at most \(m\) columns and at most \(r<h\) rows. A semistandard column selects a subset of the \(h\) letters, so there are at most \(2^{mh}\) tableaux after ignoring row restrictions. Each letter appears at most once per column. Therefore

\[
\boxed{
|s_\lambda[A-V]|
\le e^{Cmh+Ch}\prod_{\alpha=1}^h\max(1,|v_\alpha|)^m.
}
\tag{31}
\]

The product of two cofactor Schur functions has degree at most \(2m\) in each magnetic variable. A direct product of characteristic-polynomial representatives can have a much worse apparent degree; (28) avoids that loss using the magnetic quotient relation.

## Affine Gaussian estimate

Write the escaped coordinates as \(X_\ell=e^{-i\theta}u_\ell\), with \(u_\ell\in\mathbb R\), and let \(T=\sum_\ell X_\ell=e^{-i\theta}U\). Keep the magnetic variables on the straight rays \(y_\alpha=e^{i\theta}t_\alpha\). With \(a_\theta=\pi\sin(2\theta)>0\), the modulus of the quadratic exponential in (20) is exactly

\[
\exp\left[-a_\theta\left(
K\sum_\alpha t_\alpha^2-\Bigl(\sum_\alpha t_\alpha\Bigr)^2+U^2
\right)\right].
\tag{32}
\]

The mixed product \(TY\) is real before multiplication by \(i\), so it contributes only a phase. This is why no magnetic contour translation depending on the escaped coordinates is needed.

The three chiral determinants cost at most
\(C\exp[(3/2)a_\theta t_\alpha^2+C|t_\alpha|]\)
per magnetic coordinate. The remaining quadratic form is bounded below by

\[
(N-3)\sum_\alpha t_\alpha^2-\Bigl(\sum_\alpha t_\alpha\Bigr)^2
\ge(m-3)\sum_\alpha t_\alpha^2
\ge c_\kappa N\sum_\alpha t_\alpha^2.
\tag{33}
\]

The Vandermonde costs \(e^{Ch^2+Ch\sum|t_\alpha|}\), and (31) costs \(e^{CNh+Cm\sum|t_\alpha|}\) for a product of two Schur functions. Gaussian integration absorbs the combined linear term with cost \(O(Nh)\). Keeping the Weyl factor gives

\[
\boxed{
|Z_{m,N}^{(-T)}[s_\lambda s_\nu]|
\le\frac{e^{C_\kappa Nh}}{h!N^{h/2}}
e^{-a_\theta U^2+C|U|},
\qquad \lambda,\nu\subset r^m.
}
\tag{34}
\]

The contact factor (19) is included in the exponential constant. This estimate is uniform for \(r\le\kappa n\), fixed \(\kappa<1\), and sufficiently large \(N\). It remains a bound on the signed completed electric core; the magnetic absolute value is taken only after the exact inserted identity.

## Escaped-coordinate stratum

Let \(Z_\ell=e^{2\pi X_\ell}\) and \(E=\prod_\ell Z_\ell=e^{2\pi T}\). The cross Vandermonde is exactly

\[
\prod_{j\le m,\ell\le r}4\sinh^2\pi(x_j-X_\ell)
=E^{-m}D_e^{-r}
\prod_{j,\ell}(z_j-Z_\ell)^2.
\tag{35}
\]

On the affine trace section \(D_e=E^{-1}\). Applying the dual Cauchy identity before squaring gives

\[
\boxed{
(35)=E^n
\sum_{\lambda,\nu\subset r^m}
(-1)^{|\lambda|+|\nu|}
s_\lambda(z)s_\nu(z)
s_{\lambda'}(Z^{-1})s_{\nu'}(Z^{-1}).
}
\tag{36}
\]

There are \(\binom{m+r}{r}\le2^n\) possible partitions. Each external skew-free Schur function has at most \(m\) columns and alphabet size \(r\); the same column count bounds its coefficient sum by \(2^{mr}\) and its degree in each \(Z_\ell^{-1}\) by \(m\). Consequently, after applying (34), the entire cross insertion costs at most

\[
\exp\left[C_\kappa N(r+1)+C N\sum_{\ell=1}^r|u_\ell|\right].
\tag{37}
\]

The original external one-body factors satisfy

\[
|w_0(e^{-i\theta}u)|
\le C e^{-a_\theta(N-3)u^2+C|u|},
\tag{38}
\]

and their mutual Vandermonde adds only
\(e^{Cr^2+Cr\sum|u_\ell|}\).
The Fourier factor in (15) has modulus one on the paired electric and FI rays, so all integrations and the finite Schur expansion can be interchanged using these Gaussian majorants.

Let \(\mathcal E_r\) denote the absolute value of the signed stratum with \(r\) escaped coordinates \(|u_\ell|>R_{\mathrm{cut}}\), its other \(m\) coordinates completed, and its exact normalization \(1/(r!m!)\). Then

\[
\boxed{
\mathcal E_r
\le\frac{e^{C_\kappa N(r+1)}}{r!}
\int_{|u_\ell|>R_{\mathrm{cut}}}
\exp\left[-c_\kappa N\sum_\ell u_\ell^2
+C N\sum_\ell|u_\ell|\right]d^ru,
\quad 1\le r\le\kappa n.
}
\tag{39}
\]

The original binomial choice of escaped labels cancels against the electric Weyl factor, leaving exactly \(1/(r!m!)\); no additional label factor has been hidden in (39). The magnetic factor \(1/(h!N^{h/2})\) from (34) was harmlessly dropped.

For a sufficiently large fixed cutoff, (39) has an \(e^{-cNrR_{\mathrm{cut}}^2}\) loss after increasing the constants. It supplies the small-stratum input for the inclusion–exclusion comparison of the pure compact hyperbolic core with its completed value. The remaining large-stratum estimate and the resulting compact comparison are recorded in [wall-contour.md](wall-contour.md). A compact comparison with the exact finite-\(\tau\) periodic and eigenvalue-linear insertion requires additional estimates and is not asserted here.
