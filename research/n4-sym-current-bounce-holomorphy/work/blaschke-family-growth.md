# Bounded moments and growth of the continued spin kernel

Uniformly bounded spin moments need not bound the continued fixed-twist kernel, even after its beta integral has been performed. The construction below gives exact real signed measures supported in one compact subinterval of \(v\in(1,\infty)\), with every prescribed spin coefficient bounded by one. Their actual continued kernels grow exponentially at the bounce.

This strengthens the variation-only example in [the Hagedorn norm analysis](hagedorn-thermal-norm.md). The effect is not merely a large total variation that disappears when paired with the continuation kernel. It survives that pairing. A diagonal choice of twists then gives a convergent local Euclidean expansion whose termwise continued family series fails even the necessary term-to-zero test at the bounce. This is an analytic example, not physical CFT data, and does not prove that the complete germ lacks another analytic resummation.

## Exact signed measure

For distinct \(x_1,\ldots,x_N\in(0,1)\), define

\[
F_N(z)=\prod_{j=1}^N\frac{z-x_j}{1-x_jz}.
\tag{1}
\]

Each factor obeys

\[
\left|\frac{z-x}{1-xz}\right|^2-1
=\frac{(|z|^2-1)(1-x^2)}{|1-xz|^2}.
\tag{2}
\]

Thus \(|F_N(z)|\leq1\) on the closed unit disk. Its Taylor coefficients are real and have magnitude at most one.

The exact partial-fraction decomposition is

\[
F_N(z)=c_\infty+\sum_{j=1}^N\frac{c_j}{1-x_jz},
\]

\[
c_\infty=\frac{(-1)^N}{\prod_jx_j},
\qquad
c_j=\frac{1-x_j^2}{x_j}
\prod_{\ell\ne j}\frac{1-x_jx_\ell}{x_j-x_\ell}.
\tag{3}
\]

The constant term would represent an atom at \(x=0\). Under \(x=v^{-2}\), that atom is at \(v=\infty\), outside the ordinary measure representation used in [complete inversion](complete-inversion.md). It can be removed without losing the moment bound.

Choose one \(y\in(0,1)\) distinct from every \(x_j\), and put

\[
G_N(z)=h_y(z)F_N(z),
\qquad
h_y(z)=\frac{1-y}{1-yz}.
\tag{4}
\]

Now \(G_N\) is proper rational, vanishes at infinity, and still satisfies \(|G_N(z)|\leq1\) on the unit disk. Its decomposition contains only positive nodes:

\[
G_N(z)=\frac{d_y}{1-yz}
+\sum_{j=1}^N\frac{d_j}{1-x_jz},
\qquad
d_y=(1-y)F_N(1/y),
\qquad
d_j=\frac{1-y}{1-y/x_j}\,c_j.
\tag{5}
\]

Consequently the finite real signed measure

\[
\nu_N=d_y\delta_y+\sum_{j=1}^Nd_j\delta_{x_j}
\]

has generating function and moments

\[
G_N(z)=\int\frac{d\nu_N(x)}{1-zx},
\qquad
m_{N,k}=\int x^k\,d\nu_N(x),
\qquad
\boxed{|m_{N,k}|\leq1\quad(k\geq0).}
\tag{6}
\]

No distributional derivative or endpoint atom is required.

## A compactly supported sequence

For the rest of the construction, take

\[
y=\frac14,
\qquad
x_{N,j}=\frac12+\frac{j}{N^3},
\qquad 1\leq j\leq N,\quad N\geq4.
\tag{7}
\]

All nodes are distinct and belong to \([1/4,9/16]\). They approach \(x_*=1/2\), but remain distinct for every finite \(N\). On every compact subset of \(|z|<1\), \(G_N\to0\) exponentially, because all its Blaschke factors have a common modulus bound strictly below one there. In particular, every fixed moment tends to zero.

By contrast, at \(z_1=-2i\), each factor has modulus greater than one. The limiting repeated factor is

\[
b(z)=\frac{z-1/2}{1-z/2},
\qquad
b(z_1)=-\frac{5+3i}{4}=:B_1,
\qquad
|B_1|=\sqrt{\frac{17}{8}}>1.
\tag{8}
\]

