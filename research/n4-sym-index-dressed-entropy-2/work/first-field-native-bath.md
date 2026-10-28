# First-field native bath

Date: 2026-10-28. Eleventh analytic batch, baseline `036ef08`. **The complete original higher-return functional is exponentially small on \(|Z_1|>7N/4\), uniformly on the full odd-marker rectangle. At the original physical marker, the same statement holds on \(|Z_1|>25N/16\).** Every higher Gaussian mode is unrestricted and is integrated with its original sign before the gauge estimate. The original first Gaussian precision is retained. The proof uses the complete scalar bath, a negative second gauge mode, and a finite-rank trace constraint; it makes no gauge contour move and crosses no scalar pole. The bounded inner annulus remains unestimated.

The unit entry, authoritative input, input guide, tenth continuation, and [higher-return functional](higher-return-functional.md) were read in full. The Markdown style skill is applied. This is a new analytical estimate, rather than a recheck of the inherited return theorem. Its derivation awaits independent review.

## Exact current

Retain
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
h_m^{(\lambda)}=
\begin{cases}\lambda h_m,&m\text{ odd},\\h_m,&m\text{ even},\end{cases}
\]
\[
f_m^{(\lambda)}=x^m+(1-x^m)h_m^{(\lambda)},
\qquad
\Omega_*=[0,11/10]+i[-1/20,1/2].
\tag{1}
\]
The scalar sequence \(x^m\) remains part of \(f_m^{(\lambda)}\). It is never treated as a small perturbation.

Let
\[
H_N(\lambda)=\frac{e^G D_N I_N^{(\lambda)}}{Z_\lambda},
\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m},
\quad
D_N=\prod_{j=2}^N(1-x^j),
\quad
Z_\lambda=\prod_{m\ge1}(1-h_m^{(\lambda)})^{-1}.
\tag{2}
\]
Here the original singlet subtraction is unmarked. For a radial first-field set \(E\), define the actual canonically projected contribution
\[
H_N^E(\lambda)
=C_N(x)\int\mathbf1_{\{Z_1\in E\}}
[c^0]\Theta(c;x)\mathcal D_N(c,Z)\,d\nu_\lambda(Z),
\qquad
C_N(x)=\frac{(x;x)_N}{(x;x)_\infty}.
\tag{3}
\]
The companion's fixed-rank identity, equations (C2)–(C3), gives
\[
H_N^E(\lambda)
=\frac{(x;x)_N}{Z_\lambda}
\int_E\frac{d^2z}{\pi}e^{-|z|^2}\mathcal Q_N^{(\lambda)}(z),
\tag{4}
\]
\[
\begin{split}
\mathcal Q_N^{(\lambda)}(z)
=\int_{U(N)}\exp\Bigg[&x|\operatorname{Tr}U|^2
+\sqrt{g_\lambda}\bigl(z\operatorname{Tr}U+\overline z\operatorname{Tr}U^{-1}\bigr)\\
&+\sum_{m\ge2}\frac{f_m^{(\lambda)}}m
|\operatorname{Tr}U^m|^2\Bigg]dU,
\qquad g_\lambda=(1-x)\lambda h_1.
\end{split}
\tag{5}
\]
The same square root occurs on both linear legs. All fields \(m\ge2\) have already been integrated exactly in (4). The original radial precision is exactly one, as displayed by \(e^{-|z|^2}\); it is not replaced by a tilted precision. The canonical coefficient and the original \(SU(N)\) normalization are already accounted for in (2)–(4).

For
\[
\delta_N=\frac1{\log(N+e)},\qquad
J=\left\lfloor\frac{N\delta_N}{40}\right\rfloor,
\]
let
\[
\mathscr R_{N,J}^E(\lambda)
=C_N(x)\int\mathbf1_{\{Z_1\in E\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z)
\tag{6}
\]
be the original ordered higher tail. The result is
\[
\boxed{
\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\{|Z_1|>7N/4\}}(\lambda)|
\le e^{-N^2/60}
}
\tag{7}
\]
and
\[
\boxed{
|\mathscr R_{N,J}^{\{|Z_1|>25N/16\}}(1)|
\le e^{-N^2/60},
}
\tag{8}
\]
through every sufficiently large integer rank, for both allowed \(t\). The threshold is asymptotic and does not impose a rank subsequence.

