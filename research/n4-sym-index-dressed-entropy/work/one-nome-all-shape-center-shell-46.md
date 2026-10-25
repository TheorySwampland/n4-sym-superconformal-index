# A full-shape bound on a macroscopic center shell

Date: 2026-10-25. On an explicit admissible conformal-center cycle, a fixed nonzero center interval has exponentially small total variation after integrating over **every** centered shape. At the unchanged physical source $\theta=13/10$, let

$$
c_0=\frac14+\frac i6,\qquad
r_0=\frac{\sqrt{13}}{12},\qquad
\overline\psi=\arctan(2/3),\qquad \delta=10^{-6}.
\tag{1}
$$

Give the center phase the constant value $\overline\psi$ on
$|r-r_0|\le\delta$. This phase plateau embeds smoothly in the complete cycle of [batch 45](one-nome-global-center-transport-45.md), with global circle height below $0.49$ and a global center Jacobian bounded by $600$. On the plateau, all complex centered moments obey the full-action bound

$$
\boxed{\mathscr E_c(\rho)\le-0.02,
\qquad c=re^{i\overline\psi},\quad |r-r_0|\le10^{-6}.}
\tag{2}
$$

Here $\mathscr E_c$ includes the complete physical scalar, linear, quadratic, and Haar terms. It is not a restriction to even densities or real moments. The corresponding actual full-shape shell in the center representation satisfies

$$
\boxed{\operatorname{TV}(\text{center shell})
\le C N^4e^{-0.02N^2},\qquad N\ge3,}
\tag{3}
$$

for a finite constant $C$ independent of $N$. Thus the same bound controls its signed contribution. The remaining center radii are retained; (3) is not a bound for the entire center disk.

The entry was reread in full at baseline `91b79cd`. The finite coefficient calculation, interval input bounds, analytic mode tails, and arithmetic error bounds are recorded in [the certificate script](one-nome-center-interval-certificate-46.py) and [its output](one-nome-center-interval-certificate-46.json). No rank scan, optimization, report edit, or commit was used. The result is new and awaits separate review.

## Full physical quadratic form

Use the exact notation of [the global center calculation](one-nome-global-center-transport-45.md). For $P_1(w)=0$, put $X_k=P_k(w)/\sqrt{k}$, $k\ge2$. The complete center integrand is

$$
\log\Phi(c,c;w)
=-2\log(1-c^2)+N^2S(c)
+N\sum_{k\ge2}L_k(c)(P_k+P_{-k})
+\sum_{k,l\ge2}K_{kl}(c)P_kP_{-l}.
\tag{4}
$$

The scalar and normalized real coefficients are

$$
S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_mc^{2m}}m,
\qquad
\tau_k=\sqrt{k}\operatorname{Re}L_k,
\qquad
\mathsf H_{kl}=\sqrt{kl}\operatorname{Re}K_{kl}.
\tag{5}
$$

For a probability measure on the shape circle with $\rho_1=0$ and finite logarithmic energy, set $y_k=\rho_k/\sqrt{k}$. Its full mean-field functional is

$$
\mathscr E_c(\rho)
=\operatorname{Re}S+2\tau\cdot\operatorname{Re}y
+y^*(\mathsf H-I)y.
\tag{6}
$$

In particular, the imaginary parts of the moments remain in the quadratic form. Once $\mathsf H\le\beta I$ with $\beta<1$,

$$
\mathscr E_c(\rho)
\le\operatorname{Re}S+\frac{\|\tau\|_2^2}{1-\beta}.
\tag{7}
$$

This relaxation maximizes over all complex vectors, so it bounds every admissible Toeplitz moment sequence. It does not use reflection averaging or interpret a negative test-density value as an upper bound. The finite-energy condition is the natural domain of (6); measures with infinite Haar logarithmic energy do not create a larger finite value because the remaining kernels are continuous.

## A physical-factor operator

The source kernel continued from the origin is

$$
F(z)=\sum_{m\ge1}\frac{f_mz^m}{m}
=\sum_{n\ge1}\bigl[\log(1-p^nz)+\log(1-q^nz)\bigr]
$$
$$
\hspace{8mm}+3\sum_{a,b\ge0}
\bigl[\log(1-\xi^2p^aq^bz)-\log(1-\xi p^aq^bz)\bigr].
\tag{8}
$$

Retain each physical factor $A$ in (8), with its displayed multiplicity. Let

$$
M_c(u)=\frac{u+c}{1+cu},\qquad
T_A(u)=M_{-c}(A M_c(u)).
$$

Writing

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2},
$$

gives

$$
\boxed{T_A(u)=-d_A+\frac{t_Au}{1+d_Au}.}
\tag{9}
$$

