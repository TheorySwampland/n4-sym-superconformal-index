# A transverse electric defect in the remaining trace

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: an actual all-rank resolved electric-defect solution, its complete hard-normal density, and an evaluated lower rate for the new constrained canonical-volume comparison. Its signed soft packet is not evaluated here. New derivations await independent review.

The assigned target was a bound for all concentrating contributions to the remaining proper trace, ideally below the basic pressure $P_0$. A positive canonical-volume comparison is now known to encounter a transverse electric defect with rate $2P_0$. Unlike the separately found replicated-grid witness, this point has no vector collision and its resolved source top form is nonzero. It lies outside the proved odd-replica ordinary-branch projector described below. The full two-variable soft map is retained explicitly below. The separate packet calculation obtained no estimate of its complete signed value; no source-only claim is made for that residue.

The exact original proper trace and all-end regularity are closed inputs. The entry, sixteenth coordination, and main completion requirement were read in full. The Markdown style skill was applied. No parameter scan, unchanged certificate rerun, report edit, or git operation was used.

## Coordinate and named estimate

Use the actual selected supporting sequence from [the standard-pressure theorem](../work/soft-regulator-pressure.md), with every physical mode and the original $SU(N)$ normalization. To keep residue factors explicit, use unscaled logarithmic gauge coordinates
\[
X=\log z,\qquad \Omega=\log p=2\pi i\tau,
\qquad \eta=\log a=2\pi i\alpha,
\qquad b=\pi i.
\tag{1}
\]
Thus the basic period is $\Omega$, the horizontal half-period is $b$, and the original gauge form is $\prod_{i<N}dX_i/(2\pi i)$. The complete pair multiplier is denoted by $R(X)$ and
\[
K(X)=\partial_X\log R(X).
\]
It has the exact symmetries $R(-X)=R(X)^{-1}$, $R(0)=-1$, and $R(b)=1$. Its logarithmic derivative is even.

Let $G_N$ be the dynamically periodic source and $c_N=\mathcal I_1^{N-1}/N!$ the original prefactor. For a polynomial target polydisk $K_N$ around $A=\mathbf1$, the parent comparison is
\[
\mathcal M_N(K_N)
=\int_{A^{-1}(K_N)\setminus\text{basic packet}}
|c_NG_N\,d\mu|^2_{\rm can}.
\tag{2}
\]
The source top form is interpreted on the proper graph resolution. No inverse determinant appears in (2). The proposed strict-gap estimate would require
\[
\limsup_N N^{-2}\log\mathcal M_N(K_N)<2P_0.
\]
The construction below proves instead
\[
\boxed{\liminf_N N^{-2}\log\mathcal M_N(K_N)\ge2P_0}
\tag{3}
\]
through all sufficiently large integer ranks, including after deleting the complete nonsingular odd-replica branches of [the proved local projector](trace-limiting-action.md) on a common polynomial target disk contained in their analytic domains. This refers to that explicit branch family, not to a projector for every singular or rank-drop zero-source sector. It does not rule out an upper bound equal to $2P_0$, and it does not lower-bound the signed nonstandard trace.

## Why one outlier was insufficient

Write an additive point as $s+t\tau$ and let
\[
\beta=\operatorname{Re}\alpha-
\frac{\operatorname{Im}\alpha}{\operatorname{Im}\tau}
\operatorname{Re}\tau
=-\frac{17}{36}+\frac{53}{48Q}+t_N.
\]
The vertical winding of the actual pair multiplier is
\[
q(s)=\lceil s+2\beta\rceil
+2\lceil s-\beta\rceil
-\lceil s-2\beta\rceil
-2\lceil s+\beta\rceil,
\tag{4}
\]
away from its divisor lines. This follows by moving each theta argument into one modular strip before using its multiplicative winding. On the selected phase, $q(0)=1$ and $q(1/2)=-2$.

A single half-period outlier therefore has nonzero forcing winding on a large basic block. Its regularity does not supply a periodic analytic logarithm, so the proposed one-outlier contraction is invalid. The zero-winding horizontal chambers do not fix its physical equation: their complete quotient multiplier has the nonunit leading alias $A^2/P$, exponentially separated from one. This failure is retained rather than replacing the winding by a periodic model.

The electric defect uses three particles whose windings sum to zero exactly.

## Exact large-block contraction

