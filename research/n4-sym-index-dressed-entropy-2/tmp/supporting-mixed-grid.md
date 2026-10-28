# Complete mixed-grid residue with an arithmetic regulator

Date: 2026-10-28. Status: new full-source standard-residue estimate across the chiral strip crossings, awaiting independent review. The entry and ninth continuation were reread. The earlier [small-$n$ theorem](supporting-wide-grid.md) remains unchanged and uses a different regulator.

For the equal-flavor supporting family, a legal regulator defined through a prime avoids every vertical strip wall at every rank. With that regulator, the complete Hong–Liu class

\[
N=mn,\qquad n\le\frac{\sqrt N}{\log^3N},\qquad 0\le r<n
\]

has zero quadratic absolute pressure through all sufficiently large integer ranks. This includes genuinely mixed grids with $n\delta_N\to\infty$. The proof retains the winding terms, every soft and hard Jacobian mode, the full elliptic-gamma numerator, and the original SU factor. It does not control the complementary standard class or the nonstandard current.

## Regulator through every rank

Put $L=\log4$. For every sufficiently large $N$, choose $Q_N$ to be the least prime in

\[
[\log^2N,\ 2\log^2N]
\]

that does not divide $N$. Such a prime exists: the prime number theorem gives $\gg\log^2N/\log\log N$ primes in this interval, while $N$ has at most $\log N/\log2$ distinct prime divisors. Define

\[
\boxed{\delta_N=\frac{2L}{2Q_N-1},\qquad
P_0=L+\delta_N/2=Q_N\delta_N,
\qquad \varepsilon=\delta_N/P_0=1/Q_N.}
\tag{1}
\]

Keep $p=q$, $u=v$, $xuv=p^2$, and

\[
|x|=e^{-\delta_N},\qquad |u|=|v|=\frac14,
\qquad |p|=e^{-P_0}=\frac14e^{-\delta_N/2}.
\tag{2}
\]

This includes both supporting phase choices of [the basic-sector theorem](supporting-standard.md). More generally the estimate is uniform over all equal-flavor phases satisfying (2). Set

\[
a=p/u,\qquad x=a^2,\qquad |a|=e^{-\delta_N/2}.
\]

The regulator is positive and tends to zero, so every finite-rank point is inside the original chamber. Since $Q_N\nmid N$, it also does not divide any $n\mid N$. Hence no vertical coordinate $k/n$ equals $1/Q_N$ or $1/(2Q_N)$, or their reflected values. Their distance is at least $1/(2Q_Nn)$.

In what follows write $Q=Q_N$ and $\delta=\delta_N$. The theorem is proved uniformly when the displayed error in (27) tends to zero; the range above guarantees that condition.

## Exact winding and character

Use the same full multiplier and raw logarithmic derivative as in the wide-grid note:

\[
R(z)=\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2},\qquad
K(z)=z\partial_z\log R(z).
\tag{3}
\]

For $N=mn$, the standard grid and its true characters are

\[
z_{j,k}=e^{2\pi ij/m}p^{k/n}e^{2\pi irk/(mn)},
\]
\[
\chi_{b,c}(j,k)=
\exp\left[2\pi i\left(\frac{bj}{m}
+\left(\frac cn+\frac{br}{mn}\right)k\right)\right].
\tag{4}
\]

Here $0\le j,b<m$ and $0\le k,c<n$. The carry by $r$ horizontal steps in the subgroup law is retained in (4).

Put

\[
B=\left\lfloor\frac n{2Q}\right\rfloor,\qquad
A=\left\lfloor\frac nQ\right\rfloor,\qquad
\sigma=4B-2A+1\in\{1,-1\}.
\tag{5}
\]

The zero horizontal Fourier mode of $K$ on vertical layer $k$ is exactly

\[
M_k=2\mathbf1_{\{|k|_n\le B\}}
-\mathbf1_{\{|k|_n\le A\}},\qquad
\sum_{k=0}^{n-1}M_k=\sigma.
\tag{6}
\]

