# Coherent inputs for the full Minkowski heat map

For the full noncommutative ball algebra of a free four-dimensional conformal scalar, the Minkowski heat-map problem has an exact coherent-input criterion. If the criterion fails, coherent vectors already make the desired map unbounded. If it holds, every coherent vector, and every positive mixture of coherent input states, satisfies the comparison with constant one. This does not establish the comparison for arbitrary quantum superpositions.

The complementary result in [commuting-minkowski-heat-map.md](commuting-minkowski-heat-map.md) controls all global vectors but only the commuting time-zero field algebra. Neither restricted result is substituted for the full-ball, all-vector theorem.

## Coherent local norm

Use the vacuum one-particle space $\mathfrak h$, the closed real ball subspace $H_B$, and its real orthogonal projection $E_B$. Let $k_B=-\log\delta_B$ and

\[
f_\gamma(k_B)=\tanh(k_B/2)\coth(\gamma k_B/2)-1,
\qquad \gamma=\frac{q-1}{q}\in(0,1).
\tag{1}
\]

The Weyl convention is $\omega(W(f))=e^{-\|f\|^2/2}$. A coherent vector $W(h)\Omega$ restricts to a shifted vacuum state on the ball, with mean functional represented in the vacuum real metric by

\[
z_h=2E_B i h,
\tag{2}
\]

up to a sign that has no effect on quadratic norms. The finite Gaussian calculation in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md) gives

\[
\boxed{
\gamma\widetilde D_q^B(W(h)\Omega\Vert\Omega)
=\frac12\|f_\gamma(k_B)^{-1/2}z_h\|^2
=2\|f_\gamma(k_B)^{-1/2}E_B i h\|^2.
}
\tag{3}
\]

Here infinity is allowed when the vector is outside the displayed quadratic-form domain.

For clarity, equality in the continuum follows from the same finite-subalgebra method, not from assuming a formal density matrix. Let $P_n$ be an increasing family of finite symplectic compressions tending strongly to the identity on the real vacuum space. The exact finite coherent exponents are

\[
\frac12\langle P_nz,F_\gamma(P_ndP_n)^{-1}P_nz\rangle,
\]

where $d$ is the covariance polarizer. Operator concavity gives the upper bound by $\frac12\langle z,F_\gamma(d)^{-1}z\rangle$. For the reverse limiting inequality use

\[
\langle z,F^{-1}z\rangle
=\sup_w\{2\operatorname{Re}\langle z,w\rangle-\langle w,Fw\rangle\}.
\]

Because $F_\gamma$ is bounded and continuous on $[-1,1]$, functional calculus for the compressed contractions converges strongly. Taking $w_n=P_nw$ in the variational expression proves the reverse limit. Increasing-algebra convergence of sandwiched Rényi divergence then proves (3), including the infinite case. This uses the operator-concavity and martingale results already sourced and derived in the companion note.

## Exact Minkowski damping

Let $p\geq0$ be the one-particle Minkowski Hamiltonian and $H=d\Gamma(p)$. For $b>0$ put

\[
S=e^{-bp},\qquad Q=I-S^2.
\tag{4}
\]

Second quantization acts on normalized coherent vectors by

\[
e^{-bH}W(h)\Omega
=e^{-(\|h\|^2-\|Sh\|^2)/2}W(Sh)\Omega.
\tag{5}
\]

For an unnormalized vector $\psi$, write $\|\omega_\psi|_B\|_{q,\omega}$ for the positive weighted $L^q$ norm of its restricted vector functional. This norm is homogeneous of degree two in $\psi$; for normalized vectors it equals $e^{\gamma\widetilde D_q}$. Equations (3) and (5) therefore give the exact identity

\[
\boxed{
\log\|\omega_{e^{-bH}W(h)\Omega}|_B\|_{q,\omega}
=-\langle h,Qh\rangle
+2\|f_\gamma(k_B)^{-1/2}E_B iSh\|^2.
}
\tag{6}
\]

The quadratic expression is over the underlying real Hilbert space of $\mathfrak h$. There is no character or spectator-volume factor.

Define the positive weighted thermal-noise operator on $H_B$,

