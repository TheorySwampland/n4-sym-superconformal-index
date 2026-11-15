# Horizon-pair current and a positive transfer bound

## Result

The exact paired-horizon numerator can be bounded without estimating an unknown Stokes multiplier separately. At the canonical wall, put $U=xh$ on the real central ray, and define its Robin parameter at a positive anchor $d$ by

\[
z_d=p(d)\frac{U'(d)}{U(d)},\qquad p(x)=\frac{1+x^4}{x}.
\]

The actual incoming horizon condition gives $\operatorname{Re}z_d>0$ for the anchors established in [kk-horizon-passive-impedance.md](kk-horizon-passive-impedance.md). If the real outer central equation is positive on $x\geq d$, let $a_d,b_d>0$ be its two boundary-source transfer coefficients, with the normalization specified below. The exact reflection-odd response of [kk-central-ray-connection.md](kk-central-ray-connection.md) then obeys

\[
\boxed{
\mathcal G_{\rm odd}
=\frac{\pi^2}{4}\frac{\operatorname{Im}z_d}{|a_d+b_dz_d|^2},
\qquad
|\mathcal G_{\rm odd}|\leq\frac{\pi^2}{8a_db_d}.}
\tag{1}
\]

The inequality is uniform over the whole right half-plane of admissible impedances. It retains the physical incoming solution and its conjugate adjacent-horizon partner. No replacement by the origin-regular solution, no separate inverse compact-cycle factor, and no assumed smallness of the connection numerator are used.

An elementary finite-interval comparison already gives a concrete large-ratio tail bound, without a semiclassical transfer approximation:

\[
\boxed{
|\mathcal G_{\rm odd}(W,K)|
\leq\frac{\pi^2\sqrt{51}\,K}{16\sinh(cK)},\qquad
c=\sqrt{\frac3{17}},\qquad W>0,\quad K\geq3.}
\tag{2}
\]

In particular, for $W\geq1$ and $K\geq12W$, the magnitude of the wall bounce exponential can be removed while preserving exponential momentum decay:

\[
e^{\pi W/\sqrt2}|\mathcal G_{\rm odd}(W,K)|
\leq C K e^{-cK/2}.
\tag{3}
\]

This is a bound for the exact full reflection-odd response at the classical level. It does not separate its individual bounce sectors or establish a complex-frequency neighborhood estimate for that projection.

## Current and Robin transfer

Keep the wall parameters $\omega=e^{i\pi/4}W$, $k=e^{-i\pi/4}K$ and central coordinate $r=e^{-i\pi/4}x$. The equation for $U=xh$ is

\[
-(pU')'+qU=0,
\qquad
p=\frac{1+x^4}{x},\qquad
q=\frac{K^2}{x}+\frac{W^2x^3}{1+x^4}-\frac1{x^3}.
\tag{4}
\]

Its boundary source is $A=\lim_{x\to\infty}U(x)$. The weighted Wronskian is unchanged by the transformation:

\[
\mathscr W(h,\bar h)
=x(1+x^4)(h\bar h'-h'\bar h)
=p(U\bar U'-U'\bar U).
\tag{5}
\]

For real $p,q$, this is constant. At the anchor,

\[
\boxed{\mathscr W(h,\bar h)=-2i|U(d)|^2\operatorname{Im}z_d.}
\tag{6}
\]

Choose the real outer solutions $u_d,v_d$ by

\[
u_d(d)=1,\quad p(d)u_d'(d)=0,
\qquad
v_d(d)=0,\quad p(d)v_d'(d)=1.
\tag{7}
\]

Define

\[
a_d=\lim_{x\to\infty}u_d(x),\qquad
b_d=\lim_{x\to\infty}v_d(x).
\tag{8}
\]

These limits exist by the actual boundary Frobenius expansion. When $q\geq0$ on the outer interval, the positive first-order system for $(U,pU')$ gives $a_d,b_d>0$. Exact linearity gives

\[
U(x)=U(d)[u_d(x)+z_dv_d(x)],\qquad
A=U(d)(a_d+b_dz_d).
\tag{9}
\]

Substitute (6) and (9) into the previously fixed normalization
$\mathcal G_{\rm odd}=i\pi^2\mathscr W(h,\bar h)/(8|A|^2)$.
This proves the equality in (1), including its sign and factor.

For $z=u+iv$ with $u\geq0$ and $a,b>0$,

\[
\frac{|v|}{|a+bz|^2}
=\frac{|v|}{(a+bu)^2+b^2v^2}
\leq\frac1{2b(a+bu)}\leq\frac1{2ab}.
\tag{10}
\]

The first inequality is just $(a+bu)^2+b^2v^2\geq2b(a+bu)|v|$. This is the exact step that removes the unknown magnitude and phase of the numerator. Positivity of the source alone would not imply it; the actual passive Robin cone is essential.

## Admissible anchor

The independent contour calculation in [kk-horizon-passive-impedance.md](kk-horizon-passive-impedance.md) proves $U(d)\neq0$ and $\operatorname{Re}z_d>0$ whenever

\[
d\geq r_t(s),\qquad
r_t(s)=\left(\frac{s^2}{1+s^2}\right)^{1/4},\qquad s=K/W.
\tag{11}
\]

That proof uses the physical horizon boundary condition and its contour to the central ray; it is not a postulated boundary condition for the positive outer problem.

The outer positivity threshold is also explicit. Since

\[
x^3q(x)=K^2x^2+\frac{W^2x^6}{1+x^4}-1
\]

is increasing, $q\geq0$ on $x\geq d$ exactly when its value at $d$ is nonnegative. At $d=1$ it suffices that $K^2+W^2/2\geq1$. At $d=r_t(s)$ the condition is

\[
\boxed{
\frac{2W^2s^3\sqrt{1+s^2}}{1+2s^2}\geq1.}
\tag{12}
\]

Writing $\kappa=sW^{2/3}$, condition (12) holds uniformly for $W\geq1$, $\kappa\geq2$. Indeed $s\leq\kappa$, the function $\sqrt{1+s^2}/(1+2s^2)$ is decreasing, and

\[
\frac{2\kappa^3\sqrt{1+s^2}}{1+2s^2}
\geq\frac{2\kappa^3\sqrt{1+\kappa^2}}{1+2\kappa^2}>1
\quad(\kappa\geq2).
\tag{13}
\]

Thus (1) is available at the turning-radius anchor throughout this actual momentum tail. A lower bound on $a_db_d$ along the full outer central interval can exploit its action and improve the coarse estimate below; it does not require a bound on an intermediate mutation denominator.

## An explicit large-ratio tail

Take $d=1$ and $K\geq3$. On $1\leq x\leq2$,

\[
p(x)\leq\frac{17}{2}=:p_*,\qquad
q(x)\geq\frac{K^2}{2}-1\geq\frac{3K^2}{8}=:q_*.
\tag{14}
\]

For the positive first-order vector $(U,V)=(U,pU')$, one has $U'=V/p\geq V/p_*$ and $V'=qU\geq q_*U$. The integral iteration is entrywise positive, so comparison with the constant matrix having off-diagonal entries $1/p_*$ and $q_*$ gives

\[
u_1(2)\geq\cosh\alpha,
\qquad
v_1(2)\geq\frac{\sinh\alpha}{\sqrt{p_*q_*}},
\qquad \alpha=\sqrt{q_*/p_*}=K\sqrt{\frac3{68}}.
\tag{15}
\]

Both solutions are increasing for $x\geq1$, hence $a_1\geq u_1(2)$ and $b_1\geq v_1(2)$. Therefore

\[
a_1b_1\geq\frac{\sinh(2\alpha)}{2\sqrt{p_*q_*}}.
\tag{16}
\]

Substituting $\sqrt{p_*q_*}=K\sqrt{51}/4$ into (1) proves (2). One explicit constant in (3) is

\[
C=\frac{\pi^2\sqrt{51}}{8(1-e^{-6c})},
\]

because $1/\sinh(cK)\leq2e^{-cK}/(1-e^{-6c})$ for $K\geq3$, and $\pi W/\sqrt2\leq cK/2$ for $K\geq12W$. In horizon units the canonical bounce factor has modulus $e^{-\pi W/\sqrt2}$ at this wall, so (3) has the stated normalization. Polynomial momentum weights remain integrable. This argument treats the complete classical differential equation and uses no asymptotic approximation to its horizon data.

## Origin impedance identity and its limitation

There is a second exact current representation, useful for locating why a naive origin Herglotz argument is insufficient. Choose real origin solutions with

\[
f_0=1+o(1),\qquad f_{\log}=f_0\log x+o(1),\qquad
\mathscr W(f_0,f_{\log})=1,
\]

where the finite constant of $f_{\log}$ is zero. Write $h=c_0f_0+d_0f_{\log}$ and $H=c_0/d_0$. If $a$ and $a_{\log}$ are the respective real boundary sources, the boundary-normalizable central impedance is $H_\infty=-a_{\log}/a\in\mathbb R$. Exact Wronskians give

\[
A=a d_0(H-H_\infty),\qquad
\mathscr W(h,\bar h)=2i|d_0|^2\operatorname{Im}H,
\]

\[
\boxed{
\mathcal G_{\rm odd}
=-\frac{\pi^2}{4a^2}
\frac{\operatorname{Im}H}{|H-H_\infty|^2}.}
\tag{17}
\]

The physical logarithmic coefficient $d_0$ does not vanish for $W>0$. To see this, approach the physical horizon along $x=e^{i\pi/4}t$, $0<t<1$. There the equation is

\[
L_0u+iB(t)u=0,\qquad
L_0=-[t(1-t^4)\partial_t]'+3t^3,\qquad
B=K^2t-\frac{W^2t^5}{1-t^4}.
\tag{18}
\]

If $d_0=0$, both endpoint energy boundary terms vanish. The real part of the Green identity is the strictly positive form of $L_0$, forcing the incoming solution to vanish, a contradiction.

Normalize $u(t)=h(e^{i\pi/4}t)/d_0=\log t+C+o(1)$, so $C=H+i\pi/4$. The real zero-parameter comparison is

\[
u_0(t)=-\frac{\pi\sqrt2}{4}
{}_2F_1\left(\frac14,\frac34;1;1-t^4\right)
=\log t-\frac32\log2+o(1).
\tag{19}
\]

The constant follows from the zero-balanced logarithmic connection formula, [DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10). For $v=u-u_0$, define the finite positive form

\[
Q_0[v]=\int_0^1\left[t(1-t^4)|v'|^2+3t^3|v|^2\right]dt.
\]

The cutoff Green identity and the Wronskian with $u_0$ give the exact relation

\[
\boxed{
H+\frac32\log2+\frac{i\pi}{4}
=Q_0[u-u_0]+i\int_0^1B(t)|u(t)|^2dt.}
\tag{20}
\]

For example, integration of the Wronskian gives $C+(3/2)\log2=i\int B u_0u$, and the real part of $L_0v=-iBu$ gives its real part as $Q_0[v]$. The imaginary part follows from the finite imaginary part of the origin boundary term. The incoming Frobenius exponent has positive real part, making the horizon contributions vanish and all displayed weighted integrals converge.

Thus $\operatorname{Re}H\geq-(3/2)\log2$. However, $B$ changes sign at $t=r_t(s)$, so this identity does not establish a fixed sign of $\operatorname{Im}H$ for general $W,K>0$, nor separation from the parameter-dependent real point $H_\infty$. At $K=0$ it does imply $\operatorname{Im}H< -\pi/4$ and the special bound $|\mathcal G_{\rm odd}|\leq\pi/a^2$. That special case is not a replacement for the momentum-dependent task. The useful general bound is instead the finite-anchor passive cone and positive transfer in (1).

## Scope

The current identity, impedance bound, and explicit tail estimate concern the actual paired-horizon difference at the canonical wall. They control its globally normalized numerator through an exact Robin fractional-linear map. They do not assert that this entire reflection-odd response is the selected future one-bounce term. The continuation of this bound into a frequency neighborhood, its differentiated version, the matched identification of the leading bounce, and the formal eight-derivative insertion remain additional steps. No all-order or finite-rank statement is inferred. These are new exploration derivations pending separate review.