The distinct-node product has the same leading behavior. On a fixed neighborhood of the path \(z=-2it^2\), \(0\leq t\leq1\), neither the factors nor their denominators vanish, and

\[
\sum_{j=1}^N|x_{N,j}-1/2|=O(N^{-1}).
\]

Expanding the logarithm in the node variable therefore gives

\[
G_N(z)=h(z)b(z)^N\left[1+O(N^{-1})\right],
\qquad h(z)=\frac{3/4}{1-z/4},
\tag{9}
\]

uniformly along that path and a sufficiently small complex neighborhood.

## Finite spin cutoff and the actual kernel

Fix any even \(J=J_*\). For every node \(\xi\) of \(\nu_N\), put \(v=\xi^{-1/2}\) and multiply its weight by \(\xi^{-J/2}\). This defines a finite real signed measure \(\mu_N\), supported in the fixed interval

\[
\frac43\leq v\leq2,
\]

with

\[
\int v^{-J-2k}\,d\mu_N(v)=m_{N,k}.
\tag{10}
\]

Thus the finite cutoff weight causes no obstruction, and (6) bounds all the coefficients of an exact fixed-twist family.

Let \(\sigma>4\), set \(a=\sigma/2-1>1\), and use the kernel and prefactor from the complete-family theorem:

\[
S_J(X)=(-1)^{J/2}X^J
\frac{(J+1)+(J-1)X^2}{(1+X^2)^2},
\qquad
K_\sigma=\frac{\pi2^{\sigma-1}}{\sigma-4}
\sin\pi\left(\frac\sigma2-3\right).
\tag{11}
\]

With \(z(t)=-4u^2t^2\), the measure integral is exactly

