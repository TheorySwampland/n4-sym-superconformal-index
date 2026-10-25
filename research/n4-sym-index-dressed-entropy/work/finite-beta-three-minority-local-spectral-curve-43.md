# Local spectral curve and physical-path branch selection

Date: 2026-10-25. Batch 43. The complete seven-branch norm has one explicitly controlled real spectral-zero curve emerging from \((s,u)=(0,1)\). The actual coarse coupling intersects it at primitive frequency
\(\theta_M=64C/M^2+O(M^{-3}+K_M)\). The [endpoint branch theorem](finite-beta-three-minority-adjacent-endpoint-43.md) assigns this zero to the escaping word with minority gaps \((3,2,3)\), not to the adjacent word. Thus a complete-family norm cannot certify the entire exterior physical path, although the adjacent branch has the required local clearance.

The curve and its explicit neighborhood use the exact [boundary coefficient certificate](finite-beta-three-minority-boundary-zero-43.json). The actual path and the positive constant \(C\) come from the [complete-source path calculation](finite-beta-outer-color-coarse-path-clearance-39.md). The derivation below introduces no new computation or frequency scan. The finite-rank consequences distinguish a frozen obstruction from exact singularity of a particular finite array.

## Exact local curve

Let \(\mathcal N(s,u)\) be the [normalized seven-branch norm](finite-beta-three-minority-whole-frequency-norm-42.json), and write

\[
v=u-1,\qquad
F(s,v)=\frac{\mathcal N(s,1+v)}{\mathcal N_u(0,1)}
=v-\frac{s}{32}+R(s,v).
\tag{1}
\]

Here \(\mathcal N_u(0,1)\ne0\), and every monomial of \(R\) has total degree at least two. Put

\[
\delta=\frac1{256},\qquad \rho=\frac\delta{16}=\frac1{4096}.
\tag{2}
\]

The retained exact rational coefficient majorants imply, throughout the complex rectangle \(|s|\le\delta\), \(|v|\le\rho\),

\[
|R(s,v)|<\frac\delta{128},\qquad
|F_v(s,v)-1|<\frac12,\qquad
\left|F_s(s,v)+\frac1{32}\right|<\frac1{64}.
\tag{3}
\]

On \(|v|=\rho\), the perturbation of \(v\) is at most
\(\delta/32+\delta/128=5\rho/8<\rho\). Rouché's theorem therefore gives exactly one zero inside that circle for every \(|s|\le\delta\). The derivative bound makes it simple, and these local solutions form a holomorphic function \(v_*(s)\). Real coefficients and uniqueness make it real for real \(s\).

The remainder estimate is a coefficient majorant, not just a bound on the boundary. Since its monomials have degree at least two, for \(0<s\le\delta\) and \(|\kappa|\le1/16\),

\[
|R(s,\kappa s)|
\le\left(\frac{s}{\delta}\right)^2\frac\delta{128}
\le\frac{s}{128}.
\tag{4}
\]

Consequently \(F(s,s/64)<0\) and \(F(s,s/16)>0\). On the real rectangle, (3) also gives \(F_v>1/2\) and \(F_s<-1/64\). Hence

\[
\boxed{
\frac{s}{64}<v_*(s)<\frac{s}{16},\qquad
\frac1{96}<v_*'(s)<\frac3{32},\qquad 0<s\le\delta.
}
\tag{5}
\]

Exact differentiation of (1), with the retained quadratic coefficients, yields

\[
\boxed{
u_*(s)=1+v_*(s)
=1+\frac{s}{32}
-\frac{345623}{36192256}s^2+O(s^3).
}
\tag{6}
\]

There is also a direct clearance estimate. Integrating \(F_v\) along the line segment from \(v_*(s)\) to \(v\), which lies in the same disk, gives

\[
\boxed{
\frac{|\mathcal N_u(0,1)|}{2}|v-v_*(s)|
\le|\mathcal N(s,1+v)|
\le\frac{3|\mathcal N_u(0,1)|}{2}|v-v_*(s)|.
}
\tag{7}
\]

Thus the local zero set and the norm's distance from it are controlled on a fixed explicit complex neighborhood.

## Boundary sheet

