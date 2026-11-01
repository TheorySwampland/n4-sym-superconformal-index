# Composite supersymmetry and zero momentum transfer

Treating the whole charge-three half-BPS multiplet does not turn the kinematical supersymmetry denominator into a positive total momentum. The exact Ward identity contains the difference of outgoing and incoming longitudinal momenta. There are nonzero, gauge-invariant SYM matrix elements at zero transfer, already in a block whose three-point data are protected at every coupling and finite rank.

Two explicit constructions below establish this. On the unit cylinder, the charged cubic connects two normalized states of energy $3$ whose R charges differ by $3$. In Minkowski momentum space, their protected three-point function has a nonzero channel at $k^+=0$ with every internal momentum hard. These facts obstruct inversion of the kinematical Ward identity by a cylinder-gap or R-charge argument. They do not contradict a polynomial bound on the cubic; the displayed protected block already satisfies one.

## The composite Ward identity uses a difference

Choose an $\mathcal N=1$ chiral polarization of the charged cubic $\mathcal C_3$ and a kinematical pair normalized by

\[
\{Q_+,\overline Q_+\}=2P^+,
\qquad [\overline Q_+,\mathcal C_3]=0,
\qquad \Xi=[Q_+,\mathcal C_3].
\tag{1}
\]

The graded Jacobi identity gives the exact composite relation

\[
\boxed{\{\overline Q_+,\Xi\}=2[P^+,\mathcal C_3].}
\tag{2}
\]

