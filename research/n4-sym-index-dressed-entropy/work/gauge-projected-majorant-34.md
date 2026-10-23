# Gauge projection in the positive coefficient bound

Date: 2026-10-23. Batch 34. Keeping the gauge-singlet condition in the boson/exterior-algebra majorant gives an exact positive matrix integral whose large-rank pressure has a circle-measure variational formula. A solved first-moment problem supplies explicit upper certificates without optimizing over fugacity phases or truncating the derivative tower. At the fixed interior point $(4,3,3,0)$ the resulting certified local-rate upper bound is $10.959$. This remains above the prescribed gravitational value $\pi\sqrt{15}/2$, so it does not decide the entropy equality.

## Exact invariant majorant

Keep all four independent chemical potentials in the chamber

$$
\beta_i>0\quad(i=1,2,3),\qquad
\omega_1=\beta_4>0,\qquad
\omega_2=\beta_1+\beta_2+\beta_3-\beta_4>0.
$$

Write $x_i=e^{-\beta_i}$, $p=e^{-\omega_1}$, $q=e^{-\omega_2}$, so $pq=x_1x_2x_3$. Use the exact positive and negative letter series from [the boson/fermion bound](entropy-bound-scan.md):

$$
B=\frac{x_1+x_2+x_3}{(1-p)(1-q)},\qquad
F=\frac{x_1x_2+x_1x_3+x_2x_3}{(1-p)(1-q)}
+\frac p{1-p}+\frac q{1-q}.
\tag{1}
$$

Thus $f=B-F$, with both derivative towers and the vector contribution retained. Put

$$
a_m=B(x^m,p^m,q^m)+(-1)^{m+1}F(x^m,p^m,q^m),
\qquad
g_m=B(x^m,p^m,q^m)+F(x^m,p^m,q^m).
\tag{2}
$$

Form the graded algebra consisting of an adjoint symmetric algebra for every positive letter and an adjoint exterior algebra for every negative letter. Its invariant ordinary character is

