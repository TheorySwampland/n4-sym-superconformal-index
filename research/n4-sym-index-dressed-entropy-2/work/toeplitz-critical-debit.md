# Complete Toeplitz debit at the critical quadratic bound

Date: 2026-10-28. Twelfth analytic batch. Status: a complete signed linear-source estimate, uniform on compact analytic potential families, without a positive-equilibrium-density hypothesis. The comparison is the explicit quadratic Szegő bound; it need not equal the real pressure in a gapped phase. This extension controls the entire bounded auxiliary annulus in [the mixed-strength cycle](mixed-strength-cycle.md). The new derivation awaits independent review.

The unit entry and eleventh continuation were reread. The whole-cycle estimates from [the linear-source debit](toeplitz-annulus-debit.md) are reused; only the missing uniform critical-energy argument is supplied here. No numerical scan or independent review was performed.

## Uniform theorem

Let \((V,W)\) range over a compact family of real-valued periodic functions, with holomorphic extensions and uniform bounds on a common complex strip. Assume that no \(W\) is constant. Equivalently, after shrinking to a closed parameter family, suppose

\[
\int_{-\pi}^{\pi}|W'(\theta)|^2
\frac{d\theta}{2\pi}\ge\delta^2>0.
\tag{1}
\]

Write

\[
V(\theta)=v_0+
\sum_{m\ge1}(v_me^{im\theta}+\overline{v_m}e^{-im\theta}),
\]
\[
P_2(V)=v_0+\sum_{m\ge1}m|v_m|^2.
\tag{2}
\]

Then there are uniform constants \(d>0\) and \(C<\infty\) such that the entire normalized unitary integral obeys

\[
\boxed{
\left|\int_{U(N)}
\exp\left[N\sum_{j=1}^N
\{V(\theta_j)+iW(\theta_j)\}\right]dU\right|
\le\exp\{N^2(P_2(V)-d)+CN\log(N+1)\}.}
\tag{3}
\]

Every gauge configuration is included. The result does not require
\(1+2\operatorname{Re}\sum m v_me^{im\theta}\) to be positive. When that formal density is inadmissible, its failure gives part of the real-energy gap rather than invalidating the estimate.

The unitary integral in (3) is the complete auxiliary Toeplitz integral. It does not authorize the same graph in a model with additional pair poles; any such application requires its own exact cycle identity.

## Exact zero-deficit set

For a probability measure \(\rho\) with moments \(z_m\), the real Haar-plus-potential energy is

\[
\mathcal E_V(\rho)
=P_2(V)-\mathcal D_V(\rho),
\qquad
\mathcal D_V(\rho)=
\sum_{m\ge1}\frac{|z_m-m\overline{v_m}|^2}{m}\ge0.
\tag{4}
\]

The sum is allowed to be infinite. Its zero set consists of a single possible measure, with formal density

\[
\rho_V(\theta)=
1+2\operatorname{Re}\sum_{m\ge1}m v_me^{im\theta}.
\tag{5}
\]

If this real analytic function takes a negative value, no probability measure has zero deficit. If it is nonnegative, it has integral one and is positive except at a set of Lebesgue measure zero: a nonzero real analytic function cannot vanish on an interval. Fourier uniqueness identifies the zero-deficit probability measure with (5).

Define the imaginary phase force

\[
Q_W(\rho)=\int|W'(\theta)|^2\,d\rho(\theta).
\tag{6}
\]

Whenever \(\mathcal D_V(\rho)=0\), equation (5) and the nonconstancy of \(W\) imply

\[
Q_W(\rho)>0.
\tag{7}
\]

