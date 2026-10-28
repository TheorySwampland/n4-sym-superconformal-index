# Signed marker and original Gaussian field

Date: 2026-10-28. Eleventh exploration batch. **The high-return boundary pressure remains unestimated.** This note evaluates one actual joint marker/field annulus, with the original scalar kernel and every regular source mode retained. Its signed marker integral has a strictly positive quadratic rate and a relative error tending to zero. The leading term is its zero-return contribution, which is subtracted in the required high-return functional. It therefore gives neither a lower bound nor a solution of that functional.

A separate estimate does concern the complete high-return functional: its contribution from an explicit ball of original Gaussian fields is at most $C\delta^{-1/2}\exp[-(N\delta)^2/160]$. Thus the unknown boundary current can be placed entirely in the complementary field region. Neither statement merely extends a stable marker edge.

The [entry](../ENTRY.md), [tenth continuation](../output/tenth-continuation.md), [canonical-return record](../work/canonical-return-growth.md), [exact conditional kernel](../work/cylindric-periodic-source.md), and [plain linear-source debit](../work/toeplitz-annulus-debit.md) were read. The original fixed-rank source, rather than the separately studied averaged return gas, is used below. No child agent, report edit, commit, parameter scan, or independent review was performed. The new derivation awaits separately commissioned review.

## Exact original field representation

Use the prescribed family
\begin{equation}
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\qquad p=te^{-i\pi/4},\qquad q=rp,
\qquad t\in\{1/4,2/9\},
\qquad \delta=\frac{1}{\log(N+e)}.
\tag{1}
\end{equation}
The odd marker is unchanged:
\begin{equation}
h_m^{(\lambda)}=
\begin{cases}
h_m,&m\text{ even},\\
\lambda h_m,&m\text{ odd},
\end{cases}
\quad g_m^{(\lambda)}=(1-x^m)h_m^{(\lambda)},
\quad f_m^{(\lambda)}=x^m+g_m^{(\lambda)},
\quad \Omega_*=[0,11/10]+i[-1/20,1/2].
\tag{2}
\end{equation}
Write $Q=N\delta$, $J=\lfloor Q/40\rfloor$, $Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}$, and
\begin{equation}
C_N=\frac{(x;x)_N}{(x;x)_\infty}.
\tag{3}
\end{equation}
For independent standard complex Gaussians, the original Hubbard--Stratonovich variables are
\begin{equation}
a_m=\sqrt{m g_m^{(\lambda)}}Z_m,
\qquad b_m=\sqrt{m g_m^{(\lambda)}}\overline{Z_m}.
\tag{4}
\end{equation}
Both square roots in a pair are the same. The conditional scalar integral retains the entire scalar pair denominator:
\begin{equation}
F_N(a,b)=(x;x)_N\int_{U(N)}
\exp\left[
\sum_{m\ge1}\frac{x^m}{m}P_mP_{-m}
+\sum_{m\ge1}\frac{a_mP_m+b_mP_{-m}}{m}
\right]dU.
\tag{5}
\end{equation}
The exact normalized original observable is
\begin{equation}
H_N(\lambda)=Z_\lambda^{-1}\int F_N(a,b)\,d\gamma
=C_N\int\mathcal G_N(a,b)\,d\nu_\lambda,
\qquad
d\nu_\lambda=\prod_m(1-h_m^{(\lambda)})
e^{\sum_m h_m^{(\lambda)}|Z_m|^2}d\gamma.
\tag{6}
\end{equation}
Here $\mathcal G_N$ is the exact canonical gap from the conditional-kernel record. In particular,
\begin{equation}
F_N=C_N
\exp\left[\sum_m\frac{a_mb_m}{m(1-x^m)}\right]
\mathcal G_N,
\quad
\mathcal G_N=[c^0]\Theta(c;x)\det(1-\mathsf K_{c,a,b})_{L_N}.
\tag{7}
\end{equation}
The canonical coefficient is taken before averaging. The physical singlet factor is the unmarked one in the identity $H_N=e^GD_NI_N^{(\lambda)}/Z_\lambda$; it has not been moved into the marker.

