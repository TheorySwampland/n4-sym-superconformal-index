# A source-radius obstruction for the complete antipodal aggregate

Date: 2026-10-23. At even rank \(N\), the complete index has a genuine scalar pole at \(q t^N=1\). Its exact residue is a finite theta quotient. This residue has an antipodal pole of order \(N/2\), so the **highest complete antipodal aggregate itself** has a pole at \(q=p^{aN}\). In the original source chart this is the curve

\[
u x_3=-p^{a(N+1)+1}.
\tag{1}
\]

Consequently no fixed bidisc in the two scalar sources can support holomorphy of these aggregates uniformly in rank. This obstruction survives the original central filter and, generically, the original diffuse filter. It is an exact statement about the completed physical period, calibrated by a full-index specialization; it is not an inference from a single unassembled pinch.

The [entry](../ENTRY.md) was read in full. The starting point is the physical normalization and continuation in [the joint-germ theorem](double-scalar-joint-germ-pole-clearing-34.md). That theorem remains valid at every fixed rank. The present result explains why its source neighborhood cannot be made independent of rank.

## Convention and physical integral

Write \(z=x_3\) for the third scalar fugacity and \(Z_i\) for gauge eigenvalues. Retain

\[
tuz=pq,\qquad q=\frac{tuz}{p}.
\tag{2}
\]

Let \(\Gamma(x)=\Gamma_e(x;p,q)\),

\[
\theta(x;p)=(x;p)_\infty(p/x;p)_\infty,
\qquad
\kappa=(p;p)_\infty(q;q)_\infty,
\]

and

\[
\mathfrak c=\kappa\Gamma(t)\Gamma(u)\Gamma(z).
\tag{3}
\]

The original \(U(N)\) period, including a common-rotation-invariant symmetric polynomial filter \(B_N\), is

\[
I_N^U[B_N]
=\frac{\mathfrak c^N}{N!}
\int_{\mathcal C_{\mathrm{phys}}}
B_N(Z)\prod_{i\ne j}
\frac{\Gamma(tZ_i/Z_j)\Gamma(uZ_i/Z_j)\Gamma(zZ_i/Z_j)}
{\Gamma(Z_i/Z_j)}
\prod_{i=1}^{N-1}\frac{dZ_i}{2\pi iZ_i}.
\tag{4}
\]

The last eigenvalue can be fixed to one because the integrand is invariant under common rotation. The contour denotes the continuation of the original inside contour, with its crossed residues retained. The complete \(SU(N)\) index is \(I_N^U/\mathfrak c\), once and only once.

