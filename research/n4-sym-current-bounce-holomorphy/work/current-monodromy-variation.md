# Exact first-order current spectral variation

The boundary-equivalent equation derived in [current core perturbation](current-core-perturbation.md) determines the entire first-order spectral correction at zero spatial momentum through a finite residue and classical hypergeometric data. Its high-frequency limit fixes the previously conditional leading bounce coefficient:

\[
I_1(w)=-65\pi^2\sqrt3\,w^6e^{-\pi w}\cos(\pi w)
+O(w^5e^{-\pi w}),\qquad w\to+\infty.
\]

Here \(I_\gamma=I_0+\gamma I_1+O(\gamma^2)\) refers to the formal response of the corrected bulk equations, with the vacuum normalization and fixed temperature maintained. Fourier integration of this formal first coefficient gives a seventh-order leading blowup on approaching the classical bounce from below. Identifying it with a locally uniform asymptotic coefficient of the exact SYM family requires an additional limit-interchange/remainder estimate. That estimate is not established here, and this finite-order result does not decide the exact finite-coupling proposition.

## Parameter and boundary normalization

Use the strict coupled equations and their exact first-order reduction \(B=A+(2\gamma/3)C\) from [1804.01912v3](../input/arxiv-1804.01912v3/source/paperv3.tex), as derived in [the preceding calculation](current-core-perturbation.md). In this note, \(w=\omega/(2\pi T)=\nu/(2\pi)\) is held fixed. The source's horizon-radius frequency is \(\widetilde w=w(1+265\gamma/16)+O(\gamma^2)\).

At the AdS boundary the source solution has logarithmic coefficient

\[
B=1-\ell_\gamma u\log u+g_\gamma u+\cdots,
\qquad
\ell_\gamma=w^2(1+265\gamma/8)+O(\gamma^2).
\]

Normalize the response basis to \((1+265\gamma/8)u+\cdots\), and define

\[
\mathfrak g_\gamma=\frac{g_\gamma}{1+265\gamma/8},
\qquad I_\gamma=\operatorname{Im}\mathfrak g_\gamma.
\]

This incorporates the fixed-temperature horizon-radius conversion and keeps the vacuum spectral coefficient fixed. It is a frequency-independent coordinate/prefactor conversion, not an extra normalization of the current. The spatial-current normalization in the problem then gives

\[
\rho_\gamma(\nu)=8\pi A\,I_\gamma(w),
\qquad A=\frac{\pi^3}{12},
\]

to the perturbative order being computed. Real contact choices in \(g_\gamma\) do not change \(I_\gamma\).

## Exact residue at the ordinary classical point

Put \(y=1/u\). At \(\gamma=0\), the point \(y=0\) is ordinary:

\[
A_{yy}-\frac{2y}{1-y^2}A_y
+\frac{w^2y}{(1-y^2)^2}A=0.
\tag{1}
\]

Let \(f_0,f_1\) have initial data \((1,0)\) and \((0,1)\) there. Their Wronskian is \(1/(1-y^2)\). If \(f(y)=\sum c_ny^n\), the exact recurrence is

\[
(n+2)(n+1)c_{n+2}
=2n^2c_n-(n-2)(n-1)c_{n-2}-w^2c_{n-1},
\]

with negative-index coefficients zero. The terms needed for the residue are

\[
\begin{aligned}
f_0&=1-\frac{w^2y^3}{6}-\frac{3w^2y^5}{20}
+\frac{w^4y^6}{180}-\frac{11w^2y^7}{84}+\cdots,\\
f_1&=y+\frac{y^3}{3}-\frac{w^2y^4}{12}
+\frac{y^5}{5}-\frac{w^2y^6}{10}
+\left(\frac17+\frac{w^4}{504}\right)y^7+\cdots.
\end{aligned}
\]

At fixed horizon-radius frequency, the perturbations of the first- and zeroth-derivative coefficients are

\[
p_1(y)=\frac5{72}\left(\frac{2340}{y^3}
-\frac{19450}{y^5}+\frac{8493}{y^7}\right),
\]

\[
q_1(y)=\frac{w^2}{16(1-y^2)^2}
\left(\frac{2600}{y}-\frac{9081}{y^3}
+\frac{5951}{y^5}\right).
\]

