# Shared anchor integration by parts

Date: 2026-10-20. The first three-slot shared-anchor contact has two explicit trace-tangent differentiation fields. Repeating integration by parts gives a complete formula containing the bulk, all six raw box faces, their normal derivative currents, and all twelve edges. The edge coefficients do not cancel by orientation. In the simple endpoint model, the mixed wall derivative has a genuine inverse-regulator term; retaining the same-side double zero removes that power but leaves a nonzero logarithm.

The universal operator identity below is established independently of the remaining full-kernel identification. Its application to the actual eight-color confluent packet is conditional on retaining the indicated numerator and the complete remaining kernel. The fixed-real-FI current, source reserve, and endpoint prescription are those of [damping-side exceptional prism](double-scalar-damping-prism.md), [boundary row source](double-scalar-boundary-row-source.md), and [clipped source transfer](double-scalar-clipped-source-transfer.md).

## Trace-tangent field

Start with the original physical coordinates and walls
\[
a=x_1-x_2-r,\qquad b=x_1-x_3-s,
\qquad T=x_1+x_2+x_3.
\tag{1}
\]
The constant fields
\[
V_r=\frac{\partial_{x_1}-2\partial_{x_2}+\partial_{x_3}}3,
\qquad
V_s=\frac{\partial_{x_1}+\partial_{x_2}-2\partial_{x_3}}3
\tag{2}
\]
satisfy
\[
(V_ra,V_rb,V_rT)=(1,0,0),
\qquad
(V_sa,V_sb,V_sT)=(0,1,0).
\tag{3}
\]
For \(K=K(a,b)\), \(\partial_rK=-V_rK\) and \(\partial_sK=-V_sK\). Both fields annihilate the original real-FI exponential \(e^{i\lambda T}\). No continued trace or Fourier parameter is introduced.

For the actual endpoint orientation set
\[
x_1=A+Q,\qquad x_2=B-P,\qquad x_3=B-R,
\qquad P,Q,R\in[0,L].
\tag{4}
\]
Absorb the fixed endpoint difference and the sign of \(r,s\) into \(z_1,z_2\), so the two walls are
\[
L_1=P+Q+z_1,\qquad L_2=Q+R+z_2,
\qquad
T=A+2B-P+Q-R.
\tag{5}
\]
The corresponding fields are
\[
\boxed{
V_1=\frac{2\partial_P+\partial_Q-\partial_R}{3},
\qquad
V_2=\frac{-\partial_P+\partial_Q+2\partial_R}{3}.
}
\tag{6}
\]
They obey \(V_iL_j=\delta_{ij}\), \(V_iT=0\), and therefore
\[
\partial_{z_i}K(L_1,L_2)=V_iK(L_1,L_2).
\tag{7}
\]

The map \((\tau_1,\tau_2)\mapsto\tau_1V_1+\tau_2V_2\) has physical-coordinate row sums \(1,2/3,1\). Hence independent \(|\tau_i|<\rho\) stay inside an ambient physical polydisc of radius \(\rho\). This gives constant source width and normalized Cauchy jet bounds without a factor growing with the jet order's number of directions. It follows directly from the fields in original coordinates and the coordinate flips (4); the signed endpoint coefficients of \(T\) are not nonnegative physical masses.

For scope, on a tree component with original trace weights \(w_j\ge0\), \(W=\sum_jw_j>0\), the trace-tangent edge map has maximum row sum \(B=\max_i\sum_j(w_j/W)d_T(i,j)\le\operatorname{diam}T\). Thus a star has \(B\le2\), and a complete bipartite contact graph admits a double-star spanning tree with \(B\le3\); independent edge parameters of radius \(\rho/B\) give normalized source jets bounded by \((B/\rho)^J\). This is not a uniform statement for arbitrary trees. On a path, the bounded translation-invariant source \(F=[1-(x_{\rm term}-x_{\rm root})/(4\rho)]^{-1}\) has edge Taylor coefficient \((J!/\alpha!)(4\rho)^{-J}\), \(|\alpha|=J\), because the endpoint difference is the sum of all path-edge parameters. Its multinomial coefficient can grow with the number of edges. The explicit three-slot map above has the sharper value \(B=1\).

## Complete second derivative

