# Physical endpoint period and conditional displacement law

Date: 2026-10-23. Batch 27. The complete physical one-cut force equation implies an exact endpoint-period identity. Its full affine source contributes only $o((\alpha-1)^2)$ when the measure approaches the triangle with bounded variation. The remaining two-mode force retains its certified projection under an explicit Hölder trace hypothesis. Together these facts determine the leading endpoint displacement for any stationary family satisfying those conditions:

$$
\boxed{\quad
(\alpha-1)^2
=-\frac{2\mathcal M_\delta}{\pi^2}(1-\tau)+o(1-\tau).
\quad}
\tag{1}
$$

Here $\tau$ multiplies every physical source mode above two, $\alpha=b/b_\triangle$, and the original regulator $\delta=\delta_N=\beta/N^2$ is retained uniformly. The coefficient is therefore no longer matched solely by analogy with a bare Chern–Simons curve. It follows from the actual force equation, conditional on the stated existence, sheet, and density regularity assumptions.

Those assumptions have not been proved for the physical stationary family arbitrarily close to $\tau=1$. This note neither constructs that family nor supplies a finite-rank critical point, a contributing cycle, or signed coefficient asymptotics. The new deductions await independent review.

The [critical-period trace theorem](finite-beta-critical-period-trace-27.md) supplies the bounded endpoint functional on actual averaged force traces. The [folded response](finite-beta-folded-boundary-response-26.md) supplies $\mathcal M_\delta$ and its nonzero enclosure. The [exact affine pair form](finite-beta-affine-pair-normal-form.md) retains every physical modular mode. The [script](finite-beta-physical-endpoint-period-27.py) and [data](finite-beta-physical-endpoint-period-27.json) test the new endpoint identity on four previously resolved endpoints, without solving a new stationary equation.

## Exact physical force family

Use the additive elliptic-period coordinate $z=p^s$, with

$$
p=e^{-\beta-i\pi/5},\qquad \beta=\pi/\sqrt{15},\qquad
\delta_N=\beta/N^2,\qquad b_\triangle=\pi/5-i\beta.
$$

The sign of $s$ relative to the radian eigenangle is immaterial for an even measure. Write the exact affine pair factor as

$$
W_\delta(p^s)
=\text{constant}\cdot
e^{i\pi s^2+s h_\delta(e^{2\pi is})+v_\delta(e^{2\pi is})}
(2\sin\pi s)^2.
\tag{2}
$$

Set

$$
\begin{aligned}
h_\delta(e^{2\pi is})
&=\sum_{m\ge1}C_m(e^{2\pi ims}-e^{-2\pi ims}),\\
v_\delta(e^{2\pi is})
&=\sum_{m\ge1}V_m(e^{2\pi ims}+e^{-2\pi ims}),\\
S_\delta(s)&=h_\delta(e^{2\pi is})
+s\,\partial_s h_\delta(e^{2\pi is})
+\partial_s v_\delta(e^{2\pi is}).
\end{aligned}
\tag{3}
$$

The coefficients are exactly those of the affine pair note, including its differentiated-mode contribution to $V_m$. On a fixed smaller strip they and all required derivatives converge normally, uniformly for $0\le\delta\le\beta/4$.

The full force is consequently

$$
F_\delta(s)=2\pi\cot(\pi s)+2\pi i s+S_\delta(s).
\tag{4}
$$

Let $F_{12,\delta}$ be the full pair force with only the first two regular source modes retained, as in equation (16) of the folded-response note. The actual source interpolation is

$$
F_{\tau,\delta}
=\tau F_\delta+(1-\tau)F_{12,\delta}.
\tag{5}
$$

The scalar kernel remains complete in both terms, so (5) retains its diagonal residue two at every coupling. All modes $m\ge3$ occur at the same actual coupling $\tau$; none is replaced by a modulus.

Consider an even normalized measure $\mu$ on the straight logarithmic cut

$$
s=\alpha x,\quad -1\le x\le1,\qquad
u=2\pi is=ax,\quad a=2\pi i\alpha.
\tag{6}
$$

Take $\operatorname{Im}\alpha>0$, so the cut avoids the internal vector divisors and approaches their positive-contact boundary. Define its force traces

$$
\begin{aligned}
\mathcal C_\mu(u)
&=\operatorname{PV}\int\coth\frac{u-v}{2}\,d\mu(v),\\
\Phi_{\delta,\mu}(s)
&=\int S_\delta(s-t)\,d\mu(t),\\
B_{\delta,\mu}(s)
&=\operatorname{PV}\int F_{12,\delta}(s-t)\,d\mu(t).
\end{aligned}
\tag{7}
$$

