# Complete maximal-cycle residue and higher source wall

Date: 2026-10-23. The full physical residue on a primitive wall \(t^Np^rq^s=1\) is an explicit finite sum over every cyclic allocation of the nome shifts. For \(r=0\), \(N=2m\), and \(\gcd(aN,s)=1\), its antipodal highest coefficient has a closed theta formula. All source branches and the original filters are retained. General higher-wall intersections can contain shorter cycles simultaneously; this obstructs applying the two-divisor argument outside the stated subfamily.

The [entry](../ENTRY.md) was read in full. This extends [the complete first-shift residue](antipodal-source-radius-obstruction-35.md), using its physical normalization and meromorphic continuation. No selected gauge pinch replaces the completed period.

## Primitive full-cycle formula

Keep \(tuz=pq\), \(z=x_3\), \(\Gamma(x)=\Gamma_e(x;p,q)\), and the original common-rotation-invariant polynomial filter \(B_N\). Define

\[
E_{R,S}(x)=\frac{\Gamma(x)}{\Gamma(p^{-R}q^{-S}x)}
=\prod_{\ell=1}^{R}\theta(p^{-\ell}x;q)
 \prod_{k=1}^{S}\theta(p^{-R}q^{-k}x;p).
\tag{1}
\]

Let \(r,s\ge0\), \(r+s>0\), and \(\gcd(N,r,s)=1\). On

\[
S_{N;r,s}=1-t^Np^rq^s=0,
\tag{2}
\]

sum over all ordered weak allocations

\[
\alpha=((r_1,s_1),\ldots,(r_N,s_N)),\qquad
\sum r_i=r,\quad\sum s_i=s.
\]

Set

\[
x_1=1,\qquad x_{i+1}=tp^{r_i}q^{s_i}x_i,\qquad x_{N+1}=x_1,
\quad
F_\alpha(u)=\prod_{i,j=1}^{N}
E_{r_i,s_i}(u x_{i+1}/x_j).
\tag{3}
\]

The complete physical residue is

\[
\boxed{
\left.S_{N;r,s}I_N^U[B_N]\right|_{S_{N;r,s}=0}
=\frac1N\sum_\alpha
B_N(x_1,\ldots,x_N)\frac{F_\alpha(u)}{F_\alpha(1)}.
}
\tag{4}
\]

It is evaluated at generic points and then continued meromorphically. Each summand contains \(N(r+s)\) theta factors upstairs and downstairs.

To exhaust the critical configurations, a directed scalar cycle with color counts \(\ell,b,c\) and nome exponents \(j,k\ge0\) satisfies

\[
t^{\ell-c}u^{b-c}p^{j+c}q^{k+c}=1,\qquad \ell+b+c\le N.
\tag{5}
\]

At a generic point of (2), primitivity forces \(b=c\) and
\((\ell-c,j+c,k+c)=d(N,r,s)\). Positivity and the rank bound leave only \(d=1\), \(b=c=0\), \(\ell=N\), \(j=r\), \(k=s\). Thus every critical configuration is a full \(t\)-colored cycle with an allocation (3). A chord would give an additional shorter relation and is excluded generically. The vector and other-flavor factors are nonzero. Each cycle has \(N\) pole factors and \(N-1\) gauge directions, hence a simple parameter pole.

Its physical incidence is fixed by the local circuit identity

\[
\operatorname{CT}\prod_{i=1}^{N}(1-a_iZ_i/Z_{i+1})^{-1}
=(1-\prod_i a_i)^{-1},
\tag{6}
\]

continued from the inside domain. Thus each cyclic configuration has unit incidence. The original Weyl normalization cancels label permutations. Cyclic rotation changes only the starting vertex; primitivity excludes a nontrivial cyclic stabilizer. The ordered sum consequently has the factor \(1/N\).

For the kernel calculation, balancing turns the second and third flavors, including their Cartan factors, into

\[
\prod_{i,j}\frac{\Gamma(ux_i/x_j)}{\Gamma(tux_i/x_j)}.
\]

