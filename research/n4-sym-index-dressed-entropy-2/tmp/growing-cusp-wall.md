# Growing exact-wall determinant

Date: 2026-10-28. Twelfth analytic batch. Status: a new quantitative growing-family theorem on an explicitly selected admissible prime regulator, awaiting independent review. The exploration entry and [eleventh continuation](../output/eleventh-continuation.md) were reread in full. The fixed-cusp theorem is used as an input; no parameter scan or unchanged-proof rerun was performed.

For the exact wall associated with $\gamma=\left(\begin{smallmatrix}5&1\\24&5\end{smallmatrix}\right)$, the complete inverse determinant has subquadratic cost uniformly through a growing transformed layer count. One can choose a single prime at each rank that works simultaneously for every layer count and shear in the stated family. The choice excludes a controlled number of short real intervals, one for each potentially cancelling endpoint type.

This is a **new prime-selection rule**. The result is not asserted for the inherited least prime that merely avoids dividing $N$. Both rules satisfy the earlier numerator theorem's hypotheses, and the basic-residue theorem permits either regulator.

## Uniform statement

Set

\[
R_N=\log^2N,\qquad
G_N=\left\lfloor
\left(\frac{R_N}{(\log R_N)^4}\right)^{1/3}
\right\rfloor.
\tag{1}
\]

There is a prime $Q_N\in[R_N,2R_N]$, with $Q_N\nmid N$, satisfying the explicit exclusion rule below. Use

\[
\delta_N=\frac{2\log4}{2Q_N-1}
\]

at the original rational supporting phase. Let the image of a standard subgroup under $\gamma$ have Hong–Liu label

\[
(M,g,r'),\qquad Mg=N,\qquad
3\mid g,\quad g\le G_N,\quad0\le r'<g.
\tag{2}
\]

Then, with the actual raw character eigenvalues and every nontrivial character retained,

\[
\boxed{
\log\left|\prod_{\chi\ne1}\Lambda_\chi^{\rm physical}\right|
\ge (N-1)\log(N/g)
-C\left(\frac{N^2}{Q_Ng^2}+N\log R_N\right).}
\tag{3}
\]

Here $C$ is absolute, and the assertion is uniform over (2). In particular the inverse logarithmic cost is $o(N^2)$. The $g$ dependence in the first error is useful but is not needed for that consequence.

The grouped residue normalization remains

\[
\mathcal B_H=(-1)^{N-1}
\frac{\mathcal Z_H}{\prod_{\chi\ne1}\Lambda_\chi},
\qquad H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi.
\tag{4}
\]

The all-label numerator theorem therefore controls the complete nonbasic residue sum over this growing family on the newly selected regulator. It does not control the remaining standard labels or the nonstandard, continuous, contact, and incidence current.

## Exact wall formula used as input

Write $L=\log4$ and

\[
a=\frac{\pi^2}{6L},\qquad 1<a<2.
\]

The fixed-wall calculation gives

\[
\tau'=\frac{5\tau_Q+1}{24\tau_Q+5}
=\frac5{24}+\frac{i}{576\,\operatorname{Im}\tau_Q},
\qquad
\alpha'=-\frac{85}{36}+\frac1{48Q}+\frac{\tau'}3
\]

after an allowed period subtraction. Put

\[
D=e^{2\pi i(-85/36+1/(48Q))},\quad
j=-g/3,\quad \zeta_c=e^{-2\pi ic/g},
\]
\[
q_0=p'^{M/g}\zeta_{-r'},\quad
U=D^M\zeta_{-r'}^j,\quad
z=p'^{b/g}\zeta_c,\quad A=D^b\zeta_c^j,
\qquad p'=e^{2\pi i\tau'}.
\tag{5}
\]

All fractional powers use the displayed additive period. The radial parameters are exactly