The additional fixed-temperature term is analytic at \(y=0\), so it does not affect the residue. Let

\[
Y_0=\begin{pmatrix}f_0&f_1\\f_0'&f_1'\end{pmatrix},
\qquad
\delta\mathcal A=\begin{pmatrix}0&0\\-q_1&-p_1\end{pmatrix}.
\]

The first variation of the positively oriented local \(y\)-monodromy is

\[
M_\infty=\mathbf1+2\pi i\gamma K(w)+O(\gamma^2),
\qquad
K=\operatorname{Res}_{y=0}(Y_0^{-1}\delta\mathcal A Y_0).
\]

Substituting the finite Taylor data gives the exact polynomial matrix

\[
\boxed{
K(w)=\begin{pmatrix}
-195w^4/4&1000w^2/3\\
-125w^2&195w^4/4
\end{pmatrix}.}
\tag{2}
\]

Its eigenvalues are

\[
\pm w^2\sqrt{\frac{38025}{16}w^4-\frac{125000}{3}}.
\]

The leading logarithmic exponents \(\pm195w^4/4\) convert under the inner coordinate \(z\propto wy^{3/2}\) into \(\pm65w^4/2\), agreeing with the earlier inner calculation. Equation (2) also retains exact lower powers of frequency and makes no high-frequency approximation.

## Monodromy trace and the spectral response

For real \(w>0\), take a real boundary source/response basis with the normalization above. The boundary monodromy is

\[
M_0=\begin{pmatrix}1&0\\-2\pi iw^2&1\end{pmatrix}.
\]

The incoming and outgoing horizon solutions have coefficient vectors \((1,\mathfrak g_\gamma)\) and \((1,\mathfrak g_\gamma^*)\), and their monodromy eigenvalues at fixed temperature are \(e^{\pi w}\) and \(e^{-\pi w}\). Writing \(H=\cosh\pi w\), \(S=\sinh\pi w\), one obtains directly

\[
\operatorname{tr}(M_0M_1)
=2H-\frac{2\pi w^2S}{I_\gamma}.
\tag{3}
\]

The other horizon has trace \(2\cos\pi w\), unchanged to first order at fixed temperature. Choose the standard based loops with the infinity connector passing below the physical horizon, so that the sphere relation reads

\[
\operatorname{tr}(M_\infty M_0M_1)=2\cos\pi w.
\]

At \(\gamma=0\), \(M_\infty=\mathbf1\), and (3) reproduces

\[
I_0(w)=\frac{\pi w^2\sinh\pi w}{\cosh\pi w-\cos\pi w}.
\]

At first order, corrections to the basis transporting \(K\) do not enter, since the unperturbed infinity monodromy is the identity. If \(K_b\) is (2) transported to the unperturbed boundary basis,

\[
I_1=-\frac{iI_0^2}{w^2S}
\operatorname{tr}(K_bM_0M_1^{(0)}).
\tag{4}
\]

This calculation fixes the imaginary response without determining the full real/contact part of the connection coefficient.

## Explicit classical connection data

Continue the boundary-source-normalized incoming classical solution below \(u=1\), and denote its ordinary-point data by

\[
a=A_0(y=0),\qquad b=\partial_yA_0(y=0).
\]

Let

\[
\alpha=\frac{(1-i)w}{2},\qquad
\beta=-\frac{(1+i)w}{2},\qquad c_h=1-iw,
\qquad
\mathcal N=\frac{\Gamma(1+\alpha)\Gamma(1+\beta)}{\Gamma(c_h)}.
\]

In \(\zeta=(1-u)/(1+u)\), the classical incoming solution is

\[
A_0(u)=\mathcal N\,\zeta^{-iw/2}
{}_2F_1(\alpha,\beta;c_h;\zeta).
\]

Gauss's value at \(\zeta=1\) fixes its source to one. The chosen path gives \(\arg\zeta=+\pi\) at \(u=\infty\). Hence, with

\[
F_0={}_2F_1(\alpha,\beta;c_h;-1),
\qquad
F_1={}_2F_1(\alpha+1,\beta+1;c_h+1;-1),
\]

