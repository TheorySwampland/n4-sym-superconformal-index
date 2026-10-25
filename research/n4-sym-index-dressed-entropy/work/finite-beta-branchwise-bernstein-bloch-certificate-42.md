# A branchwise Bernstein certificate for the full frequency interval

Date: 2026-10-25. Batch 42. Once the degree-seven acoustic-factor-removed determinant has been extracted from the cached \((3,5)\) Schur matrix, a bounded sufficient certificate can use eight coefficient ratios on the selected branch. It does not require expanding the degree-forty-nine norm over all stationary cells. The exact half-frequency block can also be tested first through a single univariate branch norm.

These are certificate criteria and a bounded route for the next calculation, not a proof that the \((3,5)\) Bloch determinant satisfies them. No computation process, frequency scan, or independent review was used. The [entry](../ENTRY.md) was reread in full and the Markdown style skill is used. The inputs are the [stationary seven-cell cover](finite-beta-three-minority-stationary-cover-41.md) and the [cleared Schur matrix](finite-beta-three-minority-cleared-schur-41.md).

## Retained determinant

Let \(\mathcal K\) be a compact coupling set on which the selected eight-site stationary branch is regular and stationary-nondegenerate. The batch-41 theorem supplies this for every compact subset of \(|\lambda|<1\); an exterior or closed-disk set requires a separate continuation argument.

Write the exact unnormalized determinant as

\[
\det H_\theta=sA(s,\lambda),
\qquad
s=\theta(1-\theta),
\qquad
A(s,\lambda)=\sum_{m=0}^{7}a_m(\lambda)s^m.
\tag{1}
\]

The coefficient \(a_0\) is nonzero on \(\mathcal K\) by stationary nondegeneracy. The physical determinant is

\[
\det J_\lambda(\theta)
=\left(\frac{4\pi^2}{64}\right)^8
\frac{sA(s,\lambda)}{\det K(\lambda)}.
\tag{2}
\]

The multiplication-map determinant \(\det K\) is nonzero and independent of frequency. It therefore cancels from every ratio used below. The criterion can use the parent's unnormalized coefficient-algebra output directly; an inverse of \(\det K\) in the seven-state algebra is unnecessary.

## One frequency cone

Set \(S=1/4\), \(x=s/S\), and define the eight Bernstein coefficients

\[
\beta_j(\lambda)=\sum_{m=0}^{j}
\frac{\binom jm}{\binom 7m}
S^m a_m(\lambda),
\qquad 0\le j\le7.
\tag{3}
\]

The finite binomial identity gives

\[
A(s,\lambda)=\sum_{j=0}^{7}
\binom7j x^j(1-x)^{7-j}\beta_j(\lambda).
\tag{4}
\]

Every weight in (4) is nonnegative on the physical frequency interval, and their sum is one. Thus the following is a sufficient uniform certificate:

\[
\boxed{
\operatorname{Re}\frac{\beta_j(\lambda)}{a_0(\lambda)}
\ge\delta>0
\quad
\text{for every }\lambda\in\mathcal K\text{ and }0\le j\le7.
}
\tag{5}
\]

Indeed, (4) immediately implies

\[
\operatorname{Re}\frac{A(s,\lambda)}{a_0(\lambda)}\ge\delta,
\qquad
|A(s,\lambda)|\ge\delta|a_0(\lambda)|,
\qquad0\le s\le1/4.
\tag{6}
\]

This proves all-frequency zero exclusion and preserves exactly one acoustic factor in (2). Compactness of the regular root and logarithm changes of basis then gives a frozen bound \(\|J_\lambda(\theta)^{-1}\|\le C/[\theta(1-\theta)]\). It does not by itself produce an inverse for a varying physical array.

A version avoiding division is

\[
\operatorname{Re}\bigl(\beta_j\overline{a_0}\bigr)
\ge\delta|a_0|^2.
\tag{7}
\]

The conjugation here is the actual complex conjugation of the selected branch value. It is not the indefinite real trace pairing on the full seven-state algebra. Thus the inertia \((5,2)\) of that trace pairing is not an obstruction to this branchwise test.

The two endpoint Bernstein coefficients have useful interpretations:

\[
\beta_0=a_0=A(0,\lambda),
\qquad
\beta_7=A(1/4,\lambda).
\tag{8}
\]

