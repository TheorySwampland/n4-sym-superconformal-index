# Exact neutral-insertion reconstruction

Date: 2026-10-28. Eleventh analytic batch. Status: exact finite-rank reconstruction of the original gauge current by a finite band of neutral trace insertions, with complete four-charge error bounds. A separate norm bound excludes subquadratic-cost reconstruction from fixed strong filters alone. The retained macroscopic signed insertion band is not evaluated. These statements do not extend the strong-filter asymptotic to weak strength.

The full unit entry and tenth continuation were reread. This note preserves the exact filter identities needed by [the center-partition construction](filter-partition-pressure.md) and [the strength-complement current](filter-complement-current.md). It uses no numerical scan or independent review. All physical source modes, the SU subtraction, and the original charge basis remain unchanged.

## Exact filter and insertion current

Write \(n=N^2\), \(p_m(U)=\operatorname{Tr}U^m\), and fix \(0<\mathfrak q<1\). Let \(z_m\) be either the fixed real witness moments or the zero sequence. Define the nonnegative gauge distance on the unitary cycle by

\[
D_N(U,\psi)=\sum_{m\ge1}\frac{\mathfrak q^m}{m}
\left|p_m(U)-Nz_me^{im\psi}\right|^2.
\tag{1}
\]

For general centers with \(|z_m|\le1\),

\[
0\le D_N\le nD_{\max},\qquad
D_{\max}=-4\log(1-\mathfrak q).
\tag{2}
\]

For the zero center, the sharper value \(D_{\max}=-\log(1-\mathfrak q)\) is valid. All series converge uniformly on the unitary cycle. Their holomorphic gauge extensions use \(p_{-m}\) instead of complex conjugation and converge on a fixed annulus.

At strength \(s\), put

\[
\Phi_{N,s}(U)=\int_0^{2\pi}e^{-sD_N(U,\psi)}
\frac{d\psi}{2\pi},
\]
\[
I_N(s;X)=\int_{SU(N)}\Phi_{N,s}(U)
e^{S_N(X,U)}\,dU,
\qquad
S_N=\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1).
\tag{3}
\]

The physical relation \(q=xuv/p\) is always imposed. For fixed rank and strict external fugacities, (2) makes (3) entire in \(s\). Differentiation is exact:

\[
(-1)^k\partial_s^k I_N(s;X)
=\int_{SU(N)}e^{S_N(X,U)}
\int_0^{2\pi}D_N^k e^{-sD_N}
\frac{d\psi}{2\pi}\,dU.
\tag{4}
\]

These insertions carry no physical fugacity charge. They are not additional letters of the N=4 theory, and no unsigned cohomology interpretation is used.

Fix \(\Lambda>0\). Define the complete finite insertion packet

\[
\Pi_{N,K}(U)=\int_0^{2\pi}
e^{-\Lambda D_N}
\sum_{k=0}^{K}\frac{(\Lambda D_N)^k}{k!}
\frac{d\psi}{2\pi},
\]
\[
\boxed{
\mathcal J_{N,K}(X)
=\int_{SU(N)}\Pi_{N,K}(U)e^{S_N(X,U)}\,dU
=\left.\sum_{k=0}^{K}
\frac{(-\Lambda)^k}{k!}\partial_s^k I_N(s;X)
\right|_{s=\Lambda}.}
\tag{5}
\]

On the unitary cycle, \(0\le\Pi_{N,K}\le1\), and the infinite sum equals one exactly. Hence

\[
I_N(X)=\mathcal J_{N,K}(X)+\mathcal E_{N,K}(X),
\]
\[
\mathcal E_{N,K}(X)=\int_{SU(N)}
(1-\Pi_{N,K}(U))e^{S_N(X,U)}\,dU.
\tag{6}
\]

The coefficient of every original four-charge monomial obeys the same identity. There is no scalar-contour deformation or pole crossing in (4)–(6).

## A finite macroscopic upper cutoff

Set \(K_N=\lceil\Theta n\rceil\), with \(\Theta>\Lambda D_{\max}\). The omitted multiplier in (6) is an averaged Poisson upper tail. Monotonicity in its mean and the exponential Markov inequality give

\[
0\le1-\Pi_{N,K_N}\le e^{-n\mathcal I(\Theta)},
\]
\[
\boxed{
\mathcal I(\Theta)
=\Theta\log\frac{\Theta}{\Lambda D_{\max}}
-\Theta+\Lambda D_{\max}>0.}
\tag{7}
\]

