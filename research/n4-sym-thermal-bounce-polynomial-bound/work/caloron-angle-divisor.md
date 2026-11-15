# Caloron center-angle divisor

## Result and scope

Fix $\rho>0$, $r>0$, zero external spatial separation, and a generic separated external time $\tau$. Every one of the four completed scalar-Gaussian Wick channels, after the finite-dimensional fermion saturation, is a rational function of

\[
w=e^{2\pi i a_0/\beta}.
\]

Its only possible finite nonzero center-angle poles are the two caloron profile divisors $P_x=0$ and $P_y=0$. At each endpoint their orders are at most $5-r_c$ in the channel with $r_c=0,1,2,3$ cross contractions. The bare image divisors $D_x=0,D_y=0$ cancel. After the free three-contraction term is subtracted, the center one-form is also regular at $w=0$ and $w=\infty$.

The earlier quota-stop note established the three-contraction statement and preserved a candidate mean-field argument. The continuation below completes that argument by giving the off-axis projected row explicitly, reducing every remaining chain contraction to a finite family of cotangent/cosecant divided differences, and proving the required local normal convergence and endpoint decay. It does not require expanding the complete Grassmann polynomial.

The result excludes an additional center-angle cycle in the full insertion at fixed positive size and radius. The simultaneous small-size/far-center estimate and the global size-integrated identity are separate passages. Coincident image roots at $r=0$ are treated by the continuous axis formulas; this note does not supply a uniform estimate as $r$ and $\rho$ approach zero. This is a theorem about the specified Gaussian coefficient, with no all-coupling or exact-SYM inference.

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

## Regular mean-field frame

The cancellation can be proved for the actual scalar ADHM formula before summing its Grassmann coefficients.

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

For the infinite chain, take a compact neighborhood of the root that contains no other $q_j=0$ and no actual $P_t=0$. The finitely many exceptional indices in (7) are analytic, and uniformly on that neighborhood $q_j^{-1}=O(j^{-2})$ for the tail. The transformed lower frame is an analytic $\ell^2$ vector, with tail $O(j^{-1})$. The lower fermion matrix is a bounded discrete-Hilbert commutator, while the scalar-inverse matrices have absolutely summable $j^{-2}$ or $j^{-3}$ off-diagonal coefficients, as established in [caloron-action-transfer.md](caloron-action-transfer.md) and [caloron-orientation.md](caloron-orientation.md). Products involving these bounded operators preserve analytic $\ell^2$ dependence.

The upper fermion row $s_j=(-1)^j$ is not in $\ell^2$, so it needs its own check. Every occurrence has an $f$ weight. The sums $s^Tfs$, $fs$, and their pairings with the lower-frame vectors are normally convergent: outside the finite exceptional block their diagonal weights are $O(j^{-2})$ and their rank-one weights are products of two such summable tails. This is also transparent in the finite moment reduction below. Thus no unweighted infinite fermion row is passed through a limit. The completed scalar sections are holomorphic in the displayed regular patch, proving the bare-divisor cancellation for all three mean-profile channels.

## Completed off-axis row

Let $\mathsf x=i\mathbf r\cdot\boldsymbol\sigma$ and let $E_\sigma$, $\sigma=\pm1$, be its constant eigenspace projectors, with $\mathsf x E_\sigma=\sigma irE_\sigma$. Define

\[
z_\sigma=t+\sigma ir,\qquad
k_i^\sigma=(z_\sigma-i\beta)^{-1},\qquad
p_\sigma=\frac\pi\beta\cot\frac{\pi z_\sigma}\beta,
\qquad
h_\sigma=\frac\pi\beta\csc\frac{\pi z_\sigma}\beta.
\tag{9}
\]

The analytically reversed lower ADHM row has the exact decomposition

\[
\frac{(t-i\beta)\mathbf1_2-\mathsf x}{q_i}
=\sum_\sigma E_\sigma k_i^\sigma.
\tag{10}
\]

The completed Hilbert identity is

