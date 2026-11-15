# Numerical diagnostic of the local KK moment

## Result and status

The regular-parameter calculation gives the numerical evidence

\[
\boxed{M_1\simeq-4.7030094.}
\]

The first two refinements agree to about $1.1\times10^{-7}$; increasing the momentum cutoff from $10$ to $12$ and the quadrature from $96$ to $128$ nodes changes the result by about $6.2\times10^{-9}$. This supports a negative, nonzero value for the finite formal core moment defined in [kk-local-bounce-moment.md](kk-local-bounce-moment.md). It is not a validated numerical proof: no explicit bound has yet been assembled for the total differential-equation, asymptotic-boundary, differentiation, quadrature and infinite-tail error. The exact integrability theorem is separate and does not supply that numerical error bound automatically.

The calculation uses the [real determinant representation](kk-moment-real-determinant.md), including its index phase and unnormalized Wronskians. It never inserts the singular raw effective perturbation into a Friedrichs spectral operator. The sign observed here also does not supply the uniform exterior transfer or higher-order remainder required for the actual local correlator.

## Numerical construction

The executable record is [kk-core-moment-numeric.py](kk-core-moment-numeric.py). Dependencies are declared in its script metadata and execution uses `uv run`.

For the auxiliary equation

\[
-u''+\left[t^4+bt^2+\frac{\ell^2-1/4}{t^2}\right]u=Eu,
\]

the regular solution is $u=t^{1/2+\ell}h(t)$ with $h(0)=1$. Its even Frobenius coefficients satisfy

\[
h(t)=\sum_{n\geq0}a_nt^{2n},\qquad
4n(n+\ell)a_n=-Ea_{n-1}+ba_{n-2}+a_{n-3},
\]

where omitted negative indices are zero. Eighteen terms initialize this solution at $t=10^{-3}$; it is integrated outward to $t=1$.

The recessive solution is initialized at $t=T$ using its canonical Riccati series

\[
\frac{G'}G=-t^2+\sum_{n=0}^{K}d_nt^{-n},
\qquad
\log G=-\frac{t^3}{3}+d_0t+d_1\log t
+\sum_{n=2}^{K}\frac{d_n}{1-n}t^{1-n}.
\]

The constant in the second expression is zero, as required by the canonical phase convention. The recursion follows from $(G'/G)'+(G'/G)^2=V-E$; in particular $d_0=-b/2$ and $d_1=-1$. Integrating the Riccati variable and $\log G$ inward avoids large exponentially scaled wavefunctions. Both integrations use SciPy's DOP853 routine. The Wronskian is evaluated at $t=1$ as $G(FG'/G-F')$ in logarithmic form.

The complete rotated Wronskian ratio is differentiated in the regular real parameters $b$ and $\eta=\ell/3$. For the latter, the even combination of the complete connection at $\eta=\pm h$ is used. The index derivative is not taken on a single chosen spectral domain. Two step sizes $h$ and $h/2$ are combined by Richardson extrapolation, removing the leading $h^2$ error. The momentum derivative is eliminated analytically by integration by parts before quadrature.

The Wronskians are not independently normalized at $E=0$. Such a normalization would require restoring the rotated-$b$ normalization ratios and would otherwise change the answer. The upper-energy numerator carries $e^{-i\pi\eta}$, as derived in the determinant note.

## Convergence record

The integration variable is $u\geq0$ on $\kappa=e^{-i\pi/3}u$; the analytic Jacobian $\kappa^2d\kappa=-u^2du$ is retained. The three displayed parts are the constant-potential derivative, the integrated-by-parts momentum term, and the even-index derivative, respectively.

| Record | Momentum interval; Gauss nodes | Radial $T$; WKB order | ODE relative tolerance; parameter steps | $M_1$ | Classical $M_0$ |
| --- | --- | --- | --- | ---: | ---: |
| [Initial](kk-core-moment-48.json) | $[0,10]$; $48$ | $8$; $24$ | $2\times10^{-11}$; $0.02$ | $-4.703009505312854$ | $0.1573411570611166$ |
| [Refined](kk-core-moment-96.json) | $[0,10]$; $96$ | $9$; $28$ | $2\times10^{-12}$; $0.01$ | $-4.703009401591226$ | $0.1573411570608006$ |
| [Extended](kk-core-moment-128.json) | $[0,12]$; $128$ | $9$; $28$ | $2\times10^{-12}$; $0.01$ | $-4.703009407767710$ | $0.1573411570607562$ |

The refined decomposition is

\[
(0.2130649798100)
+(0.1593995210595)
-(5.0754739024607).
\]

It is a signed sum; no positivity argument was used.

The classical $M_0$ column provides a normalization and quadrature benchmark without parameter differentiation. In the first two records it was recovered from the stored momentum contribution, whose known polynomial multiplier determines the connection at each quadrature node. The extended record saves the connection and $M_0$ directly. The classical values agree across the three runs at approximately $4\times10^{-13}$; this numerical agreement is not an independent analytic evaluation of $M_0$.

The independent [tail-interval calculation](kk-core-moment-tail.json), using $24$ Gauss nodes on $[10,12]$ with the refined radial and parameter settings, gives a total $6.74\times10^{-13}$. Its separate constant- and index-derivative parts are approximately $+2.71146\times10^{-9}$ and $-2.71104\times10^{-9}$. Reporting these parts avoids mistaking their small sum for a bound on their separate numerical errors. This finite-interval observation is not a certified estimate for $[12,\infty)$.

## Normalization check

The [sample record](kk-core-moment-sample.json) gives $\mathfrak R(0)=-2$. Its even-index derivative at zero agrees with $\pi^2$ to the expected finite-difference accuracy, and the resulting zero-momentum variation is $16.8634297910$, compared with the exact $5905\pi^2/3456=16.8634299735\ldots$. At small nonzero $s=u^2$, the computed connection and index derivative have the signs and slopes fixed by the previously derived analytic momentum expansion. These checks test the normalization used in this new numerical implementation, not the original higher-derivative kernel.

## Reproduction and remaining error

For the refined full interval, run

```sh
uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-core-moment-numeric.py --nodes 96 --cutoff 10 --outer 9 --order 28 --rtol 2e-12 --eta-step 0.01 --b-step 0.01 --output <output.json>
```

Use `--sample` for the normalization data, or `--lower 10 --cutoff 12 --nodes 24` for the separate tail interval. Each JSON record retains its settings, quadrature values, directional contributions and elapsed time. The runs use only small ODE states and stayed well below the repository's memory limit.

The asymptotic boundary series and adaptive ODE error estimates are not interval enclosures. Parameter-step extrapolation and quadrature refinement provide convergence evidence but not guaranteed bounds. The infinite tail has a proved qualitative exponential envelope, but its constants have not been made numerical here. A coarse certified total error below $|M_1|$ would turn this diagnostic into a nonvanishing proof; the present records do not claim that certificate.
