# Complete original coefficient bound from two transverse radii

Date: 2026-10-28. Fourteenth analytic batch, starting from `937bbcf`. Status: the **complete original** four-charge Gaussian ceiling at \(\alpha_\star=(1,544/3375,544/3375,0)\) is improved to below \(733/1000\), and its original shrinking-window upper rate is below \(183/250\). This improves both the inherited \(81/100\) ceiling and the new single-radius ceiling below \(741/1000\). The proof changes the full transverse Cauchy radius on two complementary original gauge sets, then bounds their complete signed sum. Every physical phase, source mode, scalar pole boundary, original SU term, and Gaussian charge tail remains. The bound is still above gravity; no signed amplitude, equality region, or counterexample is claimed. New derivations await independent review.

The unit entry, fourteenth coordination, and thirteenth continuation were read. The [joint first/second-mode envelope](joint-mode-global-pressure.md) and the saved complete slow-radius smoothing are used as inputs. The new radius choice and degree-four rational certificate are proved below. The Markdown style skill is applied. The [exact certificate](strong-phase-signed-current-certificate.py) uses rational arithmetic and two fixed polynomial intervals, with no parameter scan. No child assignment, unchanged-proof review, report edit, or commit was performed.

## Complete result

Write

\[
H=\frac{1088}{3375},\qquad
\alpha_\star=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\quad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

For the entire original coefficient array \(c_N\),

\[
\boxed{
s_+(\alpha_\star)
\le\max\left\{
\frac{91}{432}+\frac1{5000}+H\log5,
\frac3{25}+\frac1{30000}+H\log(20/3)
\right\}
<\frac{4940273}{6750000}<\frac{183}{250}.}
\tag{2}
\]

For every fixed Gaussian localization strength \(\kappa\ge4096\), the **full original four-charge norm** obeys

\[
\boxed{
\limsup_{N\to\infty}N^{-2}\log(1+\|c_N\|_{\kappa,\alpha_\star})
<\frac{81014381513}{110592000000}
<\frac{733}{1000}.}
\tag{3}
\]

The rank limit uses all integers and precedes shrinking the original charge window. The array on the left is not a retained phase packet or auxiliary insertion. The construction below accounts for its entire complementary gauge current exactly.

## Exact choice after the complete inner Cauchy integral

Keep the original physical source

\[
F_N(X,U)=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_m(U)p_{-m}(U)-1\}\right],
\quad
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad q=xuv/p.
\tag{4}
\]

Fix \(|x|=r_N=e^{-\delta_N}\), with \(\delta_N=1/\log(N+e)\). For each **original unitary matrix** and fixed scalar fugacity, take the entire inner coefficient

\[
C_{N,k}(U,x)=
\frac1{(2\pi i)^3}
\int_{|u|=|v|=|p|=t}
F_N(x,u,v,p;U)u^{-k_2}v^{-k_3}p^{-k_4}
\frac{du}{u}\frac{dv}{v}\frac{dp}{p}.
\tag{5}
\]

It is independent of \(t\) for \(0<t<1\). During the simultaneous radius change, \(|q|=r_Nt<1\), the regular physical source stays in its chamber, and the scalar pair factor is unchanged. Thus (5) is an equality of complete inner periods, with no omitted radial sidewall or scalar contact.

Put

\[
y(U)=\left|\frac{p_1(U)}N\right|^2,
\quad
\mathcal G_1=\{y\le7/12\},\quad
\mathcal G_2=\{y>7/12\},
\]
\[
t_1=\frac15\quad\text{on }\mathcal G_1,
\qquad
t_2=\frac3{20}\quad\text{on }\mathcal G_2.
\tag{6}
\]

These two sets partition the original gauge cycle, independently of every physical fugacity and charge. We may choose the corresponding radius in (5) pointwise in \(U\), and only then perform the complete gauge and outer scalar integrations. Equivalently, the two gauge-restricted holomorphic functions have coefficient arrays \(c_N^{(1)},c_N^{(2)}\) satisfying

\[
\boxed{c_N(a)=c_N^{(1)}(a)+c_N^{(2)}(a)}
\tag{7}
\]

