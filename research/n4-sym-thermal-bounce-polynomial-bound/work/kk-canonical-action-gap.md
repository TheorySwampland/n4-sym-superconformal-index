# Global classical action gap on the canonical momentum contour

The classical radial action has an explicit positive gap along the momentum contour relevant to the selected bounce. The gap interpolates between the core suppression $e^{-A|\kappa|^{3/2}}$ and a large-spatial-momentum suppression. It remains uniformly positive as the frequency angle approaches the reconstruction wall.

This is a geometric eikonal statement, including its analytic phase derivatives. It does not by itself bound the exact retarded connection, identify its Stokes weights after mutation, or control the first higher-derivative insertion. In particular, the two candidate actions below must not simply be added as a guessed formula for the full multiplier.

## Positive turning point

Use horizon units, $F(r)=r^2-r^{-2}$ and $f(r)=1-r^{-4}$. The principal classical radial momentum is

\[
p_r=\frac{\Omega}{F(r)}\sqrt{1-v^2f(r)},\qquad v=k/\Omega.
\tag{1}
\]

At the endpoint direction of the canonical coupled contour, $\arg\Omega=\pi/4$ and $\arg k=-\pi/4$. Thus $v=-is$, with $s>0$, and its positive turning point is

\[
r_t(s)=\left(\frac{s^2}{1+s^2}\right)^{1/4}\in(0,1).
\tag{2}
\]

Define the round-trip action

\[
\mathcal A_b(s)=2\int_{r_t(s)}^\infty
\frac{\sqrt{1+s^2f(r)}}{F(r)}\,dr,
\tag{3}
\]

with the positive root outside $r_t$ and the inherited indentation below the real horizon. Its pole residue is $1/4$ for every $s$, since the numerator is one at $r=1$. At $s=0$, the principal-value integral and indentation give

\[
\mathcal A_b(0)=\frac\pi2(1+i)=t_b
\tag{4}
\]

in these units. The horizon residue is unchanged when differentiating in $s$.

The turning-point endpoint contributes no derivative term because the numerator vanishes there. The derivative of the integrand cancels the horizon pole:

\[
\begin{aligned}
\mathcal A_b'(s)
&=2s\int_{r_t}^\infty\frac{dr}{r^2\sqrt{1+s^2f(r)}}\\
&=2s\int_{r_t}^\infty\frac{dr}{\sqrt{(1+s^2)r^4-s^2}}
=2\ell\frac{s^{1/2}}{(1+s^2)^{1/4}},
\end{aligned}
\tag{5}
\]

where

\[
\ell=\int_1^\infty\frac{du}{\sqrt{u^4-1}}
=\frac{\sqrt\pi\Gamma(1/4)}{4\Gamma(3/4)}.
\tag{6}
\]

This is exactly the screening-coordinate length in [exterior-bessel-matching.md](exterior-bessel-matching.md).

## Exact gap and its two limits

The action difference is therefore

\[
\boxed{\mathcal D(s)=\mathcal A_b(s)-t_b
=2\ell\int_0^s\frac{t^{1/2}}{(1+t^2)^{1/4}}dt
=\frac{4\ell}{3}s^{3/2}
{}_2F_1\left(\frac14,\frac34;\frac74;-s^2\right)>0.}
\tag{7}
\]

Its first two derivatives are positive, with $\mathcal D'(s)\to2\ell$. At small $s$,

\[
\mathcal D(s)=\frac{4\ell}{3}s^{3/2}
-\frac\ell7s^{7/2}+\frac{5\ell}{88}s^{11/2}+O(s^{15/2}).
\tag{8}
\]

The coefficient obeys $4\ell/3=\sqrt2A$, where $A=\Gamma(1/4)^2/(6\sqrt\pi)$ is the core determinant action in [kk-core-decay-sector.md](kk-core-decay-sector.md).

The large-$s$ constant can be computed with a convergent integral. Put $h(t)=t^{1/2}(1+t^2)^{-1/4}$. Integration by parts gives

