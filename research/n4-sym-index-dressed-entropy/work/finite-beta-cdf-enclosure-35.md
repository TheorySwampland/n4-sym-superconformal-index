# Certified cumulative-mass transport of the represented density

Date: 2026-10-23. Ball arithmetic certifies an analytic, injective semicircle transport on the filled ellipse \(E_{1.075}\) for the exact decimal polynomial represented by the basis-48 target data. It also certifies continuity bounds for nearby even normalized densities. This is a certificate for the represented polynomial, not an assertion that this polynomial solves the exact equilibrium equation.

The [certificate data](finite-beta-cdf-enclosure-35.json) and [script](finite-beta-cdf-enclosure-35.py) retain the source-file hash, exact floating-point Newton centers, interval bounds, and every margin used below. Decimal coefficients are read as strings and interpreted as exact rational reference data. NumPy only supplies approximate Newton centers; acceptance uses Arb balls at 100-bit precision with one internal thread. [Python-FLINT describes its rigorous ball arithmetic here](https://python-flint.readthedocs.io/en/latest/general.html).

## Equation

Let

\[
 A(y)=\sum_{j=0}^{47}a_jU_{2j}(y),\qquad a_0=2,
 \qquad
 b=0.8732287215143614-0.6160069996394419i,
\tag{1}
\]

using the exact decimal coefficients in the saved basis-48 record. Define

\[
 F_A(t)=\int_0^t\sin^2s\,A(\cos s)\,ds,
 \qquad F_{\rm sc}(\phi)=\phi-\tfrac12\sin(2\phi).
\tag{2}
\]

Both functions are entire and vanish cubically at the origin. Write \(F_A(t)=t^3G_A(t)\) and \(F_{\rm sc}(\phi)=\phi^3G_{\rm sc}(\phi)\), with the removable values included. The normalized unknown \(q=\theta/\phi\) solves the regular equation

\[
 f(q,\phi)=q^3G_A(\phi q)-G_{\rm sc}(\phi)=0,
 \qquad \chi(\cos\phi)=b\cos(\phi q).
\tag{3}
\]

Its derivative with respect to \(q\) is

\[
 f_q=q^2\operatorname{sinc}(\theta)
 \sum_{j=0}^{47}a_j(2j+1)\operatorname{sinc}((2j+1)\theta),
 \qquad\theta=\phi q.
\tag{4}
\]

Thus no division by a vanishing endpoint coordinate is needed in the Newton derivative.

For small arguments the script evaluates the convergent series

\[
 G_A(t)=\frac12\sum_{n\ge0}\frac{(-1)^nt^{2n}}{(2n+3)!}
 \sum_j a_j\big((2j+2)^{2n+2}-(2j)^{2n+2}\big).
\tag{5}
\]

Forty terms on \(|t|\le1/4\) have a positive-term remainder bound below \(7.543\times10^{-25}\). The tail is bounded separately for every frequency by its first omitted term and a geometric ratio. The semicircle series and the derivative of \(\operatorname{sinc}\) have explicit smaller remainder bounds in the script. Away from the endpoint, a centered sixth-order Taylor enclosure of \(F_A(q\phi)-F_{\rm sc}(\phi)\) prevents interval cancellation. Its remainder uses the exact trigonometric derivative and a hyperbolic-cosine majorant.

## Cover and gluing

The half rectangle

\[
 0\le\Re\phi\le\pi/2,\qquad
 |\Im\phi|\le\log(1.075)
\tag{6}
\]

is covered by \(160\times16\) rectangles, each inflated from half a mesh width to \(0.51\) of a mesh width. Every patch has a Newton center \(q_0\), radius \(r=0.01\), and a fixed approximate inverse \(\alpha\). The ball calculations prove

\[
 e=\sup|\alpha f(q_0,\phi)|,
 \quad L=\sup_{|q-q_0|\le r}|1-\alpha f_q(q,\phi)|,
 \quad e+Lr<r.
\tag{7}
\]

They also prove the derivative bound below one on the doubled \(q\)-disk. The global extrema are:

| Quantity | Certified bound |
|---|---:|
| Newton residual \(e\) | \(<0.002427253\) |
| Contraction \(L\) | \(<0.479007296\) |
| Doubled-disk uniqueness contraction | \(<0.742488843\) |
| Posterior root radius \(e/(1-L)\) | \(<0.003837349\) |
| Distance of neighboring centers | \(<0.002829984\) |

All 2,560 patches pass. Adjacent centers are less than \(r\) apart, so the radius-\(r\) root disk of either patch lies in the other patch's doubled uniqueness disk. Their roots agree on overlap. Analytic implicit inversion and gluing therefore give one analytic branch on a neighborhood of (6).

At \(\phi=\pi/2\), the exact normalization and even density imply the exact solution \(q=1\); the relevant uniqueness disks contain that solution. Reflection \(\theta(\pi-\phi)=\pi-\theta(\phi)\) extends the branch to the other half rectangle. Near \(\phi=0\), the evenness of (3) and uniqueness imply \(q(-\phi)=q(\phi)\). Consequently \(b\cos(\phi q(\phi))\) is analytic in \(\phi^2\), and hence in \(x=\cos\phi\), across \(x=1\). Reflection treats \(x=-1\). This proves analytic descent to a neighborhood of the filled ellipse, rather than only a parametrized boundary curve.

## Injectivity and domain

The exact derivative formula is

\[
 \chi'(x)=
 \frac{2b\,\operatorname{sinc}\phi}
 {q\sum_j a_j(2j+1)\operatorname{sinc}((2j+1)\theta)}.
\tag{8}
\]

Evaluating it on the posterior root enclosures proves throughout \(E_{1.075}\)

\[
 \Re\chi'>0.4368362295,
 \qquad |\chi'|<2.170887099.
\tag{9}
\]

The ellipse is convex. Integrating \(\chi'\) along the segment between two points shows that every divided difference has positive real part, proving injectivity and a nonvanishing divided difference on the full biellipse.

The straight-density coordinate \(y=\chi/b=\cos\theta\) stays in \(E_{1.190136}\). Even the entire radius-\(0.01\) Newton disk maps into \(E_{1.196530}\). Thus a density error measured on \(E_{1.2}\) controls every argument needed for the perturbation below.

## Density perturbation

Let \(\widetilde A\) be another even analytic density factor with the same normalization, and let \(\widetilde b\) be its endpoint. Assume

\[
 \|\widetilde A-A\|_{E_{1.2}}\le10^{-4},
 \qquad |\widetilde b-b|\le10^{-4}.
\tag{10}
\]

For the scaled primitive,

\[
 G_{\widetilde A}(t)-G_A(t)
 =\int_0^1s^2\operatorname{sinc}^2(st)
 (\widetilde A-A)(\cos st)\,ds.
\tag{11}
\]

Since \(|\operatorname{sinc}(st)|\le\cosh|\Im t|\), (11) bounds the new residual and derivative directly. All perturbed contractions remain valid. Their common contraction is below \(0.479073656\), and their posterior root radius is below \(0.003879447\). Adding the neighboring-center bound still gives less than \(r\), so perturbed roots glue using uniqueness in the original radius-\(r\) disks. This avoids requiring the perturbed density beyond \(E_{1.2}\).

The same estimates, (8), and a bounded derivative of the represented density give

\[
 \boxed{
 \|\widetilde\chi-\chi\|_{E_{1.075}}
 <0.000169194728,
 \qquad
 \|\widetilde\chi'-\chi'\|_{E_{1.075}}
 <0.000445548093.}
\tag{12}
\]

These are uniform analytic bounds, not numerical finite differences. In particular, the perturbed transport remains injective. Smaller error inputs can be substituted into the same explicit formulas; the reference polynomial certificate is not repeated when only those formulas are evaluated.

If a coefficient error is given as \(\sum_j|\delta a_j|(6/5)^{2j}\), multiplying it by \(1/(1-(5/6)^2)=36/11\) is sufficient to bound the density sup norm used in (10).

## Use

Run the represented-transport certificate with

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/n4-sym-index-dressed-entropy/work/finite-beta-cdf-enclosure-35.py
~~~

The [kernel enclosure](finite-beta-kernel-enclosure-35.md) uses (9) and (12). Application to the physical equilibrium additionally requires an exact equilibrium existence theorem placing its density and endpoint within the certified perturbation ball. A small force residual alone does not provide that conclusion.
