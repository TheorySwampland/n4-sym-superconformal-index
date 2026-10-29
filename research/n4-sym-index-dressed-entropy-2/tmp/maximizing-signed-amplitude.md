# Completed Gaussian return at the maximizing fifth root

Date: 2026-10-28. Thirteenth analytic batch, starting from `5ef911a`. Status: an exact convergent all-mode Gaussian cycle at the excluded maximizing phase, an evaluated nonzero quadratic branch with its full \(\pi^2/(150\tau)\) cost, and an evaluated opposite amplitude for its **entire** coherent return on a fixed thin normal scale. Their exponential cancellation leaves the original index with its previously proved cap below \(7/4\). On a slowly growing normal interval, the same exact return carries the original added-one pressure without a clipped threshold. **That retained pressure is not evaluated. No original entropy equality or counterexample follows.** New derivations await independent review.

The complete [entry](../ENTRY.md) and [twelfth continuation](../output/twelfth-continuation.md) were reread. The [weak-strength theorem](../work/weak-strength-pressure.md), [mixed Gaussian cycle](../work/mixed-strength-cycle.md), and [unstable-root bound](../work/unstable-root-regular.md) are inputs. The existing obstruction to small root-equivariant product graphs in [unstable-mode-trace.md](../work/unstable-mode-trace.md) is retained, not rerun. No additional old-unit file was read; its inherited pin remains `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No agent was delegated, parameter scan performed, shared report edited, or commit made. Markdown follows the already applied style skill.

## Original maximizing source

Fix
\[
\beta=\frac\pi{\sqrt{15}},\qquad t=e^{-\beta},\qquad
\zeta=e^{2\pi i/5},\qquad
p=t e^{-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p,
\qquad \delta>0.
\tag{1}
\]
Then \(q=xuv/p\) exactly. Every physical source mode remains
\[
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}
=x^m+g_m,
\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
\Gamma=\sum_{m\ge1}\frac{f_m}{m}.
\tag{2}
\]
The original normalized SU index is
\[
I_N=e^{-\Gamma}\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{f_m}{m}p_m(U)p_{-m}(U)\right]dU.
\tag{3}
\]
The U and SU quadratic integrals agree by common-phase invariance; the full SU subtraction is the displayed \(e^{-\Gamma}\). The conditional linear-source integral introduced below is taken only after this exact equality.

At the frozen root, \(\operatorname{Re}f_1>1\), substantially outside the weak-strength reference. All fifth-multiple activities also approach one. The latter fact prevents importing a fixed higher-bath margin from the strict weak-strength theorem. This note supplies a new convergent complete cycle and evaluates its full return; it does not continue the old exponentially small-return estimate by assumption.

## A fixed first-plane rotation

Set
\[
\gamma_1=e^{i\pi/3},\qquad \gamma_m=1\quad(m\ge2).
\tag{4}
\]
At the maximizing root, the complete first mode obeys the elementary bounds
\[
\operatorname{Re}f_1-1<\frac{3421}{1250},\qquad
\operatorname{Im}f_1>\frac73.
\tag{5}
\]
Consequently
\[
\boxed{
\operatorname{Re}\gamma_1=\frac12,
\qquad
\operatorname{Re}\{\gamma_1(1-f_1)\}
=\frac{-(\operatorname{Re}f_1-1)+\sqrt3\operatorname{Im}f_1}{2}
>\frac{1579}{2500}>\frac35
}
\tag{6}
\]
at the root, using \(\sqrt3>12/7\). By continuity, the last lower bound \(3/5\) persists for all sufficiently small positive \(\delta\).

For completeness, the new imaginary-part bound in (5) can be certified without a numerical scan. Put
\[
c=\frac{1+\sqrt5}{4},\quad C=\frac{\sqrt5-1}{4},\quad
s=\sin(\pi/5),\quad S=\sin(2\pi/5),\quad D=1-C,
\]
\[
R=1-t/2-ct^2,\qquad B=t(s+S)-st^2.
\]
Multiplying the exact first letter gives
\[
\operatorname{Im}f_1(\zeta)
=\frac{2DRB+S(R^2-B^2)}{(1-2ct+t^2)^2}.
\tag{7}
\]
The rational bounds \(111/250<t<4/9\),
\[
2236067/10^6<\sqrt5<2236068/10^6,
\quad 587785/10^6<s<587786/10^6,
\quad 951056/10^6<S<951057/10^6
\]
give a lower bound greater than \(7/3\) in (7). Exact rational arithmetic checked this inequality and (6) once. The real-part bound in (5) is the existing maximizing-phase certificate.

Every higher mode has positive central precision on the inward ray:
\[
\boxed{\operatorname{Re}(1-f_m)>0\qquad(m\ge2)}
\tag{8}
\]
for all sufficiently small positive \(\delta\). For the nonresonant modes this follows from the complete root gap and its geometric regular-source tail. One may use the existing comparison \(\operatorname{Re}f_m\le e^{-m\delta/2}\), \(m\ge2\), on polynomial inward approaches. Its proof splits only the continuity estimate at \(m=O(\log(1/\delta))\); the entire geometric tail is retained.

The resonant precision is more explicit. Since \(p^{5k}=(-1)^kt^{5k}\) is real,
\[
\boxed{
1-f_{5k}
=\frac{(1-e^{-5k\delta})(1-p^{5k})}
{1-e^{-5k\delta}p^{5k}}>0.
}
\tag{9}
\]
In particular \(1-f_{5k}\sim5k\delta\) for fixed \(k\). There is no rank-independent positive margin in this sequence, and no resonant mode is removed from the construction.

## One complete convergent Gaussian cycle

Let
\[
T_N(t^+,t^-)=\int_{U(N)}
\exp\left[\sum_{m\ge1}(t_m^+p_m+t_m^-p_{-m})\right]dU,
\]
\[
S(t^+,t^-)=\exp\left[\sum_{m\ge1}m t_m^+t_m^-\right].
\tag{10}
\]
Here \(T_N\) is the complete rank-\(N\) Toeplitz integral, while \(S\) is its quadratic Szegő branch. Both will be integrated on the same cycle.

For a finite mode section, integrate \(Z_m\in\mathbb C\) with density
\[
\prod_m\frac{\gamma_m}{\pi}
e^{-\gamma_m|Z_m|^2}d^2Z_m,
\qquad
t_m^+=\sqrt{\frac{\gamma_m f_m}{m}}Z_m,
\quad
t_m^-=\sqrt{\frac{\gamma_m f_m}{m}}\overline Z_m.
\tag{11}
\]
The two slots use the **same** square root. Write the resulting complex expectation as \(\mathbb E_\gamma\). Each plane is normalized since \(\operatorname{Re}\gamma_m>0\). Gaussian integration gives exactly
\[
\mathbb E_\gamma
\exp\left[\sqrt{\gamma_m f_m/m}
(Z_mp_m+\overline Z_mp_{-m})\right]
=\exp(f_mp_mp_{-m}/m).
\tag{12}
\]
The first plane is the ordinary Gaussian plane rotated through angle \(\pi/6\) in both complexified real coordinates. Its finite-rank homotopy has \(\operatorname{Re}\gamma_1\ge1/2\); the complete Toeplitz integrand grows at most exponentially in the field radius, while the Gaussian has quadratic decay. Every connecting end cap for that full Toeplitz integral therefore vanishes. The quadratic branch is introduced directly on the final convergent cycle; no divergent quadratic integral is transported through a Gaussian wall.

The all-mode limit is taken at each fixed canonical rank and each fixed \(\delta>0\). The physical coefficients have geometric decay there, so
\[
\sum_m\sqrt{|f_m|/m}<\infty,
\qquad \sum_m|f_m|/m<\infty.
\tag{13}
\]
The elementary full-cycle bound
\[
|T_N(t^+,t^-)|
\le\exp\left[2N\sum_m\sqrt{|f_m|/m}\,|Z_m|\right]
\tag{14}
\]
has a finite Gaussian integral and gives a common majorant for the finite sections. Thus their actual Toeplitz integrals converge without a source truncation. No quadratic absolute Szegő comparison is used to justify (14).

The branch \(S\) is separately absolutely integrable on precisely this cycle. Its Gaussian precision is \(\gamma_m(1-f_m)\), positive in real part by (6) and (8). For fixed \(\delta>0\),
\[
\frac{1}{\operatorname{Re}\{\gamma_1(1-f_1)\}}
\prod_{m\ge2}\frac1{1-\operatorname{Re}f_m}<\infty.
\tag{15}
\]
The tail converges by geometric decay; small resonant denominators remain in its finite value. This also supplies a common integrable majorant for the finite-section quadratic branches. Therefore their difference has a complete all-mode integral too.

Define the entire coherent return on this cycle by
\[
\boxed{
\mathcal C_N(x)=e^{-\Gamma}\mathbb E_\gamma
\{T_N(t^+,t^-)-S(t^+,t^-)\}.
}
\tag{16}
\]
The exact completed identities are
\[
\boxed{
I_N=e^{-\Gamma}\mathbb E_\gamma T_N,
\qquad
G_0=e^{-\Gamma}\mathbb E_\gamma S
=e^{-\Gamma}\prod_{m\ge1}(1-f_m)^{-1},
\qquad
I_N=G_0+\mathcal C_N.
}
\tag{17}
\]
Thus \(\mathcal C_N\) is the same complete coherent return \(I_N-G_0\) appearing in the weak-strength construction, now represented by a convergent cycle at the excluded maximum. It includes the whole first plane, every higher plane, and every finite-rank Toeplitz correction. It is not a selected field annulus or an uncompleted Fredholm tail.

The rank-\(N\) Toeplitz integral is assembled before the Gaussian limit. In particular, (17) retains the full canonical Hardy correction and the original \(\lambda=1\) observable. A sign choice of any square root is a Gaussian coordinate reversal; a vanishing coefficient is handled by the same even Gaussian identity. No new physical-source branch is introduced.

Each fixed inward point has a small holomorphic physical neighborhood on which these majorants remain valid. Consequently (17) is an analytic identity there, including every finite normal derivative. No normal-jet order, including orders growing with rank, is discarded in defining the current. Uniform estimates of individual growing derivatives are not inferred from this observation.

## Exact quadratic branch and its nonzero prefactor

Write \((a;a)_\infty=\prod_{m\ge1}(1-a^m)\). The full physical factorization of \(1-f_m\) gives
\[
\prod_{m\ge1}(1-f_m)^{-1}
=\frac{(p;p)_\infty(q;q)_\infty}
{(x;x)_\infty(u;u)_\infty(v;v)_\infty}.
\]
Since \(\Gamma=-\log(1-x)+G\) in the inward chamber,
\[
\boxed{
G_0(x)=\frac{H(x)}{(x;x)_\infty},\qquad
H(x)=(1-x)e^{-G(x)}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
}
\tag{18}
\]
The function \(H\) is holomorphic and nonzero on a fixed neighborhood of \(x=\zeta\): all its transverse nomes are strict, \(G\) converges geometrically there, and \(\zeta\ne1\). In particular,
\[
\boxed{
H_0:=H(\zeta)
=(1-\zeta)e^{-G(\zeta)}
\frac{(p;p)_\infty^2}{(u;u)_\infty^2}\ne0.
}
\tag{19}
\]
No regular-source constant or SU prefactor has been omitted from \(H_0\).

Grouping the Euler product by its five residue classes gives
\[
(x;x)_\infty
=(e^{-5\delta};e^{-5\delta})_\infty
\prod_{r=1}^4(\zeta^r e^{-r\delta};e^{-5\delta})_\infty.
\tag{20}
\]
Euler–Maclaurin for the four nonsingular factors yields
\[
\log(\zeta^r e^{-r\delta};e^{-5\delta})_\infty
=-\frac{\operatorname{Li}_2(\zeta^r)}{5\delta}
+\left(\frac12-\frac r5\right)\log(1-\zeta^r)
+O(\delta).
\tag{21}
\]
For the real factor, removing its logarithmic endpoint before applying Euler–Maclaurin and Stirling gives
\[
(e^{-5\delta};e^{-5\delta})_\infty
=\sqrt{\frac{2\pi}{5\delta}}
\exp\left[-\frac{\pi^2}{30\delta}\right]
\{1+O(\delta)\}.
\tag{22}
\]
These expansions can also be obtained directly from their absolutely convergent product logarithms; the remainder is uniform on compact inward angular sectors.

The root filter gives \(\sum_{r=1}^5\operatorname{Li}_2(\zeta^r)=\pi^2/30\). Principal arguments obey \(\arg(1-\zeta^r)=\pi r/5-\pi/2\), and hence
\[
\sum_{r=1}^4\left(\frac12-\frac r5\right)
\log(1-\zeta^r)=-\frac{\pi i}{5}.
\]
The real logarithms cancel in pairs. Therefore
\[
\boxed{
(\zeta e^{-\delta};\zeta e^{-\delta})_\infty
=e^{-i\pi/5}\sqrt{\frac{2\pi}{5\delta}}
\exp\left[-\frac{\pi^2}{150\delta}\right]
\{1+O(\delta)\}.
}
\tag{23}
\]
In particular, on the actual fixed normal scale \(\delta=\tau/N^2\),
\[
\boxed{
G_0(\zeta e^{-\tau/N^2})
=\frac{H_0e^{i\pi/5}}{N}
\sqrt{\frac{5\tau}{2\pi}}
\exp\left[\frac{\pi^2N^2}{150\tau}\right]
\{1+O_\tau(N^{-2})\}.
}
\tag{24}
\]
This is an evaluated nonzero amplitude, locally uniform for \(0<\tau<\infty\). The rate \(\pi^2/(150\tau)\) is essential and is not removed by scalar pole clearing or by calling the branch a reference.

## Evaluated cancellation of the entire return

The complete unstable-root theorem supplies, at this same maximizing physical source and every fixed normal parameter,
\[
|I_N(\zeta e^{-\tau/N^2})|
\le\exp\left[\frac74N^2+O_\tau(N\log N)\right].
\tag{25}
\]
It applies through every integer rank, with all modes and normal orders retained. The slightly sharper rational constant in that theorem is unnecessary here.

Put
\[
A_\tau=\frac{\pi^2}{150\tau},\qquad
\Delta_\tau=A_\tau-\frac74.
\]
Whenever \(\Delta_\tau>0\), equations (17), (24), and (25) prove the full relative cancellation
\[
\boxed{
\mathcal C_N(\zeta e^{-\tau/N^2})
=-G_0(\zeta e^{-\tau/N^2})
\left\{1+O_\tau\!\left(e^{-\Delta_\tau N^2/2}\right)\right\}.
}
\tag{26}
\]
The factor \(1/2\) absorbs the established \(O(N\log N)\) allowance. The estimate is uniform on compact positive \(\tau\)-intervals with \(\inf\Delta_\tau>0\). Consequently
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal C_N|
=\lim_{N\to\infty}\frac1{N^2}\log|G_0|
=A_\tau,
\qquad A_\tau>7/4.
}
\tag{27}
\]
Both amplitudes are eventually nonzero and have opposite leading coefficients. Their exact signed sum is the complete original index, with the strictly smaller cap (25).

For one explicit normal point, take \(\tau=1/50\). Then \(A_\tau=\pi^2/3\), and
\[
\boxed{
\mathcal C_N(\zeta e^{-1/(50N^2)})
=-\frac{H_0e^{i\pi/5}}{N\sqrt{20\pi}}
e^{\pi^2N^2/3}
\{1+O(N^{-2})+O(e^{-N^2})\}.
}
\tag{28}
\]
Indeed \(\pi^2/3-7/4>5/4\), so the complete relative error \(I_N/G_0\) is at most \(e^{-N^2}\) for all sufficiently large ranks. This is a signed **whole-current** evaluation at the excluded maximizing phase. It is not inferred from an isolated field profile, a bare Gaussian saddle, or a conditional determinant without its complement.

It also rules out a uniform extension of the weak-strength conclusion \(I_N=G_0\{1+o(1)\}\) to this normal family. Here the complete return is as large as the branch and cancels it. Positive first-plane precision in (6) guarantees convergence of the representation, not smallness of its finite-rank return.

## Slowly growing normal interval

Let \(\tau_N\to\infty\) be subpolynomial in \(N\), and set
\[
x_N(s)=\zeta e^{-s/N^2},\qquad
\tau_N\le s\le2\tau_N.
\tag{29}
\]
The same exact cycle and current remain valid. Equation (23), now with \(\delta=s/N^2\), gives uniformly on this interval
\[
\log|G_0(x_N(s))|
=\frac{\pi^2N^2}{150s}
-\log N+\frac12\log s+O(1)+O(s/N^2).
\tag{30}
\]
Thus
\[
\boxed{
\sup_{s\in[\tau_N,2\tau_N]}
\frac1{N^2}\log(1+|G_0(x_N(s))|)\longrightarrow0.
}
\tag{31}
\]
Only on this stated growing interval does the quadratic reference cost disappear.

The two triangle inequalities in (17) consequently imply the uniform pointwise comparison
\[
\boxed{
\sup_{s\in[\tau_N,2\tau_N]}
\frac{\left|\log(1+|I_N(x_N(s))|)
-\log(1+|\mathcal C_N(x_N(s))|)\right|}{N^2}
\longrightarrow0.
}
\tag{32}
\]
The same is true after taking the maximum over this entire radial interval, both for the rank limsup and for the rank liminf. There is no clipped pressure threshold in (32). Combined with the separate radial-to-normal theorem, this supplies a single complete complex-field return whose radial maximum carries the original full-normal maximum pressure.

Equation (32) does not assign a value to that pressure and is not a principal-part lower bound. The evaluated cancellation (26) concerns fixed sufficiently small \(\tau\); it is not asserted on the growing interval, where its domination hypothesis fails.

## Normal completion and remaining saddle

The standalone branch \(G_0\) contains the infinite Euler product, with scalar-root singularities of unbounded order and accumulation. It must not be assigned an independent residue on the full original normal circle. The completed identity is
\[
D_N I_N=D_NG_0+D_N\mathcal C_N,
\qquad D_N=\prod_{j=2}^N(1-x^j).
\tag{33}
\]
Only its left side is the established finite-rank pole-cleared function on the common normal disk. Thus the entire scalar root sequence and every normal order are retained by the right-side cancellation. No separately continued branch is substituted for the source-aware canonical regular factor, and no Gaussian-before-canonical interchange is used.

The new evaluated result is the amplitude (26)–(28) of the complete signed return at the actual excluded maximum. The new exact carrier on the growing radial interval is (16), (29)–(32). The full saddle of that retained return remains open: its scalar resonant bath has no fixed absolute margin, and the known small root-equivariant gauge graphs do not control the surviving positive-energy density. A successful extension must estimate \(T_N-S\) after the complete source and finite-rank correction have been assembled, rather than estimating only its quadratic branch or rotating a real conditional envelope.
