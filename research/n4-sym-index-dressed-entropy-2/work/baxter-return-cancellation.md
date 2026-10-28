# Baxter return and the signed wall difference

Date: 2026-10-28. Tenth analytic batch. Status: evaluated ordinary dual-index bound, exact original wall-difference reduction, and source-return cocycle with a controlled two-step kernel factor. The original unstable-family pressure remains unresolved.

The complete ordinary dual index has zero quadratic pressure on a three-phase physical family containing the dual image of the unstable quarter-root point. The original index is exactly a zero-pressure reference term plus a completed signed difference between two distinct finite-wall insertions. Both multipliers, both tails, and the determinant-return correction remain in that difference. Its pressure has not been evaluated.

A separate source-transfer identity keeps the return term as an explicit associativity cocycle. On the unstable quarter-root family, the complete two-step bridge between the Macdonald and elliptic kernels has upper modulus cost \(O(\delta_NN^2)\). The underlying elliptic cycle is still a complex signed current, so this small factor does not give a relative trace estimate or an original-index pressure bound.

## Physical involution and the two insertions

The [unit entry](../ENTRY.md) and [ninth continuation](../output/ninth-continuation.md) were reread in full. The complete proofs are in [baxter-return-contour.md](baxter-return-contour.md) and [baxter-return-functional.md](baxter-return-functional.md). The finite inverse and its source compression are retained from [baxter-finite-inverse.md](baxter-finite-inverse.md).

Use the original physical source

\[
q=xuv/p,\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
A_m=\frac{1-x^m}{1-p^m}.
\tag{1}
\]

For the spectral content multiplier,

\[
d_{y,\lambda}(p,x)
=\prod_{(i,j)\in\lambda}
\frac{1-yp^{j-1}x^{1-i}}{1-yp^jx^{-i}},
\]

cell inversion and transposition give

\[
\boxed{
d_{y,\lambda}(p,x)
=\left(\frac xp\right)^{|\lambda|}
d_{1/y,\lambda'}(x,p).}
\tag{2}
\]

Macdonald duality commutes with the power-sum-diagonal source. Thus the factor in (2) moves into
\(J_m=(x/p)^mH_m\), which is again the exact physical paired source at

\[
\boxed{
(x^{\rm d},u^{\rm d},v^{\rm d},p^{\rm d},q^{\rm d})
=(p,xu/p,xv/p,x,q).}
\tag{3}
\]

The original finite-rank trace, with its length cutoff imposed before continuation, becomes

\[
\mathcal T_N^{\rm width}
=\sum_{\mu_1\le N}d_{x^{-N},\mu}(x,p)a_\mu(x,p;J),
\qquad a_\mu=[P_\mu]T_JP_\mu.
\tag{4}
\]

The ordinary dual SU\((N)\) index instead uses

\[
\mathcal T_N^{\rm row}
=\sum_{\ell(\mu)\le N}d_{p^N,\mu}(x,p)a_\mu(x,p;J).
\tag{5}
\]

Both the cutoff and the multiplier differ between (4) and (5). Each sum has its own established finite-rank completion. No unrestricted stable source product replaces either one.

The physical coordinate map also retains the original charge covector:

\[
(a_1,a_2,a_3,a_4)\mapsto
(a_2+a_3+a_4,a_2,a_3,a_1-a_2-a_3).
\tag{6}
\]

Its logarithmic Jacobian has determinant \(-1\). This coordinate identity does not equate the original finite-rank index with the ordinary dual index.

## Evaluated ordinary dual index

Fix \(|p_0|=t\), with \(t=1/4\) or \(2/9\), and let

\[
x=r e^{2i\phi},\qquad
u=p_0e^{-i\phi+i\psi},\qquad
v=p_0e^{-i\phi-i\psi},\qquad
p=p_0,\qquad q=rp_0.
\tag{7}
\]

The three phases \(\arg p_0,\phi,\psi\) are free. The requested unstable point is obtained from \(p_0=te^{-i\pi/4}\), \(\phi=-3\pi/4\), \(\psi=0\).

At the ordinary dual variables (3), put

\[
R=r^m,\quad T=p_0^m,\quad z=e^{im\phi},\quad
c=\cos(m\psi).
\]

Its complete physical mode has the form

\[
f_m^{\rm d}-1=-B K,
\qquad
B=\frac{1-T}{1-RT},\qquad
K=\frac{1-2Rzc+R^2z^2}{1-Rz^2}.
\tag{8}
\]

The new coercivity estimate is

\[
\boxed{
\operatorname{Re}K\ge\frac{1-R}{(1+R)^2}|K|^2.}
\tag{9}
\]

For a direct proof, write \(C=\operatorname{Re}z\) and
\(B_0=(1+R)^2-2R(C^2+cC)\). Then
\(\operatorname{Re}K=(1-R)B_0/|1-Rz^2|^2\).
The difference between \((1+R)^2B_0\) and the squared numerator modulus of \(K\) is concave in \(c\). At \(c=1\) it is

\[
2R(1+C)\bigl[(1-R)^2(2-C)+6R(1-C)\bigr]\ge0;
\]

the other endpoint follows by \(C\mapsto-C\). This proves (9) for every mode and all three phases.

Using \(|B-1|\le(1-R)t^m/(1-t^m)\) and completing the square gives the complete positive-real budget

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m^{\rm d}-1)]_+}{m}
\le C_t\delta,
\qquad
C_t=\frac{t^2}{(1-t)^2(1-t^2)},\quad
\delta=-\log r.}
\tag{10}
\]

