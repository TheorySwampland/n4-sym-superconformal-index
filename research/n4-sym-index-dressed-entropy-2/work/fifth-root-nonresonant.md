# Complete source suppression at the fifth root

Date: 2026-10-28. Third analytic batch. Status: new coefficient and signed phase-sector upper bounds, awaiting independent review. The benchmark entropy and the universal proposition remain unresolved.

The complete source can now be controlled on substantial macroscopic shape classes. At the fixed dressed benchmark $\alpha_*=(5,3,3,0)$, removing every Hall–Littlewood shape with $|\lambda|\le73N^2/100$ costs coefficient upper rate less than $6.06$. A separate entire-charge estimate removes shapes whose Young permutation-module dimension is at most $e^{3N^2}$ at rate at most $6$. In a fixed four-phase box about the fifth-root phase pattern, the larger class $|\lambda|\le7N^2/5$ has rate $6.04504\ldots$. All three bounds concern the full source, including its nonresonant modes, after the SU factor has been retained.

These estimates combine into an explicit remainder with both shape and phase restrictions, with controlled overlap. Its equality to the gravitational rate is equivalent to the original benchmark equality. The remaining signed trace has not been evaluated at that rate.

## Source and normalization

The [entry](../ENTRY.md) was reread in full for this batch. The authoritative target is the [original four-charge signed coefficient problem](../input/81-n4-sym-index-dressed-entropy.md). The earlier fifth-root [mixed filtration](fifth-root-trace.md) and [resonant-source jet](fifth-root-operator.md) remain inputs; their bounded root jets and exact rank descent are not re-proved here.

Put $n=N^2$, use $(x,u,v,p)$ as the original independent variables, and impose $q=xuv/p$. Write

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

For a Hall–Littlewood partition $\lambda$, set $D=|\lambda|$, $\ell=\ell(\lambda)$, and

\[
b_\lambda(x)=\prod_{j\ge1}(x;x)_{m_j(\lambda)},
\qquad
a_\lambda=[P_\lambda]\mathcal T_hP_\lambda,
\qquad \mathcal T_hp_m=h_mp_m.
\]

The complete shape summand and the exact index are

\[
\mathcal J_{N,\lambda}
=\frac{1-x}{(x;x)_{N-\ell}}e^{-G}a_\lambda,
\qquad
I_N=\sum_{\ell(\lambda)\le N}\mathcal J_{N,\lambda}.
\tag{2}
\]

The sum is initially coefficientwise: at transverse grading $H=b+c+d$, only $D\le H$ occurs. The factors $1-x$ and $e^{-G}$ are the complete SU subtraction. No U index is substituted in the bounds below.

## Character and physical source control

The [complete shape proof](fifth-root-shape-bound.md) derives the following exact identity from the bilinear Hall–Littlewood norm:

\[
\boxed{
a_\lambda
=\frac1{b_\lambda(x)}
\sum_{\nu\vdash D}\frac{X_\nu^\lambda(x)^2}{z_\nu}g_\nu,
\qquad g_\nu=\prod_mg_m^{\nu_m}.}
\tag{3}
\]

Here

\[
Q'_\lambda
=\sum_\mu K_{\mu\lambda}(x)s_\mu
=\sum_\nu X_\nu^\lambda(x)\frac{p_\nu}{z_\nu},
\qquad
X_\nu^\lambda(x)=\sum_\mu K_{\mu\lambda}(x)\chi^\mu(\nu).
\]