the required data are exactly

\[
\boxed{
a=\mathcal N e^{\pi w/2}F_0,
\qquad
b=\mathcal N e^{\pi w/2}
\left(iwF_0-\frac{w^2}{1-iw}F_1\right).
}
\tag{5}
\]

The outgoing data on this path are \(e^{-\pi w}(a^*,b^*)\). Equality of the classical Wronskians gives the useful identity

\[
e^{-\pi w}\operatorname{Im}(a^*b)=I_0.
\]

Write \(K=\left(\begin{smallmatrix}k&l\\m&-k\end{smallmatrix}\right)\), and define

\[
\begin{aligned}
P&=ma^2-2kab-lb^2,\\
Q&=l|b|^2-m|a|^2+2k\operatorname{Re}(ab^*).
\end{aligned}
\]

Changing basis in (4) and multiplying the two-by-two matrices gives

\[
\boxed{
I_1(w)=\frac{\pi e^{-\pi w}}{\sinh\pi w}
\left[
\frac{\cosh\pi w\cos\pi w-1}{\cosh\pi w-\cos\pi w}\,Q
-\operatorname{Re}P
\right].
}
\tag{6}
\]

Equations (2), (5), and (6) provide the first-order real-frequency spectral correction in classical special functions. A different path or loop orientation must be accompanied by the corresponding basis conjugation or sign change; mixing those conventions would change (6) incorrectly.

## Controlled high-frequency endpoint limit

Along the below-horizon real interior path, define the optical coordinate

\[
X(u)=\frac12\log\frac{1-\sqrt u}{1+\sqrt u}
-\arctan\sqrt u,
\qquad X_s=-\frac\pi2+\frac{i\pi}{2},
\qquad Y=X-X_s\in(-\infty,0).
\]

For \(\psi=u^{-1/4}A_0\), the exact classical Schrödinger potential in this coordinate is

\[
V(X)=\frac3{16u}+\frac u8-\frac{5u^3}{16}.
\]

Subtracting the endpoint Bessel potential gives

\[
U(Y)=V(X_s+Y)+\frac5{36Y^2}\in L^1(-\infty,0).
\]

Indeed, \(U=O(|Y|^{-2/3})\) at zero and \(U=O(Y^{-2})\) at the horizon end. This is an ordinary real-half-line matching problem. The canonical Bessel Jost solutions with index \(1/3\) are bounded by a constant times \(h_w(x)=\min(1,(wx)^{1/6})\), where \(x=-Y>0\); their Wronskian is proportional to \(w\). The Volterra kernel therefore has weighted norm at most \(C\|U\|_1/w\). Its Neumann estimate controls the incoming solution and its two endpoint coefficients with relative error \(O(w^{-1})\). The apparent lower-order endpoint terms cancel in the antisymmetric Green kernel, so the coefficient extraction retains the two Bessel powers.

Combining that estimate with Stirling's expansion of \(\mathcal N\) and the small-argument Hankel coefficients gives

\[
\begin{aligned}
a&=\frac{2\pi}{3^{2/3}\Gamma(2/3)}
w^{2/3}e^{\pi w/2}
e^{i(\pi w/2-\pi/3)}[1+O(w^{-1})],\\
b&=\frac{2\pi}{3^{1/3}\Gamma(1/3)}
w^{4/3}e^{\pi w/2}
e^{i(\pi w/2+\pi/3)}[1+O(w^{-1})].
\end{aligned}
\tag{7}
\]

Only ordinary relative errors are needed: the exact trace identity (6) already supplies the exponentially small prefactor. Using \(\Gamma(1/3)\Gamma(2/3)=2\pi/\sqrt3\), the leading terms are

\[
Q=\frac{65\pi\sqrt3}{2}
w^6e^{\pi w}[1+O(w^{-1})],
\]

\[
\operatorname{Re}P
=65\pi\sqrt3\,w^6e^{\pi w}\cos\pi w
+O(w^5e^{\pi w}).
\]

Substitution in (6) proves the absolute, rather than relative-at-cosine-zero, estimate

\[
\boxed{
I_1(w)=-65\pi^2\sqrt3\,w^6e^{-\pi w}\cos\pi w
+O(w^5e^{-\pi w}).
}
\tag{8}
\]