Thus \(C_{1/4}=16/135\) and \(C_{2/9}=324/3773\). The entire mode tail satisfies \(\sum_m|f_m^{\rm d}|/m=O_t(\delta^{-1})\). Weyl integration with a separate Haar regulator \(e^{-\delta/N}\) then proves

\[
\boxed{
\log|I_N^{\rm d}|
\le C_t\delta N^2
+O_t\!\left(N\log(N/\delta)+\delta^{-1}\right).}
\tag{11}
\]

This includes the complete SU subtraction and every approaching derivative resonance. At \(\delta_N=1/\log(N+e)\), the ordinary dual index therefore has zero added-one quadratic pressure uniformly over the whole three-phase family. No nonvanishing or stable-amplitude assertion is needed.

## Exact original wall difference

On the single dual Macdonald space with parameters \((x,p)\), let \(\mathscr W_N\) denote the width insertion in (4), and \(\mathscr R_N\) the ordinary row insertion in (5). Define

\[
\boxed{
\mathcal D_N
=\operatorname{Tr}^{\rm comp}
\bigl((\mathscr W_N-\mathscr R_N)T_J\bigr).}
\tag{12}
\]

The completion is the difference of the two convergent finite-wall traces above. It is a signed current, with both multipliers retained.

Let \(F_N^{\rm o}\) and \(F_N^{\rm d}\) be their exact original and dual SU/reference prefactors. The companion proves two-sided logarithmic bounds \(O_t(1+\delta^{-1})\) for both on (7). Consequently

\[
\boxed{
I_N^{\rm o}
=\frac{F_N^{\rm o}}{F_N^{\rm d}}I_N^{\rm d}
+F_N^{\rm o}\mathcal D_N.}
\tag{13}
\]

The first term has the evaluated zero pressure of (11). The two triangle inequalities give the actual original reduction

\[
\boxed{
\frac1{N^2}\log(1+|I_N^{\rm o}|)
-\frac1{N^2}\log(1+|F_N^{\rm o}\mathcal D_N|)
\longrightarrow0,}
\tag{14}
\]

uniformly on (7). Both original added-one slice pressures and the corresponding three-phase suprema are those of the complete signed difference (12).

This is the connection established between the evaluated dual observable and the original insertion. It leaves \(\mathcal D_N\) unevaluated. The three-phase estimate does not supply an original four-charge coefficient bound at \(\alpha_\star\).

The closed contour and finite-square formula make its remaining terms explicit. Spectral inversion \(w=1/y\) places every corner contact inside one dual contour, while the old outer endpoint becomes an inner-contour limit around accumulating poles. It cannot be removed as a stable term. Within \(\mu\subseteq(N^N)\), complementation gives

\[
d_{x^{-N},\mu}(x,p)
=\left(\frac px\right)^{|\mu|}
\frac{d_{p^N,\mu^c}(x,p)}{d_{p^N,(N^N)}(x,p)}.
\tag{15}
\]

The complete rectangle denominator has only \(O_t(1+\delta^{-1})\) logarithmic cost. The source is still \(a_{\mu^c}\) with its stable section. The full formula in the companion retains both the tall-width tail and the wide-row tail, together with the determinant-return correction inside the square. Finite-variable complementation does not authorize dropping any of them.

## Source transfer with its return

There is an exact algebraic relation that keeps this return during source composition. For a mode sequence \(h\), define

\[
S_h=\pi_N\Gamma_h\iota_N,
\qquad \Pi_N=\iota_N\pi_N,
\qquad Q_N=1-\Pi_N.
\]

The complete return is

\[
\mathfrak R_N(h,j)=\pi_N\Gamma_hQ_N\Gamma_j\iota_N.
\]

Then

\[
\boxed{S_hS_j=S_{hj}-\mathfrak R_N(h,j),}
\tag{16}
\]

where \((hj)_m=h_mj_m\). Associativity supplies the exact cocycle identity

\[
\boxed{
\mathfrak R_N(hj,k)+\mathfrak R_N(h,j)S_k
=\mathfrak R_N(h,jk)+S_h\mathfrak R_N(j,k).}
\tag{17}
\]

