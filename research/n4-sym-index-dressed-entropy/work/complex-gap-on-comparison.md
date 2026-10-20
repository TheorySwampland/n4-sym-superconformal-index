# Exact scope of the \(O(3)\) theta-function analogy

The local two-cut collision in the full-kernel gap problem is exactly an \(O(3)\) reflection subsystem. The complete three-component continuation problem is not the \(O(3)\) problem solved by Eynard and Kristjansen. A parabolic continuation in the full system gives a simple obstruction to identifying the two local systems, including after a finite algebraic pullback and an invertible single-valued gauge. This distinction leaves open a different isomonodromic or automorphic solution.

The calculation uses the explicit matrices in [complex-gap-modular-invariant.md](complex-gap-modular-invariant.md). It does not assume that the projective factors are upper-half-plane periods; their separate obstruction is recorded in [complex-gap-period-obstruction.md](complex-gap-period-obstruction.md).

## Primary-source input

Eynard and Kristjansen's [hep-th/9512052, version 2](https://arxiv.org/pdf/hep-th/9512052) treats a scalar function with one positive cut and its reflected argument. Their homogeneous equation (2.10) is

$$
G(p+i0)+G(p-i0)+nG(-p)=0.
$$

They set \(n=2\cos(\pi\nu)\). Equations (3.1) and (3.16)–(3.20) reduce the problem to a theta-function quotient on an elliptic coordinate, with multipliers \(e^{\mp i(1-\nu)\pi}\) and \(1\) along the two period directions. The analytic normalization and endpoint class are part of that problem. The paper's treatment includes \(|n|>2\); the issue below is therefore not the value \(n=3\) itself.

## Reflection representation

Apply the displayed homogeneous equation to

$$
g(p)=
\begin{pmatrix}G(p)\\G(-p)\end{pmatrix}.
$$

Across the positive and negative cuts, respectively, its continuation matrices are

$$
R_+=
\begin{pmatrix}-1&-n\\0&1\end{pmatrix},
\qquad
R_-=
\begin{pmatrix}1&0\\-n&-1\end{pmatrix}.
$$

Both square to the identity. Their product is

$$
L=R_+R_-=
\begin{pmatrix}n^2-1&n\\-n&-1\end{pmatrix},
\qquad
\det L=1,\qquad \operatorname{tr}L=n^2-2.
$$

Every reduced word in the two involutions is \(L^m\) or \(R_+L^m\). In particular, the entire continuation group is dihedral. At \(n=3\),

$$
\operatorname{spec}L=
\left\{
\frac{7+3\sqrt5}{2},
\frac{7-3\sqrt5}{2}
\right\}.
$$

Every nontrivial \(L^m\) is diagonalizable and hyperbolic. Every word \(R_+L^m\) is an involution. There is no nonidentity unipotent or projective parabolic element.

This can also be seen from the elliptic multipliers. Write

$$
\gamma=\operatorname{arcosh}\frac32,\qquad
\nu=\frac{i\gamma}{\pi}.
$$

The two multipliers are \(-e^{\pm\gamma}\), up to their labeling, and their squares are precisely the eigenvalues displayed above. This is the exact hyperbolic exponent match.

## The collision subsystem agrees

For the full gap problem, the three jumps are

$$
J_0=
\begin{pmatrix}
-1&3&-3\\0&1&0\\0&0&1
\end{pmatrix},
\quad
J_1=
\begin{pmatrix}
1&0&0\\3&-1&3\\0&0&1
\end{pmatrix},
\quad
J_2=
\begin{pmatrix}
1&0&0\\0&1&0\\-3&3&-1
\end{pmatrix}.
$$

The plane \(V_{01}=\operatorname{span}(e_0,e_1)\) is invariant under \(J_0,J_1\). On this plane their restrictions are

$$
J_0|_{V_{01}}=
\begin{pmatrix}-1&3\\0&1\end{pmatrix},
\qquad
J_1|_{V_{01}}=
\begin{pmatrix}1&0\\3&-1\end{pmatrix}.
$$

Conjugating both by \(\operatorname{diag}(1,-1)\) gives \(R_+,R_-\) at \(n=3\). The complementary fixed line is

$$
\mathbb C(-3,3,5)^{\mathsf T}.
$$

Thus the pair \((J_0,J_1)\) is exactly the direct sum of the two-dimensional \(O(3)\) reflection representation and a trivial line. In particular the collision spectrum is

$$
\operatorname{spec}(J_0J_1)=
\left\{
1,\frac{7+3\sqrt5}{2},\frac{7-3\sqrt5}{2}
\right\}.
$$

No limiting or numerical identification was used. The same statement holds for either other pair after the cyclic symmetry.

## The third jump prevents the extension

The third jump sends

$$
J_2e_0=e_0-3e_2,
\qquad
J_2(-3,3,5)^{\mathsf T}=(-3,3,13)^{\mathsf T}.
$$

It preserves neither the collision plane nor its complementary fixed line. More strongly, the full triple is irreducible. To see this, note that each \(J_j-I\) has image \(\mathbb C e_j\). A nonzero common invariant subspace either contains one \(e_j\), in which case the nonzero off-diagonal entries of the other reflections force it to contain all three, or every vector in it is fixed by all three. The latter possibility is zero because the three fixed-plane equations have no nonzero common solution.

The constant cyclic continuation is

$$
P=
\begin{pmatrix}
0&1&0\\0&0&1\\-1&0&0
\end{pmatrix}.
$$

In the modular gauge of the invariant note, the word \(J_0P\) is conjugate to

$$
U=
\begin{pmatrix}
1&2&1\\0&1&1\\0&0&1
\end{pmatrix}.
$$

This is a nonidentity unipotent with one Jordan block of length three. For every nonzero integer \(m\),

$$
U^m=
\begin{pmatrix}
1&2m&m^2\\0&1&m\\0&0&1
\end{pmatrix}
$$

is still a nonidentity unipotent. Such a word cannot occur in the \(O(3)\) dihedral representation, its direct sum with a trivial line, or a constant conjugate of either.

The same distinction is already visible in the inverse moment system: its logarithmic translation is a nontrivial unipotent, while its projective jump and translation generate the modular group. The mismatch therefore does not depend on treating the forward rotation merely as a change of coordinates.

## Scope under change of variable

An invertible single-valued meromorphic gauge conjugates monodromy and cannot remove the nontrivial unipotent. A finite algebraic pullback restricts the original monodromy to a subgroup of finite index after branch values are included among the punctures. Some positive power of any given loop belongs to that subgroup. Hence some \(U^m\), \(m\ne0\), remains in the pulled-back continuation group.

By contrast, a pullback of the \(O(3)\) reflection problem still has its monodromy in the same dihedral group, which contains no such element. Thus these operations cannot identify the complete gap local system with the ordinary two-cut \(O(3)\) theta-function problem.

This argument concerns invertible equivalence of the full local systems. It does not exclude a construction using several coupled auxiliary problems, an infinite cover, an additional nontrivial local system, or a distinct Painlevé representation. It also does not say that theta functions can never appear in an eventual answer.

## Consequence for the gap problem

The \(O(3)\) solution correctly explains the two-reflection collision exponent and can serve as a local model. Its scalar theta quotient does not supply the missing third-cut compatibility, the logarithmic tail monodromy, or the physical occupied contour. Importing its endpoint equation directly would discard continuation data that are present in the exact full-kernel problem.

An isomonodromic route must instead realize the full modular representation, retain the normalized moment section that determines \(B(a)\), and prove the correspondence between its deformation parameter and the gap endpoint. The group comparison gives no soft-point location and no signed-coefficient asymptotic.