Write \(\mathcal Q=[0,L]^3\), \(u=(P,Q,R)\), and
\[
I[H]=\int_{\mathcal Q}\Phi(u)\,du,
\qquad
\Phi=e^{i\lambda T}H(u;z_1,z_2)K(L_1,L_2).
\tag{8}
\]
At first take finite regulators for which the displayed chains are clear. The same identities then retain the inherited joint-current limit. Define
\[
D_i=\partial_{z_i}-V_i.
\tag{9}
\]
For \(a\in\{P,Q,R\}\), let \(F_a^\epsilon\) be the face \(u_a=L\) when \(\epsilon=+1\), and \(u_a=0\) when \(\epsilon=-1\). Face integrals below use positive coordinate measure; the outward orientation is the explicit sign \(\epsilon\). For distinct \(a,b\), let \(E_{ab}^{\epsilon\eta}=F_a^\epsilon\cap F_b^\eta\), with the same convention.

If \(v_{ia}\) is the coefficient of \(\partial_a\) in \(V_i\), put
\[
\mathcal B_i[H]
=\sum_{a,\epsilon}\epsilon v_{ia}
\int_{F_a^\epsilon}e^{i\lambda T}HK.
\tag{10}
\]
Because the fields annihilate the FI phase,
\[
\partial_{z_i}I[H]=I[D_iH]+\mathcal B_i[H].
\tag{11}
\]
A second integration by parts gives the exact complete formula
\[
\boxed{
\begin{aligned}
\partial_{z_1}\partial_{z_2}I[H]
={}&I[D_1D_2H]
+\mathcal B_1[D_2H]+\mathcal B_2[D_1H]\\
&+\sum_{a,\epsilon}\epsilon v_{1a}v_{2a}
\int_{F_a^\epsilon}\partial_a\Phi\\
&+\sum_{a<b}\sum_{\epsilon,\eta}
\epsilon\eta
(v_{1a}v_{2b}+v_{1b}v_{2a})
\int_{E_{ab}^{\epsilon\eta}}\Phi.
\end{aligned}
}
\tag{12}
\]
There is no omitted normal face derivative. In its expanded form \(\partial_a\Phi\) differentiates the entire displayed density, including its original FI phase. It cannot be replaced by a source derivative alone.

For (6), all coefficients are explicit:
\[
\begin{array}{c|ccc}
a&P&Q&R\\ \hline
v_{1a}&2/3&1/3&-1/3\\
v_{2a}&-1/3&1/3&2/3\\
v_{1a}v_{2a}&-2/9&1/9&-2/9
\end{array},
\qquad
\begin{array}{c|ccc}
ab&PQ&PR&QR\\ \hline
v_{1a}v_{2b}+v_{1b}v_{2a}&1/9&5/9&1/9
\end{array}.
\tag{13}
\]
Thus (12) retains six face source terms of each type, six normal face derivative terms, and twelve edge terms. No vertex term is generated at this second derivative in three variables.

For clarity, with \(\chi=\mathbf1_{\mathcal Q}\),
\[
\partial_a\chi
=\delta_{u_a=0}-\delta_{u_a=L},
\qquad
\partial_a^2\chi
=\delta'_{u_a=0}-\delta'_{u_a=L}.
\tag{14}
\]
The distribution \(V_1V_2\chi\) produces exactly the last two lines of (12). This also proves that the result is independent of the order of the two integrations by parts. The edge coefficient is a **sum**
\(v_{1a}v_{2b}+v_{1b}v_{2a}\), because parameter differentiation is symmetric. The antisymmetric chain identity \(\partial^2=0\) does not cancel this distribution.

## Dependent third wall

If the kernel has a third wall
\[
L_3=P-R+t,
\tag{15}
\]
then \(V_1L_3=1\) and \(V_2L_3=-1\). For a kernel depending on all three walls, (7) is correct for the compatible parameter derivatives
\[
\widehat\partial_1=\partial_{z_1}+\partial_t,
\qquad
\widehat\partial_2=\partial_{z_2}-\partial_t.
\tag{16}
\]
Equivalently, hold \(t-z_1+z_2\) fixed. Equations (9)–(12) then use \(\widehat\partial_i\) in place of \(\partial_{z_i}\).

