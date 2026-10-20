# The fixed-population signed insertion

Date: 2026-10-20. At any fixed outlier number \(m\), the complete local sum over the three elliptic lifts has an exact product form. It gives a nonzero Gaussian coefficient with exponent \(m^2/2\) for odd \(m\) and \(m(m+2)/2\) for even \(m\). The full physical source, its finite regulator, and the core dependence are retained. For \(m=3\), the new physical contact estimate promotes this local formula to the complete conditional fiber. For general \(m\), no such global localization is asserted.

The derivation is new and awaits independent review. It does not infer a lower bound for the complete gauge integral from a nonzero subcurrent.

## Setup

Fix \(m\ge1\), let \(K=N-m\), and use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad \gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad \delta_N=\frac{\beta}{N^2},
$$
$$
t=e^{-\delta_N+2i\gamma},\qquad
v=p e^{4i\gamma+\delta_N/2},\qquad tv^2=p^2.
\tag{1}
$$

The complete pair factor and its exact transport are

$$
W_N(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},
\tag{2}
$$
$$
W_N(px)=R_N(x)W_N(x),\qquad
R_N(px)=R_N(x),\qquad
R_N(x^{-1})=R_N(x)^{-1},\qquad R_N(1)=-1,
\tag{3}
$$
$$
R_N(x)=-x\,
\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2}.
\tag{4}
$$

Use the triangular midpoint core

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor-
\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad w_j=p^{r_j},
\quad 0\le j<K.
\tag{5}
$$

Set

$$
\mathcal W_K(\mathbf w)=\prod_{j<\ell}W_N(w_j/w_\ell),
\qquad
F(z)=\prod_{j=0}^{K-1}W_N(z/w_j),\qquad F_*=F(1).
\tag{6}
$$

Let \(\Lambda\) be the strip \(p\to1\to p^{-1}\), together with a fixed sufficiently short arc at each cap endpoint, with the inherited physical orientation. Define the local conditional insertion

$$
\mathfrak I^{\rm loc}_{m,N}
=
\int_{\Lambda^m}
\prod_{i=1}^mF(z_i)
\prod_{i<j}W_N(z_i/z_j)
\prod_{i=1}^m\frac{dz_i}{2\pi i z_i}.
\tag{7}
$$

All pairwise directed height constraints hold on this product region and the frozen core. Thus (7) is an actual restriction of the coupled physical top form, after its unchanged core factor and tangents are divided out. This pairwise safety extends to every fixed \(m\). It does not extend the contact estimate on the complement.

The source constants are

$$
w_{2,N}:=\lim_{u\to0}\frac{W_N(p^u)}{u^2}
=-L^2(p;p)_\infty^4\Gamma_e(t;p,p)^2\Gamma_e(v;p,p)^4,
\tag{8}
$$
$$
\kappa_N:=
\left.\frac{d}{du}\log R_N(p^u)\right|_{u=0}
=L[1+2D(t)+4D(v)],
\quad D(z)=z\partial_z\log\theta(z;p).
\tag{9}
$$

Both have finite nonzero limits. Nonvanishing of \(\kappa_N\), including the certificate \(\operatorname{Im}\kappa_0>6\), was established in [the two-outlier insertion](finite-beta-two-outlier-signed-insertion.md). No truncation of the physical Fourier source is made here.

## Exact joint lift

The established complete-source one-body factorization is

$$
\frac{F(p^u)}{F_*}
=\cos^2(\pi Ku)\exp[\pi iKu^2+E_K(u)],
\qquad E_K(0)=0,
\tag{10}
$$

where fixed-order analytic derivatives of \(E_K\) are uniformly bounded on a fixed neighborhood of the real interval \([-1,1]\). Its exact period transport has the uniform approximation

$$
\frac{F(p^{u+1})}{F(p^u)}
=e^{2\pi iKu}[1+O(Ke^{-cK})].
\tag{11}
$$

Consequently the three Gaussian saddles at \(p^a\), \(a=-1,0,1\), have weights

$$
\omega_{-1}=\frac14,\qquad \omega_0=\frac12,\qquad
\omega_1=\frac14.
\tag{12}
$$

Each endpoint includes its strip half and cap half, with the same full Gaussian orientation as the central saddle. The cancellation of the fast harmonics by (11) leaves the common slow amplitude \(\exp[\sum_iE_K(x_i)]\). The error is exponentially small with every fixed number of derivatives.

At \(z_i=p^{a_i+x_i}\), put

