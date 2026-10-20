# The rank-two twisted trace

Date: 2026-10-20. For the complete physical kernel, the rank-two inverse Bethe map has three elliptic sheets. An exact trace with a specified period cut expresses the original compact integral, and separates its basic completion from two other physical residues. The trace is not a scalar function of the unordered elliptic fiber away from multiplier one: moving a lift changes its weight. Its cut jump has an explicit vanishing factor at multiplier one. Grouping a ramified fiber cancels the individual inverse-Jacobian singularities.

These statements give an actual compact/completion difference at rank two and a uniform local cut estimate as the regulator vanishes. They do not establish a corresponding bound for growing rank. The new deductions await independent review.

## Physical map

Keep $p=e^{-\beta-i\pi/5}$, $\beta=\pi/\sqrt{15}$, and let

$$
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad
tv^2=p^2,\qquad 0<\delta\le\beta/4.
\tag{1}
$$

In this note $\delta$ can vary independently of rank, so the limit $\delta\to0$ can be examined without changing the map's degree. The physical balanced rank-two value is $\delta=\beta/4$. With $\Gamma(x)=\Gamma_e(x;p,p)$ and $\theta(x)=\theta(x;p)$, define

$$
\begin{aligned}
W(z)&=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(vz)^2\Gamma(v/z)^2}
{\Gamma(z)\Gamma(z^{-1})},\\
R(z)&=-z\frac{\theta(tz)\theta(vz)^2}
{\theta(t/z)\theta(v/z)^2},\\
D(z)&=\frac{d\log R(z)}{d\log z},\qquad
I_1=(p;p)_\infty^2\Gamma(t)\Gamma(v)^2.
\end{aligned}
\tag{2}
$$

The exact transport identities are

$$
W(pz)=R(z)W(z),\qquad
R(pz)=R(z),\qquad R(z^{-1})=R(z)^{-1}.
\tag{3}
$$

The map $R:E=\mathbb C^*/p^{\mathbb Z}\to\mathbb P^1$ has degree three. If $c=p/v$, then $t=c^2$ and its divisor is

$$
\operatorname{div}R=2[c]+[c^{-2}]-2[c^{-1}]-[c^2].
\tag{4}
$$

The four indicated points remain distinct for $0\le\delta\le\beta/4$, including the zero-regulator endpoint. No Fourier truncation or replacement of $W$ is used.

The exact Weierstrass model and inverse cubic for this map are developed in [finite-beta-rank-two-sheet-incidence.md](finite-beta-rank-two-sheet-incidence.md). The weighted trace below retains the physical density and its lift transitions in addition to that finite sheet geometry.

## Trace with a period cut

Choose

$$
\Gamma_\delta=e^{-\eta}\mathbb T,\qquad
0<\eta<\delta/2,\qquad
\mathfrak A_\delta=
\{\,|p|e^{-\eta}<|z|<e^{-\eta}\,\}.
\tag{5}
$$

The original unit circle moves to $\Gamma_\delta$ without crossing a physical pole. Define

$$
I_\Gamma=\int_{\Gamma_\delta}W(z)\frac{dz}{2\pi iz},
\qquad
H_\Gamma(a)=
\int_{\Gamma_\delta}
\frac{W(z)}{R(z)-a}\frac{dz}{2\pi iz}.
\tag{6}
$$

For a regular target $a\ne0,\infty$ outside $R(\Gamma_\delta)$, every elliptic inverse point has a unique representative in $\mathfrak A_\delta$. The cut trace is

$$
\mathcal T_\Gamma(a)=
\sum_{\substack{R(z)=a\\z\in\mathfrak A_\delta}}
\frac{W(z)}{D(z)}.
\tag{7}
$$

All physical poles in this annulus are $z=t$ of order one and $z=v$ of order two. The map $R$ has poles of exactly the same respective orders at these points. Consequently
$W(z)/(R(z)-a)$ is holomorphic there for finite $a$.
The physical pole absorption is exact, including the repeated flavor; no additional physical residue has to be appended to (7).

