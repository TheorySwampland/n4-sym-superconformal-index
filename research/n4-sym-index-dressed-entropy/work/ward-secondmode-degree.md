# Degree bound for the second-mode Ward occupation

The second-mode occupation has the sharp scalar-oscillator degree growth at every fixed strict parameter radius. The proof writes the dressed second-mode raising operator as an analytic kernel of nonnegative one-cell currents. An exact commutator with $\partial_{p_2}$ then reduces its thermal trace to a single Cartan current whose test function vanishes at zero. This supplies a small corner-content factor above a Durfee cutoff. The fixed-mark estimate controls the exceptional sector. Together with the first-mode results, this proves the complete two-box-tail character estimate. These derivations await independent review.

## Statement

Use the modified Macdonald ratio and joint coefficient norm of [ward-physical-character.md](ward-physical-character.md). Put

$$
\mathcal N_2(h)=\operatorname{Tr}(h^D p_2\partial_{p_2}\mathsf R_\xi),
\qquad
\mathcal T(h)=\operatorname{Tr}(h^D\mathsf R_\xi),
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
$$

For every fixed $0\leq\rho,Q,U<1$,

$$
\boxed{
\left\|[h^d]\left(\mathcal N_2-\frac{h^2}{1-h^2}\mathcal T\right)\right\|_{\rho,Q,U}
=o(p(d)).
}
\tag{1}
$$

In particular,

$$
\boxed{
\left\|\operatorname{Tr}_{\Lambda_d}(p_2\partial_{p_2}\mathsf R_\xi)\right\|_{\rho,Q,U}
\leq C\sqrt d\,p(d),\qquad d\geq1,
}
\tag{2}
$$

and, in the same norm,

$$
\operatorname{Tr}_{\Lambda_d}(p_2\partial_{p_2}\mathsf R_\xi)
=R_\infty\sum_{j=1}^{\lfloor d/2\rfloor}p(d-2j)+o(p(d)),
\tag{3}
$$

$$
\boxed{
\frac{\operatorname{Tr}_{\Lambda_d}(p_2\partial_{p_2}\mathsf R_\xi)}{\sqrt d\,p(d)}
\longrightarrow\frac{\sqrt6}{2\pi}R_\infty.
}
\tag{4}
$$

The constant in (2) may depend on the three strict radii, but not on $d$.

## Current convention

Set

$$
a=qu,\qquad M=(1-q)(1-u),\qquad
r(v)=\frac{1-\xi v}{1-a\xi v},
$$

$$
E_k=\nabla^k p_1\nabla^{-k},\qquad
F_k=\nabla^{-k}\partial_{p_1}\nabla^k.
$$

Both the raising and lowering one-cell coefficients acquire the factor $\chi^k$. For nonnegative $k,l$,

$$
[F_l,E_k]=C_{k+l},\qquad C_j=[\partial_{p_1},E_j].
\tag{5}
$$

Indeed, conjugating the left side by $\nabla^l$ gives $[\partial_{p_1},E_{k+l}]$, and the latter is diagonal. The same algebraic relation is used below only in instances where its resulting current index is nonnegative.

For analytic $f$, write $E_f$ for the raising operator with edge factor $f(\chi)$, and use $C_f$ for the corresponding diagonal current. From [ward-physical-firstmark.md](ward-physical-firstmark.md),

$$
C_f(\lambda)=\frac1{2\pi i}\oint f(z)\frac{1-P_\lambda(1/z)}{1-a}\frac{dz}{z},
\tag{6}
$$

where the contour encloses all corner contents and lies inside the analyticity disc of $f$. Write $V_z(\lambda)=P_\lambda(1/z)$. If $\lambda=\mu+\square$ with content $\chi$, its exact cell ratio is

$$
\frac{V_z(\lambda)}{V_z(\mu)}=\zeta(\chi/z),\qquad
\zeta(s)=\frac{(1-s/q)(1-s/u)(1-as)}{(1-s/a)(1-qs)(1-us)}.
\tag{7}
$$

On a fixed larger nonzero strict parameter torus, $\zeta(s)=1+O(s)$ near zero.

## Positive kernel for the dressed source

