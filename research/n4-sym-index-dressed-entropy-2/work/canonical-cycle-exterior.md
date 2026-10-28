# Canonical half-variance bound and clipped-cycle obstruction

Date: 2026-10-28. Status: an exact all-field canonical bound on the negative real scalar slice, and an actual physical obstruction to the proposed clipped rooted-cycle bound. The derivations await independent review. The root guide and full unit entry were read; the Markdown style skill was applied. No numerical scan, shared-report edit, commit, or delegation was performed.

The naturally rooted boundary determinant, even after clipping its negative real quadratic coefficients to zero, does not dominate the actual canonical coefficient with a subquadratic loss. The obstruction below uses a physical one-mode Gaussian field with the original positive scalar measure, at field size inside the macroscopic annulus. A different half-variance majorant does bound the complete canonical coefficient at a negative real scalar, and its full Gaussian average is uniformly finite.

## Exact scalar measure

Let \(x=-r\), \(0<r<1\), and put

\[
E_N=\frac{N(N-1)}2,\qquad
a_N^0(x)=\frac{x^{E_N}}{(x;x)_N},\qquad
Z_N(x)=\frac1{(x;x)_N}.
\tag{1}
\]

On the original unitary contour define the probability measure

\[
d\mu_{N,x}(U)
=Z_N(x)^{-1}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\tag{2}
\]

Its density is positive for real \(x\in(-1,1)\). The scalar normalization in (1) is the exact finite-rank scalar integral. If \(V(z)=\sum_{m\ne0}V_mz^m\) is an analytic Laurent field, the original scalar Cauchy determinant identity gives

\[
\boxed{
F_N(x;V):=
\frac{[s^N]\det(I+sD_xT(e^V))}{a_N^0(x)}
=\int \exp\left[\sum_{j=1}^NV(z_j)\right]d\mu_{N,x}(U).}
\tag{3}
\]

Thus the bound below concerns one actual fixed-rank coefficient. No product of rotated grand determinants is substituted for that coefficient. The full \(SU(N)\) index is restored by the established exact identity

\[
D_N(x)I_N=e^{-G}\,\mathbb E_\xi F_N(x;V_\xi),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{4}
\]

The use of \(U(N)\) in the intermediate scalar measure is the one in the canonical identity (3). Gaussian contraction restores the center-invariant source in (4), including the original singlet subtraction.

## Complete half-variance estimate

Retain the physical source

\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,\qquad g_m=(1-x^m)h_m,
\]
\[
V_\xi(z)=\sum_{m\ge1}\sqrt{g_m/m}
\left(\xi_mz^m+\overline{\xi_m}z^{-m}\right),
\qquad |u|=|v|=|p|=t\le\frac14.
\tag{5}
\]

The same square root occurs in both Fourier fields. Define

\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}
=(\operatorname{Re}\sqrt z)^2.
\tag{6}
\]

Then every analytic field in (5) obeys the exact canonical bound

\[
\boxed{
|F_N(-r;V_\xi)|
\le(1+r)\exp\left[\sum_{m\ge1}
\kappa(h_m)|\xi_m|^2\right].}
\tag{7}
\]

For the proof, the positive Hall–Littlewood scalar Hilbert space has

\[
\langle p_\nu,p_\mu\rangle_x
=\delta_{\nu\mu}z_\nu\prod_m(1-x^m)^{-\nu_m}.
\tag{8}
\]

The exact finite-rank scalar inner product is represented by the operator \(C_N(x)\) of [extensive-trace.md](extensive-trace.md), equations (19), (32)–(34). Its Hall–Littlewood eigenvalues are zero beyond length \(N\), and otherwise

\[
\prod_{j=N-\ell+1}^N(1-(-r)^j).
\]

Pairing an even index with its following odd index proves

\[
0\le C_N(-r)\le(1+r)I.
\tag{9}
\]

For any coherent symmetric function \(H=\exp(\sum_m v_mp_m)\), its infinite-rank norm is

\[
\|H\|_x^2
=\exp\left[\sum_m\frac{m|v_m|^2}{1-x^m}\right].
\tag{10}
\]

