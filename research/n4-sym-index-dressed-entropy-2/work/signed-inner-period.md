# Complete signed inner period and its scalar difference current

Date: 2026-10-28. Fifteenth analytic batch, starting from e8f2f40. **The macroscopic original signed rate remains unresolved.** A new rational fixed-phase certificate and convex reduction quantify the toric subclass of an obstruction already established in the eighth batch. All three transverse toric radii may depend on both the gauge profile and scalar phase; the scalar radius approaches one in this statement. The separate new algebraic transform eliminates all three transverse coefficient circles exactly as a finite complex-Poisson polynomial, and its Newton expansion gives an explicit finite-difference formula for every original fourth-charge coefficient. The diagonal sector has an exact signed hook spectrum, with evaluated regular-kernel cancellations. A full-gauge fixed-degree nonreal period is evaluated as a calibration. No macroscopic amplitude or improved target entropy ceiling is inferred from that calibration.

The unit entry and fifteenth coordination were read in full, together with the fourteenth continuation. The two new companions are [the fixed-phase minimax theorem](scalar-phase-minimax.md) and [the complete transverse-period transform](poisson-hook-period.md). The former has one [exact symbolic certificate](scalar-phase-minimax-certificate.py) and [saved output](scalar-phase-minimax-certificate.json). The Markdown style skill is applied. No parameter scan, unchanged certificate rerun, main-report edit, or commit was performed.

One narrow prior-record clarification was authorized and added to [strong-phase-pressure.md](strong-phase-pressure.md): its fixed \(t=1/6\) pointwise proof also permits the same physical-independent bounded original-gauge weights as its two-radius theorem. The smaller-target whole-band/exterior ceiling remains \(337/1000\); no constant or proof was changed. The new work below does not optimize those already obstructed modulus constants.

## Relation to the established complete-period obstruction

The eighth-batch [complete transverse coefficient period](complete-transverse-period.md), equations (7)–(8) and (34), already evaluates the whole signed three-fugacity coefficient on explicit gauge-density neighborhoods at macroscopic transverse charge. It proves \(\int dU\,|\mathcal T_{N,L_N}(U;r_Nx_*)|\) has lower rate \(\mathcal H_t>S_t\) at both targets, through all ranks for every \(r_N\to1\), and the gap persists on an open scalar-phase arc. Because that complete period is invariant under every homologous three-fugacity contour change, including \(U\)-dependent contours and fully retained crossed-pole currents, it already obstructs completing those three integrals and then taking gauge modulus. This is broader than the toric-radius subclass quantified below.

The new content of the minimax calculation is its single rational scalar phase shared by both targets, its global supporting-line certificate, and the exact convex reduction of three independent radii. It does not newly rule out the contour class. The Poisson/Newton transform is a new coefficientwise representation of the complete signed current; its possible use must retain the signed Haar pairing and fourth scalar extraction. Neither the old theorem nor the new certificate bounds the original signed index from below or excludes a complete coupled four-fugacity/gauge cancellation.

## Explicit fixed-phase certificate for the toric subclass

Write

\[
B\in\{544/3375,1035/21296\},\qquad
\alpha_B=(1,B,B,0),\qquad H_B=2B,
\]
\[
S_{544/3375}=\frac{8\pi\sqrt2}{75},
\qquad
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968}.
\tag{1}
\]

For fixed \(x=e^{i\theta}\), let \(M(t;\theta)\) be the complete balanced transverse maximum of \(\operatorname{Re}(f_1-1)\) on \(|u|=|v|=|p|=t\), with \(q=xuv/p\). The order of interest is \(\inf_t\sup_{\rm transverse\ phase}\) at this **fixed** scalar phase.

The companion constructs one scalar phase and one density that work for every radius:

\[
\boxed{
x_*=\frac{9722113+14970816i}{17850625}
=e^{8i\arctan(1/8)},\qquad
d\rho_0=(1+\cos\varphi)\frac{d\varphi}{2\pi}.}
\tag{2}
\]

This measure has \(z_1=1/2\) and every higher positive Fourier moment zero. Its complete source-plus-Haar energy is therefore \(\operatorname{Re}(f_1-1)/4\), with the full source retained.

Put \(a=63/65\), \(b=16/65\), \(\zeta=a+ib\), and

