# Closed population completion and rooted Fredholm reduction

Date: 2026-10-22. The complete coupled physical cycle, including every cap population, has an exact representative with one particle fixed at \(1\) and a separate common circle. This statement follows from a pole-free homotopy of the actual coupled heights. It retains the root interaction and the original regulator. It does not identify a population containing caps with a product cap contour.

On this closed conditional contour, the scalar Cauchy kernel admits an exact rank-one deletion. The remaining physical source is represented by a Gaussian field whose coefficients decay geometrically, uniformly in the regulator. The resulting canonical Fredholm minor is a closed expression for the complete population sum. In particular, it is not necessary to leave an unspecified higher-cap current in that expression. No estimate proving its signed large-rank asymptotic or nonvanishing is obtained. These deductions await independent review.

The geometric input is the [coupled triangular cycle](finite-beta-triangular-lift-cycle.md). The [outer fold population identity](finite-beta-outer-fold-seam-population.md) specifies the population bookkeeping that is completed here. The [outer boundary contour difference](finite-beta-outer-boundary-contour-difference.md) gives a complementary formula retaining the individual boundary marks.

## Fixed convention

Keep the physical rank \(N\), with

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\delta=\delta_N=\frac{\beta}{N^2},\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=p\,e^{4i\gamma+\delta/2}.
\tag{1}
$$

Thus \(tv^2=p^2\). Every reduced integral below uses these same parameters. Define

$$
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},
\qquad
\mathcal W_m(\mathbf z)=\prod_{i<j}W(z_i/z_j).
\tag{2}
$$

For the normalization in this note set

$$
Z_N=\frac1{N!}\int_{\mathbb T^N}
\mathcal W_N(\mathbf z)
\prod_{j=1}^N\frac{dz_j}{2\pi iz_j}.
\tag{3}
$$

Any diagonal chiral factor, other fugacity-only normalization, or abelian-factor conversion in the physical index multiplies (3) unchanged. They are not recomputed at rank \(N-1\).

## Common rotation homotopy

Let \(u_j(\boldsymbol\theta)\) be the shortest-path heights of the coupled triangular cycle, with the chosen finite steepness \(C\). They obey

$$
-\beta\le u_j\le\beta,\qquad
u_j-u_i\le c_{ij}(\boldsymbol\theta),
\qquad
c_{ij}=
\min_\ell\left\{\frac{\lambda_\ell}{2}
+C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)\right\}.
\tag{4}
$$

The four protected pole bases are \(t,v,tp,vp\). In particular, the costs depend only on angular differences. All other pole bases have radial distance greater than \(2\beta\).

Use angle coordinates

$$
\theta_N=\chi,\qquad
\theta_i=\phi_i+\chi\quad(1\le i<N),\qquad \phi_N=0.
\tag{5}
$$

This is an orientation-preserving unimodular change of torus coordinates, with \(\chi\) last. Write

$$
u_i^\chi=u_i(\phi_1+\chi,\ldots,\phi_{N-1}+\chi,\chi),
\qquad
r_i^\chi=u_i^\chi-u_N^\chi,\qquad r_N^\chi=0.
\tag{6}
$$

For each fixed \(\boldsymbol\phi\), all vectors \(\mathbf r^\chi\) satisfy the same linear inequalities on their differences:

$$
r_j-r_i\le c_{ij}(\boldsymbol\phi),\qquad
|r_j-r_i|\le2\beta,\qquad r_N=0.
\tag{7}
$$

Their common admissible set is convex. Consequently the following is a periodic Lipschitz homotopy, with \(0\le s\le1\):

$$
\begin{aligned}
z_N^{(s)}&=\exp[(1-s)u_N^\chi+i\chi],\\
w_i^{(s)}&=\exp[(1-s)r_i^\chi+s r_i^0+i\phi_i],\\
z_i^{(s)}&=z_N^{(s)}w_i^{(s)},\qquad 1\le i<N.
\end{aligned}
\tag{8}
$$

At \(s=0\) this is the actual coupled cycle. At \(s=1\) the ratios are independent of \(\chi\), and \(z_N=e^{i\chi}\). No contraction of the angular circle \(\chi\) has been attempted: it is the real height vector that is interpolated in (8).

The homotopy is pole free. At a protected pole phase \(\phi_j-\phi_i=-\phi_\ell\), (7) gives

$$
\log|z_j^{(s)}/z_i^{(s)}|
\le\lambda_\ell/2<\lambda_\ell.
\tag{9}
$$

Thus the radial pole equation cannot hold. At every other phase that pole equation is impossible regardless of the heights. The remaining pole bases are excluded by the pairwise span \(2\beta\), exactly as in the original coupled construction. This argument covers poles between a moving particle and the fixed root as well as poles between moving particles. It concerns the canceled full kernel (2), whose vector factor has zeros and no poles.

