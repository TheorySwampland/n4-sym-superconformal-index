# Joint root-normal resummation

Date: 2026-10-28. Tenth analytic batch. Status: exact complete-source cancellation across a macroscopic normal-jet range, an evaluated order-\(N\) normal coefficient, and a common normal domain of radius \(c/N\). **The remaining signed regular factor has not been evaluated at the gravitational pressure. No new original-index equality density is established.** New derivations await independent review.

The [entry](../ENTRY.md) and [ninth continuation](../output/ninth-continuation.md) were reread in full. The ninth [root-current calculation](finite-density-signed-current.md) is an input, including its distinction between a normalized root value and the growing normal jets needed for coefficients. The global string continuation is used only at old-unit commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No unpinned old-unit or cache result, unchanged numerical calculation, shared-report edit, or commit is part of this package.

The new result goes beyond the exponentially thin collar. There is an auxiliary interpolation \(\lambda\), with the **original index at \(\lambda=1\)**, for which the complete scalar-normalized current satisfies

\[
\boxed{
[\lambda^j h^k]Q_N^\lambda=0
\quad\text{if}\quad j+k<\lfloor N/5\rfloor,
\qquad h=x^5-1.
}
\tag{1}
\]

The source, canonical rank, Hardy projection, all string compositions, and the SU subtraction are assembled before this statement is made. The interpolation reconstructs \(\lambda=1\) with subquadratic coefficient cost on one common normal domain. It does not bound the potentially quadratic source contribution on that domain.

The [canonical companion](../tmp/root-normal-canonical.md) proves the connected-pole factorization, (1), and the complete analytic remainder. The [packet-process companion](../tmp/root-normal-packet-process.md) gives an exact joint contact determinant and a separate contact/source filtration valid through the same macroscopic jet range. These are two descriptions of retained signed information; no unproved equality between their separately restricted contributions is used.

## Original variable and normalization

Keep the four independent variables \((x,u,v,p)\), with \(q=xuv/p\), and the full physical source

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

Fix \(\zeta=e^{2\pi i/5}\) and use the local coordinate

\[
x=\zeta(1+h)^{1/5},\qquad
\tau=N^2\log(x/\zeta)=\frac{N^2}{5}\log(1+h).
\tag{3}
\]

For \(b_N=N(N-1)/2\), the exact continued Cauchy functional \(J_N\) has normalization

\[
P_N=D_N I_N=(x;x)_N e^{-G}x^{-b_N}J_N,
\qquad D_N=\prod_{j=2}^N(1-x^j).
\tag{4}
\]

The algebraic conventions are \(P_0=e^{-G}\) and \(P_1=1\). Every marked current below uses precisely the same external normalization. An auxiliary marker is not a replacement for any of the four physical fugacities.

## Complete connected polar factor

Give every whole string of length \(5j\) a weight \(c_j\); leave the other lengths unchanged. This is done in the exact global string decomposition. Define its scalar symbol

\[
F_{\mathbf c}(z)=\frac1{1+z}+B_{\mathbf c}(z^5),\qquad
B_{\mathbf c}(Y)=\sum_{j\ge1}(-Y)^j(c_j-1),
\]
\[
\beta_n(\mathbf c)=[z^n]\log F_{\mathbf c}(z),\qquad
A_{\mathbf c}(a)=\sum_{j\ge1}\frac{\beta_{5j}(\mathbf c)}j a^{5j}.
\tag{5}
\]

The rank activity \(a\) is always interpreted through canonical degree \(N\). The full source has the exact factorization

\[
\boxed{
\sum_{n=0}^N a^nJ_n^{\mathbf c}(x)
=\exp\!\left(\frac{A_{\mathbf c}(a)}h\right)
\mathscr R_{N,\mathbf c}(a,h)
\pmod{a^{N+1}}.
}
\tag{6}
\]

Every canonical coefficient of \(\mathscr R\) is holomorphic at the root. The factor \(A/h\) contains every connected scalar pole and is source independent. The regular factor retains the full signed Gaussian average and both Fourier-boundary crossings.

Here is the mechanism. With the complete one-body multiplier

\[
V_\xi(z)=\exp\sum_{m\ge1}\sqrt{g_m/m}
(\xi_mz^m+\overline\xi_m z^{-m}),\qquad
T_\xi=M_{V_\xi}D_x,
\tag{7}
\]

the logarithm of the canonical determinant is a finite sum of words

