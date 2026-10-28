# Complete shape bound in a fifth-root phase box

Date: 2026-10-28. Status: analytic signed-sector upper bound, awaiting independent review. The full benchmark entropy remains unresolved.

An actual fixed four-dimensional phase box about the formal fifth-root phase pattern has a strict benchmark bound for the complete Hall–Littlewood shape family $|\lambda|\le7N^2/5$. Every source order and the full $SU(N)$ factor are retained. The family includes shapes with macroscopic length and macroscopic groups of repeated rows.

At $\alpha_*=(5,3,3,0)$, its original coefficient contribution has upper rate at most

\[
E_5=6\log\frac54+\frac75\log9
+\frac{12}{5}\log\frac{12}{5}
-\frac75\log\frac75
=6.0450395545\ldots
<\frac{\pi\sqrt{15}}2.
\tag{1}
\]

The same strict gap holds for the complete four-charge Gaussian norm at every $\kappa\ge4$. The complementary shape range and complementary phase region remain explicit and unestimated.

The [previous resonant-source jet](fifth-root-operator.md) controlled only an omitted insertion remainder. The present estimate bounds a complete source trace block. It does not follow merely from its repeated-row zeros or a fixed number of root jets.

## Full source in the standard Hall pairing

Use the original variables $(x,u,v,p)$, with $q=xuv/p$, and put

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

The [unit entry](../ENTRY.md) was reread in full. The authoritative observable remains the [original signed SU index](../input/81-n4-sym-index-dressed-entropy.md). The full-source shape trace and its normalization are those in [fifth-root-trace.md](fifth-root-trace.md).

For a partition $\lambda$ of size $D$, let

\[
b_\lambda(x)=\prod_{j\ge1}(x;x)_{m_j(\lambda)},\qquad
Q_\lambda=b_\lambda P_\lambda,\qquad
Q'_\lambda(X;x)=Q_\lambda[X/(1-x);x].
\tag{3}
\]

The plethystic substitution in (3) sends an abstract power sum $p_m(X)$ to $p_m(X)/(1-x^m)$. It is not a change of the physical angular fugacity $p$.

Use the standard bilinear Hall pairing, with

\[
\langle p_\nu,p_\mu\rangle_{\rm H}
=\delta_{\nu\mu}z_\nu,
\]

and define $\mathcal T_h p_\nu=h_\nu p_\nu$, $\mathcal T_g p_\nu=g_\nu p_\nu$. The transformed polynomial $Q'_\lambda$ is dual to $P_\lambda$ for this pairing. Hence the complete diagonal source coefficient has the identity

\[
\boxed{
a_\lambda=[P_\lambda]\mathcal T_hP_\lambda
=\frac{1}{b_\lambda(x)}
\left\langle Q'_\lambda,\mathcal T_gQ'_\lambda
\right\rangle_{\rm H}.}
\tag{4}
\]

Indeed $P_\lambda=b_\lambda^{-1}Q'_\lambda[(1-x)X;x]$, and the two power-sum substitutions multiply to $g_m=(1-x^m)h_m$.

Equation (4) is bilinear: it contains no complex conjugation. For an upper bound, separately equip the same power-sum basis with the positive Hermitian Hall norm $\|p_\nu\|_{\rm H}^2=z_\nu$. If

\[
|g_m|\le\Gamma^m\quad(m\ge1),
\tag{5}
\]

then the operator norm of $\mathcal T_g$ on homogeneous degree $D$ is at most $\Gamma^D$. Cauchy–Schwarz in this norm therefore gives

\[
|a_\lambda|
\le\frac{\Gamma^D}{|b_\lambda(x)|}
\|Q'_\lambda(\,\cdot\,;x)\|_{\rm H}^2.
\tag{6}
\]

No common positive metric for the Hall–Littlewood rank operator and the physical substitution is asserted.

The standard expansion is $Q'_\lambda=\sum_\mu K_{\mu\lambda}(x)s_\mu$, where the Kostka–Foulkes polynomials have nonnegative coefficients. Their charge formula and the duality used above are stated in [Lascoux–Leclerc–Thibon, Section 2, equations (1)–(2)](https://www.mat.univie.ac.at/~slc/wpapers/s34marne.pdf). For $|x|\le1$,

