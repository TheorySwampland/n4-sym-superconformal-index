# Folded boundary inverse and physical endpoint compatibility

Date: 2026-10-23. Batch 26. The physical positive-tilt contact term changes the folded complex force equation by an explicit diagonal term. Its nonconstant folded operator has a uniformly bounded inverse at every original regulator $\delta_N=\beta/N^2$. This gives an exact uniqueness statement for the stationary triangular density on the two fixed period branches.

The actual full-tail homotopy fails a separate, explicit compatibility condition on that fixed support. An Arb enclosure gives the nonzero projection

$$
\mathcal M_0
=0.054224725842634180096997
+1.152333249428247054839126i,
\tag{1}
$$

with each component error below $9\times10^{-25}$. A uniform derivative enclosure proves $\operatorname{Im}\mathcal M_{\delta_N}>1.13$ for every $N\ge10$. Consequently no stationary family for the homotopy at $\tau<1$ can remain on the same two period branches and converge in $L^2$ to the triangle as $\tau\uparrow1$. Endpoint or boundary-current motion is necessary, even though the completed nonconstant folded inverse is well conditioned.

This is a continuum boundary-value theorem with the actual physical coefficients. It is not a finite-rank stationary approximation, a contour participation theorem, or a signed coefficient bound. The deductions await independent review. The [script](finite-beta-folded-boundary-response-26.py) and [data](finite-beta-folded-boundary-response-26.json) certify the explicit scalar projection and its uniform regulator bound; the operator statements are proved below.

The [boundary-force calculation](finite-beta-triangular-boundary-force-26.md) supplies the contact prescription. The [exact affine pair form](finite-beta-affine-pair-normal-form.md) and [folded multiplier](finite-beta-triangular-folded-hessian.md) supply its complete physical coefficients. The new [source-domain continuation](finite-beta-full-source-gaussian-domain.md) supplies the actual homotopy whose compatibility is tested.

## Full boundary operator

Keep

$$
\beta=\pi/\sqrt{15},\qquad
L=\log p=-\beta-i\pi/5,\qquad
t=\zeta e^{-\delta},\qquad
v=p\zeta^2e^{\delta/2},\qquad \zeta=e^{2\pi i/5}.
$$

Let $W_\delta$ be the complete unordered pair factor and set

$$
F_\delta(s)=\partial_s\log W_\delta(p^s),\qquad
D_\delta(s)=\partial_s\log R_\delta(p^s).
$$

The logarithmic derivatives have no branch ambiguity. The exact period identities give

$$
F_\delta(s+1)-F_\delta(s)=D_\delta(s),\qquad
D_\delta(s+1)=D_\delta(s),\qquad
\int_0^1D_\delta(s)\,ds=2\pi i.
\tag{2}
$$

All vector zeros on the period line have multiplicity two. The positive-tilt boundary distribution is, on the pair-difference interval $(-2,2)$,

$$
F_{\delta,+}(s)
=\operatorname{PV}F_\delta(s)
-2\pi i\{\delta_{\rm D}(s-1)-\delta_{\rm D}(s+1)\}.
\tag{3}
$$

The diagonal at $s=0$ retains its ordinary principal value. Here $\delta_{\rm D}$ is a Dirac distribution, distinct from the physical regulator. Equation (3), including its sign, is the boundary limit selected by $\operatorname{Im}(b/b_\triangle)>0$; it follows from the double vector zeros rather than a choice of a modulus action.

Write a density on $-1<s<1$ using the two period branches:

$$
f_0(x)=\mu(x),\qquad f_{-1}(x)=\mu(x-1),\qquad
\rho=f_0+f_{-1},\qquad \kappa=-f_{-1},\qquad 0<x<1.
\tag{4}
$$

Thus $f_0=\rho+\kappa$. Define

$$
(\mathsf K_\delta\rho)(x)
=\operatorname{PV}\int_0^1F_\delta(x-y)\rho(y)\,dy,\qquad
\mathsf A_\delta=I-\frac{D_\delta*}{2\pi i},
\tag{5}
$$

where the second convolution is periodic. For $L^2$ densities, the first operator is bounded: subtract $2\pi\cot(\pi s)$ from $F_\delta(s)$ on $[-1,1]$ to remove every vector pole, leaving a smooth kernel; the periodic cotangent convolution is the ordinary bounded Fourier Hilbert transform.

