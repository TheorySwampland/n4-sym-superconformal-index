# Sharp rank-one hook pressure

The first grand-fugacity coefficient of the complete hook trace has a sharp two-scale threshold at $C=3$. For every $1<C<3$, fixed strict tangential radii and phases give pressure greater than the hook vacuum pressure when $h=e^{-CT}$ and $|z|=T\downarrow0$. This produces a lower bound for the complete joint coefficient norm, rather than only a gauge-integrand saddle. For $C\geq3$, this rank-one excess pressure is nonpositive for every tangential parameter in the closed bidisk and every complex hook phase. Neither statement decides convergence of the full grand-fugacity series.

## Exact coefficient

Set

$$
c_m=h^m(1-(-z)^m),\qquad
Z_c=\prod_{m\geq1}(1-c_m)^{-1},\qquad
\mathcal G=\operatorname{Tr}(\Psi_c\mathsf R_\xi),\qquad
F=\frac{\mathcal G}{R_\infty},\qquad
M_m=(1-q^m)(1-u^m).
$$

The exact normalized Haar formula in [ward-hook-resummation.md](ward-hook-resummation.md) gives, at rank one,

$$
\boxed{
K_1(h,z;q,u):=[\xi]F
=Z_c\exp\!\left[\sum_{m\geq1}\frac1m
\left(1-\frac{M_m}{1-c_m}\right)\right].
}
\tag{1}
$$

At $N=1$, $|\operatorname{Tr}U^m|^2=1$, so the Haar integral has already been performed. Equation (1) is a coefficient of the complete normalized trace. Its exponent is not a remaining integrand action. At $z=0$ it reduces exactly to

$$
K_1(h,0;q,u)=\frac{(qu;h)_\infty}{(q;h)_\infty(u;h)_\infty}.
\tag{2}
$$

Equivalently, $K_1=[\xi](\mathcal G-R_\infty Z_c)$. The raw first coefficient $[\xi]\mathcal G$ includes a separate scalar counterterm, displayed in (14). Suppression of $K_1$ relative to $Z_c$ therefore does not mean suppression of the raw first coefficient.

## Two-scale asymptotic

Fix $C>1$, put $h=e^{-CT}$ and $z=Tw$ with $|w|\leq1$, and let $T\downarrow0$. Define

$$
L(q,u)=\operatorname{Li}_2(q)+\operatorname{Li}_2(u)-\operatorname{Li}_2(qu),
\qquad M=(1-q)(1-u).
$$

For every fixed strict bidisk $|q|,|u|\leq r<1$, uniformly in $|w|\leq1$,

$$
\boxed{
\log K_1=\frac{\Phi_C(q,u;w)}T+\Psi_C(q,u;w)+O_{C,r}(T),
\qquad
\Phi_C=\frac{L(q,u)}C-\frac{Mw}{C(C-w)},
}
\tag{3}
$$

where the constant term is

$$
\Psi_C
=\frac12\log\frac{1-qu}{(1-q)(1-u)}
+\log\frac C{C-w}
+\frac{Mw^2}{2(C-w)^2}
+\frac{(1-q^2)(1-u^2)w^2}{8C^2}.
\tag{4}
$$

All logarithms use their analytic branches from the open bidisk and $w=0$. In particular, $K_1=\exp(\Psi_C)\exp(\Phi_C/T)(1+O(T))$ has a nonzero limiting prefactor. Replacing $h=e^{-CT}$ by $h=1-CT$ leaves the leading function $\Phi_C$ unchanged; it changes the constant term.

To prove (3), let $d_m=1-e^{-CmT}$ and $x_m=(-Tw)^m/(e^{CmT}-1)$. The perturbation from (2) is exactly

$$
\log\frac{K_1(h,Tw)}{K_1(h,0)}
=\sum_{m\geq1}\left[-\log(1+x_m)
+\frac{M_m}{m d_m}\frac{x_m}{1+x_m}\right].
\tag{5}
$$

