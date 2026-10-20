# The full-source elliptic trace and its complement

Date: 2026-10-20. The complete physical index has an exact trace-class integral-operator representation on the original gauge torus. Two concrete obstructions prevent this representation from immediately controlling the complement of the coherent triangular patch. Its trace norm has a quadratic rate strictly above the basic-sector rate, even after subtracting any operator with the size of that sector. Moreover, directly pulling the cross-kernel onto the actual coupled triangular cycle produces a genuine off-diagonal chiral pole. The pulled kernel is not Hilbert–Schmidt, despite the legality of the physical contour deformation.

These are statements about the physical full-source representation, including the balanced regulator. They neither determine the signed global pressure nor exclude a different operator construction with explicit residue corrections.

## Exact global trace

Let

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta+2i\gamma},\qquad
v=e^{-\beta+\delta/2+3i\gamma},
\qquad tv^2=p^2,
\tag{1}
$$

with $0<\delta<\beta/2$. Write $\Gamma(z)=\Gamma_e(z;p,p)$ and use normalized angular measure $d\nu_N$ on $\mathbb T^N$. Define

$$
\begin{aligned}
\omega_{t,N}(\mathbf x)
&=\prod_{i\ne j}\frac{\Gamma(tx_i/x_j)}{\Gamma(x_i/x_j)},\\
\mathcal K_{v,N}(\mathbf y,\mathbf x)
&=\prod_{i,j=1}^N
\frac{\Gamma(vy_j/x_i)}{\Gamma(tvy_j/x_i)}\\
&=\prod_{i,j=1}^N
\Gamma(vy_j/x_i)\Gamma(vx_i/y_j),\\
c_\delta&=(p;p)_\infty^2\Gamma(t).
\end{aligned}
\tag{2}
$$

The second expression for $\mathcal K_{v,N}$ follows from elliptic reflection and $tv^2=p^2$. Thus it contains both equal chiral flavors exactly.

On $L^2(\mathbb T^N,d\nu_N)$, define the operator

$$
(\mathsf A_{N,\delta}f)(\mathbf y)
=\int_{\mathbb T^N}
a_{N,\delta}(\mathbf y,\mathbf x)f(\mathbf x)\,d\nu_N(\mathbf x),
\qquad
a_{N,\delta}(\mathbf y,\mathbf x)
=\frac{c_\delta^N}{N!}
\mathcal K_{v,N}(\mathbf y,\mathbf x)\omega_{t,N}(\mathbf x).
\tag{3}
$$

Apart from its explicit normalization, this is the unconstrained elliptic Ruijsenaars $Q$-operator. Rains and Rosengren prove commutativity of these kernels in their equation (3.5) and Corollary 3.2; they distinguish that result from Hilbert-space spectral control. Ren and Huang express the index using the same weight and Cauchy kernel in equation (29), and develop a formal elliptic Macdonald expansion. Neither cited result supplies a uniform signed complementary estimate at this benchmark. See [Rains–Rosengren](https://arxiv.org/html/2503.18057v1#S3) and [Ren–Huang](https://arxiv.org/html/2604.00924v1#S3).

The kernel pole condition on the original torus is satisfied:

$$
\left|\frac{p^2}{t}\right|=|v|^2<|v|<1.
\tag{4}
$$

For each fixed $N$ and positive $\delta$, the kernel in (3) is smooth on $\mathbb T^N\times\mathbb T^N$. The scalar weight poles remain off the torus, and its coincidence factors are zeros rather than poles. Smoothness on this compact product implies trace class: its Fourier matrix has absolutely summable entries after taking sufficiently many derivatives. In particular, its trace is the integral of its diagonal.

On that diagonal,

$$
\mathcal K_{v,N}(\mathbf x,\mathbf x)
=\Gamma(v)^{2N}
\prod_{i<j}\Gamma(vx_i/x_j)^2\Gamma(vx_j/x_i)^2.
\tag{5}
$$

Consequently the exact full $U(N)$ index is

$$
\boxed{
I_N^U(\delta)=\operatorname{Tr}\mathsf A_{N,\delta}
=\frac{[(p;p)_\infty^2\Gamma(t)\Gamma(v)^2]^N}{N!}
\int_{\mathbb T^N}\prod_{i<j}W_\delta(x_i/x_j)\,d\nu_N,
}
\tag{6}
$$

where

$$
W_\delta(z)=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(vz)^2\Gamma(v/z)^2}
{\Gamma(z)\Gamma(1/z)}.
\tag{7}
$$

No source mode or phase has been dropped. Restricting to symmetric functions does not change the nonzero part of the trace, since the kernel is separately symmetric in its two configurations. The abelian factor relating $I_N^U$ and $I_N^{SU}$ is bounded above and away from zero along $\delta_N=\beta/N^2$, as established in [the modulus bound](finite-beta-modulus-upper.md).

