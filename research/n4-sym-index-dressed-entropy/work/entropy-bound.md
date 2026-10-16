# Geometric entropy bound and coefficient comparison

This note explores whether the prescribed algebraic sheet can exceed an independently justified upper bound on the index-coefficient envelope. It proves a sharp global geometric bound at fixed physical grading, including an exact equal-index-charge formula. No coefficient counterexample follows from the bounds obtained so far.

The [entry](../ENTRY.md) and [specified question](../input/81-n4-sym-index-dressed-entropy.md) fix the scope. The derivation below does not assume the proposed index asymptotic. The general dressing feasibility and attainment results used here are in [geometry.md](geometry.md).

## Fixed angular momentum

For a positive-entropy core, write

\[
Q=q_1+q_2+q_3,\qquad
K=q_1q_2+q_1q_3+q_2q_3,\qquad
T=q_1q_2q_3,
\qquad L=j_1+j_2.
\]

The pairwise inequalities imply \(Q,L\ge0\), while \(A>0\) implies \(K=A+L/2>0\). One has

\[
Q\ge\sqrt{3K},\qquad
T\le(K/3)^{3/2},\qquad
j_1j_2\le L^2/4.
\tag{1}
\]

The first inequality follows from \(Q^2-3K=\tfrac12\sum_{i<k}(q_i-q_k)^2\). If all electric charges are nonnegative, the second follows by applying arithmetic-geometric mean to their three pair products. If one electric charge is negative, its product \(T\) is nonpositive, so the second inequality remains true. This covers every allowed sign pattern because at most one component can be negative under the pairwise inequalities.

The sheet equation therefore gives

\[
\left(\sqrt{3(A+L/2)}+\tfrac12\right)A
\le \left(\frac{A+L/2}{3}\right)^{3/2}+\frac{L^2}{8}.
\tag{2}
\]

For fixed \(L>0\), define \(\Phi_L(A)\) as the left-hand side minus the right-hand side. It is negative at \(A=0\), tends to positive infinity, and is strictly increasing for \(A\ge0\):

\[
\Phi_L'(A)
=\frac{5\sqrt{A+L/2}}{2\sqrt3}
+\frac{\sqrt3 A}{2\sqrt{A+L/2}}+\frac12>0.
\tag{3}
\]

Consequently there is a unique positive root \(A_{\mathrm{eq}}(L)\), and every allowed core at total angular momentum \(L\) obeys

\[
A\le A_{\mathrm{eq}}(L).
\tag{4}
\]

Equality is attained by, and only by, equal electric charges and equal spins. To parameterize it, let \(z>1\) and put

\[
q=\frac{z^2-1}{4},\qquad
j=\frac{(z-1)^2(2z+1)}4,\qquad
L=2j,
\qquad
A_{\mathrm{eq}}=\frac{(z-1)^3(3z+1)}{16}.
\tag{5}
\]

These are exactly the regular equal-charge black holes. Both \(L\) and \(A_{\mathrm{eq}}\) increase strictly with \(z\). The case \(L=0\) has no positive-entropy core, as already shown in the geometry note.

Thus an allowed negative charge, unequal electric charges, or unequal spins cannot increase the maximum entropy at fixed total angular momentum.

## Fixed physical grading

Let

\[
h(\alpha)=2(\alpha_1+\alpha_2+\alpha_3)+3\alpha_4.
\]

For every feasible dressed core,

\[
2Q+3L=h(\pi(b))\le h(\alpha)=J,
\tag{6}
\]

because every nonnegative physical dressing component has positive grading. Also

\[
A=K-L/2\le Q^2/3-L/2
\le \frac{(J-3L)^2}{12}-\frac L2.
\tag{7}
\]

The right-hand side of (7) strictly decreases for \(0\le L\le J/3\), whereas \(A_{\mathrm{eq}}(L)\) strictly increases. Their unique intersection therefore bounds the maximum of their minimum. At the intersection, (5) gives \(Q=3q\) and \(J=6(q+j)\). It follows that

\[
\boxed{
\widehat s_{\mathrm{dress}}(\alpha)
\le S_{\mathrm{eq}}\bigl(h(\alpha)/6\bigr),
}
\tag{8}
\]

where \(S_{\mathrm{eq}}(a)\) is the entropy of the equal-charge core of index charge \((a,a,a,0)\). The bound is sharp, including the full dressing optimization:

