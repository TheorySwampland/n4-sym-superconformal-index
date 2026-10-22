# Contact divisor and first flavor unfolding of an actual pencil

Date: 2026-10-22. Batch 24. An actual coprime Bethe pencil has a particularly simple universal root curve: it is the original elliptic curve, mapped to the pencil parameter by a meromorphic function of degree \(N\). Each flavor-contact incidence has degree \(2N\). The squared-eigenfunction identities identify these contact divisors explicitly, including their doubled factors.

The first flavor variation of the actual Bethe potential is the logarithm of a symmetric elliptic meromorphic function. Restricted to a complete pencil, that function is rational. For the actual squared-eigenfunction pencil, its zero and pole divisors cancel exactly: the first flavor variation is constant along the whole projective pencil. In particular, its angular derivative vanishes. The proof uses the actual contact factorization, not a generic consequence of the cubic coefficient model.

The result does not construct a proper neighborhood of the entire ruled family, control every higher parameter order, or estimate the complete physical source class. It shows why a nonzero first angular unfolding cannot supply that missing argument. The deductions await independent review.

## Actual pencil

Let \(E\) be the original elliptic curve, let \(M\) be its degree-\(N\) root-section line, and let

$$
Q_{[u:v]}=uQ_0+vQ_1,\qquad [u:v]\in\mathbb P^1,
\tag{1}
$$

be one of the actual pencils supplied by [the finite-theta crossing theorem](finite-beta-wall-exact-theta-pencil.md), at its auxiliary flavor \(\eta_*\). Initially choose the ordinary packet point for which \(Q_0,Q_1\) are coprime. The cited theorem proves this at the deep inversion fiber and on the ordinary base arc used in its proof. Both sections have the same line \(M\); their distinct cyclic characters make them linearly independent.

The flavor is additive in this note. Write \(Q_h(z)=Q(z+h\eta_*)\). There is a nonzero degree-\(N\) eigen-section \(R\), possibly with a flat half-character, for which the actual Casoratians satisfy

$$
H_h=Q_1Q_{0,h}-Q_0Q_{1,h},
$$
$$
H_1=c_1R(z)R(z-\eta_*),\qquad
H_2=c_2R(z)^2,\qquad c_1c_2\ne0.
\tag{2}
$$

The constants include the chosen Bloch gauge. Their nonvanishing follows from the nonzero eigenvalue in the coprimality argument of the crossing theorem. All statements about divisors are independent of that gauge. In the quotient description, the divisor of \(R\) is the pullback of a degree-three divisor. A half-character can change the line of \(R\), but not the zero divisor or the identities in (2).

## Universal root curve

The universal root divisor is

$$
\mathcal D=\{(z,[u:v])\in E\times\mathbb P^1:
uQ_0(z)+vQ_1(z)=0\}.
\tag{3}
$$

Coprimality makes the projection \(\mathcal D\to E\) an isomorphism: its inverse is

$$
z\longmapsto\bigl(z,[-Q_1(z):Q_0(z)]\bigr).
\tag{4}
$$

In the affine parameter \(s=v/u\), the root map is

$$
\boxed{s(z)=-Q_0(z)/Q_1(z).}
\tag{5}
$$

Its degree is \(N\), because its pole divisor is the zero divisor of \(Q_1\), with no cancellation. In particular, Riemann--Hurwitz gives the exact total ramification

$$
\boxed{\deg\operatorname{Ram}(s)=2N.}
\tag{6}
$$

The ramification divisor accounts for repeated-root pencil members, including any ramification over zero or infinity. It is not a count of only generic simple collisions.

If \(h\) generates the cyclic packet action and the two section characters differ by \(\chi\), then

$$
s(z+h)=\chi^{-1}s(z).
\tag{7}
$$

Thus the root map includes the original common cyclic symmetry. No independent action on each soft pair has been introduced.

## Exact contact count

For a nonzero shift \(a\in E\), a contact in a pencil member is an ordered pair of roots \(z,z+a\). On the universal root curve it is exactly the equality \(s(z)=s(z+a)\). Its equation is the corresponding Casoratian

$$
Q_1(z)Q_0(z+a)-Q_0(z)Q_1(z+a)=0.
\tag{8}
$$

This is a section of \(M\otimes t_a^*M\), of degree \(2N\). When it is not identically zero, its divisor therefore has degree \(2N\). Equivalently, \(\mathcal D\) and its translate in \(E\times\mathbb P^1\) have numerical class \(N\alpha+\beta\), where \(\alpha\beta=1\) and \(\alpha^2=\beta^2=0\); their intersection number is \(2N\).

