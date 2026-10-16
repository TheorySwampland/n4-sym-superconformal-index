# Squashed insertion and residue rank

Date: 2026-10-17. Generic-period scalar electric–magnetic duality does not, by itself, transport the analytic one-body fields produced by the physical Hubbard–Stratonovich representation. This note gives the exact finite Laurent transport, proves that a rectangular pole ladder retains rank one under separated sources, and identifies a sufficient exterior-power estimate with the required physical flavor count. It also gives an explicit obstruction to replacing finite compact approximation by an infinite completed insertion functional.

The actual sparse-core estimate in [squashed-global.md](squashed-global.md) remains conditional. In particular, the light-gamma bulk has not been identified with a pure Chern–Simons moment matrix plus a finite-rank update. The generic scalar duality and rectangle construction are recorded in [squashed-wall.md](squashed-wall.md); the actual pure underfilled and overfilled compact estimates are in [squashed-deficit.md](squashed-deficit.md).

## Finite moment transport

Use the one-body weight and two alphabets of [squashed-global.md, equations (16)–(20)](squashed-global.md):
\[
z=e^{2\pi bx},\qquad y=e^{2\pi x/b},\qquad
q_b=e^{2\pi ib^2},\qquad \widetilde q_b=e^{2\pi i/b^2},
\]
\[
A_{j,k}=\int_{\mathcal S}\mathfrak w(x)z^jy^k\,dx.
\tag{1}
\]
The indices belong to fixed Weyl lattices; their common half-integer shifts can be absorbed into the one-body weight. For finite Laurent polynomials
\[
u(z)=\sum_m u_mz^m,\qquad v(y)=\sum_rv_ry^r,
\]
one has exactly
\[
A[u v]_{j,k}=\sum_{m,r}u_mv_r A_{j+m,k+r}.
\tag{2}
\]
Andréief's identity makes the integral with insertion \(\prod_a u(z_a)v(y_a)\) the determinant of the corresponding finite block of (2). Separately symmetric Laurent insertions are finite linear combinations of shifted minors: multiplying either Weyl determinant by a Schur Laurent polynomial shifts that determinant's row exponents. No duality identity is needed for these statements.

Suppose a specified completed contour makes both regularized moment recurrences homogeneous and of order \(M=K+f/2\). Choose consecutive blocks \(I,J\), each containing \(M\) indices. Let \(X,Y\) be the recurrence solution matrices normalized by \(X_I=Y_J=I_M\), and put \(B=A_{I,J}\). The two recurrences imply
\[
A=XBY^{\mathsf T}.
\tag{3}
\]
For the physical row and column windows of length \(n\), define
\[
U_u=\left(\sum_m u_mX_{j+m,:}\right)_j,
\qquad
V_v=\left(\sum_r v_rY_{k+r,:}\right)_k.
\]
The exact finite inserted determinant is therefore
\[
\boxed{Z_n[u,v]=\det(U_uBV_v^{\mathsf T}).}
\tag{4}
\]
When \(n=M-H\), \(H\ge0\), and \(B\) is invertible, Cauchy–Binet and Jacobi's complementary-minor identity give
\[
Z_n[u,v]=\det B\;\mathbf v^{\mathsf T}
\bigl(\wedge^H B^{-1}\bigr)\mathbf u,
\tag{5}
\]
where \(\mathbf u,\mathbf v\) consist of the signed complementary \(n\)-minors of \(U_u,V_v\). Without invertibility, the unconditional formula uses the \(n\)-th compound of \(B\).

Equation (5) explains the analytic input still required. The scalar value \(\det B\) does not bound either its complementary compound or the source-dependent exterior vectors. The rank bound alone is likewise insufficient. On the actual compact contour, (2) remains exact, but (3) acquires propagated endpoint and crossed-pole forcing. Those terms cannot be discarded by invoking the completed recurrence.

## Recurrence cocycle

At equal periods, the moment recurrence has constant coefficients and supports the complementary-root algebra used in [wall-insertion.md](wall-insertion.md). At generic periods the coefficient multiplying the high-degree part contains \(Cq_b^j\). If \(T_m(C)\) is the matrix transporting an initial \(M\)-row window by \(m\) indices, then its composition law is
\[
T_{m+\ell}(C)=T_\ell(Cq_b^m)T_m(C),
\tag{6}
\]
with the order fixed by the chosen column-vector convention. It is a parameter-dependent cocycle, rather than a representation of integer shifts at fixed \(C\). In particular, the linear map sending a Laurent polynomial \(u\) to \(\sum_m u_mT_m(C)\) need not be multiplicative. Replacing the image of \(e^f\) by the matrix exponential of the image of \(f\) would require an additional theorem.

