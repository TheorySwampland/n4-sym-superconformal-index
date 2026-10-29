# Complete heat-tail test for the lower Green endpoint

Date: 2026-10-28. Sixteenth exploration, baseline \(\texttt{5427491}\). Status: the proposed source-independent heat-contraction mechanism fails quantitatively. The entire remaining heat-time functional after time \(1/N\) has norm \(1-O(e^{-cN^2})\), even on balanced gauge polynomials within the actual target degree budget. It therefore supplies no quadratic gain over the inherited coefficient bound. This does not lower-bound the actual signed Green current or exclude a source-specific signed estimate. The requested \(7/10\) upper bound is not obtained, and this mechanism is not extended further. New derivations await independent review.

The unit entry, sixteenth coordination, report completion requirement, and [actual Green current](../work/neutral-gram-pressure.md) were read. The new path was checked absent before writing. The Markdown style skill is used. No numerical scan, old-proof review, report edit, commit, or delegation was performed.

## Named estimate under test

The actual coefficient function and endpoint are
\[
F_{N,a}(U)=[X^a]\exp S_N(X,U),\qquad
S_N=\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1),
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)},
\qquad
J_{N,K}(a)=\int w_{K_N}(Q_N)
\Gamma_N(Q_N,\mathscr C_N^\dagger F_{N,a})\,dU,
\tag{1}
\]
where
\[
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,\quad
a_m=\Lambda\mathfrak q^m,\quad
w_k(q)=e^{-q}q^k/k!,
\]
\[
K_N=\lfloor\kappa_B^\star N^2\rfloor,\qquad
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560(1+2B)^2}.
\tag{2}
\]
The full original SU subtraction and all four independent physical charges remain in \(F_{N,a}\). The positive Casimir is \(\mathscr C_N=-\mathscr L_N\), and \(\Gamma_N\) is its bilinear carré du champ.

The named target was
\[
\limsup_N N^{-2}\log(1+\|J_{N,K}\|_{\gamma,\alpha_\star})
\le7/10,\qquad
\alpha_\star=(1,544/3375,544/3375,0),\quad\gamma\ge4096.
\tag{3}
\]
This would improve the complete inherited \(733/1000\) ceiling. The stronger target is the fixed gravitational value. Neither estimate follows below.

The mechanism tested whether completing the heat bridge could yield an exponentially small operator factor multiplying a physical-coefficient-first bound. The test retains the whole time tail, rather than estimating one heat time or repeating the earlier singlet-projection argument.

## Exact complete heat-time tail

