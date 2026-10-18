# Isolated scalar star norm

Date: 2026-10-18. An isolated arc–side star of the original scalar kernel has a quantitative local absolute-integral bound as the two scalar parameters coalesce. Retaining the leaf–leaf Haar zeros gives one logarithm for a single orientation and at most two logarithms for mixed orientations. The estimate is uniform in the direction of the complex scalar splitting and in coalescing radial levels. It permits an arbitrary bounded holomorphic source on the fixed patch. Additional polar divisors are excluded; this is a local estimate, not a bound for the complete attached current or its signed core. The new deduction awaits independent review.

## Local configuration

Use the kernel of [double-scalar-sector-support.md](double-scalar-sector-support.md):

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$

Choose a local logarithm and write

$$
t=q e^\delta,\qquad u=q e^{-\delta},\qquad
0<|\delta|<\delta_0.
\tag{2}
$$

Here $q$ denotes the mean scalar parameter, not an angular fugacity. Let the radial-side coordinate be $z=e^{\rho+i\theta}$. There are $m$ leaves of positive orientation and $n$ of negative orientation:

$$
x_i=zq e^{w_i},\quad w_i=c_i-\rho+i\eta_i,
\qquad
y_j=zq^{-1}e^{v_j},\quad v_j=d_j-\rho+i\zeta_j.
\tag{3}
$$

The constants $c_i,d_j$ are real. Thus each $x_i$ or $y_j$ moves on a fixed circular arc while $z$ moves on a radial segment. Integrate over a bounded product of real intervals

$$
\mathcal P=I\times\prod_{i=1}^m J_i\times\prod_{j=1}^n K_j
\tag{4}
$$

in $(\rho,\eta,\zeta)$. All centered leaf coordinates in (3) must remain in one fixed small complex patch about zero. Restrictions to measurable subsets of this product satisfy the same upper bounds. The logarithmic contour measures differ from the real measures in (4) only by fixed normalization factors.

The star includes every interaction between its center and leaves and every interaction between its leaves:

$$
\begin{aligned}
S_{m,n}={}&
\prod_i Q(qe^{w_i})\prod_j Q(q^{-1}e^{v_j})
\prod_{i<k}Q(e^{w_i-w_k})
\prod_{j<\ell}Q(e^{v_j-v_\ell})\\
&\times\prod_{i,j}Q(q^2e^{w_i-v_j}).
\end{aligned}
\tag{5}
$$

In particular, the leaf–leaf factors must remain present before taking absolute values. Put $M=m+n\ge1$. Let $H$ be holomorphic on a neighborhood of the full fixed configuration patch, with a uniform bound $\|H\|_\infty$. Parameters and other coordinates may occur in $H$ if this bound and neighborhood persist. No derivative norm of $H$ is used.

## Isolation and patch hypothesis

The intended scalar region is near the nontrivial cubic phase. The following precise local hypotheses suffice. On a fixed complex neighborhood, including $\delta=0$, require bounded holomorphic factorizations

$$
Q(q^{\pm1}e^w)
=\frac{A_\pm(w,\delta)}{(w-\delta)(w+\delta)},
\qquad |A_\pm|\le C_s,
\tag{6}
$$

$$
Q(e^h)=h^2B(h,\delta),\qquad |B|\le M_0,
\tag{7}
$$

and, when both orientations occur,

$$
Q(q^2e^h)=hC(h,\delta),\qquad |C|\le M_1.
\tag{8}
$$

These are factorizations by bounded holomorphic factors, which may vanish. They follow directly from (1) if every denominator other than the displayed center–leaf factors has a fixed positive clearance on the patch. For example, take $q$ in a fixed compact neighborhood of a nontrivial cubic phase, bounded away from $q=1$ and $q^2=1$. For mixed orientations also keep $q^3$ a fixed positive distance from one, then choose the patch and $\delta_0$ sufficiently small. More generally, it is the denominator clearance on the whole patch, rather than the center value alone, that is required.

The zero in (8) is exact: $tu=q^2$, so $1-tu/(q^2e^h)=1-e^{-h}$. It has no error proportional to $\delta$. At $q^3=1$, two other denominators in this same factor can vanish. Such a collision is not an isolated star covered by (8). The single-orientation argument does not require (8); its possible cubic numerator zero only improves the estimate.

Let $R$ bound the diameter of the centered leaf patch. Shrink that fixed patch, if necessary, to impose the first inequality below for every star and the second for a mixed star:

$$
M_0R^2\le1,\qquad M_1R\le1
\quad\text{when }mn>0.
\tag{9}
$$

