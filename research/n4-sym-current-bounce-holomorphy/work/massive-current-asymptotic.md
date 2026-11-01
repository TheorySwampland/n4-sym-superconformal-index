# Nonzero Gevrey remainder in the massive current exchange

The specified scalar–Maxwell exchange has a genuinely nonzero Gevrey-2 expansion at its first physical Matsubara frequency. This strengthens the upper bound in [the massive-current remainder calculation](massive-current-remainder.md): the current contraction does not cancel the leading large-order contribution in this model. If \(m=ML/4\) and \(N=\pi m+O(1)\), its exact truncation error is

\[
\boxed{
R_{N,1}(m)=(-1)^N4\pi c_1m^{1/2}e^{-2\pi m}[1+o(1)],
\qquad c_1=0.118513900580079012\ldots>0.
}
\tag{1}
\]

The constant is fixed by an exact hypergeometric connection coefficient, with a separate sign argument proving that it is strictly positive. Neither the asymptotic nor its nonvanishing relies on a numerical fit or on positivity of the mixed spectral measure at low spectral parameter.

This is the same scalar–Maxwell model as before: a static source \(f=x^2\), one massive scalar resolvent, and the cubic current insertion \(\phi F^2\). It does not establish that the source and this contribution survive the complete IIB thermal background, mixing, or higher-point completion.

## Exact current solution

Keep \(u=\sqrt x\in(0,1)\), and let \(n\) be a positive integer. The current solution obeys

