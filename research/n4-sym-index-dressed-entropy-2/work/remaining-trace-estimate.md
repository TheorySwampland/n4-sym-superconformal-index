# The remaining trace estimate

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. **The required estimate for the whole remaining signed nonstandard trace was not obtained.** A new positive-mass approach was tested quantitatively and fails to have a strict gap below the basic pressure, even after a proved ordinary zero-center projection. No improved full supporting-index ceiling or evaluated leading signed cancellation is claimed. New derivations await independent review.

The exact original proper trace, completed standard sum, and complete three-coset packet theorem are closed inputs. The exploration entry, sixteenth coordination, and main completion requirement were read in full. This batch did not rederive those inputs, perform a parameter scan, change the report, or perform a git operation.

## Required whole-current bound

Keep the actual all-rank selected physical family and define
\[
R_N^{\rm rem}
=I_N-S_N-\sum_H\mathfrak P_{H,N}^{(3)}.
\tag{1}
\]
Every other ordinary, continuous, and excess proper-fiber component is present in (1). The assigned endpoint was a bound
\[
\limsup_NN^{-2}\log|R_N^{\rm rem}|
\le P_0-\varepsilon
\quad(\varepsilon>0),
\]
an evaluated leading cancellation at rate $P_0$, or a rigorously sharper complete supporting-index estimate. The weaker ceiling $\limsup N^{-2}\log|I_N|\le P_0$ was retained as a useful possible milestone. None of these was proved.

The new input that motivated the attempt was the [complete proper trace](coherent-bethe-complement.md): its canonical pushforward norm has no inverse Jacobian after change of variables, and all physical/contact ends are included on the proper resolution. This gives a different comparison from the already obstructed original-gauge total variation. Its complete mass, rather than a root count or a new geometric representative, was the quantity tested.

## The admitted positive comparison

Let $f:Y_N\to(\mathbb P^1)^{N-1}$ be the proper Bethe-graph map and
\[
\omega_N=c_NG_N\,d\mu,
\qquad c_N=\frac{\mathcal I_1^{N-1}}{N!},
\]
with the full dynamically periodic gamma source and the original $SU(N)$ subtraction. Fix one common target polydisk
\[
\boxed{
K_N=\{\mathbf a:\ |\log a_i|<r_N\ \forall i<N\},
\qquad r_N=cN^{-b},}
\tag{2}
\]
where $b>1$ is a sufficiently large fixed exponent. These are the independent $a_i=A_i$ coordinates; the omitted row is determined by $\prod_{i=1}^N A_i=1$.

The established basic eigenvalue and derivative bounds isolate every ordered basic branch on such a common polynomial disk. Let $\mathcal B_N$ be their whole inverse-image branch family. This uses the well-conditioned basic packet only; no target disk limited by the worst nonbasic standard eigenvalue is introduced. Its actual residue normalization is the one already in the original trace.

For any further complete holomorphic branch family $\mathcal Q_N$ whose trace has zero center value, set
\[
\mathcal M_N^{\mathcal Q}
=\int_{f^{-1}(K_N)\setminus(\mathcal B_N\cup\mathcal Q_N)}
|\omega_N|^2_{\rm can}.
\tag{3}
\]
The whole-fiber Cauchy–Schwarz and mean-value inequality gives
\[
|I_N-\mathcal B_{{\rm basic},N}|^2
\le\frac{D_N^{\rm map}}{\operatorname{Vol}(K_N)}
\mathcal M_N^{\mathcal Q},
\tag{4}
\]
where $D_N^{\rm map}$ is the ordinary generic degree. Its logarithm and the inverse target-volume logarithm are $O(N\log N)$. The complete nonbasic standard sum and the completed three-coset sum have zero upper quadratic pressure, so a useful upper bound in (4) would transfer to (1). This was an admitted route to an estimate, not an estimate obtained by the reformulation itself.

The first attempted endpoint was
\[
\log\mathcal M_N^{\mathcal Q}
\le2(P_0-\varepsilon)N^2+o(N^2).
\tag{5}
\]
The actual lower bounds below disprove (5) for the tested domains and the proved projector. A ceiling equal to $2P_0$ remains logically possible, but has not been proved.

## A removable ordinary branch family

The [replica calculation](../tmp/trace-limiting-action.md) fixes an odd integer $k\ge3$, takes $N=km$, and places $k$ labeled particles at every point of the rank-$m$ basic grid. These are actual physical-target Bethe points: $R(0)=-1$ and odd replication give every multiplier exactly one.

Their full normal map is nonsingular. Its cluster-constant modes are $k$ times the basic modes; every internal cluster mode is $k\sum_{h\in H_m}K(h)$. The complete Fourier mean and alias estimate give all nontranslation eigenvalues of order $N$, including every internal mode. Consequently each distinct ordered replica center has one complete analytic branch on a common disk of radius $c/N$, and (2) may be chosen inside all those domains.

