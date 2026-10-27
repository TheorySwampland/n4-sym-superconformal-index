# Finite normal jets and the acyclic root-flow band

Batch 58, starting from `4d1f018`. On an actual zero-nome even-chain forest tube, every surviving-root contribution to a finite normal jet has a finite negative nome band. The bound follows from constant-term balance on the ordered surviving roots. It retains the original carrier and every positive-source contribution, and does not require a source Cauchy radius whose exponent grows with the number of active chains.

This is the band and finite-jet input for the [polar-deficit estimate](macdonald-polar-deficit-finite-jet-bound-58.md). Its active current is supplied by the [exact projection theorem](macdonald-polar-deficit-active-chain-projection-58.md); its inherited cycles are those of the [actual recursion](macdonald-inherited-nested-separator-recursion-57.md). The style-markdown skill is used. No numerical calculation or old rerun was used.

## Original band and surviving root

Keep

\[
\tau=-e^\nu,\qquad q=-e^\nu z,\qquad h=1-e^{2\nu}.
\tag{1}
\]

The finite original carrier has gauge Fourier support

\[
\sum_a n_a=0,\qquad \frac12\sum_a|n_a|\le B.
\tag{2}
\]

Its exact Ward operator preserves this support. The spectator projector from the projection theorem retains only selected chain-charge-zero monomials, so also preserves (2). It keeps every internal power of \(\tau\), every original Ward multiplier, and the original rank and threshold.

On a terminal contact tube, each original letter has the form

\[
Z_a=p^{b_a}(-1)^{s_a}e^{\nu(s_a+u_a)}x_{\alpha(a)}.
\tag{3}
\]

The forest path bounds give \(|b_a|\le CN\), \(|s_a|\le CN\), and uniformly bounded tube displacement \(u_a\). Every original theta argument is consequently

\[
\sigma p^b\frac{x_i}{x_j}e^{\nu L},
\qquad |b|\le CN,\quad |L|\le CN,
\tag{4}
\]

or the same expression without a root ratio. The constants cover the original chain shifts and the restricted forest monomials. No selected constraint contains a nonzero nome power.

After (3), a carrier monomial has surviving-root charge vector \(a\) satisfying \(\|a\|_1/2\le B\), and a nome translation of magnitude at most \(CNB\). Identifying labels can only decrease the root \(\ell^1\) charge. Internal powers of \(\tau\) affect normal coefficients, but not this root-charge bound.

Order the \(v\) surviving roots by their nested separator radii,

\[
|x_1|<\cdots<|x_v|.
\tag{5}
\]

The separator envelope ensures that the smaller-to-larger ratio in every source-zero argument, including its \(p\)-monomial, has modulus less than one. After inversion when necessary, each source-zero geometric root monomial therefore has the form

\[
\left(\sigma p^b\frac{x_i}{x_j}\right)^m,
\qquad i<j,\qquad m\ge1.
\tag{6}
\]

Both signs and negative \(b\) are allowed. The orientation in (6) is determined by the inherited nested radius order.

## Positive-source charge budget

For an argument \(X\), the source-positive part of the theta logarithm has expansion

\[
-\sum_{a\ge1}\sum_{m\ge1}
\frac{q^{am}}m\left(X^m+X^{-m}\right).
\tag{7}
\]

Normal differentiation replaces the coefficient by a polynomial in the slopes and in \(a,m\). It leaves the source degree \(am\) and the root exponent \(\pm m\) unchanged. Through source degree \(D\), every selected source-positive letter has \(am\le D\). In a product of such letters,

\[
\boxed{
\sum m\le\sum am\le D.
}
\tag{8}
\]

Thus their total surviving-root half-band is at most \(D\), and their total negative nome translation is at most \(CND\). Root-independent source letters use some of the same source budget and add no root charge.

The complete Ward multipliers have only nonnegative source degrees: for a negative charge use the exact rewrite \((1-q^{-k})^{-1}=-q^k/(1-q^k)\), \(k>0\). The full abelian inverse has the same nonnegative source property. These factors can reduce the source budget available to (7), but cannot enlarge it. This is where the zero-nome nature of the actual forest is essential; no hidden negative source translation can compensate an arbitrarily large positive degree.

## Exact acyclic flow inequality

Fix one monomial of the projected carrier and of all source-positive factors. Let \(b\in\mathbb Z^v\) be their total root charge. Then

