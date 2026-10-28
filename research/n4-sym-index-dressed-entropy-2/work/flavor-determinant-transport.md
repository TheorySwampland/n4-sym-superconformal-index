# Exact rectangular Pieri transport and its charge endpoint

Date: 2026-10-28. Status: analytic exploration, not independently reviewed. No new lower bound for an original dressed coefficient is established.

Multiplying the complete index by a symmetric-power flavor character has an exact rectangular transport formula. Its full signed sum can be evaluated without retaining a single representation term: beyond a specified displacement, the transported multiplicity is exactly a difference of two original coefficients near the *unshifted* rectangular charge. In the inherited ordinary-core region this difference has a positive macroscopic rate, with a controlled \(N^{-5}\) prefactor. Thus a character insertion can carry the anchor rate to a macroscopically shifted representation label while using no original coefficient at that shifted total charge. This identifies the precise gap in interpreting Pieri multiplication as physical scalar dressing.

The algebra uses the exact flavor multiplicities in [flavor-character.md](flavor-character.md). The macroscopic lower estimate uses the same pinned ordinary-core input as [flavor-asymptotic.md](flavor-asymptotic.md), namely [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md) at commit `fa83ee2`, at its recorded evidence status. No full-contour estimate is independently rechecked here.

## Complete Pieri sum

Fix integers \(k,d\ge0\), write \(h_d=s_{(d)}\), and define

\[
T_{N;k,d}
=[s_{(k+d,k,k)}]\left(h_d F_{N;3k,0}\right),
\tag{1}
\]

where \(F_{N;s,v}\) is the exact homogeneous flavor slice of the original index. The brackets mean a coefficient in its Schur-character expansion, after the whole signed index has been assembled.

Pieri's rule gives

\[
\boxed{
T_{N;k,d}
=\sum_{r=0}^{\min(k,d)}m_N((k+r,k,k-r),0).
}
\tag{2}
\]

Indeed, a partition \(\lambda\vdash3k\) contributes exactly when \((k+d,k,k)/\lambda\) is a horizontal \(d\)-strip. The interlacing inequalities force \(\lambda_2=k\), and the degree condition then gives \(\lambda=(k+r,k,k-r)\) with \(0\le r\le\min(k,d)\). Every coefficient in this Pieri sum is one. Equation (2) retains all contributing virtual multiplicities; it does not assume their signs agree.

For the formulas below write

\[
C_N(a,b,c):=c_N(a,b,c,0),
\qquad D=\min(k,d),
\]

with negative electric indices assigned coefficient zero. The six-term Weyl difference in flavor-character.md telescopes along (2), giving the exact identity

\[
\boxed{
T_{N;k,d}=A_{N;k}+R_{N;k,D},
\qquad
A_{N;k}=C_N(k,k,k)-C_N(k+1,k,k-1),
}
\tag{3}
\]

where the entire endpoint term is

\[
\begin{aligned}
R_{N;k,D}={}&-C_N(k+D+1,k,k-D-1)\\
&-C_N(k+D+2,k,k-D-2)\\
&+C_N(k+D+2,k-1,k-D-1)\\
&+C_N(k+D+1,k+1,k-D-2).
\end{aligned}
\tag{4}
\]

One direct derivation groups the Weyl difference for \(\lambda_r=(k+r,k,k-r)\) into

\[
(a_r-a_{r+2})+(b_{r+1}-b_r)+(e_{r+1}-e_r),
\]

with \(a_r=C_N(k+r,k,k-r)\), \(b_r=C_N(k+r+1,k-1,k-r)\), and \(e_r=C_N(k+r,k+1,k-r-1)\). Flavor symmetry makes \(b_0=e_0=a_1\), leaving precisely (3)–(4).

If \(d\ge k\), all four endpoint coefficients have a negative electric coordinate. Therefore

\[
\boxed{
T_{N;k,d}=C_N(k,k,k)-C_N(k+1,k,k-1),
\qquad d\ge k.
}
\tag{5}
\]

The full signed answer is independent of \(d\) in this range, through every gauge rank. Its original coefficients all have total electric charge \(3k\), although the label in (1) has total charge \(3k+d\).

## Macroscopic inserted coefficient

Fix a sufficiently small temperature \(\beta>0\) and the equal-electric ordinary-core point

\[
\alpha_\beta=(a_\beta,a_\beta,a_\beta,0),\qquad
S_\beta=\widehat s_{\mathrm{dress}}(\alpha_\beta),\qquad
L=N^2-1.
\]

Use the notation \(b_e,\theta_e,F_*,P,H,h_E\) from flavor-asymptotic.md. In particular, \(h_E I\) is the Hessian restricted to the two-dimensional electric standard representation and \(\operatorname{Re}h_E>0\). Let \(k_N\) be the nearest integer to \(La_\beta\). Then, for every sufficiently large integer rank, some \(q\in\{0,1\}\) satisfies

\[
\boxed{
|A_{N;k_N+q}|
\ge c_\beta N^{-5}e^{LS_\beta}.
}
\tag{6}
\]

The proof keeps the complete index and both conjugate saddles. The original Cauchy formula for \(A_{N;k}\) has insertion \(1-x_3/x_1\). Averaging all six scalar permutations, using the rectangular extraction and equal scalar radii, replaces it exactly by

\[
1-\frac16\sum_{i\ne j}e^{i(\theta_j-\theta_i)}
=\frac{9-|\sum_i e^{i\theta_i}|^2}{6}
=\frac16\sum_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2.
\tag{7}
\]

At the symmetric phase, the scaled insertion is

\[
\frac{\|u_E\|^2}{2L}+O_\beta(L^{-2}|u|^4),
\qquad u_E=(u_1-\bar u,u_2-\bar u,u_3-\bar u),
\quad \bar u=(u_1+u_2+u_3)/3.
\tag{8}
\]

