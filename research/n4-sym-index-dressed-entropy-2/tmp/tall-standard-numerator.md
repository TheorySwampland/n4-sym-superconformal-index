# Complete standard numerator at the supporting point

Date: 2026-10-28. Eleventh analytic batch. Status: an all-label full-gamma numerator theorem, awaiting independent review. The entry was reread in full. No inverse-Jacobian estimate or full-index pressure is asserted.

At the rational supporting point and the tenth batch's prime regulator, the complete gamma numerators of **all nonbasic Hong–Liu labels** have upper quadratic absolute pressure zero. The label restriction from the earlier mixed-grid theorem is absent. The basic numerator has its previously evaluated positive rate $P_0>0.027$.

The proof first controls every growing horizontal label by a uniform product estimate. For bounded horizontal label, an exact convergent Fourier reduction classifies every possible limiting shear. A rational shear cusp has a cubic action with an effective positive integer winding $C$; every $C\ge2$ action is negative, while $C=1$ has a positive action only at the basic label.

This is a numerator statement. A finite nonzero determinant can still be exponentially small. The theorem does not replace the missing uniform lower bound on the complete standard Jacobian.

## Parameter and normalization

Let $L=\log4$. Use the prime $Q=Q_N$ and regulator from [the complete mixed-grid calculation](supporting-mixed-grid.md):

\[
\log^2N\le Q_N\le2\log^2N,\qquad Q_N\nmid N,
\qquad
\delta_N=\frac{2L}{2Q_N-1},\qquad
P_0^{\rm rad}=L+\frac\delta2=Q\delta.
\tag{1}
\]

Here $P_0^{\rm rad}$ is a radial decay, distinct from the basic pressure $P_0$. The physical parameters are

\[
x=e^{-\delta}e^{2\pi i/18},\quad
u=v=\frac14e^{2\pi i19/72},\quad
p=q=\frac14e^{-\delta/2}e^{-2\pi i5/24},\quad
a=p/u,
\qquad x=a^2.
\tag{2}
\]

For $N=mn$ and $0\le r<n$, retain the exact standard grid

\[
H_{m,n,r}=\left\{\frac jm+\frac{k}{n}\left(\tau+\frac rm\right):
0\le j<m,\ 0\le k<n\right\},
\qquad p=e^{2\pi i\tau}.
\]

Write

\[
\mathcal Z_{m,n,r}(\delta)
=\mathcal I_1(\delta)^{N-1}\mathcal W_{H_{m,n,r}}(\delta)
\tag{3}
\]

for the complete gamma numerator, with the original $SU(N)$ Cartan factor. The center-and-Weyl grouped isolated residue is

\[
\mathcal B_{m,n,r}
=(-1)^{N-1}\frac{\mathcal Z_{m,n,r}}
{\prod_{\chi\ne1}\Lambda_\chi}.
\tag{4}
\]

Equation (4) fixes the normalization; no determinant factor is incorporated into (3).

## Uniform product estimate for every label

Put

\[
P=p^m,\quad T=x^m,\quad U=u^m=v^m,\quad
M=mP_0^{\rm rad},\quad
\omega=e^{2\pi i(m\tau+r)/n},\quad \omega^n=P.
\]

The exact root-of-unity multiplication already proved in the mixed-grid calculation is

\[
\boxed{
\mathcal Z_{m,n,r}
=\frac{m^N}{\mathcal I_1}
(\mathcal I_1^{\rm eff})^N
\prod_{k=1}^{n-1}W_{\rm eff}(\omega^k)^{m(n-k)}.}
\tag{5}
\]

Here the effective complete gamma kernel has nome $P$ and electric arguments $T,U,U$. No approximation or label restriction occurs in (5).

Let $g(s)=-\log(1-e^{-s})$ for $s>0$ and set $\varepsilon=1/Q$. For $t=k/n$, the complete kernel can be written