The same symbol $\mu$ denotes the corresponding pushforward in each coordinate. Evenness gives zero first additive moment. Thus the stationary equation is exactly

$$
0=\tau\left[
2\pi i\mathcal C_\mu(u)+u+
\Phi_{\delta,\mu}\!\left(\frac u{2\pi i}\right)
\right]
+(1-\tau)B_{\delta,\mu}\!\left(\frac u{2\pi i}\right).
\tag{8}
$$

Only the diagonal principal value is used at a nonreal endpoint; the internal contact prescription is fixed by the approach in (6).

## Endpoint functional and mass identity

Let $\Pi_a$ be the endpoint functional with the logarithmic lift approaching $a=2\pi i$ through the left half-plane, as defined in the companion trace theorem. For odd force traces it has the exact form

$$
\Pi_a[f]=-2\alpha\int_0^1f(ax)\chi_\alpha(x)\,dx,
$$
$$
\chi_\alpha(x)=
\frac{\sin(\pi\alpha x)}
{\sqrt{\sin^2(\pi\alpha x)-\sin^2(\pi\alpha)}}.
\tag{9}
$$

The square-root branch is fixed there and tends to one on every compact subinterval of $0<x<1$ as $\alpha\to1$ on the positive-contact sheet. A self-interaction force is inserted through its principal-value average trace in (9). The contour integral of one analytic bank of such a force is not substituted for that trace.

For a normalized even density vanishing at the two endpoints and Hölder continuous in the cut parameter, the hyperbolic force has the exact mass identity

$$
\boxed{\quad \Pi_a[\mathcal C_\mu]=1.\quad}
\tag{10}
$$

To prove it, put $Z=e^u$, $Y=e^v$. The multiplicative cut is a simple arc because $\operatorname{Re}a\ne0$. Its normalized arcsine functional is the cut-bank form of

$$
\frac1{2\pi i}\oint
\frac{f(Z)}{\sqrt{(Z-e^{-a})(Z-e^a)}}\,dZ.
$$

Its mass is one, and the averaged Cauchy transform on its own arc is zero. Therefore, for $Y$ on the interior of that arc,

$$
\operatorname{PV}\int
\frac{Z+Y}{Z-Y}\,d\omega_a(Z)
=2\operatorname{PV}\int
\frac Z{Z-Y}\,d\omega_a(Z)-1=1.
\tag{11}
$$

Integrate (11) against $\mu$. The result is (10), since $(Z+Y)/(Z-Y)=\coth((u-v)/2)$. The principal-value interchange can be justified after cutting off the endpoints and symmetrizing the diagonal double integral. The endpoint density vanishes with a positive Hölder exponent, while the arcsine weight is inverse square root; the resulting endpoint terms are integrable and tend to zero. No common analytic extension of $B_{\delta,\mu}$ is needed for this argument.

Write

$$
T_0=-2\pi i,\qquad \eta=a-2\pi i.
$$

The same branch has

$$
\Pi_a[u]=T_0+2\log\cosh(\eta/2).
\tag{12}
$$

Applying (9) to the actual stationary equation (8), using (10) and dividing by $\tau>0$, proves the physical endpoint condition

$$
\boxed{
2\log\cosh(\eta/2)
+\Pi_a\!\left[\Phi_{\delta,\mu}\!\left(\frac u{2\pi i}\right)\right]
+\frac{1-\tau}{\tau}
\Pi_a\!\left[B_{\delta,\mu}\!\left(\frac u{2\pi i}\right)\right]
=0.
}
\tag{13}
$$

This identity is exact for the actual single-cut stationary family. It is not a matching of the projection of one model to another. In particular, the two-mode term in (13) retains its self-interaction trace rather than being treated as a fixed external potential.

## Integer period and affine response

The full affine term in (13) can be evaluated mode by mode without a small-coupling expansion. Put $z=\cosh\eta$ and let $P_n(z)$ be the Legendre polynomial. Define polynomials $R_n(z)$ by

$$
R_0=0,\qquad R_1=z-1,
$$
$$
\begin{aligned}
(n+1)R_{n+1}
={}&(2n+1)zR_n-nR_{n-1}\\
&+2zP_n-P_{n-1}-P_{n+1}.
\end{aligned}
\tag{14}
$$

Then the exact integer periods on this sheet are

$$
\boxed{
\begin{aligned}
Y_m(\eta):=\Pi_a[\sinh(mu)]
&=\frac{P_m(z)-P_{m-1}(z)}2,\\
X_m(\eta):=\Pi_a[u\cosh(mu)]
&=\frac12\left[
(P_m-P_{m-1})
\{T_0+\log((z+1)/2)\}
+R_m-R_{m-1}\right].
\end{aligned}}
\tag{15}
$$

