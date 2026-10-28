# Completed weak return on an original physical phase patch

Date: 2026-10-28. Twelfth analytic batch, starting from `0d46575`. Status: the full **unfiltered** index and complete compensating strength return are evaluated on an open strict physical region extending across \(\operatorname{Re}f_1=1\). A nearby explicit torus gives an original coefficient phase current below both small-target gravitational values. The moderate center disk, its whole exterior, and its higher-filter complement are also coherently evaluated on a common open region. The complete outside external-phase current remains unresolved. No universal entropy conclusion is claimed; new derivations await independent review.

The unit entry and eleventh continuation were reread. This branch combines [the completed mixed auxiliary cycle](mixed-strength-cycle.md), [the generalized Toeplitz debit](toeplitz-critical-debit.md), and [the complete outside-center current](outside-center-current.md). The previous strong-filter expansions were not refined or rerun. Only fixed rational arithmetic was used for the physical reference below; no parameter scan, independent review, report edit, or commit was performed.

## Complete original amplitude

Always impose \(q=xuv/p\), retain every physical mode, and write

\[
I_N(X)=\int_{SU(N)}
\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_m(U)p_{-m}(U)-1\}\right]dU,
\]
\[
G_0(X)=e^{-\sum_{m\ge1}f_m(X)/m}
\prod_{m\ge1}(1-f_m(X))^{-1}.
\tag{1}
\]

The useful criterion is the following. Suppose a strict physical point \(X_*\) has

\[
f_1(X_*)=1-i b,\qquad b\ne0,
\qquad
\kappa(f_m):=\frac{|f_m|+\operatorname{Re}f_m}{2}
\le1-\eta_*,\quad m\ge2,
\tag{2}
\]

with \(\eta_*>0\) and a geometric bound for the complete source. Then there is an open strict physical neighborhood \(\mathcal U_*\) on which

\[
\boxed{
I_N(X)=G_0(X)\{1+O(e^{-cN})\},
\qquad I_N(X)-G_0(X)=O(e^{-cN}).}
\tag{3}
\]

The prefactor is nonzero, and the estimate is locally uniform through every integer rank. This is the entire original gauge integral, not a filtered piece or a selected auxiliary annulus. The neighborhood includes physical points with \(\operatorname{Re}f_1>1\).

The ordinary quadratic Gaussian comparison fails on that side. The completion instead rotates the first Gaussian plane by the fixed reference phase

\[
g_*=\frac{1-i b}{\sqrt{1+b^2}}.
\]

At the reference its quadratic absolute margin vanishes, while the completed central precision satisfies

\[
\operatorname{Re}\{g_*(1-f_1(X_*))\}
=\frac{b^2}{\sqrt{1+b^2}}>0.
\tag{4}
\]

The complete bounded first-field annulus receives a strictly positive **signed** Toeplitz debit. Its proof compares the real Coulomb energy with the exact quadratic Szegő bound. Zero real deficit either is infeasible, or forces an admissible nonnegative analytic density; a nonconstant imaginary potential has strictly positive phase force on that density. Compactness supplies a uniform real-deficit/phase-force alternative, including gapped real-potential cases. One complete pole-free gauge graph proves the debit; no gauge subset is deleted.

The entire higher Gaussian bath is absolutely controlled by (2). Its large analytic-norm tail and the far first-field tail have separate Gaussian estimates. A small physical perturbation into \(\operatorname{Re}f_1>1\) is absorbed by the signed annulus loss. Central, annular, far-first, and high-bath regions exhaust the original auxiliary integral. Their complete assembly gives (3), with the exact SU factor in (1).

## A near-unit physical reference

To make the original coefficient cost useful, fix

\[
\rho=\frac{199}{200},\qquad r=\rho^2,
\qquad t=\frac14,
\qquad a(\lambda)=\frac{\lambda+i}{\lambda-i}.
\]

On one fixed physical torus set

\[
x=r a(\lambda)^2,\quad u=v=-it,
\quad p=q=-i\rho a(\lambda)t.
\tag{5}
\]

