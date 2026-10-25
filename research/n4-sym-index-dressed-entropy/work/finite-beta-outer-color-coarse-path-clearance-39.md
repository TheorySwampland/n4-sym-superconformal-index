# Actual coarse-path clearance for the outer color cell

Date: 2026-10-25. The two outermost color fractions in the triangular assembly admit explicit primitive one-minority cells whose complete Bloch symbols are nonsingular along the actual complete-source coarse coupling path, for every sufficiently large coarse stage. No coupling detour is needed for these two fractions. The proof includes the part of the path outside the unit coupling disk: its real crossing passes beyond the entire nearby spectral-zero segment.

This is an actual-path application of the [one-minority positive expansion](finite-beta-one-minority-bloch-positive-expansion-39.md) and its [boundary-clearance theorem](finite-beta-one-minority-bloch-boundary-scaling-39.md). It retains every source mode and the original regulator through the [exact coarse contour](finite-beta-exact-coarse-contour-correction-34.md). The intermediate color fractions, changes between different cells, and the growing-stage global inverse remain open. The new deduction awaits independent review.

## Primitive cell at the outer fraction

The [bulk construction](finite-beta-coarse-cell-bulk-matching-35.md) uses

$$
x_p=\frac{p+1/2}{M},\qquad L=4M,\qquad 0\le p<M.
\tag{1}
$$

At $p=0$, the minority fraction is $1/(2M)$. Choose a primitive cell with

$$
l=2M,\qquad k=l-1=2M-1,
\tag{2}
$$

one minority label and $k$ majority labels. Repeating it twice gives exactly the required period-$4M$ color count. Exchanging the two colors handles $p=M-1$. That exchange changes the sign of the coupling; the determinant below depends on its square and is unchanged.

In the gauge placing the singleton root at one, the cell polynomials are

$$
A(z)=z-1,\qquad
B(z)={}_2F_1(-k,1-\lambda;-k-\lambda;z),
\tag{3}
$$

with an irrelevant common scalar normalization of $B$. The singleton can be assigned either color using the preceding sign change. Equation (3) solves the complete frozen cell equation. In a neighborhood of the closed unit disk punctured at $\lambda=\pm1$, the roots are nonzero, simple, and disjoint: the constant coefficient is one, the value at one follows from Chu–Vandermonde, and the hypergeometric differential equation excludes a double root away from its regular singular points. The degree loss or normalization pole at $\pm1$ is not silently crossed.

Put $s=\theta(1-\theta)$ for $0\le\theta\le1$, and let $\mathsf M_\lambda(\theta)$ be the normalized primitive Bloch matrix, so that its physical frozen symbol is $\pi^2E\mathsf M E^{-1}$. The exact determinant is

$$
\det\mathsf M_\lambda(\theta)
=\left(\frac4{l^2}\right)^l(-1)^l
sP_k(s,\lambda^2).
\tag{4}
$$

Two results from the linked cell notes will be used. First, $P_k(s,u)\ne0$ for $|u|\le1$ and $0<s\le1/4$. Second, writing $N_k=k!(k-1)!$, the exact local bound is

$$
\boxed{
\frac{|P_k(s,u)|}{N_k}
\ge\frac7{26}\operatorname{dist}
\left(k^2(u-1),[0,1/2]\right),
\quad |u-1|\le\frac14,\quad0\le s\le\frac14.
}
\tag{5}
$$

The disk in (5) has exactly one zero at each frequency. It is real, and for $s>0$ it obeys

$$
0<k^2(u_k(s)-1)<2s\le\frac12.
\tag{6}
$$

The endpoint value is $u_k(0)=1$. Thus the physical danger near $\lambda=1$ is a short real segment, rather than an unspecified complex discriminant neighborhood.

## Complete physical coupling

Let $\epsilon=1/M$. The exact density and optical coefficient from the [seam formula](finite-beta-seam-clearance-optical-scale-35.md) satisfy

$$
\rho(y)=1+b(y)-\frac{i\epsilon}{\pi}\mathfrak a(y)L(y),
\qquad
L(y)=\log(2\sin\pi y),
\tag{7}
$$

$$
|\mathfrak a-1|\le K_M,\quad |b|\le K_M,\qquad
K_M=\frac{100\,400^{-M}}{(1-5\,400^{-M})^2}.
\tag{8}
$$

These bounds hold on the common contour domain, uniformly in the original $\delta_N=\beta/N^2$. Write

$$
F(y)=\int_0^y\rho(z)\,dz,\qquad y_M(t)=F^{-1}(t),
\qquad
\Sigma(y)=\frac{1+b(y)}{\mathfrak a(y)}.
\tag{9}
$$

The actual coupling is

