# Continued cut geometry and the limit of the positive norm bound

The second discontinuity required by [the complete-inversion representation](complete-inversion.md) is not automatically a physical double commutator. It contains continuations of both Wightman orderings around an additional lightcone image. At the retarded bounce, the two resulting endpoints have the same complex coordinates but differ by a full winding. The positive transfer-matrix estimate controls a direct branch, not every branch at those coordinates.

This identifies a failed norm shortcut. It does not prove that the required continuation is absent. A resummed OPE, an exact discontinuity formula, or a new bound on the continued branches could still establish it.

## Required branch operation

The high-spin reconstruction uses

\[
E(v,\bar z)=\left(1-\frac{\bar z}{v}\right)
\operatorname{Disc}_{z}g_{\mathrm{tr}}(v,\bar z),
\qquad
v>1,\quad 0<\bar z<1/v,
\]

and the primitive

\[
P_E(v,w)=\frac1{2i}\int_0^w d\xi\,
\left[E(v,e^{i\pi}\xi)-E(v,e^{-i\pi}\xi)\right],
\qquad
w=\frac{4u^2x(1-x)}v.
\tag{1}
\]

The branches in (1) are fixed by continuing from positive \(w\). The two half-turns cannot be replaced by unrelated values of the correlator that happen to have the same final coordinates.

Let \(g_+\) and \(g_-\) denote the two \(z\)-cut boundary values at the original inversion point, and write

\[
D=g_+-g_-.
\]

Let \(U\) and \(L\) continue \(\bar z\) through its upper and lower half-planes around zero. The second discontinuity contains

\[
(U-L)D
=Ug_++Lg_--Lg_+-Ug_-.
\tag{2}
\]

The factor \(1-\bar z/v\) is single-valued and does not change this branch bookkeeping.

## Thermal image geometry

In the auxiliary quantization used for thermal inversion, the compact spatial coordinate and Lorentzian time are

\[
\tau_{\mathrm{circ}}=\frac{z+\bar z}{2},
\qquad
t_{\mathrm{aux}}=\frac{\bar z-z}{2}.
\tag{3}
\]

The inverse temperature is one, so spatial images are labeled by \(n\in\mathbb Z\). Their squared invariant separation is

\[
(\tau_{\mathrm{circ}}-n)^2-t_{\mathrm{aux}}^2
=(z-n)(\bar z-n).
\tag{4}
\]

At the original inversion point \(z=v>1\), \(\bar z=b\in(0,1/v)\),

\[
(v-1)(b-1)<0.
\tag{5}
\]

The two insertions are therefore timelike relative to the first compact-circle image. Although \(vb<1\), locality does not identify \(g_+\) and \(g_-\) there. This is the first discontinuity already present before the extra \(\bar z\) winding.

The second half-turn is around \(\bar z=0\), a lightcone of a different image. The small product \(|z\bar z|\) does not make this loop contractible in the complement of the lightcone singularities.

## Path to the bounce

For initially positive \(w\), the lower half-turn takes \(\arg\bar z:0\to-\pi\), while the upper one takes \(\arg\bar z:0\to\pi\). At this stage \(Lg_+\) and \(Ug_-\) are the two directly regulated physical orderings at the negative real \(\bar z\) axis. The terms \(Ug_+\) and \(Lg_-\) have crossed out of their respective direct tubes.

Now rotate the retarded variable from positive real \(u\) to

\[
u_b=\frac{1+i}{2}.
\]

Because \(w\propto u^2\), its phase increases from zero to \(\pi/2\). The half-turn branches in (1) end at

\[
\arg\bar z_U=\frac{3\pi}{2},
\qquad
\arg\bar z_L=-\frac{\pi}{2}.
\tag{6}
\]

Their geometric coordinate is the same:

\[
\bar z=-i\omega,\qquad
\omega=\frac{2x(1-x)}v>0
\quad(0<x<1).
\tag{7}
\]

