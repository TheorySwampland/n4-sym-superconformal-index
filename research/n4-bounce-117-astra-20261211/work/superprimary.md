# A long-superprimary trace for the ordinary plasma

## Statement

The remaining finite supersymmetry multiplicity in [the conformal primary reduction](primary.md) can be eliminated as well. This is a result for the **ungraded** two-point measure of [#117](../input/problem.md). No supertrace or supersymmetric thermal state is used. The answer now involves only the bottom components of long heavy multiplets, with the external insertion still the specified half-BPS primary.

At each rank put $H_s=\mathcal E_N s^{-4}$, let $\rho_a$ be the Euclidean length of the $SU(4)_R$ highest weight in a fixed invariant normalization, and $j_a$ the sum of the two Lorentz spins. For a sufficiently small fixed $\eta>0$ take the bottom states $a$ of the supermultiplets satisfying
$$
 |h_a/H_s-1|\le\eta,\qquad (j_a+\rho_a)/H_s\le\eta.
 \tag{1}
$$
Include all components of each selected bottom, with multiplicity. Let $W_s$ be this space, $Z_W(s)=\operatorname{Tr}_{W_s}q^D$, $q=e^{-s}$. With $C_{ab}=\langle a|O|b\rangle$, define
$$
 d\pi_s^W(\omega)=\frac{s^6}{Z_W(s)}
         \sum_{a,b\in W_s}e^{-s h_a}|C_{ab}|^2\,
               \delta_{s(h_b-h_a)}(d\omega).
$$
For any $0<\sigma<1$ we obtain
$$
 \boxed{\displaystyle
 \frac{(1+\sqrt q)^{16} Z_W(s)}{(1-q)^4 Z(s)}\longrightarrow1,\qquad
 \int e^{-\sigma\omega}|d\mu_s-d\pi_s^W|\longrightarrow0 .}
 \tag{2}
$$
The latter statement concerns even the differences of the two dimensions with **no** smoothing. The physical Laplace transforms and the fixed finite spectral tests of [line (11)](line.md) therefore have the same limits. This reduction uses the full four-dimensional result and the following further fixed-rank inputs.

* The standard $\mathfrak{psu}(2,2|4)$ representation and local Ward action. See [Bianchi–Dolan–Heslop–Osborn, §3 and Appendix A][algebra] for the algebra and characters. We use unitary radial conventions, with the lowering charge the radial adjoint of the raising charge. The elementary large-energy argument below also verifies the needed long multiplicity directly.
* Bounded local Euclidean midpoint two-point limits for the dimension-three R currents and the separated thermal two-point bounds of [primary (6)](primary.md) for the physical fields $\sqrt{s}\,[Q_I,O_s]$, $\sqrt{s}\,[S_I,O_s]$ and their derivatives through order three. The charges act on the unit cylinder and $O_s=s^3 O$. The field action at the unit insertion has dimension $3+1/2$ or lower with fixed coefficients. Norms of smeared or separated fermionic fields use ordinary adjoints and positive Hilbert sums. No four-point bound on these odd fields is needed.

## Selecting complete heavy multiplets

By spatial integration and midpoint Cauchy–Schwarz, each conserved R charge $R^a$ obeys $\langle(R^a)^2\rangle_s=O_N(s^{-6})$. The current density has a bounded physical midpoint norm, the volume is $2\pi^2 s^{-3}$ and the charge is conserved. Consequently the length of the highest weight of the R representation of a Gibbs state divided by $H_s$ tends to zero in probability, by its positive quadratic Casimir.

Modulo all translations, each supermultiplet is spanned by products of distinct raising supercharges applied to its bottom. There are sixteen charges, each of energy $1/2$, since their anticommutators are translations or zero. This follows just by reordering in the positive-energy algebra and holds even on quotient modules. Conformal primaries represent this quotient by orthogonal projection. Their energy and spin and R labels therefore differ from the bottom labels by bounded amounts. Ordinary translations change the spin by at most one at each step, preserve R and have level $o(H_s)$ in Gibbs probability by [the primary argument](primary.md). Together with [spin (1)](spin.md), these facts show that the projection $P$ onto the complete supermultiplets of (1) has Gibbs probability tending to one. They also hold for some auxiliary width $\eta_s\downarrow0$ sufficiently slowly at this fixed rank, by choosing successive constant widths on successive intervals of $s$. We use the shrinking subset first and remove this choice at the end.

Every conformal primary in the selected modules satisfies the energy and spin bounds of [primary (1)](primary.md), with fixed margins independent of the auxiliary width for small $s$. The proof there works verbatim with this smaller projection $P$. Indeed it only uses convergence to one of the Gibbs probability for (4), full conformal modules and the two uniform energy and spin margins for (5). Write $L$ for the projection onto all conformal primaries in the selection. For $|g|\le1$ let $Y_F(g)$ be [primary (6)](primary.md) using this $P$. The conclusions needed are
$$
 \begin{aligned}
  \|L Y_F(g)\|_{\rm HS}+\|Y_F(g)L\|_{\rm HS}&=O_N(s^2),\\
  A_g=(1-q)^{-2} L Y_{O_s}(g)L,\qquad
  \|A_g\|_{\rm HS}^2&=\int e^{-\sigma\omega}|g(\omega)|^2\,d\mu_s+o(1).
 \end{aligned}
 \tag{3}
$$
The first estimate holds for the additional fields specified above by [primary (9)](primary.md) and adjunction. Its proof needs only the two-point derivative bounds. The $o(1)$ on the second line is uniform over the tests.

## The finite fermionic space

Write the sixteen raising supercharges as $Q_I$ and their radial adjoints as $S_I$. Normalize the leading term in $\{S_I,Q_J\}$ to be $\delta_{IJ}D$. The remaining terms are fixed linear combinations of rotations and R generators. We use $[K_i,S_I]=0$, $[P_i,Q_I]=0$, $[K_i,Q_I]$ a lowering supercharge combination, $\{S_I,S_J\}$ a lowering translation combination and $\{Q_I,Q_J\}$ a raising translation combination. On $L$ put
$$
 a_I=H_s^{-1/2} L S_I L,\qquad a_I^*=H_s^{-1/2} L Q_I L.
$$
The operator $S_I$ preserves $L$ inside the selection. For each $Q_I$ we have
$$
 \|(P-L)Q_I L\|\le C_N .
 \tag{4}
$$
Indeed $\|S_I L\|+\|Q_I L\|\le C\sqrt{H_s}$ by the anticommutator. On $(P-L)Q_I L$ the sum of squares of the four lowerings is bounded below by $c H_s$ from [the Casimir estimate](primary.md#a-normalized-raising-map-on-a-long-module). Their action on $Q_I L$ is their commutator with $Q_I$, of size $O(\sqrt{H_s})$. This proves (4).

Write $\epsilon_s=\eta_s+H_s^{-1}$. It follows that
$$
 \{a_I,a_J\}=0,\qquad
 \|\{a_I,a_J^*\}-\delta_{IJ}L\|\le C\epsilon_s.
 \tag{5}
$$
The loss from compression is a product of the two errors (4) divided by $H_s$. All the other errors follow from the energy, spin and R windows on $L$. Norms of the finitely many operators $a_I$ are bounded by a universal constant for small $s$.

Let $\mathcal V=\bigwedge^\bullet\mathbb C^{16}$ with its usual orthonormal exterior basis and annihilators $c_I$. Map $\mathcal V\otimes W_s$ to $L\mathcal H$ by sending a wedge monomial and a bottom vector to the matching product of $a_I^*$ acting on that vector. The map is onto by the translation quotient and $[P_i,Q_I]=0$. Its Gram operator is $1+O(\epsilon_s)$ in operator norm. Indeed commute annihilators to the right in each pair of monomials, using (5) and the fact that they kill $W_s$. Each block has error bounded in operator norm by $C\epsilon_s$ independently of the number of bottom vectors. The number of blocks on the exterior factor is fixed. Polar normalization gives a unitary $U$ with
$$
 U^*a_I U=c_I\otimes1+O(\epsilon_s),\qquad
 U^* D U=\tfrac12 n_{\mathcal V}\otimes1+1\otimes D_{W_s}.
 \tag{6}
$$
For the first identity the original map intertwines creation exactly, by the adjoints of the first equality in (5). For the second, the map has the stated definite energy on every basis product and its Gram operator commutes with that energy. The map and its polar normalization are exactly the identity on the zero-occupation copy of $W_s$, orthogonal to the other products since each is in the image of a creation. This argument verifies the full long multiplicity, including if the bottom has small spin. For a fixed sufficiently small $\eta$ the same Gram estimate with $\eta+H_s^{-1}$ ensures invertibility and the exact energy identity.

Consequently $\operatorname{Tr}Pq^D=(1-q)^{-4}(1+\sqrt q)^{16} Z_W(s)$, proving the partition statement in (2). This is where using a positive ordinary trace matters.

## Removing the multiplicity in the two-point sum

Uniformly in $g$,
$$
 \|[a_I,A_g]\|_{\rm HS}+\|[a_I^*,A_g]\|_{\rm HS}=o(1).
 \tag{7}
$$
For example before compression the lowering identity reads
$$
 S_IY_{O_s}(g)-q^{1/4}Y_{O_s}(g)S_I
     =q^{(1-\sigma)/4}s^{-1/2}
               Y_{\sqrt{s}[S_I,O_s]}(g(\,\cdot-s/2)).
$$
The external field is even. There is no graded sign in this commutator. For a raising charge the exponents of $q$ change sign and the test is shifted by $+s/2$. After compression multiply by $(1-q)^{-2}/\sqrt{H_s}$. By (3) the right side costs $O_N((s H_s)^{-1/2})$. The missing intermediate projection terms cost $O_N(H_s^{-1/2})$ by (3), (4) and the invariance under lowering. Finally $|q^{\pm1/4}-1|=O(s)$ and the normalized charges are bounded. This proves (7).

By (6) and (7), $U^*A_gU$ commutes up to $o(1)$ in Hilbert–Schmidt norm with every matrix unit of the exterior factor, since those units are fixed polynomials in $c_I,c_I^*$. In blocks it differs by $o(1)$ from the identity on the exterior factor tensored with its bottom block. For instance commutation with diagonal units kills the off-diagonal blocks to this accuracy and commutation with the other units equates all diagonal blocks. Thus
$$
 \|A_g\|_{\rm HS}^2=2^{16}\|\operatorname{pr}_{W_s} A_g
             \operatorname{pr}_{W_s}\|_{\rm HS}^2+o(1).
$$
The squared norm on the right before the factor is exactly
$$
 \frac{Z_W(s)}{(1-q)^4 Z(s)}
       \int e^{-\sigma\omega}|g(\omega)|^2\,d\pi_s^W .
$$
The first part of (2) and $(1+\sqrt q)^{16}\to 2^{16}$ prove the total variation conclusion for the auxiliary width by indicator tests.

For any fixed small $\eta$, the auxiliary subset is eventually contained in the selection. The additional complete multiplets have vanishing Gibbs probability. Their direct weights on $L$ with the normalization of (3) are also negligible. To see this without estimating a shrinking conditional constant, apply [primary (11)](primary.md) and its second-level removal separately to the two nested full projections and take $g=1$. The two normalized squared norms have the same limit. Their difference is the nonnegative sum over additional pairs. The corresponding bottom sum is a sub-sum with a bounded ratio of normalizations by the partition identity. Thus (2) holds for the fixed window as stated.

## Scope

Equations (1)–(2) isolate exactly the **long–long–BPS** three-point data to be estimated in the ordinary sphere prescription. The shortening conditions of the external multiplet are compatible with the result. They do not determine these heavy matrix elements. The [older homotopy calculation][homotopy] illustrates the independent long-sector coefficient. Neither the dimension of the fermionic factor nor the canonical count controls the phases of the continued test. No rank bound on [#117](../input/problem.md) follows here.

[algebra]: https://arxiv.org/abs/hep-th/0609179
[homotopy]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/supercharge-homotopy.md
