# Analytic zero divisor and regulator sampling

Date: 2026-10-28. Status: new exact divisor calculation, a precise limitation of the Cartan/Jensen route, and a subsequent quantitative completion of the fixed-layer exact-wall family. No all-label subquadratic inverse-determinant bound is proved. The exploration entry and required input were read in full; the complete spectrum, numerator, and mixed-grid notes supply the normalization and previously established results. No parameter scan or unchanged-proof rerun was performed.

The actual character eigenvalue, regarded as a function of the flavor parameter at fixed elliptic curve and fixed standard subgroup, has an explicit simple-pole divisor of degree proportional to the rank. Its zero divisor has the same degree. Consequently a generic minimum-modulus argument must control distance from a substantial zero divisor, not merely distance from the known theta poles. A Cartan exceptional set with tiny total radius does not solve the specified discrete prime-regulator problem: its components can contain every eligible prime sample.

## Exact parameter and normalization

Write $L=\log4$ and retain the physical point

\[
\delta_Q=\frac{2L}{2Q-1},\qquad
\tau_Q=-\frac5{24}+\frac{iQ\delta_Q}{2\pi},\qquad
\alpha_Q=-\frac{17}{36}+\frac{i\delta_Q}{4\pi}.
\]

Here $Q$ is prime, $Q\nmid N$, and $\log^2N\le Q\le2\log^2N$. For the standard subgroup $H\subset E_\tau$ of order $N$ and an actual nontrivial character $\chi$, including the shear carry, use

\[
\Lambda_\chi(\alpha;\tau)
=\frac1{2\pi i}\sum_{h\in H}(1-\chi(h)^{-1})
\bigl[\ell(h+2\alpha)+2\ell(h-\alpha)
-\ell(h-2\alpha)-2\ell(h+\alpha)\bigr],
\tag{1}
\]

where $\ell=\theta_0'/\theta_0$. This is the raw eigenvalue of [the complete spectrum calculation](tall-standard-spectrum.md), not a determinant with selected modes removed. The grouped residue and raw Jacobian are

\[
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}
{\prod_{\chi\ne1}\Lambda_\chi},\qquad
H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi.
\tag{2}
\]

The desired missing estimate remains

\[
\max_{H\ne H_{\rm basic}}
\left[-\sum_{\chi\ne1}\log|\Lambda_\chi(\alpha_Q;\tau_Q)|\right]
=o(N^2).
\tag{3}
\]

The already proved bound $|\Lambda_\chi|\le CN^2Q$ concerns the opposite direction.

## Exact flavor divisor

In this section $\tau$, $H$, and $\chi$ are fixed while $\alpha$ varies on $E_\tau$. Let $d>1$ be the order of $\chi$ and put

\[
H^{(2)}=[2]^{-1}H.
\]

This set has $4N$ points and contains $H$. The combination in (1) is elliptic in $\alpha$: both its coefficient sum and its coefficient-weighted shift sum vanish. Its only possible poles lie in $H^{(2)}$, and each possible pole is simple.

The residues can be computed without an approximation. At $\beta\in H$, write $\chi(\beta)=e^{i\theta}$. The two doubled shifts in (1) contribute $1-\cos(2\theta)$ to $2\pi i$ times the residue. The two undoubled shifts contribute $-4(1-\cos\theta)$. Therefore

\[
\boxed{
2\pi i\,\operatorname{Res}_{\alpha=\beta}\Lambda_\chi
=-8\sin^4(\theta/2),\qquad \beta\in H.}
\tag{4}
\]

If $\beta\in H^{(2)}\setminus H$, only the doubled shifts have a pole, and

\[
\boxed{
2\pi i\,\operatorname{Res}_{\alpha=\beta}\Lambda_\chi
=1-\operatorname{Re}\chi(2\beta).}
\tag{5}
\]

These formulas include coincident $h$ and $-h$: the two Laurent contributions still add as shown. In particular every $\beta\in H$ with $\chi(\beta)\ne1$ is an actual pole, so the flavor family is nonconstant and is not identically zero.

There are $N-N/d$ poles inside $H$. The total number of points in $H^{(2)}$ for which $\chi(2\beta)\ne1$ is $4(N-N/d)$. Among them, the points already in $H$ number $N-\gcd(d,2)N/d$. Thus the exact pole degree is

\[
\boxed{
D_\chi=4N-\frac{(5-\gcd(d,2))N}{d}
=\begin{cases}
4N(1-1/d),&d\text{ odd},\\
N(4-3/d),&d\text{ even}.
\end{cases}}
\tag{6}
\]

