# Tall standard grid and physical scalar current

Date: 2026-10-28. Eleventh analytic batch. Status: the complete nonbasic standard numerator is bounded through all labels, every standard Jacobian is proved nonzero at the arithmetic supporting point, and a complete family of genuine scalar contacts is bounded on a fixed four-phase interval. The full inverse determinant and the remaining signed current are unresolved. New derivations await independent review.

The numerator theorem removes the tall-label restriction from the previous batch: at the rational supporting point with the prime regulator, the complete gamma numerators of all nonbasic Hong–Liu labels have upper quadratic pressure zero. The basic numerator retains its positive rate $P_0>0.027$. A separate modular argument proves that every standard grid is regular and isolated at that same point, including all soft Jacobian modes. It gives no uniform lower bound for the nonzero determinant.

The original-cycle calculation crosses genuine scalar poles and retains every matching and deformed bulk term. On a fixed scalar phase interval containing both supporting phases, the complete family with at most $N/10$ particles outside eighteen-strings has raw pressure below $49/2000$. Its original four-charge coefficient error is below the gravitational target by more than $1/400$. The exact complement with larger defect remains.

These results do not establish dominance of the basic residue, a full supporting-index pressure, or the original entropy proposition.

## Physical parameter and regulator

Let $L=\log4$. The rational supporting point is

\[
x=e^{-\delta}e^{2\pi i/18},\quad
u=v=\frac14e^{2\pi i19/72},\quad
p=q=\frac14e^{-\delta/2}e^{-2\pi i5/24},
\qquad xuv=pq.
\tag{1}
\]

For the all-label standard theorem use the explicit prime regulator

\[
\boxed{
Q_N\in[\log^2N,2\log^2N]\text{ prime},\quad Q_N\nmid N,
\qquad \delta_N=\frac{2L}{2Q_N-1}.}
\tag{2}
\]

The previous batch established its existence through all sufficiently large integer ranks. The scalar contact theorem holds whenever $\delta_N>0$, $\delta_N\to0$, and $\log(1/\delta_N)=o(N)$, so it applies both to (2) and to the distinct slow radius $\delta_N=1/\log(N+e)$. Their scopes are kept separate whenever a result specifically requires (2).

Write $\mathcal Z_H=\mathcal I_1^{N-1}\mathcal W_H$ for the full gamma numerator, including the original $SU(N)$ Cartan factor. For an isolated standard label,

\[
N=mn,\quad 0\le r<n,\quad
H=\left\{\frac jm+\frac{k}{n}\left(\tau+\frac rm\right)\right\},
\]
\[
\boxed{
\mathcal B_H=(-1)^{N-1}
\frac{\mathcal Z_H}{\prod_{\chi\ne1}\Lambda_\chi}.}
\tag{3}
\]

This is the complete grouped standard residue with center, Weyl, and determinant-one factors already included. The basic label is $H_{1,N,0}$.

## Every standard numerator

The full derivation is in [the all-label numerator calculation](../tmp/tall-standard-numerator.md). It begins with the exact root-of-unity gamma multiplication

\[
\mathcal Z_{m,n,r}
=\frac{m^N}{\mathcal I_1}
(\mathcal I_1^{\rm eff})^N
\prod_{k=1}^{n-1}W_{\rm eff}(\omega^k)^{m(n-k)},
\qquad
\omega=e^{2\pi i(m\tau+r)/n}.
\tag{4}
\]

For every label and every shear at (2), the complete defining products give

\[
\boxed{
\left|\log|\mathcal Z_{m,n,r}|-N\log m\right|
\le\frac{\delta_NN^2}{2}
+C\frac{N^2}{m^2}+CN\log(Q_NN+1).}
\tag{5}
\]

Unlike the tenth batch's relative alias expansion, (5) does not require $m/(Qn)\to\infty$. It retains the exact errors near every crossed scalar or doubled-flavor strip. Therefore every sequence with $m\to\infty$ has numerator rate zero.

For fixed $m$, replacing the vertical pair product by its zero-regulator value costs

\[
O_m\!\left(\delta_NN^2\log(N+1)+N\log(Q_NN+1)\right)=o(N^2).
\tag{6}
\]

The boundary Cartan singularity when $18\mid m$ is retained separately and is only $O_m(N\log Q_N)$. Set

\[
a_0=e^{-2\pi i17/36},\quad
A_\ell=a_0^{m\ell},\quad
z_\ell=e^{2\pi i\ell(m\tau_0+r)/n},\quad
\tau_0=-\frac5{24}+\frac{iL}{2\pi},
\]
\[
E_\ell=A_\ell^2+A_\ell^{-2}-2,\qquad
D_\ell=A_\ell^2-A_\ell^{-2}+2A_\ell^{-1}-2A_\ell.
\]

Exact annular gamma expansions and the full triangular pair multiplicity give

