# Uniform normal pressure away from the resonant phase arc

Date: 2026-10-23. A uniform subset of the actual higher cyclotomic closed currents now has a strict full-residue pressure gap below the antipodal component. The subset is specified by an explicit nonresonant Fourier inequality, and it includes roots of growing order. The estimate retains all normal orders, all original roots, the physical source, the original central or diffuse filter, and the scalar Laurent weight. No divisibility assumption on rank is used.

The proof combines the [uniform coarse complex disk](double-scalar-cyclotomic-coarse-disk-33.md), the sharp inside-bound and analytic-interpolation mechanism in [higher normal pressure](double-scalar-higher-normal-pressure-33.md), and the [strict physical polygon hierarchy](double-scalar-competing-wall-assembly-32.md). A fixed complex parameter neighborhood with a strict gap follows from a two-constants argument applied to the physical parameters. The roots not covered by the estimate lie in explicit shrinking arcs around rational phases. Their full residues, and the complete original contour incidence, remain unresolved.

## Real parameter box and retained current

Fix \(a\ge1\) and a real base point in the batch-31 region

\[
0<p,q<1,\qquad u>1,\qquad qu<p^{2a},\qquad
\mathfrak b=
\frac{2[pq+pu+qu+u^{-1}]}{(1-p)(1-q)}<1.
\tag{1}
\]

Take a sufficiently small compact real parameter box \(V\) around this point. The strict inequalities remain valid throughout \(V\). In particular \(pu<1\), and the common regular source annulus in the coarse-disk theorem applies. Choose constants

\[
p\le p_*<1,\qquad q\le q_*<1,\qquad
c_*=\sup_V\frac{\mathfrak b}{2}<1,\qquad
A_*=\frac{a}{1-q_*}.
\tag{2}
\]

For any rank \(N\), order \(2\le d\le N\), and primitive root \(\omega=e^{i\theta}\), use the original scalar coordinate

\[
t=p^{-a}\omega(1-h)^{1/d},\qquad
\lambda=\omega(1-h)^{1/d},\qquad
m=\lfloor N/d\rfloor,\qquad
J_{N,d,\omega}[B](h)=h^m\mathcal I_N^{\rm cl}(h;B).
\tag{3}
\]

The third scalar remains \(w=pq/(tu)\). The insertion \(B\) is one or either original binomial filter with degree \(K_N\le C_*N^2\) and its original threshold. The current is the completed physical closed component; no captured-state companion or other contour term is silently inserted into it.

Write the actual regular pair factor as

\[
\log U(e^{i\phi},\lambda)
=u_0(\lambda)+
2\sum_{n\ge1}\frac{v_n(\lambda)}n\cos(n\phi).
\tag{4}
\]

At a real parameter point and \(\lambda=\omega\), its full physical Fourier formula gives

\[
\operatorname{Re}v_n(\omega)
=c_n(1-\cos(n\theta))+b_n\cos(n\theta),
\tag{5}
\]

where the explicit \(c_n\) in the higher-normal-pressure note satisfies \(c_n\le c_*\), and

\[
b_n=
\frac{1-u^{-n}}{1-q^n}
\sum_{j=1}^a
\left[p^{jn}-\left(\frac{qu}{p^j}\right)^n\right],
\qquad
0<b_n\le A_*p_*^n.
\tag{6}
\]

These coefficients come from the original gamma and theta factors. The source has not been replaced by a freely chosen Fourier model.

## Uniform good-root condition

Put

\[
\gamma=\frac{1-c_*}{2}>0,\qquad
H=\frac{A_*}{\gamma}.
\tag{7}
\]

Call a primitive root \(\omega\) good for the fixed box \(V\) if, for every positive integer \(n\) with \(d\nmid n\) and \(\cos(n\theta)>0\),

\[
\boxed{
1-\cos(n\theta)\ge H p_*^n.
}
\tag{8}
\]

This condition is independent of rank apart from the range \(d\le N\). If \(\cos(n\theta)\le0\), equation (5) already gives
\(\operatorname{Re}v_n\le c_*(1-\cos(n\theta))\).
For positive cosine, (6), (8) give

\[
b_n\cos(n\theta)
\le A_*p_*^n
\le\gamma(1-\cos(n\theta)).
\]

Consequently every good root has the uniform relative margin

\[
\boxed{
\operatorname{Re}v_n(\omega)
\le(1-\gamma)(1-\cos(n\theta))
\qquad(d\nmid n)
}
\tag{9}
\]

throughout the entire real box \(V\). Orders \(d=3,4\) have no positive nonresonant cosines, so they satisfy this criterion automatically. Other orders and primitive phases can satisfy it as well.

## Sharp inside bound uniformly in order

Fix an integer \(b\ge5\), and take real inward normal values

\[
\frac14N^{-b}\le h\le\frac12N^{-b},\qquad
r=(1-h)^{1/d},\qquad \lambda=r\omega.
\tag{10}
\]

The common physical source annulus implies uniform constants \(C>0\), \(0<\rho<1\) such that