Here $|k|_n$ denotes the least absolute representative modulo $n$. The intervals in (6) are disjoint from the half-period ambiguity because $A<n/2$ for large $Q$.

To derive (6), write each theta argument as $p^h w$ with $|p|<|w|<1$. Its logarithmic derivative changes by $-h$. For the arguments $a^r z$, $r\in\{2,-1,-2,1\}$, their radial exponents are $k/n+r/(2Q)$. The coefficients in $K$ are $(1,2,-1,-2)$, so their floor terms give exactly (6). Thus the crossed-strip winding has not been discarded.

Let $\zeta_c=e^{-2\pi ic/n}$ and $\mathfrak d_j(z)=\sum_{k=-j}^{j}z^k$. The limiting vertical eigenvalue is

\[
e_c=\sigma-2\mathfrak d_B(\zeta_c)+\mathfrak d_A(\zeta_c).
\tag{7}
\]

For $c\ne0$, direct geometric summation gives

\[
e_c=
\begin{cases}
\displaystyle
\frac{(\zeta_c^B-1)^2(\zeta_c^{2B+1}-1)}
{(\zeta_c-1)\zeta_c^{2B}},&A=2B,\\[6pt]
\displaystyle
\frac{(\zeta_c^{B+1}-1)^2(\zeta_c^{2B+1}-1)}
{(\zeta_c-1)\zeta_c^{2B+1}},&A=2B+1.
\end{cases}
\tag{8}
\]

Every nonzero value in (8) has $|e_c|\ge c_0n^{-3}$ with an absolute $c_0>0$.

## Crossed-strip Fourier coefficient

For a positive horizontal harmonic $\ell$, put $y=a^\ell$ and $z=p^{\ell/n}\zeta_c$. Its complete vertical Fourier coefficient is

\[
\boxed{
\Phi_{\ell,c}=
\frac{2y z^{-B}-y^2z^{-A}-2y^{-1}z^{B+1}+y^{-2}z^{A+1}}
{1-z}.}
\tag{9}
\]

This follows directly from the convergent theta series after the floor shifts above. For a positive shift $a$ or $a^2$, summing the shifted vertical geometric series gives respectively $(1-p^\ell)z^{-B}/(1-z)$ or $(1-p^\ell)z^{-A}/(1-z)$. For a negative shift it gives $(1-p^\ell)z^{B+1}/(1-z)$ or $(1-p^\ell)z^{A+1}/(1-z)$. Combining the four terms yields (9), including all winding corrections.

Define $F_{\ell,c}=\sigma-\Phi_{\ell,c}$. Its factorization is

\[
F_{\ell,c}=
\begin{cases}
\displaystyle\frac{(1-v)^2(1-z/v^2)}{1-z},
& A=2B,\quad v=y/z^B,\\[6pt]
\displaystyle-\frac{(1-v^{-1})^2(1-zv^2)}{1-z},
& A=2B+1,\quad v=y/z^{B+1}.
\end{cases}
\tag{10}
\]

Equivalently, define $(D,E,j_*,k_*)$ by

\[
\begin{array}{c|c|c|c|c}
 &D&E&j_*&k_*\\ \hline
A=2B&a/p^{B/n}&p^{(2B+1)/n}/x&-B&2B+1\\
A=2B+1&p^{(B+1)/n}/a&x/p^{(2B+1)/n}&B+1&-(2B+1)
\end{array}
\]

Then

\[
D^2E=p^{1/n},\qquad 2j_*+k_*=1,
\]
\[
\boxed{F_{\ell,c}=\sigma
\frac{(1-D^\ell\zeta_c^{j_*})^2
(1-E^\ell\zeta_c^{k_*})}
{1-p^{\ell/n}\zeta_c}.}
\tag{11}
\]

All powers of $p$ use the given additive period; no principal-root replacement is made.

## Arithmetic separation

Write $n=2QB+t$, where $1\le t\le2Q-1$ and $t\ne Q$. If $t<Q$, then $A=2B$ and