\[
P'_Q=-\log|p'|
=\frac a{24}\left(1-\frac1{2Q}\right),\qquad
\rho_Q=e^{-P'_Q/g},\qquad |q_0|=\rho_Q^M.
\tag{6}
\]

Since $j=-g/3$, the vertical phase in both $A$ and $U$ is a cube root of unity. Thus $A$ and $U$ are $144Q$-th roots of unity, independently of growing $g$. Since $Q\nmid N$, one has $U\ne\pm1$. Every nonzero difference among the relevant roots has modulus at least $c/Q$; one may take $|A-U|\ge1/(36Q)$ when $A\ne U$.

The exact absolutely convergent remainder formula is

\[
\begin{aligned}
\frac{\Lambda_{b,c}}M
={}&\frac{(A-1)^2(A-U)^2}{A^2(1-U^2)}
+2\sum_{h\ge1}\mathcal R(q_0^h,U^h)\\
&-\sum_{h\ge0}\mathcal R(zq_0^h,AU^h)
-\sum_{h\ge1}\mathcal R(z^{-1}q_0^h,A^{-1}U^h),
\end{aligned}
\tag{7}
\]

where

\[
\mathcal R(Z,V)=\frac{ZC(V)}{1-Z},\qquad
C(V)=-\frac{(V-1)^3(V+1)}{V^2}.
\tag{8}
\]

Equation (7) also holds for $b=0,c\ne0$, with $z=\zeta_c$, by the complete zero-harmonic winding identity. Only $(b,c)=(0,0)$ is omitted. The derivation and the theta continuation convention are in the [fixed-wall completion](bethe-determinant-analytic.md#fixed-layer-exact-wall-completion).

## Uniform soft product

If $A=1$, the exact symmetric difference gives

\[
\frac{\Lambda_{b,c}}M
=-\frac{(z-1)^2}{z}
\sum_{h\ge1}C(U^h)
\frac{q_0^h(1+q_0^h)}
{(1-q_0^h)(1-zq_0^h)(1-q_0^h/z)}.
\tag{9}
\]

On the unit circle, $|C(U^h)|\le h^3|C(U)|$ and $|C(U)|\ge cQ^{-4}$. Dividing each higher harmonic in (9) by its first harmonic gives a bound $C h^3|q_0|^{h-1}$ with an absolute constant. Indeed the potentially small first-harmonic denominator $1-q_0/z$ moves to the numerator of this ratio, while all higher-harmonic denominators have modulus bounded below once $|q_0|<1/2$. Thus the relative tail is $O(|q_0|)$, uniformly in growing $g$.

For $b>0$, $|1-z|\ge1-\rho_Q\ge c/g$; for $b=0,c\ne0$, $|1-z|\ge c/g$ follows from the root spacing. Consequently

\[
|\Lambda_{b,c}|
\ge cM g^{-2}Q^{-4}\rho_Q^{M-b}
\quad(A=1).
\tag{10}
\]

The character symmetry gives

\[
|\Lambda_{b,c}|
\ge cM g^{-2}Q^{-4}\rho_Q^b
\quad(A=U).
\tag{11}
\]

The first soft equation requires $Q\mid b$, and the second requires $Q\mid(M-b)$. Including all vertical soft characters, there are at most $C(N/Q+g)$ soft modes. Their total radial logarithmic loss is at most

\[
C\left(\frac NQ+g\right)\frac{M}{g}
\le C\left(\frac{N^2}{Qg^2}+\frac Ng\right).
\tag{12}
\]

Their other logarithmic losses are $O(N\log(gQ))$. This is a uniform estimate for the actual modes, including those whose winding limit is zero.

## Uniform hard reduction

For a positive horizontal harmonic, (8) gives

\[
|\mathcal R(p'^{\ell/g}\zeta,V)|\le Cg\rho_Q^\ell
\qquad (|V|=1,\ \ell\ge1).
\]

Choose an absolute sufficiently large $K_0$ and put

\[
B_g=\left\lceil K_0g\log(2gR_N)\right\rceil.
\tag{13}
\]

For example, $K_0=1000$ is more than sufficient for the powers below. Every hard mode with $\min(b,M-b)\ge B_g$ has lower bound $cM Q^{-4}$ directly from (7). By character symmetry the remaining horizontal endpoint has $b<B_g$. Keeping its complete first remainder gives

\[
\frac{\Lambda_{b,c}}M
=\frac{(A-1)^2}{A^2}
\frac{(A-U)^2-z(1-AU)^2}
{(1-U^2)(1-z)}
+O(g\rho_Q^{M-b}).
\tag{14}
\]

The ratio $[(A-U)/(1-AU)]^2$ is nonnegative real for $|A|=|U|=1$, whenever defined. The phase of $z$ is a $24g$-th root of unity. If $z$ is not positive real, angular separation therefore gives a lower bound $cM/(gQ^4)$ for the leading term of (14). The same argument includes every hard vertical character: then $z=\zeta_c\ne1$.

Only the positive-real case needs a new small-value argument. It is exactly

\[
b=24s,\qquad c\equiv5s\pmod g,\qquad
A=e^{\pi is/Q},\qquad
z=\exp\left[-\frac{as}{g}\left(1-\frac1{2Q}\right)\right].
\tag{15}
\]

## Explicit endpoint count

Let

\[
S_g=\left\lceil1000g\log(g+2)\right\rceil.
\tag{16}
\]

If the numerator in (14) had modulus less than $|A-U|^2/2$, then

\[
\frac{|A-U|}{|1-AU|}\le\sqrt{2z}.
\]

For $s\ge S_g$, this ratio is less than $1/2$. Triangle inequalities then imply $|1-U|\le3|1-A|$ and $|1-AU|\le4|1-A|\le4\pi s/Q$. Root separation bounds the same ratio below by $1/(144\pi s)$. This contradicts $\sqrt{2z}\le2e^{-s/(4g)}$ for $s\ge S_g$. Thus all those endpoints already have a polynomial lower bound. The constant 1000 in (16) is a convenient explicit overshoot; its value has no physical significance.

For $1\le s\le S_g$, set $\eta_s=(1-z)/2$. Outside

\[
|(A-U)^2-z(1-AU)^2|<\eta_s|A-U|^2
\tag{17}
\]

there is a lower bound $cM/(gQ^4)$, since $1-z\ge c\min(s/g,1)\ge c/g$. Inside (17), the ratio $r=|A-U|/|1-AU|$ satisfies

\[
r^2\le\frac{2z}{1+z}<1,
\qquad
|1-U|\le\frac{1+r}{1-r}|1-A|
\le\frac{8|1-A|}{1-z}
\le\frac{C(g+s)}Q.
\tag{18}
\]

Represent $U=e^{2\pi it/(144Q)}$ with signed integer $|t|\le72Q$. Its root spacing and (18) imply

\[
|t|\le T_g,
\qquad
T_g=\left\lceil10^7g\log(g+2)\right\rceil.
\tag{19}
\]

Again the numerical constant is a harmless absolute overshoot. All possible $N\bmod Q$ and shear types are included by allowing every signed integer in (19); no residue class has been sampled or discarded.

The cases $t=72s$ are the soft equation $A=U$, already treated. The cases $t=-72s$ have $1-AU=0$ and cannot cancel. In every remaining case define

\[
F_{s,t}(\epsilon)
=\frac{\sin^2\bigl(\frac\pi2(s-t/72)\epsilon\bigr)}
{\sin^2\bigl(\frac\pi2(s+t/72)\epsilon\bigr)}.
\tag{20}
\]

There are at most $C g^2\log^2(g+2)$ potentially cancelling pairs $(s,t)$ at each $g$. The fixed-$g$ proof used the first two Taylor coefficients of (20). That nonuniform minimum over constant terms is **not** used below.

## Monotone regulator drift

For real $Q\in[R_N,2R_N]$, put

\[
\boxed{
\mathcal D_{g,s,t}(Q)
=\log F_{s,t}(1/Q)
+\frac{as}{g}\left(1-\frac1{2Q}\right).}
\tag{21}
\]

It is the logarithm of the positive ratio $F_{s,t}(1/Q)/z$. Since $G_N\log G_N=o(R_N)$, both sine arguments in (20) lie in a fixed small interval for every admitted pair and every $g\le G_N$, once $N$ is sufficiently large.

The elementary expansion of $x\cot x$, with its derivative as a function of $x^2$ bounded on that interval, gives

\[
\left|\frac d{d\epsilon}\log F_{s,t}(\epsilon)\right|
\le C s|t|\epsilon.
\tag{22}
\]

This bound retains the product $s|t|$: subtracting the two squared arguments cancels their $s^2$ and $t^2$ terms. Because $|t|\le Cg\log(g+2)$ and

\[
G_N^2\log(G_N+2)=o(R_N),
\]

the derivative in (22) is at most $as/(4g)$ on the whole regulator interval. It follows that

\[
\boxed{
\frac d{dQ}\mathcal D_{g,s,t}(Q)
\ge\frac{as}{4gQ^2}
\ge\frac{as}{16gR_N^2}>0.}
\tag{23}
\]

Thus each endpoint type has at most one crossing and a quantitative drift. No decision about equality of its limiting constants is needed.

## One prime for the whole family

Let

\[
\varepsilon_N=\frac{a}{256G_NR_N^2}.
\tag{24}
\]

Exclude the real set where $|\mathcal D_{g,s,t}(Q)|<\varepsilon_N$ for every integer $3\mid g\le G_N$, $1\le s\le S_g$, and $|t|\le T_g$, omitting $t=\pm72s$. By (23), each excluded interval has length at most

\[
\frac{2\varepsilon_N}{as/(16gR_N^2)}
=\frac{g}{8G_Ns}\le\frac18.
\tag{25}
\]

It therefore contains at most one integer prime. The total number of primes removed by all endpoint conditions is at most

\[
C\sum_{g\le G_N}g^2\log^2(g+2)
\le C G_N^3\log^2(G_N+2)
=O\left(\frac{R_N}{(\log R_N)^2}\right).
\tag{26}
\]

The interval $[R_N,2R_N]$ contains $\gg R_N/\log R_N$ primes. At most $\log N/\log R_N$ of them divide $N$. Both deleted counts are smaller than the available prime count for sufficiently large $N$.

**Selection rule:** choose the least prime $Q_N\in[R_N,2R_N]$ that does not divide $N$ and is outside every interval (24)–(25). Equations (23)–(26) prove existence through every sufficiently large integer rank. Finitely many early regulators can be chosen arbitrarily in the strict chamber. This is an analytic counting proof; no numerical prime or parameter scan is used.

## Quantitative endpoint lower bound

At the selected prime, $|\log(F/z)|\ge\varepsilon_N$. Hence

\[
|F-z|\ge c z\varepsilon_N.
\]

For $s\le S_g$, equations (15)–(16) give the explicit polynomial estimate $z\ge(g+2)^{-2010}$. The nonzero quantities $A-1$ and $1-AU$ have root separation at least $c/Q$ in the hard case, with $t=-72s$ already excluded. Consequently the leading term in (14) has the uniform bound

\[
\left|
\frac{(A-1)^2}{A^2}
\frac{(A-U)^2-z(1-AU)^2}
{(1-U^2)(1-z)}\right|
\ge\frac{c\,(g+2)^{-2010}}{G_NR_N^6}.
\tag{27}
\]

The exponent 2010 is deliberately loose. It is absolute; there is no hidden minimum over growing $g$.

The remainder in (14) is at most a polynomial in $g,R_N$ times

\[
\exp\left(-\frac{cN}{g^2}\right).
\]

Uniformly for $g\le G_N$, this is smaller than half the lower bound (27) for sufficiently large rank. Thus every hard eigenvalue has

\[
\log\left|\frac{\Lambda_{b,c}}M\right|
\ge-C\log R_N.
\tag{28}
\]

This includes every endpoint with growing $s,t$, every nonreal endpoint phase, the hard interior, and the vertical characters.

## Complete product and scope

Multiply (10)–(12) and (28). Since $\log(gQ)=O(\log R_N)$ uniformly in the admitted range,

\[
\log\left|\prod_{\chi\ne1}\Lambda_\chi^{\rm transformed}\right|
\ge(N-1)\log M
-C\left(\frac{N^2}{Qg^2}+\frac Ng+N\log R_N\right).
\tag{29}
\]

The modular factor converting back to the physical eigenvalues contributes $O(N)$ to the logarithm: the fixed matrix has $|24\tau_Q+5|$ bounded above and away from zero. Absorbing that term and $N/g$ proves (3).

The proof addresses precisely the growing exact wall $\beta=1/3$ under the fixed matrix $\gamma$. It replaces the fixed-$g$ unknown minimum by monotone regulator drift and an explicit prime-counting argument. The scale in (1) is sufficient rather than optimized. It leaves $g>G_N$, the other growing-cusp families, and compact quotient shapes to separate analyses. It also does not supply the original-cycle incidence or coefficient-window theorem.
