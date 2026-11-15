# Subgroup decomposition of the massive RR scalar space

The chiral gamma-traceless $SO(9)$ vector-spinor branches multiplicity-free under $\operatorname{Spin}(4)\times\operatorname{Spin}(5)$. Its six irreducible components give **six independent closed RR singlets**, not a unique scalar. Compact polynomial projectors isolate them using chiral subgroup Casimirs and the physical AdS reflection.

This decomposition explains how a product-invariant intrinsic background can have a large image outside the chosen RR scalar. Covariance alone does not imply closure on that one packet. It also distinguishes a sphere quadrupole component of a frame-dependent differential image from these six singlets.

## Chiral branching

Write $\operatorname{Spin}(4)=SU(2)_L\times SU(2)_R$ and denote a representation by $(d_L,d_R;d_S)$. The vector and spinor restrictions are

\[
9=(2,2;1)\oplus(1,1;5),
\qquad
16=(2,1;4)\oplus(1,2;4).
\tag{1}
\]

The gamma-traceless $128$ is the kernel of the equivariant gamma trace $9\otimes16\to16$. On the sphere factor, $5\otimes4=16\oplus4$. Therefore

\[
\boxed{
\begin{aligned}
128={}&(3,2;4)\oplus(2,3;4)\\
&\oplus(2,1;16)\oplus(1,2;16)\\
&\oplus(2,1;4)\oplus(1,2;4).
\end{aligned}}
\tag{2}
\]

The dimensions are respectively $24,24,32,32,8,8$. Before taking the gamma-trace kernel, each final eight-dimensional component occurs twice: once in the AdS-vector block and once in the sphere-vector block. The gamma trace removes one copy and leaves the other. The other four components are already gamma-traceless by their inequivalent subgroup types.

Each representation in (2) is real: its half-integer $SU(2)$ factor and pseudoreal sphere spin representation occur together. Each thus contributes one invariant to the product of left and right chiral spaces. Multiplicity-freeness implies that the closed invariant subspace has dimension six.

## Casimir normalization

Use anti-Hermitian spatial current matrices and

\[
C_A=-\sum_{1\leq a<b\leq4}(J^{ab})^2,
\qquad
C_S=-\sum_{5\leq s<t\leq9}(J^{st})^2.
\tag{3}
\]

This normalization gives Casimir $3$ on the $SO(4)$ vector and $4$ on the $SO(5)$ vector. For $SU(2)_L\times SU(2)_R$,

\[
C_A=2[j_L(j_L+1)+j_R(j_R+1)].
\tag{4}
\]

For $\operatorname{Spin}(5)$ with highest weight $\lambda=(\lambda_1,\lambda_2)$ and Weyl vector $(3/2,1/2)$,

\[
C_S=\lambda_1(\lambda_1+3)+\lambda_2(\lambda_2+1).
\tag{5}
\]

The sphere spinor $4$ has $\lambda=(1/2,1/2)$ and Casimir $5/2$. The vector-spinor $16$ has $\lambda=(3/2,1/2)$ and Casimir $15/2$.

Let $R$ be the chiral physical reflection of four AdS spatial directions, including its spin lift. Label $(2,1;4)$ so that $R=+1$ there. Then the complete data are

| Component | Dimension | $C_A$ | $C_S$ | $R$ |
| --- | ---: | ---: | ---: | ---: |
| $(3,2;4)$ | $24$ | $11/2$ | $5/2$ | $-1$ |
| $(2,3;4)$ | $24$ | $11/2$ | $5/2$ | $+1$ |
| $(2,1;16)$ | $32$ | $3/2$ | $15/2$ | $+1$ |
| $(1,2;16)$ | $32$ | $3/2$ | $15/2$ | $-1$ |
| $(2,1;4)$ | $8$ | $3/2$ | $5/2$ | $+1$ |
| $(1,2;4)$ | $8$ | $3/2$ | $5/2$ | $-1$ |

Reversing the spin-lift sign exchanges the two $R$ labels everywhere and changes no rank or closure criterion.

## Six finite projectors

Let $P$ now denote the complete chiral physical rank-$128$ projector in the chosen ambient coefficient representation. All Casimirs below are restricted to this image. Define

\[
E_A=\frac14\left(C_A-\frac32P\right),
\qquad
E_S=\frac15\left(C_S-\frac52P\right),
\qquad
E_0=P-E_A-E_S.
\tag{6}
\]

Their ranks are $48,64,16$, and they are mutually orthogonal idempotents by the joint spectrum above. The six required projectors are

\[
\boxed{\Pi_{A,\pm}=\frac12E_A(P\pm R),\quad
\Pi_{S,\pm}=\frac12E_S(P\pm R),\quad
\Pi_{0,\pm}=\frac12E_0(P\pm R).}
\tag{7}
\]

Their ranks are $24,24,32,32,8,8$. All matrices commute, and their sum is $P$.

These formulas work directly with existing coefficient-current matrices. In particular, they do not require guessing which spinor indices have been conjugated by the Dirac or charge-conjugation intertwiner. Build $C_A,C_S$ from those actual matrices. The matching reflection can be constructed as

