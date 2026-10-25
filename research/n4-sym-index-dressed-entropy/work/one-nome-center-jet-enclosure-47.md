# Center jet enclosure and its unfinished numerical witness

Date: 2026-10-25. An efficient finite Taylor-matrix construction was derived to extend the all-shape center estimate along the constant phase $\psi=\arctan(2/3)$. Its single numerical witness for the interval $0\le r\le0.05$ did **not** finish: the interval-to-float input check failed before an operator enclosure was produced. The batch was then stopped at its resource boundary, without repair or rerun. No enlarged numerical interval is certified here.

The entry was reread in full at baseline `6ef4c95`. The unsuccessful witness is retained as [one-nome-origin-operator-witness-47.py](one-nome-origin-operator-witness-47.py). There is no successful output JSON for this script, and no computational process remains running. No report edit or commit was made.

## Exact Taylor recurrence

Let $\mathsf K(c)$ denote the full normalized complex quadratic operator, including mode one before imposing the centered condition. On the Dirichlet basis, define the skew-symmetric Jacobi operator

$$
\mathsf A_{k,k+1}=\sqrt{k(k+1)},\qquad
\mathsf A_{k+1,k}=-\sqrt{k(k+1)}.
\tag{1}
$$

The Möbius flow $M_c(w)=(w+c)/(1+cw)$ has additive parameter $\operatorname{arctanh}c$. Its composition action gives the entrywise identity

$$
\boxed{(1-c^2)\mathsf K'(c)=[\mathsf A,\mathsf K(c)].}
\tag{2}
$$

The identity is used on the nested physical-factor domain from [batch 45](one-nome-global-center-transport-45.md). It does not assert that the nonreal unweighted composition operator is bounded. The complete physical quadratic kernel is bounded there, and its entries and finite compressions are analytic.

Write $\mathsf K(c_0+h)=\sum_{n\ge0}\mathsf K_nh^n$. Then

$$
\boxed{
\mathsf K_{n+1}
=\frac{[\mathsf A,\mathsf K_n]+2c_0n\mathsf K_n+(n-1)\mathsf K_{n-1}}
{(1-c_0^2)(n+1)},
\qquad \mathsf K_{-1}=0.
}
\tag{3}
$$

Each commutator uses only neighboring rows and columns. Thus a finite initial matrix with $d$ additional modes determines exactly the retained Taylor coefficients through degree $d$, apart from the explicitly enclosed initial arithmetic error. The missing mode-one boundary must not be imposed before taking these commutators: the centered operator is obtained only after the full coefficients have been formed.

For $c=re^{i\psi}$, $c_0=r_0e^{i\psi}$, the real Hermitian Taylor coefficients are

$$
\mathsf H_n=\operatorname{Re}(e^{in\psi}\mathsf K_n).
$$

A finite spectral bound therefore controls the variation of a retained real matrix by $\sum_{n=1}^d\|\mathsf H_n\||r-r_0|^n$. If the analytic operator is bounded by $M$ on $|c-c_0|\le R$, its remaining finite-compression Taylor series is bounded by

$$
M\frac{(\delta/R)^{d+1}}{1-\delta/R},\qquad |r-r_0|\le\delta<R.
\tag{4}
$$

This replaces many separate coefficient solves by one matrix and a short banded recurrence.

## Uniform physical-factor tail

The full-mode remainder still has to be controlled independently of (3). For a physical factor $A$, retain the notation of [batch 46](one-nome-all-shape-center-shell-46.md):

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2},\qquad
T_A(u)=-d_A+\frac{t_Au}{1+d_Au}.
$$

On $|c|\le R_c$, the explicit bounds

$$
|d_A|\le d_*:=\frac{R_c|1-A|}{1-|A|R_c^2},\qquad
|t_A|\le t_*:=\frac{|A|(1+R_c^2)^2}{(1-|A|R_c^2)^2}
\tag{5}
$$

imply, when $d_*<1$,

$$
R_A\le\frac{t_*}{1-d_*^2},\qquad
q_A\le d_*+\frac{t_*}{1-d_*}.
\tag{6}
$$

The actual factor phase remains in $|1-A|$. Replacing it by $1+|A|$ can lose the needed contraction for the leading vector factor even at small center radius.

Whenever the upper outer radius in (6) is below one, the Dirichlet column-area argument gives the uniform full-compression error

$$
\|\mathsf D_A-P_J\mathsf D_AP_J\|
\le2\min\left\{
\frac{q_A^{J+1}}{\sqrt{1-q_A^2}},
\frac{R_Aq_A^J\sqrt{J+1-Jq_A^2}}{1-q_A^2}
\right\}.
\tag{7}
$$

Small omitted physical factors retain their $O(|A|)$ operator bound and can be summed geometrically. Thus a successful Taylor witness would combine the finite matrix variation, (4), (7), and the complete omitted-factor sum. A finite principal eigenvalue alone would not suffice.

## Attempt and stopping point

The single attempted witness used the center

$$
c_0=\frac1{40}\frac{3+2i}{\sqrt{13}},
\qquad r_0=0.025,
$$

with retained mode order $128$, six additional modes, and a sixth-degree Taylor jet. Its intended real interval was $[0,0.05]$. The physical factor truncations and explicit infinite tails followed batch 46; no particle-rank scan or radial grid was run.

The process exited with an `AssertionError` at

```python
assert maximum_input_relative_error < 4e-15
```

The smaller center makes some high powers used in the coefficient formula extremely small. The existing input conversion check requires a uniform *relative* error, which is unsuitable when such powers approach subnormal floating-point scale. The assertion correctly prevented these inputs from being used without their requested enclosure. This is a limitation of the attempted numerical representation; it is not evidence that the operator or the desired interval bound fails.

No operator upper bound, Taylor-variation number, or enlarged pressure interval was obtained from this run. An absolute-error treatment of tiny coefficients would require a new calculation; it was not undertaken after the stop instruction.

## Established scope

The independent [origin analysis](one-nome-origin-all-shape-bound-47.md) supplies the unconditional interval $0\le r\le1/770$ at this constant phase. The previously certified batch-46 shell remains available on its explicitly patched cycle. This unfinished witness does not join those regions or extend the origin estimate to $0.05$.

The reusable result of this branch is the exact banded Taylor construction (3), together with the uniform physical-factor bounds (5)--(7) and the documented failure mode of the attempted coefficient conversion. The broader connected interval remains unresolved.