All poles counted in (6) are simple. A nonconstant meromorphic function on the compact elliptic curve has equal zero and pole degrees, so $\Lambda_\chi$ has exactly $D_\chi$ zeros, counted with multiplicity. This proves the presence of an actual zero divisor; it does not identify its position relative to the physical torsion point.

The known pole geometry is quantitatively benign. At $\tau_Q$, the elliptic curve stays in a fixed compact subset of the upper half-plane. Distinct points in $H^{(2)}$ have flat-torus separation at least $c/N$, since they are $2N$-torsion. Every nonzero residue in (4) has modulus at least $c/d^4$, and every nonzero residue in (5) has modulus at least $c/d^2$. The physical prime clearance separates $\alpha_Q$ from all these poles. None of those facts gives separation from the zeros.

## Symmetry and forced zero

Let $K_\chi=\ker\chi$, of cardinality $N/d$. Translation by a point of $K_\chi$ preserves (1). One way to see this without making choices of theta representatives is to compare principal parts using (4)–(5): the difference under such a translation is an entire elliptic function, hence a constant, and iteration through the finite order of the translation makes that constant zero. Thus $\Lambda_\chi$ descends to $E_\tau/K_\chi$, where its degree is

\[
\frac{D_\chi}{N/d}
=\begin{cases}4(d-1),&d\text{ odd},\\4d-3,&d\text{ even}.\end{cases}
\tag{7}
\]

The function is odd in $\alpha$. Its Taylor expansion at zero starts at order at least three: the shift moments of orders zero, one, and two vanish in (1), and the $h=0$ weight is zero. Consequently every point of $K_\chi$ is a zero of multiplicity at least three. The regular nonzero two-torsion points of the quotient are also zeros by oddness. For $d=2$, those forced zeros already exhaust the reduced degree five. For larger character order they do not generally exhaust the divisor count; (7) alone supplies no zero-free region.

This observation is an interface for a possible explicit divisor factorization. It is not such a factorization, and it does not assume that the remaining zeros are torsion or nontorsion.

## What a Cartan estimate would require

For a holomorphic function $f$ on a unit disk, suppose

\[
\sup\log|f|\le M,\qquad \log|f(z_0)|\ge m.
\]

