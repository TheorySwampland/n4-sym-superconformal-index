# Global conformal-center transport and its boundary

Date: 2026-10-25. The conformal-center deformation can run through the entire center disk. An exact image-circle calculation replaces the small bidisk restriction of [batch 44](one-nome-conformal-center-cycle-44.md). A smooth phase can rotate both first-mode directions at the clock while tending to zero only at the boundary of the disk. The complete physical insertion remains holomorphic along this deformation, and a positive integrable comparison proves that the boundary current vanishes along an exhaustion. No unchanged outer annulus or omitted transition sector is needed.

There is also a stricter, explicit height bound under which every physical vector translate is nested. In that domain the full transformed interaction has an exact convergent quadratic expansion in centered-shape moments. The associated finite-degree computation is diagnostic: it supplies neither an upper bound for all shapes nor a signed macroscopic-tail estimate.

The entry was reread in full at baseline `fd973bf`. The circle geometry, nesting criterion, cap argument, and coefficient continuation received an internal analytic cross-check, which found no issue with the stated scope. The small coefficient computation is saved in [the script](one-nome-conformal-center-variational-45.py) and [its output](one-nome-conformal-center-variational-45.json); no rank scan, report edit, or commit was used.

## Exact center identity

Retain the probability CUE measure $\mu_N$, the centered-shape measure $\sigma_N$, and the complete physical insertion from [the conformal-center construction](one-nome-conformal-center-cycle-44.md). For $N\ge3$,

$$
d\sigma_N(w)=\bigl(N^2-|P_2(w)|^2\bigr)
\delta^{(2)}(P_1(w))\,d\mu_N(w),\qquad |w_j|=1.
\tag{1}
$$

This is a finite positive coarea measure. Write

$$
M_{a,b}(w)=\frac{w+a}{1+bw},\qquad
\Phi_G(a,b;w)=(1-ab)^{N^2-2}
\prod_j(1+bw_j)^{-N}(1+a/w_j)^{-N}G(M_{a,b}w).
\tag{2}
$$

The exact original identity is

$$
\mathbb E_{\mu_N}G
=\int_0^1\!r\,dr\int_0^{2\pi}\!d\varphi
\int\Phi_G(re^{i\varphi},re^{-i\varphi};w)\,d\sigma_N(w).
\tag{3}
$$

In particular, if

$$
W_N(r,\varphi,w)
=(1-r^2)^{N^2-2}\prod_j|1+re^{-i\varphi}w_j|^{-2N},
\qquad
F_N(r)=\int_0^{2\pi}\!d\varphi\int W_N\,d\sigma_N,
\tag{4}
$$

then

$$
\boxed{\int_0^1rF_N(r)\,dr=1.}
\tag{5}
$$

Equation (5), including its normalization, will control the global boundary. No assertion about a pointwise asymptotic of $F_N$ is required.

## Exact image circle

Consider

$$
a=ce^{i\varphi},\qquad b=ce^{-i\varphi},\qquad
c=re^{i\psi},\quad 0\le r<1.
\tag{6}
$$

Writing $w=e^{i\varphi}u$ removes the harmless common rotation:

$$
M_{a,b}(w)=e^{i\varphi}M_c(u),\qquad
M_c(u)=\frac{u+c}{1+cu}.
$$

For $|u|=1$, the equation $|(z-c)/(1-cz)|=1$ gives

$$
\boxed{
\Gamma_y=M_c(\mathbb T)
=\{z:|z-iy|^2=1+y^2\},\qquad
y=\frac{2r\sin\psi}{1-r^2}.
}
\tag{7}
$$

This circle encloses zero. Its maximum and minimum radii are

$$
\sqrt{1+y^2}+|y|=e^{\operatorname{arsinh}|y|},\qquad
\sqrt{1+y^2}-|y|=e^{-\operatorname{arsinh}|y|}.
$$

Consequently its exact logarithmic radial span is

$$
\boxed{\operatorname{span}(\Gamma_y)=2\operatorname{arsinh}|y|.}
\tag{8}
$$

The dependence on $r$ enters only through $y$. Large center radius does not itself force the image circle outside the physical pole domain.

At the physical source

$$
p=e^{-\epsilon-i\alpha},\quad q=p^{50},\quad
\epsilon=\theta/17,\quad \alpha=5\pi/102,\quad \xi=ie^{-\theta},
\tag{9}
$$

the poles of the complete pair product occur at $x=\xi p^a q^b$ or its inverse. If $|y|\le Y$ and

$$
\boxed{2\operatorname{arsinh}Y<\theta,}
\tag{10}
$$

every pair on the circle obeys