But their paths differ by a full \(2\pi\) winding around \(\bar z=0\). Of the four terms in (2), \(Lg_+\) remains on a direct \(g_+\) tube throughout this route. Even \(Ug_-\), which was a direct ordering at the negative real axis, leaves its direct tube as \(\arg w\) becomes positive.

This explains why evaluating only the physical branch at \((v,-i\omega)\) cannot supply (1).

## Positive spectral estimate

For a reflected Hermitian current component, define

\[
q_\pm=\frac{E\pm P_{\mathrm{KK}}}{2}\geq0.
\]

The direct auxiliary Wightman branch has the positive spectral representation

\[
G_+(z,\bar z)
=\int e^{iq_+z-iq_-\bar z}\,d\mu(q_+,q_-),
\qquad d\mu\geq0,
\tag{8}
\]

with the local insertions regulated as needed. The support \(q_\pm\geq0\) follows from the current-sector screening bound in [thermal angular analyticity](thermal-angular.md).

If

\[
\operatorname{Im}z=a>0,\qquad
\operatorname{Im}\bar z=-b<0,
\]

the integrand's modulus is

\[
e^{-aq_+-bq_-}.
\tag{9}
\]

This is the damping behind the positive norm bound. The reversed ordering is represented in the opposite tube, with both imaginary signs reversed.

Continuing the same \(G_+\) branch through the upper \(\bar z\) half-plane instead requires a factor

\[
e^{-aq_++bq_-},
\qquad b>0.
\tag{10}
\]

The support inequality \(q_\pm\geq0\) gives neither a relation bounding \(q_-\) by \(q_+\) nor finiteness of this positive exponential moment. As \(z\) approaches its cut, \(a\downarrow0\), the missing moment is directly of the form

\[
\int e^{bq_-}\,d\mu.
\tag{11}
\]

Polynomial ultraviolet bounds, or nuclearity estimates at positive Euclidean separation, do not provide (11). They control Laplace transforms with damping, not with the opposite sign. Smearing the local insertion can temporarily supply extra damping, but removing that smearing requires a new uniform estimate.

Every individual exponential in (8) is entire and single-valued. Any nontrivial monodromy of the summed local correlator is therefore a nonuniform high-energy summation effect. Interchanging the winding with the spectral integral using only (9) would lose the very effect being studied.

The Euclidean current trace is a finite signed sum of reflected component correlators. The triangle inequality transfers a valid componentwise bound to the trace, but the obstruction in (10) is present already for each positive component. It is not cured by changing the sign convention for the trace.

## Limit of a double commutator interpretation

The two physical Wightman orderings provide \(g_+\) and \(g_-\) with their direct spectral tubes. Equation (2) contains two additional crossed continuations. No identity from KMS, current conservation, or spacelike commutativity equates those crossed terms to the two physical values at the final coordinates.

Calling (2) a double discontinuity describes its analytic construction. Interpreting it as a positive expectation value of a double commutator would require an additional operator identity and the associated regulator prescription. None is supplied by the two-point spectral representation. In particular, the positivity arguments for some vacuum four-point double discontinuities cannot be imported solely because four analytically continued values appear in (2).

## KMS and crossing preserve the winding

KMS periodicity is the simultaneous real translation

\[
(z,\bar z)\longmapsto(z+n,\bar z+n).
\tag{12}
\]

It leaves the imaginary-sign conditions in (9)–(10) unchanged. It moves the lightcone puncture around which the path winds, but does not remove the independent \(\bar z\) winding.

Likewise the reflection/crossing form

\[
(z,\bar z)\longmapsto(1-z,1-\bar z)
\]

exchanges the direct tubes but maps a winding around zero to a winding around one. These identities must be continued with their paths. Replacing the transformed wound branch by its principal physical value would assume the trivial-monodromy conclusion that is missing.

## Finite central charge OPE norm domain

The local radial-quantization argument gives a second useful comparison. Put

\[
\rho^2=z\bar z,\qquad
\zeta=\frac z\rho,\qquad
\bar z=\frac\rho\zeta.
\]