on the original lattice, with the first array extracted on \(t_1\) and the second on \(t_2\). Their gauge boundary is not deformed. All three inner phase circles and the entire outer scalar phase circle are kept for both arrays. Hence this does not intersect restricted external phase masks on different tori.

The source and the two masks are invariant under common gauge rotation, so the usual normalized U lift preserves the SU current in (4). In particular, its exact \(-1\) subtraction remains.

## Physical head bound used on each full inner torus

For the boundary-mode envelope only, set \(x=e^{i\theta}\), and write

\[
s=|\sin(\theta/2)|,
\quad v=s\sqrt{1-s^2},
\quad y=|z_1|^2,
\quad q_2=|z_2|^2,
\quad z_m=N^{-1}p_m(U).
\]

The exact finite-rank moment constraint is

\[
(2y-1)_+^2\le q_2\le1.
\tag{8}
\]

The complete physical envelope proved in [joint-mode-global-pressure.md, equations (9)–(11)](joint-mode-global-pressure.md) is

\[
e_1:=\operatorname{Re}(f_1-1)
\le\max_{a\in[a_-,a_+]}
2\{B_t^2s^2+2aB_tv-a^2s^2\},
\]
\[
e_2:=\operatorname{Re}(f_2-1)
\le-8v^2+4h_tv,
\tag{9}
\]
\[
a_\pm=\frac{1\pm t}{1\mp t},
\qquad
B_t=\frac{2t\sqrt{1+t^2}}{1-t^2},
\qquad
h_t=\frac{4t^2+2t^4}{(1-t^2)^2}.
\]

The two modes use the **same** scalar phase and actual moments. In particular the first bound is at most \(2B_t^2\). The scalar boundary in (9) only evaluates a finite-mode envelope; the original index always remains on \(r_N<1\).

We prove the two complementary head bounds

\[
\boxed{
e_1y+\frac{e_2}{2}q_2
\le\frac{91}{432}
\quad(t=1/5,\ y\le7/12),}
\tag{10}
\]
\[
\boxed{
e_1y+\frac{e_2}{2}q_2
\le\frac3{25}
\quad(t=3/20,\ y\ge7/12).}
\tag{11}
\]

They cover every transverse phase, scalar phase, and original gauge configuration on their assigned sets.

## First radius

At \(t=1/5\),

\[
B_t^2=\frac{13}{72},\quad
B_t<\frac{17}{40},\quad
a_+=\frac32,\quad h_t=\frac{17}{96}.
\tag{12}
\]

If the second bound in (9) is nonpositive, discard only its nonpositive contribution to the upper estimate. The complete head is at most

\[
2B_t^2 y\le\frac{13}{36}\frac7{12}=\frac{91}{432}.
\tag{13}
\]

If that second bound is positive, then \(0\le v<h_t/2\). Since \(a^2>B_t^2\), the first bound in (9) is at most \(4a_+B_tv\le2a_+B_th_t\), while

\[
-4v^2+2h_tv\le h_t^2/4.
\]

Consequently the entire head is bounded by

\[
2\frac32\frac{17}{40}\frac{17}{96}\frac7{12}
+\frac14\left(\frac{17}{96}\right)^2
<\frac{91}{432}.
\tag{14}
\]

Both possible signs of the second activity are thus retained, proving (10).

## Second radius

At \(t=3/20\), use the fixed rational upper bounds

\[
a_-=\frac{17}{23},\quad a_+=\frac{23}{17},\quad
B_t< B:=\frac{311}{1000},\quad
B_t^2<B_2:=\frac{97}{1000},\quad
h_t<h:=\frac{12}{125}.
\tag{15}
\]

The exact squared quantities are
\(B_t^2=14724/152881\) and \(h_t=14562/152881\). Notice that \(a_-^2>B_2\).

For \(7/12\le y\le3/5\), a nonpositive second envelope gives the head bound \(2B_2(3/5)<3/25\). A positive second envelope is bounded exactly as in (14); the uniform margin is

\[
\frac3{25}-2\frac{23}{17}Bh-\frac{h^2}{4}
=\frac{9804}{265625}>0.
\tag{16}
\]

It remains to cover \(3/5\le y\le1\). Because \(s^2\ge v^2\), (9) and (15) imply, for some \(a\in[a_-,a_+]\),