$$
\left|1-\xi p^a q^b\frac{z_i}{z_j}\right|,
\left|1-\xi p^a q^b\frac{z_j}{z_i}\right|
\ge1-e^{-\theta+2\operatorname{arsinh}Y}>0.
\tag{11}
$$

Thus the actual product is holomorphic on the entire center homotopy. Its vector zeros do not obstruct transport. The full physical product, rather than its original Fourier series outside that series' convergence annulus, is used here and below.

## A smooth phase on the entire disk

Fix $0<\psi_0<\pi/2$ and a height $Y>0$ satisfying (10). An explicit profile is

$$
\boxed{
\psi(r)=\arcsin\left[
\frac{\sin\psi_0\,(1-r^2)}
{\sqrt{(1-r^2)^2+(2r\sin\psi_0/Y)^2}}
\right].
}
\tag{12}
$$

It is smooth as a function of $r^2$ at zero, satisfies $\psi(0)=\psi_0$, and obeys

$$
0<\psi(r)\le\psi_0\quad(r<1),\qquad
\psi(r)=Y(1-r)+O((1-r)^2)\quad(r\to1).
\tag{13}
$$

Its height is

$$
y(r)=\frac{2r\sin\psi_0}
{\sqrt{(1-r^2)^2+(2r\sin\psi_0/Y)^2}}<Y.
\tag{14}
$$

The homotopy $\psi\mapsto t\psi$, $0\le t\le1$, also has $|y_t(r)|\le Y$. Moreover $J=\sup_{0\le r\le1}|1+ir\psi'(r)|$ is finite. The exact transported center form is

