# A uniform modular collar for the basic Bethe sector

Date: 2026-10-20. In a fixed modular collar, every noncoincident solution of the actual reduced Bethe equations is the basic equally spaced configuration. The final collar allows logarithmic radial width \(14\), slightly less than half the dual elliptic period. The proof first gives a contraction in the smaller collar with modulus ratio \(100\), then excludes solutions between these two widths by an extremal-root estimate. The result is uniform in rank and on the full regulator interval \(0\le\delta\le10^{-2}\), so it applies to \(\delta_N=\beta/N^2\).

This classifies all Bethe solutions in the collar, rather than only the local neighborhood of the known basic solution. The logarithmic Jacobian is uniformly invertible at all its solutions, including the coincident solutions before the vector numerator is inserted. Consequently no continuous Bethe family passes through this collar. Coincident solutions have zero ordinary local residue, and the nonzero local Bethe sum in the collar is precisely the basic sector with its known center and Weyl multiplicity.

The theorem does not estimate the complementary Bethe current. A nonbasic configuration must leave the collar, but one escaping eigenvalue is already enough to do so. No macroscopic escape count or action gap is proved. These new deductions await independent review.

## Modular multiplier

Use the physical parameters of [the basic Bethe sector](finite-beta-basic-bethe-sector.md):

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}
+\frac{i(\beta-\delta/2)}{2\pi}.
\tag{1}
$$

Set

$$
Q=e^{-2\pi i/\tau},\qquad
X_a=e^{-2\pi i\Delta_a/\tau},\qquad
Y_a=Q/X_a,\qquad X_1X_2X_3=Q.
\tag{2}
$$

For an additive holonomy \(u\), write its dual multiplicative coordinate as
\(w=e^{2\pi i u/\tau}\). If \(u=\tau s\), the full pair-transport multiplier has the exact modular form

$$
\mathscr R(w)
=-w\prod_{a=1}^3
\frac{\theta_Q(X_a/w)}{\theta_Q(X_aw)}.
\tag{3}
$$

This is the multiplier \(R(p^s)\) in [the folded Hessian calculation](finite-beta-triangular-folded-hessian.md), equation (10). Its elliptic derivation retains the complete physical source. In particular \(\mathscr R(w^{-1})=\mathscr R(w)^{-1}\), and \(\mathscr R(Qw)=\mathscr R(w)\).

On the annulus \(100^{-1}\le |w|\le100\), the theta products give a single-valued analytic correction:

$$
\boxed{
\mathscr R(w)=-w\,e^{h(w)},\qquad
h(w)=\sum_{n\ge1}c_n(w^n-w^{-n}),\qquad
c_n=\frac{\sum_a(X_a^n-Y_a^n)}{n(1-Q^n)}.
}
\tag{4}
$$

Thus \(h(w^{-1})=-h(w)\). The factors \(-w\) and \(e^{h(w)}\) in (4) are exact, including their phases; no logarithm of \(-w\) is chosen globally.

The uniform numerical room can be bounded using elementary rational estimates. On \(0\le\delta\le10^{-2}\),

$$
|X_1|<\frac1{400},\qquad
|X_2|=|X_3|<\frac1{180000}.
\tag{5}
$$

These follow directly from

$$
|X_1|=e^{-\pi\sqrt{15}/2-15\delta/4},\qquad
|X_2|=e^{-\pi\sqrt{15}+15\delta/8}.
$$

The identities \(Y_a=X_bX_c\) and \(Q=X_1X_2X_3\) bound all remaining moduli. For \(\mathfrak a=\log100\), define

$$
\mathfrak L=
\sum_{n\ge1}
\frac{\sum_a(|X_a|^n+|Y_a|^n)}
{1-|Q|^n}\,(100^n+100^{-n}).
\tag{6}
$$

Replacing the moduli by the upper bounds in (5) and their products, and using geometric series, gives

$$
\boxed{
\mathfrak L<0.335,\qquad
\sup_{|\operatorname{Re}x|\le\mathfrak a}|h(e^x)|
\le\mathfrak L,\qquad
\sup_{|\operatorname{Re}x|\le\mathfrak a}
\left|\frac{d}{dx}h(e^x)\right|
\le\mathfrak L.
}
\tag{7}
$$

For clarity, one elementary upper bound for (6) is

$$
\frac1{1-q_*}
\sum_{z\in\mathcal Z_*}
\left(\frac{100z}{1-100z}
+\frac{z/100}{1-z/100}\right)<0.335,
\tag{8}
$$

