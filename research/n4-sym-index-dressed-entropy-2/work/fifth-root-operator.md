# Resonant source jet at the fifth root

Date: 2026-10-28. Status: analytic signed-error estimate, awaiting independent review. The benchmark entropy and the universal proposition remain unresolved.

On a scalar arc of width $N^{-2}$ around the formal fifth root, the complete regular source whose Adams indices are divisible by five has bounded gauge action. Retaining its insertion jet through $O(N^2/\log N)$ gives any prescribed negative quadratic error rate for the actual signed integral. On a smaller four-phase tube about the formal flavor relation, that action is $O(N^{-2})$, and the required jet length is asymptotically halved. Both statements keep every other source mode, the full $SU(N)$ factor, arbitrary selections of complete Newton-rank layers, and the original four-charge extraction.

This is different from the [generic high-mode jet](signed-remainder.md): the present reduction includes the low Adams indices $5,10,15,\ldots$, using their scalar-root cancellation. It does not delete their whole exponential or make their retained charge convolution local.

## Physical source

Write

\[
n=N^2,\qquad \zeta=e^{-2\pi i/5},\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

The authoritative definition is the [original index](../input/81-n4-sym-index-dressed-entropy.md). Let

\[
\chi_{j,m}(U)=|\operatorname{Tr}U^m|^2-1,
\qquad
S_j(U)=\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2,
\]
\[
H_j(U)=\sum_{5\nmid m}\frac{g_m}{m}\chi_{j,m}(U),
\qquad
R_j(U)=\sum_{5\mid m}\frac{g_m}{m}\chi_{j,m}(U).
\tag{2}
\]

For the physical rank,

\[
I_N=(1-x)\int_{U(N)}e^{S_N+H_N+R_N}\,dU.
\tag{3}
\]

The factor $1-x$ and the subtraction in every $\chi_{j,m}$ give exactly the original $SU(N)$ normalization. The equivalence with the $U(N)$ integral uses central-phase invariance of the adjoint integrand.

Attach one marker $w$ to each occurrence of $R_j$: replace $e^{R_j}$ by $e^{wR_j}$. The marker is not Adams-substituted. Let $\mathsf T_{<K}$ denote its Taylor polynomial of insertion orders $0,\ldots,K-1$, evaluated at $w=1$.

Fix $0<t<1$, $\tau>0$, and $\delta>0$. The scalar-root tube is

\[
x=r_N\zeta e^{i\theta},\qquad r_N=e^{-\tau/n},
\qquad |\theta|\le\delta/n,
\qquad |u|=|v|=|p|=t.
\tag{4}
\]

All three transverse phases are independent and unrestricted. The dependent modulus is $|q|=r_Nt<t$. Put

\[
L=\tau+\delta,
\qquad
B_5(t)=12\sum_{5\nmid m}\frac{t^m}{m(1-t^m)^2},
\]
\[
C_5(t)=6\sum_{5\mid m}\frac{t^m}{(1-t^m)^2}
\le\frac{6t^5}{(1-t^5)^3},
\qquad \eta=L C_5(t).
\tag{5}
\]

These constants are finite and independent of rank.

## Complete resonant action

For every physical point with the radii in (4),

\[
|h_m|\le\frac{6t^m}{(1-t^m)^2},
\qquad
|g_m|\le\frac{12t^m}{(1-t^m)^2}.
\tag{6}
\]

If $5\mid m$, then $\zeta^m=1$, and

\[
|1-x^m|
=|1-e^{m(-\tau/n+i\theta)}|
\le mL/n.
\tag{7}
\]

The bound follows by integrating the derivative of the exponential along the straight segment; its modulus is at most one because the real part of the exponent is nonpositive. For every algebraic gauge rank $0\le j\le N$, with the rank-zero convention $\chi_{0,m}=-1$, one has $|\chi_{j,m}|\le n$. Therefore

\[
\boxed{\quad |H_j(U)|\le nB_5(t),\qquad |R_j(U)|\le\eta.\quad}
\tag{8}
\]

This bounds the complete resonant source before any truncation of its Adams modes. In particular, $R_j$ contains the index-five mode itself.

The exponential remainder satisfies

\[
\left|e^{R_j}-\sum_{r=0}^{K-1}\frac{R_j^r}{r!}\right|
\le e^\eta\frac{\eta^K}{K!}.
\tag{9}
\]

The scalar reference can be integrated exactly after taking its modulus:

\[
\int_{U(j)}|e^{S_j}|\,dU
\le\int_{U(j)}
e^{\sum_{m\ge1}r_N^m|\operatorname{Tr}U^m|^2/m}\,dU
=\frac1{(r_N;r_N)_j}.
\tag{10}
\]

Consequently the difference between the full physical index and its complete resonant-source jet is bounded by

\[
\left|I_N-\mathsf T_{<K}I_N\right|
\le\frac{2e^{nB_5(t)+\eta}}{(r_N;r_N)_N}
\frac{\eta^K}{K!}.
\tag{11}
\]

The right side is a valid signed-integral error bound. It does not compare the inserted signed integral to the uninserted signed integral.

## Complete rank selection

The same estimate survives arbitrary selections of complete Newton-rank layers. Define the marked scalar-normalized algebraic trace

\[
P_j(w)=(x;x)_j\int_{U(j)}e^{S_j+H_j+wR_j}\,dU,
\qquad 0\le j\le N.
\tag{12}
\]

At rank zero the integral means $e^{H_0+wR_0}$; at rank one $P_1(w)=1$. For $j\ge2$, (12) equals $D_j I_j(w)$, with $D_j=\prod_{a=2}^j(1-x^a)$.

The exact finite Newton inversion is

\[
B_\ell(w)=\sum_{j=0}^{\ell}
\frac{(-1)^{\ell-j}x^{(\ell-j)(\ell-j-1)/2}P_j(w)}
{(x;x)_j(x;x)_{\ell-j}}.
\tag{13}
\]

For an arbitrary rank-dependent set $\Lambda_N\subset\{0,\ldots,N\}$, put

\[
F_{N,\Lambda}(w)
=(1-x)\sum_{\ell\in\Lambda_N}
\frac{B_\ell(w)}{(x;x)_{N-\ell}}.
\tag{14}
\]

The full set gives $I_N(w)$. These are the exact algebraic identities used by the pinned [joint rank and insertion reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md), with its recorded evidence status. They remain valid for the present mode-dependent marker because they hold for the complete independent-mode source before specialization.

Every denominator obeys $|1-x^a|\ge1-r_N^a\ge1-r_N$. Also $|(x;x)_j|\le2^j$. Apply (8)–(10) to each $P_j$, then the finite linear maps (13)–(14). This gives the uniform estimate

\[
\boxed{
|F_{N,\Lambda}(1)-\mathsf T_{<K}F_{N,\Lambda}|
\le A_N e^{nB_5(t)+\eta}\frac{\eta^K}{K!},
\qquad
A_N=2^{N+1}(N+1)^2(1-r_N)^{-3N}.}
\tag{15}
\]

Its extra logarithmic cost is $\log A_N=O_\tau(N\log(N+1))=o(n)$. The selection may contain only macroscopic ranks; no cancellation between the selected layers is assumed. The bound is taken after every selected layer is kept in full.

For any $c>0$, choose

\[
K_N=\left\lceil\frac{cn}{\log n}\right\rceil.
\tag{16}
\]

Stirling's estimate gives $n^{-1}\log(\eta^{K_N}/K_N!)\to-c$. Uniformly in every allowed selection and all phases in (4),

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\sup_{\text{tube}}
|F_{N,\Lambda}(1)-\mathsf T_{<K_N}F_{N,\Lambda}|
\le B_5(t)-c.}
\tag{17}
\]