Thus \(|x|=r\), \(|u|=|v|=t\), \(|p|=|q|=\rho t\), and \(pq=xuv\) exactly. All radii are strictly below one.

There is a sign-changing algebraic root

\[
\lambda_*\in(23/50,12/25)
\quad\hbox{with}\quad \operatorname{Re}(f_1-1)=0.
\tag{6}
\]

For traceability, the exact endpoint evaluations are

\[
\operatorname{Re}(f_1-1)\big|_{23/50}
=\frac{71501061683184585}{1758783706353062041}>\frac1{100},
\]
\[
\operatorname{Re}(f_1-1)\big|_{12/25}
=-\frac{5441489817735}{80307353104969}<-\frac1{100}.
\tag{7}
\]

These follow directly from

\[
f_1-1=
-\frac{[(1-\rho^2)(\lambda^2-1)-2i\lambda(1+\rho^2)](1+it)^2}
{[\lambda-\rho t+i(\rho t\lambda-1)]^2}.
\tag{8}
\]

Throughout the interval in (6), the numerator of (8) has negative real and positive imaginary parts; the squared denominator has negative real and negative imaginary parts. Hence \(\operatorname{Im}(f_1-1)<0\). At the root, (2) holds with some \(b>0\). No original index integral is evaluated on a scalar pole boundary.

## Every higher mode is controlled

Let \(h(s)=(4s+2s^2)/(1-s)^2\). The complete regular source satisfies

\[
|g_m|\le(1+r^m)h(t^m),\qquad f_m=x^m+g_m.
\tag{9}
\]

The function \(\kappa\) is positively homogeneous and 1-Lipschitz. For \(m=2\), the scalar phase obeys
\(\pi<8\arctan\lambda<4\pi/3\), so

\[
\kappa(f_2)\le\frac14+2h(1/16)
=\frac{251}{300}<1.
\tag{10}
\]

For \(m=3\), \(3\pi/2<12\arctan\lambda<2\pi\), and
\(\cos(12\arctan\lambda)<2/3\) on the entire interval. The latter is an exact endpoint check: at \(\lambda=12/25\),

\[
a^3=\frac{408195359+200449800i}{454756609},
\qquad
\frac{408195359}{200449800}<\frac{21}{10}<\sqrt5.
\]

Monotonicity of cosine on that angle interval then gives

\[
\kappa(f_3)\le\frac56+2h(1/64)
=\frac{2549}{2646}<1.
\tag{11}
\]

For every \(m\ge4\), use
\(r^4=(199/200)^8<25/26\) and \(h(1/256)<2/125\). Equation (9) gives the uniform all-mode bound

\[
\boxed{
|f_m|\le r^4+(1+r^4)h(t^4)
<\frac{3227}{3250}<1,
\qquad m\ge4.}
\tag{12}
\]

Thus (2) holds with a fixed positive bath margin, for example any margin smaller than \(23/3250\). Geometric decay and a small physical shrinking preserve it on a full holomorphic neighborhood. Applying the complete theorem (3) proves a nonzero zero-pressure original amplitude around (5)–(6), with no omitted scalar or higher-source contribution.

## Original four-charge phase current

Choose a fixed phase neighborhood \(\Omega\) on the torus (5), contained in the proved open region. A conjugate neighborhood may be included as well. Define its actual original coefficient contribution by

\[
c_N^\Omega(a)=R^{-a}
\int_\Omega e^{-ia\cdot\theta}I_N(Re^{i\theta})
\frac{d^4\theta}{(2\pi)^4},
\qquad R=(r,t,t,\rho t).
\tag{13}
\]

There is the exact same-torus decomposition

\[
\boxed{c_N(a)=c_N^\Omega(a)+c_N^{\mathbb T^4\setminus\Omega}(a).}
\tag{14}
\]

No external phase boundary is deformed. The full original gauge and auxiliary cycles were completed separately at each fixed physical phase before this partition was estimated.