where

$$
\mathcal Z_*=
\left\{
\frac1{400},
\frac1{180000},\frac1{180000},
\frac1{180000^2},
\frac1{72000000},\frac1{72000000}
\right\},
\qquad
q_*=\frac1{400\cdot180000^2}.
$$

All theta numerator and denominator factors in (3) are nonzero throughout this closed annulus. The series also converges normally on a slightly larger annulus.

## Reduced Bethe equation

For \(N\) roots \(w_i\), define

$$
A_i(\mathbf w)=\prod_{j\ne i}\mathscr R(w_i/w_j).
\tag{9}
$$

The reduced Bethe equations require that all \(A_i\) have the same value; their common value is absorbed by the usual auxiliary Bethe multiplier. Replacing every \(A_i\) by its inverse gives the equivalent convention. Pairwise inversion implies \(\prod_i A_i=1\).

The collar condition is that representatives of the dual roots can be chosen with

$$
\boxed{
\frac{\max_i|w_i|}{\min_i|w_i|}\le100.
}
\tag{10}
$$

The theorem concerns configurations admitting these representatives. Independent shifts by the elliptic period \(Q\) preserve the Bethe equations but may change whether a particular set of representatives satisfies (10).

Choose logarithms and remove their common mean:

$$
w_i=w_{\mathrm c}e^{x_i},\qquad
\sum_i x_i=0,\qquad
\max_i\operatorname{Re}x_i-\min_i\operatorname{Re}x_i
\le\mathfrak a.
\tag{11}
$$

The common factor \(w_{\mathrm c}\) is immaterial to the reduced equations. Since every ratio lies in the annulus of (4), equation (9) becomes

$$
A_i=(-1)^{N-1}
\exp\left[
Nx_i+\sum_j h(e^{x_i-x_j})
\right].
\tag{12}
$$

Here the \(j=i\) summand vanishes. If all \(A_i\) agree, some integers \(k_i\) and one common complex constant satisfy the logarithmic equations. Summing over \(i\), the oddness of \(h\) cancels the double sum and determines that constant. Therefore the equations are exactly

$$
\boxed{
x_i=x_i^{(0)}
-\frac1N\sum_j h(e^{x_i-x_j}),\qquad
x_i^{(0)}=\frac{2\pi i}{N}(k_i-\bar k),\qquad
\bar k=\frac1N\sum_jk_j.
}
\tag{13}
$$

Changing branches of the \(x_i\) changes their integer labels accordingly. The proof below does not assume a preferred logarithm branch or an ordering of the roots.

## Uniform contraction

Let

$$
\mathcal D=
\left\{\mathbf x\in\mathbb C^N:
\sum_i x_i=0,\quad
\max_i\operatorname{Re}x_i-\min_i\operatorname{Re}x_i
\le\mathfrak a
\right\}.
\tag{14}
$$

This is a closed convex subset of the complete sup-norm space
\(\{\sum_i x_i=0\}\). For any fixed integer labels in (13), write its right side as \(T(\mathbf x)\).

Oddness gives \(\sum_iT_i=0\). Equation (7) and the fact that the \(x_i^{(0)}\) are purely imaginary give

$$
|\operatorname{Re}T_i|\le\mathfrak L,\qquad
\max_i\operatorname{Re}T_i-\min_i\operatorname{Re}T_i
\le2\mathfrak L<0.67<\mathfrak a.
\tag{15}
$$

Thus \(T\) maps \(\mathcal D\) into itself. For \(\mathbf x,\mathbf y\in\mathcal D\), the straight segment joining them stays in \(\mathcal D\), so the derivative bound in (7) applies to every pair difference along that segment:

$$
\begin{aligned}
|T_i(\mathbf x)-T_i(\mathbf y)|
&\le\frac{\mathfrak L}{N}
\sum_j |(x_i-x_j)-(y_i-y_j)|\\
&\le2\mathfrak L\|\mathbf x-\mathbf y\|_\infty.
\end{aligned}
\tag{16}
$$

Hence \(T\) is a contraction with constant less than \(0.67\), uniformly in \(N\), \(\delta\), and the integer labels. Banach's theorem gives exactly one solution of (13) in \(\mathcal D\) for every label vector. In particular, this is a classification argument throughout a fixed domain, not an inverse-function argument only at the basic grid.

The differential has the same bound:

$$
\|DT\|_{\infty\to\infty}\le2\mathfrak L<0.67.
\tag{17}
$$