Strict nesting of $A\Gamma_y$ inside $\Gamma_y$, proved in batch 45, makes $T_A$ a univalent holomorphic self-map of the unit disk. Its image is a disk with center, radius, and outer radius

$$
z_A=-d_A-\frac{t_A\overline d_A}{1-|d_A|^2},\qquad
R_A=\frac{|t_A|}{1-|d_A|^2},\qquad q_A=|z_A|+R_A<1.
\tag{10}
$$

On the Dirichlet space modulo constants define

$$
(\mathsf D_A)_{kl}
=\sqrt{\frac{k}{l}}[u^k]T_A(u)^l,\qquad k,l\ge1.
\tag{11}
$$

Changing variables by the univalent map in the area formula proves $\|\mathsf D_A\|\le1$. The mixed coefficient of $\log(1-A M_c(u)M_c(v))$ is $-\mathsf D_A$ in the normalized basis. The useful finite formula is

$$
\boxed{
(\mathsf D_A)_{kl}
=\sqrt{kl}\sum_{n=1}^{\min(k,l)}
\frac{t_A^n}{n}
\binom{k-1}{n-1}\binom{l-1}{n-1}
(-d_A)^{k+l-2n}.
}
\tag{12}
$$

It also shows that $\mathsf D_A$ is complex symmetric. Consequently the complete normalized quadratic operator is

$$
\mathsf K
=-\sum_{n\ge1}(\mathsf D_{p^n}+\mathsf D_{q^n})
+3\sum_{a,b\ge0}(\mathsf D_{\xi p^aq^b}-\mathsf D_{\xi^2p^aq^b}).
\tag{13}
$$

The centered operator removes its first row and column, and $\mathsf H$ is its Hermitian real part. This representation uses the nested physical factors directly. It does not take an operator-norm absolute sum of the original $f_m$ expansion outside that expansion's annulus.

## Full compression tail

The squared norm of column $l$ in (11) has the exact area representation

$$
\sum_{k\ge1}|(\mathsf D_A)_{kl}|^2
=\frac l\pi\int_{T_A(\mathbb D)}|z|^{2l-2}\,d^2z.
$$

Since the image lies inside $|z|\le q_A$ and has area $\pi R_A^2$,

$$
\sum_{k\ge1}|(\mathsf D_A)_{kl}|^2
\le\min\{q_A^{2l},\ lR_A^2q_A^{2l-2}\}.
\tag{14}
$$

Let $P_J$ project onto the first $J$ moments. Complex symmetry makes the row and column tails equal. Summing (14) therefore gives

$$
\boxed{
\|\mathsf D_A-P_J\mathsf D_AP_J\|
\le2\min\left\{
\frac{q_A^{J+1}}{\sqrt{1-q_A^2}},\quad
\frac{R_Aq_A^J\sqrt{J+1-Jq_A^2}}{1-q_A^2}
\right\}.
}
\tag{15}
$$

The second expression retains the small size of $A$. Without it, summing an infinite tail of factors whose image centers tend to $-c$ would be unnecessarily divergent. Similarly,

$$
\|\mathsf D_A\|\le\frac{R_A}{1-q_A^2}.
\tag{16}
$$

For all omitted factors $|A|\le a_*$, elementary bounds in (9)--(10) give $R_A\le C_R|A|$ and $q_A\le q_*<1$. Thus their entire operator contribution is bounded by
$C_R(1-q_*^2)^{-1}\sum |m_A A|$, where $m_A$ is the multiplicity in (13). Every remaining sum is geometric in $|p|$ and $|q|$.

The computation includes $p^n$ through $n=150$, $q^n$ through $n=3$, and both chiral families for $0\le a\le150$, $0\le b\le3$. Each factor uses an adaptive compression order at most $128$. Formula (15) bounds the full omitted moment space for each factor; (16) bounds every omitted physical factor. The full physical bath is therefore present in the final enclosure.

## Linear and scalar control

For one log factor in (8), its contribution to $L_k$ is

$$
\frac{(-1)^{k+1}}{k}(d_A^k-c^k),
\tag{17}
$$

multiplied by that log factor's multiplicity. The measure term contributes $(-1)^kc^k/k$. The calculation encloses the first $48$ linear coefficients by interval arithmetic. The remaining coefficients have geometric norm bounds, for example

$$
\left(\sum_{k>J}\frac{|d|^{2k}}k\right)^{1/2}
\le\frac{|d|^{J+1}}{\sqrt{(J+1)(1-|d|^2)}}.
$$

For omitted small physical factors use