\[
e_1y+\frac{e_2}{2}q_2
\le(4aBy+2hq_2)v
-\{2(a^2-B_2)y+4q_2\}v^2
\]
\[
\le\mathcal F(a,y,q_2):=
\frac{(2aBy+hq_2)^2}{2(a^2-B_2)y+4q_2}.
\tag{17}
\]

The last step maximizes a real quadratic over all \(v\ge0\), an allowed enlargement. The denominator is positive throughout the stated range.

On this interval, \(q_2/y\ge(2y-1)^2/y\ge1/15\). The derivative of \(\mathcal F\) in \(a\) has the sign of

\[
-2BB_2y+(4B-ah)q_2.
\]

It is positive, since

\[
\frac{4B-a_+h}{15}-2BB_2
=\frac{355483}{25500000}>0.
\tag{18}
\]

Therefore set \(a=a_+=23/17\). As a function of \(q_2\), (17) is the square of an affine function divided by a positive affine function, hence convex. Its maximum on (8) occurs at \(q_2=1\) or \(q_2=(2y-1)^2\).

For \(q_2=1\), the same convexity in \(y\) reduces the bound to \(y=3/5,1\). The two margins after multiplying by the positive denominator are

\[
\frac{665629779}{1806250000}>0,
\qquad
\frac{1233059}{72250000}>0.
\tag{19}
\]

For \(q_2=(2y-1)^2\), the required denominator-cleared inequality is \(P(y)>0\), where

\[
\begin{aligned}
P(y)={}&\frac3{25}
\{2(a_+^2-B_2)y+4(2y-1)^2\}\\
&-\{2a_+By+h(2y-1)^2\}^2\\
={}&\frac{
34014144-115008828y+118268831y^2
-25387392y^3-10653696y^4}{72250000}.
\end{aligned}
\tag{20}
\]

Here is a finite exact certificate over the whole interval. On each row, substitute \(y=l+(r-l)z\) and express \(P\) in the degree-four Bernstein basis \(\binom4jz^j(1-z)^{4-j}\). All coefficients have the common denominator \(270937500000\); their numerators are:

| Interval \([l,r]\) | \(j=0\) | \(j=1\) | \(j=2\) | \(j=3\) | \(j=4\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \([3/5,4/5]\) | 2704615074 | 884101167 | 302575811 | 577867038 | 1263880704 |
| \([4/5,1]\) | 1263880704 | 1949894370 | 3046630475 | 4107994875 | 4623971250 |

Every entry is positive. This proves (20) throughout \([3/5,1]\), and finishes (11). The two intervals are exact algebraic certificates, not sampled phase values.

## Entire higher source and finite-rank passage

The complete positive tail above the second mode is bounded by the saved quotient estimate

\[
\sum_{m\ge3}\frac{[e_m]_+}{m}
\le T(t):=
\frac{8(1+t^6)t^6}{3(1-t^2)(1-t^6)^2}.
\tag{21}
\]

The exact fixed-radius inequalities are

\[
T(1/5)=\frac{195325}{1098492192}<\frac1{5000},
\qquad
T(3/20)=\frac{49766966870400}{1601499515215793431}<\frac1{30000}.
\tag{22}
\]

No high mode is removed from the original source. Equation (21) sums its entire positive contribution; all negative terms may only decrease the upper estimate.

The two head activities at \(r_N<1\) differ uniformly from their boundary values by \(O(\delta_N)\). The complete scalar smoothing error is the one already controlled in [singlet-degree-continuation.md, equations (9)–(11)](singlet-degree-continuation.md): it is \(o(N^2)\), uniformly in all phases and gauge configurations, at either of the two fixed radii. The Weyl normalization, scalar diagonal factor, and original SU subtraction contribute only this same subquadratic prefactor. Hence (10)–(11) and (21) imply a common sequence \(\eta_N\to0\) such that the two **complete** coefficient arrays satisfy, for every original charge \(a\),

\[
\boxed{
|c_N^{(j)}(a)|
\le\exp\left[N^2(C_j+\eta_N)
+\delta_Na_1+\beta_j(a_2+a_3+a_4)\right],}
\tag{23}
\]
\[
C_1=\frac{91}{432}+\frac1{5000},\quad \beta_1=\log5,
\qquad
C_2=\frac3{25}+\frac1{30000},\quad \beta_2=\log(20/3).
\]

This passage bounds the actual gauge sectors on their respective full transverse tori. It never deforms a hard scalar or transverse phase boundary. In particular no new scalar contact current is generated, and neither half of (7) is discarded.

## Original local and complete Gaussian bound

For a fixed intensive charge \(\alpha\), put \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\). The exact sum (7), (23), and the polynomial number of lattice points in a fixed original window give

