# Uniform scalar pressure from arithmetic patches

Date: 2026-10-28. Fifth analytic batch. Status: complete finite-cover and analytic measure-completion theorems, with an explicit gap in the presently available patch estimates. Full scalar-uniform subquadratic pressure of the physical index is not established. The full entry, current report, logarithmic cutoff, and actual root and Diophantine trace bounds were read. No numerical scan, operator construction, delegation, report edit, or independent review was performed.

## Result

Fix \(0<t<1\), including the proposed regime \(t>e^{-\pi/2}\), and \(\tau>0\). Put

\[
n=N^2,\qquad r_N=e^{-\tau/n},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p.
\]

Every supremum below includes the **entire three-dimensional transverse phase torus**. Bounds confined to a Schur neighborhood do not satisfy this requirement.

There are two rigorous routes from quantitative scalar patches to full uniformity.

* A finite Diophantine condition through \(M_N=O(\log N)\), together with uniform root bounds through denominator \(M_N\) on explicit arcs, covers the entire circle exactly.
* More generally, a good scalar set whose complement has angular measure \(o(1/N)\) suffices. The scalar-normalized trace has a holomorphic disk of radius \(e^{c/N}\), with quadratic outer growth, where \(c=|\log t|/4\). Poisson averaging followed by a three-circle estimate fills the remaining small set without any trace estimate at its individual points.

In particular, suppose a complete-index bound of pressure \(\epsilon_N\to0\) holds uniformly on

\[
\mathcal D(\gamma_N,s)
=\left\{\theta:
|\sin(m\theta/2)|\ge\gamma_Nm^{-s}
\text{ for every }m\ge1\right\},\qquad s>1,
\tag{1}
\]

and on all reduced-root arcs

\[
\left|\theta-\frac{2\pi a}{q}\right|_{\mathbb T}
\le\frac{\pi\gamma_N}{q^{s+1}},
\qquad 1\le q\le Q_N,
\tag{2}
\]

with the same pressure error tending to zero. If

\[
\boxed{N\gamma_NQ_N^{1-s}\longrightarrow0,}
\tag{3}
\]

then the complete physical index has zero added-one quadratic pressure uniformly over **all** scalar and transverse phases. Two admissible conditional scalings are \(\gamma_N=N^{-2}\), \(Q_N=\lceil\log(N+1)\rceil\), or fixed \(\gamma>0\) with \(Q_N=N^{1/(s-1)+\eta}\), \(\eta>0\).

These are conditions on the estimates still needed, not claims that the current operator bounds satisfy them. Existing fixed-root and fixed-Diophantine estimates do not imply (3), and they do not cover the full transverse torus at the requested radius. An explicit moving-peak example below shows that their qualitative forms cannot imply uniformity even with the available scalar analyticity and degree scales.

## Exterior analytic disk on the entire transverse torus

Let

\[
P_N(x,u,v,p)=D_N(x)I_N(x,u,v,p),
\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\tag{4}
\]

The completed scalar-string identity and entire source norm in [signed-contact-assembly.md](signed-contact-assembly.md) give a direct full-torus proof. First, the full transverse homogeneous component of degree \(H\) satisfies the sharper polynomial support bound

\[
\boxed{0\le\operatorname{val}_x[P_N]_H
\le\deg_x[P_N]_H\le(N+1)H.}
\tag{5}
\]

Here the valuation assertion concerns the nonzero full component. To prove the upper support bound, every monomial of the physical \(h\), after \(q=xuv/p\), has scalar degree between zero and its transverse degree. The endpoint character \((1-x)S_A(x)S_B(x^{-1})\) has maximum scalar degree \(A\le N\). An Adams-\(m\) source factor of transverse degree \(H_m\ge m\) therefore has maximum scalar degree at most \(H_m+Nm\le(N+1)H_m\). Source products at total degree \(H\) obey the same upper bound.