$$
R_{ij}=R_N(p^{x_i-x_j}),\qquad
A_i(\mathbf x)=\prod_{j\ne i}R_N(p^{x_i-x_j}).
\tag{13}
$$

Pairwise transport gives

$$
\prod_{i<j}W_N(p^{a_i-a_j+x_i-x_j})
=
\prod_{i<j}W_N(p^{x_i-x_j})
\prod_iA_i(\mathbf x)^{a_i}.
\tag{14}
$$

Therefore all \(3^m\) lift channels sum exactly:

$$
\boxed{
\sum_{\mathbf a\in\{-1,0,1\}^m}
\prod_i\omega_{a_i}
\prod_{i<j}R_{ij}^{a_i-a_j}
=\prod_{i=1}^mM(A_i(\mathbf x)),\qquad
M(z)=\frac{(1+z)^2}{4z}.}
\tag{15}
$$

The local effective interaction is

$$
\mathcal H_{m,N}(\mathbf x)
=\prod_{i<j}W_N(p^{x_i-x_j})
\prod_iM(A_i(\mathbf x)).
\tag{16}
$$

This is an identity in a fixed neighborhood of the diagonal. It retains all pair interactions and their phases. In particular, it is not a product of independent one-outlier insertion constants.

## Parity and the first nonzero homogeneous term

Write \(\Delta(\mathbf x)=\prod_{i<j}(x_i-x_j)\) and \(X=\sum_i x_i\). A local logarithm can be chosen so that

$$
R_N(p^x)=-\exp[\kappa_Nx+O(x^3)].
\tag{17}
$$

The cubic remainder follows from \(R_N(p^{-x})=R_N(p^x)^{-1}\). Thus

$$
A_i(\mathbf x)=(-1)^{m-1}
\exp[\kappa_N(mx_i-X)+O(\|\mathbf x\|^3)].
\tag{18}
$$

For odd \(m\), \(M(1)=1\), so the first nonzero homogeneous term is

$$
\mathcal H_{m,N}(\mathbf x)
=
w_{2,N}^{\binom m2}\Delta(\mathbf x)^2
+O_m(\|\mathbf x\|^{m(m-1)+2}).
\tag{19}
$$

For even \(m\), \(M(-e^q)=-\sinh^2(q/2)\), and hence

$$
\boxed{
\mathcal H_{m,N}(\mathbf x)
=
w_{2,N}^{\binom m2}
\left(-\frac{\kappa_N^2}{4}\right)^m
\Delta(\mathbf x)^2
\prod_{i=1}^m(mx_i-X)^2
+O_m(\|\mathbf x\|^{m(m+1)+2}).}
\tag{20}
$$

The effective interaction is invariant under simultaneous sign reversal of every \(x_i\), so the next possible total degree differs by two. The degree in (19) is \(m(m-1)\); in (20) it is \(m(m+1)\). For even \(m\), all lower Gaussian orders vanish exactly, before any asymptotic integration.

Define

$$
\alpha_m=
\begin{cases}
m^2/2,&m\ \text{odd},\\
m(m+2)/2,&m\ \text{even}.
\end{cases}
\tag{21}
$$

## Complete coefficient

The following real Gaussian constants are positive:

$$
Z_m=\int_{\mathbb R^m}e^{-\pi\sum_i y_i^2}
\Delta(\mathbf y)^2\,d\mathbf y
=(2\pi)^{-m(m-1)/2}\prod_{j=1}^m j!,
\tag{22}
$$
$$
Y_m=\int_{\mathbb R^m}e^{-\pi\sum_i y_i^2}
\Delta(\mathbf y)^2
\prod_{i=1}^m\left(my_i-\sum_jy_j\right)^2\,d\mathbf y
>0,\qquad m\ge2.
\tag{23}
$$

The strict inequality follows because the displayed real polynomial is nonnegative and is not identically zero. For example, distinct real coordinates with no coordinate equal to their mean form a nonempty open set. Thus nonvanishing does not depend on a cancellation-prone complex moment formula.

Set

$$
\mathcal C_{m,N}
=
\left(-\frac{L}{2\pi i}\right)^m
w_{2,N}^{\binom m2}
e^{i\pi\alpha_m/2}
\begin{cases}
Z_m,&m\ \text{odd},\\[2pt]
\displaystyle\left(-\frac{\kappa_N^2}{4}\right)^mY_m,
&m\ \text{even}.
\end{cases}
\tag{24}
$$

Then the fixed-\(m\) local theorem is