The [branch-norm degree proof](finite-beta-bloch-branch-norm-degree-42.md) shows that every coefficient of every normalized branch determinant has a finite Puiseux limit at \(\lambda=1\), even when the underlying roots escape. Write these seven factors as \(P_\alpha(s,\lambda)\). Since
\(\mathcal N_s(0,1)\ne0\), precisely one factor can satisfy
\(P_\alpha(0,\lambda)\to0\): if two factors did, their limiting product would vanish to order at least two in \(s\). At least one does because \(\mathcal N(0,1)=0\).

This unique vanishing factor is fixed by local monodromy. Its bounded Puiseux coefficients therefore extend holomorphically in \(\lambda\); the other six factors remain nonzero at \((s,\lambda)=(0,1)\). For small positive \(s\), the curve in (6) belongs to that distinguished factor. A zero of the complete norm must not be attributed to the adjacent branch without this sheet information.

The [endpoint theorem](finite-beta-three-minority-adjacent-endpoint-43.md) supplies the assignment. In the standard gauge \(\widehat A(z)=z^3+z^2+r z+q\), the escaping sheet starts at

\[
r(0)=-1-\sqrt2,\qquad q(0)=-(1+\sqrt2)^3.
\tag{8}
\]

Its minority sites on the uniform eighth roots can be chosen as \(\{0,3,5\}\), with cyclic gaps \((3,2,3)\). It has
\(q\sim376/[225(\lambda-1)]\) near the endpoint and consumes the simple zero of \(\mathcal N(0,u)\). The adjacent sheet starts instead at

\[
r_{\rm adj}(0)=\sqrt2-1,\qquad
q_{\rm adj}(0)=(\sqrt2-1)^3>0,
\tag{9}
\]

and remains regular and stationary-nondegenerate at \(\lambda=1\). All seven branches have been retained in the norm; the spectral distinction is an attribution within that complete family.

## Actual real crossing

Let \(t\) be the coarse mass coordinate, distinct from the frequency variable \(s\). The exact common physical coupling has two reflection-related real crossings. The crossing near \(t_0=1/6\) satisfies

\[
t_M=t_0+O(M^{-2}+MK_M),\qquad
\lambda_M(t_M)=1+\frac{C}{M^2}+O(M^{-3}+K_M),
\tag{10}
\]

where

\[
C=-\frac{\sqrt3}{\pi}\int_0^{1/6}\log(2\sin\pi x)\,dx>\frac1{12},
\qquad
K_M=\frac{100\,400^{-M}}{(1-5\,400^{-M})^2}.
\tag{11}
\]

The estimates are uniform in the original regulator. For sufficiently large \(M\),
\(u_M=\lambda_M(t_M)^2\) lies strictly between \(1\) and \(1+v_*(\delta)\). By (5), there is a unique \(s_M\in(0,\delta)\) with \(u_*(s_M)=u_M\). Inverting (6) gives

\[
\boxed{
s_M=\frac{64C}{M^2}+O(M^{-3}+K_M),\qquad
\theta_M=\frac{1-\sqrt{1-4s_M}}2
=\frac{64C}{M^2}+O(M^{-3}+K_M).
}
\tag{12}
\]

The reflected primitive frequency \(1-\theta_M\) has the same zero. This is an exact intersection at each sufficiently large stage, not just an asymptotic proximity. On the escaping sheet it violates nonzero-frequency frozen invertibility at the actual real coupling crossing.

The intersection is transverse in the two real parameters \((t,s)\). The physical path expansion gives

\[
\operatorname{Im}\frac{d}{dt}\lambda_M(t)^2\bigg|_{t=t_M}
=\frac{2\sqrt3}{M}+O(M^{-3}+K_M),
\tag{13}
\]