\[
-\log|D|=\frac{P_0t}{2Qn},\qquad
-\log|E|=\frac{P_0(Q-t)}{Qn}.
\]

If $t>Q$, then $A=2B+1$ and

\[
-\log|D|=\frac{P_0(2Q-t)}{2Qn},\qquad
-\log|E|=\frac{P_0(t-Q)}{Qn}.
\]

Thus, with

\[
\kappa=\frac{L}{2Qn},\qquad \rho=e^{-\kappa},
\]

both moduli are at most $\rho<1$, and every numerator and denominator in (11) is nonzero. Uniformly in $\ell,c$,

\[
\boxed{|F_{\ell,c}|\ge c(Qn)^{-3},
\qquad |\Phi_{\ell,c}|\le C Qn\,\rho^\ell.}
\tag{12}
\]

The first inequality follows from $1-e^{-\kappa}\ge c/(Qn)$; the second from the product in (11) and $1-|p|^{1/n}\ge c/n$.

Put

\[
d_j=\gcd(n,j_*),\qquad d_k=\gcd(n,k_*).
\]

The same remainder $t$ proves

\[
\boxed{d_j<Q,\qquad d_k<Q.}
\tag{13}
\]

For example, in the even case $d_j\mid t$ and $d_k\mid(t-Q)$; in the odd case $d_j\mid(t-2Q)$ and $d_k\mid(t-Q)$. The case $j_*=0$ has $d_j=n<Q$ and is included.

## Exact alias and hard determinant

Let $\widehat K_{b,c}$ be the full character transform of (3) on (4). The exact aliases are

\[
\begin{aligned}
\widehat K_{b,c}/m
&=\sum_{h\ge0}\Phi_{b+hm,c-hr}
+\sum_{h\ge1}\Phi_{hm-b,-c-hr},&&b\ne0,\\
\widehat K_{0,c}/m
&=\widehat M_c+\sum_{h\ge1}
[\Phi_{hm,c-hr}+\Phi_{hm,-c-hr}],
\end{aligned}
\tag{14}
\]

where $\widehat M_c=2\mathfrak d_B(\zeta_c)-\mathfrak d_A(\zeta_c)$. The raw Laplacian eigenvalue is $\Lambda_{b,c}=\widehat K_{0,0}-\widehat K_{b,c}$.

For $b\ne0$, the two closest aliases and (12) give

\[
\Lambda_{b,c}/m
=\sigma F_{b,c}F_{m-b,-c-r}
+O((Qn)^2\rho^m).
\tag{15}
\]

The factor $\sigma$ is necessary in the odd chamber. It follows from
$F_b+F_{m-b}-\sigma=\sigma F_bF_{m-b}-\sigma\Phi_b\Phi_{m-b}$.

Dividing by the lower bound in (12), multiplying every hard mode, and controlling the complete alias tail gives

\[
\boxed{
\prod_{b=1}^{m-1}\prod_{c=0}^{n-1}\Lambda_{b,c}
=m^{N-n}\sigma^{N-n}\mathcal D_{\infty,n}
[1+O(N(Qn)^8\rho^m)],}
\tag{16}
\]
\[
\mathcal D_{\infty,n}=
\prod_{\ell\ge1}
\left[
\frac{(1-D^{\ell n/d_j})^{2d_j}
(1-E^{\ell n/d_k})^{d_k}}
{1-p^\ell}
\right]^2.
\tag{17}
\]

Indeed, multiplication over the $n$ characters sends $\zeta_c^{j_*}$ and $\zeta_c^{k_*}$ to complete root sets with multiplicities $d_j,d_k$. The two edges square this product and remove its $\sigma^n$ sign.

The exact Euler-product estimate and (13) imply

\[
\boxed{|\log|\mathcal D_{\infty,n}||\le C Q^3.}
\tag{18}
\]

For instance $-\log|D^{n/d_j}|\ge L/(2Qd_j)$; its Euler logarithm is $O(Qd_j)$ and its exponent is $4d_j$. The $E$ factor is treated identically.

## Every vertical mode

For $c\ne0$, the exact remaining eigenvalue is