For \(\alpha_B=(1,B,B,0)\), the local upper rate of (13) is at most

\[
C_B=-2\log(199/200)+2B\log4.
\tag{15}
\]

At both original small targets this is strictly subgravity:

\[
\boxed{C_B<S_B-1/400,
\qquad B\in\{1035/21296,544/3375\}.}
\tag{16}
\]

One entirely rational verification uses \(-2\log(199/200)<2/199\), \(\log2<7/10\), \(\pi>157/50\), \(\sqrt{2115}>459/10\), and \(\sqrt2>7/5\). The resulting lower bounds for \(S_B-C_B\) are respectively

\[
\frac{2922407}{1059476000}>\frac1{400},
\qquad
\frac{126566}{16790625}>\frac1{400}.
\]

The complete four-charge Gaussian error is controlled as well. The bound \(|c_N^\Omega(a)|\le C R^{-a}\) holds for every original integer charge, and completing the Gaussian square adds only \(|\log R|_2^2/(4\kappa)\) to (15). Since \(|\log R|_2^2<6\),

\[
\boxed{\text{Gaussian upper rate of }c^\Omega
<S_B-1/800,\qquad \kappa\ge2048.}
\tag{17}
\]

For example, \(\log4<25/18\) and \(-\log\rho<1/199\) prove the displayed norm bound. The rank limit is through all integers, followed by the original shrinking window. The full charge tail is included in (17).

The exact complementary current in (14) is not estimated here. This fixed-radius phase current is not silently inserted into a previous slow-radius remainder; such a merger would require the intervening contour and overlap terms.

## Completed weak strength and exact complement

Keep the original fixed analytic center and decay radius of the preceding filter work. The mixed-cycle theorem also proves, on a smaller physical neighborhood and a small **complex** strength disk,

\[
\boxed{
I_N(s;X)=G_s(X)e^{N^2\mathcal P_s(X)}
\{1+O(e^{-cN})\},\qquad |s|\le s_*.}
\tag{18}
\]

Here \(G_s,\mathcal P_s\) are exactly the existing strength functions, not a new model. The normalized error is holomorphic, with fixed-order derivative bounds. Every auxiliary plane whose coefficient vanishes is a collapsing even Gaussian plane; its two endpoint cycles match, with zero net wall current. End caps and the infinite-mode passage are retained. This proves (18) by a new complete cycle, rather than continuing a large-strength error estimate by assumption.

At strength zero, (18) is (3). With \(\mathcal H_{N,s}=G_se^{N^2\mathcal P_s}\), the exact original complement therefore has the completed expression

\[
\boxed{
I_N^{1-\Phi_s}(X)
=G_0(X)-\mathcal H_{N,s}(X)
+O(e^{-cN})\{1+|\mathcal H_{N,s}(X)|\},}
\tag{19}
\]

on the weak disk where the relative estimates apply. For any fixed proved strong endpoint, the analogous identity uses its exact evaluated \(I_N(s)\) and the full original amplitude (3).

At the reference, \(\operatorname{Re}(f_1-1)=0\), \(\operatorname{Im}f_1\ne0\), and every higher \(\operatorname{Re}(f_m-1)<0\). Thus for every fixed real \(s>0\), the explicit filtered pressure is strictly negative. Its first mode already gives

\[
\operatorname{Re}\mathcal P_s
\le-\frac{w(s\mathfrak q)b^2}{(s\mathfrak q)^2+b^2}<0.
\tag{20}
\]

For a fixed weak positive strength, or a fixed sufficiently large strength in the proved strong domain, shrink the physical patch once to preserve this margin. Its entire exact complement then has the nonzero amplitude

