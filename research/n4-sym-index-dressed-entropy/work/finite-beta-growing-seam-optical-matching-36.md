# Growing seam window for the optical correction

Date: 2026-10-23. The infinite optical join has a precise common logarithmic tail relative to its two periodic linear cells. This permits a quantitative match to the exact weak cell families on the corrected coarse contour. At every fixed coarse stage, the optical force is canceled uniformly on a seam window of radius $K/\log^B K$, rather than only at fixed particle labels. The construction agrees with the existing bulk placement outside twice that window.

The scalar endpoint quadrature defect is not canceled by this optical construction. A uniform acoustic correction and a global inverse remain separate inputs. All physical source coefficients and the original regulator are retained. The deduction awaits separate independent review.

The inputs are the [infinite join](finite-beta-infinite-optical-join-35.md), [seam geometry and physical force decomposition](finite-beta-seam-clearance-optical-scale-35.md), [weak cell branch](finite-beta-cell-imaginary-axis-strip-35.md), and [bulk placement](finite-beta-coarse-cell-bulk-matching-35.md).

## Periodic tail

Use $\Delta=E-I$ and

$$
(AV)_j=2\sum_{n\ne0}\frac{V_j-V_{j-n}}{n^2}.
\tag{1}
$$

Suppose the real forcing $c=\Delta R$ is periodic with zero mean on each sufficiently distant tail. Its two periods may differ; a fixed finite collection of exceptional sites is allowed. Choose bounded $R$, and let $R^\pm$ be its periodic tail extensions. Write

$$
\mu_\pm=\operatorname{mean}R^\pm,\qquad
J_R=\mu_+-\mu_-,\qquad
\Gamma=-\frac{iJ_R}{\pi}.
\tag{2}
$$

Let $U^\pm$ be the zero-mean periodic solutions of

$$
AU^\pm=2\pi i c^\pm.
\tag{3}
$$

These are also the derivatives at zero coupling of the corresponding trace-zero periodic cell branches, in lattice coordinates with unit spacing.

The canonical joined solution of the preceding note obeys

$$
\boxed{
V_j=U^\pm_j+\Gamma\log|j|+C+O(|j|^{-1}),
\qquad j\longrightarrow\pm\infty,
}
\tag{4}
$$

with the same constant $C$ on both tails. Moreover,

$$
\boxed{
\Delta(V-U^\pm)_j=\frac{\Gamma}{j}+O(j^{-2}).
}
\tag{5}
$$

Constants are uniform over any fixed finite collection of words, phases, and finite exceptional patterns. In particular, they can be chosen uniformly over the integer remainder choices at a fixed coarse stage.

Here is a direct proof, including the common constant. First omit finite exceptions. Let $H_j=\mathbf1_{\{j\ge0\}}$ and

$$
s=R^+-R^--J_R.
$$

After taking a common multiple of the two periods, $s$ is periodic with zero mean, and

$$
R=R^-+J_RH+Hs.
\tag{6}
$$

With the potential $G$ and $D=\Delta G$ of the preceding note, define the convergent period-grouped sums

$$
K_j=\sum_{k\ge0}D_{j-k}s_k,\qquad
P_j=\sum_{k\in\mathbb Z}D_{j-k}s_k.
\tag{7}
$$

Then

$$
V_j=U^-_j-U^-_0
-2\pi iJ_R(G_{j+1}-G_1)
-2\pi i(K_j-K_0),
\qquad
U^+=U^--2\pi iP.
\tag{8}
$$

The integral representation of $D$ gives $D_n=O(n^{-1})$ and $b_n:=D_n-D_{n-1}=O(n^{-2})$, with $D_n>0$ decreasing for $n\ge0$ and $b_n<0$ increasing for $n\ge1$. Let $B_\pm$ bound partial sums of $s$ on its positive and negative half-lines. Summation by parts gives, for $j\le-2$,

$$
|K_j|\le B_+D_{|j|-1},
\qquad
|\Delta K_j|\le B_+|b_{|j|-1}|,
\tag{9}
$$

and, for $j\ge0$,

$$
|K_j-P_j|\le B_-D_{j+1},
\qquad
|\Delta(K-P)_j|\le B_-|b_{j+2}|.
\tag{10}
$$

Finally,

$$
G_j=\frac{\log|j|}{2\pi^2}+g_0+O(j^{-2}),
\qquad
g_0=\frac{\gamma_{\mathrm E}+\log(2\pi)}{2\pi^2}.
\tag{11}
$$

Equations (8)–(11) prove (4)–(5), with