On the unitary contour, taking the real part of the field in (5) gives

\[
\exp\left[\operatorname{Re}\sum_jV_\xi(z_j)\right]
=\left|\exp\left[\sum_m v_mp_m(U)\right]\right|^2,
\qquad v_m=\operatorname{Re}\sqrt{g_m/m}\,\xi_m.
\tag{11}
\]

The triangle inequality in the positive measure (2), followed by (9)–(10), bounds (3) by \((1+r)\|H\|_x^2\). Since \(1-x^m>0\),

\[
\frac{m|v_m|^2}{1-x^m}
=\frac{(\operatorname{Re}\sqrt{g_m})^2}{1-x^m}|\xi_m|^2
=\kappa(h_m)|\xi_m|^2.
\]

This proves (7). Analytic mode truncations converge both in the coherent Hilbert norm and uniformly on the original contour, so the proof retains the complete infinite source.

The physical half-variance estimate in [quarter-root-canonical.md](../tmp/quarter-root-canonical.md), equations (24)–(27), is uniform in all transverse phases and all \(|x|\le1\):

\[
\kappa(h_m)<\frac{31}{32},\qquad
\mathbb E\exp\left[\sum_m\kappa(h_m)|\xi_m|^2\right]
=\prod_m(1-\kappa(h_m))^{-1}
\le32e^{128/129}.
\tag{12}
\]

The complete physical envelope also gives \(\sum_m|h_m|<\infty\) and uniformly bounded \(|G|\). Hence (4), (7), and (12) prove an evaluated full-index bound at the antipodal scalar slice, uniformly over every transverse phase. With

\[
r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},
\tag{13}
\]

the scalar normalizer has \(\log^+|D_N(-r_N)^{-1}|=O(1/\delta_N)=o(N^2)\), so the full added-one pressure on this slice is zero. This result includes every Gaussian field and every source mode; it is not a central-field estimate.

## Complete two-cycle comparison

The positive-measure proof also gives the precise completed source comparison at the antipodal scalar, with the resonant field assigned to its actual orbital bulk. Define

\[
b_{2,m}(x)=\frac{1-x^{-m}}2,
\qquad
\mathcal M_2(x;\xi)
=\exp\left[\sum_m\kappa(b_{2,m}(x)h_m)|\xi_m|^2\right].
\tag{13a}
\]

For the centered two-cycle field with the original-circle annulus width \(\delta/2\), the complete majorant of [root-cycle-bulk.md](root-cycle-bulk.md) is

\[
Y_2=2\sum_{m\ge1}
\sqrt{|g_m|/m}\,r^{-m}|1+(-r)^m|\,|\xi_m|.
\tag{13b}
\]

Whenever these analytic fields are defined, the actual coefficient satisfies

\[
\boxed{|F_N(-r;V_\xi)|\le(1+r)\mathcal M_2(-r;\xi)e^{NY_2}.}
\tag{13c}
\]

To prove this, split \(V_\xi\) into its odd and even Fourier modes. Taking the real part in the positive measure (2), the even contribution costs at most

\[
\exp\left[2N\sum_{m\ {\rm even}}\sqrt{|g_m|/m}|\xi_m|\right]
\le e^{NY_2},
\tag{13d}
\]

because its coefficient in (13b) contains \(r^{-m}(1+r^m)\ge1\). Apply (9)–(11) only to the remaining odd coherent field. Its bound is \((1+r)\exp\sum_{m\ {\rm odd}}\kappa(h_m)|\xi_m|^2\). For odd \(m\), \(b_{2,m}(-r)=(1+r^{-m})/2\ge1\), so \(\kappa(b_{2,m}h_m)=b_{2,m}\kappa(h_m)\ge\kappa(h_m)\). Every even coefficient of \(\mathcal M_2\) is nonnegative. These observations prove (13c).

Equation (13c) retains the entire resonant source in the orbital factor; it does not replace it by zero. For the slow regulator (13), the complete half-variance Gaussian theorem in [rational-jet-pressure.md](rational-jet-pressure.md) then gives zero quadratic pressure directly. Thus the desired comparison to the completed cycle expression is established for the two-cycle at its negative real center. The positivity used here is unavailable at a generic complex scalar phase.