The residue theorem on $\mathfrak A_\delta$ gives

$$
\begin{aligned}
\frac{\mathcal T_\Gamma(a)}a
&=
\int_{\Gamma_\delta}
\frac{(1-R(z))W(z)}{R(z)-a}\frac{dz}{2\pi iz}\\
&=(1-a)H_\Gamma(a)-I_\Gamma .
\end{aligned}
\tag{8}
$$

Here the inner boundary is pulled back by $z\mapsto pz$ using (3). Thus

$$
\boxed{
\mathcal T_\Gamma(a)
=-a I_\Gamma+a(1-a)H_\Gamma(a).
}
\tag{9}
$$

This is an exact pushforward identity for the actual full physical density. It is valid in each component of the complement of $R(\Gamma_\delta)$ and continues across ordinary critical values after the colliding sheets are grouped.

## Three physical residues

The fiber at $a=1$ is explicit:

$$
\boxed{
R(-1)=R(\sqrt p)=R(-\sqrt p)=1,\qquad R(1)=-1.
}
\tag{10}
$$

The first and last identities follow immediately from (2). If $z^2=p$, the theta identity

$$
\theta(y/p)=-(y/p)\theta(y)
\tag{11}
$$

gives

$$
\theta(t/z)\theta(v/z)^2
=-\frac{z^3}{p}\theta(tz)\theta(vz)^2.
$$

Hence $R(z)=p/z^2=1$, proving the other two signs in (10). These are three distinct points of $E$. Since the map has degree three, they exhaust the fiber, each with multiplicity one. In particular,

$$
D(-1)\ne0,\qquad D(\sqrt p)\ne0,\qquad D(-\sqrt p)\ne0.
\tag{12}
$$

The interior representatives for the cut (5) are
$-p,\sqrt p,-\sqrt p$. Thus $1\notin R(\Gamma_\delta)$, and (9) can be evaluated directly at $a=1$. Since $W(-p)=W(-1)$ and $D(-p)=D(-1)$, it gives

$$
\boxed{
\mathcal I_2=
-\frac{I_1}{2}
\left[
\frac{W(-1)}{D(-1)}
+\frac{W(\sqrt p)}{D(\sqrt p)}
+\frac{W(-\sqrt p)}{D(-\sqrt p)}
\right].
}
\tag{13}
$$

The factor $I_1/2$ is the original quotient normalization:
$\mathcal I_2=(I_1/2)I_\Gamma$.
Every residue in (13) therefore has its coefficient fixed by the original compact cycle, rather than by a choice of a completed period.

The basic folded grid is $z=\sqrt p$. The determinant-one Jacobian is $H_{\mathrm{SU}}=-4D(\sqrt p)$, as in [finite-beta-bethe-current-closure.md](finite-beta-bethe-current-closure.md). Consequently its basic residue is

$$
\mathcal B_2
=-\frac{I_1}{2}\frac{W(\sqrt p)}{D(\sqrt p)}.
\tag{14}
$$

Subtracting this particular completion from the original compact index leaves the exact physical expression

$$
\boxed{
\mathcal I_2-\mathcal B_2
=-\frac{I_1}{2}
\left[
\frac{W(-1)}{D(-1)}
+\frac{W(-\sqrt p)}{D(-\sqrt p)}
\right].
}
\tag{15}
$$

These two terms are retained with their complex phases. No assertion that their sum is small, or that it cannot cancel another contribution, follows from the degree count.

For direct evaluation, let $\ell(y)=y\theta'(y)/\theta(y)$. Then

$$
\begin{aligned}
D(z)&=1+\ell(tz)+2\ell(vz)+\ell(t/z)+2\ell(v/z),\\
D(-1)&=1+2\ell(-t)+4\ell(-v),\\
D(z)&=4+2\ell(tz)+4\ell(vz)\qquad(z^2=p).
\end{aligned}
\tag{16}
$$

