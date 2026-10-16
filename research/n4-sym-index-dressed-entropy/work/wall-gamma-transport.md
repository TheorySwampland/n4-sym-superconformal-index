# Light-gamma transport obstruction

Date: 2026-10-17. A periodic change of variables that removes the wall model's linear-times-periodic correction must conjugate the full hyperbolic shift multiplier. That multiplier has a simple critical point at distance $O(N^{-1})$ from the light-gamma divisor. Its critical value is an exact obstruction to a generic holomorphic transport on a fixed Fourier annulus. The same point appears when the gamma logarithmic derivative is included in the transport equation, and its reciprocal loses the rank-uniform derivative estimate needed by the central-clump argument.

This is a theorem about a specified periodic transport of the $U(n)$ density, with $n=N-1$. It does not exclude a trace-preserving transport: on the trace hyperplane the multiplier equation has an additional common gauge function, which can remove the componentwise first-order obstruction. The precise trace equation is recorded below. No estimate for the full elliptic wall integral is obtained here.

The subsequent [wall-transport.md](wall-transport.md) uses a common mass derivative, rather than fixed-mass periodic conjugacy, to prove an all-orders upper bound for the specified completed core. That construction is compatible with the obstruction proved here and does not yet give the compact elliptic comparison.

## Full multiplier

Use the notation and contour convention of [wall-duality.md](wall-duality.md). For equal light masses, put

$$
K=N-\frac32,\qquad a=e^{-2\pi\mu},\qquad
w_L(x)=e^{-\pi iKx^2-\pi iLx}\Gamma_h(x+\mu;i,i)^3,
$$

$$
\mathcal W(x)=D_n(x)^2\prod_{j=1}^n w_L(x_j),\qquad
z_j=e^{2\pi x_j}.
$$

The hyperbolic-gamma shift relation gives

$$
\frac{w_L(x+i)}{w_L(x)}=C_NP_N(z),\qquad
P_N(z)=z^{N-3}(z-a)^3,
\tag{1}
$$

