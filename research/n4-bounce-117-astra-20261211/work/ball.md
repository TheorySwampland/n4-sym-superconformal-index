# Order-two sewing with a local insertion

## Purpose

A trace-norm bound on the whole conformal cycle can lose the thermal normalization, as in [sewing](sewing.md). Here there is a different normalization that is exact, including at nonzero coupling. For a split pair the second sandwiched Rényi mutual information is the logarithm of a Hilbert–Schmidt norm squared. For a conformal pair the corresponding reduced density operator is precisely the sphere Gibbs operator. Inserting a bounded field-algebra element in the intervening region still allows division by the same partition function with norm one. The two-point source in [#117](../input/problem.md) is local and unbounded, and its continued branch requires an extra estimate.

The first identity is an operator-algebraic argument for the order-two case of the sewing relation studied by [Jia, 2611.34922v1](https://arxiv.org/abs/2611.34922v1). That paper uses a density matrix construction and notes the issue of a type III derivation. We use [Buchholz–D'Antoni–Longo, math-ph/0603083v2](https://arxiv.org/abs/math-ph/0603083v2), §§3.1, 5, and the two-region factorization also used by [Ceyhan–Faulkner, 2510.24042v1](https://arxiv.org/abs/2510.24042v1). This proof makes no claim for orders above two. The split net, geometric modular action and field identifications below have separate roles. They are not additional hypotheses imposed on the Atlas question.

## Standard inclusion

Let $\mathcal A\subset\mathcal M$ act on $\mathscr H$ with common cyclic and separating vacuum $\Omega$, and let $\mathcal B=\mathcal M'$. Assume multiplication identifies $\mathcal A\bar\otimes\mathcal B$ normally with $\mathcal A\vee\mathcal B$ (split). Let $\omega$ be the vacuum state on this product and $\sigma=\omega_{\mathcal A}\otimes\omega_{\mathcal B}$. Write
$$
i_{\mathcal P}(x)=\Delta_{\mathcal P}^{1/4}x\Omega,\qquad
T=\overline{\Delta_{\mathcal M}^{1/4}\Delta_{\mathcal A}^{-1/4}} .
$$
Here $i$ uses the vacuum standard form of each individual algebra. We take the inner product linear in its second entry. The map $T$ is the canonical contraction, $Ti_{\mathcal A}(a)=i_{\mathcal M}(a)$. For any normal state $\varphi$ with faithful normal reference $\sigma$ use the order-two identity
$$
e^{\widetilde D_2(\varphi\Vert\sigma)}
=\sup_{x\ne0}\frac{|\varphi(x)|^2}{\|i_\sigma(x)\|^2}.
\tag{1}
$$
Indeed $i_\sigma(x)$ corresponds to $h_\sigma^{1/4} x h_\sigma^{1/4}$ in Haagerup $L_2$. A continuous functional on this dense range has the form $\operatorname{Tr}(k\,i_\sigma(x))$ with $k\in L_2$, equivalently $h_\varphi=h_\sigma^{1/4}kh_\sigma^{1/4}$. The norm squared $\|k\|_2^2$ is the exponential in (1), and failure of continuity means infinity. See [Jenčová, 1609.08462v4](https://arxiv.org/abs/1609.08462v4) on the Kosaki realization. This uses the symmetric embedding even when no local density matrix exists.

For $a\in\mathcal A,b\in\mathcal B$ we have
$$
\omega(ab)=
\langle Ti_{\mathcal A}(a^*), i_{\mathcal B}(b)\rangle,
\qquad i_{\mathcal A}(a^*)=J_{\mathcal A}i_{\mathcal A}(a).
\tag{2}
$$
This follows by moving the quarter powers against one another, using $\Delta_{\mathcal B}=\Delta_{\mathcal M}^{-1}$. In the product standard form the symmetric embedding of $a\otimes b$ is $i_{\mathcal A}(a)\otimes i_{\mathcal B}(b)$. The norm of the functional (2) on the Hilbert tensor product is $\|T\|_2$ in the Hilbert–Schmidt convention. In fact its coordinates on an orthonormal product basis are matrix entries of $T$ with the first basis conjugated by $J_{\mathcal A}$. If $T$ is Hilbert–Schmidt, the resulting vector gives a normal functional on the entire von Neumann tensor product by the sandwich formula above and agrees on simple tensors. Conversely any continuous extension has precisely those coordinates. Thus, allowing infinity,
$$
\boxed{\displaystyle e^{\widetilde D_2(\omega\Vert\sigma)}=\operatorname{Tr}TT^*.}
\tag{3}
$$

For concentric causal diamonds of radii $\xi$ and $1$, $0<\xi<1$, the conformal time-axis subgroup gives
$$
TT^*=\exp[-2s D],\qquad s=-\log\xi .
\tag{4}
$$
Here $D$ is the compact conformal Hamiltonian for the unit outer diamond, conjugate to radial energy. This is the symmetric-interval formula of Buchholz–D'Antoni–Longo on the time-axis Möbius group, applied with geometric vacuum modular flow. In particular (3) is $Z(2s)$ with vacuum energy zero. For the ordinary Gibbs ensemble with fermions one must use the full Hilbert space and the actual commutant in (2), with twisted duality if needed. Replacing it by the vacuum sector of an even subnet alone would change the trace.

## An insertion in the collar

Suppose $T$ is Hilbert–Schmidt, put $Z=\operatorname{Tr}TT^*$, and take $x\in\mathcal E=\mathcal M\cap\mathcal A'$. On the dense input $i_{\mathcal A}(a)$ set
$$
W(x)i_{\mathcal A}(a)=i_{\mathcal M}(x a).
$$
Then this extends uniquely to a Hilbert–Schmidt operator, with
$$
\boxed{\displaystyle \|W(x)\|_2\le\sqrt Z\,\|x\|,\qquad
\chi(x)=Z^{-1}\operatorname{Tr}(T^*W(x))\ \text{a normal state on }\mathcal E.}
\tag{5}
$$
This estimate concerns arbitrary bounded insertions and retains the normalization. It uses no trace of an individual local type III algebra.

Here is a standard-form proof. Put $\mathcal P=\mathcal A\bar\otimes\mathcal B$. For $x\in\mathcal E$, $\|x\|\le1$, the functional $\omega_x(y)=\langle\Omega,xy\Omega\rangle$ on $\mathcal P$ has density
$$
h_{\omega_x}=h_\omega^{1/2} c_x h_\omega^{1/2}
$$
for a contraction $c_x\in\mathcal P$, positive if $x$ is positive. Indeed, compress $x$ to the closed span of $\mathcal P\Omega$. It commutes there with the GNS action of $\mathcal P$. The isometry $y\Omega\mapsto y h_\omega^{1/2}$ identifies that space with $L_2(\mathcal P)s(\omega)$, where $s(\omega)$ is the support projection. The compressed operator is right multiplication by a contraction in $s(\omega)\mathcal P s(\omega)$, which proves the formula.

Write $k_1$ for the positive order-two vector in (1) representing $\omega$. The polar decomposition $k_1^{1/2}h_\sigma^{1/4}=u h_\omega^{1/2}$ gives
$$
k_x=k_1^{1/2}u c_x u^* k_1^{1/2},\qquad
h_{\omega_x}=h_\sigma^{1/4} k_x h_\sigma^{1/4}.
$$
Hölder gives $\|k_x\|_2\le\|k_1\|_2$. Moreover
$$
\omega_{x^*}(ab)=
\langle i_{\mathcal M}(xa^*),i_{\mathcal B}(b)\rangle .
$$
With the conjugation in (2), the coordinate matrix of $k_x$ is therefore the matrix of $W(x)$ up to a fixed transpose or conjugate-space identification. Equivalently, $k_x$ represents $\omega_{x^*}$ by the inner product with $k_x$ in the first entry. Parseval and positivity of inner products of cone vectors give (5), including $\chi(1)=1$. Normality follows by testing against finite sums of embedded simple tensors converging to $k_1$ in $L_2$. The resulting normal functionals of $x$ converge in norm by (5).

If $\mathcal E_0\subset\mathcal E$ is a smaller region and the vacuum on the three algebras has a normal joint product representation, there is a useful further estimate. With reference the three vacuum marginals, denote the exponential of the order-two divergence by $Z_3$. For any Hilbert subspace $V$ of the symmetric $L_2$ of $\mathcal E_0$, restrict the test in (1) to the corresponding dense set of vectors (or use the orthogonal projection onto $V$ when the vector exists). Then
$$
\sup_{i_0(x)\in V,\ x\ne0}
\frac{|\chi(x)|^2}{\|i_0(x)\|^2}
\le \frac{\|(1\otimes P_V) k_{123}\|_2^2}{Z}
\le \frac{Z_3}{Z}.
\tag{6}
$$
Indeed the order-two vector $k_{123}$ contracts against $k_1/Z$ on the first two factors to give the local vector of $\chi$. For fixed $x$ this is precisely the coordinate identity for $W(x)$. If $Z_3$ is infinite, only use the first inequality when the restricted functional exists. For $V=\mathbb C\Omega$ equality holds at the first step with both sides one. It is essential here that the denominator be $Z$, since the numerator includes the correlations already present in the empty cycle.

## Relation to the chosen scalar

There are two distinct uses of the order-two formula.

1. From (2)–(4) the reduced operator of the vector $k_1/\sqrt Z$ on the second Hilbert factor, identified by its $i_{\mathcal B}$ coordinates, is $TT^*/Z$. In fact for any orthonormal basis $e_j$ in the first factor the second-factor vectors are $v_j=TJ_{\mathcal A}e_j$, and $\sum_j |v_j\rangle\langle v_j|=TT^*$. This reconstructs the ordinary canonical state on the **whole** cylinder, before any local flat limit. Acting with the physical probe on that leg gives the usual thermal-domain two-point function wherever the ordered insertion is defined. Formula (5) is instead an estimate for bounded operators commuting with both input algebras. It does not identify an arbitrary operator on the second Hilbert factor with such a bounded collar operator.
2. After taking the prescribed flat limit there is a local use of (1). Let $\varphi$ be a locally normal flat state, let the vacuum restriction to the ball of radius $R$ be $\sigma_R$ and suppose the finite-energy state-operator correspondence at the center is compatible with the modular embedding in the following sense. Normalize time-zero tensor components using reflection and powers of $i$ from Wick rotation. The vectors $i_R(\mathcal O_a(0))$ for a complete orthonormal radial basis of local fields, descendants included, are $R^{-\delta_a}$ times an orthonormal basis after rotating the time axis. The unbounded field tests are to be limits of algebra tests in the embedded norm and in the pairing with $\varphi$. These conditions hold formally by mapping the vacuum quarter-modular rotation to a hemisphere. For center fields the half-rotation maps the center to infinity, so the inner products are precisely the two-point Gram form under inversion. For descendant tests one must differentiate the full inversion, including its conformal factors. We keep the field-domain requirement explicit.

Under the latter conditions and finite divergence, Parseval gives
$$
e^{\widetilde D_2(\varphi\Vert\sigma_R)}
=\sum_a R^{2\delta_a}|\varphi(\mathcal O_a(0))|^2.
\tag{7}
$$
For a homogeneous state, all translation descendants drop out. With $\beta=1$ the remaining sum is the squared norm $F_N(2R)$ of the thermal exterior in [Komargodski §4](https://arxiv.org/abs/2609.31309v3), with spin components taken in the orthonormal convention. Without a field-domain theorem the same Parseval calculation defines the norm of the *restricted radial functional* on finite field combinations. Finiteness of this restricted norm alone does not identify a normal extension to every bounded local test.

More directly, for $r_b/2<R<1/2$ form the subspace $V$ spanned by the vacuum-projected pair components
$$
v_N(t)=\sum_E t^E v_{E,N},\qquad
\|v_{E,N}\|^2=q_{E,N}
$$
from [the vacuum estimate](vacuum.md), with closure in the Hilbert norm. The value of the restricted radial functional on $v_{E,N}$ is $(2R)^E a_{E,N}$, with $a_{0,N}=1$ and zero coefficients at pure descendant energies when there is no contributing primary. This follows term by term from the ordinary OPE and translation invariance. The exact squared norm on $V$ is therefore
$$
\mathcal R_N(R)=
1+\sum_{E>0:\,q_{E,N}>0}\frac{(2R)^{2E}|a_{E,N}|^2}{q_{E,N}}.
\tag{8}
$$
Equal energies must be combined in the numerator. With (7) it is at most $e^{\widetilde D_2}$, but its definition needs no net identification. Consequently
$$
|H_N^\gamma(z_b)-1|
\le C\,[1-(r_b/(2R))^2]^{-6}\sqrt{\mathcal R_N(R)-1}.
$$
For example $2R=r_b e^{1/N}$ loses only $O(N^6)$ in this inequality. The unitary radial phase is inserted at each finite $N$. This sufficient bound still drops inter-energy cancellations. It is the unfiltered projection of the [earlier mixed norm](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/monodromy-operator.md), now with the vacuum factor controlled.

Neither (3) nor (7) bounds (8) polynomially. In particular (3) uses two vacuum regions, while (7) compares the thermal state to the vacuum on one region. The density and ordering conditions in the two calculations cannot be exchanged by identifying their Rényi orders.