\[
\|Q'_\lambda(x)\|_{\rm H}^2
=\sum_\mu |K_{\mu\lambda}(x)|^2
\le\sum_\mu K_{\mu\lambda}(1)^2
=\|h_\lambda\|_{\rm H}^2.
\tag{7}
\]

Write the last integer as $T_\lambda$. The complete-symmetric-function Cauchy identity gives

\[
T_\lambda=
[z_1^{\lambda_1}\cdots z_\ell^{\lambda_\ell}
 w_1^{\lambda_1}\cdots w_\ell^{\lambda_\ell}]
\prod_{i,j=1}^{\ell}(1-z_iw_j)^{-1}.
\tag{8}
\]

Thus $T_\lambda$ counts nonnegative integer $\ell\times\ell$ matrices whose row and column margins are both $\lambda$. Dropping the margins but retaining total sum $D$ proves

\[
T_\lambda\le {D+\ell^2-1\choose D}
\le {D+N^2-1\choose D},
\qquad 1\le\ell=\ell(\lambda)\le N.
\tag{9}
\]

The empty partition has $T_\varnothing=1$. Equations (4)–(9) retain the complete physical source; they do not select a source insertion or a Laurent coefficient.

## Fixed physical phase box

Set

\[
n=N^2,\qquad
\zeta=e^{-2\pi i/5},\qquad
t=\frac45,\qquad
r_N=e^{-\tau/n},\qquad
\omega=\frac1{10000},
\tag{10}
\]

with fixed $\tau>0$. Define the phase region $\mathcal B_N$ by

\[
\begin{aligned}
x&=r_N\zeta e^{i\theta_x},\\
p&=t e^{i(\pi/5+\theta_p)},\\
u&=\zeta^2p e^{i\phi},\qquad
v=\zeta^2p e^{i\psi},
\end{aligned}
\qquad
|\theta_x|,|\theta_p|,|\phi|,|\psi|\le\omega.
\tag{11}
\]

The four coordinates in (11) are independent and have unit Jacobian relative to the original four phases. Their widths are fixed before the rank limit. Also $|q|=r_Nt<t$, so the original integral remains in its defining chamber.

The radius $t=4/5$ is a legal Cauchy radius chosen for this coefficient upper bound. The phase pattern agrees with the formal benchmark; no identification with its different formal saddle radius is made.

For all physical phases at these radii,

\[
|h_m|\le\frac{6t^m}{(1-t^m)^2},
\qquad
|g_m|\le\frac{12t^m}{(1-t^m)^2}.
\tag{12}
\]

Consequently, for every $m\ge2$,

\[
|g_m|
\le\frac{12t^2}{(1-t^2)^2}
=\frac{1600}{27}<81\le9^m.
\tag{13}
\]

Only the first mode needs a phase-specific estimate. At the boundary center

\[
x_0=\zeta,\qquad
p_0=t e^{i\pi/5},\qquad
u_0=v_0=\zeta^2p_0,\qquad q_0=p_0,
\tag{14}
\]

direct algebra gives

\[
g_{1,0}
=\frac{(1-\zeta)(u_0-p_0)(2-u_0-p_0)}{(1-p_0)^2},
\]
\[
\boxed{
|g_{1,0}|^2=
\frac{320(21-2\sqrt5)}{1461-620\sqrt5}
<\frac{289}{4}.}
\tag{15}
\]

For completeness, the trigonometric identities
$\cos(\pi/5)=(1+\sqrt5)/4$ and
$\sin(\pi/5)\sin(2\pi/5)=\sqrt5/4$
reduce the squared modulus to (15). Its strict inequality is equivalent to
$395349-176620\sqrt5>0$, which follows from $\sqrt5<2237/1000$. Thus $|g_{1,0}|<17/2$.

Here is an explicit extension to the entire fixed box. Temporarily regard $x,u,v,p,q$ as independent in
$g_1=(1-x)(1-K)$, $K=(1-u)(1-v)/((1-p)(1-q))$.
On the closed radius bounds in (12),

