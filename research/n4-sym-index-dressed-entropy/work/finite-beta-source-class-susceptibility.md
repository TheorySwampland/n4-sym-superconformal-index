# Signed source susceptibility by rank class

Date: 2026-10-22. The complete first response of the rooted canonical Fredholm coefficient to its actual regular source is uniformly bounded in rank. With $\delta_N=\beta/N^2$, it has five explicit limits, indexed by $N\bmod5$, with an $O(1/N)$ error. The proof sums every regular-source mode and cancels the scalar resonance denominator exactly before estimating. It retains the deterministic root source. This is a signed derivative of the complete canonical average, not an estimate of that average at full coupling. These deductions await independent review.

The rooted canonical reduction is [the closed population Fredholm formula](finite-beta-closed-population-rooted-fredholm.md). The exact scalar covariance and finite occupation formula used below are proved in [the resonant occupation calculation](finite-beta-root-resonant-occupation.md). That calculation separately resolves the signed contribution of all modes divisible by five. The new result here bounds the whole regular-source response and identifies its rank-class limit.

## Actual source interpolation

Keep

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t_N=\zeta e^{-\delta_N},\qquad
p=e^{-\beta-i\pi/5},\qquad
v_N=p\zeta^2e^{\delta_N/2}.
\tag{1}
$$

Write the regular coefficients as

$$
a_m(\delta)=1-\frac{(1-v^m)^2}{(1-p^m)^2},\qquad
c_m(\delta)=\frac{1-t^m}{m}a_m(\delta),\qquad
G_\delta=\sum_{m\ge1}c_m(\delta).
\tag{2}
$$

These are the exact coefficients $g_m/m$ after scalar Cauchy resummation. No coefficient is replaced by its zero-regulator value in a finite-$N$ identity below.

Let $\langle\cdot\rangle_{N,t}$ denote the normalized scalar canonical functional with pair factor $S_t$. It is complex. For a source-coupling variable $\lambda$, define

$$
F_N(\lambda)=
\left\langle\exp\left(\lambda\sum_{m\ge1}c_mP_mP_{-m}\right)\right\rangle_{N,t_N},
\qquad P_m=\sum_{j=1}^Nz_j^m.
\tag{3}
$$

At each fixed $N$, this is an entire function of $\lambda$. The actual pair source is reached at $\lambda=1$, with its diagonal subtraction restored:

$$
\frac{Z_N(\lambda)}{Z_N^{\mathrm{scalar}}}
=e^{-\lambda N G_N}F_N(\lambda),\qquad G_N=G_{\delta_N}.
\tag{4}
$$

To state the result for the requested rooted canonical average, let $X$ be the complete regular Gaussian field and $H(z)=\sum_m c_m(z^m+z^{-m})$ from the rooted formula. Normalize its coefficient by the scalar coefficient:

$$
Q_N(\lambda)=
\frac{\displaystyle
\mathbb E\left([s^{N-1}]
\det\left[I+s\mathsf C_{\exp(\sqrt\lambda X+\lambda H)}\right]\right)}
{\displaystyle[s^{N-1}]\det[I+s\mathsf C_1]}.
\tag{5}
$$

The coefficient is extracted before the Gaussian average. The square root in (5) is harmless: after averaging the canonical coefficient, the resulting function is entire in $\lambda$ and agrees with the integral definition. The deterministic root field is scaled by $\lambda$ as well.

The exact canonical rank calibration gives

$$
\boxed{
Q_N(\lambda)=e^{-\lambda G_N}F_N(\lambda),\qquad
Q_N'(0)=\Lambda_N-G_N,\qquad
\Lambda_N:=\sum_{m\ge1}c_m\langle P_mP_{-m}\rangle_{N,t_N}.
}
\tag{6}
$$

Thus $\Lambda_N$ alone is the unrooted response with the diagonal terms included. Omitting $-G_N$ in the rooted response would lose the root normalization. The complete pair logarithmic response is $\Lambda_N-NG_N$.