\[
\int S_J(2ut/v)\,d\mu_N(v)
=(-1)^{J/2}(2ut)^J
\left[(J+1)G_N(z(t))+2z(t)G_N'(z(t))\right].
\tag{12}
\]

Accordingly the actual beta-integrated family contribution is

\[
H_{\sigma,N}(u)
=K_\sigma u^{\sigma-3}(-1)^{J/2}(2u)^J I_{\sigma,N}(u),
\tag{13}
\]

\[
I_{\sigma,N}(u)
=\int_0^1dt\,[t(1-t)]^{a-1}t^J
\left[(J+1)G_N(z(t))+2z(t)G_N'(z(t))\right].
\tag{14}
\]

Every such function is holomorphic for \(\operatorname{Re}u>0\): all kernel poles are on the imaginary \(u\)-axis. The spatial-current response carries the additional fixed factor \(1/3\), which does not affect the argument.

For each fixed \(\sigma,J\), these kernels tend to zero exponentially on compact subsets of \(|u|<1/2\) in the right half-plane. This follows from the local uniform decay of \(G_N\), its derivative bound by Cauchy's formula, and the integrable beta weight in (14).

## Beta integration preserves exponential growth

The derivative in (14) can be removed exactly:

\[
t^J\left[(J+1)G_N(z(t))+2z(t)G_N'(z(t))\right]
=\frac{d}{dt}\left[t^{J+1}G_N(z(t))\right].
\]

Since \(a>1\), both integration-by-parts boundary terms vanish. Hence

\[
\boxed{
I_{\sigma,N}(u)
=(a-1)\int_0^1dt\,
t^{J+a-1}(1-t)^{a-2}(2t-1)G_N(-4u^2t^2).}
\tag{15}
\]

At the bounce \(u_b=(1+i)/2\), define \(B(t)=b(-2it^2)\). Its modulus satisfies

\[
|B(t)|^2=\frac{1/4+4t^4}{1+t^4},
\tag{16}
\]

which increases strictly for \(t>0\). The endpoint \(t=1\) is therefore the unique maximum of the modulus. Its complex logarithmic slope is

\[
q=\left.\frac{d}{dt}\log B(t)\right|_{t=1}
=\frac{15-9i}{17},
\qquad \operatorname{Re}q>0.
\tag{17}
\]

For \(y=1-t\), choose the logarithm continuously near the endpoint and write

\[
\log B(1)-\log B(1-y)=qy+O(y^2).
\]

On a sufficiently short endpoint interval the real part is bounded below by \(cy\), with \(c>0\). The remaining interval is exponentially smaller than \(|B_1|^N\). In the endpoint interval set \(y=s/N\) in (15). The rescaled integrand is dominated by a constant times \(s^{a-2}e^{-cs}\), and converges to \((a-1)h(z_1)s^{a-2}e^{-qs}\). Therefore

\[
\boxed{
I_{\sigma,N}(u_b)
=\Gamma(a)h(-2i)\,
\frac{B_1^N}{(Nq)^{a-1}}
\left[1+O(N^{-1})\right].}
\tag{18}
\]

The power of \(q\) uses its logarithm in the right half-plane. Expanding the analytic endpoint amplitude gives the indicated remainder for fixed \(\sigma,J\). The relative perturbation in (9) contributes the same order: the absolute endpoint integral has the same exponential and polynomial scale as (18).

Its leading coefficient is nonzero. Thus whenever

\[
\sin\pi(\sigma/2-3)\neq0,
\]

equations (13) and (18) give

\[
\boxed{
\lim_{N\to\infty}\frac1N\log|H_{\sigma,N}(u_b)|
=\frac12\log\frac{17}{8}
=0.376885901\ldots.}
\tag{19}
\]

Complex cancellation does not remove the growth. The argument is for fixed nonresonant twist; at an even resonant twist the sine prefactor can vanish and must be retained.

For instance, take the sufficient inversion cutoff \(J=14\) and \(\sigma=5\). Then \(a=3/2\) and the prefactor in (13) is \(1024\pi\), so

\[
H_{5,N}(u_b)
\sim512\pi^{3/2}h(-2i)q^{-1/2}B_1^N N^{-1/2}.
\tag{20}
\]

As a direct check of the endpoint calculation, 40-digit quadrature of (15), divided by its leading expression (18), gives approximately \(0.5752-0.1428i\), \(0.7950-0.0964i\), and \(0.9280-0.0427i\) at \(N=10,30,100\), respectively, for this \(\sigma,J\). The proof of growth is the nonzero limit in (18), rather than a fit to these finite values.

## A diagonal family sum

Choose \(\sigma_j=2j+5\), \(j\geq0\), and keep the common even cutoff \(J=14\). For each fixed \(\sigma_j\), equation (19) allows an integer \(N_j\) large enough that

\[
|H_{\sigma_j,N_j}(u_b)|\geq e^{\sigma_j^2}.
\tag{21}
\]

No uniform two-parameter asymptotic is needed. Assign

\[
T_{J+2k+\sigma_j,J+2k}=m_{N_j,k}.
\]

All these coefficients have magnitude at most one. In the trace normalization of [the current tensor calculation](current-tensor.md), the raw local Euclidean series is

\[
g(r,\eta)=\sum_{j,k\geq0}
m_{N_j,k}\,r^{J+2k+\sigma_j-6}U_{J+2k}(\eta).
\tag{22}
\]

For real Euclidean angle \(-1\leq\eta\leq1\), \(|U_\ell(\eta)|\leq\ell+1\). It follows that \(r^6g\) converges absolutely and uniformly for \(0\leq r\leq r_0<1\), since

\[
\sum_{j,k\geq0}r^{J+2k+2j+5}(J+2k+1)
=\frac{r^{J+5}}{1-r^2}
\left[\frac{J+1}{1-r^2}+\frac{2r^2}{(1-r^2)^2}\right].
\tag{23}
\]

The initial retarded family sum also converges normally for \(|u|<1/2\) in the right half-plane. There \(|z(t)|<1\), and (6) bounds \(G_N\) and its derivative uniformly on smaller disks. Applying the beta integral gives a bound of order \(C_u\sigma^{-3/2}|u|^\sigma\), independent of \(N_j\).

At \(u_b\), however, the continued family terms in (21) do not tend to zero. Thus the local coefficient estimate and the small initial retarded germ do not authorize interchange of the family sum with continuation. There is only one family per chosen twist, so a favorable family-counting rate does not repair this failure.

No KMS identity, reflection-positive four-dimensional current realization, or physical thermal OPE is imposed on (22). Nor does divergence of its termwise continuation rule out an analytically resummed continuation of the complete germ. The conclusion is precisely the failure of the proposed inference from bounded coefficients to a normally convergent continued-family sum.

## A sufficient distribution norm

Total variation is sufficient but stronger than necessary. Fix a nonnegative integer \(r\), and for a signed measure or finite-order distribution on \([0,1]\), define

\[
\|\nu\|_{-r}
=\sup_{\|f\|_{C^r([0,1])}\leq1}|\langle\nu,f\rangle|.
\tag{24}
\]

For \(u\) in a compact \(K\Subset\{\operatorname{Re}u>0\}\), all the \(x\)-derivatives through order \(r\) of

\[
\frac{(J+1)-(J-1)z(t)x}{(1-z(t)x)^2},
\qquad z(t)=-4u^2t^2,
\tag{25}
\]

are bounded uniformly in \(x,t\in[0,1]\). Its poles cannot meet that real interval. Pairing (25) with \(\nu_\sigma\), and using the beta integral as in the earlier large-twist estimate, gives

\[
\boxed{
\sup_{u\in K}|H_\sigma(u)|
\leq C_{K,J,r}\,\|\nu_\sigma\|_{-r}\,
\sigma^{-3/2}\left(\max_{u\in K}|u|\right)^\sigma.}
\tag{26}
\]

Thus the complete-family criterion remains valid with \(M_\sigma\) replaced by a common finite-order norm \(\|\nu_\sigma\|_{-r}\), summed over all families. The derivative order must be fixed, or its growing kernel constants must be included. A fixed negative Sobolev norm gives the analogous statement by duality; for example finite measures act on \(H^s([0,1])\) when \(s>1/2\), and the rational test functions in (25) have uniformly bounded \(H^s\) norms on each such compact.

This handles the earlier close-atom example \(A(\delta_{x+1/A}-\delta_x)\), whose norm (24) at \(r=1\) is bounded independently of \(A\). The new Blaschke sequence is different: the test function \((1+2ix)^{-1}\) has a fixed finite \(C^r\) norm for every fixed \(r\), while its pairing is \(G_N(-2i)\), which grows exponentially. Hence these measures have exponentially growing norms (24) for every fixed derivative order. A finite-order distribution bound is a genuine additional estimate, not a consequence of bounded moments.

## A sufficient analytic functional norm

One can require only the analytic tests actually needed for continuation. Choose a bounded complex neighborhood \(U\) of \([0,1]\) avoiding the poles of (25) for \(u\in K\) and \(0\leq t\leq1\), and define

\[
\|\nu\|_{\mathcal A(U)^*}
=\sup_{\substack{f\in\operatorname{Hol}(U)\cap C(\overline U)\\
\|f\|_{\overline U}\leq1}}|\langle\nu,f\rangle|.
\tag{27}
\]

The same proof gives (26) with this norm. Such a neighborhood exists for every fixed compact \(K\) in the right half-plane.

A concrete sufficient way to control (27) is to bound the Cauchy transform

\[
R_\nu(w)=\int\frac{d\nu(x)}{w-x}
\]

on a fixed contour \(\mathcal C\subset U\) surrounding the support. Cauchy's formula gives

\[
|\langle\nu,f\rangle|
\leq\frac{\operatorname{length}(\mathcal C)}{2\pi}
\sup_{w\in\mathcal C}|R_\nu(w)|\,
\sup_{w\in\mathcal C}|f(w)|.
\tag{28}
\]

Moment bounds control \(G(z)=\int(1-zx)^{-1}d\nu\) initially for \(|z|<1\), equivalently \(R_\nu(w)=w^{-1}G(w^{-1})\) for \(|w|>1\). They do not control the nearer contour required in (28). The explicit construction exhibits this loss while retaining real finite measures and the full beta-integrated spin kernel.

The new mathematical result therefore sharpens the missing physical estimate: a signed moment-functional norm, a finite-order distribution norm, or a suitable analytic Cauchy-transform bound is required. Plain OPE coefficient bounds and sparse family counting do not supply it. No conclusion about the truth of the SYM proposition follows without those theory-specific data.