Define the rooted closed contour

$$
\mathcal C_{N-1}^{\rm root}:
\quad w_i=\exp[r_i^0(\boldsymbol\phi)+i\phi_i],
\qquad\boldsymbol\phi\in\mathbb T^{N-1}.
\tag{10}
$$

It is a closed coupled contour, with root coordinate \(w_N=1\). It is not generally a product contour. Its angular projection is the identity, so the parametrization is embedded.

Under \(z_i=z_Nw_i\), the logarithmic top form is exactly

$$
\bigwedge_{j=1}^N\frac{dz_j}{2\pi iz_j}
=
\left(\bigwedge_{i=1}^{N-1}\frac{dw_i}{2\pi iw_i}\right)
\wedge\frac{dz_N}{2\pi iz_N}.
\tag{11}
$$

At the endpoint of (8), its common circle integrates to \(1\). The full physical source depends only on ratios. With \(L=N-1\), homotopy invariance therefore proves

$$
\boxed{
Z_N=
\frac1N\,\frac1{L!}
\int_{\mathcal C_L^{\rm root}}
\mathcal W_L(\mathbf w)\prod_{i=1}^L W(w_i)
\prod_{i=1}^L\frac{dw_i}{2\pi iw_i}
=
\frac1N\,\frac1{L!}
\int_{\mathbb T^L}
\mathcal W_L(\mathbf w)\prod_{i=1}^L W(w_i)
\prod_{i=1}^L\frac{dw_i}{2\pi iw_i}.
}
\tag{12}
$$

For the last equality, multiply the rooted heights \(r_i^0\) by a number in \([0,1]\). This again stays within the protected inequalities at every possible pole phase and within the span bound; the other endpoint is the rooted unit torus. Hence it is an actual homotopy of the rooted contour, not a claim that fixing a point commutes with an arbitrary contour deformation.

When every \(\phi_i\in[-\gamma,\gamma]\), the original coupled construction leaves the strip unchanged. At root angle zero, \(u_N=0\) and \(r_i^0=h(\phi_i)\), so (10) contains \(\Gamma^L\) with its product orientation and the explicit root source \(\prod_iW(w_i)\). Equation (12) nevertheless uses the entire closed contour (10).

The factor \(1/N\), the root interaction, and the original \(\delta_N\) are all essential. The integral on the right of (12) is not an ordinary rank-\(L\) index.

## Exact scalar resummation

On the unit circle, separate the complete pair source as

$$
\begin{aligned}
W(x)&=S_t(x)
\exp\left[\sum_{m\ge1}c_m(x^m+x^{-m})\right],\\
S_t(x)&=\frac{(1-x)(1-x^{-1})}{(1-tx)(1-t/x)},\\
c_m&=\frac{g_m}{m},\qquad
g_m=(1-t^m)
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right],\qquad
G=\sum_{m\ge1}c_m.
\end{aligned}
\tag{13}
$$

This follows directly from the convergent elliptic-gamma product. At a vector zero it holds by continuation of the full pair factor. The scalar term \(t^m\) has been resummed into \(S_t\); it is not part of the auxiliary field.

For \(0<\delta\le\beta/2\), set \(\rho=e^{-3\beta/4}\). Since \(|v|\le\rho\), \(|p|=e^{-\beta}\), and \(|1-t^m|\le2\),

$$
|g_m|\le
\frac{16}{(1-e^{-\beta})^2}\rho^m.
\tag{14}
$$

Thus the remaining coefficients have uniform geometric decay, including as \(|t|\uparrow1\).

Let \(\zeta_m\) be independent standard circular complex Gaussian variables. Omit modes with \(c_m=0\), and define

$$
\begin{aligned}
X(z)&=\sum_{m\ge1}
\left[\sqrt{|c_m|}\,\zeta_m z^m
+\frac{c_m}{\sqrt{|c_m|}}\,\overline{\zeta_m}z^{-m}\right],\\
H(z)&=\sum_{m\ge1}c_m(z^m+z^{-m}),\qquad
F(z)=e^{X(z)+H(z)}.
\end{aligned}
\tag{15}
$$

The covariance is bilinear, not a Hermitian covariance. For arbitrary points on the unit circle,

$$
\mathbb E\exp\left[\sum_{j=1}^L X(w_j)\right]
=
\exp\left[\sum_{m\ge1}c_mP_mP_{-m}\right],
\qquad P_m=\sum_{j=1}^Lw_j^m.
\tag{16}
$$

The root changes the regular source by exactly \(H\):

