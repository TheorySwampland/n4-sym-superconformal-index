# Complex small-charge endpoint

This calculation separates the formal black-hole chemical potential from the actual algebraic branch of each finite Fourier truncation. It derives the next fixed-cutoff thermodynamic term and a negative leading probe action throughout the standard small-charge family. It does not establish an untruncated one-cut saddle, its endpoint, or its integration-cycle contribution.

The starting source data are the one-cut density and normalization in [Choi–Jeong–Kim, equations (2.21)–(2.26)](https://arxiv.org/html/2103.01401v3#S2), their standard small-charge branch in [§5.1](https://arxiv.org/html/2103.01401v3#S5.SS1), and the probe normalization in [Holden, §3–§4](https://arxiv.org/html/2604.00095v1#S3). All expansions and comparisons below are derived here. Write the Fourier cutoff as \(p\), distinct from an elementary index fugacity, and use

\[
\xi=-e^{-\beta},\qquad F=N^{-2}\log Z,\qquad
\kappa=-\partial_\beta F.
\]

The coefficient integral has exponent \(N^2(F+\kappa\beta)\), up to the charge-dependent phase from \(\xi=-e^{-\beta}\).

## Formal black-hole branch

The black-hole expression quoted in CJK equation (5.25), specialized to this convention, is

\[
F_{\rm BH}(\beta)=\frac{4\beta^3}{(3\beta-i\pi)^2},
\qquad
\kappa=-\frac{12\beta^2(\beta-i\pi)}{(3\beta-i\pi)^3}.
\]

The branch with \(\operatorname{Re}\beta>0\), \(\operatorname{Im}\beta>0\), and real positive charge has an exact parameterization:

\[
\boxed{
\kappa=3z^2(z-1),\qquad
\beta_{\rm BH}(z)=\frac{\pi}{3z-2}
\left[\sqrt{\frac{z-1}{3z+1}}+i(z-1)\right],
\quad z>1.}
\]

To derive it, put \(w=3\beta/(3\beta-i\pi)=u+iv\). Then

\[
\kappa=\frac89w^3-\frac43w^2,
\qquad
\operatorname{Im}\kappa=\frac{8v}{9}(3u^2-3u-v^2).
\]

On the branch of interest, \(v^2=3u(u-1)\), \(u<0\), \(v>0\). Substituting \(u=3(1-z)/4\) yields the formula. In particular, with \(b=\pi\sqrt{\kappa/12}\),

\[
\beta_{\rm BH}
=b+\frac{4i}{\pi}b^2-\frac{35}{2\pi^2}b^3+O(b^4).
\]

Its conjugate is the second physical phase. The positive-imaginary branch gives \(\arg\xi=\pi-\operatorname{Im}\beta\), approaching the negative axis from above. The imaginary displacement is quadratic in the real displacement. Consequently a uniform expansion \(\mathcal A=C\beta^2+o(\beta^2)\), with real nonzero \(C\), would retain the sign of \(C\) along this branch. The missing word is “uniform”: the triangular trial calculation does not establish such an expansion for an exact saddle.

The parameter \(z\) is exactly the equal-charge geometric parameter in [entropy-bound.md](entropy-bound.md), since \(\alpha_i=\kappa/6=z^2(z-1)/2\). The complete rational expression above is formal black-hole thermodynamics. The untruncated matrix-model leading term \(F=-4\beta^3/\pi^2+o(\beta^3)\) does not by itself establish its imaginary \(\beta^4\) coefficient, and hence does not independently establish the quadratic imaginary chemical potential.

## Fixed-cutoff thermodynamic correction

Define

\[
M=\left\lceil\frac p2\right\rceil,
\qquad S=\sum_{\substack{1\leq n\leq p\\n\text{ odd}}}\frac1{n^2},
\qquad t=\sin^2\frac{\theta_0}{2}=1+u.
\]

On the standard algebraic branch,

\[
u=u_0\beta^{3/2}+O_p(\beta^3),\qquad
u_0=\pm i\sqrt{\frac2M},
\]

and the leading moments are

\[
\rho_n^{(0)}=\frac{1}{2Sn^2}\quad(n\text{ odd}),
\qquad \rho_n=O_p(\beta^2)\quad(n\text{ even}).
\]

Only \(u=u_0\beta^{3/2}+o_p(\beta^{3/2})\) is needed for the leading probe result below. The finite-dimensional equations have regular Puiseux expansions on this branch.

The normalization coefficient is

\[
A_n=f_n\bigl[P_{n-1}(-1-2u)-P_n(-1-2u)\bigr].
\]

For odd \(n\), \(A_n=2+2n^2u+O_p(u^2+\beta^3)\); for even \(n\), \(A_n=-2-2n^2u+O_p(\beta+u^2)\). Write \(\rho_n=\rho_n^{(0)}+\Delta\rho_n\) for odd \(n\). The normalization gives

\[
\sum_{n\text{ odd}}\Delta\rho_n
=-\frac{M}{2S}u+O_p(\beta^2).
\]

The even contribution is only \(O_p(\beta^2)\); it must not be omitted if computing the next integer-power term. Therefore

\[
\sum_{n\text{ odd}}n^2\rho_n^2
=\frac1{4S}-\frac{M}{2S^2}u+O_p(\beta^2).
\]

At a stationary normalized saddle the envelope theorem leaves only the explicit coupling derivative:

\[
F_p'(\beta)=\sum_{n=1}^p\frac{f_n'(\beta)}n\rho_n^2.
\]