The exact marked determinant maps a source monomial \(x^s\) to \(x^{s-E_N-\mathfrak h}Q(x)\), where \(E_N=N(N-1)/2\), the normalized height \(\mathfrak h\ge0\), and \(\deg Q\le E_N\). It cannot increase the maximum scalar degree. This proves the upper support bound before summing string partitions. The individual terms may have negative powers, but their full sum is \(P_N=D_NI_N\), which is analytic at \(x=0\) in the original physical chamber. The negative powers therefore cancel in the complete component. This is the step that permits a disk containing zero, rather than only a Laurent annulus.

Set

\[
c=\frac14\log(1/t),\qquad R_N=e^{c/N}.
\tag{6}
\]

Use the complete endpoint source function

\[
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2}<\infty.
\tag{7}
\]

The entire Wiener norm from equation (13) of the cited completed-current note, with all scalar-string partitions retained, gives

\[
\|P_N\|_{1,t}
\le B_N\exp[(2n+2)G(t)],
\qquad B_N=2^{N-1}N!.
\tag{8}
\]

Indeed the endpoint mass satisfies \(\mathfrak c(\lambda)\le n\) for every partition of \(N\). The norm retains every scalar and transverse coefficient after the signed center projection, with the complete SU factor. No transverse polydisk or Schur specialization is used.

The support bound (5), applied to the entire coefficient norm, now gives

\[
\begin{aligned}
\|P_N\|_{R_N,t}
&\le\|P_N\|_{1,tR_N^{N+1}}\\
&\le B_N\exp[(2n+2)G(\sqrt t)].
\end{aligned}
\tag{9}
\]

The last inequality follows from \(tR_N^{N+1}\le\sqrt t\). The norm is finite on a slightly larger radius as well, so the whole homogeneous sum defines a holomorphic function on a neighborhood of \(|x|\le R_N\). In particular,

\[
\boxed{
\sup_{\substack{|x|\le R_N\\|u|=|v|=|p|=t}}
\log(1+|P_N|)\le nA_N,}
\tag{10}
\]
\[
A_N=2G(\sqrt t)
+\frac{2G(\sqrt t)+\log B_N+\log2}{n}
=A_t+O_t\left(\frac{\log N}{N}\right),
\qquad A_t=2G(\sqrt t).
\tag{11}
\]

Thus the required analytic disk and quadratic growth are available on the entire transverse torus. Only the normalized function \(P_N\) is continued through the scalar unit circle; no original index contour is moved through a scalar pole.

For the useful choice \(t=1/4>e^{-\pi/2}\), the exact source estimate \(G(1/2)<23/2\) in the cited note gives \(A_{1/4}<23\), while \(c=\log4/4>1/4\).

On \(|x|=r_N\),

\[
(1-r_N)^{N-1}\le|D_N(x)|\le2^{N-1}.
\tag{12}
\]

Consequently the added-one logarithms of \(P_N\) and \(I_N\) differ by at most

\[
\Delta_N:=
(N-1)\left[\log2-\log(1-r_N)\right]
=O_\tau(N\log(N+1)),
\tag{13}
\]

uniformly in every scalar phase. Zero quadratic pressure for one is therefore equivalent to zero quadratic pressure for the other.

## Small exceptional measure implies uniform pressure

Let \(G_N\subset\mathbb T\) be measurable, and write

\[
\mu_N=|\mathbb T\setminus G_N|
\]

for ordinary angular measure. Suppose the actual complete index satisfies

\[
\sup_{\substack{\theta\in G_N\\|u|=|v|=|p|=t}}
\frac1n\log(1+|I_N(r_Ne^{i\theta},u,v,p)|)
\le\epsilon_N.
\tag{14}
\]

Then for every \(0<h\le1\), and all sufficiently large ranks for which (10) holds,

\[
\boxed{
\begin{aligned}
\sup_{\theta,u,v,p}\frac1n\log(1+|I_N|)
\le{}&\epsilon_N+\frac{\Delta_N}{n}\\
&+A_N\left[
\frac{3\mu_N}{2\pi h}
+\frac{h}{c/N+\tau/n+h}\right].
\end{aligned}}
\tag{15}
\]

Here and below the index in the supremum is evaluated on the original physical circle \(|x|=r_N\).