Its local proper trace germ $r_\sigma$ obeys
\[
\boxed{
r_\sigma(\mathbf1)=0,
\qquad
\operatorname{ord}_{\boldsymbol\kappa=\mathbf1}r_\sigma
=(k-1)N.}
\tag{6}
\]
The full vector source, dynamic anchor theta factors, nonzero normal determinant, and original prefactor are included. These germs are generally nonzero away from the center. Their whole ordered sum can nevertheless be subtracted exactly:
\[
\left[\mathcal T_N-\sum_\sigma r_\sigma\right](\mathbf1)=I_N,
\qquad
\left\langle\sum_\sigma r_\sigma\right\rangle=0
\tag{7}
\]
on a centered polydisk contained in their common analytic domain.

This is the precise projector used below. It covers the proved nonsingular odd-replica branches for fixed replication factors, with the family empty at ranks where that factor does not divide $N$. It is not a projector for every Weyl-fixed, singular, rank-drop, or zero-source component.

Before (7), the [constrained-volume witness](../tmp/trace-constrained-volume.md) gives explicit polynomial split boxes at $N=3m$ with
\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\int_{B_{3m}}|\omega_{3m}|^2_{\rm can}=2P_0.}
\tag{8}
\]
They lie inside $f^{-1}(K_N)$ outside the rank-$N$ basic packet. The complete vector zero costs only $O(N\log N)$ in their source logarithm, as does their volume. Removing their entire ordinary branches through (7) removes this particular witness. Thus (8) by itself gives no obstruction for the projected mass (3).

## A surviving transverse input tube

The [electric-defect construction](../tmp/trace-contact-action.md) supplies a stronger test through every sufficiently large integer rank. Put $M=N-3$. Start with a basic $M$-particle block and add three particles at the electric wheel
\[
C=b-\eta,\qquad B=b,\qquad A=b+\eta,
\qquad b=\pi i,\quad \eta=\log a,
\tag{9}
\]
in unscaled logarithmic gauge coordinates. The original nome period is $\Omega=\log p$.

A single half-period probe would have forcing winding $-2$ and would not admit the required periodic analytic logarithm. The three actual wheel forces have windings $1,-2,1$, sum to zero, and have odd product under inversion. Using the inherited basic Fourier inverse in a fixed analytic Wiener norm gives an exact large-block contraction
\[
u_j=j\Omega/M+v_j/M,
\qquad \|v\|_\rho\le C,
\qquad v_{-j}=-v_j.
\tag{10}
\]
Every bulk equation and every physical mode is retained. The neighboring grid spacings change only by relative $1+O(M^{-1})$.

Use the full electric chart
\[
C=q,\qquad B=q+\eta+w,\qquad
A=q+2\eta+\sigma w^2.
\tag{11}
\]
At $q_0=b-\eta,w=0$, the exact resolved row equations are satisfied by
\[
\sigma_* =c_{\rm int}\prod_{j=0}^{M-1}R(b+\eta-u_j),
\qquad e^{-CM}\le|\sigma_*|\le e^{CM}.
\tag{12}
\]
The middle row is one by inversion, and the two endpoint rows follow from (12) and the complete product identity. This is an actual point of the resolved physical target, not an approximate real-force configuration.

The scalar pole and the wheel-coordinate Jacobian cancel. Rescaling $\sigma=\Sigma\rho$ also cancels the potentially exponential $1/\sigma$ coefficient against $d\sigma$. The full hard block has inverse scale $O(M^{-1})$ and determinant logarithm $O(M\log M)$. The hard-reduced two-form retains the exact original gauge/row factor $M$, raw-to-log unit, Cartan factor, Weyl normalization, and dynamic source. Its density obeys
\[
\boxed{
\mathcal D_N(q_0,0)\ne0,
\qquad
\log|\mathcal D_N(q_0,0)|=P_0N^2+o(N^2).}
\tag{13}
\]

For the same target domain (2), take an input tube $U_N$ in the resolved coordinates. All its non-opening radii are $N^{-B}$ and its single opening radius is $e^{-CN}N^{-B}$, with fixed $B,C$ chosen large enough. Actual multiplier derivative bounds prove
\[
U_N\subset f^{-1}(K_N).
\]
Its coordinate-volume logarithm is $-O(N\log N)$, and the source is bounded below there by its nonzero central action up to $o(N^2)$. Hence
\[
\boxed{
\liminf_{N\to\infty}N^{-2}
\log\int_{U_N}|\omega_N|^2_{\rm can}\ge2P_0.}
\tag{14}
\]