Relative to the classical first-bounce term \(2\pi w^2e^{-\pi w}\cos\pi w\), its leading multiplier is \(-65\pi\sqrt3\,w^4/2\). This establishes the leading real-frequency coefficient that the inner Stokes calculation alone left conditional.

## Singular first perturbative coefficient

Define \(C_1\) by Fourier integrating the formal order-\(\gamma\) response coefficient of the strict corrected equations, with \(\gamma=\zeta(3)/(8\lambda^{3/2})\). This definition is justified by the frequency bounds below; it does not yet assert a locally uniform expansion \(C_\lambda=C_\infty+\gamma C_1+\cdots\) of the exact SYM correlator. Equations (8) and the fixed current normalization give, for \(\nu>0\),

\[
\rho_1(\nu)=-\frac{65\sqrt3}{96}\nu^6
e^{-\nu/2}\cos(\nu/2)+O(\nu^5e^{-\nu/2}),
\]

\[
f_1(\nu)=\frac{\rho_1(\nu)}{2\sinh(\nu/2)}
=-\frac{65\sqrt3}{96}\nu^6e^{-\nu}\cos(\nu/2)
+O(\nu^5e^{-\nu}).
\tag{9}
\]

Thus the first coefficient's Fourier integral converges on \(|\operatorname{Im}z|<1\). Approach \(z_b=1/2+i\) from this strip by \(z=z_b-i\delta\), \(\delta>0\). The resonant positive-frequency exponential has integral \(\int_0^\infty\nu^6e^{-\delta\nu}d\nu=720\delta^{-7}\). The opposite cosine exponential remains bounded, the negative-frequency contribution is absolutely bounded, and the remainder in (9) contributes at most \(O(\delta^{-6})\). Consequently

\[
\boxed{
\lim_{\delta\downarrow0}\delta^7 C_1(z_b-i\delta)
=-\frac{975\sqrt3}{8\pi}.
}
\tag{10}
\]

This proves a genuine singularity and seventh-order leading blowup of the first perturbative coefficient. A meromorphic Laurent pole is not asserted without proving the corresponding continuation of the remainder. Formally the coefficient matches \(-975i\sqrt3/[8\pi(z-z_b)^7]\), but (10) is the stronger justified statement about the actual approach used here.

The singular formal coefficient does not refute the exact finite-coupling proposition. The exact cigar calculation already shows how all finite orders can be singular while the complete finite-parameter family is entire. Here there is also a separate interchange issue: the corrected equations determine the response at fixed frequency, while identifying the Fourier-integrated coefficient with the exact SYM strip expansion requires a justified remainder estimate. [The logarithmic-frequency transfer criterion](logarithmic-frequency-transfer.md) reduces a sufficient estimate to a fixed positive Euclidean window and a perturbative bound up to \(A\log(1/h)\); it does not require perturbation theory at all frequencies. Neither input is proved for exact SYM here. The regime \(\nu\sim\lambda^{3/8}\) is where the derivative expansion becomes nonuniform; expecting its strip contribution to be beyond all algebraic orders is not a substitute for the positive bound. The result supplies quantitative, observable-specific perturbative evidence and the scale \(\gamma\nu^4\), not a conclusion after summing all string corrections.

## Targeted numerical validation

[current-monodromy-check.py](current-monodromy-check.py) evaluates (5)–(6) at 90 decimal digits. Run it with `uv run --no-project --with mpmath python research/n4-sym-current-bounce-holomorphy/work/current-monodromy-check.py` from the repository root. The ratios to the leading expression in (8), away from cosine zeros, are:

| \(w\) | \(I_1/I_{1,\mathrm{leading}}\) |
| --- | --- |
| 5 | 0.69619139664884 |
| 10 | 0.88536886732189 |
| 20 | 0.95541823307629 |
| 40 | 0.98244940276912 |

At \(w=0.01\), \(I_1/(125w)=0.99965105971993\), consistent with the source's conductivity correction. The classical flux identity above held to approximately \(10^{-89}\) or better in these evaluations. These checks validate normalization and the limiting coefficient; the monodromy and asymptotic derivations supply the analytic argument.