The one-variable Cartan estimate gives, on a fixed smaller disk, a lower bound of the form $M-CH(M-m)$ outside disks of total radius less than $e^{-H}$. The number of exceptional disks can be taken at most $C(M-m)$, and each retained disk contains a zero. This is the one-dimensional statement of [Goldstein–Schlag–Voda, Lemma 2.2 and Remark 2.3](https://arxiv.org/pdf/1609.09164).

Two inputs are needed before applying this statement to the physical determinant: a holomorphic normalization after all poles are removed, with quantitative control of the removing factor; and an explicit lower anchor $m$ in a disk connected to the physical point. Finite-rank nonvanishing does not give that lower anchor. The cusp leading coefficients in the existing spectrum proof concern a different limit and have not been transported to such a bounded-disk estimate with adequate rank dependence.

Even if those inputs gave a very small exceptional set, a further discrete sampling problem would remain.

## Why a small exceptional set cannot select the prime

Let

\[
\mathcal P_N=\{Q\text{ prime}:\log^2N\le Q\le2\log^2N,\ Q\nmid N\}.
\]

Its cardinality is of order $\log^2N/\log\log N$. Distinct candidate radii have separation

\[
|\delta_Q-\delta_{Q'}|
=\frac{4L|Q-Q'|}{(2Q-1)(2Q'-1)}
\ge\frac{c}{\log^4N}.
\tag{8}
\]

Hence disks with total radius much smaller than this separation contain at most one candidate each. To guarantee an admissible candidate outside their union one still needs fewer than $|\mathcal P_N|$ disks. A small total radius, measure, or logarithmic capacity alone does not ensure that inequality. The divisor bound $D_\chi\le4N$, even for one eigenvalue, is much larger than the number of prime candidates; the determinant has at most $4N(N-1)$ flavor poles before cancellations. These are upper bounds, not assertions that every allowed pole or zero occurs for the complete determinant, and they do not provide the required small component count.

The sampling obstruction already occurs for elementary analytic functions with modest growth. Let $t_1,\dots,t_M\in[1/4,3/4]$ be the candidate radii after an affine rescaling, let

\[
P_N(z)=\prod_{j=1}^M(z-t_j),\qquad
\epsilon_N=e^{-N^3},\qquad
f_N(z)=\frac{P_N(z)+\epsilon_N}{P_N(2)+\epsilon_N}.
\tag{9}
\]

Then $f_N(2)=1$, its logarithmic supremum on any fixed disk containing $2$ and the interval is $O(M)$, and it is nonzero at every candidate. Nevertheless

\[
-\log|f_N(t_j)|=N^3+O(M)
\quad\text{for every }j.
\tag{10}
\]

Its small-value set is compatible with $M$ extremely small disks, one near each candidate. Thus even a polynomially controlled analytic growth bound, a good lower anchor, and exact nonvanishing at all candidate samples do not imply a good prime sample. Equation (9) is a counterexample to that inference, not a constructed Bethe determinant or a counterexample to the desired physical bound.

## Remaining analytic input

The route would close only with additional structure, for example an explicit factorization locating every relevant zero and giving its distance from the physical torsion point; a uniform lower bound on the resulting compact-modulus factors; or a quantitative arithmetic estimate for sampling those factors at the prescribed primes. A generic Cartan/Jensen argument supplies none of these by itself. It also cannot justify replacing the specified prime regulator by an unproved generic perturbation.

The exact all-label numerator result remains intact. This note neither establishes an enhanced nonbasic residue nor rules one out. In particular it supplies no full-standard-sum dominance, nonstandard-current estimate, original-cycle incidence statement, or coefficient-window conclusion.

## Fixed-layer exact-wall completion

The following is a subsequent targeted extension, using the modular-cusp reduction supplied by the determinant lead. It resolves that reduction's exceptional wall for every **fixed** transformed vertical size $g$ divisible by three. Constants and the sufficiently large rank threshold may depend on $g$. No assertion uniform in growing $g$ is made.

Take

\[
\gamma=\begin{pmatrix}5&1\\24&5\end{pmatrix},\qquad
\tau'=\frac{5\tau_Q+1}{24\tau_Q+5}
=\frac5{24}+\frac{i}{576\,\operatorname{Im}\tau_Q}.
\]

After subtracting eleven periods from the transformed flavor, write

\[
\alpha'=A_0+\frac{\tau'}3,\qquad
A_0=-\frac{85}{36}+\frac1{48Q},\qquad
p'=e^{2\pi i\tau'},\quad D=e^{2\pi iA_0}.
\tag{11}
\]