Define the actual infinite lower Poisson tail
\[
\Psi_N(U)=\sum_{j>K_N}w_j(Q_N(U)),
\qquad \bar\Psi_N=\int\Psi_N\,dU.
\tag{4}
\]
It includes the upper neutral tail; it is not identified with the finite band without its known upper-end correction. It satisfies
\(\Psi_N'(Q)=w_{K_N}(Q)\), \(0\le\Psi_N\le1\).

For \(P_t=e^{-t\mathscr C_N}\), the complete lower endpoint has
\[
J_{N,K}(a)
=\int_0^\infty\int
\Gamma_N(\Psi_N,P_tF_{N,a})\,dU\,dt.
\tag{5}
\]
At fixed rank, the physical coefficient is a finite character polynomial, so integration and the spectral time integral are legitimate. For every \(t_*\ge0\),
\[
\boxed{
\mathcal J_{N,K}^{\ge t_*}[F]
:=\int_{t_*}^\infty\int
\Gamma_N(\Psi_N,P_tF)\,dU\,dt
=\int (P_{t_*}\Psi_N-\bar\Psi_N)F\,dU.}
\tag{6}
\]
This follows by Haar self-adjointness and integration of
\(-\partial_t\langle\Psi_N,P_tF\rangle\). It includes every later heat time and the constant-mode subtraction. No late interval is dropped.

The mean is exponentially small. For
\[
s=1+\frac1{2a_1},
\]
the complete positive Schur bound gives
\[
\bar\Psi_N
\le s^{-K_N-1}\int e^{(s-1)Q_N}\,dU
\le C_{\mathfrak q}s^{-K_N-1},
\]
\[
C_{\mathfrak q}
=\prod_{m\ge1}\left(1-\frac{\mathfrak q^{m-1}}2\right)^{-1}<\infty.
\tag{7}
\]
Thus \(\bar\Psi_N\le C e^{-d_gN^2}\) for a fixed \(d_g>0\). This uses every mode and the full Poisson tail.

## Quantitative persistence at time \(1/N\)

Let \(U_t\) be SU Brownian motion with generator \(\mathscr L_N\). Fix an initial matrix \(U_0\), choose \(\phi=\arg\operatorname{Tr}U_0\), and put
\[
r_\phi(U)=\frac1N\operatorname{Re}(e^{-i\phi}\operatorname{Tr}U).
\]
The fundamental Casimir and the projected radial gradient give
\[
\mathscr L_Nr_\phi=-\lambda_Nr_\phi,\qquad
\lambda_N=N-\frac1N,\qquad
\Gamma_N(r_\phi,r_\phi)\le\frac1N.
\tag{8}
\]
Here the full SU center-direction correction is retained; \(r_\phi\) itself need not be rotation invariant.

The exponentially weighted martingale representation of \(r_\phi(U_t)\) has variance proxy at most
\[
\frac{1-e^{-2\lambda_Nt}}{N\lambda_N}.
\]
The exponential martingale inequality consequently gives
\[
\Pr\{r_\phi(U_t)-e^{-\lambda_Nt}r_\phi(U_0)\le-\varepsilon\}
\le
\exp\left[-\frac{N\lambda_N\varepsilon^2}
{2(1-e^{-2\lambda_Nt})}\right].
\tag{9}
\]

Take \(t_*=1/N\) and the complete invariant gauge set
\[
\mathcal A_N=\{|\operatorname{Tr}U|/N\ge1/2\}.
\]
For every \(U_0\in\mathcal A_N\), the mean in (9) is at least
\(1/(2e)>1/6\). Since \(\lambda_N\ge3N/4\),
\[
\boxed{
\Pr_{U_0}\{|\operatorname{Tr}U_{1/N}|/N<1/8\}
\le e^{-N^2/1536}.}
\tag{10}
\]
This is uniform over the entire set \(\mathcal A_N\), not a selected initial spectrum.

The established cutoff obeys
\(\kappa_B^\star/a_1<3/10240\). Hence
\[
|\operatorname{Tr}U|/N\ge1/8
\quad\Longrightarrow\quad
Q_N(U)\ge a_1N^2/64>2\kappa_B^\star N^2.
\]
The elementary lower Poisson bound therefore gives
\[
1-\Psi_N(U)
\le e^{-\kappa_B^\star(1-\log2)N^2}
\]
on this whole trace region. Combining it with (7) and (10),
\[
\boxed{
P_{1/N}\Psi_N(U)-\bar\Psi_N
\ge1-Ce^{-dN^2}
\qquad(U\in\mathcal A_N),}
\tag{11}
\]
for some fixed \(d>0\). Globally the same kernel lies in
\([-\bar\Psi_N,1-\bar\Psi_N]\).

Thus the complete remaining heat-time tail after \(1/N\) is not a small kernel. It is almost one on a nonempty macroscopic gauge region. The set includes open neighborhoods of determinant-one spectra approximating strictly positive densities with first moment greater than \(1/2\).

## Failure within the target's finite gauge-degree envelope

The preceding observation is not restricted to arbitrary sharply supported test functions. Let
\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),\qquad
D_N=a_{N,1}+a_{N,2}+a_{N,3},
\]
and normalize the balanced polynomial
\[
T_N(U)=
\frac{|p_1(U)|^{2D_N}}
{\int|p_1|^{2D_N}dU}.
\tag{12}
\]
It has \(L^1\) norm one and exactly the gauge cycle degree permitted at this physical charge. It is proportional to the all-first-cycle three-scalar term before the full signed physical sum is formed. It is not substituted for that full sum.