The normalized complex Gaussian expectation of \(\|u_E\|^2\) is \(2/h_E\). Thus the one-box amplitude is the ordinary coefficient amplitude multiplied by \(L^{-1}h_E^{-1}\). The ratio of this weighted Gaussian integral to its absolute Gaussian integral is

\[
\kappa_1(\beta)
=\frac{\operatorname{Re}h_E}{|h_E|}
\left(\frac{\det\operatorname{Re}H}{|\det H|}\right)^{1/2}
=\frac{3\sqrt3}{8}+O(\beta)>0.
\tag{9}
\]

The inherited normalized-amplitude error is \(O(e^{-\gamma/\beta})+o_\beta(1)\), and is controlled directly by this weighted absolute Gaussian. No derivative of that error is used. The two conjugate boxes consequently give

\[
\begin{aligned}
A_{N;k}
={}&\frac{2NL^{-3}}{(2\pi)^2}
e^{3b_ek+LP}|B_{1,\beta}|\\
&\times\left[\cos\Psi_{N,k}
 +O\!\left(\frac{e^{-\gamma/\beta}}{\kappa_1(\beta)}\right)
 +o_\beta(1)\right],
\end{aligned}
\tag{10}
\]

where

\[
B_{1,\beta}=h_E^{-1}(\det H)^{-1/2},\qquad
\Psi_{N,k}=L\operatorname{Im}F_*-3k\theta_e+\arg B_{1,\beta}.
\]

The complementary phase region keeps its imported exponential gap, since the insertion (7) is bounded. Increasing \(k\) by one shifts the cosine phase by \(-3\theta_e\), and

\[
3\theta_e=2\pi-2\beta/\sqrt3+O(\beta^2).
\]

The same two-cosine inequality used in the rectangular-singlet proof therefore gives a lower margin of order \(\beta\). First fix \(\beta\) so that the exponentially small amplitude error is below that margin; then take all sufficiently large \(N\). Since \(NL^{-3}\asymp N^{-5}\), this proves (6).

In particular, choose the single sequence

\[
d_N=k_N+2.
\tag{11}
\]

Both \(k=k_N\) and \(k=k_N+1\) obey \(d_N\ge k\), so their transported multiplicities belong to one common full multiplied index \(h_{d_N}I_N\). Their labels both tend to \((2a_\beta,a_\beta,a_\beta,0)\) after division by \(N^2\). Equations (5), (6), and the upper estimate from (10) imply

\[
\boxed{
c_\beta N^{-5}e^{LS_\beta}
\le\max_{q=0,1}|T_{N;k_N+q,d_N}|
\le C_\beta N^{-5}e^{LS_\beta}.
}
\tag{11a}
\]

In particular the rate of this two-neighbor family is exactly \(S_\beta\), through all integer ranks. The same conclusion holds with \(d_N=\lfloor\delta N^2\rfloor\) at any fixed \(\delta>a_\beta\), with target label \((a_\beta+\delta,a_\beta,a_\beta,0)\). These labels lie far along a scalar-charge direction, but the object is still \(h_{d_N}I_N\), not \(I_N\).

For small fixed \(0<\delta<a_\beta\), formula (4) also provides a useful exact alternative. Its four coefficients lie near

\[
(a_\beta+\delta,a_\beta,a_\beta-\delta,0),
\tag{12}
\]

which is a transfer *at fixed electric sum*, rather than scalar dressing. If this center lies in the inherited ordinary-core equality neighborhood, the geometric strict majorization theorem gives its entropy strictly below \(S_\beta\). The established upper coefficient bound there makes the complete endpoint (4) exponentially smaller than (6). Thus the same lower rate holds for the full Pieri sum at those small displacements too. This conclusion uses the actual upper bound on all four endpoint coefficients, not one selected representation term.

## Why this is not original-charge transport

The inserted multiplicity (1) uses only the original electric-degree-\(3k\) slice. It contains no original coefficient at electric degree \(3k+d\). The displacement of the character label is supplied by the added representation \(h_d\). At the monomial level,

\[
[x^a](h_d I_N)
=\sum_{r_1+r_2+r_3=d}c_N(a-r),
\tag{13}
\]

so the multiplication has a simplex of charge shifts of diameter \(d\). For \(d\asymp N^2\), this is a macroscopic displacement even though \(\dim s_{(d)}=\binom{d+2}{2}\) is only polynomial. Equation (5) is an exact physical-index realization of the resulting localization issue: the large inserted answer is determined at the original anchor.

A further reachability restriction is exact. For every polynomial flavor character \(s_\nu\),

\[
s_{(k,k,k)}s_\nu=s_{(k+\nu_1,k+\nu_2,k+\nu_3)}.
\tag{14}
\]

Every weight in this product has all three electric coordinates at least \(k\), and its highest-weight determinant depth is at least \(k\). Nonnegative polynomial flavor multiplication of the rectangular anchor therefore cannot lower the two transverse intensive charges. In particular, an anchor with \(a_\beta>3\) cannot reach the benchmark's transverse coordinates \((3,3)\) by this operation. A Laurent determinant inverse would lower the grading, but is not an identity of the original index or a proved operation on its protected cohomology.

To turn (2) into a lower bound for an original dressed coefficient one would need a separate, signed-compatible physical multiplication statement identifying an appropriate part of \(h_d I_N\) with the original target, and controlling its complementary Euler contribution. Character algebra does not provide that statement. The exact endpoint identity and the macroscopic inserted estimate above show specifically why polynomial character dimension and the existence of the rectangular anchor are insufficient.

No numerical calculation or independent review was performed. The finite Pieri and Weyl calculations are exact, and the sole asymptotic input is the explicitly identified complete ordinary-core contour theorem.