\[
R=P\exp(\pi J^{12})\exp(\pi J^{34})P.
\tag{8}
\]

In the common Clifford coefficient convention of [rr-frame-kernel.md](rr-frame-kernel.md), (8) is the vector reflection $\operatorname{diag}(-1_4,+1_5)$ times the spin matrix $(\Gamma^{1234})^{\mathsf T}$. The exponential description fixes its relative sign and works equally on conjugate coefficient frames. Since the factors act on at most a $160$-dimensional chiral coefficient space, no dense closed-space operator is needed.

## Invariant image and scalar closure

Let $T$ be the unit reflected RR scalar written as a left-by-right coefficient matrix in canonical physical frames. It is maximally entangled on the two rank-$128$ spaces, so

\[
TT^\dagger=P_L/128,
\qquad T^\dagger T=P_R/128.
\tag{9}
\]

The six matrices

\[
\boxed{T_\alpha=\sqrt{\frac{128}{d_\alpha}}\,\Pi_{L,\alpha}T}
\tag{10}
\]

are an orthonormal basis of the invariant closed RR subspace. Using $T$ in (10) automatically supplies the correct right-frame intertwiner, including reflection and charge-conjugation conventions. It avoids making an independent transpose choice for the right projector.

A subgroup-invariant physical source $Y$ therefore has

\[
Y=\sum_{\alpha=1}^6y_\alpha T_\alpha,
\qquad
\|Y\|^2=\sum_\alpha|y_\alpha|^2,
\qquad
\langle T,Y\rangle
=\sum_\alpha\sqrt{d_\alpha/128}\,y_\alpha.
\tag{11}
\]

It closes on the selected scalar precisely when

\[
\boxed{y_\alpha=c\sqrt{d_\alpha/128}\quad\text{for all }\alpha,}
\tag{12}
\]

with one common $c$. Equivalently, $\sqrt{128/d_\alpha}\,y_\alpha$ is independent of $\alpha$. An invariant image can fail this condition even though it has no nontrivial subgroup representation. Its squared norm outside the selected scalar is

\[
\sum_\alpha|y_\alpha|^2-
\left|\sum_\alpha\sqrt{d_\alpha/128}\,y_\alpha\right|^2.
\tag{13}
\]

These norms concern the final physical projection, where the canonical kinetic pairing is positive. The ambient preimage-image pairing retained during differentiation is still indefinite; (11)–(13) must not be applied before the physical projection.

## Sphere quadrupole sector

A sphere-direction weight matrix in a quadratic boost operator decomposes into its trace and traceless symmetric part. Acting on the invariant $T$, the trace gives a singlet while the traceless part gives the $\operatorname{Spin}(5)$ representation $14$. For the axis singled out by the null split, its source has the form

\[
\left[(K_9)^2-\frac15\sum_{s=5}^9(K_s)^2\right]T.
\tag{14}
\]

It is a Spin$(4)$ singlet and a sphere quadrupole. A product-invariant intrinsic operator cannot cancel it. Such cancellation, if required by the completed physical scalar action, must involve other frame, coordinate, or interaction terms with the same tensor type.

With the closed total sphere Casimir $\mathcal C_S=-\sum_{s<t}(J_L^{st}+J_R^{st})^2$, the $14$ has eigenvalue $10$. On a source already shown to lie in $1\oplus14$,

\[
Y_{14}=\mathcal C_SY/10,\qquad Y_1=Y-Y_{14}.
\tag{15}
\]

Equation (15) is a projector on that source's representation support, not a universal projector on the whole closed string space.

For completeness, the full closed RR space has six copies of $(1,1;14)$. The relevant sphere tensor products are

\[
16\otimes4=5\oplus10\oplus14\oplus35,
\]

\[
16\otimes16
=1\oplus5\oplus2(10)\oplus14\oplus30\oplus35\oplus2(35')\oplus81.
\tag{16}
\]

For each of the two Spin$(4)$ spinor types, one $14$ comes from $16\otimes16$, and two come from $16\otimes4$ and $4\otimes16$. The $24$-dimensional chiral components do not contribute because $4\otimes4=1\oplus5\oplus10$. In the exchange-even closed subspace there are four copies: the sphere $14$ lies in $\Lambda^2(16)$, which combines with the antisymmetric $SU(2)$ singlet to give even exchange, and the two mixed products combine into one even copy per Spin$(4)$ chirality.

The dimensions in (16) are distinguished by their $B_2$ Dynkin labels in the companion script. No single-copy assumption is needed for (15) or for a nonzero quadrupole norm to obstruct scalar closure of an individual subtotal.

## Reproduction and scope

The script [rr-subgroup-decomposition.py](rr-subgroup-decomposition.py) checks the branching dimensions and Casimirs and uses exact Weyl-numerator arithmetic to decompose the sphere tensor products and locate the $14$ in $\Lambda^2(16)$. It does not repeat the Clifford boost or background calculations.

The six projectors reduce a computed invariant background image to six scalar coefficients. They do not assert that the completed string equation preserves the chosen RR scalar or that every separately chosen metric representative is manifestly product invariant. A nonzero result in (13) or (15) is a statement about the specified projected operator until the remaining quadratic terms and field dictionary have been combined.