For $m\geq2$ and $T\leq1/2$,
$|x_m|\leq T^{m-1}/(Cm)$ and $d_m^{-1}\leq1+(CmT)^{-1}$.
These bounds make the sum over $m\geq3$ be $O_C(T)$, uniformly for $|q|,|u|\leq1$. The $m=2$ term is $M_2w^2/(8C^2)+O_C(T)$. For $m=1$,

$$
\frac1{1-h(1+Tw)}-\frac1{1-h}
=\frac{w}{C(C-w)T}-\frac{w^2}{2(C-w)^2}+O_C(T),
$$

and its logarithmic contribution tends to $\log(C/(C-w))$. Finally, expansion of (2) gives $L/(CT)+\frac12\log((1-qu)/((1-q)(1-u)))+O(T)$. Its remainder is bounded explicitly by

$$
\frac{CT}{12}\left[
\frac{|q|}{1-|q|}+\frac{|u|}{1-|u|}+\frac{|qu|}{1-|qu|}
\right],
\tag{6}
$$

using $|(1-e^{-x})^{-1}-x^{-1}-1/2|\leq x/12$. This proves the stated strict-radius uniformity and controls radial approaches for which the displayed remainder is small.

## Sharp complex-phase threshold

Let $A_0=\pi^2/6$ and $D=A_0-L(q,u)$. The vacuum has
$\log Z_c(e^{-CT},Tw)=A_0/(CT)+O_C(|\log T|)$, uniformly for $|w|\leq1$; its ratio to $(h;h)_\infty^{-1}$ tends to $C/(C-w)$.
Thus the rank-one excess pressure is

$$
P_C(q,u;w)=\Re\Phi_C-\frac{A_0}C
=-\frac{\Re D}C-\Re\frac{Mw}{C(C-w)}.
$$

The Möbius image $w/(C-w)$ of the unit circle has center $1/(C^2-1)$ and radius $C/(C^2-1)$. Consequently

$$
\boxed{
\max_{|w|\leq1}P_C(q,u;w)
=-\frac{\Re D}C+
\frac{C|M|-\Re M}{C(C^2-1)}.
}
\tag{7}
$$

The following inequality holds throughout the closed bidisk:

$$
\boxed{\qquad \Re D\geq\frac{|M|}{2}.\qquad}
\tag{8}
$$

Here is a direct proof. On the distinguished boundary, write $q=e^{ix}$ and $u=e^{iy}$ with $x,y\in[0,2\pi]$. The Fourier series
$\Re\operatorname{Li}_2(e^{i\theta})=A_0-\pi\theta/2+\theta^2/4$ gives $\Re D=xy/2$ when $x+y\leq2\pi$. Simultaneously reflecting $x,y$ about $\pi$ handles the other case and preserves $\Re D$ and $|M|$. For $x+y\leq2\pi$,

$$
\Re D=\frac{xy}{2}
\geq2\sin(x/2)\sin(y/2)=\frac{|M|}{2}.
$$

For every $|\eta|=1$, $\Re(D-\eta M/2)$ is separately harmonic and continuous on the closed bidisk. Its boundary values are nonnegative by the preceding inequality. Applying the harmonic minimum principle in each variable and then taking the minimum over $\eta$ proves (8). In the open bidisk it is strict: a zero interior value for one $\eta$ would force this nonnegative harmonic function to be identically zero, whereas its value at $q=u=0$ is $A_0-\Re\eta/2>0$.

Since $\Re M\geq-|M|$, equations (7)–(8) imply

$$
(C^2-1)\Re D+\Re M-C|M|
\geq\frac{(C-3)(C+1)}2|M|.
\tag{9}
$$

Therefore $\max_wP_C\leq0$ for every $C\geq3$ and every $q,u$ in the closed bidisk. At fixed strict parameters the inequality is strict even at $C=3$. This is a statement about the exact rank-one coefficient; it does not bound higher grand rank.

There is an explicit uniform margin on strict disks. For $|q|\leq Q<1$, $|u|\leq U<1$, the two Poisson kernels are bounded below by $(1-Q)/(1+Q)$ and $(1-U)/(1+U)$. The boundary average of $\Re(D-\eta M/2)$ is $A_0-\Re\eta/2\geq A_0-1/2$. The preceding nonnegativity proof thus gives