## Necessary correction to a negative boundary coefficient

A correction merely clipping negative real boundary coefficients is necessary for a uniform pointwise estimate, but it is not sufficient. The necessity can already be seen on the actual physical negative-\(h_1\) family described in [canonical-cycle-comparison.md](canonical-cycle-comparison.md).

For completeness, let \(h_1<0\) be real, activate only \(\xi_1=R\), and write \(A=\sqrt{(1+r)|h_1|}\,R\). Then \(F_N\) is the characteristic function of the real random variable \(2\operatorname{Re}\operatorname{Tr}U\), whose support is contained in \([-2N,2N]\). The naturally rooted two-cycle factor has modulus

\[
|\mathcal C_2|=\exp[-A^2/(2r)].
\tag{14}
\]

Suppose an additional quadratic correction \(q_NR^2\) were to yield a uniform pointwise bound on every fixed macroscopic amplitude interval, with the completed orbital bulk and all other losses subquadratic. If \(q_N\to q<|h_1(-1)|\), the corrected exponent still has a strictly negative multiple of \(A^2\). The bounded-support characteristic-function Poisson inequality forbids that Gaussian decay on arbitrarily long fixed intervals \(A/N\in[a,b]\). Therefore such a uniform correction must satisfy

\[
q\ge |h_1(-1)|.
\tag{15}
\]

This is exactly the correction that raises \(\operatorname{Re}h_1\) to zero for a negative real \(h_1\). It does not establish that clipping is sufficient when \(h_1\) is complex.

## Physical failure after clipping

Here is an explicit complex physical family where even the clipped factor fails. Fix \(0<t\le1/4\), use (13), and set

\[
x=-r_N,\qquad u=p=t,\qquad
v=t\left[-r_Nt+i\sqrt{1-r_N^2t^2}\right],\qquad q=-r_Nv.
\tag{16}
\]

Every independent transverse fugacity has modulus \(t\), and the physical balancing relation is exact. Schur cancellation of \(u=p\) gives

\[
\boxed{
h_1=\frac{(1+r_N)v}{1+r_Nv}=iH_N,
\qquad H_N=\frac{(1+r_N)t}{\sqrt{1-r_N^2t^2}}>0.}
\tag{17}
\]

Activate the physical Gaussian field

\[
\xi_1=\frac{A}{\sqrt{(1+r_N)H_N}}\in\mathbb R,
\qquad \xi_m=0\quad(m\ge2).
\tag{18}
\]

Then the exact original field is

\[
V_\xi(z)=e^{i\pi/4}A(z+z^{-1}).
\tag{19}
\]

For the positive scalar measure (2), put

\[
X(U)=2\operatorname{Re}\operatorname{Tr}U,\qquad
M_N(z)=\int e^{zX(U)}d\mu_{N,-r_N}(U).
\tag{20}
\]

Thus the actual normalized canonical coefficient is

\[
F_N(-r_N;V_\xi)=M_N(e^{i\pi/4}A).
\tag{21}
\]

The measure is invariant under \(U\mapsto-U\), so \(M_N\) is even and has real coefficients. Since \(|X|\le2N\),

\[
|M_N(e^{i\pi/4}Nc)|\le e^{\sqrt2cN^2}\qquad(c\ge0).
\tag{22}
\]

We next give a quantitative lower bound on the actual canonical coefficient at some \(A=\Theta(N)\).

## Sector Poisson estimate

Because \(M_N\) is even, \(f_N(w)=M_N(\sqrt w)\) is entire and has growth of order at most one half:

\[
\log^+|f_N(w)|\le2N\sqrt{|w|}.
\]

The subharmonic Poisson estimate in the right half-plane therefore has no contribution from infinity. More explicitly, one can apply the bounded-analytic Poisson estimate to \(f_N(w)e^{-\epsilon w^{3/4}}\), with the principal branch on the right half-plane; the harmonic Poisson integrals of \(\operatorname{Re}w^{3/4}\) cancel. At \(w=b^2N^2\), evenness and conjugation give