Let $H_0(x)$ and $H_{-1}(x)$ be the full boundary forces at $x$ and $x-1$. Substituting (3) into the two branch integrals gives exactly

$$
\boxed{
\begin{aligned}
H_0&=\mathsf K_\delta\rho+2\pi i\mathsf A_\delta\kappa,\\
H_{-1}&=\mathsf K_\delta\rho
+2\pi i\mathsf A_\delta(\rho+\kappa),\\
H_0-H_{-1}&=-2\pi i\mathsf A_\delta\rho.
\end{aligned}}
\tag{6}
$$

For example, at $d=x-y\in(-1,1)$,

$$
F_{\delta,+}(d+1)
=\operatorname{PV}F_\delta(d)+D_\delta(d)-2\pi i\delta_{\rm D}(d),
$$

while the negative shift has the opposite contact sign. These terms generate the diagonal part of $\mathsf A_\delta$. Omitting them recovers a different operator.

## Uniform nonconstant inverse

Use the modular data of the exact pair form:

$$
Q=e^{-2\pi i/\tau_{\rm e}},\qquad
a_I=e^{-2\pi i\Delta_I/\tau_{\rm e}},\qquad
b_I=Q/a_I,\qquad
C_m=\frac{\sum_Ia_I^m-\sum_Ib_I^m}{m(1-Q^m)},
\tag{7}
$$

where $\tau_{\rm e}=-1/10+i/(2\sqrt{15})$ is the elliptic period parameter, distinct from the source coupling below. The modular multiplier is

$$
R_\delta(p^s)=-e^{2\pi is}
\exp\left[\sum_{m\ge1}C_m(e^{2\pi ims}-e^{-2\pi ims})\right].
$$

Consequently

$$
\frac{D_\delta(s)}{2\pi i}
=1+\sum_{m\ge1}mC_m(e^{2\pi ims}+e^{-2\pi ims}).
\tag{8}
$$

The constant Fourier mode of $\mathsf A_\delta$ is zero. Its other multipliers are

$$
\boxed{\quad
\mathsf A_\delta e^{2\pi ims}=(1-|m|C_{|m|})e^{2\pi ims},
\qquad m\ne0.
\quad}
\tag{9}
$$

Let $\epsilon=e^{-\pi\sqrt{15}/2}$. On $0\le\delta\le\beta/4$, the exact coefficient moduli obey

$$
|Q|=\epsilon^5,\quad
|a_1|\le\epsilon,\quad
|a_2|=|a_3|\le2\epsilon^2,\quad
|b_1|\le3\epsilon^4,\quad
|b_2|=|b_3|\le\epsilon^3.
\tag{10}
$$

The inequalities use $e^{15\beta/32}<2$ and $e^{15\beta/16}<3$. Also $\epsilon<1/400$. If the six upper bounds in (10) are $r_j$, the offconstant kernel in (8) has

$$
\kappa_\delta
:=2\sum_{m\ge1}|mC_m|
\le\frac{2}{1-\epsilon^5}\sum_{j=1}^6\frac{r_j}{1-r_j}
<0.005063.
\tag{11}
$$

The saved rational majorant replaces $\epsilon$ by $1/400$ and gives $0.005062594687706$ as a strict upper bound. Its smallness is a property of the complete modular source; no physical Fourier mode has been deleted.

On the mean-zero subspace of any $L^p(0,1)$, $1\le p\le\infty$, write $\mathsf A_\delta=I-\mathsf T_\delta$. Young's inequality and (11) give the convergent Neumann inverse

$$
\boxed{\quad
\mathsf A_\delta^{-1}
=\sum_{j\ge0}\mathsf T_\delta^j,\qquad
\|\mathsf A_\delta^{-1}\|\le\frac1{1-\kappa_\delta}<1.00509.
\quad}
\tag{12}
$$

This bound is uniform for every original $\delta_N$, $N\ge2$. It controls the completed complex folded force difference. It does not contradict the indefinite real Hessian in the earlier folded-Hessian note; the imaginary contact term in (3) was absent from that real-energy conclusion.

## Triangular uniqueness on fixed support

Suppose a normalized $L^2$ density on the two period branches has zero full boundary force. Then (6), (9) imply that $\rho$ is constant, and normalization fixes $\rho=1$. The boundary-force theorem gives the triangular solution