\[
\boxed{
\widehat s_{\mathrm{dress}}(a,a,a,0)=S_{\mathrm{eq}}(a),
\qquad
a=\frac{z^2(z-1)}2,
\qquad
S_{\mathrm{eq}}(a)=\frac\pi2(z-1)^{3/2}\sqrt{3z+1}.
}
\tag{9}
\]

For a fixed positive grading \(J\), the bound (8) is strict away from \(\alpha=(J/6,J/6,J/6,0)\). Equality in the proof requires equality in all three inequalities (1), and hence the displayed equal-charge core. It also requires no dressing, since every nonzero nonnegative dressing has strictly positive grading.

This eliminates a possible geometric failure mechanism: asymmetric or negative-charge cores cannot produce entropy larger than the equal-charge core at the same total grading. It does not prove that their entropy lies below every sharper, charge-dependent coefficient bound.

A negative component of a core also gives no immediate index-support contradiction. Every positive core has \(\min_i q_i+\min_k j_k>0\), so one can choose

\[
-\min_i q_i\le u\le\min_k j_k.
\]

The representative \((q_1+u,q_2+u,q_3+u,j_1-u,j_2-u)\) has all five components nonnegative and the same projected index charge. It need not remain on the black-hole sheet; the point is only that the quotient charge has no forced negative physical representative or support-cone obstruction.

## Canonical threshold

The exact maximal ratio of gravitational entropy to grading follows from (8) and (9):

\[
\tau_*=\sup_{\alpha\in\mathscr D}
\frac{\widehat s_{\mathrm{dress}}(\alpha)}{h(\alpha)}
=\max_{z>1}\frac\pi6
\frac{\sqrt{(z-1)(3z+1)}}{z^2}.
\tag{10}
\]

Differentiation gives the unique maximizing parameter

\[
z_*=\frac{3+\sqrt{33}}6,
\qquad
\tau_*=0.38642503824624796\ldots.
\tag{11}
\]

The corresponding equal index charge is \(a_*=0.48580903591877944\ldots\), its grading is \(2.9148542155126766\ldots\), and its entropy is \(1.1263726517117232\ldots\).

Thus a rigorously vanishing canonical upper pressure at physical fugacity radii

\[
x_1=x_2=x_3=e^{-2\tau},\qquad |p|=|q|=e^{-3\tau}
\]

with some \(\tau<\tau_*\) would immediately contradict the proposed equality: it would imply \(s_+(\alpha)\le\tau h(\alpha)\) at a point violating that inequality geometrically. This is a concrete falsification criterion. The eigenvalue-energy upper bound in [canonical-bound.md](canonical-bound.md) does not satisfy its premise: an explicit phase choice gives positive energy throughout \(0<\tau\le\log(3/2)>\tau_*\). Thus this particular zero-pressure route is analytically excluded. No contradiction is claimed.

## Large grading comparison

From (9),

\[
S_{\mathrm{eq}}(J/6)
=\frac{\pi}{2\,3^{1/6}}J^{2/3}+O(J^{1/3})
\quad(J\to\infty).
\tag{12}
\]

The improved boson/fermion Fock-space majorant in [entropy-bound-scan.md](entropy-bound-scan.md) gives, at the same physical radii, a canonical upper function with

\[
H_{\mathrm{BF}}(\tau)
=\frac{7\zeta(3)}{12\tau^2}+o(\tau^{-2}).
\]

Optimizing \(\tau J+H_{\mathrm{BF}}(\tau)\) at large \(J\) gives coefficient

\[
3\left(\frac{7\zeta(3)}{48}\right)^{1/3}J^{2/3}.
\tag{13}
\]

The ratio of the upper-bound coefficient (13) to the sharp geometric coefficient (12) is

\[
\left(\frac{63\sqrt3\,\zeta(3)}{2\pi^3}\right)^{1/3}
=1.2836566153884692\ldots>1.
\tag{14}
\]

Therefore the physically graded Fock-space majorant leaves a finite leading gap even at the largest possible gravitational entropy. Its leading large-grading behavior cannot refute the equality. The stronger all-ray analysis in [entropy-bound-scaling.md](entropy-bound-scaling.md) treats asymmetric index charges and optimizes the Fock majorant over separate fugacity radii; it obtains the same leading ratio.

All limits in this section scale the intensive comparison charge after the gravitational function or coefficient upper function has been defined. They are not a replacement for the problem's large-rank limit at fixed intensive charge. The unresolved task remains a strict coefficient upper bound below the geometric answer at one fixed point, or a coefficient asymptotic establishing equality.
