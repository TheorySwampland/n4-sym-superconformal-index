# Complete-level quadratic correction in a null five-form background

The exact type-IIB plane wave gives a sharp, positive second-order operator on every flat string oscillator level. At fixed light-cone momentum $p^+>0$, set $a=\alpha'p^+\mu$, where $\mu$ is the metric frequency. After separating center-of-mass motion and fermion zero modes, the quadratic oscillator mass-shell correction is

\[
\boxed{\delta M^2_{n,(2)}
=\alpha'(p^+)^2\mu^2\sum_{r\geq1}\frac{N_r}{r},
\qquad
\left\|\delta M^2_{n,(2)}\right\|
=2n\alpha'(p^+)^2\mu^2.}
\tag{1}
\]

Here $N_r$ counts all physical bosonic and fermionic excitations in both chiral sectors, with level matching $\sum_r rN_{r,L}=\sum_r rN_{r,R}=n$. Evaluating this fixed-$p^+$ operator at the flat rest value $p^+=m_n/\sqrt2$, $m_n^2=4n/\alpha'$, gives

\[
\boxed{\left\|\delta M^2_{n,(2)}\right\|=4n^2\mu^2.}
\tag{2}
\]

The result includes the nonzero-fermion reduced resolvent and the bosonic NSNS metric backreaction. Their vacuum terms cancel mode by mode. The corresponding **absolute** reduced-resolvent expression instead has a logarithmic ultraviolet divergence, already on the empty high-frequency modes. Thus (1) is a bound on the completed signed operator, not a bound obtained by estimating each intermediate contribution absolutely.

## Exact oscillator operator

Use the conventional Einstein normalization $R_{MN}=F_{MPQRS}F_N{}^{PQRS}/96$ and

\[
ds^2=-2dx^+dx^- -\mu^2x_Ix_I(dx^+)^2+dx_Idx_I,
\qquad
F_5=4\mu\,dx^+\wedge(e^{1234}+e^{5678}).
\tag{3}
\]

The exact light-cone Green–Schwarz action is quadratic. Its internal nonzero-mode Hamiltonian, written on a fixed occupation-number space by the canonical oscillator transformation, is

\[
H_{\rm osc}(a)
=\frac1{\alpha'p^+}\sum_{r\geq1}\sqrt{r^2+a^2}\,N_r.
\tag{4}
\]

This follows from [Metsaev–Tseytlin, equations (1.6)–(1.7) and (2.33)](https://arxiv.org/html/hep-th/0202109#S2.SS2). Their printed RR field is rescaled; $\mu$ here is their metric frequency. Both sectors have eight physical species. Normal ordering cancels the nonzero-mode bosonic and fermionic vacuum energies.

Let $P_n$ project onto the finite-dimensional internal space with level $n$ in each chiral sector, including all zero-mode spin polarizations. The oscillator transformation preserves the level-matching occupation labels. It therefore supplies a specific unitary identification of the deformed oscillator sectors with the flat space $P_n\mathcal H$. Equation (4) is an effective operator in that identification, not a claim that the original flat occupation operators commute with the deformed Hamiltonian.

The mass-shell oscillator operator is $M^2_{\rm osc}=2p^+H_{\rm osc}$. Expanding (4) gives

\[
\delta M^2_{n,(2)}=\frac{a^2}{\alpha'}S_1,
\qquad
S_j:=P_n\sum_{r\geq1}\frac{N_r}{r^j}P_n.
\tag{5}
\]

For every $j\geq1$,

\[
0\leq S_j\leq2n\mathbf1,
\tag{6}
\]

because $r^{-j}\leq r$ and the total level is $2n$. The upper bound is attained by putting $n$ bosons of mode $r=1$ in each chiral sector. Fermion occupancy restrictions do not weaken this example. Thus $\|S_j\|=2n$, proving the exact norm in (1).

For $S_1$ there is also the sharp lower bound $S_1\geq2\mathbf1/n$: occupied modes have $r\leq n$, so $1/r\geq r/n^2$. One mode-$n$ boson in each chirality attains it. At the flat rest value, the quadratic spectrum consequently lies in $[4\mu^2,4n^2\mu^2]$.

## Reduced-resolvent derivation

The cancellation behind (5) can be seen before diagonalization. Work initially with a common finite mode cutoff $K$, and use the dimensionless Hamiltonian $D=\alpha'p^+H$. At zero flux its nonzero-mode energy on $P_n$ is $2n$. Diagonalize the transverse Clifford matrix $\Pi$ with eigenvalues $\eta_A=\pm1$, $A=1,\ldots,8$, and write

\[
K_r^+=\sum_{A=1}^8\eta_A c_{rA,L}^\dagger c_{rA,R}^\dagger,
\qquad K_r^-=(K_r^+)^\dagger.
\tag{7}
\]

A harmless fermion phase makes the linear interaction $a\sum_r(K_r^++K_r^-)$. Each $K_r^+$ raises both flat chiral levels by $r$; $K_r^-$ lowers both by $r$. The reduced resolvent is

\[
R_n=(1-P_n)(2n-D_0)^{-1}(1-P_n).
\]

The second-order projected fermion contribution is

\[
\begin{aligned}
P_n(aV_F)R_n(aV_F)P_n
&=\frac{a^2}{2}\sum_{r=1}^K\frac1r
P_n\bigl(K_r^+K_r^--K_r^-K_r^+\bigr)P_n\\
&=\frac{a^2}{2}\sum_{r=1}^K\frac1r
P_n(N_{r,F,L}+N_{r,F,R}-8)P_n.
\end{aligned}
\tag{8}
\]

The intermediate raised and lowered levels have denominators $-2r$ and $+2r$, respectively. Terms with different $r$ cannot return to the same level. Cross terms between different species at the same $r$ cancel in the commutator because their even pair operators commute. This is the explicit signed cancellation that leaves the simple number operator.

The plane-wave NSNS metric starts at order $\mu^2$. Its bosonic worldsheet mass term contributes

\[
P_n a^2V_BP_n
=\frac{a^2}{2}\sum_{r=1}^K\frac1r
P_n(N_{r,B,L}+N_{r,B,R}+8)P_n.
\tag{9}
\]

Adding (8) and (9) cancels the constants $-8$ and $+8$ separately for every mode. The completed coefficient is

\[
D_{n,(2)}=\frac{a^2}{2}S_1.
\tag{10}
\]

For $K\geq n$, the remaining occupation sum is already independent of the cutoff. Multiplying by $2/\alpha'$ gives (5). The quadratic coefficient is therefore finite on the entire level even though the separately unrenormalized fermion and boson terms have logarithmic vacuum sums.

The fermion zero-mode operator acts within every $P_n$ and commutes with the nonzero modes. It contributes at first order, as in [the constant-flux bound](constant-flux-level-bound.md), but produces no additional reduced-resolvent term in (8).

There is a direct string-field-theory comparison. [Cho–Collier–Yin, equations (2.30)–(2.35)](https://arxiv.org/html/1811.00032#S2.SS3.SSS2) combines the RR fluctuation mixing, NSNS background correction, and quartic bracket using reduced propagators and a modified amplitude with on-shell channels subtracted. For their maximally spinning state, [equations (3.18)–(3.20)](https://arxiv.org/html/1811.00032#S3.SS2) give the intrinsic correction $2n\alpha'\mu^2 k_-^2$, separate from the center-of-mass potential. Its oscillator occupations all have mode one, so this is precisely the saturating case of (1). Their residual constant $-8\alpha'\log r+8\alpha'\lambda'$ is removed by a change of the $x^-$ coordinate; the calculation does not assert $\lambda'=\log r$. This coordinate convention should not be confused with the explicit boson/fermion vacuum cancellation in (8)–(10).

## Absolute resolvent obstruction

Replacing $R_n$ by $|R_n|$ changes the commutator in (8) to an anticommutator:

\[
P_n(aV_F)|R_n|(aV_F)P_n
=\frac{a^2}{2}\sum_{r=1}^K\frac1r
P_n\bigl(K_r^+K_r^-+K_r^-K_r^+\bigr)P_n.
\tag{11}
\]

For every $r>n$, both fermion chiral sectors at that mode are empty on the entire level. Then $K_r^-P_n=0$ and $P_nK_r^-K_r^+P_n=8P_n$. Consequently

\[
P_n(aV_F)|R_n|(aV_F)P_n
\geq4a^2\sum_{r=n+1}^K\frac1r\,P_n.
\tag{12}
\]

Its norm diverges as $4a^2\log K$. The signed fermion expression has the opposite divergent vacuum term, which (9) cancels. There is no cutoff-independent absolute bound of this form before completing the NSNS/RR combination.

This example matters for extending the flux argument: a bound on the first-order within-level compression does not bound the off-level vertex, and replacing the reduced resolvent by its absolute value discards a necessary ultraviolet cancellation.

## Exact remainder and occupancy bound

For real $a$ and $r>0$,

\[
0\leq\frac{a^2}{2r}-\bigl(\sqrt{r^2+a^2}-r\bigr)
=\frac{a^4}{2r(r+\sqrt{r^2+a^2})^2}
\leq\frac{a^4}{8r^3}.
\tag{13}
\]

Thus the completed oscillator correction is positive and lies below its quadratic approximation. Since the gain per unit level is largest at mode one, its norm is exactly

\[
\boxed{
\left\|M^2_{\rm osc}(a)-M^2_{\rm osc}(0)\right\|
=\frac{4n}{\alpha'}\bigl(\sqrt{1+a^2}-1\bigr).}
\tag{14}
\]

The quadratic remainder has the sharp norm

\[
\boxed{
\left\|M^2_{\rm osc}(a)-M^2_{\rm osc}(0)-\delta M^2_{n,(2)}\right\|
=\frac{4n}{\alpha'}\left(1+\frac{a^2}{2}-\sqrt{1+a^2}\right)
\leq\frac{n a^4}{2\alpha'}.}
\tag{15}
\]

At the flat rest value this becomes

\[
\|\text{remainder}\|\leq2\alpha'n^3\mu^4,
\qquad
\frac{\|\text{remainder}\|}{\|\delta M^2_{n,(2)}\|}
\leq\frac12\alpha'n\mu^2.
\tag{16}
\]

Hence the quadratic oscillator approximation is uniform over any level range with $\alpha'n\mu^2\to0$. With $\mu=O(L^{-1})$, this is the natural range $n\ll L^2/\alpha'=\sqrt\lambda$. Equations (14) and (15) themselves hold for all real $a$, with no small-parameter restriction.

This relative control is weaker than an $O(1)$ bound on the induced dimension correction. Put $\Lambda=L/\sqrt{\alpha'}$ and $\mu=c/L$ with fixed $c$. Then the largest quadratic mass correction obeys

\[
\frac{\|\delta M^2_{n,(2)}\|}{m_n^2}
=\frac{c^2n}{\Lambda^2},
\qquad
\frac{L}{2m_n}\|\delta M^2_{n,(2)}\|
=\frac{c^2n^{3/2}}{\Lambda}.
\tag{16a}
\]

The second expression is the corresponding linearized massive-particle dimension scale. It can grow with level even in the relative short-string regime $n\ll\Lambda^2$. An absolute bounded correction on this benchmark requires the smaller range $n=O(\Lambda^{2/3})$.

For complex $a$, the analytic occupation-space operator has its nearest branch points at $a=\pm i$. On $|a|<1$, the convergent square-root series and (6) give the useful norm bound

\[
\|\text{remainder}\|
\leq\frac{n|a|^4}{2\alpha'(1-|a|^2)}.
\tag{17}
\]

This is a complex-parameter bound for the exact null-flux oscillator operator, not a bound for a thermal continuation.

## Scope of the bound

The bosonic center-of-mass term remains

\[
H_{{\rm CM},B}=\frac{p_{0,I}^2+(\alpha'p^+\mu)^2x_{0,I}^2/(\alpha')^2}{2p^+}
=\frac{p_{0,I}^2}{2p^+}+\frac{p^+\mu^2x_{0,I}^2}{2}
\]

in physical spacetime coordinates. It is unbounded at every fixed internal level. Its discrete oscillator energies, including the $4|\mu|$ ground-state contribution, cannot be included in an analytic fixed-free-momentum perturbation by taking a derivative of that spectrum at zero. The note bounds internal oscillator corrections after this center-of-mass operator is separated.

Equations (1), (2), and (15) use fixed $p^+$. The phrase “flat rest value” means evaluating that operator at $p^+=m_n/\sqrt2$, not solving a finite-flux rest-energy condition self-consistently. Holding spatial momentum instead can introduce additional kinematic quadratic terms from the linear zero-mode energy, and requires a specified center-of-mass state.

Finally, the Freund–Rubin field is a sum of two null five-forms, but its second-order response contains their mixed terms. In particular, the norm (2) for each null completion does not bound those mixed reduced-resolvent or metric contributions by polarization alone. The absolute-resolvent divergence (12) also blocks the simplest Cauchy–Schwarz attempt to do so. A complete non-null background calculation is still needed. The present result supplies an exact all-level quadratic benchmark, a sharp $n^2$ norm, and its controlled remainder.
