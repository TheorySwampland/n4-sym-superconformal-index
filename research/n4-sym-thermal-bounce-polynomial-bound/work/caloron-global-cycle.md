# Global caloron cycle and zero-size boundary

## Result

The completed angular classification and joint moduli estimate permit the global continuation of the specified leading Gaussian weighted-reference germ. The exact contour identity has a zero-size boundary term in addition to the integrated paired-divisor residue:

\[
\boxed{
\mathcal F_N^\gamma(z_b)
=\mathcal F_N(-z_b)
+\mathcal V_{N,+-}^{\rm pair,0}(z_b)
+\mathcal B_N(z_b).
}
\tag{1}
\]

Here the notation is that of [caloron-global-difference.md](caloron-global-difference.md), and the superscript $0$ removes the classical fugacity. The explicit boundary differential formula below defines $\mathcal B_N$. Its vanishing has not been established and must not be assumed. It satisfies

\[
|\mathcal B_N(z_b)|\leq C\sqrt N,
\tag{2}
\]

with $C$ independent of $N\geq3$. The same bound holds for the physical comparison term by [caloron-joint-corner.md](caloron-joint-corner.md). Consequently the previously computed entire paired period gives the full leading asymptotic of this specified Gaussian germ:

\[
\boxed{
\mathcal F_N^\gamma(z_b)
=\mathcal D_*N^5e^{Nh_0}\,[1+O(N^{-1})],
\qquad \mathcal D_*\ne0,
\qquad \operatorname{Re}h_0=3.666947407326\ldots.
}
\tag{3}
\]

This closes the global passage for the defined weighted-reference coefficient within the Gaussian ADHM calculation, subject to separate review. It neither identifies that subtraction with the screened thermal correlator nor controls the growing-coupling remainder of problem 117. Restoring the classical fugacity multiplies (3) by $e^{-8\pi^2/g_{\rm YM}^2}$.

## Why an extra boundary term is needed

An integrable interior residue does not by itself justify differentiating through the moving upper limit of a density integral. A convergent elementary example is

\[
J(z)=\int_0^L da\int_a^\infty
\frac{C-a}{(C-z)^3}\,dC
=\frac12\int_0^L\frac{da}{a-z}
=\frac12\log\frac{L-z}{-z},
\tag{4}
\]

initially at $z<0$. Every interior $C$ residue vanishes, since $\partial_C^2(C-a)=0$, but $J$ has a nonzero logarithmic monodromy across $0<z<L$. It comes from the boundary $C=a$, corresponding to zero size.

The actual highest caloron channel similarly has a ninth-order center-integrated pole with numerator beginning at $y^6$. Its local size residue takes eight derivatives. The $y^6$ and $y^7$ boundary jets can contribute when the spatial radial integration endpoint moves. Their annihilation by eight derivatives at fixed radius does not annihilate the global boundary contribution.

## Pushforward of the physical germ

Put

\[
C=\cosh a+\alpha_a y,
\qquad \alpha_a=\frac{2\sinh a}{a},
\qquad A(C)=\operatorname{arcosh}C,
\qquad c(z)=\cos\pi z.
\tag{5}
\]

On the real moduli region this is the bijection

\[
\{a\geq0,y\geq0\}
\longrightarrow
\{C\geq1,\ 0\leq a\leq A(C)\},
\qquad dy=\alpha_a^{-1}dC.
\tag{6}
\]

The reference subtraction is performed before this change of variables. Its absolute convergence follows from the joint-corner bound, the bounded-center ultraviolet estimate, and the polynomial large-size envelope. Thus Fubini's theorem applies to the resulting physical germ. Cutoffs can also be retained until the final limit; no separately divergent reference integral is rearranged.

The full four-channel [angular classification](caloron-angle-divisor.md) shows that the center one-form is rational with only the four caloron roots and is regular at angle zero and infinity. Summing the two inside-root residues therefore gives a meromorphic function of $C$ and $z$, with the inherited $\sqrt{C^2-1}$ branch. The possible moving pole collisions are $C=\pm c(z)$. Apparent collisions between two inside roots cancel in their sum; bare image divisors are removable in the regular ADHM frame.

Along the prescribed upper arc only $C=c(z)$ crosses the positive $C$ contour. It crosses $(1,\infty)$ from below to above at $z=i/\sqrt2$. The pole at $-c(z)$ does not cross that contour. The fixed branch endpoint $C=1$ is separated from this crossing, and $z$ never reaches an external thermal coincidence.

Locally near the crossed pole, write the center-integrated part as a finite sum

\[
\sum_{k=1}^{9}
\frac{J_{k,N}(a,C;z)}{(C-c(z))^k}
+J_{\mathrm{reg},N}(a,C;z).
\tag{7}
\]