The multiplication identity obtained by expanding [Garsia–Haglund–Xin–Zabrocki, equation I.12](https://arxiv.org/pdf/1407.7916) is

$$
p_2=A p_1^2+B[E_1,E_{-1}],\qquad
A=\frac{a-1}{a+1},\qquad B=\frac{2a}{M(a+1)}.
\tag{8}
$$

The negative current in (8) will cancel from the dressed difference before any estimate is taken. Let $\mathsf B$ denote the diagonal cell-sum operator, and set

$$
\delta=\operatorname{ad}\mathsf B,\qquad
\tau=\operatorname{Ad}\nabla,
\qquad c=\frac{(1+q)(1+u)}M.
$$

On a two-cell raising edge with contents $z,w$, the commuting transformations $\delta,\tau$ multiply its coefficient by $z+w,zw$. The vertex identity $[D_0,p_2]=(1-q^2)(1-u^2)D_2$, with $D_0=1-M\mathsf B$ and $D_2=[p_1,E_1]/M$, gives

$$
\delta p_2=c[E_1,E_0].
\tag{9}
$$

Conjugating (8) gives, for $m\geq1$,

$$
\tau^m p_2=A E_m^2+B[E_{m+1},E_{m-1}].
\tag{10}
$$

All indices in (9)–(10) are nonnegative.

For $n\geq1$ put

$$
\mathscr A(z,w)=r(z)r(w),\qquad v=zw,\qquad
S(v)=\frac{1+\xi^2v}{1+a^2\xi^2v},
$$

$$
T_n(z,w)=\frac{\mathscr A(z,w)^n-S(zw)^n}{z+w},\qquad
J_n(v)=\frac{S(v)^n-1}{v}.
$$

Both quotients are analytic at the origin. For the first, write $\mathscr A$ in the symmetric variables $s=z+w,v=zw$:

$$
\mathscr A=\frac{1-\xi s+\xi^2v}{1-a\xi s+a^2\xi^2v},
\qquad \mathscr A|_{s=0}=S(v).
$$

Define the ordered two-current kernel

$$
\boxed{
K_n(z,w)=c(z-w)T_n(z,w)
+J_n(zw)\bigl[Azw+B(z^2-w^2)\bigr].
}
\tag{11}
$$

If $U_K=\sum_{j,k\geq0}[z^jw^k]K(z,w)E_jE_k$, equations (9)–(10) give the exact identity

$$
\boxed{
\mathsf R_\xi^n p_2\mathsf R_\xi^{-n}-p_2=U_{K_n}.
}
\tag{12}
$$

Indeed, $\mathscr A^n-1=(z+w)T_n+zwJ_n$, so its first summand acts through $\delta p_2$ and its second through $\tau p_2$. Analytic symmetric multiplication of the two-cell coefficient is represented by the corresponding commuting transformations. Formula (11) is then exactly their action on the ordered products in (9)–(10). In particular $K_n(0,0)=0$ and no negative current remains.

For quantitative bounds one can use the finite sums

$$
T_n=T_1\sum_{j=0}^{n-1}\mathscr A^{n-1-j}S^j,\qquad
T_1=-\frac{(1-a)\xi(1-a\xi^2zw)}
{(1-a\xi z)(1-a\xi w)(1+a^2\xi^2zw)},
$$

$$
J_n(v)=\frac{(1-a^2)\xi^2}{1+a^2\xi^2v}\sum_{j=0}^{n-1}S(v)^j.
\tag{13}
$$

Uniformly on fixed strict parameter radii and for sufficiently small $r_0>0$,

$$
\sup_{|z|,|w|\leq r_0}|K_n(z,w)|
\leq C n r_0 e^{Cn r_0},\qquad
\sup_{|z|,|w|\leq r_0}|\partial_zK_n|+|\partial_wK_n|
\leq Cn e^{Cn r_0}.
\tag{14}
$$

The derivative bound follows by first applying the first estimate on a disc of twice the radius and then using Cauchy's formula. The absolutely summed Taylor coefficients obey the same estimate after a fixed radius reserve. Thus the kernel series in (12) converges on every needed large-Durfee edge.

## Exact commutator with the second derivative

Let $Y=\partial_{p_2}$ and $K_0=(1+a)(1+q)(1+u)$. The modified scalar product satisfies $p_m^*=(-1)^{m-1}m(1-q^m)(1-u^m)\partial_{p_m}$. Taking the adjoint of (8) gives

$$
Y=A_yF_0^2+B_y[F_{-1},F_1],\qquad
A_y=\frac{M(1-a)}{2K_0},\qquad B_y=-\frac a{K_0}.
\tag{15}
$$

Since $[Y,E_0]=0$, replace any analytic $f$ by $f-f(0)$ in $[Y,E_f]$. This replacement ensures that all current indices occurring in the following calculation are nonnegative. Expanding (15),

$$
[Y,E_f]
=A_y(F_0C_f+C_fF_0)
+B_y\bigl([F_{-1},C_{zf}]+[C_{f/z},F_1]\bigr),
\tag{16}
$$

where in (16) $f(0)=0$ is understood. For a lower edge $\mu\leftarrow\lambda=\mu+\square$, divide its coefficient by the ordinary $\partial_{p_1}$ edge. Equations (6)–(7) show that the resulting integrand contains

$$
L(s)=A_y(1+\zeta(s))+B_y(s^{-1}-s)(\zeta(s)-1).
$$

The complete rational expression simplifies to

$$
\boxed{
L(s)=s\ell(s),\qquad
\ell(s)=\frac{M(1-s)(a-1)}{2(a-s)(1-qs)(1-us)}.
}
\tag{17}
$$

Thus the inverse-content terms have canceled. The exact edge formula for arbitrary analytic $f$ is

$$
\boxed{
\frac{[Y,E_f]_{\mu\lambda}}{(\partial_{p_1})_{\mu\lambda}}
=-\frac{\chi}{1-a}\frac1{2\pi i}\oint
\frac{f(z)-f(0)}z\,P_\mu(1/z)\ell(\chi/z)\frac{dz}{z}.
}
\tag{18}
$$

In particular the lower edge carries an explicit factor $\chi$. For example $f(z)=z$ gives $[\partial_{p_2},E_1]=(M/2)F_1$, which also follows directly from the vertex operator. Formula (18) is the cancellation used below; no norm is assigned separately to $E_{-1}$ or $F_{-1}$.

## Paired thermal reduction

Put $W=h^D\mathsf R_\xi$, let $\Pi$ project onto Durfee side at least $L$, and use $\Phi_\Pi(B)=\operatorname{Tr}(W\Pi B)$. Also set $\alpha(v)=h r(v)$.

For any analytic kernel $K$, the commutator $[Y,U_K]$ consists of the two terms where $Y$ hits its first or second current. Applying (18) to them and pairing the remaining raising and lowering edge gives

$$
\boxed{
\Phi_\Pi([Y,U_K])
=-\frac1{1-a}\frac1{2\pi i}\oint
\Phi_\Pi(V_z C_{H_{K,z}})\frac{dz}{z}
+\text{cutoff strip term},
}
\tag{19}
$$

where

$$
\boxed{
H_{K,z}(v)=
\frac{v\ell(v/z)}{1-\alpha(v)\zeta(v/z)}
\left[
\frac{K(z,v)-K(0,v)}z
+\alpha(v)\frac{K(v,z)-K(v,0)}z
\right].
}
\tag{20}
$$

This formula has $H_{K,z}(0)=0$ explicitly.

For verification, take a residual one-cell pair with ordinary paired coefficient $\beta$, $w_\lambda/w_\mu=\alpha(\chi)$, and $V_z(\lambda)/V_z(\mu)=\zeta(\chi/z)$. A term $V_zF_gE_f$ has pair weight $w_\mu V_z(\mu)g(\chi)f(\chi)\beta$; a term $E_fV_zF_g$ has the same weight multiplied by $\alpha(\chi)$. On the other hand, $\Phi(V_zC_H)$ has pair weight $w_\mu V_z(\mu)(1-\alpha\zeta)H(\chi)\beta$. This proves the denominator and the two terms in (20). Summing the first ordered current exponent gives $(K(z,v)-K(0,v))/z$, and summing the second gives $(K(v,z)-K(v,0))/z$.

With $\Pi$ present, the discrepancies carry $\Pi_\mu-\Pi_\lambda$. They are supported within one cell of the Durfee cutoff. Their scalar factors have the same denominators as (20), so the decorated finite-word bound applies once those denominators are bounded below. This is a cutoff identity, not an assertion of a holomorphic separated cutoff trace.

## Large Durfee estimate

Choose a larger strict parameter torus with positive radii whose logarithmic ratio is quadratic irrational, as in [ward-fixed-mark.md](ward-fixed-mark.md). All constants in the following bounds are uniform in its phases and in $|\xi|\leq\rho_*<1$. Write

$$
|h|=e^{-\varepsilon},\qquad
L=\lceil\varepsilon^{-1/2}\rceil.
$$

Every partition within two cells of $D(\lambda)\geq L$ satisfies

$$
\Theta_\lambda\leq Ce^{-cD(\lambda)},
$$

where $\Theta$ is the sum of absolute corner contents. Hence all its relevant contents are smaller than every fixed power of $\varepsilon$. The finite corner product gives, on circles outside these contents,

$$
|V_z(\lambda)-a|\leq C\Theta_\lambda/|z|,
\qquad
|C_f(\lambda)-f(0)|\leq C\Theta_\lambda r^{-1}\sup_{|v|=r}|f(v)|.
\tag{21}
$$

Use an outer contour $|z|=c_0\varepsilon$ in (19), and evaluate its current on the inner circle

$$
|v|=c_1\varepsilon|z|.
\tag{22}
$$

Choose the fixed positive constants sufficiently small, depending only on the parameter torus. Since $\zeta(v/z)=1+O(v/z)$ and $r(v)=1+O(v)$,

$$
|1-h r(v)\zeta(v/z)|\geq c\varepsilon.
\tag{23}
$$

The divided differences in (20), with $K=K_n$, are bounded by $Cn e^{Cc_0n\varepsilon}$ using (14). The function $\ell(v/z)$ is bounded on these circles. Therefore

$$
\sup_{|v|=c_1\varepsilon|z|}|H_{K_n,z}(v)|
\leq Cn|v|\varepsilon^{-1}e^{Cc_0n\varepsilon}.
$$

Because $H_{K_n,z}(0)=0$, (21) gives

$$
\boxed{
|C_{H_{K_n,z}}(\lambda)|
\leq Cn\Theta_\lambda\varepsilon^{-1}e^{Cc_0n\varepsilon}.
}
\tag{24}
$$

The factor $V_z$ is bounded. Choosing $c_0$ so that $Cc_0<1$ and summing against $|h|^{2n}$ costs at most $C\varepsilon^{-2}$. The complete high-Durfee error is consequently at most

$$
C\varepsilon^{-3}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}.
\tag{25}
$$