We use the standard meromorphic continuation of (4). The relevant analytic input is Rains, [*Transformations of elliptic hypergeometric integrals*, Appendix 10, Theorem 10.2 and Corollary 10.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf#page=68): contour continuation is obtained by finite residue corrections, and the resulting parameter dependence is meromorphic. Here each individual gauge variable has incoming and outgoing elliptic-Pochhammer pole strings; their parameters are monomials in the remaining variables. The paired vector factor is holomorphic on \(\mathbb C^*\), so only the three scalar strings contribute poles. Iterating the one-variable statement gives the required local continuation. On compact parameter neighborhoods with \(0<|p|,|q|<1\), only finitely many strings can participate in a given pinch.

## The complete pole at \(q t^N=1\)

Set

\[
S_N=1-qt^N.
\tag{5}
\]

At a generic point of \(S_N=0\), take \(p,t,u\) as independent parameters, with

\[
q=t^{-N},\qquad z=p\,t^{-(N+1)}u^{-1}.
\tag{6}
\]

The physical period has the exact residue identity

\[
\boxed{
\left.S_N I_N^U[B_N]\right|_{S_N=0}
=B_N(1,t,\ldots,t^{N-1})
\prod_{r=1}^{N}\frac{\theta(ut^r;p)}{\theta(t^r;p)}.
}
\tag{7}
\]

The right side is generically nonzero whenever the displayed filter value is not identically zero.

### Exhaustion of the critical configuration

A scalar pole identifies two eigenvalues by a directed edge with multiplier \(t p^j q^k\), \(u p^j q^k\), or \(z p^j q^k\), where \(j,k\ge0\). A pinching graph contains a directed cycle. A simple cycle has length at most \(N\).

Suppose a cycle contains \(\ell\) edges of the first scalar color, \(r\) of the second, and \(s\) of the third, and has total nome exponents \(j,k\ge0\). Its scalar relation is

\[
t^\ell u^r z^s p^j q^k=1,
\qquad \ell+r+s\le N.
\tag{8}
\]

On (6), this becomes

\[
t^{\ell-s-N(k+s)}u^{r-s}p^{j+s}=1.
\tag{9}
\]

Generic independence of \(p,t,u\) forces

\[
r=s=0,\qquad j=0,\qquad \ell=Nk.
\]

The nonempty cycle and the rank bound therefore force \(\ell=N\), \(k=1\). It uses every eigenvalue, all its scalar colors are \(t\), and exactly one of its edges carries one power of \(q\). There is one critical orbit, up to permutation and common scaling:

\[
\mathcal Z_N(t)=\{1,t,\ldots,t^{N-1}\}.
\tag{10}
\]

At a generic point of (6), the only pole factors on this orbit are the \(N-1\) factors \(\Gamma(1)\) from the ordinary chain and the closing factor \(\Gamma(t^N)=\Gamma(q^{-1})\). The paired vector factor has no zero there: \(t^r\), \(0<|r|<N\), is neither a \(p\)-power nor a \(q\)-power at a generic point. The other-flavor factors are also nonzero generically. The pole is simple because there are \(N\) independent cycle-edge factors and \(N-1\) gauge directions.

Thus every contribution to the physical \(S_N\) residue is supported on the same orbit and has the same regular kernel value. Its overall constant is fixed by physical incidence and the original Weyl normalization. The exact specialization below determines that constant; no positivity or noncancellation assumption about separate contour terms is made.

### Gamma telescope and incidence calibration

The elementary identities are

\[
\Gamma(qx)=\theta(x;p)\Gamma(x),
\qquad
\Gamma(x)\Gamma(pq/x)=1,
\qquad
\lim_{x\to1}(1-x)\Gamma(x)=\kappa^{-1}.
\tag{11}
\]

At (10), the multiplicity of a ratio \(t^r\) is \(N-|r|\). After removing the \(N\) cycle poles and combining the Cartan factors, the first-scalar and vector terms give

\[
\frac1{\theta(q^{-1};p)}
\prod_{r=1}^{N-1}\frac{\Gamma(t^r)}{\Gamma(t^{-r})}.
\tag{12}
\]

Since \(q=t^{-N}\), the product in (12) is

\[
\prod_{r=1}^{N-1}\theta(t^r;p)^{-1},
\]

and the first factor supplies \(\theta(t^N;p)^{-1}\).

The second and third scalar factors telescope separately. Balancing gives

\[
\Gamma(zt^r)=\Gamma(ut^{1-r})^{-1}.
\]

Consequently their full Cartan-plus-root product is

\[
\begin{aligned}
\prod_{r=1-N}^{0}\Gamma(ut^r)
\prod_{r=1}^{N}\Gamma(ut^r)^{-1}
&=\prod_{r=1}^{N}
\frac{\Gamma(qut^r)}{\Gamma(ut^r)}\\
&=\prod_{r=1}^{N}\theta(ut^r;p).
\end{aligned}
\tag{13}
\]

The \(\kappa^N\) from the original Cartan factor cancels the \(N\) pole normalizations. Equations (12)–(13) give the quotient in (7), multiplied only by the total physical incidence.

To determine it, interchange the two angular nomes and take the physical Macdonald axis. The exact completed index there is

\[
I_N^U(t;q)
=\frac{(q;q)_\infty}
{(t;t)_N(qt^N;q)_\infty}.
\tag{14}
\]

At \(qt^N=1\), only one factor in its denominator vanishes, and

\[
\lim_{S_N\to0}S_N I_N^U(t;q)
=\frac1{(t;t)_N}\ne0.
\tag{15}
\]

In this same specialization the theta quotient in (7) tends to exactly \(1/(t;t)_N\). The finite-rank analytic-insertion theorem applies at this simple wall as well, so the specialization is a legitimate limit of the physical residue. The total incidence is therefore one. Meromorphic continuation gives (7) on the generic divisor. Multiplication by an analytic filter inserts its value at (10), proving the filtered formula without changing its degree, threshold, or normalization.

## Intersection with the antipodal divisor

Now fix \(0<p<1\), \(a\ge1\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
t=t_0(1-h)^{1/2},\qquad m=\lfloor N/2\rfloor.
\tag{16}
\]

The intersection of \(S_N=0\) with \(h=0\) is

\[
q_N=t_0^{-N}=(-1)^N p^{aN},
\qquad
u z=(-1)^{N+1}p^{a(N+1)+1}.
\tag{17}
\]

For even \(N\), the second nome \(q_N\) is positive. Both scalar sources can have modulus \(p^{[a(N+1)+1]/2}\), which tends exponentially to zero.

At a generic point of this intersection in the remaining source \(u\), the only local parameter polar divisors are \(h=0\) and \(S_N=0\). Here is the additional cycle check. In (8), generic \(u\) first forces \(r=s\). Substituting (17), the exponent of \(p\) is

\[
j+r+aN(k+r)-a(\ell-r).
\tag{18}
\]

If \(r\ge1\), the length bound \(\ell+2r\le N\) makes (18) at least

\[
r+3ar+aN(r-1)>0.
\]

So no mixed-flavor cycle can resonate. For \(r=0\), the condition is \(j=a(\ell-Nk)\). If \(k=0\), the relevant even-\(\ell\) components are precisely the antipodal divisor. If \(k\ge1\), the rank bound leaves only \(k=1,\ell=N,j=0\), namely \(S_N=0\).

The finite-rank ceiling from [the joint-germ theorem](double-scalar-joint-germ-pole-clearing-34.md) gives divisorial order at most \(m\) along \(h=0\); this identity continues along that divisor. The order along \(S_N\) is one by (7). The preceding classification therefore implies that, near a generic intersection point,

\[
P_N(h,u,q):=h^m S_N(h,q)\,I_N^U[B_N]
\tag{19}
\]

is holomorphic. This is the local normal-crossing statement needed to interchange the two leading coefficients. In particular, a pole of the \(S_N\)-residue of order \(m\) in \(h\) produces a pole of the actual highest antipodal coefficient in \(q\). The conclusion would not follow merely from the existence of a moving divisor without this order calculation.

## Exact mixed coefficient

Theta quasi-periodicity gives

\[
\theta(p^{-L}x;p)
=(-x)^L p^{-L(L+1)/2}\theta(x;p),
\qquad L\in\mathbb Z_{\ge0},
\tag{20}
\]

and

\[
\theta(x;p)=(p;p)_\infty^2(1-x)+O((1-x)^2)
\quad (x\to1).
\tag{21}
\]

Thus for even \(r=2k\),

\[
\frac{\theta(ut^r;p)}{\theta(t^r;p)}
=\frac{u^{ar}\theta(u;p)}
{(p;p)_\infty^2\,k\,h}\,(1+O(h)),
\tag{22}
\]

whereas for odd \(r\),

\[
\left.\frac{\theta(ut^r;p)}{\theta(t^r;p)}\right|_{h=0}
=u^{ar}\frac{\theta(-u;p)}{\theta(-1;p)}.
\tag{23}
\]

The integer powers of \(p\) cancel between numerator and denominator. Hence the unfiltered mixed coefficient is

\[
\boxed{
C_N(u;p)
=\lim_{h\to0}h^m
\prod_{r=1}^{N}\frac{\theta(ut^r;p)}{\theta(t^r;p)}
=
\frac{
u^{aN(N+1)/2}\theta(u;p)^m\theta(-u;p)^{N-m}
}{
m!(p;p)_\infty^{2m}\theta(-1;p)^{N-m}
}.
}
\tag{24}
\]

For the even ranks relevant to positive \(q_N\), this simplifies to

\[
\boxed{
C_{2m}(u;p)
=\frac{u^{aN(N+1)/2}}{m!}
\left[
\frac{\theta(u^2;p^2)}
{2(p^2;p^2)_\infty^2}
\right]^m,
\qquad N=2m.
}
\tag{25}
\]

It is nonzero for generic \(u\ne0\). As a consistency identity on the intersection curve \(uz=-p^{a(N+1)+1}\), the right side of (25) is invariant under exchanging \(u\) and \(z\); this follows directly from (20).

Let

\[
\mathcal T_N^U[B_N](u,q;p)
=\lim_{h\to0}h^m I_N^U[B_N](t(h),u;p,q)
\tag{26}
\]

be the highest coefficient of the actual aggregate, continued from the source origin. Equations (7), (19), and (24) prove

\[
\boxed{
\lim_{q\to q_N}
\left(1-\frac q{q_N}\right)
\mathcal T_N^U[B_N](u,q;p)
=B_N(\mathcal Z_N(t_0))\,C_N(u;p).
}
\tag{27}
\]

For \(SU(N)\), the right side is divided by the complete physical abelian factor \(\mathfrak c(t_0,u,z;p,q_N)\). That factor is analytic and nonzero at a generic intersection point, so it does not remove the pole. No change of the initial coefficient chamber is involved in (26)–(27).

## Original filter

For the prescribed collective statistic,

\[
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2},
\]