\[
|1-K|\le120,\qquad
|\partial_uK|,|\partial_vK|\le45,\qquad
|\partial_pK|,|\partial_qK|\le405.
\]

Straight-line integration between a physical point and (14) therefore gives

\[
|g_1-g_{1,0}|
\le120|x-\zeta|
+90(|u-u_0|+|v-v_0|)
+810(|p-p_0|+|q-q_0|).
\tag{16}
\]

Using the physical balance relation at the endpoints of this comparison yields

\[
\begin{aligned}
|g_1-g_{1,0}|
&\le768(\tau/n+|\theta_x|)
+1440|\theta_p|+720(|\phi|+|\psi|)\\
&\le3648\omega+768\tau/n.
\end{aligned}
\tag{17}
\]

For $n\ge7680\tau$, the last expression is at most $581/1250<1/2$. Equations (13), (15), and (17) prove the uniform complete-source estimate

\[
\boxed{\qquad |g_m|\le9^m\quad(m\ge1,\ X\in\mathcal B_N).\qquad}
\tag{18}
\]

This includes every resonant and nonresonant mode. It is valid on a fixed phase region, not only at the exact root or at the relative-flavor center.

## Complete macroscopic shape block

For any subset $\Sigma_N$ of partitions with $\ell(\lambda)\le N$, define its finite source block by

\[
F_{N,\Sigma}
=(1-x)e^{-G}
\sum_{\lambda\in\Sigma_N}
\frac{a_\lambda}{(x;x)_{N-\ell(\lambda)}}.
\tag{19}
\]

The set may depend on rank but is fixed independently of the fugacities. The source coefficient $a_\lambda$ is kept in full. The singlet exponential in (19) includes all modes and all its insertion orders.

Suppose $\Sigma_N\subset\{|\lambda|\le dn\}$ for fixed $d>0$. Every factor in the scalar denominator satisfies $|1-x^j|\ge1-r_N$. The denominator $b_\lambda$ in (6) has $\ell(\lambda)$ factors and the rank denominator in (19) has $N-\ell(\lambda)$ factors, for a total of exactly $N$. Also $\sum_m|g_m|/m$ is bounded uniformly in $N$ by (12). Consequently

\[
|F_{N,\Sigma}|
\le C_t(1-r_N)^{-N}
\sum_{\substack{|\lambda|\le dn\\\ell(\lambda)\le N}}
9^{|\lambda|}T_\lambda.
\tag{20}
\]

This includes the full $SU(N)$ subtraction and costs only $O_\tau(N\log(N+1))$ beyond the sum. The number of shapes of size at most $dn$ is $\exp[O_d(N)]$. Define

\[
b(d)=(1+d)\log(1+d)-d\log d.
\]

The binomial bound (9) and Stirling's estimate then prove

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\sup_{\mathcal B_N}|F_{N,\Sigma}|
\le d\log9+b(d).}
\tag{21}
\]

The estimate holds for every selected subfamily of this range, including arbitrary complete Newton-length selections and shape selections with prescribed repeated-row multiplicities. No cancellation between the selected shapes is needed for (21).

For example, $D=|\lambda|$ can be proportional to $n$, while $\lambda=(k_N^{\ell_N})$ has both $\ell_N\asymp N$ and $v_5(\lambda)=\lfloor\ell_N/5\rfloor\asymp N$. Such families are covered whenever $k_N\ell_N\le dn$. The result therefore reaches macroscopic repeated-row families whose mixed-ideal zeros alone have only an $N\log N$ logarithmic gain.

## Original charge contribution and complement

Let $d_{N,\Sigma}^{\mathcal B}(a)$ be the original four-dimensional Cauchy integral of (19), restricted to $\mathcal B_N$, with its original inverse monomial. The array may be complex. Put

\[
\beta=\log\frac54,\qquad H(a)=a_2+a_3+a_4.
\]

The exact inverse monomial modulus is

\[
r_N^{-a_1}t^{-H(a)}
=\exp\{\tau a_1/n+\beta H(a)\}.
\tag{22}
\]

