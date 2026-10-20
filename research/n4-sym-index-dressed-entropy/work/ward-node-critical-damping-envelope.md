# Critical damping envelope

Date: 2026-10-20. Retaining the exact damping sum in the full-matrix Weyl estimate improves both its source base and its critical-rank range. For every strict \(Q,U<1/\sqrt2\), the complete enlarged-source joint Taylor majorant has universal base \(4\) when \(N\le\sqrt r\), and universal base \(11<11.070346\) when \(N\le(39/20)\sqrt r\). Both statements have a rank-independent prefactor. This is an extension within the accretive parameter domain; it does not remove the complex-bath obstruction outside that domain. The derivation awaits independent review.

## Exact angular maximum

Use the enlarged source \(\Phi_N=\operatorname{Exp}[-FG]P_N\), its Schur degree-\(r\) matrix, and the notation of [the damped Weyl bound](ward-node-damped-weyl-bound.md). The input from that note is

\[
t^r\|\Phi_{N,r}(q,u)\|_{\mathrm{op}}
\le
C(q,u)\prod_{m\ge1}(1+t^m)
\exp\!\left[N^2\mathcal E(q,u;t)\right],
\tag{1}
\]

where \(0<t<1\),

\[
\mathcal E(q,u;t)
=
\sum_{m\ge1}
\frac{t^m|\overline q^{\,m}-u^m|^2}
{2m(1-t^{2m})},
\qquad
C(q,u)=\prod_{m\ge1}
\max\{1,(\Re[(1-q^m)(1-u^m)])^{-1}\}.
\tag{2}
\]

The estimate assumes \(\Re[(1-q^m)(1-u^m)]>0\) in every mode. This hypothesis is retained.

For \(0\le s<1\), define

\[
\boxed{
E_s(t)
=
\sum_{k\ge0}
\log\frac{1+s^2t^{2k+1}}{1-s^2t^{2k+1}}.
}
\tag{3}
\]

Then

\[
\boxed{
\max_{|q|,|u|\le s}\mathcal E(q,u;t)=E_s(t).
}
\tag{4}
\]

Indeed, the series in (2) converges uniformly on the closed bidisk and is subharmonic in each variable separately. Its maximum occurs on \(|q|=|u|=s\). Let \(\theta\) be the phase difference between \(\overline q\) and \(u\). Expanding \((1-t^{2m})^{-1}\) gives

\[
\begin{aligned}
\mathcal E(q,u;t)
&=
\sum_{k\ge0}\sum_{m\ge1}
\frac{(s^2t^{2k+1})^m}{m}
\bigl(1-\cos(m\theta)\bigr)\\
&=
\sum_{k\ge0}
\log\frac{|1-s^2t^{2k+1}e^{i\theta}|}
{1-s^2t^{2k+1}}.
\end{aligned}
\tag{5}
\]

Every summand is maximized at the same phase \(\theta=\pi\). This proves (4), with equality when \(\overline q=-u\), for example \(q=u=is\). Thus the bound retains the common parameter phases across all modes.

## Full joint-majorant envelope

Fix

\[
0\le Q,U<s<1/\sqrt2.
\]

Let

\[
\begin{aligned}
\kappa(v)&=
\begin{cases}
(1-v)^2,&0\le v\le\tfrac12,\\
\tfrac12-v^2,&\tfrac12\le v<1/\sqrt2,
\end{cases}\\
C_s&=\prod_{m\ge1}\kappa(s^m)^{-1},\\
A_s(Q,U)&=\frac{C_s}{(1-Q/s)(1-U/s)},\\
F(t)&=\prod_{m\ge1}(1+t^m).
\end{aligned}
\tag{6}
\]

The same Cauchy extraction and entrywise-to-operator comparison used in the linked note give

\[
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le
A_s(Q,U)\,p(r)\,F(t)\,
t^{-r}\exp[N^2E_s(t)].
}
\tag{7}
\]

Here the bar denotes the entrywise absolute joint Taylor coefficient majorant in the independent variables \(q,u\). Equation (7) controls the entire Schur matrix.

For \(N\le\eta\sqrt r\), put

\[
B_\eta(s,t)
=t^{-1}\exp[\eta^2E_s(t)].
\tag{8}
\]

Then (7) is

\[
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_s(Q,U)F(t)p(r)B_\eta(s,t)^r.
\tag{9}
\]

Thus every \(L>B_\eta(s,t)\) is an allowed source base in that sector, with a rank-independent prefactor. For example,
\(p(r)\le\exp(\pi\sqrt{2r/3})\) bounds the factor absorbed into that prefactor by

\[
\sup_{r\ge1}p(r)\left(\frac{B_\eta(s,t)}L\right)^r
\le
\exp\!\left[
\frac{\pi^2}{6\log(L/B_\eta(s,t))}
\right].
\tag{10}
\]

