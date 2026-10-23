# A charge bound for the complete mixed-source pole

Date: 2026-10-23. The actual highest antipodal aggregate has a source pole approaching the origin at fixed first nome. That fact does not by itself produce large entropy in the original bounded charge window: its geometric source coefficients carry an additional negative first-nome degree proportional to \(ND\). For the exact pole found in [the source-radius theorem](antipodal-source-radius-obstruction-35.md), this degree can be kept explicitly. The resulting coefficient mass through source degree \(D\le\eta N^2\) has quadratic-rank rate at most \(\pi\sqrt{a\eta/2}\) without a filter. The original filters give the additional explicit bound in (20).

This is a bound for the canonical polar part of one **complete physical source divisor** in the auxiliary \(U(N)\) highest aggregate. It is not a bound for the full aggregate, nor an \(SU(N)\) component transfer. The source divisor and its residue already include their full physical incidence. No individual gauge pinch is substituted for that residue.

## Exact polar part and coefficient chamber

Let \(N=2m\), \(a\ge1\), and

\[
t_0=-p^{-a},\qquad h=1-p^{2a}t^2,\qquad
A_N^U(p,u,q)=[h^{-m}]I_N^U.
\tag{1}
\]

The source-radius theorem proves that \(A_N^U\) has a simple pole at \(q=p^{aN}\), with canonical polar part

\[
\mathscr P_N(p,u,q)
=\frac{C_N(u;p)}{1-q\,p^{-aN}},
\qquad
C_N(u;p)=
\frac{u^{aN(N+1)/2}}{2^m m!}
\left[\frac{\theta(u^2;p^2)}{(p^2;p^2)_\infty^2}\right]^m.
\tag{2}
\]

In particular, \(A_N^U-\mathscr P_N\) is holomorphic in \(q\) at that generic source pole. No estimate for this remainder is assumed below.

Retain the original physical source relation and the adapted flavor coordinate:

\[
q=\frac{tuz}{p},\qquad z=x_3,\qquad
u=p^a v.
\tag{3}
\]

On \(h=0\), equation (3) is simply

\[
q=-\frac{vz}{p}.
\tag{4}
\]

Thus the geometric series in (2) becomes

\[
\frac1{1+vz\,p^{-(aN+1)}}
=\sum_{D\ge0}(-1)^D
v^Dz^D p^{-(aN+1)D}.
\tag{5}
\]

This is the initial source expansion, convergent for
\(|vz|<|p|^{aN+1}\). The theta numerator is holomorphic for every \(v\ne0\), so its Laurent expansion in \(v\) is unique; no flavor pole is crossed to obtain it. Each fixed \(z^D\) and fixed bounded first-nome degree receives only finitely many theta-lattice contributions. These facts define the coefficient completion used below.

The polar part alone need not have the positive physical support cone of the full index. Negative flavor powers in its Laurent expansion can cancel against other aggregate terms. The estimate concerns its coefficients in the stated completion and does not replace the original index by a different flavor expansion.

## A theta lattice with a fixed coefficient sign

Theta quasi-periodicity in (2) gives

\[
C_N(p^a v;p)
=
\frac{(-1)^{am}}{2^m m!}
p^{A_N}v^{B_N}
\left[\frac{\theta(v^2;p^2)}
{(p^2;p^2)_\infty^2}\right]^m,
\tag{6}
\]

where

\[
A_N=\frac{a^2N^2+aN}{2},
\qquad
B_N=\frac{aN(N-1)}{2}.
\tag{7}
\]

