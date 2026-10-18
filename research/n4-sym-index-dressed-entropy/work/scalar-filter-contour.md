# Scalar filter contour bound

Date: 2026-10-18. This note gives explicit sufficient contour bounds for controlling the scalar polynomial part after the compact filter of [scalar-window-filter.md](scalar-window-filter.md). At outward radius \(e^{c/N}\), the relevant threshold is linear in \(N\). A split into finitely many continued terms and a sufficiently suppressed tail can instead work for every fixed positive displacement. These are contour lemmas; the required bounds on the continued terms are not asserted here.

## Filter and outer contour

Put \(n=N^2\). Let \(m=m_N\) and \(K=K_N\) be nonnegative integers with

\[
\omega_-n\le m\le\omega_+n,\qquad
\Lambda_N=K+\frac m2=(a_0+a)n+O(1),
\qquad a>0,
\tag{1}
\]

where \(0<\omega_-\le\omega_+<\infty\). Choose the support \([K,K+m]\) strictly inside the prescribed target window. For a coefficient sequence \(c_k\), define

\[
\mathcal L_N(c)=
\sum_{j=0}^m2^{-m}\binom mj\zeta^{K+j}c_{K+j}.
\tag{2}
\]

The absolute weights sum to one, so
\(|\mathcal L_N(c)|\le\max_{K\le k\le K+m}|c_k|\).
For a generating function \(C(t)\), its contour kernel is

\[
\mathcal L_N(C)=\frac1{2\pi i}\oint
C(t)\,\zeta^K t^{-K-1}
\left(\frac{1+\zeta/t}{2}\right)^m\,dt.
\tag{3}
\]

On the circle \(|t|=e^x\), the kernel, including \(dt/t\), has maximal modulus

\[
e^{-\Lambda_Nx}\cosh(x/2)^m
\le \exp\!\left[-\Lambda_Nx+\frac m8x^2\right].
\tag{4}
\]

Suppose \(C_N=P_N/E_N\) is the fixed-transverse rational coefficient of the index, with every finite pole on the unit circle. Write \(C_N=A_N+R_N\), where \(A_N\) is its polynomial quotient and \(R_N\) its proper rational part. For every \(R>1\),

\[
\boxed{
\mathcal L_N(A_N)=
\frac1{2\pi i}\oint_{|t|=R}
C_N(t)\,\zeta^K t^{-K-1}
\left(\frac{1+\zeta/t}{2}\right)^m\,dt.
}
\tag{5}
\]

Indeed the proper part is \(O(t^{-1})\) at infinity, while the remaining factor is \(O(t^{-K-1})\). Its outer integral vanishes. Formula (5) also follows by moving an inner coefficient contour across all unit roots. It bounds the polynomial part using the continued full function, without bounding that part pointwise.

## Linear-rank threshold

Let

