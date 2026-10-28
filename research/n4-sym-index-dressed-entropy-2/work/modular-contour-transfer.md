# Modular image of the original contour

Date: 2026-10-28. Seventh analytic batch. Status: an exact original-cycle modular factorization, an evaluated residual on a full-source unit-root slice, and a controlled first annular contour move. No complete modular cycle replacement or new coefficient-window entropy bound is established. The new derivation awaits independent review.

The unit entry, problem and current report were read in full. The Markdown style skill is applied. This note keeps the original SU subtraction and all physical source modes. It does not identify a modular image of the physical contour with a new unit torus.

## Physical slice

Fix \(t\in\{2/9,1/4\}\), put \(n=N^2\), and choose

\[
\kappa=\frac{(1-t)^3}{120t},\qquad
\delta_N=\frac{\kappa}{n},\qquad
x=e^{-\delta_N},\qquad
u=v=it,\qquad p=t,\qquad q=-xt.
\tag{1}
\]

These parameters obey \(xuv=pq\) and lie strictly in the original expansion chamber. Write

\[
\beta=-\log t,\qquad
s=\frac{\beta}{2\pi},\qquad
\epsilon_N=\frac{\delta_N}{2\pi},
\]
\[
\tau=is,\qquad
\sigma=\frac12+i(s+\epsilon_N),\qquad
\Delta_1=-1+i\epsilon_N,\qquad
\Delta_2=\Delta_3=\frac14+is.
\tag{2}
\]

Then \(p=e^{2\pi i\tau}\), \(q=e^{2\pi i\sigma}\), the three electric fugacities are \(e^{2\pi i\Delta_a}\), and the chosen additive lifts satisfy

\[
\Delta_1+\Delta_2+\Delta_3=\tau+\sigma-1.
\tag{3}
\]

The integer lift in \(\Delta_1\) is part of the displayed modular chart. Changing it changes the cocycle and residual together.

## A direct nonvanishing bound

This slice has zero quadratic rate for the actual signed index and for the total variation of its original gauge integrand. A finite-rank argument suffices.

Use the exact scalar decomposition

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{4}
\]

For arbitrary transverse phases with the same radii and \(0<x<1\),

\[
|h_m|\le H_m(t):=
\frac{6t^m}{(1-t^m)^2},\qquad
C_t:=\sum_{m\ge1}H_m(t)
\le\frac{6t}{(1-t)^3}.
\tag{5}
\]

Indeed, the numerator of \(h_m\) is bounded by \(4t^m+2t^{2m}\). Since \(1-x^m\le m\delta_N\), the complete regular-source action on the unitary gauge contour satisfies

\[
\left|\sum_{m\ge1}\frac{g_m}{m}
\left(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\right)\right|
\le 2\kappa C_t\le\frac1{10}.
\tag{6}
\]

The scalar reference measure is positive. Its exact SU partition function is

\[
I_N^{\rm sc}(x)=D_N(x)^{-1},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{7}
\]

Dividing the full index by (7) gives an expectation of the exponential of the complete action in (6). Consequently,

\[
\left|\frac{I_N}{I_N^{\rm sc}}-1\right|
\le e^{1/10}-1\le\frac19,
\tag{8}
\]
\[
\frac89 I_N^{\rm sc}\le |I_N|
\le\frac{10}{9}I_N^{\rm sc},\qquad
e^{-1/10}I_N^{\rm sc}\le {\rm TV}(I_N)
\le e^{1/10}I_N^{\rm sc}.
\tag{9}
\]

Here total variation includes the original normalized Haar measure and the entire special-unitary integrand. The elementary inequalities

\[
\delta_Nj\,e^{-\delta_Nj}
\le 1-e^{-\delta_Nj}\le\delta_Nj
\]

give \(\log I_N^{\rm sc}=O_\kappa(N\log N)\). Thus both ordinary limits

\[
\lim_N\frac1{N^2}\log|I_N|=0,\qquad
\lim_N\frac1{N^2}\log{\rm TV}(I_N)=0
\tag{10}
\]

are established without assuming that one saddle dominates. The earlier [complex unit-root theorem](small-source-signed-saddle.md) gives the stronger relative expansion and may be used to evaluate subquadratic factors. It is not needed for (8)–(10).

