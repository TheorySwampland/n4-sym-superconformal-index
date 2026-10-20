# Coboundary Darboux correction and a canonical zero

Date: 2026-10-20. A meromorphic insertion $A(v)/A(Rv)$ in the positive scalar gas has an exact operator gauge formula. Poles of $A$ between the circles of radii $R$ and $1$ produce explicit finite-rank commutation defects. For rational $A$, the complete correction to the vacuum Fermi operator is finite rank, so dense captures can be represented by a finite determinant without a small-activity expansion.

An elementary mixed primitive admits a stronger closed formula. Its insertion changes one Fermi level, and the canonical expectation is exactly $R^M+(1-R^M)\lambda_*$. On one separated side this is uniformly $1+O(N^{-1})$ even without a fixed collar. After a primitive zero enters the annulus, the same formula gives an exact canonical zero from cancellation of two occupancy sectors. Thus a universal zero-free theorem for arbitrary dense coboundary insertions is false.

The zero constructed here is a general primitive counterexample. It is not asserted to occur in the physical primitive of [finite-beta-mixed-five-string-cloud.md](finite-beta-mixed-five-string-cloud.md). The existing separated-cloud theorem is used without rechecking it. These new deductions have not received an independent review.

## Canonical normalization

Let $0<R<1$, and let $\mathbb E_{M,R}$ be the normalized positive scalar measure of [finite-beta-five-string-quotient.md](finite-beta-five-string-quotient.md). Define

$$
f_A(v)=\frac{A(v)}{A(Rv)},\qquad
\mathscr E_M[A]
=\mathbb E_{M,R}\prod_{j=1}^M f_A(v_j).
\tag{1}
$$

Assume the insertion has no pole on the unit circle. For the operator formulation below, initially assume that $A$ itself has no zero or pole on either boundary circle; formulas can subsequently be continued wherever the insertion remains defined.

On the nonnegative Hardy basis, use

$$
T(a)_{ij}=a_{i-j},\qquad
H(a)_{ij}=a_{i+j+1},\qquad
\widetilde a(v)=a(v^{-1}),
\qquad
D e_j=R^je_j.
\tag{2}
$$

The scalar Cauchy determinant gives

$$
\Xi_A(s)=\det(1+sT(f_A)D),
$$
$$
\boxed{
\mathscr E_M[A]
=(R;R)_M R^{-M(M-1)/2}[s^M]\Xi_A(s).
}
\tag{3}
$$

In particular, $\Xi_1(s)=(-s;R)_\infty$. The operator $T(f_A)D$ is trace class because $f_A$ is bounded on the circle. Interchanging $D$ and $T(f_A)$ leaves its Fredholm determinant unchanged.

## Annular commutation defect

Write

$$
A(v)=v^\nu a(v),
\qquad
\nu=\operatorname{wind}_{|v|=1}A,
\qquad
\operatorname{wind}a=0.
\tag{4}
$$

The scalar symbol $a$ is nonzero on the unit circle. Splitting a local Laurent logarithm of $a$ into positive and negative Fourier parts gives a bounded invertible Toeplitz operator

$$
G=T(a).
$$

Set $a_R(v)=a(Rv)$ and $f_0=a/a_R$. If $a$ is meromorphic in a neighborhood of the closed annulus $R\le|v|\le1$, its Fourier coefficients satisfy

$$
(a_R)_k
=R^k\left(
a_k-
\sum_{R<|p|<1}
\operatorname{Res}_{u=p}
a(u)u^{-k-1}
\right).
\tag{5}
$$

Indeed, after the change of variable $u=Rv$, the coefficient integral for $a_R$ lies on the inner circle. Moving it to the outer circle gives precisely the displayed residues. Therefore

$$
\boxed{
E:=DT(a)-T(a_R)D,\qquad
E_{ij}
=R^i
\sum_{R<|p|<1}
\operatorname{Res}_{u=p}
a(u)u^{j-i-1}.
}
\tag{6}
$$

A simple pole of residue $\gamma$ at $p$ contributes

$$
E^{(p)}_{ij}
=\frac{\gamma}{p}
\left(\frac Rp\right)^i p^j.
\tag{7}
$$

This is rank one, with both geometric vectors in $\ell^2$ because $R<|p|<1$. A pole of order $r$ contributes rank at most $r$, obtained from the corresponding finite derivative formula. Thus $E$ is finite rank whenever there are finitely many annular poles. The size of its entries need not be small when a pole approaches a boundary.

Zeros of $a$ in the annulus do not enter (6), because they do not obstruct the coefficient contour deformation. They still affect $f_0$, and hence the correction in the next section. This distinguishes primitive zeros from primitive poles without dropping either kind of insertion singularity.

