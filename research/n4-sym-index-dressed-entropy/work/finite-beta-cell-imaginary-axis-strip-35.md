# Cell continuation through an imaginary-axis strip

Date: 2026-10-23. Every binary color word of every length \(l\ge2\) has a holomorphic noncollision cell branch throughout \(|\operatorname{Re}\lambda|<1/(6l)\). It starts at the uniformly spaced polygon when \(\lambda=0\). The construction follows the unique real convex equilibrium along the entire imaginary coupling axis, then glues quantitative complex continuation disks. It supplies separation, derivative, and inverse bounds without a period cutoff or a Bloch-frequency sample.

Arbitrary cells from these strips, with different periods, color fractions, words, and couplings, can also be assembled on real intervals. The resulting actual nonperiodic complete physical Jacobian has energy inverse below \(1.92\) and Euclidean inverse below \(0.098\), uniformly in total rank, with every modular source mode and the original regulator retained.

The real-interval premise matters. The corrected coarse contour has a varying complex tangent, so this global coercivity cannot be transferred to it unchanged. A single complex tangent rescales the local optical inverse harmlessly; coupling cells with different tangent phases remains unproved. The theorem controls a genuine seam coupling region, but does not continue a suitable branch to the near-unit bulk coupling. The new deduction awaits separate independent review.

The matching requirement is [the acoustic assembly condition](finite-beta-acoustic-microcell-assembly-34.md), equation (27). The energy comparison is [the analytic strain theorem](finite-beta-analytic-strain-stability-34.md). The [short scalar certificate](finite-beta-cell-imaginary-axis-strip-35.py) and [saved margins](finite-beta-cell-imaginary-axis-strip-35.json) verify only the new numerical constants below.

## Cell equation and real chamber

Fix a binary word \(\epsilon_1,\ldots,\epsilon_l\), with \(k\) entries equal to one, \(n=l-k\), and \(1\le k<l\). Put \(p=k/l\) and \(s_i=p-\epsilon_i\). Work in period-one coordinates \(z_i\), so the previous period-\(l\) microscopic coordinates are \(q_i=lz_i\). The frozen cell equation is

$$
\mathfrak f_i(z;\lambda)
=\frac{2\pi}{l}\sum_{j\ne i}\cot\pi(z_i-z_j)
+2\pi i\lambda s_i=0,
\qquad\sum_i z_i=0.
\tag{1}
$$

At imaginary coupling \(\lambda=i\eta\), \(\eta\in\mathbb R\), consider the real chamber

$$
\mathcal C_l=\{x\in\mathbb R^l:
x_1<\cdots<x_l<x_1+1,\ \sum_i x_i=0\}.
\tag{2}
$$

Its closure is compact and convex. On it define

$$
V_\eta(x)
=-\frac2l\sum_{i<j}\log\bigl(2\sin\pi(x_j-x_i)\bigr)
+2\pi\eta\sum_i s_i x_i.
\tag{3}
$$

Every boundary face contains a collision or a wrapped collision. The logarithmic term tends to positive infinity there, while the linear term remains bounded. Thus \(V_\eta\) has an interior minimum. Its gradient is \(-\mathfrak f(x;i\eta)\), and its Hessian is the positive real Laplacian

$$
(A_\eta v)_i
=\frac{2\pi^2}{l}\sum_{j\ne i}
\csc^2\pi(x_i-x_j)(v_i-v_j).
\tag{4}
$$

Every edge weight is at least \(2\pi^2/l\), so on trace zero

$$
\boxed{A_\eta\ge2\pi^2 I.}
\tag{5}
$$

The minimum is therefore unique. Denote it by \(x(\eta)\). It is real analytic for all real \(\eta\), by the implicit-function theorem and (5). At zero coupling,

$$
x_i(0)=\frac{i-(l+1)/2}{l}.
\tag{6}
$$

This result applies to each ordered color word separately; no ordering assumption on the colors is required.

## Quantitative complex disk

Fix \(\eta\), use \(x=x(\eta)\) as reference, and write \(z=x+v\). Define

$$
\|v\|_{A_\eta}=\langle v,A_\eta v\rangle^{1/2},
\qquad
R_l=\frac1{4\sqrt{2l}}.
\tag{7}
$$