Using \(f_n'=-6n^3\beta^2+O_p(\beta^4)\) for odd modes and \(f_n'=-8n/9+O_p(\beta^2)\) for even modes gives

\[
F_p'(\beta)
=-\frac{3}{2S}\beta^2+
\frac{3Mu_0}{S^2}\beta^{7/2}+O_p(\beta^4).
\]

Since \(F_p(0)=0\),

\[
\boxed{
F_p(\beta)=-\frac{\beta^3}{2S}
+\frac{2Mu_0}{3S^2}\beta^{9/2}+O_p(\beta^5).}
\]

Thus, for real \(\kappa>0\), putting \(b=\sqrt{2S\kappa/3}\) gives

\[
\boxed{
\beta_p=b+\frac{Mu_0}{S}b^{5/2}+O_p(b^3).}
\]

The \(\operatorname{Im}\beta>0\) branch uses \(u_0=+i\sqrt{2/M}\). Its imaginary displacement is \(\sqrt{2M}\,b^{5/2}/S\), not the formal black-hole \(4b^2/\pi\). The growth of its coefficient with \(p\) prevents passing this subleading expansion directly to infinite cutoff.

## Endpoint and probe

Let \(\delta=\pi-\theta_0\). Since \(u=-\delta^2/4+O(\delta^4)\), on the positive-imaginary chemical-potential branch,

\[
\boxed{
\delta=2\left(\frac2M\right)^{1/4}e^{-i\pi/4}
b^{3/4}(1+o_p(1)).}
\]

At \(\beta=0\), the finite-cutoff limiting density is

\[
\rho_p^{(0)}(\theta)
=\frac1{2\pi S}\sum_{n\text{ odd}\leq p}
\frac{1+\cos(n\theta)}{n^2}.
\]

This is strictly positive for \(-\pi<\theta<\pi\); the \(n=1\) term already ensures strictness. With \(r=\pi-\theta\),

\[
\rho_p^{(0)}(\pi-r)=C_pr^2+O_p(r^4),
\qquad C_p=\frac{M}{4\pi S}.
\]

The one-cut density contains the factor
\(\sqrt{t-\sin^2(\theta/2)}\), while its remaining trigonometric factor has a simple zero at \(\theta=\pi\). Consequently, throughout the endpoint region \(r=O(\delta)\), its leading local form is

\[
\rho_p(\pi-r)=C_p r\sqrt{r^2-\delta^2}\,[1+o_p(1)].
\]

Choose the spectral sheet by continuation from a positive real open gap, on which the potential rises when leaving the cut toward \(\pi\). The off-cut force is then

\[
\partial_\theta V(\pi-r)
=2\pi C_p r\sqrt{\delta^2-r^2}\,[1+o_p(1)].
\]

Integrating it from \(\theta_0\) to \(\pi\) gives the complex action per filling fraction:

\[
\mathcal A_{p,\pi}
=\frac{2\pi C_p}{3}\delta^3[1+o_p(1)]
=\frac{4M}{3S}(-u_0)^{3/2}b^{9/4}[1+o_p(1)].
\]

In particular,

\[
\boxed{
\operatorname{Re}\mathcal A_{p,\pi}
=-\frac{4\,2^{1/4}}{3S}M^{1/4}b^{9/4}[1+o_p(1)]<0.}
\]

The conjugate branch has the same real part. This is an all-fixed-cutoff asymptotic for the standard algebraic one-cut family. It extends the small-charge sign calculation beyond the first three truncations. Its physical interpretation still requires the corresponding occupied contour and integration-cycle contribution.

The local endpoint trajectory itself presents no obstruction. If \(q\geq0\) denotes the mass between \(\theta\) and \(\theta_0\), the leading cumulative relation is

\[
q=\frac{C_p}{3}(r^2-\delta^2)^{3/2},
\qquad
r(q)=\sqrt{\delta^2+(3q/C_p)^{2/3}}.
\]

For \(\arg\delta=-\pi/4\), this trajectory connects the nearly real bulk to the endpoint while avoiding \(r=0\), the fixed probe point. This local construction does not replace a global mass-contour or Lefschetz-thimble analysis.

## Why this does not give the full endpoint

At large \(p\), the quantities just derived scale as

\[
\operatorname{Im}\beta_p\asymp\sqrt p\,b^{5/2},
\qquad
\delta\asymp p^{-1/4}b^{3/4},
\qquad
\mathcal A_{p,\pi}\asymp p^{1/4}b^{9/4}.
\]

The local trigonometric expansion needs \(p|\delta|\ll1\), which is equivalent at this scale to \(p|\beta|\ll1\). At the matching scale \(p\asymp1/b\), these expressions suggest, respectively, \(b^2\), \(b\), and \(b^2\). They explain how the fixed-cutoff powers can meet the expected full boundary-layer powers. They do not determine the limiting coefficients or their signs, because the expansion fails precisely at that scale.

There is a sharper obstruction to treating the missing modes as a convergent Fourier perturbation. The endpoint imaginary excursion satisfies

\[
\frac{|\operatorname{Im}\theta_0|}{\operatorname{Re}\beta}
\asymp(p b)^{-1/4}\longrightarrow\infty
\quad\text{when }pb\to0.
\]

The pair ratios between the two endpoints therefore violate the matter Fourier annulus
\(e^{-2\operatorname{Re}\beta}<|z/w|<e^{2\operatorname{Re}\beta}\).
The full meromorphic elliptic-gamma interaction remains available, but the ordinary Fourier tail is not a perturbative error estimate on these contours. Failure of this sufficient annular domain does not prove that the contour crosses a pole; it means analytic continuation must be handled explicitly.

The actual untruncated complex endpoint is therefore still undetermined by this calculation. The full boundary-layer equation, with its meromorphic continuation and occupied contour, is the next required input. A full endpoint coinciding with a matter singularity would in particular require a separate local analysis rather than the generic square-root ansatz used here.

## Computation record

[complex_endpoint.py](complex_endpoint.py) checks the phase and normalization of the formulas using the exactly soluble \(p=1\) algebraic branch. It uses

\[
t=1+i\sqrt{f_1^{-1}-1},\quad
F_1=\frac1{2t}+\frac12\log t-\frac12,\quad
g=\frac1t,
\]

and the exact probe
\(\mathcal A=2\sqrt{g(g-1)}-\operatorname{arcosh}(2g-1)\), with continuously matched branches. It solves the exact real-charge condition before comparing powers. At \(b=0.004\), it gives \(\operatorname{Im}\beta/b^{5/2}=1.4143408873\), approaching \(\sqrt2\), and \(\operatorname{Re}\mathcal A/b^{9/4}=-1.5850630982\), approaching \(-4\,2^{1/4}/3=-1.5856094867\). The retained output is [complex_endpoint_result.json](complex_endpoint_result.json). Execution used `uv run --with mpmath python work/complex_endpoint.py` from the research unit.