$$
C=-U^-_0+2\pi iJ_R(G_1-g_0)+2\pi iK_0.
\tag{12}
$$

A finitely supported addition to $R$ contributes a common constant plus $O(j^{-1})$, with first difference $O(j^{-2})$, so the assertion includes finite exceptions. Equivalently, finite exceptions in $c$ alter its primitive tail means and a finitely supported remainder.

## Lattice cutoff

The common constant permits a particularly efficient cutoff in the constant-spacing lattice. Let $\chi$ be smooth, equal to one on $[-1,1]$, and zero outside $[-2,2]$. For $L\ge2$, set $T_L=\Gamma\log L+C$ and

$$
V^{[L]}_j
=V_j+(1-\chi(j/L))
\left(U^{\operatorname{sgn}j}_j+T_L-V_j\right).
\tag{13}
$$

Then $V^{[L]}=V$ for $|j|\le L$, while outside $2L$ it is exactly the appropriate periodic linear response plus the same translation $T_L$. If $g_L=V^{[L]}-V$, then

$$
\boxed{
\|\Delta g_L\|_\infty\le\frac{C_*}{L},
\qquad
\|Ag_L\|_\infty\le\frac{C_*}{L}.
}
\tag{14}
$$

Indeed, (4)–(5) and one further difference of their summation-by-parts proof give

$$
\|\Delta^2g_L\|_\infty\le C_*L^{-2},
\qquad
|g_L(j+n)-g_L(j)|
\le C_*\log(1+|n|/L).
$$

In the symmetrized sum for $A$, use the second-difference estimate for $|n|\le L$ and the increment estimate for $|n|>L$. Both sums are $O(L^{-1})$. Thus the cutoff force has no logarithmic loss.

For matching a preassigned bulk translation gauge, one may instead cut off $V-U^\pm$ to zero. Its weaker bound $O(\log L/L)$ is also sufficient below.

## Physical scale

Fix $M$, its finite collection of words, and a chosen bulk cell family from the preceding construction. Put $K=N/M$, allowing nonintegral $K$. Near a seam label the uniform mass-grid sites by

$$
a\in\mathbb Z+\sigma,\qquad 0\le\sigma<1.
$$

The folded quantile position relative to that seam is

$$
X_a=\frac{\operatorname{sgn}(a)}M
y\!\left(\frac{|a|}{K}\right).
\tag{15}
$$

The reflected endpoint is used on the negative side. The contour detour is supported away from the seam, so these endpoint positions are unchanged. The source below is nevertheless computed from the actual chosen coarse law, including that detour.

Let $\mathfrak a_a$ be the complete optical source coefficient at $X_a$, as in the preceding seam theorem. To include a particle exactly at the seam, use the harmless regularization

$$
s_a=\frac1N y'\!\left(\frac{1+|a|}{K}\right),
\qquad
\lambda_a=N s_a\mathfrak a_a,
\qquad
\alpha_a=s_a\lambda_a.
\tag{16}
$$

Away from the first few sites this changes the actual local tangent and coupling by relative $O_M((1+|a|)^{-1}L_a^{-1})$, where

$$
L_a=1+\log\frac{K}{1+|a|}.
\tag{17}
$$

The identity $\lambda_a/(Ns_a)=\mathfrak a_a$ remains exact. The endpoint logarithm and its differentiated inverse give, uniformly for $1\ll |a|\ll K$,

$$
\begin{gathered}
|s_a|\asymp_M\frac1{NL_a},
\qquad
|\lambda_a|\asymp_M\frac1{L_a},
\qquad
|\alpha_a|\le\frac{C_M}{NL_a^2},\\
|\partial_a s_a|\le\frac{C_M|s_a|}{|a|L_a},
\qquad
|\partial_a\lambda_a|\le\frac{C_M|\lambda_a|}{|a|L_a}.
\end{gathered}
\tag{18}
$$

The source derivative is analytic and satisfies the same upper bounds after increasing $C_M$. In a fixed sufficiently small endpoint neighborhood the contour tangents lie in a common acute cone. Thus its chords have the corresponding lower bounds. For example, if $|b-a|\le |a|/2$,

$$
\left|X_b-X_a-s_a(b-a)\right|
\le
\frac{C_M|s_a|}{|a|L_a}
\left(|b-a|+|b-a|^2\right).
\tag{19}
$$

The first term allows for the regularization in (16). For indices on opposite sides, or with separated magnitudes, the chord has size at least a constant times the larger endpoint radius divided by $NL$ at that radius. These statements follow either by integrating (18) in the fixed cone or from the endpoint cumulative expansion. They are uniform in the original regulators at fixed stage.

