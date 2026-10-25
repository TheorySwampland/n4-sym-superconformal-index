# A complete first-marked Macdonald current

Date: 2026-10-25. Batch 38, starting from baseline \(\texttt{415391d}\). The complete first power-sum insertion has a rational spectral-current representation in which the one-box Pieri sum is already performed. Every apparent pole where two spectral contents coincide cancels in this sum. A single contour integral retains the resulting confluent derivatives and leaves only the genuine \(p\)-shifted contacts. This is an exact statement for the complete unfiltered moment, before taking an antipodal limit or a coefficient norm.

At depth one, exact rational calculations of the highest first-marked trace reveal a candidate formula valid at ranks two, four, six, and eight in the ranges tested. It is a difference of two powers of explicit rank-two Laurent polynomials. Its second power contains contact chains crossing arbitrarily many paired blocks even though the transverse degree is one. The all-rank formula is a **conjecture**, not a consequence of the current identity proved here.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The exact insertion and Pieri inputs are recorded in [the slab note](slab.md#macdonald-insertion); the completed occupation current and marked trace are defined in [the batch-37 regrouping](macdonald-source-operator-regrouping-37.md). The deductions below have not undergone independent review.

## One-box sum before the wall

Use Macdonald parameters \((p,t)\). For a partition \(\nu=(\nu_1,\ldots,\nu_N)\), with zero rows appended, put

\[
x_i=p^{\nu_i}t^{N-i},
\qquad
A(r)=\frac{(1-tr)(1-(p/t)r)}{(1-r)(1-pr)},
\qquad
W_N(\nu)=\sum_{j=1}^N\prod_{\ell\ne j}A(x_j/x_\ell).
\tag{1}
\]

The sum over \(j\) is essential. At generic parameters, a forbidden addition in row \(j\) automatically gives zero: if \(\nu_{j-1}=\nu_j\), then \(x_j/x_{j-1}=t^{-1}\) and the factor \(1-tx_j/x_{j-1}\) vanishes.

Let

\[
p_1P_\nu=\sum_{\kappa=\nu+e_j}c_j(\nu)P_\kappa,
\qquad
R_{N,\nu}
=\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\nu_i}}
{(pt^{N-i};p)_{\nu_i}}.
\]

The exact normalized one-box weight is

\[
\boxed{
c_j(\nu)^2\frac{b_\nu}{b_{\nu+e_j}}
\frac{R_{N,\nu+e_j}}{R_{N,\nu}}
=\prod_{\ell\ne j}A(x_j/x_\ell).
}
\tag{2}
\]

Here the square is algebraic, not an absolute square. Formula (2) includes the finite-variable norm ratio; omitting it would leave extra boundary factors.

For an explicit hook cancellation, define

\[
G(d,r)=
\frac{(1-p^dt^{r+1})(1-p^{d+1}t^{r-1})}
{(1-p^dt^r)(1-p^{d+1}t^r)}.
\tag{3}
\]

Substitute the elementary Pieri coefficient and
\(b_\lambda=\prod_{\square\in\lambda}(1-p^{a(\square)}t^{l(\square)+1})/(1-p^{a(\square)+1}t^{l(\square)})\) into the left side of (2). Cancel the hooks unaffected by the new cell. The changed row, changed column, new-cell factor, and finite norm quotient leave

\[
\prod_{i<j}G(\nu_i-\nu_j-1,j-i)
\prod_{\ell>j}G(\nu_j-\nu_\ell,\ell-j).
\tag{4}
\]

For \(\ell>j\), the corresponding factor is \(A(x_j/x_\ell)\) directly. For \(i<j\), invert the ratio \(x_i/x_j\) in (3); the monomial prefactors cancel, and the result is again \(A(x_j/x_i)\). This proves (2).

With

\[
H_N(t;p)=
\frac{(p;p)_\infty}{(t;t)_N(pt^N;p)_\infty},
\]

the complete first-inserted face index is therefore

\[
\boxed{
\mathcal L_{N,(1)}(t,u;p)
=H_N(t;p)\sum_{\ell(\nu)\le N}
u^{|\nu|}R_{N,\nu}(t;p)W_N(\nu;p,t).
}
\tag{5}
\]

Equation (5) follows by substituting (2) into the exact insertion identity. It is first an equality in the original inside chamber, and then an equality of the transported physical meromorphic functions. At any fixed \(u\)-degree, its partition sum is finite. There is no selected contour stratum or separate polar family in (5).

## A confluent rational current

Set

