# A regular frozen cell at every rational density

Date: 2026-10-23. The physical frozen cotangent system has a regular cell with \(n\) sites of one color and \(k\) sites of the other for every \(n,k\ge2\). Consequently every rational density strictly between zero and one has a regular cell of period at most twice its reduced denominator. The coefficient scheme is a finite complete intersection after fixing the common scale; its regular part has an exact weighted length. This is a finite-cell existence theorem, not a uniform inverse estimate or a construction of the full finite-rank physical critical configuration. The new deduction awaits separate independent review.

The argument combines the exact boundary multiplicity from [the local boundary theorem](finite-beta-cell-boundary-multiplicity-30.md) with the coefficient grading. It does not infer existence merely from a formal critical action or from a generic-weight count.

## Equation and statement

Let \(n,k\ge1\), \(l=n+k\), and let \(A,B\) be monic polynomials of degrees \(n,k\). Write

$$
A(z)=z^n+\sum_{r=1}^{n}a_rz^{n-r},
\qquad
B(z)=z^k+\sum_{s=1}^{k}b_sz^{k-s}.
\tag{1}
$$

The exact frozen equation is

$$
E_{n,k}(A,B)
=z(AB)''-(n-1)A'B-(2n+k-1)AB'=0.
\tag{2}
$$

A solution is regular when every root of \(AB\) is nonzero and simple. This includes disjoint color sets. The equivalence with the physical cotangent force, with source values \(s_A=k/l\), \(s_B=-n/l\), is derived in [the period-four note](finite-beta-period-four-critical-cell-28.md).

Fix the common root scale by \(b_k=-1\). Let \(g=\gcd(n,k)\). The conclusions are:

* The scale-fixed coefficient scheme is finite and has total length
    $$
    D_{n,k}=\binom{n+k-1}{n}.
    \tag{3}
    $$
* For \(n\le k\), its unique nonregular point is \(A=z^n,\ B=z^k-1\), and its local length is \(k/g\).
* For \(n\le k\), the regular part therefore has length
    $$
    D_{n,k}-\frac{k}{g}.
    \tag{4}
    $$
    The equivalent count modulo common root scaling, including stabilizers and scheme multiplicity, is
    $$
    \boxed{
    \sum_{\text{regular scale class }x}
    \frac{\operatorname{mult}(x)}{|\operatorname{Stab}(x)|}
    =
    \frac1{n+k}\binom{n+k}{n}-\frac1g.
    }
    \tag{5}
    $$
    Reciprocal color exchange extends this symmetric formula to arbitrary \(n,k\).
* A regular solution exists if and only if \(n,k\ge2\).

The count in (5) need not be an integer. It is not asserted to be an unweighted count of distinct cells, and it does not assert that every regular point is reduced.

## The sole nonregular family

A nonzero root \(r\) of \(P=AB\) cannot have multiplicity \(m\ge2\) in a solution of (2): the term \(zP''\) would have a nonzero leading coefficient \(r\,m(m-1)\) at order \(m-2\), whereas the two first-derivative terms have order at least \(m-1\).

Suppose zero has multiplicity \(p\) in \(A\) and \(q\) in \(B\), with \(m=p+q>0\). The first nonzero coefficient of (2) requires

$$
m(m-n)=lq.
\tag{6}
$$

For \(m<n\) this is impossible. For \(m=n\), it forces \(q=0,p=n\). If \(n<m<l\), then (6) gives \(q<m-n\), whereas \(p\le n\) requires \(q=m-p\ge m-n\), again impossible. The case \(m=l\) gives \(p=n,q=k\).

It follows that every nonregular monic solution is

$$
\boxed{A=z^n,\qquad B=z^k+c.}
\tag{7}
$$