\[
D_t=a+bt+i(b-at),\qquad
u_t=v_t=it\,\frac{\overline{D_t}}{D_t},\qquad
p_t=q_t=-\zeta^2u_t.
\tag{3}
\]

At every \(0<t<1\), these have the required common modulus and satisfy \(p_tq_t=x_*u_tv_t\). Their complete density energy \(g(t)\) has the global supporting line

\[
g(t)\ge\lambda(t-1/8),\qquad
\lambda=\frac{4096}{4225}.
\tag{4}
\]

The exact nonnegative remainder is

\[
g(t)-\lambda(t-1/8)=
\frac{64(8t-1)^2
\{2048+12415t-32t^2-4225t^3\}}
{17850625(1-t^2)^2}.
\tag{5}
\]

The last bracket is at least \(2048+8158t>0\). This proves the bound over the whole radius interval; it is not a local Hessian calculation.

Consequently,

\[
\boxed{
\inf_{0<t<1}\left\{-H_B\log t+\frac14M(t;\theta_*)\right\}
\ge H_B\left(1+\log\frac{\lambda}{H_B}\right)
-\frac{512}{4225}
>S_B+\frac1{50}.
}
\tag{6}
\]

Both final inequalities have exact rational certificates in the companion. The construction fixes \((\rho_0,\theta_*)\) first, supplies a legal transverse point for every \(t\), and only then takes the radius infimum. No minimum and maximum are interchanged.

The strict inward family uses \(x=r x_*\), \(q=r p_t\), with \(u,v,p\) unchanged. Its radius-energy infimum has the same limiting lower bound as \(r\uparrow1\). The endpoint \(t\downarrow0\) is excluded by its Cauchy cost, and the exact \(r,t\uparrow1\) expansion is positive and coercive. Thus an endpoint radius cannot hide a smaller limiting value. The gap persists on a nonzero fixed scalar interval, with a smaller margin \(1/100\).

The theorem also realizes the witness in the whole positive inner-phase modulus current at each fixed strict radius, through all integer ranks on the legal slow scalar approach. Every source mode, scalar tail, and SU factor is included. It does not interchange a radius infimum with a rank limit. Its direct variational consequence is sufficient here: a common-radius rule based on both the scalar phase and gauge profile must choose some \(t\) at the single pair (2), and every choice pays (6).

This gives an explicit scalar-phase-dependent common-radius certificate within the already obstructed class. It supplies no lower bound on the signed inner period, index, or coefficient. The next argument includes all three independent transverse toric radii as well.

## Every transverse torus reduces to a balanced one

At fixed \(x=r x_*\), write \(\ell=(\ell_u,\ell_v,\ell_p)\) for the three logarithmic radii. Their full physical domain is the convex set

\[
\Omega_r=\{\ell_u,\ell_v,\ell_p<0:
\log r+\ell_u+\ell_v-\ell_p<0\}.
\tag{6a}
\]

For the same fixed density \(\rho_0\), let
\[
\Phi_r(\ell)=
-B(\ell_u+\ell_v)
+\max_{\text{complete transverse phase torus}}
\frac14\operatorname{Re}(f_1-1).
\]

The second term is the logarithm of the maximum modulus of
\(\exp[(f_1-1)/4]\). It is convex in \(\ell\): along a logarithmic segment, replace its real parameter by a complex strip variable. Imaginary translations only rotate the full transverse phases, and the bounded three-lines argument gives convexity. This is the same analytic principle recorded in [angular-radius-convexity.md](angular-radius-convexity.md), now applied to a fixed scalar phase and the fixed density energy.

The exact \(u\leftrightarrow v\) and \(p\leftrightarrow q\) symmetries preserve both this complete phase maximum and the equal-charge, zero-spin cost. Their commuting logarithmic maps are

\[
(\ell_u,\ell_v,\ell_p)\mapsto(\ell_v,\ell_u,\ell_p),
\qquad
\ell_p\mapsto\log r+\ell_u+\ell_v-\ell_p.
\]

Averaging their four images and using convexity gives

\[
\Phi_r(\log t,\log t,\log t+\tfrac12\log r)
\le\Phi_r(\ell),
\qquad
\log t=\tfrac12(\ell_u+\ell_v).
\]