The numerators need not be evaluated at $C=c$. They can be chosen analytic in $C$ near the crossing while preserving the explicit powers of $y$ supplied by the regular ADHM numerator. This follows by computing the center residues at fixed $C,y$: angle derivatives do not differentiate $y$. Other factors, including the pole at $-c$ and $\sqrt{C^2-1}$, are analytic and can remain in $J_k$ in this neighborhood. The fixed reference term has no pole at $C=c$.

Define

\[
\begin{aligned}
P_N&=\frac5{9\sqrt\pi}
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)},\\
F_{k,N}(a,C;z)
&=\frac{a^2}{\alpha_a}\,b(y)W_N(y)
J_{k,N}(a,C;z),\\
R_{k,N}(C;z)
&=\int_0^{A(C)}F_{k,N}(a,C;z)\,da.
\end{aligned}
\tag{8}
\]

All derivatives below hold $z$ fixed. The transported size/radius density is obtained by continuing $A(C)$ from its positive value on the crossed interval. At $C=c(z)$ this gives $A=-i\pi z$ and the segment $a=vA$, $0\leq v\leq1$. It is precisely the inherited segment of the paired-cycle calculation.

The [determinant continuation](caloron-determinant-continuation.md) and [inserted-cycle endpoint argument](caloron-inserted-cycle.md) show that this segment has no additional divisor: its interior sizes stay in the determinant's slit domain, its image denominators are nonzero, and its zero-size endpoint is controlled sectorially. The apparent $\sinh a/a$ singularity at the axis is removable. On compact portions of this homotopy the finite coefficient functions have their ordinary analytic bounds.

The continuation jump is therefore

\[
-2\pi iP_N\sum_{k=1}^{9}
\frac{1}{(k-1)!}
\left.\partial_C^{k-1}R_{k,N}(C;z)\right|_{C=c(z)}.
\tag{9}
\]

The sign is fixed by the below-to-above crossing and agrees with the simple-pole HS calculation. No angular endpoint cycle or second moving finite pole is left over.

## Exact boundary formula

For a function $F(a,C)$ with the endpoint regularity specified below, repeated differentiation of a moving-limit integral gives

