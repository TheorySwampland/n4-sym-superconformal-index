# Scalar reciprocal current and its high-degree projection

Date: 2026-10-27. Batch 51. Scalar inversion has an exact coefficientwise meaning: the directly evaluated exterior gauge torus gives a reversed harmonic functional, rather than the continuation of the physical interior numerator. At fixed transverse charge \(\beta=(b,c,d)\), the normalized exterior functional has no scalar powers above
\[
b+c+d+\min(b,c)-\frac{N(N-1)}2.
\]
Every physical numerator coefficient above this explicit cutoff is therefore exactly a coefficient of the complete open-string crossing current. This identifies the actual object carrying any superquadratic scalar tail; it supplies no bound on that signed current.

The finite open-string continuation formula is an existing result. The new step here is its coefficientwise combination with adjoint scalar inversion, yielding the Laurent support cutoff and the exact high-degree projection. A separate all-rank, fixed-four-charge example excludes scalar reciprocity and unit-circle root support for the physical numerator, even after removing cyclotomic factors. Elliptic-gamma reflection and scalar-root data do not remove the crossing term.

## Signed transverse insertion

Use the original independent fugacities \((x,u,v,p)\), with \(q=xuv/p\). The exact letter splitting from [the scalar module theorem](scalar-module.md) is
\[
f=x+g,
\qquad
g=(1-x)\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\tag{1}
\]
Put \(\mathfrak g=\mathfrak{sl}_N\), \(r=N-1\), and
\[
n_g=\dim\mathfrak g=N^2-1,
\qquad E_N=\frac{N(N-1)}2,
\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),
\qquad
s_N=\deg D_N=\frac{N(N+1)}2-1.
\tag{2}
\]
For an allowed transverse charge \(\beta=(b,c,d)\), let \(K=b+c+d\). Extract the complete signed representation-valued insertion
\[
A_\beta(x;z)
=[u^bv^cp^d]\operatorname{PE}[g\chi_{\rm adj}(z)]
=\sum_s x^s A_{\beta,s}(z).
\tag{3}
\]
Each \(A_{\beta,s}\) is a finite virtual character. Positive and negative species, all Adams operations, and all physical charge identifications have already been combined in (3).

The intrinsic-degree argument in [the exact scalar degree calculation](scalar-degree.md) gives
\[
0\le s\le S_\beta:=K+\min(b,c).
\tag{4}
\]
For completeness, a residual monomial before identifying \(q\) has the form \(x^\delta u^e v^f p^a q^h\), with \(\delta\in\{0,1\}\) and positive transverse cost. A product contributing to (3) has at most \(K\) residual letters, and total \(q\)-power at most \(\min(b,c)\). Its intrinsic scalar degree is the sum of the \(\delta\)'s and that \(q\)-power, proving (4). No unsigned replacement of (3) is used below.

For a finite virtual character \(V\), define its harmonic polynomial linearly by
\[
\int_{SU(N)}\operatorname{PE}[x\chi_{\rm adj}(z)]V(z)\,dU
=\frac{B_V(x)}{D_N(x)},\qquad |x|<1.
\tag{5}
\]
Kostant separation makes \(B_V\) a polynomial with nonnegative degrees; it can have signed coefficients when \(V\) is virtual. Thus the physical numerator is exactly
\[
\boxed{
P_{N,\beta}(x)
=D_N(x)[u^bv^cp^d]\mathcal I_{SU(N)}
=\sum_s x^s B_{A_{\beta,s}}(x).
}
\tag{6}
\]

## What scalar inversion actually computes

Let
\[
\mathscr S_N(x,z)=\operatorname{PE}[x\chi_{\rm adj}(z)]
=\prod_{\mu\in\mathrm{wt}(\mathfrak g)}(1-xz^\mu)^{-1},
\tag{7}
\]
including the \(r\) zero weights. The adjoint weight multiset is invariant under \(\mu\mapsto-\mu\), and its sum is zero. Multiplying the elementary identities for its \(n_g\) weights gives
\[
\boxed{
\mathscr S_N(x,z)=(-x)^{-n_g}\mathscr S_N(x^{-1},z).
}
\tag{8}
\]
This is a rational identity of the scalar kernel.

