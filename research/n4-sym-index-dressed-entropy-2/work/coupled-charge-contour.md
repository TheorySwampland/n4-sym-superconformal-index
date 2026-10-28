# Complete transverse period and scalar contact

Date: 2026-10-28. Eighth analytic batch. Status: a completed signed three-variable transverse period and an exact full-source binary-radius contact current. The period gives a strict obstruction to every transverse-only deformation followed by gauge and scalar-phase modulus at two small dressed charges. No all-rank signed estimate for the coupled gauge/scalar current is established.

The unit entry, authoritative input, current contour results, and the new joint Gaussian reduction were read. Two analytic specialists supplied the complete transverse period and binary-radius current. Their arguments are integrated below; no independent proof review or numerical optimization was performed.

## Result

The previous [small-charge calculation](small-charge-contour.md) completed the angular \(p\) integral and excluded local transverse radial descent at selected configurations. The new calculation completes **all three transverse coefficient integrals**. At the two original small-charge targets, their subsequent gauge total variation has a quadratic rate strictly above the gravitational entropy.

The complete transverse period is invariant under every admissible transverse contour change, including a finite common-radius change and a gauge-dependent transverse graph. Thus the finite-radius escape available for an earlier pointwise witness does not produce a successful bound of this type: a different explicit smooth gauge density already carries the excess in the actual signed transverse period.

A genuinely coupled gauge deformation can change that total variation. The second result supplies its missing scalar-contact current for a simultaneous two-block radial move, with every physical source mode, all spectator interactions, and the unique SU subtraction retained. The completed contact is explicitly nonzero at rank two on a nonreal unstable physical slice. Its signed large-rank pressure remains unevaluated.

These are statements about completed conditional integrals and their upper estimators. Neither is a lower bound on an original four-charge coefficient.

## Exact transverse coefficient

Write

\[
q=xuv/p,\qquad
f_m=x^m+g_m,
\qquad
S_N(U;x,u,v,p)=
\sum_{m\ge1}\frac{f_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr).
\tag{1}
\]

For an integer \(L\ge0\), define the complete signed transverse coefficient at a fixed scalar fugacity and unitary matrix by

\[
\mathcal T_{N,L}(U,x)
=\oint
\frac{e^{S_N(U;x,u,v,p)}}{u^Lv^L}
\frac{du\,dv\,dp}{(2\pi i)^3uvp}.
\tag{2}
\]

The contours lie in the defining physical chamber, for example \(|u|=|v|=t\) and \(|p|=\sqrt{|x|}\,t\), so \(|q|=\sqrt{|x|}\,t\). The scalar part of (1) is constant under these three integrations and is retained exactly. The integer coefficient of \(p\) is zero, as in the target.

For \(a=(a_1,L,L,0)\) and any \(0<r<1\), the original coefficient obeys

\[
|c_N(a)|\le
r^{-a_1}\int_{-\pi}^{\pi}\int_{SU(N)}
|\mathcal T_{N,L}(U,re^{i\vartheta})|
\,dU\,\frac{d\vartheta}{2\pi}.
\tag{3}
\]

The right side is an upper estimator, not the coefficient. It retains the signed transverse integrations before taking either remaining modulus.

## Evaluated transverse period

Use the two targets and their fixed gravitational values

\[
\begin{array}{c|c|c}
t&B_t&\widehat s_{\mathrm{dress}}(1,B_t,B_t,0)\\ \hline
2/9&1035/21296&\pi\sqrt{2115}/968\\[2pt]
1/4&544/3375&8\pi\sqrt2/75.
\end{array}
\tag{4}
\]

Let \(\lambda_t\in(0,1)\) be the small positive root of

\[
\lambda_t^3-3\lambda_t+
\frac{4t}{1+t^2}=0,
\qquad
a_t=\frac{\lambda_t+i}{\lambda_t-i},
\qquad x_t=a_t^2.
\tag{5}
\]

At the physical transverse point

\[
u=v=-it,\qquad p=q=-ia_tt,
\tag{6}
\]

the electric phase sum is \(-\pi\), so a fixed neighborhood lies outside the previously removed conjugate-electric tube. Define

\[
d_t=\frac{2\lambda_t^2(3-\lambda_t^2)}
{(1-\lambda_t^2)^3},
\qquad
w_t=\frac{B_t}{d_t},
\]
\[
e_t=\operatorname{Re}(f_1-1),
\qquad
\frac{e_t}{d_t}=
\frac{2(1-t^2)}{(1+t^2)(3-\lambda_t^2)}.
\tag{7}
\]

