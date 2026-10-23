# Global symmetry and canonical blind interval

This note gives two algebraic results for the fixed gravitational comparison in the [specified question](../input/81-n4-sym-index-dressed-entropy.md). The first classifies every integral linear symmetry preserving its charge cone. The second computes the full multidimensional concave envelope exactly on the symmetric charge ray, proving an explicit interval which no canonical chemical potential can expose. Neither result supplies an exact-index coefficient asymptotic or a counterexample to the question.

The starting geometric facts are the cone description and continuity in [geometry.md](geometry.md), the sharp fixed-grading bound and symmetric formula in [entropy-bound.md](entropy-bound.md), and the radial nonconcavity in [small-charge.md](small-charge.md). The new conclusions here are the complete cone automorphism classification and the exact canonical blind interval, including anisotropic chemical potentials.

## Integral symmetry

Write the charge cone and its primitive generating rays as

\[
C=\{\alpha_i\ge0,\ \alpha_i+\alpha_4\ge0\ (i=1,2,3)\},
\qquad
e_1,e_2,e_3,e_4,w,
\qquad w=(1,1,1,-1).
\tag{1}
\]

These are exactly the five extreme rays. Indeed, for \(\alpha\in C\), setting \(t=\max(0,-\alpha_4)\) gives

\[
\alpha=\sum_{i=1}^3(\alpha_i-t)e_i+(\alpha_4+t)e_4+tw,
\]

with nonnegative coefficients. Each listed generator is extreme, as is seen by imposing its vanishing defining inequalities. The five primitive generators span the lattice and have the unique linear relation

\[
e_1+e_2+e_3=e_4+w.
\tag{2}
\]

Every \(M\in\operatorname{GL}(4,\mathbb Z)\) with \(M(C)=C\) must permute the five primitive ray generators. Invertibility over the integers rules out a nontrivial positive scaling of a primitive generator. The one-dimensional relation space forces the permutation to preserve the three-generator side and the two-generator side of (2): exchanging the sides would exchange sets of different cardinalities. Conversely, each permutation within these two sets is realized by an integral automorphism. Thus

\[
\boxed{\operatorname{Aut}_{\mathbb Z}(C)=S_3\times S_2.}
\tag{3}
\]

The \(S_3\) permutes the first three coordinates. The nontrivial \(S_2\) map is

\[
T(\alpha_1,\alpha_2,\alpha_3,\alpha_4)
=(\alpha_1+\alpha_4,\alpha_2+\alpha_4,\alpha_3+\alpha_4,-\alpha_4).
\tag{4}
\]

It fixes \(e_1,e_2,e_3\), exchanges \(e_4,w\), and is induced by exchanging the physical spins \(J_1,J_2\). The positive physical grading

\[
h(\alpha)=2(\alpha_1+\alpha_2+\alpha_3)+3\alpha_4
\tag{5}
\]

is invariant under the entire group: it equals 2 on the first three primitive generators and 3 on the last two.

The exact index has every symmetry in (3). Scalar-fugacity permutations are immediate. Substituting \(y\mapsto x_1x_2x_3/y\) exchanges \(p,q\), preserves the expansion chamber, and leaves the single-letter function invariant. Comparing Laurent coefficients therefore gives

\[
c_N(Ta)=c_N(a).
\tag{6}
\]

The gravitational sheet, entropy, and nonnegative dressing cone are invariant under the corresponding scalar and spin permutations. Consequently the comparison entropy has exactly the required symmetry under (3).

This excludes a proposed contradiction based on an additional **integral linear charge symmetry preserving the chamber cone**: every such symmetry already preserves the gravitational comparison. It does not exclude nonlinear identities, transformations involving analytic continuation to another expansion chamber, or identities which are not invertible integral changes of charge coordinates. The classification is a statement about the cone, not a classification of every identity of the meromorphic index.

## Symmetric formula

Let

\[
\alpha(a)=(a,a,a,0),\qquad S(a)=\widehat s_{\mathrm{dress}}(\alpha(a)),\qquad a\ge0,
\]

and extend the comparison to the vacuum by \(S(0)=0\). The results already proved in [entropy-bound.md](entropy-bound.md) are

\[
\widehat s_{\mathrm{dress}}(\alpha)\le S(h(\alpha)/6),
\qquad
a=\frac{z^2(z-1)}2,
\qquad
S(a)=\frac\pi2(z-1)^{3/2}\sqrt{3z+1},\quad z>1.
\tag{7}
\]

The fixed-grading bound is attained at \(\alpha(a)\), and only there. Define

\[
z_c=\frac{3+\sqrt{33}}6,\qquad
a_c=\frac{z_c}{3}=0.48580903591877944\ldots,
\qquad
\mu_c=\frac{\pi\sqrt{z_c+1}}{z_c^2}=6\tau_c,
\tag{8}
\]

where \(\tau_c=0.38642503824624796\ldots\). The identities \(a_c=z_c/3\) and the simplified numerator in \(\mu_c\) follow from \(3z_c^2-3z_c-2=0\). Direct differentiation shows that \(S(a)/a\) has its unique global maximum \(\mu_c\) at \(a_c\).

For the curvature needed below, differentiating (7) gives

\[
S'(a)=\frac{6\pi\sqrt{z-1}}{(3z-2)\sqrt{3z+1}},
\tag{9}
\]

and, since \(da/dz>0\),