In particular, every term in (13) is an explicit gamma/theta expression at a fixed point. The corresponding $W$ values are finite and nonzero throughout the regulator interval in (1), including its limit at zero.

## Lift dependence

For fixed $a\ne0,\infty$, replacing just one inverse representative $z$ by $p^kz$ gives

$$
\frac{W(p^kz)}{D(p^kz)}
=a^k\frac{W(z)}{D(z)}.
\tag{17}
$$

Thus even though the elliptic fiber has only three points, its density weights retain an infinite lift character. The unordered elliptic fiber alone does not determine a scalar weighted trace or norm. An independently changed lift multiplies the corresponding norm factor by $a^k$ and changes the sum by
$(a^k-1)W(z)/D(z)$.

On the complement of the divisor of $R$, one can package these values as a section of a line with transition $a^k$ on the inverse fiber. Pushing it forward produces a rank-three object whose transition matrices combine sheet permutations with diagonal factors $a^{k_j}$. Summing its coordinates requires a compatible choice of dual section or of period cuts. The ordinary scalar trace of meromorphic functions on a finite algebraic extension does not supply this missing choice. Extending across the divisor also requires specifying the corresponding meromorphic frames.

For the specified cut, crossing a smooth segment of $R(\Gamma_\delta)$ exchanges the representatives $z$ and $pz$. Its exact jump is

$$
\boxed{
\mathcal T_\Gamma^{(+)}(a)
-\mathcal T_\Gamma^{(-)}(a)
=\pm(a-1)\frac{W(z(a))}{D(z(a))}.
}
\tag{18}
$$

The sign records which representative enters the annulus. At a generic regular point the factor $W/D$ is nonzero, so this is an actual jump of the physical weighted trace. At $a=1$, the lift dependence disappears identically. This explains why (13) is canonical even though the generic-target trace needs a cut.

The same issue remains for a norm: changing one inverse lift multiplies it by $a$. A determinant line can carry that transition, but its scalar trivialization is additional data. Finite degree of the inverse map does not turn these sections into a globally specified rational scalar.

## Critical fiber

There is nevertheless strong local cancellation once all branches of a critical fiber are kept together. Suppose $a_c\ne0,\infty$ and a local coordinate $\xi$ has

$$
R=a_c+\xi^e,\qquad
W(z)\,d\log z=\left(\sum_{n\ge0}b_n\xi^n\right)d\xi .
\tag{19}
$$

The second expression assumes that the physical density is holomorphic at this preimage. The contribution of all $e$ local inverse branches to the pushforward is

$$
\boxed{
\frac{\mathcal T_{\mathrm{loc}}(a)}a
=
\sum_{\ell\ge0}b_{e-1+e\ell}(a-a_c)^\ell .
}
\tag{20}
$$

Indeed, each branch contributes
$b(\xi)/(e\xi^{e-1})$, and summing over the $e$ roots cancels every exponent not divisible by $e$. Equation (20) is holomorphic at the critical value. Inverse-Jacobian singularities of individual sheets do not survive the complete local trace.

If the density begins at order $q\ge0$ in $\xi$, an incomplete cut group can instead have size

$$
O\!\left(|a-a_c|^{(q-e+1)/e}\right).
\tag{21}
$$

Multiplying by the lift-jump factor in (18) gives

$$
O\!\left(|a-1|\,|a-a_c|^{(q-e+1)/e}\right).
\tag{22}
$$

In particular, at a critical target $a_c=1$ its exponent is $(q+1)/e$. A nonvanishing source gives a Hölder bound of order $1/e$; a source zero improves that exponent. Complete local grouping gives the stronger holomorphic result (20).