\[
W_{\rm eff}(\omega^k)=L_k\,E_k,
\qquad
L_k=
\begin{cases}
-\omega^{-k},&0<t<\varepsilon,\\
T^{-1},&\varepsilon<t<1-\varepsilon/2,\\
(\omega^k/P)^2,&1-\varepsilon/2<t<1.
\end{cases}
\tag{6}
\]

The factors $E_k$ here are exact; they are not assumed close to one. Theta inversion and the single nome shifts used in the earlier mixed-grid proof give

\[
\boxed{
\bigl|\log|E_k|\bigr|
\le C\left[
g(Mt)+g(M(1-t))
+g(M|t-\varepsilon|)
+g(M|t-1+\varepsilon/2|)
\right].}
\tag{7}
\]

The constant is absolute and is uniform in all phases consistent with the equal-flavor balance and radii. To verify (7) directly, a gamma argument of radial exponent $0<b<2$ obeys

\[
\bigl|\log|\Gamma_e(w;P,P)|\bigr|
\le\frac{g(Mb)+g(M(2-b))}{(1-e^{-M})^2}.
\tag{8}
\]

This follows term by term from the defining product and
$g(M(b+j))\le e^{-Mj}g(Mb)$. A theta argument with $0<b<1$ obeys the analogous estimate with $g(Mb)+g(M(1-b))$ and one power of $(1-e^{-M})^{-1}$. Since $M\ge L$, both constants are bounded. The vector identity

\[
\frac1{\Gamma_e(z;P,P)\Gamma_e(z^{-1};P,P)}
=-z^{-1}\theta_P(z)^2
\]

and the shift $\Gamma_e(Pw)=\theta_P(w)\Gamma_e(w)$ put all remaining arguments in these ranges. Their distances to the ends are bounded below by one of the four distances in (7). The elementary monomials produced by the shifts are precisely (6).

Because $Q\nmid n$, every grid point has distance at least $1/(2Qn)$ from the two interior walls. For either interior wall $c$, sorting the grid points by distance gives

\[
\sum_{k=1}^{n-1}g(M|k/n-c|)
\le2g\!\left(\frac M{2Qn}\right)
+2\sum_{j\ge1}g(Mj/n)
\le2\log\!\left(1+\frac{2Qn}{M}\right)
+\frac{\pi^2n}{3M}.
\tag{9}
\]

The same upper bound covers the two endpoint walls. The final step uses $g(s)\le\log(1+s^{-1})$ and
$\sum_{j\ge1}g(bj)\le\pi^2/(6b)$. Therefore

\[
\left|\sum_{k=1}^{n-1}m(n-k)\log|E_k|\right|
\le C n^2+CN\log(QN+1).
\tag{10}
\]

Also

\[
0\le\log|L_k|
=M\min\{t,\varepsilon,2(1-t)\}
\le m\delta,
\]

so the whole monomial product has logarithm between zero and $\delta N^2/2$.

The exact scalar split of the abelian factor gives, uniformly for effective transverse modulus $4^{-m}\le1/4$,

\[
\bigl|\log|\mathcal I_1^{\rm eff}|\bigr|
\le C+\log\!\left(1+\frac1{m\delta}\right).
\]

The original $\mathcal I_1$ is bounded above and away from zero at (2), including $\delta=0$. Combining these facts with (5) proves the all-label bound

\[
\boxed{
\left|\log|\mathcal Z_{m,n,r}(\delta_N)|-N\log m\right|
\le\frac{\delta_NN^2}{2}
+C\frac{N^2}{m^2}+CN\log(Q_NN+1).}
\tag{11}
\]

In particular every sequence with $m=m_N\to\infty$ has

\[
\boxed{N^{-2}\log|\mathcal Z_{m_N,n_N,r_N}(\delta_N)|\longrightarrow0.}
\tag{12}
\]

This holds for every shear, including all tall grids outside the earlier alias regime.

## Fixed horizontal label and the radial limit

