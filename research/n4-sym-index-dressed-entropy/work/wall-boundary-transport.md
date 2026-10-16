# Compact wall transport with an explicit boundary source

Date: 2026-10-17. This note derives the common-mass Ward equation on the actual compact trace polytope. It keeps the affine trace, the light hyperbolic gamma factor, every facet current, and the Weyl normalization. The equation is exact on the compact domain for the physical small Fourier kernel. It gives an exponentially small boundary operator between suitable analytic test classes. It does **not** yet bound the initial compact functional on the transported test class, and therefore does not prove the finite-\(\tau\) compact-wall estimate.

The completed-cycle transport is in [wall-transport.md](wall-transport.md), the affine completed minor is in [wall-minor.md](wall-minor.md), and the pure compact comparison is in [wall-contour.md](wall-contour.md). The obstruction to removing both endpoint currents by a common-mass vector field is recorded separately in [wall-face-hierarchy.md](wall-face-hierarchy.md).

A separate fixed-FI product argument now proves the actual compact upper bound in [wall-boundary.md](wall-boundary.md). It does not require the missing initial-functional estimate for the face hierarchy developed here.

## Compact face and measure

Fix

\[
n=N-1,\qquad K=N-\frac32,\qquad
\sigma=e^{-i\theta},\qquad 0<\theta<\frac\pi4,
\qquad X_\pm=\pm\sigma R.
\tag{1}
\]

Let \(E\) be a list of \(r\) fixed endpoint coordinates, let \(T=\sum_{e\in E}X_e\), and put \(m=n-r=N-h\), \(h=r+1\). The remaining compact section is

\[
\mathcal Q_m^T
=\{x=\sigma u:\ u_i\in[-R,R],\ \sum_i u_i=-\sigma^{-1}T\}.
\tag{2}
\]

For a full-dimensional section, use the induced holomorphic volume

\[
d\omega_m=\sigma^{m-1}dH_{m-1}(u)
=\sqrt m\,dx_1\cdots dx_{m-1}.
\tag{3}
\]

This differs from the delta-coordinate measure by the explicit factor \(\sqrt m\). All face equations below use (3) consistently. Set

\[
\begin{aligned}
w_\mu(x)&=e^{-\pi iKx^2}\Gamma_h(x+\mu;i,i)^3,\\
W_m(x;\mu)&=\prod_{i=1}^m w_\mu(x_i)D_m(x)^2,\\
\mathcal I_{E,\mu}[F]&=\frac1{m!}
\int_{\mathcal Q_m^T}W_m(x;\mu)F(x,\mu)\,d\omega_m.
\end{aligned}
\tag{4}
\]

External one-body factors and interactions with earlier fixed coordinates are retained in the test expression. They are not absorbed into the rank-\(m\) density in (4).

Write \(z_i=e^{2\pi x_i}\), \(p_k=\sum_i z_i^k\), and keep \(p_0=m\) separate. For a kernel \(c(z;p,\mu)\), use the contractions

\[
\mathcal E_m[c]=m c_0+\sum_{k\ne0}c_kp_k,
\qquad
C_i=c(z_i;p,\mu)-\frac1m\mathcal E_m[c].
\tag{5}
\]

The letter \(C_i\) in (5) denotes the centered source only. The one-body logarithmic-derivative coefficient below is denoted \(\mathfrak c_i\).

## Affine common-mass Ward equation

Keep \(N\), \(K\), and \(\mu\) unchanged on every face. Define

\[
\begin{gathered}
a=e^{-2\pi\mu},\qquad z_c=a(1-3/N),\qquad C_0=-2\pi iK,\\
H_i=-3\pi i\frac{z_i+a}{z_i-a},\qquad
\mathfrak c_i=C_0+H_i=-2\pi iN\frac{z_i-z_c}{z_i-a}.
\end{gathered}
\tag{6}
\]

For the kernel \(c\), set

\[
\begin{aligned}
c_*&=c(z_c)-\frac1m\mathcal E_m[c],\\
d_c(z)&=-\frac{z-a}{2\pi iN}
\frac{c(z)-c(z_c)}{z-z_c},\\
u_c&=\frac1m\mathcal E_m[d_c],\qquad
v_{c,i}=d_c(z_i)-u_c,\qquad
\lambda_c=c_*+C_0u_c.
\end{aligned}
\tag{7}
\]

The divided difference is removable at \(z_c\). These definitions give

\[
\sum_i v_{c,i}=0,\qquad
C_i=\mathfrak c_i v_{c,i}+u_cH_i+\lambda_c,
\qquad \sum_i d_c(z_i)H_i=-m\lambda_c.
\tag{8}
\]