The existing complete-source bounds give, for $\delta\le1/100$,
\begin{equation}
|h_m^{(\lambda)}|\le10t^m,
\qquad \operatorname{Re}(1-h_m^{(\lambda)})\ge1/10,
\qquad \lambda\in\Omega_*.
\tag{8}
\end{equation}
Consequently the total variation of $\nu_\lambda$ is bounded by one constant, uniformly in rank, marker, and the two values of $t$. This is only a Gaussian measure estimate; the canonical gap remains inside every integral.

## A complete conditional estimate

The conjugating function of the exact scalar kernel is
\begin{equation}
\mathcal F(z)=\exp\left[
\sum_{m\ge1}\frac{(-1)^{m-1}(a_mz^m-b_mz^{-m})}
{m(1-x^m)}\right].
\tag{9}
\end{equation}
Keep $|z|=e^{\delta/4}$, $|w|=e^{-\delta/4}$ and $|c|=1$. No scalar pole is crossed. Put $\eta=3/5$ and
\begin{equation}
T(Z)=\sum_{m\ge1}\eta^m|Z_m|,
\qquad S(Z)=\sum_{m\ge2}\eta^m|Z_m|.
\tag{10}
\end{equation}
For the original fields (4),
\begin{equation}
\boxed{
\sup_{z,w}\log\left|\frac{\mathcal F(z)}{\mathcal F(w)}\right|
\le13T(Z).}
\tag{11}
\end{equation}
This estimate includes the resonant scalar modes. To see this explicitly, set
\begin{equation}
d_m=\frac{(-1)^{m-1}\sqrt{g_m^{(\lambda)}}}
{\sqrt m(1-x^m)},\qquad s_m=m\delta/4.
\end{equation}
The oscillation of the real part of its summand on the two circles is at most
\begin{equation}
4|Z_m|\left(
|\operatorname{Re}d_m|\sinh s_m
+|\operatorname{Im}d_m|\cosh s_m\right).
\tag{12}
\end{equation}
For $4\nmid m$, $|1-x^m|\ge1$, so (12) is bounded by
$4\sqrt{10/m}\,t^{m/2}e^{m\delta/4}|Z_m|$.
For $4\mid m$, $h_m$ is unmarked, real and nonnegative, and $d_m$ is real. The exact identity
\begin{equation}
\frac{2\sinh(y/4)}{\sqrt{1-e^{-y}}}
=e^{y/4}\sqrt{\tanh(y/4)}\le e^{y/4}
\tag{13}
\end{equation}
bounds (12) by $2\sqrt{8/m}\,t^{m/2}e^{m\delta/4}|Z_m|$. Since
$\sqrt t\,e^{\delta/4}<3/5$, summation proves (11). In particular, the resonant denominator was not replaced by an inverse power of $\delta$.

Let $\mathfrak d_n(c;a,b)$ be the fieldwise Fredholm coefficient, with $\mathfrak d_0=1$. Suppose a specified field contour obeys
\begin{equation}
\sup_{z,w}\log|\mathcal F(z)/\mathcal F(w)|\le Q/8.
\tag{14}
\end{equation}
The existing thermal estimates $|\kappa_c|\le32/\delta^2$, $|S_N|\le4\delta^{-1}e^{-Q/2}$, $|\Theta|\le4/\sqrt\delta$, Hadamard's inequality and $n!\ge(n/e)^n$ give
\begin{equation}
\left|[c^0]\Theta\,\mathfrak d_n\right|
\le\frac4{\sqrt\delta}
\exp\left[-\frac{nQ}{2}+\frac{nQ}{8}
+n\log(384/\delta^3)\right].
\tag{15}
\end{equation}
Thus, under the same eventual condition as the canonical-return theorem,
\begin{equation}
Q\ge8\log(384/\delta^3),
\tag{16}
\end{equation}
the *entire fieldwise* series is bounded geometrically. In particular,
\begin{align}
|\mathcal G_N-1|
&\le\frac8{\sqrt\delta}e^{-Q/4},\\
\left|[c^0]\Theta
\left\{\det(1-\mathsf K)-\sum_{n=0}^J\mathfrak d_n\right\}\right|
&\le\frac8{\sqrt\delta}e^{-(J+1)Q/4}
\le\frac8{\sqrt\delta}e^{-Q^2/160}.
\tag{17}
\end{align}
These bounds are applied only where (14) holds. They do not interchange the full Fredholm series with the unrestricted Gaussian average.