The logarithmic reduced equation on the mean-zero space consequently has derivative

$$
J_{\log}=N(I-DT),\qquad
\|J_{\log}^{-1}\|_{\infty\to\infty}
\le\frac1{N(1-2\mathfrak L)}<\frac{1}{0.33N}.
\tag{18}
$$

Its eigenvalues lie in the disk
\(\{|\lambda-N|\le2N\mathfrak L\}\). This also bounds its determinant above and away from zero on its \((N-1)\)-dimensional domain. The standard change to additive holonomies and the auxiliary multiplier introduces only nonzero fixed coordinate factors. Thus there is no nonisolated Bethe branch anywhere in this collar.

## Label classification

Suppose two labels agree modulo \(N\), say \(k_i-k_j=N\ell\). In any solution of (13), interchange \(x_i,x_j\) and add \(2\pi i\ell\) to the new \(i\)th coordinate and \(-2\pi i\ell\) to the new \(j\)th coordinate. Their sum and real parts are unchanged. The periodicity of \(h(e^x)\) shows that the transformed vector solves (13) with the same labels.

Uniqueness therefore forces

$$
x_i=x_j+2\pi i\ell,\qquad w_i=w_j.
\tag{19}
$$

Consequently a noncoincident solution has \(N\) distinct residues \(k_i\bmod N\), which form the complete set \(0,\ldots,N-1\).

For such a label vector, the unperturbed vector \(\mathbf x^{(0)}\) already solves the full equation. At any vertex, its ratios form the complete \(N\)th-root set, and normal convergence of (4) gives

$$
\sum_j h(e^{x_i^{(0)}-x_j^{(0)}})
=\sum_{n\ge1}c_n
\left[
\sum_j e^{n(x_i^{(0)}-x_j^{(0)})}
-\sum_j e^{-n(x_i^{(0)}-x_j^{(0)})}
\right]=0.
\tag{20}
$$

Both inner sums vanish unless \(N\mid n\), and in that case both equal \(N\). By uniqueness the full solution equals this unperturbed vector. Thus

$$
\boxed{
\{w_i\}_{i=0}^{N-1}
=w_{\mathrm c}'\{e^{2\pi i j/N}\}_{j=0}^{N-1}.
}
\tag{21}
$$

Equivalently, after choosing additive representatives and a common translation,
\(u_j=\bar u+j\tau/N\): the basic Bethe configuration.

This includes the equal-flavor specialization \(\Delta_2=\Delta_3\). No generic-flavor splitting or subsequent confluent limit is used.

## Local residue grouping

At a coincident solution in the collar, the physical pair numerator has its vector zero. The chiral factors are regular there, and the reduced Bethe Jacobian is nonzero by (18). The ordinary multivariable local residue therefore vanishes: its numerator evaluates to zero at a simple denominator intersection. This is the usual exclusion of Weyl-fixed solutions, now with a uniform local Jacobian bound in the present domain.

The only nonzero regular local residues in the collar consequently come from (21). With the original \(SU(N)\) normalization, their center and Weyl orbit gives exactly the sector \(\mathcal B_N\) defined in the basic-sector note. In particular the collar contains neither an additional noncoincident solution nor a nonisolated family that could cancel this local group.

At the balanced regulator its known asymptotic is

$$
\boxed{
\mathcal B_N(\beta/N^2)
=N\mathcal C_0
\exp\left[
N^2\left(\frac{3\beta}{2}+\frac{7\pi i}{10}\right)-\beta
\right]\,[1+O(N^{-2})],
\qquad \mathcal C_0\ne0.
}
\tag{22}
$$

This statement identifies a local residue group; it does not identify the boundary of the modular collar with a homologically complete contour for the physical index.

## Complementary region

The contraction collar can be enlarged without estimating derivatives across a chiral divisor. For a ratio \(w\) with \(r=\log|w|\in[0,14]\), the theta products and (5) imply

$$
\log|\mathscr R(w)|\ge f(r)-0.037,\qquad
f(r)=r-\log(1+e^r/400)-2\log(1+e^r/180000).
\tag{23}
$$

At a pole the inequality is understood in the extended sense. To see the uniform error, retain the \(k=0\) denominator factors \(1-X_aw\), bounding their moduli by \(1+|X_a|e^r\). Bound the numerator factors below using
\(\log(1-z)\ge-z/(1-z)\). The total numerator loss is at most

