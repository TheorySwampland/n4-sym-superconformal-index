# Global scalar equilibrium at a strong real field

Date: 2026-10-20. The real modulus energy of the scalar conditional integral has a unique global equilibrium supported on one short arc when the real field is sufficiently strong. An explicit sufficient choice is $c\ge100$. Its Euler inequality has a uniform gap outside a fixed inner arc, including the shifted arc where scalar pole attraction occurs. Poisson smoothing transfers this gap to the balanced regulator without estimating a singular potential term by term. Together with an elementary Jensen lower bound for the local partition function, this suppresses configurations with at least a sufficiently large multiple of $\log N$ outlying eigenvalues.

This is a global equilibrium theorem and a bound for a portion of the finite-rank complement. It does not, by itself, suppress a fixed number of outliers or prove a lower bound for the complete signed scalar integral. The result concerns a positive real linear field and includes no physical higher-mode source. The derivation is new and has not received independent review.

## Energy and convention

Use the scalar conditional function and chamber notation of [finite-beta-conditional-chamber.md](finite-beta-conditional-chamber.md). Put

$$
\alpha=\frac{2\pi}{5},\qquad \zeta=e^{i\alpha},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
t_N=\zeta e^{-\delta_N},\qquad \delta_N=\frac\beta{N^2}.
\tag{1}
$$

All angles are taken modulo $2\pi$, and $c>0$ is real. For a probability measure $\nu$ on the circle, set $\nu_m=\int e^{im\theta}\,d\nu(\theta)$ and define

$$
Q(\nu)=\sum_{m\ge1}\frac{1-\cos(m\alpha)}m|\nu_m|^2,
\qquad
E_c(\nu)=2c\operatorname{Re}\nu_1-Q(\nu).
\tag{2}
$$

The value is $-\infty$ when $Q(\nu)=+\infty$. The same nonnegative quadratic form is used for finite signed measures whenever its series is finite. Its nullspace consists exactly of measures invariant under rotation by $\alpha$: the nonzero coefficients in (2) are precisely those with $5\nmid m$.

The Fourier definition is important globally. For example, a fivefold invariant atomic measure has $Q=0$, although an expression that separately subtracts its divergent logarithmic self-energies would be undefined. No such subtraction is used below.

Write

$$
L(x)=\log\left|2\sin\frac x2\right|,\qquad
G(x)=L(x)-\frac12L(x+\alpha)-\frac12L(x-\alpha).
\tag{3}
$$

When the logarithmic integrals exist, $\iint G(\theta-\phi)\,d\nu(\theta)d\nu(\phi)=-Q(\nu)$. On a short arc

$$
I_a=[-a,a],\qquad 0<2a<\alpha,\qquad \alpha+2a<\pi,
\tag{4}
$$

the two shifted kernels are bounded and analytic. Thus finite $Q$ on this arc is equivalent to finite ordinary logarithmic energy.

## Restricted equilibrium and regularity

There is a unique maximizer $\rho$ of $E_c$ over probability measures supported on $I_a$. Existence follows from upper semicontinuity of the ordinary logarithmic energy, boundedness of the shifted terms on $I_a^2$, compactness, and a finite-energy uniform trial measure. Strict concavity on this set gives uniqueness: equality in the quadratic concavity inequality would require the difference of two maximizers to be fivefold invariant, whereas it is supported on $I_a$, which is disjoint from $I_a+\alpha$.

Let

$$
V(\theta)=\int L(\theta-s)\,d\rho(s),\qquad
U(\theta)=2c\cos\theta+2V(\theta)-V(\theta+\alpha)-V(\theta-\alpha).
\tag{5}
$$

The restricted Euler conditions are

$$
U=\ell\quad\hbox{on }\operatorname{supp}\rho,
\qquad U\le\ell\quad\hbox{on }I_a.
\tag{6}
$$

Here the conditions hold pointwise, and $V$ is continuous. The following reduction supplies the regularity needed for this assertion and for the later Jensen argument. Freeze $\rho$ in the analytic function

$$
W_\rho(\theta)=-2c\cos\theta+V(\theta+\alpha)+V(\theta-\alpha).
\tag{7}
$$

The first-variation condition says that $\rho$ is the ordinary logarithmic equilibrium for the functional $\iint L\,d\nu d\nu-\int W_\rho\,d\nu$ on $I_a$. The condition is sufficient because ordinary logarithmic energy is concave on measures of fixed mass. Under $x=\tan(\theta/2)$,