\[
\Lambda_{0,c}/m=e_c+
\sum_{h\ge1}
[F_{hm,c-hr}+F_{hm,-c-hr}-2F_{hm,-hr}].
\tag{19}
\]

If $e_c\ne0$, equations (8), (12), and the alias tail yield

\[
\Lambda_{0,c}=m e_c[1+O(Qn^4\rho^m)].
\]

The zero set of $e_c$ splits into two disjoint sets:

\[
\mathcal Z_D=\{1\le c<n:\zeta_c^{j_*}=1\},\qquad
\mathcal Z_E=\{1\le c<n:\zeta_c^{k_*}=1\}.
\]

They are disjoint because $2j_*+k_*=1$. Their sizes are $d_j-1$ and $d_k-1$.

The leading soft eigenvalues are

\[
\boxed{
\begin{aligned}
\Lambda_{0,c}
&=2\sigma m(1-\cos(2\pi c k_*/n))
E^m\zeta_{-r}^{k_*}[1+O(\rho^m)],&&c\in\mathcal Z_D,\\
\Lambda_{0,c}
&=4\sigma m(1-\cos(2\pi c j_*/n))
D^m\zeta_{-r}^{j_*}[1+O(\rho^m)],&&c\in\mathcal Z_E.
\end{aligned}}
\tag{20}
\]

Both leading terms are nonzero. These are uniform relative estimates, including the smallest nonzero character.

For clarity, in the first set put $U=D^{hm}\zeta_{-hr}^{j_*}$, $V=E^{hm}\zeta_{-hr}^{k_*}$, and $z=\zeta_c^{k_*}$. The relevant rational function is

\[
\frac{(1-U)^2(1-Vz)}{1-U^2Vz}.
\]

Its symmetric difference at $z,z^{-1},1$ is $2V(1-\cos\theta)[1+O(|U|+|V|)]$. Every higher harmonic is bounded relative to the first by $1-\cos(l\theta)\le l^2(1-\cos\theta)$. The second set uses $(1-Uz)^2(1-V)/(1-U^2Vz^2)$ and gives the coefficient four. The entire $h\ge2$ tail is also relative $O(\rho^m)$.

Let $\mathcal V_{n,r}$ be the product of the explicit leading vertical factors after removing $m$ from each: it consists of $e_c$ on the nonzero set and the two displayed factors in (20) divided by $m$ on the zero sets. Then

\[
\prod_{\chi\ne1}\Lambda_\chi
=m^{N-1}\sigma^{N-n}\mathcal D_{\infty,n}\mathcal V_{n,r}
[1+O(N(Qn)^8\rho^m)].
\tag{21}
\]

Moreover

\[
|\log|\mathcal V_{n,r}||\le C(N+n\log(n+1)).
\tag{22}
\]

To see the only potentially exponential loss, use $-\log|D|,-\log|E|\le P_0/n$ and at most $n-1$ soft modes. Their total radial cost is at most $mP_0=O(N)$. Nonzero trigonometric factors cost at most $O(n\log(n+1))$. Thus all finite Jacobians in this class are eventually nonzero, with every soft mode retained.

## Complete gamma factor across the wall

Write

\[
P=p^m,\qquad T=x^m,\qquad U=u^m=v^m,
\qquad \varpi=e^{2\pi i(m\tau+r)/n},\qquad \varpi^n=P.
\]

Exact root-of-unity multiplication, including the Cartan normalization, gives

\[
\mathcal I_1^{N-1}\mathcal W_H
=\frac{m^N}{\mathcal I_1}(\mathcal I_1^{\rm eff})^N
\left[\prod_{k=1}^{n-1}W_{\rm eff}(\varpi^k)^{n-k}\right]^m.
\tag{23}
\]

Here $\mathcal I_1^{\rm eff}=1+O(e^{-m\delta})$. For $t=k/n$, the full pair kernel has the following phase-fixed leading term:

