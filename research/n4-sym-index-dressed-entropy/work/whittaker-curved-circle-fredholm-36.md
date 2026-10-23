# Curved-circle Fredholm construction

Date: 2026-10-23. The complete curved-circle equilibrium equation is now implemented with exact subtraction of the nearby translated vector poles. Three bounded endpoint solves reach the same admissible-boundary minimum with an order-one mass residual. Refining the density from 24 to 64 even modes leaves this residual essentially unchanged. No actual equilibrium or positive transport was found. This is a failed bounded construction, not an exclusion of all one-cut equilibria.

The entry was reread in full. The parameters remain

$$
p=e^{-3.9/51-5\pi i/102},\qquad t=.8e^{-i\pi/32},\qquad u_0=t^2.
$$

No finite-rank table was computed. All calculations use one CPU thread and have ended.

## Exact chart

Use the [circle geometry](whittaker-complex-mobius-circle-35.md) and the [full-kernel equation](whittaker-coherent-one-cut-35.md). For real $a,h$, put

$$
b=\frac{h}{\sqrt{1+h^2}+1},\qquad s=ib,\qquad
\phi_s(v)=\frac{s+v}{1+sv},\qquad
T(x)=2\arctan\left(\frac{1-s}{1+s}\tan\frac{ax}{2}\right).
$$

Then $e^{iT(x)}=\phi_s(e^{iax})$ lies on the inversion-invariant circle with center $ih$ and radius $\sqrt{1+h^2}$. With