\[
\operatorname{sgn}S''(a)
=\operatorname{sgn}(-9z^2+12z-1).
\tag{10}
\]

In particular \(S\) is strictly concave once \(z>(2+\sqrt3)/3\). Since \(z_c>(2+\sqrt3)/3\), it is strictly concave on \([a_c,\infty)\), and the ratio maximum implies \(S'(a_c)=S(a_c)/a_c=\mu_c\).

It follows that the least concave majorant of \(S\) on \([0,\infty)\) is exactly

\[
H(a)=
\begin{cases}
\mu_c a,&0\le a\le a_c,\\
S(a),&a\ge a_c.
\end{cases}
\tag{11}
\]

The first branch dominates \(S\) because \(\mu_c\) is its maximal entropy-to-charge ratio. The branches meet with equal derivatives, and the second branch is concave. Conversely, every concave majorant nonnegative at the vacuum must lie above the chord joining \((0,0)\) to \((a_c,S(a_c))\), and must lie above \(S\) after \(a_c\). This proves minimality.

## Full canonical envelope on the ray

Include the vacuum and define the gravitational canonical transform and its inverse by

\[
\Phi(\beta)=\sup_{\alpha\in\mathscr D\cup\{0\}}
\{\widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha\},
\qquad
S_{\mathrm{can}}(\alpha)=\inf_{\beta\in\mathbb R^4}
\{\Phi(\beta)+\beta\cdot\alpha\},
\tag{12}
\]

where \(\widehat s_{\mathrm{dress}}(0)=0\), and infinite values of \(\Phi\) are allowed. This inverse transform is a concave majorant of the comparison. Equation (7) and monotonicity of \(H\) show that

\[
\widehat s_{\mathrm{dress}}(\alpha)
\le H(h(\alpha)/6).
\tag{13}
\]

The right-hand side is a finite concave function of all four charges. It is the infimum of its supporting affine functions, which depend only on \(h\); each supporting affine function is also a majorant of the original entropy. Therefore

\[
S_{\mathrm{can}}(\alpha)\le H(h(\alpha)/6).
\tag{14}
\]

On the symmetric ray, concavity of \(S_{\mathrm{can}}\), its nonnegative vacuum value, and its majorization of \(S\) force it to lie above the one-dimensional least concave majorant (11). Combining this with (14) gives the exact result

\[
\boxed{
S_{\mathrm{can}}(a,a,a,0)=
\begin{cases}
6\tau_c a,&0\le a\le a_c,\\
\widehat s_{\mathrm{dress}}(a,a,a,0),&a\ge a_c.
\end{cases}}
\tag{15}
\]

Thus, for every fixed \(0<a<a_c\),

\[
S_{\mathrm{can}}(a,a,a,0)
>\widehat s_{\mathrm{dress}}(a,a,a,0).
\tag{16}
\]

This is an obstruction for **every** canonical chemical potential, including anisotropic ones. If a point in (16) maximized \(\widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha\) for some \(\beta\), the corresponding affine majorant would touch the entropy there, forcing equality with \(S_{\mathrm{can}}\), a contradiction.

Equation (15) also holds when the infimum in (12) is restricted to \(\beta\in\operatorname{int}C^*\), the convergent index-radius chamber: every support used for the upper bound has the form \(\beta=(H'(a)/6)(2,2,2,3)\), with strictly positive slope at every finite \(a\), including slope \(\tau_c\) on the linear interval.

The strict gap extends to an open neighborhood of every point in (16). Indeed, \(S_{\mathrm{can}}\) is finite on \(\mathscr D\), being bounded below by the positive finite comparison and above by (14), so its concavity makes it continuous there. The original comparison is continuous by [geometry.md](geometry.md).

At small charge the gap is parametrically large in relative terms:

\[
S(a)=2\sqrt2\pi a^{3/2}+O(a^2),
\qquad
\frac{S_{\mathrm{can}}(\alpha(a))}{S(a)}
\sim\frac{3\tau_c}{\sqrt2\pi}\,a^{-1/2}.
\tag{17}
\]

The issue is therefore more extensive than the possible loss of a narrow phase interface.

## Canonical transition

For the isotropic potential \(\beta=\tau(2,2,2,3)\), (7) gives the exact reduction

\[
\Phi(\tau(2,2,2,3))=\sup_{a\ge0}\{S(a)-6\tau a\}.
\tag{18}
\]

For \(\tau>\tau_c\), the vacuum is the unique maximizer. At \(\tau=\tau_c\), the maximizers are exactly the vacuum and \(\alpha(a_c)\). For \(0<\tau<\tau_c\), there is a unique maximizing \(a>a_c\), determined by \(S'(a)=6\tau\), because \(S\) is strictly concave on that branch and its derivative decreases to zero. The maximizing grading therefore jumps from zero to \(6a_c=2z_c\) at the threshold. This transition is a theorem about the specified gravitational variational function; it makes no assertion that the exact index has this canonical pressure.

## Consequence for the research question

The symmetry route yields no mismatch: the full integral cone automorphism group agrees on the index and gravitational sides. The canonical route yields a stronger obstruction to proof by global pressure alone: even complete knowledge of the gravitational canonical transform cannot recover the proposed microcanonical value on the explicit interval (16), or on open neighborhoods around it. A successful proof there must retain localized charge information. No concavity assumption has been imposed on the signed exact coefficient windows, and neither this nonconcavity nor the canonical gap refutes their proposed equality with the gravitational entropy.
