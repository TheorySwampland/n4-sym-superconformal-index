# Complete neutral-band amplitude on an unstable phase patch

Date: 2026-10-28. Thirteenth analytic batch, baseline \(\texttt{5ef911a}\). Status: the actual macroscopic all-mode neutral coefficient, its entire low prefix, and the entire retained band now have evaluated signed amplitudes on a genuine unstable physical phase region. The whole prefix and band have equal positive pressure and cancel to the completed original amplitude. Their actual four-charge phase contribution is below gravity, with an explicit remaining phase current. The patch is on the proved near-unit torus; its exact connection to the previously optimized torus uses the whole holomorphic band, not an unproved intersection of phase masks. No universal entropy conclusion is claimed. New derivations await independent review.

The unit entry and twelfth continuation were reread in full. The positive neutral endpoint, earlier cutoff, stable-phase removal, and original amplitude patch are inputs. The new derivations are [the complete macroscopic Cauchy extraction](../tmp/unstable-neutral-cauchy.md) and [the full higher-occupation resummation](../tmp/unstable-neutral-moment.md), using the coordinated [complex-background amplitude](complex-background-amplitude.md). The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Exact current and result

Keep every physical source mode and the original SU subtraction:

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),\qquad
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m,
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)},\qquad X=(x,u,v,p).
\tag{1}
\]

The same fixed analytic filter and neutral coefficients are

\[
a_m=\Lambda\mathfrak q^m,\qquad
\mathfrak q=e^{-1/(20M)},\qquad
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\]
\[
H_{N,k}(X)
=\int_{SU(N)}e^{S_N(X,U)}e^{-Q_N(U)}
\frac{Q_N(U)^k}{k!}\,dU.
\tag{2}
\]

The insertion degree is auxiliary; the four original charges are unchanged. For either

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\qquad A_B=1+2B,
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad S_{544/3375}=\frac{8\pi\sqrt2}{75},
\]

the previous enlarged cutoff is

\[
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560A_B^2},
\qquad K_N^\star=\lfloor\kappa_B^\star N^2\rfloor.
\tag{3}
\]

Write

\[
L_N^\star=\sum_{k=0}^{K_N^\star}H_{N,k},
\qquad
\mathcal B_N^\star
=\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}H_{N,k}.
\tag{4}
\]

The latter is the entire actual retained neutral band, with its existing complete high-tail error.

Use a compact physical patch \(\mathcal K\) on the unstable side of the [completed original-amplitude region](weak-strength-pressure.md), with

\[
e_0\le\operatorname{Re}(f_1-1)\le e_1,\qquad e_0>0,
\]
\[
\operatorname{Re}f_m\le1-\eta_0\quad(m\ge2),\qquad
|f_m|\le C_f r_f^m,\quad r_f<\mathfrak q<1.
\tag{5}
\]

The physical patch and its margins are fixed first. The common fixed \(\Lambda\) is then sufficiently large for both the previous construction and the new estimates. It never depends on rank.

Put

\[
a=a_1,\qquad F_1=f_1-1,\qquad
D_1=a-F_1,\qquad \lambda_1=\frac a{D_1},
\]
\[
E_m=1-f_m+\frac{a_m}{a}F_1\quad(m\ge2).
\tag{6}
\]

On this patch, \(|\lambda_1|>1\) for large fixed \(\Lambda\), and
\(\operatorname{Re}E_m\ge\eta_0+(a_m/a)e_0>0\).
All products below converge normally and are nonzero.

For \(k/(aN^2)\) in any fixed compact subinterval of \((0,1/4)\), the complete all-mode signed amplitude is

\[
\boxed{
H_{N,k}(X)
=\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}E_m(X)^{-1}\,
\lambda_1(X)^k
\{1+O(e^{-cN})\}.}
\tag{7}
\]

This includes every allocation of the neutral degree among all modes. It is not a first-mode-only insertion.

Define