## Exact occupation cancellation

Let $n_{[0,m-1]}$ count occupied scalar fermion levels $0,\ldots,m-1$ in the complex canonical occupation functional. The exact covariance identity is

$$
\langle P_mP_{-m}\rangle_{N,t}
=\frac{\langle n_{[0,m-1]}\rangle_{N,t}}{1-t^m}.
\tag{7}
$$

It follows from the telescoping grand-canonical occupation identity and subsequent canonical coefficient extraction; no positive occupation measure is assumed. Combining (2) and (7) cancels the potentially small denominator mode by mode:

$$
\boxed{
\Lambda_N=\sum_{m\ge1}\frac{a_m(\delta_N)}m\,
\mathcal O_{N,m}(t_N),\qquad
\mathcal O_{N,m}(t):=\langle n_{[0,m-1]}\rangle_{N,t}.
}
\tag{8}
$$

The finite formula needed for the estimate is

$$
\begin{aligned}
\mathcal O_{N,m}(t)
&=\sum_{j=1}^{\min(m,N)}
j\,t^{(m-j)(N-j)}{m\brack j}_t\,w_N(j;t),\\
w_N(j;t)&=\prod_{\ell=N-j+1}^N(1-t^\ell).
\end{aligned}
\tag{9}
$$

Here ${m\brack j}_t$ is the Gaussian binomial polynomial. Equations (7) and (9) retain the finite-rank conditioning; an independent Gaussian trace model would not give (9).

## Uniform bound for the whole source

For $N\ge2$, choose constants

$$
r_p=e^{-\beta},\qquad
\rho=e^{-7\beta/8},\qquad
A=\frac8{(1-r_p)^2},\qquad
R=\frac{2\rho}{1-\rho},\qquad
\eta_N=\frac{\beta}{2N}.
\tag{10}
$$

Since $|v_N|\le\rho$, the factorization
$a_m=(v^m-p^m)(2-v^m-p^m)/(1-p^m)^2$ gives

$$
|a_m(\delta_N)|\le A\rho^m.
\tag{11}
$$

The binomial polynomial has nonnegative integer coefficients, so
$|{m\brack j}_{t_N}|\le\binom mj$. Write $r=N\bmod5$, with $0\le r<5$. Among the last $j$ factors in $w_N$, exactly $\max(0,\lceil(j-r)/5\rceil)$ have exponent divisible by five. Each such factor obeys
$|1-t_N^\ell|=1-e^{-\delta_N\ell}\le\beta/N$; every other factor is at most $2$. Hence

$$
\boxed{
|w_N(j;t_N)|
\le2^j\eta_N^{\max(0,\lceil(j-r)/5\rceil)}.
}
\tag{12}
$$

The factor $|t_N|^{(m-j)(N-j)}$ is at most one. Using

$$
\sum_{m\ge j}\frac jm\binom mj\rho^m
=\left(\frac{\rho}{1-\rho}\right)^j,
\tag{13}
$$

one can sum over all source modes before summing the occupation count. This gives the explicit bound

$$
\boxed{
|\Lambda_N|\le
A\left[
\sum_{j=1}^{r}R^j
+\frac{\eta_N R^r\sum_{j=1}^5R^j}{1-\eta_NR^5}
\right],\qquad N\ge24.
}
\tag{14}
$$

Indeed, $\eta_NR^5<1/2$ for this range. The right side is bounded independently of $N$. If $5\mid N$, its first sum is empty and it is $O(1/N)$. This is an absolute estimate of an already signed susceptibility; it sums the actual coefficients of every mode. In particular, it does not take a zero-source determinant as a bound for the finite-coupling average.

## Five signed limits

For $0\le r<5$, define