$$
\rho_\triangle=1,\qquad \kappa_\triangle=-x.
$$

Subtracting its first equation in (6) from that of any other stationary density gives $\mathsf A_\delta(\kappa+x)=0$. Therefore

$$
\kappa=-x+C,\qquad
f_0(x)=1-x+C,\qquad f_{-1}(x)=x-C.
\tag{13}
$$

Reflection symmetry forces $C=0$. Alternatively, if both branch densities are real and nonnegative, their behavior at $x=0$ and $x=1$ forces $C=0$. Thus the triangle is the unique reflection-symmetric stationary $L^2$ density in this fixed two-branch class. The conclusion uses the correct vector-zero prescription and every physical source mode.

More generally, for imposed forces $q_0,q_{-1}$, equation (6) requires

$$
\mathsf A_\delta\rho=-\frac{q_0-q_{-1}}{2\pi i}.
$$

Its first compatibility condition is

$$
\boxed{\quad \int_0^1(q_0-q_{-1})\,dx=0.\quad}
\tag{14}
$$

If this holds, the mean-zero folded response is solved by (12). The remaining lift equation has its own constant-mode compatibility. A bounded nonconstant inverse cannot repair a failed constant-mode condition.

## Actual homotopy forcing

The physical first two source coefficients are

$$
a_m(\delta)=\frac{1-t^m}{m}
\frac{(v^m-p^m)(2-v^m-p^m)}{(1-p^m)^2},\qquad m=1,2.
\tag{15}
$$

They are unrelated to the modular $a_I$ in (7). Define the complete two-mode pair logarithmic force

$$
F_{12,\delta}(s)=
\partial_s\left[
\log S_t(p^s)+\sum_{m=1}^2a_m(p^{ms}+p^{-ms})
\right],
$$
$$
S_t(x)=\frac{(1-x)(1-x^{-1})}{(1-tx)(1-t/x)}.
\tag{16}
$$

It has only the ordinary vector pole at $s=0$ on the real difference interval. Scaling every physical source mode $m\ge3$ together by $\tau$ gives exactly the boundary force family

$$
F_{\tau,\delta}
=\tau F_{\delta,+}+(1-\tau)F_{12,\delta}.
\tag{17}
$$

Thus it is the same source homotopy as in the new Gaussian-domain note after the two auxiliary fields have been eliminated, with its complete higher source retained.

Let $T(s)=1-|s|$ on $[-1,1]$ and zero elsewhere, and set

$$
B_\delta=F_{12,\delta}*T,\qquad
\mathcal M_\delta=\int_0^1B_\delta(s)\,ds.
\tag{18}
$$

For the projection

$$
\mathcal P H=\int_0^1[H(x)-H(x-1)]\,dx,
\tag{19}
$$

equation (6) gives $\mathcal P(F_{\delta,+}*\mu)=0$ for every admissible density on the two fixed branches. By oddness, $\mathcal P B_\delta=2\mathcal M_\delta$. Hence a regular perturbation of $T$ in (17) must satisfy $\mathcal M_\delta=0$ at leading order.

The statement is stronger than a formal failure of linear response. Let $\mu_\tau$ be normalized stationary $L^2$ densities for (17) on these fixed branches, with $\tau<1$. Applying (19) gives

$$
\mathcal P(F_{12,\delta}*\mu_\tau)=0
\tag{20}
$$

exactly. This is a bounded linear functional of $\mu_\tau$. Indeed, if $\ell_{12,\delta}'=F_{12,\delta}$ is the even logarithmic potential, its kernel is

$$
Q_\delta(y)=
\ell_{12,\delta}(1-y)+\ell_{12,\delta}(-1-y)-2\ell_{12,\delta}(-y).
\tag{21}
$$

It has only integrable logarithmic singularities and belongs to $L^2(-1,1)$, uniformly on a small regulator interval. Any additive logarithmic constant cancels. Consequently $\mu_\tau\to T$ in $L^2$ would imply $0=2\mathcal M_\delta$. The nonzero certificate below rules this out, including joint sequences $\delta=\delta_N$ and $\tau_N\uparrow1$ for which the same fixed-support $L^2$ convergence is asserted.

## Certified physical projection

Let