while \(u_*'(s_M)=1/32+O(M^{-2})\) is real and positive. On a sufficiently small fixed neighborhood, (7) consequently yields

\[
|\mathcal N(s,\lambda_M(t)^2)|
\asymp |s-s_M|+M^{-1}|t-t_M|,
\tag{14}
\]

with constants independent of sufficiently large \(M\). The real derivative of \(\lambda_M(t)^2\) is only \(O(M^{-2})\) there, so it does not spoil this anisotropic comparison. Formula (14) states the clearance away from the intersection and the absence of clearance at the intersection.

## Period and stage

For the basic doubled sixteen-site cell, the primitive block at frequency \(\Theta/2\) is singular when

\[
\boxed{\Theta_M=2\theta_M
=\frac{128C}{M^2}+O(M^{-3}+K_M).}
\tag{15}
\]

For the actual growing midpoint catalog, the fraction \(3/8\) occurs precisely when

\[
M=4r,\quad r\text{ odd},\qquad p=\frac{3r-1}{2}.
\tag{16}
\]

Its prescribed period \(4M=16r\) contains \(2r=M/2\) primitive eight-site cells. The full-period Bloch decomposition has primitive blocks \((\Theta+j)/(2r)\). For sufficiently large \(M\), the \(j=0\) block therefore has its zero at

\[
\boxed{\Theta_M^{\rm stage}=\frac M2\theta_M
=\frac{32C}{M}+O(M^{-2}+MK_M).}
\tag{17}
\]

Thus the primitive resonance scale, the basic doubled scale, and the full-stage folded scale must be distinguished. The large-stage assertion is along \(M\equiv4\pmod8\); it does not assert that the asymptotic estimate already applies at \(M=4\).

## Finite-rank implication

These consequences concern an array that selects the escaping branch at the crossing. For \(Q\) primitive repetitions of the exactly frozen cell, the periodic operator decomposes into the physical blocks \(J_M(j/Q)\). Let

\[
d_Q=\frac{\operatorname{dist}(Q\theta_M,\mathbb Z)}Q
\le\frac1{2Q}.
\tag{18}
\]

Once \(Q\) is large compared with \(M^2\), the nearest sampled frequency is nonzero. Exact finite-period singularity follows if \(d_Q=0\). Otherwise, whenever the translation-reduced finite operator is invertible, a unit kernel vector of \(J_M(\theta_M)\) and local frequency Lipschitz continuity give

\[
\|A_Q^{-1}\|\ge\frac1{L_Md_Q},\qquad
\sup_{j\ne0}s_j\|J_M(j/Q)^{-1}\|
\gtrsim\frac{Q}{L_MM^2}.
\tag{19}
\]

The constant \(L_M\) may depend on the fixed stage and physical gauge. A simple determinant zero gives rank seven and a simple inverse pole in frequency, so the detuning dependence is sharp. For \(Q\) doubled repetitions, the combined primitive grid is \(j/(2Q)\), and the corresponding detuning is at most \(1/(4Q)\). Doubling does not remove the obstruction.

A continuum frozen zero does not prove exact singularity at any prescribed finite rank. Nor does a small singular value of a nonnormal matrix imply a nearby eigenvalue. For slowly varying arrays, a localized Bloch packet is a separate valid consequence under the established bulk approximation hypotheses: a packet of \(W\) primitive cells around the crossing has residual at most

\[
C_M\left(\frac WQ+\frac1W\right)+\eta_Q,
\qquad \eta_Q\longrightarrow0,
\tag{20}
\]

when the local symbol is frequency-Lipschitz and its coefficients vary smoothly on the coarse scale. An absolute kernel estimate suffices with the weaker \(\log W/W\) term. At each fixed stage, choose \(W\to\infty\), \(W/Q\to0\), and \(W\theta_M\to\infty\). The packet then has nonvanishing strain relative to its vanishing force. This obstructs a rank-uniform bulk force-to-strain inverse for that selected escaping branch; it does not assert exact finite-rank singularity or a stage-uniform estimate.

## Adjacent-branch clearance

The preceding obstruction does not apply to the adjacent branch. Its regular endpoint from (9), the nonzero stationary optical determinant there, and the [all-frequency disk theorem](finite-beta-three-minority-all-frequency-bloch-42.md) give a neighborhood of \(\lambda=1\) on which its translation-canceled determinant is nonzero uniformly in frequency. For positive frequency at \(\lambda=1\), this also follows from the complete norm certificate; the endpoint theorem supplies the missing zero-frequency value and regular physical gauge.

Every exterior portion of the actual common path satisfies \(|\lambda_M-1|=O(M^{-1/2})\). It eventually lies in that adjacent-branch neighborhood, while the disk theorem handles the interior portion. Hence branch selection permits adjacent-path clearance even though the complete-family norm has the exact real crossing (12). This mechanism concerns the fixed primitive \((3,5)\) family and its repetitions; other primitive fractions and the original integration-cycle question are separate.