$$
\prod_{i<j}
\frac{W(w_i/w_j)}{S_t(w_i/w_j)}
\prod_i\frac{W(w_i)}{S_t(w_i)}
=
e^{-LG}\,
\mathbb E\prod_{i=1}^LF(w_i).
\tag{17}
$$

All root source modes remain in (17). Replacing \(F\) by \(e^X\) would remove their interaction with the fixed particle.

## Rooted Cauchy kernel

Write \(d\mu(w)=dw/(2\pi iw)\), and let

$$
K_t(z,w)=\frac1{1-tz/w}.
\tag{18}
$$

The Cauchy determinant identity gives

$$
\prod_{i<j}S_t(z_i/z_j)
=(1-t)^N t^{-N(N-1)/2}
\det[K_t(z_i,z_j)]_{i,j=1}^N.
\tag{19}
$$

Set \(z_N=1\). Its scalar Schur complement is explicit:

$$
\boxed{
\begin{aligned}
K_t^{\rm root}(z,w)
&=K_t(z,w)
-\frac{1-t}{(1-tz)(1-t/w)}\\
&=\frac{t(1-z)(1-w^{-1})}
{(1-tz/w)(1-tz)(1-t/w)}.
\end{aligned}
}
\tag{20}
$$

The fixed diagonal entry is \(K_t(1,1)=(1-t)^{-1}\), so

$$
\mathcal S_{t,L}(\mathbf w)\prod_iS_t(w_i)
=(1-t)^L t^{-N(N-1)/2}
\det[K_t^{\rm root}(w_i,w_j)]_{i,j=1}^L,
\tag{21}
$$

where \(\mathcal S_{t,L}=\prod_{i<j}S_t(w_i/w_j)\). This identity retains the vector zeros at the root.

On \(L^2(\mathbb T,d\mu)\), the operator with kernel \(K_t\) is \(D_t\), with eigenvalues \(t^n\) on \(z^n\), \(n\ge0\), and zero on the negative modes. It is trace class for every actual \(\delta_N>0\). Define

$$
\begin{aligned}
\mathsf K_F&=M_FD_t,\\
\mathsf C_F(z,w)&=F(z)K_t^{\rm root}(z,w)
=\mathsf K_F(z,w)-(1-t)a_F(z)b(w),\\
a_F(z)&=\frac{F(z)}{1-tz},\qquad
b(w)=\frac1{1-t/w}.
\end{aligned}
\tag{22}
$$

The rank-one functional is \(f\mapsto\int b(w)f(w)d\mu(w)\), without an additional complex conjugation. Both factors are square integrable. Hence \(\mathsf C_F\) is trace class and differs from \(\mathsf K_F\) by exactly one rank-one operator.

Combining (12), (17), and (21), then applying the Fredholm coefficient formula, proves the closed conditional reduction

$$
\boxed{
Z_N=
\frac1N(1-t)^{N-1}t^{-N(N-1)/2}e^{-(N-1)G}\,
\mathbb E\left(
[s^{N-1}]\det[I+s\mathsf C_F]
\right),
\qquad F=e^{X+H}.
}
\tag{23}
$$

The coefficient is taken before the expectation. Formula (23) is a full-source closed-contour expression, with no unintegrated cap angle, endpoint mark, fusion current, or common-center variable left unspecified.

## Inverse-free minor and convergence

Whenever \(I+s\mathsf K_F\) is invertible, the determinant lemma writes

$$
\det[I+s\mathsf C_F]
=\det[I+s\mathsf K_F]\left[
1-s(1-t)
\int b(w)(I+s\mathsf K_F)^{-1}a_F(w)\,d\mu(w)
\right].
\tag{24}
$$

The left side is the definition at every \(s\). The product on the right extends through zeros of the unmodified determinant as a Fredholm minor. Neither term in its apparent resolvent decomposition is to be averaged separately at those zeros. In particular, (23) does not require invertibility of a random operator.

The infinite field and the order of operations are justified at fixed physical rank. From (14),

$$
\sup_{|z|=1}|X(z)|
\le Y:=2\sum_{m\ge1}\sqrt{|c_m|}\,|\zeta_m|,
\qquad
\mathbb E e^{aY}<\infty\quad(a<\infty),
\tag{25}
$$

uniformly in \(0<\delta\le\beta/2\). The field converges almost surely uniformly on the circle. It also converges normally on each strict subannulus of \(|\log|z||<3\beta/8\). The deterministic \(H\) converges on a larger annulus.

The trace norm has the bound

$$
\|\mathsf C_F\|_1
\le
\|F\|_\infty
\left[
\frac1{1-|t|}
+\frac{|1-t|}{1-|t|^2}
\right].
\tag{26}
$$

Therefore

$$
\left|[s^L]\det[I+s\mathsf C_F]\right|
\le\frac{\|\mathsf C_F\|_1^L}{L!}
\le C_{t,L}\,e^{LY}.
\tag{27}
$$