$$
F_{{\rm s},\delta}(d)
=L\left[
\coth\frac{Ld}{2}
+\frac{tp^d}{1-tp^d}
-\frac{tp^{-d}}{1-tp^{-d}}
\right],\qquad
M_m^\triangle=
\left[\frac{2\sinh(mL/2)}{mL}\right]^2.
\tag{22}
$$

Directly integrating the triangular convolution in (18) gives the one-dimensional formula

$$
\boxed{
\begin{aligned}
\mathcal M_\delta={}&
\int_0^1\left(2d-\frac32d^2\right)F_{{\rm s},\delta}(d)\,dd\\
&+\frac12\int_1^2(2-d)^2F_{{\rm s},\delta}(d)\,dd\\
&+\sum_{m=1}^2 2a_mM_m^\triangle[\cosh(mL)-1].
\end{aligned}}
\tag{23}
$$

To obtain the scalar weight, integrate $\int_0^1ds\,T(s-d)$ first and combine the negative-$d$ part using oddness of $F_{{\rm s},\delta}$. The weights become $2d-3d^2/2$ on $(0,1)$ and $(2-d)^2/2$ on $(1,2)$. Their zero at $d=0$ removes the scalar pole.

The implementation evaluates the removable product through

$$
dL\coth(Ld/2)
=\frac{2\cosh(Ld/2)}{\operatorname{sinc}(iLd/2)}.
\tag{24}
$$

Thus Arb's analytic integration sees a meromorphic expression with the diagonal singularity removed. At $\delta=0$, the two contributions to (23) are enclosed by

$$
\begin{aligned}
\mathcal M_{{\rm scalar},0}
&=2.466198919177685251964097
-0.401598847696356834282681i,\\
\mathcal M_{{\rm source},0}
&=-2.411974193335051071867100
+1.553932097124603889121807i.
\end{aligned}
\tag{25}
$$

Their certified component radii are recorded in the data, giving (1).

The regulator is retained by a separate uniform derivative enclosure. The exact derivatives used are

$$
\partial_\delta F_{{\rm s},\delta}(d)
=L\left[
-\frac{tp^d}{(1-tp^d)^2}
+\frac{tp^{-d}}{(1-tp^{-d})^2}
\right],
$$
$$
\partial_\delta a_m
=\frac{t^m(v^m-p^m)(2-v^m-p^m)
+(1-t^m)v^m(1-v^m)}{(1-p^m)^2}.
\tag{26}
$$

Using a real interval for $0\le\delta\le0.01$, the script encloses the derivative of each integrand pointwise on $256$ dyadic subintervals of each unit integration interval. Summing width times the interval enclosure is a rigorous Riemann bound. It gives

$$
\sup_{0\le\delta\le0.01}|\mathcal M_\delta'|
<1.844451<2.
\tag{27}
$$

Therefore

$$
\boxed{\quad
\operatorname{Im}\mathcal M_\delta>1.1338887>1.13,
\qquad 0\le\delta\le0.01.
\quad}
\tag{28}
$$

Since $\beta/N^2<0.01$ for $N\ge10$, this is an explicit uniform result on the original regulator sequence.

## Free endpoint and remaining estimate

The failed condition (20) identifies a constant-mode current that must be supplied when the full-tail branch approaches its triangular boundary. It cannot be removed by improving the nonconstant inverse, truncating the higher source, or holding the two period branches fixed. The saved smooth branch moves its endpoint and changes its analytic edge class; that behavior is consistent with this exact obstruction.

Equation (28) does not determine the displacement law. In particular, the square-root opening in the [Chern–Simons endpoint model](finite-beta-critical-endpoint-coordinate.md) still requires the actual affine-source endpoint-period relation and control of the changing density. The triangle's linear edge makes a quadratic endpoint contribution plausible, but that alone does not compute its coefficient or exclude a central boundary layer. The [boundary-force estimate](finite-beta-triangular-boundary-force-26.md) also remains a continuum statement: a microscopic tilt narrower than eigenvalue spacing cannot be replaced by its distributional contact limit without a separate finite-rank estimate.

The next target is a free-endpoint compatibility equation that supplies (28) through the actual boundary current while retaining the full affine source. Its solution would still need a uniform finite-rank connection and signed noncancellation estimate on the physical cycle. No coefficient-envelope conclusion follows from the present continuum inverse.

Run the certificate with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-folded-boundary-response-26.py
~~~