## Exact finite-rank gauge

The Toeplitz multiplication identity is

$$
T(b)T(c)=T(bc)-H(b)H(\widetilde c).
\tag{8}
$$

Using (6), followed by (8), gives

$$
T(f_0)DG
=T(f_0)\bigl[T(a_R)D+E\bigr]
=GD-H(f_0)H(\widetilde a_R)D+T(f_0)E.
$$

Consequently

$$
\boxed{
G^{-1}T(f_A)DG
=R^{-\nu}(D+F),
}
$$
$$
\boxed{
F=G^{-1}
\left[
T(f_0)E-H(f_0)H(\widetilde a_R)D
\right].
}
\tag{9}
$$

The annular residue and the Hardy boundary term are separate pieces of the exact correction. Omitting $E$ when a primitive pole lies in the annulus would give an incorrect similarity formula.

For rational $A$, the Hankel operators of its rational symbols have finite rank, as follows directly by expanding each partial fraction into geometric sequences and their derivatives. Hence $F$ is finite rank. Factor it as $F=UW$, where $U:\mathbb C^r\to H^2$ and $W:H^2\to\mathbb C^r$. With $z=sR^{-\nu}$, the determinant lemma gives

$$
\boxed{
\Xi_A(s)
=(-z;R)_\infty
\det_{\mathbb C^r}
\left[
I_r+zW(I+zD)^{-1}U
\right].
}
\tag{10}
$$

Initially (10) is written away from the vacuum zeros; the product extends to the entire Fredholm determinant. Its finite matrix entries can contain convergent $R$-resolvent sums. Finite rank does not imply that the correction is small or that it is always a finite polynomial in $s$.

This formula sums the dense interacting cloud before canonical coefficient extraction. Its residue data are the operator counterpart of the adjacent capture chains in [finite-beta-five-string-capture-algebra.md](finite-beta-five-string-capture-algebra.md).

## An exactly solvable mixed primitive

Consider

$$
A(v)=(1-av)(1-b/v),
\qquad
|aR|<1,\qquad |b|<R,
\qquad \xi=ab.
\tag{11}
$$

The insertion poles stay off the unit circle throughout this domain, and $|\xi|<1$. The exact answer is

$$
\boxed{
\Xi_A(s)
=(1+s\lambda_*)(-sR;R)_\infty,
\qquad
\lambda_*=\frac{R-\xi}{R(1-\xi)}.
}
\tag{12}
$$

Here is a direct Darboux derivation. First restrict to $|a|<1$. Then $A$ has winding zero,

$$
G=T(A)=(I-bS^*)(I-aS)
$$

is invertible, and $E=0$ because the only primitive pole is at the origin. Since $A_R$ has only one negative Fourier coefficient,

$$
H(\widetilde A_R)
=-\frac bR\,|e_0\rangle\langle e_0|,
$$

the correction in (9) has only its first column nonzero. Expanding the rational symbol gives, for $k\ge1$,

$$
[v^k]f_A
=-\frac{1-R}{R}
\frac{1-\xi R}{1-\xi}(aR)^k.
\tag{13}
$$

Applying the two geometric inverse factors in $G^{-1}$ then yields

$$
F_{i0}
=-\frac{\xi}{R(1-\xi)}
a^i(1-R^{i+1}),
\qquad
F_{ij}=0\quad(j\ge1).
\tag{14}
$$

Thus $D+F$ is block triangular, with first diagonal entry
$1+F_{00}=\lambda_*$ and remaining diagonal entries $R,R^2,\ldots$. This proves (12) for $|a|<1$. Both sides are holomorphic in $a$ throughout $|aR|<1$ at fixed $|b|<R$: the rational symbol is bounded on the circle locally uniformly in that domain. Analytic continuation proves (12) on all of (11). The first-column formula (14) itself is only used in its bounded-operator domain $|a|<1$.

Extracting the canonical coefficient gives

$$
\boxed{
\mathscr E_M[A]
=R^M+(1-R^M)\lambda_*
=1-\frac{\xi(1-R)(1-R^M)}{R(1-\xi)}.
}
\tag{15}
$$

This is a two-sector formula: either the modified Fermi level is unoccupied, giving $R^M$, or it is occupied, giving $(1-R^M)\lambda_*$. No cloud-particle independence has been assumed.

## Uniform side and exact zero

On the stronger side $|a|<1$, $|b|<R$, one has $|\xi|<R$ and

$$
|\lambda_*-1|
=\frac{(1-R)|\xi|}{R|1-\xi|}
\le1.
$$