Put $M=N-3$ and take the rank-$M$ basic grid
\[
h_j=\frac{j\Omega}{M},\qquad j\in\mathbb Z/M\mathbb Z.
\]
At the electric endpoint place the three additional particles at
\[
C=b-\eta,\qquad B=b,\qquad A=b+\eta.
\tag{5}
\]
Their exact forcing on a bulk particle is
\[
F(X)=R(X-C)R(X-B)R(X-A).
\tag{6}
\]
The three vertical windings are $1,-2,1$. Moreover
\[
F(-X)=F(X)^{-1},\qquad F(0)=1.
\]
Consequently $f=\log F$, normalized by $f(0)=0$, is an odd, $\Omega$-periodic analytic function on a strip of fixed positive width. All three shifted divisor lines stay a fixed distance from the basic cycle as $N\to\infty$; their limiting nearest horizontal separation is $1/36$. The same fixed strip controls the whole selected physical phase neighborhood. No transverse mode has been removed from $F$.

The [established basic Fourier estimate](basic-cycle-localization.md), equations (6)–(7), is uniform on that phase neighborhood:
\[
cM\le|\lambda_{M,s}|\le CM\qquad(s\ne0).
\tag{7}
\]
It does not require $Q\nmid M$: the basic line has fixed electric-divisor clearance. Here it is used at rank $M=N-3$ and the same physical fugacities as rank $N$.

Use the discrete analytic Wiener norm
\[
\|v\|_\rho=
\sum_{s\in\mathbb Z/M\mathbb Z}
e^{\rho\min(s,M-s)}|\widehat v_s|
\]
with a fixed strip width smaller than the clearance above. It is a uniform Banach algebra. On its odd subspace, the normalized basic linearization $L_M/M$ has inverse norm at most $c^{-1}$ by (7). Sampling an analytic periodic function preserves a uniform bound in this norm, by its full Fourier alias sum.

Seek the bulk positions as
\[
u_j=h_j+\frac{v_j}{M},\qquad v_{-j}=-v_j.
\tag{8}
\]
The complete logarithmic bulk equation, relative to the exact unforced grid, is
\[
\sum_{k\ne j}
\log\frac{R(h_j-h_k+(v_j-v_k)/M)}{R(h_j-h_k)}
+f(h_j+v_j/M)=0.
\tag{9}
\]
Every ratio in the first term is close to one on a fixed analytic domain; its logarithm is unambiguous there. The equation is odd, so its constant Fourier component and its inversion-fixed entries vanish exactly. Taylor expansion of the full analytic pair kernel gives
\[
\frac{L_M}{M}v+f(h)+\mathcal E_M(v)=0,
\qquad
\|\mathcal E_M(v)\|_\rho
\le\frac{C(\|v\|_\rho+\|v\|_\rho^2)}M,
\tag{10}
\]
and the same $M^{-1}$ bound for its Lipschitz constant on a fixed ball. The factor $M$ from the complete pair sum is retained. Equations (7) and (10) give a contraction for all sufficiently large $M$, with
\[
\boxed{\|v\|_\rho\le C.}
\tag{11}
\]
This is an exact solution of all bulk equations at the endpoint (5), not a finite-mode approximation. Analyticity also gives $v_{j+1}-v_j=O(M^{-1})$, so every neighboring grid separation is preserved up to relative $1+O(M^{-1})$.

Inversion-fixed bulk particles have their original positions and exact multiplier one. In particular the particle $h_0=0$ remains an available original anchor. The construction has $M$ distinct bulk particles and three genuinely transverse particles; it is not a displacement of the rank-$N$ basic configuration along its own gauge orbit.

## A genuine finite-target electric point

Use the complete wheel chart
\[
C=q,\qquad B=q+\eta+w,\qquad
A=q+2\eta+\sigma w^2.
\tag{12}
\]
The physical endpoint is $q_0=b-\eta$, $w=0$. Write the actual local multiplier units as
\[
R(\eta+s)=r_1s^2(1+a_1s+O(s^2)),\qquad
R(2\eta+s)=r_2s^{-1}(1+O(s)),
\qquad c_{\rm int}=r_1r_2.
\tag{13}
\]
Their upper and lower bounds are uniform on the selected phase neighborhood.

For the deformed bulk in (8), put
\[
P(Z)=\prod_{j=0}^{M-1}R(Z-u_j).
\]
At $w=0$, the exact resolved endpoint multipliers are
\[
A_A=\frac{c_{\rm int}P(q+2\eta)}\sigma,
\qquad A_B=P(q+\eta),
\qquad A_C=\frac{\sigma P(q)}{c_{\rm int}}.
\tag{14}
\]
The symmetric bulk gives $P(b)=1$ and $P(b-\eta)P(b+\eta)=1$. Set
\[
\boxed{\sigma_*=c_{\rm int}P(b+\eta).}
\tag{15}
\]
Then all three quantities in (14) equal one. Together with (9), this proves that the complete resolved configuration lies over the actual physical target $A_i=1$.