Let \(V_i=\partial_{x_i}\log D_m^2\), and put

\[
S_c^T=
\operatorname{div}_{H_m}v_c+\partial_\mu u_c
+[T-m(\mu-i)]\lambda_c+v_c\cdot V.
\tag{9}
\]

All terms in (9) are periodic and holomorphic at collisions. In particular,

\[
\boxed{S_c^T=S_c^0+T\lambda_c.}
\tag{10}
\]

There is no replacement \(\mu\mapsto\mu-T/m\). To verify the sign in (10), use \(\sum_i x_i=-T\) in (8):

\[
v_c\cdot\nabla_x\log W_m+u_c\partial_\mu\log W_m
=\sum_i x_iC_i+[T-m(\mu-i)]\lambda_c+v_c\cdot V.
\tag{11}
\]

Consequently, for every holomorphic periodic test expression on a neighborhood of the compact domain,

\[
\boxed{
\mathcal I_E\!\left[\left(\sum_i x_iC_i\right)F\right]
=\mathfrak B_E[v_cF]
+\partial_\mu\mathcal I_E[u_cF]
+\mathcal I_E[-v_c\cdot\nabla_xF-u_c\partial_\mu F-S_c^TF].
}
\tag{12}
\]

Here \(\mathfrak B_E\) is the actual compact boundary flux. The vector field is holomorphic and tangent to the affine trace plane; it need not be real tangent to the chosen integration parametrization.

## Exact facet coefficient

For \(m\ge3\), the outward real-coordinate normal on \(u_j=\varepsilon R\) is

\[
\nu_{j,\varepsilon}
=\frac{\varepsilon}{q_m}\left(e_j-\frac1m\mathbf1\right),
\qquad q_m=\sqrt{\frac{m-1}{m}}.
\tag{13}
\]

For a trace-tangent field, \(v\cdot\nu_{j,\varepsilon}=\varepsilon v_j/q_m\). Fixing \(x_j=X_\varepsilon\) gives the child section \(\mathcal Q_{m-1}^{T+X_\varepsilon}\) with its induced volume \(d\omega_{m-1}\). The phases \(\sigma\) cancel between the coordinate vector and the volume form.

Define

\[
\mathcal C_X(z)=\prod_{i=1}^{m-1}4\sinh^2\pi(x_i-X),
\qquad Z=e^{2\pi X}.
\tag{14}
\]

If \(Fv\) is permutation-equivariant among the free coordinates, the \(m\) equal coordinate-face integrals cancel \(m/m!\). Thus

\[
\boxed{
\mathfrak B_E[vF]
=\frac1{q_m}\sum_{\varepsilon=\pm1}\varepsilon\,
w_\mu(X_\varepsilon)
\mathcal I_{E\cup\{X_\varepsilon\},\mu}
\!\left[\mathcal C_{X_\varepsilon}
(v_mF)|_{x_m=X_\varepsilon}\right].
}
\tag{15}
\]

There is no factor \(m\), \(N\), or \(m!\) left in an edge of (15). The product of its geometric factors through \(r\) edges is only \(\sqrt{n/(n-r)}\). In a hierarchy stopped at \(r\le\kappa N\), this remains bounded.

For completeness, at \(m=2,T=0\) the two coordinate descriptions of each endpoint coincide, so the right side of (15) has an additional factor \(1/2\). At other full-dimensional rank-two sections it has no such factor. A rank-one trace section is a point and has no boundary. Empty faces contribute zero; a section collapsed to a point while its expected dimension is positive has zero induced measure. These terminal qualifications do not enter a hierarchy stopped at \(m\ge(1-\kappa)N\).

Repeated freezing does not truncate after two endpoints merely because the original Vandermonde vanishes when two equal endpoints are frozen. Intermediate bulk derivatives act on the accumulated cross insertion. A vanishing insertion on one face can have a nonzero derivative before the next restriction.

## Restriction of one global source

Suppose the original trace-zero insertion has the form

\[
R(x)=A(p^{\rm all},\mu)+\sum_{i=1}^{n}x_i
b(z_i;p^{\rm all},\mu).
\tag{16}
\]

The physical kernel \(b\) has the one-body and pair form in [wall-transport.md, equation (3)](wall-transport.md). The original zero-sum projection may be omitted in (16) because \(\sum_i x_i=0\).

For a fixed list \(E\), put \(p_k^E=\sum_{e\in E}e^{2\pi kX_e}\), and define

