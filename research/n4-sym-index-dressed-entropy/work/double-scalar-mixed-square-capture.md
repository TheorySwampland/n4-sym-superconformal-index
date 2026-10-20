# Mixed pair square capture

Date: 2026-10-20. For one positive and one negative external root, the two raw Cauchy determinants cancel the residual external pole on any common contour with clearance. The physical opposite-side current need not have that cancellation: two core captures give an explicit rank-two residue current. Its coefficient is a product of three light factors, is uniform when the scalar colors coincide, and exhibits the three composite collision divisors together. This is a local current identity, not a bound for the complete mixed sparse complement.

Use the normalization and period assignment of [double-scalar-mixed-node.md](double-scalar-mixed-node.md), and write

$$
Q=b+b^{-1},\qquad 2\omega=iQ,\qquad
c_b=\mathop{\rm Res}_{z=0}\Psi_b(z),\qquad
q_0=4\pi^2.
\tag{1}
$$

The external vector and every undisplayed modular factor remain in the inherited source or external prefactor. In the physical mixed branch, the two further external light factors are $\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u)$, where $\kappa_t=i(2\Delta_t+\Delta_u-1)/s$ and $\kappa_u=i(\Delta_t+2\Delta_u-1)/s$; they are not included in the three-factor coefficient derived below. In particular, no assertion below removes their possible additional divisors or proves noncancellation after summing every physical sector.

## Common contour zero

For $p=q=1$, put

$$
A=a^+-\lambda_t,\qquad D=a^+-\lambda_u,\qquad
d=A-D=\lambda_u-\lambda_t,\qquad
y=a^+-a^--\lambda_t-\lambda_u.
\tag{2}
$$

The two additive pole pairs are $(A,A-y)$ and $(D,D-y)$. Their multiplicative marks obey

$$
B_2=B_1e^{-2\pi by},\qquad C_2=C_1e^{-2\pi y/b}.
\tag{3}
$$

Let $D_B,D_C$ be the two rectangular Cauchy–Vandermonde determinants before division by their external node Vandermondes. For fixed core coordinates away from the poles,

$$
D_BD_C=(B_2-B_1)(C_2-C_1)\,H_{\det}(y),
\tag{4}
$$

where $H_{\det}$ is holomorphic at zero. The exact difference equations imply

$$
\begin{aligned}
(B_2-B_1)(C_2-C_1)
&=B_1C_1e^{-\pi Qy}v_b(y),\\
\Psi_b(y)D_BD_C
&=B_1C_1\Psi_b(y+2\omega)H_{\det}(y).
\end{aligned}
\tag{5}
$$

Thus the product has a zero of at least first order at $y=0$, generically exactly first order. The same conclusion holds after integration over a fixed common contour with clearance and analytic source: row and column divided differences are legitimate on that contour. It does not hold merely by equating opposite-side boundary values of the moments in [double-scalar-bordered-core.md](double-scalar-bordered-core.md).

## Local current

The four outgoing factors for one core coordinate are

$$
L_y(x)=\Psi_b(x-A)\Psi_b(x-D)
\Psi_b(A-y-x)\Psi_b(D-y-x).
\tag{6}
$$

Consider the displayed block at fixed auxiliary field and fixed FI parameter,

$$
F_n(y)=\frac{\Psi_b(y+2\omega)}{n!}
\int_{\mathcal C^n}V_n(x)\prod_{i=1}^nL_y(x_i)
H_n(x_1,\ldots,x_n;y)\,d^nx,
\tag{7}
$$

where $V_n=\prod_{i<j}v_b(x_i-x_j)$ and $H_n$ is symmetric and holomorphic near the contour deformation and capture loci. It contains the original Gaussian, source field, analytic numerator, and every other retained factor to which this holomorphy hypothesis applies. A meromorphic factor outside that hypothesis must be retained separately; the argument does not silently clear it.