For \(|x|>1\), define the exterior coefficient by the actual unchanged gauge torus,
\[
F_{N,\beta}^{\rm out}(x)
=\int_{SU(N)}\mathscr S_N(x,z)A_\beta(x;z)\,dU,
\qquad
P_{N,\beta}^{\rm out}(x)=D_N(x)F_{N,\beta}^{\rm out}(x).
\tag{9}
\]
At fixed \(\beta\), (3) is finite, so (8) may be integrated directly using the convergent interior scalar kernel at \(x^{-1}\). Also
\[
D_N(x^{-1})=(-1)^r x^{-s_N}D_N(x),
\qquad
n_g-s_N=E_N,
\qquad n_g+r\in2\mathbb Z.
\]
It follows that
\[
\boxed{
P_{N,\beta}^{\rm out}(x)
=x^{-E_N}\sum_s x^s B_{A_{\beta,s}}(x^{-1}).
}
\tag{10}
\]
Equation (10) is a finite Laurent polynomial. It is not generally \(x^L P_{N,\beta}(x^{-1})\): scalar inversion reverses the harmonic degree while the physical insertion retains its original intrinsic factor \(x^s\). More fundamentally, (9) is the exterior torus functional, not the meromorphic continuation of the physical interior period.

Since every harmonic exponent is nonnegative, (4) and (10) prove the exact upper support bound
\[
\boxed{
\deg_x^+P_{N,\beta}^{\rm out}\le S_\beta-E_N,
\qquad
[x^a]P_{N,\beta}^{\rm out}=0\quad(a>S_\beta-E_N).
}
\tag{11}
\]
Here \(\deg_x^+\) means the largest Laurent exponent, which may be negative. This is a cancellation-preserving support statement for the complete physical insertion, not a norm estimate for its separate representation summands.

For example, when \(\beta=0\), (10) gives \(P_{N,0}^{\rm out}=x^{-E_N}\), whereas \(P_{N,0}=1\). The distinction is already present in the scalar vacuum sector.

## The exact crossing current carries the tail

The [global scalar-string continuation](scalar-chain-continuation.md) supplies the missing functional explicitly. For a composition \(\ell_1+\cdots+\ell_k=N\), put
\[
\mathcal O_{\boldsymbol\ell}(x,z)
=\bigcup_{a=1}^k\{z_a,xz_a,\ldots,x^{\ell_a-1}z_a\},
\qquad
K^{\boldsymbol\ell}_{ab}=\frac1{1-x^{\ell_a}z_a/z_b}.
\tag{12}
\]
The character in (3) depends only on gauge ratios, so it can be evaluated on this string configuration without selecting a new determinant-one sheet.

Define the full normalized crossing current by
\[
\begin{aligned}
\mathcal C_{N,\beta}(x)
={}&(x;x)_N x^{-E_N}
\sum_{k=1}^{N-1}\frac{(-1)^{N-k}}{k!}
\sum_{\substack{\ell_1+\cdots+\ell_k=N\\\ell_a\ge1}}
\oint_{\mathbb T^k}
\det K^{\boldsymbol\ell}(x,z)\\
&\hspace{22mm}\times
A_\beta\!\left(x;\mathcal O_{\boldsymbol\ell}(x,z)\right)
\prod_{a=1}^k\frac{dz_a}{2\pi iz_a}.
\end{aligned}
\tag{13}
\]
Each integral is evaluated on its actual exterior center torus. At fixed transverse charge the insertion is a finite gauge Laurent polynomial, so the analytic-test requirement of the string identity is automatic on every compact string configuration.

To check the SU normalization in (13), the scalar adjoint kernel is \((1-x)\) times the scalar \(\mathfrak{gl}_N\) kernel. Haar integration of ratio-invariant functions is the same on \(U(N)\) and \(SU(N)\). The Cauchy determinant contributes \(x^{-E_N}\), while \((1-x)D_N(x)=(x;x)_N\). The insertion itself is already the SU adjoint insertion (3); no additional abelian correction is dropped or introduced.

The omitted \(k=N\), all-singleton term is precisely (9). The existing string identity therefore gives
\[
\boxed{
P_{N,\beta}(x)=P_{N,\beta}^{\rm out}(x)+\mathcal C_{N,\beta}(x).
}
\tag{14}
\]
In particular the full sum (13) is the Laurent polynomial difference of (6) and (10), including all its cancellations. Combining (11) and (14) yields the new exact projection identity
\[
\boxed{
\Pi_{>S_\beta-E_N}P_{N,\beta}
=\Pi_{>S_\beta-E_N}\mathcal C_{N,\beta}.
}
\tag{15}
\]
The projection takes Laurent coefficients in the original scalar variable; no physical charge has been specialized or reindexed.