\[
\operatorname{Tr}(T^{\ell_1}P_-\cdots T^{\ell_j}P_-),
\qquad \ell_1+\cdots+\ell_j=n\le N.
\]

Subtracting \(\operatorname{Tr}(T^nP_-)\) leaves terms crossing from negative to nonnegative Fourier modes and back. The analytic decay of their Fourier increments makes them trace class and root regular on a common domain \(n|\log(x/\zeta)|<c\). They are retained, not set to zero.

The uncompressed trace is

\[
\operatorname{Tr}(T^nP_-)
=\frac{[z^0]V_{n,\xi}(z)}{x^n-1},\qquad
V_{n,\xi}(z)=\prod_{j=0}^{n-1}V_\xi(x^jz).
\tag{8}
\]

If \(5\mid n\), the full orbital potential vanishes at the root: nonresonant modes cancel around the orbit, while resonant modes retain \(g_m=0\). Its constant Fourier coefficient obeys

\[
[z^0]V_{n,\xi}(z)-1=O(h).
\tag{9}
\]

The possible square roots in conditional Gaussian coordinates cause no fractional-power problem after Wick contraction; the complete physical expression is analytic in the activities. Thus the pole in (8) is exactly its source-free pole. For \(n=5j\), \((x^n-1)^{-1}=(jh)^{-1}+O(1)\). Summing the connected words gives (6).

The companion justifies the complete mode limit at fixed canonical rank using a Gaussian-integrable analytic-annulus bound. Neither an untruncated exterior grand determinant nor a change in the order of rank extraction and Gaussian averaging is assumed.

## A complete macroscopic normal telescope

Let \(B_*(Y)\) be the analytic germ satisfying

\[
\boxed{(1+B_*)^5+YB_*^5=1+Y,\qquad B_*(0)=0.}
\tag{10}
\]

Write \(B_*(Y)=\sum_{j\ge1}(-Y)^j(c_j^*-1)\). The first weights are \(c_1^*=4/5\) and \(c_2^*=23/25\). The exact five-phase product is

\[
\prod_{r=0}^4F_{\mathbf c}(\zeta^rz)
=\frac{(1+B_{\mathbf c}(Y))^5+YB_{\mathbf c}(Y)^5}{1+Y},
\qquad Y=z^5.
\tag{11}
\]

Consequently (10) cancels every resonant connected coefficient \(\beta_{5j}\). By (6), the entire marked unnormalized current is holomorphic at the fifth root, with its full physical source still present.

Interpolate to the original weights by

\[
c_j(\lambda)=c_j^*+\lambda(1-c_j^*).
\tag{12}
\]

The canonical normalized current \(Q_N^\lambda\) is a polynomial of degree at most \(M=\lfloor N/5\rfloor\) in \(\lambda\). Its polar generator vanishes at \(\lambda=0\); every polar factor therefore contains at least one \(\lambda\), and every pole consumes at least five units of canonical rank. Since the scalar normalization has root order \(M\), this proves the joint band (1).

The original current is recovered by the exact finite sum

\[
P_N=Q_N^1=\sum_{j=0}^M[\lambda^j]Q_N^\lambda.
\tag{13}
\]

There is a fixed marker domain. The germ in (10) obeys \(|B_*|\le1/16\) on \(|Y|\le1/8\), so \(|[Y^j]B_*|\le8^j/16\). On any fixed \(|\lambda|\le R\), the product of weights in a rank-\(N\) composition is at most \(e^{O_R(N)}\). For \(R>1\), Cauchy reconstruction of (13) adds only \(R/(R-1)\).

Thus marker reconstruction has subquadratic cost on a common normal domain. Its effect on the poles is explicit: a normal coefficient of order \(k<M\) in the original current requires marker degrees \(j\ge M-k\). The exact vanishing at low marker degree does not estimate this macroscopic response.

## An evaluated order-\(N\) coefficient

For the ninth whole-length marker \(c_j=w^j\), the entire connected polar generator is given by (5) and (11), with

\[
B_w(Y)=\frac{Y(1-w)}{(1+Y)(1+wY)}.
\tag{14}
\]

At \(w=4/5\), the first three resonant log coefficients are

\[
\beta_5=0,\qquad \beta_{10}=-7/25,\qquad
\beta_{15}=62/125.
\tag{15}
\]

The first remaining connected pole therefore consumes ten rank units. For every rank,

\[
\operatorname{ord}_{h=0}Q_N^{w=4/5}
\ge\lfloor N/5\rfloor-\lfloor N/10\rfloor.
\tag{16}
\]