$$
\boxed{
\lambda_M(t)=
\left[\Sigma(y_M(t))-\frac{i\epsilon}{\pi}L(y_M(t))\right]^{-1},
\qquad |\Sigma-1|\le3K_M.
}
\tag{10}
$$

Dependence on $N$ is suppressed in the notation but retained in every estimate. The contour is reflection symmetric, $\lambda_M(1-t)=\lambda_M(t)$, and both endpoint limits of the coupling are zero. Its inverse $D_M=\lambda_M^{-1}$ has

$$
1-\epsilon-3K_M<\operatorname{Re}D_M
<1+\epsilon+3K_M.
\tag{11}
$$

In particular $\operatorname{Re}\lambda_M>0$ on the open parameter interval.

Every portion outside the unit coupling disk is uniformly near one as $M\to\infty$. Indeed, if $|\lambda_M|\ge1$, then $|D_M|\le1$, and (11) gives

$$
|D_M-1|^2
=|D_M|^2-2\operatorname{Re}D_M+1
\le2\epsilon+6K_M.
\tag{12}
$$

The real part in (11) also bounds $|D_M|$ below. Hence

$$
|\lambda_M-1|=O(M^{-1/2}),
\qquad
|\lambda_M^2-1|=O(M^{-1/2})
\tag{13}
$$

uniformly over that whole portion, including any endpoint-scale transition. For sufficiently large $M$, it lies in the fixed disk of (5). No expansion of the endpoint logarithm is used in (12).

## Location of the real crossing

Define the real primitive

$$
I(t)=\int_0^t\log(2\sin\pi x)\,dx,
\qquad 0<t<1.
\tag{14}
$$

On every compact subinterval of $(0,1)$, the full-source bounds and the inverse cumulative relation give uniform analytic expansions

$$
F(y)=y-\frac{i\epsilon}{\pi}I(y)+O(K_M),
\tag{15}
$$

$$
y_M(t)=t+\frac{i\epsilon}{\pi}I(t)
-\frac{\epsilon^2}{\pi^2}I(t)L(t)
+O(\epsilon^3+K_M).
\tag{16}
$$

The error and its fixed finite derivatives are uniform there. The source error in (15) follows by integrating (7): its bounded analytic coefficients multiply either one or the integrable logarithm. Cauchy estimates on a slightly larger compact neighborhood give the derivative bounds needed to invert (15).

Substitution into (10) gives

