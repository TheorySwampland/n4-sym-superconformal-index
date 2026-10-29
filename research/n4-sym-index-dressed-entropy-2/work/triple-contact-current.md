# Triple-contact partial current and remaining projector

Date: 2026-10-28. Eighteenth analytic batch, baseline `609ebb4`. Status: a new actual partial-source estimate, analytic opening, cubic tangent bound, and conditional transformed-rank identity; the complete physical packet estimate is not proved. New derivations await independent review. ENTRY.md was reread in full. The new path was checked absent before writing. No scan or unchanged-proof check was run.

The bounded attempt studies the actual \((3,1,1)\) profile under the same full quantitative normal-anchor hypothesis as the preceding packet theorem. The endpoint partial Jacobian cancels the scalar pole and the possibly large endpoint unit exactly on the actual finite-target graph. The full \(S_3\) input and gradient determinants have an explicit algebraic cancellation, but the corresponding complete original-target current projector was not established. No complete triple-contact pressure bound is claimed.

Owner's weekly-quota threshold was reached while this bounded batch was active. The identities and estimate already obtained are saved below, and the attempt is frozen without starting another normalization or projector mechanism.

## Actual independent opening

Put \(M=N/d\), with \(K=\ker\chi\). For each \(h\in K\), retain the roots

\[
c_h,\qquad c_h+2\alpha+u_h,\qquad
c_h+\alpha+v_{h,1},\ c_h+\alpha+v_{h,2},\ c_h+\alpha+v_{h,3}.
\tag{1}
\]

Every relative center and background root remains. Only the original common translation is removed. Write

\[
e_{1,h}=\sum_jv_{h,j},\qquad
e_{2,h}=\sum_{i<j}v_{h,i}v_{h,j},\qquad
e_{3,h}=\prod_jv_{h,j},\qquad
\Delta_h=\prod_{i<j}(v_{h,i}-v_{h,j}).
\tag{2}
\]

The complete actual lower endpoint multiplier and source have the factorizations

\[
A_{0,h}=U_h\frac{u_h}{e_{3,h}^2},\qquad
g=\mathcal H\prod_h\frac{\Delta_h^2}{u_h}.
\tag{3}
\]

The analytic units retain all same-copy, cross-copy, background, gamma, reference, and dynamic-source factors in the specified finite-target strip. Their values are not replaced by constants. In particular, \(U_h(0)\) is not assumed bounded by an absolute constant.

The [complete end input](../tmp/genus-two-end-estimate.md) retains every finite nonzero-target approach in the independent openings

\[
u_h=\sigma_he_{3,h}^2.
\tag{4}
\]

No common opening scale is imposed on the \(M\) copies or on the three middle roots of one copy.

## Actual partial-source estimate

For the partial map consisting of every lower endpoint target and the unchanged middle/background coordinates, define

\[
C_{hk}=\delta_{hk}U_h+u_h\partial_{u_k}U_h,
\qquad
B_{hk}=u_h\partial_{u_k}\log U_h.
\]

Its active Jacobian is

\[
J_{\rm part}=\det\frac{\partial A_{0,h}}{\partial u_k}
=\left(\prod_he_{3,h}^{-2}\right)\det C,
\qquad C=\operatorname{diag}(U_h)(I+B).
\tag{5}
\]

On the actual finite-target incidence graph, \(e_{3,h}^2/u_h=U_h/A_{0,h}\). Therefore the full relative source is exactly

\[
\boxed{
\frac g{J_{\rm part}}
=\frac{\mathcal H}{\det(I+B)}
\prod_h\frac{\Delta_h^2}{A_{0,h}}.}
\tag{6}
\]

The endpoint units cancel before their targets reach one. This is not a product of bounds for their inverses.

Put

\[
P=C\{1+Y+\log(NT+e)\}.
\]

The inherited factored-unit logarithmic derivative bound and a fixed smaller root box give \(\|B\|\le1/2\). Thus \(|\det(I+B)|^{-1}\le e^{CM}\). Keep every actual row multiplier in the existing compact finite-target strip, including the omitted-row product constraint. The complete source-unit bound then gives

\[
\boxed{
\left|\frac g{J_{\rm part}}\right|
\le |\mathcal Z_H|
\exp[CN P+CN\log(N+e)]
=|\mathcal Z_H|e^{o(N^2)}.}
\tag{7}
\]

The Vandermonde factors in (6) have nonnegative order and were not inverted in (7). Equation (7) is an actual per-sheet relative-source estimate on the complete finite-target graph. It is not the value or norm of the complete physical zero-target packet. The [partial-current companion](../tmp/triple-partial-current.md) records its precise source and target scope.

## Analytic remaining equation

At the lower physical target, (3) solves

\[
u_h=e_{3,h}^2W_h(v,z),\qquad W_h\ne0,
\tag{8}
\]

as an exact analytic graph at each fixed rank. The possibly large value \(W_h(0)=U_h(0)^{-1}\) remains explicit. Each quotient

\[
u_h/v_{h,j}=W_hv_{h,j}\prod_{i\ne j}v_{h,i}^2
\tag{9}
\]

is analytic. Hence all upper and middle multiplier factors extend, including every unequal-rate limit, and the full dynamic source has analytic normal dependence after the prescribed vector/reference grouping. This does not supply a uniform graph radius by assuming that \(W_h(0)\) is of order one.

For the gradient calculation, one may instead use the exact upper endpoint normal equation in the same opening. Its full multiplier is