$$
|d_A-c|\le\frac{|c|\,|A|(1+|c|^2)}{1-|A||c|^2},
\qquad |d_A^k-c^k|\le k|d_A-c|\max(|d_A|,|c|)^{k-1}.
\tag{18}
$$

This controls their complete linear norm by a constant times the same geometric factor sum. The scalar $S$ uses the rapidly convergent original source series at $c^2$, through $m=100$, with an explicit geometric remainder.

## Numerical enclosure and an actual interval

The input nome, all factor parameters, and the scalar and linear calculations use 90-digit interval arithmetic. Formula (12) is evaluated as $V\operatorname{diag}(t_A^n/n)V^{\mathsf T}$, with a recorded componentwise roundoff bound. The calculation uses the standard IEEE floating-point forward-error model: a complex dot product of length $J$ is bounded by $\gamma_{8J+8}$ times its absolute product sum, where $\gamma_n=nu/(1-nu)$ and $u=2^{-53}$. Interval-to-float input errors are checked before these bounds are applied. No overflow or underflow is used in this finite calculation. The final eigendecomposition is enclosed through reconstruction and orthogonality residual bounds, rather than treating its reported eigenvalue as exact.

The resulting point enclosure is:

| Quantity at $c_0$ | Certified upper bound |
| --- | ---: |
| Top eigenvalue of the finite real matrix | $0.417253$ |
| Matrix arithmetic error | $0.000000788$ |
| Full moment-compression error | $0.156014$ |
| Omitted physical-factor operator error | $0.000395$ |
| $\lambda_{\max}(\mathsf H)$ | $0.573662$ |
| $\|\tau\|_2$ | $0.427533$ |
| $\operatorname{Re}S$ | $-0.4773158$ |

These errors include all indices above $128$, rather than assuming that a finite principal matrix captures the operator norm.

To control a nonzero interval, use the complex disk $|c-c_0|\le0.005$. Throughout this disk its circle height is below $0.378666$, strictly inside the full nesting domain. The certificate bounds the analytic operator, linear vector, and scalar by

$$
M_K<60.289,\qquad M_L<30.757,\qquad M_S<0.776.
\tag{19}
$$

For $\mathsf K$, the contraction bound for each large factor and the small-factor estimate (16) give $M_K$. For the linear vector, the generating function is

$$
-\log(1+cu)+F(cM_c(u)).
$$

On $|u|=1.1$, its source argument stays strictly inside the original absolute-convergence disk. A scalar Cauchy bound and the sum $\sum_{k\ge2}k(1.1)^{-2k}$ give $M_L$. The scalar source series gives $M_S$.

The Banach-valued Cauchy estimate consequently bounds a variation over $|c-c_0|\le\delta$ by

$$
M\frac{\delta}{0.005-\delta}.
\tag{20}
$$

This is an analytic interval extension, not a grid of sampled radii. Since $c=re^{i\overline\psi}$ implies $|c-c_0|=|r-r_0|$, the final interval enclosure is

$$
\boxed{
\mathsf H\le0.586I,\qquad
\|\tau\|_2<0.434,\qquad
\operatorname{Re}S<-0.4771.
}
\tag{21}
$$

Substitution into (7) gives

$$
\mathscr E_c(\rho)
<-0.4771+\frac{0.434^2}{1-0.586}
<-0.022<-0.02.
\tag{22}
$$

The unrounded output gives an upper bound below $-0.02316$. The weaker displayed constant $-0.02$ leaves a visible margin.

## From all shapes to the actual finite-rank shell

For completeness, the centered-shape Gaussian estimate extends from a diagonal bath to the positive part
$B=\mathsf H_+$. On the compact interval above, $B$ is positive trace class, $\|B\|<0.586$, and the relevant weighted coefficient sums are uniformly finite. The trace-class point is essential: replacing $B$ by $0.586I$ would give an infinite determinant and is used only for the resolvent bound in (22).

Here is a direct regularity justification. The nested factor kernel is analytic on a uniformly larger bidisk on any compact interior $c$-set. Its normalized matrix entries therefore have a bound of the form
$|\mathsf H_{kl}|\le A\sqrt{kl}\,R^{-k-l}$ with $R>1$. Functional calculus and Cauchy--Schwarz give

$$
0\le B_{kk}\le\|\mathsf H e_k\|,
\qquad |B_{kl}|\le\sqrt{B_{kk}B_{ll}}.
$$

Thus $B$ also has sufficient weighted summability, even though taking its positive part need not preserve the original analytic entry formula. In particular,

$$
D_B=\sum_{k,l\ge2}|B_{kl}|
\left(\sqrt{k/l}+\sqrt{l/k}\right)<\infty,
\qquad D_\tau=\sum_{k\ge2}\sqrt{k}|\tau_k|<\infty
\tag{23}
$$