Let \(\Delta_a\) be the pushforward of this contact divisor to the pencil parameter. It retains every multiplicity and simultaneous contact. Then

$$
\boxed{\deg\Delta_a=2N.}
\tag{9}
$$

For the actual shifts \(a=\eta_*,2\eta_*\), nontriviality follows directly from (2). Moreover, if \(D_R=\operatorname{div}(R)\), then

$$
\operatorname{div}(H_1)=D_R+t_{\eta_*}D_R,
\qquad
\operatorname{div}(H_2)=2D_R.
\tag{10}
$$

Here the translation convention is fixed by the displayed functions in (2). The second flavor contact is doubled before projection to the parameter line. Since the quotient eigen-section has degree three and the isogeny is étale, each local multiplicity in \(D_R\) is at most three; the local multiplicities in (10) are at most six. Their pushforwards can have larger multiplicity when distinct root contacts occur in the same pencil member. In particular, the many simultaneous copies from a smaller packet stabilizer must not be discarded.

The shifts \(-a\) and \(a\) give the same parameter contact divisor: translate the marked root from \(z\) to \(z+a\). Counting both signs as independent incidences would incorrectly double (9).

## Exact first parameter potential

Use odd additive theta functions on the fixed original elliptic curve. The balanced pair multiplier is

$$
R_\eta(u)=\frac{\theta_1(u+2\eta)\theta_1(u-\eta)^2}
{\theta_1(u-2\eta)\theta_1(u+\eta)^2}.
\tag{11}
$$

On an ordinary local chart choose the Bethe potential

$$
V_\eta(U)=\sum_{i<j}\mathcal L_\eta(u_i-u_j),
\qquad \partial_u\mathcal L_\eta(u)=\log R_\eta(u).
\tag{12}
$$

The constant linear target corrections are fixed integer logarithm branches and have zero flavor derivative. A parameter-dependent additive constant in \(V\) is harmless below.