For the proof, fix any transverse phases and set \(u_N(z)=\log(1+|P_N(z)|)\), a subharmonic function on the disk (10). On the physical circle its good-set bound is \(n\epsilon_N+(N-1)\log2\), and its global bound is \(nA_N\). Poisson averaging to the circle \(r_Ne^{-h}\) gives

\[
\sup_\theta\frac{u_N(r_Ne^{-h+i\theta})}{n}
\le\epsilon_N+\frac{(N-1)\log2}{n}
+A_N\frac{3\mu_N}{2\pi h}.
\tag{16}
\]

Indeed, the Poisson kernel with radial ratio \(e^{-h}\) is at most
\((1+e^{-h})/(1-e^{-h})=1+2/(e^h-1)\le3/h\). Only the bad-set measure enters this estimate.

The radial maximum of a subharmonic function is convex in logarithmic radius. Equivalently, apply the annular maximum principle with the harmonic function affine in \(\log|z|\), between radii \(r_Ne^{-h}\) and \(R_N\). The weight of the outer boundary at radius \(r_N\) is exactly

\[
\omega_N(h)=\frac{h}{\log(R_N/r_N)+h}
=\frac{h}{c/N+\tau/n+h}.
\tag{17}
\]

Combining (10), (16), and (17), and then restoring \(D_N^{-1}\) using (12), proves (15). This is a complete bound on the original signed index; the analytic step does not identify its modulus with a truncated source.

If \(\mu_N>0\), choose

\[
h_N=\sqrt{\frac{3c\mu_N}{2\pi N}},
\]

which is at most one for all sufficiently large \(N\). Using \(\omega_N(h)\le Nh/c\) in (15) yields

\[
\boxed{
\sup_{\theta,u,v,p}\frac1n\log(1+|I_N|)
\le\epsilon_N+\frac{\Delta_N}{n}
+2A_N\sqrt{\frac{3N\mu_N}{2\pi c}}.}
\tag{18}
\]

If \(\mu_N=0\), continuity gives the good-set bound on the whole circle directly. Thus

\[
\epsilon_N\to0,\qquad N\mu_N\to0
\quad\Longrightarrow\quad
\sup_{\theta,u,v,p}N^{-2}\log(1+|I_N|)\to0.
\tag{19}
\]

This is stronger than a bare measure estimate. A triangle inequality using only a global \(e^{Cn}\) amplitude bound would require exponentially small exceptional measure to lower its pressure. The exterior analyticity (10) is what improves the sufficient scale to \(o(1/N)\).

A concrete signed-estimate target follows at \(t=1/4\). If an actual good-set bound satisfies

\[
\limsup_N\epsilon_N\le\frac1{1000},
\qquad
\limsup_N N\mu_N\le10^{-8},
\tag{19a}
\]

then (18), \(A_{1/4}<23\), \(c>1/4\), \(\pi>3\), and \(\sqrt2<3/2\) imply

\[
\limsup_N\sup_{\theta,u,v,p}\frac1n\log(1+|I_N|)
<\frac1{1000}+46\sqrt{2\cdot10^{-8}}
<\frac{79}{10000}<\frac{203}{25000}.
\tag{19b}
\]

This is conditional on the genuine signed good-set estimate (19a). No such full-transverse good set has been proved here.

## Exact finite arithmetic cover

For \(0<\gamma\le1\), \(s>1\), and an integer \(M\ge1\), define

\[
\mathcal D_{\le M}(\gamma,s)
=\left\{\theta:
|\sin(m\theta/2)|\ge\gamma m^{-s},\quad1\le m\le M\right\}.
\tag{20}
\]

Its complement is covered by the reduced-root arcs

\[
\mathcal R_{\le M}(\gamma,s)
=\bigcup_{\substack{1\le q\le M\\0\le a<q,\ (a,q)=1}}
\left\{\theta:
\left|\theta-\frac{2\pi a}{q}\right|_{\mathbb T}
\le\frac{\pi\gamma}{q^{s+1}}\right\},
\tag{21}
\]

where the root at one is included with denominator one. To prove the cover, if the \(m\)-th condition fails, choose the nearest integer \(a\) to \(m\theta/(2\pi)\). Then

