# Projective reduction of the momentum-dependent KK core

The complete first-order core deformation can be reduced to three low-pole response functions without changing its canonically normalized Stokes coefficient. This gives an explicit small-spatial-momentum expansion beyond the previously computed zero-momentum value:

\[
\boxed{\begin{aligned}
\left.\partial_\Gamma\mathfrak R_0^{\rm tr}(\Gamma,\kappa)\right|_0
={}&\frac{5905\pi^2}{3456}
+D e^{-i\pi/3}\kappa^2+O(\kappa^4),\\
D={}&r_1\left[\frac{39113}{57600}
+\frac{5905}{3456}\psi_1\!\left(\frac23\right)\right]
=17.0626573690293\ldots,
\end{aligned}}
\tag{1}
\]

where $r_1=3\Gamma(1/3)^3/[6^{4/3}\Gamma(2/3)^2]$ and $\psi_1$ is the trigamma function. The phase is fixed by the inherited $j=0$ contour. This is a formal effective-order result, not a finite-coupling core completion or a local-correlator bound.

## Coordinate quotient

Write $\sigma=\kappa^2$ to distinguish this parameter from the boundary time. The undeformed canonical potential and the supplied correction are

\[
Q_0(q;\sigma)=\frac14\left(q+\frac\sigma q+\frac1{q^2}\right),
\]

\[
B(q;\sigma)=-\frac{237}{2q^5}-\frac{12\sigma^2}{q^6}
-\frac{2221\sigma}{4q^7}-\frac{144153}{16q^8}.
\tag{2}
\]

The source is [kk-radial-normal-form.md](kk-radial-normal-form.md). Under an infinitesimal coordinate change with its Liouville field rescaling, the potential variation is

