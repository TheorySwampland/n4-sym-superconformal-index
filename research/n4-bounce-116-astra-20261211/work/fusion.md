# A small-radius bound from one vacuum three-point sum

A quadratic inequality propagates a coarse bound on the thermal exterior from one fixed radius to shrinking radii. The idea is to square an optimal one-point test by **thermal positivity**, then fuse the two copies by **vacuum OPE**. A fixed-separation vacuum sum and a single thermal norm replace a uniform growth hypothesis on all small balls. The resulting exponent depends on the vacuum sum. In particular this argument does not presume a power eight from stress-tensor exchange.

## Precise inputs

Use unit radial normalization of ordinary conformal primaries. Retain the identity and the real bosonic spatial-scalar components which can have a one-point function in the given invariant state. It suffices to retain R singlets. Use a basis closed under the adjoints of Euclidean time reflection, with the phases needed for physical Hermiticity. Write $d_a$ for the dimensions, $b_a$ for the expectation values at $\beta=1$, and
$$
 F_N(r)=\sum_a r^{2d_a}|b_a|^2,\qquad 0<r<1/2 .
$$
This is the norm **squared**, using radius rather than diameter. Finiteness is the usual exterior sewing assumption, as in [the local argument](local.md). The identity gives $F_N\ge1$ and positivity of the sum gives monotonicity. Descendants have zero one-point functions. With $a^*$ indicating the adjoint choice, define the collinear vacuum primary coefficients $C_{a^*bc}$ in the centered product at unit time separation. Thus at separation $t$ the coefficient of the primary $c$ is $C_{a^*bc}t^{d_c-d_a-d_b}$. Use the ordinary thermal OPE of these test fields for $0<t<1$, including the stated primaries and their expectation values. This requires the local sewing for the test fields as well as the current.

For $0<q<1$ define
$$
 T_N(q)=\sum_{a,b,c} q^{d_a+d_b+d_c}|C_{a^*bc}|^2 .
 \tag{1}
$$
In the sum one may retain a larger orthonormal basis of tensor components, paying only a stronger hypothesis. The actual proof can instead use the squared norm of the weighted tensor as a map on products of two unit coefficient vectors into $\ell^2_c$.

## Rank-preserving inequality

For $0<R_0<1/2$ and $0<R\le R_0$ one has
$$
 \boxed{\displaystyle
       F_N(qR)\le \sqrt{T_N(q) F_N(R)} .}
 \tag{2}
$$
The bound is useful for a single $q$ for which the vacuum input is finite.

**Proof.** For a finite family $\sum_a |v_a|^2\le1$ put $X=\sum_a v_a (qR)^{d_a}\mathcal O_a(0)$. Thermal positivity gives for $0<t<1$
$$
 |\langle X\rangle|^2
 \le \langle X^*(t)X(0)\rangle .
$$
In the canonical sphere prescription the positive form is the Hilbert–Schmidt norm squared of $Z^{-1/2}e^{-tH/2}X e^{-(1-t)H/2}$, and the vector for the identity has norm one. Equivalently use the connected two-point form, subtracting the expectation. This inequality passes to the indicated local flat limits. Take $t=\sqrt q R$. The thermal OPE gives
$$
 \langle X^*(t)X(0)\rangle
 =\sum_{a,b,c}\bar v_a v_b\,
 q^{(d_a+d_b+d_c)/2} C_{a^*bc}\, R^{d_c} b_c .
 \tag{3}
$$
Both insertions fit strictly inside the sphere of radius $R$. In particular no part of the OPE at a thermal-image singularity is being used. Cauchy–Schwarz gives the right side of (2), since $\sum_{a,b}|v_av_b|^2\le1$. The supremum of the squared left side over finite unit coefficient tests is $F_N(qR)$, proving the bound. No multiplicativity of one-point functions is needed.

Put $\alpha=\log 2/\log(1/q)$. For $q^{j+1}R_0<r\le q^jR_0$ iterate (2) $j$ times and use monotonicity. This gives
$$
 \boxed{\displaystyle
 \log F_N(r)\le \log T_N(q)+2(r/R_0)^\alpha\log F_N(R_0).}
 \tag{4}