## Localization of the actual high-return current

On the original Gaussian cycle define
\begin{equation}
\mathcal B_N=\{T(Z)\le Q/104\}.
\tag{18}
\end{equation}
Equations (11) and (17), followed by the bounded total variation in (8), prove
\begin{equation}
\boxed{
\sup_{\lambda\in\Omega_*}
\left|C_N\int_{\mathcal B_N}[c^0]\Theta
\left\{\det(1-\mathsf K)-\sum_{n=0}^J\mathfrak d_n\right\}
d\nu_\lambda\right|
\le C\delta^{-1/2}e^{-Q^2/160}.}
\tag{19}
\end{equation}
This is a bound for a piece of the actual ordered higher-return functional, with every source mode and the original canonical coefficient retained.

Let $\Gamma=\Gamma_{\mathrm B}\cup\Gamma_{\mathrm R}$ have the orientation and endpoints of canonical-return-growth.md, and define $\mathcal J_N^{\mathrm{ext}}$ by replacing the field integral in its equation (22) by $T(Z)>Q/104$. The distance of $\Gamma$ from one is at least $1/20$. Therefore
\begin{equation}
\boxed{
|\mathcal J_N^{\mathrm{rem}}-\mathcal J_N^{\mathrm{ext}}|
\le C\delta^{-1/2}e^{-Q^2/160}.}
\tag{20}
\end{equation}
Combined with the existing boundary identity, this places the complete original slice pressure in $\mathcal J_N^{\mathrm{ext}}$. The field threshold grows as $N/\log N$. It is not a source-degree truncation or a replacement of the original Gaussian field by the return gas. The exterior is still unestimated.

## An admissible bent first-field contour

There is an exact way to insert a bounded first-field ray while retaining every scalar pair pole. At fixed higher fields, first average the phase of $a_1=\sqrt w e^{i\varphi}$, $b_1=\sqrt w e^{-i\varphi}$. The result of this average in (5) is an entire function of $w$: its Taylor series retains only equal powers of $a_1$ and $b_1$. The original first Gaussian radial integral is
\begin{equation}
\int_{g_1^{(\lambda)}\mathbb R_+}
\frac{dw}{g_1^{(\lambda)}}e^{-w/g_1^{(\lambda)}}
\frac1{2\pi}\int_0^{2\pi}F_N(\sqrt w e^{i\varphi},\sqrt w e^{-i\varphi};a_{\ge2},b_{\ge2})d\varphi.
\tag{21}
\end{equation}
Replace its finite initial segment by the polygonal path
\begin{equation}
0\longrightarrow (1-x)^2\frac{N^2}{4096}
\longrightarrow (1-x)^2\frac{N^2}{1024}
\longrightarrow 4g_1^{(\lambda)}N^2,
\tag{22}
\end{equation}
and keep the original ray thereafter. Cauchy's theorem proves exact equality at each finite rank. No gauge variable moves, so no scalar contact current is omitted. The complementary joining segment and outer ray remain part of the same integral.

On the middle segment of (22), write
\begin{equation}
w=(1-x)^2y,\quad
a_1=(1-x)\sqrt y e^{i\varphi},\quad
b_1=(1-x)\sqrt y e^{-i\varphi},\qquad
\frac{N^2}{4096}\le y\le\frac{N^2}{1024}.
\tag{23}
\end{equation}
The first term of $\log\mathcal F$ is now
$\sqrt y(e^{i\varphi}z-e^{-i\varphi}z^{-1})$, purely imaginary on the unit circle. Its oscillation on the two scalar contours is bounded by
\begin{equation}
4\sqrt y\sinh(\delta/4)\le Q/24.
\tag{24}
\end{equation}
Keep **all** higher fields on the explicitly stated region
\begin{equation}
\mathcal D_N=\{S(Z)\le Q/256\}.
\tag{25}
\end{equation}
Their full contribution to (11) is at most $13Q/256$. Since
$1/24+13/256=71/768<1/8$, the complete canonical gap on (23)--(25) satisfies (17), uniformly in the marker on $\Gamma$ and a fixed neighborhood of it.