Dominated convergence using (25) proves removal of the auxiliary-mode cutoff in each canonical coefficient. The scalar near-unit-circle modes have already been summed exactly in \(D_t\); their regulator cost in (26) is \(O(\delta_N^{-1})\).

There is no claim that \(\mathbb E\det[I+s\mathsf C_F]\) exists as an analytic grand-canonical function for nonzero \(s\). The bound \(\exp(|s|\|\mathsf C_F\|_1)\) involves an exponential of a lognormal-type random variable and is not an integrable majorant. Canonical coefficient extraction before averaging is consequently part of the statement, not optional notation.

For deterministic source truncation, (14) also gives

$$
T_M:=\sum_{m>M}|c_m|
\le
\frac{16}{(1-e^{-\beta})^2}
\frac{\rho^{M+1}}{(M+1)(1-\rho)}.
\tag{28}
$$

On the complete unit torus, the omitted logarithmic pair source has modulus at most \(N(N-1)T_M\). Thus a logarithmic number of regular modes makes this logarithmic error small uniformly in the actual regulator. This is an absolute source estimate; it gives no relative error bound after a potentially canceling signed integral.

## Exact rank calibration

The unrooted expression at the same parameters is

$$
Z_N=(1-t)^N t^{-N(N-1)/2}e^{-NG}
\mathbb E\left([s^N]\det[I+s\mathsf K_{e^X}]\right).
\tag{29}
$$

Equating (23) and (29) gives a canonical marked-rank relation with every source term retained:

$$
\boxed{
\mathbb E\left([s^{N-1}]
\det[I+s\mathsf C_{e^{X+H}}]\right)
=
N(1-t)e^{-G}\,
\mathbb E\left([s^N]
\det[I+s\mathsf K_{e^X}]\right).
}
\tag{30}
$$

For this relation the coefficients \(t,c_m\) are held fixed as the canonical degree changes. In the physical problem they retain their original \(\delta_N\). This is a rank step in a conditional family, not replacement of \(\delta_N\) by \(\delta_{N-1}\).

When the regular source is zero, the entire vacuum identity is explicit:

$$
\begin{aligned}
\det[I+s\mathsf C_1]
&=(1-t)\frac{d}{ds}(-s;t)_\infty,\\
[s^L]\det[I+s\mathsf C_1]
&=(L+1)(1-t)
\frac{t^{L(L+1)/2}}{(t;t)_{L+1}},\\
Z_N^{\rm scalar}&=\frac{(1-t)^N}{(t;t)_N}.
\end{aligned}
\tag{31}
$$

One proof of the first identity is to differentiate the Fredholm series for \(D_t\). A distinguished integration variable can be rotated to \(1\), because the vacuum kernel depends only on ratios. The Schur complement (20) then gives the derivative and its factor \(1-t\). The usual product expansion \(\det(I+sD_t)=(-s;t)_\infty\) gives the second line. This also checks the factor \(1/N\) and all scalar powers in (23).

For the full regular source, (30) replaces this vacuum derivative identity coefficient by coefficient. It includes the deterministic root shift \(H\). Dropping \(H\) would produce a different conditional integral.

## Population interpretation

Let the complete currents \(\mathcal S_r\) retain the actual coupled map and exactly \(r\) cap angles, as in the outer fold note. Their sum is the closed coupled cycle to which (8) applies:

$$
\sum_{r=0}^N\mathcal S_r=\mathcal C_N,
\qquad
\frac1{N!}\int_{\mathcal C_N}\mathcal W_N\,d\mu^N
=\text{the right side of (23)}.
\tag{32}
$$

Thus all higher-cap populations and the full outer completion can be organized into the rooted Fredholm minor (23). Individual cap populations have not been assigned product one-particle contours. When the one-free-particle decomposition is used instead, its exact complement is

$$
\sum_{r=2}^N Z_N^{(r\,{\rm cap})}
=Z_N-NP_N^{(1)}+(N-1)Z_N^{\rm all\,strip},
\tag{33}
$$

with \(Z_N\) now given by the explicit closed conditional formula (23). If \(P_N^{(1)}\) is evaluated through its Bethe bulk and the complete \(\mathsf B_{\rm out}-\mathsf E_{\rm out}\) boundary, those terms must still be included in (33). The homotopy does not imply that either outer term vanishes separately.

This closes the finite-rank geometric and operator representation of the population sum. The remaining analytic problem is a signed canonical estimate for (23), or for its difference from a selected strip contribution. The Gaussian average is complex, the rooted operator is generally nonnormal, and the regulator is rank dependent. No positivity, noncancellation, or pressure conclusion follows from the rank-one formula alone.