\[
|v_n(r\omega)|\le C\rho^n,\qquad
|v_n(r\omega)-v_n(\omega)|
\le C\frac hd\,\rho^n.
\tag{11}
\]

A slightly weaker exponential decay constant absorbs a possible factor of \(n\). Every nonresonant root phase has

\[
1-\cos(n\theta)
=\frac12|1-\omega^n|^2
\ge\frac8{d^2}\ge\frac8{N^2}.
\tag{12}
\]

For \(n\le C_1\log N\), equations (9)–(12) imply, uniformly for large rank,

\[
\operatorname{Re}v_n(r\omega)
\le r^n(1-\cos(n\theta)).
\tag{13}
\]

Indeed, replacing \(1\) by \(r^n\) changes the available margin by
\(O(hn/d)(1-\cos(n\theta))\), and the source perturbation is \(O(h/d)\); both are smaller than the uniform lower margin in (12). For \(n>C_1\log N\), choose \(C_1\) large enough that
\(C(\rho/r)^n\le4/N^2\).
Then (11), (12) directly imply (13) for every remaining nonresonant mode. This proves (13) simultaneously for all \(n\), all good roots, and all \(d\le N\).

The divisible modes stay together as the full polygon potential:

\[
E_{d,\omega}(\phi;0)
=u_0(\omega)+
2\sum_{d\mid n}\frac{v_n(\omega)}n\cos(n\phi)
=\frac1d\log K_d(e^{id\phi}),
\tag{14}
\]

up to an irrelevant imaginary logarithm branch. Gamma multiplication gives the last equality. On the real attractive box, the exact theta expansion has positive coefficients, so

\[
\operatorname{Re}E_{d,\omega}(\phi;0)
\le\frac1d\log K_d(1)=2s_d.
\tag{15}
\]

The normal perturbation of (14) is \(O(h/d)\), uniformly in \(d\), by the same common annulus. Summing the whole potential over original root pairs therefore costs at most
\(s_dN^2+O(N+hN^2/d)\).
This bound does not assume that the roots form complete polygons, and remains valid when \(N\bmod d\) is macroscopic.

Use the exact positive scalar reference

\[
Z_N(r)=
\int_{U(N)}
\exp\!\left[\sum_{n\ge1}\frac{r^n}{n}
|\operatorname{Tr}U^n|^2\right]dU
=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{16}
\]

The equality follows by expanding the Cauchy kernel in Schur functions and using Haar orthogonality. Equation (13) bounds each nondivisible-mode coefficient of the absolute physical integrand by the corresponding coefficient of this one positive reference. Equation (15) bounds the divisible part as one entire potential. On the original unit root torus, both original filters have modulus at most one.

The scalar prefactor can be kept as
\(\widetilde{\mathfrak c}=(1-\lambda)\mathfrak c\), which is uniformly regular even when \(\omega\to1\); the remaining diagonal Fourier factors cost \(e^{O(N)}\). Allowing the weaker \(e^{O(N\log N)}\) bound is also sufficient. Finally

\[
Z_N(r)\le(1-r)^{-N}
\le\left(\frac{Cd}{h}\right)^N
=e^{O(N\log N)}.
\tag{17}
\]

The result is the uniform sharp inward estimate

\[
\boxed{
\sup_{h\in[N^{-b}/4,N^{-b}/2]}
|J_{N,d,\omega}[B](h)|
\le\exp[s_dN^2+C N\log N]
}
\tag{18}
\]

for every good root and every \(2\le d\le N\), on the whole real box \(V\).

## Full normal circle and actual residue

The uniform coarse theorem supplies a full analytic disk \(|h|\le c/N\) with

\[
\sup |J_{N,d,\omega}[B](h)|
\le e^{C N^2+O(N\log N)}.
\tag{19}
\]

Apply the analytic-interpolation lemma from the higher-normal-pressure note. For completeness, scale \(h=N^{-b}z\), truncate the Taylor series at

\[
M_N=\left\lceil A\frac{N^2}{\log N}\right\rceil,
\tag{20}
\]

and choose the fixed \(A\) large enough. The analytic tail on \(|z|\le1\) is bounded by the coarse norm times \(N^{-(b-1)(M_N+1)}\). It is exponentially smaller than (18). A polynomial of degree \(M_N\) has its supremum on the unit disk bounded by \(C_0^{M_N}\) times its supremum on the fixed interval \([1/4,1/2]\). This cost is \(e^{O(N^2/\log N)}\). Thus

\[
\boxed{
\sup_{|h|\le N^{-b}}
|J_{N,d,\omega}[B](h)|
\le
\exp\!\left[s_dN^2+
O\!\left(\frac{N^2}{\log N}+N\log N\right)\right].
}
\tag{21}
\]

All constants are uniform in the good root, \(d\le N\), the real parameter box, and the stated filters. The argument controls the full analytic function on the small circle; it does not truncate its physical normal operation.

For \(|k|\le C_1N^2\), retain the exact residue formula

\[
R_{N,d,\omega}[B](k)
=-\frac{(p^{-a}\omega)^{-k}}d
[h^{m-1}]
J_{N,d,\omega}[B](h)(1-h)^{-k/d-1}.
\tag{22}
\]