the critical orbit gives

\[
Q_N(\mathcal Z_N(t))
=1-\frac{
(1-t^N)(1-t^{-N})
}{
N^2(1-t)(1-t^{-1})
}.
\tag{28}
\]

This is a nonconstant Laurent polynomial in \(t\). Thus any nonzero original polynomial filter is nonzero on the generic \(S_N\) divisor.

For even \(N\) and \(t_0=-p^{-a}\), the product \(p_1p_{-1}\) in (28) is strictly negative, so \(Q_N(\mathcal Z_N(t_0))>1\). If the original central filter is

\[
C_K(Q)=\sum_{j=0}^{r_K}\binom Kj Q^j(1-Q)^{K-j},
\qquad 0\le r_K<K,
\tag{29}
\]

then

\[
C_K'(Q)
=-K\binom{K-1}{r_K}Q^{r_K}(1-Q)^{K-r_K-1}.
\tag{30}
\]

Since \(C_K(1)=0\), its derivative has a fixed nonzero sign for \(Q>1\), and therefore \(C_K(Q)\ne0\) throughout that interval. The highest central aggregate consequently has the pole (27) for every \(0<p<1\), at generic \(u\). The original diffuse filter \(D_K=1-C_K\) also preserves it except at its finite set of roots in \(Q\); equivalently it preserves the pole for generic \(p\). At least one of the two complementary filters preserves it at every intersection.