A traced primary harmonic is proportional to

\[
\rho^{\Delta-6}
U_J\!\left(\frac{\zeta+\zeta^{-1}}2\right).
\]

For \(|\zeta|\geq1\),

\[
\left|
U_J\!\left(\frac{\zeta+\zeta^{-1}}2\right)
\right|
\leq(J+1)|\zeta|^J,
\tag{13}
\]

because the polynomial is the sum of \(J+1\) powers \(\zeta^J,\zeta^{J-2},\ldots,\zeta^{-J}\).

In a radial Hilbert-space estimate at auxiliary diameter \(r_0<1\), radial evolution damps a state of dimension \(\Delta\) by \((|\rho|/r_0)^\Delta\), while a complex angular rotation costs up to \(\exp(J\bigl|\log|\zeta|\bigr|)\). Unitarity bounds angular momentum by dilatation energy. Under the same finite-\(N\) normalizable-exterior premise used in the local scalar theorem, a sufficient state-norm domain is therefore

\[
\frac{|\rho|}{r_0}
\max(|\zeta|,|\zeta|^{-1})<1,
\]

or

\[
\boxed{\max(|z|,|\bar z|)<r_0<1.}
\tag{14}
\]

Within that domain, phases from radial winding do not increase the Hilbert norm. This is why a fixed zero-spatial-separation continuation can be controlled by a finite-\(N\) radial argument. The independent lightcone-coordinate continuation in (1) is different: its cut coordinate \(v\geq1\) already violates (14), despite \(|v\bar z|<1\).

At the bounce endpoint (7), no thermal-image OPE patch of this type helps. For any integer \(n\), the shifted coordinates obey

\[
\max(|v-n|,|-i\omega-n|)>1,
\qquad v>1,\quad\omega>0.
\tag{15}
\]

Indeed, \(n\leq0\) gives \(|v-n|>1\); \(n\geq1\) gives \(|-i\omega-n|=\sqrt{n^2+\omega^2}>1\). Thus neither the original local OPE norm domain nor any simultaneous thermal translate covers this endpoint.

Equation (14) is a sufficient domain of the norm argument, not a claim that the correlator is singular outside it. More subtle continuation can extend further.

## Why a local detour does not transfer the bound

One can move \(z\) temporarily inside the local OPE domain, rotate \(\bar z\) there, and then return \(z\) to \(v>1\). This is a possible construction of an analytically continued germ when the path avoids singularities. It does not identify that germ with the direct positive-spectral branch on the return trip.

The winding acts on the local OPE by dimension-dependent phases. Returning to a coordinate region where a physical spectral representation exists does not erase those phases or the recorded path. A branch-specific norm inequality such as (9) cannot be applied to the returned branch merely because its endpoint lies in the same geometric tube as the direct branch.

To make the detour a proof, one would need bounds on the transported germ along its return path, or an identity equating that germ to a controlled operator matrix element. This is precisely additional monodromy control.

## Planar limit

Two limitations should be kept separate.

First, the direct finite-\(N\) spectral norm does not cover all branches in (2), and the standard finite-\(N\) radial norm domain does not contain their endpoint. This is a limitation of those estimates even before taking a planar limit.

Second, the norms that are finite on their valid domains need not be bounded uniformly in \(N\). The positive local transfer norm \(\mathcal Q_{N,\lambda}(s)\) and the radial thermal-exterior norm depend on the full local thermal state. The stipulated spatially integrated planar strip limit does not bound either norm. Vacuum normalization of the current fixes the leading short-distance coefficient but not a common-\(N\) norm on the continued domain.

Even an eventual proof of uniform direct-tube bounds would still need the branch transport in (1); conversely, finite-\(N\) existence of a monodromy continuation would need uniform control before passing it to the planar response.

The surviving constructive targets are therefore specific: a representation or estimate for the continued branches in (1), together with a planar limit that is locally controlled on that continuation. The geometry above does not refute those targets or the original common-neighborhood proposition.