Using (21), normalized phase volume at most one, and the polynomial window cardinality gives

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1n\log\!
\sum_{a\in W_{N,\epsilon}(\alpha)}
|d_{N,\Sigma}^{\mathcal B}(a)|
\le d\log9+b(d)+\beta H(\alpha).}
\tag{23}
\]

This is proved from the pointwise estimate on this same physical phase region. It does not restrict an unrelated global coefficient bound after the fact.

Choose $d=7/5$ and take $\Sigma_N$ to contain every shape of size at most $\lfloor7n/5\rfloor$ and length at most $N$. Equation (23) at $\alpha_*$ is exactly (1).

Define the complete complement by

\[
c_N^{\rm rem}(a)
=c_N(a)-d_{N,\Sigma}^{\mathcal B}(a).
\tag{24}
\]

More explicitly, it is the exact original integral on the phase complement, plus the integral of $I_N-F_{N,\Sigma}$ on $\mathcal B_N$. The finite head (19) is analytic at every physical point in the chamber. The latter difference is therefore well defined there. Coefficientwise in the positive physical grading it is the full shape tail $|\lambda|>7n/5$; no convergence of an unbounded shape sum at large physical activities is assumed.

If $s_\pm^{\rm rem}$ denote the original added-one local rates of (24), the triangle inequalities give the clipped identities at the benchmark

\[
\boxed{
\max\{E_5,s_\pm(\alpha_*)\}
=\max\{E_5,s_\pm^{\rm rem}(\alpha_*)\}.}
\tag{25}
\]

At fixed window, this follows by bounding the difference of the two absolute coefficient sums by the sum in (23); then take the two rank limits and finally shrink the window. Thus the proposed benchmark equality is equivalent to the same equality for the explicit complement (24).

## Complete Gaussian norm

For the exact four-charge localized norm of [four-charge-localization.md](four-charge-localization.md), complete the square in the weight (22). The full lattice Gaussian sum has polynomial growth, so

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\|d_{N,\Sigma}^{\mathcal B}\|_{\kappa,\alpha}
\le d\log9+b(d)+\beta H(\alpha)
+\frac{3\beta^2}{4\kappa}.}
\tag{26}
\]

The scalar part $\tau/n$ of the logarithmic-radius vector vanishes in this normalized limit. Equation (26) includes the entire charge tail and is uniform for targets in compact sets and $\kappa$ bounded away from zero.

At $d=7/5$, $\alpha=\alpha_*$, and $\kappa\ge4$, the right side is at most

\[
E_5+\frac3{16}\left(\log\frac54\right)^2
=6.0543757503\ldots
<\frac{\pi\sqrt{15}}2.
\tag{27}
\]

The strict gap can be certified using only rational bounds:

\[
\log\frac54<\frac{28}{125},\quad
\log9<\frac{1099}{500},\quad
\log\frac{12}{5}<\frac{219}{250},\quad
\log\frac75>\frac{42}{125}.
\]

They imply

\[
E_5+\frac3{16}\left(\log\frac54\right)^2
<\frac{378913}{62500}
<\frac{60759}{10000}
<\frac{\pi\sqrt{15}}2,
\tag{28}
\]

where the last step uses $\pi>157/50$ and $\sqrt{15}>387/100$. The logarithm bounds follow directly from the series
$\log y=2\sum_{j\ge0}z^{2j+1}/(2j+1)$, $z=(y-1)/(y+1)$: use terms through $j=20$ and the geometric remainder for the three upper bounds, and terms through $j=1$ for the lower bound. These are fixed-constant bounds, not finite-rank sampling or entropy optimization.

## Remaining part

The complete source has now been bounded sharply enough for the specified macroscopic shape block on a fixed nonreal phase region. The original four charges, all integer ranks, and the full $SU(N)$ normalization remain present throughout.

The result gives no estimate at the proposed entropy for the explicit complement (24). In particular, shapes of degree above $7N^2/5$ in this box and the original index outside the box may still carry the target rate. Nor does this upper bound supply a noncancellation lower bound. The universal entropy proposition is neither proved nor refuted.