Direct algebra gives

\[
D_uf_1=D_vf_1=d_t>0,
\qquad D_pf_1=0,
\qquad
w_t<\frac15,
\quad \frac{e_t}{d_t}>\frac35.
\tag{8}
\]

The derivatives impose \(q=xuv/p\) before differentiating. The probability density

\[
d\rho_t(\varphi)=
\bigl(1+2\sqrt{w_t}\cos\varphi\bigr)
\frac{d\varphi}{2\pi}
\tag{9}
\]

is therefore strictly positive. Its only nonzero positive Fourier moment is \(z_1=\sqrt{w_t}\). Finite Fourier support belongs to this test density; the index source remains complete.

The [complete-period proof](complete-transverse-period.md) establishes a unique physical maximum of \(\operatorname{Re}(f_1-1)\) on the full transverse phase torus at (6), with a strictly negative phase Hessian. The cubic in (5) makes the complex derivative of the charge-weighted phase action vanish there, not merely its real radial response.

For \(L_N=\operatorname{round}(B_tN^2)\), quantile configurations of (9), and a shrinking box around each such configuration, the exact full-source finite-rank phase action has a nearby complex saddle. Its existence follows by the analytic implicit-function theorem, including the scalar-radius displacement and integer rounding. A small constant translation of the entire transverse torus passes through that saddle without crossing a pole. The global real-part gap survives, and the complete signed period has a nonzero three-dimensional Gaussian amplitude, with relative error \(O(N^{-2})\).

This argument keeps all regular modes, the original scalar product, and the SU subtraction. The scalar product is never replaced by a finite moment truncation. Combining the amplitude with the Haar and scalar energy of the quantile boxes gives, for **every** sequence \(r_N\to1\),

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{SU(N)}
|\mathcal T_{N,L_N}(U,r_Nx_t)|\,dU
\ge \mathfrak A_t,
\qquad
\mathfrak A_t=
2B_t\log(1/t)+\frac{B_te_t}{d_t}.}
\tag{10}
\]

The saddle and strict action gap persist on a fixed scalar-phase neighborhood. Hence (10) also holds after normalized integration of the modulus over the scalar phase. The scalar coefficient radius contributes only \(-a_1\log r_N=o(N^2)\) whenever \(a_1/N^2\to1\).

There is a short exact comparison with gravity. Since \(\log 4>4/3\), (8) gives

\[
\mathfrak A_t>\frac{49}{15}B_t.
\tag{11}
\]

The elementary estimates \(\pi<22/7\), \(\sqrt{2115}<46\), and \(\sqrt2<10/7\) imply

\[
\frac{\widehat s_{\mathrm{dress}}(1,B_{2/9},B_{2/9},0)}{B_{2/9}}
<\frac{31}{10},
\qquad
\frac{\widehat s_{\mathrm{dress}}(1,B_{1/4},B_{1/4},0)}{B_{1/4}}
<3.
\]

Consequently the excess in the estimator (3) is at least

\[
\mathfrak A_{2/9}-\widehat s_{\mathrm{dress}}
>\frac{B_{2/9}}6,
\qquad
\mathfrak A_{1/4}-\widehat s_{\mathrm{dress}}
>\frac{4B_{1/4}}{15}.
\tag{12}
\]

The theorem is through all integer ranks. It does not require a special subsequence or a restriction on how slowly the legal scalar radius approaches one.

## Contour consequence and scalar mismatch

For every fixed \(U,x\), the signed value (2) is unchanged by an admissible homologous transverse deformation. The deformation may depend on \(U,x\), may make finite radius changes, and may use different radii in the three directions. If it crosses poles, adding the complete residue currents returns the same original period. The triangle inequality on any such completed representation is at least \(|\mathcal T_{N,L}(U,x)|\). Therefore (10)–(12) exclude the whole class of transverse-only representations followed by gauge and scalar-phase total variation.

In particular, the earlier finite-radius endpoint calculation was a value at one phase and density. It did not estimate this entire invariant signed period. There is no conflict between that endpoint decrease and the new obstruction.

The result leaves the scalar coefficient unresolved. At (6), its limiting smooth-density response is

\[
w_tD_xf_1
=w_t\frac{a_t(a_t+it)(1+it)^2}{(1+ia_tt)^3},
\tag{13}
\]

with the explicit imaginary part

\[
\operatorname{Im}(w_tD_xf_1)
=-\frac{B_t(1+\lambda_t^2)(1-t^2)}{8t}<0.
\]

It therefore cannot equal the required real scalar charge one. Also

