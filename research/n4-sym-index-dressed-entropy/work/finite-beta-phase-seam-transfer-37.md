# Controlled exterior transfer from exact seam elimination

Date: 2026-10-25. The actual complex seam Jacobian has an asymptotically contractive transfer operator in the unnormalized ℓ1 norm. This controls the exterior backreaction of the partial Newton solve from [the seam Dirichlet theorem](finite-beta-phase-seam-dirichlet-inverse-36.md), including the full smooth source, original regulator, and every modular mode. A slow all-rank construction can therefore satisfy every seam equation exactly while its maximum force on the complete array still tends to zero.

The result does not invert the exterior Schur complement and does not construct a globally critical array. The new deduction awaits separate independent review.

## Full Jacobian and comparison matrix

Use the configurations and notation of [maximum-force matching](finite-beta-all-rank-max-force-matching-36.md). At a fixed stage \(M\), write \(\ell=\log N\), let \(I\) contain the particles within \(R\) mass spacings of every seam, and put \(E=I^c\). The seam radius may obey the sufficiently slow choice

\[
1\le R\le\ell^{1/4}.
\tag{1}
\]

The assertions below also apply to any fixed positive integer \(R\) as \(N\to\infty\). In this case the radius used in the acoustic approximate correction may tend to infinity independently; on each fixed neighborhood the uncut acoustic profile has the same vanishing relative strain.

Let \(J\) be the complete physical force Jacobian and let \(\vartheta_N\) be the common seam tangent phase from the Dirichlet theorem. Define

\[
A=-\vartheta_N^2J,
\qquad a_{ij}=-A_{ij}\quad(i\ne j).
\tag{2}
\]

The complete physical force is pairwise odd. Consequently \(J\), and hence \(A\), is complex symmetric and has zero row sums. In particular,

\[
a_{ij}=a_{ji},
\qquad A_{ii}=\sum_{j\ne i}a_{ij}.
\tag{3}
\]

These are identities for the full Jacobian. In particular, \(a_{ij}\) includes the Gaussian and smooth-source contribution as well as every cotangent image.

For \(i\in I\), define its total exterior absolute weight and its total phase loss by

\[
d_i=\sum_{e\in E}|a_{ie}|,
\qquad
L_i=\sum_{j\ne i}\bigl(|a_{ij}|-\operatorname{Re}a_{ij}\bigr).
\tag{4}
\]

Both numbers are nonnegative. The real symmetric comparison matrix on \(I\) is

\[
C_{ii}=\operatorname{Re}A_{ii},
\qquad C_{ij}=-|a_{ij}|\quad(i\ne j,\ i,j\in I).
\tag{5}
\]

Its row sum has the useful exact form

\[
(C\mathbf1)_i=d_i-L_i.
\tag{6}
\]

The phase loss in (4) includes exterior edges. This extra term is the only estimate needed beyond the row-dominance proof in the preceding batch.

## Phase loss is small relative to exterior escape

Fix a buffer \(B>4\), independently of \(N\). For a particle \(i\in I\), the exterior annulus with signed labels between \(2R\) and \(3R\) at its own seam gives

\[
d_i\ge c_M\frac{N\ell^2}{R}.
\tag{7}
\]

The estimate follows already from the rotated real part of the nearest-image weights, after absorbing the bounded smooth contributions. It therefore also bounds their absolute sum as used in (7).

For particles within \(BR\) mass spacings of the same seam, the common-phase estimate gives a quadratic phase loss. If \(a_{ij}^{\rm sing}=2\vartheta_N^2/(Nd_{ij}^2)\) denotes the nearest-image part, then

\[
|a_{ij}^{\rm sing}|-\operatorname{Re}a_{ij}^{\rm sing}
\le C_M\eta_N(B)^2|a_{ij}^{\rm sing}|,
\qquad
\eta_N(B)\le
\frac{C_M[1+\log\log(3N)+\log(2BR)]}{\ell}.
\tag{8}
\]

The phase-loss function \(q(z)=|z|-\operatorname{Re}z\) is subadditive and satisfies \(q(z)\le2|z|\). Thus the bounded analytic remainder can be estimated absolutely. The complete guard and the convergent inverse-square sum give

\[
L_i\le
C_M\eta_N(B)^2N\ell^2
+\frac{C_M}{B-1}\frac{N\ell^2}{R}
+C_M.
\tag{9}
\]

