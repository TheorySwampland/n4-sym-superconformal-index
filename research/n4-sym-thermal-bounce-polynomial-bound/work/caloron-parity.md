# Caloron parity on the continued branch

For the Hermitian cubic probe at zero theta angle, a caloron and its parity-related anti-caloron give equal holomorphic germs. Continuing both along the same path preserves that equality. Their pair therefore adds; it is not obtained by taking twice the real part of a single continued contribution. This removes one possible cancellation within the semiclassical calculation, while leaving the full sector sum and its remainder uncontrolled.

## Symmetry and probe

Four-dimensional parity in N=4 SYM must include an internal reflection. [Gomis, arXiv:2507.12467v2, Section 2.2, equations (2.40)–(2.44)](https://arxiv.org/html/2507.12467v2#S2.SS2) gives a linear parity operation reflecting one spatial coordinate and three of the six real scalars. It preserves the ordinary action and reverses the topological charge; at theta zero it is a symmetry. Its internal reflection can be rotated by the R symmetry. These are the source inputs used below.

Choose that internal reflection so that both $X^1$ and $X^2$ lie in its three-dimensional even subspace. Then

\[
\mathsf P Z(\tau,\mathbf x)\mathsf P^{-1}
=Z(\tau,P\mathbf x),\qquad
\mathsf P O_N(\tau,\mathbf x)\mathsf P^{-1}
=O_N(\tau,P\mathbf x).
\tag{1}
\]

The complex coefficient $i$ in $Z$ is unchanged because parity is linear. One could instead choose a reflection sending $Z$ to $Z^\dagger$; the same Hermitian probe would remain invariant. Equation (1) is a choice of symmetry of the fixed theory, not a change of probe or a symmetry-breaking source.

The temporal antiperiodic fermion condition is preserved: the transformation acts at the same Euclidean time and multiplies the fermion by a constant spin matrix. On the round spatial sphere choose a reflection fixing the insertion point. Its conformal curvature coupling is invariant. Thus the finite-sphere canonical prescription respects this symmetry before the prescribed local flat limit. This argument does not require thermal supersymmetry or a supersymmetric partition function.

## Sector identity

At a parity-preserving finite regulator, denote the unnormalized sector partition integral and two-point numerator by

\[
Z_k=\int_{Q=k}\mathcal D\Phi\,e^{-S_0[\Phi]},\qquad
C_k(\tau)=\int_{Q=k}\mathcal D\Phi\,e^{-S_0[\Phi]}
O_N(\tau,\mathbf0)O_N(0,\mathbf0).
\tag{2}
\]

Here $S_0$ means the action with theta zero, not the single-instanton action used in other notes. Parity is a change of integration variables, with its fermionic Jacobian included in the symmetry. Since $Q\mapsto-Q$, (1) gives

\[
\boxed{Z_{-k}=Z_k,\qquad C_{-k}(\tau)=C_k(\tau).}
\tag{3}
\]

The conclusion also applies term by term to a semiclassical expansion when its saddle, zero-mode conventions, regulator, and subtraction prescription are mapped together. A partial collection of terms or an independently chosen Berezin orientation is not sufficient to enforce it.

Equation (3) initially holds at noncoincident real Euclidean times. Whenever the corresponding sector expressions define holomorphic germs, the identity theorem gives equality of those germs. Uniqueness of continuation along the specified upper arc then yields

\[
\boxed{C_{-k}^{\gamma}(z_b)=C_k^{\gamma}(z_b).}
\tag{4}
\]

No conjugation of $z_b$ or reversal of $\gamma$ occurs. Complex conjugation is a different operation: a Schwarz-reflection statement, when available, compares the conjugate path and conjugate endpoint. It does not replace (4) by $C_{-k}^{\gamma}(z_b)=\overline{C_k^{\gamma}(z_b)}$.

With the conventional theta factor $e^{ik\theta}$, a paired numerator is consequently $2\cos(k\theta)C_k^\gamma(z_b)$. At the specified $\theta=0$ it is exactly $2C_k^\gamma(z_b)$, including its complex phase. No oscillatory factor depending on the imaginary part of a saddle action is introduced by pairing these two topological signs.

## Gibbs normalization

The disconnected partition contribution must still be removed. To make the point without assuming convergence of an instanton expansion, introduce a formal counting parameter $q$ for the first paired contribution:

\[
Z(q,\theta)=Z_0+2q\cos\theta\,Z_1+O(q^2),\qquad
C(q,\theta;z)=C_0(z)+2q\cos\theta\,C_1(z)+O(q^2).
\]

The normalized coefficient is

\[
\frac{C(q,\theta;z)}{Z(q,\theta)}
=G_0(z)+2q\cos\theta\,
\frac{C_1(z)-G_0(z)Z_1}{Z_0}+O(q^2),
\qquad G_0=\frac{C_0}{Z_0}.
\tag{5}
\]

The subtraction in (5) has the same parity factor. Thus anti-caloron pairing does not cancel a nonzero connected one-caloron coefficient. Determining that connected coefficient requires its center integral, infrared completion, and thermal normalization; the fixed-moduli fermion normalization in [caloron-wick-pole.md](caloron-wick-pole.md) is not $Z_0$.

The finite-volume identity is safe before the flat limit. Interchanging a topological-sector expansion with that limit would be an additional step. In an infinite-volume gas, disconnected instantons can exponentiate and the connected local coefficient should be defined by the appropriate normalized or linked expansion. Equation (5) identifies the first cancellation required by normalization; it does not establish a dilute-gas approximation on the continued branch.

## What a growing residue would imply

Suppose the completed connected one-caloron calculation at the desired coupling eventually gave

\[
A_N=N^b e^{Nh_0-8\pi^2\sqrt N}(a+o(1)),
\qquad a\ne0,\quad \operatorname{Re}h_0>0.
\tag{6}
\]

Parity would give the paired contribution $2A_N$ and hence its exponential rate $\operatorname{Re}h_0$. To conclude the negation of the original proposition one would still need, for example,

\[
H_N^\gamma(z_b)=2A_N+R_N,\qquad
|R_N|\leq(2-\delta)|A_N|
\tag{7}
\]

for some fixed $\delta>0$ along an unbounded sequence. This condition gives $|H_N^\gamma(z_b)|\geq\delta|A_N|$ by the triangle inequality. It is a sufficient remainder criterion, not a property derived here.

The present weak-coupling contour and insertion results do not supply (6) for $\lambda_N=\sqrt N$ or (7). Higher topological sectors, corrections within one sector, and the sector with zero net topological charge remain possible sources of cancellation or resummation. In particular, when a continued one-instanton term becomes large, small real-axis fugacity alone does not bound the next terms. The known strong-coupling action also changes the rank scale of the thermal size potential, as recorded in [dinstanton-domain.md](dinstanton-domain.md).

The exact symmetry removes the parity partner as an independent destructive contribution. It leaves the other dynamical requirements intact and does not decide problem 117.
