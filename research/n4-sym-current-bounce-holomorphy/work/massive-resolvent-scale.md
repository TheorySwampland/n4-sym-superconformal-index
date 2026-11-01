# Massive Euclidean resolvent and its derivative remainder

A solvable scalar model on the smooth Euclidean AdS5 black brane has a genuinely Gevrey-2 derivative expansion in the inverse squared mass. Its exact spectral measure and signed resolvent remainder identify an optimal-truncation scale \(\exp(-\pi ML/2)\), where \(M\) is the scalar mass and \(L\) the AdS radius. For a first massive string level, \(ML\asymp\lambda^{1/4}\). This model does not establish that this contribution survives the full type-IIB thermal-current projection. It shows why iterating the known \(\gamma\nu^4\) correction alone cannot provide a remainder theorem for the complete string expansion.

## Geometry and operator

Use the Euclidean planar black-brane metric

\[
ds^2=F(r)d\tau^2+\frac{dr^2}{F(r)}
+\frac{r^2}{L^2}d\mathbf y^2,
\qquad F(r)=\frac{r^2}{L^2}\left(1-\frac{r_h^4}{r^4}\right),
\qquad \beta=\frac{\pi L^2}{r_h}.
\]

For a static homogeneous scalar, put \(x=(r_h/r)^4\in(0,1)\). Direct radial differentiation gives

\[
\nabla^2=\frac{16}{L^2}x^2\partial_x[(1-x)\partial_x],
\qquad P=-\frac{L^2\nabla^2}{16}
=-x^2\partial_x[(1-x)\partial_x].
\tag{1}
\]