The logarithm is its analytic germ at $z=1$. These formulas include the critical logarithmic monodromy $T_0$.

Here is one derivation. The small-cut arcsine moment of $e^{\nu u}$ is $P_\nu(\cosh a)$. Continue this identity on the specified sheet, differentiate in $\nu$, and use $P_{-\nu-1}=P_\nu$. At integer degree,

$$
\left.\partial_\nu P_\nu(z)\right|_{\nu=n}
=P_n(z)\{T_0+\log((z+1)/2)\}+R_n(z).
\tag{16}
$$

Differentiating the three-term Legendre recurrence gives (14); the initial derivative at degree zero is $\log((z+1)/2)$ before continuation, and the critical loop adds $T_0$. Thus (14) fixes every polynomial and the logarithmic branch. The [standard recurrence](https://dlmf.nist.gov/14.10.E3) supplies the recurrence identity; the branch and endpoint specialization are derived here.

The polynomial identities at $z=1$ are

$$
P_n(1)=1,\quad P_n'(1)=\frac{n(n+1)}2,\quad
R_n(1)=0,\quad R_n'(1)=n.
$$

The last two follow by induction in (14). Consequently

$$
\boxed{
Y_m(\eta)=\frac m4\eta^2+O_m(\eta^4),\qquad
X_m(\eta)=\frac{1-2\pi i m}{4}\eta^2+O_m(\eta^4).
}
\tag{17}
$$

There is no $\eta^2\log\eta$ term for these integer modes. The affine source requires the degree derivative in $X_m$; replacing it by a periodic source would miss its coefficient.

For the even measure in (6), define the ordinary and additive-weighted integer moments

$$
M_m(\mu)=\int e^{2\pi ims}\,d\mu(s),\qquad
L_m(\mu)=\int s e^{2\pi ims}\,d\mu(s).
\tag{18}
$$

Evenness gives $M_{-m}=M_m$ and $L_{-m}=-L_m$. Expanding the exact convolution in (7) yields

$$
\begin{aligned}
\Phi_{\delta,\mu}\!\left(\frac u{2\pi i}\right)
=\sum_{m\ge1}\big[
&2mC_mM_m\,u\cosh(mu)\\
&+\{2C_mM_m+4\pi i m(C_mL_m+V_mM_m)\}\sinh(mu)
\big].
\end{aligned}
\tag{19}
$$

Equations (15) and (19) give an exact normally convergent expression for its endpoint period. In particular,

$$
\Pi_a[\Phi_{\delta,\mu}]
=\eta^2\mathcal A_\delta(\mu)+O(\eta^4)
$$
$$
\boxed{
\mathcal A_\delta(\mu)
=\sum_{m\ge1}\left[
mC_mM_m+\pi i m^2\{C_mL_m+(V_m-C_m)M_m\}
\right].
}
\tag{20}
$$

The abbreviation in (20) evaluates $\Phi$ at $s=u/(2\pi i)$ as in (13). The remainder is uniform for measures of bounded variation supported on the nearby cuts and for the stated regulator interval.

To justify uniform summation, the exact source coefficients satisfy $|C_m|+|V_m|\le K\epsilon^m/m$, with $\epsilon=e^{-\pi\sqrt{15}/2}<1/400$. The moments on a cut with small $|\eta|$ are bounded by a fixed variation constant times $e^{m|\eta|}$. The polynomial recurrences give exponential bounds for $P_m,R_m$ and their fixed derivatives on a small disk about $z=1$. Choosing that disk and the endpoint neighborhood sufficiently small leaves a summable geometric majorant, even after the displayed powers of $m$. Cauchy's estimate bounds the fourth-order remainder uniformly. No truncation in the physical source is used in (20).

The triangle has $M_m(T)=L_m(T)=0$ for every nonzero integer $m$. Therefore, if $\mu_\eta$ tends weakly to $T$ and has uniformly bounded variation on the nearby cuts, dominated convergence in (20) gives

$$
\boxed{\quad
\Pi_a[\Phi_{\delta,\mu_\eta}]=o(\eta^2).
\quad}
\tag{21}
$$

This assertion is uniform along varying regulators in a compact physical interval. It needs no prescribed rate for the vanishing integer moments. Thus the entire affine-periodic source has been shown to be subleading in the endpoint equation under the stated convergence assumption.

## Conditional physical endpoint theorem

Suppose a family of reflection-symmetric normalized stationary measures for (8) has $\tau\uparrow1$, $\alpha\to1$, and pulled-back densities

$$
d\mu_\alpha(\alpha x)=r_\alpha(x)\,dx.
$$

Assume the following concrete conditions:

* The endpoint approaches on a fixed positive-contact sector, $\operatorname{Im}(\alpha-1)\ge c|\alpha-1|$ for some $c>0$.
* For some $0<\kappa<1$, the zero extensions obey $\|r_\alpha-T\|_{C^\kappa(\mathbb R)}\to0$.
* The original regulator is retained with $0\le\delta\le0.01$, possibly varying with the family, including $\delta=\delta_N$ for $N\ge10$.

The Hölder condition includes endpoint vanishing and bounded total variation. It is compatible with soft edges by taking $\kappa<1/2$. A uniform stronger Hölder bound together with weak convergence would also imply this condition by compactness, after lowering the exponent. None of these regularity statements is claimed for the physical family without further work.

The companion trace theorem proves under these assumptions that

$$
\Pi_a[B_{\delta,\mu_\alpha}]
=-2\mathcal M_\delta+o(1),
\tag{22}
$$

uniformly in the regulator. This uses the exact decomposition $F_{12,\delta}(s)=2/s+A_\delta(s)$ with a uniformly analytic remainder, and a Hölder bound on its actual principal-value force trace.

Insert (21)–(22) into (13). With $\varepsilon=1-\tau$,

$$
\frac{\eta^2}{4}+o(\eta^2)
-2\mathcal M_\delta\varepsilon+o(\varepsilon)=0.
\tag{23}
$$

The previous Arb certificate gives $\operatorname{Im}\mathcal M_\delta>1.13$ on the entire regulator interval in the theorem. In particular, the coefficient cannot vanish. Equation (23) first implies $|\eta|^2\asymp\varepsilon$ and then

$$
\boxed{\quad
\eta^2=8\mathcal M_\delta\varepsilon+o(\varepsilon).
\quad}
\tag{24}
$$

Since $\eta=2\pi i(\alpha-1)$, this proves (1). On the original sequence $\delta_N\to0$, the branch selected by $\operatorname{Im}(\alpha-1)>0$ has

$$
\frac{\alpha-1}{\sqrt{1-\tau}}
\longrightarrow
\sqrt{-2\mathcal M_0/\pi^2}
=-0.333752679\ldots+0.349827211\ldots i.
\tag{25}
$$

The positive imaginary part of $\mathcal M_\delta$ fixes the squared displacement in the lower half-plane, so the positive-contact square root has negative real part. This is the direction observed in the saved continuation. The theorem determines that direction and coefficient for every stationary family satisfying its explicit hypotheses; it does not establish that such a family exists.

## New identity on the frozen branch

The script reconstructs the linear density at each already resolved endpoint of the full-tail calculation. It does not invoke a root finder or extend the stationary branch. It then evaluates every term in the new exact endpoint equation (13), using the polynomial periods (15) for the affine source and direct quadrature of the two-mode force trace.

| Frozen tail coupling | Full affine endpoint period | Absolute residual of (13), quadrature $512$ |
| --- | --- | --- |
| $0.4$ | $0.0027190482-0.0008237820i$ | $2.6\times10^{-12}$ |
| $0.8$ | $0.0005030042-0.0001496088i$ | $3.7\times10^{-12}$ |
| $0.9$ | $0.0001577219-0.0000442216i$ | $2.9\times10^{-12}$ |
| $0.95$ | $0.0000464040-0.0000120312i$ | $1.3\times10^{-12}$ |

The numerical diagnostic retains 24 modular modes; the analytic theorem above retains the complete convergent source. These are floating-point consistency results, not interval enclosures of the density or a proof of its limiting regularity.

At $\tau=0.95$, the actual lower-mode period is approximately $-0.2199570070-1.7920150523i$, whereas its critical limit in (22) is $-2\mathcal M_0=-0.1084494517-2.3046664989i$. Thus the remaining finite-distance correction is appreciable in the actual force trace even though the affine period is already small. Fitting a displacement law to these moderate-distance endpoints would obscure that term.

## Remaining requirement

The unresolved endpoint issue is now an existence and regularity problem for the actual stationary family, rather than an unidentified coefficient in its period equation. One needs a branch reaching arbitrarily near the triangle on the positive-contact sheet and sufficient control of its pulled-back density, or a direct weaker estimate that gives (21) and (22). The full affine source has already been retained in both the exact equation and its conditional leading balance.

This continuum endpoint theorem does not improve the existing approximate finite-rank configurations into exact critical points. The full finite-rank inverse, physical-cycle incidence, integrated normalization, complementary contribution, and signed coefficient transfer remain separate obligations.

Reproduce the new period diagnostic with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-physical-endpoint-period-27.py
~~~