The unique particle in the transverse half-period band separates this tube from every rank-$N$ basic labeling and from the polynomially small ordinary replica branches in (7), whose particles remain near the basic vertical cycle. Therefore
\[
\boxed{
\liminf_{N\to\infty}N^{-2}\log\mathcal M_N^{\mathcal Q}
\ge2P_0}
\tag{15}
\]
for that proved replica projector on its common domain. The strict positive-mass strategy (5) is consequently closed for this round, including after the specified zero-center removal.

Equation (14) is an actual lower bound on an input subset of the complete positive mass. It does not prove a nonzero physical-center packet, a signed trace lower bound, or the absence of another exact zero-current cancellation. No universal zero-sector projector is being excluded by this witness.

## The unevaluated signed wheel packet

The remaining soft equations cannot be replaced by their source action. After the actual hard elimination, their exact Jacobian is
\[
\boxed{\Delta_{{\rm soft},N}=\mathsf A^2-\mathsf B\mathsf C,}
\tag{16}
\]
where, with all vectors evaluated on the nonlinear bulk solution,
\[
\begin{aligned}
\mathsf A&=\mathbf1^{\mathsf T}k_B-k_B^{\mathsf T}\mathsf R_hk_E,\\
\mathsf B&=2\sigma_*+2a_1+
\mathbf1^{\mathsf T}k_B-k_B^{\mathsf T}\mathsf R_hk_B,\\
\mathsf C&=\mathbf1^{\mathsf T}k_E-k_E^{\mathsf T}\mathsf R_hk_E.
\end{aligned}
\]
Here $k_E=k_A+k_B+k_C$, and $\mathsf R_h$ is the full inverse hard response in the original bulk coordinates. In particular the exponentially large factor $\sigma_*$ and the possibly exponentially small response $\mathsf C$ remain multiplied in (16).

The [complete-packet attempt](../tmp/trace-wheel-packet.md) obtained neither a controlled nonzero lower bound for (16) nor an all-rank elliptic identity making it zero. If it vanishes structurally, the actual continuous component, its first normal jet, and every attached end must replace the isolated residue. Those data were not constructed. An inverse-free proper-trace inequality alone does not supply that complete soft domain or its target-radius gap.

Accordingly, no rate-$P_0$ signed wheel contribution or $e^{-cN}$ relative suppression is claimed. The source/hard action (13) is not promoted to a current value. The task stopped at this precise missing soft estimate rather than continuing an unestimated family classification.

## Other estimate attempts stopped

The [force-calibration attempt](../tmp/trace-force-calibration.md) kept the exact necessary real row constraint. For a bounded test $\varphi$,
\[
\sum_{i<j}[\varphi(z_i)-\varphi(z_j)]k_N(z_i-z_j)
=\sum_i\varphi(z_i)\log|A_i|.
\tag{17}
\]
On (2), the independent rows have errors $O(r_N)$ and the omitted anchor has error $O(Nr_N)$. The right side is bounded by $2Nr_N\|\varphi\|_\infty$, up to an absolute fixed constant. This statement holds for actual complex targets. Replacing it by a limiting equation still requires control of every logarithmic concentration defect; the full complex phase and winding equations have not been replaced by a real-force surrogate.

The ungrouped pointwise calibration cannot bound the electric singularity. The proposed integrated full-orbit estimate retained its contact balance and wrap edges, but left an unbounded conserved flux. No quantitative debit of all positive source modes, no whole finite-$N$ contact transfer, and no bound at $P_0$ was obtained. Noncompetitive unconstrained Fourier and moment envelopes were stopped rather than counted as new original estimates.

The [diagonal-target attempt](../tmp/trace-signed-residue-estimate.md) found an exact auxiliary cancellation that removes a universal target factor; its remaining quotient still evaluates to $I_N$ at the physical center. It supplies no leading cancellation of the physical basic term. The [complete-saddle attempt](../tmp/trace-complete-saddle.md) likewise left the same full macroscopic source/current after modular transport or Gaussian localization. Neither was extended into another formal representation.

## Outcome for the original problem

This batch gives the actual positive-mass estimates (8) and (14), the exact ordinary projector (7), and a precise failure of the newly admitted strict-mass comparison. The stronger transverse witness remains after that projector. These are tests of the proposed proof mechanism, not a bound or asymptotic for the whole signed remainder (1).

The required whole-trace endpoint remains unmet. The equal-nome supporting pressure, the independent fourth-charge extraction, and the prescribed original coefficient-window comparison remain unresolved. A further trace continuation would need a genuinely signed full-current estimate or a complete quantitative soft-packet construction that feeds one; the stopped norm and calibration attempts are not automatically restarted.