If \(\|v\|_{A_\eta}\le R_l\), a single edge in (4) gives

$$
|v_i-v_j|
\le R_l\sqrt{\frac l{2\pi^2}}\,
|\sin\pi(x_i-x_j)|
\le\frac18|x_i-x_j-m|
\tag{8}
$$

for every integer \(m\). In the last step use \(|\sin\pi t|\le\pi\operatorname{dist}(t,\mathbb Z)\). Thus the entire energy ball has relative pair strain at most \(1/8\) and stays away from every vector divisor.

The exact edge comparison from the strain theorem gives

$$
\left\|A_\eta^{-1/2}
[D_z\mathfrak f(x+v;\lambda)+A_\eta]
A_\eta^{-1/2}\right\|_2
\le(1-1/8)^{-2}-1=\frac{15}{49}.
\tag{9}
$$

The external color force in (1) has zero position derivative. Consider the holomorphic fixed-point map

$$
\mathcal T_\lambda(v)
=v+A_\eta^{-1}\mathfrak f(x+v;\lambda).
\tag{10}
$$

It has Lipschitz factor at most \(15/49\) in the energy norm on the ball. At its center,

$$
\|\mathcal T_\lambda(0)\|_{A_\eta}
=2\pi|\lambda-i\eta|\,
\|A_\eta^{-1/2}s\|_2.
\tag{11}
$$

Since \(\|s\|_2^2=lp(1-p)\le l/4\), equation (5) gives

$$
\|\mathcal T_\lambda(0)\|_{A_\eta}
\le|\lambda-i\eta|\sqrt{l/2}
\le\frac23R_l
\qquad\left(|\lambda-i\eta|\le\frac1{6l}\right).
\tag{12}
$$

The ball is invariant because

$$
\frac23+\frac{15}{49}=\frac{143}{147}<1.
\tag{13}
$$

Banach iteration gives a unique zero in this ball and a holomorphic branch on the disk. Its frozen Jacobian is not merely nonsingular: for every trace-zero \(w\),

$$
\boxed{
-\operatorname{Re}\langle w,D_z\mathfrak f(z;\lambda)w\rangle
\ge\frac{34}{49}\langle w,A_\eta w\rangle.
}
\tag{14}
$$

The estimates are uniform in \(\eta\), the word, and the period, apart from the explicit disk radius.

## Gluing along the imaginary axis

For purely imaginary \(\lambda\) in one of the disks, iteration (10) starting from zero stays real. The pair guard in (8) preserves the real ordering and the wrap gap, so the resulting zero is the unique convex equilibrium already constructed in (3).

Two overlapping disks centered on the imaginary axis have an open imaginary-axis segment in their intersection. Their analytic branches agree on that segment by real uniqueness. The identity theorem then makes them agree throughout the connected disk intersection. Hence they glue to one branch

$$
\boxed{
z^{\epsilon}(\lambda)
\text{ holomorphic and regular on }
\mathcal S_l=\{\lambda:|\operatorname{Re}\lambda|<1/(6l)\}.
}
\tag{15}
$$

It starts from (6) at zero and retains the fixed labeled color word. At any \(\lambda\in\mathcal S_l\), compare with \(x(\operatorname{Im}\lambda)\); equations (8) and (14) hold there. In particular,

$$
\max_i|z_i(\lambda)-x_i(\operatorname{Im}\lambda)|
\le\frac1{8\pi\sqrt l}.
\tag{16}
$$

Differentiating (1), using (5) and (14), also gives

$$
\|\partial_\lambda z(\lambda)\|_2
\le\frac{49\sqrt l}{68\pi}.
\tag{17}
$$

Thus no exceptional point or optical zero is encountered on this branch anywhere in the strip. This statement does not assert that the algebraic exceptional set outside the strip is real or that the branch reaches \(\lambda=1\).

## Explicit divisor bound

The real reference has a coarse but explicit separation bound. The ordering and trace in (2) imply

$$
-\frac{l-i}{l}<x_i<\frac{i-1}{l},
\qquad
|x_i-x_i(0)|<\frac12.
\tag{18}
$$

