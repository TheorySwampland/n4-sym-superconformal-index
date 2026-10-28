# Quantitative standard determinant and fixed cusp control

Date: 2026-10-28. Status: new analytic and arithmetic progress, awaiting independent review. The exploration entry and specified input were read in full. The complete nonbasic standard-residue pressure remains unresolved. No numerical scan or unchanged-proof rerun was used.

The full determinant has a uniform arithmetic lower bound, but the proved bound is much too weak at quadratic rank scale. A different analytic argument proves a subquadratic inverse cost on every fixed rational-shear cusp family, including its exact-wall subfamily. This includes tall labels outside the earlier mixed-grid range. The conversion preserves every character and the actual determinant normalization.

The remaining difficulty is cancellation inside genuine eigenvalue sums. Their zero divisors include nontorsion points, so separation from theta poles and qualitative algebraic-nome nonvanishing are insufficient. A complete local residue cluster could bypass an individual small Jacobian, but root count and local gamma control alone do not provide the required contour estimate.

## Exact target

Put $L=\log4$ and retain the all-rank prime regulator

\[
\log^2N\le Q=Q_N\le2\log^2N,\qquad Q\nmid N,
\qquad \delta=\frac{2L}{2Q-1},
\]
\[
\tau_Q=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_Q=-\frac{17}{36}+\frac{i\delta}{4\pi},
\qquad a=e^{2\pi i\alpha_Q},\quad p=e^{2\pi i\tau_Q}.
\tag{1}
\]

The physical parameters are $x=a^2$, $u=v=p/a$. For the standard subgroup $H=H_{m,n,r}$, $N=mn$, use the actual character with its shear carry and the complete multiplier

\[
R(z)=\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2},\qquad
\Lambda_\chi=\sum_{h\in H}(1-\chi(h)^{-1})
\left.z\partial_z\log R(z)\right|_{z=e^{2\pi ih}}.
\tag{2}
\]

Write $\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi$. The exact grouped residue is

\[
\boxed{\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}{\mathscr D_H},
\qquad \mathcal Z_H=\mathcal I_1^{N-1}\mathcal W_H.}
\tag{3}
\]

The raw Jacobian is $H_N=(-1)^{N-1}N\mathscr D_H$. Thus no factor $N$, $N^N$, center multiplicity, or Cartan determinant is being silently moved into the numerator. The [all-label numerator theorem](../tmp/tall-standard-numerator.md) already proves upper quadratic pressure zero for the sum of the absolute nonbasic $\mathcal Z_H$. A sufficient missing statement is

\[
\max_{H\ne H_{\rm basic}}[-\log|\mathscr D_H|]=o(N^2).
\tag{4}
\]

Finite-rank nonvanishing from [the arithmetic spectrum theorem](../tmp/tall-standard-spectrum.md) does not imply (4).

## New fixed cusp theorem

Fix integers $m,h\ge1$, $b,d\in\mathbb Z$ with $\gcd(h,b)=1$. Consider every unbounded admissible sequence

\[
N=mn,\qquad 0\le r<n,\qquad hr-bn=d.
\tag{5}
\]

These are precisely the fixed rational-shear cusp sequences appearing in the numerator classification, including their endpoint cases. Define

\[
C=mh,\qquad g=\gcd(C,d),\qquad
c=C/g,\quad d_0=d/g.
\tag{6}
\]

Here $g>0$ and $\gcd(c,d_0)=1$. Every actual mode is retained, and the complete result is

\[
\boxed{
\log|\mathscr D_{m,n,r}|
=(N-1)\log(N/g)-(N-1)\log|c\tau_Q+d_0|
+O_{m,h,b,d}\left(\frac{N^2}{Q}+N\log(Q+e)\right).
}
\tag{7}
\]

If $24d_0-5c\ne0$ or $3\nmid g$, the sharper off-wall estimate is

\[
\boxed{
\log|\mathscr D_{m,n,r}(\tau_Q,\alpha_Q)|
=(N-1)\log(N/g)
-(N-1)\log|c\tau_Q+d_0|+O_{m,h,b,d}(N+Q).
}
\tag{8}
\]

In particular the inverse determinant has zero upper quadratic pressure on every family (5). The constant is allowed to depend on the fixed cusp data; neither (7) nor (8) is a uniform estimate when those data grow with $N$.

