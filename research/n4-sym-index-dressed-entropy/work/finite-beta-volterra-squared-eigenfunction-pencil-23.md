# An exact squared-eigenfunction construction of a theta pencil

Date: 2026-10-22. Batch 23. A degree-three theta eigen-section of the Volterra difference operator produces an exact Bethe pencil by a finite residue construction. Its two Casoratians factor as a translated product and a square. This proves the finite-nome implication from an eigen-section to the complete cubic pencil identity, without a truncation in the pencil parameter.

The remaining identification is specific: the actual retained mass kernel must be shown to arise from such an eigen-section with the required squared Bloch character. No converse from an arbitrary linearized Bethe kernel is proved here. The deductions await independent review.

## Volterra interface

In additive coordinates let the elliptic periods be \(1,\tau_0\), and let the flavor step be \(\eta\). Write \(\rho_h(z)=\rho(z+h\eta)\). For a degree-three theta section \(\rho\), the associated difference coefficient is

$$
c(z)=\frac{\rho_1(z)\rho_{-2}(z)}{\rho(z)\rho_{-1}(z)}.
\tag{1}
$$

The Bethe locus in the present problem is the locus equation \(6.6\) in [Zabrodin, *Finite-gap difference operators with elliptic coefficients and their spectral curves*](https://arxiv.org/html/math/9910097). The same paper gives the difference equation \(\psi_1+c\psi_{-1}=E\psi\), the Volterra flow, and a finite double-Bloch ansatz at the difference Lamé configuration. For three zeros of \(\rho\), the relevant Lamé label is \(\ell=2\), with boundary configuration proportional to \(\theta_1(z+\eta)\theta_1(z)\theta_1(z-\eta)\). These references identify an actual integrable system; they do not identify the particular physical soft kernel with its eigenfunction.

If \(R(z)=\rho(z)\psi(z+\eta)\), equation (1) gives the equivalent theta-section equation

$$
\boxed{
\rho(z)R(z+\eta)+\rho(z+2\eta)R(z-\eta)
=E\rho(z+\eta)R(z).
}
\tag{2}
$$

The construction below uses (2) directly.

## Exact pencil lemma

Assume the following on an elliptic curve.

* The degree-three theta section \(\rho\) has simple zeros \(z_i\), and its divisor is disjoint from its translates by \(\pm\eta\). The construction is initially made on this ordinary region.
* \(R\) is a nonzero holomorphic degree-three theta section, possibly with a different flat characteristic, satisfying (2).
* The double-Bloch character of the function

  $$
  \delta(z)=\frac{R(z)R(z-\eta)}{\rho(z)\rho(z+\eta)}
  \tag{3}
  $$

  defines a nontrivial holomorphic degree-zero line on the elliptic curve.

There is a unique meromorphic section \(\phi\) of that flat line, with poles only at the \(z_i\), whose residues are

$$
\operatorname{res}_{z_i}\phi
=\frac{R(z_i)R(z_i-\eta)}{\rho'(z_i)\rho(z_i+\eta)}.
\tag{4}
$$

It satisfies the exact identities

$$
\boxed{
\phi(z)-\phi(z+\eta)=\delta(z),
}
\tag{5}
$$
$$
\boxed{
\phi(z)-\phi(z+2\eta)
=E\frac{R(z)^2}{\rho(z)\rho(z+2\eta)}.
}
\tag{6}
$$

Consequently \(g=\rho\phi\) is a holomorphic degree-three theta section. Define the two Casoratians in the full Bloch gauge by

$$
J_h(z)=g(z)\rho(z+h\eta)-\rho(z)g(z+h\eta).
\tag{7}
$$

Then

$$
\boxed{
J_1(z)=R(z)R(z-\eta),\qquad
J_2(z)=E R(z)^2.
}
\tag{8}
$$

In particular,

$$
\boxed{
J_2(z)J_{-1}(z)^2+J_{-2}(z)J_1(z)^2\equiv0.
}
\tag{9}
$$

These statements hold at finite nome. Their proof involves no asymptotic approximation and no assumption that a mass kernel integrates.

## Proof by residues

For a nontrivial degree-zero line \(L\), one has \(H^0(L)=H^1(L)=0\). The principal-part map for \(L(\sum z_i)\) is therefore an isomorphism onto the three prescribed simple-pole coefficients. This proves existence and uniqueness of \(\phi\) in (4). Equivalently, one may use three translated Kronecker functions with the stated character.

The poles of \(\delta\) lie at the zeros of \(\rho\) and at \(z_i-\eta\). The first group agrees with the principal parts of \(\phi\). At the second group,

$$
\operatorname{res}_{z_i-\eta}\delta
=\frac{R(z_i-\eta)R(z_i-2\eta)}{\rho(z_i-\eta)\rho'(z_i)}.
\tag{10}
$$

Evaluate (2) at \(z_i-\eta\). Since \(\rho(z_i)=0\), it gives

$$
\rho(z_i-\eta)R(z_i)+\rho(z_i+\eta)R(z_i-2\eta)=0.
\tag{11}
$$

Equations (4), (10), and (11) show that the second group of residues is the negative of the residues of \(\phi(z+\eta)\). Thus

$$
\delta(z)-\phi(z)+\phi(z+\eta)
\tag{12}
$$

has no poles. It is a holomorphic section of the same nontrivial flat line, so it vanishes. This proves (5).

Adding (5) at \(z\) and \(z+\eta\), then applying (2), yields

$$
\begin{aligned}
\delta(z)+\delta(z+\eta)
&=\frac{R(z)}{\rho(z+\eta)}
\left[\frac{R(z-\eta)}{\rho(z)}+
\frac{R(z+\eta)}{\rho(z+2\eta)}\right]\\
&=E\frac{R(z)^2}{\rho(z)\rho(z+2\eta)}.
\end{aligned}
\tag{13}
$$

This proves (6) and (8). Finally \(J_{-h}(z)=-J_h(z-h\eta)\), so the two terms in (9) are opposite copies of

$$
E R(z)^2R(z-\eta)^2R(z-2\eta)^2.
\tag{14}
$$

This proves the complete identity.

## Return to the physical Bloch frame

The retained character is usually written in multiplicative coordinates as

$$
Q_1(x)=x^j f_1(X),\qquad X=x^d,
\qquad Q_0(x)=f_0(X),
$$
$$
A=b^d,\qquad B=b^j,\qquad Z=p_0^j.
\tag{15}
$$

The exponential factor \(x^j\) must be retained when applying the additive lemma. If it is removed from the displayed theta sections, the Casoratians become

$$
H_h(X)=f_1(X)f_0(A^hX)-B^h f_0(X)f_1(A^hX).
\tag{16}
$$

Ungauging (8) changes only its constant factors. It gives

$$
H_1(X)=c_1\mathcal R_3(X)\mathcal R_3(X/A),\qquad
H_2(X)=c_2\mathcal R_3(X)^2,
\tag{17}
$$

where \(\mathcal R_3\) is a degree-three theta section with the required square-root characteristic. Equation (9) becomes precisely

$$
H_2H_{-1}^2+H_{-2}H_1^2\equiv0.
\tag{18}
$$

The constants in (17) need not be independently normalized: both terms in the corresponding shifted identity contain the same product \(c_2c_1^2\). The spectral character, however, cannot be discarded.

The interpolation in (4) is concrete. Once the exponential gauge is removed, it is a Kronecker sum with poles at the roots \(Y_i\) of \(f_0\). Multiplying that sum by \(f_0\) gives

$$
f_1(X)=C\sum_i w_i\,
\theta(ZX/Y_i;P)\prod_{j\ne i}\theta(X/Y_j;P),
\tag{19}
$$

with \(w_i\) fixed by (4), and \(C\) the common Kronecker normalization. This has exactly the interpolation shape of the actual Fourier root displacement. Thus matching the actual vector \(v_i/q_i^j\) to the residues (4), up to a common scale, is sufficient to identify the actual pencil.

## Why the Casoratian identity gives the complete pencil

For this implication, assume that the pulled-back sections \(Q_0,Q_1\) have no common zero. This holds when all residues in (4) are nonzero. The Casoratian identity alone does not check a fixed common factor of the two sections.

Let \(Q_\varepsilon=Q_0+\varepsilon Q_1\), and suppose a simple root \(x\) satisfies \(Q_\varepsilon(x)=0\), with \(Q_0(x)Q_1(x)\ne0\). Substituting \(\varepsilon=-Q_0(x)/Q_1(x)\) in the cubic Bethe numerator expresses its value as a nonzero common factor times the left side of (18). Therefore (18) makes every such root an exact Bethe root.

The resulting section divisibility extends to the full theta identity by holomorphy. Degenerate pencil parameters are included in its algebraic closure; ordinary physical equivalence still requires the usual avoidance of the chiral divisor and the complete source transport. A pair with a common factor can also be included when it is obtained by a proved parameter continuation of these complete identities. This argument proves all powers of \(\varepsilon\) simultaneously. It does not merely kill the first locking coefficient.

## Explicit square-character map

Put \(A=e^{2\pi i\eta}\), \(P=e^{2\pi i\tau_0}\), and \(U=e^{2\pi i\zeta}\). An eigenfunction in the Lamé Bloch frame has characters

$$
\psi(z+1)=K^{1/\eta}\psi(z),\qquad
\psi(z+\tau_0)=K^{\tau_0/\eta}U^{-1}\psi(z).
\tag{20}
$$

Since \(\rho\) has degree three, the ratio \(\rho(z-\eta)/\rho(z+\eta)\) has characters \(1,A^6\). With \(R=\rho\psi_1\), equation (3) is

$$
\delta(z)=\frac{\rho(z-\eta)}{\rho(z+\eta)}
\psi(z)\psi(z+\eta).
\tag{21}
$$

Thus the physical Bloch characters \(B^{1/\eta}, B^{\tau_0/\eta}Z^{-1}\) agree with those of \(\delta\) when

$$
\boxed{K^2=B,\qquad U^2=A^6Z.}
\tag{22}
$$

The four square-root line choices can be represented explicitly as

$$
(U,K^2)=(\pm A^3\sqrt Z,B),\qquad
(U,K^2)=(\pm A^3\sqrt{PZ},AB).
\tag{23}
$$

For the second pair the shift \(\zeta\mapsto\zeta+\tau_0/2\) contributes \(P^{-1}\) to the squared \(\tau_0\)-character; replacing \(K^2\) by \(AB\) contributes precisely \(P\), while its period-one contribution is \(e^{2\pi i}=1\). This verifies (23) without dropping the exponential gauge.

For \(\ell=2\), equation \(5.6\) of the cited paper gives the projected spectral equation

$$
\mathscr S(\zeta,\lambda)
=\theta_1(\zeta)\lambda^3
-[3]\theta_1(\zeta-2\eta)\lambda^2
+[3]\theta_1(\zeta-4\eta)\lambda
-\theta_1(\zeta-6\eta)=0,
$$
$$
\lambda=K^2,\qquad [3]=\frac{\theta_1(3\eta)}{\theta_1(\eta)}.
\tag{24}
$$

After removing its common nonzero nodal theta factor, its \(P\to0\) limit is

$$
\mathscr S_0(U,\lambda)
=(\lambda-1)\left[
(\lambda-A)(\lambda-A^2)
-U(\lambda-A^{-1})(\lambda-A^{-2})
\right].
\tag{25}
$$

Substitution of the first two choices in (23) gives the product

$$
(B-1)^2\left[
(B-A)^2(B-A^2)^2
-Z(AB-1)^2(A^2B-1)^2
\right].
\tag{26}
$$

For the last two choices, \(U\to0\), \(\lambda=AB\), and their product is

$$
A^4(B-1)^2(B-A)^2(AB-1)^2.
\tag{27}
$$

Equations (26)--(27) reproduce every \(B\)-dependent factor of the exact nodal degree-twelve mass coefficient in [the wall regulator calculation]\(finite-beta-cyclic-wall-regulator.md\), up to its displayed denominator and a nonzero common factor. In particular the dangerous nodal mass surface is the first spectral pair, rather than an unrelated matching of degrees.

## Holomorphic transport along an ordinary packet curve

The weighted eigen-section can be transported without introducing a pole at a moving packet root. This calculation was supplied by the parent cyclic-trace task and is included here with its pole cancellation.

Set

$$
\widetilde c(z)=c(z+\eta)
=\frac{\rho_2(z)\rho_{-1}(z)}{\rho_1(z)\rho(z)},
\qquad \psi(z)=R(z)/\rho(z).
\tag{28}
$$

Equation (2) is \(\psi_1+\widetilde c\psi_{-1}=E\psi\). Let the zeros of \(\rho\) evolve by the Volterra flow, and use its Lax equation

$$
\partial_t\widetilde c
=-\widetilde c(\widetilde c_1-\widetilde c_{-1}),
\qquad
\partial_t\psi=\widetilde c\widetilde c_{-1}\psi_{-2}.
\tag{29}
$$

Indeed, for \(L=T+\widetilde cT^{-1}\) and \(A=\widetilde c\widetilde c_{-1}T^{-2}\), direct multiplication gives \(\partial_tL=[A,L]\). The \(T^{-3}\) terms cancel, and the \(T^{-1}\) coefficient is precisely (29). Hence the eigenvalue and the eigen-equation are preserved.

The induced equation for \(R\) is

$$
\boxed{
\partial_tR
=\frac{(\partial_t\rho)R+\rho_2R_{-2}}{\rho}.
}
\tag{30}
$$

Let \(z_i(t)\) be an ordinary simple zero of \(\rho\), and write \(v_i=\dot z_i\). Comparing residues in the Volterra equation, using the Bethe locus relation, gives

$$
v_i=-\operatorname{res}_{z_i}\widetilde c
=-\frac{\rho_2(z_i)\rho_{-1}(z_i)}{\rho_1(z_i)\rho'(z_i)}.
\tag{31}
$$

Equation (11) gives

$$
\rho_2(z_i)R_{-2}(z_i)=v_i\rho'(z_i)R(z_i),
\tag{32}
$$

whereas differentiating \(\rho(z_i(t),t)=0\) gives

$$
(\partial_t\rho)(z_i)=-v_i\rho'(z_i).
\tag{33}
$$

Thus the numerator of (30) vanishes at each zero of its denominator. The right side is holomorphic and has the required degree-three theta transformation law. If the determinant characteristic moves, this is a connection on the corresponding degree-three section bundle; fixing the center by translation only adds a regular translation derivative. The relative Bloch character of \(R/\rho\) stays fixed.

Consequently (30) is a finite-dimensional linear differential equation for the eigen-section on every ordinary parameter chart. It preserves nonzero solutions and (2), and permits analytic continuation along an ordinary segment of the connected packet curve. The Lamé boundary point itself is outside this ordinary pole calculation. Starting the transport there requires either the finite-gap deformation construction or a resolved local time chart. The ordinary transport does not replace that initial existence statement.

## Remaining spectral matching

The lemma supplies an actual finite-theta mechanism for the observed pencil, but its hypothesis (2) must still be verified for the chosen mass kernel. Differentiating an exact pencil gives a mass kernel; the reverse implication does not follow from that differentiation.

One possible exact matching uses the \(\ell=2\) Bloch spectral curve. In the Lamé boundary chart, the two-pole eigenfunction ansatz has fixed size. The degree-three eigen-section \(R\) is obtained by multiplying that eigenfunction by the translated \(\rho\), as in (2). The character of (3) is the square of the eigenfunction character, with the explicit translate character of \(\rho_{-1}/\rho_1\). This is the source of the square-root characteristic in (17).

The actual cleared mass coefficient is Laurent polynomial in \(B\) with exponents from \(-6\) to (6). A promising comparison is its expression as the norm of (24) over the four choices (23). The norm has degree twelve, and its complete nodal factorization agrees by (26)--(27). This is a concrete finite-theta identity to prove, not a completed factorization.

An alternative is to compute the residues (4) in the finite \(\ell=2\) eigenfunction frame, show that their vector is annihilated by the exact three-by-three Fourier block, and compare its one-dimensional kernel at a simple crossing. Either route must retain the full finite-nome theta functions and the physical Bloch phase. Once this identification is made, (5)--(18) finish the exact pencil proof without any additional high-order root expansion.

For a dangerous crossing with the simple-root and polynomial-margin hypotheses already proved in the quartic note, an even more local comparison may suffice. The appropriate first-pair spectral equation in (23) has the same simple nodal root. If a nonzero eigen-section is available at an ordinary point of the relevant Lamé deformation, equations (30)--(33) transport it holomorphically to the actual packet point. The forward lemma gives an actual mass zero at the nearby finite-nome spectral root. Uniqueness of the corresponding actual mass zero then identifies the two crossings exactly. This avoids proving a global norm identity, but it still requires initial eigen-section existence on the stated connected component, the ordinary continuation, and the character comparison (22).
