# Slow background for the optical seam join

Date: 2026-10-25. The common logarithmic displacement in the [growing optical join](finite-beta-growing-seam-optical-matching-36.md) belongs in the endpoint background mesh. After this change of background, the remaining optical position is a small fraction of the local gap on a sufficiently small fixed collar. The background has slow discrete gap variation and comparable gaps on the two sides at equal radius. These are geometry estimates for the actual joined placement; they do not supply a global inverse. The deductions await separate independent review.

All constants below are uniform in rank, the original regulator, and the finite phase and remainder catalog at a fixed stage and fixed choice of cell branches. Integer lift colors are removed when measuring a folded local gap. A final common trace translation is assigned to the background, so it does not enter the optical position estimate.

## Split

Fix the stage, write $K=N/M$, and use signed labels $a\in\mathbb Z+\sigma$. In a fixed endpoint collar the quantile is

$$
X(a)=\frac{\operatorname{sgn}(a)}M Y(|a|/K),\qquad X(0)=0.
\tag{1}
$$

Use the regularized tangent and the actual source coefficient from the growing-join construction:

$$
s(a)=\frac1N Y'((1+|a|)/K),\qquad
\lambda(a)=Ns(a)\mathfrak a(a),\qquad
\alpha(a)=s(a)\lambda(a),\qquad
L_a=1+\log\frac K{1+|a|}.
\tag{2}
$$

Let $H=\log K$, $J=K/H^B$, with fixed $B>0$, and retain its smooth cutoff $\chi$. The joined lattice solution has

$$
W_a:=V_a-U_a^{\operatorname{sgn}(a)}
=\Gamma\log|a|+C+O((1+|a|)^{-1})
\tag{3}
$$

on both tails, with common $\Gamma,C$. A bounded change of label origin does not change these two coefficients. Consequently

$$
P(a)=\Gamma\log(1+|a|)+C,\qquad
\sup_a|W_a-P(a)|\le C_*.
\tag{4}
$$

The finite central values in (4) are included in $C_*$. Define

$$
h(a)=\alpha(a)\chi(a/J)P(a),\qquad
Z_a=X_a+h(a),\qquad e_a=d_a-h(a).
\tag{5}
$$

Thus the actual optical array is $Z+e$. Its explicit remainder is

$$
e_a=s_aQ_a^{\operatorname{sgn}(a)}(\lambda_a)
+\alpha_a\chi(a/J)[W_a-P(a)]
+(1-\chi(a/J))e_a^{\rm cen}.
\tag{6}
$$

The last term is used only where the cell-center placement is defined, and equals the bulk centering error outside the overlap.

Choose a fixed $\delta>0$ so small that $|a|\le\delta N$ lies in the unchanged endpoint contour and the weak cell disk. Put

$$
L_\delta=1+\log\frac1{2M\delta}.
\tag{7}
$$

For sufficiently large rank, $L_a\ge L_\delta$ on this collar and $2J<\delta N$. The weak branch gives $|Q(\lambda_a)|\le C_*|\lambda_a|\le C_*/L_a$. Taylor expansion of the bounded-length bulk cell about its center gives, throughout its portion of this collar,

$$
|e_a^{\rm cen}|\le\frac{C_*|s_a|}{(1+|a|)L_a}.
\tag{8}
$$

Indeed the quantile linearization error is bounded by a fixed multiple of $|X''(a)|$, while replacing the center tangent and coupling by their regularized site values uses the same derivative bounds. This is the argument of equation (22) of the growing-join note, applied on the entire weak collar. Equations (2), (4), (6), and (8) give

$$
\boxed{|e_a|\le\frac{C_*|s_a|}{L_a}.}
\tag{9}
$$

The full displacement $d_a$ does not obey (9): its omitted term $h(a)$ contains the unbounded label factor $\log(1+|a|)$.

## Slow correction estimate

The [endpoint derivative bounds](finite-beta-uniform-seam-quadrature-36.md), equation (8), imply on either open side, with $r=|a|$ and $t=1+r$,

$$
\begin{aligned}
|s|&\asymp\frac1{NL_r},&
|s'|&\le\frac{C_*}{NtL_r^2},&
|s''|&\le\frac{C_*}{Nt^2L_r^2},\\
|\alpha|&\le\frac{C_*}{NL_r^2},&
|\alpha'|&\le\frac{C_*}{NtL_r^3},&
|\alpha''|&\le\frac{C_*}{Nt^2L_r^3}.
\end{aligned}
\tag{10}
$$

The derivatives of the actual complete source coefficient are included here. Its first two physical derivatives are bounded; the chain rule and $t\le C_*N$ put their contributions within (10). No source coefficient is frozen or truncated.

Differentiate (5) on each side. Since $L_J\asymp_B\log H$, one obtains

