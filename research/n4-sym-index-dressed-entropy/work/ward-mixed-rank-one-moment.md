# Mixed rank-one marked moment

The native rank-one source admits a uniform exponential bound in every source degree, with both independent parameters retained. The norm below is joint in the thermal variable $h$, the bath fugacity $q$, and the native Macdonald parameter $u$. The source before the external Cauchy factor has universal base $32$, and the complete paired rank-one source has universal base $64$. The proof keeps the complete scalar bath and the original cycle centralizers. Its analytic input is a complex bidisk dilogarithm inequality with a positive margin on every strict bidisk.

The external factor $\Pi_h$ is restored by an exact cycle convolution at the end. No bound for the unrestricted rank sum is asserted. The finite source and its grand normalization are defined in [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md) and [ward-generic-growing-tail.md](ward-generic-growing-tail.md).

## Statement and native source

For a Taylor series in $h,q,u$, write $\|\cdot\|_{H,Q,U}$ for the sum of the absolute coefficients weighted by the indicated radii. Put

$$
\mathcal Z(H)=(H;H)_\infty^{-1},
\qquad
F(h;q,u)=\frac{(qu;h)_\infty}{(q;h)_\infty(u;h)_\infty},
\qquad
\delta=1-H.
\tag{1}
$$

For every fixed $0\leq Q,U<1$, there is $A_*(Q,U)<\infty$ such that, simultaneously for every $r\geq0$, every $\eta\vdash r$, and every $0\leq H<1$,

$$
\boxed{
\left\|
F(h;q,u)\,
s_{\eta'}\!\left[\frac{(1-q)(1-u)}{(1-h)^2}\right]
\right\|_{H,Q,U}
\leq
A_*(Q,U)\,32^r f^\eta\,
\delta^{-r}\mathcal Z(H).
}
\tag{2}
$$

The constant $32$ is independent of all three radii. All alphabet operations in (2) are plethystic, so the $m$th power-sum of the displayed alphabet is
$(1-q^m)(1-u^m)/(1-h^m)^2$.

To identify this with the actual native rank-one source, the finite norm and scalar mass are

$$
D_{1,(k)}=\frac{(u;h)_k}{(h;h)_k},
\qquad
W_1=\frac1{(u;h)_\infty}.
$$

The $h$-binomial identity gives

$$
W_1\sum_{k\geq0}q^kD_{1,(k)}
=F(h;q,u).
\tag{3}
$$

In one variable $Z=z$, every balanced power-sum insertion satisfies
$p_\nu(z)p_\nu(z^{-1})=1$. Therefore the asymmetric source

$$
\operatorname{Exp}\!\left[\frac{Az}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)Bz^{-1}}{1-h}\right]
$$

has the exact Schur contraction