$$
\Re D-\frac{|M|}{2}\geq\kappa_{Q,U},\qquad
\kappa_{Q,U}=\frac{1-Q}{1+Q}\frac{1-U}{1+U}\left(A_0-\frac12\right)>0,
\qquad
\max_wP_C\leq-\frac{\kappa_{Q,U}}C
-\frac{(C-3)|M|}{2C(C-1)}\quad(C\geq3).
\tag{9a}
$$

## Strict-radius witness below three

For $q=u=e^{i\varepsilon}$, $w=1$, and $0<\varepsilon\leq\pi$, equation (3) gives the exact boundary excess

$$
P_C(e^{i\varepsilon},e^{i\varepsilon};1)
=-\frac{\varepsilon^2}{2C}
+\frac{2\cos\varepsilon(1-\cos\varepsilon)}{C(C-1)}
=\frac{(3-C)\varepsilon^2}{2C(C-1)}
-\frac{7\varepsilon^4}{12C(C-1)}+O_C(\varepsilon^6).
\tag{10}
$$

This follows either from the Fourier formula above or from $L(q,q)=-2\operatorname{Li}_2(-q)$. It yields explicit fixed strict radii. For any $1<C<3$, put

$$
\delta=3-C,\qquad
\varepsilon^2=\min\!\left\{\frac14,\frac{3\delta}{7}\right\},\qquad
r=1-\frac{\varepsilon^2\delta}{16C},\qquad q=u=re^{i\varepsilon}.
$$

Then $0<r<1$ is independent of $T$, and

$$
\boxed{
P_C(re^{i\varepsilon},re^{i\varepsilon};1)
\geq g_C:=\frac{\varepsilon^2\delta}{8C(C-1)}>0.
}
\tag{11}
$$

Indeed, $2\cos\varepsilon(1-\cos\varepsilon)\geq\varepsilon^2-7\varepsilon^4/12$ first gives a boundary gap at least $2g_C$. For $0<\varepsilon\leq1/2$,
$0\leq\frac{d}{ds}\Re[-2\operatorname{Li}_2(-se^{i\varepsilon})]\leq2$ on $0<s\leq1$, and the real quadratic term $\Re(1-se^{i\varepsilon})^2$ changes by at most $2(1-r)$ between $r$ and one. The loss in the excess pressure is therefore at most $2(1-r)/(C-1)=g_C$. This proves (11) without using a boundary parameter in the final estimate.

## Complete norm implication

Fix any $0<\rho<1$ and the strict pair from (11). Let $\|\cdot\|_{\rho,r,r,H,T}$ denote the joint absolute coefficient norm in $\xi,q,u,h,z$, with $H=e^{-CT}$. Evaluation of one grand coefficient gives

$$
\|F\|_{\rho,r,r,H,T}
\geq\rho\,|K_1(H,T;re^{i\varepsilon},re^{i\varepsilon})|.
\tag{12}
$$

This lower bound holds even if the full norm is infinite. Equations (3) and (11) imply

$$
\liminf_{T\downarrow0}T\log\|F\|_{\rho,r,r,e^{-CT},T}
\geq\frac{A_0}C+g_C,
\qquad
\liminf_{T\downarrow0}T\log
\frac{\|F\|_{\rho,r,r,e^{-CT},T}}{Z_c(e^{-CT},T)}
\geq g_C.
\tag{13}
$$

The same conclusion holds for the unnormalized complete hook trace $\mathcal G$. Explicitly,

$$
[\xi]\mathcal G
=K_1-\frac{1-qu}{(1-q)(1-u)}Z_c.
\tag{14}
$$

The second term has only the vacuum pressure, so it is exponentially smaller than $K_1$ at the fixed strict witness. Thus it cannot cancel the lower bound. Equivalently, multiplication or division by the complete $R_\infty$ has a finite coefficient norm independent of $T$ at these fixed strict radii.

