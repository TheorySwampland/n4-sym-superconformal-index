# Fraction-free Hurwitz recurrence for the complete frequency interval

Date: 2026-10-25. Batch 42. The exact [complete branch norm](finite-beta-three-minority-whole-frequency-norm-42.json) passes the coefficient-sign test on the entire frequency interval. The [completed certificate](finite-beta-three-minority-whole-frequency-hurwitz-42.json) has strictly positive coefficients for the leading coefficient and the first forty-eight Hurwitz minors; the forty-ninth minor has zero constant coefficient and all its remaining 2401 coefficients strictly positive. This proves the [all-frequency Bloch theorem](finite-beta-three-minority-all-frequency-bloch-42.md).

The recurrence below computes the leading Hurwitz minors without constructing rational functions of the frequency or expanding a generic forty-nine-dimensional determinant. Its implementation was independently audited through the transformation, indexing, exact division, normalization, and final implication. Every polynomial division was checked exactly, and the final identity \(\Delta_{49}=a_{49}\Delta_{48}\) passed.

## Polynomial transform

The [degree theorem](finite-beta-bloch-branch-norm-degree-42.md) gives a monic polynomial \(\mathcal N(s,u)\) of total degree forty-nine. Set

\[
q_t(h)=(1+t)^{49}(1+h)^{49}
\mathcal N\left(\frac{t}{4(1+t)},\frac{1-h}{1+h}\right)
=\sum_{j=0}^{49}a_j(t)h^{49-j}.
\tag{1}
\]

Each \(a_j\) is a rational polynomial of degree at most forty-nine. A single positive rational denominator clearing and positive content removal puts all coefficients in \(\mathbb Z[t]\). One overall sign may then be chosen; it must be fixed for the entire family. Neither individual rows nor individual coefficients may be independently sign-normalized.

## Exact recurrence

For a polynomial \(q(h)=a_0h^n+\cdots+a_n\), put \(a_j=0\) outside \(0\le j\le n\), and initialize

\[
\Delta_0=1,\qquad
E_{1,j}=a_{2j+1},\qquad
E_{2,j}=a_1a_{2j+2}-a_0a_{2j+3}.
\tag{2}
\]

At every row, define \(\Delta_i=E_{i,0}\). For \(i\ge3\), compute

\[
\boxed{
E_{i,j}=
\frac{\Delta_{i-1}E_{i-2,j+1}-\Delta_{i-2}E_{i-1,j+1}}
{\Delta_{i-3}},
\qquad 0\le j\le\left\lfloor\frac{n-i}{2}\right\rfloor.
}
\tag{3}
\]

Every quotient is an exact polynomial quotient. Missing row entries are zero. The result \(\Delta_i\) is the \(i\)-th leading Hurwitz minor, with the convention that the first Hurwitz row is \((a_1,a_3,\ldots)\) and the second is \((a_0,a_2,\ldots)\).

To check (3), let \(R_{i,j}\) be the ordinary Routh row, with initial rows \(R_{0,j}=a_{2j}\), \(R_{1,j}=a_{2j+1}\). Its recurrence is

\[
R_{i,j}=R_{i-2,j+1}
-\frac{R_{i-2,0}}{R_{i-1,0}}R_{i-1,j+1}.
\]

The identities \(R_{i,j}=E_{i,j}/\Delta_{i-1}\) and
\(R_{i,0}=\Delta_i/\Delta_{i-1}\) give (3). They first hold on the open set where the relevant minors are nonzero and extend as polynomial identities. Exact divisibility is also the corresponding determinantal condensation identity. In the present application the strict half-frequency certificate ensures that none of the minor polynomials is identically zero.

Only the last two rows and last three minors are needed. For \(n=49\), rows two through forty-nine contain six hundred entries. The degree bound is

\[
\deg_t\Delta_i\le49i,
\qquad \deg_t\Delta_{49}\le2401.
\tag{4}
\]

The numerator in (3) can have larger intermediate degree; division must precede the next recurrence. Exact multiplication back by the denominator checks every quotient. Keeping rows unrescaled preserves the stated recurrence without additional content factors.

## Sufficient sign certificate

The completed calculation shows that \(a_0(t)\) and every \(\Delta_i(t)\), \(1\le i\le49\), have no negative coefficients and have at least one positive coefficient. Thus all fifty polynomials are strictly positive for every real \(t>0\). Zeros of their constant coefficients are allowed: only nonzero frequency is being certified by this test. An identically zero polynomial is not allowed, and the initial leading coefficient and first minor were checked as well as the later rows.

The Hurwitz criterion gives \(\operatorname{Re}h<0\) for every zero of \(q_t\). The Cayley map in (1) sends \(\operatorname{Re}h<0\) to \(|u|>1\). Positivity of \(a_0(t)\) also gives the full degree in \(h\), excluding an omitted zero at \(u=-1\). Hence

\[
\boxed{
\mathcal N(s,u)\ne0
\quad\text{for }0<s<\tfrac14,\quad |u|\le1.
}
\tag{5}
\]

The exact [half-frequency certificate](finite-beta-three-minority-half-frequency-42.md) supplies \(s=1/4\), corresponding to \(t=\infty\). The stationary theorem separately supplies the acoustic endpoint on the open coupling disk. Because every cell determinant is a factor of the complete norm, (5) proves the nonzero-frequency condition for all seven branches wherever the cells themselves are regular. It does not assert regularity of cells at \(\lambda=\pm1\), stability on an exterior coupling path, or an inverse for a varying physical array.
