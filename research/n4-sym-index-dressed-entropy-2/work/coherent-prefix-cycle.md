# Coherent prefix cycle

Date: 2026-10-28. Fifteenth analytic batch. **A complete coherent family of the unfiltered, all-occupation contact saddle is evaluated: every mean-zero common-center character combination of subquadratic total variation has zero added-one quadratic pressure. Its full neutral residual is an explicit error-function current, with the original rank and every contact face retained.** The neutral current still carries the unknown native rate. Its positive gauge-modulus floor survives the center integration, so this resummation does not by itself solve that rate.

The entry, fifteenth coordination note, and preceding full-current record were read. The weighted scalar theorem and global zero endpoint are inputs. This note does not improve their modulus comparison or introduce another singleton/Poisson cutoff. It also does not assert trace class for any intersecting Cauchy kernel, alter a Hardy projection, or use an auxiliary rank-four determinant. New derivations await independent review.

## Original all-occupation functional

Keep the strict quarter-root domain
\[
x=e^{-\delta+i(\sigma\pi/2+\eta)},\qquad
\sigma=\pm1,\quad |\eta|\le\delta/4,\qquad
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\]
\[
g_m=(1-x^m)\left[
1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}
\right],
\quad G=\sum_mg_m/m,
\]
\[
\delta_N=\frac1{\log(N+e)},\qquad
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\}.
\tag{1}
\]
Use the complete prefix domains and graph
\[
z_a=e^{i\theta_a+\sigma\varepsilon_N\sin\theta_a},\qquad
A_L=\{\theta:
\sigma\varepsilon_N[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N,\
1\le j<L\},\quad
\alpha=\sigma\pi/2+\eta.
\tag{2}
\]
Every ordered list has \(L_a\in\{1,2,3,4\}\), \(\sum_aL_a=N\), and its full original-particle alphabet is
\[
\mathcal P_{\boldsymbol L}=\{x^jz_a:0\le j<L_a\}.
\]
The contact functional is
\[
\begin{split}
\mathfrak C_N[H]
={}&(1-x)e^{-G}x^{-N(N-1)/2}
\sum_{\ell=1}^N\frac{(-1)^{N-\ell}}{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}\\
&\quad\times\int_{\prod_a A_{L_a}}
\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]
H(\mathcal P_{\boldsymbol L})
\prod_a\frac{dz_a}{2\pi iz_a}.
\end{split}
\tag{3}
\]
This is the accepted finite relative-chain identity with all birth, terminal, and scalar-contact faces completed. All terms in this note are ordinary completed \(L^1\) values on those domains. No occupation is selected or dropped.

Write
\[
\mathcal B_{\ge2}=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m},
\qquad b=\sqrt{g_1},
\]
\[
R(w)=\int_0^\infty2s e^{-s^2+ws}\,ds,
\]
\[
E(w)=
\begin{cases}
R(w),&\operatorname{Re}w\le0,\\
R(-w),&\operatorname{Re}w>0,
\end{cases}
\qquad
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}
 \sqrt\pi\,w e^{w^2/4}.
\tag{4}
\]
Thus \(R=E+S\) and \(|E|\le1\). All Gaussian fields are unmasked. The original SU subtraction is the single factor already displayed in (3).

## Complete center character

For a real common-center orientation \(\gamma\), put
\[
A=bP_1,\qquad B=bP_{-1},\qquad
w_\gamma=Ae^{i\gamma}+Be^{-i\gamma},
\]
\[
\mathcal S_N(\gamma)
=\mathfrak C_N[e^{\mathcal B_{\ge2}}S(w_\gamma)],
\qquad
\mathcal E_N(\gamma)
=\mathfrak C_N[e^{\mathcal B_{\ge2}}E(w_\gamma)].
\tag{5}
\]
The exact full-current relation is
\[
\boxed{I_N=\mathcal S_N(\gamma)+\mathcal E_N(\gamma)}
\tag{6}
\]
for every \(\gamma\).