\[
\begin{aligned}
b_E(z;p,\mu)&=b(z;p+p^E,\mu),\\
B_{E,i}&=b_E(z_i)-\frac1m\mathcal E_m[b_E],\\
A_E(p,\mu)&=A(p+p^E,\mu)
+\sum_{e\in E}X_e b(e^{2\pi X_e};p+p^E,\mu)
-\frac{T}{m}\mathcal E_m[b_E].
\end{aligned}
\tag{17}
\]

Then the restriction of the original source is exactly

\[
R_E=A_E+\sum_{i=1}^m x_iB_{E,i}.
\tag{18}
\]

In particular \(R_E|_{x_m=X}=R_{E\cup\{X\}}\). The term \(-T\mathcal E_m[b_E]/m\) is essential. Boundary restriction introduces no new nonperiodic source beyond (18).

Set

\[
J_{E,t}(F)=\mathcal I_E[e^{tR_E}F].
\tag{19}
\]

For another kernel \(c\), let

\[
(\mathscr L_{B_E}c)_i
=v_c\cdot\nabla_xB_{E,i}+u_c\partial_\mu B_{E,i},
\qquad c_t=(I+t\mathscr L_{B_E})^{-1}b_E.
\tag{20}
\]

As usual, a kernel representative for \(\mathscr L c\) is used before subtracting its mean. Write \(u_t=u_{c_t}\), \(v_t=v_{c_t}\), and define

\[
G_{E,t}=S_{c_t}^T
+t\bigl(v_t\cdot\nabla_xA_E+u_t\partial_\mu A_E+v_t\cdot B_E\bigr)
-A_E.
\tag{21}
\]

Applying (12) with test \(e^{tR_E}F\), and using \(c_t+t\mathscr L_{B_E}c_t=b_E\), proves

\[
\boxed{
\begin{aligned}
\partial_tJ_{E,t}(F)
={}&\partial_\mu J_{E,t}(u_tF)
+J_{E,t}[-v_t\cdot\nabla_xF-u_t\partial_\mu F-G_{E,t}F]\\
&+\frac1{q_m}\sum_{\varepsilon=\pm1}\varepsilon\,
w_\mu(X_\varepsilon)
J_{E\cup\{X_\varepsilon\},t}
\!\left[\mathcal C_{X_\varepsilon}
(v_{t,m}F)|_{x_m=X_\varepsilon}\right].
\end{aligned}
}
\tag{22}
\]

Equation (22) is a linear hierarchy for the family of compact functionals. Its coefficients are explicit analytic functions. It does not identify a compact functional with its completed magnetic value.

## Analytic coefficient bound

Fix \(R\), a pole-free mass neighborhood, and sufficiently separated annuli. The constants in this section can depend on these fixed domains. Let \(D\) dominate the endpoint letters and the magnetic root annulus. On the family of independent-power-sum balls

\[
|p_k|\le H D^{|k|},\qquad 1\le H\le C_*N,
\tag{23}
\]

