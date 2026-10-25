# Cumulative Fredholm upper bound

Date: 2026-10-25. Batch 41. The original signed SU($N$) index has an all-rank cumulative coefficient upper bound obtained from finitely many exact Fredholm sectors. At equal intensive charges $(a,a,a,0)$ it gives

$$
\boxed{
\limsup_{a\downarrow0}\frac{S_{\rm cum}^+(a)}{a^{5/4}}
\le\frac{6\pi}{30^{1/4}},
}
\tag{1}
$$

where the rank limsup defining $S_{\rm cum}^+(a)$ is taken first. The same upper bound holds for the original local-window upper rate. This is an actual estimate on the signed coefficients after gauge projection, not only an equivalent norm representation. Together with the established positive ordinary-core rate at a sufficiently large equal-charge point, it also proves that the actual upper-window rate is not globally concave along that ray. The upper estimate improves a linear small-charge bound, but remains above the fixed gravitational entropy $2\pi\sqrt2\,a^{3/2}+O(a^2)$ and therefore proves neither equality nor a counterexample. The derivation is new and awaits separate review.

The [entry](../ENTRY.md) was reread in full. The definitions are those of the [specified question](../input/81-n4-sym-index-dressed-entropy.md), the [finite cone operator](cumulative-operator-40.md), and the [stable rank defect](cumulative-stable-defect-40.md). The exact sector formula used below is the general formula (4) of [the complete Fredholm-sector construction](global-fredholm-pure-vector-subtraction-35.md#exact-contour-sector), specialized here to full positive physical grading. No analytic convergence of the infinite sector sum is assumed.

## Statement at finite rank

Use

$$
C=\{b:b_i\ge0,\ b_i+b_4\ge0\ (i=1,2,3)\},
\qquad h(b)=2(b_1+b_2+b_3)+3b_4,
$$

and let $D_A=\{b\in C\cap\mathbb Z^4:b\preceq(A,A,A,0)\}$ for an integer $A\ge0$. Write

$$
\begin{aligned}
B_{N,A}^{SU}&=1+\sum_{b\in D_A}|c_N^{SU}(b)|,\\
R_N&=\frac{\mathcal I_N^U}{F_\infty^U}
=\frac{\mathcal I_N^{SU}}{F_\infty^{SU}},
\qquad V_{N,A}=T_A(R_N).
\end{aligned}
\tag{2}
$$

For $t>0$, $0<\kappa<2$, and $\tau>0$, define

$$
\begin{aligned}
\Gamma(t)&=\frac{(1+e^{-3t})^2}{(1-e^{-2t})^3}-1,\\
K_\kappa(\tau)
&=-2\log(1-e^{-\kappa\tau})
+\sum_{k\ge1}\frac{\Gamma(k\tau)}k
\left(2+e^{\kappa k\tau}+e^{-\kappa k\tau}\right),\\
\theta(a)&=\frac{\sqrt{1+12a}-1}{2},\\
U_{\kappa,\tau}(a)
&=6a\tau+
\max\left\{0,\theta(a)^2K_\kappa(\tau)-3\kappa a\tau\right\}.
\end{aligned}
\tag{3}
$$

The series for $K_\kappa$ is finite for every displayed parameter choice. Put

$$
M_{N,A}
=\left\lfloor\frac{\sqrt{N^2+12A}-N}{2}\right\rfloor,
\qquad a_{N,A}=\frac A{N^2}.
\tag{4}
$$

Then, for every integer $N\ge2$, integer $A\ge0$, $0<\kappa<2$, and $\tau>0$,

$$
\boxed{
\|V_{N,A}\|_{\rm op}
\le(M_{N,A}+1)
\exp\!\left[N^2U_{\kappa,\tau}(a_{N,A})\right].
}
\tag{5}
$$

The following completely explicit normalization loss transfers (5) to the original coefficients. For $H\ge0$, set

$$
E(H)=\frac\pi3\sqrt{13H}
+\left(1+\frac{2\zeta(3)}3\right)(H+1)^{2/3}
+\frac{\pi^2}{9}(H+1)^{1/3}.
\tag{6}
$$

One has

$$
\boxed{
B_{N,A}^{SU}
\le2(M_{N,A}+1)
\exp\!\left[E(6A)+N^2U_{\kappa,\tau}(a_{N,A})\right].
}
\tag{7}
$$

The proof actually bounds the larger sum over every $b\in C\cap\mathbb Z^4$ with $h(b)\le6A$. Thus the cumulative cutoff is not enlarged without control. The multiplicative factor in (7), apart from its displayed $U$ exponent, has zero $N^2$ rate when $A=O(N^2)$.

## Physical covariance norm

For a cone-supported series $F=\sum_bF_bz^b$, define its physical Wiener norm

$$
\|F\|_\tau=\sum_b|F_b|e^{-\tau h(b)}.
\tag{8}
$$

This is a submultiplicative norm whenever finite. Use $p=z_4$, $q=x_1x_2x_3/p$, and the physical dual source

$$
\gamma_k=\frac{f_k}{1-f_k}
=\frac{(1-p^k)(1-q^k)}{\prod_{i=1}^3(1-x_i^k)}-1.
\tag{9}
$$

The absolute norm of this source is exactly

$$
\boxed{\|\gamma_k\|_\tau=\Gamma(k\tau).}
\tag{10}
$$

For $k=1$, write $P(x)=\prod_i(1-x_i)^{-1}$ and use $pq=x_1x_2x_3$:

$$
\gamma_1=(1+x_1x_2x_3)P(x)-1-pP(x)-qP(x).
\tag{11}
$$

The first term after the constant subtraction has nonnegative coefficients and fourth charge zero. The two negative terms have fourth charges $1$ and $-1$, respectively, so their supports are disjoint from it and from one another. Their weighted absolute sums give (10). The Adams operation proves the statement for every $k$.

In particular,

$$
\Gamma(t)=\frac1{2t^3}+O(t^{-2})\quad(t\downarrow0),
\qquad \Gamma(t)=O(e^{-2t})\quad(t\to\infty).
\tag{12}
$$

The $t^{-3}$ singularity is a genuine absolute coefficient norm of the stable-resummed covariance. The much smaller value obtained by evaluating the signed numerator $(1-p)(1-q)$ at positive real fugacities cannot replace this norm in the argument.

## Exact sector and physical onset

The formal Fredholm identity is

$$
R_N=1+\sum_{m\ge1}G_N^{(m)}.
\tag{13}
$$

For each fixed $m$, use the exact contour formula

$$
\begin{aligned}
G_N^{(m)}
={}&\frac{(-1)^m}{(m!)^2}
\oint\prod_{i=1}^m\frac{dz_i\,dv_i}{(2\pi i)^2}
\left(\frac{v_i}{z_i}\right)^N
\det\!\left[\frac1{z_i-v_j}\right]^2
\mathcal E_\gamma(z,v),\\
\mathcal E_\gamma(z,v)
={}&\exp\left[-\sum_{k\ge1}\frac{\gamma_k}{k}
\left(\sum_i z_i^k-v_i^k\right)
\left(\sum_i z_i^{-k}-v_i^{-k}\right)\right].
\end{aligned}
\tag{14}
$$

Set $|z_i|=1$ and $|v_i|=\rho$, with $\rho=e^{-\kappa\tau}$. On the physical radius in (8), the largest of $|x_i|,|p|,|q|$ is $e^{-2\tau}$. Therefore $0<\kappa<2$ puts the contours strictly in the convergence annulus $e^{-2\tau}<\rho<1$.

The physical degree of every nonzero monomial in $\gamma_k$ is at least $2k$. The sector has the stronger onset

$$
\boxed{G_N^{(m)}=O_h\bigl(2m(N+m)\bigr).}
\tag{15}
$$

Here is a direct degree argument. Write $z_i=u_i$, $v_i=\rho w_i$ and apply the Cauchy determinant identity. Up to a constant sign, the two normalized Haar measures on $U(m)$ leave a factor

$$
\rho^{m(N+m)}\det(WU^{-1})^{N+m}
\prod_{i,j}(1-\rho w_j/u_i)^{-2}\mathcal E_\gamma(U,\rho W).
\tag{16}
$$

The two Vandermonde squares and the contour Jacobians supply the additional $m$ in the determinant insertion. Under the central rotation $W\mapsto e^{i\phi}W$, that insertion has degree $m(N+m)$, and the Cauchy product has only nonnegative degrees. In the covariance exponential, the only negative central-degree contribution is

$$
\frac{\gamma_k}{k}\rho^{-k}\operatorname{Tr}U^k
\overline{\operatorname{Tr}W^k}.
$$

It has central degree $-k$ and physical degree at least $2k$. Neutral and positive-central terms cannot lower the required cost. The central integral therefore forces physical degree at least $2m(N+m)$, proving (15).

Consequently every coefficient through physical degree $6A$ receives only the finitely many sectors $m\le M_{N,A}$ in (4). This is a coefficientwise truncation of (13), not an assertion that its ordinary infinite sum converges at fixed fugacities.

## All-rank sector estimate

On the contours in (14), the covariance exponent has Wiener norm at most

$$
m^2\sum_{k\ge1}\frac{\Gamma(k\tau)}k
\left(2+\rho^k+\rho^{-k}\right).
\tag{17}
$$

This follows from $|\operatorname{Tr}U^k|,|\operatorname{Tr}W^k|\le m$, or directly by expanding the two sums in (14). Submultiplicativity and the exponential series bound its exponential by the exponential of (17). Equation (12) and $\kappa<2$ justify absolute coefficient summation and integration for each fixed sector.

For clarity, the modulus of the Cauchy determinant in (14), together with the contour Jacobians and $(m!)^{-2}$, is exactly

$$
\rho^{m^2}
\prod_{i,j}|1-\rho w_j/u_i|^{-2}
\,d\mu_{U(m)}(U)\,d\mu_{U(m)}(W).
\tag{18}
$$

Both Haar measures have mass one. Thus their integration introduces no factorial or dimension loss. Bounding the remaining product by $(1-\rho)^{-2m^2}$ and retaining the rank prefactor gives

$$
\boxed{
\|G_N^{(m)}\|_\tau
\le\exp\left[-\kappa\tau m(N+m)+m^2K_\kappa(\tau)\right].
}
\tag{19}
$$

This is the new quantitative input. It is valid for every integer $m,N\ge1$, with all physical source modes retained. The two auxiliary Haar integrations have both been bounded; neither has been replaced by identifying its gauge matrix with the other one. No sign assumption on $G_N^{(m)}$ is used.

## Finite cumulative estimate

Let $H=6A$, $a=A/N^2$, and $M=M_{N,A}$. By (13) and (15),

$$
\sum_{h(b)\le H}|[z^b]R_N|
\le e^{\tau H}\left(1+\sum_{m=1}^{M}\|G_N^{(m)}\|_\tau\right).
\tag{20}
$$

Every sector has been assembled with its original physical signs before this upper estimate. No infinite analytic sector sum appears in (20).

Put $s=m/N$. The exponent in (19), divided by $N^2$, is

$$
q(s)=-\kappa\tau s+(K_\kappa(\tau)-\kappa\tau)s^2.
$$

One has $0\le s\le\theta(a)$ and $\theta(a)(1+\theta(a))=3a$. If the quadratic coefficient is nonnegative, the maximum on this interval is at an endpoint. If it is negative, $q(s)\le0$ for every $s\ge0$. In either case,

$$
\max_{0\le s\le\theta(a)}q(s)
=\max\{0,\theta(a)^2K_\kappa(\tau)-3\kappa a\tau\}.
\tag{21}
$$

Equations (19)–(21) prove

$$
\sum_{h(b)\le6A}|[z^b]R_N|
\le(M_{N,A}+1)e^{N^2U_{\kappa,\tau}(a)}.
\tag{22}
$$

Since all cone shifts are contractions and $D_A\subset\{h\le6A\}$, this proves the operator bound (5).

For the original SU($N$) index, $\mathcal I_N^{SU}=F_\infty^{SU}R_N$. The [stable-factor estimate](cumulative-stable-defect-40.md#stable-factor) bounds the truncated absolute norm of $F_\infty^U$ through degree $H$ by $\exp[(\pi/3)\sqrt{13H}]$. Also $F_\infty^{SU}=\operatorname{PE}[-f]F_\infty^U$. The physical letter majorant proved in [batch 38](charge-conjugation-window-bound-38.md#fixed-interior-separation) gives

$$
\sum_{h(b)\le H}|[z^b]\operatorname{PE}[-f]|
\le\exp\left[\eta H+\frac{2\zeta(3)}{3\eta^2}
+\frac{\pi^2}{9\eta}\right]
\quad(\eta>0).
$$

Taking $\eta=(H+1)^{-1/3}$ and using convolution within the physical degree cutoff gives the loss $E(H)$ in (6). The vacuum coefficient is one, so adding one to the cumulative absolute sum costs at most a factor two. Equation (22) therefore proves (7) for the exact original SU($N$) coefficients.

## Rank limit and small-charge constant

Define

$$
S_{\rm cum}^+(a)
=\limsup_{N\to\infty}\frac1{N^2}
\log B_{N,\lfloor aN^2\rfloor}^{SU},\qquad a>0.
\tag{23}
$$

For every fixed $a,\kappa,\tau$, equation (7) and continuity in $a$ give

$$
\boxed{
S_{\rm cum}^+(a)
\le\inf_{\substack{0<\kappa<2\\\tau>0}}
U_{\kappa,\tau}(a).
}
\tag{24}
$$

No existence of a rank limit is required, and the estimate holds through all integer ranks. The right side is not obtained by a canonical Legendre transform: the charge-dependent sector cutoff (15) is used before taking the estimate.

For each fixed $0<\kappa<2$,

$$
\boxed{
\lim_{\tau\downarrow0}\tau^3K_\kappa(\tau)
=2\zeta(4)=\frac{\pi^4}{45}=:C.
}
\tag{25}
$$

Indeed, the logarithmic term in (3), multiplied by $\tau^3$, tends to zero. The function

$$
t^3\Gamma(t)(2+e^{\kappa t}+e^{-\kappa t})
$$

is bounded on $t>0$, tends to $2$ at zero by (12), and tends to zero at infinity because $\kappa<2$. Thus the $k$-th summand after multiplication by $\tau^3$ is dominated by a constant depending on $\kappa$ times $k^{-4}$. Dominated convergence proves (25).

Fix $\delta>0$ and $0<\kappa<2$, and choose

$$
\tau_a=\left[\frac{3C}{\kappa}(1+\delta)a\right]^{1/4}.
\tag{26}
$$

Since $\theta(a)=3a+O(a^2)$, equations (25)–(26) give

$$
\frac{\theta(a)^2K_\kappa(\tau_a)}{3\kappa a\tau_a}
\longrightarrow\frac1{1+\delta}<1.
$$

For all sufficiently small positive $a$, the maximum term in $U_{\kappa,\tau_a}(a)$ therefore vanishes. Equation (24) yields

$$
\limsup_{a\downarrow0}\frac{S_{\rm cum}^+(a)}{a^{5/4}}
\le6\left[\frac{3C}{\kappa}(1+\delta)\right]^{1/4}.
$$

First let $\delta\downarrow0$, and then $\kappa\uparrow2$. This proves (1). The contour never uses $\kappa=2$, where the mode estimate would fail to converge. Every rank limit was taken at fixed $a$ and fixed admissible contours before the subsequent small-charge limit.

## Cone and local-window corollary

Because (22) controls the whole physical degree cutoff, the estimate also holds beyond equal charges. For every $\alpha\in C$, define

$$
S_{\rm cum}^+(\alpha)
=\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{\substack{b\in C\cap\mathbb Z^4\\b\preceq N^2\alpha}}
|c_N^{SU}(b)|\right).
$$

The order condition implies $h(b)\le N^2h(\alpha)$, so taking $A_N=\lceil N^2h(\alpha)/6\rceil$ in the physical-degree version of (7) proves

$$
\boxed{
S_{\rm cum}^+(\alpha)
\le\inf_{0<\kappa<2,\,\tau>0}
U_{\kappa,\tau}\bigl(h(\alpha)/6\bigr).
}
\tag{27}
$$

For fixed $\kappa,\tau$ the finite-rank error after division by $N^2$ is uniform on bounded sets of $h(\alpha)$: $E(6A_N)/N^2=O(N^{-2/3})$, and $\log(M_{N,A_N}+1)/N^2=O(\log(N+1)/N^2)$. Rounding changes $U$ by $O(N^{-2})$ on each such set, since it is locally Lipschitz in its nonnegative argument.

For any supported coefficient in the input's $\epsilon$ window around $\alpha$, the grading obeys $h(b)/N^2\le h(\alpha)+9\epsilon$. Applying the same degree-cutoff bound, taking the rank limsup first, and then sending $\epsilon\downarrow0$ gives

$$
\boxed{
s_+(\alpha)
\le\inf_{0<\kappa<2,\,\tau>0}
U_{\kappa,\tau}\bigl(h(\alpha)/6\bigr).
}
\tag{28}
$$

Thus, for any fixed $v\in C$ with $h(v)>0$,

$$
\limsup_{\lambda\downarrow0}
\frac{s_+(\lambda v)}{\lambda^{5/4}}
\le\frac{\pi}{180^{1/4}}h(v)^{5/4}.
\tag{29}
$$

The same inequality holds for the cumulative upper rate. The upper estimate depends only on physical height and is uniform over directions of bounded height.

## Equal-charge comparison and remaining gap

The same bound applies to the input's local upper rate at $\alpha_a=(a,a,a,0)$. Every coefficient in its $\epsilon$ window belongs to $D_{\lceil(a+2\epsilon)N^2\rceil}$, by the cone inequalities. Applying (7), taking the rank limsup, and then sending $\epsilon\downarrow0$ proves

$$
s_+(\alpha_a)
\le\inf_{0<\kappa<2,\,\tau>0}U_{\kappa,\tau}(a),
\qquad
\limsup_{a\downarrow0}\frac{s_+(\alpha_a)}{a^{5/4}}
\le\frac{6\pi}{30^{1/4}}.
\tag{30}
$$

The geometric calculation in [the small-charge note](small-charge.md) gives

$$
\widehat s_{\rm dress}(\alpha_a)
=2\pi\sqrt2\,a^{3/2}+O(a^2).
\tag{31}
$$

Since $a^{3/2}=o(a^{5/4})$, the new upper bound does not separate the index from that prediction. Its precise loss is visible in (10)–(12). At the positive physical radius,

$$
\gamma_1(r_\tau)
=\frac{(1-e^{-3\tau})^2}{(1-e^{-2\tau})^3}-1
\sim\frac9{8\tau},
\qquad
\|\gamma_1\|_\tau=\Gamma(\tau)\sim\frac1{2\tau^3}.
\tag{32}
$$

Replacing the signed numerator $(1-p)(1-q)$ by its absolute coefficient norm $(1+p)(1+q)$ loses two cancellations at the pole. The resulting $K_\kappa(\tau)=O(\tau^{-3})$, combined with the $O(aN)$ sector cutoff, gives the $a^{5/4}$ power. A valid estimate of the same finite projected sectors with $K(\tau)=O(\tau^{-1})$ would give an $a^{3/2}$ upper power by the same balancing argument, but would still need a sharp constant and a coefficient lower bound. Such a signed estimate is not established here; inserting the positive-radius value in place of (10) is unjustified. No sharp equal-charge rate or universal dressed-phase conclusion is claimed.

## Actual upper-rate nonconcavity

There is a further consequence that uses an already established positive coefficient rate, without assuming the boxed universal conjecture. Define the actual upper-window rate along the equal-charge ray by

$$
g(a)=s_+(a,a,a,0),\qquad a>0.
\tag{33}
$$

Extend the same coefficient-window prescription to the origin. The added one in that prescription makes its finite-rank logarithm nonnegative. Every supported coefficient in the $\epsilon$ window at zero has physical height at most $9\epsilon N^2$, so (28) and the small-height estimate prove

$$
g(0)=0,\qquad
0\le g(a)=O(a^{5/4}),\qquad
\lim_{a\downarrow0}\frac{g(a)}a=0.
\tag{34}
$$

The zero value is an extension of the coefficient definition to a boundary point, not a claim that the input's interior domain contains zero.

The established [ordinary-core neighborhood theorem](canonical-neighborhood.md#eight-tilt-localization) gives a sufficiently large fixed $A>0$ at which both local-window rates agree and are positive. In particular,

$$
g(A)=\widehat s_{\rm dress}(A,A,A,0)>0.
\tag{35}
$$

If $g$ were concave on $[0,A]$, linear interpolation between its endpoint values would imply

$$
g(a)\ge\frac aA g(A)\quad(0<a<A),
\tag{36}
$$

contradicting (34). Thus the actual upper-window rate is not concave on that interval. This argument does not assume existence of the exact coefficient entropy outside the established ordinary-core region, and it does not identify the upper and lower rates there.

More generally, every concave majorant $F$ of the actual upper-window rate on $[0,A]$ satisfies $F(a)\ge a g(A)/A$, because $F(0)\ge0$. It therefore lies strictly above $g(a)$ for all sufficiently small positive $a$. In particular, a globally concave reconstruction from canonical Legendre data cannot equal the actual upper-window rate on the entire equal-charge ray. This obstruction now follows from the original signed coefficients themselves; it does not rely only on nonconcavity of the proposed gravitational function.