For \(N=10L+s\), \(0\le s\le4\), its first surviving coefficient is exactly

\[
\boxed{
[h^L]Q_{10L+s}^{w=4/5}
=\left(-\frac72\right)^L\frac{(2L)!}{L!}P_s(\zeta).
}
\tag{17}
\]

Every physical source mode on the right has been summed into a rank-at-most-four function. The remaining congruence classes obey the same all-rank band (16); their leading coefficient involves two bounded-rank regular terms, as described in the companion. Equation (17) is an actual macroscopic normal-order evaluation, not an inference from the zeroth root value. It remains an auxiliary marked-current result.

## Exact completed contact process

The second companion starts from the legitimate balanced-center contour of the ninth batch. Put \(X=x^5>1\) on the exterior radial ray and \(Q=X^{-1}\). The completed whole-five-string measure has a positive marked L-ensemble on \((k,z)\), \(k\ge1\), with kernel

\[
L_y((k,z),(l,w))
=\sum_{n\ge1}(yQ^n)^{(k+l)/2}z^{-n}w^n.
\tag{18}
\]

Its grand determinant is \(Z_Q(y)=\prod_{n\ge1}(1-yQ^n)^{-1}\). Conditioning the total mark \(\sum k=K\) gives the actual completed measure, including every closed-string length. The excess mark \(K-\#\text{closed strings}\) has generating function

\[
\prod_{j=0}^{K-1}\bigl[Q^j+(1-Q^j)w\bigr].
\tag{19}
\]

In particular, if \(\delta=\log|x|=\tau/N^2\) with fixed \(\tau>0\) and \(K/N\to\kappa\), this excess converges to a Poisson variable of mean \(5\tau\kappa^2/2\). This describes the actual canonical process, not an independently substituted random ensemble.

For residual string lengths \(B_a\) and centers \(z_a\), define

\[
C_{ab}=\frac1{1-x^{(B_a+B_b)/2}z_a/z_b},\qquad
C^+_{ab}=\frac1{1-Xx^{(B_a+B_b)/2}z_a/z_b}.
\tag{20}
\]

Let \(r=\sum_a B_a\). The complete closed-string scalar-contact integral has the exact joint identity

\[
\boxed{
\det C\,\Phi_{\mathrm{contact}}
=X^{-Kr}
\frac{[y^K]\{Z_Q(y)\det(C-yC^+)\}}
{[y^K]Z_Q(y)}.
}
\tag{21}
\]

This is an identity for the integrated joint determinant. It introduces no inverse of \(C\), so it retains residual collisions where such an inverse would be singular. Its coefficient ratios are explicit:

\[
\frac{[y^{K-a}]Z_Q(y)}{[y^K]Z_Q(y)}
=Q^{-a}(Q^{K-a+1};Q)_a.
\tag{22}
\]

They vanish to order \(a\) at the scalar root. Thus a finite determinant retains the contact normal orders through order proportional to \(N\), without expanding each contact separately.

The regular source is also retained. The extra source involving the closed strings has the exact factor \(1-x^5\). After all centers are integrated, the joint signed contribution with \(a\) closed paths through residual vertices and \(b\) extra-source insertions is divisible by

\[
(1-x^5)^{a+b}.
\tag{23}
\]

The cycle proof counts the remaining resonant cycles: an inserted closed path consumes at least one coarse unit, reducing the available closed scalar pole count by one. Each source insertion supplies one additional factor. Therefore jets through order \(k\) retain exactly \(a+b\le k\), including \(k=O(N)\). The omitted terms vanish identically in those jets; they are not silently discarded by a positive estimate.

The process also improves the complete conditional bath estimate at fixed \(\tau\): its signed contribution changes the contact amplitude by \(O_\tau(N^{-1/2})\), uniformly in the residual configuration and all allowed transverse phases. That is a completed conditional estimate. It is not an exponentially small error after a residual signed integral whose total variation can have a larger quadratic rate. The exact filtration (23), rather than that conditional approximation, is used for macroscopic normal jets.

## Common normal domain and source remainder

After complete center integration, the source-regular factor in (6) is holomorphic on

\[
|h|\le c_0/N,
\tag{24}
\]

for a fixed sufficiently small \(c_0>0\) in the strict transverse chamber. The companion gives the full signed bound

\[
\sup_{\substack{|h|\le c_0/N\\|\lambda|\le R}}
|[a^n]\mathscr R_{N,\lambda}(a,h)|
\le\exp\{C_tN^2+O_{t,R}(N\log(N+1))\},
\qquad n\le N.
\tag{25}
\]

Here \(C_t\) is a complete source constant from a Gaussian-integrable analytic-annulus norm. It is not shown to be at or below the gravitational pressure. The finite canonical degree is used once in this bound; normal derivatives do not each incur another copy of the Gaussian cost.

For \(|h|\le\theta c_0/N\), \(0<\theta<1\), the entire Taylor remainder after order \(K\) is bounded by the right side of (25) times \(\theta^{K+1}/(1-\theta)\). Resolving individual jets through \(K=O(N)\) costs at most \((N/c_0)^K\), hence only \(O(N\log N)\) in the logarithm. This controls the full analytic remainder on a domain containing \(|\tau|\le cN\). It does not make the remainder negligible relative to gravity when its base in (25) is too large.

The common disk is obtained only after the necessary integrations and pole clearing. A conditional fixed-center contact function can have additional poles determined by the residual centers; its radial bound alone would not justify (24).

## Resummed principal-part cost

The entire selected-root principal part can be extracted at once, with an even smaller scalar cost. Choose a fixed \(a_0\le\min(c_0,1/100)\) and use the circle

\[
|h|=a_0/N.
\tag{26}
\]

It encloses only the fifth root under consideration. For a resonant scalar factor, \(n=5j\le N\),

\[
|1-x^n|=|1-(1+h)^j|\ge j|h|/2.
\tag{27}
\]

For \(5\nmid n\), the fixed fifth-root separation and \(n|h|\le a_0\) give \(|1-x^n|\ge1\), after decreasing the fixed constant if needed. Writing \(M=\lfloor N/5\rfloor\),

\[
|D_N(x)|\ge\left(\frac{a_0}{2N}\right)^MM!
\ge e^{-C_{a_0}N}.
\tag{28}
\]

All rank congruence classes are included. The factorial in (28) is essential: expanding jets separately and dropping it would manufacture a larger normal cost.

At scalar charge \(L=O(N^2)\), the inverse monomial \(x^{-L}\) costs \(e^{O(N)}\) on (26). The compact binomial filter supported in a quadratic window also has modulus at most \(e^{O(N)}\) there. Hence the complete selected-root residue or filtered principal part obeys

\[
|\text{selected-root functional}|
\le e^{O(N)}
\sup_{|h|=a_0/N}|P_N(x(h),u,v,p)|.
\tag{29}
\]

Every Laurent coefficient of this root is included in the contour on the left. In particular, (29) does not require a termwise \(e^{O(k^2)}\) normal-jet estimate. Equivalently, if \(D_N=h^M d_N(h)\), its oriented residue is the single coefficient

\[
\operatorname{Res}_{x=\zeta}\bigl[x^{-L-1}I_N(x)\,dx\bigr]
=\frac{\zeta^{-L}}5
[h^{M-1}](1+h)^{-L/5-1}\frac{P_N(h)}{d_N(h)}.
\tag{30}
\]

The orientation needed when inserting this residue into the full scalar coefficient formula is unchanged. Other roots and the polynomial part remain in that formula.

The scalar polar factor in (6), its canonical convolution, and the marker reconstruction also cost only \(e^{O_R(N)}\) on (26). Indeed \(A_\lambda(a)\) is analytic on a fixed sufficiently small activity circle, so \(\exp(A_\lambda/h)\) has modulus \(e^{O_R(N)}\); canonical extraction on that fixed activity circle adds another \(e^{O_R(N)}\). Thus the normal and marker manipulations preserve any subsequently proved quadratic bound for the common regular factor. They do not establish that bound.

## Remaining pressure

At the benchmark transverse radius \(t=e^{-\pi/\sqrt{15}}\), the desired canonical allowance is \(P_*=3\pi/(2\sqrt{15})\). The explicit factorization and common-domain estimates reduce the selected-root upper problem to an actual signed pressure bound for the complete coefficients of \(\mathscr R_{N,\lambda}\), with macroscopic marker response retained. The available bound (25) does not reach that allowance. The residual short-length source, the Hardy return, and the source insertions allowed by (23) remain in this factor.

The new results are exact macroscopic normal cancellation, a complete contact determinant, and subquadratic reconstruction/extraction costs on a polynomially wide normal domain. They are not a full-index upper or lower theorem. No benchmark coefficient lower bound, improved complete benchmark upper cap, new equality region, or interior counterexample is claimed.