The same argument with $K_N=\lceil\varepsilon n\rceil$, for any fixed $\varepsilon>0$, gives

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\sup_{\text{tube}}
\left|\sum_{r\ge\lceil\varepsilon n\rceil}
[w^r]F_{N,\Lambda}(w)\right|=-\infty.}
\tag{18}
\]

Indeed the factorial contributes $-\varepsilon n\log n+O_{\varepsilon,\eta}(n)$, overwhelming the $nB_5(t)+o(n)$ background. Thus extensive insertion order of the resonant regular source is superexponentially suppressed on this tube, while an extensive nonresonant source remains present.

## Enhanced physical tube

The formal benchmark has

\[
x=\zeta,\qquad u=v=\zeta^2p,\qquad
p=e^{-\pi/\sqrt{15}+i\pi/5},\qquad q=p.
\tag{19}
\]

The following enhancement uses its relative flavor relation but keeps an actual four-dimensional phase region. In addition to (4), require

\[
u=\zeta^2p e^{i\phi},\qquad
v=\zeta^2p e^{i\psi},\qquad
|\phi|,|\psi|\le\gamma/\sqrt n,
\tag{20}
\]

where $\gamma>0$ is fixed and the phase of $p$ remains unrestricted. The phase coordinates $(\theta,\phi,\psi,\arg p)$ are independent and have unit Jacobian relative to the original four phases.

For any mode, write $X=x^m,U=u^m,V=v^m,P=p^m,Q=q^m=XUV/P$. Direct algebra gives the identity

\[
\boxed{
g_m=
\frac{(X-1)(U-P)(V-P)}{P(1-P)(1-Q)}
+\frac{(X-1)^2UV}{P(1-Q)}.}
\tag{21}
\]

For $5\mid m$, the relative root factors in (20) disappear: $U=P e^{im\phi}$, $V=P e^{im\psi}$. Equations (7), (20), and (21) imply

\[
|g_m|
\le\frac{t^m}{n^2}
\left(\frac{m^3L\gamma^2}{(1-t^m)^2}
+\frac{m^2L^2}{1-t^m}\right).
\tag{22}
\]

Define

\[
\eta_2=L\gamma^2
\sum_{5\mid m}\frac{m^2t^m}{(1-t^m)^2}
+L^2\sum_{5\mid m}\frac{mt^m}{1-t^m}.
\tag{23}
\]