All statements use the original \(K_N\), cutoff \(r_{K_N}\), and factor \(N^{-2}\). A bounded unitary-cycle filter need not remain bounded on the radial orbit (10); replacing its value there by one would be incorrect.

## Consequence for a uniform source domain

Suppose the continued highest aggregate in (26), expressed in the original source variables \((u,z)\), were holomorphic on a bidisc

\[
|u|<\epsilon_{u,N},\qquad |z|<\epsilon_{z,N}.
\tag{31}
\]

For the unfiltered or central-filtered aggregate, (27) and (17) force

\[
\boxed{
\epsilon_{u,N}\epsilon_{z,N}
\le p^{a(N+1)+1}
\qquad (N\ \text{even}).
}
\tag{32}
\]

Indeed, if the product of the radii were larger, the polar curve in (17) would contain an open set of generic points inside the bidisc. For equal radii this gives

\[
\epsilon_N\le p^{[a(N+1)+1]/2}.
\tag{33}
\]

The same obstruction applies to the complete \(h^m I_N\) germ, and to the globally axis-cleared function \(\mathcal D_N(t;p)I_N\), even if the allowed \(h\)-radius shrinks arbitrarily with \(N\). Multiplication by either clearing factor does not remove \(S_N\) away from its intersection with the antipodal divisor.

Thus improving the recurrence constants cannot produce a rank-independent source bidisc for the actual aggregate at fixed \(0<p<1\): such a bidisc is ruled out by its exact polar geometry. This does not rule out rank-dependent nome radii approaching one. For example, \(p_N=e^{-\beta/N}\) makes \(q_N=e^{-a\beta}\) nonvanishing as \(N\to\infty\).

The residue (25) carries a large source monomial and theta coefficients coupled to the \(p\)-degree. The original filter contributes the exact additional factor in (27), which can be large on the radial orbit. No coefficient-entropy conclusion is inferred from this pole location or from a meromorphic value outside the initial coefficient chamber. The result does not decide the entropy conjecture or contradict the \(q=0\) zero-entropy factorization.
