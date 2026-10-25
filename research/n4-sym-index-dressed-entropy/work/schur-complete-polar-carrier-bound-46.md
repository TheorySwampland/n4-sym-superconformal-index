# Complete Schur polar carrier bound

Date: 2026-10-25. Batch 46. On the exact slice \(u=p\), the actual finite-rank polar carrier has subquadratic absolute coefficient growth through every quadratic transverse-source window. The estimate retains the complete physical source, the full normal principal part, the literal original filter, and the complete \(SU(N)\) abelian division. It follows from a Frobenius determinant and a finite source expansion that breaks permutation cycles before any source norm is taken.

This is a theorem at terminating depth \(a=0\). It is not an estimate at \(a\ge1\), and it does not control independent-\(u\) coefficients or prove the original entropy assertion.

The [entry](../ENTRY.md) was reread in full. The ingredients are the new cycle estimates in [the unbathed depth-zero carrier bound](macdonald-zero-depth-carrier-bound-46.md), the [stratified current theorem](macdonald-terminating-stratified-polar-current-45.md), and the [bounded quotient-source basis](macdonald-polar-quotient-source-basis-45.md). The elliptic determinant input is the Frobenius/Kronecker identity, as used in Hatsuda--Okazaki, [§3.1--§3.2, equations (3.22)--(3.26)](https://arxiv.org/pdf/2208.01426). The normalization used below is stated explicitly. No numerical computation or endpoint scan is used.

## Exact physical slice

Set

\[
u=p,\qquad t=-s,\qquad q=tz=-sz,\qquad h=1-s^2,\qquad s\to1.
\tag{1}
\]

The complete physical single-letter function becomes

\[
f_n(t,z)=
\frac{t^n+z^n-2(tz)^n}{1-(tz)^n}.
\tag{2}
\]

Indeed the general physical letter is
\(1-(1-t^n)(1-u^n)(1-z^n)/((1-p^n)(1-q^n))\).
Substitution of (1) gives (2). Thus the full slice, not merely its face value, is independent of \(p\). Its face at \(z=0\) is the depth-zero Cauchy current.

Use the multiplicative theta function

\[
\vartheta(x;q)=(x;q)_\infty(q/x;q)_\infty
\tag{3}
\]

and write \(r_{ij}=Z_i/Z_j\). For a symmetric common-rotation-invariant Laurent insertion \(F\), the exact \(U(N)\) matrix integral is

\[
\mathcal I_N^U[F](t,z)
=\frac1{N!}
\left(\frac{(q;q)_\infty^2}{\vartheta(t;q)}\right)^N
\operatorname{CT}_{\rm phys}
\left[
F(Z)\prod_{i\ne j}
\frac{\vartheta(r_{ij};q)}{\vartheta(tr_{ij};q)}
\right].
\tag{4}
\]

This first holds for \(|t|<1\), \(|z|<1\), and is then continued in \(t\). It is exactly the original physical integral of (2). The \(SU(N)\) expression divides (4) by the complete abelian function

\[
\mathcal A_1(t,z)=\frac{(q;q)_\infty^2}{\vartheta(t;q)}.
\tag{5}
\]

## Frobenius determinant with a regular auxiliary phase

Fix the auxiliary constant \(\xi=i\), and define

\[
K_\xi(x;q)
=\sum_{n\in\mathbb Z}\frac{x^n}{1-\xi q^n}
=(q;q)_\infty^2
\frac{\vartheta(\xi x;q)}
{\vartheta(\xi;q)\vartheta(x;q)}.
\tag{6}
\]

Its Fourier expansion is taken in \(|q|<|x|<1\). With \(x=tr_{ij}\), this is precisely the defining chamber of (4). In the convention (3), Frobenius gives

\[
\boxed{
\mathcal I_N^U[F]
=P_N^U(t,z)\frac1{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\rm phys}
\left[
F\prod_{i=1}^N K_i(tr_{i,\sigma(i)};tz)
\right],
}
\tag{7}
\]

where

\[
P_N^U(t,z)
=t^{-\binom N2}
\frac{\vartheta(i;tz)}{\vartheta(it^N;tz)},
\qquad
P_N^{SU}=P_N^U\frac{\vartheta(t;tz)}{(tz;tz)_\infty^2}.
\tag{8}
\]

For completeness, the determinant of (6) equals the integrand multiplier in (4), times
\(t^{\binom N2}\vartheta(it^N;q)/\vartheta(i;q)\).
This fixes the sign and power of \(t\) in (7). At \(N=1\), (7) reduces directly to (5).

The choice \(\xi=i\) matters. At \(h=0\), its zero-source denominator is \(1-i(-1)^N\), which is uniformly nonzero in rank. The scalar factors (8) therefore remain holomorphic on a sufficiently small normal disk, with their full source dependence retained.

## A finite source remainder on each edge

The complete Kronecker kernel has the exact decomposition

\[
K_i(x;q)=\frac1{1-x}+R_i(x;q),
\tag{9}
\]

\[
R_i(x;q)
=\frac{i}{1-i}
+\sum_{n\ge1}
\left[
\frac{i q^n}{1-iq^n}x^n
-\frac{i^{-1}q^n}{1-i^{-1}q^n}x^{-n}
\right].
\tag{10}
\]

At source order at most \(D\), the remainder is a finite Laurent polynomial in \(x\). Its coefficients satisfy

\[
\operatorname{supp}_x[q^d]R_i\subset[-d,d],
\qquad
\sum_{d=0}^{D}\|[q^d]R_i\|_{\ell^1(x)}
\le 2+2\sum_{n=1}^{D}\left\lfloor\frac Dn\right\rfloor
\le 4(D+1)^2.
\tag{11}
\]

After \(q=tz\), \(x=tr_{ij}\), a term \(q^dx^b\) becomes \(t^{d+b}z^dr_{ij}^b\), where \(0\le d+b\le2d\). Thus it is holomorphic at the normal wall. Moreover, in a product of remainder terms of total source degree at most \(D\),

\[
\sum |b|\le D.
\tag{12}
\]

This is a total-source bound, not \(ND\).

Expand each edge of every permutation term in (7) using (9). Choosing an \(R_i\) edge deletes that edge from the remaining Cauchy graph and decorates its endpoints by a finite Laurent monomial. The surviving Cauchy graph consists of directed paths and untouched permutation cycles. In particular, a cycle containing a remainder edge is broken and cannot carry a Cauchy normal pole. There are at most \(N\) remainder edges, irrespective of the physical source cutoff.

All these expansions are first identities in the defining chamber. At each fixed source order they are finite, and their Cauchy graph terms have an explicit rational continuation. Thus they retain every connected contact of the actual continued integral.

## Actual carrier theorem

Let \(m=\lfloor N/2\rfloor\), \(1\le j\le m\), and \(n=N-2j\). For \(n\ge1\), use the concrete bounded quotient carrier

\[
\Phi_{j,k}(X_N)=
T_k\!\left(\frac{2X_N}{n^2}-1\right),
\qquad X_N=p_1(Z)p_{-1}(Z),
\qquad k\ge0.
\tag{13}
\]

For \(n=0\), use only the constant carrier \(F=1\); arbitrary first-mode filters and normalized marks are then handled by their scalar value at \(X=0\), as in the quotient theorem.

Define

\[
\mathfrak D=1+N^2+N(k+D).
\tag{14}
\]

There is an absolute constant \(C\ge1\), independent of \(N,j,k,D\), such that for both \(G=U(N)\) and \(G=SU(N)\),

\[
\boxed{
\sum_{d=0}^{D}
\left|
[z^dh^{-j}]\,
\mathcal I_N^G[\Phi_{j,k}]
\right|
\le
e^{C\sqrt{D+1}}
\bigl(C(D+1)^2\bigr)^N
(C\mathfrak D)^{m-j}
(2k+1)^{(n-1)/2}.
}
\tag{15}
\]

For the constant carrier at \(n=0\), replace the last factor by one and set \(k=0\). In particular, if \(k,D=O(N^2)\), the logarithm of the right side is

\[
O(N\log(N+1)).
\tag{16}
\]

This is a bound for the actual completed carrier, not for an assumed extension of the quotient functional.

## Cycle and path estimate

Here is the mechanism that proves (15). For a Laurent monomial, a directed Cauchy path has either no admissible nonnegative flow, or one unique flow. Its multiplier is a monomial \(t^\kappa\), \(\kappa\ge0\). An untouched cycle \(C\) of length \(L\) similarly has multiplier

\[
\frac{t^{\kappa_C}}{1-t^L},
\qquad \kappa_C\ge0,
\tag{17}
\]

provided the total monomial exponent around that cycle is zero; otherwise its constant term is zero. This follows by choosing the unique minimal nonnegative cycle flow and adding an arbitrary nonnegative constant circulation.

For an even cycle, with \(t=-s\), split (17) exactly into

\[
\frac{(-1)^{\kappa_C}}{1-s^L}
+
(-1)^{\kappa_C}
\frac{s^{\kappa_C}-1}{1-s^L}.
\tag{18}
\]

The first term is the literal alternating-cycle evaluation, followed by constant term in its center. Its alphabet has \(L/2\) copies of \(y\) and \(L/2\) copies of \(-y\). The second term is holomorphic in \(h\). Odd cycles are already holomorphic, because their denominator is \(1+s^L\).

Expand over the subsets \(A\) of even untouched cycles on which the singular term of (18) is selected. A contribution to \(h^{-j}\) requires \(|A|\ge j\). Such evaluation deletes all first-mode letters in those cycles, leaving at most

\[
N-\sum_{C\in A}|C|\le N-2j=n
\]

letters. Crucially, the remainder decorations lie in other, broken permutation cycles and do not involve any vertex of an untouched cycle. Hence the singular evaluations can be applied to the **whole Chebyshev carrier first**, before a Fourier coefficient norm is taken.

On the compact torus of the surviving letters, (13) is bounded by one. Its Laurent bandwidth is at most \(k\) in each variable. Common-rotation invariance and Parseval therefore bound its complete Fourier coefficient norm by

\[
(2k+1)^{(n-1)/2}.
\tag{19}
\]

If no letters survive, the value is \(T_k(-1)\) and has modulus one. Multiplication by any remainder monomial does not change this coefficient norm.

The positive monomial degree of the restricted carrier is at most \(k\). Equation (12) adds at most \(D\). The total minimal Cauchy flow on all remaining components consequently has

\[
\sum\kappa_C+\sum\kappa_{\rm path}\le N(k+D).
\tag{20}
\]

Choose the normal radius

\[
\rho=\frac1{c\,\mathfrak D}
\tag{21}
\]

with an absolute sufficiently large \(c\). On \(|h|=\rho\), every relevant \(s^\kappa\) has bounded modulus, every odd-cycle multiplier is bounded by an absolute constant, and

\[
\left|\frac{h}{1-s^L}\right|\le C,
\qquad
\left|\frac{s^\kappa-1}{1-s^L}\right|\le C\mathfrak D.
\tag{22}
\]

The quotients are holomorphic on the disk after their displayed removable singularities are filled. These bounds follow from \(s=(1-h)^{1/2}\), \(L\le N\), and \(\kappa\le N(k+D)\).

If the graph has \(e\) even untouched cycles and \(|A|=b\ge j\), the remaining holomorphic coefficient is extracted at order \(b-j\). Cauchy's estimate costs \(\rho^{-(b-j)}\); the regular even-cycle factors cost at most \((C\mathfrak D)^{e-b}\). Their product is at most

\[
(C\mathfrak D)^{e-j}\le(C\mathfrak D)^{m-j}.
\tag{23}
\]

There are at most \(2^N\) choices of remainder edges and at most \(2^m\) singular-cycle subsets. The \(N!\) permutation sum is divided by \(N!\) in (7). All such counts are absorbed by \(C^N\). Equation (11), over at most \(N\) remainder edges, contributes \((C(D+1)^2)^N\). This proves (15) once the complete scalar factor (8) is bounded as below.

## Scalar theta factor and complete abelian division

On the disk (21), \(|\log s|\le C\rho\), so \(|t^{\pm N}|\le e^{CN\rho}\). The zero-source denominators of (8) remain bounded away from zero. The factor \(t^{-\binom N2}\) has modulus at most \(e^{CN^2\rho}\).

For the positive source powers, use a source radius

\[
R_z=e^{-\tau},
\qquad
\tau=c_1N\rho+(D+1)^{-1/2},
\tag{24}
\]

with a sufficiently large absolute \(c_1\). After \(q=tz\), every infinite-product denominator in (8) is then dominated by an Euler factor \(1-e^{-c_2\ell/\sqrt{D+1}}\), \(\ell\ge1\), for a fixed \(c_2>0\). Numerators are dominated by the corresponding \(1+e^{-c_2\ell/\sqrt{D+1}}\) factors. There are only an absolute number of such products in either group case.

The standard integral estimate for these positive products gives

\[
\sup_{|h|\le\rho}
\sum_{d=0}^{D}|[z^d]P_N^G|
\le
C\exp\!\left(
C\sqrt{D+1}+CDN\rho+CN^2\rho
\right)
\le C e^{C\sqrt{D+1}}.
\tag{25}
\]

The first step removes source weights by \(R_z^{-D}\). The second uses the definition of \(\mathfrak D\), so \(DN\rho\) and \(N^2\rho\) are bounded. This estimate retains the entire theta ratio and, for \(SU(N)\), the entire factor \(\vartheta(t;q)/(q;q)_\infty^2\). No source-independent abelian substitute is made.

Remainder coefficients in (10) acquire factors \(t^{d+b}\) after the physical substitution. Their modulus on (21) is at most \(e^{CD\rho}\), so the polynomial estimate (11) changes only by an absolute constant. All scalar source convolutions are therefore covered by (25) and the finite remainder bound. This completes the proof of (15).

## Original filter and every required normal order

Let \(g_{N,K,r}\) be the literal filtered normalized first-mode mark from the [source-basis note](macdonald-polar-quotient-source-basis-45.md), and let \(d_0=K+r\). On the \(j\)-pair quotient with \(n\ge2\), its exact Chebyshev expansion has total coefficient norm at most

\[
\sqrt{2d_0+1}\left(\frac{n^2}{N^2}\right)^r A_{N,j},
\tag{26}
\]

where \(A_{N,j}\le1\), with the stronger central-filter bound recorded there. Apply (15) uniformly to \(0\le k\le d_0\), then use (26). The cases \(n=0,1\) are exact scalar multiples of the constant carrier.

It follows that for \(K,r,D=O(N^2)\), uniformly in the original filter threshold,

\[
\boxed{
\log\!\left(
1+\sum_{j=1}^{\lfloor N/2\rfloor}
\sum_{d=0}^{D}
\left|[z^dh^{-j}]\,
\mathcal I_N^G[g_{N,K,r}(X_N)]
\right|
\right)
=O(N\log(N+1)).
}
\tag{27}
\]

The full scalar-residue weights at scalar charge \(O(N^2)\) have total absolute size \(e^{O(N\log N)}\), by the exact normal-weight formula in the source-basis note. Applying them to (27) preserves the same logarithmic order. Thus all the normal coefficients required by the actual scalar residue, including the original full-degree central or diffuse filter, are controlled on this slice.

## Scope

The Frobenius identity (7) holds in the defining chamber and every finite-source expansion used above is continued from that chamber. The proof therefore bounds an actual physical polar current with its complete contacts. It does not use the unresolved partial-cycle identification at positive terminating depth.

The theorem closes the carrier norm at \(a=0\), with the full \(U(N)\) and \(SU(N)\) source, through every fixed quadratic source window. General \(a\ge1\) retains positive-color interactions that are not absorbed by this single Kronecker determinant. Independent-\(u\) coefficient control is also absent. Neither limitation is removed by the depth-zero result, so no conclusion about the original full entropy proposition is drawn.