Indeed, substituting \(A=z^n\) in (2) gives \(zB''+(1-k)B'=0\), hence (7), including \(c=0\). In particular,

$$
E_{n,k}=0,\quad b_k=0
\quad\Longrightarrow\quad
a_1=\cdots=a_n=b_1=\cdots=b_k=0.
\tag{8}
$$

The last implication is the key global input for the coefficient count.

## Complete intersection and Hilbert series

Give the coefficient variables the positive weights

$$
\deg a_r=r,\qquad \deg b_s=s.
\tag{9}
$$

The leading coefficient of \(E_{n,k}\), at \(z^{l-1}\), vanishes identically. There are exactly \(l-1\) remaining coefficient equations; write them as

$$
E_{n,k}(z)=\sum_{d=1}^{l-1}F_d\,z^{l-1-d}.
\tag{10}
$$

Each \(F_d\) is homogeneous of weight \(d\). This follows either from common root scaling or directly from the bilinear coefficient formula. Let

$$
S=\mathbb C[a_1,\ldots,a_n,b_1,\ldots,b_k],
\qquad
R=S/(F_1,\ldots,F_{l-1}).
\tag{11}
$$

Equation (8) says that the homogeneous ideal
\((F_1,\ldots,F_{l-1},b_k)\) has only the origin as its zero set. Thus these \(l\) elements form a homogeneous system of parameters in the \(l\)-variable polynomial ring. A polynomial ring over a field is Cohen–Macaulay, and a system of parameters in its local ring is a regular sequence; the precise standard facts used here are [Stacks Project, Lemmas 10.104.2 and 10.104.7](https://stacks.math.columbia.edu/tag/00N7). Because the equations are homogeneous with positive weights, regularity at the homogeneous maximal ideal implies graded regularity in \(S\).

Consequently \(F_1,\ldots,F_{l-1}\) is a regular sequence, \(R\) has dimension one, and multiplication by \(b_k\) on \(R\) is injective. Repeatedly applying the graded exact sequence for a homogeneous nonzerodivisor gives

$$
\operatorname{Hilb}_R(t)
=
\frac{\prod_{d=1}^{l-1}(1-t^d)}
{\left[\prod_{r=1}^{n}(1-t^r)\right]
 \left[\prod_{s=1}^{k}(1-t^s)\right]}.
\tag{12}
$$

In particular,

$$
\begin{aligned}
\dim_{\mathbb C}R/(b_k)
&=\lim_{t\to1}(1-t^k)\operatorname{Hilb}_R(t)\\
&=\frac{k(l-1)!}{n!\,k!}
=\binom{l-1}{n}.
\end{aligned}
\tag{13}
$$

This calculation retains the actual coefficient weights. Counting all variables as weight one would give a different number.

## Constant fiber length

The preceding dimension is also the length of every fiber \(b_k=c\), including \(c=-1\). Here is an elementary module argument that avoids an unproved weighted-projective counting convention.

Choose homogeneous lifts of a finite basis of \(R/(b_k)\). Reduction modulo \(b_k\), followed by induction on weighted degree, expresses every homogeneous element of \(R\) as a \(\mathbb C[b_k]\)-linear combination of those lifts. Hence \(R\) is finite over \(\mathbb C[b_k]\).

It is torsion-free over that polynomial ring. If a nonzero polynomial in \(b_k\) annihilated a nonzero element of \(R\), compare the highest weighted-degree term: a positive power of \(b_k\) would annihilate a nonzero homogeneous component, contradicting the injectivity of multiplication by \(b_k\). A finite torsion-free module over the principal ideal domain \(\mathbb C[b_k]\) is free. Its rank is the dimension in (13).

Therefore

$$
\boxed{
\dim_{\mathbb C}R/(b_k-c)
=\binom{l-1}{n}\qquad(c\in\mathbb C).
}
\tag{14}
$$

In particular, the fiber \(b_k=-1\) is a finite scheme with the total length claimed in (3). This proves finiteness without first assuming that the regular cells are isolated.

## Subtraction of the boundary

For \(n\le k\), the [boundary multiplicity theorem](finite-beta-cell-boundary-multiplicity-30.md) computes the local analytic and algebraic length of the point

$$
A=z^n,\qquad B=z^k-1
$$

in the same coefficient gauge. The result is exactly

$$
\mu_{\partial}=\frac{k}{g}.
\tag{15}
$$

For \(n<k\), that theorem eliminates all coefficients except \(u=-a_n\). Its remaining scalar obstruction has first nonzero power \(u^{k/g}\), proved by a positive coefficient recursion; the cyclic weight alone would give only a lower bound for this order. For \(n=k\), the boundary coefficient Jacobian is already invertible, and the length is one.

All other points of the fiber are regular by (7). Subtracting (15) from (14) proves (4). Each common root-scaling class meets the gauge \(b_k=-1\) in \(k/h\) points, where \(h\) is its finite scaling stabilizer. The local multiplicity is unchanged along that orbit. Dividing (4) by \(k\) gives (5).

Reciprocating every nonzero root and exchanging the two colors identifies the regular quotient schemes for \((n,k)\) and \((k,n)\). In polynomial form the map is

$$
\widetilde A(z)=\frac{z^kB(1/z)}{B(0)},\qquad
\widetilde B(z)=\frac{z^nA(1/z)}{A(0)}.
\tag{16}
$$

It is invertible on the regular locus. It preserves local multiplicity and scaling stabilizer, so the symmetric weighted count in (5) holds for both orders of \(n,k\).

## Existence at every rational density

For \(2\le n\le k\),

$$
\binom{n+k-1}{n}
\ge\binom{k+1}{2}
=\frac{k(k+1)}2
>k\ge\frac{k}{g}.
\tag{17}
$$

The first inequality follows by increasing \(n\) from two while keeping \(k>1\) fixed. Thus (4) is strictly positive, and a regular point exists. Reciprocal color exchange covers \(n>k\). When one color has multiplicity one, (5) vanishes; equivalently, the explicit one-color obstruction in [the quadratic-color classification](finite-beta-quadratic-color-cell-classification-29.md) excludes a regular cell. This proves the stated if-and-only-if result.

Now let \(0<\rho<1\) be rational in lowest terms, \(\rho=r/d\). Take

$$
(n,k)=(d-r,r)
$$

when both entries are at least two. Otherwise take

$$
(n,k)=\bigl(2(d-r),2r\bigr).
\tag{18}
$$

The theorem gives a regular physical frozen cell at density \(k/(n+k)=\rho\), of period \(d\) in the first case and \(2d\) in the second. No denominator subsequence or limiting density is needed for this finite-cell statement.

All roots are finite, nonzero, and distinct, so every selected cell has positive pole clearance after centering its logarithmic coordinates. The theorem gives neither a quantitative bound on that clearance as \(d\) increases nor a guarantee that an arbitrary regular cell has an invertible force Jacobian.

## A nondegenerate seven-site example

The general existence proof permits nonreduced regular points. A separate exact coefficient calculation removes that issue for \((n,k)=(3,4)\). In the gauge \(B(0)=-1\), write

$$
A=z^3+a_2z^2+a_1z+a_0,\qquad
B=z^4+b_3z^3+b_2z^2+b_1z-1.
\tag{19}
$$

Let \(f\) be the six coefficients of

$$
z(AB)''-2A'B-9AB',
$$

and let \(J_{\mathrm{coef}}\) be their \(6\times6\) Jacobian in
\((a_0,a_1,a_2,b_1,b_2,b_3)\). The [exact rational program](finite-beta-rational-cell-existence-30.py), with [saved algebraic data](finite-beta-rational-cell-existence-30.json), proves:

* The quotient by \(f\) has length \(20=\binom63\).
* The boundary local algebra has length four.
* The ideal
    $$
    (f,\det J_{\mathrm{coef}},v a_0-1)
    \tag{20}
    $$
    is the unit ideal.

The third assertion is an exact Gröbner-basis calculation over \(\mathbb Q\), not a floating-point determinant test. Since every regular point has \(a_0\ne0\), it proves that all sixteen regular points in this scale gauge are reduced and have invertible coefficient Jacobian.

At simple roots, polynomial coefficients and labeled roots are locally equivalent coordinates. Evaluation of the linearized polynomial equation at those roots differs from the linearized force by nonzero factors \(P'(w_i)\). The scale gauge is transverse to common translation. Consequently the coefficient-Jacobian conclusion gives an invertible force Jacobian on the trace-zero section. As \(\gcd(3,4)=1\), the gauge points form four scale classes, with four points in each.

This supplies four nondegenerate cells at density \(4/7\), and reciprocal cells at density \(3/7\), without solving for their coordinates numerically. The calculation does not provide a uniform inverse norm, a Bloch estimate for repeated cells, or a signed-cycle contribution.

## Remaining connection

The finite algebraic cell catalogue now covers every rational density. It supplies the local shapes needed for a potential varying-density construction, but it does not assemble them into the triangular physical profile. Interface matching, variation of the microscopic shapes, an inverse uniform over a growing collection of cells, the full modular source, and incidence with the original signed gauge cycle remain separate obligations.