These are local bounds with constants determined by the actual coordinate and source. They are not uniform assertions under an arbitrary degeneration. A bounded contour surrounding an entire coalescing cluster gives uniform bounds if the source and the inverse denominator stay bounded and separated on that contour. The displayed individual-sheet estimate alone does not supply such separation.

## Physical divisor

The actual finite poles of $W$ in (5) lie over $a=\infty$. Their ramification orders are $e=1$ at $t$ and $e=2$ at $v$, matching their pole orders in $W$. Put $q=1/a=\xi^e$ near either point. In the Laurent expansion of the physical differential, the smallest exponent is $-e$:

$$
W\,d\log z=\sum_{n\ge-e}c_n\xi^n\,d\xi.
\tag{23}
$$

The grouped pushforward keeps only $n\equiv-1\pmod e$. Its only possible polar term as a differential in $q$ is
$c_{-1}\,dq/q$. Since $d\log a=-dq/q$, the weighted trace itself has a finite limit:

$$
\boxed{
\mathcal T_\Gamma(\infty)=
-\operatorname{Res}_{z=t}(W\,d\log z)
-\operatorname{Res}_{z=v}(W\,d\log z).
}
\tag{24}
$$

For example,

$$
\operatorname{Res}_{z=t}(W\,d\log z)
=
\frac{\Gamma(t^2)\Gamma(vt)^2\Gamma(v/t)^2}
{(p;p)_\infty^2\Gamma(t)\Gamma(1/t)}.
\tag{25}
$$

At $v$, the function $L(z)=(1-v/z)^2W(z)$ is holomorphic, and

$$
\operatorname{Res}_{z=v}(W\,d\log z)
=L(v)+vL'(v).
\tag{26}
$$

At $a=0$, the representative preimages are $p/t$ and $p/v$, of orders one and two. The full density is holomorphic and nonzero at both: the transport identity cancels the corresponding outer gamma poles. The same local pushforward calculation gives

$$
\mathcal T_\Gamma(a)=O(a)\qquad(a\to0).
\tag{27}
$$

Thus the cut trace has neither an inverse-Jacobian pole at an ordinary finite critical value nor a divergent value at the physical polar fiber. Its global obstruction is the specified lift gluing, rather than an uncancelled local ramification pole.

## Uniform neighborhood of multiplier one

The three points in (10) stay distinct and exhaust the fiber for every $0\le\delta\le\beta/4$. The values of $W$ and $D$ there depend analytically on $\delta$, and $D$ never vanishes. Compactness of this parameter interval therefore gives one disk

$$
|a-1|<s_0
\tag{28}
$$

with three analytic inverse branches, uniformly bounded density weights and derivatives, and no critical value. This statement is specific to rank two.

Take $\eta=\delta/4$ in (5). In a sufficiently small disk (28), the two branches near $\pm\sqrt p$ stay in the interior of the cut annulus. Only the branch near $-1$, represented alternatively near $-p$, can meet its boundary. A fixed analytic continuation of all three weights is therefore changed by at most one term of the form
$(a-1)f_\delta(a)$, with $f_\delta$ uniformly analytic and bounded. Consequently

$$
\boxed{
|\mathcal T_\Gamma(a)-\mathcal T_\Gamma(1)|
\le C|a-1|,
\qquad
0<\delta\le\beta/4,\quad |a-1|<s_0.
}
\tag{29}
$$

One-sided values are used on the cut itself. The constants do not depend on $\delta$. In particular, any normalized average supported in $|a-1|\le s<s_0$ differs from the physical trace at one by at most $Cs$, without taking absolute values of separate inverse-Jacobian poles.

For growing rank, an analogous conclusion would require control of the complete inverse-fiber clusters, their lift transitions, and source bounds with constants depending acceptably on rank. A finite number of algebraic sheets by itself gives none of those controls. Equations (15), (18), and (20) isolate respectively the actual rank-two complementary contribution, the exact lift obstruction, and the cancellation mechanism available for grouped critical fibers.