## Trace-norm excess

For the trace norm $\|\cdot\|_1$, the smooth kernel in (3) satisfies

$$
\boxed{
\|\mathsf A_{N,\delta}\|_1
\ge
\int_{\mathbb T^N}|a_{N,\delta}(\mathbf x,\mathbf x)|\,d\nu_N(\mathbf x).
}
\tag{8}
$$

To prove this, let $M_\varphi$ multiply by the measurable phase

$$
\varphi(\mathbf x)=
\frac{\overline{a_{N,\delta}(\mathbf x,\mathbf x)}}
{|a_{N,\delta}(\mathbf x,\mathbf x)|}
\tag{9}
$$

where the diagonal is nonzero, and set $\varphi=1$ at its zeros. The absolutely summable Fourier matrix justifies

$$
\operatorname{Tr}(M_\varphi\mathsf A_{N,\delta})
=\int\varphi(\mathbf x)a_{N,\delta}(\mathbf x,\mathbf x)\,d\nu_N.
$$

Since $\|M_\varphi\|=1$, trace duality proves (8). The right side is exactly the full physical modulus integral on the original gauge torus.

An explicit lower bound for that integral follows from the pole-free uniform arc in [finite-beta-energy.md](finite-beta-energy.md). Let

$$
\rho_a(d\theta)=\frac{\mathbf1_{[-a,a]}(\theta)}{2a}\,d\theta,
\qquad a=\frac12.
\tag{10}
$$

At zero regulator its complete Haar-plus-letter energy is

$$
E_{\rm arc}
=\sum_{m\ge1}
\frac{\operatorname{Re}(f_m(0)-1)}m
\left(\frac{\sin(ma)}{ma}\right)^2,
\qquad
f_m(\delta)
=1-\frac{(1-t^m)(1-v^m)^2}{(1-p^m)^2}.
\tag{11}
$$

The cited full-mode certificate gives

$$
\begin{aligned}
1.36368069504759888967
&<E_{\rm arc}<1.36368069504759888968,\\
P_*&=\frac{3\beta}{2}
=1.216733602792083569\ldots.
\end{aligned}
\tag{12}
$$

For completeness, the energy witness yields an integrated lower bound at the actual regulator, rather than only a pointwise comparison. Place the $N$ angles in boxes of width $2N^{-3}$ centered at the midpoint quantiles

$$
\theta_j^{(0)}=-a+\frac{(2j-1)a}{N},
\qquad j=1,\ldots,N.
\tag{13}
$$

All scalar pair differences stay below $2a+2N^{-3}<2\gamma$ for sufficiently large $N$. The scalar logarithm and complete regular source therefore converge uniformly on these boxes as $\delta_N\to0$. Their regulator change contributes $O(\delta_NN^2)=O(1)$ to the logarithm. The Haar coincidence logarithm has the usual quantile-sum error $O(N\log N)$; perturbing the quantiles by $N^{-3}$ changes only this subquadratic error. The box volume, Weyl factorial and diagonal fugacity factor also have logarithm $O(N\log N)$. Hence

$$
\int_{\mathbb T^N}|a_{N,\delta_N}(\mathbf x,\mathbf x)|\,d\nu_N
\ge
\exp\!\left[E_{\rm arc}N^2-O(N\log N)\right].
\tag{14}
$$

Combining (8) and (14) proves

$$
\boxed{
\liminf_{N\to\infty}
\frac1{N^2}\log\|\mathsf A_{N,\delta_N}\|_1
\ge E_{\rm arc}>P_*.
}
\tag{15}
$$

This excess survives removing the basic sector at its actual size. More precisely, for every trace-class $\mathsf B_N$ with

$$
\limsup_{N\to\infty}
\frac1{N^2}\log\|\mathsf B_N\|_1\le P_*,
\tag{16}
$$

the reverse triangle inequality gives

$$
\boxed{
\liminf_{N\to\infty}
\frac1{N^2}\log
\|\mathsf A_{N,\delta_N}-\mathsf B_N\|_1
\ge E_{\rm arc}.
}
\tag{17}
$$

For example, let $J_N$ be the actual coherent triangular subcurrent integral in [finite-beta-coherent-lift-patch.md](finite-beta-coherent-lift-patch.md), with the $U(N)$ normalization of (6), and let $\Pi_N$ be any rank-one orthogonal projection. Taking $\mathsf B_N=J_N\Pi_N$ gives

$$
\operatorname{Tr}(\mathsf A_{N,\delta_N}-\mathsf B_N)
=I_N^U(\delta_N)-J_N,
\qquad \|\mathsf B_N\|_1=|J_N|.
\tag{18}
$$