The square in (3) is algebraic, without complex conjugation. Positivity of the Kostka–Foulkes coefficients is used only for an upper estimate. The charge formula supplying that positivity is [Nelsen–Ram, Theorem 4.12](https://arxiv.org/pdf/math/0401298#page=32); the trace conventions are the standard ones already imported in the previous note.

Define

\[
M_\lambda=\frac{D!}{\prod_i\lambda_i!},
\qquad
T_\lambda=\sum_\mu K_{\mu\lambda}(1)^2.
\]

The two useful complete character estimates are

\[
\|X_\nu^\lambda\|_1\le M_\lambda,
\tag{4}
\]
\[
\boxed{
\sum_{\nu\vdash D}\frac{\|X_\nu^\lambda(x)^2\|_1}{z_\nu}
\le(1+ND)T_\lambda,
\qquad
T_\lambda\le\binom{D+n-1}{n-1}.}
\tag{5}
\]

The norm in (4)–(5) sums absolute scalar polynomial coefficients. For (5), expand each Kostka polynomial in scalar powers, apply symmetric-group character orthogonality at each power, and then Cauchy–Schwarz over the at most $1+n(\lambda)\le1+ND$ powers. The integer $T_\lambda$ counts nonnegative integer matrices with row and column margins $\lambda$. Dropping the margins but keeping their total $D$ gives the final binomial bound. The full proof is in the linked note; it does not estimate individual characters by their dimensions before the cycle-type sum.

There is also an exact cancellation in the physical source coefficient norm. For

\[
\|A\|_{\rho,t}
=\sum_{a,b,c,d}|[x^au^bv^cp^d]A|\rho^a t^{b+c+d},
\]

the complete regular letter obeys

\[
\boxed{
\mathcal G(t):=\|g\|_{1,t}
=\frac{8t-2t^2}{(1-t)^2}
=\sum_{j\ge1}(6j+2)t^j,
\qquad
\|g_m\|_{\rho,t}\le\mathcal G(t^m)\le\mathcal G(t)^m.}
\tag{6}
\]

To see the cancellation, first write

\[
h=\frac{u+v-uv-q}{(1-p)(1-q)}-\frac p{1-p}.
\]

In the balanced sector $b=c=B\ge1$, the coefficient of $p^d$ in $h$ is $-x^B$ when $d=-B$, and $-x^{B-1}-x^B$ otherwise. Multiplication by $1-x$ leaves scalar coefficient norm two in either case. This removes a middle scalar coefficient before any norm is taken. The two unbalanced sectors and the $b=c=0$ sector give the remaining terms of (6). In particular $\mathcal G(4/5)=128$, improving the unassembled six-term bound $224$.

The scalar denominator in (2)–(3) contains exactly $N$ factors, counted with multiplicity: $b_\lambda$ contributes $\ell$, and $(x;x)_{N-\ell}$ contributes $N-\ell$. Therefore

\[
\left\|\frac{1-x}{b_\lambda(x)(x;x)_{N-\ell}}\right\|_\rho
\le2(1-\rho)^{-N}.
\tag{7}
\]

At $\rho=e^{-1/n}$ this costs $\exp[O(N\log N)]$. This upper estimate uses the expansion at zero of the exact rational shape term. It does not remove or isolate any of its scalar principal parts.

## Entire-charge bound for small permutation dimension

Let $\mathscr C_N$ be any collection of shapes with $\ell\le N$ satisfying $M_\lambda\le M_N$, where $M_N\ge1$. Write

\[
F_{N,\mathscr C}=\sum_{\lambda\in\mathscr C_N}\mathcal J_{N,\lambda}.
\]

This may be an infinite shape collection. The following bound proves its absolute coefficient convergence on every strict torus:

\[
\boxed{
\|F_{N,\mathscr C}\|_{\rho,e^{-\beta}}
\le2M_N^2(1-\rho)^{-N}
\exp\left(\frac{40\zeta(3)}{\beta^2}
+\frac{\pi^2}{3\beta}\right),
\qquad \beta>0.}
\tag{8}
\]

Here $\zeta(3)$ is the Riemann zeta value, unrelated to the fifth root used below.

For a proof, put $C(t)=\sum_m\mathcal G(t^m)/m$. Since $6j+2\le8j$,

\[
\mathcal G(e^{-s})\le\frac{8e^{-s}}{(1-e^{-s})^2}
\le\frac8{s^2},
\qquad C(e^{-\beta})\le\frac{8\zeta(3)}{\beta^2}.
\tag{9}
\]

Equations (3), (4), and (7) reduce the shape sum to

\[
2M_N^2(1-\rho)^{-N}e^{C(t)}
\sum_{D\ge0}p(D)B_D(t),
\]
\[
\sum_{D\ge0}B_D(t)z^D
=\exp\left(\sum_{m\ge1}\frac{\mathcal G(t^m)z^m}{m}\right).
\]

Use the elementary partition bound

\[
p(D)\le\exp\left(\frac{\beta D}{2}+\frac{\pi^2}{3\beta}\right)
\]

and $\mathcal G(e^{-\beta m})e^{\beta m/2}\le\mathcal G(e^{-\beta m/2})$. Applying (9) once at $\beta$ and once at $\beta/2$ gives (8). Thus every physical source order, the full singlet exponential, and the entire charge tail are included.

Take $\rho_N=e^{-1/n}$ and $\beta_N=n^{-1/4}$. The non-$M_N$ logarithm in (8) is $o(n)$. Pointwise coefficient bounds and Gaussian square completion therefore prove

\[
\boxed{
\limsup_N\frac1n\log\bigl(1+\|F_{N,\mathscr C}\|_{W_{N,\epsilon}(\alpha)}\bigr)
\le2\limsup_N\frac{\log M_N}{n},}
\tag{10}
\]

after shrinking the fixed window, and

\[
\boxed{
\limsup_N\frac1n\log\bigl(1+
\|F_{N,\mathscr C}\|_{N,\kappa,\alpha}\bigr)
\le2\limsup_N\frac{\log M_N}{n}.}
\tag{11}
\]

The latter is locally uniform in $\alpha$ and uniform for $\kappa\ge\kappa_0>0$. Indeed the logarithmic-radius vector is $(1/n,\beta_N,\beta_N,\beta_N)$; its linear and quadratic costs vanish after division by $n$.

In particular, the complete class $M_\lambda\le e^{3n}$ has both upper rates at most $6$. This statement is global in the original coefficient array, without a scalar-phase restriction.

The class is not confined to low symmetric degree or low Newton length. For example, take two leading rows with second row at most one fifth of the first, followed by a tail of $o(n/\log n)$ boxes, and total degree at most $(6+o(1))n$. The multinomial bound gives

\[
\log M_\lambda
\le6n\,H_2(1/6)+o(n)<3n,
\qquad
H_2(z)=-z\log z-(1-z)\log(1-z).
\tag{12}
\]

There may still be $\Theta(N)$ one-box rows in that tail, so $\ell$ and the repeated-five count can both be macroscopic. Such shapes can return through the mixed flavor jets of the previous note; (10) now bounds their complete charge contribution after that return. Near-row shapes with $D-\lambda_1=o(n/\log n)$ have zero upper rate on every quadratic prefix by the simpler bound $M_\lambda\le D^{D-\lambda_1}$.

## Global quadratic-degree exclusion

Using (5) rather than (4), the [complete degree theorem](fifth-root-shape-bound.md) gives, uniformly for any selected subset of $D\le\sigma n$,

\[
\limsup_N\frac1n\log\|F_{N,\le\sigma n}\|_{e^{-1/n},t}
\le \sigma\log\mathcal G(t)+b(\sigma),
\]
\[
b(s)=(1+s)\log(1+s)-s\log s.
\tag{13}
\]

For $t=4/5$ and $\sigma=73/100$, original four-charge extraction at $\alpha_*$ gives

\[
\boxed{
E_*=
6\log\frac54+\frac{73}{100}\log128
+\frac{173}{100}\log\frac{173}{100}
-\frac{73}{100}\log\frac{73}{100}
<6.06.}
\tag{14}
\]

The linked proof supplies exact rational logarithm enclosures. Its full Gaussian bound adds $3\log^2(5/4)/(4\kappa)$; for $\kappa\ge2$ this is less than $0.0187$. Thus the Gaussian upper rate is below $6.0787<6.08<\pi\sqrt{15}/2$.

Combining (10) with (14) is legitimate because the estimates hold for every subfamily, including their intersection. Define the surviving global shape set

\[
\boxed{
\mathscr H_N=
\left\{\lambda:\ell(\lambda)\le N,
\quad |\lambda|>\frac{73}{100}n,
\quad M_\lambda>e^{3n}\right\}.}
\tag{15}
\]

The complement of (15), as a complete coefficient array, has benchmark upper rate at most $E_0:=\max\{E_*,6\}<6.06$. Its full Gaussian norm remains strictly below gravity for $\kappa\ge2$. An exact decomposition is obtained by taking the low-degree class first and only the high-degree part of $M_\lambda\le e^{3n}$ second; no overlap is counted twice.

## Fixed fifth-root phase box

The separate [full-source phase-box theorem](fifth-root-resonant-completion.md) uses the same radius $t=4/5$, but retains physical phases in its estimate. Let

\[
\zeta=e^{-2\pi i/5},\qquad r_N=e^{-\tau/n},\qquad
\omega=10^{-4},
\]
\[
x=r_N\zeta e^{i\theta_x},\quad
p=\frac45e^{i(\pi/5+\theta_p)},\quad
u=\zeta^2p e^{i\phi},\quad
v=\zeta^2p e^{i\psi},
\]
\[
|\theta_x|,|\theta_p|,|\phi|,|\psi|\le\omega.
\tag{16}
\]

Call this fixed four-phase box $\mathcal B_N$. Its coordinate Jacobian relative to the original phases is one. The chosen radius is a Cauchy radius for the benchmark coefficient bound, rather than the different radius of the formal saddle.

At the boundary center, the exact first activity satisfies $|g_1|<17/2$. The explicit Lipschitz estimate in the linked note gives $|g_1|<9$ throughout (16) for all sufficiently large ranks. All other modes satisfy

\[
|g_m|\le\frac{12(4/5)^m}{(1-(4/5)^m)^2}
\le\frac{1600}{27}<81\le9^m,
\qquad m\ge2.
\]

Thus the complete source obeys $|g_m|\le9^m$ on this box. In the positive ordinary Hall norm, $\mathcal T_g$ has degree-$D$ operator norm at most $9^D$, while $\|Q'_\lambda(x)\|^2\le T_\lambda$. Applying this upper estimate to the bilinear identity (3) gives the pointwise full-source bound

\[
\boxed{
\limsup_N\frac1n\log\sup_{\mathcal B_N}
\left|\sum_{\lambda\in\Sigma_N}\mathcal J_{N,\lambda}\right|
\le d\log9+b(d),
\quad
\Sigma_N\subset\{\ell\le N,D\le dn\}.}
\tag{17}
\]

It holds for every such subfamily, including macroscopic repeated-row classes. It does not assert a positive metric simultaneously normalizing the nonreal Hall–Littlewood rank operator.

At $d=7/5$, the original Cauchy contribution restricted to this box has upper rate

\[
\boxed{
E_5=6\log\frac54+\frac75\log9
+\frac{12}{5}\log\frac{12}{5}
-\frac75\log\frac75
=6.0450395545\ldots<S_*,
\quad S_*:=\frac{\pi\sqrt{15}}2.}
\tag{18}
\]

This is a bound on an actual signed coefficient sector, derived on that same phase region. Its whole Gaussian norm adds the same $3\log^2(5/4)/(4\kappa)$. The rational logarithm bounds in the linked proof already give $E_5<6.0532$ and $3\log^2(5/4)/8<0.018816$, so the strict Gaussian gap holds for $\kappa\ge2$ as well.

## Combined remainder with controlled overlap

Let $F_{N,\mathscr H}$ mean the complete global shape remainder (15), defined analytically as $I_N$ minus the removed classes. Its low-degree removal is a finite shape sum. The other removed class converges absolutely by (8). Thus no convergence of an unbounded Hall–Littlewood sum at the large physical activities in (16) is assumed.

For a region $\mathcal U$ on the torus of (16), let $\mathcal C_{\mathcal U,a}$ denote the original four-dimensional Cauchy coefficient integral restricted to $\mathcal U$. Define

\[
\boxed{
\begin{aligned}
\mathfrak r_N(a)={}&
\mathcal C_{\mathbb T^4\setminus\mathcal B_N,a}
[F_{N,\mathscr H}]\\
&+\mathcal C_{\mathcal B_N,a}
\left[F_{N,\mathscr H}
-\sum_{\substack{\lambda\in\mathscr H_N\\D\le7n/5}}
\mathcal J_{N,\lambda}\right].
\end{aligned}}
\tag{19}
\]

This leaves shapes with $D>73n/100$ and $M_\lambda>e^{3n}$ everywhere, and further requires $D>7n/5$ inside the fifth-root box. Every surviving source coefficient and all SU factors stay in the signed assembly.

The exact difference from the original array is

\[
c_N(a)-\mathfrak r_N(a)
=[X^a](I_N-F_{N,\mathscr H})
+\mathcal C_{\mathcal B_N,a}
\left[\sum_{\substack{\lambda\in\mathscr H_N\\D\le7n/5}}
\mathcal J_{N,\lambda}\right].
\tag{20}
\]

The first term is controlled globally by (8), (13), and (14). The second is controlled pointwise by (17) for exactly the selected subfamily. This supplies the overlap estimate needed for (19); it is not inferred from a global coefficient bound for a shape class.

Let $s_\pm^{\mathfrak r}$ be the original added-one local rates of (19). The benchmark error in (20) has upper rate at most $E_{\rm rem}:=\max\{E_0,E_5\}<6.06$, so

\[
\boxed{
\max\{E_{\rm rem},s_\pm(\alpha_*)\}
=\max\{E_{\rm rem},s_\pm^{\mathfrak r}(\alpha_*)\}.}
\tag{21}
\]

In particular, both original rates equal $S_*$ if and only if both rates of this explicit remainder do. The whole Gaussian error is below $6.0787<S_*$ for every fixed $\kappa\ge2$. These are all-integer-rank statements in the specified order of limits, with no assumed positive lower bound.

Equation (19) is a new joint shape/phase reduction using its own proved overlap bound. The earlier real-phase, antipodal, and Schur-neighborhood reductions are alternatives unless their overlap with a projected shape trace is separately controlled. A small global coefficient array alone would not justify restricting that array to one of those phase regions.

## Relation to the resonant jet and remaining problem

The global character majorants also allow arbitrary selections of complete resonant-source insertion orders. Mark $g_m$ by $w$ when $5\mid m$. In (3) the cycle factor acquires $w^{\sum_{5\mid m}\nu_m}$, while the SU singlet remains its full exponential. Summing absolute marker coefficients preserves the majorant $e^{C(t)}$. Hence the global degree and permutation-dimension estimates continue to bound the retained resonant jet, including all of its original charge convolution.

On the smaller tubes of [fifth-root-operator.md](fifth-root-operator.md), the corresponding insertion remainder has any prescribed negative quadratic error rate. That remains a useful additional exact replacement. The fixed-box bound (17) is stronger in another direction: it controls a complete source block on a region of fixed phase volume, without omitting its resonant exponential.

The earlier mixed ideal $a_\lambda\in(\delta,\eta\xi)^{v_5(\lambda)}$ explained which polar blocks disappear at the formal center and how transverse jets can restore them. The present estimates control actual restored charge contributions for substantial macroscopic families. They do not bound the remaining high-degree, large-permutation-dimension trace in (19), nor provide a noncancellation lower bound for it. The universal entropy equality is neither proved nor refuted.

The proofs are analytic. The only numerical checks were exact rational enclosures of fixed logarithmic constants in the companion notes, not finite-rank sampling or an entropy optimization. No report edit or commit was made for this note.