If \(S_\beta<E_N\), the exterior functional has only negative powers, so the entire physical numerator satisfies \(P_{N,\beta}=\Pi_{\ge0}\mathcal C_{N,\beta}\). This includes every fixed transverse charge at all sufficiently large ranks.

Consequently, for every real \(R>S_\beta-E_N\) and every positive weight \(w_a\),
\[
\sum_{a>R}|[x^a]P_{N,\beta}|^2w_a
=\sum_{a>R}|[x^a]\mathcal C_{N,\beta}|^2w_a.
\tag{16}
\]
The absolute values are taken only after the complete signed current (13) is assembled. Equation (16) does not permit replacing its sum by a positive string sector.

At \(\beta=(3N^2,3N^2,0)\), the cutoff in (15) is
\[
S_\beta-E_N=9N^2-\frac{N(N-1)}2,
\tag{17}
\]
whereas the physical numerator has exact degree \(6N^3+3N^2\) and leading coefficient one. Thus every coefficient at superquadratic scalar degree is exactly a crossing-current coefficient. The degree and leading coefficient are prior results; the identification of the entire tail with (13) is the additional conclusion.

This is not a transfer of that tail to low scalar degree. The exterior term has already lost those positive powers, and the physical continuation restores them through (13). Controlling their quadratic exponential mass is therefore a problem about the complete signed crossing current. The elementary reciprocal identity does not bound it. Negative powers in the exterior term and the crossing current cancel in (14), so neither term separately is the original coefficient series.

## An all-rank physical obstruction to reciprocity

The exact transverse coefficient \(\beta=(1,1,0)\) provides a stronger test than a balanced specialization. Let \(B_{\rm ad}\) and \(B_{{\rm ad}\otimes{\rm ad}}\) denote the two harmonic polynomials. Extracting the full letter coefficient gives
\[
P_{N,(1,1,0)}
=(1+x)(1-x)^2B_{{\rm ad}\otimes{\rm ad}}
-(1-x^2)B_{\rm ad}.
\tag{18}
\]
Indeed, the direct \(uv\) and \(pq=xuv\) terms give \(-(1-x^2)\chi_{\rm ad}\); the paired first-order \(u,v\) and \(p,q\) terms give \((1+x)(1-x)^2\chi_{{\rm ad}\otimes{\rm ad}}\). No Adams term of order greater than one has this pair of transverse labels.

The exact harmonic identities already evaluated in [the scalar degree calculation](scalar-degree.md) are
\[
\begin{aligned}
B_{\rm ad}&=x+\cdots+x^{N-1},\\
(1-x)^2B_{{\rm ad}\otimes{\rm ad}}
&=1+x^2-x^{N-1}-x^N-2x^{N+1}+x^{2N-1}+x^{2N}.
\end{aligned}
\tag{19}
\]
Substitution into (18) gives, for every \(N\ge2\),
\[
\boxed{
P_{N,(1,1,0)}(x)
=1+x^3-x^{N-1}-x^N-2x^{N+1}-2x^{N+2}
+x^{2N-1}+2x^{2N}+x^{2N+1}.
}
\tag{20}
\]
Its constant and leading coefficients are one, and its degree is \(2N+1\). For \(N\ge3\), the coefficients of \(x\) and \(x^{2N}\) are respectively zero and two. For \(N=2\), the polynomial is \(1-x-x^2+x^5\), whose \(x\) and \(x^4\) coefficients also disagree. Therefore
\[
\boxed{
P_{N,(1,1,0)}(x)\ne\pm x^{2N+1}P_{N,(1,1,0)}(x^{-1})
\quad\text{for every }N\ge2.
}
\tag{21}
\]
The endpoint coefficients already exclude the minus sign. No different monomial exponent is possible because both endpoint coefficients are nonzero.

Every cyclotomic polynomial is reciprocal up to a sign. If division by any cyclotomic factor of (20) made the quotient reciprocal or anti-reciprocal, multiplication by that factor would make (20) reciprocal or anti-reciprocal as well. Thus removing the forced factor \(1-x^{N-1}\), or all cyclotomic factors, cannot restore this property.

There is also a root consequence without locating any roots numerically. A real polynomial whose roots all lie on the unit circle has a root multiset invariant under inversion, hence is reciprocal up to a scalar. Equation (21) rules this out. Since the product of the root moduli of (20) is one, there must be at least one root strictly inside and at least one strictly outside the unit circle. This is an exact fixed-four-charge result at every rank, unlike the earlier rank-two balanced specialization in [the reciprocity obstruction](scalar-reciprocity-32.md).

