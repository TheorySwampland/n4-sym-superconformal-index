# Mixed scalar constant term at small rank

Date: 2026-10-23. Exact bare constant terms exhibit substantial signed cancellation, but they retain scalar resonance poles. A connected local cancellation does not remove poles supplied by several separate resonant pairs. This note does not estimate an inserted physical source or the original trace constraint.

## Definition

Set

\[
K_N(a,b,c)=\frac1{N!}\operatorname{CT}
\prod_{i\ne j}
\frac{(1-z_i/z_j)(1-cz_i/z_j)}
{(1-az_i/z_j)(1-bz_i/z_j)}.
\tag{1}
\]

Initially \(|a|,|b|<1\); the numerator is polynomial in \(c\). The mixed relation is \(a=bc\), equivalently \(c=a/b\). Finite-rank rational identities obtained in this domain continue meromorphically. Statements about a pole at \(ab=1\) below refer to that continuation, away from intersections with other polar divisors.

The [Python calculation](double-scalar-mixed-constant-term.py) evaluates ranks two and three by exact rational residues. The [Wolfram calculation](double-scalar-mixed-constant-term.wl) evaluates rank four at a specified rational \(a\). Both retain the normalization in (1).

## Rank two and rank three

Direct one-variable integration gives

\[
K_2(a,b,c)=
\frac{1+c+c^2-c(a+b+ab)}{(1+a)(1+b)(1-ab)}.
\tag{2}
\]

Define the generic mixed resonance coefficient

\[
R_2(a)=\lim_{b\to a^{-1}}(1-ab)K_2(a,b,a/b)
=\frac{a(a-1)^2(a^2+a+1)}{(a+1)^2}.
\tag{3}
\]

For rank three, fix \(z_3=1\), write \(x=z_1\), \(y=z_2\), and set

\[
P(v)=\frac{(1-v)(1-cv)(v-1)(v-c)}
{(1-av)(1-bv)(v-a)(v-b)}.
\]

The inner integrand is \(P(x)P(x/y)/x\), with interior poles \(0,a,b,ay,by\). After summing those residues and multiplying by \(P(y)/(6y)\), the remaining interior poles are \(0,a,b,a^2,b^2,ab\). Apparent ratio poles cancel in the inner sum. The script checks the complete outer denominator before using this list.

The generic denominator, up to a nonzero constant, is

\[
(1+a)(1+b)(1-ab)^2(1-ab^2)(1-a^2b)
(1+a+a^2)(1+b+b^2).
\tag{4}
\]

The coefficient of its double pole is

\[
\lim_{b\to a^{-1}}(1-ab)^2 K_3(a,b,c)
=\frac{(a-c)^2(a^2-c)(ac-1)^2(a^2c-1)}
{(a-1)^2(a+1)^2(a^2+a+1)^2}.
\tag{5}
\]

On the mixed relation \(c=a/b\), one factor of \(1-ab\) cancels identically from the rational function. The remaining simple-pole coefficient is

\[
R_3(a)=\lim_{b\to a^{-1}}(1-ab)K_3(a,b,a/b)
=a^4R_2(a)
=\frac{a^5(a-1)^2(a^2+a+1)}{(a+1)^2}.
\tag{6}
\]

Thus the mixed relation removes a genuine generic double pole at rank three. The coefficients (3) and (6) are nonzero for generic \(a\). Their zeros at cubic roots of unity do not prove regularity of the full simultaneous root-of-unity limit: the other factors in (4) meet \(ab=1\) there.

## Rank four specialization

At \(a=1/2\) and \(c=1/(2b)\), exact three-variable residues give

\[
\lim_{b\to2}(1-b/2)^2K_4(1/2,b,1/(2b))
=\frac{49}{2654208}\ne0.
\tag{7}
\]

An independently executed specialization at \(a=2/3\) gives

\[
\lim_{b\to3/2}(1-2b/3)^2K_4(2/3,b,2/(3b))
=\frac{184832}{2989355625}\ne0.
\tag{7a}
\]

The Wolfram script prints the complete rational function. At each remaining integration stage it checks that the factored denominator contains only the listed interior scalar monomials and their exterior counterparts. Each stage has a 180-second limit. Both (7) and (7a) equal \(a^8R_2(a)^2/2\) at their respective specializations; these two equalities are not an all-\(a\) identity or an all-rank pole formula.

Two disjoint resonant pairs already permit a double pole at rank four. Therefore (7) does not contradict cancellation of the leading density associated with one connected three-level cluster, discussed next. These finite-rank calculations do not decide whether the maximal signed pole order grows linearly or quadratically with rank.

## Connected local density

For the three-level population \((1,2,1)\), put \(q=ab=1-\epsilon\), \(c=a^2/q\), and use roots proportional to

\[
1,\quad ae^{\epsilon x},\quad ae^{\epsilon y},\quad a^2e^{\epsilon z}.
\]

Up to a nonzero phase factor, the putative order-\(\epsilon^{-2}\) local density is

\[
\frac{(x-y)^2(z-1)}
{x(1-x)y(1-y)(z-x)(1-z+x)(z-y)(1-z+y)}.
\tag{8}
\]

The physical radial scaling can be represented by vertical lines with \(\Re x=\Re y=p\in(1/2,1)\) and \(\Re z=2p\). Let

\[
F_z(x)=\frac1{x(1-x)(z-x)(1-z+x)}.
\]

The first three normalized vertical moments, closing to the left at \(x=0,z-1\), are

\[
M_0=-\frac2{z(z-2)},\qquad
M_1=-\frac1{z-2},\qquad
M_2=-\frac{z-1}{z-2}.
\tag{9}
\]

Consequently the \(x,y\) integral of (8) is

\[
2(z-1)(M_0M_2-M_1^2)
=\frac1z+\frac1{z-2}.
\tag{10}
\]

The symmetrically truncated vertical integral of (10), with \(1<\Re z<2\), vanishes because its two half-residue limits have opposite signs. The final integral is not absolutely convergent; closing its contour and dropping the infinity arc gives the wrong result. This is an exact calculation of the displayed iterated local model. Matching it to a compact physical cluster, and proving that all boundary and overlap pieces obey the same cancellation, remain separate tasks. It is not a bound for the full mixed current.

## Reproduction

```sh
uv run research/n4-sym-index-dressed-entropy/work/double-scalar-mixed-constant-term.py
WolframKernel -script research/n4-sym-index-dressed-entropy/work/double-scalar-mixed-constant-term.wl
```

The Wolfram script defaults to \(a=1/2\). A different rational value can be set through the environment variable `MIXED_CT_SCALAR_A`.