The restriction (25) is a field-region decomposition, not deletion of a physical source mode. The higher-field exterior is kept in the exact complement of the annulus. It is not bounded below by the Gaussian probability of that exterior.

## Evaluation of the signed annulus

Put
\begin{equation}
b_N(\lambda)=\frac{(1-x)(1-\lambda h_1)}{\lambda h_1},
\qquad \phi_N(\lambda)=-b_N(\lambda).
\tag{26}
\end{equation}
After the scalar normal factor in (7), the source-normalized first Gaussian measure on (23) is exactly
\begin{equation}
b_N(\lambda)e^{-b_N(\lambda)y}\,dy\,\frac{d\varphi}{2\pi}.
\tag{27}
\end{equation}
Let $\mathcal A_N(\lambda)$ be the contribution of (23)--(25) to the exact deformed representation (6). Every higher source mode is present in this definition.

The higher tilted Gaussian mass of (25) is $1+O(e^{-Q^2/589824})$, uniformly in the marker. Indeed, with $U=\sum_{m\ge2}\eta^m|Z_m|^2$,
\begin{equation}
S^2\le\frac9{10}U,
\qquad
\mathbb E_{|\nu|,\mathrm{normalized}}e^{U/10}
\le\prod_{m\ge2}(1-\eta^m)^{-1}<\infty.
\tag{28}
\end{equation}
Markov's inequality gives a bound $Ce^{-L^2/9}$ at $S>L$, and $L=Q/256$ gives the stated constant. This estimate is used only to evaluate the stable Gaussian mass within the already controlled conditional region.

Let $g_1^0=A_t+iB_t$ denote the exact root-limit source from canonical-return-growth.md. At $x=i$,
\begin{equation}
\frac{1-i}{h_1^0}=-\frac{2i}{A_t+iB_t},
\qquad
\operatorname{Re}b_0(a+ib)
=-1-\frac{2(B_ta+A_tb)}{(A_t^2+B_t^2)(a^2+b^2)}.
\tag{29}
\end{equation}
On both dangerous boundary segments this is less than $-6/5$. For example, $1<A_t,B_t<4/3$ gives
$B_ta+A_tb>37/60$ on the bottom segment and $>31/30$ on the right segment, while $|\lambda|^2\le73/50$. The strict margin persists for all sufficiently large ranks.

Equations (17), (27), and (28) consequently evaluate the **complete signed annular contribution**:
\begin{equation}
\boxed{
\mathcal A_N(\lambda)=C_N
\left\{
e^{-b_N(\lambda)N^2/4096}
-e^{-b_N(\lambda)N^2/1024}
\right\}\,[1+O(\varepsilon_N)],}
\tag{30}
\end{equation}
where
\begin{equation}
\varepsilon_N=
\delta^{-1/2}e^{-Q/4}+e^{-Q^2/589824}.
\tag{31}
\end{equation}
The error is relative and uniform on $\Gamma$ and a neighborhood of it. The second endpoint dominates because $\operatorname{Re}b_N<0$. In particular, no zero of an uncontrolled amplitude is used in (30).

This contour is not a Gaussian decay direction. The original first Gaussian precision on the ray, before its scalar normal factor, is
\begin{equation}
\frac{(1-x)^2}{g_1^{(\lambda)}}=b_N(\lambda)+(1-x).
\tag{32}
\end{equation}
Its root-limit real part is below $-1/5$ on $\Gamma$. Thus the ray cannot be continued to infinity. The finite joining contour in (22) is essential. Formula (30), rather than a source budget, evaluates the growing contribution introduced by this bend.

## Evaluation of the marker boundary

