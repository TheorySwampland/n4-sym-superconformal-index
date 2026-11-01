# Mixed five-form backreaction

The two null five-forms used in the [first-order level bound](constant-flux-level-bound.md) generate a nonzero mixed NSNS background at quadratic order. This note computes that background, its universal RR collision logarithm, the exact norm of its intrinsic oscillator quadrupole, and a specified bosonic Hamiltonian contact whose first-level norm is $f^2/2$. These are definite second-order data. They do not determine the remaining finite massive four-point contact or a complete mass correction.

## Mixed Ricci tensor

Use the conventional IIB normalization $R_{MN}=F_{MPQRS}F_N{}^{PQRS}/96$, Lorentz signature $(-,+,\ldots,+)$, and

\[
F=f(e^{01234}+e^{56789})=F_++F_-,\qquad
F_\pm=\frac f2(e^0\pm e^9)\wedge(e^{1234}\pm e^{5678}).
\tag{1}
\]

Put $k=f^2/16$, let $I,J=1,\ldots,8$, and extend $J_{IJ}=\operatorname{diag}(1_4,-1_4)$ to a ten-dimensional tensor with zero components in directions zero and nine. To avoid confusing the matrix with an index, write $Q(X)=X^M J_{MN}X^N=U-V$, where $U=\sum_{i=1}^4(X^i)^2$ and $V=\sum_{i=5}^8(X^i)^2$.

The mixed source is the coefficient containing one insertion of each flux:

\[
S_{MN}:=R^\times_{MN}
=\frac{F_{+\,MPQRS}F_{-\,N}{}^{PQRS}
+F_{-\,MPQRS}F_{+\,N}{}^{PQRS}}{96}
=-4kJ_{MN}.
\tag{2}
\]

In particular, $S_{00}=S_{99}=S_{09}=0$ and $\eta^{MN}S_{MN}=0$. Each isolated null field has plane-wave frequency $\mu^2=k/2$, and its Ricci tensor is supported on its null direction. The sum of their Ricci tensors has only $R_{00}=R_{99}=4k$. Adding (2) gives the Freund–Rubin result $R_{ab}=-4k\eta_{ab}$ for $a,b=0,\ldots,4$ and $R_{\alpha\beta}=4k\delta_{\alpha\beta}$ for $\alpha,\beta=5,\ldots,9$.

Thus adding the two complete plane-wave backgrounds omits (2). Linearity of the first-order RR bracket does not extend to their quadratic backgrounds.

## Curvature and metric representative

The equal-radius $AdS_5\times S^5$ product and the isotropic ten-dimensional plane waves in (1) have zero ten-dimensional Weyl tensor. Their curvature difference is therefore fixed by (2):

\[
R^\times_{MNPQ}
=\frac18\left(
\eta_{MP}S_{NQ}+\eta_{NQ}S_{MP}
-\eta_{MQ}S_{NP}-\eta_{NP}S_{MQ}\right).
\tag{3}
\]

For example,

\[
R^\times_{0I0J}=\frac k2J_{IJ},\qquad
R^\times_{9I9J}=-\frac k2J_{IJ}.
\tag{4}
\]

Within the first transverse four-dimensional block the sectional curvature is $-k$; within the second it is $+k$; between the two blocks it vanishes. These statements specify the remaining independent components of (3).

A particularly simple local metric perturbation is

\[
\boxed{h^\times_{MN}(X)=\frac k2Q(X)\eta_{MN}.}
\tag{5}
\]

Indeed, writing $h=2\omega\eta$ gives $\omega=kQ/4$ and $\Box\omega=0$. The linearized Ricci tensor in ten dimensions is $R^{(1)}_{MN}=-8\partial_M\partial_N\omega-\eta_{MN}\Box\omega=-4kJ_{MN}$. Its linearized Weyl tensor vanishes, proving (3). A constant dilaton is consistent at this order because both the scalar curvature and the self-dual five-form scalar contraction vanish.

For comparison, the Riemann normal-coordinate representative is

\[
h^{\times,\mathrm{RNC}}_{MN}
=-\frac13R^\times_{MPNQ}X^PX^Q
=\frac k6\left[
Q\eta_{MN}+X^2J_{MN}
-X_M(JX)_N-X_N(JX)_M\right].
\tag{6}
\]

