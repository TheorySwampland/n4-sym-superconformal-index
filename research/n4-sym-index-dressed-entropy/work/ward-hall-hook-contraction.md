# Full-fugacity Hall hook contraction

On the Hall axis, the complete hook trace admits a uniform bound for the joint fugacity, Hall-parameter, and hook coefficient norm, with the degree variable $h$ held real. The proof keeps the full hook substitution before estimating its unitary integral; it does not estimate separate Hall–Littlewood length boundaries. The admissible hook radius is proportional to $1-h$, and the resulting norm is at most a constant times the scalar partition function, uniformly for $0<h<1$. The new derivation awaits independent review.

## Norm bound

Set the original tangential parameter $q=0$ and define

$$
c_m=h^m(1-(-z)^m),\qquad
Z_c(h,z)=\prod_{m\geq1}(1-c_m)^{-1},\qquad
\mathcal G=\operatorname{Tr}(\Psi_c\mathsf R_\xi),\qquad
F=\frac{\mathcal G}{(\xi;u)_\infty}.
$$

The complete resummation in [the hook trace note](ward-hook-resummation.md), equation (A2), reads

$$
F(h,z;\xi,u)=Z_c(h,z)\sum_{N\geq0}\xi^N I_N(h,z;u),
\qquad
I_N=\mathbb E_{V\in U(N)}
\exp\!\left[\sum_{m\geq1}\frac{a_m}{m}|\operatorname{Tr}V^m|^2\right],
\qquad
a_m=\frac{u^m-c_m}{1-c_m}.
\tag{1}
$$

For fixed real $h$, use the joint coefficient norm

$$
\|f(h)\|_{\rho,U_0,S}
=\sum_{N,j,b\geq0}\rho^NU_0^jS^b
\left|[\xi^Nu^jz^b]f(h,z;\xi,u)\right|.
$$

Fix $0<\rho<1$, $0\leq U_0<U<1$, and $0<h<1$. Put

$$
T=\frac{(1-U)(1-h)}2,\qquad 0\leq S<T,\qquad
K(U)=\frac1{(U;U)_\infty}.
$$

Then the complete norm satisfies

$$
\boxed{
\|F(h)\|_{\rho,U_0,S}
\leq
\frac{K(U)Z_c(h,S)}
{(1-\rho)\sqrt{1-(U_0/U)^2}\sqrt{1-(S/T)^2}}.
}
\tag{2}
$$

For the raw Ward trace,

$$
\boxed{
\|\mathcal G(h)\|_{\rho,U_0,S}
\leq(-\rho;U_0)_\infty
\frac{K(U)Z_c(h,S)}
{(1-\rho)\sqrt{1-(U_0/U)^2}\sqrt{1-(S/T)^2}}.
}
\tag{3}
$$

All constants are independent of the rank $N$ and of $h$. The hook radius $S$ may vary proportionally to $1-h$ as specified below. Neither norm includes extraction of the $h$ coefficients.

## Scalar comparison

Take $|u|\leq U$ and $|z|\leq T$. For one mode set

$$
r=h^m,\qquad s=U^m,\qquad
\delta=h^m(-z)^m,\qquad b=(h|z|)^m.
$$

Here $c_m=r-\delta$, and $b<1-r$. Subtracting the value at $z=0$ gives

$$
a_m=\frac{u^m-r}{1-r}
+\frac{(1-u^m)\delta}{(1-r)(1-r+\delta)}.
$$

Therefore

$$
\Re a_m
\leq\frac{s-r}{1-r}
+\frac{(1+s)b}{(1-r)(1-r-b)}.
\tag{4}
$$

The right side is at most $s$ whenever

$$
|z|^m
\leq\frac{(1-U^m)(1-h^m)}
{1+U^m+(1-U^m)h^m}.
\tag{5}
$$

The denominator in (5) is at most $2$. Moreover,

$$
T^m=\frac{(1-U)^m(1-h)^m}{2^m}
\leq\frac{(1-U^m)(1-h^m)}2.
$$

Thus (5) holds at every mode, and

$$
\boxed{\Re a_m\leq U^m\quad(m\geq1).}
\tag{6}
$$