assume the physical one-body and pair Fourier coefficients, with the required fixed number of derivatives and annular weights, have norm at most \(\epsilon\). On a face with \(r\) fixed letters the effective size is \(H+r\). Write \(\widehat H=H+r+1\), and take \(\widehat H\le C_*'N\).

The fixed physical kernel obeys

\[
\|b_E\|\le C\widehat H\epsilon,\qquad
\|d_c\|+|u_c|\le C\|c\|/N,
\qquad
|\mathcal V_k(c)|
\le C_k(1+H/N)\|c\|,
\tag{24}
\]

where

\[
\mathcal V_k(c)=2\pi k\bigl(\mathcal E_m[z^kd_c]-u_cp_k\bigr).
\tag{25}
\]

The constants \(C_k\) are summable against the stronger Fourier weights of the fixed kernel. A representative for the operator in (20) is

\[
2\pi z(d_c-u_c)\partial_zb_E
+\sum_{k\ne0}\mathcal V_k(c)\partial_{p_k}b_E
+u_c\partial_\mu b_E.
\tag{26}
\]

Every derivative in (26) acts on the fixed kernel \(b_E\), not on \(c\). The divided-difference map is bounded on the same annulus, since its singularity at \(z_c\) is removable and \(z_c\) stays away from both annular boundary circles. Laurent contraction is bounded because the kernel annulus strictly contains the power-sum radius. Therefore

\[
\boxed{\|\mathscr L_{B_E}\|\le C\epsilon(1+\widehat H/N).}
\tag{27}
\]

For sufficiently small fixed \(\epsilon\), its Neumann inverse exists uniformly for \(0\le t\le1\). In particular it exists both on the small virtual balls \(H=O(h)\) and on a ball \(H=O(N)\) containing the actual compact electric alphabet. This proves (22) on the actual compact domain for the full time interval; no analytic continuation from a merely formal compact Taylor series is needed.

On virtual balls with \(\widehat H=O(h)\),

\[
\|c_t\|\le Ch\epsilon,\qquad
\|d_{c_t}\|+|u_t|+|v_t|\le Ch\epsilon/N,
\qquad |\lambda_{c_t}|\le Ch\epsilon.
\tag{28}
\]

For the physical periodic source, after extracting any separately recorded scalar, its value and first derivatives give

\[
|G_{E,t}|\le C Nh(1+R)\epsilon,
\qquad |T|\le(h-1)R.
\tag{29}
\]

Here (29) uses the actual periodic coefficient bounds, not the assertion that an arbitrary periodic \(A\) is small. More generally one keeps the explicit \(A_E\) and its first-derivative norms in (21).

## Boundary symbol bound

The cross factor has a polynomial representative with no root separation:

\[
\boxed{
\mathcal C_X(p)
=Z^{-(m-1)}e^{2\pi(T+X)}
\left[\sum_{j=0}^{m-1}(-Z)^{m-1-j}e_j(p)\right]^2.
}
\tag{30}
\]

The determinant factor in (30) uses the child trace \(\prod_i z_i=e^{-2\pi(T+X)}\). Use the stable expression

\[
\sum_{j\ge0}e_j(p)u^j
=\exp\!\left[\sum_{k\ge1}\frac{(-1)^{k-1}}k p_ku^k\right].
\tag{31}
\]

On \(|u|=(2D)^{-1}\), (23) gives \(|e_j(p)|\le e^{CH}(2D)^j\). Thus, for \(|T|\le(h-1)R\) and \(H=O(h)\),

\[
\|\mathcal C_X\|\le
\exp\{CN(1+R+\log D)+Ch\}.
\tag{32}
\]

This is a bound on the stable polynomial expression on the evolving alphabet. It does not continue a reduced initial complementary-root expression beyond its validity.

The one-body endpoint weight satisfies

\[
|w_\mu(X_\pm)|
\le\exp\{-\pi K\sin(2\theta)R^2+C(R^2+R+1)\}.
\tag{33}
\]

The gamma bound in (33) follows from its quadratic asymptotic on the two fixed tilted rays; bounded portions are pole-free. Combining (28), (32), and (33) gives an edge multiplier of size at most

\[
\frac{Ch\epsilon}{N}
\exp\{-N[\pi\sin(2\theta)R^2-C(1+R+\log D)]
+C(R^2+R+1)\}.
\tag{34}
\]

For \(\log D=O(1+R)\), a sufficiently large fixed \(R\) gives exponential suppression in \(N R^2\). Constants must be tracked if the mass or annulus domain subsequently grows with another parameter.

There is a necessary domain qualification in interpreting (34) as an operator norm. Restriction replaces a parent power sum by \(p_k+Z^k\). If \(|Z^{\pm1}|\le D\), the parent test is required on a ball with radius parameter at least \(H+1\) when the child is tested on radius \(H\). Thus the edge bound has the form

\[
\|\mathcal B_{E,\pm}F\|_H
\le \text{the factor in (34)}\,\|F\|_{H+1},
\tag{35}
\]

with harmless fixed enlargements of the annuli and mass neighborhood. It is not a bounded map using only the norm of \(F\) on the smaller parent virtual ball. A compatible family of analytic norms, or a specified growth class for the transported physical expressions, is needed in an iterated hierarchy.

## Remaining initial-value issue

The coefficients, facet normalization, and exact compact differential equation are now explicit. The following additional estimate would make them into a finite-\(\tau\) compact-wall bound: uniform control of the **pure compact** initial functionals \(J_{E,0}\) on every test produced by the bulk characteristic flow and the boundary operators in (22), with the expected \(e^{CNh(1+R)}\) loss for \(h\le\kappa N\).

The existing pure compact comparison proves the needed statement for the uninserted partition function. It does not establish this functional bound for arbitrary analytic power-sum tests. Nor does the completed magnetic insertion identity automatically provide it. Polynomial insertions on unbounded straight tails can incur a Gaussian moment loss of order \(e^{C\,\mathrm{degree}^2/N}\), which cannot be summed using only exponential Fourier decay.

The physical class is more specific: it consists of the transported small periodic exponential and the accumulated stable cross polynomials. Its norms can be followed simultaneously on the balls (23), including the additive radius shift in (35). Establishing its compact initial bound, or replacing the tail comparison by a bounded-strip completion on which that class remains controlled, is the unresolved step. No compact norm theorem or positive lower bound is claimed here.