Therefore the minima have the exact order-preserving reduction

\[
\boxed{
\inf_{\ell\in\Omega_r}\Phi_r(\ell)
=\inf_{0<t<1}
\Phi_r(\log t,\log t,\log t+\tfrac12\log r).
}
\tag{6b}
\]

The right side uses \(|u|=|v|=t\), \(|p|=|q|=\sqrt r\,t\). No phase is fixed or omitted from either maximum.

Its strict inward witness must be balanced; the family preceding (6) cannot simply be reused at its endpoint. Put \(\delta=1-r\) and use

\[
\widetilde u=\widetilde v=e^{-i\delta/2}u_t,
\qquad
\widetilde p=\widetilde q=
\sqrt r\,e^{-i\delta/2}p_t.
\tag{6c}
\]

The physical balance is exact. Its energy \(\widetilde g_r(t)\) tends uniformly to \(g(t)\) on every compact subinterval of \(0<t<1\). At the corner \(\epsilon=1-t\downarrow0\), \(\delta\downarrow0\),

\[
1-\widetilde p=
(1+i)(\epsilon+\delta/2)+O((\epsilon+\delta)^2),
\]
\[
\boxed{
\widetilde g_r(t)=
\frac{2a^3b}{(\epsilon+\delta/2)^2}
\{1+O(\epsilon+\delta)\}>0.
}
\tag{6d}
\]

The limiting numerator is \(16ia^3b\); the leading denominator square is \(2i(\epsilon+\delta/2)^2\). This proves uniform corner coercivity. At the other endpoint the Cauchy cost again diverges. The minimizing radii therefore remain in a fixed compact interval as \(r\uparrow1\), and (6b) yields

\[
\boxed{
\liminf_{r\uparrow1}\inf_{\ell\in\Omega_r}\Phi_r(\ell)
\ge H_B\left(1+\log\frac{\lambda}{H_B}\right)
-\frac{512}{4225}
>S_B+\frac1{50}.
}
\tag{6e}
\]

Thus assigning three anisotropic transverse radii to each gauge profile and scalar phase does not evade this fixed-pair modulus witness. The result concerns complete transverse toric maxima at scalar radius tending to one. It is not a statement about a non-toric contour, about changing all four radii with the full scalar Cauchy cost, or about a signed inner-period cancellation.

## Exact elimination of the complete transverse period

Use original transverse integers \(b,c\ge0\), \(d\ge-\min(b,c)\), and put

\[
h=b+c+d.
\tag{7}
\]

Outside that support the original coefficient vanishes. Let

\[
\chi_m(U)=|\operatorname{Tr}U^m|^2-1,\qquad
T_m(U)=\frac{\chi_m(U)}m,
\]
\[
\mathscr S_N(x,U)=
\exp\left[\sum_{m\ge1}\frac{\chi_m(U)}m x^m\right].
\tag{8}
\]

The full scalar factor \(\mathscr S_N\) includes the SU subtraction. All scalar modes remain in it.

For \(1\le m\le h\), define

\[
\zeta_m=-\frac{(1-x^m)\chi_m(U)}m.
\tag{9}
\]

The finite complex-Poisson functional \(\mathfrak P_{\boldsymbol\zeta}\) is defined algebraically by

\[
\mathfrak P_{\boldsymbol\zeta}
\prod_m(J_m)_{\underline{r_m}}=\prod_m\zeta_m^{r_m}.
\tag{10}
\]

No positive probability law is assumed. The parameters are complex and can be negative. Define polynomial coefficients by

\[
\mathsf H_{\mathbf J}(z)
=\prod_{m=1}^{h}(1-z^m)^{-J_m}
=\sum_{\ell\ge0}h_\ell(\mathbf J)z^\ell,
\qquad
\mathsf E_{\mathbf J}(z)=\mathsf H_{\mathbf J}(z)^{-1}
=\sum_{\ell\ge0}e_\ell(\mathbf J)z^\ell.
\tag{11}
\]

Here \(e_\ell\) is signed elementary: it is the coefficient of the reciprocal series itself. With negative subscripts zero, put

\[
\boxed{
\mathcal P_{b,c,d}(\mathbf J;x)
=\sum_{k=\max(0,-d)}^{\min(b,c)}
x^k h_{k+d}(\mathbf J)h_k(\mathbf J)
e_{b-k}(\mathbf J)e_{c-k}(\mathbf J).
}
\tag{12}
\]