All constants below may depend on this fixed patch, its interval bounds, $C_s,M_0,M_1$, and the denominator clearances. They do not depend on $m,n$, the direction or magnitude of sufficiently small nonzero $\delta$, or the radial levels $c_i,d_j$ as long as the stated patch containment holds. In particular, no positive separation between those levels is required. The constants are not asserted to remain bounded when an excluded divisor approaches the patch.

## Bound

Choose a fixed $B_*\ge1$ large enough for the coordinate intervals and restrict $|\delta|<\min(\delta_0,1/2)$. Set

$$
L=1+\log\frac{B_*}{|\delta|}.
\tag{10}
$$

There is a constant $C_{\rm geom}\ge1$, with the scope just specified, such that

$$
\boxed{
\int_{\mathcal P}|H S_{m,0}|
\le \|H\|_\infty C_{\rm geom}^{m}m^2 L
\qquad(m\ge1),
}
\tag{11}
$$

with the same bound for $S_{0,m}$, and

$$
\boxed{
\int_{\mathcal P}|H S_{m,n}|
\le \|H\|_\infty C_{\rm geom}^{m+n}m^2n^2 L^2
\qquad(m,n\ge1).
}
\tag{12}
$$

Since $t-u=2q\sinh\delta$ and $q$ stays in the fixed compact scalar region, $|\delta|$ and $|t-u|$ are comparable. Thus (11)–(12) are the claimed logarithmic regularizations. Their coefficient loss is smaller than $\exp[O(M\log(M+1))]$.

## Resolvent estimate

Here are the elementary estimates used in both proofs. Constants are uniform in bounded real shifts $c$ and in complex $a$ in a fixed bounded set. A simple-pole angular integral satisfies

$$
T_{c,a}(\rho)
:=\int_J\frac{d\eta}{|c-\rho+i\eta-a|}
\le C\left[1+\log_+\frac{B_*}{|\rho-(c-\Re a)|}\right],
\qquad
\|T_{c,a}\|_{L^p(I)}\le Cp\quad(p\ge1).
\tag{13}
$$

The first inequality follows by integrating $(s^2+\eta^2)^{-1/2}$ after translation. The second follows from the elementary exponential moment of $\log(B_*/s)$. Consequently any product of at most four such profiles has uniformly bounded integral, by Hölder's inequality. The shifts may coincide.

For a double-color pole, put $\epsilon=|\delta|$ and

$$
A_{c,\delta}(\rho)
:=\int_J
\frac{d\eta}{|(c-\rho+i\eta-\delta)(c-\rho+i\eta+\delta)|}.
\tag{14}
$$

Uniformly in the complex direction of $\delta$,

$$
\|A_{c,\delta}\|_{L^1(I)}\le CL,
\qquad
\|A_{c,\delta}\|_{L^2(I)}\le C\epsilon^{-1/2}.
\tag{15}
$$

For the first bound, integrate in the complex $w$-plane. The disks $|w\mp\delta|<\epsilon/2$ and the remaining region $|w|<3\epsilon$ contribute $O(1)$. Outside this region the integrand is at most $C/|w|^2$, whose planar integral is logarithmic. This argument uses only the distance $2\epsilon$ between the two poles.

For the second bound, the same near-pole and far-region decomposition, followed by angular integration, gives

$$
\begin{aligned}
A_{c,\delta}(\rho)\le{}&
\frac{C}{\epsilon+|\rho-c|}\\
&+\frac C\epsilon\sum_{\sigma=\pm1}
\mathbf1_{|\rho-(c+\sigma\Re\delta)|<\epsilon}
\left[1+\log_+\frac{C\epsilon}{|\rho-(c+\sigma\Re\delta)|}\right].
\end{aligned}
\tag{16}
$$

Every term has squared integral $O(\epsilon^{-1})$. Translations of the angular pole positions do not change these bounds.

Finally, a double-color profile times one simple-pole profile obeys

$$
\int_I A_{c,\delta}(\rho)T_{d,a}(\rho)\,d\rho\le CL^2.
\tag{17}
$$

To see this without assuming separated shifts, take $p=1+1/L$ and $p'=L+1$. Interpolation between the two bounds in (15) yields

$$
\|A_{c,\delta}\|_{L^p}
\le CL\epsilon^{-1/(L+1)}\le CL,
\tag{18}
$$