This bound is uniform in the entire gauge group, the center angle, and rank. The ceiling in \(K_N\) only strengthens the bound. In particular \(\mathcal I(\Theta)\to\infty\) as \(\Theta\to\infty\).

On a fixed strict physical Cauchy torus with radii \(R\), let

\[
C_R=\sum_{m\ge1}\frac{\sup_{X\in\mathcal T_R}|f_m(X)|}{m}<\infty.
\tag{8}
\]

Since \(|p_mp_{-m}-1|\le n-1\), the **complete original coefficient error** satisfies

\[
\boxed{
|[X^a]\mathcal E_{N,K_N}|
\le R^{-a}\exp\{n(C_R-\mathcal I(\Theta))\}
\qquad(a\in\mathbb Z^4).}
\tag{9}
\]

No physical source or gauge configuration is omitted in this estimate. For a local window at \(\alpha\), its upper quadratic error rate is at most

\[
C_R-\mathcal I(\Theta)-\alpha\cdot\log R,
\tag{10}
\]

after taking the rank limit first and then shrinking the window. Choosing \(\Theta\) large gives any prescribed negative raw error rate.

The entire four-charge Gaussian tail is controlled as well. For the raw error norm at fixed \(\kappa>0\), completing the square in all four charge coordinates yields

\[
\limsup_{N\to\infty}\frac1{2n}
\log\sum_{a\in\mathbb Z^4}
|[X^a]\mathcal E_{N,K_N}|^2
e^{-2\kappa|a-n\alpha|_2^2/n}
\]
\[
\boxed{\le
C_R-\mathcal I(\Theta)-\alpha\cdot\log R
+\frac{|\log R|_2^2}{4\kappa}.}
\tag{11}
\]

The discrete Gaussian contributes only a polynomial factor. If an add-one convention is inserted into this error norm, take the maximum of the displayed upper bound with zero.

Thus a finite \(O(N^2)\)-order packet of actual neutral insertions reconstructs the original coefficient current with any desired exponential accuracy. It does not follow that those macroscopic derivatives can be evaluated by differentiating the known fixed-strength asymptotic.

## Zero-center lower cutoff

The fresh [center-partition theorem](filter-partition-pressure.md) uses the zero-center specialization of (1). Then

\[
D_N^0(U)=\sum_{m\ge1}\frac{\mathfrak q^m}{m}p_mp_{-m},
\qquad
H_N(z;X)=\int_{SU(N)}
e^{S_N(X,U)-\Lambda(1-z)D_N^0(U)}\,dU.
\tag{12}
\]

Its value at \(z=1\) is the full original index. Its Taylor coefficients are complete neutral-insertion currents with the original source and normalization:

\[
H_{N,k}(X)=[z^k]H_N(z;X)
=\int_{SU(N)}e^{S_N-\Lambda D_N^0}
\frac{(\Lambda D_N^0)^k}{k!}\,dU.
\tag{13}
\]

Choose the strict physical external radii

\[
|x|=|u|=|v|=r=e^{-1/(10M)},
\qquad |p|=|q|=r^{3/2},
\tag{14}
\]

and increase the fixed \(\Lambda\) so that \(|f_m|\le\Lambda\mathfrak q^m/2\) uniformly on their full phase torus. For every \(|z|\le1/2\),

\[
\operatorname{Re}\{f_m-\Lambda(1-z)\mathfrak q^m\}\le0.
\]

Therefore normalized Haar measure gives the rank-independent bound

\[
\boxed{
|H_N(z;X)|\le
\exp\left(\sum_{m\ge1}\frac{|f_m(X)|}{m}\right)
\le e^{C_R}
\qquad(|z|\le1/2).}
\tag{15}
\]

The prefactor on the right is precisely the bound on the original SU singlet term; it is not multiplied by \(N^2\). Marker Cauchy extraction then gives \(|H_{N,k}(X)|\le2^k e^{C_R}\). Consequently the complete packet with \(k\le\lfloor\eta n\rfloor\) has original local coefficient error rate at most

\[
h_B+\eta\log2,
\qquad h_B=\frac{1+2B}{10M},
\quad \alpha=(1,B,B,0).
\tag{16}
\]

