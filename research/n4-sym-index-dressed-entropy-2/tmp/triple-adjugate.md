# Triple-contact input and normal scalar

Date: 2026-10-28. Eighteenth analytic batch, baseline `609ebb4`. Status: an exact all-copy input/equation transformation and conditional corank-one statement, awaiting independent review. ENTRY.md was reread in full. The sixteenth quantitative normal anchor is assumed. No scan, unchanged-proof review, or delegation was used. The new path was checked absent before writing.

This calculation concerns the actual \((3,1,1)\) profile. Its scalar is different from the two-endpoint-pair scalar. The source and normal discrepancy cancel through the opening and the full \(S_3\) gradient. The complete original zero-target current transformation is a separate input; no equality of different nonzero-target fibers is asserted.

## Complete opening and symmetric variable

Keep every \(h\in K\), with \(M=|K|=N/d\). In a moving-center chart the local roots are
\[
0,\quad 2\alpha+u_h,\quad
\alpha+v_{h,1},\ \alpha+v_{h,2},\ \alpha+v_{h,3}.
\]
All centers, other roots, and the original SU direction removal remain in a background coordinate \(z\). Put
\[
e_{1,h}=\sum_jv_{h,j},\quad
e_{2,h}=\sum_{i<j}v_{h,i}v_{h,j},\quad
e_{3,h}=\prod_jv_{h,j},\quad
\Delta_h=\prod_{i<j}(v_{h,i}-v_{h,j}).
\tag{1}
\]
Use the full independent openings
\[
u_h=\sigma_he_{3,h}^2,\qquad s_h=\log(\sigma_h/\sigma_{h,0}).
\tag{2}
\]
Their complete scalar source is the actual unit times \(\prod_h\Delta_h^2/u_h\). The [end-source input](genus-two-end-estimate.md) proves that all finite nonzero-target directions, including unequal middle-root opening rates, are retained in (2).

The upper endpoint multiplier has the actual form
\[
A_{{\rm up},h}
=V_h\frac{\prod_j(u_h-v_{h,j})^2}{u_h}
=\frac{V_h}{\sigma_h}
\prod_j\left(1-\sigma_h\frac{e_{3,h}^2}{v_{h,j}}\right)^2.
\tag{3}
\]
Every \(e_3^2/v_j=v_j\prod_{i\ne j}v_i^2\) is a polynomial. All omitted regular interactions are in the full analytic unit \(V_h\). At the physical collapsed point,
\[
\sigma_{h,0}=V_h(0)\ne0,\qquad
\left.\frac{\partial\log A_{{\rm up},h}}{\partial s_k}\right|_0
=-\delta_{hk}.
\tag{4}
\]
The complete upper endpoint rows therefore solve all \(s_h\) analytically and symmetrically in the middle triples, without dividing any normal scalar \(C_F\). Let \(A_{\rm op}\) denote this opening normal block; \(\det A_{\rm op}(0)=(-1)^M\).

After that exact normal graph, the original gradient one-form restricted to the remaining middle and background variables is holomorphic and closed: the terms from differentiating \(u_h(v,z)\) multiply the solved upper endpoint equations. A local holomorphic primitive is \(S_3^M\)-invariant after its additive constant is fixed. It therefore is analytic in every \((e_{1,h},e_{2,h},e_{3,h})\) and \(z\). Its gradient is the actual reduced symmetric-gradient map \(\mathscr F\). Thus the full three-root divided differences are analytic even at a triple collision; no pairwise truncation is used.

## Both determinant factors

For one triple,
\[
J_{v,h}=\frac{\partial(e_{1,h},e_{2,h},e_{3,h})}
{\partial(v_{h,1},v_{h,2},v_{h,3})},\qquad
\det J_{v,h}=\Delta_h.
\tag{5}
\]
The input change from \((s_h,e_{1,h},e_{2,h},e_{3,h})\) to \((u_h,v_{h,1},v_{h,2},v_{h,3})\) has determinant \(u_h/\Delta_h\). Keep the upper endpoint logarithmic row as the opening normal row. Transform the three middle equations by \(J_{v,h}^{-\mathsf T}\); its equation determinant is \(1/\Delta_h\). On the physical zero set the full scalar discrepancy is consequently
\[
\boxed{\mathcal K_3=\prod_{h\in K}\frac{u_h}{\Delta_h^2}.}
\tag{6}
\]
The middle source \(\prod_h\Delta_h^2/u_h\) cancels (6) exactly. All original finite Weyl, reference, center, and SU factors remain; the finite middle-root cover has degree \(6^M\). This is the complete product of input and equation determinants, not only the opening Jacobian.