Since \(tx_i=p^{-r_i}q^{-s_i}x_{i+1}\), this is \(F_\alpha(u)\). Taking \(u\to1\), the \(N\) numerator Cartan poles cancel the \(N\) denominator cycle poles. Using their exact gamma residues and the original \(\kappa^N\) normalization shows that the regular first-scalar/vector factor is \(F_\alpha(1)^{-1}\). This proves (4), including its normalization.

For \(r=0,s=1\), (4) is the previous single theta quotient. For \(r=0,s=2\) and odd \(N\), there are already \((N+1)/2\) inequivalent cyclic allocations. At \(N=3\), the two orbit types \((2,0,0)\) and \((1,1,0)\) specialize on the Macdonald axis to a sum
\(-q/[(1-q)(t;t)_3]\), \(t^3q^2=1\), matching the full axis residue. This illustrative identity was checked by exact rational simplification; the general theorem is not inferred from that check.

## Clean higher-source intersection

Take

\[
N=2m,\qquad t_0=-p^{-a},\qquad h=1-p^{2a}t^2,
\qquad r=0,\qquad \gcd(aN,s)=1.
\tag{7}
\]

In particular \(s\) is odd. At the positive branch \(q_*=p^{aN/s}\), only \(h=0\) and \(1-t^Nq^s=0\) are local polar divisors at generic \(u\). Indeed, (5) first gives \(b=c\), and its first-nome exponent forces \(s\mid k+c\). If \(c>0\), positivity and \(\ell+2c\le N\) make the resulting equation impossible. If \(c=0\), \(k=0\) gives the antipodal components; \(k>0\) requires \(k=s,\ell=N,j=0\).

The actual finite-rank antipodal ceiling therefore makes
\(h^m(1-t^Nq^s)I_N^U\) locally holomorphic. The mixed coefficient calculated next is consequently the source residue of the actual highest antipodal aggregate.

Write a \(q\)-allocation as \(n_1,\ldots,n_N\), with sum \(s\). If its positive entries have cyclic gaps \(d_1,\ldots,d_\ell\), the antipodal zero order of \(F_\alpha(1)\) is

\[
\sum_{i=1}^{\ell}\lfloor d_i/2\rfloor.
\tag{8}
\]

For a proof, reindex the theta factors by the \(s\) integer levels crossed by the cumulative \(q\)-shift. For each vertex, coprimality permits exactly one resonant level modulo \(s\). Its theta argument has positive sign precisely when the distance to the next positive-shift edge is even. A gap of length \(d_i\) therefore contributes \(\lfloor d_i/2\rfloor\).

The order is \(m\) exactly when all gaps are even, or all positive shifts lie on one parity of the \(N\)-cycle. Every other allocation vanishes after multiplication by \(h^m\). Choose zero shifts on odd edges and let \(k_1,\ldots,k_m\) be the even-edge shifts. Set

\[
\sum_\ell k_\ell=s,\qquad K_\ell=k_1+\cdots+k_{\ell-1},
\qquad y_\ell=p^{-2a(\ell-1)}q_*^{K_\ell},
\tag{9}
\]

and

\[
\mathcal Y_{\boldsymbol k}
=\{y_1,-p^{-a}y_1,\ldots,y_m,-p^{-a}y_m\}.
\tag{10}
\]

Let \(g_1,\ldots,g_\ell\) be the cyclic gaps in pair slots between positive \(k_i\). They sum to \(m\). The product of the resonant first derivatives is \(\prod_i g_i!\), because the even distances in such a gap give derivatives \(1,\ldots,g_i\).

## Theta fusion and original filter

Put

\[
P=p^{2/s},\qquad L_{N,s}=m[aN+(a+1)s-1],
\]

and retain the exact finite filter weight

\[
W_{N,s}[B_N](P;p)
=\frac1m\sum_{\substack{k_1+\cdots+k_m=s\\k_i\ge0}}
\frac{B_N(\mathcal Y_{\boldsymbol k})}{\prod_i g_i!}.
\tag{11}
\]

The complete mixed coefficient at the positive branch is

