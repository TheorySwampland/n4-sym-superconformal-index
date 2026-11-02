# Classical folded-string remainder as a finite-variation moment

The exact classical folded-string trajectory satisfies the remainder norm required by [the logarithmic-spin continuation theorem](log-spin-moment-calculus.md), after a sufficiently large spin cutoff. The proof uses the convergent elliptic-function representation, a uniform complex-spin inversion, and a Hardy-space estimate. It does not require a Bernstein or Pick property.

This is a theorem about the exact classical trajectory, not the exact finite-coupling QSC spectrum. It establishes a concrete nonperturbative-in-spin benchmark and identifies a sufficient right-half-plane estimate for the missing quantum correction.

## Exact parametric trajectory

Use the elliptic modulus convention

\[
K(k)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-k^2\sin^2\theta}},
\qquad
E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\,d\theta.
\]

For the classical folded string with vanishing \(S^5\) angular momentum, the dimensionless spin and energy are

\[
\mathcal S(k)=\frac2\pi\left[\frac{E(k)}{1-k^2}-K(k)\right],
\qquad
\mathcal E(k)=\frac2\pi\frac{kE(k)}{1-k^2},
\qquad 0<k<1.
\tag{1}
\]

Thus

\[
\mathcal T(k):=\mathcal E(k)-\mathcal S(k)
=\frac2\pi\left[K(k)-\frac{E(k)}{1+k}\right].
\tag{2}
\]