\[
Q(z)=\prod_{i=1}^N(z-x_i),
\qquad
\mathscr F(z)=
\frac{Q(tz)Q(pz/t)}{zQ(z)Q(pz)},
\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\tag{6}
\]

For generic parameters and pairwise distinct \(x_i\), direct residue evaluation gives

\[
\operatorname*{Res}_{z=x_j}\mathscr F(z)\,dz
=
\frac{(t-1)(p/t-1)}{p-1}
\prod_{\ell\ne j}A(x_j/x_\ell).
\]

Consequently

\[
\boxed{
W_N=
\frac{c(p,t)}{2\pi i}
\oint_{\mathcal C}
\frac{Q(tz)Q(pz/t)}{zQ(z)Q(pz)}\,dz,
}
\tag{7}
\]

where \(\mathcal C\) surrounds all roots of \(Q\), but surrounds neither zero nor any root of \(Q(pz)\). For the algebraic identity one may use a union of small circles. This auxiliary contour represents a finite rational sum; it is not a proposed replacement for the physical gauge contour.

If some \(x_i\) coincide while no equality \(x_i=px_j\) holds, a common contour remains available. The integrand in (7) is holomorphic in these parameters on that contour. Thus the current extends holomorphically through the coincidence:

\[
\boxed{\text{Every apparent divisor }x_i=x_j\text{ cancels in }W_N.}
\tag{8}
\]

When several roots coincide, the contour integral computes the corresponding higher residue. It retains the confluent derivatives that would be lost by replacing every term with a simple evaluation at the limiting content. No assumption that the completed current has normal order zero is made.

Apart from scalar parameter factors, the only possible spectral divisors of this completed rational sum are

\[
x_i=px_j.
\tag{9}
\]

Indeed (7) is analytic away from the collision of its two distinguished root sets. The apparent Vandermonde denominators have disappeared. At \(t=-p^{-1}\), (9) can occur for equal-parity rows with adjacent shifted exponents \(\nu_i-(N-i)\). These genuine contacts must still be included in the normal limit of (5).

Equations (5)–(9) are unconditional. They provide a smaller singular set for the **summed** first-marked insertion than a bound on individual Pieri coefficients. They do not give a uniform estimate for the remaining \(p\)-contacts or prove the all-rank formula below.

## Exact rational calculation

Let \(N=2m\), \(t=-p^{-1}(1-h)^{1/2}\), and define

\[
\mathcal M_{2m}^{(1)}(u;p)
=
\lim_{h\to0}
\frac{h^m}{\chi_1}\mathcal L_{2m,(1)}(t,u;p),
\qquad
\chi_1=\frac{1-p}{1-t}.
\tag{10}
\]

This is the first signed marked trace from the occupation formula. The physical first transverse coefficient of the highest aggregate is

\[
[z]\mathcal T_{2m}^U(u,z;p)
=(1-u)(1+u/p^2)\mathcal M_{2m}^{(1)}(u;p).
\tag{11}
\]

The [script](macdonald-first-marked-trace-38.py) calculates (10) at rational \(p\), using exact rational arithmetic. At each \(u\)-degree it sums every allowed partition and every one-box addition. It represents each summand as a product of integer powers of \(1-p^xt^y\), cancels identical factors, and expands in \(t=-p^{-1}(1+\delta)\). The finite sum is formed before the relevant Laurent coefficient is retained.

Run a sample with \(\texttt{uv run <script> --rank <N> --degree <D> [--nome <p>]}\), and run the saved-data comparison with \(\texttt{uv run <script> --verify}\).

The common factor \(H_{2m}\) has a simple pole. The universal insertion theorem forces every pole of the finite rational partition sum above order \(m-1\) to cancel. The calculation checks these cancellations exactly; after they hold, only the known leading coefficient \(\lim_{h\to0}hH_{2m}\) is needed. No derivative of an infinite product is estimated numerically.

The [verification output](macdonald-first-marked-trace-check-38.json) records 435 exact generic-parameter partition checks of (2), including forbidden-row zeros, and the following antipodal calculations:

| Rank | First nome | Coefficient through degree | Nonzero first-marked support observed |
| --- | --- | --- | --- |
| 2 | \(1/2\) | 8 | \(0\le b\le4\) |
| 4 | \(1/2\) | 30 | \(3\le b\le13\) |
| 6 | \(1/2\) | 28 | \(10\le b\le26\) |
| 8 | \(1/2\) | 46 | \(21\le b\le43\) |
| 4 | \(1/3\) | 17 | \(3\le b\le13\) |