\[
\boxed{
C_{N,s}[B_N](u;p)
=W_{N,s}[B_N](P;p)\,
\frac{u^{L_{N,s}}}{2^m}
\left[\frac{\theta(u^2;P)}{(P;P)_\infty^2}\right]^m.
}
\tag{12}
\]

Before fusion, the common factor of every surviving allocation is

\[
u^{asN(N+1)/2}
\left[
\frac{\prod_{j=0}^{s-1}\theta(u^2q_*^{2j};p^2)}
{2(p^2;p^2)_\infty^2\prod_{j=1}^{s-1}\theta(q_*^{2j};p^2)}
\right]^m.
\tag{13}
\]

Only the gap factorial and original filter depend on the allocation. To obtain its source power, normalize every cumulative \(q\)-shift modulo \(s\); the resulting first-nome shifts sum to \(asN(N+1)/2\), independently of the allocation.

Since \(q_*^2=P^{aN}\), coprimality permutes \(aNj\bmod s\). Theta quasi-periodicity gives

\[
\frac{\prod_{j=0}^{s-1}\theta(u^2q_*^{2j};p^2)}
{\prod_{j=1}^{s-1}\theta(q_*^{2j};p^2)}
=u^{-(aN-1)(s-1)}
\frac{\theta(u^2;P)(p^2;p^2)_\infty^2}{(P;P)_\infty^2}.
\tag{14}
\]

The first-nome powers and theta-shift signs cancel in this ratio. Equations (13)–(14) prove (12).

For the unfiltered period, the entire allocation sum collapses:

\[
\boxed{W_{N,s}[1]=s^{m-1}/m!.}
\tag{15}
\]

Indeed a support of size \(\ell\) has \(\binom{s-1}{\ell-1}\) positive-value assignments. Summing cyclic gap compositions gives

\[
\sum_{\ell\ge1}\frac1\ell\binom{s-1}{\ell-1}
[x^m](e^x-1)^\ell
=\frac1s[x^m](e^{sx}-1)
=\frac{s^{m-1}}{m!}.
\tag{16}
\]

Thus (12)–(15) include all cyclic allocations and their physical incidence.

## All source branches

For \(\xi^s=1\), set

\[
q_\xi=(\xi p^{1/s})^{aN},\qquad
P_\xi=(\xi p^{1/s})^2.
\tag{17}
\]

These are all distinct source roots. They satisfy \(P_\xi^s=p^2\) and \(q_\xi=P_\xi^{am}\). The complete branch coefficient is (11)–(12) with \(P\) replaced by \(P_\xi\), and with

\[
y_\ell=P_\xi^{a[mK_\ell-s(\ell-1)]}.
\tag{18}
\]

Let \(\mathcal T_N^U=[h^{-m}]I_N^U\). The exact normalization is

\[
\lim_{q\to q_\xi}(1-q^sp^{-aN})\mathcal T_N^U[B_N]
=C_{N,s,\xi}[B_N].
\tag{19}
\]

Therefore the canonical sum of simple-\(q\) polar parts of the whole source family is

\[
\boxed{
\mathscr P_{N,s}[B_N]
=\frac1s\sum_{\xi^s=1}
\frac{C_{N,s,\xi}[B_N]}{1-q/q_\xi}.
}
\tag{20}
\]

The factor \(1/s\) follows from
\(1-q^sp^{-aN}=s(1-q/q_\xi)+O((q-q_\xi)^2)\).
Coefficient extraction in (20) is an exact root-of-unity projection: only combinations of the theta degree and \(q_\xi^{-D}\) with integral first-nome degree survive. The fractional powers in one branch do not define a replacement coefficient chamber.

In the adapted chart \(u=p^av\), the unfiltered branch formula becomes

\[
\boxed{
C_{N,s,\xi}
=\frac{(-1)^{asm}s^{m-1}}{2^m m!}
p^{(a^2N^2+aNs)/2}
v^{m[aN+(1-a)s-1]}
\left[\frac{\theta(v^2;P_\xi)}{(P_\xi;P_\xi)_\infty^2}\right]^m.
}
\tag{21}
\]