Assume a local interior chart in which $A,D$ lie above the oriented physical contour and $A-y,D-y$ below it. Choose an endpoint-fixed contour $\mathcal C_+$ above all four nearby poles, with fixed clearance. For generic distinct $A,D$, deformation gives a bulk term, two single-capture terms, and a double-capture term. Higher capture terms vanish because there are only two positive simple-pole sites and the pair vector vanishes quadratically when two captured coordinates coincide. The contour convention is

$$
\int_{\mathcal C}=\int_{\mathcal C_+}
+2\pi i\bigl(\mathop{\rm Res}_{A}+\mathop{\rm Res}_{D}\bigr).
\tag{8}
$$

The double-capture contribution is exactly

$$
F_n^{\square}(y)=(2\pi i)^2 K_b(y,d)\,
\frac1{(n-2)!}\int_{\mathcal C_+^{n-2}}
V_{n-2}(x)\prod_{i=1}^{n-2}S_y(x_i)
H_n(A,D,x_1,\ldots,x_{n-2};y)\,d^{n-2}x,
\tag{9}
$$

where

$$
S_y(x)=v_b(x-A)v_b(x-D)L_y(x)
\tag{10}
$$

and

$$
\begin{aligned}
K_b(y,d)={}&c_b^2\Psi_b(y+2\omega)v_b(d)\Psi_b(-y)^2\\
&\times\Psi_b(d)\Psi_b(-d)
\Psi_b(d-y)\Psi_b(-d-y).
\end{aligned}
\tag{11}
$$

For example, the residue of $L_y(x)$ at $A$ is $c_b\Psi_b(d)\Psi_b(-y)\Psi_b(-d-y)$, and the residue at $D$ is $c_b\Psi_b(-d)\Psi_b(-y)\Psi_b(d-y)$. Their mutual vector supplies $v_b(d)$. There are $n(n-1)$ ordered choices of the two captured slots, so the original $1/n!$ gives precisely $1/(n-2)!$ in (9). No extra factor $2$ or $1/2$ remains.

This construction gives the meromorphic continuation of this local current. It does not assert that a global endpoint-fixed contour of the required kind exists throughout the entire external tube.

## Uniform square coefficient

The hyperbolic reflection identity gives the exact formula

$$
v_b(z)\Psi_b(z)\Psi_b(-z)
=\kappa_b e^{\pi iz^2},\qquad
\kappa_b=\exp\left[-\pi i\left(\frac{b^2+b^{-2}}6+\frac12\right)\right]
=-q_0c_b^2.
\tag{12}
$$

Indeed, multiply $\Psi_b(z)\Psi_b(2\omega-z)$ using $\Gamma_h(z)\Gamma_h(2\omega-z)=1$, then use the two difference equations on the second light factor. The last equality follows at $z=0$ from $v_b(z)=q_0z^2+O(z^4)$.

Apply (12) first to $d$ in (11), and then to $y$ after using $\Psi_b(y+2\omega)=e^{-\pi Qy}v_b(y)\Psi_b(y)$. This gives the particularly simple exact coefficient

$$
\boxed{\quad
K_b(y,d)=c_b^2\kappa_b^2
e^{\pi i(d^2+y^2)-\pi Qy}
\Psi_b(-y)\Psi_b(d-y)\Psi_b(-d-y).
\quad}
\tag{13}
$$

There is no division by $d$, $\lambda_t-\lambda_u$, or a node Vandermonde. Equation (13), and hence the full square current (9), extends through $d=0$ wherever the remaining factors have clearance.

The three first-layer divisors are

$$
y=0,\qquad y=d,\qquad y=-d,
\tag{14}
$$