All cross-wheel arguments stay at a fixed distance from their physical divisors. Thus
\[
e^{-CM}\le|\sigma_*|\le e^{CM}.
\tag{16}
\]
No assumption that $\sigma_*$ is polynomial is made. A period carry may be needed to place $C$ in the original primitive band; the dynamically periodic top form has exactly the same value in that lift.

There is no vector coincidence in this configuration. The full source top form is nonzero after the physical wheel resolution. Indeed the scalar pole is $1/(\sigma w^2)$ and the coordinate Jacobian is $w^2d\sigma\wedge dw\wedge dq$. Their product has the regular nonzero coefficient $1/\sigma$.

## Full source and hard-normal scale

Let $T_M$ be a real orthonormal basis for the mean-zero bulk subspace. For general nearby variables use $u=h+T_M\xi$; the fixed lift mean of $h$ need not be zero. The complete hard equations are
\[
H=T_M^{\mathsf T}\log A_{\rm bulk}=0.
\tag{17}
\]
At their solution all bulk logarithms equal one common value $\lambda$. Their hard Jacobian is
\[
\mathsf H
=T_M^{\mathsf T}
\left(L_{\rm bulk}+\operatorname{diag}k_E\right)T_M,
\qquad k_E=k_A+k_B+k_C,
\tag{18}
\]
where $(k_a)_j=K(t_a-u_j)$. The actual deformed bulk Laplacian differs from its basic value by $O(1)$ in operator norm, and every external entry is $O(1)$. Hence (7) gives
\[
\boxed{
\|\mathsf H^{-1}\|\le C/M,
\qquad \log|\det\mathsf H|
=(M-1)\log M+O(M).}
\tag{19}
\]
Every bulk normal mode is included in (19).

The original anchor coordinates are obtained by subtracting $u_0$ from every particle. Choose the orientation of $T_M$ so that the corresponding gauge Jacobian has determinant $\sqrt M$. The row transformation from the original independent logarithmic equations to $(H,\ell_A,\ell_B,\ell_C)$ has determinant $\sqrt M$ as well. Their exact combined factor is therefore $M$. The raw-to-log carrier also retains
\[
U_{\log}=\prod_{i<N}\frac{\ell_i}{e^{\ell_i}-1},
\qquad\ell_i=\log A_i,
\tag{20}
\]
and the common sign $(-1)^{N-1}$. The unit in (20) equals one at the physical point; its first derivatives are not discarded from a later packet residue.

Now normalize the wheel coordinate by $\sigma=\Sigma(q,\xi)\rho$, where
\[
\Sigma(q,\xi)=c_{\rm int}\prod_jR(q+2\eta-u_j).
\]
At $w=0$, $A_A=1/\rho$. The source factor $1/\sigma$ cancels the Jacobian $d\sigma=\Sigma\,d\rho$ in the full wedge. Eliminating $\ell_A=0$ has derivative $\partial_\rho\ell_A=-1$ at the center. It introduces no unrecorded exponential normalization.

After the actual hard equations and this wheel-normal equation have been eliminated, denote the complete remaining source two-form by
\[
\mathcal D_N(q,w)\frac{dq\wedge dw}{(2\pi i)^2}.
\tag{21}
\]
It includes $c_N$, the exact factor $M$, the determinant in (19), the unit (20), the proper source $G_N$ pulled back in the original anchor frame, and the full coordinate and period units. It has
\[
\boxed{
\mathcal D_N(q_0,0)\ne0,
\qquad
\log|\mathcal D_N(q_0,0)|=P_0N^2+o(N^2).}
\tag{22}
\]

To verify this scale, the bulk deformation changes every logarithmic pair factor by $O(M^{-1})$. Near a vector zero this uses $v_j-v_k=O(|j-k|/M)$ before dividing by the original separation; it does not bound the logarithmic derivative alone. The complete bulk source therefore changes by $O(M)$. All wheel-to-bulk gamma factors are uniformly regular units and cost $O(M)$. The hard determinant, the exact gauge and row factors, and the change from $c_M$ to $c_N$ cost $O(N\log N)$. The closed basic source theorem at $M=N-3$ then gives (22). Every physical source mode remains in these products.

The same local products and (19) bound each fixed first derivative of (21), relative to its nonzero center value, by $e^{CM}$ times a polynomial. The possibly large factor in this estimate is the retained $\sigma_*$, not an omitted normal determinant.

## The actual two-variable soft block

Let $u(q,w)$ and $\rho(q,w)$ be the same complete hard-elimination graph. Take the residual equations
\[
F_1=\ell_B,\qquad F_2=\ell_C.
\]
At $w=0$ they are exactly
\[
F_1(q,0)=\log P(q+\eta;q),\qquad
F_2(q,0)=\log[P(q+2\eta;q)P(q;q)],
\]
\[
F_1+F_2=-M\lambda.
\tag{23}
\]
The hard projection must not be replaced by a frozen bulk configuration in these expressions.