The Jacobi triple product makes its core an \(m\)-dimensional theta lattice with \(3m\)-colored partitions. The color count is independent of \(s\), but the nome \(P_\xi\) retains essential \(s\)-dependence. The [Galois and charge analysis](antipodal-ramified-source-assembly-36.md) treats the assembled family separately; the present note does not assert a uniform entropy bound from (21).

## Filter degree and sign

The prescribed collective statistic on (10) is

\[
Q_N(\mathcal Y_{\boldsymbol k})
=1+\frac{p^a+p^{-a}-2}{N^2}
\left(\sum_\ell y_\ell\right)\left(\sum_\ell y_\ell^{-1}\right).
\tag{22}
\]

At the positive branch \(0<p<1\), every \(y_\ell>0\), so \(Q_N>1\). The original central binomial filter has a constant nonzero sign on this interval. Its weighted sum (11) cannot cancel. The diffuse weight is generically nonzero; as \(p\to1\), it tends to the nonzero unfiltered weight.

Every eigenvalue ratio on this orbit has first-nome exponent between \(-a(N-1)\) and \(a(N-1)\), in fractional increments. The degree-\(K_N\) filter therefore has support

\[
[-a(N-1)K_N,\ a(N-1)K_N].
\tag{23}
\]

The coefficient norms of \(Q_N\) and \(1-Q_N\) are at most two and one. Retaining the original degree, threshold, and normalization gives

\[
\boxed{
\|W_{N,s}[B_N]\|_1
\le2\cdot3^{K_N}\frac{s^{m-1}}{m!}.
}
\tag{24}
\]

This follows by the triangle inequality and the positive gap-weight sum (15). It does not make a filter of degree proportional to \(N^2\) negligible.

## Coalescing wall and assembly boundary

The clean condition \(\gcd(aN,s)=1\) is essential. In general,

\[
t^Np^rq^s
=(t^2p^{2a})^\ell
t^{N-2\ell}p^{r-2a\ell}q^s.
\tag{25}
\]

For \(r\ge2a\ell\), the shorter-cycle wall on the right meets the maximal wall at \(h=0\). For example \(N=6,a=1,r=2,s=3\) gives the primitive wall \(t^6p^2q^3=1\) meeting \(t^4q^3=1\). Even at \(r=0\), \(\gcd(N,s)=1\) alone is insufficient: \(N=4,a=3,s=3\) also meets \(t^2p^2q=1\).

At these intersections, multiplying a maximal-wall residue by \(h^m\) is not by itself an extraction of a highest-aggregate source residue. The other source divisors must be grouped. Formula (4) remains the complete generic residue on its own divisor; the two-divisor interchange is claimed only under (7).

For a positive-\(q\) antipodal intersection,

\[
q^s=p^{aN-r},\qquad 0\le r<aN.
\]

Its geometric denominator in the original source chart is

\[
[1-(-1)^s v^sz^s p^{-(aN-r+s)}]^{-1}.
\tag{26}
\]

A block of source degree \(D=s\ell\) shifts first-nome degree by

\[
-(aN-r+s)\ell
=-\left(1+\frac{aN-r}{s}\right)D
= -O_a(ND).
\tag{27}
\]

The unchanged filter adds the explicit \(O_a(NK_N)\) range in (23). In the clean family, (21) leaves a theta/partition core of nonnegative degree before these shifts and the exact Galois projection.

The number of allocations is not the combinatorial obstruction: for \(r<aN\) and \(s\le D\le\eta N^2\),

\[
\log\!\left[
\binom{N+r-1}{r}\binom{N+s-1}{s}
\right]=O_a(N\log(N+1)).
\tag{28}
\]

There are only polynomially many \(r,s\) and branch labels in this range. Restricting a sum of source families to \(s\le D\), however, requires a specified Taylor subtraction of each full polar family; its unsubtracted interpolation numerator can affect lower degrees. Such subtractions alter the holomorphic remainder.

The new formulas provide complete residue data and exact degree bookkeeping. They do not control that holomorphic remainder or the coalescing families in (25). No \(SU(N)\) coefficient transfer is made by dividing an isolated polar part by an exterior abelian value.
