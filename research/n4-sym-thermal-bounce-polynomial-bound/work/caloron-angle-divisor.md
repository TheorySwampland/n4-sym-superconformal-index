# Caloron center-angle divisor

## Result and scope

Fix $\rho>0$, $r>0$, zero external spatial separation, and a generic separated external time $\tau$. The completed result at the quota stop concerns the three-contraction channel, including its thermal partition subtraction. It is a rational function of

\[
w=e^{2\pi i a_0/\beta}.
\]

Its only possible finite nonzero center-angle poles are the two caloron profile divisors $P_x=0$ and $P_y=0$, each of order at most two in this channel. The bare image divisors $D_x=0,D_y=0$ cancel explicitly, and its subtracted center one-form is regular at $w=0$ and $w=\infty$.

The propagator cancellation is exhibited explicitly below. A proposed extension to the mean-field channels was drafted using a regular local ADHM frame, completed Hilbert sums, and convergence of the weighted chain sums, but the agent was interrupted at the quota stop before its final handoff. That extension is retained as a candidate argument, not counted as a completed classification of the zero-, one-, or two-contraction channels. No further calculation was run after the stop.

The completed result excludes an additional center-angle cycle in the contracted channel at fixed positive size and radius. The other three channels, the simultaneous small-size/far-center estimate, and the global size-integrated identity remain open. Coincident image roots at $r=0$ require the continuous axis formulas or a separate limiting argument.

## Divisor location

Set $t_x=\tau-a_0$, $t_y=-a_0$ and

\[
D_t=\cosh\frac{2\pi r}{\beta}-\cos\frac{2\pi t}{\beta},
\quad s_0=\frac{\pi}{\beta r}\sinh\frac{2\pi r}{\beta},
\quad P_t=D_t+\rho^2s_0,
\quad\Pi_t=\frac{P_t}{D_t}.
\tag{1}
\]

Writing

\[
b_* =\operatorname{arcosh}\left(
\cosh\frac{2\pi r}{\beta}
+\frac{\pi\rho^2}{\beta r}\sinh\frac{2\pi r}{\beta}
\right),
\]

the possible angle poles are precisely

\[
w=e^{\pm b_*},\qquad
w=e^{2\pi i\tau/\beta}e^{\pm b_*}.
\tag{2}
\]

These are possible poles: particular numerators can remove some of them. Coincidences between the two sets are the relevant collisions, not additional divisors.

## Explicit propagator cancellation

The exact kernels from [caloron-contracted.md](caloron-contracted.md) admit a regular-patch form. Put

\[
q_\pm(t)=\sin\frac{\pi(t\pm ir)}\beta,
\qquad D_t=2q_+(t)q_-(t),\qquad
Q_\pm=q_\pm(t_x)q_\mp(t_y),
\]

and $c_\pm=(\pi\rho^2/\beta)\sin[\pi(\tau\pm2ir)/\beta]$. The exact quaternion eigen-numerator in image $k$, with $\delta_k=\tau-k\beta$, factors as

\[
F_{k,\pm}=1+\frac{c_\pm}{Q_\pm(\delta_k\pm2ir)}.
\tag{3}
\]

This follows from the cotangent difference identity and
$p_t\mp irs_t=(\pi/\beta)\cot[\pi(t\pm ir)/\beta]$. Let $Q(t)=\operatorname{diag}(q_+(t),q_-(t))$ and use the complexified gauge transition $g(t)=\sqrt2Q(t)/\sqrt{D_t}$, which has determinant one. Define center-independent image sums

\[
\begin{aligned}
D_0&=\sum_k\delta_k^{-2},&
H_\pm&=\sum_k\frac1{\delta_k^2(\delta_k\pm2ir)},\\
J_\pm&=\sum_k\frac1{\delta_k^2(\delta_k\pm2ir)^2},&
U_0&=\sum_k\frac1{\delta_k^2(\delta_k^2+4r^2)}.
\end{aligned}
\]

With $P=P_xP_y$, the transformed fundamental and transverse triplet kernels are