\[
\begin{aligned}
\partial_C^n\int_0^{A(C)}F(a,C)\,da
={}&\int_0^{A(C)}\partial_C^nF(a,C)\,da\\
&+\sum_{j=0}^{n-1}
\left(\frac d{dC}\right)^{n-1-j}
\left[A'(C)(\partial_C^jF)(A(C),C)\right].
\end{aligned}
\tag{10}
\]

In the boundary sum $d/dC$ is a total derivative after the evaluation $a=A(C)$; the derivatives inside that evaluation keep $a$ fixed. The lower endpoint $a=0$ is fixed and contributes nothing. The identity follows by the ordinary first-derivative formula and induction. The distinction between the two derivative operations is essential.

Substituting (10) in (9), the interior term is exactly the iterated center/size residue integrated at fixed spatial radius. It is the full period $\mathcal V_{N,+-}^{\rm pair,0}$ computed in the inserted-cycle note. The remaining term is

\[
\boxed{
\begin{aligned}
\mathcal B_N(z)
={}&-2\pi iP_N
\sum_{k=2}^{9}\frac1{(k-1)!}
\sum_{j=0}^{k-2}
\left(\frac d{dC}\right)^{k-2-j}\\
&\left.
\left[A'(C)(\partial_C^jF_{k,N})(A(C),C;z)\right]
\right|_{C=c(z)}.
\end{aligned}}
\tag{11}
\]

Different analytic numerator decompositions in (7) rearrange the terms in (11); the sum together with the fixed interior paired period is invariant. Equation (11), not a claim of vanishing, is the exact endpoint correction required here.

## Endpoint regularity and rank bound

Let $r$ count scalar Wick contractions and let $4s$ be the external spectator Grassmann degree. The regular-frame calculation in the inserted-cycle note supplies the restored numerator factor

\[
y^{5+s}\,\mathcal D(y)W_N(y)
\times\text{analytic coefficient},
\qquad
\mathcal D(y)=1+2y+O(y^2).
\tag{12}
\]

The estimate is sectorial near the continued zero-size endpoint. Its finite-order derivative bounds follow by Cauchy estimates. Angle differentiation preserves the explicit $y$ power. If $n=k-1$ is the size-residue derivative order, the channel bounds are

| Channel | Vanishing order $p=5+s$ | Largest $n$ | Boundary jet that can survive |
| --- | ---: | ---: | --- |
| $r=0,s=1$ | $6$ | $8$ | $j=6,7$ |
| $r=0,s\geq2$ | $5+s$ | $10-2s$ | None |
| $r=1,s=0$ | $5$ | $6$ | $j=5$ |
| $r=1,s\geq1$ | At least $6$ | $6$ | None |
| $r=2$ | At least $5$ | $4$ | None |
| $r=3$ | $5$ | $2$ | None |

In the first row, a lower center pole with $n=7$ uses only $j=6$; poles with $n\leq6$ give no boundary term. The listed $j$ is the fixed-$a$ derivative order in (11). All smaller jets vanish identically along $y(A(C),C)=0$, so taking their total $C$ derivatives cannot restore them.

The nonanalytic remainder of (12) is $O(y^{7+s})$. In the potentially contributing first row it is $O(y^8)$, and its derivatives through order seven vanish at zero. Its eighth derivative is bounded and belongs only to the integrable interior term. In the one-contraction row the remainder is $O(y^7)$ and causes no endpoint difficulty at order six. Thus (10) holds by endpoint cutoff and dominated convergence, with the displayed one-sided sectorial jets; it does not require holomorphy of the determinant through $y=0$.

Crucially,

\[
W_N(0)=1,\qquad W_N'(0)=0,
\qquad W_N(y)=(1+2y)^{2N}e^{-4Ny}.
\tag{13}
\]

The only boundary jets in the table use at most one derivative beyond the explicit $y^p$. They therefore do not sample a nonzero derivative of $W_N$. Total derivatives along the boundary also leave $W_N(y(A(C),C))=1$ unchanged. No rank power is created by the size exponential in the boundary term.

The remaining factors have bounded finite jets at $a=A(c_b)=-i\pi z_b\ne0$. Their rank dependence is only the fixed-degree spectator moments and color contractions, whose normalized coefficients have degree at most zero by [caloron-residue-weight.md](caloron-residue-weight.md). There are finitely many jets and channels. Multiplying by $P_N=O(\sqrt N)$ proves (2). The more restrictive color degrees in the contributing rows can improve this conservative bound, but are unnecessary for (3).

The unevaluated boundary term can be reduced to four coefficient jets. Expand at fixed $a,z$ in the regular size coordinate:

\[
\begin{aligned}
F_{9,N}&=y^6(f_{9,0,N}+yf_{9,1,N}+O(y^2)),\\
F_{8,N}&=y^6(f_{8,0,N}+O(y)),\\
F_{7,N}^{\,r=1,s=0}&=y^5(f_{7,0,N}+O(y)).
\end{aligned}
\tag{14}
\]

Each $f$ depends on $a,z$; all other channel/pole combinations have zero boundary contribution. Since $\partial_Cy=\alpha_a^{-1}$ at fixed $a$, (11) becomes

\[
\begin{aligned}
\mathcal B_N(z)=-2\pi iP_N\Bigg[
&\frac1{56}\frac d{dC}
\left(\frac{A'f_{9,0,N}(A,z)}{\alpha_A^6}\right)
+\frac{A'f_{9,1,N}(A,z)}{8\alpha_A^7}\\
&+\frac{A'f_{8,0,N}(A,z)}{7\alpha_A^6}
+\frac{A'f_{7,0,N}(A,z)}{6\alpha_A^5}
\Bigg]_{C=c(z)}.
\end{aligned}
\tag{15}
\]

The coefficient functions in (14) include the rank-independent determinant and regular measure factor. Their first two displayed size jets are independent of $W_N$ by (13). Equation (15) is a concrete finite calculation if an exact subleading boundary coefficient is later wanted; no such evaluation is needed for the exponential asymptotic.

## Noncompact limit and physical comparison

The deformation can be confined to a bounded $C$ neighborhood containing the crossed pole trajectory. For sufficiently large positive $C$ there is no moving pole; that tail stays on the original real contour. The joint-corner and large-size estimates control its reference-subtracted integral. Near the fixed endpoint $C=1$, the external path stays separated from contact and the regular small-size/core estimate supplies the same local integrable majorant. Thus these two ends create no additional continuation period.

The moving zero-size face is precisely the boundary represented by (11). Its nonanalytic remainder is controlled above. The spatial axis contributes no moving-endpoint term because $a=0$ is fixed and the regular angular/axis expressions have the explicit $a^2da$ measure. The far-center subtraction has no period: both infrared counterterms are proportional to the same single-valued $\mathcal C(z)^2$.

Finally the undeformed $C$-contour value after crossing equals the physical comparison at $-z_b$. At real separated time, simultaneous inversion of Euclidean time and all three spatial coordinates has positive four-dimensional orientation, preserves the positive caloron charge and the thermal spin structure, and sends the center to its inverse. Scalar insertions are unchanged. After the center and fermion integrations this gives an even meromorphic center-integrated kernel in the external time. The reference weight is even as well. Analytic continuation on the uncrossed branch therefore identifies the principal endpoint with the physical $-z_b$ germ. The explicit polygonal physical center contour and its uniform bound are given in the global-difference and joint-corner notes.

Combining the principal contribution, the unique crossed interior residue, and its moving-face term proves (1). Equations (2) and the physical $O(\sqrt N)$ estimate cannot cancel the nonzero $N^5e^{Nh_0}$ term. This yields (3) for the defined Gaussian coefficient. The scope limitation at the start remains essential.