Now fix $m$ and let $n\to\infty$. Only the vertical pair product in (5) can contribute at order $N^2$. The other factors have logarithm $O_m(N\log(QN+1))$.

For this pair product one may replace $\delta_N$ by zero at a cost

\[
\boxed{
\left|
\sum_{k=1}^{n-1}m(n-k)
\log\left|
\frac{W_{\rm eff,\delta_N}(\omega_{\delta_N}^k)}
{W_{\rm eff,0}(\omega_0^k)}
\right|\right|
\le C_m\left[\delta_N N^2\log(N+1)+N\log(Q_NN+1)\right]
=o(N^2).}
\tag{13}
\]

There is no claim that the complete Cartan factor has a finite boundary value when $18\mid m$; it has already been kept in the subquadratic term above.

For a direct proof of (13), remove the endpoint layers $t\le2/Q$ and $1-t\le1/Q$. They number $O(n/Q+1)$. Equations (7)–(8), the prime clearance, and the boundary clearance $\min(t,1-t)\ge1/n$ bound their total by
$C_m(N^2Q^{-1}\log(QN+1)+N\log(QN+1))$. On every remaining layer the whole radial segment $0\le\delta\le\delta_N$ stays on the same gamma and theta strips. Differentiating their absolutely convergent products gives a bound
$C_m(t^{-1}+(1-t)^{-1})$ for the logarithmic radial derivative. Its weighted grid sum is $O_m(N^2\log(N+1))$. Finally $Q^{-1}=O(\delta_N)$ and $\delta_N\log N\to0$. This also covers any exact phase coincidence: the positive radial clearances, rather than an angular lower bound, control every factor.

## Exact boundary Fourier reduction

At $\delta=0$, put

\[
\tau_0=-\frac5{24}+\frac{iL}{2\pi},\qquad
a_0=e^{-2\pi i17/36},\qquad
A=a_0^m,\quad P=e^{2\pi im\tau_0},\quad
w=m\tau_0+r,\quad z_\ell=e^{2\pi i\ell w/n}.
\]

For a positive Fourier index $\ell$, abbreviate $A_\ell=A^\ell$, $P_\ell=P^\ell$, and define

\[
g_\ell=-\frac{(1-A_\ell^2)(1-P_\ell/A_\ell)^2}{(1-P_\ell)^2},
\quad
C_\ell^+=g_\ell+A_\ell^{-2}-1,
\quad
C_\ell^-=\frac{g_\ell-A_\ell^2+1}{P_\ell}.
\tag{14}
\]

For $0<k<n$ the full gamma product has the convergent annular expansion

\[
\log W_{\rm eff,0}(\omega_0^k)
=-\log(A^2)
+\sum_{\ell\ge1}\frac1\ell
\left[C_\ell^+(\omega_0^k)^\ell
+C_\ell^-(P/\omega_0^k)^\ell\right],
\tag{15}
\]

up to a purely imaginary branch constant. Only its real part is used. Formula (15) can be obtained without boundary continuation of a divergent series: use the gamma product in $0<|P|<|\omega_0^k|<1$, shift $\Gamma_e(A^2/\omega_0^k)$ once, and expand the resulting factors. The radial scalar exponent is zero, but every vertical layer remains strictly inside that annulus.

The two identities that remove the original nome coefficients from the quadratic part are

\[
C_\ell^+-P_\ell C_\ell^-=E_\ell,
\qquad
(1-P_\ell)(C_\ell^--C_\ell^+)=D_\ell,
\tag{16}
\]
\[
E_\ell=A_\ell^2+A_\ell^{-2}-2,
\qquad
D_\ell=A_\ell^2-A_\ell^{-2}+2A_\ell^{-1}-2A_\ell.
\]

The exact finite geometric sum is

\[
\sum_{k=1}^{n-1}(n-k)z^k
=\frac{nz}{1-z}-\frac{z(1-z^n)}{(1-z)^2}.
\]