$$
\boxed{
W_1\langle K_1(A,B),s_\eta[AB]\rangle_{A,B}
=(-1)^rF(h;q,u)\,
s_{\eta'}\!\left[\frac{(1-q)(1-u)}{(1-h)^2}\right].
}
\tag{4}
$$

The sign uses
$(-1)^{\ell(\nu)}\chi^\eta(\nu)=(-1)^r\chi^{\eta'}(\nu)$.
Thus (2) bounds the complete marked rank-one bath in (4).

## Positive scalar bath

The scalar bath has the positive joint expansion

$$
\boxed{
F(h;q,u)=
\sum_{a,b\geq0}
\frac{q^au^bh^{ab}}{(h;h)_a(h;h)_b}.
}
\tag{5}
$$

Indeed, sum first over $b$, obtaining $(uh^a;h)_\infty^{-1}$, and then use
$(uh^a;h)_\infty^{-1}=(u;h)_a/(u;h)_\infty$ and the $h$-binomial identity. Consequently

$$
|F(h;q,u)|\leq F(H;Q,U)
\quad\text{for }|h|\leq H,\ |q|\leq Q,\ |u|\leq U.
\tag{6}
$$

The elementary inequality

$$
(1-x)(1-QUx)\leq(1-Qx)(1-Ux),
\qquad 0\leq x,Q,U<1,
$$

also gives

$$
F(H;Q,U)
\leq\frac{1-QU}{(1-Q)(1-U)}\,\mathcal Z(H).
\tag{7}
$$

The stronger marked estimate below uses the strict pressure deficit of this same bath.

## Complex dilogarithm gap

Define, continuously on the closed bidisk,

$$
A_0=\frac{\pi^2}{6},
\qquad
L(q,u)=\operatorname{Li}_2(q)+\operatorname{Li}_2(u)
-\operatorname{Li}_2(qu),
\qquad
D=A_0-L,
\qquad
M=(1-q)(1-u),
$$

and set

$$
c_*=\frac12-\frac{(\log2)^2}{A_0}>\frac15.
\tag{8}
$$

The complex gap is

$$
\boxed{
\Re D-\frac{(\Im L)^2}{4A_0}
\geq c_*|M|,
\qquad |q|,|u|\leq1.
}
\tag{9}
$$

There is a strict version that is useful uniformly in a complex thermal direction. If $|q|\leq Q_0<1$, $|u|\leq U_0<1$, put

$$
\kappa_0=
\frac{1-Q_0}{1+Q_0}\,
\frac{1-U_0}{1+U_0}\,
(A_0-c_*)>0.
$$

Then for every real $t$,

$$
\boxed{
\Re D+A_0t^2+t\Im L
\geq c_*|M|+\kappa_0(1+t^2).
}
\tag{10}
$$

### Boundary proof

On the distinguished boundary, write $q=e^{ix}$ and $u=e^{iy}$. Conjugating both variables if necessary permits $x,y\geq0$ and $x+y\leq2\pi$. The cosine series for the dilogarithm gives

$$
\Re D=\frac{xy}{2}.
$$

Write

$$
V=\Im L
=\operatorname{Cl}_2(x)+\operatorname{Cl}_2(y)
-\operatorname{Cl}_2(x+y).
$$

For fixed $x$, the derivative

$$
\partial_yV
=\log\frac{\sin((x+y)/2)}{\sin(y/2)}
$$

changes sign once, from positive to negative, on $0<y<2\pi-x$. Since $V=0$ at both endpoints, $V\geq0$.

For $0<t<2\pi$, the function
$a(t)=\log[t/(2\sin(t/2))]$ is increasing, and

$$
\operatorname{Cl}_2(t)
=t(1-\log t)+\int_0^t a(v)\,dv.
$$

Monotonicity of $a$ therefore implies

$$
0\leq V\leq
E(x,y):=(x+y)\log(x+y)-x\log x-y\log y.
$$

The entropy expression satisfies

$$
E(x,y)\leq2\log2\,\sqrt{xy}.
\tag{11}
$$

For completeness, put $x=ae^s$, $y=ae^{-s}$ and use symmetry to take $s\geq0$. Then

$$
\frac{E(x,y)}a
=2\cosh s\log(2\cosh s)-2s\sinh s.
$$

Its derivative is
$2\cosh s[\tanh s\log(2\cosh s)-s]\leq0$.
The last inequality follows because
$s\coth s-\log(2\cosh s)$ has derivative
$(\tanh s-s)/\sinh^2s\leq0$ and tends to zero at infinity.
The value at $s=0$ is $2\log2$, proving (11).

It follows that

$$
\Re D-\frac{V^2}{4A_0}
\geq c_*xy
\geq c_*|M|,
$$

where
$|M|=4\sin(x/2)\sin(y/2)\leq xy$.
This proves (9) on the distinguished boundary.

### Bidisk extension

For fixed real $t$ and fixed $|\zeta|=1$, consider

$$
\Phi(q,u)
=\Re D+A_0t^2+t\Im L-c_*\Re(\zeta M).
$$

This function is separately harmonic in $q,u$ and nonnegative on the distinguished boundary by the completed-square form of the boundary inequality. Applying the Poisson formula in both variables proves $\Phi\geq0$ throughout the bidisk. Minimizing over $t$ and choosing $\zeta$ with $\Re(\zeta M)=|M|$ proves (9).

On the strict bidisk, each Poisson kernel is bounded below by $(1-Q_0)/(1+Q_0)$ or $(1-U_0)/(1+U_0)$, respectively. Since the boundary function is nonnegative, its double Poisson integral is at least the product of these lower bounds times its boundary mean. That mean is

$$
\Phi(0,0)=A_0(1+t^2)-c_*\Re\zeta
\geq(A_0-c_*)(1+t^2).
$$

Choosing $\zeta$ as above gives (10).

## Exponential moment on the thermal circle

Fix strict radii $Q_0,U_0$, and define

$$
\Delta=A_0-L(Q_0,U_0)
=\sum_{m\geq1}\frac{(1-Q_0^m)(1-U_0^m)}{m^2}>0,
\qquad
K=\max\!\left\{1,\ \pi\sqrt{\frac8{5\Delta}}\right\}.
\tag{12}
$$

Consider the entire auxiliary source

$$
\mathcal E(z;h,q,u)
=F(h;q,u)\exp\!\left[\frac{zM}{(1-h)^2}\right].
$$

There are constants $C<\infty$ and $\kappa>0$, depending only on $Q_0,U_0$, such that

$$
\boxed{
|\mathcal E(z;h,q,u)|
\leq C\,\mathcal Z(H)e^{-\kappa/(1-H)}
}
\tag{13}
$$

whenever

$$
|h|=H<1,\quad |q|\leq Q_0,\quad |u|\leq U_0,
\quad |z|\leq\frac{1-H}{10}.
$$

Here the source radius $1/10$ is universal.

### Inner arc

Write $H=e^{-\varepsilon}$, $h=He^{i\theta}$ with $-\pi\leq\theta\leq\pi$, and $s=\varepsilon-i\theta$. First assume

$$
|\theta|\leq K(1-H),
\qquad
\varepsilon\leq\frac1{4\sqrt{1+K^2}}.
$$

Then $|s|\leq1/4$ and
$|1-e^{-s}|\geq|s|/\sqrt2$.
The absolutely convergent logarithmic series gives, uniformly on these strict parameter disks,

$$
\log F
=\frac{L(q,u)}s
+\frac12\log\frac{1-qu}{(1-q)(1-u)}
+O_{Q_0,U_0,K}(|s|).
\tag{14}
$$

To justify the uniform remainder, use

$$
g(w)=\frac1{1-e^{-w}}-\frac1w-\frac12.
$$

On the fixed right-half-plane sector $|\Im w|\leq K\Re w$, one has $|g(w)|\leq C_K|w|$: near zero this is the convergent Taylor expansion, while away from zero the sector keeps $1-e^{-w}$ away from its nonzero imaginary-axis roots. Summing this bound against
$(q^m+u^m-(qu)^m)/m$ proves (14).

Put $t=\theta/\varepsilon$. Since

$$
\Re\frac Ls
=\frac{\Re L-t\Im L}{\varepsilon(1+t^2)},
$$

equation (10) implies

$$
\Re\frac Ls
\leq\frac{A_0-\kappa_0}{\varepsilon}
-\frac{c_*|M|}{\varepsilon(1+t^2)}.
$$

The source perturbation is bounded by

$$
\frac{|z||M|}{|1-h|^2}
\leq\frac{|M|}{5\varepsilon(1+t^2)}.
$$

Here $1-H\leq\varepsilon$ was used. Because $c_*>1/5$, the perturbation fits inside the retained deficit, and

$$
\log|\mathcal E|
\leq\frac{A_0-\kappa_0}{\varepsilon}+O_{Q_0,U_0,K}(1).
\tag{15}
$$

### Outer arc

On $|\theta|>K(1-H)$, positivity (6) gives

$$
\log|F(h;q,u)|
\leq\log F(H;Q_0,U_0)
=\frac{A_0-\Delta}{\varepsilon}+O_{Q_0,U_0}(1).
$$

For $H\geq1/2$,

$$
|1-He^{i\theta}|^2
\geq(1-H)^2+\frac{2\theta^2}{\pi^2},
\qquad
\varepsilon\leq2(1-H).
$$

Using $|M|\leq4$, the choice of $K$ in (12) gives

$$
\frac{|z||M|}{|1-h|^2}
\leq\frac{2\pi^2}{5K^2\varepsilon}
\leq\frac{\Delta}{4\varepsilon}.
$$

Consequently

$$
\log|\mathcal E|
\leq\frac{A_0-3\Delta/4}{\varepsilon}
+O_{Q_0,U_0}(1).
\tag{16}
$$

### Comparison with the partition function

The elementary bounds, valid for $0<\varepsilon\leq1/2$, are

$$
\frac{A_0}{\varepsilon}-\frac52
-\frac12\log\frac1\varepsilon
\leq\log\mathcal Z(e^{-\varepsilon})
\leq\frac{A_0}{\varepsilon}.
\tag{17}
$$

Indeed, use
$1/x-1/2\leq(e^x-1)^{-1}\leq1/x$
in
$\log\mathcal Z(e^{-\varepsilon})
=\sum_{m\geq1}[m(e^{m\varepsilon}-1)]^{-1}$.
For the lower bound, retain $m\leq\lfloor1/\varepsilon\rfloor$; the omitted square-sum tail costs at most $2$ and the harmonic sum costs at most $(1+\log(1/\varepsilon))/2$.

Equations (15)–(17), with $\varepsilon\leq2(1-H)$ near one, prove (13), for example with any sufficiently small positive
$\kappa\leq\min(\kappa_0,\Delta)/16$.
The logarithmic loss in (17) is absorbed by the strict exponential gap.
On the remaining compact interval $H\leq H_0<1$, increase $C$: use (6), $|M|\leq4$, $|1-h|\geq1-H_0$, $|z|\leq1/10$, and $\mathcal Z(H)\geq1$. This completes the full-circle bound for every $H<1$.

## Joint coefficient transfer

For target radii $Q,U<1$, choose

$$
Q_0=\frac{1+Q}{2},
\qquad
U_0=\frac{1+U}{2}.
$$

Let

$$
J_n(h,q,u)=
\frac{F(h;q,u)M^n}{n!(1-h)^{2n}}
=[z^n]\mathcal E(z;h,q,u).
$$

The full joint coefficient estimate is

$$
\boxed{
\|J_n\|_{H,Q,U}
\leq A_1(Q,U)\,16^n\delta^{-n}\mathcal Z(H),
\qquad n\geq0,\quad 0\leq H<1.
}
\tag{18}
$$

To prove it, enlarge only the thermal radius by

$$
H'=H+\frac{\delta^2}{4},
\qquad
\delta'=1-H',
\qquad
\frac{3\delta}{4}\leq\delta'\leq\delta.
$$

One has $H'\geq1/4$. Apply simultaneous Cauchy estimates on
$|h|=H'$, $|q|=Q_0$, $|u|=U_0$, and $|z|=\delta'/10$, then sum the three geometric coefficient bounds. Equation (13) gives

$$
\|J_n\|_{H,Q,U}
\leq
\frac{
C\mathcal Z(H')e^{-\kappa/\delta'}(10/\delta')^n
}{
(1-H/H')(1-Q/Q_0)(1-U/U_0)
}.
\tag{19}
$$

The thermal geometric loss is at most $4\delta^{-2}$. Moreover

$$
\frac{d}{dH}\log\mathcal Z(H)
=\sum_{m\geq1}\frac{H^{m-1}}{(1-H^m)^2}
\leq\frac{A_0}{(1-H)^2}.
\tag{20}
$$

For the inequality, apply the arithmetic-geometric mean bound
$1+H+\cdots+H^{m-1}\geq mH^{(m-1)/2}$ termwise. Integrating (20) yields

$$
\frac{\mathcal Z(H')}{\mathcal Z(H)}
\leq
\exp\!\left[A_0\left(\frac1{\delta'}-\frac1\delta\right)\right]
\leq e^{A_0/3}.
$$

The remaining loss is bounded uniformly:

$$
\delta^{-2}e^{-\kappa/\delta'}
\leq\delta^{-2}e^{-\kappa/\delta}
\leq\frac4{e^2\kappa^2}.
$$

Finally $10/\delta'\leq40/(3\delta)<16/\delta$. All other factors in (19) depend only on $Q,U$, proving (18). The radial enlargement is essential here: a bound only on positive real $h$ would not establish the joint Wiener norm.

## Original cycle sum

Frobenius expansion gives

$$
F\,s_{\eta'}\!\left[\frac{(1-q)(1-u)}{(1-h)^2}\right]
=
\sum_{\nu\vdash r}
\frac{\chi^{\eta'}(\nu)}{z_\nu}
F\prod_{m\geq1}
\left[
\frac{(1-q^m)(1-u^m)}{(1-h^m)^2}
\right]^{n_m},
\quad n_m=m_m(\nu).
\tag{21}
$$

Put $n=n_1$ and $s=\sum_{m\geq2}n_m$. The original centralizer is

$$
z_\nu=n!\prod_{m\geq2}m^{n_m}n_m!.
$$

The first factor $n!$ is already included in $J_n$ from (18). For each remaining cycle, retain both marks; its numerator norm is at most $4$ and its denominator norm is at most $\delta^{-2}$. Since $n+2s\leq r$, submultiplicativity and (18) give

$$
\left\|
\frac F{z_\nu}
\prod_{m\geq1}
\left[
\frac{(1-q^m)(1-u^m)}{(1-h^m)^2}
\right]^{n_m}
\right\|_{H,Q,U}
\leq
A_1\mathcal Z(H)\delta^{-r}
\frac{16^n4^s}{\prod_{m\geq2}m^{n_m}n_m!}.
\tag{22}
$$

The sum of the last weights has generating function

$$
\frac1{1-16x}
\exp\!\left(4\sum_{m\geq2}\frac{x^m}{m}\right).
$$

At $x=1/32$, its value is

$$
2\left(\frac{32}{31}\right)^4e^{-1/8}<3.
$$

All coefficients are nonnegative, so its degree-$r$ coefficient is at most $3\cdot32^r$. In particular, before applying a character bound, this proves the stronger cycle majorant

$$
\boxed{
\sum_{\alpha\vdash a}
\left\|
\frac{F\,M_\alpha}{z_\alpha(1-h)_\alpha^2}
\right\|_{H,Q,U}
\leq A_*(Q,U)\,32^a\delta^{-a}\mathcal Z(H),
\qquad
M_\alpha=\prod_{m\in\alpha}(1-q^m)(1-u^m),
}
\tag{23}
$$

where $A_*=3A_1$. Applying $|\chi^{\eta'}(\nu)|\leq f^\eta$ in (21) proves (2).

## Complete paired rank-one source

Put $\Pi_h(A,B)=\operatorname{Exp}[AB/(1-h)]$. The full paired rank-one source satisfies

$$
\boxed{
\left\|
W_1\langle\Pi_h(A,B)K_1(A,B),s_\eta[AB]\rangle_{A,B}
\right\|_{H,Q,U}
\leq
\frac{16}{15}A_*(Q,U)\,
64^r f^\eta\delta^{-r}\mathcal Z(H).
}
\tag{24}
$$

This follows directly from (23), with no new analytic estimate. Let $\alpha$ denote the cycles coming from the finite source, and let $\kappa$ denote those coming from $\Pi_h$. In the diagonal character test the final cycle partition is $\nu=\alpha\cup\kappa$. The exact contraction is

$$
\begin{aligned}
&W_1\langle\Pi_hK_1,s_\eta[AB]\rangle_{A,B}\\
&\quad=
\sum_{\substack{\alpha,\kappa\\|\alpha|+|\kappa|=r}}
(-1)^{\ell(\alpha)}
\chi^\eta(\alpha\cup\kappa)
\frac{z_{\alpha\cup\kappa}}{z_\alpha z_\kappa}
\frac{F\,M_\alpha}{z_\alpha(1-h)_\alpha^2}
\frac1{(1-h)_\kappa}.
\end{aligned}
\tag{25}
$$

Indeed, the two finite-source expansions contribute $z_\alpha^{-2}$, the Cauchy factor contributes $z_\kappa^{-1}$, and pairing with the character test contributes $\chi^\eta(\nu)z_\nu$. Although the uncontracted finite source has off-diagonal power-sum terms, the common $\kappa$ in the two Cauchy alphabets forces the two remaining cycle partitions to agree.

The residual combinatorial factor is

$$
\frac{z_{\alpha\cup\kappa}}{z_\alpha z_\kappa}
=\prod_{m\geq1}
\binom{m_m(\alpha)+m_m(\kappa)}{m_m(\alpha)}
\leq2^{\ell(\alpha)+\ell(\kappa)}
\leq2^r.
$$

Also

$$
\sum_{\kappa\vdash b}
\left\|\frac1{(1-h)_\kappa}\right\|_H
\leq p(b)\delta^{-b}
\leq2^b\delta^{-b},
$$

including $b=0$. Consequently (23) and $|\chi^\eta(\nu)|\leq f^\eta$ bound (25) by

$$
A_*f^\eta\mathcal Z(H)\delta^{-r}
2^r\sum_{a+b=r}32^a2^b
\leq
\frac{16}{15}A_*64^r f^\eta\delta^{-r}\mathcal Z(H),
$$

which proves (24).

The proof has retained the full mixed bath, both independent activity marks, and the original centralizer throughout. A fixed factor $\xi R_\infty$ from the complete rank-one grand summand can be absorbed into the prefactor at strict grand and tangential radii. Summation over unrestricted native rank requires an additional argument and is not included in this result.