The difference of (5) and (6) is $\partial_M\xi_N+\partial_N\xi_M$, with

\[
\xi_M=\frac k6QX_M-\frac k{12}X^2(JX)_M.
\]

The conformally flat completion in (3) uses the specified Freund–Rubin product geometry. The RR collision fixes its Ricci tensor; a black-brane Weyl curvature is additional homogeneous NSNS background data and is not inferred from that collision.

## Collision logarithm and worldsheet insertion

In [Cho–Collier–Yin, equations (2.16)–(2.18), (3.3)–(3.8)](https://arxiv.org/html/1811.00032v4#S3.SS1), the RR pair produces the massless NSNS source and its local worldsheet logarithm. Their plane-wave normalization has $R_{++}=8\mu^2$ and logarithmic coefficient $4\mu^2\log\delta/\pi$. Polarizing that quadratic relation and using the conventional physical five-form normalization gives the mixed bosonic logarithm

\[
\boxed{
\mathcal I_{\log}^{\times}
=\frac{\log\delta}{2\pi}\int d^2z\,
S_{MN}\partial X^M\bar\partial X^N
=-\frac{2k\log\delta}{\pi}\int d^2z\,
J_{IJ}\partial X^I\bar\partial X^J.}
\tag{7}
\]

Here $d^2z=|dz\wedge d\bar z|$ is the source's measure, $\delta$ is its worldsheet short-distance cutoff, and only the leading bosonic metric operator is displayed. The coefficient contains both mixed orderings from the quadratic background expansion. Equation (7) is an actual nonzero mixed RR OPE datum; it has opposite signs in the two transverse blocks.

The corresponding bosonic NSNS sigma-model insertion in the representative (5) is

\[
\boxed{
\delta S^\times_{\mathrm{bos}}
=\frac{k}{4\pi\alpha'}\int d^2z\,
Q(X)\,\eta_{MN}\partial X^M\bar\partial X^N.}
\tag{8}
\]

Its NSR supersymmetric completion and the necessary ghost terms are part of the background string field. The metric contribution to the Weyl anomaly cancels (7), just as the null component does in the cited calculation. A coefficient of $\log\delta$ fixes a subtraction, not its finite part.

The distinction is explicit in [Cho–Collier–Yin, equations (2.34)–(2.35)](https://arxiv.org/html/1811.00032v4#S2.SS3.SSS2): the second-order fluctuation equation combines the massless background insertion $W^{(2)}_{\rm NS}$, the first-order degenerate-state correction, and a modified four-point amplitude with on-shell propagation subtracted. The mixed polarization of that formula contains (8) plus the mixed reduced-resolvent and finite four-point terms. Equation (8) cannot replace those terms. Its division from them also changes under local field redefinitions, while the final physical dispersion relation does not.

## Exact oscillator quadrupole

There is a useful complete-level estimate for the coefficient $Q$ of the explicit metric insertion. Use the eight physical transverse bosons of the flat light-cone string and remove their center-of-mass coordinates. At $\tau=0$,

\[
Y^I(\sigma)=i\sqrt{\frac{\alpha'}2}
\sum_{r\ne0}\frac1r
\left(\alpha_r^I e^{ir\sigma}+\widetilde\alpha_r^I e^{-ir\sigma}\right),
\qquad
[\alpha_r^I,\alpha_s^J]=r\delta_{r+s,0}\delta^{IJ}.
\]

Let $P_n$ project onto the full level-matched physical oscillator level $(n,n)$, including the fermionic oscillator states and the zero-mode multiplet. The projected normal-ordered quadrupole is exactly

\[
\begin{aligned}
\mathsf Q_n
&=P_n\frac1{2\pi}\int_0^{2\pi}:Y^I J_{IJ}Y^J:\,d\sigma\,P_n\\
&=\alpha'P_n\sum_{r\ge1}\frac1{r^2}
\left(\alpha_{-r}^I J_{IJ}\alpha_r^J
+\widetilde\alpha_{-r}^I J_{IJ}\widetilde\alpha_r^J\right)P_n.
\end{aligned}
\tag{9}
\]

The omitted left-right terms create or annihilate a pair of level $r$ and disappear between the two projections. On either chiral side, the absolute value of the remaining operator is bounded by $\alpha'\sum_{r,I}N_{r,I}/r\leq\alpha'\sum_{r,I}rN_{r,I}\leq\alpha'n$. Fermions only reduce the available bosonic level. The bound is attained by placing all $n$ bosons at mode one in a positive or negative direction on both sides. Therefore

\[
\boxed{\|\mathsf Q_n\|=2\alpha'n,\qquad
\left\|\frac k2\mathsf Q_n\right\|=k\alpha'n
=\frac{f^2\alpha'n}{16}.}
\tag{10}
\]

The second norm is the exact norm of the averaged conformal metric factor in (5), not the norm of the full second-order mass operator. At the first level the oscillator-factor eigenvalues of $\mathsf Q_1/\alpha'$ are $-2,-1,0,1,2$, with multiplicities $16,64,96,64,16$ before including the universal 256-dimensional left-right zero-mode space. In particular, the states with one mode-one boson on each side have eigenvalue $s_I+s_J$, where $s_I=\pm1$ is the block sign.

This makes the mixed background visible already on the first massive level. It also identifies its first possible large-level scale: the intrinsic metric factor is order one at $n\sim L^2/\alpha'$ when $f=4/L$. The next calculation includes the bosonic longitudinal constraints and worldsheet derivatives for this representative. The fermionic completion and finite RR contact still have to be included before drawing a conclusion about physical mass eigenvalues.

## Bosonic Hamiltonian contact

The conformal representative (5) permits a definite oscillator calculation beyond the metric-factor estimate. Consider the bosonic sigma model with $g_{MN}=a(Y)\eta_{MN}$, where $a=1+kQ/2$ to the order needed. Work in phase-space uniform light-cone gauge, with $\sigma\in[0,2\pi]$, $X^{+\prime}=0$, and constant momentum density $p_-=-P^+/(2\pi)$. This gauge does not also impose conformal worldsheet gauge in the deformed metric.

For string tension $T=(2\pi\alpha')^{-1}$, the two canonical constraints are

\[
p_MX^{M\prime}=0,\qquad
g^{MN}p_Mp_N+T^2g_{MN}X^{M\prime}X^{N\prime}=0.
\]

They give

\[
X^{-\prime}=-\frac{p_IY^{I\prime}}{p_-},\qquad
p_+=\frac{p_Ip_I+T^2a^2Y^{I\prime}Y^{I\prime}}{2p_-}.
\]

Consequently, setting $\Pi_I=2\pi\alpha'p_I$ and writing $\langle\cdot\rangle_\sigma$ for the average over $\sigma$,

\[
2P^+P^-
=\frac1{\alpha'^2}\left\langle\Pi^2+a^2Y'^2\right\rangle_\sigma,
\qquad
\delta(2P^+P^-)
=\frac{k}{\alpha'^2}\left\langle Q(Y)Y'^2\right\rangle_\sigma.
\tag{11}
\]

The cancellation of a possible $Q\Pi^2$ term follows from solving the constraints. At $k=0$, the normal-ordered expression gives $2(N_L+N_R)/\alpha'=4n/\alpha'$ at zero transverse momentum, fixing its normalization.

Remove the transverse center-of-mass coordinate and momentum, and define the flat-normal-ordered intrinsic bosonic contact

\[
\boxed{\delta\mathsf M^2_{B,n}
=\frac{k}{\alpha'^2}P_n
\left\langle:(Y^I J_{IJ}Y^J)Y'^KY'^K:\right\rangle_\sigma P_n.}
\tag{12}
\]

This is a specified contribution to the light-cone mass-shell operator. Center-of-mass removal is an oscillator compression, not a claim that the exact curved-background Hamiltonian preserves such a subspace. Normal ordering in (12) fixes the contact prescription; the classical constraint alone does not determine quantum counterterms or the complete supersymmetric operator.

At level one, only mode-one bosons contribute to the nonzero compression in (12). Put $a_I=\alpha_1^I$, $b_I=\widetilde\alpha_1^I$, $A_I=a_Ie^{i\sigma}$, and $B_I=b_Ie^{-i\sigma}$. Then

\[
Y^I=i\sqrt{\frac{\alpha'}2}(A_I-A_I^\dagger+B_I-B_I^\dagger),
\qquad
Y^{I\prime}=\sqrt{\frac{\alpha'}2}(-A_I-A_I^\dagger+B_I+B_I^\dagger).
\tag{13}
\]

On the 64-dimensional space $|ij\rangle=a_i^\dagger b_j^\dagger|0\rangle$, a surviving normal-ordered monomial contains one creation and one annihilation operator from each chirality. Summing their 24 assignments to the four factors in (12) gives

\[
\begin{aligned}
\mathsf C&:=\frac1{\alpha'^2}P_{BB}
\left\langle:QY'^2:\right\rangle_\sigma P_{BB}\\
&=(J_L+J_R)(1-\mathsf S)
+|\Omega\rangle\langle\Omega_J|
+|\Omega_J\rangle\langle\Omega|,
\end{aligned}
\tag{14}
\]

where $\mathsf S|ij\rangle=|ji\rangle$, $\Omega=\sum_{i=1}^8|ii\rangle$, and $\Omega_J=\sum_i s_i|ii\rangle$ with $s_i=J_{ii}$. More explicitly,

\[
\langle ab|\mathsf C|ij\rangle
=(s_a+s_b)(\delta_{ai}\delta_{bj}-\delta_{aj}\delta_{bi})
+(s_a+s_i)\delta_{ab}\delta_{ij}.
\tag{15}
\]

The trace states $\tfrac12\sum_{i=1}^4|ii\rangle$ and $\tfrac12\sum_{i=5}^8|ii\rangle$ have eigenvalues $+8$ and $-8$. The antisymmetric tensors within the respective four-dimensional blocks have eigenvalues $+4$ and $-4$, each with multiplicity six. Every remaining two-boson state has eigenvalue zero. Thus the spectrum of $\mathsf C$ is $-8,-4,0,4,8$, with multiplicities $1,6,50,6,1$.

The other 192 first-level GS oscillator patterns contain fewer than two bosons and are annihilated by the normal-ordered quartic compression. The operator is also the identity on the universal zero-mode space. Therefore the specified contact on the complete first level obeys

\[
\boxed{\|\delta\mathsf M^2_{B,1}\|=8k=\frac{f^2}{2}.}
\tag{16}
\]

Before including the 256-dimensional zero-mode factor, its nonzero eigenvalues are $\pm f^2/2$ once each and $\pm f^2/4$ six times each, and its zero multiplicity is 242. This is a genuine finite first-level matrix for the chosen bosonic metric contact. It is neither the Konishi mass shift nor the complete quadratic Freund–Rubin operator: the fermionic background coupling, RR reduced-resolvent and finite contact, other metric components, and background-field redefinitions affect the physical combination.

For comparison, each completed null plane-wave oscillator problem gives a positive first-level quadratic shift $4\mu^2=2k$. The mixed contribution (16) is an indefinite component of a different, unfinished quadratic calculation. Its signs and normalization are explicit, but no positivity statement about the complete mixed answer follows until the complementary terms are included. Polarizing norms of the two completed null problems does not determine this missing physical combination.

## Result and scope

The calculation supplies a nonzero mixed Ricci/Riemann tensor, an explicit quadratic NSNS string-background representative, its universal collision logarithm, a sharp complete-level oscillator-quadrupole norm, and the exact first-level spectrum of a specified bosonic Hamiltonian contact. The mixed source is not captured by adding the two isolated plane-wave mass shifts. A calculation of the finite mixed four-point contribution and the fermionic completion in the same convention remains necessary for the complete second-order operator. The black-brane Weyl background and the subsequent thermal response remain additional data.

The subsequent [complete leading scalar four-point calculation](mixed-nsns-scalar-block.md) combines the reflected $44$, $84$, and external RR components of Konishi. Its nonzero mixed kernel has a positive reduced Gram form and a zero finite part in the specified round power/log subtraction, with explicit subtraction-scale dependence. Matching that finite function to this background insertion and the degenerate-state correction remains necessary. The [ordered fermionic contact](fermionic-curvature-contact.md) gives a positive completed radial block in the exact superparticle sector; it does not complete the massive-string background calculation.

The rational tensor contraction, first-level oscillator multiplicities, all 4096 entries of the two-boson contact matrix, and its complete exact eigenbasis are reproduced by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/cross-flux-backreaction.py`.