\[
\boxed{
\frac1{N^2}\log M_N(bN)
\le\frac{4b^2}{\pi}\int_0^\infty
\frac{c}{c^4+b^4}
\frac1{N^2}\log|M_N(e^{i\pi/4}Nc)|\,dc.}
\tag{23}
\]

The displayed weight integrates to one. Zeros on the boundary cause integrable logarithmic singularities; the finite positive left side and the Poisson estimate rule out a negative infinite integral. This is an inequality for the actual finite-rank transform, with no saddle approximation.

A simple original-contour event bounds the left side from below. For \(0<a<\pi\), Haar probability that every eigenangle lies in \([-a,a]\) is at least \((a/\pi)^{N^2}\). Indeed, scale the full eigenangle integral by \(a/\pi\) and use \(|\sin(kt)|\ge k|\sin t|\) for \(0\le k\le1\), \(|t|\le\pi\). The Jacobian and Vandermonde contribute the powers \(N\) and \(N(N-1)\).

The scalar density before normalization satisfies

\[
\exp\left[\sum_m\frac{(-r_N)^m}{m}|\operatorname{Tr}U^m|^2\right]
=\prod_{i,j}(1+r_Nz_i/z_j)^{-1}
\ge(1+r_N)^{-N^2}.
\tag{24}
\]

The product is positive: diagonal factors are positive and off-diagonal factors pair into squared moduli. Its normalizer has logarithm \(O(1/\delta_N)=o(N^2)\). On the event just described, \(X\ge2N\cos a\). Taking \(b=2\), \(a=1/2\), therefore yields

\[
\liminf_N\frac1{N^2}\log M_N(2N)
\ge4\cos(1/2)-\log(4\pi)
=0.9793060005\ldots.
\tag{25}
\]

In (23), with \(b=2\), the contribution of \(0<c<1\) is at most \(\sqrt2/(3\pi)\), by (22). The contribution of \(c>14\) is at most \(16\sqrt2/(14\pi)\). Consequently, for all sufficiently large \(N\), there exists \(c_N\in[1,14]\) for which

\[
\boxed{
\frac1{N^2}\log|M_N(e^{i\pi/4}Nc_N)|
\ge\gamma_0-o(1),}
\]
\[
\gamma_0=
4\cos(1/2)-\log(4\pi)
-\frac{\sqrt2}{3\pi}-\frac{16\sqrt2}{14\pi}
=0.3147868148\ldots>0.
\tag{26}
\]

No numerical search is used: the explicit constants are elementary evaluations of the displayed bounds. The existence of \(c_N\) follows because the middle Poisson weight is at most one; its positive weighted contribution is at least \(\gamma_0-o(1)\).

## Comparison with the completed rooted cycle

For \(d=2\), the exact naturally rooted boundary factor of [root-cycle-boundary.md](root-cycle-boundary.md) is

\[
\mathcal C_2
=\exp\left[\sum_m b_{2,m}(x)h_m|\xi_m|^2\right],
\qquad b_{2,m}(x)=\frac{1-x^{-m}}2.
\tag{27}
\]

For (16)–(18), \(b_{2,1}(-r_N)=(1+r_N^{-1})/2\) is real and \(h_1=iH_N\). Therefore

\[
\boxed{|\mathcal C_2|=1,\qquad
\exp\left[\sum_m[\operatorname{Re}(b_{2,m}h_m)]_+|\xi_m|^2\right]=1.}
\tag{28}
\]

The complete orbital field on the original auxiliary circle is

\[
V_\xi(z)+V_\xi(x^{-1}z)
=e^{i\pi/4}A\left[(1-r_N^{-1})z+(1-r_N)z^{-1}\right].
\]

Its exact Wiener norm is

\[
A(1-r_N)(1+r_N^{-1})=O(\delta_N A).
\tag{29}
\]

The centered-annulus bulk majorant in [root-cycle-bulk.md](root-cycle-bulk.md) is also \(O(\delta_NA)\) on this one-mode field. Thus every fixed linear bulk cost \(e^{cNY_2}\) has logarithm \(o(N^2)\), uniformly for \(A/N\in[1,14]\).