where $C_N=(-1)^{N+1}e^{\pi(L+3\mu)}$. The squared Vandermonde is periodic under each shift $x_j\mapsto x_j+i$, so it does not change this multiplier. The gamma convention and its shift are fixed in wall-duality.md, using [Benini–Closset–Cremonesi, appendix A](https://arxiv.org/abs/1108.5373).

Consider a deformation

$$
R_\epsilon(x)=\epsilon\left[A(z)+\sum_jx_jB_j(z)\right],
\tag{2}
$$

with periodic holomorphic $A,B_j$, and a periodic change of variables

$$
T_{\epsilon,j}(x)=x_j+v_{\epsilon,j}(z),\qquad
Z_{\epsilon,j}=z_j e^{2\pi v_{\epsilon,j}(z)},\qquad T_0(x)=x.
\tag{3}
$$

Suppose the transformed density differs from $\mathcal W(x)e^{R_\epsilon(x)}$ only by a periodic meromorphic factor. The Jacobian of (3) is periodic, and $T_\epsilon(x+ie_j)=T_\epsilon(x)+ie_j$. Comparing the multipliers of the two densities therefore forces

$$
\boxed{
P_N(Z_{\epsilon,j}(z))
=P_N(z_j)e^{i\epsilon B_j(z)}.
}
\tag{4}
$$

This necessary condition does not depend on the chosen periodic remainder, on the Jacobian, or on any manipulation of the Vandermonde. Reversing the direction of the transport changes the sign convention for $B$ and leaves the obstruction unchanged.

## Critical-value condition

For $N\ge4$, the nonzero simple critical point of $P_N$ away from its zero divisor is

$$
z_c=a\left(1-\frac3N\right),\qquad
P_N(z_c)=-\frac{27a^N}{N^3}\left(1-\frac3N\right)^{N-3}\ne0,
\tag{5}
$$

and

$$
\frac{P_N''(z_c)}{P_N(z_c)}
=-\frac{N^3}{3a^2(N-3)}.
\tag{6}
$$

The same critical value produces the double-node condition in wall-duality.md. Here its role is different: holomorphic reparametrization preserves a function's critical values.

Fix all variables other than $z_j$ as parameters. If $Z_{\epsilon,j}$ is close to the identity and biholomorphic in a neighborhood of $z_c$, then the unique nearby critical point of

$$
H_\epsilon(z_j)=P_N(z_j)e^{i\epsilon B_j(z)}
$$

must have critical value exactly $P_N(z_c)$. Indeed, by (4), that critical point is mapped to $z_c$, and $\partial_{z_j}Z_{\epsilon,j}\ne0$. This is a necessary condition for an actual small transport, not merely for a formal power series in $\epsilon$.

In particular, differentiating (4) at $\epsilon=0$ gives

$$
2\pi D_N(z_j)\dot v_j(z)=iB_j(z),\qquad
D_N(z)=\frac{zP_N'(z)}{P_N(z)}
=N+\frac{3a}{z-a}
=\frac{N(z-z_c)}{z-a}.
\tag{7}
$$

Thus a holomorphic perturbative transport on a domain containing $z_j=z_c$ requires

$$
\boxed{B_j(z_c,z_{\ne j})=0\quad\text{identically in }z_{\ne j}.}
\tag{8}
$$

Even (8) is only the first compatibility condition for the straight deformation (2). In one variable, if $B(z_c)=0$, the perturbed critical point and value obey

$$
c_\epsilon=z_c-i\epsilon\frac{P_N(z_c)}{P_N''(z_c)}B'(z_c)+O(\epsilon^2),
$$

$$
H_\epsilon(c_\epsilon)
=P_N(z_c)
+\frac{\epsilon^2}{2}\frac{P_N(z_c)^2}{P_N''(z_c)}B'(z_c)^2
+O(\epsilon^3).
\tag{9}
$$

Therefore an analytic family of such conjugacies for a fixed $B$ also requires $B'(z_c)=0$. Conversely, if $B$ vanishes to order at least two at $z_c$, the local critical point and critical value remain fixed, and the holomorphic Morse lemma gives a local conjugacy close to the identity. This converse is local; it does not give a global annular transport or a norm estimate.

A scalar renormalization of $C_N$, equivalently an FI renormalization, can adjust one scalar critical value. It cannot remove the dependence of $B_j(z_c,z_{\ne j})$ on the other coordinates in an unconstrained $U(n)$ transport. For example,

$$
B_j(z)=\eta\sum_{k\ne j}\left(\frac{z_j}{z_k}-\frac{z_k}{z_j}\right)
\tag{10}
$$

is permutation covariant, obeys $\sum_jB_j=0$, and has size $O(N|\eta|)$ on every fixed product annulus. Nevertheless $B_j(z_c,z_{\ne j})$ is not constant in the other variables. For every sufficiently small nonzero deformation parameter, this is a counterexample to a general $U(n)$ periodic-transport theorem based only on Fourier smallness and covariance, even if a constant FI shift is allowed. It is not a counterexample on the trace hyperplane.

## Gamma derivative gives the same divisor

The exact round-sphere logarithmic derivative, in the convention of wall-duality.md, is

$$
\frac d{dx}\log\Gamma_h(x+\mu;i,i)
=-i\pi(x+\mu-i)\coth\pi(x+\mu).
\tag{11}
$$

Since $\coth\pi(x+\mu)=(z+a)/(z-a)$, the coefficient multiplying $x$ in the full one-body logarithmic derivative is

$$
\frac d{dx}\log w_L(x)
=-2\pi iD_N(z)x
-\pi iL-3\pi i(\mu-i)\frac{z+a}{z-a}.
\tag{12}
$$

The derivative of the Vandermonde and the divergence of a periodic vector field are periodic. Consequently they cannot change the linear-times-periodic coefficient in the first-order transport equation. Including the gamma derivative replaces the Gaussian coefficient $K$ by $D_N(z)$ and gives precisely (7); it does not remove the critical divisor.

Adding a periodic correction to the logarithm cannot repair (4), because a periodic factor has trivial shift multiplier. Weighted difference identities can instead change an integral without conjugating its density; the present critical-value criterion does not exclude such identities. More general nonperiodic primitives or cut domains are also not ruled out, but they need their own contour and signed-norm analysis.

## Loss of a uniform Fourier derivative bound

Take $\mu=ir$, $0<r<1$, so $|a|=1$. For every fixed annulus containing the unit circle, $z_c$ lies inside it for all sufficiently large $N$. In the $x$ coordinate its lifts are

$$
x_c=-\mu+\frac1{2\pi}\log\left(1-\frac3N\right)+ik,
\qquad k\in\mathbb Z.
\tag{13}
$$

Their real distance from the gamma divisor is $3/(2\pi N)+O(N^{-2})$. Thus the obstruction is present in every fixed strip $|\operatorname{Re}x|<M$ used for periodic Fourier control, even though an individual tilted contour may avoid these points.

There is a quantitative distinction between small displacement and small derivative. On $|z|=1$,

$$
\frac1{D_N(z)}
=\frac1N-\frac{3a}{N^2}\sum_{k\ge0}z_c^kz^{-k-1}.
\tag{14}
$$

The unweighted sum of absolute Laurent coefficients is exactly $2/N$. But the first-degree weighted sum of its nonconstant part is

$$
\frac3{N^2}\sum_{k\ge0}(k+1)\left(1-\frac3N\right)^k=\frac13.
\tag{15}
$$

For any fixed positive integer $p$, the corresponding $p$th-degree weighted sum is asymptotic to $p!N^{p-1}/3^p$. A generic forcing with size $B=O(N\varepsilon_\beta)$ can therefore produce a displacement of size $O(\varepsilon_\beta)$ but a first Fourier derivative of size $O(N\varepsilon_\beta)$. Moreover its fixed-width analytic Fourier norm is infinite unless the critical pole cancels. The rank-uniform Jacobian estimate in the central-clump Gaussian transport does not follow from displacement smallness in this model.

The singular part is proportional to $B_j(z_c,z_{\ne j})$. Divisibility as in (8) removes this particular loss. These estimates therefore identify the missing compatibility condition rather than proving a derivative blowup for every physical deformation.

## Trace gauge

On $\sum_jx_j=0$, the shifts preserving the hyperplane are $x\mapsto x+i(e_j-e_k)$. The common component of $B$ is invisible because $x\cdot(B+\lambda\mathbf1)=x\cdot B$. For a periodic, trace-preserving transport, comparison of these multipliers yields the weaker condition

$$
\boxed{
P_N(Z_j)=P_N(z_j)e^{i\epsilon B_j(z)}e^{\Lambda_\epsilon(z)},
\qquad \prod_jZ_j=\prod_jz_j,
}
\tag{16}
$$

with one common function $\Lambda_\epsilon$. At first order this becomes

$$
2\pi D_N(z_j)\dot v_j=iB_j+\dot\Lambda,\qquad
\sum_j\dot v_j=0.
\tag{17}
$$

Where the displayed denominators are nonzero, it gives

$$
\dot\Lambda=-i\frac{\sum_jB_j/D_N(z_j)}{\sum_j1/D_N(z_j)}.
\tag{18}
$$

This freedom matters for the actual pair structure. If

$$
B_j=-i\sum_{m\ge1}b_m
\left(z_j^{-m}P_m-z_j^mP_{-m}\right),\qquad
P_m=\sum_kz_k^m,
$$

then the common function

$$
\lambda(z)=i\sum_{m\ge1}b_m
\left(z_c^{-m}P_m-z_c^mP_{-m}\right)
\tag{19}
$$

makes every $B_j+\lambda$ vanish on $z_j=z_c$. Componentwise division by $D_N$ is then regular. The resulting vector field need not have zero sum; enforcing the second condition in (17) is an additional problem. At finite deformation the common function must also satisfy the nonlinear critical-value compatibility encoded in (16), not only its first-order componentwise divisibility.

Accordingly, the obstruction proved above settles the direct unconstrained periodic-conjugacy route and explains why inserting the gamma derivative does not automatically restore the central Gaussian argument. It leaves the trace-gauged system (16), more general nonperiodic transports, and exact insertion identities open. None of these alternatives receives an $\exp[O(N)]$ signed-norm bound from the present calculation.
