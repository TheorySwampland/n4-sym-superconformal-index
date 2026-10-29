# Complete neutral occupation on an unstable physical patch

Date: 2026-10-28. Thirteenth analytic batch, baseline \(\texttt{5ef911a}\). Status: the actual all-mode neutral coefficient has a complete signed macroscopic asymptotic on an unstable physical phase patch. Resumming every higher-mode occupation evaluates the entire low prefix. On the existing complete original-amplitude patch, that prefix and the whole retained neutral band have the same positive signed pressure and cancel to the zero-pressure original amplitude. Every upper insertion degree and physical source mode is included. The complete four-charge phase complement remains unestimated. New derivations await independent review.

The unit entry and twelfth continuation were read in full. The [actual neutral-band record](../work/neutral-band-pressure.md) supplies the fixed filter and degree cutoff. The new input for the first-mode Cauchy step is [the completed uniform first-moment theorem](unstable-neutral-cauchy.md), using [the complete complex background](../work/complex-background-amplitude.md). The present record completes the higher-mode sum; it does not differentiate a fixed-order relative error through order \(N^2\). The Markdown style skill is applied. No numerical scan, unchanged-proof review, report edit, or commit is performed.

## Exact current and physical patch

Keep the entire original source

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),
\qquad
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)}.
\tag{1}
\]

Write

\[
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
a=a_1,
\]
\[
Q_1=a|p_1|^2,\qquad
Q_{>1}=\sum_{m\ge2}\frac{a_m}{m}|p_m|^2,\qquad
Q=Q_1+Q_{>1}.
\tag{2}
\]

The actual neutral coefficients are

\[
H_{N,k}(X)
=\int_{SU(N)}
e^{S_N(X,U)}e^{-Q(U)}
\frac{Q(U)^k}{k!}\,dU.
\tag{3}
\]

No insertion degree in this record is a physical charge.

Fix a compact physical patch \(\mathcal K\) in the strict chamber, with a small holomorphic neighborhood, such that

\[
e(X):=\operatorname{Re}(f_1(X)-1)\in[e_0,e_1],
\qquad e_0>0,
\]
\[
\operatorname{Re}f_m(X)\le1-\eta_0
\quad(m\ge2),\qquad
|f_m(X)|\le C_f r_f^m,\qquad r_f<\mathfrak q<1.
\tag{4}
\]

The complete original-amplitude patch of [weak-strength-pressure.md](../work/weak-strength-pressure.md), restricted to a compact part of its \(\operatorname{Re}f_1>1\) side, supplies such a genuine physical set. In particular, its near-unit construction retains all four independent physical variables and every higher mode. On that common patch,

\[
I_N(X)=G_0(X)\{1+O(e^{-cN})\},
\qquad
G_0=e^{-\Gamma}\prod_{m\ge1}(1-f_m)^{-1}\ne0.
\tag{5}
\]

The filter decay \(\mathfrak q\), the physical patch, and its margins are fixed first. Take the single fixed \(\Lambda\) sufficiently large after these choices, before the all-rank limit.

Put

\[
F_1=f_1-1,\qquad
D_1=a-F_1=1+a-f_1,\qquad
\lambda_1=\frac a{D_1},
\]
\[
E_m=1-f_m+\frac{a_m}{a}F_1\quad(m\ge2).
\tag{6}
\]

For sufficiently large fixed \(\Lambda\), \(|\lambda_1|>1\) uniformly on \(\mathcal K\). Moreover,

\[
\operatorname{Re}E_m
=1-\operatorname{Re}f_m+\frac{a_m}{a}e
\ge\eta_0+\frac{a_m}{a}e_0>0.
\tag{7}
\]

The product of \(E_m^{-1}\) converges normally and never vanishes. Its large-\(m\) factors tend geometrically to one.

## Completed macroscopic coefficient and prefix

Let \(k/N^2\) stay in a fixed interval
\([\kappa_-,\kappa_+]\), where

\[
0<\kappa_-<\kappa_+,\qquad
\kappa_+/a<1/4
\tag{8}
\]

with a strict fixed margin. The ratio interval can be specified before increasing \(\Lambda\). Then the complete signed asymptotic is

\[
\boxed{
H_{N,k}(X)
=\mathcal A(X)\lambda_1(X)^k
\{1+O(e^{-cN})\},
\qquad
\mathcal A(X)=
\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}E_m(X)^{-1}.}
\tag{9}
\]

The estimate is uniform on \(\mathcal K\), through every integer rank and every integer degree in the stated interval. The prefactor is nonzero. Every original source mode and every allocation of the neutral degree among modes is included in (9).