Since $z_\ell^n=P_\ell$, multiplying (15) by its complete triangular weight gives

\[
\begin{aligned}
\sum_{k=1}^{n-1}m(n-k)\log|W_{\rm eff,0}(\omega_0^k)|
={}&\operatorname{Re}\,m\sum_{\ell\ge1}\frac1\ell
\left[
-nP_\ell C_\ell^-
+nE_\ell\frac{z_\ell}{1-z_\ell}
+D_\ell\frac{z_\ell}{(1-z_\ell)^2}
\right].
\end{aligned}
\tag{17}
\]

The monomial in (15) has unit modulus. The first term in (17) is $O_m(N)$ because $P_\ell C_\ell^-$ decays geometrically. Thus (13) and (17) yield the exact quadratic-scale reduction

\[
\boxed{
\frac{\log|\mathcal Z_{m,n,r}(\delta_N)|}{N^2}
=\operatorname{Re}\frac1{mn^2}
\sum_{\ell\ge1}\frac1\ell
\left[
nE_\ell\frac{z_\ell}{1-z_\ell}
+D_\ell\frac{z_\ell}{(1-z_\ell)^2}
\right]+o_m(1),}
\tag{18}
\]

uniformly in $r$. Every original source mode remains in (17)–(18).

The passage to subsequential limits is uniform in the Fourier tail. Indeed $|E_\ell|\le4$, $|D_\ell|\le8$, and $|z_\ell|=e^{-mL\ell/n}$ give

\[
\frac1{mn^2}\sum_{\ell>J}\frac1\ell
\left[
n|E_\ell|\frac{|z_\ell|}{|1-z_\ell|}
+|D_\ell|\frac{|z_\ell|}{|1-z_\ell|^2}
\right]
\le\frac4{m^2L}\sum_{\ell>J}\frac1{\ell^2}
+\frac8{m^3L^2}\sum_{\ell>J}\frac1{\ell^3}.
\tag{19}
\]

For the second bound use $e^{-s}/(1-e^{-s})^2\le s^{-2}$. No Diophantine estimate on the growing shear is needed.

## Complete shear classification

Take any subsequence with fixed $m$ and $r/n\to s\in[0,1]$.

If $s$ is irrational, every fixed Fourier denominator in (18) stays nonzero in the limit. Its normalized term tends to zero, and (19) proves zero pressure.

Suppose $s=b/h$ in lowest terms, with $h\ge1$, and put

\[
d_n=hr-bn\in\mathbb Z.
\tag{20}
\]

If $|d_n|\to\infty$, every resonant fixed Fourier mode also tends to zero after normalization: for $\ell=hk$ its small denominator is proportional to $(mh\tau_0+d_n)/n$, whose modulus tends to infinity relative to $1/n$. Equation (19) again proves zero pressure.

The only remaining case, after passing to a further subsequence, is $d_n=d$ fixed. Put

\[
C=mh,\qquad W=C\tau_0+d.
\tag{21}
\]

Only $\ell=hk$ survives in (18), and its exact limiting real action is

\[
\boxed{
P_{C,d}
=\operatorname{Re}\sum_{k\ge1}
\left[-\frac{E_{hk}}{2\pi i Ck^2W}
-\frac{D_{hk}}{4\pi^2Ck^3W^2}\right].}
\tag{22}
\]

Thus the effective winding is $C=mh$, which may exceed the original horizontal label. The conclusion includes endpoint shear limits $s=0$ and $s=1$.

Let

\[
\eta=\{C/18\},\qquad b_C=\{17C/36\}.
\]

If $\eta\ne0$, then $\eta+2b_C$ is either one or two. Define

\[
(H,c)=
\begin{cases}
(\eta,b_C),&\eta+2b_C=1,\\
(\eta-1,b_C-1),&\eta+2b_C=2.
\end{cases}
\tag{23}
\]

These satisfy $Hc>0$, $|c|<1/2$, and $2Hc=\eta(1-\eta)$. If $18\mid C$, the action is zero because every surviving $E_{hk}$ and $D_{hk}$ vanishes.