$$
\boxed{
\lambda_M(t)=
1+\frac{i\epsilon}{\pi}L(t)
-\frac{\epsilon^2}{\pi^2}
\left[L(t)^2+I(t)L'(t)\right]
+O(\epsilon^3+K_M).
}
\tag{17}
$$

All displayed functions of real $t$ are real. A real coupling therefore occurs near $t_0=1/6$ and its reflection, where $L(t_0)=0$ and $L'(t_0)=\pi\sqrt3$. More precisely, the two reflection-related real crossings satisfy

$$
t_M=t_0+O(M^{-2}+MK_M),\qquad
\boxed{\lambda_M(t_M)=1+\frac{C}{M^2}
+O(M^{-3}+K_M),}
\tag{18}
$$

where

$$
\boxed{
C=-\frac{\sqrt3}{\pi}
\int_0^{1/6}\log(2\sin\pi x)\,dx>\frac1{12}.
}
\tag{19}
$$

To see that these exhaust the possible real crossings for large $M$, $\operatorname{Im}D_M=0$ requires $\operatorname{Re}L(y_M)=O(MK_M)$. The established uniform closeness $y_M(t)-t=O(M^{-1})$ places every such point in fixed small neighborhoods of $1/6$ and $5/6$. The endpoint regions have $|2\sin\pi y_M|<1$ and give none. On each indicated neighborhood, $L'$ is separated from zero and (17), with its derivative bound, gives one simple crossing. Reflection identifies their coupling values.

The strict bound in (19) is elementary. Since $\sin\pi x\le\pi x$,

$$
C\ge\frac{\sqrt3}{6\pi}
\left[1-\log\frac\pi3\right].
\tag{20}
$$

Using $\sqrt3>5/3$, $\pi<22/7$, and $\log(\pi/3)<\pi/3-1<1/21$, the right side is greater than $175/2079>1/12$. Its numerical value is approximately $0.0890577959$, but that number is not used for clearance.

The real spectral-zero segment from (6) satisfies

$$
\lambda_k(s)-1<\frac{s}{k^2}
\le\frac1{4(2M-1)^2}
=\frac1{16M^2}+O(M^{-3}).
\tag{21}
$$

Thus the actual crossing in (18) passes to the right of the entire segment by a strict $M^{-2}$ margin. Avoiding only the point $\lambda=1$ would have been an insufficient argument.

## Uniform scaled separation along the whole path

The preceding comparison can be strengthened without restricting to exactly real coupling. For every sufficiently large $M$, uniformly in the original regulators,

$$
\boxed{
\operatorname{dist}
\left(k^2(\lambda_M(t)^2-1),[0,1/2]\right)
\ge\frac1{12},
\qquad 0\le t\le1.
}
\tag{22}
$$

Here is a sequential proof supplying a uniform stage threshold. Suppose that (22) failed along $M_j\to\infty$, at parameters $t_j$ and allowed regulators. Then $k_j^2(\lambda_j^2-1)$ stays in a bounded neighborhood of $[0,1/2]$. The positive real part and (11) imply $\lambda_j=1+O(M_j^{-2})$ and $D_j=1+O(M_j^{-2})$. Equation (10), with $K_M=o(M^{-r})$ for every fixed $r$, gives

$$
L(y_M(t_j))=O(M_j^{-1}).
\tag{23}
$$

Therefore $t_j$ approaches $1/6$ or $5/6$, and (16) improves this to $t_j-t_0=O(M_j^{-1})$ after reflection. Taking the real part of (17) then yields

$$
\operatorname{Re}
\left[k_j^2(\lambda_j^2-1)\right]\longrightarrow8C>\frac23.
\tag{24}
$$

But distance less than $1/12$ to $[0,1/2]$ would force that real part below $7/12$. This contradiction proves (22). The argument is uniform in $N$ because every discarded full-source term has the common bound (8).

## Actual-path determinant margin

If $|\lambda_M^2-1|\le1/4$, (5) and (22) give

$$
\frac{|P_k(s,\lambda_M^2)|}{k!(k-1)!}
\ge\frac7{312}.
\tag{25}
$$

If $|\lambda_M^2-1|>1/4$, (13) excludes $|\lambda_M|>1$ once $M$ is large. Put $u=\lambda_M^2$, so $|u|\le1$. The positive expansion and its common-sector bound give, with a universal $c_*>0$,

$$
|P_k(s,u)|\ge c_*(k+1)
\left|\prod_{j=1}^k(j^2-u)\right|.
\tag{26}
$$

Since $|j^2-u|\ge j^2-1$ for $j\ge2$, division by $k!(k-1)!$ bounds (26) below by

$$
\frac{c_*(k+1)^2}{2}|1-u|
>\frac{c_*(k+1)^2}{8}.
\tag{27}
$$

This exceeds $7/312$ for sufficiently large $M$. Consequently the whole path, every physical frequency, and the original regulator satisfy

$$
\boxed{
\frac{|P_{2M-1}(s,\lambda_M(t)^2)|}
{(2M-1)!(2M-2)!}\ge\frac7{312},
\qquad 0\le s\le\frac14,\quad0\le t\le1,
}
\tag{28}
$$

for all sufficiently large stages. At $s=0$ this is an optical determinant margin; the universal translation factor has already been removed.

The path avoids $\lambda=\pm1$ and every other nearby exceptional integer in (3), and is retraced under $t\mapsto1-t$. Thus its regular cell roots and logarithms can be continued coherently along the whole interval and return to their starting values. Trace centering only changes their common logarithmic translation. All root and gauge bounds are finite at each fixed stage, uniformly for the allowed regulators.

The nonvanishing determinant, the universal simple acoustic mode, and compactness therefore give

$$
\sup_{t,\ 0<\theta<1}
\theta(1-\theta)
\|J_{\lambda_M(t)}(\theta)^{-1}\|
\le C_M<\infty,
\tag{29}
$$

with a finite zero-frequency optical inverse as well. The constant in (29) can depend on the stage: (28) alone does not control all singular values or the logarithmic gauges uniformly in $M$.

Repeating the primitive cell twice does not introduce a new zero. The period-$4M$ Bloch decomposition splits into the primitive frequencies $\theta/2$ and $(\theta+1)/2$; at $\theta=0$, only the primitive translation remains neutral. Thus the same no-extra-zero statement applies to the color counts used in the actual assembly.

## Remaining scope

This closes the frozen Bloch nonzero hypothesis for the two outermost color fractions on the undetoured complete-source path, including its exterior excursion near $\lambda=1$. Sufficiently small contour adjustments preserve this property at each fixed stage, so these choices are compatible with detours still needed for other fractions.

The result does not close the intermediate color fractions, provide a stage-uniform bound in (29), or invert the full nonperiodic particle array. The [variable-cell compactness theorem](finite-beta-variable-cell-compactness-39.md) still has its coarse injectivity and growing-stage obligations. No exact global stationary configuration, physical-cycle noncancellation, or coefficient-window entropy follows from (28) alone.