$$
\boxed{
\mathfrak I^{\rm loc}_{m,N}
=
F_*^m\,K^{-\alpha_m}\mathcal C_{m,N}
\,[1+O_m(K^{-1/2})].}
\tag{25}
$$

In particular, \(\mathcal C_{m,N}\) has a finite nonzero limit for every fixed \(m\).

To see all phases and normalizations, deform the local paths to a common Gaussian path and use \(x_i=e^{i\pi/4}K^{-1/2}y_i\). A homogeneous polynomial of degree \(d\) acquires phase \(e^{i\pi d/4}\), while the measures supply \(e^{i\pi m/4}\). Since \(d+m=2\alpha_m\), their product is the phase in (24). The factor \((-L/(2\pi i))^m\) records the inherited decreasing logarithmic orientations.

The common amplitude \(\exp[\sum_iE_K(x_i)]\) equals \(1+O_m(K^{-1/2}\|\mathbf y\|)\), which gives the stated relative error after Gaussian domination. The three-lift decomposition has a full stationary expansion: the pair factor is holomorphic on a fixed neighborhood of the short product contour, the cap endpoints decay exponentially, and nonstationary pieces admit arbitrarily many integrations by parts. Taking the expansion beyond \(\alpha_m\) makes the discarded term smaller than the nonzero coefficient in (25). An unspecified leading saddle error is therefore not being used to hide the exact even-\(m\) cancellation.

Equivalently, if \(Q_m\) denotes the squared determinant expectation of a traceless standard GUE matrix,

$$
Y_m=Z_m(2\pi)^{-m}m^{2m}Q_m.
\tag{26}
$$

This identity follows by scaling \(y\) to the standard Gaussian weight and separating the center coordinate. The [Gaussian coefficient calculation](finite-beta-many-outlier-gaussian-coefficient.md) supplies a finite Hermite-polynomial formula and the large-even-\(m\) behavior of \(Q_m\). Neither those constants nor (25) authorize interchanging the fixed-\(m\) and \(K\to\infty\) limits.

## Three unrestricted outliers

The cases \(m=1,2\) reproduce the previous complete conditional fibers. For \(m=3\), \(Z_3=3/(2\pi^3)\), and (24) becomes

$$
\mathcal C_{3,N}
=\frac{3L^3w_{2,N}^3e^{-i\pi/4}}{16\pi^6}.
\tag{27}
$$

The new [three-outlier physical contact estimate](finite-beta-three-outlier-contact-gap.md) proves that the complement of \(\Lambda^3\), including every coupled contact, moved core interaction, and Jacobian, contributes at most \(N^Ae^{-gK}|F_*|^3\). Its exact rational certificate retains \(5/8\) of the original cap loss and includes all 220 phase multisets.

Consequently the complete projected physical fiber, with all three outlier angles unrestricted, satisfies

$$
\boxed{
\mathfrak I_{3,N}
=
\frac{3L^3w_{2,N}^3e^{-i\pi/4}}
{16\pi^6K^{9/2}}\,
F_*^3[1+O(K^{-1/2})],
\qquad K=N-3.}
\tag{28}
$$

This includes the complete source at \(\delta_N=\beta/N^2\). It is the conditional physical fiber at the specified midpoint core, rather than a globally naive product cap integral.

For \(m\ge4\), (25) remains a local theorem. In particular, the positive cap-loss estimate cannot be presumed to continue indefinitely: larger contact stars can gain potential. No general iteration of the \(3/4\) or \(5/8\) comparison is used.

## An actual core integral

The source and core dependence can be retained under a controlled integral. Let

$$
B_m=\lceil\alpha_m\rceil+6,\qquad
\varepsilon_N=N^{-B_m},\qquad T_J=-L/\gamma.
\tag{29}
$$

Take core-angle intervals of length \(\varepsilon_N\) centered at the angles of (5), and restrict the \(m\) outliers to \(\Lambda^m\). Denote the resulting actual physical subcurrent by \(\mathcal Q_N^{(m),{\rm loc}}\).

The core pair product changes relatively by \(1+O(N^3\varepsilon_N)\). The finite sine-product perturbation estimate from [the one-outlier calculation](finite-beta-full-cap-resummation.md) gives an absolute change \(O_m(K^2\varepsilon_N)|F_*|^m\) in the local integrand after the bounded pair interaction is included. Relative to the saddle in (25), this costs \(O_m(K^{\alpha_m+2}\varepsilon_N)=o(K^{-1/2})\). This is an absolute estimate at vector zeros, and does not divide by a vanishing one-body factor.