\[
\sum_i b_i=0,
\qquad \frac12\|b\|_1\le B+D.
\tag{9}
\]

Let \(m_e\ge0\) be the exponents of the source-zero monomials (6). A constant term in every surviving root satisfies

\[
b+\sum_{e:i\to j}m_e(e_i-e_j)=0,
\qquad i<j.
\tag{10}
\]

Pair this identity with the topological potential \(\phi_i=i-1\). It gives

\[
\sum_e(j-i)m_e=\sum_i\phi_i b_i
\le(v-1)\sum_{b_i>0}b_i
\le(v-1)(B+D).
\tag{11}
\]

Since \(j-i\ge1\),

\[
\boxed{
\sum_e m_e\le(v-1)(B+D).
}
\tag{12}
\]

This inequality allows parallel edges and arbitrary denominator multiplicity. It bounds their total geometric exponent, not merely the number of selected factors. For \(v=1\), there are no surviving-root geometric factors. An empty active current has none either.

The bound depends only on constant-term balance and the inherited ordering. It is unaffected by phases, signed coefficients, tube variables, or the normal derivative order. A missing graph edge only removes an allowed flow.

## Negative nome band and scalar inversion

Each exponent in (12) contributes a nome power of magnitude at most \(CNm_e\). Combining (3), (8), and (12), the part of a contributing monomial other than root-independent source-zero geometric factors has negative nome degree at most

\[
L_0\le CN\left[B+D+(v-1)(B+D)\right].
\tag{13}
\]

The fixed abelian scalar can add a bounded negative power. Hence a common convenient bound is

\[
\boxed{L=CN^2(B+D+1).}
\tag{14}
\]

Every remaining source-zero geometric denominator is internal to a contacted component or is a scalar chain factor. Its wall argument is \(\sigma p^b\), independent of surviving roots. For \(b\ne0\), invert when \(b<0\) and expand in \(p^{|b|}\). These scalar series then have only nonnegative nome exponents.

There is no uncharged root monomial hidden in this inversion. At the logarithmic level,

\[
\log(1-X)=\log(-X)+\log(1-X^{-1}).
\tag{15}
\]

Normal differentiation of the first term gives only the normal slope of \(X\), which is root-independent. Its un-differentiated monomial is included in the balanced wall value, where the pair factors and normalized chain factors have already canceled it. Thus (15) creates no extra root charge outside (10), and no additional unbounded negative nome power.

Zero height is handled separately. For sign \(-1\), \(1+e^{\nu L}\) is a normal unit and has no nome series. For sign \(+1\), use

\[
1-e^{\nu L}=-\nu L\,V(\nu L),\qquad V(0)=1.
\tag{16}
\]

The balanced theta counts cancel the powers of \(\nu\), leaving the complete rational wall factor in the tube variables and a normal unit. This procedure applies on the complete inherited tube, where the dependent linear forms \(L\) are nonzero; it does not separate confluent derivative terms.

The global wall factor of the original chain population is \(p^{N^2}\). For a requested final window \(|\mu|\le P\), (14) shows that every root-independent positive nome series needs only degrees through

\[
\boxed{P_{\rm eff}=P+N^2+L.}
\tag{17}
\]

This is an upper bound: an individual term may require a smaller window. No source-negative band has been discarded. Equations (12)--(17) are obtained in the actual defining expansion and then continued as coefficient identities.

## Finite normal-jet cost

After (16), each balanced theta quotient on the tube has the form

\[
R(\boldsymbol u)
\exp\left(\sum_{j\ge1}\nu^jL_j\right),
\tag{18}
\]

where its leading wall factor \(R\) is rational in the tube variables and independent of \(p,z\). The normalized scalar chain factors have leading value one. Each \(L_j\) is a finite linear combination of the following kernels:

* Source-zero root kernels \(\sum_{m\ge1}m^{j-1}(\sigma p^b x_i/x_j)^m\), oriented as in (6), with slope factors of size at most \((CN)^j\).
* Root-independent positive nome kernels \(\sum_{m\ge1}m^{j-1}(\sigma p^{|b|})^m\).
* Source-positive kernels (7), with normal slope factors bounded by a power of \(CN+D\).
* Root-independent analytic terms from (15)--(16), zero-height odd factors, and scalar monomial prefactors.

