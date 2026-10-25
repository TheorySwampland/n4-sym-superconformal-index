# Normal domain and required jet on the terminating slice

Date: 2026-10-25. Batch 43, starting from baseline \(\texttt{5e61708}\). The full scalar residue requires exactly \(\lfloor N/2\rfloor-1\) normal derivatives of the cleared current. On the terminating slice, a normal disk of radius \(c/N^2\) is valid uniformly over the entropy nome circle and every finite insertion. This radius is sharp in order: an actual completed scalar pole occurs at \(h=1-p^{2/N}\) for every even rank.

The nearby pole has an explicit nonzero residue. It is not merely a denominator of an individual flow or a captured component. Nevertheless its existence does not obstruct scalar-residue extraction: the required derivative order is only \(O(N)\), so the shrinking-disk Cauchy factor remains \(e^{O(N\log N)}\). The missing estimate is a bound on the completed current, or directly on its principal-part projection, on that legal domain.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [finite directed-flow continuation](macdonald-terminating-highest-current-42.md), the [complete scalar-residue formula](macdonald-source-operator-regrouping-37.md), and the finite terminating kernel. The arguments below concern new normal-domain information; the batch-42 highest-current proof was not rerun.

## Exact normal order

Keep

\[
t=-p^{-a}s,\qquad u=p^{a+1},\qquad
h=1-s^2,\qquad m=\lfloor N/2\rfloor,
\qquad a\ge1.
\tag{1}
\]

For the complete continued current with its unchanged insertion or filter, write

\[
P_N(h)=h^m\mathcal I_N(t,u,z;p).
\]

At original first-scalar charge \(k\), its full local scalar residue is

\[
\boxed{
-\frac{(-1)^kp^{ak}}2
[h^{m-1}](1-h)^{-k/2-1}P_N(h).
}
\tag{2}
\]

Thus every jet \(0,\ldots,m-1\) can be needed. The largest required order is linear in rank, including when \(k=O(N^2)\); it is neither fixed nor quadratic.

On a disk \(|h|\le r_N\) with \(r_N=O(N^{-2})\), the extra scalar factor in (2) has modulus \(e^{O(1)}\) for \(k=O(N^2)\). Cauchy extraction costs

\[
r_N^{-(m-1)}=\exp[O(N\log N)].
\tag{3}
\]

Consequently a subquadratic bound on the current on this disk would suffice. A rank-independent disk is not necessary.

## A legal disk for every polynomial insertion

The terminating face kernel is

\[
K_{a,s}(r)=\prod_{j=0}^a
\frac{1-p^jr}{1+sp^{-j}r}.
\tag{4}
\]

In the Cauchy expansion used in batch 42, every possible scalar denominator comes from a simple directed cycle:

\[
1-(-s)^\ell p^{-K},
\qquad
1\le\ell\le N,\qquad 0\le K\le a\ell.
\tag{5}
\]

This includes the full physical continuation of each permutation summand. A finite insertion changes its divergence numerator, not the list of cycle denominators. The order at \(h=0\) is at most \(m\), and multiplying by \(h^m\) removes it.

Take the complete nome circle

\[
|p|=\rho_N=e^{-\beta/(N+1)},\qquad \beta>0.
\tag{6}
\]

If \(K\ge1\), a zero of (5) satisfies

\[
|s|=\rho_N^{K/\ell},
\qquad
|h|=|1-s^2|
\ge1-\rho_N^{2K/\ell}
\ge1-\rho_N^{2/N}.
\tag{7}
\]

For \(K=0\), the nonzero \(h\)-values are cyclotomic. Their distance from zero is at least \(2\sin(\pi/N)\), with the irrelevant small-rank cases interpreted directly. Thus for any fixed \(0<\vartheta<1\), and all sufficiently large \(N\),

\[
\boxed{
r_N=\vartheta\bigl(1-\rho_N^{2/N}\bigr)
=\frac{2\vartheta\beta}{N(N+1)}+O(N^{-4})
}
\tag{8}
\]

is a legal normal disk for \(P_N\), uniformly in the phase of \(p\).

The statement is coefficientwise in the complete physical transverse source. At each fixed transverse degree that source is a finite Laurent-polynomial gauge insertion with coefficients holomorphic in \(s\) near one, so (5) still applies. It is also uniform in the degree of the original polynomial filter and in the number of finite first-mode marks. This is a domain statement, not a uniform bound on their sizes.

An unrestricted resummation in \(z\) can have additional moving source poles. It must not be inferred to be holomorphic on a large joint \(h,z\) disk merely from (8).

## An actual pole at the disk scale

It is useful to distinguish the normal variable from the physical second nome. Write

\[
v=-s.
\]

For every even \(N\), take real \(0<p<1\) and

\[
\zeta=-p^{1/N},\qquad \zeta^N=p.
\tag{9}
\]

The finite kernel has a completed simple pole at

\[
v=\zeta,\qquad
h_*=1-\zeta^2=1-p^{2/N}.
\tag{10}
\]

At this point a cycle denominator can vanish only when
\(v^\ell p^{-K}=1\). Taking moduli and using \(\zeta^N=p\) forces
\(\ell=NK\). The rank bound therefore leaves only
\(\ell=N\), \(K=1\).
Such a cycle has \(N-1\) zero-color edges and exactly one edge of color one. Up to permutation and common rotation, its gauge orbit is

\[
\mathcal Z_N(\zeta)
=(1,\zeta,\ldots,\zeta^{N-1}).
\tag{11}
\]