$$
Indeed $2^{-j}\le 2(r/R_0)^\alpha$ and the constant term from the geometric series is at most $\log T_N(q)$, with $T_N(q)\ge1$. The estimate holds also when using the product-vector norm in (1), which is at least one by the vacuum term.

## Relation to a sewn vacuum amplitude

There is a geometric way to supply (1). In the notation of [Jia, (10)](https://arxiv.org/html/2611.34922v1), consider the sum of squares of vacuum three-point functions of modularly rotated fields at the three angles $0,2\pi/3,4\pi/3$, weighted by $\xi^{d_a+d_b+d_c}$. The centers are mapped to the time coordinates $0,\sqrt3,-\sqrt3$ up to orientation. The local conformal scales are $1,4,4$, since the map on the time axis at the center gives $\tan(\theta/2)$ with derivative $\sec^2(\theta/2)$. The pair distances are $\sqrt3,\sqrt3,2\sqrt3$. For example the primary at zero contributes the factor $(2\sqrt3/3)^{d_a}$ after reducing the three-point function to separation one with the third field at infinity. The other two have the same factor by their local scales. Orthogonal tensor rotations can be absorbed in a full component sum. Thus the primary part of the squared sum dominates (1) for $q=4\xi/3$.

This interpretation only uses the positive state sum. If the sandwiched Rényi sewing of that paper is available, its order-three exponential $e^{2\widetilde I_3}$ gives such an upper bound. There is no implication from the order-two sphere partition function alone. In particular the finite-separation divergence of the full order-three sum at $\xi\ge \tan^2(\pi/6)$ in that paper precludes taking $q$ arbitrarily close to one by this method. No higher-order type-III identity is assumed in (2).

## Application to the moving cutoff

Suppose at a fixed coupling, along the same sequence of ranks,

* $\log F_N(R_0)\le C_\lambda N^2$ at one fixed $R_0<1/2$,
* $T_N(q)\le C_\lambda N^p$ at some fixed $0<q<1$.

Then (4) and [the unfiltered vacuum bound](evaluation.md#an-unfiltered-current-bound) give the input [for the finite-window theorem](cutoff.md#scale-of-the-cutoff) with exponent $\alpha=\log 2/\log(1/q)$. In detail, take $V_N(r_*,\varphi)$ as in [the vacuum calculation](diagonal.md#a-polynomially-weighted-bound-for-the-vacuum-curl-pair). By Cauchy–Schwarz, for $u=2r_* r\,\kappa$ and $0<\kappa<1$,
$$
 \begin{aligned}
  \sum_{\Delta,m}u^\Delta|c_N(\Delta,m)|
  &\le
  \left(\sum_{a,m}(2r_*)^{2d_a}\|F_{a,N,m}\|^2\right)^{1/2}
  \left(\sum_a C(1+d_a)\kappa^{2d_a} r^{2d_a}|b_a|^2\right)^{1/2} \\
  &\le C_\kappa
     \left(\int\|V_N(r_*,\varphi)\|^2\,\frac{d\varphi}{2\pi}\right)^{1/2}
           F_N(r)^{1/2}.
 \end{aligned}
$$
Group the thermal coefficients within each spin multiplet if using vector notation. The multiplicity of $m$ for each primary is at most $C(1+d_a)$. If one uses only a singlet and scalar contraction of the three-point tensor, $F_N$ needs just that same thermal subspace. This step controls the **ordinary** tail including the even powers, so [the sine-weighted estimate](diagonal.md) alone is insufficient here.

These fixed-geometry bounds would reduce the residual task to the finite window $U_N/N^{2/(1+\alpha)}\to\infty$. Fixed-order planar factorization does not by itself prove the vacuum sum bound through all energies, or the thermal bound on a sewn manifold of fixed modulus. The rank-uniform hypotheses and the moving-window estimate are still unproved in the specified SYM theory.
