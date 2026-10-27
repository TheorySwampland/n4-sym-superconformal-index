# Exact obstruction to optimizing the positive-part Haar envelope

Date: 2026-10-27. Batch 64, baseline 74733d0. The complete original-window upper envelope from [batch 63](scalar-haar-physical-coefficient-transfer-63.md) cannot settle the benchmark by sharper fugacity-phase optimization alone. An explicit balanced physical phase family proves that the exact envelope itself has infimum greater than 7.28537149, above the proposed entropy 6.08366801. This is a lower bound on an upper-bounding expression, not a lower bound on the index or its coefficients.

## Exact physical family

The coefficient transfer has the proved form

\[
\lim_{\epsilon\downarrow0}\limsup_N L_{N,\epsilon}(\alpha)
\le \inf_{0<t<1}\{-\eta_*\log t+C(t)\},
\qquad
C(t)=\sup_{\text{physical phases}}
\sum_{m\ge1}\frac{[\operatorname{Re}f_m-1]_+}{m},
\tag{1}
\]

where \(\eta_*=\sum_{i=1}^3\alpha_i+\alpha_4-\max_i\alpha_i\), \(|x|=1\), \(|u|=|v|=|p|=|q|=t\), and \(pq=xuv\). All phases in this supremum are the original four physical phases. The bound includes the entire source, every scalar boundary degree, and the SU quotient before the estimate defining \(C\).

For every \(0<t<1\), choose

\[
u=v=-it,\qquad
p=q=it\frac{1-it}{1+it},\qquad
x=\left(\frac{1-it}{1+it}\right)^2.
\tag{2}
\]

Since \(|1-it|=|1+it|\), these parameters have exactly the required moduli. Moreover, \(pq=-t^2x=xuv\). They are a permissible point in the actual shared-phase supremum; no independent choice of different Adams-mode phases is used.

The elementary identities

\[
1-x=\frac{4it}{(1+it)^2},\qquad
1-p=1-q=\frac{1-t^2}{1+it},\qquad
1-u=1-v=1+it
\tag{3}
\]

give the exact complete first source mode

\[
f_1-1
=-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}
=\frac{8t^2}{(1-t^2)^2}-\frac{4it}{1-t^2}.
\tag{4}
\]

Its real part is strictly positive. Every other term in \(C\) is nonnegative. Therefore

\[
\boxed{C(t)\ge\frac{8t^2}{(1-t^2)^2}\quad(0<t<1).}
\tag{5}
\]

This proves an obstruction for the exact phase supremum, not merely for the separated one-mode majorant \(\mathcal B(t)\) used in the earlier numerical upper bound. Optimizing the phase coupling between modes cannot remove (5).

## Benchmark floor

At \(\alpha=(5,3,3,0)\), the coefficient budget is \(\eta_*=6\). Put \(s=t^2\). Equations (1) and (5) imply a lower bound on the right-hand side of (1):

\[
\inf_{0<t<1}\{-6\log t+C(t)\}
\ge\min_{0<s<1}F(s),
\qquad
F(s)=-3\log s+\frac{8s}{(1-s)^2}.
\tag{6}
\]

The minimum is unique. Indeed, \(F\) tends to \(+\infty\) at both endpoints, and

\[
F'(s)=\frac{h(s)}{s(1-s)^3},\qquad
h(s)=3s^3-s^2+17s-3,
\qquad
h'(s)=9s^2-2s+17>0.
\tag{7}
\]

Since \(h(0)=-3\) and \(h(1)=16\), there is exactly one root \(s_*\) in \((0,1)\). Thus

\[
\boxed{
\inf_{0<t<1}\{-6\log t+C(t)\}
\ge F(s_*)>7.28537149
>\frac{\pi\sqrt{15}}2.
}
\tag{8}
\]

The new [192-bit certificate](scalar-haar-envelope-obstruction-64.py), with [saved output](scalar-haar-envelope-obstruction-64.json), encloses the root between the exact decimals \(0.17733632129767128\) and \(0.17733632129767131\), certifies the endpoint signs, and evaluates \(F\) on that whole interval. Its central value is approximately \(7.285371493923654\). The gravitational comparison is approximately \(6.083668013960418\). No phase search or numerical optimizer is part of this proof.

For a general positive coefficient budget \(\eta\), the same family gives

\[
\inf_{0<t<1}\{-\eta\log t+C(t)\}
\ge\min_{0<s<1}
\left\{-\frac\eta2\log s+\frac{8s}{(1-s)^2}\right\},
\qquad
16s_\eta(1+s_\eta)=\eta(1-s_\eta)^3.
\tag{9}
\]

The right-hand minimum is again unique: the left side of the final equation increases from zero, while the right side decreases to zero.

## Consequence for the research route

The existing original-window upper bound 8.133312 remains valid. Its exact underlying positive-part envelope lies above the benchmark prediction even after perfect phase optimization. A sharper numerical evaluation of that same envelope can improve its constant but cannot prove the desired benchmark equality or a separated upper rate below gravity.

The loss to address is earlier: the transfer bounds each positive source mode using \(|\operatorname{Tr}U^m|^2\le N^2\) and discards negative modes. The actual joint eigenvalue-moment constraints, a contour deformation, a different coefficient-transfer inequality, or signed integration can produce a stronger bound. The present phase family supplies no eigenvalue measure attaining every positive-mode maximum and no noncancellation statement. In particular, (8) does not imply any lower bound on the exact index or on \(L_{N,\epsilon}\).