Use the strictly positive analytic density
\[
d\rho(\theta)=
\left(1+\frac65\cos\theta+\frac12\cos2\theta\right)
\frac{d\theta}{2\pi}.
\tag{13}
\]
Its numerator is \(x^2+(6/5)x+1/2\), \(x=\cos\theta\), whose minimum is \(7/50>0\). Its only nonzero moments are
\[
\rho_1=3/5,\qquad \rho_2=1/4,
\]
and its full logarithmic Haar cost is
\[
I(\rho)=\frac9{25}+\frac1{32}=\frac{313}{800}.
\tag{14}
\]

Quantile boxes for (13), taken through every rank, give
\[
\int|p_1|^{2D_N}dU
\ge
N^{2D_N}
\exp\left[N^2\left\{
2(1+2B)\log(3/5)-313/800+o(1)
\right\}\right].
\]
On \(\mathcal A_N^c\), the numerator of (12) is at most
\(N^{2D_N}2^{-2D_N}\). Therefore
\[
\boxed{
\int_{\mathcal A_N^c}T_N\,dU
\le
\exp[-N^2(\delta_B+o(1))],\qquad
\delta_B=2(1+2B)\log(6/5)-313/800>0.}
\tag{15}
\]
Both targets satisfy this strict inequality. Since
\(\log(6/5)>2/11\), the smaller target already gives
\[
\delta_B>
\frac{90567}{11712800}>0,
\]
and the larger target has a still larger gap. All these choices precede the rank limit.

Equations (11) and (15) now prove
\[
\boxed{
\mathcal J_{N,K}^{\ge1/N}[T_N]
\ge1-Ce^{-d'N^2}}
\tag{16}
\]
for some fixed \(d'>0\), while
\[
|\mathcal J_{N,K}^{\ge1/N}[F]|\le\|F\|_{L^1}.
\]
Consequently its norm on the balanced finite-character space allowed by the target degree obeys
\[
\boxed{
1-Ce^{-d'N^2}
\le
\|\mathcal J_{N,K}^{\ge1/N}\|_{L^1\to\mathbb C}
\le1.}
\tag{17}
\]
In particular, its quadratic logarithmic norm is zero, not a negative gain.

The complete short-time kernel is \(\Psi_N-P_{1/N}\Psi_N\). On the same test family its contribution is exponentially small, since both terms are almost one on \(\mathcal A_N\). The unsuppressed contribution is the **whole retained time tail** in (6), not an omitted time endpoint.

## Consequence for the proposed estimate

The source-independent heat-contraction strategy cannot turn an existing \(733/1000\) physical-coefficient-first estimate into \(7/10\). Any such improvement would require an additional negative \(N^2\)-scale operator factor; (17) rules it out even within the actual balanced gauge-degree budget and symmetries.

This is not a lower bound for \(J_{N,K}(a_N)\). The true \(F_{N,a_N}\) contains the entire signed physical source, SU subtraction, determinant-column effects, and cross-cycle cancellations. The positive test (12) only proves failure of the proposed uniform heat mechanism. It does not show that the actual source realizes the test's value, and no four-charge entropy conclusion follows.

A viable continuation would have to estimate
\[
\int(P_{1/N}\Psi_N-\bar\Psi_N)F_{N,a}\,dU
\]
using the complete signed correlation, or prove cancellation between its physical-source components before taking a norm. The same unknown correlation is still present; an additional heat cutoff or ordinary heat contraction does not estimate it.

The named bound (3) is therefore not obtained. This branch stops the tested mechanism rather than extending the heat reformulation. Every heat time in the claimed tail, every gauge configuration, every physical mode, the original SU factor, and the actual four-charge coefficient space remain accounted for in its stated scope.

Artifact verification passed for UTF-8, control bytes, paired TeX math delimiters, local links, and Markdown list style. This check is not an independent mathematical review.