For \(K_N=\lfloor\kappa N^2\rfloor\), with \(\kappa/a\) in a compact subset of \((0,1/4)\), the entire prefix has

\[
\boxed{
L_{N,K_N}(X):=\sum_{k=0}^{K_N}H_{N,k}(X)
=\mathcal C(X)\lambda_1(X)^{K_N+1}
\{1+O(e^{-c'N})\},
\qquad
\mathcal C(X)=
\frac{e^{-\Gamma(X)}}{F_1(X)}
\prod_{m\ge2}E_m(X)^{-1}.}
\tag{10}
\]

In particular, the actual cutoff

\[
\kappa=\kappa_B^\star
=\frac{3\Lambda S_B^3}{2560(1+2B)^2}
\tag{11}
\]

lies in this range because
\(\kappa_B^\star/a<3/10240<1/4\).
The lower ratio is positive and fixed before rank grows.

Equations (9)–(10) give the ordinary signed pressures

\[
\lim_{N\to\infty}N^{-2}\log|H_{N,k_N}(X)|
=\kappa\log|\lambda_1(X)|>0,
\]
\[
\lim_{N\to\infty}N^{-2}\log|L_{N,K_N}(X)|
=\kappa\log|\lambda_1(X)|>0.
\tag{12}
\]

These are actual unstable-phase neutral currents, rather than auxiliary center packets.

## Independent marker for every higher occupation

Introduce one additional marker \(\tau\) for the entire higher neutral insertion, keeping the first occupation \(j\) explicit:

\[
P_{N,j}(\tau;X)
=\int_{SU(N)}e^{S_N}e^{-Q}
e^{\tau Q_{>1}}\frac{Q_1^j}{j!}\,dU.
\tag{13}
\]

It is entire in \(\tau\) at every finite rank. The binomial identity gives the exact all-mode convolution

\[
\boxed{
H_{N,k}(X)
=\sum_{j=0}^{k}
[\tau^{k-j}]P_{N,j}(\tau;X).}
\tag{14}
\]

The coefficient \([\tau^{k-j}]\) in (14) includes every distribution of the higher occupation among \(m\ge2\). No higher physical or filter mode is removed.

Choose

\[
c=d=e_0/4,\qquad
R=1-c/a.
\tag{15}
\]

For sufficiently large \(a\), \(0<R<1\) and
\[
|\lambda_1|R>1
\tag{16}
\]
uniformly on \(\mathcal K\). On the whole circle \(|\tau|=R\), the higher source in (13) is

\[
\beta_m(\tau)=f_m-a_m(1-\tau),\qquad m\ge2,
\]
\[
\operatorname{Re}\beta_m(\tau)
\le\operatorname{Re}f_m-a_m(1-R)
\le1-\eta_0.
\tag{17}
\]

The completed first-moment theorem on this entire circular bath is

\[
\boxed{
P_{N,j}(\tau;X)
=G(\tau;X)\lambda_1(X)^j
\{1+O(e^{-c_1N})\},}
\]
\[
G(\tau;X)
=\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}
\bigl[1-f_m(X)+a_m(1-\tau)\bigr]^{-1}.
\tag{18}
\]

It is equation (10) of the [Cauchy companion](unstable-neutral-cauchy.md), uniformly for \(|\tau|=R\), \(X\in\mathcal K\), and
\(j/(aN^2)\) in a fixed compact subset of \((0,1/4)\).
Its proof uses the new complete complex-background amplitude and a two-threshold first-field partition before performing the macroscopic Cauchy extraction. In particular, (18) is not obtained by differentiating an old relative error. The original SU factor is the unchanged \(e^{-\Gamma}\), not the singlet factor of the auxiliary marked source.

The function \(G\) is holomorphic on the whole disk \(|\tau|\le R\). Its denominator factors have positive real part there. Since \(|\lambda_1^{-1}|<R\),

\[
\boxed{
G(\lambda_1^{-1};X)
=\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}E_m(X)^{-1}
=\mathcal A(X).}
\tag{19}
\]

This nonzero complete higher-mode product is the prefactor in (9).

## The complete small-first-occupation block

The range \(j\ll N^2\) cannot be covered by simply invoking the macroscopic formula (18). It has a separate uniform bound, including \(j=0\).

For each \(X\in\mathcal K\), set

\[
t(X)=1-\frac{e(X)+d}{a}.
\tag{20}
\]

For sufficiently large \(a\), \(0<t<1\). In the positive majorant of the integral (13), multiplying the first occupation by \(t^j\) changes the first quadratic coefficient to

\[
\operatorname{Re}f_1-a+at
=1-d<1.
\tag{21}
\]

Every higher real coefficient is bounded by (17). Drop negative real coefficients only for this upper bound, and apply the finite-rank Schur product inequality. The resulting positive double-trace source has a fixed stable margin in its finite head and a geometrically summable tail. Therefore

\[
\boxed{
|P_{N,j}(\tau;X)|\le C\,t(X)^{-j}
\quad\text{for all }j\ge0,\ |\tau|=R,}
\tag{22}
\]

with \(C\) independent of \(N\), \(j\), \(\tau\), and \(X\) in the compact family. This is a bound for actual coefficients, not a formal Gaussian moment replacement.

The following strict comparison holds after increasing the single fixed \(a\):

\[
\boxed{
2\log|\lambda_1|+\log R+\log t
\ge\frac{e_0}{4a}>0.}
\tag{23}
\]

To see this uniformly, let \(F_1=e+ib\) range over its fixed compact set. The elementary expansions have uniform remainders:

\[
2\log\left|\frac a{a-F_1}\right|
=\frac{2e}{a}+O(a^{-2}),
\]
\[
\log R=-\frac c a+O(a^{-2}),
\qquad
\log t=-\frac{e+d}{a}+O(a^{-2}).
\]

Their sum is \((e-c-d)/a+O(a^{-2})\), whose leading coefficient is at least \(e_0/2\). This proves (23). The same estimates imply (16).

For \(j\le k/2\), Cauchy's formula in the higher marker and (22) give

\[
\begin{aligned}
\left|\sum_{j\le k/2}
[\tau^{k-j}]P_{N,j}(\tau)\right|
&\le C R^{-k}\sum_{j\le k/2}(R/t)^j\\
&\le C'R^{-k}(R/t)^{k/2}.
\end{aligned}
\tag{24}
\]

Here \(R/t>1\), and its rank-independent denominator is absorbed in \(C'\). Dividing by \(|\lambda_1|^k\) and using (23) proves

\[
\boxed{
\left|\sum_{j\le k/2}
[\tau^{k-j}]P_{N,j}\right|
\le C'|\lambda_1|^k
\exp[-k e_0/(8a)].}
\tag{25}
\]

For \(k/N^2\) in the interval (8), this entire block is exponentially smaller at speed \(N^2\). It includes arbitrary higher-mode degree and the endpoint \(j=0\).

## Resummation of every remaining higher degree

For \(j>k/2\), equation (18) applies uniformly. Write \(l=k-j\), so \(0\le l<k/2\). Cauchy's formula and the uniform circle estimate give

\[
\left|
[\tau^l]\{P_{N,k-l}(\tau)-G(\tau)\lambda_1^{k-l}\}
\right|
\le C e^{-c_1N}|\lambda_1|^{k-l}R^{-l}.
\tag{26}
\]

Because \(|\lambda_1|R>1\), summing (26) over the complete range gives

\[
\sum_{0\le l<k/2}\left|\text{error in (26)}\right|
\le C'e^{-c_1N}|\lambda_1|^k.
\tag{27}
\]

There is no order-\(N^2\) derivative loss. The amplification is a fixed convergent geometric series.

The main term is

\[
\lambda_1^k
\sum_{0\le l<k/2}\lambda_1^{-l}[\tau^l]G(\tau).
\tag{28}
\]

The full series converges absolutely at \(\tau=\lambda_1^{-1}\), and its complete omitted tail is bounded by
\[
C|\lambda_1|^k(|\lambda_1|R)^{-k/2}.
\]
Thus (28) equals
\[
\lambda_1^kG(\lambda_1^{-1})
+O\!\left(
|\lambda_1|^k e^{-d_1N^2}
\right)
\]
uniformly in the stated macroscopic degree interval. Equations (19), (25), and (27) prove (9), including the full higher occupation sum and its signed prefactor.

## The entire low prefix

For the prefix through \(K_N\), degrees \(k\ge K_N/2\) obey (9) uniformly. Summing their Gaussian main terms gives

\[
\mathcal A\sum_{K_N/2\le k\le K_N}\lambda_1^k
=\mathcal A\frac{\lambda_1^{K_N+1}}{\lambda_1-1}
\{1+O(e^{-d_2N^2})\}.
\tag{29}
\]

The relative error remains \(O(e^{-cN})\) after summation, because
\(\sum_{k\le K_N}|\lambda_1|^k\) is a fixed geometric multiple of
\(|\lambda_1|^{K_N}\).

The degrees \(k<K_N/2\) have a separate all-mode bound. The positive majorant with neutral marker \(t\) from (20) has first coefficient \(1-d\) and higher coefficients no greater than \(\operatorname{Re}f_m<1-\eta_0\). Hence

\[
|H_{N,k}(X)|\le C t^{-k}\quad(k\ge0).
\tag{30}
\]

Equation (23) implies
\(2\log|\lambda_1|+\log t>0\), so the complete small-degree prefix is exponentially smaller than the right side of (29). Finally,

\[
\frac{\mathcal A}{\lambda_1-1}
=\frac{e^{-\Gamma}}{F_1}
\prod_{m\ge2}E_m^{-1}.
\tag{31}
\]

This proves (10), with no omitted initial degree or macroscopic gap.

## Entire retained band and coherent cancellation

Use the actual retained cutoff \(K_N^\star\) from (11), and the complete inherited upper tail

\[
T_N^{\rm high}(X)
=\sum_{k>\lceil\Theta N^2\rceil}H_{N,k}(X).
\]

The same fixed high cutoff has an exponentially negative pointwise error on the near-unit physical patch used here. Its source magnitudes lie inside the larger physical envelope used to choose \(\Theta\). Equivalently, the original Poisson tail estimate uses
\[
Q_N\le N^2A_\Lambda,\qquad
A_\Lambda=-\Lambda\log(1-\mathfrak q),
\]
and its rate \(J(\Theta\mid A_\Lambda)\) exceeds the complete source allowance on this compact patch. No upper degree is removed without that estimate.

The exact generating-function identity is

\[
\boxed{
I_N=L_{N,K_N^\star}
+\mathcal B_N^\star+T_N^{\rm high}.}
\tag{32}
\]

Combine the complete original amplitude (5), the prefix asymptotic (10), and the full high-tail bound. Since \(|\lambda_1|>1\),

\[
\boxed{
\mathcal B_N^\star(X)
=-\mathcal C(X)\lambda_1(X)^{K_N^\star+1}
\{1+O(e^{-c'N})\}.}
\tag{33}
\]

This is the entire actual band, through its full upper endpoint \(\Theta N^2\), on the stated unstable physical patch. Its ordinary signed pressure is

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log|\mathcal B_N^\star(X)|
=\kappa_B^\star\log|\lambda_1(X)|>0.}
\tag{34}
\]

The whole low prefix has the same evaluated pressure and the opposite leading amplitude. Their exact coherent sum has the nonzero zero-pressure limit

\[
\boxed{
L_{N,K_N^\star}(X)+\mathcal B_N^\star(X)
=G_0(X)\{1+O(e^{-c'N})\}.}
\tag{35}
\]

The complete high tail is included in the error in (35). This is an evaluated cancellation within the actual neutral decomposition on an unstable phase region. It does not insert or remove an unrelated filter.

## Original-charge scope

The phase family can be chosen on the same near-unit torus used by the complete original-amplitude theorem:

\[
R_0=\left((199/200)^2,\frac14,\frac14,\frac{199}{800}\right).
\tag{36}
\]

Its original Cauchy cost is
\[
C_B=-2\log(199/200)+2B\log4<S_B-1/400.
\]
Restrict to a compact unstable phase patch sufficiently near the comparison boundary, and then take the fixed \(\Lambda\) sufficiently large. The positive action in (34) can be made uniformly less than \(1/800\). Indeed
\[
\kappa_B^\star\log|\lambda_1|
=\frac{3S_B^3}{2560(1+2B)^2\mathfrak q}
\operatorname{Re}F_1+O(\Lambda^{-1}),
\]
uniformly on the chosen compact family. The unstable patch has
\(\operatorname{Re}F_1>0\), with a fixed small positive lower bound after it is chosen.

The complete original four-charge Cauchy contribution of the actual band over this phase patch consequently has local upper rate

\[
\boxed{
s_+(\mathcal B^\star\text{ on the patch};\alpha_B)
<S_B-1/800.}
\tag{37}
\]

Every rank precedes the shrinking charge window, and the absolute value is taken after each signed coefficient contribution is formed. This is a bound on the whole patch integral, not a claim that its pointwise pressure supplies a coefficient lower bound.

The near-unit torus (36) differs from the optimized torus of the preceding neutral-band record. The complete band generating function is holomorphic throughout the strict physical chamber, so its full coefficient torus can be moved along a legal radial homotopy. A restricted external phase mask is not moved without its complementary current. In particular, this record does not identify the new patch with a subset of the old optimized-torus unstable mask by an unspecified overlap.

The remaining external phase contribution, the original all-rank coefficient rates of that contribution, and the universal entropy equality remain unresolved. The completed result is (9), (10), and (33): the actual macroscopic neutral coefficient, its entire prefix, and its entire retained band have evaluated signed amplitudes on a genuine unstable physical region.