$$
\begin{aligned}
\mathcal O^{(0)}_{r,m}
&=\sum_{j=1}^{\min(m,r)}
j\,\zeta^{(m-j)(r-j)}{m\brack j}_\zeta
\prod_{\ell=r-j+1}^{r}(1-\zeta^\ell),\\
\Lambda_r^{(0)}
&=\sum_{m\ge1}\frac{a_m(0)}m\mathcal O^{(0)}_{r,m}.
\end{aligned}
\tag{15}
$$

For $r=0$, both expressions are zero. These are convergent series with at most four occupation terms per mode. They define limiting constants at the original zero-regulator fugacities; they do not replace the finite-$N$ regulator by a physical rank-$r$ regulator.

The full response has the quantitative limit

$$
\boxed{
\Lambda_N=\Lambda_{N\bmod5}^{(0)}+O_\beta(N^{-1}),\qquad
Q_N'(0)=\Lambda_{N\bmod5}^{(0)}-G_0+O_\beta(N^{-1}).
}
\tag{16}
$$

To prove the first assertion, split (9) into $j\le r$ and $j>r$. The entire second part, after summing all $m$, is bounded by the second term of (14), hence by $O(1/N)$.

For $j\le r\le4$, the remaining factors have explicit bounds

$$
\begin{aligned}
\left|t_N^{(m-j)(N-j)}-
\zeta^{(m-j)(r-j)}\right|&\le\frac{\beta m}{N},\\
\left|{m\brack j}_{t_N}-{m\brack j}_\zeta\right|
&\le\delta_N j(m-j)\binom mj,\\
\left|w_N(j;t_N)-\prod_{\ell=r-j+1}^{r}(1-\zeta^\ell)\right|
&\le\frac{\beta j2^{j-1}}N.
\end{aligned}
\tag{17}
$$

The second inequality uses the degree $j(m-j)$ and the sum of coefficients $\binom mj$ of the Gaussian binomial polynomial. Together, (17) bounds the change of the occupation summand by a constant times $N^{-1}j\binom mj(m+1)$. Its product with $A\rho^m/m$ is summable uniformly in $N$.

The change of the actual source coefficient is smaller. With
$A_1=(1+\rho)/(1-r_p)^2$,

$$
|\partial_\delta a_m(\delta)|\le A_1m\rho^m,
\qquad
|G_N-G_0|\le
\delta_N(A+2A_1)\frac{\rho}{1-\rho}.
\tag{18}
$$

The same summation proves an $O(N^{-2})$ contribution from replacing $a_m(\delta_N)$ by $a_m(0)$ in the finitely many occupation terms. This completes both assertions of (16).

Since $j<5$ in (15), the Gaussian binomial polynomial at $\zeta$ and the other factors are periodic in $m$ modulo five. Also $\mathcal O^{(0)}_{r,5k}=0$. Thus each limiting constant can alternatively be assembled from four convergent mode-class sums $\sum_{m\equiv s\ (5)}a_m(0)/m$. In particular,

$$
\Lambda_0^{(0)}=0,\qquad
\Lambda_1^{(0)}=G_0.
\tag{19}
$$

The rooted first response therefore tends to $-G_0$ when $5\mid N$, and to zero when $N\equiv1\pmod5$. The root shift changes which class has a vanishing response.

## Deterministic diagnostic

The accompanying [script](finite-beta-source-class-susceptibility.py) evaluates the exact canceled sum (8)--(9), using polynomial recursion for the Gaussian binomial and $100$ decimal digits. It uses $160$ source modes and no sampling. The following values of the limiting series are numerical diagnostics, not interval enclosures:

| $r$ | $\Lambda_r^{(0)}$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $3.1932078103+1.9025617628i$ |
| $2$ | $3.2579894541+5.6939775791i$ |
| $3$ | $-1.1034731663+6.9446099101i$ |
| $4$ | $-2.5322836989+2.9498877461i$ |

For example, $N\Lambda_N$ in class zero is approximately $0.4591843+3.2277688i$ at $N=500$ and $0.4595214+3.2306771i$ at $N=2000$. The other four probed classes also have bounded $N(\Lambda_N-\Lambda_r^{(0)})$. These probes check the scale predicted by the analytic estimate; the proof of (16) does not depend on them.