$$
Z_N^{\rm inv}(\beta)
=\int_{SU(N)}\exp\!\left[
\sum_{m\ge1}\frac{a_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right]d\mu(U).
\tag{3}
$$

The $(-1)^{m+1}$ in (2) is the exterior-algebra Adams sign. It counts every exterior generator positively in (3). At each four-charge vector, the absolute Euler characteristic is bounded by the ordinary invariant dimension, hence

$$
\boxed{
\sum_a|c_N(a)|e^{-\beta\cdot a}\le Z_N^{\rm inv}(\beta).
}
\tag{4}
$$

The integrand in (3) is strictly positive on the unitary contour. In product form, each root pair contributes $|1-b e^{i\theta}|^{-2}$ for a bosonic letter and $|1+f e^{i\theta}|^2$ for an exterior letter, with positive Cartan factors. This auxiliary algebra is not identified with physical unsigned cohomology. Inequality (4) follows directly from the exact signed index presentation.

## Exact positive pressure

For a probability measure $\mu$ on the eigenvalue circle, write $\mu_m=\int e^{im\theta}\,d\mu(\theta)$ and

$$
\mathcal J(\mu)=\sum_{m\ge1}\frac{|\mu_m|^2}{m}\in[0,\infty].
$$

At every fixed chamber point the $a_m$ decay geometrically. The pressure of (3) is

$$
\boxed{
P_{\rm inv}(\beta)
:=\lim_{N\to\infty}\frac1{N^2}\log Z_N^{\rm inv}(\beta)
=\sup_{\mu}\left\{
\sum_{m\ge1}\frac{a_m|\mu_m|^2}{m}-\mathcal J(\mu)
\right\}.
}
\tag{5}
$$

The $SU(N)$ singlet subtraction contributes a rank-independent logarithm. The upper bound in (5) follows from the Abel-regularized Vandermonde argument in [the Haar bound](canonical-bound.md), with $a_m$ in place of $\operatorname{Re}f_m$ and no fugacity-phase maximization. For the reverse bound, first convolve a finite-energy candidate measure with a Poisson kernel. Its moments become $r^m\mu_m$, so its energy tends to the original energy as $r\uparrow1$. The smoothed density is positive and bounded above and below. Place the $N$ eigenvalues in intervals of width $O(N^{-2})$ about its quantiles. The interval volume and Weyl normalization cost $O(N\log N)$, while the normalized Vandermonde and matter logarithms tend to the displayed energy. This is the same quantile-box argument given explicitly in [the root-energy calculation](root-entropy.md). Taking the supremum proves (5).

The sequence $g_m$ is decreasing and tends to zero, since it evaluates a nonnegative letter series at progressively smaller radii. Thus $a_m\le g_m\le g_1=a_1$. It follows that

$$
\boxed{P_{\rm inv}(\beta)=0\quad\Longleftrightarrow\quad a_1\le1.}
\tag{6}
$$

For the forward implication when $a_1\le1$, every summand $(a_m-1)|\mu_m|^2/m$ is nonpositive and the uniform measure has energy zero. Conversely, if $a_1>1$, the nonnegative density $(1+\cos\theta)/(2\pi)$ has energy $(a_1-1)/4>0. This determines the confinement boundary of the positive invariant majorant exactly; it does not identify a phase boundary of the original signed index.

## Solved first-moment problem

The constrained Haar energy is

$$
\inf_{|\mu_1|=r}\mathcal J(\mu)
=\Psi(r):=
\begin{cases}
r^2,&0\le r\le\tfrac12,\\
\tfrac14-\tfrac12\log\bigl(2(1-r)\bigr),&\tfrac12\le r<1.
\end{cases}
\tag{7}
$$

For $r\le1/2$, the density $(1+2r\cos\theta)/(2\pi)$ attains the obvious lower bound $\mathcal J\ge r^2$. For $r>1/2$, (7) is the Legendre transform of the Gross–Witten one-source pressure

$$
G(t)=\sup_\mu\{t\operatorname{Re}\mu_1-\mathcal J(\mu)\}
=\begin{cases}t^2/4,&0\le t\le1,\\t-\tfrac12\log t-\tfrac34,&t\ge1.
\end{cases}
$$

The maximizing source is $t=[2(1-r)]^{-1}$. Its gapped density is

$$
\rho_t(\theta)=\frac{t}{\pi}\cos\frac\theta2
\sqrt{t^{-1}-\sin^2\frac\theta2},
\qquad |\sin(\theta/2)|\le t^{-1/2},
$$

and zero outside that arc. This supplies the matching constraint value in (7). The one-source solution originates in [Gross–Witten](https://doi.org/10.1103/PhysRevD.21.446); the unperturbed asymptotic is also discussed in [Chen–Xu–Zhao, §1](https://arxiv.org/html/2505.16739v1#S1).

Consequently the double-trace first-mode pressure is explicit:

$$
P_1(a):=\sup_\mu\{a|\mu_1|^2-\mathcal J(\mu)\}
=\begin{cases}
0,&a\le1,\\
a r_a^2-\tfrac14+\tfrac12\log\bigl(2(1-r_a)\bigr),&a>1,
\end{cases}
\tag{8}
$$

where $r_a=(1+\sqrt{1-a^{-1}})/2$. This follows by maximizing $a r^2-\Psi(r)$; no matrix-integral saddle selection is needed for the positive model.

## Explicit pressure certificate

Three elementary relaxations of (5) are useful. First,

$$
P_{\rm inv}\le R_0:=\sum_{m\ge1}\frac{(a_m-1)_+}{m},
\tag{9}
$$

where only finitely many summands survive. Second,

$$
P_{\rm inv}\le R_1:=P_1(a_1)+\sum_{m\ge2}\frac{(a_m)_+}{m}.
\tag{10}
$$

For a sharper certificate, suppose

$$
0\le s<1,\qquad a_m\le s\quad(m\ge2).
\tag{11}
$$

Then

$$
\begin{aligned}
\sum_{m\ge1}\frac{(a_m-1)|\mu_m|^2}{m}
&\le(a_1-s)|\mu_1|^2-(1-s)\mathcal J(\mu),\\
\boxed{P_{\rm inv}}&\boxed{\le R_s:=(1-s)P_1\!\left(\frac{a_1-s}{1-s}\right).}
\end{aligned}
\tag{12}
$$

The entire stable tail has been retained as a fraction of the Haar energy. This avoids bounding every higher moment independently by one.

All the tail conditions can be certified finitely. If $g_{L+1}<1$, every term in (9) beyond $L$ vanishes. Likewise

$$
s=\max\{a_2,\ldots,a_L,g_{L+1},0\}
\tag{13}
$$

is a valid tail upper bound; (12) applies whenever this number is below one. The complete letter functions, rather than a truncation of them, determine every entry in (13).

At balanced angular radii $p=q$, all $a_m$ are nonnegative. For even $m$, this follows from $a_m=f(x^m,p^m,q^m)\ge0$: at fixed product, concavity of $\log(1-e^{-u})$ bounds $\prod_i(1-x_i^m)$ by $(1-r^2)^3$, where $r^6=(x_1x_2x_3)^m$, while $(1-r^2)^3\le(1-r^3)^2$. Hence (10) becomes

$$
R_1=H_{\rm BF}-a_1+P_1(a_1)<H_{\rm BF},
\tag{14}
$$

with $H_{\rm BF}=\sum_m a_m/m$ the unrestricted bound. Thus the first-mode certificate already gives a strict improvement at every such fixed chamber point.

## Four-charge envelope consequence

Let $s_+(\alpha)$ denote the upper local rate in the question. The invariant character inequality (4) gives directly

$$
\boxed{
s_+(\alpha)\le
\inf_{\beta\in K}\{\beta\cdot\alpha+P_{\rm inv}(\beta)\}.
}
\tag{15}
$$

Indeed the absolute coefficient sum in a window is at most $Z_N^{\rm inv}(\beta)\exp[N^2(\beta\cdot\alpha+\epsilon\|\beta\|_1)]$. Take the stated limits and then the infimum. Any of (9), (10), or (12) can replace $P_{\rm inv}$ on the right. The same estimate bounds the lower local rate. No charge equality, specialization cancellation, rank subsequence, or unsigned physical degeneracy is used in (15).

## Fixed interior certificate

Take the exact radii

$$
x_1=\frac58,\qquad x_2=x_3=\frac7{20},\qquad
p=q=\frac7{20}\sqrt{\frac58}.
\tag{16}
$$

Here

$$
a_1=4.368178976340838\ldots,\qquad
s:=a_2=0.449745162204643\ldots,
$$

$$
g_3=0.411381367738112\ldots<s<1.
$$

Monotonicity of $g_m$ proves (11) for this $s$, with no infinite numerical tail. Applying (12) and (15) at $\alpha_*=(4,3,3,0)$ gives the exact upper expression

$$
s_+(\alpha_*)\le
4\log\frac85+6\log\frac{20}7
+(1-a_2)P_1\!\left(\frac{a_1-a_2}{1-a_2}\right)
<10.959.
\tag{17}
$$

The [interval certificate](gauge-projected-certificate-34.py) verifies the comparisons and the final strict inequality using 60-digit interval arithmetic. Its [saved result](gauge-projected-certificate-34.json) encloses the expression between $10.95890261564522711593050066258$ and $10.95890261564522711593050066260$.

The fixed geometric value from [the plateau calculation](geometry.md) is

$$
\widehat s_{\rm dress}(\alpha_*)=\frac{\pi\sqrt{15}}2=6.083668013960418\ldots.
$$

The bound therefore leaves a gap; it is neither a counterexample nor a proof of equality at this point.

## Exploratory comparison

The [new scan](gauge-projected-majorant-34.py) minimizes the best available certificate over symmetric angular radii. It retains the exact scalar factors in $H_{\rm BF}$ and uses finite certified-form tail conditions as above. The numerical minimization itself is not interval-certified. The [saved output](gauge-projected-majorant-34.json) contains twelve new bound comparisons, not finite-rank coefficient tests.

| Charge point or plateau parameter | Geometric entropy | Numerical upper certificate |
| --- | ---: | ---: |
| $(0.1,0.1,0.1,0)$ | 0.194443 | 0.495534 |
| $(1,1,1,0)$ | 2.248410 | 4.288819 |
| $(3,3,3,0)$ | 5.848121 | 10.304794 |
| Plateau $s=1.1$ | 0.345218 | 0.924877 |
| Plateau $s=2$, namely $(4,3,3,0)$ | 6.083668 | 10.958713 |
| Plateau $s=3$ | 17.771532 | 29.211760 |
| Plateau $s=10$ | 252.497875 | 353.142288 |

Here the plateau convention is $q=(s^2-1)/4$, $\alpha=(s^3/2,2qs,2qs,0)$. No tested point has an upper bound below the geometric value. The bounds improve the unrestricted majorant by retaining part of the gauge interaction, but they still forget parity after gauge projection. The remaining gap may include both this parity loss and the relaxation of the exact positive variational problem. A successful contradiction would require (15), or a sharper local estimate, to fall below the prescribed entropy at a fixed point.