For \(M\) large enough that \(h_B<B/100\), take \(\eta=B/100\). The rate in (16) is then less than \(B/50\), strictly below either gravitational target. This proof includes the whole marker disk, the whole external phase torus, and every gauge configuration. Positivity is used only for the filter multiplier on the unitary cycle, not for the signed physical source.

The same four-charge Gaussian calculation adds \(|\log R|_2^2/(4\kappa)\) to (16), retaining the complete charge tail. The center-partition parent records the chosen sufficient strengths and error comparisons.

## Finite neutral band carrying the original test

Combining (7)–(11) with (15)–(16), define

\[
\boxed{
\mathcal B_{N,\eta,\Theta}(X)
=\sum_{\lfloor\eta N^2\rfloor<k\le\lceil\Theta N^2\rceil}
H_{N,k}(X).}
\tag{17}
\]

Both errors are complete original four-charge arrays: the lower packet has the stated subgravity cap, and the upper packet has any prescribed negative rate after choosing the fixed \(\Theta\) sufficiently large. Thus the original entropy-equality test at the two small-charge targets transfers to the **finite signed band** (17). No individual insertion order is substituted for that completed band.

The full high-insertion multiplier before the upper cutoff is the actual Poisson-tail filter

\[
1-e^{-\Lambda D_N^0}
\sum_{k=0}^{\lfloor\eta N^2\rfloor}
\frac{(\Lambda D_N^0)^k}{k!}\in[0,1].
\tag{18}
\]

It retains its entire analytic transition region. A hard gauge-moment mask is not transported through a complex contour. The rate of (17) is still unevaluated; this is an exact complete remainder with controlled errors, not an original-index entropy theorem.

## Cost of reconstruction from strong filters alone

There is a separate obstruction to a simple continuation shortcut. Use the nonzero witness center, with \(z_1^2=w>0\). At an SU clock matrix \(U_N\), a common phase can impose determinant one while retaining \(p_1(U_N)=0\). Thus

\[
D_N(U_N,\psi)\ge n\mathfrak q w
\qquad\text{for every }\psi.
\tag{19}
\]

For every complex strength with \(\operatorname{Re}s\ge s_0>0\),

\[
|\Phi_{N,s}(U_N)|\le e^{-s_0\mathfrak q w n}.
\tag{20}
\]

Suppose a gauge-independent finite-variation combination of such strong filters approximates the identity uniformly with error at most \(\varepsilon<1\):

\[
\left|1-\int\Phi_{N,s}(U)\,d\mu_N(s)\right|
\le\varepsilon,
\qquad\operatorname{supp}\mu_N
\subset\{\operatorname{Re}s\ge s_0\}.
\]

Evaluation at the clock gives the exact lower bound

\[
\boxed{\|\mu_N\|_{\rm TV}
\ge(1-\varepsilon)e^{s_0\mathfrak q wN^2}.}
\tag{21}
\]

Thus this class of uniform strong-filter reconstructions cannot have subquadratic coefficient norm. This does not exclude a coherent signed reconstruction with a controlled exponential cost, a center frame, or an actual continuation through weaker strengths.

The direct Taylor packet exhibits the same scale. If \(K_N=o(n)\), then at the clock

\[
\Pi_{N,K_N}(U_N)
\le e^{-\Lambda\mathfrak q w n}
\sum_{k=0}^{K_N}\frac{(\Lambda nD_{\max})^k}{k!}
=e^{-\Lambda\mathfrak q w n+o(n)}.
\tag{22}
\]

Subextensive neutral insertion order cannot approximate the identity there. The factorial estimate uses
\(K_N\log(e\Lambda nD_{\max}/K_N)=o(n)\). The sufficient complete reconstruction (7) requires a macroscopic insertion range, consistently with (22).

## Remaining continuation

Equations (4)–(18) are exact current identities and error estimates. They do not interchange a fixed-rank strength limit with the rank limit. In particular, the known \(1+O(e^{-cN})\) strong-filter amplitude is not automatically uniform under \(O(N^2)\) strength derivatives: Cauchy differentiation can amplify its error exponentially at that order.

The finite neutral band, the weak-strength current, and the nonzero-center strength bands are different exact representations. Their complements must be retained until a common signed estimate is proved. The present result locates a complete finite carrier and quantifies the cost of one proposed shortcut; it does not estimate its remaining signed rate.