After removing the constant radial volume factor, the Hilbert space is \(H=L^2((0,1),dx/x^2)\). Take the Friedrichs realization, whose horizon condition is regularity and whose quadratic form is \(\int_0^1(1-x)|v'|^2dx\). The curvature-shaped source is \(f(x)=x^2\): the black-brane Weyl square is proportional to \(L^{-4}x^2\). Its norm is \(\langle f,f\rangle_H=1/3\).

The quantity considered here is

\[
Q(m)=\langle f,(m^2+P)^{-1}f\rangle_H,
\qquad m=\frac{ML}{4}.
\tag{2}
\]

A Gaussian massive field with a linear source proportional to \(f\) generates this quadratic source functional, up to its coupling, volume, and \(L^2/16\) factors. These factors are deliberately excluded from \(Q\); the stated normalization is exact for (2).

## Exact spectral measure

Set \(z=2/x-1\). Then \(dx/x^2=dz/2\), with the orientation reversed at the endpoints, and

\[
P=-\partial_z[(z^2-1)\partial_z],
\qquad 1<z<\infty.
\]

This is the radial hyperbolic-plane Laplacian in \(z=\cosh\eta\). Its generalized eigenfunctions are \(P_{-1/2+is}(z)\), with eigenvalue \(t(s)=s^2+1/4\). In the normalization of the [Mehler–Fock transform, DLMF 14.20.11–12](https://dlmf.nist.gov/14.20#vi),

\[
\mathcal F(s)=\int_1^\infty f(z)P_{-1/2+is}(z)\,dz,
\qquad
f(z)=\int_0^\infty s\tanh(\pi s)\mathcal F(s)P_{-1/2+is}(z)\,ds.
\]

The factor \(1/2\) in the physical radial inner product must be retained in Plancherel's identity. A beta integral followed by Gauss summation gives, for \(\sigma>1/2\),

\[
\int_1^\infty\left(\frac2{z+1}\right)^\sigma
P_{-1/2+is}(z)\,dz
=\frac{2\Gamma(\sigma-1/2+is)\Gamma(\sigma-1/2-is)}{\Gamma(\sigma)^2}.
\tag{3}
\]

For clarity, write \(a=1/2-is\). Pfaff's transformation makes the integrand in the \(x\) coordinate proportional to \(x^{\sigma+a-2}{}_2F_1(a,a;1;1-x)\). Integrating its convergent series gives \(2\,{}_2F_1(a,a;\sigma+a;1)/(\sigma+a-1)\), which is (3). At \(\sigma=2\),

\[
\mathcal F(s)=\frac{2\pi(s^2+1/4)}{\cosh\pi s}.
\]

Consequently the exact positive measure is

\[
\boxed{
d\mu(s)=2\pi^2s(s^2+1/4)^2\tanh(\pi s)\operatorname{sech}^2(\pi s)\,ds,
\qquad
Q(m)=\int_0^\infty\frac{d\mu(s)}{m^2+s^2+1/4}.
}
\tag{4}
\]

## Derivative expansion and fixed-sign remainder

Let \(a_n=\int_0^\infty t(s)^n\,d\mu(s)=\langle f,P^nf\rangle_H\). Every moment is finite and strictly positive. The finite geometric identity gives, for every integer \(N\geq0\),

\[
Q(m)=\sum_{n=0}^{N-1}\frac{(-1)^na_n}{m^{2n+2}}+R_N(m),
\qquad
R_N(m)=\frac{(-1)^N}{m^{2N}}
\int_0^\infty\frac{t(s)^N}{m^2+t(s)}\,d\mu(s).
\tag{5}
\]

Thus \((-1)^NR_N>0\), and \(|R_N|\leq a_N/m^{2N+2}\). No subtraction of competing spectral signs enters this model. Its large-order moments obey

\[
\boxed{
a_n\sim\frac{8\pi^2\Gamma(2n+6)}{(2\pi)^{2n+6}},
\qquad n\to\infty.
}
\tag{6}
\]

Indeed, \(\tanh\pi s\operatorname{sech}^2\pi s=4e^{-2\pi s}[1+O(e^{-2\pi s})]\), and the saddle of the moment integral lies at \(s\sim n/\pi\). In that region \((s^2+1/4)^{n+2}/s^{2n+4}=1+O(1/n)\). The fixed bounded interval is negligible compared with the gamma integral. Equation (6) proves factorial growth of order two in \(m^{-2}\), not merely an upper bound compatible with several Gevrey orders.

For example, applying \(Px^k=-k(k-1)x^k+k^2x^{k+1}\) before taking the inner product gives

\[
a_0=\frac13,\qquad a_1=\frac13,\qquad
a_2=\frac8{15},\qquad a_3=\frac43,\qquad a_4=\frac{512}{105}.
\]

These also calibrate the factor of two in the spectral measure.

## Optimal remainder

Choose any integer sequence \(N(m)=\pi m+O(1)\). Under the probability measure \(t^N d\mu/a_N\), the variable \(s/m\) converges in probability to one: the leading density is a gamma density with shape \(2N+6\) and rate \(2\pi\). Since \(m^2/(m^2+t)\) is bounded between zero and one, (5) gives

\[
\frac{|R_N(m)|}{a_Nm^{-2N-2}}
=\frac1{a_N}\int\frac{m^2}{m^2+t}\,t^N d\mu
\longrightarrow\frac12.
\tag{7}
\]

Write \(k=2N+6=2\pi m+O(1)\). Combining (6) with Stirling's formula,

\[
\frac{a_N}{m^{2N+2}}
\sim 8\pi^2m^4\frac{\Gamma(k)}{(2\pi m)^k}
\sim8\pi^2m^{7/2}e^{-2\pi m}.
\]

Therefore

\[
\boxed{
R_{N(m)}(m)=(-1)^{N(m)}4\pi^2m^{7/2}e^{-2\pi m}[1+o(1)].
}
\tag{8}
\]

This sequence attains the asymptotic minimum among truncation orders. One way to locate the minimum is to use log convexity of the positive moments in (5): \(|R_{N+1}|/|R_N|\) increases with \(N\). A saddle expansion at \(N=\pi m+d\), with bounded \(d\), gives

\[
\frac{|R_{N+1}|}{|R_N|}
=1+\frac{4d+11}{2\pi m}+O(m^{-2}).
\]

It crosses one within a bounded distance of \(\pi m\); all such orders have the common leading value (8). Alternatively, Laplace's method in \(s=mu\) reduces the remainder near its saddle to

\[
8\pi^2m^4\int_0^\infty
\frac{u^{2N+5}e^{-2\pi mu}}{1+u^2}\,du,
\]

whose saddle at \(u=1+O(m^{-1})\) gives the same constant. The omitted \(1/4\) and hyperbolic-function corrections change this expression only relatively by \(o(1)\) in the contributing region.

This is an actual fixed-sign optimal-truncation error of a specified resolvent, rather than a dimensional estimate. It does not imply a separate, independently adjustable nonperturbative sector. The exact resolvent already fixes its own summation.

## Borel reconstruction and source geometry

The last distinction can be made explicit. Regard the expansion as an ordinary Gevrey-1 series in \(m^{-1}\), with only even inverse powers, and define

\[
\mathcal B(u)=\sum_{n=0}^\infty
\frac{(-1)^na_nu^{2n+1}}{(2n+1)!}
=\int_0^\infty\frac{\sin(\sqrt{t(s)}u)}{\sqrt{t(s)}}\,d\mu(s).
\tag{9}
\]

The integral is holomorphic for \(|\operatorname{Im}u|<2\pi\), and bounded on the real axis. Fubini's theorem then gives the exact positive-axis Borel sum

\[
Q(m)=\int_0^\infty e^{-mu}\mathcal B(u)\,du,
\qquad m>0.
\tag{10}
\]

There is no positive-axis summation ambiguity in this model. The Borel transform nevertheless has genuine boundary singularities: for \(v\uparrow2\pi\),

\[
\frac{\mathcal B(iv)}i
=\int\frac{\sinh(\sqrt t\,v)}{\sqrt t}\,d\mu
\sim\frac{96\pi^2}{(2\pi-v)^5}.
\]

The nearest source poles have a transparent geometry. With \(z=\cosh\eta\),

\[
x=\operatorname{sech}^2(\eta/2),
\qquad f=\operatorname{sech}^4(\eta/2).
\]

The closest complex poles occur at \(\eta=\pm i\pi\), corresponding to \(z=-1\). Each source transform decays as \(e^{-\pi s}\), and its squared spectral weight decays as \(e^{-2\pi s}\). The exponential in (8) is associated with this analytic source geometry. It has not been identified with a real bounce trajectory or with the Lorentzian current's complex-time singularity.

This exponential rate is not special to the power two. For \(f_\sigma=x^\sigma\), \(\sigma>1/2\), (3) and Stirling's formula give

\[
a_n^{(\sigma)}\sim
\frac{8\pi^2}{\Gamma(\sigma)^4}
\frac{\Gamma(2n+4\sigma-2)}{(2\pi)^{2n+4\sigma-2}},
\qquad
|R_{\pi m+O(1)}^{(\sigma)}|
\sim\frac{4\pi^2}{\Gamma(\sigma)^4}
m^{4\sigma-9/2}e^{-2\pi m}.
\]

Higher curvature-shaped powers change the polynomial prefactor while retaining this Gevrey order and exponential rate in the scalar model.

## Separated radial kernel

The same operator also supplies a complementary propagation calculation. Let

\[
\kappa=\sqrt{m^2+1/4},\qquad d=\kappa-\frac12,
\qquad z=\cosh\eta.
\]

The horizon-regular solution of \((m^2+P)v=0\) is \(P_d(z)\), while the boundary-normalizable solution is \(Q_d(z)\). The Legendre Wronskian gives the exact kernel relative to \(dz'/2\):

\[
\boxed{G_m(z,z')=2P_d(z_<)Q_d(z_>).}
\tag{11}
\]

Indeed, \((z^2-1)(P_dQ_d'-P_d'Q_d)=-1\), so the derivative jump yields \(2\delta(z-z')\), as required by this measure. The [large-degree Legendre asymptotics, DLMF 14.15.13–14](https://dlmf.nist.gov/14.15#iii), at fixed \(\eta,\eta'>0\) yield

\[
G_m(\cosh\eta,\cosh\eta')
=\frac{e^{-\kappa|\eta-\eta'|}}
{\kappa\sqrt{\sinh\eta\sinh\eta'}}[1+O(\kappa^{-1})].
\tag{12}
\]

The proper radial distance from the horizon is

\[
\rho(r)=\int_{r_h}^{r}\frac{dr'}{\sqrt{F(r')}}
=\frac L2\operatorname{arcosh}\left(\frac{r^2}{r_h^2}\right)
=\frac L4\eta.
\]

Thus the exponent in (12) is

\[
-\sqrt{M^2+4/L^2}\,|\rho-\rho'|
=-M|\rho-\rho'|+O(M^{-1}).
\]

For a source point at the smooth horizon itself, \(P_d(1)=1\) and the distinct endpoint asymptotic is

\[
G_m(1,\cosh\eta)=2Q_d(\cosh\eta)
\sim\sqrt{\frac{2\pi}{\kappa\sinh\eta}}e^{-\kappa\eta}.
\]

Positive sources with separated radial supports therefore give nonzero massive exchange with an exponential rate set by their minimum proper separation. This statement concerns the Euclidean scalar kernel. It supplies neither the current's source tensor nor its thermal analytic continuation, and it does not equate the constant \(2\pi\) in (8) with a real radial distance.

For separated compact smooth sources \(f,g\), every local coefficient \(\langle f,P^ng\rangle\) vanishes by locality, although the exact positive kernel pairing is nonzero when both sources are nonnegative and nontrivial. These compact sources are not globally analytic. This is a separate example of information invisible to a local derivative expansion, rather than an inference about the analytic profile \(x^2\).

## String scale and coupling qualification

Using \(L^2/\alpha'=\sqrt\lambda\), a first massive flat-space string level with \(M^2=4/\alpha'\) gives

\[
m=\frac12\lambda^{1/4},\qquad
m^{-2}=4\lambda^{-1/2},\qquad
e^{-2\pi m}=e^{-\pi\lambda^{1/4}}.
\tag{13}
\]

Curvature corrections can modify the mass and source data. Equation (13) identifies the scale in the specified leading mass model. In \(h=\lambda^{-1/2}\), its derivative series is Gevrey-2, whereas the iteration suggested by \(\gamma\nu^4\sim h^3\nu^4\) leads only conditionally to Gevrey-\(4/3\), as discussed in [the Gevrey continuation argument](gevrey-growth-obstruction.md). A contribution with the noncancelling coefficient growth (6) would preclude that stronger full-series Gevrey-\(4/3\) estimate. Its existence in the actual current response is not proved here.

Finite low-order cancellations do not settle this issue. For example,

\[
\widetilde Q(m)=Q(m)-\frac{a_0}{m^2}+\frac{a_1}{m^4}
\sim\frac{a_2}{m^6}-\frac{a_3}{m^8}+\cdots
\]

begins at \(h^3\) but retains the same large-order Gevrey class and optimal remainder. This finite-subtraction observation is a model calculation; it is not a derivation of IIB supermultiplet cancellations.

There is primary evidence that massive couplings to the massless sector cannot be discarded generically. [Agia, 2309.11538, section 3.2, Eq. (38)](https://arxiv.org/html/2309.11538v1#S3.SS2) computes the tree vertex between two massless NSNS states and a first-massive NSNS state. An explicit nonzero projection has opposite massless momenta along direction nine, massless polarizations \(e_2=e_3=(|1\rangle\langle2|+|2\rangle\langle1|)/\sqrt2\), and massive polarization \(E=H\otimes H\), where \(H=\operatorname{diag}(1,1,-2,0,\ldots)/\sqrt6\). The derivative contractions vanish and \(\operatorname{tr}(He_2He_3)=1/6\), giving \(\mathcal A_3=4\pi i g_s/(3\alpha')\) after removing the momentum delta function. Replacing direction two by an internal tangent direction gives a metric KK-vector-like polarization. More specifically to AdS5/CFT4, [Bootstrapping N=4 sYM correlators using Integrability and Localization, Eqs. (34)–(37)](https://arxiv.org/html/2412.00249#S2.SS4) extracts the positive first-massive scalar residue

\[
C^2_{2/\sqrt{\alpha'},0}=\frac{2G_5}{(\alpha')^{5/2}}>0
\]

from the Virasoro–Shapiro amplitude and relates it to vacuum Konishi exchange in the stress-tensor-multiplet correlator. These are on-shell or vacuum coupling statements. They do not compute a nonzero thermal massive-field tadpole or the full R-current coupling on the black brane.

To turn this model into a statement about the requested current, one must identify the relevant massive field, its kinetic mixing and mass, its background source, and the quadratic current insertion after combining the metric, RR fields, and S5 harmonic factors. One must then establish that the resulting mixed resolvent matrix element and its large-order part survive all relevant cancellations. The same-source positivity in (4) cannot be silently transferred to that mixed tensor contraction. Even proving a surviving Euclidean contribution would still leave the required off-strip continuation estimate.

The subsequent [supermultiplet component calculation](massive-supermultiplet-coupling.md) closes the vacuum projection part of this gap: the full selected R-current and an actual stress-tensor component couple nontrivially to an isolated Konishi scalar with nonzero bottom-component coefficient in the stated dimension range. The remaining unknown is the complete invariant thermal contraction, including nonlinear sources and induced local terms. Its higher-curvature source example shows why cubic nonvanishing alone does not establish the thermal coefficient.

The completed model therefore gives a concrete additional remainder scale already on a smooth Euclidean background. It does not prove a finite-coupling obstruction or a holomorphic extension for the exact thermal current.

## Numerical calibration

Direct quadrature of (4) gives \(\int d\mu=1/3\), agreeing with the radial norm. Evaluating the positive integral in (5), with \(N\) the nearest integer to \(\pi m-9/4\), gives the following ratios to the leading magnitude in (8):

| \(m\) | \(N\) | \(|R_N|/[4\pi^2m^{7/2}e^{-2\pi m}]\) |
| --- | --- | --- |
| 20 | 61 | 1.0383996070 |
| 40 | 123 | 1.0191245114 |
| 80 | 249 | 1.0088169061 |

These checks fix the normalization and support the limiting constant. The positive spectral representation and saddle estimate provide the argument for the asymptotic result.