## Elliptic reflection does not close the coefficient identity

At fixed nomes \(p,q\), the balancing-preserving scalar inversion is
\[
\mathfrak t:(x,u,v)\longmapsto(x^{-1},xu,xv),
\qquad xuv=pq.
\tag{22}
\]
Let \(\mathcal V(z;p,q)\) be the full vector factor, including its Cartan normalization, and write the meromorphic gauge density as
\[
\mathcal K(x,u,v;z)
=\mathcal V(z;p,q)
\prod_{\mu\in\mathrm{wt}(\mathfrak g)}
\Gamma_e(xz^\mu;p,q)\Gamma_e(uz^\mu;p,q)\Gamma_e(vz^\mu;p,q).
\tag{23}
\]
The elementary gamma reflection and shift identities imply
\[
\Gamma_e(a;p,q)\Gamma_e(a^{-1};p,q)
=\frac{-a}{\theta(a;p)\theta(a;q)}.
\tag{24}
\]
For example, apply \(\Gamma_e(a^{-1})\Gamma_e(pqa)=1\), then shift \(a\) by both nomes and use \(\theta(qa;q)=-a^{-1}\theta(a;q)\).

Since \(xu=pq/v\), \(xv=pq/u\), and adjoint weights occur in opposite pairs, (23)–(24) give the exact pointwise identity
\[
\boxed{
\mathcal K(\mathfrak t(x,u,v);z)\mathcal K(x,u,v;z)
=\mathcal V(z;p,q)^2
\frac{(-x)^{n_g}}
{\displaystyle\prod_{\mu\in\mathrm{wt}(\mathfrak g)}
\theta(xz^\mu;p)\theta(xz^\mu;q)}.
}
\tag{25}
\]
The right side depends on the gauge variables. Thus gamma reflection produces an inverse density with an additional theta insertion, not a scalar multiple of the original density. Integrating an inverse density does not invert the original period. In addition, the physical interior and reflected exterior contours require the crossing terms already retained in (13).

The same obstruction is visible in the residual letter. With
\(a(p,q)=p/(1-p)+q/(1-q)\), direct use of (1) gives
\[
g(\mathfrak t(x,u,v);p,q)
=-g(x,u,v;p,q)+(x+x^{-1}-2)a(p,q).
\tag{26}
\]
After plethystic exponentiation this is an inverse representation-valued series times a derivative-mode insertion. It is a nonlinear transverse convolution, not a linear reversal of one fixed \((b,c,d)\) coefficient. No reciprocal transport of the complete signed coefficients follows from (25) or (26).

## What complete scalar-root data leave unresolved

All scalar-root principal parts can be described without an approximation. Divide the actual numerator by its actual denominator:
\[
P_{N,\beta}(x)=D_N(x)Q_{N,\beta}(x)+R_{N,\beta}(x),
\qquad \deg R_{N,\beta}<s_N.
\tag{27}
\]
The full set of principal parts of \(P_{N,\beta}/D_N\), including every allowed derivative at every scalar root, determines exactly \(R_{N,\beta}\). It says nothing about the polynomial part \(Q_{N,\beta}\). This follows from uniqueness of the proper rational partial-fraction decomposition; the difference of two such functions with the same principal parts is polynomial.

For balanced nonzero charge, the known exact degree \(M=N(2b+d)+b\) shows that, whenever \(M\ge s_N\), the actual polynomial part has degree \(M-s_N\) and leading coefficient \((-1)^{N-1}\). At the benchmark transverse scaling this degree is still \(6N^3+O(N^2)\). This is an actual nonzero physical remainder, not an arbitrary surrogate perturbation. Its leading coefficient alone has no entropy implication.

The root congruences in [the scalar module theorem](scalar-module.md) constrain still less than these complete principal parts. They cannot eliminate (27). Even a hypothetical degree-\(M\) reversal would move only a width-\(O(N^2)\) strip next to one endpoint into an \(O(N^2)\) prefix; it would leave degrees a fixed fraction of \(M\asymp N^3\) superquadratic. The physical example (21) already prevents assuming that reversal.

The resulting target is specific. Above the cutoff (11), the signed numerator tail is exactly the complete scalar-crossing current (13). A useful localization theorem must control that current, or identify an additional physical cancellation within its coefficient projection. Scalar inversion, gamma reflection, and root principal parts by themselves do not transfer its possible exponential mass into a bounded intensive scalar window.
