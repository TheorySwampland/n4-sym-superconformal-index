# The soft connection on a winding gap arc

Date: 2026-10-20. The finite-arc moment construction and its necessary four-cusp soft connection extend to every straight gap \(a[-1,1]\) with \(\operatorname{Re}a>0\). A higher imaginary part does not create an intersection of its exponential arc or an additional singularity of the soft connection. What changes is the marking of the monodromy. The [sheet braid calculation](complex-gap-sheet-braid.md) supplies the corresponding three-cycle of target characters.

This observation extends the domain of the necessary connection, not the existence of soft solutions or physical saddles. The deductions below concern regular solutions of the full reduced straight-gap equation with its fixed nonzero mass and its right-half-plane pole prescription. They await independent review.

## Simple spiral

Write \(a=\alpha+i\beta\), with \(\alpha>0\), and parameterize the exponential gap arc by

$$
\gamma_a(t)=e^{\pi at},\qquad -1\le t\le1.
\tag{1}
$$

Its modulus is \(e^{\pi\alpha t}\), which is strictly increasing. Hence \(\gamma_a\) is injective for every real \(\beta\), including after arbitrarily many turns. Its endpoints are

$$
q=e^{-\pi a},\qquad q^{-1}=e^{\pi a},
\qquad 0<|q|<1.
\tag{2}
$$

They are always distinct. The arc meets the unit circle only at \(t=0\), where its value is \(1\); it never contains \(-1\).

The same modulus argument shows that \(\gamma_a\) and \(e^{i\vartheta}\gamma_a\) are disjoint whenever \(e^{i\vartheta}\ne1\): an intersection first forces equality of the two real parameters, then equality of the rotation factor. Reciprocal inversion preserves the original arc and reverses its parameter. Thus winding alone does not create a crossing with a nontrivial rotated copy.

The original kernel also remains away from its nonzero imaginary poles on the integration square. For \(r,t\in[-1,1]\), an equality \(a(r-t)=2ij\), with \(j\ne0\), would force \(r=t\) by its real part and is then impossible. The diagonal singularity retains the prescribed finite-part interpretation. This agrees with the analytic right-half-plane continuation used in the pole-quadrature record.

## Moment system and logarithm marking

The finite transforms

$$
R_m(z)=\int_{a[-1,1]}t^mW(t)
\frac{z+e^{\pi t}}{z-e^{\pi t}}\,dt,
\qquad m=0,1,2,
\tag{3}
$$

are single-valued off the simple arc (1), with the same Plemelj jump as in the [finite-arc moment construction](complex-gap-moment-rh.md). A local logarithm along that arc takes the lifted value \(s=at\), rather than resetting to the principal logarithm at each turn.

The centered moment vector \(X\), including the intercept gauge, therefore has the same local reflection jump \(J\) and the same logarithmic translation \(T\). Their matrices are constant in a local flat frame. If a fixed reference logarithm cut is used instead, different pieces of the winding arc display conjugated jumps \(T^jJT^{-j}\). Those conjugations record the marking; they are not new physical singularities.

A branch cut for the logarithm can be chosen disjoint from the finite spiral. It need not be the negative real ray. The arc, the chosen logarithm path, and their images must be transported together when \(a\) varies. Discarding that transport is precisely the step that would incorrectly identify higher gaps with the first-strip problem solely from their endpoints.

## Direct soft derivative invariant

Let

$$
x=(X_0,X_1,X_2-4X_0)^{\mathsf T},
\qquad
Q(x)=x_1^2-x_0x_2.
\tag{4}
$$