In fact $\operatorname{Re}\lambda_*>0$: the map
$\lambda_*=(R-\xi)/[R(1-\xi)]$ sends $|\xi|<R$ to the disk with center and radius $1/(1+R)$. Hence

$$
\boxed{
|\mathscr E_M[A]-1|\le1-R^M,
\qquad
\operatorname{Re}\mathscr E_M[A]\ge R^M>0.
}
\tag{16}
$$

At $R=e^{-5\beta/N^2}$ and $M\le N/5$, the error in (16) is at most $\beta/N$. This bound does not require a fixed distance of $a$ or $b/R$ from the unit circle.

The extension in (11) also permits $\xi$ to lie between $R$ and $1$. For any $M\ge1$, choose

$$
\boxed{
\xi_*=
\frac{R}{R+(1-R)(1-R^M)}
\in(R,1).
}
\tag{17}
$$

Then

$$
\lambda_*=-\frac{R^M}{1-R^M},
\qquad
\boxed{\mathscr E_M[A]=0.}
\tag{18}
$$

An explicit admissible choice is

$$
a=\frac{\sqrt{\xi_*}}R,\qquad
b=R\sqrt{\xi_*}.
\tag{19}
$$

It satisfies $|aR|<1$ and $|b|<R$, so the original unit-circle integral is well defined. The primitive zeros are

$$
v_+=R/\sqrt{\xi_*}>R,
\qquad
v_-=R\sqrt{\xi_*}<R.
\tag{20}
$$

Both are below radius one. They straddle the inner circle, while the two shifted insertion poles lie at $\xi_*^{-1/2}$ and $\xi_*^{1/2}$, on opposite sides of the unit circle. Thus (18) is an actual cancellation at a nonsingular parameter value, not evaluation on a pole.

The scale of the pinch is explicit:

$$
1-\xi_*
=\frac{(1-R)(1-R^M)}
{R+(1-R)(1-R^M)}.
\tag{21}
$$

If $R=e^{-5\beta/N^2}$ and $M$ is proportional to $N$, then $1-\xi_*=\Theta(N^{-3})$. The modified level in (18) is negative and of order $N$; its occupied and unoccupied canonical contributions cancel exactly. A winding factor alone would miss this mechanism.

## Physical scope and background

The mixed-cloud physical primitive is

$$
A_{\delta,J}(x)
=\frac{1-x}{1-t^{-1}x}
\frac{H_{\delta,J}(x)}{H_{\delta,J}(t/x)},
$$

and the core inserts the product over $x=v/z_j$, with an additional known factor $R^{-1}$ per core-cloud pair. These are the exact full-source primitives of the existing mixed-cloud theorem. No freedom to choose their divisors independently is claimed. In particular, (17)--(20) do not prove that a physical core configuration realizes this zero.

The operator formula (9) applies to that full meromorphic primitive whenever the two boundary circles avoid its divisors. Its annular pole term is still finite rank on a fixed compact annulus. Its remaining Hankel term need not be finite rank, because the physical primitive is an infinite product.

A rational contact factor can also be isolated without deleting the remaining one-body source. To make this precise, let $C(v)=v^\nu c(v)$ be rational with $\operatorname{wind}c=0$, let $\phi_0$ be the retained background symbol, and put

$$
K_0=T(\phi_0)D,\qquad
\phi=\frac{c}{c_R}\phi_0,\qquad
G_c=T(c).
$$

The same two multiplication identities give

$$
G_c^{-1}T\left(\frac{C}{C_R}\phi_0\right)DG_c
=R^{-\nu}(K_0+F_{C,\phi_0}),
$$
$$
F_{C,\phi_0}
=G_c^{-1}
\left\{
\left[
H(c)H(\widetilde\phi_0)
-H(\phi)H(\widetilde c_R)
\right]D
+T(\phi)E_c
\right\}.
\tag{22}
$$

Here $E_c$ is (6) for $c$. The correction is finite rank even when $\phi_0$ is not rational, because each displayed term has a rational finite-rank factor. A finite determinant relative to $I+sR^{-\nu}K_0$ follows wherever that inverse exists. It retains the full core-induced one-body background, but does not give a uniform resolvent bound.

The cloud's internal physical higher-mode source is a separate two-body factor, already estimated on the separated positive cloud in the existing theorem. Equation (22) does not silently absorb that factor into a deterministic one-body symbol, nor pass a relative estimate through a zero such as (18).

The exact formulas therefore provide two concrete outcomes. Dense rational captures have a finite-dimensional signed description, including annular residues. They can preserve a near-vacuum canonical value in one chamber and cancel it completely in another. Applying the mechanism to the actual physical contact divisor requires its specific locations, multiplicities, and contour incidence; a generic positivity or winding argument is insufficient.