\[
\frac{\log|\mathcal Z_{m,n,r}|}{N^2}
=\operatorname{Re}\frac1{mn^2}\sum_{\ell\ge1}\frac1\ell
\left[nE_\ell\frac{z_\ell}{1-z_\ell}
+D_\ell\frac{z_\ell}{(1-z_\ell)^2}\right]+o_m(1),
\tag{7}
\]

uniformly in $r$. Its tail after $\ell=J$ is bounded by

\[
\frac4{m^2L}\sum_{\ell>J}\ell^{-2}
+\frac8{m^3L^2}\sum_{\ell>J}\ell^{-3}.
\tag{8}
\]

Thus growing shear labels can be classified before any fixed-label action is used. If $r/n$ tends to an irrational value, the rate is zero. If $r/n\to b/h$ in lowest terms and $|hr-bn|\to\infty$, the rate is again zero. The only remaining subsequence has

\[
hr-bn=d\in\mathbb Z\text{ fixed},\qquad C=mh,
\]

and its rate is the explicit cubic

\[
\boxed{
P_{C,d}=-HcL\,
\frac{x_d^2+cx_d+y_C^2}{(x_d^2+y_C^2)^2},
\quad x_d=d-\frac{5C}{24},\quad y_C=\frac{CL}{2\pi}.}
\tag{9}
\]

Here $\eta=\{C/18\}$ and $b_C=\{17C/36\}$. If $\eta+2b_C=1$, set $(H,c)=(\eta,b_C)$; if it is two, set $(H,c)=(\eta-1,b_C-1)$. When $18\mid C$, the rate is zero directly. Otherwise $Hc>0$ and $|c|<1/2$.

For every $C\ge2$, $y_C>1/4$ makes the numerator in (9) positive, so the rate is negative. For $C=1$, every $d\ne0$ is negative as well. The sole positive exception $C=1,d=0$ forces precisely the basic label. It equals the previously evaluated $P_0>0.027$.

Combining this exhaustive subsequence classification with (5) proves

\[
\boxed{
\limsup_N\frac1{N^2}
\max_{\substack{mn=N,\ 0\le r<n\\(m,n,r)\ne(1,N,0)}}
\log|\mathcal Z_{m,n,r}|\le0,}
\tag{10}
\]
\[
\boxed{
\lim_N\frac1{N^2}\log\left(1+
\sum_{H\ne H_{1,N,0}}|\mathcal Z_H|\right)=0.}
\tag{11}
\]

There are only $O(N\log N)$ labels. Every physical gamma mode, pair multiplicity, and original Cartan factor remains in (10)–(11). This is a complete nonbasic numerator bound, not a bound for the residues in (3).

## Every standard grid is isolated

The separate [all-label spectrum calculation](../tmp/tall-standard-spectrum.md) proves exact nonvanishing at (1)–(2). It applies more generally to every $N\ge2$ and prime $Q>5$ with $Q\nmid N$.

Let $a=p/u$ and write its additive parameter as the torsion section

\[
\alpha(\tau)=\frac{15-68Q}{144Q}+\frac\tau{2Q}.
\tag{12}
\]

It agrees with the physical $a$ at (1), has exact order $144Q$, and $2\alpha$ has exact order $72Q$. Neither can meet an order-$N$ grid. The complete theta derivative is

\[
\mathcal K(h)=\frac1{2\pi i}
\left[\ell(h+2\alpha)+2\ell(h-\alpha)
-\ell(h-2\alpha)-2\ell(h+\alpha)\right],
\]
\[
\Lambda_\chi=\sum_{h\in H}\mathcal K(h)[1-\chi(h)^{-1}].
\tag{13}
\]

Its four coefficients have both zero sum and zero first shift moment. These cancel the theta modular anomaly and every period-lift correction. Consequently each $\Lambda_\chi$ is a holomorphic weight-one modular form on
$\Gamma(\operatorname{lcm}(144Q,N))$, with algebraic expansions at every cusp.

The exact crossed-strip aliases prove that none is identically zero. A hard character has nonzero constant cusp term. A vertical character either has a nonzero winding term or one of the explicit nonzero first soft terms $D^m$ or $E^m$ from the tenth batch. Thus no soft character is discarded in this argument.

A finite norm to the full modular group shows directly that a zero of any such nonzero modular form has algebraic $j$-invariant: the norm, raised to the twelfth power and divided by a power of the modular discriminant, is a nonzero polynomial in $j$ with algebraic coefficients. At the physical point,

\[
p_*=e^{-2\pi i5/24}4^{-2Q/(2Q-1)}
\]

