# Projected state shift and the quadratic field dictionary

In an explicit inverse-picture kinetic frame, the computed first-level cubic interaction gives the quadratic mass-squared term

\[
\boxed{
K^{(2)}_{\rm kin}
=\frac{f^2}{16}
\begin{pmatrix}
10&-\sqrt{231}&0\\
-\sqrt{231}&0&0\\
0&0&10
\end{pmatrix}_{B,D,R}.}
\tag{1}
\]

Each first-order bright eigenstate $(B\pm R)/\sqrt2$ has expectation $5f^2/8$ in this matrix. At $f=4/L$, this particular contribution is $10/L^2$. It is derived from the momentum dependence and RR kinetic pairing of the cubic vertex; it is not fitted to the Konishi spectrum. The background insertion and modified four-point term must be expressed in the same frame before adding them. Equation (1) alone is not the physical quadratic coefficient.

The common massive-channel stub dependence cancels exactly between this state-shift term and the modified four-point term. Both statements retain the inverse-picture operator; replacing its pairing by a Frobenius norm gives a different, incorrect momentum derivative.

## Off-shell image frame

Let $m^2=4/\alpha'$, take a massive rest momentum with variable positive energy $E$, and put

\[
x=E/m,\qquad \ell=\frac{\alpha'}4(m^2-E^2)=1-x^2.
\tag{2}
\]

All transverse polarization projectors are held in their rest-frame form. The NSNS $44$ and $84$ kets have constant kinetic norms in this continuation. The RR ket needs separate treatment.

For one Ramond chiral sector, let $A(v)$ denote the level-one transverse bosonic-oscillator state and $B(v)$ the transverse fermion-oscillator state over the opposite-chirality Ramond ground state. The vector-spinor coefficient $v_M$ is transverse and gamma-traceless. With $c=\sqrt{\alpha'}/2$, the free supercurrent zero mode acts as

\[
G_0 A(v)=cA(v\slashed p)+B(v),
\qquad
G_0 B(v)=A(v)-cB(v\slashed p),
\qquad G_0^2=\ell.
\tag{3}
\]

The massive chiral vertex, after its fixed normalization is stripped, is consequently

\[
U(p)=G_0(p)B=A-cB\slashed p.
\tag{4}
\]

This is the oscillator form of the BMP vertex: the identity
$\Gamma_NJ_{-1}^{MN}S=4\sqrt2\psi_{-1}^MS+2\Gamma^M\partial S$
from [the RR four-point calculation](mixed-rr-external.md) gives exactly its relative coefficient. Positive super-Virasoro modes annihilate this transverse gamma-traceless continuation; only the mass-shell condition changes. The inverse $G_0^{-1}=G_0/\ell$ is used away from $\ell=0$ and extended on the specified image $U=G_0B$. No inverse on the full on-shell kernel is asserted.

In [Sen's SFT formulation, equations (4.21)–(4.27)](https://arxiv.org/html/1501.00988#S4.SS3), the physical RR propagator contains $\mathcal G/L_0^+$, with $\mathcal G=\mathcal X_0\widetilde{\mathcal X}_0$. On the image branch $\Psi=\mathcal G\widetilde\Psi$, the physical kinetic pairing is proportional to $\langle\widetilde\Psi,\mathcal G\widetilde\Psi\rangle$. Its chiral matter part in (4) is

\[
\langle B,G_0B\rangle
=-c\langle B,\slashed p B\rangle,
\tag{5}
\]

because $A$ and $B$ have orthogonal oscillator content. At rest this is linear in $E$. The two chiral sectors therefore contribute $x^2$ relative to their value at $x=1$.

The analytic BMP scalar polarization itself is $t_R(x)=xt_R(1)$. Its two appearances in the kinetic bilinear supply another $x^2$. Thus

\[
\boxed{G_R(x)=x^4G_R(1),
\qquad |R(x)\rangle_{\rm can}=x^{-2}|R(x)\rangle_{\rm raw}.}
\tag{6}
\]

This result uses the inverse-picture kinetic pairing, not $\langle U,U\rangle$. Choosing a constant $t_R$ instead gives a raw Gram $x^2$ and a canonical rescaling $x^{-1}$, with the same canonical cubic functions below.

## Actual cubic derivative

At zero background momentum the BMP $44$–RR chiral cubic contains the derivative-pair contraction and no extra power of $E$. The $84$–RR chiral cubic instead comes from the fermionic part of (3), giving one power of $E$ per chirality. Including $t_R(x)=xt_R(1)$, the two raw closed-string cubics therefore scale as $x$ and $x^3$. The Gram conversion (6) gives the exact canonical rest-family coefficients

\[
\boxed{
C_{44,R}(x)=\zeta_B\frac{\sqrt{22}}x,
\qquad C_{84,R}(x)=\zeta_B\sqrt{42}\,x.}
\tag{7}
\]

The overall sphere coupling is stripped. Their on-shell values are those of [the complete first-level cubic calculation](konishi-flux-mixing.md). This continuation uses the explicit zero-momentum vertices, not an assumption that every canonical component is proportional to $E$.

Define the orthonormal NSNS directions

\[
B=\frac{\sqrt{22}|44\rangle+\sqrt{42}|84\rangle}{8},
\qquad
D=\frac{\sqrt{42}|44\rangle-\sqrt{22}|84\rangle}{8}.
\tag{8}
\]

Then

\[
C_{B,R}(x)=\frac{\zeta_B}{8}(22x^{-1}+42x),
\qquad
C_{D,R}(x)=\frac{\sqrt{231}\,\zeta_B}{4}(x^{-1}-x).
\tag{9}
\]

In particular,

\[
\frac{C'_{B,R}(1)}{C_{B,R}(1)}=\frac5{16},
\qquad C'_{D,R}(1)=-\frac{\sqrt{231}}2\zeta_B.
\tag{10}
\]

After the established conversion to mass-squared units, write the first-order matrix as $K_1(E)=fA(E)$. At $E=m$,

\[
K_1(m)=2mf
\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix},
\qquad
A'(m)=\frac18
\begin{pmatrix}0&0&5\\0&0&-\sqrt{231}\\5&-\sqrt{231}&0\end{pmatrix}.
\tag{11}
\]

The overall RR/source phase determines which analytic bright combination is assigned the lower first-order mass. It does not affect the even-in-$f$ term (1): a consistent RR rephasing changes both first-order matrices together.

## Jordan state and Hermitian reduction

For a branch with first-order eigenvalue $2smf$, $s=\pm1$, the energy shift is $\delta E_s=sf$. The projected first-order generalized state has the form

\[
Y_s^{(1)}
=sf\,\left.\partial_E\Psi_s(E)\right|_{E=m}
+v_s,
\qquad \Psi_s(E)=\frac{\Psi_B(E)+s\Psi_R(E)}{\sqrt2}.
\tag{12}
\]

Here $v_s$ denotes the remaining same-level polarization/gauge choice, with its component along $\Psi_s(m)$ removed by normalization. The derivative includes the plane-wave factor $i\delta p\cdot X$, the two Ramond chiral vertices, the scalar polarization, and the Gram factor $x^{-2}$. This is the concrete derivative required by [CCY, equations (2.28)–(2.34)](https://arxiv.org/html/1811.00032v4#S2.SS3). Retaining only $i\delta p\cdot X$ omits (10).

For an invariant way to read its eigenvalue contribution, use dimensionless mass-shell units and write

\[
\mathscr K(\ell)=\ell\mathbf1+C_0+\ell C_\ell+D+O(f^3),
\tag{13}
\]

where $C_0=O(f)$, $C_\ell=O(f)$, and $D=O(f^2)$ is the background plus modified four-point matrix in this frame. Terms are counted on $\ell=O(f)$. A Hermitian kinetic normalization gives

\[
\mathscr K_{\rm eff}
=\ell\mathbf1+C_0+D-\frac12\{C_0,C_\ell\}+O(f^3).
\tag{14}
\]

Put $\kappa_\ell=\alpha'(2mf)/4$. Equations (9)–(10) and $\partial_\ell=-\tfrac12\partial_x$ at $x=1$ give

\[
-\frac12\{C_0,C_\ell\}
=\frac{\kappa_\ell^2}{64}
\begin{pmatrix}10&-\sqrt{231}&0\\-\sqrt{231}&0&0\\0&0&10\end{pmatrix}.
\tag{15}
\]

Multiplying by $4/\alpha'$ proves (1). Its eigenvalues as a separate matrix are $\{21,-11,10\}f^2/16$; it need not be positive. Its two bright expectations are both $5f^2/8$, and its dark diagonal entry is zero. The displayed $B$–$D$ entry can change the eigenvectors at order $f$, but its second-order-matrix insertion shifts a bright eigenvalue only at order $f^3$, since the first-order bright/dark separation is $O(mf)$.

## Mixed-flux polarization

Equation (1) is the contribution for the **full** Freund–Rubin insertion $F_0=F_++F_-$. It includes both same-null squares and their mixed term. It must not be added unchanged to a background or four-point result calculated only for $F_+F_-$.

Write the corresponding first-order mass-squared operators as $V_0(E)=V_+(E)+V_-(E)$, with the physical flux amplitudes already included, and use a prime for $\partial_E$ at $E=m$. The full and mixed kinematic operators are

\[
K^{(2)}_{{\rm kin},0}=\frac1{4m}\{V_0,V_0'\},
\qquad
K^{(2)}_{{\rm kin},\times}
=\frac1{4m}\left(\{V_+,V_-'\}+\{V_-,V_+'\}\right).
\tag{15a}
\]

On either bright state $u_s=(B+sR)/\sqrt2$, the computed on-shell cubic maps obey
$V_+u_s=V_-u_s=V_0u_s/2$. Hermiticity and $V_+'+V_-'=V_0'$ then give

\[
\boxed{
\langle u_s,K^{(2)}_{{\rm kin},\times}u_s\rangle
=\frac12\langle u_s,K^{(2)}_{{\rm kin},0}u_s\rangle
=\frac5{16}f^2.}
\tag{15b}
\]

No equality between the two individual off-shell derivatives is assumed. At $f=4/L$, the mixed contribution is $5/L^2$, whereas the full-flux contribution quoted above is $10/L^2$. Equation (15b), rather than the latter value, is the term to combine with the mixed background and mixed four-point components in the same field frame.

## Massive-channel stub compensation

Let $r$ be a common cubic stub radius. Both fluctuating legs contribute their closed conformal weight, so at common momentum

\[
C_r(\ell)=r^{4\ell}C_1(\ell).
\tag{16}
\]

In the Jordan-state description it is easy to lose one factor. The bra stub also differentiates when the momentum delta-function derivative is factored:

\[
F(p')\partial_p\delta(p-p')
=F(p)\partial_p\delta(p-p')
+(\partial_pF)(p)\delta(p-p').
\tag{17}
\]

Thus a common change $r\mapsto re^a$ gives

\[
C_\ell\mapsto C_\ell+4aC_0,
\qquad D\mapsto D+4aC_0^2.
\tag{18}
\]

The second relation is the finite sewn-propagator change: $r^{4\ell}/\ell=\ell^{-1}+4\log r+O(\ell)$. It concerns the two massive channels; the background-collision channel has its own accompanying dictionary. Substitution into (14) proves exact cancellation of (18).

In mass-squared units the two changes are

\[
\delta D_{\rm phys}=\alpha'aK_1(m)^2
=16af^2(P_B+P_R),
\qquad
\delta K_{\rm kin}^{(2)}=-16af^2(P_B+P_R).
\tag{19}
\]

Consequently the round finite four-point value zero cannot be combined with a cubic derivative evaluated at a different stub radius. Equation (19) supplies the explicit compensating term.

## Background differential operator in the same frame

The background insertion contains coordinate polynomials, so in momentum space it is generally a differential operator. The change (6) must act on that operator, including its derivatives. If $S(p)$ is the raw-to-canonical frame, its quadratic-form transformation is

\[
W_{\rm can}=S(p)^\dagger W_{\rm raw}(p,\partial_p)S(p),
\qquad S(E)=\operatorname{diag}(1,1,x^{-2}).
\tag{20}
\]

For example, in the RR rest-energy component with an operator ordered as
$W_{\rm raw}=a(E)\partial_E^2+b(E)\partial_E+c(E)$, the scalar factor $s=x^{-2}$ gives

\[
sW_{\rm raw}s
=s^2\left[
a\partial_E^2+\left(b-\frac{4a}{E}\right)\partial_E
c-\frac{2b}{E}+\frac{6a}{E^2}
\right].
\tag{21}
\]

The new multiplication term can be of precisely the curvature order being computed. Momentum-dependent transverse projectors and the AdS right-moving reflection must likewise be differentiated in directions where the background operator probes them. Equation (21) only displays the scalar Gram part of that conversion.

Thus the contribution $5f^2/8$ is fixed in the explicit image frame, but it must not be added directly to a raw background expectation value obtained before (20). The full quadratic coefficient requires the converted background matrix and a common finite subtraction prescription. No value for that remaining combination is assumed here.