Also \(\sum_i|s_i|=2lp(1-p)\le l/2\). Comparing the minimum of (3) with the uniform polygon, whose log-sine energy is \(-\log l\), yields

$$
\sum_{i<j}\log(2\sin\pi(x_j-x_i))
\ge\frac l2\log l-\frac\pi4l^2|\eta|.
\tag{19}
$$

Every other summand is at most \(\log2\). Bounding the remaining sine above by \(\pi\) times its circular distance proves

$$
\boxed{
\min_{i\ne j,\,m\in\mathbb Z}|x_i(\eta)-x_j(\eta)-m|
\ge g_l(\eta):=
\frac{l^{l/2}}{\pi\,2^{l(l-1)/2}}
e^{-\pi l^2|\eta|/4}.
}
\tag{20}
$$

The strip branch retains at least \((7/8)g_l(\operatorname{Im}\lambda)\), by (8). The estimate is not claimed sharp; its explicit dependence is useful for a sufficiently slow stage choice.

## A larger weak disk for a balanced word

At \(\lambda=0\), choose the rounded word

$$
\epsilon_j=\left\lfloor(j+1)p+\tfrac12\right\rfloor
-\left\lfloor jp+\tfrac12\right\rfloor,
\qquad0\le j<l.
\tag{21}
$$

Its source is the cyclic difference of
\(R_j=jp-\lfloor jp+1/2\rfloor\), with \(|R_j|\le1/2\). The uniform-grid Fourier eigenvalues and \(\sin(\pi t)\le\pi\min(t,1-t)\) give

$$
\|A_0^{-1/2}s\|_2^2
\le\frac1l\sum_j|R_j|^2\le\frac14.
\tag{22}
$$

The same energy-ball proof therefore works on

$$
\boxed{|\lambda|\le\frac1{30\sqrt l}.}
\tag{23}
$$

Indeed, its center step divided by \(R_l\) is at most \(4\sqrt2\pi/30\), and adding \(15/49\) is strictly less than one. This improves the small disk for these words as the period grows. It does not identify which balanced branch, if any, continues regularly to the near-unit bulk coupling.

## Arbitrary strip-cell assembly on real intervals

The pair strain allows a nonperiodic assembly theorem stronger than an isolated-cell or fixed-period statement. Choose any finite collection of cells indexed by \(c\), with lengths \(l_c\ge2\), arbitrary color words, and couplings

$$
|\operatorname{Re}\lambda_c|<\frac1{6l_c},
\qquad N=\sum_c l_c.
\tag{24}
$$

Partition the real folded circle into consecutive intervals of lengths \(l_c/N\). In cell \(c\), write

$$
z^{(c)}=x^{(c)}+v^{(c)},
\qquad x^{(c)}=x^{(c)}(\operatorname{Im}\lambda_c).
$$

Anchor both cells at their first particle: use real local coordinates
\(t_i=x_i^{(c)}-x_1^{(c)}\in[0,1)\) and displacements
\(d_i=v_i^{(c)}-v_1^{(c)}\). Interpolate the latter linearly through these nodes, with displacement zero at both endpoints zero and one. Equation (8) bounds every adjacent slope by \(1/8\), including the last slope across the wrapped gap to the endpoint. After rescaling to the interval length \(l_c/N\), its slope bound is unchanged.

The cells consequently define one continuous, periodic, piecewise linear displacement \(d(x)\) on the entire real circle, with

$$
\operatorname{Lip}(d)\le\frac18.
\tag{25}
$$

No matching of the words, periods, or parameters across an interface is necessary for (25). Let \(X_i\in[0,1)\) be the resulting real reference particles, and set

$$
r_i=X_i+d(X_i)-\epsilon_i
-\frac1N\sum_j[X_j+d(X_j)-\epsilon_j].
\tag{26}
$$

These are actual determinant-one physical coordinates. Their reference vector guard and their complex guard satisfy

$$
\boxed{
d_{\rm vector}(r)
\ge\frac7{8N}\min_c\{l_cg_{l_c}(\operatorname{Im}\lambda_c)\}.
}
\tag{27}
$$

Furthermore, (16), anchoring, and trace centering give