corresponding respectively to additive external separation $\lambda_t+\lambda_u$, $2\lambda_u$, and $2\lambda_t$. In multiplicative physical coordinates these are the composite ratios $tu$, $u^2$, and $t^2$. On the physical exterior approach, if the positive pole normals are $\varepsilon_t,\varepsilon_u>0$, the three displayed light arguments have normals $-(\varepsilon_t+\varepsilon_u)$, $-2\varepsilon_u$, and $-2\varepsilon_t$. The three-factor form therefore retains the physical side of every first-layer pole.

For $d\ne0$ away from its period divisors,

$$
\mathop{\rm Res}_{y=0}K_b(y,d)
=\frac{q_0c_b^5\kappa_b^2e^{2\pi id^2}}{v_b(d)}.
\tag{15}
$$

The bulk term in the common-contour decomposition vanishes at $y=0$; each single capture is finite there. Thus (9) supplies the possible simple pole of the displayed block on this local continuation. Its coefficient can vanish through the inherited signed source, but antisymmetry alone does not make it vanish.

At coincident colors, (13) instead gives

$$
K_b(y,0)=c_b^2\kappa_b^2e^{\pi iy^2-\pi Qy}\Psi_b(-y)^3
=-\frac{q_0^2c_b^9}{y^3}+O(y^{-2}).
\tag{16}
$$

This is also obtained directly from the double pole at $A=D$: the labeled two-coordinate residue is $-2q_0c_b^4\Psi_b(-y)^4$ before multiplying the third factor; its two-slot Weyl normalization divides it by $2$. Only the quadratic vector term contributes, so derivatives of the analytic source do not affect that leading coefficient. The local simultaneous scaling of (13) is

$$
K_b(y,d)\sim\frac{q_0^2c_b^9}{y(d^2-y^2)}.
\tag{17}
$$

The divergent $d^{-2}$ coefficient in (15) is therefore resolved by keeping all three divisors in (13), not by assigning a bounded coefficient to the isolated $tu$ residue. A cubic local pole is consistent with a nonzero analytic physical integrand at fixed positive regulator; this is a statement about the continued boundary current.

## Remaining signed core

At the mixed divisor $y=0$, reflection also gives

$$
\boxed{\quad
S_0(x)=\kappa_b^2
e^{\pi i[(x-A)^2+(x-D)^2]}.
\quad}
\tag{18}
$$

All four outgoing light factors for each remaining core coordinate cancel exactly against its two vector interactions with the captured roots. The residue of (9) at distinct $d$ is consequently an explicitly inherited signed rank-$(n-2)$ core, with the entire multiplier (18), the original source evaluated at the two captured roots, and coefficient (15). If the original Gaussian is $e^{-\pi iMx^2-\pi iLx}$, (18) changes its quadratic coefficient to $M-2$ and adds the linear term $-2\pi i(A+D)x$ together with its displayed constant. This is exact evaluation of the inherited source, not a reconstruction of an independent lower-rank HS source.

For an original physical affine trace $\sum_i x_i=T$, capture on the zero-regulator real chart leaves

$$
\sum_{i=1}^{n-2}x_i=T-A-D.
\tag{19}
$$

When $n>2$ and the remaining section is in an interior trace chart, induced Hausdorff measure contributes the same coarea factor $\sqrt{n/(n-2)}$ as in the one-direction exposure identity. This is a statement about the local residue current on the trace section. At nonzero regulator, $A+D$ need not lie on the physical line; no fixed-FI identity here licenses moving the physical affine trace to a complex section. Passing the residue through the full FI projection or crossing a compact trace face requires its own current and domination argument. At $n=2$, the trace constraint becomes a delta condition $T=A+D$, and (19) is not an ordinary positive-dimensional section formula.

## Consequence

The lowest mixed pair already separates two mechanisms that must be kept distinct: common-contour determinant confluence removes the artificial residual pole, while physical opposite-side capture creates a composite current. The latter admits the exact three-light-factor coefficient (13) and the signed-core reduction (18). These formulas provide a concrete input for a grouped external current construction. Uniform external bounds, endpoint corrections, and the full affine-trace continuation remain open.