All local incidence inequalities remain safe under these perturbations. Integrating the full top form over the box therefore gives

$$
\boxed{
\int_{\mathcal Q_N^{(m),{\rm loc}}}\Omega_N
=
\mathscr N_{N,\delta_N}\,
\mathcal W_K(\mathbf w)F_*^m
\left(\frac{\varepsilon_NT_J}{2\pi i}\right)^K
\frac{\mathcal C_{m,N}}{K^{\alpha_m}}
[1+O_m(K^{-1/2})].}
\tag{30}
$$

Here \(\mathscr N_{N,\delta_N}\) is exactly the original fugacity-only and Weyl normalization. Thus the formula states all remaining core factors; no scalar auxiliary source or omitted higher-mode average is implicit.

For \(m=3\), the uniform physical contact theorem permits all three outlier angles to be unrestricted in (30), with the same answer. The coherent core box can be taken with \(B_3=11\). The established triangular core and constant outlier potential give, at fixed \(m\),

$$
\log\left|\mathcal W_K(\mathbf w)F_*^m\right|
=\frac{3\beta}{2}N^2+O_m(N\log N).
\tag{31}
$$

Every remaining factor in (30) has only \(O_m(N\log N)\) logarithmic cost. These explicit subcurrents have nonzero signed rate \(3\beta/2\). The core integration in (30) is a genuine finite-volume physical integral, with a specified shrinking volume; it is not integration over the full core configuration space.

## The full binary core-lift sum

There is an exact interface for a larger core integral, but it exposes an additional oscillatory factor. Fold every core point to

$$
\widetilde w_j=p^{s_j},\qquad 0\le j<K.
\tag{32}
$$

At this exact uniform folded grid, the core-only Bethe factor at every vertex equals one. Hence its full pair product is unchanged under every binary choice \(\widetilde w_j\mapsto p^{-\eta_j}\widetilde w_j\), \(\eta_j\in\{0,1\}\).

For outliers \(z_i=p^{a_i+x_i}\), define

$$
B_j(\mathbf x)=\prod_{i=1}^mR_N(p^{x_i-s_j}).
\tag{33}
$$

It is independent of each integer lift \(a_i\). Changing core lift \(j\) from the triangular choice \(\epsilon_j\) to \(\eta_j\) multiplies all its outlier interactions by \(B_j^{\eta_j-\epsilon_j}\). Therefore the complete binary sum at the folded grid is exactly

$$
\boxed{
\mathcal B_{K,m}(\mathbf x)
=
\prod_{j=0}^{K-1}
\left[(1+B_j(\mathbf x))B_j(\mathbf x)^{-\epsilon_j}\right].}
\tag{34}
$$

This factor commutes algebraically with the joint outlier lift sum (15). Thus that larger core packet still has the local interaction

$$
\mathcal H_{m,N}(\mathbf x)\,\mathcal B_{K,m}(\mathbf x).
\tag{35}
$$

The even-\(m\) zero in (20) is retained exactly, and can be raised by extra zeros of \(\mathcal B_{K,m}\). It cannot be replaced by a nonzero constant without further analysis.

For finite folded boxes rather than the single central grid, the exact formula includes the core-only Bethe factors

$$
A^{\rm core}_j(\widetilde{\mathbf w})
=\prod_{\ell\ne j}R_N(\widetilde w_j/\widetilde w_\ell).
\tag{36}
$$

The multiplier for a downward core lift is
\(D_j=B_j/A_j^{\rm core}\), so the exact box integrand relative to the triangular lift is

$$
\prod_j(1+D_j)D_j^{-\epsilon_j}.
\tag{37}
$$

There are no omitted core-core lift interactions: their dependence is precisely the product of the factors in (36). The logarithmic differentials and positive binary chain orientations are unchanged.

Equations (34)--(37) do not inherit the uniform slow-amplitude bound of \(E_K\). They contain \(K\) meromorphic factors, with possible zeros of \(1+B_j\); their derivatives on the Gaussian scale \(K^{-1/2}\) need not be bounded. The resulting rapidly varying phase can move the conditional saddles. Summing the already integrated fixed-triangular-core formula over \(2^K\) lifts would therefore exchange a nonuniform asymptotic expansion with a growing signed sum.

The controlled core integral is (30). The companion [core-lift norm](finite-beta-core-lift-isogeny-norm.md) evaluates (34) at the uniform folded grid using at most \(3m\) theta factors with dual nome \(Q^K\), and extracts its additional finite exponential phases. Their signed asymptotic and the remaining core integration are unresolved here.