There is still a useful finite boundary property. If \(|m|<M\), every row of the shifted initial block that stays within the original block is unchanged. Thus, for a cyclic shift \(\mathsf U\),
\[
\operatorname{rank}(T_m-\mathsf U^m)\le |m|,
\tag{7}
\]
with the difference supported in the wrapping rows. A uniform transfer norm would turn this into the corner singular-value estimate of [squashed-contour.md](squashed-contour.md). Recurrence order and root locations alone do not give that norm: even the constant-coefficient recurrence \((S-1)^M\) has a companion boundary row with coefficients of order \(2^M\).

## Failure of infinite completion

The obstruction to unrestricted analytic completion already occurs in pure rank and level one. On a Gaussian-decay contour, normalized completed Laurent moments are
\[
\mathcal L_b[z^m]=
\frac{\int e^{-\pi ix^2+2\pi bm x}\,dx}
{\int e^{-\pi ix^2}\,dx}
=e^{-\pi ib^2m^2}.
\tag{8}
\]
Thus \(\mathcal L_b[z^2]\ne\mathcal L_b[z]^2\) for generic \(b\). More strongly, when \(\operatorname{Im}b^2>0\), the formal completed exponential source is
\[
\sum_{m\ge0}\frac{t^m}{m!}e^{-\pi ib^2m^2},
\tag{9}
\]
whose terms have modulus \(|t|^m e^{\pi\operatorname{Im}(b^2)m^2}/m!\). The series has zero radius of convergence.

By contrast, on a fixed compact segment the integral with insertion \(e^{t z}\) is entire in \(t\). Hence its Taylor series cannot be obtained by completing every Laurent coefficient and summing the resulting series. This is a concrete reason to retain finite Laurent cutoffs and their compact endpoint error, even before adding light hyperbolic gamma functions. It also rules out an unrestricted bounded completed functional on a fixed annulus in a complex neighborhood of \(b=1\).

## Source-stable rectangular ladder

Consider a finite rectangular pole ladder
\[
x_{r,t}=x_0+r ib+t i/b,
\qquad 0\le r\le R,\quad0\le t\le T.
\tag{10}
\]
Assume its simple-residue weights factor as \(c_{r,t}=a_r d_t\). The generic mixed-shift calculation underlying the rectangle construction gives precisely this factorization when its mixed multiplier is one. The two alphabets satisfy
\[
z(x_{r,t})=z_0q_b^r,
\qquad y(x_{r,t})=y_0\widetilde q_b^t.
\tag{11}
\]
Consequently the residue contribution to the moment array after inserting any separated source \(e^{f(z)+g(y)}\) is
\[
\begin{aligned}
K_{j,k}[f,g]&=U_j[f]V_k[g],\\
U_j[f]&=z_0^j\sum_{r=0}^R a_rq_b^{rj}
e^{f(z_0q_b^r)},\\
V_k[g]&=y_0^k\sum_{t=0}^T d_t\widetilde q_b^{tk}
e^{g(y_0\widetilde q_b^t)}.
\end{aligned}
\tag{12}
\]
This is an exact rank-one identity. It does not require the source to be a Laurent polynomial, since only finitely many evaluations are involved.

For a fixed finite moment block define the absolute vector bounds
\[
U_{\rm abs}=\sum_r|a_r|
\left\|(z_0^j q_b^{rj})_j\right\|_2,
\qquad
V_{\rm abs}=\sum_t|d_t|
\left\|(y_0^k\widetilde q_b^{tk})_k\right\|_2.
\]
If \(|f|\le F\), \(|g|\le G\) on the ladder nodes, then
\[
\boxed{\|K[f,g]\|\le e^{F+G}U_{\rm abs}V_{\rm abs}.}
\tag{13}
\]
The absolute sums are essential. Sources can remove cancellation inside a source-free ladder vector, so (13) cannot generally be replaced by \(e^{F+G}\|K[0,0]\|\). A sum of at most \(f\) rectangles has rank at most \(f\) and nuclear norm bounded by the sum of (13).

The statement applies at generic simple-pole parameters. Passing through coalescing periods requires a uniform bound on the grouped analytic object; individual absolute residue sums may diverge there. Likewise, a triangular crossed-pole set is not automatically one rectangle. Padding it to a rectangle requires retaining and bounding the added residues.

## Exterior update estimate