### Exact subgroup conversion

Choose integers $a_0,b_0$ such that

\[
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),\qquad
\tau'=\gamma\tau_Q,\qquad
\alpha'=\frac{\alpha_Q}{c\tau_Q+d_0}.
\tag{9}
\]

First, $g\mid N$. Indeed $g\mid mh$ and $g\mid hr-bn$ imply $g\mid hN$ and $g\mid bN$; the coprimality in (5) gives the claim. Under division by $c\tau_Q+d_0$, the vertical coefficients of the two subgroup generators become

\[
-\frac{c}{m}=-\frac hg,\qquad
\frac{d_0m-cr}{N}=-\frac bg.
\]

Their generated vertical subgroup is exactly $g^{-1}\mathbb Z/\mathbb Z$. The transformed subgroup therefore has the exact Hong–Liu form

\[
\boxed{H'=H_{M,g,r'},\qquad M=N/g,\qquad 0\le r'<g,}
\tag{10}
\]

with an induced bijection of all characters. One can also verify the layer count directly from

\[
\gcd(cn,d_0m-cr,N)
=\frac Ng\gcd(h,b,g)=\frac Ng.
\]

The two balancing identities in the theta logarithmic derivative cancel its modular anomaly. Consequently

\[
\Lambda'_{\chi'}=(c\tau_Q+d_0)\Lambda_\chi,
\qquad
\mathscr D_{H'}=(c\tau_Q+d_0)^{N-1}\mathscr D_H.
\tag{11}
\]

This is a determinant identity, not a modular transformation of an assumed asymptotic gamma action. The numerator theorem is used in the original physical coordinates.

### Transformed strip clearance

The exact torsion section at (1) is

\[
\alpha=A_Q+B_Q\tau,\qquad
A_Q=-\frac{17}{36}+\frac5{48Q},\qquad B_Q=\frac1{2Q}.
\]

Equation (9) gives

\[
\alpha'=(a_0A_Q-b_0B_Q)+\beta_Q\tau',\qquad
\boxed{\beta_Q=\frac{17c}{36}+\frac{24d_0-5c}{48Q}.}
\tag{12}
\]

Adding a period to $\alpha'$ leaves the complete kernel unchanged. Since $\gamma$ is fixed, $\tau'$ stays in a fixed compact subset of the upper half-plane. If $24d_0-5c\ne0$, then for all sufficiently large primes $Q$ neither $g\beta_Q$ nor $2g\beta_Q$ is an integer. Their distance to the corresponding integer walls is at least $c_1/Q$, where $c_1>0$ depends only on the fixed data. For example, an equality would force $Q$ to divide the fixed nonzero integer $6g(24d_0-5c)$.

The only coprime pair with $c>0$ and $24d_0=5c$ is $(c,d_0)=(24,5)$. In that case $\beta_Q=34/3$, hence its reduced vertical coordinate is $1/3$. The two wall distances are positive constants exactly when $3\nmid g$. This proves the stated off-wall condition for (8).

### Full alias estimate after conversion

The crossed-strip calculation in [the mixed-grid note](../tmp/supporting-mixed-grid.md) depends on the radial flavor fraction through its two floor indices. It extends to the present fixed transformed nome and arbitrary non-wall $\beta_Q$. In the harmonic subscripts below, $c$ denotes a vertical character index; the modular matrix entries remain those in (9). To make the extension explicit, put

\[
B=\lfloor g\beta_Q\rfloor,\quad A=\lfloor2g\beta_Q\rfloor,
\quad\sigma=4B-2A+1\in\{1,-1\}.
\]

The indices need not obey the original small-fraction inequalities. Integer nome shifts are retained before taking the cyclic vertical transform. The identity
$\sum_{k=0}^{g-1}\lfloor k/g+t\rfloor=\lfloor gt\rfloor$
gives the same mean $\sigma$. For $y=(a')^\ell$ and $z=(p')^{\ell/g}\zeta_c$, summing the four shifted geometric series gives, for every positive $\ell$,

\[
\Phi_{\ell,c}=
\frac{2yz^{-B}-y^2z^{-A}-2y^{-1}z^{B+1}+y^{-2}z^{A+1}}{1-z}.
\tag{13}
\]