Every cutoff strip term in (19) has bounded scalar decorations after the same contours and the $n$ sum are taken: (23) controls its thermal denominator, and (14) controls its kernel. The remaining costs are polynomial in $\varepsilon^{-1}$. The decorated finite-word theorem of [ward-fixed-mark.md](ward-fixed-mark.md) therefore bounds their total by

$$
\exp\left[O\left(\varepsilon^{-1/2}\log(2/\varepsilon)\right)\right].
\tag{26}
$$

No degree-dependent inverse cell content occurs in this application.

## Complete thermal identity and extraction

The cutoff block identity from [ward-secondmark-degree.md](ward-secondmark-degree.md), equation (13), applies with $X=p_2$, $Y=\partial_{p_2}$. On the required large-Durfee and boundary edges the complete inverse converges, since its two added contents are $O(e^{-cL})$. Using (12) and $[\partial_{p_2},p_2]=1$ gives

$$
\Phi_\Pi(p_2\partial_{p_2})
=\frac{h^2}{1-h^2}\Phi_\Pi(1)
+\sum_{n\geq1}h^{2n}\Phi_\Pi([Y,U_{K_n}])
+\text{cutoff strip term}.
\tag{27}
$$

The boundary term in this first block identity is also controlled by (26): the paired $p_2,\partial_{p_2}$ word has fixed degree, its dressing grows by at most $e^{Cn e^{-cL}}$, and the geometric sum against $|h|^{2n}$ has polynomial cost. The low-Durfee parts of the two full traces in (27) obey the same estimate. Recombining all terms, (25)–(27) prove