The full original inner coefficient at every fixed original gauge matrix is

\[
\boxed{
[u^bv^cp^d]F_N(x,u,v,p;U)
=\mathscr S_N(x,U)\,
\mathfrak P_{\boldsymbol\zeta(U,x)}
\mathcal P_{b,c,d}(\mathbf J;x).
}
\tag{13}
\]

This is a complete three-circle Cauchy identity. The proof retains
\[
f_m=x^m+(x^m-1)
\left\{\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}-1\right\},
\qquad q=xuv/p.
\]
The corresponding complex-Poisson generating identity converts the regular source into
\(\mathsf E_{\mathbf J}(u)\mathsf E_{\mathbf J}(v)
\mathsf H_{\mathbf J}(p)\mathsf H_{\mathbf J}(xuv/p)\).
The \(p^d\) constant-term pairing forces the two denominator indices to be \(k+d,k\), giving (12) before any modulus.

The finite head is exact: every nonconstant transverse term in mode \(m>h\) has grade greater than the requested \(h\), so all those modes contribute their entire scalar factor in (8). No physical mode is approximated or discarded.

If \(\chi_N(U)\) is any bounded physical-fugacity-independent common-rotation-invariant original-gauge weight, the complete weighted inner period is

\[
C_{N;b,c,d}^{\chi}(x)=
\int_{SU(N)}
\chi_N(U)\mathscr S_N(x,U)
\mathfrak P_{\boldsymbol\zeta(U,x)}
\mathcal P_{b,c,d}(\mathbf J;x)\,dU.
\tag{14}
\]

The original finite neutral band is among the permitted weights. Formula (14) does not replace its weight by unweighted Haar measure. It retains the whole scalar and gauge cycles, and applies to neighboring off-diagonal transverse charges as well as the exact diagonal target. Partial external phase masks have not been transported.

## A finite-difference formula for the fourth charge

The new polynomial also gives a concrete exact version of the scalar convolution. Assign weight \(m\) to \(J_m\). Its weighted degree is at most

\[
(k+d)+k+(b-k)+(c-k)=h.
\tag{15}
\]

Let \(\Delta_m P(\mathbf J)=P(\mathbf J+\mathbf e_m)-P(\mathbf J)\). The finite multivariate Newton expansion is

\[
\mathcal P_{b,c,d}(\mathbf J;x)
=\sum_{\mathbf r:\,\sum_m mr_m\le h}
(\Delta^{\mathbf r}\mathcal P_{b,c,d})(0;x)
\prod_m\binom{J_m}{r_m}.
\tag{16}
\]

Each forward-difference coefficient is an explicitly finite polynomial,

\[
(\Delta^{\mathbf r}\mathcal P_{b,c,d})(0;x)
=\sum_{k=0}^{\min(b,c)}d_{\mathbf r,k}x^k,
\qquad d_{\mathbf r,k}\in\mathbb Z.
\tag{17}
\]

Its integrality follows by evaluating the complete and reciprocal products in (11) at nonnegative integer cycle counts before taking finite differences. The exact functional (10) gives
\(\mathfrak P_{\boldsymbol\zeta}\binom{\mathbf J}{\mathbf r}
=\boldsymbol\zeta^{\mathbf r}/\mathbf r!\).
Hence every term is finite before the gauge integral or any rank limit.

Define the actual pure-adjoint scalar characters

\[
\mathscr S_N(x,U)=\sum_{A\ge0}\mathsf S_{N,A}(U)x^A,
\qquad \mathsf S_{N,A}=0\quad(A<0),
\tag{18}
\]

and the scalar backward-difference operators

\[
(\nabla_m \mathsf S)_{A}
=\mathsf S_{N,A}-\mathsf S_{N,A-m}.
\tag{19}
\]

These are characters of symmetric powers of the original traceless adjoint before differencing. Write
\[
|\mathbf r|=\sum_mr_m,\quad
\chi_{\mathbf r}(U)=\prod_m\chi_m(U)^{r_m},\quad
z_{\mathbf r}=\prod_m m^{r_m}r_m!.
\]

