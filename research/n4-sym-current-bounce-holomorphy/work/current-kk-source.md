# The physical current channel and its fixed-mass RR partner

The ordinary IIB two-form fields cannot be identified with the massive two-form source in the recent covariant model merely because both have two spacetime indices. The preserved R symmetry selects an adjoint channel, while the familiar twelve five-dimensional tensors transform as two copies of the six. The metric/four-form sector does contain an adjoint massive vector. Its mass is \(M^2L^2=24\), independent of the string scale.

More concretely, the four-form correction already present in the strict order-\(\alpha'^3\) current equations has exactly this massive-vector radial operator. Its source is bounded from the Maxwell energy space into the proper vector source space, with polynomial complex-frequency growth. This supplies a quantitative bound for an actual known RR correction, rather than assigning an unspecified IIB coupling to a model two-form.

The result is still finite-order information. It does not supply the complete finite-coupling string operator or decide the bounce proposition. It does identify the correct finite-mass sector that must accompany the light current and prevents assigning a string-scale mass gap to every RR fluctuation.

## The R-symmetry selection rule

Let \(a^A\) be a source for the current in the \(\boldsymbol{15}\) of \(SU(4)_R\). Evaluate a linear mixing with another field \(\Phi^r\) on the homogeneous R-symmetric thermal background specified by the problem. The coefficient

\[
V_{rA}=\left.\frac{\delta^2\Gamma}{\delta\Phi^r\delta a^A}\right|_{\text{singlet background}}
\tag{1}
\]

is an intertwiner of R representations. Radial profiles and spacetime derivatives do not carry R charge. Thus an irreducible field representation inequivalent to the adjoint has no such linear mixing. In a reducible sector, only its adjoint isotypic part can contribute. This is a symmetry statement and does not require positivity or an expansion in coupling.

In the classical five-dimensional maximal truncation, the vectors are \(A^{ab}_\mu\) in \((\boldsymbol{15},\boldsymbol1)\), and the twelve topologically massive tensors are \(B^{a\alpha}_{\mu\nu}\) in \((\boldsymbol6,\boldsymbol2)\). The explicit uplift is given in [Baguet–Hohm–Samtleben, 1506.01385, equations (5.10) and (5.14)](https://arxiv.org/html/1506.01385#S5.SS2). Consequently a term linear in one of those twelve tensors and one R-current field strength cannot be produced by a singlet radial curvature multiplier. The same paper's adjoint tensor-hierarchy potentials, equations (5.16)–(5.19), are gauge potentials removable in this truncation, not independent positive-mass fields available for a heavy inverse.

The components of the ten-dimensional NSNS/RR two-form doublet with both indices external instead multiply scalar sphere harmonics \([0,k,0]\); these are also not \([1,0,1]\). Components with one internal index require a separate vector-harmonic and constraint analysis. In classical supergravity the metric/five-form sector consistently closes with the two-form doublet set to zero, so those components are not induced by a current perturbation within that sector either. No claim about the representation content of every massive string level is being made.

These exclusions do not forbid a higher string field with the required adjoint quantum numbers, nor a scalar singlet coupled to two currents. In particular, the nonzero scalar-current vertex in [the supermultiplet calculation](massive-supermultiplet-coupling.md) is a different channel and is unaffected. The conclusion is that a model \(tB\cdot F\) coupling requires a physical representation and source identification before it can be treated as an IIB contribution.

## The adjoint vector in the metric/four-form sector

For transverse vector spherical harmonic level \(k\geq1\), the standard variables in [Arutyunov–Frolov, hep-th/9907085, equations (3.26)–(3.28)](https://arxiv.org/html/hep-th/9907085#S3) are

\[
A^{(k)}=h^{(k)}-4(k+3)\phi^{(k)},\qquad
C^{(k)}=h^{(k)}+4(k+1)\phi^{(k)}.
\tag{2}
\]

The two vector masses are

\[
M_A^2L^2=k^2-1,\qquad
M_C^2L^2=(k+3)(k+5).
\tag{3}
\]

Both use the same transverse vector harmonics. At \(k=1\) these are the Killing vectors, in the adjoint. Thus

\[
\boxed{M_A^2=0,\qquad M_C^2=24/L^2.}
\tag{4}
\]

The associated vector dimensions are three and seven. The source/current convention differs from (2) only by a fixed normalization when the physical current is selected; no frequency-dependent normalization is introduced here.

At this harmonic level, setting the massive coordinate to zero gives

\[
h^{(1)}=A^{(1)}/3,\qquad
\phi^{(1)}=-A^{(1)}/24.
\tag{5}
\]

This is a finite, constant field map involving the metric and four-form together. The two diagonal kinetic prefactors in the cited convention are \(1/3\) and \(2/3\), respectively, times the common gravitational coefficient; canonical normalization is another fixed rescaling.

The nonlinear metric/five-form reduction in [Cvetič–Lü–Pope–Sadrzadeh–Tran, hep-th/0003103, section 2](https://arxiv.org/html/hep-th/0003103#S2) supplies the current uplift on the uncharged Einstein black brane. At linear order around the scalar origin, the gauge field solves the ordinary Maxwell equation, and the other truncated fields are not sourced. This is the classical reason to retain the full massless metric/four-form combination. It does not assert that the same nonlinear truncation survives arbitrary string corrections.

## Identification in the known corrected current equation

Use the already derived strict equations in [current core perturbation](current-core-perturbation.md), with

\[
u=r_h^2/r^2,\qquad F=1-u^2,\qquad
L=r_h=1,\qquad \omega=2in,
\quad\operatorname{Re}n>0.
\]

The last equality specifies the upper-half-plane continuation; the dimensionless thermal frequency is \(Q=2\pi n\) at zeroth order. Let \(A_n\) be the classical boundary-source-one Maxwell solution,

\[
-(FA_n')'+\frac{n^2}{uF}A_n=0.
\tag{6}
\]

Denote the order-one coefficient of the four-form correction by \(C_n\), so its actual correction in the fields is multiplied by \(\gamma=\zeta(3)\lambda^{-3/2}/8\). Wick rotation of equation (2) in the cited local note, followed by multiplication by \(-F\), gives

\[
\boxed{
\mathcal M_n C_n=J_n[A_n],\qquad
\mathcal M_n=-\partial_uF\partial_u+
\frac{n^2}{uF}+\frac6{u^2},}
\tag{7}
\]

\[
J_n[A]=354n^2u^3A+q(u)u^3F A',
\qquad q(u)=\frac{3214-5055u^2}{6}.
\tag{8}
\]

There is a direct mass check independent of a naming convention for \(C_n\). A transverse Proca vector on the black brane has radial action proportional to

\[
\int_1^\infty dr\left[
rf|C_r|^2+\left(\frac{4n^2r}{f}+M^2r\right)|C|^2\right],
\qquad f=r^2-r^{-2}.
\]

Changing to \(u=r^{-2}\) and dropping a common factor of two gives

\[
\int_0^1du\left[
F|C'|^2+\frac{n^2}{uF}|C|^2+
\frac{M^2}{4u^2}|C|^2\right].
\tag{9}
\]

The coefficient six in (7) is therefore exactly \(M^2=24\). The near-boundary branches are \(u^3\) and \(u^{-2}\), consistent with the dimension-seven vector. The physical condition in the corrected calculation excludes the \(u^{-2}\) source. This identifies the radial kinetic sector of the fixed-mass adjoint partner; an exact normalization of \(C_n\) relative to (2) is not needed for the following bound.

## A proper source bound for the actual RR correction

Use the proper vector Hilbert space, up to an irrelevant constant,

\[
H_C=L^2((0,1),u^{-2}du),
\qquad
\|v\|_{E_C(n)}^2=
\int_0^1\left[F|v'|^2+
\frac{|n|^2}{uF}|v|^2+
\frac6{u^2}|v|^2\right]du.
\tag{10}
\]

The operator on \(H_C\) is \(u^2\mathcal M_n\), with source

\[
j_n[A]=u^2J_n[A]
=354n^2u^5 A+q(u)u^5F A'.
\tag{11}
\]

For a zero-source Maxwell field \(v\), let

\[
\|v\|_{E_L(n)}^2=\int_0^1
\left[F|v'|^2+\frac{|n|^2}{uF}|v|^2\right]du.
\]

Since \(u^9F\leq1\), \(u^8F\leq1\), and \(q\) is bounded, (11) obeys the operator estimate

\[
\boxed{\|j_n[v]\|_{H_C}\leq C(1+|n|)\|v\|_{E_L(n)}.}
\tag{12}
\]

For example, the square of the nonderivative norm is bounded by a constant times \(|n|^4\int u^8|v|^2du\leq |n|^2\|v\|_{E_L}^2\). The derivative term uses \(u^8F^2\leq F\). Thus the apparent first derivative of the current does not cause a horizon singularity in the complete source: it occurs as \(F A'\), which preserves the \(F^{n/2}\) radial branch.

To include the physical nonnormalizable boundary source, write \(A_n=\eta+v_n\), with a fixed lift \(\eta=1\) near zero and supported away from the horizon. The established exterior estimate is \(\|v_n\|_{E_L}\leq C_\sigma N^3\), where \(N=1+|n|\) and \(\operatorname{Re}n\geq\sigma>0\). Directly from (11), \(\|j_n[\eta]\|_{H_C}\leq CN^2\). Hence

\[
\boxed{\|j_n[A_n]\|_{H_C}\leq C_\sigma N^4.}
\tag{13}
\]

No extra unknown horizon amplitude is required in this estimate.

The massive vector has the rotated coercivity identity

\[
\operatorname{Re}\frac{\mathfrak m_n(v,v)}n
=\frac{\operatorname{Re}n}{|n|^2}
\int_0^1\left(F|v'|^2+6u^{-2}|v|^2\right)du
+\operatorname{Re}n\int_0^1\frac{|v|^2}{uF}du,
\tag{14}
\]

where \(\mathfrak m_n\) is the analytic form in (7). Pairing \(j\) in \(H_C\) and using the mass term gives

\[
\|C_n\|_{E_C(n)}\leq C_\sigma N\|j_n\|_{H_C}.
\]

Consequently the actual known four-form correction satisfies

\[
\boxed{\|C_n\|_{E_C(n)}+\|C_n\|_{H_C}
\leq C_\sigma N^5.}
\tag{15}
\]

The source lift and variational inverse are holomorphic on \(\operatorname{Re}n>0\). Finite form energy selects \(F^{n/2}\) at the horizon. At the boundary the source in (8) is \(O(u^3(1+|\log u|))\) for fixed \(n\); Frobenius theory with the zero massive source gives \(C_n=O(u^3)\). These are the same endpoint conditions as the strict corrected current system, so (15) bounds that selected coefficient rather than an independently chosen scalar solution.

## Relation to the boundary-preserving field map

The earlier exact first-order triangularization is

\[
B=A+\frac{2\gamma}{3}C_n+O(\gamma^2).
\tag{16}
\]

Because \(C_n=O(u^3)\), it changes neither the source nor the \(u\log u\) and \(u\) coefficients used for the massless current response. The massive form controls the massless energy norm as well. Equation (15) therefore adds a quantitative statement to that existing algebraic reduction:

\[
\|B-A\|_{E_L}\leq C_\sigma|\gamma|N^5
\quad\text{at the retained order}.
\tag{17}
\]

In particular the field correction remains small on every fixed logarithmic frequency window. This does not bound an unknown \(O(\gamma^2)\) completion.

The fixed mass also explains the perturbative organization. In a source-preserving diagonal action, a newly induced mixing of size \(\gamma\) with an invertible fixed-mass sector contributes a Schur exchange of order \(\gamma^2\), with polynomial frequency factors if its companion source maps are bounded. Its induced massive field is already of order \(\gamma\). Original non-diagonal field equations can therefore contain \(C_n\) at first order without implying a nonlocal massive exchange in the first-order boundary current. Equation (16) realizes this distinction in the actual corrected equations. Direct second-order interactions and the canonical normalization of their mixing are not supplied by (7)–(17).

## A bounded action representative for the induced mixing

There is an explicit radial bilinear that reproduces the known source on the classical current solution. Define

\[
t_m(u)=\frac{1607u^4-1685u^6}{12},\qquad
t_e(u)=t_m(u)-354u^4F
=\frac{-2641u^4+2563u^6}{12},
\tag{18}
\]

and

\[
\mathfrak v_n(C,A)=\int_0^1du\left[
F t_m C'A'+\frac{n^2}{uF}t_e CA\right].
\tag{19}
\]

This is the analytic bilinear convention, with the two opposite-frequency radial profiles written as functions of the same \(n\). The corresponding sesquilinear norm obeys

\[
|\mathfrak v_n(C,A)|\leq
C\|C\|_{E_C(n)}\|A\|_{E_L(n)}.
\tag{20}
\]

Its constant is independent of frequency. The induced operator is

\[
V_nA=-(Ft_m A')'+\frac{n^2}{uF}t_e A.
\]

On a solution of (6), this becomes

\[
V_nA=-F t_m'A'+\frac{n^2}{uF}(t_e-t_m)A
=-J_n[A],
\tag{21}
\]

because \(t_m'=q(u)u^3\). Thus \(\mathcal M_nC+V_nA=0\) reproduces the actual first-order four-form source exactly. The source lift is also bounded: \(\|V_n\eta\|_{E_C^*}\leq CN^2\), since \(t_m,t_e=O(u^4)\) at the boundary.

This construction retains a useful geometric constraint. The magnetic and electric multipliers agree at the horizon, \(t_m(1)=t_e(1)=-13/2\), and their difference is \(O(F)\). In a regular tip coordinate this difference is \(O(\rho^2)\); the radial form does not introduce an uncanceled electric inverse-radius anisotropy. Both multipliers vanish toward the AdS boundary, so their mixed boundary flux does not alter the massless source normalization.

Equation (19) is one bounded off-shell radial representative of the on-shell source (8). The source alone does not uniquely fix an off-shell action: terms proportional to (6), source-preserving field transformations, and direct light terms can change its representative. No uniqueness or exact ten-dimensional higher-order action is inferred from (21).

## An exact two-field completion with the known first-order data

The representative above gives a more physical test family than retaining only a corrected Maxwell equation. Let \(\mathfrak l_{\gamma,n}\) be the exact positive exterior Maxwell family in [the exterior resolvent theorem](exterior-resolvent-bound.md), including its fixed-temperature normalization. Define an exact model quadratic form by

\[
\mathfrak a_{\gamma,n}[(B,D)]
=\mathfrak l_{\gamma,n}[B]+\mathfrak m_n[D]
+2\gamma\mathfrak v_n(D,B).
\tag{22}
\]

Here \(D\) is the actual amplitude of the fixed-mass mode. Boundary data are one for \(B\) and zero for the massive source. At first order,

\[
D=\gamma C_n+O(\gamma^2),\qquad
\mathcal M_nC_n=J_n[A_n].
\tag{23}
\]

The light equation agrees at order \(\gamma\) with the previously derived boundary-preserving current equation, because its feedback from \(D\) starts at order \(\gamma^2\). Defining the physical metric coordinate of this model by \(A=B-2D/3\) reproduces (16), with the same boundary source and response. This constant field map is bounded in the displayed energy spaces.

The model is not defined by a formal inverse-mass expansion. Its derivative and frequency coefficient matrices are

\[
\begin{pmatrix}a_\gamma&\gamma F t_m\\
\gamma F t_m&F\end{pmatrix},\qquad
\begin{pmatrix}b_\gamma&\gamma b_0 t_e\\
\gamma b_0 t_e&b_0\end{pmatrix},
\qquad b_0=(uF)^{-1},
\tag{24}
\]

with an additional positive \(6u^{-2}|D|^2\) term. The known coefficients satisfy \(a_\gamma\asymp F\) and \(b_\gamma\asymp b_0\). Boundedness of \(t_m,t_e\) therefore makes both real matrices uniformly positive for sufficiently small real \(|\gamma|\), independent of frequency. Rotating by \(1/n\) gives the same \(O_\sigma(N)\) inverse bound on the coupled zero-source energy space as for its two diagonal blocks.

The reference frequency correction vanishes at the horizon, and \(t_m(1)=t_e(1)\). The two horizon coefficient matrices consequently agree after their common metric weights are removed; both physical incoming components retain the exponent \(F^{n/2}\). The energy domain does not select a different horizon branch in this completion.

Let \(B_\gamma\) be the boundary-normalized solution of the uncoupled reference family. The source in the second component of the residual of \((B_\gamma,0)\) is \(\gamma V_nB_\gamma\), with

\[
\|V_nB_\gamma\|_{E_C^*}\leq C_\sigma N^3
\tag{25}
\]

by the boundary lift and (20). Both quadratic actions have exactly the same value on that reference configuration. The stationary-action identity then expresses their boundary-response difference as the contraction of this residual with the exact coupled inverse. It follows that

\[
\boxed{
|\mathcal G_{\gamma}^{\rm coupled}(n)
-\mathcal G_{\gamma}^{\rm reference}(n)|
\leq C_\sigma\gamma^2N^7.}
\tag{26}
\]

Fixed overall Hessian normalization factors are included in the constant. The fields in the difference have zero boundary source; the mixed coefficient vanishes as \(u^4\). Thus (26) uses the same physical source and local contact prescription as the reference. It holds on a whole fixed right-half-plane frequency line, and hence on every logarithmic window. No inverse of a large-frequency Neumann series is needed: positivity of the exact coefficient matrices supplies stability.

This exact model simultaneously reproduces the known first-order boundary current and its induced fixed-mass RR profile, and proves that the latter does not spoil the first-order strip coefficient. Its direct interactions beyond first order were selected by (22), not derived from IIB. The all-string comparison is still required before applying (26) to the exact SYM response.

## Consequence for the full string comparison

The classical R-current channel is already a metric/RR mixture, and its first corrected four-form coefficient has a controlled proper-volume source and inverse on the required complex half-plane. This removes that specific finite-order RR profile from the list of unestimated pieces.

The remaining decomposition must distinguish three sectors:

* The massless current and every relevant fixed-AdS-mass supergravity mode, including the adjoint vector above. Their masses do not grow like \(\lambda^{1/4}\).
* String-mass modes in the same R representation, whose proper squared masses grow as \(\lambda^{1/2}\) at fixed level. The full curvature-dependent source and its level sum remain to be bounded.
* Singlet background responses and other channels coupled to two currents. Their contribution is not excluded by the linear adjoint selection rule and must be retained in the stationary action.

The known correction provides an actual example of a regular, bounded source map after the metric/four-form constraints are combined. It is stronger evidence for a covariant source organization than an unprojected component estimate, but it is not a remainder theorem for the full string field system or an off-strip continuation theorem.

The polynomial identities (18)–(21) were checked by direct symbolic substitution of the Maxwell equation using `uv run --no-project --with sympy python`. The analytic source and response bounds follow from the displayed form estimates; the symbolic calculation is only a check of the reconstructed mixing coefficients.