\[
\left|\theta-\frac{2\pi a}{m}\right|_{\mathbb T}
\le\frac{2}{m}\arcsin(\gamma m^{-s})
\le\frac{\pi\gamma}{m^{s+1}}.
\]

Reducing \(a/m\) to denominator \(q\le m\) places the point in (21). There are at most \(M(M+1)/2\) such root centers.

Therefore a uniform subquadratic complete-index bound on (20) and on every arc in (21) gives full scalar uniformity immediately. Taking \(M_N=C\log N+O(1)\) is compatible with the logarithmic mode scale in [signed-phase.md](signed-phase.md). That mode cutoff does **not** prove the required minor-region trace bound: it only controls positive mode energies and the regular tail's action. A complete signed estimate retaining that tail is still required.

There is a more precise finite-head criterion already available from equation (13) of [biorthogonal-projection.md](biorthogonal-projection.md). Take \(M_N=\lceil4\log N/|\log t|\rceil\) and define

\[
b_{m,N}=\frac{|g_m|}{1-\operatorname{Re}x^m},
\qquad 1\le m\le M_N.
\tag{21a}
\]

The exact operator keeps every regular mode above \(M_N\) internally, with \(nT_{M_N}\to0\), and its covariance cost is always at most \(2^{M_N}\). If the head ratios are below one and

\[
\sup_{\text{stated good set}}
\sum_{m\le M_N}-\log(1-b_{m,N})=o(n),
\tag{21b}
\]

the complete signed index has subquadratic pressure there. For example, a margin \(b_{m,N}\le1-\eta_N\) suffices if \(M_N\log(1/\eta_N)=o(n)\). Requiring the covariance cost to equal one is unnecessary.

Only the finite head enters (21a)–(21b). A finite-head Diophantine good set whose ratios satisfy this criterion has bad arcs only through denominator \(M_N\); if root estimates cover all those arcs, there is no residual high-denominator measure to control. The missing physical condition is the activity inequality for the full transverse torus, particularly its low modes. Arithmetic separation controls denominators but does not by itself make the numerators \(|g_m|\) small enough.

For a useful explicit sufficient rate condition, suppose the root theorem has the form

\[
\frac1n\log(1+|I_N|)
\le Cq^a\frac{\log(N+1)}N
+Lq^b\left|\theta-\frac{2\pi a_0}{q}\right|^\alpha
\tag{22}
\]

uniformly in reduced numerators, all \(q\le M_N\), and the whole transverse torus. All constants and exponents here are fixed, with \(\alpha>0\). On (21), its maximum tends to zero if

\[
M_N^a\frac{\log N}{N}\to0,
\qquad
\gamma_N^\alpha
M_N^{[b-\alpha(s+1)]_+}\to0.
\tag{23}
\]

For \(M_N=O(\log N)\), any polynomial denominator growth in the first term is harmless. A choice \(\gamma_N=(\log N)^{-c_1}\), with
\(c_1>\max\{0,b/\alpha-s-1\}\), handles the second term. If the complete minor-region logarithmic bound grows only like \(N\) times a fixed polynomial in \(M_N\), \(\gamma_N^{-1}\), and \(\log N\), it too is subquadratic for such a choice. These are quantitative sufficient hypotheses, not properties already proved for the physical index.

## Measure assembly of all-mode Diophantine patches

The all-mode set (1) need not contain an interval. Nevertheless, combine it with the finite root family (2), and define

\[
G_N=\mathcal D(\gamma_N,s)
\cup\mathcal R_{\le Q_N}(\gamma_N,s).
\tag{24}
\]

Every point outside \(G_N\) violates some sine bound at an index \(m>Q_N\). For a fixed \(m\), the violating set has angular measure at most

\[
4\arcsin(\gamma_Nm^{-s})\le2\pi\gamma_Nm^{-s}.
\]

The factor \(m\) counting its root neighborhoods cancels their individual angular scaling \(1/m\). Summing gives the explicit remaining measure