\[
-[(1-u^2)A_n']'+\frac{n^2}{u(1-u^2)}A_n=0,
\qquad A_n(0)=1,
\qquad A_n\propto(1-u)^{n/2}\quad(u\to1).
\tag{2}
\]

Define

\[
\alpha_n=\frac{(1+i)n}{2},\qquad
\beta_n=\overline{\alpha_n},\qquad
\zeta=\frac{1-u}{1+u},\qquad
\mathcal N_n=\frac{|\Gamma(1+\alpha_n)|^2}{\Gamma(1+n)}.
\]

The exact solution, obtained also by continuing the classical connection formula in [the monodromy calculation](current-monodromy-variation.md), is

\[
A_n(u)=\mathcal N_n\zeta^{n/2}
{}_2F_1(\alpha_n,\beta_n;1+n;\zeta).
\tag{3}
\]

The [Gauss value at unity](https://dlmf.nist.gov/15.4#E20) fixes the boundary normalization. For \(u>1\), continuation below or above the horizon gives \(\arg\zeta=+\pi\) or \(-\pi\), respectively. Put

\[
F_{0,n}={}_2F_1(\alpha_n,\beta_n;1+n;-1),
\qquad
F_{1,n}={}_2F_1(\alpha_n+1,\beta_n+1;2+n;-1).
\]

The [hypergeometric derivative identity](https://dlmf.nist.gov/15.5#E1) gives

\[
A_n(u)=e^{\pm i\pi n/2}
\left(a_n+\frac{b_n}{u}+O(u^{-3})\right),
\]

\[
a_n=\mathcal N_nF_{0,n},\qquad
b_n=\mathcal N_n
\left[-nF_{0,n}+\frac{n^2}{n+1}F_{1,n}\right].
\tag{4}
\]

There is no \(u^{-2}\) term. Indeed, in \(y=1/u\) the equation is ordinary at zero:

\[
(1-y^2)B_{yy}-2yB_y-\frac{n^2y}{1-y^2}B=0,
\qquad
B=a_n+b_ny+\frac{2b_n+n^2a_n}{6}y^3+O(y^4).
\tag{5}
\]

Here \(B\) denotes the phase-removed solution.

## Strict nonvanishing

For real \(u>1\), the phase-removed solution satisfies

\[
[(u^2-1)B_n']'=\frac{n^2}{u(u^2-1)}B_n.
\tag{6}
\]

Its regular horizon branch has \(B_n>0\) and \(B_n'>0\) just beyond the horizon. Equation (6) preserves both inequalities: while \(B_n>0\), the quantity \((u^2-1)B_n'\) increases from zero. Thus neither the function nor its derivative can first change sign. Regularity of the hypergeometric function at \(\zeta=-1\) gives the finite limit in (4). Integrating (6) then yields

\[
\boxed{
-b_n=n^2\int_1^\infty
\frac{B_n(v)}{v(v^2-1)}\,dv>0.
}
\tag{7}
\]

The integral converges at the horizon as \((v-1)^{n/2-1}\), and at infinity as \(v^{-3}\). Thus \(b_n\) is strictly negative for every real \(n>0\), independently of its hypergeometric evaluation.

The quadratic current source is

\[
g_n(u)=\frac{n^2u^2}{1-u^2}A_n^2
+u^3(1-u^2)(A_n')^2.
\tag{8}
\]

Substituting (4)–(5) gives, for integer \(n\),

\[
g_n(u)=(-1)^n[-b_n^2u-n^2a_n^2+O(u^{-1})].
\tag{9}
\]

Both horizon detours therefore give the same continued \(g_n\). With the Mehler–Fock coordinate \(z=2/u^2-1\), define

\[
c_n=(-1)^{n+1}b_n^2.
\]

Its first-sheet singularity is

\[
\boxed{
g_n(z)=c_n\sqrt2\,(z+1)^{-1/2}+g_{0,n}
+O((z+1)^{1/2}).
}
\tag{10}
\]

For the first Matsubara mode,

\[
a_1=0.51266491399154940998\ldots,
\qquad b_1=-0.34425847931471348447\ldots,
\qquad c_1=b_1^2>0.
\tag{11}
\]

The numbers merely evaluate (4). Equation (7) supplies the exact nonvanishing proof.

## Mehler–Fock asymptotic

Write

\[
\widehat g_n(s)=\int_1^\infty
g_n(z)P_{-1/2+is}(z)\,dz.
\]

The required transform asymptotic follows from an Abel transform and an ordinary Fourier contour. Define

\[
\mathcal A_n(w)=\int_0^\infty
g_n(w+r)\,\frac{dr}{\sqrt r},
\qquad a_n^{\rm Abel}(t)=\mathcal A_n(\cosh t).
\tag{12}
\]

The analytically continued [Mehler–Dirichlet representation](https://dlmf.nist.gov/14.12#E1) is

\[
P_{-1/2+is}(\cosh r)
=\frac{\sqrt2}{\pi}\int_0^r
\frac{\cos(st)}{\sqrt{\cosh r-\cosh t}}\,dt.
\]

Fubini, followed by evenness in \(t\), gives the normalization

\[
\widehat g_n(s)
=\frac1{\sqrt2\pi}\int_{\mathbb R}
e^{ist}a_n^{\rm Abel}(t)\,dt.
\tag{13}
\]

The convergence and contour conditions can be verified for this actual current source. Use the principal \(y=\sqrt{(z+1)/2}=1/u\). The half-plane \(\operatorname{Re}u>0\) excludes the other horizon \(u=-1\). At \(u=1\), the regular solution has the form \((1-u)^{n/2}\) times an analytic function. Both terms in (8) are analytic there for integer \(n\geq1\). At \(y=0\), (5) gives a convergent Laurent expansion with only the simple pole in (10). At large \(z\), the boundary expansion of (2) gives

\[
g_n(z)=\frac{2n^2}{z+1}
+O(z^{-3/2}\log^2z),
\tag{14}
\]

with differentiated sector bounds on the first sheet. These properties make \(\mathcal A_n\) holomorphic on the cut plane and \(a_n^{\rm Abel}\) holomorphic for \(|\operatorname{Im}t|<\pi\).

Locally, (10) implies

\[
\mathcal A_n(w)
=-c_n\sqrt2\log(w+1)+H_n(w+1)
+(w+1)\log(w+1)K_n(w+1),
\tag{15}
\]

where \(H_n,K_n\) are analytic near zero. Since \(\cosh(i\pi+v)+1=-v^2/2+O(v^4)\), the boundary approached from inside the strip has

\[
a_n^{\rm Abel}(v+i\pi-i0)
=-2c_n\sqrt2\log(v-i0)+\text{analytic}
+O(v^2\log(v-i0)).
\tag{16}
\]

The global boundary estimate is also explicit. Put \(G_n(y)=g_n(2y^2-1)\), \(S=|\sinh(v/2)|\), and \(\varepsilon=\operatorname{sgn}v\). Changing variables in (12) gives

\[
\begin{aligned}
a_n^{\rm Abel}(v+i\pi-i0)=2\sqrt2\bigg[
&\int_0^S\frac{qG_n(i\varepsilon q)}{\sqrt{S^2-q^2}}\,dq\\
+&\int_0^\infty\frac{qG_n(q)}{\sqrt{q^2+S^2}}\,dq
\bigg].
\end{aligned}
\tag{17}
\]

The functions \(qG_n(q)\), \(qG_n(i\varepsilon q)\), and each fixed Euler derivative are \(O(\min(1,q^{-1}))\). Substitution \(q=St\) in both integrals proves decay \(O((1+|v|)e^{-|v|/2})\) for the boundary function and its fixed derivatives away from zero. Together with (16), this shows that after subtracting a smooth cutoff times the displayed logarithm, the remainder has its second derivative in \(L^1\).

The Fourier contour in (13) can consequently be moved to \(\operatorname{Im}t=\pi\), taking its integrable logarithmic boundary value. For \(s>0\), the distributional identity

\[
\int_{\mathbb R}e^{isv}\log(v-i0)\,dv=-\frac{2\pi}{s}
\]

follows by differentiating the logarithm and closing the resulting simple-pole contour in the upper half-plane. The cutoff and the twice-integrable derivative remainder contribute \(O(s^{-2})\). Therefore

\[
\boxed{
\widehat g_n(s)=\frac{4c_n}{s}e^{-\pi s}
+O(s^{-2}e^{-\pi s}),\qquad s\to+\infty.
}
\tag{18}
\]

This constant also agrees with the analytically continued monomial transform at exponent \(1/2\), but that borderline monomial is not being inserted as a square-integrable global source. The Abel argument controls the complete current source, including its decay at infinity.

## Large-order coefficient and remainder

For \(f=x^2\), the exact transform in [the massive resolvent note](massive-resolvent-scale.md) is

\[
\widehat f(s)=\frac{2\pi(s^2+1/4)}{\cosh\pi s}.
\]

The mixed exchange and its derivative coefficient are

\[
\mathcal E_n(m)=\int_0^\infty
\frac{w_n(s)}{m^2+t(s)}\,ds,
\qquad
\beta_{N,n}=\langle g_n,P^Nf\rangle
=\int_0^\infty t(s)^Nw_n(s)\,ds,
\]

\[
t(s)=s^2+\frac14,
\qquad
w_n(s)=\frac12s\tanh(\pi s)\widehat g_n(s)\widehat f(s).
\tag{19}
\]

The factor \(1/2\) comes from the physical radial measure \(dx/x^2=dz/2\). Equations (18)–(19) imply

\[
w_n(s)=8\pi c_n s^2e^{-2\pi s}[1+O(s^{-1})],
\]

\[
\boxed{
\beta_{N,n}\sim
\frac{8\pi c_n\Gamma(2N+3)}{(2\pi)^{2N+3}}.
}
\tag{20}
\]

The saddle is \(s\sim N/\pi\). Thus \(n=1\) gives an eventually positive mixed weight and eventually positive coefficients with genuine Gevrey order two. Positivity of \(g_1\) on the physical interval alone would not have implied this spectral statement.

The exact finite resolvent identity gives

\[
\mathcal E_1(m)
=\sum_{k=0}^{N-1}\frac{(-1)^k\beta_{k,1}}{m^{2k+2}}
+R_{N,1}(m),
\]

\[
R_{N,1}(m)=\frac{(-1)^N}{m^{2N}}
\int_0^\infty\frac{t(s)^Nw_1(s)}{m^2+t(s)}\,ds.
\tag{21}
\]

For \(N=\pi m+O(1)\), the fixed compact interval on which \(w_1\) might have either sign is negligible compared with the saddle near \(s=m\). On the positive tail the same Laplace concentration as in the diagonal model gives

\[
\frac{R_{N,1}(m)}{(-1)^N\beta_{N,1}m^{-2N-2}}
\longrightarrow\frac12.
\]

Applying Stirling's formula to (20) proves (1). In particular, a possible signed low-frequency contribution cannot cancel this error. The statement concerns the exact resolvent remainder at the asymptotically optimal orders; it does not require a global fixed sign at all masses and truncation orders.

## Borel consequence and scope

As a series in \(m^{-1}\), the mixed expansion has the exact positive-axis Borel representation

\[
\mathcal E_1(m)=\int_0^\infty e^{-mv}\mathcal B_1(v)\,dv,
\qquad
\mathcal B_1(v)=\int_0^\infty
\frac{\sin(\sqrt{t(s)}v)}{\sqrt{t(s)}}w_1(s)\,ds.
\tag{22}
\]

Absolute integrability of the signed weight justifies this formula. The Borel function is holomorphic for \(|\operatorname{Im}v|<2\pi\), bounded on the positive real axis, and has a genuine boundary singularity:

\[
\boxed{
\lim_{a\uparrow2\pi}(2\pi-a)^2\mathcal B_1(ia)
=4\pi i c_1\neq0.
}
\tag{23}
\]

Thus the \(e^{-2\pi m}\) scale is not an arbitrary ambiguity added to the model. It is the optimal error of its uniquely specified positive-axis reconstruction. At a first string mass of order \(ML\sim2\lambda^{1/4}\), this model scale becomes \(e^{-\pi\lambda^{1/4}}\), up to the stated mass asymptotics and fixed geometric normalization.

The current insertion changes the prefactor from the diagonal model's \(m^{7/2}\) to \(m^{1/2}\), while preserving the exponential scale and Gevrey order. This closes a specific cancellation gap for the prescribed scalar–Maxwell exchange. The identification of its complete thermal source, coupling, and mixing with an invariant nonzero IIB contribution remains unproved, as does any consequence for the exact finite-coupling bounce neighborhood.