The last coefficient is precisely the extra primitive block needed at \(\theta=1/2\) for a doubled period. It is therefore a useful first exact specialization of the criterion. Failure of the sufficient real-part inequality alone would not imply a spectral zero.

## Coupling boundary reduction

Suppose, in addition, that the selected branch and \(a_0^{-1}\) are holomorphic on a neighborhood of a closed coupling disk. Each ratio \(\beta_j/a_0\) is then holomorphic there. Its real part is harmonic, so (5) need only be certified on the disk boundary. The minimum principle supplies the interior inequality with the same \(\delta\).

This additional hypothesis cannot be inferred from batch-41 open-disk stationary regularity. In particular, some stationary branches degenerate at \(\lambda=\pm1\). A boundary pole of \(\beta_j/a_0\) cannot simply be omitted from the minimum-principle argument. For the selected adjacent branch, either its boundary regularity must be proved, or the test must first be used on a compact subdisk or on the actual compact coupling path.

When coefficient-algebra matrices are used for a boundary certificate, their basis denominator factors must also be accounted for. Clearing an accessory-basis pole can create a false zero of a matrix determinant. Such a coordinate factor is distinct from a physical zero and cannot be removed without the corresponding algebraic identity.

## Frequency subdivision

One Bernstein cone for the full interval may be too restrictive even when the determinant is nonzero. The same test gives a finite hierarchy without increasing the polynomial degree.

For an interval \([a,b]\subset[0,1/4]\), put \(d=b-a\) and expand

\[
A(a+dx,\lambda)=\sum_{m=0}^{7}\widetilde a_m(\lambda)x^m,
\qquad
\widetilde a_m=d^m\sum_{r=m}^{7}\binom rm a^{r-m}a_r(\lambda).
\]

Its Bernstein coefficients are

\[
\beta_j^{[a,b]}=
\sum_{m=0}^{j}\frac{\binom jm}{\binom7m}\widetilde a_m.
\tag{9}
\]

If \(A(a,\lambda)\ne0\) is already known and

\[
\operatorname{Re}\frac{\beta_j^{[a,b]}(\lambda)}{A(a,\lambda)}
\ge\delta_{a,b}>0
\tag{10}
\]

holds uniformly on \(\mathcal K\), then the whole interval is zero-free and its right endpoint supplies a valid anchor for the next interval. Starting at \(a=0\) retains the already proved stationary anchor. This is an exact polynomial coefficient test on each interval, not a test at finitely many sampled frequencies.

On a fixed compact \(\mathcal K\), this hierarchy is complete in the following conditional sense: if \(A\) is already known to be nonzero throughout the compact product interval, sufficiently fine uniform subdivision makes every Bernstein coefficient uniformly close to the nonzero left endpoint value. Then (10) holds, for example with \(\delta_{a,b}=1/2\). This observation does not assume the desired conclusion during a proof; it explains why subdivision is a meaningful certificate search rather than a stronger conjecture about the spectrum.

## A bounded half-frequency norm

A separate, more direct intermediate target is available before any all-frequency norm is formed. Specialize (1) at the exact frequency

\[
s=1/4.
\]

Multiplication by \(A(1/4,\lambda)\) is a \(7\times7\) matrix in the complete stationary algebra. Its determinant is a single univariate algebraic norm in \(\lambda\). Because inversion permutes the full set of stationary words, the complete norm is even in \(\lambda\) after known scalar and coordinate factors are handled, so it can be organized in \(u=\lambda^2\).

A Cayley–Hurwitz or Schur–Cohn certificate for this one univariate polynomial has constant integer or rational matrices. It avoids symbolic dependence on \(s\) in a degree-forty-nine norm. A zero-free complete norm would prove the half-frequency block for every retained cell, hence for the adjacent cell. A failed all-branch norm test would still require branch attribution before drawing a conclusion about the selected physical word.

As in the stationary calculation, scalar clearing factors, accessorily introduced coordinate factors, and the nonzero multiplication-map determinant must be traced explicitly. This specialization does not discard either block of the doubled period: the stationary theorem handles its zero-frequency primitive block, and this norm would handle its primitive half-frequency block. Frequencies between them would remain the separate target of (5) or (10).