\[
s_+(\alpha)
\le\max\{0,C_1+\beta_1H(\alpha),C_2+\beta_2H(\alpha)\}.
\tag{24}
\]

For the full four-charge Gaussian norm, complete the square on the entire lattice in (23), then use the weighted \(\ell^2\) triangle inequality in (7). This gives

\[
\boxed{
\limsup_NN^{-2}\log(1+\|c_N\|_{\kappa,\alpha})
\le\max_{j=1,2}
\left\{0,C_j+\beta_jH(\alpha)+\frac{3\beta_j^2}{4\kappa}\right\}.}
\tag{25}
\]

The scalar contribution \(\delta_N\alpha_1+\delta_N^2/(4\kappa)\) vanishes. No coefficient support assumption or truncation of the Gaussian tail is required.

The fixed rational logarithm bounds

\[
\log5<\frac{161}{100},\qquad
\log(20/3)<\frac{949}{500}
\tag{26}
\]

are certified by the positive exponential Taylor polynomial through degree fourteen. At the target (1), substitution in (24) gives the two rational ceilings

\[
\frac{328439}{450000},\qquad
\frac{4940273}{6750000},
\tag{27}
\]

and substitution in (25), at the worst allowed value \(\kappa=4096\), gives

\[
\frac{5384643911}{7372800000},\qquad
\frac{81014381513}{110592000000}.
\tag{28}
\]

The second entry is larger in both cases. Its gaps from \(183/250\) and \(733/1000\) are respectively

\[
\frac{727}{6750000}>0,
\qquad
\frac{49554487}{110592000000}>0.
\tag{29}
\]

This proves (2)–(3) through all ranks and for every \(\kappa\ge4096\).

## Bounded original gauge weight

The same complete theorem holds with any measurable, physical-fugacity-independent, common-rotation-invariant multiplier \(\chi_N(U)\), \(|\chi_N|\le1\), inserted on the original unitary cycle. Define \(c_N^\chi\) as the original four-charge coefficient array of \(\int\chi_N(U)F_N(X,U)\,dU\). At fixed \(U\), the full inner Cauchy identity (5) is unchanged. The two original gauge sets in (6) commute with this multiplier, and their exact coefficient sum is still (7), with \(c_N\) replaced by \(c_N^\chi\). Every pointwise Weyl and physical-energy estimate above keeps \(\chi_N\) until its modulus is bounded by one. Thus (23)–(25), and in particular the full ceilings (2)–(3), hold for \(c_N^\chi\) with the same constants, uniformly over this class of weights. No inference from an unweighted signed asymptotic or Schur cancellation is used.

The actual finite neutral Poisson band is one example: its complete weight \(e^{-Q_N}\sum_{k=K_N+1}^{L_N}Q_N^k/k!\) is independent of the physical fugacities, invariant under common gauge rotation, and lies in \([0,1]\). Its **whole** original coefficient array therefore has the same bound. An additional external phase mask requires its own completed radius transport before this two-radius identity can be applied to that restricted current.

## Scope of the signed current

The exact operation was performed on complete inner Cauchy periods before taking their bounds. It yields a new upper bound for the entire original coefficient array and all of its external phases, including the strongly unstable exterior left by earlier phase deletions. It is not an evaluation of that exterior's signed rate, nor a proof of an exponential cancellation within it.

The bound still exceeds \(S_\star\). No positive-pressure Bethe contribution is assigned original incidence, no native slow-radius \(G_0\) theorem is inferred, and no restricted phase packet is transported without its complement. The new result is the complete ceiling (3), with the exact two-current assembly (7) and every original charge tail retained.
