# The normal source for a three-packet trace

Continuation (2026-10-20): [the exact packet determinant factorization](finite-beta-packet-determinant-factorization.md), [physical base extension](finite-beta-packet-base-extension.md), and [whole collision quotient](finite-beta-packet-collision-quotient.md) now resolve the restricted divisor and local geometry described here. The [rank-six collision](finite-beta-rank-six-packet-collision.md) is certified; the full compact signed trace remains open.

Date: 2026-10-20. A continuous three-packet Bethe component at rank \(N=3k\) admits an exact local reduction to two equations whenever all its nonzero Fourier blocks are invertible. The reduced source is the packet source divided by the product of those block determinants, with a fixed factor \(1/k\) in effective-center coordinates. The packet symmetry eliminates an otherwise possible displacement away from the packet locus. Its remaining first normal jet contains a derivative of the block determinant, and its period character is the \(k\)-th power of the effective rank-three character.

This is an actual-source reduction, not a bound on the resulting signed trace. A compact-component conclusion requires transverse invertibility and source regularity along the complete resolved component. A check at one value of the continuous parameter does not supply that hypothesis. The deductions below await independent review.

## Packet convention

Keep the actual balanced equal-nome family used in [the global trace](finite-beta-global-koszul-trace.md):

$$
p=e^{-\beta-i\pi/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t=e^{2\pi i/5-\delta_N},\qquad
v=pe^{4\pi i/5+\delta_N/2},\qquad tv^2=p^2.
\tag{1}
$$

Put \(N=3k\), \(\omega=e^{2\pi i/k}\), and

$$
z_{a,r}=q_a\omega^r,\qquad
1\leq a\leq3,\quad 0\leq r<k,\qquad
X_a=q_a^k.
\tag{2}
$$

All coordinates are taken modulo simultaneous multiplication. The effective nome and flavors are

$$
P_*=p^k,\qquad T=t^k,\qquad V=v^k.
\tag{3}
$$

Write \(R,W\) for the original pair multiplier and source, and \(R_*,W_*\) for the corresponding functions with parameters (3). The exact packet multiplication identities give

$$
A_{a,r}|_{\mathrm{packet}}
=A_a^*
=\prod_{b\ne a}R_*(X_a/X_b),
\tag{4}
$$

and

$$
W_N|_{\mathrm{packet}}
=C_k^3\mathcal W_*(X)^k,\qquad
\mathcal W_*(X)=\prod_{a<b}W_*(X_a/X_b).
\tag{5}
$$

Here \(C_k\) is the actual internal source of one packet. Its phase is part of the exact multiplication identity; replacing it by a modulus is not allowed. Equations (4)–(5) hold on the packet surface near the branch, rather than only after restricting to the one-dimensional zero set.

Use the logarithmic derivative

$$
D(x)=x\partial_x\log R(x),
\qquad
F_s(x)=\sum_{\ell=0}^{k-1}D(x\omega^\ell)\omega^{-s\ell},
\qquad
U_s=F_0(1)-F_s(1).
\tag{6}
$$

The three-dimensional Fourier block for \(u_{a,r}=\omega^{sr}v_a\) is

$$
\begin{aligned}
(M_s)_{aa}
&=U_s+\sum_{b\ne a}F_0(q_a/q_b),\\
(M_s)_{ab}
&=-F_s(q_a/q_b)\qquad(a\ne b).
\end{aligned}
\tag{7}
$$

The zero block is

$$
M_0=kL_*,
\tag{8}
$$

where \(L_*\) is the full three-by-three logarithmic effective Bethe Laplacian. Define

$$
\boxed{\Delta_k(X)=\prod_{s=1}^{k-1}\det M_s(X).}
\tag{9}
$$

For \(k=1\), the empty product is one.

## Exact transverse elimination

Work in a local logarithmic chart of the gauge quotient. The simultaneous cyclic permutation \(r\mapsto r+1\) in all three packets acts on this quotient. Its fixed locus near (2) is the two-dimensional packet surface: the common multiplication by \(\omega\) has been quotiented out. The nonzero Fourier modes are precisely its normal directions.

Choose the logarithms of the Bethe multipliers that vanish on the untwisted fiber. The Bethe map is equivariant under the cyclic permutation. Consequently every nonzero target mode vanishes identically on the packet surface. Denote these \(3(k-1)\) target coordinates by \(g_\perp\), and the corresponding source coordinates by \(y\). Their normal derivative at \(y=0\) is the direct sum of (7):

$$
\partial_y g_\perp|_{y=0}
=\bigoplus_{s=1}^{k-1}M_s.
\tag{10}
$$

Suppose \(\Delta_k\ne0\) at the point under consideration. The holomorphic implicit function theorem gives a unique solution of \(g_\perp=0\) near that point. Since \(y=0\) already solves those equations for every nearby packet center,

$$
\boxed{g_\perp=0\quad\Longleftrightarrow\quad y=0}
\tag{11}
$$

in the chosen neighborhood. In particular, the solution does not move away from the packet when the two remaining center equations are varied.

Partial Grothendieck residue, or equivalently elimination of these regular Koszul factors, therefore divides the source by the transverse determinant and evaluates it at \(y=0\). There is no independent derivative of the physical source in a nonzero Fourier direction. Such derivatives can appear in a generic simultaneous target perturbation, but they do not survive as extra data after the regular factors are eliminated in the order (11).

This conclusion also applies to the descended source class. Regular-factor elimination is compatible with the Koszul differential and with the physical period transitions. It leaves a two-equation source class with the induced character computed below.

## Normalization

Let \(J_*\) be any two-by-two principal minor of \(L_*\). Away from the continuous branch, the full gauge-fixed Bethe determinant is

$$
\boxed{J_N=kJ_*\Delta_k.}
\tag{12}
$$

One way to fix the factor is to retain the common-translation mode temporarily. For a symmetric Laplacian of size \(N\), the product of its nonzero eigenvalues is \(N\) times a principal cofactor. The zero Fourier block has nonzero eigenvalue product \(3k^2J_*\), and the other blocks contribute \(\Delta_k\). Division by \(N=3k\) gives (12). The identity extends holomorphically to the branch, where both sides vanish.

Thus, in \(X_3=1\) coordinates, the induced two-form is

$$
\boxed{
\Omega_k^{\mathrm{red}}
=S_k(X)\,d\log X_1\wedge d\log X_2,\qquad
S_k(X)=\frac{C_k^3\mathcal W_*(X)^k}{k\Delta_k(X)}.
}
\tag{13}
$$

The normalization is also fixed by an ordinary nearby isolated point: its rank-\(N\) source divided by \(J_N\) equals the reduced source in (13) divided by \(J_*\). Equality then extends to the local proper trace, including the singular limit, by regular-factor elimination.

If the nonzero target modes are formed from \(f_i=1-A_i\) instead of \(\log A_i\), their derivative on the packet has the extra row factor \(\operatorname{diag}(-A_1^*,-A_2^*,-A_3^*)\) in each mode. Its determinant is exactly \(-1\), since \(\prod_aA_a^*=1\) on the entire packet surface. Thus the change supplies only the fixed orientation sign; it adds no center-dependent unit and changes no first normal jet in (20).

If one keeps \(q_1,q_2\) instead, (13) becomes

$$
\Omega_k^{\mathrm{red}}
=\frac{kC_k^3\mathcal W_*(q_1^k,q_2^k,1)^k}{\Delta_k}\,
d\log q_1\wedge d\log q_2.
\tag{14}
$$

Equations (13)–(14) concern one local packet branch. They do not insert an orbit multiplicity, a Weyl factor, or the global factor \(\mathcal I_1^{N-1}/N!\). Those factors belong to the full trace decomposition and must not be inferred from this local calculation.

## Determinant descent and period character

The block determinant in (9) is a function of the effective centers. Indeed,

$$
F_s(\omega x)=\omega^sF_s(x).
\tag{15}
$$

Changing the chosen \(k\)-th root \(q_a\) of \(X_a\) therefore conjugates \(M_s\) by a diagonal matrix. Each \(\det M_s\), and hence \(\Delta_k\), is unchanged. The ellipticity of \(D\) likewise gives invariance under \(q_a\mapsto pq_a\), which corresponds to \(X_a\mapsto P_*X_a\). Thus \(\Delta_k\) is a scalar meromorphic function on the effective elliptic configuration space.

There is also an exact transpose symmetry. Since \(R(x^{-1})=R(x)^{-1}\),

$$
D(x^{-1})=D(x),\qquad
F_s(x^{-1})=F_{k-s}(x),\qquad
M_s^{\,T}=M_{k-s}.
\tag{15a}
$$

In the last equality the two diagonal entries agree because \(F_s(1)=F_{k-s}(1)\). Hence

$$
\Delta_k=
\begin{cases}
\displaystyle\prod_{s=1}^{(k-1)/2}(\det M_s)^2,&k\ \text{odd},\\[6pt]
\displaystyle\det M_{k/2}
\prod_{s=1}^{k/2-1}(\det M_s)^2,&k\ \text{even}.
\end{cases}
\tag{15b}
$$

This is a complex square identity, not a positivity statement.

In contrast, the reduced source in (13) has character

$$
\boxed{
T_a^*\Omega_k^{\mathrm{red}}
=(A_a^*)^k\Omega_k^{\mathrm{red}},
\qquad X_a\mapsto P_*X_a.
}
\tag{16}
$$

This follows either from (5) or by moving all \(k\) particles of one packet through an original period. The residual zero equations remain \(A_a^*=1\), not \((A_a^*)^k=1\) on all their other branches.

The canonical two-equation descent must consequently use \(k\log A_a^*\). Replacing (13) by an ordinary rank-three physical source while retaining the usual single-character seam term would change the trace.

## First normal jet

Use additive effective coordinates

$$
X_1=e^{2\pi iP},\qquad X_2=e^{2\pi iQ},\qquad X_3=1,
\tag{17}
$$

and put \(f_i=1-A_i^*\). On a chart of the reduced continuous branch with \(\partial_Pf_1\ne0\), choose

$$
h=f_1,\qquad q=Q,\qquad
f_2=h\phi(h,q),\qquad
\phi=\phi_0+h\phi_1+O(h^2).
\tag{18}
$$

Write

$$
\Omega_k^{\mathrm{red}}
=\omega_k(h,q)\,dh\wedge dq,\qquad
\omega_k=\omega_{k,0}+h\omega_{k,1}+O(h^2),
\qquad F=\partial_Pf_1.
\tag{19}
$$

Every quantity on the right of the following identities is evaluated on the branch:

$$
\boxed{
\begin{aligned}
\omega_{k,0}
&=\frac{(2\pi i)^2S_k}{F},\\
\omega_{k,1}
&=(2\pi i)^2
\left(\frac{\partial_PS_k}{F^2}
-\frac{S_k\partial_PF}{F^3}\right).
\end{aligned}
}
\tag{20}
$$

Where \(S_k\ne0\), this is equivalently

$$
\boxed{
\frac{\omega_{k,1}}{\omega_{k,0}}
=
\frac{k\partial_P\log\mathcal W_*-
\displaystyle\sum_{s=1}^{k-1}
\operatorname{tr}\!\left(M_s^{-1}\partial_PM_s\right)}{F}
-\frac{\partial_PF}{F^2}.
}
\tag{21}
$$

Equation (20), rather than division by a vanishing source, applies at a zero of \(\mathcal W_*\). The matrices and their derivatives in (21) are the actual ones in (6)–(7). For example, changing \(P\) changes a relevant center ratio \(q_a/q_b\) at speed \(2\pi i/k\) times that ratio. No unspecified off-packet source derivative occurs.

Even though (5) is a \(k\)-th power identity, (21) is not the first jet of that power alone. The determinant logarithmic derivative and the change from \(P\) to the actual normal coordinate \(h\) both remain.

## Continuous Serre integrand

Assume in addition that the remaining reduced component is smooth and compact, isolated from other components, and satisfies \((f_1,f_2)=\mathcal I_C\), as in [continuous adjunction](finite-beta-continuous-koszul-adjunction.md). Assume that the transverse elimination and its holomorphic source extend over its resolved neighborhood.

Let \(\rho_1,\rho_2\) be effective period coordinates, \(\beta_i=\bar\partial\rho_i\), and \(B=1+|\phi_0|^2\). The normal localization calculation of [the rank-three trace](finite-beta-rank-three-continuous-trace.md), with the character (16), gives

$$
\boxed{
\begin{aligned}
\eta_k=dq\wedge\bigg[
&\frac{k\omega_{k,0}}{B}
\left(\beta_2-\overline{\phi_0}\beta_1\right)\\
&-\frac{\omega_{k,1}
+k\omega_{k,0}(\rho_1+\phi_0\rho_2)}{B^2}
\bar\partial\overline{\phi_0}\\
&+\frac{2\omega_{k,0}\phi_1\overline{\phi_0}}{B^3}
\bar\partial\overline{\phi_0}
\bigg],
\qquad
\mathfrak T_{C,k}
=\frac1{2\pi i}\int_C\eta_k.
\end{aligned}
}
\tag{22}
$$

The replacement in that calculation is \(\rho_i\mapsto k\rho_i\), \(\beta_i\mapsto k\beta_i\), together with the actual source (13). The map coefficients \(\phi_0,\phi_1\) remain those of the effective Bethe equations. In particular, the first and second lines of (22) retain the packet character; the last line retains the nonlinear normal map.

If the actual ordered-fiber curve is written as

$$
R_*(r_1)=R_*(r_2)=R_*(r_3)=\lambda,
\qquad r_1r_2r_3=1,
\tag{23}
$$

then \(\Delta_k|_C\) is invariant under permutation of that fiber and hence descends to a meromorphic function \(d_k(\lambda)\) on its \(\lambda\)-sphere. To see the permutation invariance, use oriented edge coordinates \((r_1,r_2,r_3)=(X_2,X_1/X_2,1/X_1)\). Cyclic permutations come from particle relabeling. A transposition comes from particle relabeling together with inversion of the configuration; inversion exchanges modes \(s\) and \(k-s\), leaving the complete product (9) unchanged. With the effective rank-three source norm

$$
\mathcal W_*|_C=C_*\frac{(\lambda+1)^2}{\lambda},
\tag{24}
$$

the restricted reduced source coefficient is

$$
S_k|_C
=\frac{C_k^3}{k\,d_k(\lambda)}
\left[C_*\frac{(\lambda+1)^2}{\lambda}\right]^k.
\tag{25}
$$

This is useful input to (22), but does not replace (20)–(21). Nor does the restriction \(d_k(\lambda)\) alone determine its derivative normal to the curve.

## Consequence for a large-rank estimate

The exact reduction identifies three quantities that a signed bound for this actual family must control together: the reduced source (13), its first jet (20), and the compact pairing (22). The already established finite-rank identity \(\mathcal E_N=0\) transfers the resulting component trace to the physical problem with the full normalization; it does not estimate any of these quantities.

In particular:

* A bound for the packet source in (5) alone is insufficient.
* A nonzero numerical value of \(\Delta_k\) at one \(\lambda\) proves no compact transverse-invertibility statement.
* A determinant zero encountered on the component invalidates that local elimination chart. Its grouped contribution must remain in the full proper trace.
* Taking absolute values of the separate terms of (22) would require their own bounds and can discard the cancellations supplied by the complete Serre pairing.

The nonzero-mode blocks reduce the dimension of the remaining problem, but their determinant and derivative have not been bounded uniformly in \(k\) here. No quadratic action or dominance conclusion follows from (25) alone.