The ordinary Bernoulli Fourier identities give

\[
\sum_{k\ge1}\frac{E_{hk}}{k^2}
=-2\pi^2\eta(1-\eta),
\qquad
\sum_{k\ge1}\frac{D_{hk}}{k^3}
=\frac{4i\pi^3}{3}
\left[B_3(\eta)+2B_3(b_C)\right].
\]

In either case of (23), direct polynomial expansion gives
$[B_3(\eta)+2B_3(b_C)]/3=Hc^2$. Therefore (22) is precisely the real part of the complete cubic

\[
\boxed{
P_{C,d}
=\operatorname{Re}\left[-\frac{\pi i H(W+c)^2}{CW^2}\right]
=-HcL\,
\frac{x^2+cx+y^2}{(x^2+y^2)^2},
\quad
x=d-\frac{5C}{24},\quad y=\frac{CL}{2\pi}.}
\tag{24}
\]

The constant term removed when passing from (22) to the cubic is purely imaginary. Equation (24) is a result of the exact numerator sum, not a guessed fixed-label action applied to a growing label.

For $C\ge2$, one has $y\ge L/\pi>1/4$ and $|c|\le1/2$. Hence

\[
x^2+cx+y^2=(x+c/2)^2+y^2-c^2/4>0.
\]

Consequently $P_{C,d}<0$ unless $18\mid C$, in which case it is zero. For $C=1$, equation (24) has $H=1/18$ and $c=17/36$. Every $d\ne0$ gives $x(x+c)>0$, hence $P_{1,d}<0$. The remaining value is the inherited positive basic rate

\[
P_{1,0}=P_0>0.027.
\tag{25}
\]

The exceptional data $C=1,d=0$ force $m=h=1$ and $r=0$. At the endpoint $s=1$, they would require $r=n$, which is outside the standard label range. Thus the exception is exactly the basic label $(1,N,0)$.

## All-label numerator consequence

The preceding arguments classify every subsequence: either $m$ grows, giving (12), or $m$ is fixed and the compact shear classification applies. Therefore

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\max_{\substack{mn=N,\ 0\le r<n\\(m,n,r)\ne(1,N,0)}}
\log|\mathcal Z_{m,n,r}(\delta_N)|\le0.}
\tag{26}
\]

The conclusion is uniform over the entire complementary standard family, although the compactness argument does not provide an explicit uniform convergence rate. There are at most $N(1+\log N)$ standard labels. Thus

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{\substack{mn=N,\ 0\le r<n\\(m,n,r)\ne(1,N,0)}}
|\mathcal Z_{m,n,r}(\delta_N)|\right)=0.}
\tag{27}
\]

The complete source and $SU(N)$ factor are retained in every summand. In particular the new theorem concerns actual finite-rank gamma numerators through every integer rank, not only a formal anomaly polynomial or a fixed-label comparison.

## Remaining determinant and cycle

Equation (27) shows that an exponentially large nonbasic standard residue at this supporting point must acquire its rate from its complete inverse Jacobian. The complementary [spectrum calculation](tall-standard-spectrum.md) addresses nonvanishing of that determinant at the physical algebraic nome. Nonvanishing alone does not prove

\[
\limsup_N\frac1{N^2}
\max_{H\ne H_{\rm basic}}
\left[-\log\left|\prod_{\chi\ne1}\Lambda_\chi(H)\right|\right]\le0.
\tag{28}
\]

If (28) were supplied on the same regulator, (27) and the polynomial label count would imply zero upper pressure for the complete nonbasic standard residue sum. It is not supplied here. The original index would still require its nonstandard, continuous, scalar-contact, and incidence current, together with the original four-charge extraction.

No numerical scan or unchanged-proof rerun was used. The all-label product estimate, radial comparison, exact boundary Fourier identity, and growing-shear classification are new derivations in this note.