The transformed subgroup is $(M,g,r')$, with $N=Mg$ and $0\le r'<g$. Put

\[
j=-g/3,\qquad k=2g/3+1,\qquad
\zeta_c=e^{-2\pi ic/g},\qquad
q_0=p'^{M/g}\zeta_{-r'},\qquad
U=D^M\zeta_{-r'}^j.
\tag{12}
\]

All powers retain the displayed additive period. The radial constant is

\[
P'_Q=-\log|p'|
=\frac{\pi^2}{144L}\left(1-\frac1{2Q}\right),
\qquad \rho_Q=|p'|^{1/g}.
\tag{13}
\]

Thus $\rho_Q$ is bounded above by a constant strictly less than one, depending only on fixed $g$. Every $A=D^b\zeta_c^j$ and $U$ below is a $144Q$-th root of unity. Since $Q\nmid N$ and $Q>5$, one has $U\ne1,-1$. Every nonzero difference between these roots has modulus at least $c/Q$.

### Exact remainder

The crossed-strip formula, continued to this wall from radial flavor fraction greater than $1/3$, has $B=g/3$ and $A_{\rm floor}=2g/3$. It gives, for a positive horizontal harmonic $\ell$,

\[
\Phi_{\ell,c}
=2V-V^2+\frac{Z\,C(V)}{1-Z},
\quad
Z=p'^{\ell/g}\zeta_c,\quad V=D^\ell\zeta_c^j,
\]
\[
\boxed{C(V)=2V-V^2+V^{-2}-2V^{-1}
=-\frac{(V-1)^3(V+1)}{V^2}.}
\tag{14}
\]

This is an exact rational identity. Only the first two terms fail to decay with $\ell$. Their geometric sums are evaluated by the same wall-side continuation; the complete sampled theta expression is regular because $U\ne\pm1$.

For $0<b<M$, set

\[
z=p'^{b/g}\zeta_c,\qquad A=D^b\zeta_c^j,
\qquad R(Z,V)=\frac{ZC(V)}{1-Z}.
\]

The full character eigenvalue is

\[
\begin{aligned}
\frac{\Lambda_{b,c}}M
={}&\frac{(A-1)^2(A-U)^2}{A^2(1-U^2)}
+2\sum_{h\ge1}R(q_0^h,U^h)\\
&-\sum_{h\ge0}R(zq_0^h,AU^h)
-\sum_{h\ge1}R(z^{-1}q_0^h,A^{-1}U^h).
\end{aligned}
\tag{15}
\]

Every sum in (15) now converges absolutely. For $b=0,c\ne0$, the same expression holds with $z=\zeta_c$, $A=\zeta_c^j$. Here the formal zero-harmonic value $\Phi_{0,c}$ equals the complete winding transform $\widehat M_c$; the factors $1-z$ are nonzero. This equality follows either from $\widehat M_c=1-F_{0,c}$ or from the Dirichlet-polynomial floor sum, with repeated residues modulo $g$ retained when $A_{\rm floor}>g/2$. The trivial mode $b=c=0$ is excluded.

### Sparse soft mode

Suppose first $A=1$. The bulk term and the $h=0$ remainder vanish. Equation (15) becomes

\[
\frac{\Lambda_{b,c}}M
=\sum_{h\ge1}C(U^h)
\left[
\frac{2q_0^h}{1-q_0^h}
-\frac{zq_0^h}{1-zq_0^h}
-\frac{z^{-1}q_0^h}{1-z^{-1}q_0^h}
\right].
\tag{16}
\]

The bracket has the exact factorization

\[
-\frac{(z-1)^2}{z}\,
\frac{q_0^h(1+q_0^h)}
{(1-q_0^h)(1-zq_0^h)(1-q_0^h/z)}.
\tag{17}
\]

On the unit circle,

\[
|C(U^h)|
=|U^h-1|^2|U^h-U^{-h}|
\le h^3|U-1|^2|U-U^{-1}|
=h^3|C(U)|.
\tag{18}
\]

Moreover $|C(U)|\ge cQ^{-4}$. For $0<b<M$, both $|z|$ and $|q_0/z|$ are at most $\rho_Q$; for $b=0,c\ne0$, $|z|=1$ but $|1-z|\ge c_g$. Consequently the first harmonic in (16) has a uniform relative tail $O_g(|q_0|)$. In particular

\[
\boxed{
|\Lambda_{b,c}|\ge c_g M Q^{-4}\rho_Q^{M-b}
\quad\text{when }A=1.}
\tag{19}
\]

For $b=0,c\ne0$ this gives the same bound with exponent $M$. The symmetry $(b,c)\mapsto(M-b,-c-r')$ sends $(A,z)$ to $(U/A,q_0/z)$, so

\[
\boxed{
|\Lambda_{b,c}|\ge c_g M Q^{-4}\rho_Q^b
\quad\text{when }A=U.}
\tag{20}
\]

The cases are disjoint because $U\ne1$. The equation $A=1$ requires $Q\mid b$, and $A=U$ requires $Q\mid(M-b)$. Hence only $O_g(M/Q+1)$ modes are soft. Summing the radial losses in (19)–(20), including the fixed number of vertical modes, costs at most

\[
O_g(M^2/Q+M\log Q+M)=O_g(N^2/Q+N\log Q).
\tag{21}
\]

This estimate uses every actual soft eigenvalue; their limiting zeros are not removed from the product.

### Hard interior and endpoint

For $A\ne1,U$, the bulk factor in (15) has modulus at least $cQ^{-4}$. The complete remainder is $O_g(\rho_Q^b+\rho_Q^{M-b})$. Thus all modes with

\[
\min(b,M-b)\ge C_g\log Q
\]

have $|\Lambda_{b,c}|\ge c_g M Q^{-4}$. By symmetry it remains to treat $b\le C_g\log Q$. Retaining its exact first endpoint term in (15) gives

\[
\boxed{
\frac{\Lambda_{b,c}}M
=\frac{(A-1)^2}{A^2}
\frac{(A-U)^2-z(1-AU)^2}
{(1-U^2)(1-z)}
+O_g(\rho_Q^{M-b}).}
\tag{22}
\]

For $|A|=|U|=1$, the ratio $[(A-U)/(1-AU)]^2$, whenever defined, is nonnegative real. The phase of $z$ is a $24g$-th root of unity. If $z$ is not positive real, the two terms in the numerator of (22) therefore have a fixed angular separation; its modulus is at least $c_g|A-U|^2$. This proves a polynomial lower bound, including all vertical modes with $A\ne1$ and $c\ne0$.

The only remaining case is $z>0$. It forces

\[
b=24s,\qquad c\equiv5s\pmod g,\qquad
A=e^{\pi i s/Q},\qquad
z=e^{-\kappa_gs(1-1/(2Q))},\quad
\kappa_g=\frac{\pi^2}{6gL}.
\tag{23}
\]

There are no large-$s$ near-cancellations. Indeed, suppose the numerator in (22) has modulus less than $|A-U|^2/2$. Then

\[
\frac{|A-U|}{|1-AU|}\le\sqrt{2z}.
\]

Once $s$ is larger than a constant depending on $g$, the right side is less than $1/2$. The triangle inequalities imply $|1-U|\le3|1-A|\le C s/Q$, and hence $|1-AU|\le C s/Q$. The hard root separation gives $|A-U|\ge c/Q$, so the left side is at least $c/s$. Since $z$ decays exponentially in $s$, these inequalities contradict each other for all $s>S_g$, for a fixed finite $S_g$. Therefore those endpoints already have a $Q^{-4}$ lower bound.

For the finitely many $1\le s\le S_g$, use a smaller fixed near-cancellation threshold depending on $g$ if necessary. More explicitly, $z\le z_{\max,g}<1$ uniformly, so choose $0<\eta_g<1-z_{\max,g}$. Outside the set where the numerator has modulus less than $\eta_g|A-U|^2$, there is already a polynomial lower bound. Inside that set,

\[
\frac{|A-U|}{|1-AU|}
\le\sqrt{\frac{z_{\max,g}}{1-\eta_g}}<1.
\]

The same triangle inequality therefore forces $U$ to lie within $C_g/Q$ of one. Write

\[
U=e^{2\pi i t/(144Q)},\qquad |t|\le T_g,
\quad\epsilon=1/Q,
\]

with a bounded signed integer $t$. The cases $t=72s$ are the already treated soft equation $A=U$. If $t=-72s$, then $1-AU=0$ and there is no cancellation. In every other case the ratio in question is

\[
F_{s,t}(\epsilon)
=\frac{\sin^2\bigl(\frac\pi2(s-t/72)\epsilon\bigr)}
{\sin^2\bigl(\frac\pi2(s+t/72)\epsilon\bigr)},
\tag{24}
\]

an even real-analytic function near zero, with positive constant term. Meanwhile

\[
z=e^{-\kappa_gs}\exp(\kappa_gs\epsilon/2)
\]

has a nonzero linear coefficient. Therefore $F_{s,t}(\epsilon)-z$ either has a nonzero constant term or has a nonzero linear term. For the finite set of pairs $(s,t)$, this proves, for all sufficiently large $Q$,

\[
|F_{s,t}(1/Q)-z|\ge c_g/Q.
\tag{25}
\]

This finite-type argument does not assume that the constant terms are unequal. It needs no transcendence statement about $e^{-\pi^2/(6gL)}$. Its constants and threshold are allowed to depend on fixed $g$.

Combining (22), (25), and root separation gives, for example,

\[
\boxed{|\Lambda_{b,c}|\ge c_g M Q^{-5}}
\tag{26}
\]

for every hard endpoint once $N$ is sufficiently large. The opposite-end error in (22) is exponentially small in $M$, and hence is smaller than the displayed polynomial bound. This completes every hard character as well as the soft set.

### Fixed-wall determinant bound

Multiplying (19), (20), and (26), including the vertical characters, gives

\[
\boxed{
\log\left|\prod_{\chi\ne1}\Lambda_\chi^{\rm transformed}\right|
\ge (N-1)\log M
-C_g\left(\frac{N^2}{Q}+N\log Q+N\right).}
\tag{27}
\]

The weight-one modular factor converting back to the physical eigenvalues has logarithmic modulus $O_g(N)$ in the complete product. Since $Q\asymp\log^2N$, equation (27) proves the required subquadratic inverse-determinant bound for this fixed-$g$ exact-wall family. Together with the lead's off-wall fixed-cusp calculation, it removes the exceptional wall from that fixed-cusp result.

The limit here is through all admissible ranks for the fixed transformed $g$, with every shear $r'$ retained. The finite-type endpoint step is not uniform in $g\to\infty$. Consequently this completion does not extend the theorem to arbitrary growing-cusp or compact-quotient sequences, and it does not establish a full standard-sector or original-index pressure.