This is a relation for the gauge-invariant local composite itself. It does not reconstruct an elementary scalar through a gauge-fixed field. The kinematical algebra is given, with a different normalization, in [Ananth, Brink, Kim and Ramond, section 3.1, Eqs. (3.12)–(3.14)](https://arxiv.org/html/hep-th/0505234#S3.SS1).

Let $a,b\geq0$ be outgoing and incoming spectral values of $P^+$. Since the supercharges commute with translations, (2) reads

\[
2(a-b)(\mathcal C_3)_{ab}
=\overline Q_{+,a}\Xi_{ab}+\Xi_{ab}\overline Q_{+,b}.
\tag{3}
\]

Positivity of (1) bounds the charge norms by $\sqrt{2a}$ and $\sqrt{2b}$. Hence, away from zero transfer,

\[
\|(\mathcal C_3)_{ab}\|
\leq\frac{\sqrt{2a}+\sqrt{2b}}{2|a-b|}\,\|\Xi_{ab}\|.
\tag{4}
\]

The energy cutoffs bound $a$ and $b$ above, but not their difference below. At $a=b$, equation (3) constrains the descendant combination and leaves the bottom-component block undetermined. Repeating kinematical variations on the complete short superfield produces powers of the adjoint translation action, hence powers of momentum transfer, rather than $P^+_{\rm left}+P^+_{\rm right}$.

A positive-sum identity can be written, but it changes the operator being estimated. Define the ordinary sum

\[
\mathcal B=Q_+\mathcal C_3+\mathcal C_3Q_+
=\Xi+2\mathcal C_3Q_+.
\]

Then

\[
\{\overline Q_+,\mathcal B\}
=2(P^+\mathcal C_3+\mathcal C_3P^+).
\tag{5}
\]

The denominator would now be $a+b$, but $\mathcal B$ contains the unknown cubic multiplied by a global charge. This is not a descendant-only estimate. In the zero-transfer block, that extra term carries precisely the matrix element that (2) does not determine.

## An exact cylinder matrix element at zero energy transfer

Let $Z$ be the complex scalar used in problem 117, and choose another complex scalar $Y$ orthogonal to $Z$ and neutral under its $U(1)$ charge. Consider the scalar primary components

\[
\mathcal C_3\propto\operatorname{Tr}Z^3,
\qquad B_2\propto\operatorname{Tr}(ZY),
\qquad B_3\propto\operatorname{Tr}(\overline Z^{,2}Y),
\tag{6}
\]

each normalized to have unit two-point coefficient. Their dimensions are $3,2,3$ and their $Z$ charges are $3,1,-2$, respectively. The last operator is a half-BPS polarization component: it is the coefficient of $a^2b$ in $\operatorname{Tr}(a\overline Z+bY)^3$, whose polarization vector remains null for every $a,b$. The analogous statement holds for $B_2$.

The normalized protected coefficient is

\[
\boxed{C_{B_2^\dagger\mathcal C_3B_3}
=\sqrt{\frac{3}{N^2-1}}=:C_N,\qquad N\geq3.}
\tag{7}
\]

Here is a direct finite-rank calculation. Rescale elementary propagators to unit coefficient and use $\operatorname{Tr}(T^aT^b)=\delta^{ab}/2$. Write $d_A=N^2-1$ and $d^2=d_{abc}d_{abc}=(N^2-4)(N^2-1)/N$. The raw two-point norms of the three traces in (6) are

\[
\frac{3d^2}{8},\qquad\frac{d_A}{4},\qquad\frac{d^2}{8}.
\]

The three-point contraction has two $Z$ lines from the cubic to $B_3$, one to $B_2^\dagger$, and one spectator $Y$ line. Its raw color coefficient is $3d^2/16$. Dividing by the three norm factors gives (7). Half-BPS three-point nonrenormalization transports this result to all couplings; see [Baggio, de Boer and Papadodimas, section 5](https://arxiv.org/html/1203.1036#S5).

On the unit cylinder, define

\[
|\mathrm{in}\rangle=|B_3\rangle,
\qquad
|\mathrm{out},\mu\rangle=\frac12P_\mu|B_2\rangle.
\tag{8}
\]

The descendant is normalized because $\|P_\mu|B_2\rangle\|^2=2\Delta_{B_2}=4$, for each fixed $\mu$. Both states have cylinder energy $3$.

The primary matrix element at a flat-space point $x$ is $C_N|x|^{-4}$. Acting on it with the scalar-primary conformal commutator gives

\[
\left[2x_\mu(x\cdot\partial+3)-x^2\partial_\mu\right]
C_N|x|^{-4}
=2C_Nx_\mu|x|^{-4}.
\]

Using the normalized bra in (8) and mapping $x=\Omega$ to the unit cylinder therefore yields

\[
\boxed{
\langle\mathrm{out},\mu|\mathcal C_3(0,\Omega)|\mathrm{in}\rangle
=C_N\Omega_\mu\neq0
}
\tag{9}
\]

whenever $\Omega_\mu\neq0$. Its cylinder-time dependence is constant. Thus

\[
D_{\rm out}-D_{\rm in}=0,
\qquad J_{\rm out}-J_{\rm in}=3.
\tag{10}
\]

For the Hermitian operator of problem 117, only the charged term contributes to this matrix element, so (9) is divided by $\sqrt2$. This is an exact finite-$N$, all-coupling example in the conformal-origin Hilbert space. It shows why a positive cylinder level spacing and nonzero R charge do not imply a nonzero transfer gap for the full local cubic. Restricting to aligned highest-weight primary states would remove this channel, but is not the all-state problem.

## A hard Minkowski channel with zero longitudinal transfer

The same protected three-point function also gives actual longitudinal zero-transfer support. Its Wightman boundary value has the same contraction kernel as the free expression

\[
\langle B_2^\dagger(x)\mathcal C_3(0)B_3(y)\rangle
\propto D^+(x)D^+(-y)^2D^+(x-y),
\tag{11}
\]

with the time ordering understood through the Wightman prescription. This equality is used only for the protected three-point distribution, not as a free-particle representation of the full interacting theory.

Fourier transformation gives a convolution of four positive massless measures. Denote the two lines annihilated by the cubic by $p_1,p_2$, the line it creates by $k$, and the spectator by $s$. The external momenta are

\[
P_{\rm in}=p_1+p_2+s,
\qquad P_{\rm out}=k+s,
\qquad Q=P_{\rm out}-P_{\rm in}=k-p_1-p_2.
\tag{12}
\]

Use $p^\pm=(p^0\pm p^3)/\sqrt2$ and the massless relation $p^-=|p_\perp|^2/(2p^+)$. One explicit configuration is

| Line | $p^+$ | $p_\perp$ | $p^-$ |
|---|---:|---|---:|
| $p_1$ | 1 | $(1,0)$ | $1/2$ |
| $p_2$ | 1 | $(-1,0)$ | $1/2$ |
| $k$ | 2 | $(1,0)$ | $1/4$ |
| $s$ | 1 | $(0,1)$ | $1/2$ |

It gives

\[
P_{\rm in}^+=P_{\rm out}^+=3,
\qquad P_{\rm in}^2=8,
\qquad P_{\rm out}^2=\frac52,
\qquad Q^+=0,\quad Q^2=-1.
\tag{13}
\]

All constituents are hard, the two external momenta are strictly future timelike, and the remaining internal two-body invariant $(P_{\rm in}-s)^2=4$ is positive. Hence this configuration lies inside a nonzero positive phase-space convolution, rather than at a soft or threshold endpoint. The protected three-point spectral density is nonzero on a neighborhood within the $Q^+=0$ surface.

Physical normalizable states are obtained by smearing $B_2$ and $B_3$ with smooth momentum profiles in compact timelike neighborhoods of these external momenta. Their two-point norms are finite, their energies are bounded, and the protected three-point kernel remains nonzero for longitudinal transfers approaching zero. Thus (13) is not an appeal to unphysical colored asymptotic states. Its all-coupling validity follows from the protected Wightman three-point function.

## What the composite cancellation does

The Ward numerator in (3) vanishes linearly with $Q^+$ whenever the bottom matrix element is regular. Completing the superfield can therefore cancel a spurious pole in a particular computed matrix element. It does not make the nonzero bottom matrix element in (9) or (13) vanish. Estimating the quotient requires a bound on the first nonzero coefficient of the numerator near $Q^+=0$, which is precisely the additional matrix-element information not supplied by the kinematical algebra.

At an exactly zero-transfer spectral block, multiplying by $P^+_{\rm left}-P^+_{\rm right}$ loses that block altogether. Replacing the difference by a positive sum requires the circular operator in (5). Neither total positive $P^+$ nor R charge repairs this loss.

The displayed channels have controlled, rank-polynomial coefficients. They are not counterexamples to the desired all-state energy bound. Their role is to close one proposed shortcut: an estimate for the whole gauge-invariant short superfield cannot discard zero transfer or infer its norm from a positive longitudinal gap. A direct bound for the retained descendant spectral matrix, including its unprotected transitions, is still needed.