\[
\int_0^\infty(h(t)-1)dt
=-\frac12\int_0^\infty\frac{t^{1/2}}{(1+t^2)^{5/4}}dt
=-\frac{\sqrt\pi\Gamma(3/4)}{\Gamma(1/4)}.
\]

Consequently

\[
\boxed{\mathcal D(s)=2\ell s-\frac\pi2
+\frac\ell{2s}-\frac{5\ell}{48s^3}+O(s^{-5}).}
\tag{9}
\]

In particular, $\mathcal A_b(s)=2\ell s+i\pi/2+O(s^{-1})$. Since $s=ik/\Omega$ on the endpoint ray, its leading exponential becomes $e^{-2\ell k-\pi\Omega/2}$. This relates the finite-ratio action continuously to the spatial screening scale. It is an action identity, not a new estimate of the exact large-index horizon prefactor.

## Global real comparison

The integral representation immediately gives

\[
\frac{4\ell}{3}\frac{s^{3/2}}{(1+s^2)^{1/4}}
\leq\mathcal D(s)
\leq\min\left\{\frac{4\ell}{3}s^{3/2},\,2\ell s\right\}.
\tag{10}
\]

Thus, with $d_0=4\ell/(3\,2^{1/4})$,

\[
\boxed{\mathcal D(s)\geq d_0\min(s^{3/2},s)
\quad\text{for all }s>0.}
\tag{11}
\]

No compact restriction on $s$ is required. The comparison follows from the integrand itself, so it persists through the turning point's approach to the horizon at $s\to\infty$ at the level of the action.

## Paired action class

The rotation $r\mapsto-ir$ sends the radial differential in (3) to $i$ times itself. Its bare rotated action is $i\mathcal A_b(s)$. It is not on the same future-bounce lift at $s=0$: $i t_b+\pi=t_b$. Retaining the required horizon period therefore gives the paired action classes

\[
\boxed{\mathcal A_1=t_b+\mathcal D(s),
\qquad \mathcal A_2=t_b+i\mathcal D(s).}
\tag{12}
\]

The period is independent of $s$ because all horizon residues are. Its role is to retain the inherited future-bounce lift, not to choose a convenient damping sign. The ordered exact-WKB transport must still establish how these action classes occur in the actual retarded coefficient; a connection matrix entry is not determined by listing its candidate actions.

At the wall $\Omega=We^{i\pi/4}$, both relative exponentials have modulus

\[
\boxed{|e^{i\Omega\mathcal D(s)}|
=|e^{-\Omega\mathcal D(s)}|
=\exp[-W\mathcal D(s)/\sqrt2].}
\tag{13}
\]

For $s=|\kappa|W^{-2/3}$, the small-$s$ limit gives the two phases $e^{-A|\kappa|^{3/2}\pm iA|\kappa|^{3/2}}$, in agreement with the core determinant pair.

There is an essential distinction between these relative actions and their compact difference cycle. The latter has action $(i-1)\mathcal D$, so at the wall

\[
\exp[i\Omega(\mathcal A_2-\mathcal A_1)]
=\exp[-i\sqrt2W\mathcal D(s)]
\tag{13a}
\]

has modulus one. Thus (13) does not put every possible Stokes-cycle variable in a small disk. Factors involving one plus this compact-cycle variable can approach zero. Bounding separate mutation factors by assuming all cycle variables are exponentially small would be invalid; the physical connection must retain its exact matrix or Wronskian cancellations.

## Uniform neighborhood of the frequency wall

Let $\arg\Omega=\pi/4+\delta$, $0\leq\delta\leq\delta_0\leq\pi/2$, and keep the canonical momentum ray $\arg\kappa=-\pi/3$. With $k=\kappa\Omega^{1/3}$, the analytically continued parameter in (7) is

\[
u=iv=s e^{-2i\delta/3},\qquad s=|k|/|\Omega|.
\tag{14}
\]

The transported branches can be defined directly by

\[
\mathcal D(u)=2\ell u^{3/2}
\int_0^1 t^{1/2}(1+u^2t^2)^{-1/4}dt.
\tag{15}
\]