\[
A_{{\rm up},h}
=\frac{V_h}{\sigma_h}
\prod_j\left(1-\sigma_h\frac{e_{3,h}^2}{v_{h,j}}\right)^2.
\tag{10}
\]

At the collapsed physical point \(\sigma_{h,0}=V_h(0)\ne0\). In \(s_h=\log(\sigma_h/\sigma_{h,0})\), the complete opening normal matrix has value \(-I_M\). Solving those upper gradient rows leaves a holomorphic closed potential differential in the middle and background coordinates. Its invariant primitive is analytic in the full elementary symmetric variables (2). The lower partial operation and this upper normal chart are distinct operations; identifying their assigned complete currents still requires the projector stated below.

## Exact cubic normal factor

The full triple input determinant is \(\det(\partial e/\partial v)=\Delta_h\). The input change from \((s_h,e_h)\) to \((u_h,v_h)\) contributes \(u_h/\Delta_h\), and the full middle-gradient interpolation contributes \(1/\Delta_h\). Thus the complete scalar discrepancy is

\[
\mathcal K_3=\prod_h\frac{u_h}{\Delta_h^2}.
\tag{11}
\]

The scalar source in (3) cancels (11) exactly. All \(6^M\) middle-root sheets, original equation frames, and the original normalization remain in this algebraic transformation.

Use the inherited parameter \(b\) and normal identity

\[
\operatorname{adj}L_u=F_u v_uv_u^{\mathsf T},\qquad
v_u=du/db,\qquad F_u=C_Ff_B^M.
\]

For the analytic symmetric-gradient map \(\mathscr F\) after the upper opening normal graph, the [adjugate companion](../tmp/triple-adjugate.md) derives

\[
\operatorname{adj}D\mathscr F
=\frac{F_u\mathcal K_3}{\det A_{\rm op}}
v_ev_e^{\mathsf T},\qquad
\det A_{\rm op}(b_c)=(-1)^M.
\tag{12}
\]

At an index-three ramification, all three symmetric functions vanish to first order or higher in \(b-b_c\), and \(e_3\) has a simple zero. The exact cubic discriminant gives

\[
\frac{\Delta_h^2}{e_{3,h}^2}\longrightarrow-27.
\]

The contact normal scalar in (12) is therefore

\[
\boxed{F_u(b_c)\prod_h\frac{\sigma_{h,0}}{27}.}
\tag{13}
\]

It is nonzero under the retained normal-anchor hypothesis. The reduced analytic map has precisely one tangent kernel at the contact. This is a transformed-map rank statement; it is not a complete original-current projector. The factor in (13) is different from the \(4^{-M}\) factor of the \((1,2,2)\) end.

The physical zeroth source and normal scalar acquire the same discrepancy, so their ratio remains \(C_Z/C_F\). In particular, an independent product of \(\sigma_{h,0}^{-1}\) is not charged in that zeroth ratio. This cancellation alone does not bound the completed normal derivative.

## Cubic tangent bound already available

The third-root section estimate supplies a useful quantitative piece without a new curvature argument. At the triple root,

\[
Q=Q_z=Q_{zz}=0,\qquad
e^{-CP}\le|Q_A|,|Q_{zzz}|\le e^{CP}.
\tag{14}
\]

The lower bounds follow directly from the existing \(Q_A\) bound and first-three-jet anchor. In the local monic factor

\[
Q(z,A)=U_3(z,A)
\{z^3-e_1(A)z^2+e_2(A)z-e_3(A)\},
\quad U_3(0,A_c)=Q_{zzz}(0,A_c)/6,
\]

one has

\[
e_{3,A}(A_c)=-Q_A(0,A_c)/U_3(0,A_c).
\tag{15}
\]

Restoring the original root scale \(\omega\) and \(db=dA/(2\pi iA)\) yields

\[
\boxed{
e^{-CP}\le\left|\frac{de_{3,h}}{db}(b_c)\right|\le e^{CP}.}
\tag{16}
\]

The actual factor is \(-2\pi iA_c\omega^3Q_A/(Q_{zzz}/6)\), with its inherited frame convention. A moving lower origin does not change the first derivative of the cubic product at the fully collapsed triple. Equation (16) retains the original parameter; replacing \(b\) by \(e_3\) would require rescaling the adjugate scalar by \((de_3/db)^2\).

## Exact stopping point

The achieved uniform inequality is (7), together with the cubic-coordinate bound (16). The exact analytic opening, discriminant cancellation, and conditional reduced rank are (8)–(13). The full normal-anchor hypothesis was neither weakened nor proved on an actual infinite-rank collection.

Two required steps remain:

* The complete \(S_3^M\) original zero-target current projector has not been established. Three successive \(S_2\) formulas are not substituted for the full triple quotient. Its target jets, all \(6^M\) sheets, and every connecting face still require one assigned proper-current identity.
* The completed normal-jet estimate has not been obtained. The partial estimate cancels the endpoint units, and the zeroth source/normal ratio cancels them again, but the actual opening normalization in (13) and its normal derivatives have not been controlled in a complete density estimate. No independent small-unit lower bound is assumed or declared necessary; a valid cancellation could instead supply that control.

Consequently no complete \((3,1,1)\) packet inequality, removal of its end hypothesis, or whole-level extension is claimed. The seventeenth \((1,2,2)\) theorem is unchanged. The original nonstandard trace and four-charge entropy problem remain unresolved. The bounded eighteenth attempt is frozen at Owner's quota threshold with both children stopped after saving their useful derivations.