$$
-\frac{da\wedge db}{2i}
=r e^{2i\psi(r)}\bigl(1+ir\psi'(r)\bigr)\,dr\,d\varphi.
\tag{15}
$$

At $\theta=1.3$, one may take $Y=49/100$ and the same local clock phase
$\psi_0=-\frac12\arg(1-f_1)$ as in batch 44. The certified clock estimate there therefore remains valid: both first-Fourier directions have decreasing quadratic real exponent for $N\ge256$. The global profile (12) retains its complete transition and every center radius.

## Integrable comparison and the boundary current

For $|u|=1$, comparison of two positive quadratic forms gives

$$
e^{-\eta}\le\frac{|1+re^{i\psi}u|}{|1+ru|}\le e^\eta,
\qquad
\eta=\operatorname{arsinh}
\frac{2r|\sin(\psi/2)|}{1-r^2}.
\tag{16}
$$

For example, the two extremal squared ratios have product one and sum
$2+16r^2\sin^2(\psi/2)/(1-r^2)^2$, which proves (16). Also,

$$
\frac{|1-r^2e^{2i\psi}|}{1-r^2}=\sqrt{1+y^2}.
\tag{17}
$$

Along the complete homotopy,

$$
\eta\le\eta_*:=\operatorname{arsinh}\frac{Y}{2\cos(\psi_0/2)}.
$$

Let $M_{G,N,Y}$ be a uniform bound for $|G|$ when all particles lie on any common rotated circle $e^{i\varphi}\Gamma_y$, $|y|\le Y$. It is finite for the full physical insertion, its bath and Bessel insertion at fixed field, and its incomplete Laplace kernel at fixed rank. Equations (16)--(17) imply

$$
\boxed{
|\Phi_G(re^{it\psi+i\varphi},re^{it\psi-i\varphi};w)|
\le M_{G,N,Y}\,C_{N,Y}\,W_N(r,\varphi,w),
}
\tag{18}
$$

where a concrete constant is

$$
C_{N,Y}=(1+Y^2)^{(N^2-2)/2}e^{2N^2\eta_*}.
\tag{19}
$$

The two denominator factors in (2) each use (16); both have the same physical modulus at $\psi=0$. This explains the factor $2N^2\eta_*$.

For a truncated center disk $r\le\rho<1$, apply Stokes' theorem to the holomorphic two-form in (2). Besides the original and deformed disks, the homotopy has the cap

$$
a=\rho e^{it\psi(\rho)+i\varphi},\qquad
b=\rho e^{it\psi(\rho)-i\varphi}.
$$

On this cap,

$$
\left|-\frac{da\wedge db}{2i}\right|
=\rho^2|\psi(\rho)|\,dt\,d\varphi.
\tag{20}
$$

After integration over the positive shape measure, its absolute contribution is at most

$$
M_{G,N,Y}C_{N,Y}\rho^2|\psi(\rho)|F_N(\rho).
\tag{21}
$$

Integrability (5) implies that there is an exhaustion $\rho_j\uparrow1$ with
$(1-\rho_j)F_N(\rho_j)\to0$: a positive lower bound for this quantity throughout a terminal interval would make (5) diverge logarithmically. Since $\psi(\rho)=O(1-\rho)$, the cap (21) vanishes on this exhaustion. Meanwhile (18), (5), and the finite $J$ give absolute domination for both complete disks. Dominated convergence therefore removes their truncations. Only the cap uses a subsequence; the two disk integrals have their ordinary limits.

This proves the exact global formula

$$
\boxed{
\mathbb E_{\mu_N}G
=\int_0^1r e^{2i\psi(r)}(1+ir\psi'(r))\,dr
\int_0^{2\pi}d\varphi\int
\Phi_G(re^{i\psi+i\varphi},re^{i\psi-i\varphi};w)\,d\sigma_N(w).
}
\tag{22}
$$

The proof is at every fixed rank and does not assume that the boundary current vanishes for each individual shape. Its vanishing follows after the shape integral, exactly where the positive normalization (5) is available. In particular, the actual signed tail insertion of batch 44 is transported by (22), with the holomorphic product $P_1(z)P_{-1}(z)$ retained in its Bessel kernel.

There is a corresponding explicit total-variation bound for this representation:

$$
\operatorname{TV}(22)\le J\,C_{N,Y}\,M_{G,N,Y}.
\tag{23}
$$

For the full insertion $G=\mathcal C^N\prod_{i<j}W(z_i/z_j)/H(z_i/z_j)$, put $A=e^{2\operatorname{arsinh}Y}$. One possible fully explicit bound is

$$
M_{G,N,Y}\le |\mathcal C|^N V_Y^{N(N-1)/2},
$$
$$
V_Y=
\prod_{n\ge1}(1+A|p|^n)^2(1+A|q|^n)^2
\prod_{a,b\ge0}
\left[
\frac{1+A|\xi|^2|p|^a|q|^b}
{1-A|\xi||p|^a|q|^b}
\right]^6.
\tag{24}
$$

The product converges, and all its denominators are positive by (10). This bound establishes the global integral and its boundary control. Its generally positive $N^2$ exponent is not a useful macroscopic suppression estimate.

## Exact vector nesting

There is a sharper condition when a globally continued logarithm is wanted. For $|A|<1$, strict inclusion of the translated circle and its disk is equivalent to

$$
A\overline{\operatorname{int}\Gamma_y}\subset\operatorname{int}\Gamma_y
\quad\Longleftrightarrow\quad
|y|\,|\sin(\arg A/2)|<\sinh\left(-\tfrac12\log|A|\right).
\tag{25}
$$

Indeed, the center separation is $|y||1-A|$, and the radii are
$\sqrt{1+y^2}$ and $|A|\sqrt{1+y^2}$. Squaring the strict disk-inclusion inequality gives (25).

For all vector factors $A=p^n$, the single sufficient and necessary joint threshold is

$$
\boxed{
|y|<Y_*:=\frac{\sinh(\epsilon/2)}{\sin(\alpha/2)}.
}
\tag{26}
$$

Necessity uses $n=1$. Sufficiency follows from
$|\sin(nx)|\le n|\sin x|$ and $\sinh(nx)\ge n\sinh x$ for $x>0$ and positive integer $n$. The factors $q^n=p^{50n}$ are included. Chiral numerator and denominator factors are nested as well under the radial condition (10).

At $\theta=13/10$, the choice $Y=49/100$ obeys both conditions without a numerical certificate: $\sinh(13/20)>13/20>49/100$, and $\pi<22/7$ gives

$$
Y_*>
\frac{13/340}{5(22/7)/204}
=\frac{273}{550}>\frac{49}{100}.
\tag{27}
$$

Thus every non-Haar physical factor is nonzero on every product of circles in the homotopy. This stronger conclusion is used only for the following logarithmic expansion. The cycle proof itself requires only avoidance of genuine poles.

## Full transformed quadratic interaction

For $c$ satisfying (10) and (26), expand

$$
M_c(w)^m=c^m+\sum_{k\ge1}C_{mk}(c)w^k.
\tag{28}
$$

The coefficients can be generated without particle-rank numerics:

$$
C_{m0}=c^m,\qquad C_{m1}=m(1-c^2)c^{m-1},
$$
$$
c(k+1)C_{m,k+1}
=[m(1-c^2)-k(1+c^2)]C_{mk}-c(k-1)C_{m,k-1}.
\tag{29}
$$

The values at $c=0$ are obtained directly from (28). Define, with every physical $f_m$ retained,

$$
S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_m c^{2m}}m,
$$
$$
L_k(c)=\frac{(-1)^kc^k}{k}
+\sum_{m\ge1}\frac{f_m c^m C_{mk}(c)}m,
\qquad
K_{kl}(c)=\sum_{m\ge1}\frac{f_m C_{mk}(c)C_{ml}(c)}m.
\tag{30}
$$

At a centered shape $P_1(w)=0$, the exact logarithm of the full insertion and center weight is

$$
\boxed{
\log\Phi_{G_{\rm full}}(c,c;w)
=-2\log(1-c^2)+N^2S(c)
+N\sum_{k\ge2}L_k(c)(P_k+P_{-k})
+\sum_{k,l\ge2}K_{kl}(c)P_kP_{-l}.
}
\tag{31}
$$

The branch is continued from $c=0$. Initially, (31) follows by absolutely convergent substitution into the physical Fourier action. Its continuation is justified by the actual factor product. The region
$\{c:|c|<1,\ |2\operatorname{Im}c|/(1-|c|^2)<\min(Y_*,\sinh(\theta/2))\}$
is star-shaped. Each nested factor $1-A M_c(u)M_c(v)$ has a nonzero holomorphic logarithm for $|u|,|v|\le1$: $M_c$ maps the unit disk to the disk bounded by $\Gamma_y$, that disk contains zero, inversion exchanges its inside and outside, and (25) keeps its $A$-translate strictly inside. Compactness gives a slightly larger bidisk for each fixed interior $c$. Its Taylor coefficients therefore decay exponentially. The product and its logarithm converge locally uniformly over the physical factors. This establishes convergence of the double moment expansion in (31).

For each fixed $k,l$, the sums in (30) also converge locally uniformly for $|c|<1$; the coefficient $C_{mk}$ is bounded by a polynomial in $m$ times $|c|^{m-k}$ away from $c=0$. Equality of these coefficients on the initial Fourier domain and analytic continuation then identify them with the logarithmic product coefficients throughout the stated region. This argument does not continue the original Fourier series through its convergence boundary by direct summation.

Writing $X_k=P_k/\sqrt{k}$, the real quadratic matrix and real linear coefficient are

$$
\mathsf H_{kl}=\sqrt{kl}\operatorname{Re}K_{kl},\qquad
\tau_k=\sqrt{k}\operatorname{Re}L_k.
\tag{32}
$$

Thus (31) has real exponent
$N^2\operatorname{Re}S+2N\tau\cdot\operatorname{Re}X+X^*\mathsf H X$
apart from the displayed scalar $-2\log|1-c^2|$. The stable centered-shape norm of batch 44 is available for a verified stable majorant of this full quadratic form. A principal eigenvalue above one, on its own, proves neither positive full pressure nor an unavoidable bad sector: the scalar and linear terms and the positivity constraints on moments remain relevant.

## Finite positive-density diagnostic

The saved script uses degree $24$ positive Fejér mixtures on $33$ fixed angles. Nonnegative weights summing to one and satisfying their exact intended first-cosine constraint produce a nonnegative even density with $\rho_1=0$. Its moments are

$$
\rho_k=\left(1-\frac{k}{25}\right)
\sum_{j=0}^{32}u_j\cos(k\pi j/32),\qquad 1\le k\le24,
$$

and vanish above degree $24$. Its full formal mean-field action, including the Haar energy, is

$$
\operatorname{Re}S+2\tau\cdot y+y^{\mathsf T}(\mathsf H-I)y,
\qquad y_k=\rho_k/\sqrt{k},\quad k\ge2.
\tag{33}
$$

The coefficient computation truncates the physical source sum at $m=1200$, uses 75-digit arithmetic for (29), and uses ordinary numerical optimization with six starts. The output records the weights and constraint residuals. It has no interval error bound, no omitted-mode operator bound, and no global optimization certificate. In particular, its rounded weights are not an exact feasible certificate.

| Center radius $r$ | Circle height $y$ | Largest computed eigenvalue of $\mathsf H$ | Best computed density action |
| ---: | ---: | ---: | ---: |
| 0.5 | 0.3 | 0.9103 | -0.3578 |
| 0.7 | 0.2 | 2.0259 | 0.3083 |
| 0.7 | 0.3 | 2.1122 | -0.0113 |
| 0.7 | 0.49 | 2.4036 | -0.5522 |
| 0.9 | 0.49 | 3.4096 | -0.5543 |

These are values at selected admissible center parameters, not an analysis of the full smooth profile (12). The additional $r=0.7,y=0.4$ output has an unsuccessful optimizer termination and is not used. A positive test value, if certified, could establish a bad total-variation profile at that chosen circle height. Negative test values cannot bound all positive densities from above. The data therefore do not establish an unavoidable bad region, a globally stable majorant, or cancellation of the actual signed tail.

The proved advance is the complete global transport (22), its explicit integrable boundary control, and the zero-free nesting domain that validates the exact full-mode expansion (31). A growing-rank estimate that uses the retained shape constraints and the entire center profile remains necessary for macroscopic suppression.