\[
\mathcal E_N=(N^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N.
\]

The selected-root theorem and the proper-part filter give an amplitude of size

\[
|\mathcal L_N(R_N)|
\ge N^{-C}\exp[\mathcal E_N-\lambda N],
\qquad \lambda=2dP_0,
\tag{6}
\]

up to fixed factors from \(d^2P_0\). Suppose, for one fixed \(c>0\), the actual continued coefficient obeys

\[
\sup_{|t|=e^{c/N}}|C_N(t)|
\le
\exp[\mathcal E_N+a_0cN+B(c)N+o(N)].
\tag{7}
\]

Transverse extraction factors are already included in \(\mathcal E_N\); they cannot be discarded from either side of the comparison. Equations (4)–(5) give

\[
\boxed{
|\mathcal L_N(A_N)|
\le
\exp[\mathcal E_N-\{ac-B(c)\}N+o(N)].
}
\tag{8}
\]

The quadratic filter cost is only \(mc^2/(8N^2)=O(1)\). Thus

\[
\boxed{ac>B(c)+2dP_0}
\tag{9}
\]

is sufficient to make the polynomial part exponentially smaller than the selected-root signal. With the actual proper-part theorem, the full target filter then has the same nonzero leading amplitude and the full coefficient window has lower entropy \(S_0\).

The strict inequality in (9) is necessary for this comparison of the stated bounds; an \(e^{O(N)}\) continuation loss cannot be called negligible before its constant is compared with the rank-\(N-d\) amplitude. The bound (7) is an additional analytic input, not a consequence of numerator degree or an inward estimate.

## Mesoscopic analytic lens

There is also a local version for an analytic part. Let \(A_N\) be holomorphic in the unit disk and in the outward sector

\[
t=\zeta e^{x+i\theta},\qquad
0\le x\le\tau_N,\quad |\theta|\le\theta_0,
\]

where \(\theta_0>0\) is fixed and \(0<\tau_N\le\tau_0\). Suppose

\[
\sup_{|t|=1}|A_N(t)|\le e^{\mathcal E_N+g_N},
\qquad g_N=o(n),
\tag{10}
\]

and, on the sector,

\[
|A_N(\zeta e^{x+i\theta})|
\le
\exp[\mathcal E_N+b_N+a_0nx+C_0nx^2].
\tag{11}
\]

Put \(a_N=\Lambda_N/n-a_0\) and \(C_*=C_0+\omega_+/8\), and assume
\(\tau_N\le a_N/(2C_*)\), with the evident interpretation if \(C_*=0\).
There are constants \(C,\eta>0\), depending only on the fixed sector, such that

\[
\boxed{
|\mathcal L_N(A_N)|
\le C e^{\mathcal E_N}
\left[
e^{b_N-n(a_N\tau_N-C_*\tau_N^2)}
+e^{\max(b_N,g_N)-\eta m}
\right].
}
\tag{12}
\]

To prove this, move the central unit-circle arc to \(x=\tau_N\), joining its endpoints by the two radial segments at \(\theta=\pm\theta_0\). Equation (4) proves the first term. On either joining segment,

\[
\left|\frac{1+e^{-x-i\theta_0}}2\right|
=e^{-x/2}\cosh(x/2)
\sqrt{1-\frac{\sin^2(\theta_0/2)}{\cosh^2(x/2)}}.
\tag{13}
\]

The last factor contributes \(e^{-\eta m}\), uniformly for \(x\le\tau_0\). The remaining radial exponent is nonpositive by the choice of \(\tau_N\). The untouched unit-circle arc has the same angular suppression and uses (10). All contour lengths are bounded by a fixed constant.

If \(\tau_N=c/N\) and \(b_N=B N+o(N)\), formula (12) gives exactly the threshold \(ac>B+\lambda\), provided the second term is negligible, as follows from \(g_N=o(n)\). If \(N\tau_N\to\infty\), \(b_N=o(n\tau_N)\), and \(\tau_N\) stays below the stated quadratic threshold, then the first term beats every fixed \(e^{-\lambda N}\) signal. A polynomial endpoint disk of radius \(N^{-A}\) with \(A>1\) does not meet this mesoscopic requirement.

## Finite part and suppressed tail

Here is a sufficient form adapted to a continued finite-deficit expansion. On \(R_N=e^{c/N}\), suppose an exact decomposition of the outer function is

\[
C_N(t)=\sum_{D=0}^{H-1}U_{N,D}(t)+T_{N,H}(t),
\tag{14}
\]

with fixed \(H\). Suppose its tail satisfies

\[
\sup_{|t|=R_N}|T_{N,H}(t)|
\le
\exp[\mathcal E_N+a_0cN+
\{B(c)-\gamma H\}N+o_H(N)],
\quad \gamma>0.
\tag{15}
\]

Its filtered outer integral is then at most

\[
\exp[\mathcal E_N-
\{ac+\gamma H-B(c)\}N+o_H(N)].
\tag{16}
\]

For each \(D<H\), suppose its closed outer integral can be moved through an annulus to a fixed radius \(e^{\tau_H}\), and, for every sufficiently small \(0<\tau\le\tau_H\),

\[
\sup_{|t|=e^\tau}|U_{N,D}(t)|
\le
\exp[\mathcal E_N+a_0n\tau+
C_Hn\tau^2+O_H(N)].
\tag{17}
\]

For every fixed \(a>0\), choose \(\tau>0\) small enough that
\(a\tau-(C_H+\omega_+/8)\tau^2>0\).
Each of these finitely many filtered outer integrals is then

\[
\exp[\mathcal E_N-c_{a,H}N^2+O_H(N)].
\tag{18}
\]

Choose \(H\) so that
\[
ac+\gamma H-B(c)>2dP_0.
\tag{19}
\]
Equations (16)–(19) make the full outer integral in (5) smaller than (6), proving the target lower bound under precisely these hypotheses.

A tail already bounded on an inward circle \(r_N=e^{-N^{-K_0}}\), \(K_0>2\), can instead be filtered there directly: (4), now with negative \(x\), costs only \(e^{O(N^{2-K_0})}=1+o(1)\). Thus a bound \(e^{\mathcal E_N-\gamma HN+O_H(\log N)}\) on such an inward tail is also sufficient when \(\gamma H>2dP_0\). It must be part of an exact decomposition whose finitely many remaining terms have the asserted continuation; truncating unrelated chart pieces does not supply that identity.

In particular, neither (14)–(17) nor a fixed-radius continuation for finitely many external coordinates follows from the contour lemma. Boundary recombination, the sharp outward action, and the relation between the truncation parameter and the controlled tail remain substantive tasks for the continued-index construction.
