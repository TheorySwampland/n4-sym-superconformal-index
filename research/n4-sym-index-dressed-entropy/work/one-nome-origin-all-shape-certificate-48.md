# A certified full-shape interval through radius one twentieth

Date: 2026-10-27. Batch 48, baseline `410cdb5`. The repaired operator witness proves, at the unchanged physical source $\theta=13/10$,

$$
\boxed{
\mathsf H(re^{i\phi})\le\frac7{20}I,
\qquad \phi=\arctan(2/3),\qquad 0\le r\le\frac1{20}.
}
\tag{1}
$$

The computed upper enclosure is below $0.340670$. It includes every centered Fourier mode, both complex components of its moment, and all physical source factors. Combined with the scalar and linear bounds already proved in [batch 47](one-nome-origin-all-shape-bound-47.md), it yields

$$
\boxed{
\mathscr E_{re^{i\phi}}(\rho)\le-\frac{18}{5}r^2
\quad\text{for every centered shape and }0\le r\le1/20.
}
\tag{2}
$$

This is a complete interval enclosure from one Taylor matrix witness, not a collection of sampled radii. The actual centered-shape integral obeys

$$
\boxed{
\int|\Phi(re^{i\phi},re^{i\phi};w)|\,d\sigma_N(w)
\le C N^4e^{-(18/5)N^2r^2},\qquad N\ge3,
}
\tag{3}
$$

uniformly on the same interval. Every fixed annulus inside it is exponentially suppressed on the complete transported cycle.

The entry was reread in full. The computation is saved as [one-nome-origin-operator-certificate-48.py](one-nome-origin-operator-certificate-48.py), with [its certificate output](one-nome-origin-operator-certificate-48.json). It used one numerical thread and small dense matrices, without a radial sweep or particle-rank scan. The worker exited successfully. The batch-47 files were not overwritten; no report edit or commit was made. The new certificate and its numerical error model await separate review.

## Targeted repair of the failed witness

The [batch-47 attempt](one-nome-center-jet-enclosure-47.md) stopped when a uniformly relative input-conversion bound reached very small Taylor powers. Its analytic recurrence and factor-tail construction did not fail.

The batch-48 script retains that construction and changes how tiny powers are enclosed. A power whose interval upper modulus is at most

$$
\eta=10^{-200}
$$

is replaced by zero with an explicit absolute error allowance. Retained powers still satisfy the checked relative input bound. The completed run discards $141$ powers this way; the largest relative input enclosure for any retained power is below $2.23\times10^{-16}$.

Here is a conservative bound for this repair. In the exact finite factor formula

$$
\mathsf D_A=V\operatorname{diag}(t_A^n/n)V^{\mathsf T},\qquad
V_{kn}=\sqrt{k}\binom{k-1}{n-1}(-d_A)^{k-n},
$$

the script checks $|d_A|<1$ and $|t_A|<1$. At matrix order $K=134$, every $V$ entry is bounded by

$$
C_V=\sqrt K\,2^{K-1}.
$$

Discarding a tiny power changes a $V$ entry by at most $C_V\eta$ and a diagonal weight by at most $\eta$. Thus the complete matrix perturbation is bounded by

$$
4K^2C_V^2\eta<1.15\times10^{-113}.
\tag{4}
$$

The script also allows for subnormal intermediate operations, including an intermediate product that is later multiplied by another coefficient. With $u_{\min}$ the smallest normal binary64 number, the deliberately loose bound

$$
10^3K^4C_V^2u_{\min}<1.15\times10^{-214}
\tag{5}
$$

covers those operations. Each physical factor is charged the much larger absolute allowance $10^{-100}$, multiplied by its physical multiplicity. No relative-error assertion is applied to a discarded tiny value. The full absolute allowance is propagated through the Taylor recurrence together with the ordinary arithmetic error.

Normal-range matrix arithmetic uses the explicit componentwise forward-error bounds inherited from the batch-46 calculation. Initial and Taylor-coefficient spectral bounds use reconstruction and orthogonality residual enclosures. The witness therefore does not treat a raw eigensolver output or a subnormal relative error as exact.

## One finite matrix and its analytic continuation

The reference point is

$$
c_0=\frac1{40}\frac{3+2i}{\sqrt{13}},\qquad r_0=\frac1{40}.
$$

The full matrix, before removing mode one, has order $134$. Modes through $128$ are retained in the final compression; the six additional modes support a sixth-degree Taylor jet. As derived in batch 47, the Dirichlet Jacobi operator

$$
\mathsf A_{k,k+1}=\sqrt{k(k+1)},\qquad
\mathsf A_{k+1,k}=-\sqrt{k(k+1)}
$$

gives

$$
(1-c^2)\mathsf K'(c)=[\mathsf A,\mathsf K(c)].
$$

Writing $\mathsf K(c_0+h)=\sum_{n\ge0}\mathsf K_nh^n$,

$$
\mathsf K_{n+1}
=\frac{[\mathsf A,\mathsf K_n]+2c_0n\mathsf K_n+(n-1)\mathsf K_{n-1}}
{(1-c_0^2)(n+1)}.
\tag{6}
$$

The banded commutator moves at most one row or column at each step. Six buffer modes therefore determine all retained coefficients through degree six without inventing a high-mode boundary condition. Centering removes mode one only after the full coefficients are formed.