The last scalar prefactors may have total normal slope \(O(N^2)\); this is still polynomial data. No bound here requires that slope to be \(O(N)\).

A coefficient of normal order at most \(J\) uses at most \(J\) positive-order logarithmic kernels. For the first type, (12) bounds all geometric exponents. For the second, (17) bounds them. For the third, \(am\le D\) leaves finitely many choices. The number of original theta occurrences is polynomial in \(N\), and polynomial weights in the selected exponents have total degree \(O(J)\). Consequently, after the root constant term and the finite source and nome windows, the non-wall coefficient cost is at most

\[
\boxed{
\left[C\bigl(N+B+D+P_{\rm eff}+J+2\bigr)\right]^{C(J+1)}.
}
\tag{19}
\]

One way to see this directly is to expand the exponential through order \(J\). There are at most \(J\) selected kernels; their positive normal degrees form a composition of an integer at most \(J\), with at most exponentially many such compositions. Every geometric sum has a polynomially bounded range by (12) or (17), every positive-source sum has a polynomially bounded range by (8), and their total polynomial degree is \(O(J)\). This proves (19) without summing an infinite nome coefficient norm.

For a signed graph factor \(D_{ij}=\widehat B_{ij}-1\), one need not take a logarithm of a possibly vanishing leading difference. Instead write

\[
D_{ij}=(R_{ij}-1)+R_{ij}\left(e^{\sum_{j\ge1}\nu^jL_{ij,j}}-1\right).
\tag{20}
\]

Through order \(J\), at most \(J\) factors use the second summand. Their choices cost a polynomial to the power \(O(J)\). The remaining factors are bounded by the complete rational wall norm with \(|R_{ij}-1|\le1+|R_{ij}|\). Thus (19) applies to the signed graph completion as well, with its wall tube constant kept separately.

Changing back from \(\nu\) to the original normal coordinate \(h\), and including the normalized contact measures, costs another factor polynomial in \(N+J\) to the power \(O(J)\). It is absorbed in (19). The argument takes normal coefficients inside the complete fixed scaled tube; it does not expand a higher-order residue into separate derivatives.

## Full carrier and abelian factor

For the original assembled filter of degree \(B\), the Fourier factor is at most \((2B+1)^{N-1}\). The spectator projection has norm one on that coefficient space. A Ward history of depth at most \(N-1\) has source-window coefficient cost at most \((D+1)^N\), using its nonnegative source series. Its normal differentiation, together with the internal chain heights in (3), has slope bounded by a polynomial in \(N,B,D\) and is included in (19).

For clarity, the complete abelian inverse has exact wall value

\[
Q_{SU}(0,p,z)
=\frac{\theta(-p;-z)\theta(-1;-z)}
{p\,( -z;-z)_\infty^2\theta(p;-z)}.
\tag{21}
\]

Its zero-source factor is \(2(1+p)/(p(1-p))\). The source-positive part has a fixed number of Euler factors with arguments \(\pm p^{\pm1}(-z)^a\) or \(\pm(-z)^a\), \(a\ge1\). After taking absolute values of their actual Laurent coefficients, its source window costs \(\exp(C\sqrt{D+1})\). Its negative nome band is at most \(D+1\), already included in (14), and the remaining geometric factor \((1-p)^{-1}\) costs a polynomial in \(P_{\rm eff}\). Every normal derivative of the full quotient is covered by the same logarithmic kernels; the wall value is not substituted for those derivatives.

Thus, if \(\mathcal W\) denotes the complete rational wall tube norm, a convenient combined finite-jet estimate is

\[
\boxed{
\mathcal W\,(2B+1)^{N-1}(D+1)^N
e^{C\sqrt{D+1}}
\left[C\bigl(N+B+D+P_{\rm eff}+J+2\bigr)\right]^{C(J+1)}.
}
\tag{22}
\]

The fixed Euler factor can be omitted for \(U\). Formula (22) isolates the remaining wall-tube and finite-assembly costs. In particular, when \(P,D=O(N^3)\), \(B=O(N^2)\), and \(J=O(N)\), all displayed costs outside \(\mathcal W\) have logarithm \(O(N^{3/2}+N\log N)\), independently of the active-chain population. The companion theorem estimates \(\mathcal W\) and sums the actual deficit-truncated graph and contact families.