## Source bound

Put
\[
b_\lambda=|\Re\sqrt{g_\lambda}|,
\qquad
b_\lambda^2=\frac{|\lambda g_1|+\Re(\lambda g_1)}2.
\tag{9}
\]
For \(999/1000\le r<1\), the following explicit bounds hold:
\[
\boxed{
\sup_{\lambda\in\Omega_*}b_\lambda^2<\frac53,
\qquad b_1^2<\frac32,
\qquad \Re f_2\le-\frac76.
}
\tag{10}
\]
Only the second mode's negativity is used below; all remaining modes stay in a complete product estimate.

Here is an algebraic certificate for the first two bounds. At \(r=1\), write
\[
A=1-\sqrt2t,\qquad B=\sqrt2t-t^2,
\qquad
g_1=\frac{2t+i(2t+2B)}{A+iB}.
\tag{11}
\]
For each of \(t=1/4,2/9\), direct rational inequalities in \(\sqrt2\) give
\[
0<\Re g_1<\frac{127}{100},\qquad
\frac{101}{100}<\Im g_1<\frac{111}{100},\qquad
|g_1|<\frac{1683}{1000}.
\tag{12}
\]
These inequalities can be checked without decimal rounding by substituting
\[
\frac{707106781}{500000000}<\sqrt2<
\frac{707106782}{500000000}
\]
in (11), with denominator
\(A^2+B^2=(1-\sqrt2t+t^2)^2\), and squaring the last inequality. Exact rational interval arithmetic verifies all five inequalities in (12) for both values of \(t\).

For \(0\le r\le1\), the elementary source bounds
\[
|h_1|\le2,
\qquad
|\partial_rh_1|
\le\frac{(1+t^2)t}{(1-t)^3}\le\frac{17}{27}
\]
give
\[
|\partial_rg_1|\le2+\sqrt2\frac{17}{27}<3.
\tag{13}
\]
Consequently, throughout \(999/1000\le r\le1\),
\[
0<\Re g_1<\frac{51}{40},\qquad
1<\Im g_1<\frac98,
\qquad |g_1|<\frac{169}{100}.
\tag{14}
\]
The function \(\lambda\mapsto(|\lambda g_1|+\Re\lambda g_1)/2\) is convex, so its maximum over the rectangle occurs at a corner. At the lower right corner, use
\(|11/10-i/20|<441/400\); (14) bounds its value by
\[
\frac12\left(
\frac{441}{400}\frac{169}{100}
+\frac{11}{10}\frac{51}{40}
+\frac1{20}\frac98\right)
=\frac{132879}{80000}<\frac53.
\tag{15}
\]
At the upper right corner, \(|11/10+i/2|<121/100\) and \(\Im g_1>1\) give the smaller bound \(14737/10000\). The two left corners are bounded by \(563/8000\) and \(69/400\). At \(\lambda=1\), (14) gives
\[
b_1^2<\frac12\left(\frac{169}{100}+\frac{51}{40}\right)
=\frac{593}{400}<\frac32.
\tag{16}
\]

For the second mode, the exact physical formula is
\[
\Re f_2
=1-
\frac{(1+r^2)(1+t^2)^2(1-r^2t^4)}
{(1+t^4)(1+r^4t^4)}.
\tag{17}
\]
Since \(r^2\ge499/500\), \(t^2\ge4/81\), and \(t^4\le1/256\), its numerator is at least
\((999/500)(85/81)^2(255/256)\), while its denominator is at most \((257/256)^2\). The exact inequality
\[
\frac{999}{500}\left(\frac{85}{81}\right)^2\frac{255}{256}
-\frac{13}{6}\left(\frac{257}{256}\right)^2
=\frac{84769}{10616832}>0
\tag{18}
\]
proves the last assertion in (10). This mode is even and hence unmarked.

## Complete character estimate

