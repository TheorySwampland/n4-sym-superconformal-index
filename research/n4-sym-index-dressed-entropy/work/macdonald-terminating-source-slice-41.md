# A terminating source slice before the antipodal limit

Date: 2026-10-25. Batch 41, starting from baseline \(\texttt{05dc3aa}\). On the exact scalar slice \(u=p^{a+1}\), the complete face gauge kernel becomes a finite rational product throughout the normal coordinate. At the wall, the interaction of an antipodal pair with any other gauge variable is constant. The complete transverse source on the same slice uses only odd gauge modes at highest normal order.

These are exact identities of the full integrand and its physical continuation. They identify a promising nonperturbative specialization of the source. They do not prove that the complete highest current is supported only on independent antipodal pairs: that conclusion still requires control of the transported contour and connected contact contribution. No source coefficient norm is inferred by restricting to this one scalar slice.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The parameter and source conventions are those of the [completed source regrouping](macdonald-source-operator-regrouping-37.md). Every identity below follows from finite product cancellation; no numerical computation is used.

## Finite face kernel

Fix \(a\ge1\), and write

\[
t=-p^{-a}s,\qquad u=p^{a+1},\qquad
s=(1-h)^{1/2}.
\tag{1}
\]

For one directed root ratio \(r=Z_i/Z_j\), the exact face Weyl kernel is

\[
K(t,u;r)
=\frac{(r;p)_\infty(tur;p)_\infty}
{(tr;p)_\infty(ur;p)_\infty}.
\]

Since \(tu=-ps\), both ratios telescope:

\[
\boxed{
K_{a,s}(r)
=\frac{(r;p)_{a+1}}
{(-p^{-a}sr;p)_{a+1}}
=
\frac{\prod_{k=0}^a(1-p^kr)}
{\prod_{k=-a}^0(1+sp^kr)}.
}
\tag{2}
\]

The complete abelian face factor likewise becomes

\[
\boxed{
\mathcal I_1^U(t,p^{a+1},0;p)
=c_a(s;p)
:=\frac{(p;p)_a}{(-p^{-a}s;p)_{a+1}}.
}
\tag{3}
\]

For every finite common-rotation-invariant insertion \(F\), the exact auxiliary integral is consequently

\[
\boxed{
\mathcal I_N^U[F]
=\frac{c_a(s;p)^N}{N!}
\operatorname{CT}_{\rm phys}
\left[
F(Z)\prod_{i\ne j}K_{a,s}(Z_i/Z_j)
\right].
}
\tag{4}
\]

Initially \(|p|<1\) and \(|s|<|p|^a\), so \(|t|<1\) and the usual Weyl contour gives the defining chamber. The symbol \(\operatorname{CT}_{\rm phys}\) thereafter means its meromorphic continuation. It is not permission to expand the finite denominators in a new chamber at \(s=1\). In particular, the poles with nonzero \(p\)-shift cross the original contour along this continuation.

The original filter remains the same \(F\) in (4), at its full prescribed degree. The \(SU(N)\) face formula divides by (3) exactly once, before extracting any normal coefficient.

## Constant interaction of an antipodal pair

At \(s=1\), define \(K_a=K_{a,1}\). Then

\[
K_a(r)K_a(-r)
=\frac{(r^2;p^2)_{a+1}}
{(p^{-2a}r^2;p^2)_{a+1}}
=\prod_{k=1}^a
\frac{1-p^{2k}r^2}{1-p^{-2k}r^2}.
\tag{5}
\]

For each \(c=p^{2k}\),

\[
\frac{(1-cr^2)(1-c/r^2)}
{(1-c^{-1}r^2)(1-c^{-1}/r^2)}
=c^2.
\]

Multiplying these identities proves

\[
\boxed{
K_a(r)K_a(-r)K_a(r^{-1})K_a(-r^{-1})
=p^{2a(a+1)}.
}
\tag{6}
\]

Thus a gauge pair \((y,-y)\) has constant directed interaction with any other gauge variable. Two antipodal pairs have cross interaction \(p^{4a(a+1)}\). The equalities are rational identities, so their apparent isolated singularities cancel in the full products.

Equation (6) removes every dependence on a pair center from that particular cross interaction. It is stronger than a bound for one chosen center configuration. It still concerns the contracted integrand on the paired locus, rather than the complete continued current.

## Full transverse source at highest normal order

Keep the physical relation

\[
q=tuz/p=-sz.
\]

The difference between the physical virtual alphabet and its face value is exactly

\[
\delta B_n
=
\frac{z^n(1-p^{(a+1)n})(1-(-s)^n)}
{1-(-sz)^n}.
\tag{7}
\]

At \(s=1\), every even mode vanishes. For odd \(n\),

\[
\frac{\delta B_n}{n\chi_n}
=
\frac{2z^n}{n(1+z^n)}
\left(2+\sum_{k=1}^a(p^{kn}+p^{-kn})\right).
\tag{8}
\]

Here \(\chi_n=(1-p^n)/(1-t^n)\). Hence the exact relative \(U(N)\) source on the wall is

\[
\boxed{
\exp\!\left[
\sum_{\substack{n\ge1\\ n\ {\rm odd}}}
\frac{2z^n}{n(1+z^n)}
\left(2+\sum_{k=1}^a(p^{kn}+p^{-kn})\right)
X_n
\right],
\qquad X_n=p_n(Z)p_n(Z^{-1}).
}
\tag{9}
\]

All transverse degrees are retained in (9). This is not a fixed-order source expansion. In the original \(SU(N)\) expression, replace \(X_n\) by \(X_n-1\) and retain the complete abelian factor accordingly.

On an even antipodal alphabet \(Z=(y_1,-y_1,\ldots,y_m,-y_m)\), every odd \(p_n\) vanishes, so the relative \(U(N)\) source in (9) equals one. On an odd alphabet with one additional variable, every odd \(X_n\) equals one, so the relative \(SU(N)\) source equals one. These are exact statements about those gauge alphabets.

The first-mode filter on an even antipodal alphabet has \(X_1=0\), and therefore \(C_K(1-X_1/N^2)=0\), \(D_K(1-X_1/N^2)=1\), for every original \(J<K\). Such evaluations do not establish the same identities for a contact current with derivatives transverse to that alphabet.

## Remaining contact and coefficient issue

The rational kernel (2) retains all poles that were crossed from the defining chamber. Their full incidence, including coalescing center contacts, must be included before a highest normal coefficient is extracted. A tempting conclusion would be that (6) reduces the complete current to free antipodal pairs, and then that (9) proves its transverse independence. The finite product identities alone do not establish that conclusion.

In particular, a normal derivative of (7) turns on even modes, and derivatives of the paired constraint can make an odd-mode insertion nonzero. The actual scalar residue uses lower normal orders as well as the highest one. They cannot be obtained by simply setting \(s=1\) inside (4).

There is also a distinct coefficient limitation. The condition \(u=p^{a+1}\), or \(v=p\) in the adapted chart \(u=p^av\), is one complex slice. A coefficient norm in independent \(p,v\) variables requires information off that slice. Even a complete all-rank current theorem there would not by itself prove the original near-face coefficient estimate.

The slice provides an exact finite rational starting point for a future contact calculation and an all-degree cancellation target. The present batch retains it as a proved integrand identity, with the current-level and uniform-source extensions explicitly open.