For bounds uniform over the allowed parameter radii, use the monotone envelope

\[
E_s(t)\le E_*(t)
:=
\sum_{k\ge0}
\log\frac{1+\tfrac12t^{2k+1}}{1-\tfrac12t^{2k+1}}.
\tag{11}
\]

The endpoint \(s^2=1/2\) is used only in this scalar upper bound; the outer parameter radius in (6) remains strictly below \(1/\sqrt2\).

## Base four

Take \(\eta=1\) and \(t=1/2\). Separate the \(k=0\) term in (11). For \(0\le x<1\),
\[
2\operatorname{arctanh}x
\le\frac{2x}{1-x^2}.
\]

The remaining arguments are \(1/16,1/64,\ldots\), so

\[
E_*(1/2)
\le
\log\frac53
+\frac{2}{1-(1/16)^2}\sum_{k\ge1}4^{-k-1}
=
\log\frac53+\frac{128}{765}.
\tag{12}
\]

Consequently

\[
\boxed{
B_1(s,1/2)
\le
b_4:=\frac{10}{3}\exp\!\left(\frac{128}{765}\right)
<4.
}
\tag{13}
\]

The strict inequality follows without a numerical approximation: \(128/765<9/50\), while
\[
\log(6/5)\ge\frac15-\frac1{2\cdot25}=\frac9{50}.
\]
For scale, \(b_4\approx3.940443\).

Absorb \(p(r)(b_4/4)^r\) using (10). This proves

\[
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_{Q,U}^{(4)}\,4^r,
\qquad r\ge1,\quad N\le\sqrt r,
}
\tag{14}
\]

for every strict \(Q,U<1/\sqrt2\), with \(A_{Q,U}^{(4)}\) independent of \(N,r\).

## Rank ratio \(39/20\)

Now take

\[
\eta=\frac{39}{20},
\qquad t=\frac29.
\]

The first argument in (11) is \(1/9\), and the successive arguments have ratio \(4/81\). Applying the same tail estimate gives

\[
\boxed{
E_*(2/9)
\le
\log\frac54
+\frac{8/693}{1-16/531441}.
}
\tag{15}
\]

Define the explicit numerical constant

\[
b_{11}
:=
\frac92
\exp\!\left[
\frac{1521}{400}
\left(
\log\frac54+\frac{8/693}{1-16/531441}
\right)
\right].
\tag{16}
\]

Then

\[
\boxed{
B_{39/20}(s,2/9)\le b_{11}<11.
}
\tag{17}
\]

For scale, \(b_{11}\approx10.984423\). The strict comparison in (17) can be certified by the following elementary rational bounds:

\[
\begin{aligned}
\log(5/4)&<0.223144,\\
\frac{8/693}{1-16/531441}&<0.011545,\\
\frac{1521}{400}(0.223144+0.011545)&<0.893,\\
\log(22/9)&>0.893.
\end{aligned}
\tag{18}
\]

For the first inequality, use
\[
\log(5/4)
=2\operatorname{arctanh}(1/9)
\le
2\left[
\frac19+\frac1{3\cdot9^3}
+\frac{1}{5\cdot9^5(1-1/81)}
\right].
\]
For the last inequality, retain the first three positive terms in
\[
\log(22/9)
=2\operatorname{arctanh}(13/31).
\]
The two intervening inequalities are rational comparisons. These inequalities show that the exponential part of (16) is strictly less than \(22/9\), proving \(b_{11}<11\).

Absorbing \(p(r)(b_{11}/11)^r\) proves

\[
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_{Q,U}^{(11)}\,11^r,
\qquad
r\ge1,\quad N\le\frac{39}{20}\sqrt r.
}
\tag{19}
\]

Again the prefactor is independent of native rank and source degree. The base \(11\) lies below the prescribed threshold \(11.070346\).

## Scope

Equations (14) and (19) concern the enlarged source and its complete independent-parameter Taylor majorant. They follow from an exact angular optimization of the existing damped source estimate, with no decomposition into separately bounded Schur entries before the Haar pairing.

The parameter restriction remains \(Q,U<1/\sqrt2\), because the underlying Haar-to-Hall step requires an accretive bath on the outer Cauchy torus. The scalar maximization (4) is valid on larger disks, but by itself does not justify using (7) there.

The all-mode bound proportional to \(N\sqrt r\) allowed source bases above \(e^{\pi\eta/\sqrt2}\) in the sector \(N\le\eta\sqrt r\). Keeping the finite damping parameter improves the explicit admissible sector under the required source threshold to \(\eta=39/20\). It does not establish the estimate for every fixed \(\eta\), nor the arbitrary-strict-radius statement.