For example, with $a=t^5$, the two sums are at most $25a(1+a)/(1-a)^5$ and $5a/(1-a)^3$, respectively. The complete resonant gauge action now satisfies

\[
\boxed{\quad |R_j(U)|\le\eta_2/n,\qquad 0\le j\le N.\quad}
\tag{24}
\]

At the exact relative-flavor center $\phi=\psi=0$, put $x=\zeta e^\epsilon$, with $\epsilon=-\tau/n+i\theta$. The complete formula is

\[
h_m=-\frac{p^m(e^{m\epsilon}-1)}{1-p^m e^{m\epsilon}},
\qquad
g_m=\frac{p^m(e^{m\epsilon}-1)^2}{1-p^m e^{m\epsilon}},
\qquad 5\mid m.
\tag{25}
\]

Thus the enhanced estimate is quadratic in the scalar displacement at the center. The first term of (21) records the exact relative-flavor correction; it has not been set to zero during four-charge extraction.

Replace $\eta$ by $\eta_2/n$ in (15). With

\[
\widetilde K_N=
\left\lceil\frac{cn}{2\log n}\right\rceil,
\tag{26}
\]

one has

\[
\frac1n\log
\frac{(\eta_2/n)^{\widetilde K_N}}{\widetilde K_N!}
\longrightarrow-c.
\]

Therefore (17) holds on the enhanced tube with the shorter jet (26), uniformly in every complete rank selection. Its extensive resonant-source tail is again superexponentially small. This is an estimate on a four-phase tube, not just an evaluation on the one-dimensional specialization (19).

## Original coefficient error

Let $\mathcal U_N$ be either tube above. For an array defined by the original Cauchy integral over this region, let $e_N(a)$ denote the coefficient error made by replacing $F_{N,\Lambda}(1)$ by its corresponding jet. The restricted arrays can be complex; no independent physical-index interpretation is assigned to them.

Put $\beta=-\log t$ and $H(a)=a_2+a_3+a_4$. The exact inverse monomial weight on the torus is

\[
r_N^{-a_1}t^{-H(a)}
=\exp\{\tau a_1/n+\beta H(a)\}.
\tag{27}
\]

The normalized volume of $\mathcal U_N$ is at most one, so (17) gives

\[
|e_N(a)|\le
\exp\{[B_5(t)-c+o(1)]n\}
\exp\{\tau a_1/n+\beta H(a)\}.
\tag{28}
\]

For every fixed intensive target $\alpha$, polynomial window cardinality and the prescribed order of limits imply

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1n\log
\sum_{a\in W_{N,\epsilon}(\alpha)}|e_N(a)|
\le B_5(t)-c+\beta H(\alpha).}
\tag{29}
\]

In particular, at $\alpha_*=(5,3,3,0)$, the extra coefficient cost is exactly $6\beta$. Choosing $c>B_5(t)+6\beta+A$ gives an error of upper rate at most $-A$, for any prescribed $A>0$. The constants and estimates are valid through all integer ranks, without a congruence restriction on $N$.

For the complete four-charge localized norm used in [four-charge-localization.md](four-charge-localization.md), complete the square in (28). With $\lambda_N=(\tau/n,\beta,\beta,\beta)$, the Gaussian lattice sum has only polynomial growth, and

\[
\boxed{
\limsup_{N\to\infty}\frac1n\log
\|e_N\|_{\kappa,\alpha}
\le B_5(t)-c+\beta H(\alpha)
+\frac{3\beta^2}{4\kappa}.}
\tag{30}
\]

This includes the entire charge tail. It is uniform for $\alpha$ in a fixed compact set and $\kappa\ge\kappa_0>0$. Thus the choice

\[
c>B_5(t)+\sup_{\alpha\in K}\beta H(\alpha)
+\frac{3\beta^2}{4\kappa_0}+A
\tag{31}
\]

makes the localized error exponentially small at rate at most $-A$.

For the full index, leave the complementary phase integral exact and replace only its tube integral by the jet. Equations (29)–(31) then preserve the original local-window rates and the added-one localized pressure. The same errors apply if the input is an already selected complete Newton-rank array. No lower bound on the exact index is used in this transfer.

## Scope

The result removes only the high insertion-order remainder of the complete fifth-multiple regular source in the specified phase region. The scalar source and the whole nonresonant source remain exact. Even the shorter retained jet has a growing number of insertions, and its original source factors can shift charges by $O(N^2)$. Their convolutions cannot be discarded merely because the insertion count is subextensive.

The enhanced tube shrinks with rank. Its existence does not justify removing a fixed fifth-root phase neighborhood, identifying its complete principal part with a single cycle, or extending a pointwise source cancellation to a four-charge lower bound. In particular, the untruncated nonresonant source and its signed gauge/rank assembly remain capable of carrying the unresolved benchmark entropy.

The proof is analytic and uses no finite-rank experiment or numerical entropy optimization. Its new input is the complete resonant-source estimate (8), strengthened by the exact physical identity (21); the exponential remainder argument is the same elementary mechanism used for the different high-mode problem in the preceding note.