To justify the orientation independence, perform the common center rotation on the original unitary cycle before the prefix deformation. The scalar interaction, every higher completed mode, and the SU subtraction are invariant. The first source becomes \(Ae^{i\gamma}+Be^{-i\gamma}\). At fixed radial first field, the rotation changes no Gaussian radius; after its complete integration the first factor is \(R(w_\gamma)\). Apply the full accepted prefix identity to this entire source. Thus (6) is an equality of full canonical periods, not an assumed invariance of one restricted prefix arc.

The weighted scalar theorem absorbs the entire higher bath. Since \(|E(w_\gamma)|\le1\), its proof is uniform in \(\gamma\):
\[
\boxed{
\sup_{\gamma\in\mathbb T}|\mathcal E_N(\gamma)|
\le e^{o(N^2)}.
}
\tag{7}
\]
The estimate is uniform on both quarter arcs and the complete transverse phase torus. Every physical higher mode remains: fixed finite-head absorption is followed by the complete geometric tail and then by the limit in the head degree.

Let \(\nu_N\) be any complex finite measure on the orientation circle, independent of the gauge configuration, satisfying
\[
\nu_N(\mathbb T)=0,\qquad
\log(1+\|\nu_N\|_{\mathrm{TV}})=o(N^2).
\tag{8}
\]
Then the entire coherent family
\[
\mathcal Q_N[\nu_N]
=\int_{\mathbb T}\mathcal S_N(\gamma)\,d\nu_N(\gamma)
\]
obeys the exact cancellation identity and evaluated rate
\[
\boxed{
\mathcal Q_N[\nu_N]
=-\int_{\mathbb T}\mathcal E_N(\gamma)\,d\nu_N(\gamma),
\qquad
\limsup_NN^{-2}\log(1+|\mathcal Q_N[\nu_N]|)=0.
}
\tag{9}
\]
This includes arbitrary rank-dependent combinations of nonzero center characters. It is a coherent sum before taking its modulus; an absolute sum of individual character coefficients is not substituted.

In particular, with \(P_0\) denoting the uniform orientation average,
\[
\boxed{
\mathcal S_N(0)-P_0\mathcal S_N
=P_0\mathcal E_N-\mathcal E_N(0),
\qquad
\log\!\left(1+
|\mathcal S_N(0)-P_0\mathcal S_N|\right)=o(N^2).
}
\tag{10}
\]
The full nonneutral character family also has a uniform Abel completion. If \(P_r\) is the Poisson kernel, the signed measure
\((P_r(\gamma)-1)d\gamma/(2\pi)\) has mean zero and total variation at most two, uniformly in \(0<r<1\). Its current includes every nonzero Fourier character with weight \(r^{|j|}\), and has the same zero-pressure bound for any rank-dependent \(r_N\uparrow1\). No absolute sum of character coefficients or exchange with an unproved boundary limit is used. The direct signed-measure identity (10) needs no Abel limit.

The character index here is an auxiliary common-center Fourier index. It is not an original external charge, Poisson degree, contact length, or independent rank.

## Exact neutral angular integral

The neutral residual is explicit at every particle configuration. Define
\[
V=A+\overline B.
\]
If \(V\ne0\), set
\[
z_*=\frac{|A|^2+|B|^2+2AB}{2|V|},
\qquad
d_*^2=\frac{(|A|^2-|B|^2)^2}{4|V|^2}.
\tag{11}
\]
Then
\[
\operatorname{Re}z_*=\frac{|V|}{2}>0,\qquad
z_*^2=AB+d_*^2,\qquad d_*^2\ge0.
\tag{12}
\]
If \(V=0\), define \(z_*=0\), \(d_*^2=|A|^2\); then \(B=-\overline A\), and (12) still holds.