\[
B_{{\rm reg},\pm}
=\frac{Q_\pm D_0+c_\pm H_\pm}{2\pi^2\sqrt P},
\tag{4}
\]

\[
A_{{\rm reg},\pm}
=\frac{Q_\pm^2D_0+2Q_\pm c_\pm H_\pm+c_\pm^2J_\pm}
{\pi^2P}.
\tag{5}
\]

The longitudinal kernel is

\[
w_{\rm triplet}
=\frac{Q_+Q_-D_0+Q_-c_+H_++Q_+c_-H_-
+c_+c_-U_0+T_r}{\pi^2P},
\tag{6}
\]

where $T_r=\rho^4s_0^2R_0(r)/4$ is angle independent and $R_0(r)$ is the bracket in equation (10) of the contracted-channel note. No bare $D$ denominator remains. The gauge-invariant cubic color contraction uses fundamental blocks quadratically, so its apparent square roots also cancel.

The apparent external loci $\tau=\mp2ir+n\beta$ in these intermediate image sums are removable after their displayed sine factors are included. In the exceptional image the zero of $c_\pm$ cancels the pole of $H_\pm$, its square cancels that of $J_\pm$, and $c_+c_-$ cancels the corresponding factor in $U_0$. The ordinary external coincidence set $\tau\in\beta\mathbb Z$ is excluded throughout.

## Candidate mean-field extension

The following draft was saved before interruption. Its use to classify all profile channels remains an explicit unfinished step.

Near a bare image divisor exactly one

\[
q_n=(t-n\beta)^2+r^2
\]

vanishes, because $r>0$. Let $S_{\rm rest}=\sum_{j\ne n}q_j^{-1}$. In the aligned ADHM inverse,

\[
f_{ij}=\frac{\delta_{ij}}{q_i}
-\frac{\rho^2}{\Pi q_iq_j},\qquad
\Pi=1+\rho^2\sum_iq_i^{-1},
\]

the putative pole cancels explicitly:

\[
\begin{aligned}
q_n\Pi&=\rho^2+q_n(1+\rho^2S_{\rm rest}),\\
f_{nn}&=\frac{1+\rho^2S_{\rm rest}}
{\rho^2+q_n(1+\rho^2S_{\rm rest})},\\
f_{nj}&=-\frac{\rho^2}
{\rho^2+q_n(1+\rho^2S_{\rm rest})}\frac1{q_j}\quad(j\ne n).
\end{aligned}
\tag{7}
\]

The remaining entries are equally regular. The denominator in (7) is nonzero at $q_n=0$ for positive $\rho$.

An explicit regular frame removes the apparent singular normalization of $U$. In the usual singular-gauge frame the lower row is proportional to
$\rho[(t-i\beta)\mathbf1+i\mathbf r\cdot\boldsymbol\sigma]/(q_i\sqrt\Pi)$. Multiply on the right by

\[
g_n(t)=\frac{(t-n\beta)\mathbf1-i\mathbf r\cdot\boldsymbol\sigma}{\sqrt{q_n}}.
\tag{8}
\]

The resulting upper row has denominator $\sqrt{q_n\Pi}$, which is analytic and nonzero locally. In lower row $i=n$ the quaternion product is $q_n\mathbf1$ and cancels the numerator's apparent $q_n^{-1}$; all other rows have $q_i\ne0$. The analytically reversed left frame is regular as well. Equivalently, the ADHM projector $1-\Delta f\bar\Delta$ is an analytic fixed-rank idempotent and admits a local holomorphic frame.

The fermionic matrices and the scalar inverse $\Omega$ are independent of insertion time. The scalar mean and the ADHM Green kernels are therefore holomorphic covariant sections in this frame. Their gauge-invariant Wick traces are holomorphic at the bare image divisor. This proves actual cancellation in all four channels rather than inferring it from real-spacetime smoothness. The argument applies separately at the two endpoints, including simultaneous bare image loci when the corresponding caloron divisors are absent.