$$
\frac{|h'|}{|s|}+\frac{t|h''|}{|s|}
\le C_*\left[
\frac1{tL_r}+\frac{\log(2+r)}{tL_r^2}
+\mathbf1_{\{J\le r\le2J\}}\frac H{JL_J}
\right].
\tag{11}
$$

Outside $2J$ both derivatives vanish. For $t\le H^2$, use $L_r\ge H/2$ and the boundedness of $\log(2+r)/t$. For $H^2\le t\le2J+1$, use $L_r\ge c_B\log H$ and $\log(2+r)\le C H$. Therefore, with

$$
\omega_K=\frac1{\log K}
+\frac{(\log K)^{B+1}}{K\log\log K}\longrightarrow0,
\tag{12}
$$

the right side of (11) is at most $C_*\omega_K$. Unit increments inherit this estimate by integration and local comparability of $s$. For the finitely many increments meeting zero, directly use $|h(a)|\le C_*/(N\log^2K)$ at bounded labels. With $\Delta u_a=u_{a+1}-u_a$, the result is

$$
\boxed{
\frac{|\Delta h_a|}{|s_a|}\le C_*\omega_K,\qquad
\frac{|\Delta^2h_a|}{|s_a|}
\le\frac{C_*\omega_K}{1+|a|}.
}
\tag{13}
$$

Thus a potentially large position relative to one gap still makes a uniformly vanishing change in the background gaps and their radial variation.

## Discrete quantile gap

Set $b_a=N\Delta X_a$. For $|a|\ge3$, endpoint differentiation and the common cone give

$$
|b_a|\asymp L_a^{-1},\qquad
\left|\frac{b_{a+1}}{b_a}-1\right|
\le\frac{C_*}{(1+|a|)L_a}.
\tag{14}
$$

The same estimate holds at the finite central edges. Here is a direct argument that avoids differentiating a gap across the singular endpoint. Let $u(r)=N X'(r)=Y'(r/K)$ for $r>0$ and $u(0)=0$. The endpoint estimates give

$$
\int_0^1|u(r)-u(1)|\,dr
\le\int_0^1 t|u'(t)|\,dt
\le\frac{C_*}{\log^2K}.
\tag{15}
$$

The corresponding estimate on any fixed bounded interval follows by integrating from $1$. Every central gap is the integral of $u(|r|)$ over an interval of total length one, also when it crosses zero. Hence

$$
b_a=u(1)\,[1+O_*(1/\log K)]
\qquad (|a|\le3),
\tag{16}
$$

uniformly in the grid phase, including a particle at zero. This proves (14) centrally. The statement is discrete: the literal derivative of $X(x+1)-X(x)$ need not have the analogous small bound at an endpoint crossing.

## Background conclusion

Let $\widetilde b_a=N(Z_{a+1}-Z_a)$. From (13)–(16),

$$
\boxed{
\begin{aligned}
\widetilde b_a&=b_a[1+O_*(\omega_K)],\qquad
|\widetilde b_a|\asymp L_a^{-1},\\
\left|\frac{\widetilde b_{a+1}}{\widetilde b_a}-1\right|
&\le\frac{C_*}{1+|a|}\left(\frac1{L_a}+\omega_K\right).
\end{aligned}
}
\tag{17}
$$

The complex ratios use the common orientation of increasing mass label. Reflection gives $b_a=b_{-a-1}$ before the correction, even when the reflected edge is viewed as a virtual edge off the actual grid. Equations (13) and (17) imply

$$
\frac{\widetilde b_a}{\widetilde b_{-a-1}}=1+O_*(\omega_K).
\tag{18}
$$

For actual edges on the two sides whose midpoint radii differ by at most one label, (14)–(16) add at most $C_*/[(1+|a|)L_a]$. In particular their gap ratio is $1+O_*(L_\delta^{-1}+\omega_K)$. No reflection symmetry of the optical words or of $h$ is needed for this conclusion.

Finally, (9) and (17) give the required small optical position estimate

$$
\boxed{
|e_a|\le\frac{C_*}{L_a}|Z_{a+1}-Z_a|
\le\varepsilon_{N,\delta}|Z_{a+1}-Z_a|,
\qquad
\varepsilon_{N,\delta}=\frac{C_*}{L_\delta}+C_*\omega_K.
}
\tag{19}
$$

The same $\varepsilon_{N,\delta}$ controls the discrete logarithmic variation in (17), with its factor $(1+|a|)^{-1}$, and the opposite-side gap comparison. First choosing the collar small and then taking rank large makes it arbitrarily small. A piecewise smooth interpolation of these discrete gap values has the corresponding derivative estimate on each same-side edge interval. The full actual gaps retain optical oscillation; the slow gap estimate belongs to the background $Z$, while (19) controls the actual array as a bounded position perturbation of that background.