Set $L=11/10$, $d=1/20$ and
\begin{equation}
\lambda_- =\alpha_t-id,\quad
\alpha_t=\frac{1-dB_t}{A_t},
\qquad
\lambda_+=L+i\beta_t,\quad
\beta_t=\frac{LA_t-1}{B_t}.
\tag{33}
\end{equation}
The oriented path $\Gamma$ runs from $\lambda_-$ along the bottom to $L-id$ and then up to $\lambda_+$. Define the actual joint boundary piece
\begin{equation}
\mathcal J_N^{\mathrm{ann}}
=\frac1{2\pi i}\int_\Gamma
\frac{\mathcal A_N(\lambda)}{\lambda-1}\,d\lambda.
\tag{34}
\end{equation}
Both endpoints obey $\operatorname{Re}(\lambda g_1^0)=1$. Put
\begin{equation}
u_t=\frac{B_t-d(A_t^2+B_t^2)}{A_t},
\qquad
v_t=\frac{L(A_t^2+B_t^2)-A_t}{B_t}.
\tag{35}
\end{equation}
Their limiting real exponents are
\begin{equation}
\operatorname{Re}\phi_0(\lambda_-)
=1+\frac{2u_t}{1+u_t^2},
\qquad
\operatorname{Re}\phi_0(\lambda_+)
=1+\frac{2v_t}{1+v_t^2}.
\tag{36}
\end{equation}
The following rational enclosures follow directly from the two exact $A_t,B_t$ formulas, using
$1414213/10^6<\sqrt2<707107/500000$:

| $t$ | Interval containing $u_t$ | Interval containing $v_t$ |
| --- | --- | --- |
| $1/4$ | $(3/4,77/100)$ | $(83/50,42/25)$ |
| $2/9$ | $(87/100,22/25)$ | $(63/50,32/25)$ |

In each row $0<u_t<1<v_t$, $u_tv_t>1$, and
\begin{equation}
\frac{2u_t}{1+u_t^2}-\frac{2v_t}{1+v_t^2}
=\frac{2(v_t-u_t)(u_tv_t-1)}{(1+u_t^2)(1+v_t^2)}
>\frac1{100}.
\tag{37}
\end{equation}
The real part of $\phi_0$ decreases strictly along the bottom segment and increases strictly along the right segment. For the bottom derivative this follows from
$B_t(a^2-d^2)-2A_tad>0$, using $a\ge7/10$ and $1<A_t,B_t<4/3$. For the right derivative its smallest numerator is at $b=\beta_t$, where it equals $L-\beta_tv_t>0$; the bounds $\beta_t<2/5$, $v_t<17/10$ suffice. These strict derivative margins and (37) persist for $\phi_N$.

Endpoint integration by parts in (34) therefore gives the full signed asymptotic
\begin{equation}
\boxed{
\mathcal J_N^{\mathrm{ann}}
=\frac{C_N\exp[N^2\phi_N(\lambda_-)/1024]}
{2\pi i\,(N^2/1024)(\lambda_--1)\phi_N'(\lambda_-)}
\left[1+O\left(N^{-2}+\varepsilon_N\right)\right].}
\tag{38}
\end{equation}
Here $\phi_N'(\lambda)=(1-x)/(h_1\lambda^2)$ and the complete regulated source is retained in the exponential and prefactor. The corner endpoint contributions cancel between the two segments. The other outer endpoint and the inner field radius are exponentially smaller than the displayed term. The error from (30) can be integrated in absolute value: the strict real derivative bounds give the same $N^{-2}$ endpoint factor, so its relative error remains $O(\varepsilon_N)$.

In particular, through every sufficiently large integer rank,
\begin{equation}
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal J_N^{\mathrm{ann}}|
=\frac1{1024}\left(1+\frac{2u_t}{1+u_t^2}\right)
\in\left(\frac{49}{25600},\frac1{512}\right).}
\tag{39}
\end{equation}
This is an evaluated signed contribution of a specified joint marker/field contour. It is not a saddle action inferred from a one-mode Haar model.

## What survives in the high return