\[
\sum_{j\ne i}\frac{s_j-s_i}{(j-i)\beta}\frac1{z-j\beta}
=\left[\frac\pi\beta\csc\frac{\pi z}\beta
-s_i\frac\pi\beta\cot\frac{\pi z}\beta\right]
\frac1{z-i\beta}.
\tag{11}
\]

Unlike the separate unweighted cotangent sum, the left side of (11) is absolutely convergent. Partial fractions and a symmetric cutoff prove the identity; it is the axis identity of [caloron-axis.md](caloron-axis.md) evaluated at $z_\sigma$.

With $R=\rho^2$, introduce the two sequences

\[
a_i^\sigma=s_i k_i^\sigma,\qquad
b_i^\sigma=s_i+Rp_\sigma s_i k_i^\sigma-Rh_\sigma k_i^\sigma.
\tag{12}
\]

Using the upper block $\mu_i=-4\rho s_i t^A$ and the lower fermion block in equation (7) of the axis note gives the actual projected row

\[
\boxed{
\ell_i^A=-\frac{4\rho}{\sqrt\Pi}
\sum_\sigma E_\sigma
\left(a_i^\sigma\xi^A+b_i^\sigma t^A\right).
}
\tag{13}
\]

Here $t^A$ is the superconformal Grassmann spinor; the unlabelled $t$ in (9) is insertion time. The right projected column has the reversed spatial quaternion and the fixed symplectic spinor contractions. In particular, its scalar sequences belong to exactly the same set $a^\pm,b^\pm$. This suffices to classify every scalar block and avoids imposing the axis-only spinor formula off axis.

For any two sequences from $\{s,a^+,a^-,b^+,b^-\}$, their $f$ contraction is exactly

\[
\mathcal B(u,v)=\sum_i\frac{u_iv_i}{q_i}
-\frac R\Pi
\left(\sum_i\frac{u_i}{q_i}\right)
\left(\sum_i\frac{v_i}{q_i}\right).
\tag{14}
\]