\[
\mathcal C(X)
=\frac{e^{-\Gamma(X)}}{F_1(X)}
\prod_{m\ge2}E_m(X)^{-1}.
\tag{8}
\]

Because \(\kappa_B^\star/a<3/10240<1/4\), the entire actual prefix and retained band satisfy

\[
\boxed{
L_N^\star(X)
=\mathcal C(X)\lambda_1(X)^{K_N^\star+1}
\{1+O(e^{-cN})\},}
\]
\[
\boxed{
\mathcal B_N^\star(X)
=-\mathcal C(X)\lambda_1(X)^{K_N^\star+1}
\{1+O(e^{-cN})\}.}
\tag{9}
\]

Every degree through the upper endpoint \(\Theta N^2\) is present in the second formula. In particular,

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log|\mathcal B_N^\star(X)|
=\kappa_B^\star\log|\lambda_1(X)|>0.}
\tag{10}
\]

The whole low prefix has the same pressure. Their exact coherent sum instead has the evaluated nonzero zero-pressure amplitude

\[
\boxed{
L_N^\star(X)+\mathcal B_N^\star(X)
=G_0(X)\{1+O(e^{-c'N})\},
\qquad
G_0=e^{-\Gamma}\prod_{m\ge1}(1-f_m)^{-1}.}
\tag{11}
\]

Thus an entire unstable neutral band has been evaluated and its exponential cancellation completed. No new auxiliary high-rate packet replaces the band in (4).

## Complete high-order Cauchy extraction

Separate the actual first occupation only as an exact generating step:

\[
Q_1=a|p_1|^2,\qquad Q_{>1}=Q_N-Q_1,
\]
\[
P_{N,j}(\tau;X)
=\int_{SU(N)}e^{S_N}e^{-Q_N}
e^{\tau Q_{>1}}\frac{Q_1^j}{j!}\,dU.
\tag{12}
\]

The independent marker \(\tau\) marks all higher neutral occupations together. It is distinct from the original neutral marker, the centered filter strength, and any scalar determinant marker.

Let \(c=d=e_0/4\) and

\[
R_\tau=1-c/a.
\]

On the entire circle \(|\tau|=R_\tau\), the higher bath is

\[
\beta_m(\tau)=f_m-a_m(1-\tau),\qquad
\operatorname{Re}\beta_m\le1-\eta_0-a_m(1-R_\tau)<1
\quad(m\ge2).
\tag{13}
\]

The [Cauchy companion](../tmp/unstable-neutral-cauchy.md) proves

\[
\boxed{
P_{N,j}(\tau;X)
=G_\Lambda(\tau;X)\lambda_1(X)^j
\{1+O(e^{-cN})\},}
\]
\[
G_\Lambda(\tau;X)
=\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}
\{1-f_m(X)+a_m(1-\tau)\}^{-1},
\tag{14}
\]

uniformly on the whole marker circle and every macroscopic first degree
\(j/(aN^2)\in[w_-,w_+]\subset(0,1/4)\).

The new input is a complete conditional linear-source amplitude on a thin complex neighborhood of real positive first-mode densities. The first negative quadratic term is represented by its exact Fourier Gaussian, while every higher mode uses the completed optimal Gaussian cycle. The comparison requires only \(\operatorname{Re}\beta_m<1\), rather than the more restrictive \((|\beta_m|+\operatorname{Re}\beta_m)/2<1\).

The joint field completion uses two different small thresholds. If the first Fourier field is smaller than \(\delta_0N\) and the higher analytic norm is smaller than \(\delta N\), the complete Toeplitz formula gives the Gaussian amplitude. If the first field exceeds \(\delta_0N\) on the bounded joint region, its nonzero first imaginary harmonic gives a fixed signed Toeplitz debit; higher harmonics cannot cancel it. The theorem includes gapped or infeasible formal real equilibrium densities.

If the first field is small but the higher bath is large, the proof retains the raw first-field cost

\[
N^2 h^2+2Nh\,\operatorname{Re}\xi-\gamma|\xi|^2,
\qquad h=O(\Lambda^{-1}),\quad\gamma\asymp\Lambda^{-1},
\tag{15}
\]

instead of replacing it by the full completed-square cost. Its positive part is
\(O(\delta_0N^2/\Lambda)+O(N^2/\Lambda^2)\), which is absorbed by the complete higher Gaussian loss after \(\delta_0\) is chosen small. The joint exterior has a separate Gaussian bound. These regions exhaust every first and higher auxiliary field.

After this signed assembly, common rotation makes the first linear-source integral an entire function \(\mathcal J_N(t)\) of the product of its two independent slots. The exact extraction is

\[
P_{N,j}(\tau;X)
=\frac{a^j j!}{N^{2j}}[t^j]\mathcal J_N(t;\tau,X).
\tag{16}
\]

Its Cauchy saddle is \(t=jD_1/N^2\). On the central arc, the completed conditional amplitude is
\(G_\Lambda(\tau)e^{N^2t/D_1}(1+O(e^{-cN}))\).
The entire outer arc is bounded using the original trace variable \(p_1/N\): an exact Schur moment bound and a polynomial-size cell cover give

\[
|\mathcal J_N(t;\tau,X)|
\le C_\Lambda N^6
\exp\left[
\frac{N^2(\operatorname{Re}\sqrt t)^2}
{a+1-\operatorname{Re}f_1}+O(1)
\right].
\tag{17}
\]

This has a strict quadratic gap from the Cauchy saddle off the central arc. Equations (15)–(17) are the new high-order argument. No fixed-order error estimate is differentiated \(O(N^2)\) times, and no finite-rank stable-product pole is treated as an actual pole of \(H_N\).

## Resummation of every higher occupation

The binomial identity gives exactly

\[
\boxed{
H_{N,k}
=\sum_{j=0}^{k}[\tau^{k-j}]P_{N,j}(\tau).}
\tag{18}
\]

Every distribution among \(m\ge2\) is already included in each coefficient in (18).

The initial range \(j\le k/2\), including \(j=0\), has a separate bound. Put
\[
t_0(X)=1-\frac{\operatorname{Re}F_1(X)+d}{a}.
\]
The complete positive comparison has first quadratic coefficient \(1-d<1\) and all higher coefficients below \(1-\eta_0\). Its finite-rank Schur bound yields

\[
|P_{N,j}(\tau;X)|\le C\,t_0(X)^{-j}
\quad(j\ge0,\ |\tau|=R_\tau).
\tag{19}
\]

For sufficiently large fixed \(a\),

\[
2\log|\lambda_1|+\log R_\tau+\log t_0
\ge e_0/(4a)>0.
\tag{20}
\]

Cauchy's formula therefore makes the entire small-first-occupation block exponentially smaller than \(|\lambda_1|^k\) at speed \(N^2\).

For \(j>k/2\), insert (14) into (18). The complete error is a convergent geometric sum because
\[
|\lambda_1|R_\tau>1.
\]
Its relative size is \(O(e^{-cN})\). The main sum evaluates the full higher-mode prefactor at the interior point \(\tau=\lambda_1^{-1}\):

\[
G_\Lambda(\lambda_1^{-1};X)
=\frac{e^{-\Gamma(X)}}{D_1(X)}
\prod_{m\ge2}
\left(1-f_m+\frac{a_m}{a}F_1\right)^{-1}.
\tag{21}
\]

This proves (7). The complete omitted Taylor tail of the prefactor is exponentially small at speed \(N^2\); no macroscopic higher occupation is left unestimated.

The whole prefix follows by a second complete sum. Degrees \(k\ge K_N^\star/2\) use (7), while all lower degrees have the all-mode version of (19). The finite geometric sum and
\[
\frac{G_\Lambda(\lambda_1^{-1})}{\lambda_1-1}
=\frac{e^{-\Gamma}}{F_1}\prod_{m\ge2}E_m^{-1}
\]
give the first formula in (9).

Finally use the exact identity
\[
I_N=L_N^\star+\mathcal B_N^\star+T_N^{\rm high}.
\tag{22}
\]
The complete original amplitude is \(I_N=G_0(1+O(e^{-cN}))\) on the same physical patch. The inherited high-tail estimate remains exponentially negative there. The second formula in (9) and the coherent cancellation (11) follow from (22), not from subtracting two approximate leading terms and assuming their errors cancel.

## Actual unstable phase and original coefficient bound

The shared physical patch can be chosen on

\[
\boxed{
R_0=\left((199/200)^2,\frac14,\frac14,\frac{199}{800}\right).}
\tag{23}
\]

The [original-amplitude theorem](weak-strength-pressure.md) constructs an explicit first-mode critical point on this torus with nonzero imaginary part, a uniform strict higher-mode margin, and an open amplitude neighborhood. Choose a compact phase patch \(\Omega\) on its genuine \(\operatorname{Re}f_1>1\) side. The two new companions and the original theorem then apply on a common neighborhood of this very same physical patch.

The high tail is also controlled on this torus without an unproved overlap. Its full source norm is less than \(11\): the scalar part contributes
\(-\log(1-(199/200)^2)<5\), and the complete regular source is bounded by
\(16\sum_{m\ge1}4^{-m}/m<16/3\).
The larger near-unit envelope used for the existing \(\Theta\) exceeds this bound. The same pointwise Poisson tail inequality therefore controls every degree above \(\Theta N^2\) on (23).

The positive action
\[
p_B(X)=\kappa_B^\star\log|\lambda_1(X)|
\]
has the uniform strong-filter expansion

\[
p_B(X)
=\frac{3S_B^3}{2560A_B^2\mathfrak q}
\operatorname{Re}F_1(X)+O(\Lambda^{-1}).
\tag{24}
\]

Choose the unstable patch sufficiently near its critical boundary, and then take the common fixed \(\Lambda\) sufficiently large, so that

\[
\boxed{0<\inf_\Omega p_B\le\sup_\Omega p_B<1/1600.}
\tag{25}
\]

The lower bound remains strictly positive after \(\Omega\) is fixed. Thus (9)–(11) give a genuine exponential cancellation through every rank on the whole selected unstable phase component.

Let the actual band contribution on this patch be

\[
b_N^\Omega(a)
=R_0^{-a}\int_\Omega
e^{-ia\cdot\theta}
\mathcal B_N^\star(R_0e^{i\theta})
\frac{d^4\theta}{(2\pi)^4}.
\tag{26}
\]

Its original Cauchy cost is

\[
C_B=-2\log(199/200)+2B\log4<S_B-1/400.
\tag{27}
\]

The complete signed band amplitude, not its gauge total variation, now yields

\[
\boxed{
s_+(b^\Omega;\alpha_B)
\le C_B+\sup_\Omega p_B
<S_B-3/1600.}
\tag{28}
\]

This uses the exact all-rank window order and the absolute value of each already-signed Cauchy contribution. There is no coefficient lower bound inferred from (10).

The bound \(|b_N^\Omega(a)|\le C e^{N^2\sup p_B}R_0^{-a}\) holds for every original integer charge. Completing the entire four-charge Gaussian square adds only
\(|\log R_0|_2^2/(4\gamma)\). Since \(|\log R_0|_2^2<6\),

\[
\boxed{
\limsup_NN^{-2}\log\|b_N^\Omega\|_{\gamma,\alpha_B}
<S_B-1/800,\qquad\gamma\ge4096.}
\tag{29}
\]

All charge tails are included in this separate norm estimate.

## Exact connection to the previous unstable carrier

The torus (23) differs from the optimized torus
\[
R_B^\star=(r_B^\star,r_B^\star,r_B^\star,(r_B^\star)^{3/2}),
\qquad
r_B^\star=e^{-S_B/(3A_B)}
\]
of the [previous neutral theorem](neutral-band-pressure.md). No restricted phase mask is transported between them by assumption.

The full generating function \(\mathcal B_N^\star(X)\) is holomorphic in the strict physical chamber. Its gauge multiplier is independent of \(X\), bounded by one, and all physical modes converge uniformly on compact subsets. The logarithmic radial chamber is convex, so moving the **whole** Cauchy torus from \(R_B^\star\) to \(R_0\) crosses no physical singularity.

Write \(b_N^{\mathcal C,*}\) and \(b_N^{\mathcal U,*}\) for the old stable and unstable phase currents on \(R_B^\star\), and \(b_N^{\Omega^c,0}\) for the full complementary phase current on \(R_0\). The exact overlap identity is

\[
\boxed{
b_N^{\mathcal U,*}(a)
=b_N^\Omega(a)+b_N^{\Omega^c,0}(a)
-b_N^{\mathcal C,*}(a).}
\tag{30}
\]

The old stable current retains its ceiling \(S_B/3\). Equation (30) includes that entire overlap correction. It does not identify \(\Omega\) with an unspecified subset of the old optimized-torus mask.

Equivalently, the complete original coefficient has the exact decomposition

\[
\boxed{
c_N(a)
=c_N^{L^\star}(a)+c_N^{\rm high}(a)
+b_N^\Omega(a)+b_N^{\Omega^c,0}(a).}
\tag{31}
\]

The low prefix has its prior original-window ceiling \(S_B/2\), the high tail has an arbitrarily negative coefficient-error exponent, and (28) controls the whole new unstable patch. Consequently the original gravity test is equivalent to that for the explicit remaining current

\[
\boxed{
b_N^{\Omega^c,0}(a)
=R_0^{-a}\int_{\mathbb T^4\setminus\Omega}
e^{-ia\cdot\theta}
\int_{SU(N)}e^{S_N(R_0e^{i\theta},U)}
e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!}\,dU\,
\frac{d^4\theta}{(2\pi)^4}.}
\tag{32}
\]

For example, the two all-rank rates satisfy the clipped identity
\[
\max\{s_\pm(c;\alpha_B),S_B-1/800\}
=\max\{s_\pm(b^{\Omega^c,0};\alpha_B),S_B-1/800\}.
\tag{33}
\]
The earlier \(S_B/2\) comparison on the optimized representation remains valid independently. No arbitrary rate below either error ceiling is asserted unchanged.

## Exact scalar-packet interface

The scalar-pole route supplies another whole-coefficient identity. The multiplier
\[
\chi_N(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!}
\]
is common-rotation invariant, independent of the physical fugacities, and satisfies \(0\le\chi_N\le1\). Multiplying the complete finite determinant transport by \(\chi_N\) therefore commutes with its auxiliary scalar contour and gauge integral.

The complete outer current retains its transverse support \(a_2+a_3+a_4\ge N^2\). After the full physical coefficient extraction, it vanishes in the small-target windows. Thus the unmasked band coefficients equal the complete \(\chi_N\)-weighted scalar packet there. This is the exact interface supplied by [the scalar-pole theorem](scalar-pole-asymptotic.md).

An external phase mask does not preserve that support argument by itself. The separate scalar-packet phase patch, the optimized-torus mask, and \(\Omega\) are not silently intersected or subtracted as disjoint pieces. Their union would require its own complete overlap current.

The new completed result is the actual signed amplitude (7), the full neutral-band cancellation (9)–(11), and its original phase-current bound (28). Every source mode, SU term, neutral degree, and original charge variable remains. No gauge or scalar pole is crossed in the new Cauchy extraction. The signed rate of the remaining external phase current (32), and the universal entropy equality, remain unresolved.