Thus (17) concerns an operator whose trace equals the actual complementary signed integral. This rank-one subtraction encodes the known scalar contribution; it is not claimed to be a spectral projector onto a Bethe state. The same statement applies to the known isolated basic Bethe contribution. In either case, a trace-norm estimate for this complement cannot have a rate below $P_*$. Equations (15)–(18) give no lower bound for the modulus of its trace.

## Transport to the triangular cycle

One might instead transport the kernel to the coupled physical cycle, hoping to isolate the strip and its cap geometrically. The physical cycle is pole-free for (7), but this does not ensure that the cross-kernel $\mathcal K_{v,N}(\mathbf y,\mathbf x)$ is pole-free when $\mathbf x$ and $\mathbf y$ are independent configurations on that cycle.

Use exactly the cycle in [finite-beta-triangular-lift-cycle.md](finite-beta-triangular-lift-cycle.md). Its radial profile, with angles in $[-\gamma,9\gamma]$, is

$$
h(\theta)=
\begin{cases}
(\beta/\gamma)\theta,&-\gamma\le\theta\le\gamma,\\
\beta-\dfrac{\beta}{4\gamma}(\theta-\gamma),
&\gamma\le\theta\le9\gamma.
\end{cases}
\tag{19}
$$

The coupled heights are

$$
u_j(\boldsymbol\theta)
=\min_i\{h(\theta_i)+d_{ij}(\boldsymbol\theta)\},
\qquad
F_j(\boldsymbol\theta)=e^{u_j(\boldsymbol\theta)+i\theta_j},
\tag{20}
$$

where $d_{ij}$ is the shortest directed path cost constructed from

$$
c_{ij}=
\min_\ell\left\{
\frac{\lambda_\ell}{2}
+C\,d_{\mathbb T}(\theta_j-\theta_i,-\phi_\ell)
\right\},
\quad
(\lambda_\ell,\phi_\ell)
\in
\left\{
(\delta,2\gamma),
(\beta-\delta/2,3\gamma),
(\beta+\delta,\gamma),
(2\beta-\delta/2,2\gamma)
\right\}.
\tag{21}
$$

Take $C\ge\max\{2\beta/\gamma,2\beta\}$, as in that construction. The map $F$ agrees with the product strip on $[-\gamma,\gamma]^N$. On each smooth branch, write

$$
J_F(\boldsymbol\theta)
=\det(I-iD\mathbf u(\boldsymbol\theta))
\tag{22}
$$

for its logarithmic differential Jacobian.

The direct transported kernel would be

$$
\widetilde a_{N,\delta}(\boldsymbol\eta,\boldsymbol\theta)
=\frac{c_\delta^N}{N!}
\mathcal K_{v,N}(F(\boldsymbol\eta),F(\boldsymbol\theta))
\omega_{t,N}(F(\boldsymbol\theta))
J_F(\boldsymbol\theta).
\tag{23}
$$

Its diagonal is the pullback of the original physical top form, wherever the branch is smooth. The following construction shows that its off-diagonal square integral diverges for every $N\ge2$ along the balanced regulator.

## Explicit cross-pole

For this construction take $0<\delta\le\beta/4$, which includes every $\delta_N=\beta/N^2$ with $N\ge2$. Put $b=\beta/(4\gamma)$ and choose

$$
d=\frac{\delta}{8(C+b)},\qquad
\eta_1=\gamma-\frac{\gamma\delta}{2\beta}.
\tag{24}
$$

Take the output configuration entirely in the strip, with its other angles generic. Then

$$
y_1=F_1(\boldsymbol\eta)
=e^{\beta-\delta/2+i\eta_1}.
\tag{25}
$$

For the input configuration choose two labels $i\ne j$ and set

$$
\theta_j=4\gamma-\frac{\gamma\delta}{2\beta},
\qquad
\theta_i=\theta_j+3\gamma-d.
\tag{26}
$$

Both are in the interior of the descending cap. Their profile heights are

$$
h(\theta_j)=\frac{\beta}{4}+\frac{\delta}{8},
\qquad
h(\theta_i)=-\frac{\beta}{2}+\frac{\delta}{8}+bd.
\tag{27}
$$

The selected edge $i\to j$ is the $v$ edge, at angular displacement $-3\gamma+d$, and has cost

$$
c_{ij}=\frac{\beta-\delta/2}{2}+Cd.
\tag{28}
$$

The other pole phases are separated from this displacement by nearly $\gamma$ or more, so the $v$ edge is the unique minimizing family. Combining (24), (27) and (28) gives

$$
h(\theta_i)+c_{ij}
=-\frac{\delta}{8}+(C+b)d=0.
\tag{29}
$$