\[
\mathcal T_{\gamma,b}
=2f_\gamma(k_B)^{-1/2}E_B n_{2b}(p)E_B
f_\gamma(k_B)^{-1/2},
\qquad
n_{2b}(p)=\frac1{e^{2bp}-1}.
\tag{7}
\]

All expressions are initially quadratic forms. Since $S$ commutes with multiplication by $i$ and

\[
S Q^{-1/2}=n_{2b}(p)^{1/2},
\]

the following conditions are equivalent, with the usual closed-form interpretation:

\[
2\|f_\gamma^{-1/2}E_B iSh\|^2\leq\langle h,Qh\rangle
\quad\text{for every }h,
\tag{8}
\]

\[
\boxed{\|\mathcal T_{\gamma,b}\|\leq1.}
\tag{9}
\]

The massless momentum zero is not a normalizable one-particle eigenvector; the inverse in $Q^{-1/2}$ is understood on its dense natural domain. A bounded extension in (9) is precisely the relevant form-boundedness assertion.

If (9) holds, (6) is nonpositive, so every coherent input satisfies

\[
\boxed{
\|\omega_{e^{-bH}W(h)\Omega}|_B\|_{q,\omega}\leq1.
}
\tag{10}
\]

Conversely, if (8) fails for some $h$, replacing $h$ by $t h$ makes the logarithm in (6) grow as a positive constant times $t^2$. Therefore no finite constant can bound the full range map on all normalized global vectors. In particular, (9) is a necessary condition for the requested full Minkowski heat-map estimate, not merely a test of one vacuum modular norm.

## A proven nonzero interval

The trace estimate in [free-local-renyi-upper.md](free-local-renyi-upper.md) applies with inverse temperature $2b$. Set

\[
x=\frac bR,\qquad a_x=\frac{\arctan x}{2\pi},
\qquad K(x)=8\left(1+\frac1{a_x}\right)
\frac{\sqrt{1+x^2}}{x^3}.
\tag{11}
\]

It gives

\[
\operatorname{Tr}_{H_B,\mathbb R}\mathcal T_{\gamma,b}
\leq K(x)\gamma,
\qquad 0<\gamma\leq a_x.
\tag{12}
\]

Consequently (10) holds on the actual nonzero interval

\[
0<\gamma\leq\min\{a_x,K(x)^{-1}\}.
\tag{13}
\]

For independent scalar species, (7) is a direct sum; its operator norm and hence this interval are unchanged by the number of species. The trace bound is used one species at a time to avoid an unnecessary rank loss.

The triangle inequality extends (10) to any positive mixture of normalized coherent input states. If $\varrho=\int |W(h)\Omega\rangle\langle W(h)\Omega|\,d\mu(h)$ with $\mu$ a probability measure, then

\[
\|(e^{-bH}\varrho e^{-bH})|_B\|_{q,\omega}\leq1.
\tag{14}
\]

This is a genuine noncommutative local-state statement, but the input family has a positive coherent-state mixture representation. Arbitrary Fock states and coherent superpositions need not have such a representation.

## The remaining operator condition

A full affirmative result would require an implication from the one-particle inequality (8), perhaps with additional strict margin, to

\[
\boxed{
\|(e^{-bH}|\xi\rangle\langle\xi|e^{-bH})|_B\|_{q,\omega}
\leq C\|\xi\|^2
\quad\text{for all }\xi\in\mathcal F(\mathfrak h),
}
\tag{15}
\]

with a controlled $C$. The coherent criterion does not itself prove that implication. The missing step is a CCR range hypercontractivity estimate controlling quantum interference, with the actual ball standard subspace and the asymmetric vector norm. A theorem for a thermal Ornstein–Uhlenbeck channel's symmetric observable norms cannot be substituted without identifying this different map and its norm.

The completed compact-conformal estimate in [compact-conformal-heat-map.md](compact-conformal-heat-map.md) supplies (15) for compact conformal heat with a character constant. The polar-factorization attempt to transfer that proof to Minkowski heat is analyzed separately; its commutant endpoint reaches a noncompact weighted-covariance boundary. Neither that failure nor (13) settles (15) for Minkowski heat.

The new continuum coherent criterion and its domain matching are a derivation in this research unit and remain subject to independent mathematical review.