This estimate is applied after the signed hook substitution has been combined in $a_m$. In particular, it preserves the cancellation absent from separate spectral-boundary estimates.

The unitary integral in (1) now obeys

$$
|I_N|
\leq\mathbb E_{U(N)}
\exp\!\left[\sum_{m\geq1}\frac{U^m}{m}|\operatorname{Tr}V^m|^2\right]
=\sum_{\ell(\lambda)\leq N}U^{|\lambda|}
=\prod_{j=1}^N(1-U^j)^{-1}
\leq K(U).
\tag{7}
$$

The equality follows directly from the Schur Cauchy identity and Haar orthogonality. It bounds every rank by the same finite constant, rather than introducing a factor exponential in $N^2$.

## Coefficient extraction

For each fixed $N$, the integral $I_N$ is holomorphic in $u,z$ on a neighborhood of the outer torus $|u|=U$, $|z|=T$. Indeed, $h(1+T)<1$, so its mode series converges uniformly there. Applying Parseval to (7), followed by weighted Cauchy–Schwarz, gives

$$
\sum_{j,b\geq0}
|[u^jz^b]I_N|U_0^jS^b
\leq
\frac{K(U)}
{\sqrt{1-(U_0/U)^2}\sqrt{1-(S/T)^2}}.
\tag{8}
$$

The vacuum $Z_c$ has nonnegative $h,z$ coefficients, as proved in [the virtual thermal note](ward-virtual-thermal-obstruction.md). Hence its $z$ coefficient norm at real $h$ is exactly $Z_c(h,S)$. Multiplying (8) by this vacuum norm and summing $\sum_N\rho^N=(1-\rho)^{-1}$ proves (2). Finally,

$$
\|(\xi;u)_\infty\|_{\rho,U_0}=(-\rho;U_0)_\infty,
$$

so submultiplicativity proves (3). This argument establishes absolute convergence of the complete fugacity series in the stated coefficient norm; it is not merely a pointwise bound on a fixed-rank integrand.

Let $\mathcal Z(x)=\prod_{m\geq1}(1-x^m)^{-1}$. For $S=\beta T$ with $0\leq\beta<1$,

$$
Z_c(h,S)
\leq\prod_{m\geq1}\frac1{1-h^m-(hS)^m}
\leq\mathcal Z(h)\mathcal Z\!\left(\frac{hS}{1-h}\right)
\leq\mathcal Z(h)\mathcal Z\!\left(\frac{\beta(1-U)}2\right).
\tag{9}
$$

The middle inequality uses $(1-h)^m\leq1-h^m$. Equations (2)–(3) therefore give a constant multiple of $\mathcal Z(h)$ uniformly for all real $0<h<1$, with $\rho,U_0,U,\beta$ fixed.

## Stronger thermal contraction

When $U<h$, the comparison constant can be replaced by $1$ on the disk

$$
|z|\leq T_*:=\left(1-\frac Uh\right)\frac{1-h}{1+h}.
\tag{10}
$$

In fact, (4) is nonpositive whenever

$$
|z|^m\leq
\frac{(1-(U/h)^m)(1-h^m)}{1+h^m}.
$$

Each factor on the right is nondecreasing in the positive integer $m$. Since $T_*<1$, the $m=1$ condition implies every mode condition. Thus $\Re a_m\leq0$, giving $|I_N|\leq1$ for all $N$. Equations (2)–(3) hold with $K(U)$ replaced by $1$ and any outer hook radius $T\leq T_*$. If $h\geq(1+U)/2$, the simpler choice $T=(1-U)(1-h)/4$ is admissible.

## Remaining degree extraction

The estimate controls the full $\xi,u,z$ Wiener norm, including a nontrivial complex Hall-parameter disk, on a hook radius of order $1-h$. It supplies no coefficient norm in $h$: cancellations between different homogeneous degrees remain inside the evaluated function $F(h)$. Therefore the fixed-degree character estimate is still open. Extending the bound to an appropriate complex-$h$ contour, or finding a replacement that permits degree extraction, is the next necessary step.
