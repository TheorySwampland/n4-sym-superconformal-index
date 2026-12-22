# A vacuum three-region test for an energy bound on entropy

## Result and relation to fusion

In a conformal vacuum representation, a **product** test on three separated regions gives an additive defect in a linear upper bound for the relative entropy of *every* compact-energy vector on a hemisphere. No localization of the vector is needed. Applied to the normalized order-two thermal vector this gives a differential small-radius inequality. The three-region test needs only positive insertions. The Hilbert norm of a state sum is sufficient and can be much larger.

There is an independent, simpler [primary fusion argument for #116][fusion]. It already derives a small-radius inequality assuming thermal OPE for all the tests used there. Here the intermediate result concerns arbitrary states, including states without an OPE assumption. It uses an entropy inequality for operator algebras and the geometric generator of a cap. The two results use different versions of a three-point bound. Neither has that bound uniformly along the sequence of [#117](../input/problem.md).

Use a standard vacuum net with the geometric modular action on round double cones, vacuum cyclic and separating, on the unit Einstein cylinder. Let $D\ge0$ be the compact conformal energy with vacuum energy zero. First take a local net, and use commuting algebras below. For a graded net one can use the even observable net on its vacuum sector for even tests and even vectors. This does not project the ordinary thermal trace to the even sector.

Fix a hemisphere $M$ at time zero of center $n_0\in S^3$. Take three open caps $A_j$ of angular radii $\alpha$, with
$$
 0<\tan\alpha<\sqrt3/2,\qquad
 n_j=\sin\alpha\, n_0+\cos\alpha\,u_j ,
$$
where the $u_j$ are the vertices of an equilateral triangle of unit vectors orthogonal to $n_0$. We use $0<\alpha<\pi/2$. The caps fit inside the hemisphere, tangent to its boundary on the same time slice. They have strictly positive pairwise separation, by $n_i\cdot n_j=\sin^2\alpha-\tfrac12\cos^2\alpha<\cos(2\alpha)$. Use the corresponding open diamonds and denote their von Neumann algebras by the same letters.

For the vacuum $\omega$ write $i_j(x)=h_{\omega_j}^{1/4}x h_{\omega_j}^{1/4}$ in the standard $L_2$ of $A_j$ as in [the two-region argument](ball.md). Set
$$
 \Xi_\alpha=\sup_{0\ne x_j\in (A_j)_+}
 \frac{\omega(x_1 x_2 x_3)}
      {\prod_{j=1}^3\|i_j(x_j)\|_2}\ \ge1 .
 \tag{1}
$$
For instance the exponential of half the sandwiched divergence of order two of the vacuum restriction relative to the product of its three marginals majorizes (1) in a split representation. In (1) we make no split assumption. The numerator is real and nonnegative.

For every unit vector $\psi$ of finite mean compact energy,
$$
 \boxed{\displaystyle
 D_M(\psi\Vert\omega)\ \le\ 6\pi\cot\alpha\,\langle D\rangle_\psi
                         +2\log\Xi_\alpha .}
 \tag{2}
$$
Here and throughout, $D_A$ is Araki relative entropy of the restricted states. The estimate is useful for finite $\Xi_\alpha$. It is not an unqualified assertion of finiteness, or a universal bound without the defect.

For the proof we give details of the variational step since unweighted Hölder or an exponential of the sum of noncommuting logarithms is not the required test.

## A product inequality

Let $A_j\subset M$ be any finite family of pairwise commuting von Neumann subalgebras, and let $\omega$ be faithful normal on $M$. Define $\Xi$ as in (1) with this family. For any normal state $\rho$,
$$
 \sum_j D_{A_j}(\rho\Vert\omega)
 \le 2 D_M(\rho\Vert\omega)+2\log\Xi .
 \tag{3}
$$
This is one direction of a Brascamp–Lieb type inequality, with a stronger product test in place of the exponential test in the [matrix variational duality][BL]. We derive the needed implication including the infinite-algebra case.

It suffices first to consider faithful $\rho$ with finite right side. Let $\xi_\rho$ be its natural vector on $M$, and let $\Delta_{\omega|\rho}$ be the relative modular operator in that representation. On each $A_j$ take a bounded self-adjoint $h_j$ entire analytic for the vacuum modular group of the **individual** algebra. Write $\eta_j$ for the normalized Araki perturbation of $\omega_j$ by $h_j$ and $c_j$ for the mass of the unnormalized perturbation, in the convention $\eta_j=e^{\log\omega_j+h_j}/c_j$ for matrices. Use the cocycles
$$
 U_j(z)=[D\eta_j:D\omega_j]_{-iz/4},\qquad
 U_j(0)=1,\qquad U'_j(0)=(h_j-\log c_j)/4 .
$$
For an analytic perturbation this is a bounded-operator-valued holomorphic function on bounded sets. This follows from the ordered exponential expansion of the perturbation cocycle with translated $h_j$, normally convergent by the factorial denominators. The cocycle identity and unitarity on imaginary $z$ bound its norm uniformly in the vertical strip $0\le\Re z\le1$. These are the usual bounded relative-Hamiltonian formulas of [Araki][Araki]. In density notation $U_j(z)=h_{\eta_j}^{z/4} h_{\omega_j}^{-z/4}$, with products interpreted by the cocycle continuation. In particular
$$
 \| i_j(U_j(1+it)^*U_j(1+it))\|_2=1 .
 \tag{4}
$$
Indeed at $t=0$ the embedded positive operator is $h_{\eta_j}^{1/2}$, by sandwiching the continued cocycle. For $t\ne0$ it is rotated by the modular group of $\omega_j$, an isometry. This calculation may equally use the analytic continuation of $U_j(z)h_{\omega_j}^{z/4}=h_{\eta_j}^{z/4}$ on the common density domain. No inverse local density is separately applied to a test vector.

Consider on this strip
$$
 v(z)=\left(\prod_j U_j(z)\right)
          \Delta_{\omega|\rho}^{z/2}\xi_\rho.
$$
The relative modular vector factor has norm one on each edge and norm at most one in the strip. On $\Re z=0$ all cocycles are unitary. On $\Re z=1$ the vector before the $U_j$ represents $\omega$, since $\Delta_{\omega|\rho}^{1/2}\xi_\rho=\xi_\omega$ and the relative modular imaginary powers implement the modular action of $\omega$ on $M$. The commuting subalgebras, (4) and (1) give squared norm at most $\Xi$ there. Thus $\|v(s)\|^2\le\Xi^s$ for $0<s<1$. Its right derivative at zero gives
$$
 -D_M(\rho\Vert\omega)+\tfrac12\sum_j
       \big(\rho(h_j)-\log c_j\big)\ \le\ \log\Xi .
$$
For this derivative one needs only the scalar derivative of $\langle\xi_\rho,\Delta_{\omega|\rho}^s\xi_\rho\rangle$, strong continuity of the vector and norm differentiability of the local factors. No second moment of a modular Hamiltonian is used.

Take independent suprema using [Petz, Theorem 9][Petz]. Analytic self-adjoint tests suffice by Gaussian smoothing in modular time, bounded strong-* convergence and continuity of the Araki perturbation vector on bounded strong-* sets. The last continuity follows from the ordered perturbation expansion acting on the vacuum. At any strictly interior point of a time simplex it follows by strong-* convergence of the factors, or by the corresponding products with positive powers of the reference density in $L_p$. The simplex norm bound by the product of operator norms gives dominated convergence and a summable bound on the series. This proves (3) for faithful states. For general $\rho$ apply it to $(1-\epsilon)\rho+\epsilon\omega$ and use convexity on the right and lower semicontinuity on the left.

## Passing to an energy estimate

Let $K_C=-\log\Delta_{\Omega,C}$ be the full vacuum modular Hamiltonian for a round diamond $C$. A cap of opening angle $\alpha$ centered at $n$ has
$$
 K_C=\frac{2\pi}{\sin\alpha}(B_n-\cos\alpha\,D),
 \qquad K_M=2\pi B_{n_0},
$$
where $B_n$ is linear in $n$. Indeed the conformal Killing field on the time-zero slice has time component $2\pi(n\cdot x-\cos\alpha)/\sin\alpha$. This follows by stereographic projection of the ball field $\pi(R^2-r^2)/R$ with $R=\tan(\alpha/2)$. The vacuum fixes the additive normalization. Thus exactly
$$
 \sum_j(K_M-K_{A_j})=6\pi\cot\alpha\,D .
 \tag{5}
$$

For smooth unit vectors $\psi=a\Omega$ with $a\in M$, the entropy on $M'$ is finite, since the restricted vector functional there is dominated by $\|a\|^2\omega_{M'}$. For these vectors we use the pure-vector identity
$$
 D_C(\psi\Vert\omega)-D_{C'}(\psi\Vert\omega)=
        \langle K_C\rangle_\psi .
 \tag{6}
$$
The prime is the actual commutant. Here is a justification of finiteness in the use of (6). For $\rho$ the vector functional and $\rho'$ its commutant functional, the cocycle identity gives
$$
 \Delta(\omega_C/\rho')^{it}=
 [D\rho':D\omega_{C'}]_{-t}\,\Delta_{\Omega,C}^{it}.
$$
The first characteristic function in $\psi$ has derivative $-iD_C$ when that entropy is finite. The expectation of the cocycle alone is the corresponding characteristic function for $C'$, by taking the conjugate at negative parameter in the spatial derivative formula. These are the spatial derivative conventions of [Longo, §2.3][Longo]. Nonfaithful supports carry the vector. Smoothness gives the derivative of the difference of these expectations, equal to $-i\langle K_C\rangle_\psi$. Finiteness of either entropy then gives the other and (6). To see the finiteness assertion directly, the positive tail of the logarithm of a relative modular operator in the state vector has finite first moment since its exponential has finite integral. A finite characteristic derivative at zero then gives integrability of the negative tail by averaging the imaginary part on $0<t<T$ with multiplier $2/T^2$. The resulting kernel $2(1-\cos(Tx))/(T^2 x)$ has the sign of $x$, is bounded by $|x|$ and tends to $x$. Apply Fatou to the negative tail. This avoids taking a difference of two infinite entropies.

Apply (6) first to $M$, then to each $A_j$ whose entropy is now finite by monotonicity. Since $M'\subset A_j'$,
$$
 D_{A_j}(\psi\Vert\omega)\ge
 D_M(\psi\Vert\omega)-\langle K_M-K_{A_j}\rangle_\psi .
$$
Sum, use (5), then (3) to obtain (2).

Such local smooth vectors are dense in the form domain of $D$ in form norm. Choose a smaller diamond compactly contained in $M$ and smear its bounded operators with smooth probability densities on the conformal group supported sufficiently near the identity. The smeared operators belong to $M$ and the vectors are group-smooth. For a fixed smearing the map from arbitrary vectors to smoothed vectors is continuous into the graph norm of $D$, by differentiating the smearing. Use cyclicity on the smaller diamond, followed by smooth approximate identities acting on smooth vectors. Smooth vectors are a core here, for instance by the finite-energy core of the usual positive-energy representation. Lower semicontinuity of relative entropy now extends (2).

[fusion]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/88d0dfa62a965d7a83dbfff5098c73639ff7fa62/research/n4-bounce-116-astra-20261211/work/fusion.md
[BL]: https://arxiv.org/abs/1909.02383
[Araki]: https://doi.org/10.2977/prims/1195192744
[Petz]: https://math.bme.hu/~petz/pdf/35variational.pdf
[Longo]: https://arxiv.org/abs/2409.14408

## A two-region byproduct using only the ordinary character

For two caps use the same centers with $u_1=-u_2$ and $0<\alpha<\pi/4$. Take the split representation of $A_1\vee A_2$, with product reference $\sigma=\omega_1\otimes\omega_2$. In the proof of (3) one may use **any** faithful references on the commuting subalgebras, provided the same references define their $i_j$. Take one subalgebra equal to $A_1\vee A_2$, with reference $\sigma$. By (1) of [the ball argument](ball.md) the new test constant is at most $e^{\widetilde D_2(\omega_{12}\Vert\sigma)/2}$. Hence
$$
 D(\rho_{12}\Vert\sigma)
 \le 2D_M(\rho\Vert\omega)+\widetilde D_2(\omega_{12}\Vert\sigma).
$$
Apply this to $\rho=\psi$ on the local smooth core above. The left side is $I_\psi(A_1:A_2)+\sum_{j=1}^2D_{A_j}(\psi\Vert\omega)$ by the product-reference chain rule. The two-cap version of (5) contributes $4\pi\cot\alpha\,D$. It follows that
$$
 \boxed{\displaystyle I_\psi(A_1:A_2)
 \le 4\pi\cot\alpha\,\langle D\rangle_\psi+\log Z(2s),
 \qquad \cosh s=2\cot^2\alpha-1 .}
 \tag{7}
$$
Here the final term uses conformal covariance, the two-region result for concentric nested balls and commutant duality as in [the ball argument](ball.md). Indeed the inversive distance of the two caps is $(\cos^2\alpha-n_1\cdot n_2)/\sin^2\alpha$, equal to $(\xi+\xi^{-1})/2$ after mapping to radius ratio $\xi=e^{-s}$ and taking the outer complement. If only an inclusion into the commutant is used, monotonicity suffices. Lower semicontinuity extends (7) from the core as both the marginal states and their product converge in norm. In (7) the state-independent term uses just the sphere Gibbs trace. The corresponding two-region argument for (2) would have coefficient zero on $D_M$ after the subtraction.

## Application to the thermal exterior

Use radius $R$ in flat units with $\beta=1$. Assume the hypotheses for the full positive realization in [the ball argument, (7)](ball.md), with bounded test vectors dense and with the thermal order-two functional represented by a positive symmetric vector $k_R$. Write
$$
 F(2R)=\|k_R\|^2=e^{L(R)},\qquad
 \psi_R=k_R e^{-L(R)/2}.
$$
Map each ball unitarily to the hemisphere with the compact generator adapted to that ball. In the radial basis assume the actual norm expansion $k_R=\sum_a R^{d_a} b_a |a\rangle$, $b_0=1$, converges up to a fixed $R_0<1/2$. Here $b_a$ are the full one-point coefficients, with descendants included in the basis. These are additional local assumptions. In particular the dimension-ordered scalar OPE alone need not provide a positive vector representing all bounded tests.

The normalization gives $\langle\Omega,\psi_R\rangle=e^{-L(R)/2}$. Both vectors are in the natural cone, so this overlap is the Petz affinity $\operatorname{Tr}(h_\omega^{1/2}h_{\psi_R}^{1/2})$ on $M$. Jensen's inequality in the relative modular spectral measure gives
$$
 L(R)\le D_M(\psi_R\Vert\omega),\qquad
 2\langle D\rangle_{\psi_R}=R L'(R).
$$
For the first relation the affinity is the expectation of $\Delta_{\omega|\psi_R}^{1/2}$ in the natural vector. The second follows from the positive series at $R<R_0$. Thus (2) implies
$$
 \boxed{\displaystyle L(R)\le 3\pi\cot\alpha\,R L'(R)+2\log\Xi_\alpha,\qquad
 L(R)\le 2\log\Xi_\alpha+(R/R_0)^{\tan\alpha/(3\pi)}L(R_0).}
 \tag{8}
$$
For the integrated version use monotonicity of $(L(R)-2\log\Xi_\alpha)R^{-\tan\alpha/(3\pi)}$. This proof requires no thermal two-point expansion of the optimizing fields. For direct calculations with a known absolute vacuum primary sum, [fusion][fusion] can give a better exponent.

For example, $\Xi_\alpha\le C c_N^p$ at one fixed angle and $L(R_0)\le C c_N^q$ give $F(2R)\le C' c_N^{2p}$ for $R=R_0 c_N^{-3\pi q\cot\alpha}$, taking $p,q\ge0$. At positive time separation $R$ the cubic radial test costs a bounded vacuum factor by [the vacuum theorem](vacuum.md). Time positivity therefore bounds
$$
 G_N(1/2)\le G_N(R)\le C'' R^{-6} c_N^p .
$$
The same hypotheses control the ordinary pressure by the stress-tensor term of $F$, with the usual stress normalization proportional to $\sqrt{c_N}$. These implications concern physical quantities. In particular they replace no part of the continued correlator by an unlifted thermal value. Neither of the two size estimates, nor a polynomial bound on the remaining signed phase sum at $r_b$, follows from this argument.
