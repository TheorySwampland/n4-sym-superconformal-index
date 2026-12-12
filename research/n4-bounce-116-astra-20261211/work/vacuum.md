# A vacuum bound for the current monodromy

**Scope.** Under the vacuum dispersive sum rule below, one gets a positive, spin-resolved bound with \(4^\Delta\) weight. Superconformal reconstruction transfers the bound to a norm of the full vacuum current pair after a half-turn. No thermal supersymmetry is used. The vacuum estimate does not bound a thermal one-point functional on that pair. This distinction is especially important for near-degenerate multi-traces.

## The dispersive input

Use the conventions of [Caron-Huot, Coronado, Trinh and Zahraee, §§2.1–2.2](https://arxiv.org/html/2207.01615#S2.SS2), \(c=(N^2-1)/4\). Their \(\lambda_{\Delta,J}^2\) will be denoted \(p_{\Delta,J}\) to avoid confusing it with the coupling. The canonical squared coefficient is \(p_{\Delta,J}/c\). The reduced long block is \(u^{-4}G_{\Delta+4,J}\), with even \(J\), \(\Delta>J+2\), and \(p_{\Delta,J}\ge0\). Degeneracies may be retained or summed.

The input is the positive \(B_{v=1}\) sum rule in the normalization of Eqs. (13)–(14), (21)–(23) of the linked HTML, equivalently Eqs. (2.13)–(2.14), (2.21)–(2.23) of the PDF. The protected contribution is \(-1/3\) by the removable limit at \(v=1\). This uses the specified distributional endpoint prescription. The paper assumes a strictly sub-two planar Regge intercept at finite coupling for the anti-subtracted relation. See also [the later localization paper, §2](https://arxiv.org/abs/2412.00249) and [the 2026 planar bootstrap treatment](https://arxiv.org/abs/2609.31576).

Two uses must be distinguished. With the **planar** positive sum rule the next estimate is for the vacuum single-trace data surviving that sum rule. A statement about the **unexpanded finite-rank** spectrum uses an unexpanded positive sum rule with the same protected term, or a rank-independent bound on its positive side. This stronger input is explicit here. Good Regge behavior alone is not a proof of all endpoint and interchange requirements and we do not substitute a planar sum for an unexpanded one.

## A positive shell estimate

Define \(a_\pm=(\Delta+4\pm J)/2\), \(A=(\Delta+4)/2\), and
\[
 I_d(a)=4^{1-d}\big[B(a-d+1,2d-2)+B(a-d+2,2d-2)\big].
\]
Then
\[
 \sum_{\Delta,J} p_{\Delta,J}\sin^2\!\frac{\pi(\Delta-J)}2\,
 4^{\Delta+4} \sum_{k=0}^J K(a_+-k,a_-+k)
 \ \le\ \frac{\pi^2}{3},
 \tag{1}
\]
where
\[
 K(a,b)=I_4(a) I_4(b)+I_3(a)I_4(b)+I_4(a)I_3(b).
\]
One may replace the inner sum by \((J+1)K(A,A)\). In particular
\[
 \sum_{\Delta,J} p_{\Delta,J}(J+1)
 \frac{4^\Delta}{(1+\Delta)^{10}}\,
 \sin^2\!\frac{\pi(\Delta-J)}2\ \le\ C .
 \tag{2}
\]

**Proof.** In the dispersive kernel put \(z'=-x,\ \bar z'=-y\), \(x,y>0\). The map to \(u'=xy,\ v'=(1+x)(1+y)\) covers the integration region twice off the diagonal. Its Jacobian is \(|x-y|\), exactly the square root in the denominator of \(B_1\). The factor \(1/2\) from the covering cancels the factor 2 in the double discontinuity. The remaining integral per block, before the coefficient \(p\sin^2/\pi^2\), is
\[
 \int_0^\infty\!\!\int_0^\infty
 \frac{1+x+y}{x^4y^4}\,G_{\Delta+4,J}(-x,-y)\,dx\,dy .
\]
Take opposite Euclidean arguments for the two negative variables. The Pfaff transformation of \(k_h(z)=z^h{}_2F_1(h,h;2h;z)\) in the four-dimensional block gives the block at \(x/(1+x),y/(1+y)\) with sign \((-1)^J=1\). For clarity, the two \(k\) exponents differ by \(J+1\), so the two products acquire the same factor \((-1)^{J+1}\) and the prefactor changes sign once.

Write \(\rho_x=(\sqrt{1+x}-1)/(\sqrt{1+x}+1)\) and similarly for \(y\). The positive radial expansion for identical scalar external dimensions, [Hogervorst and Rychkov, §3](https://arxiv.org/pdf/1303.1111), bounds the block below by its primary term
\[
 4^{\Delta+4}\sum_{k=0}^J\rho_x^{a_+-k}\rho_y^{a_-+k}.
\]
Here the blocks use the convention with leading angular polynomial \(U_J\), so its value on the diagonal is \(J+1\). Positivity continues to unequal positive \(\rho_x,\rho_y\) because each radial angular polynomial is a sum of positive monomials in their ratio. The expansion converges there by radial damping with their larger modulus. Substituting \(x=4\rho_x/(1-\rho_x)^2\) shows \(\int_0^\infty x^{-d}\rho_x^a dx=I_d(a)\). All terms are finite for \(a\ge a_->3\). This proves (1). Taking the arithmetic-geometric mean of the \(J+1\) positive monomials gives the stated weaker form. Since \(I_4(A)I_3(A)\) has order \((1+\Delta)^{-10}\) at infinity and is bounded away from zero on bounded ranges of allowed dimensions, (2) follows.

## Transfer to the whole traced pair

The following implications use the unexpanded version of the input when applied uniformly in rank. The Ward input is the usual separated-point stress-multiplet reconstruction. In the normalization with unit vacuum two-point functions, the nonrational four-current correlator is \(1/c\) times a fixed finite-order kinematic differential expression in \(\mathcal H\) of the cited sum rule. This follows by expanding the unique four-superfield invariant and extracting the currents. See [Belitsky et al., §§2.2, 2.4, 2.6](https://arxiv.org/pdf/1409.2502) and [Korchemsky and Sokatchev, §2](https://arxiv.org/pdf/1504.07904). In the Grassmann expansion only finitely many bosonic derivatives occur. The coefficients are rational kinematic functions independent of the coupling. Free rational pieces have zero double discontinuity at separated points. This argument covers the conformal primaries inside long supermultiplets without assigning the same component coefficient to each one.

On any compact radial subdisc around a nonzero Euclidean point with radial parameter below one, (2) bounds \(\operatorname{dDisc}_s\mathcal H\) and all its fixed derivatives. Indeed
\[
 k_h\!\left(\frac{4\rho}{(1+\rho)^2}\right)
 =(4\rho)^h\,{}_2F_1(1/2,h;h+1/2;\rho^2)
\]
has hypergeometric factor bounded by \((1-|\rho|^2)^{-1/2}\) for \(h>0\). Both exponents in the block are positive. A slightly larger compact radial bound \(q<1\) absorbs any fixed powers of \(\Delta\) from differentiation. The divided difference at equal cross ratios is removable by symmetry and bounded by a Cauchy estimate on a slightly larger neighborhood. This yields a normal majorant proportional to \(4^\Delta q^\Delta\) per block, up to fixed powers. The protected term contributes no interior double discontinuity. Taking a double discontinuity commutes with the rational Ward differential expression since the loop is closed in the coordinates and avoids collisions. Removable kinematic poles at a separated configuration can also be handled on the boundary of a small generic complex transverse disc by Cauchy's formula. The resulting vacuum current double discontinuity is \(O(1/c)\).

For an explicit positive interpretation put, on a unit radial sphere,
\[
 \Psi_N(r,e)=(2r)^6\sum_{\mu=0}^3 j_\mu(re)j_\mu(-re)|0\rangle,\qquad
 0<r<1,\quad |e|=1 .
\]
Let \(D_0\) be the radial Hamiltonian and \(M\) generate rotations of a plane containing \(e\). The contracted pair satisfies \(e^{i\pi M}\Psi_N=\Psi_N\) by bosonic exchange. Thus the matrix element of \(e^{\pm i\pi D_0}\) equals that of \(e^{\pm i\pi(D_0+M)}\). The latter rotates one complex plane coordinate of the inner pair by \(\pm2\pi\) and fixes the other. Pairing with the radial adjoint puts the outer points at the inverted positions. In cross-ratio coordinates the radial variables are then \(r^2 e^{\pm 2\pi i}\) and \(r^2\), with the first following the indicated loop. Under \(z=4\rho/(1+\rho)^2\) this winds about zero only. All external factors are single-valued after the loop, including the orthogonal matrices in the adjoint. This is precisely the double-discontinuity geometry. Consequently
\[
 2\|\sin(\pi D_0/2)\Psi_N(r,e)\|^2
 =\langle\Psi_N|1-\cos(\pi D_0)|\Psi_N\rangle
 \le C_r/c .
 \tag{3}
\]
The same conclusion holds if the separated vacuum current double-discontinuity estimate is supplied directly in place of the sum rule and reconstruction.

Let \(F_{a,N}(e)\) be the vector of primary coefficients of the traced pair at unit separation in an orthonormal basis of the exchanged rotation multiplet \(a\). Its primary component at scale \(r\) is \((2r)^{\Delta_a}F_{a,N}(e)\). Orthogonality applied to (3) gives
\[
 \sum_a (2r)^{2\Delta_a}\sin^2(\pi\Delta_a/2)\,
 c\|F_{a,N}(e)\|^2\ \le C_r/2 .
 \tag{4}
\]
Descendants were included in (3) and can be dropped for (4) by positivity. This is a vacuum estimate on a norm. It does not constrain exactly even single-valued powers.

## Precisely what this buys thermally

Let \(B_{a,N}\) be the thermal one-point vector in the dual basis. For any subset of exchanges and \(0<R<r<1\), (4) gives
\[
 \sum_a R^{\Delta_a}\big|\sin(\pi\Delta_a/2)\big|\,
       |\langle B_{a,N},F_{a,N}(e)\rangle|
 \ \le\ (C_r/2)^{1/2}
 \left[\frac1c\sum_a\left(\frac{R}{2r}\right)^{2\Delta_a}\|B_{a,N}\|^2\right]^{1/2}.
 \tag{5}
\]
For real \(e\) this handles the half-turn difference. For complex angles in a smaller logarithmic bidisc one can instead use the norm product and \(|M|\le\Delta_a\) as in [the local argument](local.md). This costs a strict radius margin and no exponential spin factor at fixed bidisc radius.

A thermal norm of order \(c\) **on a restricted family** thus suffices for the corresponding branch difference. A fixed multi-stress primary can already have one-point size \(O(N^2)\) from two factors of the normalized stress. The full norm in (5) cannot be assumed of order \(c\). Projection, mixing, and cancellations matter. Moreover a norm on a difference of branches alone does not give local boundedness of the original branch as used in [the cross argument](cross.md). These are separate remaining issues. No inference of the planar thermal conclusion from the vacuum sum rule is made.