## Actual adjugate

Keep the inherited global base parameter \(b\) and its original normalization
\[
\operatorname{adj}L_u=F_u\,v_uv_u^{\mathsf T},\qquad
v_u=du/db,\qquad F_u=C_Ff_B^M.
\tag{7}
\]
Apply the input change and equation transformation above, then eliminate the opening normal block. For
\[
y=(e_{1,h},e_{2,h},e_{3,h},z)_{h\in K}
\]
the exact punctured-family identity is
\[
\boxed{
\operatorname{adj}D_y\mathscr F
=\frac{F_u\mathcal K_3}{\det A_{\rm op}}\,
\frac{dy}{db}\left(\frac{dy}{db}\right)^{\mathsf T}.}
\tag{8}
\]
The retained target covector is exactly \(J_{v,h}dv_h/db=de_h/db\); the opening target component is removed by the normal residue. Thus (8) retains the full cubic tangent and all \(M\) independent opening directions.

## Cubic contact limit

An index-three ramification gives, in the inherited local base coordinate, analytic symmetric functions
\[
e_{1,h}=O(b-b_c),\quad e_{2,h}=O(b-b_c),\quad
e_{3,h}=c_h(b-b_c)+O((b-b_c)^2),\qquad c_h\ne0.
\tag{9}
\]
The exact cubic discriminant is
\[
\Delta_h^2=e_{1,h}^2e_{2,h}^2-4e_{2,h}^3-4e_{1,h}^3e_{3,h}
-27e_{3,h}^2+18e_{1,h}e_{2,h}e_{3,h}.
\]
Hence the normalized cubic factor has the explicit limit
\[
\boxed{\frac{\Delta_h^2}{e_{3,h}^2}\longrightarrow-27,
\qquad
\mathcal K_3(0)=\prod_h\left(-\frac{\sigma_{h,0}}{27}\right).}
\tag{10}
\]
After the opening normal determinant, the scalar in (8) is therefore
\[
\boxed{F_u(0)\prod_h\frac{\sigma_{h,0}}{27}.}
\tag{11}
\]
It is nonzero under the assumed \(C_F\ne0\). Here the ramification divisor is twice the contact value, so the inherited divisor of \(f_B\) is zero and \(f_B\) is a nonzero constant. At least one retained component \(e_{3,h}'(b_c)=c_h\) is nonzero. Equation (8) thus extends with nonzero adjugate and gives
\[
\boxed{\operatorname{rank}D\mathscr F(b_c)=\dim y-1.}
\tag{12}
\]

Equation (10) is a quantitative normalized discriminant identity. It is not a uniform lower bound for the individual cubic tangent \(c_h\) or for \(\sigma_{h,0}\). Reparametrizing by \(e_{3,h}\) would rescale \(F_u\) by \((de_{3,h}/db)^2\); the old \(C_F\) cannot be kept unchanged. No endpoint inverse estimate is inferred from nonvanishing alone.

## Shared source and remaining current

The zeroth physical source and normal scalar receive the same factor \(\mathcal K_3/\det A_{\rm op}\). With the unchanged inherited parameter,
\[
\boxed{\frac{\mathcal Z}{F_u}=\frac{C_Z}{C_F}.}
\tag{13}
\]
In particular, a separate product of \(\sigma_{h,0}^{-1}\) does not occur in this zeroth ratio. Normal source derivatives, target frames, and all finite sheets still belong to the completed current. The source identity does not bound them by itself.

The calculation supplies an analytic reduced map, a nonzero normal scalar, and the exact source/determinant cancellation for the actual triple-middle profile. A complete zero-target projector and the existing regular-boundary/whole-level estimate are needed to turn these identities into the conditional packet bound without inventing a new tangent lower bound. Those current operations are owned by the companion task. This note makes no independent full-current pressure claim and is frozen after raw artifact checks.