Thus the exact factor remains

\[
F_{\ell,c}=\sigma-\Phi_{\ell,c}
=\sigma\frac{(1-D^\ell\zeta_c^j)^2(1-E^\ell\zeta_c^k)}
{1-(p')^{\ell/g}\zeta_c},\qquad D^2E=(p')^{1/g},\quad2j+k=1,
\tag{14}
\]

with $(D,E,j,k)$ defined by the same two parity cases as in that note, now using $(a',p',g,A,B)$. The clearance just proved gives

\[
|D|,|E|\le e^{-c_2/Q},\qquad
|F_{\ell,c}|\ge c_3Q^{-3},\qquad
|\Phi_{\ell,c}|\le C Qe^{-c_2\ell/Q}.
\tag{15}
\]

All alias identities are exact finite-group identities and therefore apply to (10). Their relative determinant error is at most

\[
C NQ^8e^{-c_2M/Q}=o(1).
\tag{16}
\]

The product over nonzero horizontal characters is $M^{N-g}$ times its complete Euler product and a sign. Since $g$ is fixed, the logarithmic modulus of this Euler product is $O_g(Q)$: each base has radial logarithm at least $c/Q$, and the multiplicities are at most $g$.

There remain exactly $g-1$ vertical characters. The nonzero winding factors have a fixed positive lower bound depending on $g$. The zero winding factors are resolved by their actual first aliases, proportional to $E^M$ or $D^M$, with the nonzero trigonometric coefficients of the mixed-grid proof. Their combined logarithmic cost is $O_g(N)$ because $-\log|D|,-\log|E|\le C_g$. The full product therefore satisfies

\[
\log|\mathscr D_{H'}|=(N-1)\log M+O_g(N+Q).
\]

Together with (11), this proves (8). Soft modes have not been replaced by their zero cusp limits.

### Exact-wall cancellation

It remains to prove (7) on

\[
(c,d_0)=(24,5),\qquad 3\mid g.
\tag{17}
\]

Take $\gamma=\left(\begin{smallmatrix}5&1\\24&5\end{smallmatrix}\right)$ and put $P_0=Q\delta$. Direct substitution gives

\[
\tau'=\frac5{24}+\frac{i\pi}{288P_0},\qquad
\alpha'=\left(-\frac{85}{36}+\frac1{48Q}\right)+\frac{34}{3}\tau'.
\]

Subtract $11\tau'$ from $\alpha'$, which leaves the kernel unchanged. With $M=N/g$ and the transformed shear $r'$, define

\[
D=e^{2\pi i(-85/36+1/(48Q))},\quad j=-g/3,\quad k=2g/3+1,
\quad E=(p')^{1/g}/D^2.
\]

Here $|D|=1$, so (15) cannot be used. Instead keep the exact nondecaying part of every harmonic. For

\[
V=D^\ell\zeta_c^j,\qquad Z=(p')^{\ell/g}\zeta_c,
\]

(13) is the exact identity

\[
\Phi_{\ell,c}=2V-V^2+\frac{Z\,C(V)}{1-Z},\qquad
C(V)=-\frac{(V-1)^3(V+1)}{V^2}.
\tag{17a}
\]

For a horizontal mode $b_1$ and vertical character index $c_1$ define

\[
A_*=D^{b_1}\zeta_{c_1}^j,\quad
U=D^M\zeta_{-r'}^j,\quad
z=(p')^{b_1/g}\zeta_{c_1},\quad
q_0=(p')^{M/g}\zeta_{-r'}.
\]

The variable $b_1$ is a character index, distinct from the fixed rational-shear numerator $b$ in (5). The root $U$ is neither $1$ nor $-1$, since $Q\nmid M$. Resumming $2V-V^2$ in the two complete alias tails, by continuation from the non-wall side, gives the exact bulk term

\[
\frac{(A_*-1)^2(A_*-U)^2}{A_*^2(1-U^2)}.
\tag{17b}
\]

The remaining alias series converges geometrically in $q_0$. All of $A_*$ and $U$ are roots of unity of order dividing $144Q$, so distinct factors in (17b) have separation at least $c/Q$.

If $A_*=1$, the complete bulk term cancels, and the exact remaining eigenvalue is

\[
\frac{\Lambda_{b_1,c_1}'}M
=\sum_{h\ge1}C(U^h)
\left[
\frac{2q_0^h}{1-q_0^h}
-\frac{zq_0^h}{1-zq_0^h}
-\frac{z^{-1}q_0^h}{1-z^{-1}q_0^h}
\right].
\tag{17c}
\]

The bracket is exactly

\[
-\frac{(z-1)^2}{z}
\frac{q_0^h(1+q_0^h)}{(1-q_0^h)(1-zq_0^h)(1-q_0^h/z)}.
\]

On the unit circle, $|C(U^h)|\le h^3|C(U)|$, because $|C(e^{it})|=8\sin^2(t/2)|\sin t|$. Hence the first $h$ term in (17c) has relative error $O_g(|q_0|)$, uniformly through the endpoints, and

\[
|\Lambda_{b_1,c_1}'|\ge c_gM Q^{-4}|p'|^{(M-b_1)/g}.
\tag{17d}
\]

The case $A_*=U$ follows by the exact symmetry $\Lambda_\chi=\Lambda_{\chi^{-1}}$ and costs exponent $b_1/g$. These soft cases require, respectively, $Q\mid b_1$ or $Q\mid(M-b_1)$. Thus there are only $O_g(M/Q+1)$ soft horizontal modes, and their total inverse logarithmic cost is $O_g(N^2/Q+N\log Q)$.

The hard modes with both $b_1$ and $M-b_1$ at least $C_g\log Q$ have exponentially small endpoint remainders compared with (17b), so $|\Lambda'|\ge c_gM Q^{-4}$. Near the endpoint $b_1=0$, retain its whole correction from (17a). Up to an opposite-end error $O_g(e^{-c_gM})$, the exact expression is

\[
\frac{\Lambda_{b_1,c_1}'}M
=\frac{(A_*-1)^2}{A_*^2}
\frac{(A_*-U)^2-z(1-A_*U)^2}{(1-U^2)(1-z)}.
\tag{17e}
\]

If $z$ is not positive real, its argument belongs to a fixed root set of order $24g$ and stays separated from the positive ray. For unit $A_*,U$, the ratio $(A_*-U)^2/(1-A_*U)^2$ is nonnegative real. Consequently (17e) has a polynomial lower bound in $Q$.

The remaining positive-real endpoints have

\[
b_1=24s,\qquad c_1\equiv5s\pmod g,\qquad
A_*=e^{\pi i s/Q},\qquad
z=\exp\left[-\kappa_gs\left(1-\frac1{2Q}\right)\right],
\quad\kappa_g=\frac{\pi^2}{6gL}.
\tag{17f}
\]

Potential cancellation requires $|(A_*-U)/(1-A_*U)|^2$ to be comparable to $z$. Triangle inequalities then force $|1-U|\le C_gs/Q$. Root separation gives $|(A_*-U)/(1-A_*U)|\ge c_g/s$ in the hard case. Since $z$ decays exponentially in $s$, this restricts possible cancellation to finitely many $s$, bounded only in terms of $g$. For each such $s$, write $U=e^{2\pi it/(144Q)}$ with a bounded signed integer $t$. If the denominator below is nonzero, the possible cancelling ratio is

\[
\frac{\sin^2[\pi(s-t/72)\varepsilon/2]}
{\sin^2[\pi(s+t/72)\varepsilon/2]},\qquad \varepsilon=1/Q.
\tag{17g}
\]

After cancelling its removable powers of $\varepsilon$, this is even analytic in $\varepsilon$. By contrast, $z=e^{-\kappa_gs}e^{\kappa_gs\varepsilon/2}$ has a nonzero linear coefficient. Their difference therefore has either a nonzero constant term or a nonzero linear term. The finite set of $(s,t)$ gives a uniform eventual lower bound $c_g/Q$. If $s-t/72=0$, the mode is already soft; if $s+t/72=0$, cancellation is impossible. No assertion about algebraicity of $e^{-\kappa_gs}$ is needed. This proves, for example, the sufficient hard endpoint bound $|\Lambda'|\ge c_gM Q^{-5}$.

The $g-1$ nontrivial vertical modes are included by taking $b_1=0$, $z=\zeta_{c_1}\ne1$ and retaining the exact wall-side identity $\Phi_{0,c_1}=\widehat M_{c_1}$. If $3\mid c_1$, then $A_*=1$ and (17c) supplies the soft first alias; otherwise $A_*$ is a nontrivial cube root and the fixed argument of $z$ supplies the hard separation. Their combined cost is $O_g(N+\log Q)$.

Multiplication of all hard and soft factors, followed by (11), proves (7) on (17). A detailed version of the exact resummation and endpoint bounds is in [the analytic companion](../tmp/bethe-determinant-analytic.md).

### Fixed cusp residue consequence

On every family (5), the complete residue has the same quadratic pressure as its full gamma numerator. Thus the previously derived fixed-cusp pressure $P_{C,d}$ is the actual grouped-residue pressure on these sequences. Every nonbasic family has nonpositive pressure, including the zero-rate boundary cusps. The basic family keeps its inherited positive pressure. This does not give uniformity over growing cusp data or compact quotient shapes.

## Uniform arithmetic bound and its scale

The companion [arithmetic derivation](../tmp/bethe-determinant-arithmetic.md) supplies a genuine all-label rate bound without a moving-nome constant. Define

\[
\tau_\infty=-\frac5{24}+\frac{iL}{2\pi},\quad
M_Q=\begin{pmatrix}48Q&5\\0&48Q-24\end{pmatrix},\quad
D_Q=1152Q(2Q-1).
\]

Then $\tau_Q=M_Q\tau_\infty$ exactly. If $f=\Lambda_\chi\in M_1(\Gamma(\mathfrak L))$ with $\mathfrak L=\operatorname{lcm}(144Q,N)$, the pullback $g(\tau)=f(M_Q\tau)$ is a weight-one form on $\Gamma(\kappa)$, where $\kappa=\mathfrak L D_Q\le C NQ^3$. This follows directly from

\[
M_Q\Gamma(\mathfrak L D_Q)M_Q^{-1}\subset\Gamma(\mathfrak L).
\]

Explicit torsion-theta cusp expansions give algebraic integer coefficient control after multiplication by $\kappa$. A modular norm of index at most $\kappa^3$, followed by its cyclotomic field norm, produces a nonzero integer polynomial in $j(\tau_\infty)$ of degree and logarithmic height $O(\kappa^4\log(N\kappa))$. Applying [Nesterenko's quantitative Theorem 2](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=158&what=fullteng) at this one fixed algebraic nome gives

\[
\boxed{
-\log|\mathscr D_H|
\le C N^{17}Q^{48}[\log(NQ+e)]^{28}.
}
\tag{18}
\]

All degree, height, field-conjugate, and extra norm-factor losses are given in the companion. The constant in (18) is independent of $N,Q,m,n,r$. At the chosen prime scale, the right side is $O(N^{17}\log^{124}N)$, which is far larger than $N^2$. This theorem does not imply (4) or a bound smaller than the basic pressure.

The direct alternative also has a quantified failure. Theta-product truncants lie in an algebraic field of degree $O(QNn)$ and have logarithmic height $O(NJ^2)$ at truncation length $J$. Their certified nonzero lower bound is $\exp[-O(QN^2nJ^2)]$, while the certified tail is only $O(N4^{-J})$. Increasing $J$ cannot make this Liouville bound dominate the error. This is a limitation of those estimates, not evidence of an actual very small eigenvalue.

## Cancellation geometry and discrete sampling

The [analytic companion](../tmp/bethe-determinant-analytic.md) computes the complete flavor divisor of each eigenvalue. For fixed $\tau,H$ and $d_\chi=\operatorname{ord}\chi$, $\Lambda_\chi(\alpha)$ is an elliptic function with simple poles and the exact degree

\[
\deg\operatorname{div}_\infty\Lambda_\chi
=\begin{cases}
4N(1-1/d_\chi),&d_\chi\text{ odd},\\
N(4-3/d_\chi),&d_\chi\text{ even}.
\end{cases}
\tag{19}
\]

The zero divisor has the same degree. The function descends through $\ker\chi$, reducing these degrees to $4(d_\chi-1)$ and $4d_\chi-3$. The [completed Kronecker calculation](../tmp/kronecker-standard-spectrum.md) gives an explicit order-three example with a nontorsion zero. Thus a universal factorization using only separated torsion zeros would be false.

Cartan/Jensen small-value bounds do not automatically select an allowed prime. The candidate set has only $\asymp\log^2N/\log\log N$ points. Arbitrarily small exceptional disks can contain each candidate separately; their total radius can be much smaller than the candidate spacing. A useful argument must additionally bound their number below the number of candidates, locate them away from the samples, or prove arithmetic separation. The actual divisor budget (19) is much larger than the number of candidates. The companion states the needed anchor and normalization hypotheses and gives a polynomial counterexample to the invalid sampling inference. It is not a physical obstruction sequence.

## Complete cluster alternative

An individual small inverse Jacobian need not remain large after its complete nearby residue cluster is summed. This suggests a different sufficient theorem, but its quantitative hypotheses must be supplied.

At a standard point every nonzero pair difference has torus separation at least $c/N$ from the vector divisor, and every shifted flavor argument has separation at least $c/(QN)$ from its theta or gamma divisor. The latter follows from $Q\nmid n$ and the vertical coordinates $k/n\pm1/(2Q)$, $k/n\pm1/Q$. The base nome stays in a fixed compact annulus. Convergent gamma products therefore give a logarithmic derivative bound $CQN$ per pair in a sufficiently small neighborhood. If the additive gauge coordinates move by at most

\[
\rho_N=\frac{c}{QN\log(N+e)},
\tag{20}
\]

the full numerator is holomorphic and nonzero there, and

\[
\sup_{\|u-u_H\|_\infty\le\rho_N}
\left|\log\left|\frac{\mathcal Z(u)}{\mathcal Z(u_H)}\right|\right|
\le \frac{C N^2}{\log(N+e)}=o(N^2).
\tag{21}
\]

Thus the all-label numerator theorem also supplies a local gamma-action bound on these small neighborhoods. It does not yet bound the corresponding meromorphic residue carrier.

For a complete local zero cluster of the actual Bethe map $F_i=1-A_i$, let $\Gamma_H$ be a surrounding residue cycle entirely in that neighborhood. Include every zero component and every needed face; do not assign a standard-only incidence by assumption. A sufficient contour condition is

\[
\log\operatorname{Vol}(\Gamma_H)=o(N^2),\qquad
\sup_{\Gamma_H}\sum_{i=1}^{N-1}\log^+\frac1{|F_i|}=o(N^2).
\tag{22}
\]

The exact residue integral, (21), and (22) would bound the absolute complete cluster by $\exp[o(N^2)]$. A polynomial or $\exp[o(N^2)]$ number of such clusters would retain this rate. This would be a cancellation-aware estimate and would not require a lower bound for each Jacobian.

Finite theta degree or a small logarithm of the number of roots does not establish (22). Even in one variable, $F_\epsilon(z)=\epsilon z$ has one isolated zero and bounded numerator $1$, while the complete residue is $1/\epsilon$. In a genuine collision example, $F_\epsilon(z)=\epsilon(z^2-\epsilon^2)$ and numerator $z$ give two residues whose complete sum is again $1/\epsilon$. Root count and inclusion of both roots do not control the small analytic prefactor. The useful cancellation for $z^2-\epsilon^2$ depends on an independently controlled leading factor.

For the Bethe map, the corresponding missing input is a quantitative lower bound on a suitable multivariable boundary or on the nonvanishing local analytic factor after all clustered zeros are extracted. A Bezout bound on possible multiplicity is not such a lower bound. The contour may also have to include nearby nonstandard or continuous components and contact faces. Their original-cycle incidence remains a separate obligation.

## Remaining determinant pressure

Equations (7)–(8) prove complete fixed-cusp denominator control, including the exact-wall family. Equation (18) is a uniform all-label lower bound, but it has the wrong rank scale. The divisor and sampling analysis explains why qualitative nonvanishing, theta-pole separation, and a generic exceptional-measure argument do not bridge that gap for the remaining growing-cusp and compact-shape labels.

No concrete sequence violating (4) has been constructed. The complete nonbasic standard sum is still unbounded at the needed quadratic scale. Even a future completion of (4), or a valid complete-cluster substitute, would leave the nonstandard, continuous, scalar-contact, original-cycle incidence, and original four-charge extraction problems. No full-index pressure or coefficient-window conclusion is asserted.
