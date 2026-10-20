# Uniform factorial at a balanced scalar root

Date: 2026-10-20. A finite scalar vacuum factor has an explicit asymptotic uniformly over every retained rank between zero and \(N\), including every residue class at a fixed root of unity. Its regulator cost is subquadratic even when the rank deficit is proportional to \(N\). Ratios give the phase and magnitude of every falling-factorial weight in the scalar source expansion. This extends the five-block calculation in [finite-beta-conditional-block.md](finite-beta-conditional-block.md) to all residue classes; it does not estimate the signed source coefficients that those weights multiply.

The derivation is elementary and awaits independent review. No limit is taken at the exact scalar pole before the balanced regulator is inserted.

## Uniform finite product

Fix a primitive \(d\)-th root \(\zeta=e^{2\pi i a/d}\), where \(d\ge2\), \(1\le a<d\), and \(\gcd(a,d)=1\). Fix \(\beta>0\), and put

$$
\delta_N=\frac{\beta}{N^2},\qquad q_N=\zeta e^{-\delta_N}.
$$

For any integer \(0\le M\le N\), write \(M=dj+r\), \(0\le r<d\), and define

$$
C_r=\prod_{s=1}^r(1-\zeta^s),\qquad C_0=1.
$$

Then, uniformly in this whole range of \(M\),

$$
\boxed{
(q_N;q_N)_M
=C_r\left(\frac{d^2\beta}{N^2}\right)^j j!\,
\exp\left(-\frac{\beta M^2}{4N^2}\right)
\left[1+O_{d,\beta}\left(\frac1N\right)\right].
}
\tag{1}
$$

In particular, the phase of the quotient by \(C_r\) is \(O_{d,\beta}(N^{-1})\). The error is relative, including at \(M\) proportional to \(N\). At \(M=0\) the identity is exact.

For a more detailed uniform expression, set

$$
b_s=\frac{\zeta^s}{1-\zeta^s},\qquad
\Phi_r=\operatorname{Im}\left(\sum_{s=1}^{d-1}s b_s+
d\sum_{s=1}^r b_s\right),\qquad
\Psi_r=\operatorname{Im}\sum_{s=1}^r s b_s.
$$

One has

$$
\boxed{
\frac{(q_N;q_N)_M}
{C_r(d^2\beta/N^2)^j j!}
=
\exp\left[
-\frac{\beta M(M+1)}{4N^2}
+\frac{i\beta}{N^2}(j\Phi_r+\Psi_r)
+O_{d,\beta}\left(\frac{M^3}{N^4}\right)
\right].
}
\tag{2}
$$

The logarithm in (2) is the continuous logarithm of a quotient tending to one when the positive regulator tends to zero at fixed \(M\). Thus no branch of \(\log C_r\) is needed.

## Proof

At a resonant index \(n=dk\),

$$
\log\frac{1-e^{-\delta n}}{\delta n}
=-\frac{\delta n}{2}+O(\delta^2n^2).
\tag{3}
$$

At a nonresonant index \(n\equiv s\pmod d\),

$$
\log\frac{1-\zeta^s e^{-\delta n}}{1-\zeta^s}
=\delta n b_s+O_d(\delta^2n^2).
\tag{4}
$$

These estimates are uniform for \(0\le\delta n\le\beta/N\), once \(N\) is sufficiently large. The resonant leading factors multiply to \((d\delta)^j j!\). Each complete nonresonant block contributes

$$
\prod_{s=1}^{d-1}(1-\zeta^s)=d,
$$

and the last partial block contributes \(C_r\). The complete leading product is therefore \(C_r(d^2\delta)^j j!\).

Every nonresonant \(b_s\) has real part \(-1/2\), and

$$
\sum_{s=1}^{d-1}b_s=-\frac{d-1}{2}.
\tag{5}
$$

The real part of the sum of all linear terms in (3)–(4) is consequently exactly

$$
-\frac{\delta}{2}\sum_{n=1}^M n
=-\frac{\delta M(M+1)}4.
\tag{6}
$$

For the imaginary part, the \(j\) complete nonresonant blocks give

$$
\operatorname{Im}
\sum_{k=0}^{j-1}\sum_{s=1}^{d-1}(dk+s)b_s
=j\,\operatorname{Im}\sum_{s=1}^{d-1}s b_s,
$$

because (5) is real. The partial block gives

$$
\operatorname{Im}\sum_{s=1}^r(dj+s)b_s
=dj\,\operatorname{Im}\sum_{s=1}^r b_s+
\operatorname{Im}\sum_{s=1}^r s b_s.
$$

Their sum is \(j\Phi_r+\Psi_r\). The Taylor remainder is

$$
O_d\left(\delta^2\sum_{n=1}^M n^2\right)
=O_d(\delta^2M^3).
$$

Substitution of \(\delta=\beta/N^2\) proves (2). The difference between its exponent and \(-\beta M^2/(4N^2)\) is

$$
O_{d,\beta}\left(\frac{M}{N^2}+\frac{M^3}{N^4}\right)
=O_{d,\beta}(N^{-1}),
$$

which proves (1). This also explains why the finite damping is independent of the residue class at leading order, while its phase remains in \(C_r\).

## Arbitrary rank deficit

Let \(N=dK+r_N\), let \(0\le D\le N\), and put \(N-D=dJ+r_-\), where \(0\le r_N,r_-<d\). Divide the two uniform products in (1):