Put \(\zeta_\theta=\theta_1'/\theta_1\). Direct differentiation gives

$$
\partial_\eta\log R_\eta(u)
=2\left[\zeta_\theta(u+2\eta)-\zeta_\theta(u-\eta)
+\zeta_\theta(u-2\eta)-\zeta_\theta(u+\eta)\right].
\tag{13}
$$

The quasiperiod constants cancel. In particular this is an elliptic meromorphic function, with only the actual simple flavor-contact poles. Define the even elliptic pair function

$$
J_\eta(u)=\frac{\theta_1(u+2\eta)\theta_1(u-2\eta)}
{\theta_1(u+\eta)\theta_1(u-\eta)}.
\tag{14}
$$

Equations (13)--(14) imply

$$
\partial_u\partial_\eta\mathcal L_\eta(u)
=2\partial_u\log J_\eta(u).
$$

Consequently, with

$$
\mathscr J_\eta(U)=\prod_{i<j}J_\eta(u_i-u_j),
\tag{15}
$$

one has the exact local identity

$$
\boxed{\partial_\eta V_\eta(U)=2\log\mathscr J_\eta(U)+C(\eta).}
\tag{16}
$$

The function \(\mathscr J_\eta\) is symmetric and elliptic in every root. It is therefore a meromorphic function on the unordered configuration space. Unlike its local logarithm, it is single-valued. A root collision away from the flavor-contact divisor introduces no pole, because \(J_\eta(0)\) is finite and nonzero in the present parameter region.

At the auxiliary crossing, evaluate (16) on the complete critical pencil (1). If \(\epsilon\) is any local flavor parameter with \(\eta'(0)\ne0\), its first perturbing potential on the central critical pencil satisfies

$$
\boxed{d_s W=2\eta'(0)\,d_s\log\mathscr J_{\eta_*}(s).}
\tag{17}
$$

This also holds after the actual regular hard elimination. At a central critical configuration the derivative of the hard graph, or of a moving pencil coordinate, contributes \(\nabla V\) times that derivative and hence vanishes. Thus (17) is the envelope identity for the actual first unfolding, with no frozen-hard-plane approximation.

## Rational first variation

The restriction \(\mathscr J_{\eta_*}(s)\) is a nonzero meromorphic function on \(\mathbb P^1\), hence rational. Its divisor is

$$
\boxed{\operatorname{div}\mathscr J_{\eta_*}\big|_{\mathbb P^1}
=\Delta_{2\eta_*}-\Delta_{\eta_*}.}
\tag{18}
$$

For example, on a simple-root chart the product of \(Q(u_i+a)\) over all roots is, up to the nonzero self-factor \(\theta_1(a)^N\) and a common sign, the product over \(i<j\) of \(\theta_1(u_i-u_j+a)\theta_1(u_i-u_j-a)\). Taking the ratio at \(2a\) and \(a\) gives (18). The intrinsic norm construction on \(\mathcal D\to\mathbb P^1\) extends this equality across root ramification and retains intersection multiplicity. No choice of individual root labels survives in the ratio.

After common zeros are canceled, its zero and pole degrees are each at most \(2N\). If this rational function is nonconstant, its logarithmic differential has a simple pole at each distinct zero or pole, with the corresponding nonzero integer residue. Hence it has at most \(4N\) poles. Since the canonical degree of \(\mathbb P^1\) is \(-2\),

$$
\boxed{\sum_{s\in\mathbb P^1}\operatorname{ord}_s^+\!\left(d_sW\right)\le4N-2.}
\tag{19}
$$

The count includes nonreduced zeros and the points at infinity. It bounds the first angular unfolding along the whole pencil, rather than just its Taylor series near the original packet endpoint.

This general alternative does not decide whether the actual first variation is nonzero. For the squared-eigenfunction pencil, the next calculation proves that it is identically zero.

## Actual contact cancellation

For every zero \(r\) of \(R\), the first identity in (2) gives \(H_1(r)=0\). By the universal root map,

$$
s(r)=s(r+\eta_*).
\tag{20}
$$

The same equality holds as an equality of projective parameter values when one is zero or infinity. Translation preserves the multiplicity of the zero of \(R\). Pushing forward the two summands of (10) therefore gives

$$
s_*D_R=s_*(t_{\eta_*}D_R),\qquad
\boxed{\Delta_{\eta_*}=2s_*D_R=\Delta_{2\eta_*}.}
\tag{21}
$$

Pushforward here retains the zero multiplicity at each marked root. Different marked contacts can have the same parameter value; their multiplicities are added on both sides of (21).

Equations (18), (21) imply that the rational function \(\mathscr J_{\eta_*}(s)\) has no zero or pole. It has a finite nonzero value at the ordinary packet endpoint, so

$$
\boxed{\mathscr J_{\eta_*}(s)\equiv
\mathscr J_{\eta_*}(0)\ne0,\qquad d_sW\equiv0.}
\tag{22}
$$

This is an identity for the flavor derivative of the Bethe potential. It is not a conservation statement for the physical elliptic-gamma source.

Locally over the packet-base parameter \(q\), the same constant is independent of \(q\). Indeed the original packet critical curve exists for every nearby flavor. The potential restricted to its connected local family is independent of \(q\), and differentiating with respect to flavor introduces no graph term because its gradient vanishes. Equation (22) extends that constant from the endpoint curve over each actual pencil. Thus, after subtracting a parameter-dependent scalar, the first perturbing potential vanishes on both reduced pencil surfaces.

In the actual local coordinates of the inverse-character pair, write \(t=xy\). The central form and parameter decomposition supplied by [the local unfolding calculation](finite-beta-wall-local-unfolding-24.md) can consequently be sharpened to

$$
\boxed{
V_\epsilon=t^2+\epsilon\,tM(q,x,y,\epsilon)
+\epsilon^2\!\left[
x^d b(q,x^d,\epsilon)+y^d c(q,y^d,\epsilon)
\right].
}
\tag{23}
$$

The mass derivative still makes \(M(q,0,0,0)\) a nonzero unit near the proved inversion chart. To obtain (23), restrict the coefficient of \(\epsilon\) to each central pencil surface and use (22); its two pure-character parts vanish at \(\epsilon=0\) and are therefore divisible by \(\epsilon\). The mixed part remains divisible by \(xy\). This deduction retains the actual hard graph through the envelope identity.

The extra factor of \(\epsilon\) does not prove that every higher angular unfolding vanishes. The first potentially nonconstant reduced perturbation occurs at second or higher parameter order, after the appropriate normal feedback. No nonzero second-order coefficient or uniform higher-order termination is asserted here.

## Use with the nearby group

The exact contact divisor (10) gives finite, rank-linear boundary data for completing the actual pencil. Its cancellation (21) identifies the actual first unfolding more precisely than a degree count: the angular first variation vanishes, while the transverse simple-mass unfolding remains. These facts are compatible with the local cross-normal reduction near the inversion fiber and with the whole-pencil source-pressure estimate; they do not replace either construction.

For the requested proper nearby group, the two inverse-character pencil families must still be assembled over the packet curve, including their common endpoint curve and any additional intersections. A relative boundary along the sides of one local pencil chart is not yet that compact support. The complete physical source must be compared on the resulting normal neighborhood, with its target and period class intact. The present note supplies the actual contact and first-unfolding data for that task without claiming that this final gluing has already been performed.