The real radial coefficients are $\operatorname{Re}(e^{in\phi}\mathsf K_n)$. Their enclosed norms control the entire interval $|r-r_0|\le1/40$. The remaining analytic series is bounded on the complex parameter disk $|c-c_0|\le0.15$. This disk lies inside $|c|\le0.175$, whose circle-height bound is below $0.361058$, well inside the exact physical nesting domain. The full operator norm on that disk is below $37.993375$. Cauchy's estimate bounds the Taylor remainder by

$$
37.993375\,
\frac{((1/40)/0.15)^7}{1-(1/40)/0.15}
<0.000162867.
\tag{7}
$$

The disk bound uses the actual nested physical factors. It does not rely on boundedness of an unweighted nonreal Möbius composition operator.

## Infinite mode and source remainder

For each physical factor $A$, use

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2},\qquad
T_A(u)=-d_A+\frac{t_Au}{1+d_Au}.
$$

The uniform disk bounds from batch 47 retain the actual phase in $|1-A|$. On $|c|\le1/20$, they give a common outer-radius upper bound below $0.951450$ for the leading contraction and smaller bounds for the remaining factors. If the image of $T_A$ has radius $R_A$ and outer radius $q_A<1$, the complete Dirichlet compression tail is bounded by

$$
\|\mathsf D_A-P_J\mathsf D_AP_J\|
\le2\min\left\{
\frac{q_A^{J+1}}{\sqrt{1-q_A^2}},
\frac{R_Aq_A^J\sqrt{J+1-Jq_A^2}}{1-q_A^2}
\right\}.
\tag{8}
$$

Equation (8) controls all omitted moment indices uniformly over the interval. The small-factor estimate $\|\mathsf D_A\|\le R_A/(1-q_A^2)=O(|A|)$ controls every omitted physical factor by geometric sums.

The finite source list contains $p^n$ through $n=150$, $q^n$ through $n=3$, and both chiral families for $0\le a\le150$, $0\le b\le3$: $1361$ factors with their original signs and multiplicities. These are computational cutoffs, not a truncation of the final physical theorem.

## Outward enclosure

The certificate adds the following independently bounded contributions:

| Contribution | Upper bound |
| --- | ---: |
| Reference finite Hermitian eigenvalue | $0.218155628$ |
| Sixth-degree radial Taylor variation | $0.111490181$ |
| Propagated Taylor arithmetic error | $0.000000355$ |
| Analytic Taylor remainder | $0.000162866$ |
| Complete moment-compression tail | $0.010583719$ |
| Omitted physical-factor contribution | $0.000277192$ |

Their unrounded sum is bounded above by $0.340669939$. The simpler rational enclosure $\mathsf H\le(7/20)I$ in (1) leaves a margin. This is a bound on the complete centered Hermitian operator, not only its finite principal matrix.

## All shapes and the actual center integral

The existing scalar and linear lemma, valid throughout $r\le1/20$, is

$$
\operatorname{Re}S\le-\frac{26}{5}r^2+16r^4,
\qquad \|\tau\|\le20r^2.
$$

For every complex centered moment vector, the full functional including the Haar energy satisfies

$$
\mathscr E_c(\rho)
\le\operatorname{Re}S+\frac{\|\tau\|^2}{1-7/20}
\le-\frac{26}{5}r^2+
\left(16+\frac{8000}{13}\right)r^4.
$$

Since $r^2\le1/400$, its quadratic margin is at least

$$
\frac{26}{5}-\frac1{400}\left(16+\frac{8000}{13}\right)
=\frac{1177}{325}>\frac{18}{5}.
\tag{9}
$$

This proves (2). No even-density restriction, reflection averaging, or numerical test-density lower bound is used.

The positive part $B(c)=\mathsf H(c)_+$ is uniformly trace class and has the weighted coefficient bounds required by the exact centered-shape Gaussian comparison. The uniformly nested kernel gives those bounds, as in the [batch-46 shell proof](one-nome-all-shape-center-shell-46.md). Using $\|B\|\le7/20$, its determinant and comparison constants remain uniformly finite on the compact interval. That comparison, the exact scalar, and the bounded factor $|1-c^2|^{-2}$ prove (3) with a constant independent of $r$ and $N$.

Use the explicit complete profile $\psi_{47}$ from the [origin analysis](one-nome-origin-all-shape-bound-47.md): it is constant at $\phi$ through $r=0.36$, then smoothly joins the original boundary profile. It is pole-free and nested, and retains every other center radius. On the present interval the exact center measure has modulus $r\,dr\,d\varphi$. Thus for $0\le a<b\le1/20$,

$$
\operatorname{TV}(a\le r\le b)
\le C' N^2
\left[e^{-(18/5)N^2a^2}-e^{-(18/5)N^2b^2}\right].
\tag{10}
$$

In particular, the whole origin disk has total variation $O(N^2)$, while each fixed annulus with $a>0$ has exponential suppression. Both collective first-mode directions and the complete shape measure are present in this actual finite-rank statement.

The certified connected interval now reaches $r=1/20$. The remaining center region, its transitions, and its boundary are not bounded by this certificate. No conclusion about the full macroscopic physical tail follows from this interval alone.