where the last constant is enlarged by an absolute factor, since $B_*\ge1$. Equation (13) gives $\|T_{d,a}\|_{L^{p'}}\le CL$, and Hölder proves (17). These arguments establish uniformity for arbitrary complex directions of $\delta$, including $\Re\delta=0$.

## Cofactor reduction

Write $\Delta(w)=\prod_{i<j}(w_j-w_i)$. The exact identity

$$
\frac{\Delta(w)}{\prod_k(w_k-a)}
=\sum_i(-1)^{i+1}\frac{\Delta(\widehat w_i)}{w_i-a}
\tag{19}
$$

follows by writing the Vandermonde determinant with columns $1,w-a,(w-a)w,\ldots$ and expanding its first column. Empty minors equal one. Applying (19) at $a=\delta$ and $a=-\delta$ gives

$$
\frac{\Delta(w)^2}{\prod_k(w_k^2-\delta^2)}
=\sum_{i,j}(-1)^{i+j}
\frac{\Delta(\widehat w_i)\Delta(\widehat w_j)}
{(w_i-\delta)(w_j+\delta)}.
\tag{20}
$$

This introduces no negative power of the splitting. Each minor product has degree $(m-1)(m-2)$. By (9), for $m\ge2$,

$$
M_0^{\binom m2}
|\Delta(\widehat w_i)\Delta(\widehat w_j)|
\le M_0^{m-1}(M_0R^2)^{(m-1)(m-2)/2}
\le \max(1,M_0)^{m-1}.
\tag{21}
$$

The case $m=1$ is immediate. Thus the apparent quadratic number of bounded leaf-pair factors costs only $C^m$ after the Haar zeros are retained.

For one orientation, (6), (7), and (20) reduce the absolute integral to $m^2$ terms. A term with $i=j$ has one double-color pole, bounded by (15). A term with $i\ne j$ has two distinct simple-pole leaves, bounded by (13) and Hölder. All other angular integrations contribute at most $C^m$. This proves (11).

## Mixed orientation

Apply (20) independently to the $w$ and $v$ groups. There are $m^2n^2$ terms. In each group the two surviving denominator factors lie either on distinct leaves or on one double-color leaf. The original cross-group factors are still present. By (8)–(9), each has absolute value at most one; any selected cross factor can instead be bounded by $M_1|w_a-v_b|$.

If neither group has a double-color leaf, there are four distinct simple-pole leaves. Equation (13) and Hölder bound their integral uniformly.

If one group has a double-color leaf $w_a$, select a surviving simple pole $v_b-\sigma\delta$ from the other group and retain their cross zero. The inequality

$$
|w_a-v_b|
\le |w_a-\sigma\delta|+|v_b-\sigma\delta|
\tag{22}
$$

splits the bound into two terms. The first cancels one factor of the double-color pole, leaving three distinct simple-pole leaves. The second cancels the selected pole in the other group, leaving one double-color leaf and one simple-pole leaf. They are bounded by (13) and (17), respectively. The same argument applies with the groups reversed.

If both groups have a double-color leaf, retain the cross zero between those two leaves and use (22) with either sign. Each term has one double-color leaf and one simple-pole leaf, so (17) applies. All unused cross factors remain bounded by one. The remaining constants are absorbed into $C_{\rm geom}^{m+n}$. This proves (12).

## Sharpness and scope

The single logarithm is already present for one leaf. The squared logarithm is sharp for one leaf of each orientation when their radial centers coincide and the remaining analytic factors are nonzero. Take real $\delta>0$, $w=-\rho+i\eta_1$, $v=-\rho+i\eta_2$, and a sufficiently small fixed $r>0$. On

$$
2\delta\le\rho\le r/8,\qquad
|\eta_1|\le\rho,\qquad
4\rho\le\eta_2\le r,
\tag{23}
$$

the mixed model $|w-v|/(|w^2-\delta^2|\,|v^2-\delta^2|)$ has integral bounded below by

$$
c\int_{2\delta}^{r/8}\frac1\rho
\log\frac r{4\rho}\,d\rho
\asymp \log^2\frac r\delta.
\tag{24}
$$

Nonvanishing analytic factors preserve this lower bound after shrinking the patch. Thus the theorem supplies a regularized absolute norm, not a finite absolute norm at $\delta=0$.

A bounded holomorphic external factor, including a source obtained after a signed-core operation, transfers directly through $\|H\|_\infty$. If that factor has a pole canceling one of the retained Haar or cross zeros, it must be incorporated into a larger local polar model before this theorem can be used. Root–inner-wall poles, additional returning divisors, a global covering with uniform constants, and the norm of the signed core are outside the result. No absolute estimate of separate confluent residue histories follows from it.