$$
\boxed{
\frac{(q_N;q_N)_N}{(q_N;q_N)_{N-D}}
=
\frac{C_{r_N}}{C_{r_-}}
\left(\frac{d^2\beta}{N^2}\right)^{K-J}
\frac{K!}{J!}
\exp\left[-\frac{\beta}{4}
\left(1-\left(1-\frac DN\right)^2\right)\right]
\left[1+O_{d,\beta}(N^{-1})\right].
}
\tag{7}
$$

The relative error is uniform for all deficits, including \(D=N\). The normalization \((1-q_N)^{-D}\) can be replaced by \((1-\zeta)^{-D}\) with a further relative \(O_{d,\beta}(N^{-1})\) error. Therefore the \(q\)-falling factorial

$$
[N]_{q_N}^{\underline D}
=\frac{(q_N;q_N)_N}
{(q_N;q_N)_{N-D}(1-q_N)^D}
$$

has the same explicit formula with the additional factor \((1-\zeta)^{-D}\). No assumption that \(d\) divides \(N\) or \(D\) is needed.

For \(D=d\ell\), the two residues agree, and (7) simplifies to

$$
\boxed{
[N]_{q_N}^{\underline{d\ell}}
=
\chi_\zeta^\ell
\left(\frac{d^2\beta}{N^2|1-\zeta|^d}\right)^\ell
(K)_\ell
\exp\left[-\frac{\beta\rho(2-\rho)}4\right]
\left[1+O_{d,\beta}(N^{-1})\right],
\quad
\rho=\frac{d\ell}{N},
}
\tag{8}
$$

where \((K)_\ell=K!/(K-\ell)!\) and

$$
\chi_\zeta=
\left(\frac{1-\zeta}{|1-\zeta|}\right)^{-d}
=\exp\left[i\pi\left(\frac d2-a\right)\right].
\tag{9}
$$

For \(\zeta=e^{2\pi i/5}\), this phase is \(-i\). Thus every complete five-length block has phase \((-i)^\ell\) up to a uniform relative \(O(N^{-1})\) correction, through the last admissible block and for every residue class of \(N\).

The uniform statement is termwise. Replacing all weights in a signed sum by (8) controls the error by \(O(N^{-1})\) times the corresponding sum of absolute weighted source terms. It does not give a relative approximation to a sum that may undergo exponential cancellation.

## Pressure scale

At \(M=N\), (1) gives

$$
\log |(q_N;q_N)_N|
=K\log\left(\frac{d^2\beta}{N^2}\right)+\log K!
+\log|C_{r_N}|-\frac\beta4+O_{d,\beta}(N^{-1}).
\tag{10}
$$

In particular,

$$
\log |(q_N;q_N)_N|
=-\frac Nd\log N+
\frac Nd\bigl(\log(d\beta)-1\bigr)
+O_{d,\beta}(\log N).
\tag{11}
$$

This proves zero quadratic pressure for the exact scalar normalization through all integer ranks, with its leading subquadratic cost displayed.

More generally, let \(D_N/N\to\rho\in[0,1]\). Equation (7), Stirling's formula, and the bounded residue factors imply

$$
\log\left|[N]_{q_N}^{\underline{D_N}}\right|
=-\frac{D_N}{d}\log N+O_{d,\beta}(N+\log N).
\tag{12}
$$

The error in (12) is uniform over all \(0\le D_N\le N\); it includes the bounded fractional mismatch between \(D_N/d\) and \(K-J\). Consequently

$$
\sup_{0\le D\le N}\frac1{N^2}
\left|\log\left|[N]_{q_N}^{\underline D}\right|\right|
\longrightarrow0.
\tag{13}
$$

Thus macroscopic retained-length sectors are not suppressed on the entropy scale by their falling-factorial weights. A quadratic rate in the completed conditional integral must come from the source-dependent sector function and its signed summation. Conversely, the subquadratic weights alone supply no lower bound for that sum.

## Exponentially fine regulator

The same proof makes the regulator restriction precise. Let now \(q_N=\zeta e^{-\delta_N}\), with \(\delta_N>0\) and \(N\delta_N\to0\), without imposing the balanced value. At \(M=N=dK+r_N\), equations (3)–(6) give

$$
\log |(q_N;q_N)_N|
=K\log(d^2\delta_N)+\log K!+\log|C_{r_N}|
-\frac{\delta_N N(N+1)}4
+O_d(\delta_N^2N^3).
\tag{14}
$$

Consequently, if

$$
\frac{-\log\delta_N}{N}\longrightarrow\kappa
\quad\text{in }[0,\infty],
$$

then through all integer ranks

$$
\boxed{
\frac1{N^2}\log |(q_N;q_N)_N|
\longrightarrow-\frac{\kappa}{d}.
}
\tag{15}
$$

For \(\kappa=+\infty\), the right side is \(-\infty\). Indeed the factorial and fixed residue factors cost \(O(N\log N)\); the damping term divided by \(N^2\) tends to zero; and the normalized remainder is \(O(\delta_N^2N)=o(1)\). The difference between \(K/N\) and \(1/d\) does not change the finite limit, or the conclusion of divergence when \(\kappa=+\infty\).

Thus the scalar vacuum has zero quadratic rate for the balanced regulator and for every approach satisfying both \(N\delta_N\to0\) and \(\log(1/\delta_N)=o(N)\). At the exponentially fine scale \(\delta_N=e^{-\kappa N+o(N)}\), its inverse alone contributes the positive rate \(\kappa/d\). This gives the exact normalization effect behind the earlier restriction in [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md). It is not a statement that the full index acquires that rate: the normalized numerator may have its own cancellation, and changing the regulator can change that cancellation as well.