The second term includes every particle outside the local buffer, including the other seams. It is precisely the same guarded inverse-square tail as in the Dirichlet proof, with the harmless factor two for phase loss. The constants in (9) are independent of the fixed buffer \(B\); only \(\eta_N(B)\) contains its logarithm.

Combining (7) and (9),

\[
\varepsilon_N:=\max_{i\in I}\frac{L_i}{d_i}
\le C_M\left[
R\eta_N(B)^2+\frac1{B-1}
+\frac{R}{N\ell^2}\right].
\tag{10}
\]

For each fixed \(B\), the first and third terms tend to zero under (1). Taking the limit superior in \(N\) and then allowing the fixed buffer \(B\) to increase proves

\[
\boxed{\varepsilon_N\longrightarrow0.}
\tag{11}
\]

No growing-buffer geometric estimate is assumed in this argument. Every invoked local estimate uses a buffer fixed before the large-rank limit.

For sufficiently large \(N\), (6) therefore gives

\[
C\mathbf1\ge(1-\varepsilon_N)d>0.
\tag{12}
\]

Thus \(C\) is a strictly diagonally dominant symmetric matrix with positive diagonal and nonpositive off-diagonal entries; its inverse is entrywise nonnegative.

## Transfer bound

For completeness, the complex comparison estimate is

\[
|A_{II}^{-1}b|\le C^{-1}|b|
\quad\hbox{componentwise}.
\tag{13}
\]

Indeed, if \(A_{II}x=b\), multiply its \(i\)-th equation by the conjugate phase of \(x_i\) and take the real part. The result is \((C|x|)_i\le|b_i|\). The same inequality holds at a zero component of \(x\), and positivity of \(C^{-1}\) gives (13).

Since \(A\) and \(C\) are symmetric, (12)–(13) imply

\[
\begin{aligned}
\mathbf1_E^T|A_{EI}A_{II}^{-1}|
&\le d^TC^{-1}\\
&\le\frac1{1-\varepsilon_N}(C\mathbf1_I)^TC^{-1}
=\frac1{1-\varepsilon_N}\mathbf1_I^T.
\end{aligned}
\tag{14}
\]

The scalar tangent rotation cancels in the product. Therefore

\[
\boxed{
\|J_{EI}J_{II}^{-1}\|_{1\to1}
\le\frac1{1-\varepsilon_N}=1+o_M(1).
}
\tag{15}
\]

The norm is the ordinary, unnormalized sum norm on each coordinate set. In particular, the bound is eventually at most two, with this numerical constant independent of the stage and detour; only the required rank threshold depends on them.

There is also an exact conservation identity. Symmetry and zero row sums give

\[
\mathbf1_E^T\bigl(-J_{EI}J_{II}^{-1}\bigr)=\mathbf1_I^T.
\tag{16}
\]

Thus the transfer preserves the algebraic sum of an input seam residual and has asymptotically no amplification of its total absolute magnitude. The entries need not be real or nonnegative. No such assumption enters the proof.

Equation (15) does not assert a bounded \(\ell^\infty\to\ell^\infty\) transfer norm independent of the number of seam sites. Its immediate maximum-norm consequence is

\[
\|J_{EI}J_{II}^{-1}b\|_\infty
\le(1+o_M(1))\|b\|_1
\le(1+o_M(1))|I|\|b\|_\infty.
\tag{17}
\]

The transposed operator does have the corresponding maximum-norm bound. Define the seam continuation of exterior boundary data by

\[
H=-J_{II}^{-1}J_{IE}.
\]

Complex symmetry, (15), and zero row sums imply the exact and asymptotic identities

\[
\boxed{
\|H\|_{\infty\to\infty}\le1+o_M(1),
\qquad H\mathbf1_E=\mathbf1_I.
}
\]

Thus the complete linearized seam equation admits a bounded continuation of any exterior displacement, preserving a common translation exactly. The same statement holds for the segment-averaged Jacobian below. It is the actual complex continuation operator, with no replacement by a real model.

## Nonlinear exterior backreaction

Let \(g_N=\|f_I(r)\|_\infty\) be bounded at a fixed stage. The partial Newton theorem gives a displacement \(h\) supported on \(I\), before final common trace centering, such that

\[
f_I(r+h)=0,
\qquad
\|h\|_\infty\le C_M\frac{Rg_N}{N\ell^2}.
\tag{18}
\]

The preceding transfer estimate is uniform along the segment \(r+th\), \(0\le t\le1\). In fact, the relative change of any guarded nearest gap is at most