$$
\boxed{
\left|\mathcal N_2-\frac{h^2}{1-h^2}\mathcal T\right|
\leq C\varepsilon^{-A}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}
+C\exp\left[C\varepsilon^{-1/2}\log(2/\varepsilon)\right].
}
\tag{28}
$$

A fixed exponent $A$ absorbs all polynomial cutoff costs. This bound is uniform in all phases of $h,q,u$ on their chosen circles. The full expression is holomorphic by the fixed-mark theorem; only now apply Cauchy's formula in the parameters and in $h$.

With $A_0=\pi^2/6$, use $\mathcal Z(e^{-\varepsilon})\leq e^{A_0/\varepsilon}$, $p(d)\geq c d^{-1}e^{2\sqrt{A_0d}}$, and choose $\varepsilon=\sqrt{A_0/d}$. After coefficient extraction and division by $p(d)$, the first term of (28) is a polynomial times $e^{-c'd^{1/4}}$; the second has logarithm at most $-\sqrt{A_0d}+O(d^{1/4}\log(d+2))$. This proves (1).

The scalar coefficient estimate and partition-ratio bound give

$$
\sum_{j=1}^{\lfloor d/2\rfloor}p(d-2j)\leq C\sqrt d\,p(d),
$$

which proves (2). The scalar asymptotic $\|T_n-R_\infty p(n)\|\leq Cp(n)e^{-cn^{1/4}}$ from [ward-firstmark-degree.md](ward-firstmark-degree.md) remains $o(p(d))$ after summation over $n=d-2j$, by splitting at $n=d/2$. This proves (3). Finally, the local partition ratio and its global dominating bound give

$$
\frac1{\sqrt d\,p(d)}\sum_{j\geq1}p(d-2j)
\longrightarrow\int_0^\infty e^{-2\sqrt{A_0}t}\,dt
=\frac{\sqrt6}{2\pi},
$$

proving (4).

## Two-box character

Let $\mathcal M_1=\operatorname{Tr}(h^Dp_1\partial_{p_1}\mathsf R_\xi)$ and $\mathcal M_2=\operatorname{Tr}(h^Dp_1^2\partial_{p_1}^2\mathsf R_\xi)$. The stable character polynomials are

$$
X_{(d-2,2)}=[h^d]\left(\tfrac12\mathcal M_2+\mathcal N_2-\mathcal M_1\right),\qquad d\geq4,
$$

$$
X_{(d-2,1,1)}=[h^d]\left(\tfrac12\mathcal M_2-\mathcal M_1-\mathcal N_2+\mathcal T\right),\qquad d\geq3.
\tag{29}
$$

Together with [ward-firstmark-degree.md](ward-firstmark-degree.md) and [ward-secondmark-degree.md](ward-secondmark-degree.md), the present theorem implies

$$
\boxed{
\|X_{(d-2,2)}\|_{\rho,Q,U}+\|X_{(d-2,1,1)}\|_{\rho,Q,U}
\leq C d\,p(d)
}
\tag{30}
$$

on their common range $d\geq4$, with the remaining valid degree absorbed separately. Both normalized characters converge to the same limit:

$$
\boxed{
\frac{X_{(d-2,2)}}{d\,p(d)},\quad
\frac{X_{(d-2,1,1)}}{d\,p(d)}
\longrightarrow\frac6{\pi^2}R_\infty.
}
\tag{31}
$$

Since their dimensions are $d(d-3)/2$ and $(d-1)(d-2)/2$, respectively, (30) proves equation (17) of [ward-physical-character.md](ward-physical-character.md) for both complete two-box-tail families with $B=1$, after enlarging the common prefactor at the finitely many smallest degrees.

## Constant and scope

For this fixed marked degree, the source summation costs $Cn e^{Cc_0n\varepsilon}$, one thermal denominator costs $\varepsilon^{-1}$, and one Cartan contour supplies the corner-content factor. The degree bound has only one final radius-dependent prefactor. No estimate in this note controls its growth when the marked degree is allowed to increase. In particular, a bound of the form $C^b b!$, or a transverse radius uniform in the number of marks, is not established by the mode-two calculation.

The positive source kernel (11) is the additional ingredient beyond the repeated first-mode theorem. It removes the negative-current and origin-residue issue before thermal estimates. A corresponding positive-kernel decomposition for higher modes would allow the same finite-word mechanism to be investigated without repeating the inadmissible global meromorphic block continuation.