For the infinite chain, the tail sums in (7) converge locally uniformly as $\sum n^{-2}$. The weighted fermion projections involve the bounded discrete Hilbert matrix and absolutely convergent scalar-inverse coefficients. The same local estimates used in [caloron-action-transfer.md](caloron-action-transfer.md) therefore preserve holomorphy of the completed ADHM sections. The proof is within that standard periodic ADHM construction and its normal-convergence domain.

## Rationality and endpoint behavior

There is no hidden essential angle dependence in the projected means. At a fixed spatial direction, decompose the quaternion rows using
$k_i^\pm=(t-i\beta\pm ir)^{-1}$. The off-axis version of the completed Hilbert identity is obtained by substituting $z=t\pm ir$ into

\[
\sum_{j\ne i}\frac{s_j-s_i}{(j-i)\beta}\frac1{z-j\beta}
=\left[\frac\pi\beta\csc\frac{\pi z}\beta
-s_i\frac\pi\beta\cot\frac{\pi z}\beta\right]
\frac1{z-i\beta}.
\tag{9}
\]

Thus each projected core row is a finite linear combination of $s_i$, $s_i k_i^\pm$, and $k_i^\pm$, with coefficients built from cotangents and cosecants. The coefficient of an unsigned $k_i^\pm$ contains an antiperiodic cosecant. The scalar contractions with the diagonal-plus-rank-one $f$ reduce by partial fractions to finitely many derivatives of those same cotangent/cosecant sums. The additional $\Omega$ terms already have closed expressions in [caloron-profile.md](caloron-profile.md). No logarithmic or nonrational angle function is introduced by these operations.

These expressions are rational in $\sqrt w$ before imposing periodicity and closing color indices. Scalar means contain two antiperiodic modes, so they are periodic in the center angle. At each cubic vertex, the number of mixed color blocks and fundamental propagator endpoints is even. The remaining square roots from ADHM frames cancel in each closed gauge-invariant Wick contraction. The result is rational in $w$, with integer caloron-divisor orders. Near a caloron divisor, the mean-field weights are $2,3/2,1$ and the propagator endpoint weights are $1,1/2,0$ for triplet, doublet, and commutant components. The actual cubic color tensors give the endpoint bounds $5,4,3,2$ recorded in [caloron-wick-pole.md](caloron-wick-pole.md).

At $w\to0$, the two cotangents at $t\pm ir$ approach the same finite constant; each cosecant is $O(w^{1/2})$. Completed periodic moments with at least two inverse factors are $O(w)$, while their antiperiodic analogues are $O(w^{1/2})$. Applying these facts to the row span above and to the diagonal-plus-rank-one inverse shows that every scalar mean is $O(w)$. For example, the diagonal contraction of two signed rows is a periodic moment of order at least two; a signed–unsigned cross term carries a cosecant times an antiperiodic moment; and the rank-one subtraction is a product of two $O(w^{1/2})$ sums. All are $O(w)$ or smaller. The mixed scalar and closed $\Omega$ terms obey the same bound. The argument at infinity gives $O(w^{-1})$.

In the original frame, $S_x,S_y\to0$, $p_x-p_y\to0$, and $\Pi_x,\Pi_y\to1$, so the exact propagators tend to their free values with errors $O(w)$ or $O(w^{-1})$. The profile-containing channels therefore vanish at these endpoints. The three-contraction channel tends to the free cubic value, which is removed by the thermal partition subtraction. In total,

\[
\mathcal I_{\rm sub}(w)=O(w)\quad(w\to0),\qquad
\mathcal I_{\rm sub}(w)=O(w^{-1})\quad(w\to\infty).
\tag{10}
\]

For the fully contracted channel, the explicit kernel formulas establish (10), so its center one-form is regular at both points and has no additional pole beyond (2). Applying the drafted mean-field and rationality arguments to the other three channels remains open at the quota stop. All of these statements are separate from the global size/radius integration and the strong-coupling continuation of the semiclassical approximation.