$$
L(\theta-s)=\log2+\log|x-y|
-\frac12\log(1+x^2)-\frac12\log(1+y^2).
\tag{8}
$$

This becomes ordinary logarithmic equilibrium on a compact real interval with analytic external field

$$
\widehat W_\rho(x)=W_\rho(2\arctan x)+\log(1+x^2).
\tag{9}
$$

[Deift--Kriecherbauer--McLaughlin, *New Results on the Equilibrium Measure for Logarithmic Potentials in the Presence of an External Field*, Theorem 1.34](https://doi.org/10.1006/jath.1997.3229), gives an absolutely continuous density bounded by a constant times the inverse square root of the distance to the fixed interval endpoints; it is continuous in the interior. The theorem statement was checked in the original article, including its displayed estimate (1.36). These conclusions imply continuity of the logarithmic potential and finite density entropy. The usual quasi-everywhere Euler conditions therefore extend to (6). In angle coordinates, if $d\rho=p(\theta)d\theta$, then

$$
\int_{I_a}p(\theta)|\log p(\theta)|\,d\theta<\infty.
\tag{10}
$$

No regularity statement for the global singular two-body model is imported from that reference; only the frozen, ordinary one-body problem (9) is used.

## Uniform potential bound

Define constants depending only on $a$:

$$
D_a=\frac{11}{6}-\log\frac{\sin a}{a},\qquad
m_a=L(\alpha-2a),\qquad
C_a=4D_a+2\log2-2m_a.
\tag{11}
$$

Suppose $c\ge a^{-2}$ and put $b=c^{-1/2}\le a$. For the uniform probability measure on $[-b,b]$,

$$
\int\cos\theta\,d\nu=\frac{\sin b}{b},\qquad
\iint\log|\theta-s|\,d\nu(\theta)d\nu(s)=\log(2b)-\frac32.
$$

The second identity follows by integrating the difference density $(2b-|x|)/(4b^2)$. Also $L(x)\ge\log|x|+\log(\sin b/b)$ for $|x|\le2b$, while each shifted $L$ is at most $\log2$. Finally, $2c\sin b/b\ge2c-1/3$. Consequently

$$
E_c(\rho)\ge2c-\frac12\log c-D_a.
\tag{12}
$$

Integrating (6) against $\rho$ gives

$$
\ell=2E_c(\rho)-2c\int\cos\theta\,d\rho(\theta)
\ge2c-\log c-2D_a.
\tag{13}
$$

For $\theta\in\operatorname{supp}\rho$, both shifted potentials in (5) are at least $m_a$, because their arguments lie between $\alpha-2a$ and $\alpha+2a$, up to reflection. Thus (6) implies

$$
V(\theta)\ge\frac\ell2-c+m_a
\ge-\frac12\log c-D_a+m_a.
\tag{14}
$$

This lower bound holds on the whole circle. Indeed, on any open gap of $\operatorname{supp}\rho$,

$$
V''(\theta)=-\frac14\int
\csc^2\frac{\theta-s}{2}\,d\rho(s)<0.
\tag{15}
$$

Continuity and concavity imply that the minimum on each closed gap is attained at an endpoint. This includes the gap wrapping around $\pi$. Together with the elementary upper bound $V\le\log2$, equations (13)--(15) give the global estimate

$$
\boxed{
U(\theta)-\ell
\le-2c(1-\cos\theta)+2\log c+C_a
\qquad(-\pi\le\theta\le\pi).}
\tag{16}
$$

In particular, define

$$
\gamma_a(c)=2c(1-\cos a)-2\log c-C_a.
\tag{17}
$$

If $\gamma_a(c)>0$, then

$$
U\le\ell-\gamma_a(c)\quad\hbox{on }I_a^c.
\tag{18}
$$

The lower bound on $V$ in (14) controls the potential at the shifted support, where the kernel $G$ itself has an attractive logarithmic singularity. A pointwise upper bound on $G$ is neither asserted nor needed.

## Global uniqueness and connected support

Assume $c\ge a^{-2}$ and $\gamma_a(c)>0$. Then $\rho$ is the unique global maximizer of the spectral energy (2). For any probability measure $\nu$ of finite $Q$, the exact quadratic identity is

$$
E_c(\nu)-E_c(\rho)
=\int(U-\ell)\,d\nu-Q(\nu-\rho)
\le-\gamma_a(c)\nu(I_a^c)-Q(\nu-\rho)\le0.
\tag{19}
$$

The identity follows first after Poisson regularization and then by the finite-energy Fourier pairing and continuity of $U$. It therefore also covers measures whose separate shifted logarithmic energies are undefined. Measures with infinite $Q$ cannot maximize. If equality holds, $\nu$ is supported on $I_a$ and $Q(\nu-\rho)=0$; the same rotation-invariance argument used for restricted uniqueness gives $\nu=\rho$.

The support is compactly contained in $(-a,a)$ because (18), continuity, and (6) exclude both endpoints and a neighborhood of each endpoint. If additionally

$$
2c\cos a>\frac1{2\sin^2((\alpha-2a)/2)},
\tag{20}
$$

then the support is connected. On any hypothetical interior gap, differentiating (5), using $V''<0$ there, and bounding the two shifted derivatives gives

$$
U''(\theta)
\le-2c\cos a+\frac1{2\sin^2((\alpha-2a)/2)}<0.
\tag{21}
$$

The endpoints of the gap have $U=\ell$, so strict concavity would give $U>\ell$ inside it, contradicting (6). Reflection invariance and uniqueness now show

$$
\operatorname{supp}\rho=[-b_c,b_c]\subset(-a,a).
\tag{22}
$$

This argument proves connected support; it does not require a density formula or an assertion that every possible higher-order edge zero is absent.

An explicit choice is $a=1/2$ and $c\ge100$. The constants are

$$
D_{1/2}=1.875352839\ldots,\qquad
C_{1/2}=11.613382090\ldots,\qquad
\gamma_{1/2}(100)=3.659765159\ldots.
\tag{23}
$$

The sufficiency does not depend on trusting these decimal evaluations. Elementary Taylor bounds give $D_{1/2}<1.88$, $2\sin((\alpha-1)/2)>1/4$, and hence $C_{1/2}<12$. Also $1-\cos(1/2)>0.12$ and $\log100<5$, giving $\gamma_{1/2}(100)>2$. Its derivative is positive for $c\ge100$. The right side of (20) is less than $32$, whereas $2c\cos(1/2)>175$ at $c=100$. Thus every displayed hypothesis holds throughout this range.

## Balanced regulator and outlier count

Choose an outer arc $I_A=[-A,A]$ with $a<A<\alpha/2$, and let $k$ be the number of eigenangles outside $I_A$. Write $r=e^{-\delta}$, $s=\sqrt r$, and define

$$
E_{r,c}(\nu)=2c\operatorname{Re}\nu_1
-\sum_{m\ge1}\frac{r^m(1-\cos(m\alpha))}{m}|\nu_m|^2.
\tag{24}
$$

Let $P_s\nu$ be circular Poisson smoothing, so $(P_s\nu)_m=s^m\nu_m$. Then the identity

$$
E_{r,c}(\nu)=E_c(P_s\nu)+2c(1-s)\operatorname{Re}\nu_1
\tag{25}
$$

preserves all resonant modes. Put $d=A-a$. For an eigenangle outside $I_A$, its Poisson-smoothed mass landing in $I_a$ is at most

$$
\epsilon_\delta
\le\frac{1-s^2}{4s\sin^2(d/2)}
\le\frac{\delta}{2\sin^2(d/2)}\qquad(s\ge1/2).
\tag{26}
$$

To see this, use the density $(1-s^2)/[2\pi(1-2s\cos u+s^2)]$, the distance $|u|\ge d$ needed to reach $I_a$, and the lower bound $1-2s\cos u+s^2\ge4s\sin^2(d/2)$. Therefore, for the empirical probability measure $\nu_N$,

$$
(P_s\nu_N)(I_a^c)\ge\frac{k}{N}(1-\epsilon_\delta).
$$

Equations (19) and (25) now give the deterministic bound

$$
\boxed{
N^2E_{r,c}(\nu_N)
\le N^2E_c(\rho)-\gamma_a(c)Nk
+\gamma_a(c)Nk\epsilon_\delta+2cN^2(1-s).}
\tag{27}
$$

At $\delta=\beta/N^2$, the last two terms are bounded uniformly in the eigenangle configuration and $0\le k\le N$. Thus (27) controls scalar pole neighborhoods without a separation assumption on individual particles.

Let $\mathcal T_{N,\ge k}(c;A)$ be the integral of the absolute scalar integrand over configurations with at least $k$ eigenangles outside $I_A$, including the normalized Haar factor. The elementary Haar inequality already used in [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md) reads

$$
\log|\Delta(e^{i\boldsymbol\theta})|^2
\le-\sum_{m\ge1}\frac{r^m}{m}|P_m|^2
-N\log(1-r)+\delta\binom N2.
\tag{28}
$$

For completeness, it follows by multiplying $|1-e^{ix}|^2\le r^{-1}|1-re^{ix}|^2$ over pairs and expanding the regularized logarithm. Adding the real scalar action and the real field gives $N^2E_{r,c}(\nu_N)$ plus the last two terms in (28). Integration over normalized angular volume, whose mass is at most one, yields

$$
\log\mathcal T_{N,\ge k}(c;A)
\le N^2E_c(\rho)-\gamma_a(c)Nk
-N\log(1-e^{-\beta/N^2})-\log N!+O_{c,a,A}(1).
\tag{29}
$$

Consequently

$$
\boxed{
\log\mathcal T_{N,\ge k}(c;A)
\le N^2E_c(\rho)-\gamma_a(c)Nk+N\log N+O_{c,a,A}(N).}
\tag{30}
$$

This is a bound on the union of all such configurations, so it needs no additional binomial factor.

## Local partition lower bound

Let $\mathcal A_N(c;A)$ be the absolute scalar integral over $I_A^N$, as in the chamber note, and write

$$
J=\iint G(\theta-s)\,d\rho(\theta)d\rho(s),\qquad
H(\rho)=\int p(\theta)\log p(\theta)\,d\theta.
$$

Both quantities are finite. At $t=\zeta$, the local modulus pair factor satisfies

$$
\log\left|\frac{2-2\cos(\theta-s)}
{1-2\zeta\cos(\theta-s)+\zeta^2}\right|=2G(\theta-s).
\tag{31}
$$

Restrict the integration to $(\operatorname{supp}\rho)^N$ and apply Jensen's inequality against $\rho^{\otimes N}$, dividing the integrand by $\prod_i p(\theta_i)$. The expected external action is $2cN^2\int\cos\theta\,d\rho$, while the expected pair action is $N(N-1)J$. Including the scalar self-factor and Haar normalization gives

$$
\log\mathcal A_N(c;A)\big|_{t=\zeta}
\ge N^2E_c(\rho)-\log N!
-N\bigl[J+\log|1-\zeta|+\log(2\pi)+H(\rho)\bigr].
\tag{32}
$$

Coincident pairs have zero $\rho^{\otimes N}$ measure and integrable logarithms, so Jensen applies to the logarithm even though the original integrand vanishes there. On the outer short arc all scalar denominators remain separated from zero. Replacing $\zeta$ by $t_N$ changes the logarithm of the modulus integrand uniformly by $O_A(N^2\delta_N)=O_A(1)$. Hence

$$
\boxed{
\log\mathcal A_N(c;A)
\ge N^2E_c(\rho)-N\log N-O_{c,a,A}(N).}
\tag{33}
$$

If the phase-width condition $W(A)<\pi$ from [finite-beta-conditional-chamber.md](finite-beta-conditional-chamber.md), equation (5), holds, the signed chamber integral $\mathcal C_N(c;A)$ is at least a fixed positive multiple of $\mathcal A_N(c;A)$ in modulus. The same lower bound therefore holds for $\log|\mathcal C_N(c;A)|$. The nested choice $a=1/2$, $A=11/20$, $c\ge100$ satisfies all these conditions.

Combining (30) and (33) gives

$$
\frac{\mathcal T_{N,\ge k}(c;A)}{|\mathcal C_N(c;A)|}
\le\exp\left[-\gamma_a(c)Nk+2N\log N+O_{c,a,A}(N)\right].
\tag{34}
$$

Thus, for any fixed $L_0>2/\gamma_a(c)$, configurations with at least $\lceil L_0\log N\rceil$ outliers have total absolute contribution $o(|\mathcal C_N|)$. For $a=1/2$, $c\ge100$, the elementary bound $\gamma_a(c)>2$ allows, for example, $L_0=2$.

## Remaining finite-rank issue

The loss $2N\log N$ in (34) is larger than the $O(N)$ gap from a fixed number of outliers. Consequently this note alone does not compare the whole complement of $I_A^N$ with the signed chamber. A separate estimate for the sparse outlier sector is needed before subtracting the complement or asserting a full scalar lower bound. The global equilibrium theorem and the uniform dense-sector estimate remain valid independently of how that sparse sector is handled.

That separate estimate is now proved in [finite-beta-scalar-global-tail.md](finite-beta-scalar-global-tail.md), using a Cauchy determinant expansion for every outlier count. Together with the chamber phase bound it gives the complete real-field pressure theorem in [finite-beta-scalar-pressure.md](finite-beta-scalar-pressure.md) for every fixed $c\ge200$.