For $\arg u=\theta=-2\delta/3$, each factor $(1+u^2t^2)^{-1/4}$ has argument between zero and $-\theta/2$. The integral stays in that same convex sector. Hence

\[
-\delta\leq\arg\mathcal D(u)\leq-2\delta/3,
\qquad
\boxed{\frac\pi4\leq\arg[\Omega\mathcal D(u)]
\leq\frac\pi4+\frac\delta3.}
\tag{16}
\]

Also $|1+u^2t^2|\leq1+s^2t^2$. Projecting the integral in (15) onto its initial ray proves

\[
|\mathcal D(u)|\geq\cos(\delta/3)\mathcal D(s).
\tag{17}
\]

Both relative phases are thus uniformly suppressive, including at $\delta=0$:

\[
\boxed{|e^{i\Omega\mathcal D(u)}|+|e^{-\Omega\mathcal D(u)}|
\leq2e^{-c_{\delta_0}|\Omega|\mathcal D(s)},
\quad
c_{\delta_0}=\cos(\pi/4+\delta_0/3)\cos(\delta_0/3)>0.}
\tag{18}
\]

This is a bound on the relative actions. It makes no assertion that all horizon-winding weights are suppressive throughout the full angular range in (14).

Combining (11) and (18), with $W=|\Omega|\geq1$, gives the joint core-to-large-momentum envelope

\[
\boxed{2\exp\left[-c_{\delta_0}d_0
\min\bigl(|\kappa|^{3/2},\,|\kappa|W^{1/3}\bigr)\right].}
\tag{19}
\]

In particular the action bound has an integrable, frequency-independent $Ce^{-c|\kappa|}$ envelope for $|\kappa|\geq1$. Polynomial prefactors in $\kappa$ do not obstruct its integrability. Uncontrolled positive powers of $W$ in a full connection estimate would be an additional issue, not removed by (19).

## Derivative of the bare phase

The integral (15) also controls logarithmic parameter derivatives. On any fixed sector $|\arg u|\leq\theta_0<\pi/2$,

\[
|1+u^2t^2|\geq\cos\theta_0(1+|u|^2t^2).
\]

Repeated $u\partial_u$ derivatives insert bounded rational powers of $u^2t^2/(1+u^2t^2)$. Therefore

\[
|(u\partial_u)^j\mathcal D(u)|\leq C_{j,\theta_0}\mathcal D(|u|).
\tag{20}
\]

At fixed canonical $\kappa$, the phase satisfies

\[
(\Omega\partial_\Omega)^j[\Omega\mathcal D(i\kappa\Omega^{-2/3})]
=\Omega(1-\tfrac23u\partial_u)^j\mathcal D(u).
\tag{21}
\]

Combining (18), (20), and (21), and absorbing a fixed polynomial into a slightly weaker exponential, bounds every fixed logarithmic frequency derivative of either bare relative exponential by $C_j e^{-cW\mathcal D(s)}$. The action itself admits this control through the wall; the shrinking Laplace margin is not a divergence of these two bare phases. The unproved part of the actual frequency symbol lies in its quantum periods, transport coefficients, remainder and Stokes continuation.

## Reproduction and scope

[kk-canonical-action-gap.py](kk-canonical-action-gap.py) checks the derivative, convergent large-$s$ offset and both asymptotic coefficients. The real and complex comparison bounds above are direct integral inequalities.

The result supplies a global suppressive action scale for the relevant candidate cycles. To use it for the local first-order response one must still show that the actual retarded transport after all required mutations has controlled prefactors and a compatible quantum-period remainder. In particular, the cancellation of one triangular transport factor in the retarded column can prevent a naive sum of the two actions. Even completion of that first-order transfer would not bound the all-order finite-rank continued correlator.

The detailed inherited periods and the limitation of the published triangular transport formula are recorded in [kk-paired-bounce-period.md](kk-paired-bounce-period.md) and [kk-wall-stokes-transport.md](kk-wall-stokes-transport.md). The positive central comparison and exact full-column alternative are in [kk-central-ray-source.md](kk-central-ray-source.md) and [kk-central-ray-connection.md](kk-central-ray-connection.md).