The [Jacobi triple product](https://dlmf.nist.gov/17.8) yields

\[
\frac{\theta(v^2;p^2)}{(p^2;p^2)_\infty^2}
=\frac1{(p^2;p^2)_\infty^3}
\sum_{n\in\mathbb Z}(-1)^n p^{n(n-1)}v^{2n}.
\tag{8}
\]

Set

\[
\mathcal H_m(p,v)
=
\frac1{(p^2;p^2)_\infty^{3m}}
\left[
\sum_{n\in\mathbb Z}(-1)^n
p^{n(n-1)}v^{2n}
\right]^m.
\tag{9}
\]

Every first-nome exponent in (9) is nonnegative. At a fixed flavor degree \(2s\), all theta-lattice terms have the same sign \((-1)^s\), while the reciprocal Pochhammer coefficients are nonnegative. Therefore the absolute coefficient generating function is exactly

\[
\sum_{j\ge0,\,b\in\mathbb Z}
|[p^jv^b]\mathcal H_m|\,r^j w^b
=
\frac{
\left[\sum_{n\in\mathbb Z}r^{n(n-1)}w^{2n}\right]^m
}{(r^2;r^2)_\infty^{3m}},
\tag{10}
\]

whenever the positive sum converges. This step retains the signs before taking absolute values; it is not a termwise majorant for an unknown cancellation.

## A finite-degree estimate

For \(J\ge0\), define

\[
Z_m(J)=
\sum_{\substack{0\le j\le J\\ b\in\mathbb Z}}
|[p^jv^b]\mathcal H_m|.
\tag{11}
\]

Take \(r=e^{-\beta}\), \(w=1\), with \(0<\beta\le1\). The elementary estimates

\[
\begin{aligned}
\log (e^{-2\beta};e^{-2\beta})_\infty^{-1}
&\le\frac{\pi^2}{12\beta},\\
\sum_{n\in\mathbb Z}e^{-\beta n(n-1)}
&\le C\beta^{-1/2}
\end{aligned}
\tag{12}
\]

give

\[
\log Z_m(J)
\le
\beta J+\frac{\pi^2m}{4\beta}
+Cm+\frac m2\log(1/\beta).
\tag{13}
\]

For the first inequality in (12), expand the logarithm and use
\((e^{2\beta k}-1)^{-1}\le(2\beta k)^{-1}\).
For the second, complete the square
\(n(n-1)=(n-\tfrac12)^2-\tfrac14\) and compare the Gaussian sum with its integral.
Choosing \(\beta\) of order \(\sqrt{m/(J+1)}\), capped at one, proves

\[
\boxed{
\log Z_m(J)
\le
\pi\sqrt{m(J+1)}
+C m\log\!\left(2+\frac Jm\right)+Cm.
}
\tag{14}
\]

The constant is absolute. In particular this bound controls all flavor degrees simultaneously.

## The original bounded charge window

Fix a bounded box of the original residual charges after extracting the scalar wall, and allow the scalar Laurent weight \(t_0^{-k}\) with \(|k|\le L N^2\). The coordinate shear \(u=p^a v\), the monomial in (6), and \(t_0^{-k}=(-1)^k p^{ak}\) change the first-nome cutoff by \(O_{a,L}(N^2)\).

At source degree \(D\), equation (5) requires the core (9) only through

\[
J_D\le C_{a,L}N^2+(aN+1)D.
\tag{15}
\]

The bounded flavor-charge restriction can be discarded for an upper bound because (14) sums all flavor degrees. Summing \(0\le D\le\eta N^2\) introduces only a polynomial number of terms. Equations (6), (14), and (15) therefore give

\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1{N^2}\log\!\left(
1+\operatorname{Mass}_{L,\eta}(\mathscr P_N)
\right)
\le \pi\sqrt{\frac{a\eta}{2}}.
}
\tag{16}
\]

Here \(\operatorname{Mass}_{L,\eta}\) is the absolute coefficient mass of the stated polar part in the fixed bounded residual-charge box and \(0\le\deg_z\le\eta N^2\), including any fixed scalar weight in the indicated range. The normalization \(1/(2^m m!)\) was only discarded when it improves the upper bound.

The coefficient of the highest term in an actual scalar residue also contains the finite factor
\([h^{m-1}](1-h)^{-k/2-1}\). For \(|k|=O(N^2)\) its magnitude is at most \(e^{O(N\log N)}\). Including it, or summing an \(O(N^2)\)-wide set of such scalar charges, does not change (16).

Thus the complete mixed-source pole has zero limiting quadratic-rank coefficient entropy as \(\eta\downarrow0\), despite its source radius shrinking exponentially at fixed \(p\). The relevant numerator degrees are \(O(N^2+ND)\), rather than all degrees sampled by a fixed canonical norm.

## The unchanged polynomial filter

On the full-cycle orbit, the original filter is evaluated at

\[
Q_N(p)=
1-\frac1{N^2}
\left(\sum_{i=0}^{N-1}(-p^{-a})^i\right)
\left(\sum_{j=0}^{N-1}(-p^{-a})^{-j}\right).
\tag{17}
\]