Both constant continuation matrices preserve \(Q\). Therefore \(Q(x')\), where prime means \(\partial_s=\pi z\partial_z\), has no jump across the arc and no logarithmic monodromy. This gives a direct soft-point argument that does not require transporting the forward occupied-contour resolvent to a new strip.

At a soft endpoint, the local decomposition is

$$
x(z)=A(z)+(z-z_*)^{3/2}v f(z),
\tag{5}
$$

where \(A,f\) are analytic and \(v\) belongs to the negative eigenspace of the local reflection. Thus \(x'\) is bounded there, and the single-valued invariant \(Q(x')\) has a removable endpoint singularity.

The finite Cauchy-transform expansions at zero and infinity are unchanged by the winding of the compact arc. With \(b_0=16\pi B\) and \(M=-16/\pi\),

$$
x(s)=
\begin{pmatrix}
M\\ b_0-Ms\\ \mu_2-4M-2b_0s+Ms^2
\end{pmatrix}
O\!\left(z^{-1}(1+|\log z|^2)\right)
\quad(z\to\infty).
\tag{6}
$$

Differentiation gives \(Q(x')\to M^2\). The analogous expansion at zero gives the same limit. Invariance removes the logarithmic ambiguity, so the bounded punctures are removable. Liouville's theorem now yields

$$
\boxed{Q(x')=M^2}
\tag{7}
$$

at every regular soft point with \(\operatorname{Re}a>0\). The constant moment invariant remains

$$
Q(x)=\mathcal C
=256\pi^2B^2-M\mu_2+4M^2.
\tag{8}
$$

Neither conclusion assumes that the winding arc lies in a chosen principal logarithm strip.

## Wronskian and cusp sign

Put

$$
\mathscr D(z)=\det[x,x',x''],\qquad
P_a(z)=(z-q)(z-q^{-1}).
\tag{9}
$$

The reflection jump has determinant \(-1\), while the logarithmic translation has determinant one. Thus \(\mathscr D\) is single-valued off the arc and changes sign across it. Its soft endpoint order is \(O((z-z_*)^{-1/2})\), and the moment expansions fix

$$
\mathscr D(\infty)=-2M^3,\qquad
\mathscr D(0)=2M^3.
\tag{10}
$$

Choose \(\sqrt{P_a}\sim z\) at infinity, with its cut on the transported arc. Its value at zero is \(-1\) for a positive real gap. This sign remains \(-1\) under any continuous variation of \(a\) in the connected half-plane \(\operatorname{Re}a>0\): the two branch points never meet zero or infinity, and the transported value at zero can only be \(+1\) or \(-1\). In particular, the winding of the cut does not reset this sign.

The product \(\mathscr D\sqrt{P_a}\) has no jump, has removable endpoint singularities, and grows at most linearly at infinity. Its two cusp values fix it:

$$
\boxed{
\mathscr D(z)
=-2M^3\frac{z+1}{\sqrt{P_a(z)}}.}
\tag{11}
$$

The only finite zero of its numerator is the ordinary off-arc point \(-1\). There is no additional pole or accessory function attached to a turn of the spiral.

The Gram determinant identity also excludes \(\mathcal C=0\) directly. If \(\mathcal C=0\), the constant derivative invariant (7) makes \(\mathscr D^2=4M^6\). Comparison with (11) would give

$$
(z+1)^2=P_a(z),
$$

which forces \(q+q^{-1}=-2\), hence \(q=-1\). This is impossible for \(0<|q|<1\). Consequently

$$
\mathcal C\ne0,\qquad
h=\frac{M^2}{\pi^2\mathcal C}\ne0
\tag{12}
$$

at any such regular soft point.

## Same connection, different target

Equations (7), (8), and (11) give the same constant-speed orthonormal frame used in the [soft Fuchsian construction](complex-gap-soft-fuchsian.md). On the endpoint cover

$$
z=\frac{q^{-1}u^2-q}{u^2-1},
\tag{13}
$$

its spin connection, after the constant diagonal gauge, is

$$
\boxed{
\frac{d\phi}{du}
=
\begin{pmatrix}
0&\dfrac{1+q}{(u-1)(u+q)}\\[6pt]
\dfrac{h(1+q)}{(u-q)(u+1)}&0
\end{pmatrix}\phi.}
\tag{14}
$$

The endpoint preimages \(u=0,\infty\) remain ordinary. The four nonzero nilpotent residues remain at \(u=-1,-q,q,1\). The rational coefficient matrix depends only on \(q,h\); no new singularity appears in passing to a higher strip.

The cover coordinate also fixes its sheet signs globally in \(q\):

$$
\sqrt{P_a(z)}
=\frac{(q^{-1}-q)u}{u^2-1}.
\tag{14a}
$$

Near \(u=1\), its ratio to \(z\) tends to \(+1\), and at \(u=q\) its value is \(-1\). Thus \(u=1\) and \(u=q\) remain the designated infinity and zero lifts throughout a full circuit of \(q\); there is no additional deck exchange to append to the pole braid. The opposite lifts have the opposite square-root signs. A sign choice for \(g\) changes the system only by a constant diagonal conjugacy.

Its required based monodromy does depend on the winding arc. Increasing \(a\) by \(2i\) makes \(q\) execute one clockwise circuit around zero. On the \(u\)-sphere the central poles \(-q,q\) perform one full twist inside the fixed outer pair \(-1,1\). The transported marking of the original modular moment representation must be pulled back by that braid before comparison in a fixed reference frame.

The [explicit braid computation](complex-gap-sheet-braid.md) gives three distinct target characters, repeated after three such turns. Thus the equality \(q(a+2i)=q(a)\) does not imply equality of the first-strip matching condition. It does imply a finite classification of the necessary marked connection problem.

## Excluded translated band

Choose the unique integer \(n\) such that

$$
a=a_0+2ni,\qquad |\operatorname{Im}a_0|<1,
\tag{15}
$$

away from the horizontal lines of odd imaginary part. In the reference marking at \(a_0\), the target character repeats when \(n\) changes by three. The \(n\equiv0\pmod3\) class is therefore exactly the target excluded by [central-circle coercivity](complex-gap-central-coercivity.md).

Consequently the same proof excludes every regular straight-gap soft solution in the disjoint open bands

$$
\boxed{
\operatorname{Re}a>0,\qquad
|\operatorname{Im}a-6j|<1,
\qquad j\in\mathbb Z.}
\tag{16}
$$

This uses the necessary connection and its transported target, not a periodicity assertion for the moment solution, \(B(a)\), or \(\mathcal S(a)\). The other two marking classes require different right-pair determinant conditions and are not excluded by the first-strip energy sector. The horizontal boundary lines are also outside this argument: there \(q\) lies on the negative real axis and the reference right-path energy coordinate degenerates. A zero on such a line is not ruled out merely by absence of zeros in an adjacent open band.

The result leaves a concrete monodromy problem in two other marking classes, rather than a search over arbitrarily many unrelated higher sheets. Further physical contour and signed-coefficient conclusions remain separate.