Combining (9), (13), and (16)–(19) performs the fourth scalar coefficient extraction exactly:

\[
\boxed{
\begin{aligned}
c_N^\chi(A,b,c,d)
={}&
\sum_{\substack{\mathbf r:\,\sum_m mr_m\le h\\
0\le k\le\min(b,c)}}
\frac{(-1)^{|\mathbf r|}d_{\mathbf r,k}}{z_{\mathbf r}}
\\
&\times
\int_{SU(N)}
\chi_N(U)\chi_{\mathbf r}(U)
\left(\prod_m\nabla_m^{r_m}\mathsf S\right)_{A-k}(U)\,dU .
\end{aligned}}
\tag{20}
\]

All differences commute. To check the identity, multiplying (18) by
\(\prod_m(1-x^m)^{r_m}\) produces exactly the difference in (20), while the remaining \(x^k\) gives the shift \(A-k\). This is an algebraic coefficient identity in the original chamber. It does not require a scalar-boundary continuation, a contour crossing, or an interchange with a rank limit.

Every Poisson order and every scalar shift in this finite sum remains. The largest possible scalar shift is \(h+\min(b,c)\), reproducing the known sharp regular-source degree bound. No new degree theorem is claimed. At \(b=c=L,d=0\), it is \(3L\); at the larger target the scalar indices can all remain macroscopic, with lower scale \((1-3B_\star)N^2=(581/1125)N^2\). Thus the differences do not annihilate the desired coefficients merely by falling outside scalar support.

The advantage over an unspecified polynomial numerator is that (20) preserves the actual signs and gives every scalar difference as a product of physical Adams-mode differences. It is an exact interface for the microcanonical scalar and parity-preserving routes. The required signed Haar pairing in this formula is still unestimated at \(h\asymp N^2\).

For positive transverse grade, \(\mathcal P_{b,c,d}(0;x)=0\), so every surviving term of (16) has at least one factor \(1-x^m\). This recovers the common \(1-x\) factor of the full regular transverse coefficient. Its pole-order reduction at the unit root is already part of the scalar-packet work; it is not a new entropy estimate.

## Complete contact compatibility

After the whole transverse extraction, the expected polynomial in (13) is a finite symmetric Laurent polynomial of the full original particle alphabet, invariant under common scaling. At fixed rank and physical grade it therefore introduces no additional pole on the nonzero annuli used by the scalar prefix-contact construction.

The independently owned [contact-transverse interface](contact-transverse-period.md) proves the exact unweighted lift on both strict quarter-root arcs. Every string length \(1,2,3,4\), singleton occupation, birth face, terminal contact, and deformed bulk is retained. At a contact the same polynomial is evaluated on the complete fused alphabet, with
\[
\zeta_m=-\frac{1-x^m}{m}(P_mP_{-m}-1).
\]
The scalar prefactor is \((1-x)x^{-N(N-1)/2}\). The old external \(e^{-G}\) is absent because its singlet subtraction has already been extracted inside this polynomial; retaining it would double count that source term.

This gives a complete contact realization of the same signed inner period before its scalar coefficient extraction. It does not carry an arbitrary hard original-gauge weight onto the contact graph, and it does not extend the quarter-root formula to the rest of the scalar circle. The entire outside-arc current remains the original expression (14). No uniform macroscopic bound for the Laurent polynomial or its full occupation sum is supplied by this compatibility identity.

## The complete diagonal hook pairing retains its signs

For \(b=c=L,d=0\), introduce the virtual alphabet

\[
p_n(\mathcal A_{\mathbf J})=\sum_{m\mid n}mJ_m,\qquad
R_j=s_{(L-j,1^j)}(\mathcal A_{\mathbf J}),
\quad0\le j<L.
\tag{21}
\]

The Pieri identity rewrites the **whole** diagonal polynomial as

\[
\boxed{
\mathcal P_L=
(1+x)\sum_{j=0}^{L-1}x^{L-j-1}R_j^2
+2\sum_{j=1}^{L-1}x^{L-j}R_jR_{j-1}.
}
\tag{22}
\]

With \(S_j=x^{(L-j-1)/2}R_j\), its tridiagonal matrix has diagonal \(1+x\) and neighboring entries \(\sqrt x\). Its exact signed eigenvalues are

