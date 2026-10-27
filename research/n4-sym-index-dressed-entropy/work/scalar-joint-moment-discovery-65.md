# Positive-measure trial for the joint moment envelope

Date: 2026-10-27. Batch 65, baseline `fcae678`. One bounded new diagnostic evaluates the complete physical energy on actual positive eigenvalue measures, retaining their joint Fourier moments. It accompanies the [joint-moment coefficient transfer](scalar-common-moment-hierarchy-65.md). The located trial values remain above the benchmark comparison at the six radii tested. They are neither global upper certificates nor a proof of a uniform obstruction over all radii.

The [runner](scalar-joint-moment-discovery-65.py) and [saved result](scalar-joint-moment-discovery-65.json) preserve the calculation. It completed in about 1.61 seconds and is not a rerun of the earlier positive-part phase search. No further search or certification was performed after Owner's weekly-quota threshold was reached.

## Actual measure and physical source

For \(\kappa\ge0\), use the positive probability measure

\[
d\rho_\kappa(\theta)
=\frac{e^{\kappa\cos\theta}}{2\pi I_0(\kappa)}\,d\theta,
\qquad
\widehat\rho_{\kappa,m}
=\frac{I_m(\kappa)}{I_0(\kappa)}.
\tag{1}
\]

In particular all its finite Toeplitz moment matrices are positive semidefinite. The moments in this calculation are realized by one measure; they are not independent scalar variables.

The four original physical phases are parameterized by

\[
p=te^{i(a+b)},\quad q=te^{i(a-b)},\quad
u=te^{i(c+d)},\quad v=te^{i(c-d)},\quad
x=e^{2i(a-c)}.
\tag{2}
\]

They satisfy \(pq=xuv\), \(|x|=1\), and \(|p|=|q|=|u|=|v|=t\). With the complete balanced source, the trial energy is

\[
E(t,a,b,c,d,\kappa)
=\sum_{m\ge1}\frac{\operatorname{Re}f_m-1}{m}
\left(\frac{I_m(\kappa)}{I_0(\kappa)}\right)^2,
\qquad
f_m-1=-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

Equation (3) retains the negative modes, scalar phase penalty, and physical relation. The series is absolutely convergent for every finite \(\kappa\), including when the scalar phase is nontrivial. The general joint-measure supremum is at least the exact energy of any such trial, but evaluating that trial does not bound the supremum above.

## Full tail bound

Let \(L=M+1\), and assume \(\kappa<2(L+1)\). The elementary modified-Bessel expansion gives

\[
I_n(\kappa)
\le\frac{(\kappa/2)^n}{n!}
\exp\!\left(\frac{\kappa^2}{4(n+1)}\right),
\]
\[
\sum_{n\ge L}I_n(\kappa)
\le T_L(\kappa):=
\frac{(\kappa/2)^L}{L!}
\frac{\exp[\kappa^2/(4(L+1))]}{1-\kappa/(2(L+1))}.
\tag{4}
\]

Write \(f_m=x^m+g_m\). The complete physical regular source obeys the bound already used in the Haar transfer,

\[
|g_m|\le2\overline h(t^m),\qquad
\overline h(s)=\frac{4s+2s^2}{(1-s)^2}.
\]

Since \(|\operatorname{Re}x^m-1|\le2\), \(I_0(\kappa)\ge1\), and \(\overline h\) is increasing, the entire omitted energy satisfies

\[
\boxed{
\left|\sum_{m>M}\frac{\operatorname{Re}f_m-1}{m}
\left(\frac{I_m(\kappa)}{I_0(\kappa)}\right)^2\right|
\le\frac{2+2\overline h(t^L)}{L}\,T_L(\kappa)^2.
}
\tag{5}
\]

Thus the scalar tail is retained as well as the decaying regular source. The code evaluates (5) in ordinary floating arithmetic; its stored tiny values are not outward rounding certificates.

## Bounded discovery result

The run used \(M=96\), six fixed radii, and a bounded differential-evolution search followed by local refinement in the four physical phases and \(\log(1+\kappa)\). No equality of phase pairs was imposed. The saved approximate values are:

| Radius \(t\) | Located \(\kappa\) | First moment | Joint trial energy | \(-6\log t+E\) |
| --- | ---: | ---: | ---: | ---: |
| 0.35 | 3.530960 | 0.842705 | 0.718543 | 7.017476 |
| 0.40 | 3.932414 | 0.860873 | 1.124974 | 6.622718 |
| 0.45 | 4.501084 | 0.880363 | 1.731958 | 6.523004 |
| 0.50 | 5.342966 | 0.900772 | 2.643038 | 6.801921 |
| 0.55 | 6.651539 | 0.921422 | 4.028631 | 7.615653 |
| 0.60 | 8.705595 | 0.940681 | 6.181919 | 9.246873 |

The floating estimate of the omitted complete energy is below \(3.0\times10^{-182}\) for every saved trial. Optimizer convergence and numerical rounding are separate from that analytic tail estimate. These values have not been certified by interval arithmetic.

The smallest of the six displayed expressions is approximately 6.523004, above the predicted benchmark entropy \(\pi\sqrt{15}/2\simeq6.083668\). This finite sample is not a lower bound for the infimum over all \(t\). It also does not prove that these are maximizing measures or phases at the sampled radii. A globally certified upper hierarchy, or a continuous-radius witness lower certificate, remains necessary for either conclusion about the variational route.

The calculation supplies explicit feasible test data for that next investigation. It gives no lower bound on the signed physical index, no charge capture, and no resolution of the original coefficient-window equality.