The core block is a finite linear combination of $\mathcal B(a^\sigma,a^{\sigma'}),\mathcal B(a^\sigma,b^{\sigma'}),\mathcal B(b^\sigma,b^{\sigma'})$ with its exterior $R/\Pi$ factor and fixed spinor matrices. The mixed block uses $\mathcal B(a^\sigma,s)$ and $\mathcal B(b^\sigma,s)$ with its exterior $\rho/\sqrt\Pi$ factor. The spectator block uses $\mathcal B(s,s)$. The two remaining $\Omega$ contributions are the closed expressions (6) and (7) of [caloron-profile.md](caloron-profile.md); they both have the angle factor $S/\Pi$.

Consequently no additional infinite sum is left to classify. All sums in (14) are finite linear combinations of

\[
\mathcal M_{\epsilon;m,n}(t)
=\sum_{i\in\mathbb Z}
\frac{s_i^\epsilon}{(t-i\beta+ir)^m(t-i\beta-ir)^n},
\qquad \epsilon\in\{0,1\},\quad m,n\geq0,\quad m+n\geq2.
\tag{15}
\]

Only $m+n\leq4$ is needed for the diagonal term, and $m+n\leq3$ for either rank-one factor. Each sum is absolutely and locally normally convergent away from the bare image roots. Partial fractions reduce (15) to finite divided differences and derivatives of $p_\pm$ for $\epsilon=0$ and $h_\pm$ for $\epsilon=1$. Repeated roots use derivatives. The denominators in the divided differences are powers of $2ir$, which are fixed and nonzero in the present theorem. This gives a finite algebraic reduction for all core and mixed coefficients, rather than assuming rationality from their real-spacetime behavior.

## Rationality and pole order

The completed chain sums are rational in $\sqrt w$. The remaining algebraic factors in the scalar and propagator blocks are powers of $\sqrt\Pi$. Scalar means contain two antiperiodic modes, so they are periodic in the center angle. At each cubic vertex, the number of mixed color blocks and fundamental propagator endpoints is even. The square roots of $\Pi$ therefore cancel in each closed gauge-invariant Wick contraction. Periodicity then removes the odd powers of $\sqrt w$, leaving a rational function of $w$ with integer caloron-divisor orders. Near a caloron divisor, the mean-field weights are $2,3/2,1$ and the propagator endpoint weights are $1,1/2,0$ for triplet, doublet, and commutant components. The actual cubic color tensors give the endpoint bounds $5,4,3,2$ recorded in [caloron-wick-pole.md](caloron-wick-pole.md).

The color argument also proves these bounds off axis. Assign the three color types base weights $1,1/2,0$, respectively. A nonzero symmetric cubic trace has total base weight at most two: three embedded $SU(2)$ triplets have vanishing symmetric trace, and a single doublet cannot close a color loop. The maximal allowed configurations are two triplets with a commutant leg, or one triplet with two doublets. Every mean leg adds one to its base weight, whereas a propagator endpoint adds none. A vertex in the $r_c$-contraction channel therefore has maximal order $2+(3-r_c)=5-r_c$. This is a local color identity, independent of the axis specialization used to compute the nonzero highest residue.

Together with the regular-frame argument, rationality shows that there is no other finite nonzero angular divisor. The finite-dimensional Grassmann integral and its nonzero fixed-size normalization cannot introduce an angular pole because their action and measure coefficients do not depend on insertion time.

## Endpoint behavior

At $w\to0$, the two cotangents at $t\pm ir$ approach the same finite constant; each cosecant is $O(w^{1/2})$. Completed periodic moments with at least two inverse factors are $O(w)$, while their antiperiodic analogues are $O(w^{1/2})$. Applying these facts to the row span above and to the diagonal-plus-rank-one inverse shows that every scalar mean is $O(w)$. For example, the diagonal contraction of two signed rows is a periodic moment of order at least two; a signed–unsigned cross term carries a cosecant times an antiperiodic moment; and the rank-one subtraction is a product of two $O(w^{1/2})$ sums. All are $O(w)$ or smaller. The mixed scalar and closed $\Omega$ terms obey the same bound. The argument at infinity gives $O(w^{-1})$.

For precision, the periodic estimate for (15) also covers partial fractions with simple poles: because the rational summand decays as $i^{-2}$ or faster, the sum of its simple-pole residues is zero. The common constant of $p_+$ and $p_-$ therefore cancels. Every derivative of a cotangent is $O(w)$, and every derivative of a cosecant is $O(w^{1/2})$. In (14), every $q^{-1}$-weighted rank-one sum for $u\in\{s,a^\pm,b^\pm\}$ is $O(w^{1/2})$; its unsigned term carries the additional factor $h_\sigma$. Every diagonal sum is $O(w)$ by the same parity count. Since $\Pi=1+O(w)$, the exterior factors in (13) and in the scalar formula are bounded. These statements hold coefficientwise before the fermion integral, with fixed positive $r,\rho$.

In the original frame, $S_x,S_y\to0$, $p_x-p_y\to0$, and $\Pi_x,\Pi_y\to1$, so the exact propagators tend to their free values with errors $O(w)$ or $O(w^{-1})$. The profile-containing channels therefore vanish at these endpoints. The three-contraction channel tends to the free cubic value, which is removed by the thermal partition subtraction. In total,

\[
\mathcal I_{\rm sub}(w)=O(w)\quad(w\to0),\qquad
\mathcal I_{\rm sub}(w)=O(w^{-1})\quad(w\to\infty).
\tag{16}
\]

More specifically, the channel with $r_c<3$ is $O(w^{6-2r_c})$ at zero and $O(w^{-(6-2r_c)})$ at infinity, since it contains $6-2r_c$ means and bounded propagators. The subtracted three-contraction term is $O(w)$ and $O(w^{-1})$. With $da_0=\beta\,dw/(2\pi i w)$, (16) makes the full subtracted center one-form regular at both points. Thus all four channels now have the asserted angular classification. The bounds here are pointwise in positive size and spatial radius; the global moduli-limit passage and strong-coupling continuation remain separate requirements.