\[
\boxed{
W_{\rm eff}(\varpi^k)=L_k[1+O(\rho^m)],\qquad
L_k=
\begin{cases}
-\varpi^{-k},&0<t<1/Q,\\
T^{-1},&1/Q<t<1-1/(2Q),\\
(\varpi^k/P)^2,&1-1/(2Q)<t<1.
\end{cases}}
\tag{24}
\]

There is no equality case because $Q\nmid n$. To derive (24), use
$1/[\Gamma(z)\Gamma(1/z)]=-z^{-1}\theta_P(z)^2$. The scalar factor $\Gamma(T/z)$ needs one nome shift exactly when $t>1/Q$, producing $-z/T$. Each of the two equal flavor factors $\Gamma(U/z)$ needs one shift exactly when $t>1-1/(2Q)$, producing $-z/U$. All other gamma arguments remain in the defining annulus. After these shifts, every argument and complementary argument has logarithmic clearance at least $mP_0/(2Qn)$. The complete theta and gamma product series therefore give the uniform relative error in (24).

In particular,

\[
\log|L_k|=mP_0\min\{k/n,\ 1/Q,\ 2(1-k/n)\}
\le m\delta.
\tag{25}
\]

Define $\mathcal G_{m,n,r}=\prod_{k=1}^{n-1}L_k^{m(n-k)}$. Equations (23)–(25) yield

\[
\mathcal I_1^{N-1}\mathcal W_H
=\frac{m^N}{\mathcal I_1}\mathcal G_{m,n,r}
[1+O(Nn\rho^m)],
\qquad
0\le\log|\mathcal G_{m,n,r}|\le\frac{\delta N^2}{2}.
\tag{26}
\]

The original abelian factor remains bounded between a fixed positive constant and $C/(1-e^{-\delta})$, uniformly in the equal-flavor phase. No full-source numerator is replaced by an anomaly polynomial.

## Completed mixed amplitude and class bound

With the raw-multiplier sign convention of the wide-grid note, the complete grouped residue is

\[
\boxed{
\mathcal B_{m,n,r}
=(-1)^{N-1}
\frac{m\,\mathcal G_{m,n,r}}
{\mathcal I_1\,\sigma^{N-n}\mathcal D_{\infty,n}\mathcal V_{n,r}}
\left[1+O(N(Qn)^8e^{-Lm/(2Qn)})\right].}
\tag{27}
\]

Every factor in its leading amplitude is explicit and nonzero. Equations (18), (22), and (26) imply the uniform bound

\[
\boxed{
|\log|\mathcal B_{m,n,r}||
\le\frac{\delta N^2}{2}
+C\left(N+n\log(n+1)+Q^3\right),}
\tag{28}
\]

once the relative error in (27) is sufficiently small.

For the all-rank regulator (1), take $n\le\sqrt N/\log^3N$. Since $m=N/n$ and $Q\le2\log^2N$,

\[
\frac{m}{Qn}=\frac{N}{Qn^2}\ge\frac12\log^4N.
\tag{29}
\]

Thus the error in (27) tends to zero uniformly faster than every inverse power of $N$, despite its polynomial prefactor. The number of standard labels is at most $N(1+\log N)$. Therefore

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+
\sum_{\substack{mn=N,\ n\le\sqrt N/\log^3N\\0\le r<n}}
|\mathcal B_{m,n,r}|\right)=0.}
\tag{30}
\]

This is a complete growing mixed standard sector, through all integer ranks, at the explicitly specified legal regulator. The positive basic supporting contribution is not in this class at large rank and has its previously proved positive rate on the same regulator.

## Scope

The new regulator and theorem are separate from the earlier choice $\delta_N=1/\log(N+e)$. The result extends past $n\delta\ll1$ by accounting for the actual strip winding and its soft eigenvalues. It leaves $n>\sqrt N/\log^3N$, including tall or bounded-$m$ grids, uncontrolled.

No conclusion about the remaining standard sum, nonstandard or continuous components, original-cycle incidence, or four-charge coefficient extraction follows. The result evaluates and bounds the stated complete isolated standard contributions on $p=q$; it is not a lower bound for the original index.