The exact pointwise angular integrals are
\[
\boxed{
\frac1{2\pi}\int_0^{2\pi}S(w_\gamma)\,d\gamma
=e^{AB}\operatorname{erf}(z_*),
}
\]
\[
\boxed{
\frac1{2\pi}\int_0^{2\pi}E(w_\gamma)\,d\gamma
=e^{AB}\operatorname{erfc}(z_*).
}
\tag{13}
\]
For \(V\ne0\), write \(\vartheta=\arg V\) and
\(\psi=\gamma+\vartheta\). The positive half-plane is exactly
\(-\pi/2<\psi<\pi/2\). Put
\[
C=Ae^{-i\vartheta}+Be^{i\vartheta}=2z_*.
\]
Along that half-arc,
\[
w_\gamma^2+(w_\gamma')^2=4AB,\qquad
w_\gamma''=-w_\gamma.
\]
Its two derivative endpoints are \(C\) and \(-C\). Therefore
\[
\int_{\operatorname{Re}w_\gamma>0}
w_\gamma e^{w_\gamma^2/4}\,d\gamma
=e^{AB}\int_{-C}^{C}e^{-s^2/4}\,ds,
\]
which proves the first identity in (13). The full \(R\) average is \(e^{AB}\), by its absolutely convergent power series or by completing the original complex Gaussian. Subtracting proves the second identity. If \(V=0\), the saddle is zero for every orientation and the full average is \(e^{-|A|^2}\), agreeing with the stated convention.

The endpoint average has the sharper pointwise bound
\[
\boxed{
|e^{AB}\operatorname{erfc}(z_*)|
=e^{-d_*^2}|e^{z_*^2}\operatorname{erfc}(z_*)|
\le e^{-d_*^2}\le1.
}
\tag{14}
\]
Here
\[
e^{z^2}\operatorname{erfc}(z)
=\frac2{\sqrt\pi}\int_0^\infty e^{-s^2-2zs}\,ds,
\qquad \operatorname{Re}z\ge0.
\]
No Gaussian field or center sector is omitted in this completion.

Define the actual neutral contact current
\[
\boxed{
\mathcal N_N
=\mathfrak C_N\!\left[
 e^{\mathcal B_{\ge2}+g_1P_1P_{-1}}
 \operatorname{erf}(z_*)\right].
}
\tag{15}
\]
Its complete residual is
\[
\overline{\mathcal E}_N
=\mathfrak C_N\!\left[
 e^{\mathcal B_{\ge2}+g_1P_1P_{-1}}
 \operatorname{erfc}(z_*)\right].
\]
Equations (6), (13), and (14) give
\[
\boxed{
I_N=\mathcal N_N+\overline{\mathcal E}_N,\qquad
\log(1+|\overline{\mathcal E}_N|)=o(N^2),
}
\]
\[
\boxed{
\mathcal S_N(0)=\mathcal N_N+\mathcal Q_N,\qquad
\log(1+|\mathcal Q_N|)=o(N^2),
}
\tag{16}
\]
where \(\mathcal Q_N=\mathcal S_N(0)-P_0\mathcal S_N\) is the complete family in (10). Thus the lower and upper added-one native pressures of \(I_N\), the original unfiltered all-occupation saddle, and the explicit neutral current (15) agree. The neutral pressure itself has not been evaluated.

This interface retains the original one-rank source \(e^{g_1Y}\). In particular, adding the bounded neutral endpoint returns exactly that source before any one-rank Laguerre expansion is made. It does not introduce a second rank or replace the Hardy projection used by the separate wall current.

## Exact angular cancellation scale

The angular resummation has a precise pointwise exponential debit. Put
\[
q=\operatorname{Re}(AB),\qquad
D=|A|^2-|B|^2.
\]
Since
\[
\operatorname{Re}\frac{w_\gamma^2}{4}
=\frac q2+\frac14
 \operatorname{Re}\{(A^2+\overline B^2)e^{2i\gamma}\},
\]
one has
\[
\boxed{
\max_\gamma\operatorname{Re}\frac{w_\gamma^2}{4}
=\frac q2+\frac14\sqrt{4q^2+D^2}.
}
\tag{16a}
\]
When \(q>0\), a maximizing orientation or its antipode lies in the saddle half-plane. If \(A,B\) scale linearly with rank and \(q/N^2\) stays positive, the angular total variation has this quadratic exponent. The coherent neutral integral instead has exponent \(q\), because (13)--(14) give
\[
e^q-1\le
|e^{AB}\operatorname{erf}(z_*)|
\le e^q+1.
\]
Thus the exact angular cancellation debit is
\[
\boxed{
\Delta_{\mathrm{ang}}
=\frac{\sqrt{4q^2+D^2}-2q}{4}\ge0.
}
\tag{16b}
\]
It vanishes when \(|A|=|B|\).

On every actual shrinking-graph alphabet,
\[
\bigl||P_1|^2-|P_{-1}|^2\bigr|
\le
|P_1-\overline{P_{-1}}|
(|P_1|+|P_{-1}|)
\le2N^2\sinh(2\varepsilon_N).
\]
Consequently, for \(q>0\),
\[
0\le\Delta_{\mathrm{ang}}
\le|D|/4
\le\frac{|g_1|}{2}N^2\sinh(2\varepsilon_N)
=o(N^2).
\tag{16c}
\]
The common-center average therefore does not supply a uniform quadratic debit on this graph. On the even paired native witness below, \(P_1=P_{-1}\), so the debit is exactly zero before taking the limit.

## General center-loop completion

The common-center sewing extends to any completed one-dimensional center contour. Let \(\mathcal C\subset\mathbb C^*\) be a closed piecewise smooth cycle of winding number \(n_{\mathcal C}\), and define its logarithmic variation
\[
L(\mathcal C)=\frac1{2\pi}\int_{\mathcal C}\frac{|d\zeta|}{|\zeta|}.
\]
At fixed \(A,B\),
\[
\boxed{
\frac1{2\pi i}\int_{\mathcal C}
 R(A\zeta+B/\zeta)\,\frac{d\zeta}{\zeta}
=n_{\mathcal C}e^{AB}.
}
\tag{17}
\]
The integrand is holomorphic on \(\mathbb C^*\). Its constant Laurent coefficient is \(e^{AB}\); every positive and negative Laurent power is retained. This proves the identity for arbitrary homologous cycles, including multiple arcs with all connecting pieces present.

Split the integrand using the same exhaustive \(R=E+S\) identity along the cycle. The complete endpoint satisfies
\[
\left|\frac1{2\pi i}\int_{\mathcal C}
 E(A\zeta+B/\zeta)\,\frac{d\zeta}{\zeta}\right|
\le L(\mathcal C).
\tag{18}
\]
Thus every winding-zero coherent center cycle with
\(\log(1+L(\mathcal C_N))=o(N^2)\) has zero pressure after the full prefix functional. A winding-one cycle gives exactly \(e^{AB}\) minus this controlled endpoint.

The cycle may be chosen measurably as a function of the final particle configuration, provided its winding is fixed, its logarithmic variation has the stated uniform bound, and the loops lie in a common compact annulus of \(\mathbb C^*\) at each fixed rank. The annulus may depend on rank. These conditions permit the fixed-rank exchanges; no contour end at zero or infinity is discarded. Equation (17) is then a pointwise identity applied after the complete scalar contour is established. No gauge-dependent hard boundary is transported through the gauge deformation.

This identifies the limit of center-fiber deformations. Every winding-one choice preserves the same neutral factor \(e^{g_1Y}\). It can change only the endpoint term in (18). Further signed gain must involve integration of the gauge-invariant neutral variable and the scalar contact structure, rather than a different winding-one center contour alone.

## Native modulus obstruction after coherent center integration

The neutral current still has an above-allowance gauge-modulus carrier. This statement concerns the actual neutral integrand (15), not an uncompleted Gaussian estimate.

Use the native \(t=1/4\) phase, where
\[
\operatorname{Re}g_1^0
=\frac{186-16\sqrt2}{321-136\sqrt2}>\frac54.
\tag{19}
\]
In the genuine all-singleton term, choose the positive even density
\[
d\rho(\theta)=\frac{1+(4/5)\cos\theta}{2\pi}\,d\theta.
\tag{20}
\]
Its only positive Fourier moment is \(b_0=2/5\). Paired quantiles \(\theta,-\theta\), with an extra \(\theta=0\) for odd rank, give an all-rank sequence of configurations converging to this density. The graph obeys
\[
z_\varepsilon(-\theta)=z_\varepsilon(\theta)^{-1},
\]
so these paired configurations have \(P_1=P_{-1}\) exactly. Small boxes of width \(N^{-3}\) around them have logarithmic volume \(-O(N\log N)\), and keep \(P_1-P_{-1}=O(N^{-2})\).

On these boxes,
\[
P_1/N,\ P_{-1}/N\to b_0,\qquad
P_m/N,\ P_{-m}/N\to0\quad(m\ge2),
\]
\[
\frac1{N^2}\log|\det K_x|\ge-b_0^2+o(1).
\tag{21}
\]
For the scalar lower estimate, the quasiuniform paired quantiles control the self logarithm by its Riemann sum. The cross logarithm is bounded above and upper semicontinuous after truncation, so approaching scalar contacts can only improve the required lower bound. Its limiting Fourier energy is
\(-\sum_m(1-\cos(m\pi/2))|\widehat\rho(m)|^2/m=-b_0^2\).
All canonical and SU factors have subquadratic logarithms.

Here \(A-B=o(1)\), \(\operatorname{Re}(AB)\sim
(\operatorname{Re}g_1^0)b_0^2N^2>0\), and
\(\operatorname{Re}w_0>0\). By (14),
\[
e^{AB}\operatorname{erf}(z_*)=e^{AB}+O(1)
\tag{22}
\]
uniformly on these boxes. The complete higher bath has vanishing quadratic contribution by its full geometric envelope. Therefore the absolute gauge integral of this genuine all-singleton neutral term satisfies
\[
\boxed{
\liminf_NN^{-2}\log
\mathcal M_N^{\mathrm{neutral,bulk}}
\ge(\operatorname{Re}g_1^0-1)b_0^2
>\frac1{25}.
}
\tag{23}
\]
The same floor holds for the bulk modulus of the coherent difference in (10): on these paired boxes,
\[
S(w_0)-e^{AB}\operatorname{erf}(z_*)
=e^{AB}\bigl[\sqrt\pi(A+B)+o(1)-1\bigr],
\tag{24}
\]
whose polynomial prefactor cannot remove the quadratic exponent. Yet the complete signed current of this difference has zero pressure by (10). Thus (10) is an evaluated exponential cancellation of a nontrivial complete family, with every occupation and contact face retained.

Equation (23) also applies to any winding-one center-loop saddle from (17)--(18) whose logarithmic variation is uniformly \(e^{o(N^2)}\): on the same boxes its integrated saddle equals \(e^{AB}\) up to a subquadratic endpoint. The positive exponent survives every such completed center-fiber resummation followed by gauge modulus.

These lower bounds do not apply to the signed neutral gauge integral, its occupation sum, or an original coefficient. They show that the neutral residual still requires genuinely signed gauge/contact integration. No original native rate is inferred from the center-character cancellation.

## Remaining current

The completed result is the full mean-zero center family (9)--(10), its explicit neutral remainder (15)--(16), and the general center-loop completion (17)--(18). All source modes, all integer ranks, original SU subtraction, and complete prefix endpoints remain. The actual native all-occupation saddle has been reduced coherently, not replaced by a reference determinant.

The unknown is the signed pressure of (15), equivalently the original native index. The exact outside-phase current remains the same full neutral current with its complete endpoint error; no transverse phase or scalar-root contribution is removed here. A further argument must integrate its neutral gauge variables coherently or provide a fully completed different contour with a signed gain.