The Laurent and Jacobian multiplier is bounded on this circle by \(e^{O(1)}\), while Cauchy extraction costs
\(N^{b(m-1)}=e^{O(N\log N)}\).
Consequently

\[
\boxed{
|R_{N,d,\omega}[B](k)|
\le |p^{-a}|^{-k}
\exp[s_dN^2+o(N^2)]
}
\tag{23}
\]

uniformly over all good roots and orders. Every coefficient through \(m-1\) is included. Since the physical hierarchy gives \(s_d\le s_3<s_2\) for every \(d\ge3\), this is already a uniform strict full-residue gap for all good higher roots on the real box.

## Fixed complex parameter neighborhood with a gap

The preceding real-box estimate can be extended while preserving a strict gap, without asserting a common complex saddle neighborhood for every growing \(d\).

Shrink \(V\) so that, at its center \(\mathbf p_0\), there are real constants \(S_-<S_+\) with

\[
\sup_{\mathbf p\in V}s_3(\mathbf p)\le S_-,
\qquad
s_2(\mathbf p_0)>S_+>S_-.
\tag{24}
\]

The good-root condition remains the fixed one defined using this box. The coarse-disk theorem gives a uniform bound \(e^{C N^2+o(N^2)}\) on a fixed complex neighborhood of \(V\). For each \(N,d,\omega,h\), the pole-cleared physical current is holomorphic in the three physical parameters there.

The needed continuation principle is elementary. If a holomorphic function has logarithmic upper bound \(C N^2+o(N^2)\) on a complex rectangle and upper bound \(S_-N^2+o(N^2)\) on its real base interval, the two-constants theorem gives the convex combination of these bounds with the harmonic measure of that interval. Near an interior point of the interval, that harmonic measure tends uniformly to one. One can therefore choose a fixed small complex neighborhood with loss less than any prescribed \(\epsilon N^2\). Apply this argument first to one parameter, keeping the others real, then to the second and third. The coarse bound is available at each step; the total loss is at most \(3\epsilon N^2+o(N^2)\).

Choose \(\epsilon\) smaller than a fixed fraction of \(S_+-S_-\), and reduce the final complex neighborhood so that \(\operatorname{Re}\mathscr s_2\) remains above \(S_+\). Equations (21)–(23) then imply the existence of a fixed neighborhood \(\mathcal U\) and \(\delta>0\) such that

\[
\boxed{
\sup_{|h|\le N^{-b}}|J_{N,d,\omega}[B](h)|
\le
\exp[(\operatorname{Re}\mathscr s_2-\delta)N^2+o(N^2)]
}
\tag{25}
\]

and

\[
\boxed{
|R_{N,d,\omega}[B](k)|
\le |p^{-a}|^{-k}
\exp[(\operatorname{Re}\mathscr s_2-\delta)N^2+o(N^2)]
}
\tag{26}
\]

for every good root of order \(3\le d\le N\), uniformly on compact subsets of \(\mathcal U\). This is a strict gap statement, not an assertion that the sharp analytic pressure \(\mathscr s_d\) has been identified uniformly for all growing \(d\).

There are fewer than \(N^2\) possible primitive roots of order at most \(N\). Summing the absolute values in (26) over the good roots therefore preserves the same strict gap. The same holds for incidence weights whose total absolute size is \(e^{o(N^2)}\), if such weights have been supplied by an actual contour identity. No incidence bound is presumed for the complete original continuation.

## Remaining phase arc

Failure of (8) requires a positive nonresonant cosine and

\[
1-\cos(n\theta)<H p_*^n.
\]

Writing \(\operatorname{dist}(n\theta,2\pi\mathbb Z)\) for the angular distance in \([0,\pi]\), the elementary cosine bound gives

\[
\boxed{
\operatorname{dist}(n\theta,2\pi\mathbb Z)
<C_H p_*^{n/2}.
}
\tag{27}
\]

For roots with \(d\le N\), the nonresonant lower bound (12) makes such failure impossible once

\[
n\ge
\frac{2\log N+\log(H/8)}{|\log p_*|}+1.
\tag{28}
\]

Thus only \(O(\log N)\) low Fourier indices need checking. For each \(n\), (27) gives arcs of width \(O(p_*^{n/2}/n)\) around the phases \(2\pi j/n\). Their total angular length is bounded by

\[
C_H\sum_{n\ge1}p_*^{n/2}
=O\!\left(\frac{\sqrt{p_*}}{1-\sqrt{p_*}}\right).
\tag{29}
\]

This small angular measure is not a bound on the pressure or incidence of the remaining physical currents. In particular, high-order roots can approach a low-order rational phase inside these arcs, and many such roots remain at growing rank. Their full residues require a signed estimate beyond the present absolute Haar comparison.

The unresolved part of the higher-wall problem is now narrower: the original closed components satisfying (8) have a uniform full-normal pressure gap, including growing orders and arbitrary rank remainders. What remains is the complementary phase-arc family, together with same-wall aggregation, other scalar divisors and nome depths, the actual complete contour incidence, and the remaining charge projections.