Let $Q^\pm_s(\lambda)$ be the exact periodic displacement from the unit lattice on the selected weak cell branch. In a fixed disk about zero,

$$
Q^\pm_s(0)=0,\qquad
Q^\pm_s(\lambda)=\lambda U^\pm_s+O_{M,l}(\lambda^2),
\qquad
|\partial_\lambda Q^\pm_s|\le C_{M,l}.
\tag{20}
$$

The branch is the same one used by the bulk construction: local holomorphic uniqueness at the uniform polygon identifies the two near each endpoint.

## Matched displacement

Choose any fixed $B>0$, and put

$$
H=\log K,\qquad
J_K=\frac{K}{H^B},\qquad
R_K=H^2.
\tag{21}
$$

For large $K$, the whole interval $|a|\le2J_K$ lies in the weak cell disk, since $|\lambda_a|\le C_{M,l}/\log\log K$. Define

$$
W_a=V_a-U^{\operatorname{sgn}a}_a.
$$

The value chosen for the sign at an exceptional central site is immaterial if it is used consistently in both terms. Let $d_a^{\mathrm{bulk}}$ be the bulk displacement relative to the quantile $X_a$, with its actual cell-center placement. On the overlap $J_K\le|a|\le2J_K$, write

$$
e_a^{\mathrm{cen}}
=d_a^{\mathrm{bulk}}
-s_aQ^{\operatorname{sgn}a}_a(\lambda_a).
$$

Taylor expansion of the coarse contour within a fixed-length cell, together with (18)–(20), gives

$$
|e_a^{\mathrm{cen}}|
\le\frac{C_{M,l}|\alpha_a|}{|a|}.
\tag{22}
$$

This includes replacing the regularized site coupling by the actual cell-center coupling. The finitely many leftover sites lie strictly inside the inner window for sufficiently large $K$.

The optical displacement is

$$
\boxed{
\begin{aligned}
d_a={}&s_aQ^{\operatorname{sgn}a}_a(\lambda_a)
+\alpha_a\chi(a/J_K)W_a\\
&+(1-\chi(a/J_K))e_a^{\mathrm{cen}}.
\end{aligned}
}
\tag{23}
$$

The last term is only needed on the overlap and beyond it. Set $d=d^{\mathrm{bulk}}$ outside $2J_K$. This makes (23) agree exactly with the prior bulk placement there. Inside the inner window it is

$$
d_a=\alpha_aV_a
+s_a\left[Q^{\operatorname{sgn}a}_a(\lambda_a)
-\lambda_aU^{\operatorname{sgn}a}_a\right].
\tag{24}
$$

Thus its first-order optical forcing is the joined forcing, including finite exceptional color assignments.

Apply (23) at all seams and recenter the final array to trace zero. The new displacement satisfies

$$
\|d\|_\infty
\le \frac{C_{M,l}\log K}{N(\log\log K)^2}+\frac{C_{M,l}}N.
\tag{25}
$$

More relevant for clearance, its adjacent strain in each weak endpoint region tends to zero:

$$
\frac{|d_{a+1}-d_a|}{|X_{a+1}-X_a|}
\le\frac{C_{M,l}}{\log\log K}.
\tag{26}
$$

For the periodic part this follows from (20). For the joined tail use (5), the derivative of $\alpha$, and the cutoff derivative. In the fixed central region use the global bounded-strain estimate for $V$. The acute-cone chord bound turns the adjacent estimate into a pair estimate throughout the endpoint window. Pairs farther apart are protected by their coarse chord and (25). The existing bulk guard therefore survives after decreasing its fixed-stage constant. This argument uses relative strain; the displacement in (25) need not be smaller than the minimum gap.

## Uniform optical force estimate

Let $f_N$ be the complete normalized physical force, and let $r^0$ be the original quantile array with the same lift colors. Let $r^{\mathrm{opt}}$ have displacement (23), the existing bulk placement away from the seams, and final trace recentering. The actual color forcing is $c_a=x_p-e_a$ on the corresponding side, including its finite leftover choices.

At every fixed stage, for all sufficiently large integer ranks,

$$
\boxed{
\max_{\text{seams}}\ \max_{|a|\le2J_K}
\left|
f_{N,a}(r^{\mathrm{opt}})
-f_{N,a}(r^0)
+2\pi i\mathfrak a_a c_a
\right|
\le
C_{M,l,B}\left[
\frac{(\log\log K)^2}{\log K}
+\frac{\log^{B+2}K}{K}
\right].
}
\tag{27}
$$