These identities are degreewise finite and preserve the Macdonald section. With the actual finite inverse \(\mathscr B_N^{-1}\) and \(\mathsf K_h=S_h\mathscr B_N^{-1}\), they give the exact degreewise transfer

\[
\mathsf K_h\mathscr B_N\mathsf K_j
=\mathsf K_{hj}-\mathfrak R_N(h,j)\mathscr B_N^{-1}.
\tag{18}
\]

An analytic trace or contour use of (18) must retain its return and the stated completion. No unrestricted cyclic product estimate is inferred.

The rank-first family itself satisfies a finite multiplicative difference equation. If \(C_N(z)\) has content parameter \(y=zx^N\), and \(\mathscr D_N(s)\) is the finite Macdonald difference generator, then

\[
\boxed{
(xz;x)_N\,\mathscr D_N(pz)C_N(pz)
=(pz;x)_N\,\mathscr D_N(xz)C_N(z).}
\tag{18a}
\]

Its traced version retains characteristic-polynomial insertions. The explicit physical source-transfer ratio is recorded in the companion; neither that ratio nor cyclicity closes (18a) to a scalar equation for the desired single trace.

Pointwise multiplication of the reduced Cauchy kernels is instead additive in the source, producing \(h+j\). This operation uses the finite Hopf fusion map. Thus a product identity for four rotated scalar kernels is not already an operator convolution identity; the return (16) and the different fusion operation both have to be accounted for.

## Evaluated two-step kernel factor

The [functional companion](baxter-return-functional.md) compares the complete ordinary-Macdonald and elliptic Cauchy kernels with their input measures retained. After their scalar Cartan normalization, their off-diagonal ratio \(\mathcal R(Z,W)\) has \(\mathcal R(Z,Z)=1\). Its two-step factor is exactly

\[
\boxed{
\mathcal R(Z,W)\mathcal R(W,Z)
=\exp\left[
\sum_{m\ge1}\frac{L_m}{m}
|p_m(Z)-p_m(W)|^2\right],}
\tag{19}
\]
\[
L_m=A_m\frac{(uv)^m+q^m}{1-q^m}.
\]

On the original unstable quarter-root family

\[
x=ir_N,\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=r_Np,
\]

the complete boundary coefficients obey \(\operatorname{Re}L_m\le0\). For \(t=1/4\) and \(r_N=e^{-\delta_N}\), the full regulated estimate is

\[
\sum_{m\ge1}\frac{[\operatorname{Re}L_m]_+}{m}
\le\frac{196}{81}\delta_N.
\]

Since \(|p_m(Z)-p_m(W)|\le2N\), this yields the evaluated bound

\[
\boxed{
|\mathcal R(Z,W)\mathcal R(W,Z)|
\le\exp\left(\frac{784}{81}\delta_NN^2\right).}
\tag{20}
\]

Every physical mode remains in (19)–(20). This is an upper modulus bound for a complete kernel factor. The elliptic two-step cycle multiplying it is still complex and has no established signed estimate at the desired rate. Equation (20) supplies neither two-sided closeness to one nor a subquadratic relative error between the two signed traces.

At the same physical family, put \(\rho=e^{3\pi i/4}\), \(\tau=\rho^2=-i\), and \(\mathcal E(s)=\Gamma(p\rho s;p,q)/\Gamma(q\rho^{-1}s;p,q)\). The complete four-rotation pair product is

\[
\prod_{a=0}^3\mathcal E(\tau^as)
=\frac{\theta(-s^4;q^4)}{\theta(-s^4;p^4)},
\qquad
\sup_{|s|=1}\left|\log\frac{\theta(-s^4;q^4)}{\theta(-s^4;p^4)}\right|
\le\frac{8\delta t^4}{(1-t^4)^3}.
\tag{21}
\]

The common theta zero is removable. Passing from this pointwise product to the original trace still requires the source fusion and return in (16)–(18). No free-fermion or positive gap-probability interpretation is assumed.

## Remaining cancellation

The evaluated ordinary dual bound (11), the exact original difference (12)–(14), and the controlled factor (20) are distinct results. The first removes a complete reference contribution. The second identifies the signed current carrying the original slice pressure. The third controls one factor on an underlying signed cycle whose value remains unknown.

A pressure bound for \(\mathcal D_N\), or a relative trace estimate that keeps its endpoint, corner, and return terms together, would still be needed at the original unstable quarter root. No such estimate below \(27/1000\), below the alternative \(191/62500\) allowance, or along an infinite rank subsequence is obtained here. No original entropy equality or counterexample follows.

The exact finite-rank and periodic interfaces were shared with the cylindric-process route; its unresolved high-return functional is not substituted for an estimate in this note. No numerical scan, independent review, report edit, or commit was performed.