For $N=2$, the reverse edge cannot lower $h(\theta_i)$, and the empty path at $j$ is more expensive than (29). Therefore $u_i=h(\theta_i)$ and $u_j=0$.

For $N>2$, place the remaining input angles at distinct points $\theta_k=\theta_i-s_k$, with $s_k>0$ sufficiently small. Then $h(\theta_k)=h(\theta_i)+bs_k$, while their direct $v$ costs to $j$ exceed $c_{ij}$ by $Cs_k$. Edges within this cap cluster have costs bounded below by a fixed positive multiple of $\beta$, and their height differences can be made arbitrarily small. The tentative heights

$$
u_j=0,\qquad u_k=h(\theta_k)\quad(k\ne j)
\tag{30}
$$

therefore satisfy every edge inequality. The empty paths and the path $i\to j$ attain these heights, proving (30) for the shortest-path construction. Choosing the $s_k$ generically keeps all input coordinates distinct and all unrelated cross-factors finite and nonzero.

Equations (25)–(30) imply

$$
\boxed{
x_j=F_j(\boldsymbol\theta)=e^{i\theta_j}=v y_1.
}
\tag{31}
$$

Thus the cross-kernel contains the genuine pole

$$
\Gamma(vy_1/x_j)=\Gamma(1).
\tag{32}
$$

It is not canceled by its denominator: in the quotient form of (2), the corresponding denominator is $\Gamma(t)$, which is finite and nonzero. Equivalently, the reflected companion is $\Gamma(v^2)=1/\Gamma(t)$. The other fixed cross-factors involving $x_i$ and $y_1$ are also regular: $|vy_1/x_i|$ lies strictly between $1$ and $e^\beta$, while $|vx_i/y_1|$ lies strictly between $e^{-3\beta}$ and $e^{-2\beta}$, so neither meets an elliptic gamma divisor. The fixed pair in $\omega_{t,N}$ is regular for the same modulus separation. The remaining input and output angles can be chosen generically so that no other factor vanishes or has a pole. In particular, $\omega_{t,N}(\mathbf x)\ne0$.

This configuration lies on a smooth branch of (20). The distance in (28) is $d>0$, the minimizing predecessor is unique, and all other relevant inequalities can be made strict. On this branch, varying $\theta_j$ while holding the other input angles fixed gives

$$
\frac{\partial u_j}{\partial\theta_j}=C.
\tag{33}
$$

The other input heights follow the descending cap with derivative $-b$. After ordering $j$ last, the Jacobian is triangular, so

$$
J_F=(1-iC)(1+ib)^{N-1}\ne0.
\tag{34}
$$

Finally, vary $\eta_1$ within the strip and $\theta_j$ within this input branch. The linearization of the pole argument is

$$
d\log(vy_1/x_j)
=\left(\frac{\beta}{\gamma}+i\right)d\eta_1
-(C+i)d\theta_j.
\tag{35}
$$

As a real map to $\mathbb C$, its determinant is $C-\beta/\gamma>0$. The pole is therefore transverse in these two real variables. The pole of $\Gamma(z;p,p)$ at $z=1$ is simple, with nonzero residue. All other factors in (23) are locally nonzero and finite. In local transverse coordinates $(s_1,s_2)$, its squared modulus is consequently comparable to

$$
\frac{1}{s_1^2+s_2^2}.
\tag{36}
$$

This is not locally integrable in two dimensions. Hence

$$
\boxed{
\widetilde a_{N,\delta}\notin
L^2(\mathbb T^N\times\mathbb T^N),
\qquad N\ge2,\quad 0<\delta\le\beta/4.
}
\tag{37}
$$

In particular, the integral operator with the directly pulled kernel cannot be Hilbert–Schmidt or trace class on the parameter torus. This includes $\delta=\beta/N^2$ and the polynomially growing choices of $C_N$ used for geometric clearance. The local neighborhoods may shrink with $N$, but the square integral is already infinite at each fixed rank.

## Consequence

The original-torus trace (6) is a valid global signed representation with every physical mode retained. On that representation, (17) prevents a trace-norm bound that suppresses the complement below the coherent or basic-sector rate. Moving the same cross-kernel to the legal triangular/cap contour does not remedy that problem: (31)–(37) exhibit a new obstruction that is invisible on the physical diagonal.

A usable contour-adapted operator would have to specify how its off-diagonal chiral poles are crossed, subtracted or incorporated into a different domain. The original contour homotopy alone supplies none of those extra kernel terms. These findings leave open a genuinely signed spectral or residue regrouping, but rule out both the unmodified trace-norm comparison and the direct transport of this elliptic kernel as a completion of the triangular-patch argument.