A tail estimate used by the script follows directly from the coarser version of (12). If $b_N=2\eta_N^{1/5}$ and $\rho(1+b_N)<1$, then the omitted susceptibility modes above $M$ have absolute sum at most

$$
A\eta_N^{-4/5}\frac{b_N}{1+b_N}
\frac{[\rho(1+b_N)]^{M+1}}{1-\rho(1+b_N)}.
\tag{20}
$$

This bound is below $7\cdot10^{-19}$ for the $N=500,\ldots,504$ probes and below $3\cdot10^{-24}$ for $N=2000,\ldots,2004$, at the displayed cutoff. It bounds the analytic series tail; the script itself uses floating-point arithmetic rather than a rounding certificate.

Run it with:

```sh
uv run work/finite-beta-source-class-susceptibility.py
```

## Finite-coupling limit of the estimate

There is a precise obstacle to promoting this first response to a value at $\lambda=1$. The scalar Cauchy expansion gives the available absolute occupation majorant

$$
\mathcal B_N=
\frac{e_N(D_{|t_N|})}{|e_N(D_{t_N})|}
=\prod_{j=1}^N\frac{|1-t_N^j|}{1-|t_N|^j},
\qquad
\log\mathcal B_N=\frac45N\log N+O(N).
\tag{21}
$$

It is the exact total variation of the normalized discrete occupation expansion and an upper bound for the variation of the angular scalar functional. It is not a proved lower bound for that angular variation. The asymptotic follows because factors with $5\mid j$ are exactly one, while each other denominator is $\delta_Nj(1+O(1/N))$ and its numerator tends to one of four nonzero constants.

Let $C_N=\sum_m|c_m|$, which is uniformly bounded by (11). The direct all-source perturbation estimate gives

$$
|F_N(\lambda)-1|
\le\mathcal B_N\left(e^{|\lambda|N^2C_N}-1\right).
\tag{22}
$$

Consequently a rigorous zero-free disk for both $F_N$ and the rooted canonical average $Q_N$ is

$$
\boxed{
|\lambda|<
\frac{\log(1+\mathcal B_N^{-1})}{N^2C_N}.
}
\tag{23}
$$

This disk shrinks on the scale $\exp[-\tfrac45N\log N+O(N)]/N^2$. It does not approach the physical coupling $\lambda=1$. The much stronger cancellation in the first derivative, proved in (14)--(16), does not by itself bound higher connected source insertions or enlarge that disk.

In particular,

$$
\left.\frac1{N^2}\frac{d}{d\lambda}
\log\frac{Z_N(\lambda)}{Z_N^{\mathrm{scalar}}}\right|_{\lambda=0}
=-\frac{G_N}{N}+O(N^{-2})\longrightarrow0
\tag{24}
$$

is a statement about the specified interpolation at zero coupling. It is not the pressure of the actual source at $\lambda=1$. A signed control of higher connected insertions, or of the canonical boundary contribution after their resummation, is still required for that conclusion.

The simplest absolute higher-cluster criterion already fails for the actual first regular mode. At the limiting benchmark,

$$
a_1(0)=\frac{p(\zeta^2-1)[2-p(1+\zeta^2)]}{(1-p)^2},
\qquad |a_1(0)|>3.
\tag{25}
$$

The strict inequality follows, for example, from $0.44<|p|<0.45$ and the elementary trigonometric bounds for the fifth root. Direct evaluation gives $a_1(0)\approx0.7390943491+3.0654690476i$. By continuity the finite-regulator coefficient also has modulus greater than one for all sufficiently large physical ranks. Thus an absolute expansion that requires $|\lambda a_m|<1$ cannot reach $\lambda=1$. The positive real part of $1-a_1(0)$ alone supplies no bound on the finite-rank boundary contribution. A complex resummation with uniform control of that contribution remains necessary; neither the first-response theorem nor the zero-free disk above supplies it.