\[
\boxed{I_N^{1-\Phi_s}(X)=G_0(X)\{1+O(e^{-c'N})\}.}
\tag{21}
\]

This evaluates the whole compensating gauge current on an open physical region. It is not uniform as \(s\downarrow0\), where the exact complement is zero. No interchange of strength and rank limits is made, and the interval between the proved weak and strong domains is not declared uniformly controlled.

## Complete moderate-center assembly

The independent outside-center companion uses the strict rational reference

\[
u=v=-\frac{1+4i}{15},\quad p=\frac{47+52i}{255},\quad
x=\frac{52673-43628i}{108001},
\quad q=\frac{2389}{31765}+\frac{2992i}{19059}.
\tag{22}
\]

It has \(f_1=1-i\), \(|x|^2=43313/108001\), and every higher \(|f_m|<15/16\). Hence the full original theorem (3) also applies there.

The disk used here is newly constructed at (22); it is not obtained by intersecting an unspecified neighborhood with the older rational witness, whose \(f_1-1=(128-240i)/169\). At (22), take \(a_1=2\). Its conditional Gaussian data are

\[
b_1=a_1-f_1=1+i,\qquad
D_1=1+b_1=2+i,\qquad
\gamma_1=\operatorname{Re}(1/b_1)=1/2,
\]
\[
\frac{1+\gamma_1^{-1}}{|D_1|^2}=\frac35,
\qquad \frac1{\gamma_1|D_1|}=\frac2{\sqrt5},
\qquad K_1=\frac{-2-4i}{5}.
\]

These strict bounds directly satisfy the small-center conditional theorem. Choose the same higher strengths \(a_m=\Lambda\mathfrak q^m\), \(m\ge2\), large enough on a fixed neighborhood of (22). Then choose its small center disk and shrink that physical neighborhood so its covariance margins and \(\operatorname{Re}K_1<0\) persist. The outside-center proof and the original-index theorem (3) are both based at this very same point (22); intersecting their resulting open neighborhoods is therefore legitimate. All filter parameters and the disk radius remain fixed on this intersection.

Let \(T\) denote this higher-mode zero-center filter and \(\Theta^R\) this new complete normalized disk. The [outside-center theorem](outside-center-current.md) proves there

\[
I_N^{T-\Theta^R}=O(e^{-dN^2}),\qquad
I_N^T=C_a(X)\{1+O(e^{-cN})\},
\]
\[
C_a(X)=\frac{e^{-\sum f_m/m}}{1-f_1}
\prod_{m\ge2}(1+a_m-f_m)^{-1}.
\tag{23}
\]

The bound includes every center outside the disk: a complete bounded-center graph and the integrated far plane are both present. Subtracting (23) from the original amplitude (3) now evaluates its other exact complement too:

\[
\boxed{
I_N^{1-T}=G_0-C_a+O(e^{-c'N}),\qquad
I_N^{1-\Theta^R}=G_0-C_a+O(e^{-c'N}).}
\tag{24}
\]

These limits are nonzero. Indeed

\[
\frac{C_a}{G_0}
=\prod_{m\ge2}\frac{1-f_m}{1+a_m-f_m}
\]

has modulus strictly below one because \(\operatorname{Re}(1-f_m)>0\) and \(a_m>0\); one fixed mode supplies a uniform strict margin. Thus both complete complements in (24) have zero raw quadratic pressure. The disk, whole outside-center current, higher-filter complement, and their original coherent sum are all evaluated on this common open region.

This separate reference has a less favorable scalar Cauchy radius. Its amplitude theorem is not promoted to an additional original coefficient bound. The useful coefficient phase current is the near-unit construction (5)–(17).

## Remaining original period

The full weak-strength return, the original index, and the moderate-center complementary assembly are now completed on genuine open physical regions crossing the first-mode absolute-comparison boundary. No scalar contact, Gaussian annulus, higher mode, or SU term remains unaccounted for within those theorems.

The original four-charge problem still retains the complete external phase complement in (14), and any contour bridge needed to combine this fixed-radius patch with other current representations. The evaluated weak/strong strength neighborhoods do not supply an unrestricted global continuation in strength or in fugacity. The finite neutral-insertion band is owned by its separate complete-current route and has not been identified with one of these patches.

No new full-index equality region or counterexample follows. The next missing estimate is the coherent original external complement, not the already completed auxiliary annulus or outside-center packet on the stated region.