\[
\boxed{
\lambda_k(x)=1+x+2\sqrt x
\cos\frac{k\pi}{L+1},\qquad1\le k\le L,
\qquad
\det M_L(x)=1+x+\cdots+x^L.
}
\tag{23}
\]

The companion supplies the full sine-transform coordinates \(Y_k\), giving
\(\mathcal P_L=\sum_k\lambda_kY_k^2\).
The original signed pairing is consequently

\[
\boxed{
C_{N;L,L,0}^{\chi}(x)=
\int\chi_N\mathscr S_N\,
\mathfrak P_{\boldsymbol\zeta(U,x)}
\left[\sum_{k=1}^{L}\lambda_k(x)Y_k(\mathbf J,x)^2\right]dU.
}
\tag{24}
\]

The squares here are bilinear, the Poisson functional is complex, and the coefficients at a unit scalar phase have mixed real signs after removing a common phase. Neither a positive trace norm nor a componentwise modulus is substituted.

Equation (22) evaluates one genuine cancellation: the entire diagonal-hook channel has a factor \(1+x\), so all its terms cancel simultaneously at \(x=-1\) in the regular coefficient polynomial. The full adjacent-hook term remains. If \(x=\omega\ne1\) and \(\omega^{L+1}=1\), one kernel eigenchannel vanishes simply; in particular \(x=i\), \(L\equiv3\pmod4\), has the exact null channel \(k=3(L+1)/4\).

These kernel zeros do not delete the scalar-pole current. The full scalar factor in (8) is still present. A vanishing algebraic factor can lower a scalar pole order while leaving a nonzero principal part after gauge integration. All strict-disk currents and their complete normal jets are retained in (14), (20), and (24). The hook simplification is diagonal only; neighboring physical window charges keep (12).

## Evaluated calibration and its strict limit

The companion integrates the first transverse degree completely, over the whole original gauge group. For every \(N\ge1\) and \(|x|<1\),

\[
\boxed{
[u v p^0]I_N(x,u,v,p)=\frac{Q_N(x)}{D_N(x)},
\qquad D_N(x)=\prod_{j=2}^{N}(1-x^j),
}
\tag{25}
\]
\[
Q_N(x)=(1+x)
\left[1-x+x^2-x^{N-1}-2x^{N+1}
+(1+x)x^{2N-1}\right].
\tag{26}
\]

This includes the full finite-rank correction and exact SU subtraction. At the actual native scalar sequence \(x_N=\pm i e^{-1/\log(N+e)}\),

\[
[u v p^0]I_N(x_N)=
\frac{1+x_N^3}{\prod_{j=2}^{\infty}(1-x_N^j)}
\left\{1+
O\!\left(\log(N+e)e^{-(N-1)/\log(N+e)}\right)\right\}.
\tag{27}
\]

It is eventually nonzero and has ordinary quadratic rate zero through all ranks. This is a full nonreal scalar-fiber amplitude at **fixed** transverse degree. It is a calibration of the signed transform, not a statement about \(L=\lfloor BN^2\rfloor\). A general gauge weight keeps the exact conditional formula but does not permit the unweighted Hall–Littlewood moments used in (25).

## Remaining complete current

Equations (6) and (6e) give the explicit rational minimax certificate for the toric subclass of the prior complete-period obstruction. The new signed representation is the complete current (14), with its full diagonal form (24) and original four-charge finite-difference extraction (20). For the original unweighted current, taking gauge modulus after this transform remains subject to the eighth-batch lower bound; algebraic elimination of the three fugacity circles does not evade it. No such lower bound is inferred for an arbitrary inserted gauge weight.

What is missing is a signed large-rank estimate of the entire Poisson–hook–Haar pairing at transverse grade of order \(N^2\). The evaluated low-degree period, regular-kernel zero, unit-root jet, and old two-scalar endpoint do not supply that estimate. The full scalar phase complement, every off-diagonal window charge, and every original gauge configuration remain.

The existing complete ceilings below \(733/1000\) and \(337/1000\) are unchanged. No original equality region, macroscopic native amplitude, or counterexample is claimed. The useful continuation is to exploit the coherent finite-difference or hook pairing while keeping its signs through the Haar and scalar extraction; replacing it by an unsigned norm would return to the comparison problem that motivated this batch.