$$
W(x)=1+s^2+2s\cos(ax),\qquad
T'(x)=\frac{a(1-s^2)}{W(x)},\qquad
\frac{W'(x)}{W(x)}=\frac{-2sa\sin(ax)}{W(x)},
$$

the Haar identity is exactly

$$
T'(x)\cot\frac{T(x)-T(y)}2
=a\cot\frac{a(x-y)}2-\frac{W'(x)}{W(x)}.
\tag{1}
$$

Define the complete source and vector forces by

$$
S(\theta)=\sum_{m\ge1}\frac{t^m\sin(m\theta)}{|1-p^m|},\qquad
F_p(\delta)=2\sum_{\ell\ge1}
\frac{p^\ell\sin\delta}{(1-p^\ell e^{i\delta})(1-p^\ell e^{-i\delta})}.
$$

The pulled-back equation becomes

$$
2\operatorname{PV}\int\frac{d\mu(y)}{x-y}
+\int K_{a,h}(x,y)d\mu(y)=f_{a,h}(x),
\tag{2}
$$

where

$$
K_{a,h}(x,y)=a\left[\cot\frac{a(x-y)}2-\frac2{a(x-y)}\right]
+T'(x)F_p(T(x)-T(y)),
$$

$$
f_{a,h}(x)=2T'(x)S(T(x))+\frac{W'(x)}{W(x)}.
$$

Equation (2) uses the complete product force. It does not replace the vector product by an Adams series outside its convergence annulus.

## Finite head and endpoint

For inversion-symmetric candidates, write

$$
d\mu(x)=\frac2\pi\sqrt{1-x^2}\sum_{j\ge0,\ j\text{ even}}c_jU_j(x)\,dx,\qquad c_0=1.
$$

If $\mathcal C_n$ is the first-kind Chebyshev coefficient, set

$$
K_{nj}=\mathcal C_n^x\int_{-1}^1\frac2\pi\sqrt{1-y^2}U_j(y)K_{a,h}(x,y)\,dy,
\qquad f_n=\mathcal C_n[f_{a,h}].
$$

The exact coefficient equation is

$$
c_l+\frac14\sum_jK_{l+1,j}c_j=\frac14f_{l+1}.
\tag{3}
$$

At fixed $(a,h)$, the equations $l\ge2$ form a linear Fredholm system. The remaining mass equation

$$
E(a,h)=1+\frac14\sum_jK_{1j}c_j-\frac14f_1=0
\tag{4}
$$

is one complex equation for two real endpoint parameters. The finite solver enforces the higher retained modes and minimizes the real and imaginary parts of (4), with $c_0=1$ fixed. Successful optimizer termination does not mean that (4) vanishes.

## Admissible parameter bound

Let $P=|p|$. The disk is strictly preserved by multiplication by $p$ when

$$
|h|<h_{\mathrm{crit}}=
\frac{1-P}{\sqrt{|1-p|^2-(1-P)^2}}.
$$

The bounded experiment used

$$
.06\le a\le .48,\qquad |h|\le .98h_{\mathrm{crit}}
\simeq .487232055163404.
$$

This gives strict vector-divisor separation over the entire circle and therefore every tested arc. The source series is separately required to satisfy $|t|e^{\max|\Im T|}<.98$. Its cutoff is increased from 320 until the analytic omitted-tail bound is below $2\times10^{-14}$; the final point uses 349 modes. The vector product uses 500 nome factors. These are controlled truncations of the complete source and pair interaction.

The three initial points were approximately $(.177867,.231160)$, $(.23,.35)$, and $(.30,.45)$. The first comes from the quadratic angular endpoint $a_0=\sqrt{2/g}$ through $(|a_0|,-\Im a_0/\Re a_0)$. No further seeds or enlarged parameter domain were used.

## Exact translated-pole subtraction

The nearby vector poles need special treatment even though the admissible circle never meets them. For each sign $\epsilon=\pm1$ and retained nome power $\ell$, set

$$
z_x=e^{iT(x)},\qquad
v_{\ell,\epsilon}(x)=
\frac{p^{\epsilon\ell}z_x-s}{1-sp^{\epsilon\ell}z_x},\qquad
\eta_{\ell,\epsilon}(x)=\frac{\log v_{\ell,\epsilon}(x)}{ia}.
$$

The local singular part of the pulled vector force, as a function of $y$, is

$$
\frac{T'(x)}{T'(\eta_{\ell,\epsilon})}
\frac1{\eta_{\ell,\epsilon}-y}.
$$

Its convolution is exact:

$$
\int_{-1}^1\frac2\pi\sqrt{1-y^2}U_j(y)
\frac{dy}{\eta-y}
=2\left(\eta-\sqrt{\eta^2-1}\right)^{j+1}.
\tag{5}
$$

The branch in (5) has modulus below one. Strict contractivity keeps these translated preimages off the real cut. Four pole pairs are subtracted from the numerical kernel, integrated with (5), and restored exactly. No contour crossing or residue is silently discarded.

The [unsubtracted output](whittaker-curved-circle-fredholm-36.json) had unresolved nearby-pole quadrature effects and is retained only as a warning. The [pole-cleared output](whittaker-curved-circle-pole-cleared-36.json) is the relevant bounded endpoint experiment. Both were produced by the [implementation](whittaker-curved-circle-fredholm-36.py), using `--clear-poles 0` to reproduce the unsubtracted variant.

## Bounded result

All three corrected seeds terminate at the upper $h$ boundary, with

$$
a\simeq .284962,\qquad h=.487232055163404,\qquad
T(1)\simeq .257494-.123761i,
$$

$$
E\simeq .108813-.390572i,\qquad |E|\simeq .405446.
$$

The corrected solve used 24 even modes, 96 projection nodes, 128 integration nodes, and 256 nodes for the independent force check. The resulting force error is about $1.62365$, dominated by the unsatisfied mass term $4E\,x$. It is not a stationary solution.

The [fixed-parameter refinement](whittaker-curved-circle-refinement-36.py), with its [saved output](whittaker-curved-circle-refinement-36.json), then held $(a,h)$ fixed while increasing the retained density modes. It used independent integration nodes and off-grid force probes.

| Even mode count | Mass residual $|E|$ | Independent force error after removing $4E\,x$ | Last four coefficient absolute sum |
| --- | --- | --- | --- |
| 24 | .40556706 | .0410042 | .00613752 |
| 40 | .40554391 | .0172939 | .00181147 |
| 64 | .40553209 | .00627224 | .000534336 |

The order-one mass error is stable while the remaining density truncation decreases. This distinguishes the observed boundary failure from the initial quadrature artifact. It does not uniformly exclude roots elsewhere in the allowed rectangle or in other contour classes.

At 64 modes the higher-mode matrix condition number is about $5.52$. The independent sampled density factor has real part at least $.8379$, while its imaginary part reaches about $.1520$ and the density's imaginary absolute integral is about $.0383$. No negative real mass was seen in the sample. These observations are not positivity statements for a transported equilibrium. A complex analytic density could in principle yield a positive real-mass curve after cumulative inversion; that step was not attempted because the endpoint equation failed.

## Analytic tail and remaining condition

At the final point the omitted complete-source force tail, after pullback, is below approximately $4.76\times10^{-15}$; the omitted vector-force tail is below $1.85\times10^{-16}$. These analytic formulas are evaluated in ordinary floating point, without outward rounding. They control mode/product omission, not the finite Fredholm density error.

A concrete collar calculation conjugates $z\mapsto pz$ by $\phi_s$. Writing this Möbius map as $(Av+B)/(Cv+D)$, its disk-image supremum is

$$
Q(r)=\frac{|B\overline D-A\overline C r^2|+|AD-BC|r}
{|D|^2-|C|^2r^2}.
$$

For $r=1.00005$, the ordinary floating-point evaluation gives

$$
Q(r)\simeq .99867666435,\qquad r^{-1}-Q(r)\simeq .00127333815>0.
$$

The corresponding Bernstein ellipse in $x$ has

$$
\rho=\frac{\log r}{a}+\sqrt{1+\left(\frac{\log r}{a}\right)^2}
\simeq1.00017547281.
$$

The angular height is bounded by approximately $.123870$, giving a source ratio below $.905495$. A direct elementary product-factor bound gives a regular-kernel supremum below approximately $2.05\times10^7$. The resulting universal Chebyshev tail estimate after degree 128 is approximately $2.28\times10^{11}$ and therefore useless for contraction. The positive collar is meaningful, but its coarse global bound does not supply a finite-head Fredholm fixed-point certificate. A sharper pole-aware analytic norm and an actual root would still be necessary.

The [quadratic Gaussian phase theorem](finite-beta-quadratic-gaussian-continuation-34.md) additionally requires exact equilibrium transport, real coercivity, regularity, and the relevant original-cycle/exterior control. Determinant or edge amplification and charge cancellation are also unaddressed here. No pressure or large-rank conclusion follows from this construction.

The initial, corrected, and refinement runs took approximately 14.4, 10.9, and 2.03 seconds. Peak memory was approximately 380 MB, below the 500 MB bound. Every job has ended. The batch adds a complete curved-chart Fredholm implementation, exact chart-pole integration, and a resolved order-one endpoint obstruction for the tested bounded construction.
