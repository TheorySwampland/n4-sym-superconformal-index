# Uniform Bessel growth of the canonical determinant

Date: 2026-10-20. The canonical right determinant has a uniform sine asymptotic on every compact subset of the doubly slit modulus domain. The derivation fixes the endpoint normalization, turns the equation into two perturbed Bessel problems on a fixed interval, and bounds the perturbation by an absolute Volterra series. Complex potentials are allowed throughout that estimate. Together with [period transversality](complex-gap-period-transversality.md), the result excludes higher-target solutions at arbitrarily large accessory parameter over a compact modulus set.

This is a new analytic estimate, not a numerical continuation or a consequence of positivity of the complex spectrum. The derivation awaits independent review.

## Statement

Use the elliptic **parameter** convention

$$
\mathsf K(m)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-m\sin^2\theta}},
\qquad L(m)=2\mathsf K(m),
\tag{1}
$$

where the square root is continued from \(0<m<1\). Thus \(\mathsf K(m)\) here is the complete elliptic integral with parameter \(m\), not with modulus \(m\). Put

$$
\mathcal D=\mathbb C\setminus
\bigl((-\infty,0]\cup[1,\infty)\bigr).
\tag{2}
$$

Let \(\Delta_m(h)=-D_{\rm r}(q,h)\) be the canonically normalized determinant from [the Fredholm construction](complex-gap-real-spectral-product.md#canonical-characteristic-function), with \(\Delta_m(0)=1\).

**Theorem.** For each compact \(E\Subset\mathcal D\), there are constants \(A_E,R_E>0\) such that

$$
\boxed{
\left|\Delta_m(g^2)
-\frac{\sin(L(m)g)}{\pi g}\right|
\le
\frac{A_E}{|g|^2}
\exp\!\bigl(|\operatorname{Im}(L(m)g)|\bigr)
}
\tag{3}
$$

for every \(m\in E\) and \(g\in\mathbb C\) with \(|g|\ge R_E\). Both sides are unchanged by replacing \(g\) by \(-g\).

The canonically normalized complementary determinant therefore satisfies, on the same compact set after enlarging the constants,

$$
C_m(g^2)=\Delta_{1-m}(-g^2)
=\frac{\sin(iL(1-m)g)}{\pi i g}
+O_E\!\left(
\frac{e^{|\operatorname{Im}(iL(1-m)g)|}}{|g|^2}
\right).
\tag{4}
$$

There is no restriction on the direction of \(g\). In particular, (3) is an absolute estimate through the oscillatory directions; it is not a relative approximation near the sine zeros.

## Liouville transformation

The fixed-interval scalar equation defining the determinant is

$$
-(p_m z')'=h w_m z,\qquad
p_m(x)=(1-x)D_m(x),\qquad
w_m(x)=\frac1{xD_m(x)},
\tag{5}
$$
$$
D_m(x)=\sqrt{1-4mx(1-x)},\qquad
z(0;h)=0,\qquad p_m(0)z'(0;h)=1,
\tag{6}
$$
$$
\Delta_m(h)=\lim_{x\to1^-}p_m(x)z'(x;h).
\tag{7}
$$

First take \(0<m<1\). Define

$$
t=\int_0^x\frac{du}{\sqrt{u(1-u)}D_m(u)},
\qquad
\rho(x)=\left(\frac{1-x}{x}\right)^{1/4},
\qquad \phi(t)=\rho(x)y(x).
\tag{8}
$$

Writing \(x=(1-\cos\theta)/2\) gives

$$
t=\int_0^\theta\frac{d\vartheta}{\sqrt{1-m\sin^2\vartheta}},
\qquad
x=\frac{1-\operatorname{cn}(t\mid m)}2,
\qquad 0\le t\le L(m).
\tag{9}
$$

The transformed equation is

$$
-\phi_{tt}+V_m(t)\phi=h\phi,
\qquad
V_m(t)=
\frac{1+2\operatorname{cn}(t\mid m)}
{4\operatorname{sn}(t\mid m)^2}
-\frac m4.
\tag{10}
$$

For example, \((\log\rho)_t=-\operatorname{dn}(t\mid m)/(2\operatorname{sn}(t\mid m))\), and \(V_m=\rho_{tt}/\rho\), which directly gives (10).

Set \(t=L(m)r\), \(\zeta=L(m)g\), and

$$
U_m(r)=L(m)^2V_m(L(m)r),\qquad 0<r<1.
\tag{11}
$$

The equation on the fixed interval becomes

$$
-f''+U_m f=\zeta^2f.
\tag{12}
$$

The endpoint expansions of the Jacobi functions give

$$
\boxed{
U_m(r)=\frac{3}{4r^2}
-\frac1{4(1-r)^2}+Q_m(r),
}
\tag{13}
$$

where \(Q_m\) is bounded at both endpoints. Indeed, at \(t=0\),
\(\operatorname{sn}t=t+O(t^3)\) and \(\operatorname{cn}t=1+O(t^2)\); at \(t=L-s\), the identities
\(\operatorname{sn}(L-s)=\operatorname{sn}s\) and
\(\operatorname{cn}(L-s)=-\operatorname{cn}s\) give the other coefficient.

## Uniform regularity in the modulus

The [period lemma](complex-gap-period-transversality.md) proves

$$
\operatorname{Re}
\frac{\mathsf K(1-m)}{\mathsf K(m)}>0,
\qquad m\in\mathcal D.
\tag{14}
$$

The zeros of \(\operatorname{sn}(t\mid m)\) are

$$
t=2j\mathsf K(m)+2k i\mathsf K(1-m),
\qquad j,k\in\mathbb Z.
\tag{15}
$$

These period and zero conventions are the standard ones in [DLMF §22.4](https://dlmf.nist.gov/22.4). If \(t=L(m)r\) with real \(0<r<1\), (15) would imply

$$
r=j+k i\frac{\mathsf K(1-m)}{\mathsf K(m)}.
$$

Equation (14) forces \(k=0\), and then \(r=j\), a contradiction. Thus the straight segment has no additional zero of \(\operatorname{sn}\). At a pole of \(\operatorname{sn}\), the copolar function \(\operatorname{cn}\) has a simple pole too, so both \(1/\operatorname{sn}^2\) and \(\operatorname{cn}/\operatorname{sn}^2\) are holomorphic after filling the removable singularity. Consequently the potential (10) has no other pole on the segment.

The coefficients of the endpoint Laurent expansions are holomorphic in \(m\); their leading singular terms are precisely those in (13). It follows that, for every \(E\Subset\mathcal D\),

$$
\sup_{m\in E,\ 0\le r\le1}|Q_m(r)|<\infty.
\tag{16}
$$

Here the endpoint values mean the removable limits. Joint local holomorphy of the Jacobi expression away from its nonremovable poles, followed by compactness, proves the bound on the interior; the endpoint series prove it near zero and one.

This also justifies the use of a straight \(t\)-segment for complex \(m\). Define the two normalized solutions of (12) by

$$
f_{\rm L}(r;\zeta,m)=r^{3/2}(1+o(1))
\quad(r\to0),
\tag{17}
$$
$$
f_{\rm R}(r;\zeta,m)=(1-r)^{1/2}(1+o(1))
\quad(r\to1).
\tag{18}
$$

The second condition selects the solution with no logarithmic term at the critical endpoint. The bounded perturbations in (13) give existence, uniqueness, and holomorphic dependence on \(m\) and \(\zeta^2\) by their endpoint Volterra equations. Integration to any fixed interior point preserves that dependence.

The Wronskian formula below agrees with the original determinant on \(0<m<1\), where (8) is an ordinary real change of variable. Both sides are holomorphic throughout the connected domain \(\mathcal D\), so the identity theorem continues the equality to all of \(\mathcal D\). No deformation of a complex \(x\)-contour is assumed.

## Canonical normalization

Let \(y_{\rm R}\) be the solution of (5) analytic at \(x=1\), normalized by \(y_{\rm R}(1)=1\). Near the endpoints,

$$
x=\frac{t^2}{4}+O(t^4),\qquad
1-x=\frac{(L-t)^2}{4}+O((L-t)^4).
\tag{19}
$$

Since \(z(x)=x+O(x^2)\), its transformed solution and the transformed right solution have leading terms

$$
\phi_z(t)=\frac{t^{3/2}}{2\sqrt2}(1+o(1)),
\qquad
\phi_{\rm R}(t)=\frac{(L-t)^{1/2}}{\sqrt2}(1+o(1)).
\tag{20}
$$

Use \(W(u,v)=uv'-u'v\). The Liouville transformation preserves the weighted Wronskian:

$$
W_t(\rho z,\rho y_{\rm R})
=p_m(x)\bigl(z y_{\rm R}'-z' y_{\rm R}\bigr)
=-\Delta_m(h).
\tag{21}
$$

The last equality follows at \(x=1\): \(y_{\rm R}\to1\), \(p_m y_{\rm R}'\to0\), and the product of that vanishing factor with the logarithmic term of \(z\) tends to zero. Equations (17)–(20) then give the exact identity

$$
\boxed{
\Delta_m(g^2)
=-\frac{L(m)}4
W_r\bigl(f_{\rm L},f_{\rm R}\bigr).
}
\tag{22}
$$

The square roots of \(L\) in the individual solution normalizations cancel to the displayed factor \(L/4\). They are continued from positive real \(L\); in fact \(\operatorname{Re}\mathsf K(m)>0\) on the slit plane of (1), so these choices can be made holomorphically.

## Bessel perturbation estimate

On \(0<r\le1/2\), subtract \(3/(4r^2)\) from \(U_m\). On the other half, use \(s=1-r\) and subtract \(-1/(4s^2)\). By (16), each remainder is a bounded complex potential, uniformly for \(m\in E\). The corresponding normalized unperturbed solutions are

$$
f_{\rm L}^{\,0}(r;\zeta)
=\frac2\zeta\sqrt r\,J_1(\zeta r),
\qquad
f_{\rm R}^{\,0}(r;\zeta)
=\sqrt{1-r}\,J_0(\zeta(1-r)).
\tag{23}
$$

The removable value at \(\zeta=0\) is understood. The left Bessel index is \(\ell=1/2\), and the right index is \(\ell=-1/2\).

For completeness, the complex-potential perturbation bound can be obtained directly. Put \(\varrho=|\zeta|\ge1\), \(\eta=|\operatorname{Im}\zeta|\), and

$$
a_\ell(s)=
\left(\frac{s}{1+\varrho s}\right)^{\ell+1}e^{\eta s},
\qquad
b_\ell(s)=
\left(\frac{s}{1+\varrho s}\right)^\ell e^{\eta s}.
\tag{24}
$$

Let \(f_\ell^0\) be the normalized regular Bessel solution and \(G_\ell\) its Volterra Green kernel. The elementary Bessel bounds take the weighted form

$$
|f_\ell^0(s)|\le C a_\ell(s),
\tag{25}
$$
$$
\frac{|G_\ell(s,u)|a_\ell(u)}{a_\ell(s)}
\le C\frac{u\,\chi_\ell(u)}{1+\varrho u},
\qquad
\frac{|\partial_sG_\ell(s,u)|a_\ell(u)}{b_\ell(s)}
\le C\frac{u\,\chi_\ell(u)}{1+\varrho u},
\tag{26}
$$

for \(0<u\le s\le1/2\), where \(\chi_{1/2}=1\) and one may take
\(\chi_{-1/2}(u)=1-\log(u/(1+u))\).
These are the Bessel kernel estimates of [Kostenko–Teschl, Appendix B, Lemma B.1](https://arxiv.org/pdf/1205.5049#page=15), written in weighted form. Their critical-endpoint bound originally contains \(1-\log(\varrho u/(1+\varrho u))\), which is at most the stated \(\chi_{-1/2}\) for \(\varrho\ge1\). The estimates hold in every spectral direction by the symmetries of the real unperturbed equation.

For a complex potential \(q\), the normalized solution obeys

$$
f(s)=f_\ell^0(s)+
\int_0^sG_\ell(s,u)q(u)f(u)\,du.
\tag{27}
$$

If \(\|q\|_\infty\le M\), the integral of its weighted absolute kernel is bounded by

$$
\mu(s)=CM\int_0^s
\frac{u\,\chi_\ell(u)}{1+\varrho u}\,du
\le\frac{CM}{\varrho}\int_0^{1/2}\chi_\ell(u)\,du
\le\frac{C_M}{\varrho}.
\tag{28}
$$

The logarithm at \(\ell=-1/2\) is integrable. The \(n\)-fold ordered Volterra integral is at most \(\mu(s)^n/n!\). Summing this positive majorant, and then differentiating (27), yields

$$
|f-f_\ell^0|\le
C a_\ell(s)\bigl(e^{\mu(s)}-1\bigr)
\le\frac{C_M}{\varrho}a_\ell(s),
\tag{29}
$$
$$
|f'-(f_\ell^0)'|
\le C b_\ell(s)\mu(s)e^{\mu(s)}
\le\frac{C_M}{\varrho}b_\ell(s).
\tag{30}
$$

This proof only uses \(|q|\), so it applies to the complex potentials above and gives constants uniform under the common bound (16). It does not invoke a selfadjoint spectral asymptotic theorem.

At \(r=1/2\), equations (24), (29), and (30) give

$$
\begin{aligned}
f_{\rm L}-f_{\rm L}^{\,0}
&=O_E(\varrho^{-5/2}e^{\eta/2}),&
f_{\rm L}'-(f_{\rm L}^{\,0})'
&=O_E(\varrho^{-3/2}e^{\eta/2}),\\
f_{\rm R}-f_{\rm R}^{\,0}
&=O_E(\varrho^{-3/2}e^{\eta/2}),&
f_{\rm R}'-(f_{\rm R}^{\,0})'
&=O_E(\varrho^{-1/2}e^{\eta/2}).
\end{aligned}
\tag{31}
$$

The sign introduced by differentiating \(s=1-r\) is included in the right derivatives. The unperturbed functions and their derivatives obey the respective bounds with one fewer inverse power of \(\varrho\). Therefore

$$
W_r(f_{\rm L},f_{\rm R})
=W_r(f_{\rm L}^{\,0},f_{\rm R}^{\,0})
+O_E(\varrho^{-2}e^\eta),
\tag{32}
$$

where the unperturbed Wronskian on the right is evaluated at \(r=1/2\); its two factors solve different reference equations, so constancy of that unperturbed Wronskian is neither asserted nor needed.

## Midpoint Wronskian

Choose the sign of \(\zeta\) so that \(\operatorname{Re}\zeta\ge0\), and use the usual branch of its half powers there. Write

$$
A=\frac\zeta2-\frac{3\pi}4,\qquad
B=\frac\zeta2-\frac\pi4.
\tag{33}
$$

The large-argument Bessel expansions and their differentiated form give, at the midpoint,

$$
\begin{aligned}
f_{\rm L}^{\,0}
&=2\sqrt{\frac2\pi}\,\zeta^{-3/2}\cos A
+O(\varrho^{-5/2}e^{\eta/2}),\\
(f_{\rm L}^{\,0})'
&=-2\sqrt{\frac2\pi}\,\zeta^{-1/2}\sin A
+O(\varrho^{-3/2}e^{\eta/2}),\\
f_{\rm R}^{\,0}
&=\sqrt{\frac2\pi}\,\zeta^{-1/2}\cos B
+O(\varrho^{-3/2}e^{\eta/2}),\\
(f_{\rm R}^{\,0})'
&=\sqrt{\frac2\pi}\,\zeta^{1/2}\sin B
+O(\varrho^{-1/2}e^{\eta/2}).
\end{aligned}
\tag{34}
$$

These fixed-index expansions are uniform on the closed right half-plane; see [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3) and [10.17.9](https://dlmf.nist.gov/10.17.E9). The leading Wronskian is

$$
\frac4{\pi\zeta}
\bigl(\cos A\sin B+\sin A\cos B\bigr)
=\frac4{\pi\zeta}\sin(\zeta-\pi)
=-\frac4{\pi\zeta}\sin\zeta.
\tag{35}
$$

Equations (32)–(35) imply

$$
W_r(f_{\rm L},f_{\rm R})
=-\frac4{\pi\zeta}\sin\zeta
+O_E(\varrho^{-2}e^\eta).
\tag{36}
$$

The normalized solutions and \(\sin\zeta/\zeta\) are even in \(\zeta\), so the result holds also in the left half-plane. Substitution into (22), with \(\zeta=L(m)g\), proves (3), because \(L\) is bounded above and away from zero on \(E\).

## Large-parameter consequence

Write \(L_{\rm c}(m)=L(1-m)\). Period transversality gives, for every \(E\Subset\mathcal D\), a constant \(c_E>0\) such that

$$
\max\left\{
|\operatorname{Im}(L(m)g)|,\,
|\operatorname{Im}(iL_{\rm c}(m)g)|
\right\}
\ge c_E|g|,
\qquad m\in E.
\tag{37}
$$

The explicit linear-algebra bound and its period proof are recorded in [the companion note](complex-gap-period-transversality.md). Enlarge \(E\) to \(E\cup(1-E)\) when applying (3). For whichever phase attains the maximum in (37), use

$$
|\sin(x+iy)|^2=\sin^2x+\sinh^2y.
\tag{38}
$$

For sufficiently large \(|g|\), the sine term has modulus at least \(e^{c_E|g|}/3\), and the error in (3) or (4) is smaller than half its leading term. Thus, after increasing \(R_E\),

$$
\boxed{
\max\{|\Delta_m(g^2)|,\ |C_m(g^2)|\}
\ge \frac{e^{c_E|g|}}{6\pi|g|},
\qquad m\in E,\quad |g|\ge R_E.
}
\tag{39}
$$

Both higher targets require

$$
\Delta_m(h)^2=C_m(h)^2,\qquad
hC_m(h)^2=-\frac1{4\pi^2}.
\tag{40}
$$

At such a point, \(h=g^2\ne0\) and

$$
|\Delta_m(g^2)|=|C_m(g^2)|=\frac1{2\pi|g|}.
\tag{41}
$$

Equations (39) and (41) are incompatible for large \(|g|\), uniformly over \(E\). Hence higher-target solutions cannot escape to \(|h|=\infty\) while \(m\) stays in a compact subset of \(\mathcal D\).

This result supplies the large-parameter input for compactness and for the open-neighborhood exclusion proved in the companion period note. It does not itself exclude targets at bounded \(h\) for every \(m\in\mathcal D\).