Combining (21), (26), (28), and (29) disproves a uniform pointwise bound of the form

\[
|F_N(x;V_\xi)|
\le e^{o(N^2)}\,
\exp\left[\sum_m[\operatorname{Re}(b_{d,m}h_m)]_+|\xi_m|^2\right]
e^{cNY_d},
\tag{30}
\]

and hence also the same bound without clipping. The loss in (30) must be uniform over the indicated physical phases and field annulus for it to serve as the proposed canonical comparison.

This family lies inside the actual macroscopic field region. In the original unweighted norm of [gaussian-boundary-pressure.md](gaussian-boundary-pressure.md),

\[
W_0=\sqrt{|h_1|}\,|\xi_1|
=\frac{A}{\sqrt{1+r_N}}.
\tag{31}
\]

For the amplitudes in (26), \(0.7N<W_0<10N\) for all sufficiently large \(N\). The strict exponential separation persists on a nonempty analytic-field neighborhood at each such rank, so the obstruction is not confined to a Gaussian null set. No lower bound on that neighborhood's Gaussian probability is asserted.

The valid half-variance coefficient in (7) is \(\kappa(iH_N)=H_N/2>0\), whereas the clipped boundary coefficient in (28) is zero. This identifies the missing directional quadratic cost concretely. The full Gaussian average may still admit cancellations or a stronger estimate: (26) is a pointwise obstruction and is not a positive-pressure lower bound for the original index.

## Narrow angular corollary

There is a direct upper-bound extension of (7) that does not use the failed cycle comparison. Put \(y=-r\), \(x=-re^{i\eta}\), and \(\delta=-\log r\). Comparing the scalar integrand with the positive \(y\)-measure costs at most

\[
\Delta(r,\eta)N^2,\qquad
\Delta(r,\eta)=\sum_{m\text{ odd}}\frac{r^m(1-\cos m\eta)}m
\le\frac{\eta^2r}{2(1-r)^2}.
\tag{32}
\]

Even modes give a nonpositive difference and are retained with that sign before this bound. For the actual physical \(g_m=(1-x^m)h_m(x)\), the coherent half-variance coefficient relative to the positive \(y\)-measure is

\[
\kappa'_m=
\frac{|g_m|+\operatorname{Re}g_m}{2(1-y^m)}
\le\kappa(h_m(x))+\frac{|\eta|}{\delta}|h_m(x)|.
\tag{33}
\]

Indeed \(z\mapsto(|z|+\operatorname{Re}z)/2\) is Lipschitz with constant one, and

\[
\frac{|x^m-y^m|}{1-y^m}
\le\frac{mr^m|\eta|}{1-r^m}
\le\frac{|\eta|}{\delta}.
\]

The uniform bound \(|h_m|\le8t^m\) and (12) imply \(\kappa'_m\le63/64\) when \(|\eta|/\delta\le1/128\). The full Gaussian product remains uniformly finite. Restoring the original \(SU(N)\) factor before estimating gives

\[
|I_N(x;u,v,p)|
\le |1-x|e^{-\operatorname{Re}G}(1+r)Z_N(y)
e^{N^2\Delta(r,\eta)}
\prod_m(1-\kappa'_m)^{-1}.
\tag{34}
\]

For (13), every factor other than \(e^{N^2\Delta}\) has subquadratic logarithm uniformly in all transverse phases. Thus the complete added-one pressure is zero on every arc \(|\eta|\le\eta_N=o(\delta_N)\). For a fixed \(a\le1/128\), the same proof gives upper pressure at most \(a^2/2\) on \(|\eta|\le a\delta_N\). A stronger nonzero-amplitude result on an antipodal arc is developed separately in [quarter-root-signed-amplitude.md](quarter-root-signed-amplitude.md).

The negative real scalar and its controlled narrow arc do not cover the full scalar phase torus. The remaining canonical comparison for higher-order cycles, or a genuinely integrated replacement for it, is not established here.