At the symmetric endpoint put
\[
\mathsf R_h=T_M\mathsf H^{-1}T_M^{\mathsf T}.
\]
Differentiating the full hard equations gives
\[
u_q=\mathsf R_hk_E,\qquad
u_w=\mathsf R_hk_B.
\tag{24}
\]
The exact first-jet coefficients are
\[
\begin{aligned}
\mathsf A&=\mathbf1^{\mathsf T}k_B-k_B^{\mathsf T}\mathsf R_hk_E,\\
\mathsf B&=2\sigma_*+2a_1+\mathbf1^{\mathsf T}k_B
-k_B^{\mathsf T}\mathsf R_hk_B,\\
\mathsf C&=\mathbf1^{\mathsf T}k_E-k_E^{\mathsf T}\mathsf R_hk_E.
\end{aligned}
\tag{25}
\]
Here $\mathsf A=(F_1)_q$, $\mathsf B=(F_1)_w$, and $\mathsf C=-M\lambda_q$. Symmetry of the actual hard inverse gives $-M\lambda_w=\mathsf A$. Therefore
\[
\boxed{
\det\frac{\partial(F_1,F_2)}{\partial(q,w)}
=\mathsf A^2-\mathsf B\mathsf C.}
\tag{26}
\]

The basic winding gives $k_0=2\pi i/\Omega$ and
\[
\mathsf A=-2Mk_0+O(1),\qquad
\mathsf B=2\sigma_*-2Mk_0+O(1).
\tag{27}
\]
The factor $\mathsf C$ can be exponentially small. Its product with $\sigma_*$ cannot be dropped: the large and small scales may compensate in (26). A nonzero estimate for (26), or a proof and completion of a continuous soft component when it vanishes, is still required for a signed local packet. The separate [wheel-packet calculation](trace-wheel-packet.md) records that neither missing condition was established. A general inverse-free proper-trace inequality does not by itself supply a complete soft domain or its source-normal estimate at this deep basic bulk.

Equations (22), (25), and (26) supply the actual source, all hard normals, and the exact remaining soft block. They do not assign a signed packet by evaluating only the numerator at one electric point.

## Actual canonical-volume lower bound

Fix any polynomial target radius $N^{-b_0}$. In the resolved coordinates $(\xi,q,\rho,w)$ around the constructed point, choose a polydisk with all non-opening radii $N^{-B}$ and opening radius
\[
|w|<e^{-CN}N^{-B},
\tag{28}
\]
where $B$ and then $C$ are sufficiently large fixed constants. The complete multipliers are analytic on this chart. Their derivatives in the non-opening coordinates grow only polynomially; the opening derivatives are at most $e^{CN}$ because of (16). Thus the whole disk maps into the prescribed target polydisk. The raw-to-log conversion is made only after this exact inclusion.

The logarithm of its canonical coordinate volume is $-O(N\log N)$: only one coordinate has the exponential radius in (28). On the same disk the resolved source coefficient is bounded below by its center value times $e^{-o(N^2)}$. The full original normalized coefficient before hard integration has the same action as (22), because (19) has subquadratic logarithm. This proves (3).

The disk is separated from the basic packet by the three fixed transverse particle positions. At the physical center it also has trivial finite translation stabilizer for large $N$: a nontrivial translation would have to preserve the large bulk band, and would then move the unique particle in the half-period band to another particle in that band, which does not exist. Hence it is not a three-coset physical component with a subgroup of order $N/3>1$. The known isolated three-coset packets are not re-estimated here. The unique half-period particle also separates this disk from the polynomially small analytic branches of the odd-replica projector, whose particles all remain near the basic vertical cycle. Removing those complete branches therefore leaves this mass present.

The construction does not identify a separately holomorphic proper packet on the full polynomial target disk. A continuous component through the electric point, or a neighboring component at its other ends, must be retained in the signed trace. Nonzero resolved source at this input point does not prove a nonzero physical-center packet or exclude a further exact zero-current cancellation. The positive lower bound (3) requires no such packet split: it is the mass of an actual subset of the complete constrained domain.

## Estimate boundary

The proposed strict-gap canonical-volume method fails on a genuine transverse electric defect, even after the specified ordinary replica branches are removed. This is a newly tested limitation of that specific live comparison, not an index lower bound and not a repetition of the original gauge-variation barrier.

No universal upper bound for all concentrating proper fibers has been proved here. The macroscopic atomic calibration and non-atomic action estimate remain separate tasks, and the complete remaining signed trace is still unknown. A signed consequence of this defect requires the full soft map (26), every root and end of its proper packet, and its original multiplicity. The equal-nome supporting result would still not perform the independent fourth-charge extraction.