Set
\[
a_m=\max\{0,\Re f_m^{(\lambda)}\},\qquad m\ge3,
\]
\[
W_\lambda(U)=
\exp\left[\sum_{m\ge3}\frac{a_m}{m}|\operatorname{Tr}U^m|^2\right].
\]
The inherited complete-bath estimate gives
\(0\le a_m\le e^{-m\delta/2}<1\). For every \(0\le v<1\), power-sum character orthogonality gives
\[
\boxed{
\int_{U(N)}W_\lambda(U)e^{v|\operatorname{Tr}U|^2}\,dU
\le\frac1{1-v}\prod_{m\ge3}(1-a_m)^{-1}
\le\frac1{1-v}e^{\pi^2/(3\delta)}.
}
\tag{19}
\]
Indeed, expand the nonnegative coefficients in power sums. For every partition \(\rho\),
\[
\int_{U(N)}|p_\rho(U)|^2dU
=\sum_{\substack{\mu\vdash|\rho|\\\ell(\mu)\le N}}
|\chi^\mu(\rho)|^2\le z_\rho.
\]
The unrestricted partition sum is exactly the product in (19). The scalar fourth-multiple modes, which approach one as \(\delta\downarrow0\), remain in that product. Its logarithm is \(O(1/\delta)\), rather than an assumed small-bath constant.

There is also a deterministic finite-rank constraint. Write
\[
\rho=\frac{|\operatorname{Tr}U|}{N}\in[0,1].
\]
Rotate the eigenvalues so that their mean is the real number \(\rho\). Jensen's inequality for their real parts gives
\[
\boxed{
\frac{|\operatorname{Tr}U^2|}{N}
\ge(2\rho^2-1)_+.
}
\tag{20}
\]
The rotation is only a proof of an inequality among traces. No eigenvalue contour is deformed.

Let \(s=|z|\). Because \(\Re x=0\), the real part of the first linear source is bounded by \(2b_\lambda s|\operatorname{Tr}U|\). Equations (10) and (20) imply
\[
|\mathcal Q_N^{(\lambda)}(z)|
\le\int W_\lambda(U)
\exp\left[2b_\lambda sN\rho
-\frac7{12}N^2(2\rho^2-1)_+^2\right]dU.
\tag{21}
\]
Choose \(v=1-N^{-2}\) in (19). The difference between \(vN^2\rho^2\) and \(N^2\rho^2\) is at most one. Hence the full gauge amplitude satisfies
\[
\boxed{
|\mathcal Q_N^{(\lambda)}(z)|
\le eN^2\exp\left[\frac{\pi^2}{3\delta}
+N^2\mathcal F\left(\frac{b_\lambda s}{N}\right)\right],
}
\tag{22}
\]
\[
\mathcal F(y)
=\max_{0\le\rho\le1}
\left\{2y\rho-\rho^2-\frac7{12}(2\rho^2-1)_+^2\right\}.
\tag{23}
\]
This is an upper bound for the complete signed gauge integral. It does not assert that the positive variational problem is its signed pressure or its saddle. The full native bath has been retained throughout the derivation.

## Explicit radial debit

After including the original factor \(e^{-s^2}\), write \(a=s/N\). The quadratic exponent in (22) is bounded by
\[
\max_{0\le\rho\le1}
\left\{-a^2+2ca\rho-\rho^2
-\frac7{12}(2\rho^2-1)_+^2\right\},
\tag{24}
\]
where one may take
\[
(a_0,c)=
\begin{cases}
(7/4,31/24),&\lambda\in\Omega_*,\\
(25/16,49/40),&\lambda=1.
\end{cases}
\tag{25}
\]
The choices of \(c\) follow from (10): \(\sqrt{5/3}<31/24\) and \(\sqrt{3/2}<49/40\).

For \(\rho\le1/\sqrt2\), the negative of (24) at \(a=a_0\) is at least
\[
a_0^2+\frac12-\sqrt2ca_0.
\]
Using \(\sqrt2<3/2\), this exceeds \(11/64\) in the first case and \(9/128\) in the second. Both exceed \(1/50\).