The individual outputs are [rank two](macdonald-first-marked-trace-rank-2-depth-1-38.json), [rank four](macdonald-first-marked-trace-rank-4-depth-1-38.json), [rank six](macdonald-first-marked-trace-rank-6-depth-1-38.json), [rank eight](macdonald-first-marked-trace-rank-8-depth-1-38.json), and [the second nome sample](macdonald-first-marked-trace-third-nome-38.json). A finite range of zero coefficients is not a proof that the whole tail vanishes.

## Candidate closed expression

Use the known rank-two coefficients

\[
R(u;p)=
\frac{(p-u)(p+u)(p^2u+2p^2-2u^2-u)}
{2(1-p^2)^2},
\tag{12}
\]

\[
C(u;p)=
-\frac{p^2}{2(1-p^2)}
(1-u^2)(1-u^2/p^2)(1-u^2/p^4),
\qquad
S(u;p)=R(u;p)-\frac{p^2}{u}C(u;p).
\tag{13}
\]

Here \(S\) is a Laurent polynomial supported in degrees \(-1\) through \(5\). The candidate all-even-rank identity is

\[
\boxed{\quad
[z]\mathcal T_{2m}^U(u,z;p)
\ \stackrel{?}{=}\
\frac{u^{2m(m-1)+1}}{p^2m!}
\bigl(R(u;p)^m-S(u;p)^m\bigr).
\quad}
\tag{14}
\]

Equivalently, if
\(M(u;p)=C(u;p)/[(1-u)(1+u/p^2)]\), then

\[
\boxed{\quad
\mathcal M_{2m}^{(1)}(u;p)
\ \stackrel{?}{=}\
\frac{u^{2m(m-1)}}{m!}\,
M(u;p)
\sum_{j=0}^{m-1}S(u;p)^jR(u;p)^{m-1-j}.
\quad}
\tag{15}
\]

Every coefficient in the finite calculations above agrees exactly with (14)–(15), including the zero ranges beyond the predicted degree. The rank-two case is already proved by the known complete rank-two source. For \(m>1\), no all-rank proof or complete tail argument is established here.

If (15) holds, the first-marked support is exactly

\[
2m(m-1)-(m-1)
\ \le b\le\
2m(m-1)+4m+(m-1),
\tag{16}
\]

because the endpoint coefficients of \(S\), \(M\), and \(R\) are nonzero. This thickening is linear in rank even though only one source quantum is inserted.

The difference of powers makes the required completion visible:

\[
R^m-S^m
=-\sum_{r=1}^m
\binom mrR^{m-r}
\left(-\frac{p^2}{u}C\right)^r.
\tag{17}
\]

Thus a first transverse insertion can couple to a contact chain traversing any number \(r\le m\) of paired blocks. Keeping only a single independently marked pair would produce \(mCR^{m-1}\); it omits every term with \(r\ge2\) in (17). This interpretation is suggested by the algebra of the candidate, not a constructed physical contact-chain representation.

## Scope and original group

The exact formulas (2), (5), and (7) are unfiltered. The original polynomial filter has not been replaced, normalized differently, or pulled outside the current. Extending (5) to it requires keeping its complete matrix insertion in the same moment; the present scalar \(W_N\) formula is not a bound for that additional matrix element.

For the original \(SU(N)\) index, begin in the specified chamber
\(|t|,|u|,|z|,|p|,|tuz/p|<1\), or its positive physical grading. The complete identity is \(I_N^{SU}=I_N^U/I_1^U\). At first transverse order the equivalent insertion uses \(X_1^{SU}=p_1p_{-1}-1\), so at a generic antipodal point

\[
[z]\mathcal T_N^{SU}
=
\frac{(1-u)(1+u/p^2)}
{I_1^U(t_0,u,0;p)}
\left(
\mathcal M_N^{(1)}
-\frac{\mathcal T_N^U(u,0;p)}{\chi_1(t_0)}
\right).
\tag{18}
\]

This relation keeps the complete first-order abelian source subtraction. For the full scalar principal part, the \(h\)-dependence of the complete abelian factor must be retained before extracting the lower normal coefficients. No isolated exterior \(U(N)\) component is divided by an abelian value to claim an original \(SU(N)\) coefficient estimate.

The proved rational-current cancellation reduces the singularity bookkeeping for a fully summed marked insertion. The observed formula (14) is a concrete target for the missing all-rank contact-chain or partition-sum proof. Neither result establishes the macroscopic transverse source bound or settles the entropy proposition.