$$
\max_i|\operatorname{Im}r_i|
\le\frac{\sqrt{l_{\max}}}{2\pi N}.
\tag{28}
$$

The real reference coordinates, with their binary lifts and exact mean removed, have pair size below two. Periodicity and (25) give \(|d(X_i)-d(X_j)|\le1/16\). Thus the new physical pairs lie in

$$
|r_i-r_j|\le17/8,
\qquad |\operatorname{Im}(r_i-r_j)|\le1/16.
\tag{29}
$$

Let \(A_X\) be the positive cotangent Laplacian at the real reference array. Its edge weights are at least \(2\pi^2/N\), so \(A_X\ge2\pi^2I\) on trace zero. The global relative strain (25), including every cross-interface edge, gives

$$
-\operatorname{Re}\langle w,J^{\cot}(r)w\rangle
\ge\frac{34}{49}\langle w,A_Xw\rangle.
\tag{30}
$$

This is an estimate for the full assembled matrix, not a pasted list of cell estimates.

On the pair domain (29), put \(\rho=e^{\pi/8}/400\). Every original regulator and every modular mode are covered by

$$
\|E_N(r)\|_2\le\|E_N(r)\|_\infty
\le 2\left[
8\pi(1.02)\frac\rho{1-\rho}
+8\pi^2\left(\frac{17}{8}(1.02)+3.3\right)
\frac\rho{(1-\rho)^2}
\right]<3.411.
\tag{31}
$$

The Euclidean bound follows from the equal absolute row and column sums of this complex symmetric Laplacian. The physical Gaussian derivative is \(2\pi iI\) on trace zero and has no real contribution. The actual complete Jacobian therefore satisfies

$$
\boxed{
-\operatorname{Re}\langle w,J_N(r)w\rangle
\ge c_*\langle w,A_Xw\rangle,
\qquad c_*>0.5210748.
}
\tag{32}
$$

In particular,

$$
\boxed{
\|A_X^{1/2}J_N(r)^{-1}A_X^{1/2}\|_2<1.92,
\qquad
\|J_N(r)^{-1}\|_2<0.098.
}
\tag{33}
$$

These constants are independent of the periods, words, imaginary couplings, number of interfaces, and total rank. They control every subspace compression in the displayed energy, including a selected optical complement. Equal-cell repetition is a special case, so no additional nonzero Bloch kernel can occur anywhere in this strip family.

The frozen cell equations are solved individually, but (26) is not asserted to solve the full physical force. Its general binary color profile and its real reference density have not been chosen to meet the corrected coarse equation.

## Relation to the corrected contour

The required local coupling from the exact coarse construction is

$$
\lambda_p(t)=\frac{1+\omega(Y)/(2\pi i)}{\rho(y(t))}.
\tag{34}
$$

Its seam limit is zero, so for every fixed cell period the strip criterion applies sufficiently near the seam. The separate seam calculation determines a quantitative entry scale. This provides a branch and local inverse there for every required rational color fraction, rather than only for the previously solved four- and five-site cells.

However, the actual local physical spacing is multiplied by the complex tangent \(a=y'(t)=1/\rho\). In the microscopic rational lattice, a common nonzero complex rescaling multiplies its force Jacobian and Bloch symbol by \(a^{-2}\). Thus the local inverse norm is multiplied by \(|a|^2\), and multiplication of the Jacobian by \(a^2\) restores the rotated form estimate. No local optical inverse is lost merely because \(a\to0\).

Different cells on the corrected contour have different tangent phases. Near a seam, \(a\) is nearly imaginary, so \(a^{-2}\) approximately reverses the real sign of the unscaled Hessian. The real-interval global coercivity (32) therefore does not apply to that contour as written. A phase-weighted parametrix must still control the cross-cell interactions. Likewise, the strip does not reach the generic near-unit bulk coupling; continuation and repeated optical control in that remaining region are not proved here.

The result supplies quantitative branches for all rational densities in a genuine coupling region, uniform all-repetition optical control there, and a complete nonperiodic assembly theorem under an explicit real-interval geometry. It does not establish the final complex-tangent assembly, an all-rank triangular critical sequence, or physical-cycle incidence.