Indeed \(W'\) is a nonzero real analytic function, so its zero set has measure zero, whereas (5) is a nonnegative density of mass one. This argument includes a formal equilibrium density that touches zero at isolated points.

The probability-measure space is weakly compact. The analytic potential family is compact, \(\mathcal D_V\) is lower semicontinuous, and \(Q_W\) is jointly continuous. Consequently there exist uniform \(\varepsilon,\gamma>0\) such that

\[
\boxed{
\mathcal D_V(\rho)\le2\varepsilon
\quad\Longrightarrow\quad Q_W(\rho)\ge2\gamma.}
\tag{8}
\]

If the zero-deficit set is empty, the conclusion follows by choosing \(\varepsilon\) below its positive minimum. Otherwise, a sequence violating (8) would have a convergent subsequence with zero deficit and zero force, contradicting (7). Thus no unexamined gapped-density region remains at the quadratic upper threshold.

## Actual finite-rank energy and force

As in the previous linear-source proof, use \(b_N=e^{-1/N}\) in the exact Haar smoothing inequality. It gives the pointwise upper bound

\[
\log\left(|\Delta(U)|^2e^{N\sum_iV(\theta_i)}\right)
\le N^2\{P_2(V)-\mathcal D_{N,V}(U)\}
+O(N\log(N+1)),
\tag{9}
\]
\[
\mathcal D_{N,V}(U)=
\sum_{m\ge1}\frac{b_N^m}{m}
\left|\frac{p_m(U)}N-mb_N^{-m}\overline{v_m}\right|^2.
\tag{10}
\]

All constants are uniform on the compact analytic family. The smoothing constant differs from (2) by \(O(N^{-1})\), and its diagonal prefactor costs \(O(N\log N)\).

The finite-rank force is

\[
Q_{N,W}(U)=\frac1N\sum_i|W'(\theta_i)|^2.
\]

Uniformly for all sufficiently large ranks,

\[
\boxed{
\mathcal D_{N,V}(U)\le\varepsilon
\quad\Longrightarrow\quad Q_{N,W}(U)\ge\gamma.}
\tag{11}
\]

One can prove (11) directly by contradiction. Take a sequence of empirical measures and potentials, pass to a weak/analytic convergent subsequence, and retain any fixed number of nonnegative terms in (10). Finite-mode convergence gives a limiting measure with \(\mathcal D_V\le\varepsilon\), while continuity of \(|W'|^2\) gives \(Q_W\le\gamma\). This contradicts (8). The argument retains the full smoothed tail and applies to every actual gauge configuration.

## One complete holomorphic graph

Use the same whole-cycle graph as in the previous theorem,

\[
\theta_i\longmapsto\theta_i+i s W'(\theta_i),
\tag{12}
\]

with a fixed sufficiently small positive \(s\). Uniform analytic-strip bounds give constants \(s_0,C_2>0\) such that for \(s\le s_0\):

* The entire homotopy remains in the common holomorphic annulus, with no finite source pole.
* Coincident eigenvalues keep the same displacement, so Haar zeros stay zeros and their logarithmic modulus cost is at most \(C_2s^2N^2\).
* The source's first real variation is exactly \(-sN^2Q_{N,W}\), and its complete Taylor remainder is bounded by \(C_2s^2N^2\), after enlarging \(C_2\) once.
* The pulled-back diagonal Jacobian has logarithm \(O(N)\).

These are the unchanged analytic estimates in [toeplitz-annulus-debit.md](toeplitz-annulus-debit.md), equations (15)–(19). Inserting (9) gives the complete pullback upper action

\[
N^2\{P_2(V)-\mathcal D_{N,V}
-sQ_{N,W}+C_2s^2\}
+O(N\log(N+1)).
\tag{13}
\]

Choose

\[
0<s\le
\min\left\{s_0,\frac{\gamma}{4C_2},
\sqrt{\frac{\varepsilon}{4C_2}}\right\}.
\tag{14}
\]

On \(\mathcal D_{N,V}\le\varepsilon\), (11) lowers (13) by at least \(3s\gamma N^2/4\). On its entire complement, \(Q_{N,W}\ge0\) and the real deficit lowers it by at least \(3\varepsilon N^2/4\). Equation (3) follows, for example with

\[
\boxed{d=\min\{s\gamma/2,\varepsilon/2\}>0.}
\tag{15}
\]

The two regions partition only the estimate of one complete deformed cycle. No hard boundary is moved, and no phase-force-zero or gapped-density sector is discarded.

## Critical Gaussian comparison

At a physical first mode \(f_1=1-i\beta\), \(\beta\ne0\), rotate its standard Gaussian plane by a fixed phase \(g=e^{2i\vartheta}\) satisfying

\[
g=\frac{1-i\beta}{\sqrt{1+\beta^2}}.
\tag{16}
\]

Its quadratic absolute Szegő margin vanishes, but the central signed precision has

\[
\operatorname{Re}\{g(1-f_1)\}
=\frac{\beta^2}{\sqrt{1+\beta^2}}>0.
\tag{17}
\]

The first-mode imaginary linear potential is nonconstant on every bounded auxiliary annulus separated from zero. A bounded analytic higher bath cannot cancel its first Fourier coefficient. Equation (3) therefore supplies a positive loss on the entire such annulus even when its real linear-source equilibrium density is not positive.

The far first-field tail and the large higher-bath region still require their own complete Gaussian estimates. Once those are supplied, a small negative perturbation of the absolute quadratic margin can be absorbed by (15). This permits an open physical neighborhood extending to \(\operatorname{Re}f_1>1\); it is not restricted to an absolutely dominated Gaussian half-plane. The mixed-cycle companion performs that full assembly and retains the exact original coherent return.