uniformly on the interval.

For the probability CUE measure, the Schur/Cauchy single-trace inequality followed by a positive Gaussian integral gives

$$
\mathbb E_{\mu_N}
e^{X^*BX+2N\operatorname{Re}(\tau^*X)}
\le\det(I-B)^{-1}
e^{N^2\tau^*(I-B)^{-1}\tau}.
\tag{24}
$$

Finite truncation proves this first; the trace and weighted bounds justify the limit. The determinant is uniformly finite since
$\det(I-B)^{-1}\le\exp[\operatorname{Tr}B/(1-0.586)]$.

To transfer (24) to the exact centered measure $\sigma_N$, apply the positive conformal-center identity of batch 44 and restrict its auxiliary physical center to

$$
|a|\le\frac{1}{4N^2(1+D_B+2D_\tau)}.
$$

The physical circle automorphism changes $P_k/\sqrt{k}$ by at most
$2N\sqrt{k}|a|/(1-|a|)$. Hence the entire quadratic plus $N$-linear exponent changes by at most one on this disk. The remaining positive center weight is at least $e^{-2}$. Its area then gives

$$
\int e^{X^*BX+2N\operatorname{Re}(\tau^*X)}\,d\sigma_N
\le\frac{16e^3}{\pi}N^4(1+D_B+2D_\tau)^2
\det(I-B)^{-1}
e^{N^2\tau^*(I-B)^{-1}\tau}.
\tag{25}
$$

All quantities preceding the final exponential are uniformly bounded apart from $N^4$. Combining (4), $\mathsf H\le B$, and (22) proves a uniform bound for the absolute full-shape integral. The extra factor $|1-c^2|^{-2}$ stays bounded. On the phase plateau the exact center Jacobian has modulus $r$, since $\psi'=0$. Integrating it over the full angular variable and the interval in (1) proves (3). The common rotation and both collective first-mode directions have been included.

## One smooth global cycle

Let $\psi_{45}(r)$ be the explicit global phase of batch 45 with height cap $Y=0.49$. Define a smooth step by

$$
\eta(t)=\begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
\qquad
\mathfrak s(t)=\frac{\eta(t)}{\eta(t)+\eta(1-t)}.
$$

Take $a=10^{-6}$, $b=10^{-4}$, and

$$
\chi(r)=1-\mathfrak s\left(\frac{|r-r_0|-a}{b-a}\right),
\qquad
\boxed{\psi_{\rm patch}(r)=(1-\chi(r))\psi_{45}(r)+\chi(r)\overline\psi.}
\tag{26}
$$

The apparent absolute-value corner is inside a region where $\chi=1$, so $\chi$ is $C^\infty$. It equals one on $|r-r_0|\le a$ and zero on $|r-r_0|\ge b$. The elementary estimate $|\mathfrak s'|\le8$ gives $|\chi'|\le8/(b-a)$.

Both phases in (26) have height below $0.49$ on the support: the original one has this property globally, and the constant phase has height below $0.367$ there. The function $\sin\psi$ is increasing for both phases, so every convex interpolation in (26) retains this bound. The global boundary behavior is unchanged, and the exact transport theorem applies to the patched cycle.

There is an explicit global Jacobian bound. Write $s=\sin\psi_0$, $k=4s^2/Y^2$, and $D=(1-r^2)^2+kr^2$ for the original profile. Direct differentiation gives

$$
|\psi_{45}'(r)|
=\frac{sk r(1+r^2)}
{D\sqrt{(1-s^2)(1-r^2)^2+kr^2}}<32.
$$

The certificate verifies $s<0.81$, $\cos\psi_0>0.58$, and $k>2$, which imply this last bound. It also encloses
$0.574<\psi_{45}(r_0)<0.577$ and $0.588<\overline\psi<0.589$.
Thus $|\overline\psi-\psi_{45}|<0.02$ throughout the patch. Consequently

$$
\boxed{
\sup_{0\le r<1}|1+ir\psi_{\rm patch}'(r)|
\le1+32+\frac{8(r_0+10^{-4})\,0.02}{10^{-4}-10^{-6}}
<600.
}
\tag{27}
$$

This allows the shell estimate and any estimate stated for general admissible profiles with an explicit Jacobian bound to refer to one actual cycle. A separate Gaussian determinant calculation for the exact unmodified batch-45 profile is not transferred to (26) by this argument.

The new result is a certified suppression estimate for a fixed macroscopic center shell, with the complete shape integral and every source mode retained. It leaves the remaining center interval and the cancellation between other signed sectors to the continuing global analysis.
