# Massive Ramond exchange in the restricted formulation

The flat mixed source in [the Ramond output calculation](ramond-output-source.md) has a controlled massive exchange in the same restricted Type-II formulation. The inverse-picture factors cancel exactly after contraction with that source. The remaining exchange uses only its zero-superghost coefficient, one supercurrent at each end, and one ordinary massive denominator. An explicit pair of source maps has a finite proper-mass-weighted tower norm, uniform in the string scale in the stated normalization, on real Euclidean momenta and on a common complex tube containing the logarithmic window.

This is an auxiliary coefficient bound for the specified flat source and kinetic operator. It is not a positive physical spectral representation, a background-multiplicity estimate, or the curved IIB Schur comparison. It does not assign the favorable \(hV_0\) scaling in [the current interface](massive-schur-interface.md) to these vertices.

## Domain and mass projection

Use the restricted formulation and operators of [Kunitomo, arXiv:2106.07917, sections 2–4](https://arxiv.org/html/2106.07917), with

\[
\mathcal G=X\bar X,\qquad
\mathcal Y=Y\bar Y,\qquad
\Omega(U,V)=\omega(U,\mathcal YV),\qquad
\mathcal G\mathcal Y\mathcal G=\mathcal G.
\tag{1}
\]

Work on the closed-string space \(b_0^-=L_0^-=0\). The picture-\((-3/2,-3/2)\) bare source is \(S=L_2^B(A_{\rm NSNS},B_{\rm RR})\), and the restricted source is \(J=\mathcal GS\). Source and all finite ghost/normalization factors use the preceding note's conventions.

Let \(N=N_L+N_R\) be the nonnegative RR oscillator grade. Level matching gives \(N_L=N_R\); the first strictly massive level has \(N_*=2\). In flat Euclidean momentum,

\[
L_N(p)=L_0^+=N+\frac{\alpha'}2p^2,\qquad
M_N^2=\frac{2N}{\alpha'},\qquad
M_*^2=\frac4{\alpha'}.
\tag{2}
\]

Let \(\Pi_{\rm ml}\) project onto the **whole** grade-zero sector, including its gauge and auxiliary components, and put \(P_M=1-\Pi_{\rm ml}\). This is not the on-shell BRST projector \(P_0\) in the cited paper. The massless supergravity sector stays outside the heavy inverse even at nonzero momentum.

On finite oscillator vectors with \(L_N(p)\ne0\), define

\[
H_M=\frac{b_0^+}{L_0^+}P_M.
\tag{3}
\]

The grade projector commutes with \(Q,\mathcal G,\mathcal Y\). The flat relations \(\{Q,b_0^+\}=L_0^+\), \([Q,L_0^+]=0\), and \((b_0^+)^2=0\) give

\[
QH_M+H_MQ=P_M,\qquad H_M^2=0.
\tag{4}
\]

The bounds below extend these algebraic formulas to the source domain with a positive oscillator-weight margin. There is no inverse on the massless or on-shell kernel.

## Source covector cancellation

The operator \(\mathcal G\) is BPZ even relative to \(\omega\). On the constrained space it commutes with \(c_0^-\): the finite zero-mode terms use \(\{b_0^+,c_0^-\}=0\), and the other factors have no \(c_0^-\) dependence. For any restricted vector \(V\),

\[
\boxed{
\Omega(\mathcal GS,V)
=\omega(S,\mathcal G\mathcal YV)
=\omega(S,V).
}
\tag{5}
\]

Thus the actual covector coupled to a restricted field is the bare BPZ source \(S\). Its norm is bounded by the already proved source norm. This identity does not require a separately bounded inverse-picture map on the unrestricted Fock space.

The zero-mode formulas also give \([H_M,\mathcal G]=0\). Consequently the ordered massive exchange satisfies

\[
\begin{aligned}
\mathcal E_M(S_1,S_2;p)
&:=\Omega(\mathcal GS_1,H_M\mathcal GS_2)\\
&=\omega(S_1,H_M\mathcal GS_2).
\end{aligned}
\tag{6}
\]

All fixed overall action signs and symmetry factors can be restored outside this ordered bilinear. In particular there are no extra powers \((L_0^+)^{-2}\) from \(Y\bar Y\). The related quadratic-action identity is also explicit in [Kunitomo–Sugimoto, arXiv:1911.04103, Eq. (2.40)](https://arxiv.org/html/1911.04103#S2.SS3).

## Only the bare zero coefficient propagates

Write the picture-\(-3/2\) source in each chirality as a series in \(\beta_0,\bar\beta_0\). In

\[
X=-\delta(\beta_0)G+
\tfrac12(\gamma_0\delta(\beta_0)+\delta(\beta_0)\gamma_0)b_0^+,
\]

every term in \(X\bar X\) containing its own \(b_0^+\) is killed by the \(b_0^+\) in (3). The ghost-zero-mode-independent supercurrents anticommute with \(b_0^+\). Hence, with the fixed graded order understood,

\[
H_M\mathcal GS
=\frac{b_0^+}{L_0^+}
[-\delta(\beta_0)G][-\delta(\bar\beta_0)\bar G]P_MS.
\tag{7}
\]

Both delta functions select only \(S_{00}\). The propagated vector has no \(\gamma_0,\bar\gamma_0\) excitation, so BPZ contraction with the other bare source selects \(S_{1,00}\) as well. The first-zero coefficients needed for the unpropagated source do not enter this exchange.

After integrating the finite zero modes, (6) is a sum over massive levels with kernel \(b_0^+G\bar G/L_N\). This agrees with the full-space propagator in arXiv:1911.04103, Eq. (2.39),

\[
-\frac{b_0^+b_0^-\delta(\bar\beta_0)\delta(\beta_0)
G\bar G\,\delta(L_0^-)}{L_0^+}.
\]

On the already constrained space, \(\omega\) includes \(c_0^-\). Appending another \(b_0^-\) directly to constrained states would annihilate them and is incorrect.

The normalized nonzero-mode BPZ pairing is bounded by the positive auxiliary coefficient norm. Its phases and the finite \(bc\) zero-mode map are collected in a bilinear \(\mathfrak b_N\) satisfying

\[
|\mathfrak b_N(U,V)|\leq C_0\|U\|_{\rm aux}\|V\|_{\rm aux},
\tag{8}
\]

with \(C_0\) independent of level and momentum. Moving one supercurrent to the left by BPZ duality gives the useful form

\[
\boxed{
\mathcal E_M(p)=
\sum_{N\geq N_*}
\frac{\mathfrak b_N(GS_{1,00,N}(-p),\bar G S_{2,00,N}(p))}
{N+\alpha'p^2/2}.
}
\tag{9}
\]

A fixed sign or unit phase from the ordering is included in \(\mathfrak b_N\). Equation (9) is an equality of the specified gauge-fixed contraction, not a positivity statement.

## Proper mass-weighted source

Define explicit analytic source maps on nonzero-mode coefficients by

\[
\mathcal V_{G,N}(p)
=\sqrt{\frac2{\alpha'}}\,G(p)S_{00,N}(p),
\qquad
\mathcal V_{\bar G,N}(p)
=\sqrt{\frac2{\alpha'}}\,\bar G(p)S_{00,N}(p).
\tag{10}
\]

They use no inverse supercurrent and no momentum-dependent spectral projection. Equations (2) and (9) become

\[
\mathcal E_M(p)=
\sum_{N\geq N_*}
\frac{\mathfrak b_N(\mathcal V_{G,1,N}(-p),
\mathcal V_{\bar G,2,N}(p))}
{p^2+M_N^2}.
\tag{11}
\]

Their proper mass-reduced norms have the exact conversion

\[
\boxed{
M_N^{-1}\mathcal V_{G,N}=N^{-1/2}GS_{00,N},
\qquad
M_N^{-1}\mathcal V_{\bar G,N}=N^{-1/2}\bar GS_{00,N}.
}
\tag{12}
\]

The \(\alpha'^{-1/2}\) factors in (10) are essential. Without them, merely replacing \(L_N\) by \(p^2+M_N^2\) would silently change the source normalization.

The preceding source theorem bounds \(S_{00}\) at weight \(t_*=\tfrac12\log(6/5)\). The flat supercurrent estimate there gives, for \(0<t<t_*\),

\[
\begin{aligned}
&\left(\sum_{N\geq N_*}e^{2tN}
M_N^{-2}\|\mathcal V_{G,N}\|^2\right)^{1/2}\\
&\hspace{1em}\leq
C_t(1+\sqrt{\alpha'}|p|)
\|e^{t_*N}S_{00}\|,
\end{aligned}
\tag{13}
\]

and similarly for \(\bar G\). Indeed,

\[
\sup_{N\geq N_*}N^{-1/2}(1+N)^3e^{-(t_*-t)N}<\infty.
\]

This explicitly includes all oscillator degeneracies. A finite partition product with additional level slack converts (13) to a mass-weighted absolute output sum.

For the fixed massless inputs let \(p_0+p_1+p_\infty=0\), \(S_X=\sum_i|\operatorname{Re}p_i|^2\), \(S_Y=\sum_i|\operatorname{Im}p_i|^2\). Absorbing the polynomial factor in (13) with the available Gaussian momentum margin gives

\[
\boxed{
\left\|e^{tN}M^{-1}\mathcal V_G\right\|_2
+\left\|e^{tN}M^{-1}\mathcal V_{\bar G}\right\|_2
\leq K_t
e^{-a\alpha'S_X+b\alpha'S_Y},
}
\tag{14}
\]

\[
a=\tfrac14\log(39/34)\approx0.0343002803784,\qquad
b=\tfrac14\log(459/104)\approx0.371164827730.
\]

All fixed polarization, coupling, and normalization factors remain in \(K_t\). In the dimensionless oscillator convention with those factors separated, the displayed bound is uniform for \(\alpha'>0\).

This proves a finite proper-mass-weighted **pair** of source norms. It does not identify a positive physical Hilbert-space factorization of the RR exchange. The ghost pairing and the off-shell gauge sector remain in \(\mathfrak b_N\).

## Complex Euclidean tube

Let \(p=x+iy\), with real \(x,y\), and choose \(0<\theta<1\). If

\[
|y|^2\leq\theta M_*^2,
\tag{15}
\]

then for every massive level

\[
\begin{aligned}
|p^2+M_N^2|
&\geq\operatorname{Re}(p^2+M_N^2)\\
&=|x|^2+M_N^2-|y|^2\\
&\geq(1-\theta)(|x|^2+M_N^2).
\end{aligned}
\tag{16}
\]

The same \(\theta\) works for the entire tower. Thus (11) converges normally on compact subsets of \(|\operatorname{Im}p|<M_*\), for source germs with the established analytic momentum dependence. It is holomorphic there, and

\[
|\mathcal E_M(p)|
\leq\frac{C_0}{1-\theta}
\left(\sum_NM_N^{-2}\|\mathcal V_{G,1,N}(-p)\|^2\right)^{1/2}
\left(\sum_NM_N^{-2}\|\mathcal V_{\bar G,2,N}(p)\|^2\right)^{1/2}.
\tag{17}
\]

The first massive denominator can vanish at \(p=iy\), \(|y|=M_*\); no extension through that threshold is inferred. Removing the entire massless level is indispensable for this common estimate.

Set \(\alpha'=hL^2\). On imaginary shifts bounded by \(AL^{-1}\log(1/h)\), condition (15) holds for all sufficiently small \(h\), for any fixed \(A,\theta\). The source growth factor in (14) is then

\[
\exp[O(h\log^2(1/h))].
\tag{18}
\]

This controls a whole logarithmic complex slice, with unbounded real momentum \(x\) retained in (16). It is a proper flat-momentum statement, not a bound on redshifted local momentum near a black-brane horizon.

## Spacetime norm and exchange

Let \(s>d/2\), \(r\geq0\), and use the Fourier analytic Sobolev norm from [the convolution theorem](cubic-momentum-source-bound.md#analytic-sobolev-convolution). For \(0\leq\omega<t<t_*\), define

\[
\|\mathcal V\|_{\mathcal Y^{(M)}_{s,r,\omega}}
=\sum_{A\ {\rm massive}}e^{\omega N_A}M_{N_A}^{-1}
\|\mathcal V_A\|_{H^s_r}.
\tag{19}
\]

Equation (14), the finite output partition sum, and the same Young/Cauchy–Schwarz argument prove

\[
\boxed{
\|\mathcal V_G(f,g)\|_{\mathcal Y^{(M)}_{s,r,\omega}}
+\|\mathcal V_{\bar G}(f,g)\|_{\mathcal Y^{(M)}_{s,r,\omega}}
\leq C_{s,\omega,t}\|f\|_{H^s_r}\|g\|_{H^s_r}.
}
\tag{20}
\]

There is no analytic-radius loss and no extra inverse power of \(\alpha'\) in the constant under the stated normalization. The complex-slice version has the factor (18).

For two such source pairs, integrate (11) over a fixed permitted real or complex momentum slice. Cauchy–Schwarz and (16) give

\[
|\mathcal I_M|
\leq\frac{C_0}{1-\theta}
\|M^{-1}\mathcal V_{G,1}\|_{L^2_x\ell^2}
\|M^{-1}\mathcal V_{\bar G,2}\|_{L^2_x\ell^2}.
\tag{21}
\]

The right-hand side is controlled by (20). Thus the complete massive RR exchange is a bounded four-input functional in these flat analytic Sobolev spaces. The result includes the output-level sum and momentum integration simultaneously.

## BRST and contact term

The bound does not require the prescribed off-shell inputs to be BRST closed. However a gauge-invariant solution of \(Q\Phi+J=0\) does require the corresponding source Ward identity. The homotopy gives the exact defect

\[
Q(-H_MJ)=-P_MJ+H_MQJ.
\tag{22}
\]

For a cubic source \(J=L_2(A,B)\), the \(L_\infty\) identity makes \(QJ=0\) when \(QA=QB=0\). Arbitrary off-shell background profiles do not meet this condition automatically.

Nor can a BRST-exact contribution be discarded from an isolated exchange. Cyclicity and (4) give

\[
\Omega(Q\Lambda,H_MJ)
=-(-1)^{|\Lambda|}
\Omega\bigl(\Lambda,P_MJ-H_MQJ\bigr).
\tag{23}
\]

For a BRST-closed massive source this reduces to the propagator-free pairing

\[
\Omega(Q\Lambda,H_MJ)
=-(-1)^{|\Lambda|}\Omega(\Lambda,J).
\tag{24}
\]

When \(J=\mathcal GS\) and \(\Lambda\) is restricted, (5) removes the inverse-picture factors from this pairing as well. It is a contact contribution in the homotopy expansion. Spacetime locality further depends on the chosen \(\Lambda\) and vertices; an inverse \(L_0^+\) hidden in \(\Lambda\) does not become local by this identity.

In particular, the triviality of BRST cohomology on a massive Euclidean fiber does not make exchange vanish: choosing the primitive \(\Lambda=H_MJ\) puts the massive denominator into that primitive. A field redefinition must retain (24) and its norm, instead of deleting exact states before computing the source contraction.

## What the bound does and does not supply

The inverse symplectic operator is harmless in the specified contracted source functional because of the exact algebra (5)–(7). The remaining supercurrent factors are controlled by the explicit maps (10), and their mass-weighted norms are finite on a tower-independent complex tube. No independent assumption about a bounded inverse-picture map has been left in this flat theorem.

There is still no universal scalar-propagator estimate using the bare source with its supercurrents omitted. The numerator \(G\bar G\) carries momentum and oscillator energy and can compensate an inverse mass factor. The normalization (10) makes this visible: its sources can scale as \(\alpha'^{-1/2}\) even while their mass-reduced norms stay bounded. An \(O(h^3)\) physical current correction therefore needs its actual vertex normalization and cancellations, not just the existence of massive denominators.

The flat result supplies neither positivity/coercivity for the constrained curved IIB system nor a controlled transformation to the physical thermal current. Curvature and RR flux can mix levels and alter the source and operator domains; the complex-frequency tip behavior identified in [the horizon cutoff calculation](horizon-source-cutoff.md) is not covered by (20). Those are the remaining physical comparisons. The common-neighborhood holomorphy proposition remains undecided.