Here the source coefficient and all cell parameters keep their actual regulator dependence. The estimate is for the force increment, so it does not silently discard the scalar quadrature force of $r^0$.

The proof separates two ranges.

* For $|a|\le R_K$, freeze the tangent and coefficient at one regularized central site, and split the interaction sum at $T_K=H^4$. The endpoint expansion gives relative gap and coefficient errors $O_{M,l}(\log H/H)$ on $|b|\le T_K$. The joined solution has the translation-uniform increment bound
  $|V_a-V_b|\le C_{M,l}\log(2+|a-b|)$, which follows directly from its potential representation. Summing the linear errors against $|a-b|^{-2}$ gives at most $C_{M,l}(\log H)^2/H$. The correction $Q-\lambda U$ in (24) and the quadratic rational-force remainder each contribute $O_{M,l}(H^{-1})$. For the latter, use the summability of $\log^2(2+|n|)/|n|^3$. The tails beyond $T_K$ contribute $O_{M,l}(\log T_K/T_K)$: the bound $|d_b|\le C_{M,l}\log(2+|b|)/(NL_b^2)$ cancels the $L_b^2$ in the inverse-square chord bound. The frozen join equation $AV=2\pi ic$ supplies the required cancellation.

* For $R_K\le|a|\le2J_K$, freeze the exact nonlinear periodic cell at $a$ and split at $|b-a|=|a|/2$. Its infinite rational force increment is exactly $-2\pi i\lambda_a c_a/(Ns_a)=-2\pi i\mathfrak a_a c_a$. On the local part, (18)–(20) control the changing tangent and coupling. The extra tail displacement has increments bounded by
  $C_{M,l}|\alpha_a||b-a|\log(2+|a|)/|a|$, including the cutoff region. For
  $F(d,v)=(d+v)^{-1}-d^{-1}$, the protected gap gives
  $|\partial_vF|\le C|d|^{-2}$ and
  $|\partial_dF|\le C|v||d|^{-3}$.
  These estimates compare the actual optical force increment with the frozen nonlinear one and give
  $C_{M,l}\log^2(2+|a|)/|a|$ after summation. The centering term (22) contributes $O_{M,l}(|a|^{-1})$. The remote actual and frozen tails contribute $O_{M,l}(\log(2+|a|)/|a|)$ by the same chord estimate. Exact nonlinear cells are used here; no $O(\lambda_a)$ frozen-cell remainder is retained.

The rational-to-cotangent difference is analytic in each small endpoint neighborhood and contributes $O_{M,l}(\|d\|_\infty)$. All remaining distant interactions obey the smooth or chord estimates above. The complete Gaussian and modular source changes are also $O_{M,l}(\|d\|_\infty)$ on the protected physical strip. These bounds are smaller than the right side of (27). Taking the maximum of the two ranges, and using (21), proves (27). The displayed rate is conservative.

Finite exceptional color patterns alter only the fixed-stage constants in the central calculation. A mass-grid offset, including a particle at the seam itself, is covered by (16). Thus this optical estimate introduces no denominator subsequence.

## Remaining acoustic term

The prior particlewise force decomposition now yields, uniformly in the growing seam window,

$$
f_{N,a}(r^{\mathrm{opt}})
=\Delta_N^{\mathrm{quantile}}(a)
+\overline f_{\mathrm{coarse}}(a)
+O_{M,l,B}\!\left(
\frac{(\log\log K)^2}{\log K}
+\frac{\log^{B+2}K}{K}
\right).
\tag{28}
$$

Here $\Delta_N^{\mathrm{quantile}}$ is the actual cotangent sum minus its coarse principal-value integral, with the actual mass-grid offset. In the equally populated divisible case it is the $\Delta_K$ of the preceding seam note; no such finite addition-identity reduction is assumed for general integer ranks. The source quadrature error $O_{M,l}(N^{-1})$ is absorbed. For the exact coarse contour, the conditional average $\overline f_{\mathrm{coarse}}$ vanishes; for the small contour detour it has the prescribed maximum-norm tolerance.

Equation (28) is the useful input for an acoustic seam correction and a global parametrix. It gives actual particle positions, matches the exact bulk cell family, retains the vector guard, and removes the optical maximum-force obstruction on a growing interval. It does not itself bound or cancel $\Delta_N^{\mathrm{quantile}}$ uniformly, prove a global inverse, establish an exact finite-rank critical point, or determine original-cycle incidence.