\[
\boxed{
|\mathbb T\setminus G_N|
\le2\pi\gamma_N\sum_{m>Q_N}m^{-s}
\le\frac{2\pi\gamma_N}{s-1}Q_N^{1-s}.}
\tag{25}
\]

If the actual complete index has uniform pressure at most \(\epsilon_N\to0\) on both pieces of (24), equations (18) and (25) give the all-phase bound

\[
\boxed{
\sup_{\theta,u,v,p}\frac1n\log(1+|I_N|)
\le\epsilon_N+\frac{\Delta_N}{n}
+2A_N\sqrt{
\frac{3N\gamma_NQ_N^{1-s}}{c(s-1)}}.}
\tag{26}
\]

This proves the claim (3). The constants are uniform in every transverse phase at the fixed radius \(t\).

Two conditional choices illustrate the quantitative obligations.

* If \(\gamma_N=N^{-2}\), \(Q_N=\lceil\log(N+1)\rceil\), then the remaining measure is \(O(N^{-2}(\log N)^{1-s})=o(1/N)\). The required root arcs have widths \(\pi N^{-2}q^{-s-1}\), which fit inside a uniform \(O(N^{-2})\) root tube. One still needs a full-index trace bound uniform in \(q\le Q_N\), and a Diophantine estimate uniform as its constant shrinks to \(N^{-2}\). A resonant-source jet error alone does not supply the first hypothesis.
* If \(\gamma_N=\gamma>0\) is fixed and \(Q_N=\lceil N^{1/(s-1)+\eta}\rceil\), \(\eta>0\), then the square-root error in (26) tends to zero. This requires root-denominator control far beyond \(O(\log N)\); it also requires pressure tending to zero on the stated root arcs, including fixed-width arcs for the smallest denominators. A bound merely linear in arc width does not meet that demand at fixed \(\gamma\).

With fixed \(\gamma>0\), \(s=2\), and only \(Q_N=O(\log N)\), this particular **all-mode** Diophantine cover leaves the measure bound of order \(1/\log N\). Neither (19) nor a bare integral estimate completes that cover. This is not an obstruction to logarithmic root coverage of the finite-head criterion (21a)–(21b), which can cover the circle exactly.

## Gap in the current patches

The actual recorded statements have distinct scopes.

* [nonreal-trace.md](nonreal-trace.md) proves zero pressure on antipodal arcs of width \(o(1/N)\) in a specified independent transverse neighborhood. It does not give every root denominator or the full transverse torus.
* [cubic-trace.md](cubic-trace.md) proves zero pressure at the two cubic roots, and on arbitrary shrinking cubic arcs, near every Schur center. Its explicit full-transverse-torus version uses \(t=1/16\), which is below \(e^{-\pi/2}\). The larger-radius Schur neighborhoods do not replace the full transverse extraction torus.
* [biorthogonal-trace.md](biorthogonal-trace.md), equations (13)–(17), uses one fixed Diophantine constant, one scalar interval, and a tiny transverse polydisk near \((1/2,1/2,1/2)\). It supplies no bound uniform in a shrinking \(\gamma_N\) over the complete transverse torus.
* [fifth-root-operator.md](fifth-root-operator.md) controls the error of a complete resonant-source jet on an \(N^{-2}\) tube. The retained nonresonant signed trace is still present; this is not a zero-pressure theorem for the full root patch.

The present batch's [exact physical root-sign calculation](scalar-phase-uniformity.md) further extends full-transverse cubic-root control to \(t\le2-\sqrt3\), including \(t=1/4\), and to every shrinking arc there. This supplies the small root orders \(1,2,3\) at that radius. It does not control the quarter roots or the growing-denominator family required above; at every desired \(t>e^{-\pi/2}\), a quarter-root first mode already has positive real energy for an explicit balanced transverse phase.

Thus neither of the complete-cover hypotheses above has yet been established at the requested fixed \(t\). This is not merely a missing estimate on a zero-measure set: root order can grow with rank, Diophantine constants can shrink with rank, and the transverse variables can remain outside all stated Schur neighborhoods.