\[
\mathcal L_\sigma v=vQ_0'+2v'Q_0+\frac12v''',
\]

\[
\boxed{\mathcal L_\sigma(q^{-n})
=\frac{1-2n}{4}q^{-n}
-\frac{(1+2n)\sigma}{4}q^{-n-2}
-\frac{(n+1)^3}{2}q^{-n-3}.}
\tag{3}
\]

Triangular elimination for $n=5,4,3,2,1$ gives exactly

\[
\boxed{B=\mathcal L_\sigma v+\frac{A_1(\sigma)}q
+\frac{A_2(\sigma)}{q^2}+\frac{A_3(\sigma)}{q^3},}
\tag{4}
\]

\[
\begin{aligned}
A_1&=\frac{\sigma(40285\sigma^3-80103424)}{471859200},\\
A_2&=-\frac{8057\sigma^3+37792000}{9830400},\\
A_3&=\frac{\sigma^2(40285\sigma^3-78445984)}{157286400},
\end{aligned}
\tag{5}
\]

\[
\begin{aligned}
v={}&\left(\frac{8057\sigma^4}{23592960}-\frac{39113\sigma}{57600}\right)q^{-1}
+\left(-\frac{8057\sigma^3}{7372800}-\frac{5905}{1152}\right)q^{-2}\\
&+\frac{3453\sigma^2}{409600}q^{-3}
+\frac{16683\sigma}{3200}q^{-4}+\frac{5339}{64}q^{-5}.
\end{aligned}
\tag{6}
\]

Since $v=O(q^{-1})$ at infinity, the coordinate displacement changes the leading WKB phase by $O(q^{-1/2})$ and leaves its normalization constant unchanged at both ends. On a fixed contour avoiding zero it is an ordinary infinitesimal change of variable. Thus the first variation of the connection associated with $\mathcal L_\sigma v$ vanishes.

If $J_m(\sigma)$ denotes the canonical connection's response to $q^{-m}$, equation (4) therefore implies the all-$\sigma$ identity

\[
\boxed{\partial_\Gamma\mathfrak R_0^{\rm tr}|_0
=A_1J_1+A_2J_2+A_3J_3.}
\tag{7}
\]

The functions $J_m$ retain the full undeformed solution at that momentum; they are not approximated by their zero-momentum values. For $m=1,2,3$ their fixed-detour variation integrals converge at infinity. Equation (7) reduces the pole order and is not yet an evaluation of all three functions at arbitrary momentum.

## Auxiliary core index

Introduce a core Bessel index $\eta$ by

\[
Q_\eta(q;\sigma)=\frac14\left(q+\frac\sigma q
+\frac{1-9\eta^2}{q^2}\right).
\tag{8}
\]

This index is an auxiliary parameter of the core equation. It is unrelated to the boundary integer $\nu=\Delta-2=1$. At $\sigma=0$, the canonical solutions are $\sqrt{\pi/3}\,e^{\pm i(\pi\eta/2+\pi/4)}\sqrt q\,H_\eta^{(1,2)}(q^{3/2}/3)$, and their inherited connection is $-2\cos(\pi\eta)$.

The generalized Hankel contour moment needed for the $\sigma$ derivative is

\[
I_\eta(s)=\int_{\mathscr C_x}x^{s-1}
\left[e^{i\pi\eta}(H_\eta^{(1)})^2
+2\cos(\pi\eta)H_\eta^{(1)}H_\eta^{(2)}\right]dx.
\tag{9}
\]

Its contour is the same clockwise lower continuation used in [kk-core-first-variation.md](kk-core-first-variation.md). A fixed nonzero detour gives

\[
\boxed{I_\eta(s)
=-i2^{s+2}\pi e^{-i\pi s/2}
\frac{\Gamma(1-s)}{\Gamma(1-s/2)^2
\Gamma(1-s/2-\eta)\Gamma(1-s/2+\eta)},
\qquad \operatorname{Re}s<1.}
\tag{10}
\]

Here is a derivation that retains the order dependence. The equal-argument [Weber–Schafheitlin product integral, DLMF 10.22.57](https://dlmf.nist.gov/10.22.E57) gives

\[
M_{+-}(s)=\int_0^\infty x^{s-1}J_\eta(x)J_{-\eta}(x)\,dx
=\frac{2^{s-1}\Gamma(1-s)\Gamma(s/2)}
{\Gamma(1-s/2)\Gamma(1-s/2-\eta)\Gamma(1-s/2+\eta)}.
\tag{11}
\]

Initially choose $2|\operatorname{Re}\eta|<\operatorname{Re}s<1$. Gamma reflection gives $M_{++}/M_{+-}=\sin(\pi s/2)/\sin(\pi s/2+\pi\eta)$ and the corresponding minus-order ratio. Expressing the Hankel functions through $J_{\pm\eta}$ and combining the two continued rays reduces their multiplier to $-8ie^{-i\pi s/2}\sin(\pi s/2)$. Multiplying (11) proves (10). Analytic continuation in $s$ and $\eta$ follows from the fixed-detour integral. The formula is even and analytic in $\eta$ near zero.

For a monomial $a_mq^{-m}$, the same Wronskian normalization as before gives

\[
\delta\mathfrak R_\eta[a_mq^{-m}]
=-\frac{ia_m\pi}{9}\,3^s I_\eta(s),\qquad
s=\frac{4-2m}{3}.
\tag{12}
\]

Taking $m=1$, $a_1=1/4$ yields

\[
\mathfrak R_\eta(\sigma)
=-2\cos(\pi\eta)+C(\eta)\sigma+O(\sigma^2),
\]

\[
\boxed{C(\eta)=-r_1e^{-i\pi/3}
\frac{\Gamma(2/3)^2}{\Gamma(2/3-\eta)\Gamma(2/3+\eta)}.}
\tag{13}
\]

Consequently $C(\eta)=C(0)[1-\psi_1(2/3)\eta^2+O(\eta^4)]$. If $b$ denotes the inverse-square coefficient, $b=(1-9\eta^2)/4$, then

\[
J_1(0)=4C(0),\qquad
J_2(0)=-\frac{4\pi^2}{9},\qquad
J_2'(0)=\frac49\psi_1(2/3)C(0).
\tag{14}
\]

In (5), $A_1=-39113\sigma/230400+O(\sigma^4)$, $A_2=-5905/1536+O(\sigma^3)$ and $A_3=O(\sigma^2)$. Substitution in (7) and (14) proves (1). No second-order momentum solution or singular-origin cutoff is needed for this coefficient.

## Regular parameter alternative

The remaining cubic pole may also be eliminated if the constant term in the potential and its canonical WKB phase are allowed to vary. Since

\[
\mathcal L_\sigma(1)=\frac14-\frac\sigma{4q^2}-\frac1{2q^3},
\]

equation (4) becomes

\[
\boxed{B=\mathcal L_\sigma(v-2A_3)
+c_0+\frac{c_1}q+\frac{c_2}{q^2},\quad
c_0=\frac{A_3}{2},\quad c_1=A_1,\quad
c_2=A_2-\frac\sigma2A_3.}
\tag{15}
\]

The constant coordinate translation produces a $q^{1/2}$ WKB phase, but no additive phase constant. It is canceled by the canonical phase of the new constant potential: for $Q=q/4+c+O(q^{-1})$, that phase is $q^{3/2}/3+2c\sqrt q+o(1)$. Thus (15) is a valid connection variation provided the normalization is varied with the potential. Freezing the original phase while adding $c_0$ would not implement this identity.

Let $\mathfrak R(c,\sigma,\eta)$ be the canonical connection of $q/4+c+\sigma/(4q)+(1-9\eta^2)/(4q^2)$. Then (15) gives

\[
\boxed{\partial_\Gamma\mathfrak R_0^{\rm tr}|_0
=c_0\partial_c\mathfrak R+4c_1\partial_\sigma\mathfrak R
-\frac{4c_2}{9}\partial_{\eta^2}\mathfrak R
\quad\text{at }(c,\eta)=(0,0).}
\tag{16}
\]

All these derivatives refer to the infinity-normalized connection on the fixed contour. In a radial spectral-determinant realization, a single Friedrichs family can vary linearly in $\eta$ because its origin boundary condition changes. Such a determinant must not be differentiated naively in $\eta^2$ in place of the even connection in (16); the appropriate paired or normalized relation is required.

## Reproduction and limit

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-core-projective-reduction.py`. It checks the exact quotient, regular-parameter alternative, two-ray trigonometric factor and new small-momentum coefficient. The previously computed kernel and zero-momentum contour are not independently re-audited.

The reduction offers regular parameter derivatives for subsequent large-momentum estimates. It does not by itself justify integrating the core approximation over real spatial momentum, which may require choosing the correct complex-frequency sector and a uniform exterior matching estimate. It also supplies no bound on higher effective-action orders at $\Gamma=O(1)$ or on the exact finite-rank correlator.