The leading term (30) is the zero-return term on this annulus. Define $\mathcal A_N^{\mathrm{ret}}$ using the same exact field contour and region but replace $\mathcal G_N$ by its canonically extracted tail after order $J$. Equation (17) gives
\begin{equation}
|\mathcal A_N^{\mathrm{ret}}(\lambda)|
\le C\delta^{-1/2}
\exp\left[
\frac{N^2}{1024}\operatorname{Re}\phi_N(\lambda)
-\frac{Q^2}{160}\right].
\tag{40}
\end{equation}
The corresponding marker piece satisfies
\begin{equation}
\boxed{
\left|\frac1{2\pi i}\int_\Gamma
\frac{\mathcal A_N^{\mathrm{ret}}(\lambda)}{\lambda-1}d\lambda\right|
\le\frac{C\delta^{-1/2}}{N^2}
\exp\left[
\frac{N^2}{1024}\operatorname{Re}\phi_N(\lambda_-)
-\frac{Q^2}{160}\right].}
\tag{41}
\end{equation}
Relative to (38), the complete high-return annulus is smaller by at least
$C\delta^{-1/2}e^{-Q^2/160}$. Since $Q^2/N^2=\delta^2\to0$, this does **not** remove the positive quadratic allowance in (39), and it does not evaluate the signed high-return amplitude.

The full zero-return Gaussian integral is known exactly. Its antiderivative on the first radial product contour cancels the growing middle segment against the retained joining and outer pieces. This is why the positive rate (39) must not be attributed to the required high-return carrier. The analogous complete cancellation of (41), or a stronger signed bound on that carrier's complementary field contour, has not been proved.

## Why the plain Haar debit is not imported

Decoupling every full letter $f_m^{(\lambda)}$ would indeed produce a plain Haar linear-source integral. The separately established higher-letter budget uses
\begin{equation}
\kappa(f)=\frac{|f|+\operatorname{Re}f}{2}
=(\operatorname{Re}\sqrt f)^2.
\tag{42}
\end{equation}
At the physical marker, odd $m\ge3$ obey
$\kappa(f_m)\le r^m/2+|g_m|\le3/4$; this weakens to $13/16$ on $\Omega_*$. For $m\equiv2\pmod4$,
$\kappa(-r^m+g_m)\le|g_m|\le2|h_m|\le64/75$.
For $4\mid m$, $h_m\in[0,1/32]$ is real and
$\kappa(f_m)=f_m\le1-(31/32)(1-r^m)$.
Consequently the full higher-letter estimate is
\begin{equation}
\kappa(f_m^{(\lambda)})\le1-\frac{1-r^m}{8},
\qquad
\kappa(f_m^{(\lambda)})\le r^m+16t^m,
\qquad m\ge2,
\tag{43}
\end{equation}
and its complete comparison product has logarithm
$O(\delta^{-1}\log(1/\delta))$. This is a useful all-higher-mode Gaussian bound, supplied by the parent route. It does not settle the first-field contour.

There is a distinct analytic issue. In that full-letter decoupling the scalar Fourier coefficients have size $r^{m/2}$ along the scalar modes. Their almost-sure analytic strip has width only $O(\delta)$. A cutoff in a fixed positive analytic-strip norm has probability zero once $\delta$ is sufficiently small. Thus the fixed-strip compact-family hypothesis of toeplitz-annulus-debit.md cannot be assumed merely by decoupling the scalar source. The positivity of its real equilibrium density would also still need proof on the actual retained field region.

Keeping the scalar modes exact, as in (5), gives a regular-source field with a fixed analytic domain, but retains the scalar pair poles. A plain Haar linear-source debit cannot then be applied directly to (5). The contour (22) avoids this misuse because only the first Gaussian product variable moves; the scalar canonical kernel is evaluated by (17) on its original contours.

The completed result is therefore the original-field localization (20), the evaluated signed joint annulus (38)--(39), and the full-source tail estimate (41) on that same contour piece. The joining contour, the higher-field exterior, and the large original-field current in (20) remain essential. No zero-pressure theorem, original four-charge coefficient bound, or counterexample to the entropy equality follows.