The eigenvalues in (11) are distinct. On this orbit exactly \(N\) bosonic denominator factors vanish: the \(N-1\) successive zero-color edges and the closing color-one edge. All other factors are nonzero. Thus the gauge intersection is a single cycle with no additional contact denominator; its scalar pole is simple.

The normalized cycle constant term is
\(\operatorname{CT}\prod_i(1-w_iZ_i/Z_{i+1})^{-1}
=(1-\prod_iw_i)^{-1}\) in the original chamber. It fixes the cycle incidence to one. There are \(N!\) labelled versions of (11), and the Weyl factor \(1/N!\) cancels that multiplicity. Hence the complete pole coefficient equals the remaining integrand evaluated on (11), rather than an unspecified polar-component multiple.

For a common-rotation-invariant symmetric polynomial \(F\), define

\[
\mathcal R_{N,a}[F]
=\lim_{v\to\zeta}
\left(1-\frac{v^N}{p}\right)\mathcal I_{N,a}^U[F].
\]

The exact result is

\[
\boxed{
\mathcal R_{N,a}[F]
=R_{N,a}(\zeta)\,F(\mathcal Z_N(\zeta)),
\qquad
R_{N,a}(\zeta)
=
\zeta^{\,A N^3/2-aN^2-N(N-1)/2}
\frac{(\zeta^{aN};\zeta)_N}{(\zeta;\zeta)_N},
}
\tag{12}
\]

where \(A=a(a+1)\). Every factor is nonzero for \(a\ge1\) and \(0<|\zeta|<1\). This proves the pole in (10) belongs to the actual unfiltered current. The abelian division for \(SU(N)\) is finite and nonzero there and does not remove it.

For completeness, the product evaluation can be checked by grouping the directed orbit ratio \(Z_i/Z_j=\zeta^d\), whose multiplicity is \(N-|d|\). Before removing the \(N\) zero factors, the integrand is

\[
\prod_{i\ne j}(1-Z_i/Z_j)
\prod_{i,j}
\frac{\prod_{k=1}^a(1-p^kZ_i/Z_j)}
{\prod_{k=0}^a(1-vp^{-k}Z_i/Z_j)}.
\tag{13}
\]

After setting \(p=\zeta^N\), the net positive-exponent product is
\((\zeta^{aN};\zeta)_N/(\zeta;\zeta)_N\).
Converting all negative powers to positive ones contributes the exponent in (12). The sign is
\((-1)^{N-aN^2}=1\) at even rank. This yields the displayed formula including its normalization.

An exact rank-two calculation, retained in the [script](macdonald-terminating-nearby-pole-43.py) and [output](macdonald-terminating-nearby-pole-43.json), checks the new normalization at \(a=1\). It gives
\[
\lim_{p\to v^2}(1-v^2/p)\mathcal I_{2,1}^U
=v^3(1+v+v^2),
\]
which is (12). This is one bounded author check, not a rank scan.

## Size of the nearby residue

At the entropy scale (6), let \(\zeta=-r\), with
\(r=e^{-\beta/[N(N+1)]}\), and write \(N=2m\). Separating even and odd Pochhammer factors gives

\[
\log|R_{N,a}|
=-\frac{\beta A}{2}N
+\frac N2\bigl((a+1)\log(a+1)-a\log a\bigr)
+O_{a,\beta}(\log(N+1)).
\tag{14}
\]

To see the second term, the even-factor ratio differs by \(e^{O(1)}\) from
\[
\prod_{j=0}^{m-1}\frac{am+j}{j+1}
=\binom{(a+1)m-1}{m};
\]
the odd-factor ratio has logarithm \(O(1)\). Stirling's estimate then proves (14). The monomial in (12) supplies the first term.

Thus this nearest pole has only linear-rank logarithmic residue size. Its orbit also has

\[
X_1(\mathcal Z_N)
=\zeta^{1-N}\frac{(1-p)^2}{(1-\zeta)^2}
=O_\beta(N^{-2}).
\tag{15}
\]

At the positive nome radius it therefore does not create a large raw first-mode coherent residue, even for a quadratic mark count. This last statement is a pointwise orbit estimate; it is not a replacement for the original joint coefficient norm.

The pole in \(P_N=h^m\mathcal I_N\) is still nonzero because \(h_*\ne0\). Therefore no fixed normal disk can work uniformly in rank, and the order of the radius (8) cannot be enlarged uniformly past \(N^{-2}\) in this entropy-scale family.

## Principal-part projection and remaining bound

A nearby scalar pole is analytic at the target point \(h=0\). Subtracting its whole local polar family from \(\mathcal I_N\) does not change the scalar principal part at zero. After multiplication by \(h^m\), that subtraction starts at degree \(m\) and is annihilated by the required Taylor projection through \(m-1\).

It is important to subtract the whole expression before splitting \(h^m\) into partial fractions: the resulting pole and polynomial pieces can cancel in precisely those low Taylor coefficients. Bounding the pole piece alone would lose this cancellation.

The legal disk and exact derivative count establish the correct domain for a possible norm argument. They do not bound all nonmatching permutation terms of the complete current there. Such a bound, or a direct bound on
\[
\operatorname{pr}_{<m}\bigl(h^m\mathcal I_N\bigr),
\]
is still needed for the full scalar residue. The companion [mixed-source subtraction](macdonald-terminating-regular-source-pole-43.md) removes one complete physical source-pole family from that projection at every normal order, including the unchanged filter.