## Exact modular residual

Use additive notation \(\Gamma(a;\tau,\sigma)=\Gamma_e(e^{2\pi ia};e^{2\pi i\tau},e^{2\pi i\sigma})\). The Felder–Varchenko relation gives

\[
\Gamma(a;\tau,\sigma)
=e^{-\pi iQ(a;\tau,\sigma)}\mathcal R(a),
\tag{11}
\]
\[
\mathcal R(a)=
\frac{\Gamma(a/\sigma;\tau/\sigma,-1/\sigma)}
{\Gamma((a-\sigma)/\tau;-\sigma/\tau,-1/\tau)},
\tag{12}
\]
\[
\begin{aligned}
Q(a;\tau,\sigma)
={}&\frac{a^3}{3\tau\sigma}
-\frac{\tau+\sigma-1}{2\tau\sigma}a^2\\
&+\frac{\tau^2+\sigma^2+1+3\tau\sigma-3\tau-3\sigma}
{6\tau\sigma}a\\
&-\frac{(\tau+\sigma-1)(\tau\sigma-\tau-\sigma)}
{12\tau\sigma}.
\end{aligned}
\tag{13}
\]

The identity and its period conventions are taken from [Felder–Varchenko, arXiv:math/9907061v2](https://arxiv.org/abs/math/9907061v2). In the chart (2), all four nomes in (12) are strictly inside the disk for sufficiently large \(N\). Their limiting moduli are

\[
\begin{array}{c|cc}
&\text{first nome}&\text{second nome}\\ \hline
\text{numerator}&
e^{-\pi s/(s^2+1/4)}&
e^{-2\pi s/(s^2+1/4)}\\
\text{denominator}&
e^{-\pi/s}&e^{-2\pi/s}.
\end{array}
\tag{14}
\]

They are respectively smaller than \(t,t^2,t^2,t^4\), because \(s<1/2\). Thus this example does not rely on a transformed nome lying on the unit circle.

Let \(J_N\) be the original SU gamma integral with every gamma factor replaced by \(\mathcal R\), while keeping the physical prefactor \((p;p)_\infty^{N-1}(q;q)_\infty^{N-1}/N!\), the Cartan factors, and the original gauge cycle. Put

\[
K_N=\frac{\Delta_1\Delta_2\Delta_3}{\tau\sigma}.
\]

The cubic polynomial obeys

\[
\sum_{a=1}^3 Q(\Delta_a)-Q(0)=K_N,
\]
\[
\sum_{a=1}^3\bigl[Q(\Delta_a+w)+Q(\Delta_a-w)\bigr]
-Q(w)-Q(-w)=2K_N.
\tag{15}
\]

To check (15), the \(w^2\) coefficient vanishes by (3), and the constant is the first identity. The symmetric-cubic identity gives the latter directly. Therefore the complete anomaly is gauge independent, and the exact SU factorization is

\[
\boxed{I_N=e^{A_N}J_N,\qquad
A_N=-\pi i\left[(N^2-1)K_N+(N-1)Q(0)\right].}
\tag{16}
\]

The \(Q(0)\) term reflects the convention of retaining the physical Euler prefactor in \(J_N\); no transformed-Euler factor has been silently omitted.

At \(\epsilon_N=0\),

\[
K_0=-1+\frac1{16(s^2-is/2)},\qquad
\operatorname{Re}(-\pi iK_0)
=\frac{\pi}{32s(s^2+1/4)}
=:C(\beta)
=\frac{\pi^4}{4\beta(\beta^2+\pi^2)}.
\tag{17}
\]

Since \(K_N-K_0=O(\delta_N)\) and \(Q(0)\) stays bounded, (9), (10) and (16) prove

\[
\boxed{
\lim_N\frac1{N^2}\log|J_N|
=\lim_N\frac1{N^2}\log{\rm TV}(J_N)
=-C(\beta).}
\tag{18}
\]

These are ordinary logarithmic rates; adding one would replace the negative limit by zero. For both target radii, \(\beta<8/5\) and \(\pi>3\), so

\[
C(\beta)>
\frac{10125}{9248}>1.
\tag{19}
\]

For example, \(\log(9/2)<8/5\) follows from the first four positive terms of the exponential series. No numerical parameter scan is used.

Thus the complete transformed residual has a quadratic effect of magnitude greater than one even though every nome in (12) is small. Its exponential suppression cancels the positive modular anomaly on the actual original cycle. Replacing it by a vacuum value, or assuming that its logarithm is controlled only by the small nomes, would give the wrong leading answer on this physical slice.

This does not establish positive pressure of the original index: (10) proves precisely the opposite on the stated shrinking scalar-phase slice.

## The transformed original cycle

Write the original gauge eigenvalues as \(z_j=e^{2\pi iy_j}\). Equation (12) maps each real gauge coordinate into the correlated pair

\[
Z_A(y)=e^{2\pi iy/\sigma},\qquad
Z_B(y)=e^{2\pi iy/\tau}.
\tag{20}
\]

As \(y\) traverses an original interval of length one,

\[
\frac{Z_A(y+1)}{Z_A(y)}=e^{2\pi i/\sigma},
\qquad
\frac{Z_B(y+1)}{Z_B(y)}=e^{2\pi i/\tau}.
\tag{21}
\]

These are inverses of nomes in (12), not unit multipliers. On (2), \(Z_B\) is a radial path and \(Z_A\) is a spiral. The electric shifts multiply them by the corresponding fixed transformed arguments. The two paths remain coupled through the same \(y\); they are not independent contours for the two gamma functions.

The complete product is still periodic in every original gauge coordinate because (16) is pointwise and its anomaly is independent of the gauge variables. Its endpoints are identified by the exact transition factors. Replacing \(Z_B\) by a unit-circle variable would instead integrate \(y\) along a segment of period \(\tau\), changing the cycle. Small dual nomes do not authorize that replacement.

The distinction is also visible in [Brünner–Regalado–Spiridonov, arXiv:1611.03831v2, equations (25)–(29)](https://arxiv.org/html/1611.03831v2#S3.SS3): their transformed-background index is rewritten as a modified integral. This is not an assertion that the original index equals an independent transformed unit-torus integral. Here (16) instead keeps the original cycle explicitly.

## A complete first contact family

There is a useful rigorous partial transport result. Use a \(U(N)\) eigenvalue lift of the center-invariant SU integrand, retaining the subtraction by one. This is the same SU observable, not an index with an additional abelian multiplet. It allows one eigenvalue contour to be moved while the other eigenvalues stay on their unit circles.

The scalar pair factor is

\[
P_x(w)=\frac{(1-w)(1-w^{-1})}
{(1-xw)(1-x/w)}.
\tag{22}
\]

The complete integrand is the scalar integrand multiplied by \(e^{S_N}\), with \(S_N\) the exact action in (6). The regular action is holomorphic and nonzero as a multiplicative factor when all pair ratios lie in \(t<|w|<t^{-1}\).

For large \(N\), \(x>\sqrt t\). Shrinking one eigenvalue circle from radius one to radius \(c=\sqrt t\) crosses exactly

\[
z_i=xz_j,\qquad j\ne i.
\tag{23}
\]

Every flavor or derivative pole has modulus at most \(t\), and the inverse scalar poles lie outside the unit circle. Distinct generic spectator eigenvalues give simple poles. The explicit residue densities below extend continuously to spectator collisions on the remaining unit circles.

The scalar pair residue is explicitly

\[
\operatorname{Res}_{w=x}
P_x(w)\frac{dw}{w}
=-\frac{1-x}{x(1+x)}.
\tag{24}
\]

The other scalar interactions of the resulting length-two string obey, for \(|w|=1\),

\[
\left|P_x(w)P_x(xw)\right|
=x^{-1}\frac{|1-w|}{|1-x^2w|}
\le x^{-2}.
\tag{25}
\]

The equality follows by cancelling the conjugate-modulus factors, and the inequality uses

\[
|1-x^2w|^2=(1-x^2)^2+x^2|1-w|^2.
\]

All regular source modes remain in the residue. At the string configuration, the eigenvalue moduli lie between \(x\) and one, so

\[
|S_N|\le
2\kappa\sum_{m\ge1}H_m(t)x^{-m}
\le 2\kappa C_{\rm cap}(t),
\]
\[
C_{\rm cap}(t)=
\frac{6\sqrt t}{(1-t)^2(1-\sqrt t)}.
\tag{26}
\]

This controls the full derivative tail, because \(x>\sqrt t\).

Let \(\mathcal C_{i,j}\) denote the full residue integral (23), with its original normalization, and let \({\rm TV}(\mathcal C_{i,j})\) be the integral of its absolute density over the remaining unit circles. Equations (24)–(26) and the positive \((N-2)\)-rank scalar integral give

\[
\sum_{j\ne i}{\rm TV}(\mathcal C_{i,j})
\le
e^{2\kappa C_{\rm cap}(t)}
\frac{x^{-2(N-2)}}{N x(1+x)(1-x)}
I_{N-2}^{\rm sc}(x).
\tag{27}
\]

For the harmless algebraic endpoint take \(I_0^{\rm sc}=1-x\), \(I_1^{\rm sc}=1\). Then at every rank

\[
\frac{I_{N-2}^{\rm sc}}{I_N^{\rm sc}}
=(1-x^{N-1})(1-x^N).
\]

Using \(1-x^k\le k(1-x)\), \(1-x\le\kappa/N^2\), and \(x^{-2N+3}\le e^\kappa\), equation (27) implies the explicit bound

\[
\boxed{
\sum_{j\ne i}{\rm TV}(\mathcal C_{i,j})
\le
\frac{\kappa e^{\kappa+2\kappa C_{\rm cap}(t)}}{N}
I_N^{\rm sc}(x).}
\tag{28}
\]

The exact annular residue formula is

\[
I_N=I_N^{(i,c)}+\sum_{j\ne i}\mathcal C_{i,j},
\tag{29}
\]

where only the \(i\)-th gauge circle has radius \(c\). Since (9) supplies a nonzero lower bound for the original signed index, (28)–(29) prove

\[
I_N^{(i,c)}=I_N[1+O_{t,\kappa}(N^{-1})].
\tag{30}
\]

Multiplication by the exact common factor \(e^{-A_N}\) transfers the same relative result to the modular residual. This evaluates the entire first radial contact family, including its full source and special-unitary normalization. It is not a claim that the remaining coordinates can all be moved with the same constant or that the radial move completes an exchange of modular period cycles.

## Residue closure beyond this annulus

The finite annular identity does not encounter the essential origin. Continuing all eigenvalues to zero would require a different convergence theorem and all later contact families.

The older [Goldstein–Jejjala–Lei–van Leuven–Li residue construction, arXiv:2011.06605v2, section 2.2](https://arxiv.org/html/2011.06605v2#S2.SS2) develops modular residue expressions and Cardy behavior. Its discussion following equation (35) leaves the complete analysis of poles inside the unit circles beyond its scope. It does not supply the needed fixed-radius uniform estimate on the present original cycle.

The later [van Leuven–Mathieson–Roy analysis, arXiv:2511.10732v2, section 3.3](https://arxiv.org/html/2511.10732v2#S3.SS3) distinguishes the full Weyl measure from a reduced measure. Its displayed full-index ratio test uses a symmetric scaling \(|p|=|q|=T^3\), \(|y_a|\sim T^2\). After the first integration, the subsequent full-index residue convergence is explicitly left as a conjectural extension. The scalar-boundary family (1) is outside that symmetric scaling. Its explicit higher-rank calculation is the \(SU(3)\) Macdonald specialization, not the original all-rank four-charge index.

These observations do not rule out a reduced-measure modular closure. They prevent importing it as an already established bound for the present problem.

## Scope of the result

The evaluated result is an exact modular residual rate on a physical unit-root family and a complete first-step contour transport with relative \(O(1/N)\) error. The modular residual is exponentially nontrivial even when all four transformed nomes are small. Its cycle is the correlated modular image of the original gauge torus.

No bound below the scalar-pressure tolerance is obtained on a full fixed scalar-phase cover. No positive original signed pressure is proved. The original four-charge extraction, a complete modular period-cycle exchange, and subsequent residue convergence remain necessary before this route could decide the entropy proposition.