For \(\rho\ge1/\sqrt2\), put
\[
P(\rho)=a_0^2+\rho^2+
\frac7{12}(2\rho^2-1)^2-2ca_0\rho.
\tag{26}
\]
On this interval, \(P''(\rho)\ge34/3\). Thus, for any \(\rho_0\) in the interval,
\[
P(\rho)\ge P(\rho_0)
-\frac{3P'(\rho_0)^2}{68}.
\tag{27}
\]
The two exact rational certificates are

| Scope | \(\rho_0\) | \(P(\rho_0)\) | \(P'(\rho_0)\) | Lower bound in (27) |
| --- | --- | --- | --- | --- |
| \(\Omega_*\) | \(29/32\) | \(28989/1048576\) | \(227/24576\) | \(378428855/13690208256>1/50\) |
| \(\lambda=1\) | \(7/8\) | \(271/12288\) | \(35/384\) | \(72487/3342336>1/50\) |

It follows that (24) is at most \(-1/50\) at either stated radius. For \(a\ge a_0\), its derivative at every fixed \(\rho\) is at most \(-2(a_0-c)\). Consequently, with
\[
\kappa=
\begin{cases}11/12,&\lambda\in\Omega_*,\\27/40,&\lambda=1,\end{cases}
\]
one obtains the entire radial-tail bound
\[
-a^2+\mathcal F(b_\lambda a)
\le-\frac1{50}-\kappa(a-a_0),
\qquad a\ge a_0.
\tag{28}
\]
Combining (4), (22), and (28), and using
\(|(x;x)_N|\le e^{1/\delta}\) and the bounded nonzero \(Z_\lambda\), gives
\[
\boxed{
|H_N^{\{|Z_1|>a_0N\}}(\lambda)|
\le C_tN^2
\exp\left[-\frac{N^2}{50}
+\frac{1+\pi^2/3}{\delta}\right].
}
\tag{29}
\]
The radial integral is complete: after setting \(s=a_0N+u\), its remaining factor is bounded by
\(\int_0^\infty2(a_0N+u)e^{-\kappa Nu}du
=2a_0/\kappa+2/(\kappa^2N^2)\).

## Canonical higher-tail transfer

Equation (29) controls the full original canonical current on the radial exterior. To recover exactly (6), subtract only its zeroth and first \(J\) Fredholm coefficients, with canonical extraction still preceding the Gaussian integral. No infinite averaged Fredholm expansion is introduced.

For each finite \(n\le J\), the established conditional-kernel estimate and complete signed integration of modes \(m\ge2\) give the conservative factor
\[
C_t\delta^{-1/2}
\exp\left[-nN\delta/2+180n^2
+n\log(384/\delta^3)\right].
\]
On the remaining first coordinate, the actual tilted Gaussian has real precision at least \(1/10\), and its vertex is bounded by \(e^{7n|Z_1|}\). Thus the radial exterior integral contributes
\[
\int_{a_0N}^\infty2s\,
e^{-s^2/10+7ns}\,ds
\le\exp\left[-\frac{a_0^2}{10}N^2+o(N^2)\right],
\tag{30}
\]
uniformly for \(n\le J=O(N\delta_N)\). Its derivative is negative beyond the lower endpoint for all sufficiently large \(N\). The finite factors \(180J^2\), \(J\log(384/\delta_N^3)\), and the number of terms are all subquadratic. The zeroth coefficient has the same Gaussian exterior estimate.

Therefore the complete finite subtraction has upper rate at most \(-a_0^2/10\). This is strictly below \(-1/50\) in both cases. Equation (29), with \(1/\delta_N=O(\log N)\), then proves (7) and (8). The use of the tilted measure in this finite subtraction is its exact original measure; it does not change the precision in the native integral (4).

## Remaining annulus

Together with the inherited zero-rate cylinder \(|Z_1|\le N\sqrt{\delta_N}\), the theorem gives the exact pressure-equivalent carrier
\[
\boxed{
N\sqrt{\delta_N}<|Z_1|\le\frac74N
\quad\text{uniformly on }\Omega_*;
\qquad
N\sqrt{\delta_N}<|Z_1|\le\frac{25}{16}N
\quad\text{at }\lambda=1.
}
\tag{31}
\]
Every higher field is still unrestricted. The equalities of lower and upper added-one quadratic pressure follow from the exact three-part radial partition and the two triangle inequalities. The original \(SU(N)\) factors in (2) have subquadratic logarithmic cost on the slow radius and are not dropped from the identity.

No return-angle mask is intersected with this native gauge estimate. No scalar or thermal pole is moved, discarded, or replaced by a contact-free model. In particular, (22) is a completed bound on an actual radial portion of the full signed current, not a one-mode Gross–Witten–Wadia evaluation. The signed amplitude and pressure of the retained annulus in (31), and any original four-charge coefficient consequence, remain open.