$$
\frac1{1-q_*}
\left[
\sum_{z\in\{1/400,1/180000,1/180000\}}\frac{z}{1-z}
+\sum_{y\in\{1/180000^2,1/72000000,1/72000000\}}
\frac{ye^{14}}{1-ye^{14}}
\right].
$$

The omitted \(k\ge1\) first denominator factors contribute at most
\((1/400+2/180000)e^{14}q_* /(1-q_*)\), and the other denominator family contributes at most
\((1/180000^2+2/72000000)/(1-q_*)\).
The sum is less than \(0.037\). Every numerator factor is nonzero in this radial range; in particular \(e^{14}/72000000<0.017\).

The elementary function \(f\) is concave. Its endpoint values give

$$
\boxed{
\begin{aligned}
\log|\mathscr R(w)|&>-0.04
&&\text{if }0\le\log|w|\le14,\\
\log|\mathscr R(w)|&>1.87
&&\text{if }\log10\le\log|w|\le14.
\end{aligned}
}
\tag{24}
$$

For example \(f(0)>-0.003\), \(f(\log10)>2.277\), and \(f(14)>1.913\). These coarse strict inequalities leave ample margin.

Now suppose a regular Bethe configuration has logarithmic radial width
\(D\) with \(\log100<D\le14\). At least half its roots lie at logarithmic distance at least \(D/2>\log10\) from one of its two extremal roots: use the minimum root if at least half lie in the upper half of the range, and otherwise use the maximum root. For the maximum root all pair ratios have nonnegative log radius; for the minimum root invert every ratio and use \(\mathscr R(w^{-1})=\mathscr R(w)^{-1}\). Equation (24) then gives, with the corresponding sign,

$$
\left|\log|A_{\mathrm{ext}}|\right|
>\frac N2(1.87)-\frac N2(0.04)>0.
\tag{25}
$$

But all \(A_i\) agree and \(\prod_iA_i=1\), so their common modulus is one. This contradiction excludes the whole intermediate range. Therefore every regular solution of width at most \(14\) lies in the contraction collar and has the classification already proved.

The same radial ordering excludes hidden solutions supported entirely on divisor intersections. In the ratio range \(|\log|w||\le14\), every pole of \(\mathscr R(w)\) has \(|w|>1\), and every zero has \(|w|<1\); this follows directly from (3), since the first positive-radius numerator zero is beyond \(1/\max_a|Y_a|>e^{14}\). Join two roots when their ratio is a multiplier zero or pole, and choose a vertex of largest modulus in any nontrivial connected component. Every incident divisor at this vertex is a pole, and no factor at it is a zero.

Writing the complete multiplier at that vertex as a product numerator divided by a product denominator therefore gives numerator nonzero and denominator zero. The equation \(A_i=\alpha\), for the finite nonzero common Bethe multiplier \(\alpha\), cannot hold after clearing denominators. Thus no solution on a divisor base locus has been added by this widening. This argument is about the actual common-multiplier equations; arbitrary extra solutions introduced by further multiplication of equations are not counted.

The resulting statement is

$$
\boxed{
\max_i\log|w_i|-\min_i\log|w_i|\le14
\quad\Longrightarrow\quad
\text{every noncoincident Bethe solution is basic}.
}
\tag{26}
$$

The collar occupies a genuine fixed part of the elliptic configuration space. Its logarithmic radial width is \(14\), whereas the dual period has width

$$
-\log|Q|=\frac{5\pi\sqrt{15}}2.
\tag{27}
$$

Every other noncoincident Bethe configuration must have width greater than \(14\) for every allowed representative choice. Every continuous Bethe family is likewise disjoint from the collar. These are exact geometric exclusions. The local residue conclusion (22) therefore applies to this enlarged region as well.

They do not yet supply the estimate needed for pressure. In particular, a width bound can fail because of only one root. The theorem neither bounds the number of such escaping roots nor controls residues near the remaining chiral divisor layers. It gives no absolute or signed bound on grouped wall sectors, growing-label sectors, or the remaining nonisolated current.

The next useful step is a quantitative escape estimate or an exact decomposition that expresses the complement in terms of such escapes with a controlled signed weight. Without that step, the full index can still cancel the nonzero group (22).

A complementary restriction on a concrete dilute escape geometry is proved in [the two-cluster exclusion](finite-beta-bethe-two-cluster-exclusion.md). If all roots, after removing a half-period factor from \(1\le k\le N/8\) of them, lie in a common thin annulus of modulus ratio ten, an integer-label deficit forces a coincidence. That result excludes such noncoincident two-cluster solutions, but does not establish that every escaping configuration has this form.