The logarithmic instability cutoff does not repair low-mode activity failures by itself. Conversely, the exact finite-head covariance theorem already retains the full tail, so it creates no additional high-root gap once every finite-head bad arc is controlled. A concrete completion must either prove that exact finite cover on the full transverse torus, or supply a good set with the \(o(1/N)\) exceptional scale used in (19).

## Moving-peak obstruction to qualitative patching

The logical insufficiency of fixed-phase statements can be demonstrated within the known scalar analyticity and degree scales. Choose a Liouville angle \(\theta_*\), and put

\[
\theta_N=\theta_*+N^{-1/4},\qquad
F_N(z)=e^{H N^2}
\left(\frac{1+e^{-i\theta_N}z}{2}\right)^{N^3},
\qquad H>0.
\tag{27}
\]

The angle can be chosen inside any prescribed scalar interval. For example, a rational translate of \(2\pi\sum_{j\ge1}10^{-j!}\) fails every fixed polynomial Diophantine lower bound. At \(z=r_Ne^{i\theta_N}\),

\[
\frac1{N^2}\log|F_N(z)|
=H+N\log\frac{1+r_N}{2}\longrightarrow H.
\tag{28}
\]

Yet the added-one pressure is zero at every fixed scalar phase. At \(\theta=\theta_*\), the angular separation \(N^{-1/4}\) gives a negative logarithmic term of order \(N^{5/2}\), which dominates \(HN^2\). At every other fixed phase, the separation is eventually bounded below and the negative term is of order \(N^3\).

The same convergence is uniform on every fixed \(\mathcal D(\gamma,s)\): this compact set does not contain \(\theta_*\), so it is a positive distance from \(\theta_*\). It is also uniform on every shrinking arc about each fixed rational root, since \(\theta_*\) is irrational. Nonetheless (28) prevents uniform scalar pressure from tending to zero.

These polynomials have degree \(N^3\), compatible with the available \(O(NH)\) scalar degree at transverse degree \(H=O(N^2)\). They also obey

\[
\sup_{|z|\le e^{c/N}}
\frac1{N^2}\log(1+|F_N(z)|)
\le H+\frac c2+o(1),
\tag{29}
\]

so the exterior growth scale alone does not close the qualitative gap. This is an analytic countermodel to that inference, not a counterexample to the physical index or its coefficient entropy.

The \(o(1/N)\) exceptional-measure scale in (19) is also substantive for the stated analytic-growth assumptions. For example, let \(q_N=e^{-2c/N}\), and define

\[
\widetilde F_N(z)
=e^{HN^2}
\left[
\frac{1-q_Nr_N}{1-q_Ne^{-i\theta_N}z}
\right]^{N^2}.
\tag{30}
\]

It is holomorphic on \(|z|\le e^{c/N}\), has quadratic outer growth, and has pressure \(H\) at its moving center. On the physical circle, its squared modulus ratio is

\[
\left|
\frac{1-q_Nr_N}{1-q_Nr_Ne^{i(\theta-\theta_N)}}
\right|^2
=\left[
1+\frac{4q_Nr_N}{(1-q_Nr_N)^2}
\sin^2\frac{\theta-\theta_N}{2}
\right]^{-1}.
\]

For a sufficiently large fixed constant \(K\), its pressure is nonpositive outside the arc \(|\theta-\theta_N|\le K/N\), while the uniform pressure stays \(H\). Thus an exceptional set of merely \(O(1/N)\) measure cannot generally be filled at zero quadratic cost using only the hypotheses (10) and (14).

## Minimal continuation target

A sufficient next result is now quantitative and finite. Either prove the complete trace bound on the finite minor set (20) and all root arcs (21), uniformly through denominator \(O(\log N)\); or prove the all-mode Diophantine and root bounds in (24) with the explicit scaling condition (3). The normalized analytic continuation then supplies the full all-phase conclusion by (18) or (26).

Every bound must hold on the same full transverse torus at one fixed \(t>e^{-\pi/2}\), with all source modes, the finite-rank projection, and the SU factor retained. Fixed-root limits, almost-everywhere Diophantine statements, small resonant-jet errors, and subquadratic integrand perturbations do not replace these uniform hypotheses.