is algebraic. [Nesterenko's theorem](https://doi.org/10.1070/SM1996v187n09ABEH000158) makes $j(\tau_*)$ transcendental. Therefore

\[
\boxed{\Lambda_\chi(\tau_*)\ne0
\quad\text{for every standard label and every }\chi\ne1.}
\tag{14}
\]

The argument is qualitative. Arithmetic strip separation also gives

\[
|\Lambda_\chi|\le CN^2Q_N,\qquad
\log|H_N|\le O(N\log N),
\tag{15}
\]

but this is the opposite inequality from the required inverse bound. No lower estimate of order $-o(N^2)$ follows from (14). The optimized irrational supporting phase is outside this modular arithmetic argument.

## Genuine scalar transport

The [complete scalar transport](../tmp/supporting-scalar-transport.md) starts with the original physical current and crosses genuine scalar poles. It uses the full balanced four-phase radius torus

\[
|x|=e^{-\delta_N},\quad |u|=|v|=\frac14,
\quad |p|=|q|=\frac14e^{-\delta_N/2},\quad xuv=pq,
\]

and the fixed scalar phase interval

\[
\boxed{\left|\arg x-\frac\pi9\right|\le\frac1{200}.}
\tag{16}
\]

All four phases are retained; $p=q$ and $u=v$ are not imposed. The interval contains the rational and exact optimizing supporting phases.

The original scalar Cauchy determinant gives a finite contour hierarchy. It forms pairs, then strings of length at most four, eight, and sixteen. Marked pairs remain eligible for every earlier physical contact; the surviving marked pairs move outward across the reverse walls and produce strings of length at most eighteen. Every wall retains all partial matchings and the uncontracted contour. The outward residue sign and reversed contour orientation give the same coefficient $-1$ per contact as in the inward move.

The exact result has the form

\[
\boxed{I_N=\sum_{\gamma\in\Gamma_N}c_\gamma\mathcal F_{\gamma,N},}
\tag{17}
\]

with at most $(N+1)^{42}$ grouped histories and total coefficient variation at most $(N+1)^{42}N^{2N}$. All final string lengths are at most eighteen. Their contour heights are fixed rational numbers with denominator sixteen, and every final scalar denominator has radial exponent of magnitude at least $1/16$. The full source and the original single $SU(N)$ subtraction remain in every $\mathcal F_{\gamma,N}$.

Let

\[
R_\gamma=N-18k_{18}(\gamma)
\]

count the original particles outside eighteen-strings. The complete source on (16), including the resonant modes divisible by eighteen, gives the uniform rate bound

\[
B(\rho)=\frac{72}{25}\left[
\frac{\rho^2}{3}
+\frac89\frac{17}{400}\rho
+\frac{20}{27}\left(\frac{17}{400}\right)^2
+\frac{4^{-18}}{1-4^{-18}}\right]
\tag{18}
\]

for the complete sum of histories with $R_\gamma\le\rho N$. In particular,

\[
\boxed{B(1/10)<\frac{49}{2000}<0.027,
\qquad B(1/18)<\frac{13}{1000}.}
\tag{19}
\]

The selected family is nonempty through every sufficiently large integer rank, including the bounded residual particles when $18\nmid N$.

For either threshold, retain the exact decomposition

\[
\boxed{I_N=I_N^{\le\rho}+I_N^{>\rho}.}
\tag{20}
\]

Every larger-defect history, separated bulk, and partial contact is in $I_N^{>\rho}$. Outside (16), the original phase integral remains unchanged. Thus discarding $I_N^{\le\rho}$ only inside that interval defines an actual error in the original four-charge coefficient integral, with the full local bound

\[
|e_N(a)|\le
\exp\left[N^2(B(\rho)+o(1))+
\delta_Na_1+L(a_2+a_3+a_4)+\frac{\delta_N}{2}a_4\right].
\tag{21}
\]

At $\alpha_\star=(1,544/3375,544/3375,0)$, the fixed gravitational allowance is greater than $27/1000$. For $\rho=1/10$, (19) therefore gives a local gap greater than $1/400$. The complete four-charge Gaussian square completion adds $3L^2/(4\kappa)$; its gap remains greater than $1/1000$ for $\kappa\ge1024$. No charge tail or phase-restriction contribution is omitted.

## Remaining signed value

The standard numerator result and all-label isolation fit at exactly the same rational supporting point and prime regulator. They reduce the remaining standard amplitude question to a quantitative lower bound for

\[
\prod_{\chi\ne1}\Lambda_\chi(H)
\]

uniformly over the tall labels. If its reciprocal had only subquadratic growth, (11) would make the complete nonbasic standard residue sum exponentially smaller than the basic residue. This is a conditional consequence, not a proved dominance theorem.

The genuine scalar contact bound evaluates a complete part of the original four-charge current, but its signed large-defect complement in (20) is not bounded. The canceled auxiliary packet from the tenth batch is separate and does not delete this complement or any genuine scalar contact.

Even a completed standard-residue theorem would still require the nonstandard, continuous, and original-incidence current. Neither the qualitative modular theorem nor the small-contact-family cap controls that remaining signed value. The original entropy proposition remains unresolved.