\[
\operatorname{Im}(f_1-1)
=-\frac{2\lambda_t(2-\lambda_t^2)}{(1-\lambda_t^2)^2}<0,
\]

so (9) has a nonzero imaginary gauge force and is not a gauge saddle. In particular, (10) cannot be turned into an original coefficient lower bound by treating the remaining scalar and gauge integrations as subquadratic factors.

The complementary [joint Gaussian result](joint-gaussian-contour.md) identifies a related obstruction before transverse extraction: the optimally centered complete Gaussian fiber already has absolute integral equal to the original gauge-integrand modulus. Together, these two completed fiber calculations show precisely why an additional signed gauge/scalar integration or a genuinely coupled change of the gauge cycle is required. They do not exclude such a change.

## Complete binary-radius current

The second result makes one nonlocal gauge deformation exact. Let \(N=k+l\), let \(a\in\mathbb T^k\), \(b\in\mathbb T^l\) be internal block eigenvalues, and let \(\zeta\) be their relative center. Assume

\[
|u|=|v|=|p|=t<|x|<1,
\qquad t<c<|x|.
\tag{14}
\]

Put

\[
P_x(w)=\frac{(1-w)(1-w^{-1})}
{(1-xw)(1-xw^{-1})},
\quad
L_m=p_m(a)p_{-m}(b),
\quad R_m=\overline{L_m},
\]
\[
\Delta_m=x^m+x^{-m}-2,
\qquad \gamma_m=\Delta_m+g_m.
\tag{15}
\]

If \(H_d(v)\) is defined by

\[
\exp\left(\sum_{m\ge1}\frac{v_mz^m}{m}\right)
=\sum_{d\ge0}H_d(v)z^d,
\tag{16}
\]

then the full separated-center period is exactly

\[
\boxed{
J_c(a,b)=x^{-kl}\sum_{d\ge0}
H_d((\gamma_mL_m)_{m\ge1})
H_d((g_mR_m)_{m\ge1}).}
\tag{17}
\]

The sum converges absolutely at fixed rank, uniformly on the compact internal tori. It is independent of \(c\) throughout the annulus (14). Thus changing the separated radius within this chamber does not optimize its signed value.

All crossed scalar poles are

\[
\zeta_{ij}=x b_j/a_i.
\]

Writing \(J_1\) for the original relative-center period, the exact completion is

\[
\boxed{J_1(a,b)=J_c(a,b)+\mathscr R(a,b).}
\tag{18}
\]

The [binary-radius proof](binary-radius-current.md) gives \(\mathscr R\) as a finite full-source residue sum and a confluent divided difference. This grouping includes coincident poles. Its individual simple-pole summands can diverge when contacts merge; the grouped current is regular and is the quantity that may be integrated.

The original index is the remaining block integral of (18), multiplied by the exact within-block source and scalar factors and by

\[
\frac{(1-x)^{-(N-1)}}{N!}
\exp\left(-\sum_{m\ge1}\frac{g_m}{m}\right).
\tag{19}
\]

In particular, the SU subtraction occurs once. No spectator interaction or contact term has been dropped.

At rank two, the remaining block integration is explicit:

\[
\boxed{
I_2-I_2^{(1,c)}
=-\frac1{2x(1+x)}
\exp\left[
\sum_{m\ge1}\frac{g_m}{m}
\bigl(1+x^m+x^{-m}\bigr)\right].}
\tag{20}
\]

This is nonzero throughout (14), including
\(x=r(3+4i)/5\), \(u=v=it\), \(p=t\), \(q=-xt\), and has a finite nonzero limit as \(r\uparrow1\). It proves that this actual finite-radius move has a nonvanishing full-source contact on the unstable phase family. It is a finite-rank statement, not a quadratic-rate obstruction.

The helper also evaluates (17) as a positive Gram sum on a full Schur specialization. Once the spectator block energy is restored, its complete real quadratic form is nonpositive. A positive cross factor alone therefore supplies no positive full pressure on that slice.

## Remaining coupled estimate

The signed three-transverse period closes the finite transverse-radius option when gauge and scalar-phase modulus are taken afterward. The binary-radius identity closes the scalar-contact bookkeeping for one genuine gauge move. Neither controls the remaining signed block integral of the combination (17)–(18), or its scalar coefficient.

The usable next object is that **completed combination**, with the fixed spectator measure and SU factor (19). A pressure estimate on \(J_c\) alone, on one residue, or on a favorable local saddle would not bound it. No new entropy equality region, benchmark separation, or counterexample to the original proposition is claimed.