If \(t\) is independently fixed, the residual terms are instead
\[
\partial_{z_1}K=V_1K-\partial_tK,
\qquad
\partial_{z_2}K=V_2K+\partial_tK.
\tag{17}
\]
They must remain in the current. A dependent return wall cannot be silently absorbed into a regular source when it is polar on the same packet.

## Two exact endpoint checks

Take \(K=(L_1L_2)^{-1}\), \(\lambda=0\), and first \(H=1\). Directly integrating \(P,R\) after the mixed derivative gives
\[
\partial_{z_1}\partial_{z_2}I[1]
=\int_0^L
\left(\frac1{Q+z_1}-\frac1{L+Q+z_1}\right)
\left(\frac1{Q+z_2}-\frac1{L+Q+z_2}\right)dQ.
\tag{18}
\]
This is the complete box integral, not one selected face. At \(z_1=z_2=\varepsilon>0\),
\[
\boxed{
\partial_{z_1}\partial_{z_2}I[1]
=\frac1\varepsilon-\frac1{2L+\varepsilon}
-\frac2L\log\frac{(L+\varepsilon)^2}
{\varepsilon(2L+\varepsilon)}.
}
\tag{19}
\]
The \(1/\varepsilon\) term is genuine. All face and edge orientations in (12) have already been accounted for; they do not eliminate it.

Now retain the same-side double zero \(H=(P-R)^2\). The same direct integration gives
\[
\boxed{
\left.\partial_{z_1}\partial_{z_2}I[(P-R)^2]
\right|_{z_1=z_2=\varepsilon}
=\int_\varepsilon^{L+\varepsilon}
\left[
\frac{2L^2}{a(L+a)}
-2\log^2\frac{L+a}{a}
\right]da
=2L\log\frac L\varepsilon+O(L).
}
\tag{20}
\]
The remaining integral of the squared logarithm has a finite limit after scaling \(a/L\). The inverse-regulator power has disappeared, but a nonzero logarithm survives. Its critical partial faces are \(P=Q=0\) and \(Q=R=0\); the numerator vanishes at their common triple corner, not along either whole edge.

The endpoint estimate also tolerates unrelated imaginary regulators. If \(H=(P-R)^2A\), \(|A|\le M\), and \(z_i=i\varepsilon_i\) with \(\varepsilon_i\ne0\), the kernel contribution to the mixed derivative obeys
\[
\begin{aligned}
&\int_{\mathcal Q}
\frac{|P-R|^2|A|}
{|P+Q+i\varepsilon_1|^2
 |R+Q+i\varepsilon_2|^2}\,dP\,dQ\,dR\\
&\qquad\le
ML\left[
\log\!\left(1+\frac{4L^2}{\varepsilon_1^2}\right)
+\log\!\left(1+\frac{4L^2}{\varepsilon_2^2}\right)
\right].
\end{aligned}
\tag{21}
\]
Use \((P-R)^2\le2[(P+Q)^2+(R+Q)^2]\) and integrate the unused variable. No ratio between the two regulators is assumed. This is an endpoint-sector estimate. If a real detuning places a squared wall in the interior, its raw absolute norm can have an inverse-regulator loss; the signed identity (12) must then be retained.

## Physical numerator interface

For the indicated generic shared-anchor color choice, the two same-side physical roots have separation proportional to \(P-R\). If the **complete** confluent kernel retains the factor \((P-R)^2\), its source part can be written \(H=(P-R)^2A\) before applying (12). The resulting regular-source combinations are
\[
\begin{aligned}
D_1H&=(P-R)^2D_1A-2(P-R)A,\\
D_2H&=(P-R)^2D_2A+2(P-R)A,\\
D_1D_2H
&=(P-R)^2D_1D_2A
-2(P-R)D_2A+2(P-R)D_1A-2A.
\end{aligned}
\tag{22}
\]
Every factor still appears with the face and edge terms prescribed by (12). Estimating only its last bulk term would discard the cancellation represented by the complete current.

Equations (20)–(21) show what that double zero accomplishes in the displayed two-wall model. They do not prove that it survives the actual eight-color confluence, nor that the remaining \(A\) is regular after all dependent return walls are retained. Those are full-kernel statements. Until that identification is supplied, the unconditional result is the exact trace-tangent operator and its complete raw face incidence, together with the explicit failure of orientation-only cancellation in (19).