The following finite-dimensional lemma gives the required flavor count if the actual bulk and ladder estimates can be established. Let \(A,K\) be \(n\times n\) matrices with
\[
\operatorname{rank}A\le M,\qquad \operatorname{rank}K\le f.
\]
Expanding the determinant homogeneously in \(K\), then pairing complementary compounds, gives
\[
\boxed{
|\det(A+K)|
\le\sum_{k=\max(0,n-M)}^{\min(n,f)}
\|\wedge^{n-k}A\|\,e_k(s(K)),
}
\tag{14}
\]
where \(e_k(s(K))=\|\wedge^kK\|_1\) is the elementary symmetric polynomial of its singular values. The lower endpoint follows because \(\wedge^{n-k}A=0\) for \(n-k>M\). In particular, the determinant vanishes when \(n>M+f\). If a compact error matrix is also present, at least \((n-M-f)_+\) columns must come from that error.

Put \(H=M-n\), allowing \(H<0\), and \(S=F+G\). Suppose, separately, the identified bulk obeys
\[
\|\wedge^{M-j}A\|
\le L_*\exp\{C(1+F^2+G^2)+jS\},
\tag{15}
\]
and the source-stable ladder obeys \(\|K\|\le K_0e^S\). Using \(e_k(s(K))\le\binom fk K_0^ke^{kS}\) in (14) yields
\[
\boxed{
|\det(A+K)|\le L_*\exp\!\left[
C(1+F^2+G^2)+(H_++2f)S
+f\log(1+K_0)\right].
}
\tag{16}
\]
Thus an absolute balanced ladder bound
\[
\log(1+K_0)\le CN(D/\beta)^2
\tag{17}
\]
charges \(CNfD^2/\beta^2\), precisely the physical light-flavor allowance. For Gaussian auxiliary fields whose weighted coefficient norm has scale \(\sqrt\epsilon\), integration of the linear term in (16) costs \(O(\epsilon(H_++f)^2)\), provided the fixed quadratic term is integrable. Since \(|H|+f=O(h)\), this is compatible with the sparse \(h^2\) allowance.

Neither (15) nor (17) follows from scalar electric–magnetic duality. In the present contour decomposition the nonresidue term is a magnetic light-gamma bulk, and the electric HS source has not yet been transported to it. Equation (16) applies only once the relevant source-dependent matrix decomposition has actually been identified.

## Linear analytic-field alternative

For the pure compact source theorem there is also a linear-in-rank alternative to its quadratic field cost. With the finite source matrices of [squashed-contour.md, equations (27)–(33)](squashed-contour.md), the weighted Wiener algebra gives
\[
\|\mathsf B_{e^f}-I\|
\le\|e^f-1\|_{\mathrm{Wiener}}
\le e^F-1,
\qquad \|\mathsf B_{e^f}\|\le e^F,
\tag{18}
\]
after reserving the fixed shift-growth width. The corresponding bound holds for \(g\). Insert these operator norms into the same finite determinant expansion, retaining its compact error \(e^{C(F+G)-aN}\). One obtains, with the same FI Gaussian and contour hypotheses,
\[
\left|\frac{Z_{\mathcal S}[e^{\sum(f+g)}]}{Z_\infty[1]}\right|
\le\exp\{C[1+N(F+G)]\}.
\tag{19}
\]
Together with the existing quadratic estimate, this allows the smaller cost. In particular an annulus-holomorphic light remainder with field norm \(O(fD^2/\beta^2)\) would have the allowed cost \(O(NfD^2/\beta^2)\), rather than the square of that norm. Polynomial one-body cofactors can likewise be divided by their Wiener norms; their exact multiplicative cost is the corresponding norm to the power \(n\).

This observation removes an avoidable quadratic loss for a genuinely analytic remainder. The corresponding deficit and polynomial-cofactor estimates are developed in [squashed-deficit.md](squashed-deficit.md). It does not make light gamma factors analytic across their poles, nor does it control the source norm of a dual magnetic integrand that has not been derived.

## Literature scope

[Kapustin–Willett, section 6](https://arxiv.org/html/1302.2164#S6) treats rational \(b^2=m/n\) and torus-knot insertions with alphabet \(e^{2\pi\sqrt{mn}x}\). The paper excludes the polar-circle loops from that discussion and does not establish the Vandermonde-annihilator argument in general. That section therefore does not provide the generic complex-period, two-alphabet analytic insertion identity needed here. The algebra and norm requirements above must be proved for the actual compact source rather than inferred from the scalar duality or from that rational-squashing comparison.