These are the positive-modulus form of [Beccaria–Forini–Tirziu–Tseytlin, equations (2.1)–(2.2)](https://arxiv.org/html/0809.5234). The physical classical charges are \(S=\sqrt\lambda\,\mathcal S\) and \(E_{\mathrm{cl}}=\sqrt\lambda\,\mathcal E\). The limit of small fixed gauge-theory twist motivates this classical solution, but its finite quantum corrections are not included in (1).

## Uniform inversion in a right half-plane

Put \(\epsilon=1-k^2\), take its principal logarithm, and write

\[
L(\epsilon)=\log4-\frac12\log\epsilon.
\]

The elliptic expansions near \(\epsilon=0\) are convergent logarithmic series, not merely formal inverse-spin expansions; see [DLMF 19.12.1–19.12.2](https://dlmf.nist.gov/19.12). Their first terms give, uniformly on a fixed closed sector away from the negative \(\epsilon\)-axis,

\[
\begin{aligned}
K(k)&=L+O(\epsilon(1+|\log\epsilon|)),\\
E(k)&=1+\frac\epsilon2(L-\tfrac12)
+O(\epsilon^2(1+|\log\epsilon|)).
\end{aligned}
\tag{3}
\]

Consequently, with \(A=2/\pi\),

\[
\mathcal S(\epsilon)=\frac A\epsilon+B(\epsilon),
\qquad
B(\epsilon)=-\frac{L(\epsilon)}\pi-\frac1{2\pi}
+O(\epsilon(1+|\log\epsilon|)),
\tag{4}
\]

and

\[
\mathcal T(\epsilon)
=-\frac1\pi\log\epsilon
+\frac{\log16-1}{\pi}
+O(\epsilon(1+|\log\epsilon|)).
\tag{5}
\]

In particular, \(|B(\epsilon)|\leq C(1+|\log\epsilon|)\) and \(|\epsilon B'(\epsilon)|\leq C\) in a smaller sector and disk.

For complex \(s\) with sufficiently large positive real part, consider the disk

\[
\left|\epsilon-\frac As\right|<\frac A{2|s|}.
\tag{6}
\]

It stays in a fixed sector \(|\arg\epsilon|\leq2\pi/3\) and near zero. On its boundary,

\[
|s\epsilon-A|=\frac A2,
\qquad
|\epsilon B(\epsilon)|
\leq\frac{C(1+\log|s|)}{|s|}<\frac A2.
\]

Rouché's theorem gives exactly one solution of

\[
s\epsilon-A-\epsilon B(\epsilon)=0
\]

in that disk. Its derivative with respect to \(\epsilon\) is \(s+O(\log|s|)\), so the solution is simple and depends holomorphically on \(s\). These local solutions agree by uniqueness, giving an analytic inverse on one half-plane \(\operatorname{Re}s>R_0\). On the positive real axis it is the physical long folded-string branch. Moreover,

\[
\epsilon(s)=\frac As+O\!\left(\frac{1+\log|s|}{|s|^2}\right)
\tag{7}
\]

uniformly throughout that half-plane.

Substituting (7) into (5) proves the exact remainder estimate

\[
\boxed{
\mathcal T(s)=\frac{\log(8\pi s)-1}{\pi}+r(s),
\qquad
|r(s)|\leq C\frac{1+\log|s|}{|s|},
\qquad \operatorname{Re}s>R_0.}
\tag{8}
\]

The word “exact” here means that \(r\) is the remainder of the full elliptic trajectory on its analytic long-string branch. No truncation of its inverse-spin series is used to define it.

## Hardy estimate and a signed Laplace kernel

The estimate (8) implies that \(r\) belongs to \(H^2\) on every sufficiently shifted right half-plane. Indeed, for large \(a\),

\[
\sup_{x\geq a}\int_{-\infty}^{\infty}|r(x+iy)|^2dy
\leq C\frac{(1+\log a)^2}{a}.
\tag{9}
\]

To see the scale, substitute \(y=xt\) in the bound from (8). The integrals of \((1+t^2)^{-1}\), its product with \(\log(1+t^2)\), and its product with \(\log^2(1+t^2)\) are finite. The resulting \((1+\log x)^2/x\) bound decreases for sufficiently large \(x\).

The half-plane Hardy–Laplace representation therefore gives a function \(f_a\in L^2(0,\infty)\) with

\[
r(a+z)=\int_0^\infty e^{-zt}f_a(t)\,dt,
\qquad \operatorname{Re}z>0,
\]

\[
\|f_a\|_2\leq C\frac{1+\log a}{\sqrt a}.
\tag{10}
\]

For clarity, this representation follows by taking the inverse Fourier transform of the \(L^2\) boundary value \(r(a+iy)\). Half-plane analyticity and the uniform \(H^2\) bound put its support on \(t\geq0\); moving the vertical line multiplies that transform by \(e^{-xt}\). Parseval gives (10), and Cauchy–Schwarz makes the Laplace integral absolutely convergent at positive real part. Since \(r(\bar s)=\overline{r(s)}\), the kernel can be chosen real. Positivity is neither assumed nor concluded.

Fix a large real cutoff \(s_0\), take \(a=s_0/2\), and let \(h>0\). Then

\[
r(s_0+hk)
=\int_0^\infty e^{-hkt}
e^{-(s_0-a)t}f_a(t)\,dt.
\tag{11}
\]

Its density is integrable, with

\[
\int_0^\infty
\left|e^{-(s_0-a)t}f_a(t)\right|dt
\leq\frac{\|f_a\|_2}{\sqrt{2(s_0-a)}}
\leq C\frac{1+\log s_0}{s_0}.
\tag{12}
\]

Push this signed density forward under \(y=e^{-ht}\). The result is a finite real signed measure \(\chi_{s_0,h}\) on \([0,1]\) satisfying

\[
\boxed{
r(s_0+hk)=\int_0^1y^k\,d\chi_{s_0,h}(y),
\qquad
\|\chi_{s_0,h}\|_{\mathrm{TV}}
\leq C\frac{1+\log s_0}{s_0}.}
\tag{13}
\]

The bound is independent of the positive step \(h\). This is the required exact moment norm, and it tends to zero with the cutoff.

## Physical spin and the continuation theorem

Sample the classical trajectory at even physical spins \(S=J+2k\). With \(s_0=J/\sqrt\lambda\), \(h=2/\sqrt\lambda\), equation (8) becomes

\[
E_{\mathrm{cl}}(J+2k)-(J+2k)
=\tau_*+a_\lambda\log(1+k/\eta)+d_k,
\]

\[
a_\lambda=\frac{\sqrt\lambda}{\pi},
\qquad
\eta=\frac J2,
\qquad
\tau_*=\frac{\sqrt\lambda}{\pi}
\left[\log\frac{8\pi J}{\sqrt\lambda}-1\right].
\tag{14}
\]

The exact classical remainder has a signed moment representation with

\[
\boxed{
\|\chi_{J,\lambda}\|_{\mathrm{TV}}
\leq C\frac{\lambda}{J}
\left[1+\log\frac J{\sqrt\lambda}\right],
\qquad J/\sqrt\lambda\ \text{sufficiently large}.}
\tag{15}
\]

For every fixed \(\lambda>0\), a finite even cutoff makes this norm smaller than \(\tau_*-4\). Thus the exact classical trajectory meets the corrected-log hypothesis of [logarithmic-spin moment calculus](log-spin-moment-calculus.md). If its traced current coefficients satisfy the coefficient functional hypothesis there, that family's retarded sum continues to \(\operatorname{Re}u>0,|u|<1\).

The coefficient hypothesis remains essential. This calculation proves a norm for dimensions, not for the products of vacuum OPE coefficients and thermal one-point functions.

## What this says about Bernstein and QSC claims

The classical trajectory has \(d\mathcal T/d\mathcal S=1/k-1>0\) and a negative second derivative on the positive real branch. Those facts do not prove complete monotonicity of all higher derivatives or a Pick property. The signed Hardy construction proves the weaker norm actually needed for continuation, so no such positivity claim is required.

The inspected finite-coupling QSC evidence does not provide a contrary obstruction. [Gromov–Levkovich-Maslyuk–Sizov, Section 4.2](https://arxiv.org/html/1504.06640#S4.SS2) describes non-real branch points in the inverse function \(S(\Delta)\). They need not be singularities of \(\Delta(S)\): a local relation \(S-S_*=c\sqrt{\Delta-\Delta_*}\) inverts to an analytic quadratic relation. That plot therefore cannot establish failure of a right-half-plane moment representation for the spin trajectory. No exact QSC Bernstein or Pick certificate is obtained here either.

For the actual finite-coupling leading trajectory, a useful sufficient next estimate is now explicit: after subtracting the exact logarithm and constant, prove analyticity in a shifted right half-plane and an \(H^2\) bound there, or a decomposition into the moment multipliers already allowed in the logarithmic-spin theorem. The classical proof establishes these properties from convergent elliptic data. The full quantum correction, the relevant current-channel residues, and the complete family sum are still uncontrolled.

The result is therefore a proved strong-coupling classical trajectory norm, with its finite-\(\lambda\) gap stated explicitly. It does not determine the SYM bounce proposition.