Consequently, for $1<C<3$, no bound by a $T$-independent multiple of the hook vacuum can hold for the full joint norm along $h=e^{-CT}$, $|z|=T$. This is an actual trace-coefficient obstruction to extending the real native domination with unchanged vacuum pressure. Rank one remains analytic at every fixed small $T$ in this region; its growth alone does not prove loss of a nonzero grand-fugacity radius, nor does it disprove a character estimate allowing an additional factor $B^b\dim\mu$. Establishing either stronger conclusion requires further control of the complete grand-rank series or of degree and tail extraction.

The same obstruction applies to the positive two-letter vacuum $Z_2(h,T)=\prod_m(1-h^m(1+T^m))^{-1}$. Indeed, $Z_c(e^{-CT},T)/Z_2(e^{-CT},T)\to1$, since their $m=1$ factors agree and the sum of logarithmic differences for $m\geq2$ is $O_C(T)$. For every $0\leq B<3$, choose $\max\{1,B\}<C<3$. Then $h(1+BT)\leq1$ for all sufficiently small $T$, while (13) rules out any $T$-independent $Z_2(h,T)$ majorant for the complete norm on that domain. This is a sharp obstruction to reducing the factor three in the domain of such a vacuum majorant; it is not a lower bound on every possible tail factor in a character estimate.

## Global rank-one disk bound

The upper side also has a global rank-one form with real $h$, without requiring real $q,u$. Set $\delta=1-h$, $s=h|z|$, and assume

$$
0<h<1,\qquad s\leq\frac\delta3,
\qquad |q|\leq Q<1,\quad |u|\leq U<1.
$$

Write

$$
g_1(q,u)=\frac{1-qu}{(1-q)(1-u)},\qquad
S(h,z;q,u)=-\sum_{m\geq1}\frac{M_m c_m}{m(1-c_m)}.
$$

Then the exact identities are

$$
K_1=g_1Z_c e^S,\qquad
[\xi]\mathcal G=g_1Z_c(e^S-1).
\tag{15}
$$

At $z=0$, splitting the sum at $m\delta\approx1$ gives
$S(h,0)=-D/\delta+O(1+\log(1/\delta))$, uniformly on the closed tangential bidisk. For example, compare $(e^{m\varepsilon}-1)^{-1}$ with $(m\varepsilon)^{-1}$ for $\varepsilon=-\log h$, then use $\varepsilon=\delta+O(\delta^2)$.

The $m=1$ change is exactly $-Mhz/[\delta(\delta-hz)]$. Its maximal real part on $|hz|\leq s$ is at most $|M|/(2\delta)$ when $s/\delta\leq1/3$. The total change from $m\geq2$ is absolutely bounded by

$$
\sum_{m\geq2}\frac{4s^m}{m(1-h^m)(1-h^m-s^m)}
\leq\frac{9}{2\delta^2}\sum_{m\geq2}\frac{s^m}{m}
\leq\frac38.
\tag{16}
$$

Here $1-h^m\geq\delta$ and $s^m\leq\delta/9$ for $m\geq2$. By (9a),

$$
\Re S\leq-\frac{\kappa_{Q,U}}\delta
+O(1+\log(1/\delta)),
\tag{17}
$$

so $e^S$ is uniformly bounded on the whole domain, and is exponentially suppressed near $h=1$. Away from $h=1$, uniform boundedness follows directly from the convergent defining sum. Since $|Z_c(h,z)|\leq Z_2(h,|z|)$, there is a finite constant $B_{Q,U}$ such that

$$
\boxed{
|K_1(h,z;q,u)|+|[\xi]\mathcal G(h,z;q,u)|
\leq B_{Q,U}Z_2(h,|z|),\qquad
h(1+3|z|)\leq1.
}
\tag{18}
$$

Thus the rank-one grand kernel is suppressed relative to the vacuum near the boundary, whereas the raw first coefficient approaches its counterterm $-g_1Z_c$ and remains bounded relative to that vacuum. Cauchy estimates on larger strict $q,u,z$ circles transfer (18) to their coefficient norms on smaller circles. This statement still keeps $h$ real, and gives neither an $h$ coefficient norm nor a bound on higher grand rank.