This is a Laurent polynomial in \(p\), supported between
\(-a(N-1)\) and \(a(N-1)\). Its coefficient \(\ell^1\) norm is at most two, and that of \(1-Q_N\) is at most one.

Write the unchanged central binomial filter of degree \(K_N\) and its complementary diffuse filter as

\[
\mathcal B_N^c(Q)
=\sum_{j=0}^{r_N}\binom{K_N}{j}
Q^j(1-Q)^{K_N-j},
\qquad
\mathcal B_N^d(Q)=1-\mathcal B_N^c(Q).
\tag{18}
\]

The prescribed cutoff \(r_N\), degree, and normalization are retained. Both evaluations in (18) have Laurent support in
\([-a(N-1)K_N,a(N-1)K_N]\), and their coefficient norms are at most \(2\cdot3^{K_N}\). Hence the filtered current is controlled by (14) with

\[
J_D^{\rm filt}
\le C_{a,L}N^2+(aN+1)D+a(N-1)K_N,
\tag{19}
\]

and an additional logarithmic cost at most \(K_N\log3+O(1)\).
If \(\limsup K_N/N^2\le\kappa\), the result is the explicit bound

\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1{N^2}\log\!\left(
1+\operatorname{Mass}_{L,\eta}
(\mathcal B_N^{c,d}(Q_N)\mathscr P_N)
\right)
\le
\pi\sqrt{\frac{a(\eta+\kappa)}{2}}
+\kappa\log3.
}
\tag{20}
\]

For a filter of subquadratic degree, this recovers the zero near-facet limit of (16). For the original degree proportional to \(N^2\), (20) is only a controlled pressure bound. No zero-entropy conclusion for that filtered current is inferred by dropping its factor.

## The special real value does not bound a coefficient norm

At the positive entropy radii

\[
p_N=e^{-\beta_0/N},\qquad v=p_N,\qquad
u=p_N^{a+1},
\tag{21}
\]

equation (6) vanishes exactly because
\(\theta(p_N^2;p_N^2)=0\). This is the mixed-pole cancellation on the locus \(t_0u=-p\); it makes no assertion that the entire highest aggregate is independent of the second nome.

The full Wiener norm on the independent \(p,v\) phase circles with
\(|p|=|v|=p_N\) behaves differently. Equations (6) and (10), now with \(r=w=p_N\), give its exact absolute coefficient norm. The theta lattice has exponent \(n(n+1)\), and

\[
\log\|C_N(p^av;p)\|_{|p|=|v|=p_N}
=\frac{\pi^2}{8\beta_0}N^2+O_{a,\beta_0}(N\log N).
\tag{22}
\]

Here the reciprocal Pochhammer contributes the leading term, the Gaussian sum contributes \(O(N\log N)\), and the monomial in (6) contributes \(O(N)\). Thus a zero at the one positive radial point coexists with a positive full coefficient-norm rate.

There is no conflict with (16) at \(\eta=0\). The norm in (22) samples first-nome degrees of order \(N^3\); the bounded-charge estimate keeps only the required finite degree range. This is why the charge grading, rather than a special canonical value, is the useful input.

## Remaining aggregate problem

The same nome scaling in (21) moves the source pole to
\(q_N=p_N^{aN}=e^{-a\beta_0}\), so it does not rule out a fixed second-nome disk of smaller radius in that scaling. The [exact insertion obstruction](macdonald-rank-uniform-insertion-obstruction-35.md) likewise leaves a fixed annulus possible there. Neither observation supplies a bound for the full physical source.

What remains is a decomposition or coefficient estimate for the entire highest aggregate, including its holomorphic remainder in (2), all other source divisors, and the original filters. The [complete Macdonald principal-part bound](macdonald-complete-antipodal-principal-part-35.md) controls all normal orders at zero second nome; it does not yet give this inserted estimate.

Finally, dividing this isolated \(U(N)\) polar part by an abelian value is not an established transfer of its original \(SU(N)\) coefficients. The abelian factor after substituting a source wall can have flavor poles, so the caution in [the abelian chamber note](scalar-abelian-chamber-34.md) applies. Equation (16) is stated in the auxiliary \(U(N)\) convention only. The full \(SU(N)\) entropy problem remains unresolved.