\[
\kappa_N\le C_M\frac{Rg_N}{\ell}.
\tag{19}
\]

It preserves the annular lower bound and tail guard. Replacing \(\eta_N(B)\) by \(\eta_N(B)+C_M\kappa_N\) in the near phase-loss estimate adds at most a constant times

\[
R\kappa_N^2\le C_M\frac{R^3g_N^2}{\ell^2}=o_M(1)
\tag{20}
\]

to (10), under (1). The same holds throughout the Newton ball with twice the radius in (18).

Define the segment-averaged complete Jacobian

\[
\overline J=\int_0^1J(r+th)\,dt.
\tag{21}
\]

It remains symmetric with zero row sums. Applying the near/far proof directly to its averaged edge weights gives (15) for \(\overline J\) as well: the near annulus retains a positive rotated real part, phase loss is subadditive under averaging, and the far absolute tail has the same bound. This is stronger than merely averaging a bound for the pointwise transfer products, which would not by itself prove the needed assertion.

The exact fundamental theorem of calculus now gives

\[
h=-\overline J_{II}^{-1}f_I(r),
\qquad
f_E(r+h)-f_E(r)
=-\overline J_{EI}\overline J_{II}^{-1}f_I(r).
\tag{22}
\]

Consequently,

\[
\boxed{
\|f_E(r+h)-f_E(r)\|_1
\le(1+o_M(1))\|f_I(r)\|_1.
}
\tag{23}
\]

The algebraic sum of the exterior change equals \(\sum_{i\in I}f_i(r)\), in agreement with total pair-force conservation. Common trace centering changes neither conclusion.

## All-rank partially exact array

The corrected contour has \(M\) periodic seam locations, as is explicit in the placement \(p=\lfloor Mu\rfloor\) in [the coarse matching construction](finite-beta-coarse-cell-bulk-matching-35.md). Hence a seam radius \(\rho\) gives

\[
|I|\le2M(\rho+1).
\tag{24}
\]

Choose the fixed-stage coarse-force tolerance

\[
\zeta_M=M^{-4},
\qquad \rho_M=M.
\tag{25}
\]

For each fixed stage, first use the maximum-force matching theorem and its own sufficiently slow acoustic radius to obtain arrays with

\[
\|f(r)\|_\infty\le2\zeta_M
\tag{26}
\]

at every sufficiently large integer rank. The seam radius used for the exact solve is \(\rho_M\), independently of that approximate acoustic radius. At a fixed stage it is a fixed finite radius, so the preceding estimates and the partial Newton theorem apply after increasing the rank threshold. In particular, make the transfer factor in (23) at most two. Then

\[
\begin{aligned}
f_i(r+h)&=0&& (i\in I),\\
\|f(r+h)\|_\infty
&\le2\zeta_M+4|I|\zeta_M
\le2M^{-4}+8M(M+1)M^{-4}
=O(M^{-2}).
\end{aligned}
\tag{27}
\]

Finally take a sufficiently slow stage choice \(M=M(N)\to\infty\). Its thresholds enforce all the fixed-stage estimates above, \(\rho_M\le(\log N)^{1/4}\), the existing geometric diagonal bounds, and displacement smaller than any chosen vanishing fraction of the vector guard. After common trace centering this gives, at every sufficiently large integer rank,

\[
\boxed{
\begin{aligned}
&\sum_i r_i^{\rm part}=0,
&&f_i(r^{\rm part})=0\quad(i\in I_N),\\
&\max_i|f_i(r^{\rm part})|\longrightarrow0,
&&|I_N|\longrightarrow\infty,\\
&\max_i|\operatorname{Im}r_i^{\rm part}|\longrightarrow0,
&&\mu_N^{\rm part}\Longrightarrow(1-|r|)\mathbf1_{[-1,1]}\,dr,\\
&\min_{i\ne j,\,m\in\mathbb Z}|r_i^{\rm part}-r_j^{\rm part}-m|
\ge N^{-1-o(1)}.
\end{aligned}
}
\tag{28}
\]

The number of mass spacings solved exactly at each seam tends to infinity. Their fraction among all particles can still tend to zero. This construction repairs the previous loss of maximum-force control after exact seam elimination; it does not replace the remaining exterior equations by zero.

The complete force and its regulator are unchanged throughout. The unsolved problem is now the exterior Schur complement and its nonlinear equation, together with the later original-cycle and coefficient-asymptotic obligations. The theorem proves neither global criticality nor the entropy proposition in the authoritative input.
