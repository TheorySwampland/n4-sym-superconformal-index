# Using all four directions of thermal reflection

The [two-insertion inequality](fusion.md) transfers a bound at one thermal radius to smaller radii. Its exponent can be limited by how close one may bring the three vacuum cuts. There is a many-insertion version. It allows an exponent greater than one, as in [the rank extrapolation](extrapolation.md#refinement-to-every-exponent-above-one), while using **widely separated** vacuum insertions. The price is a higher vacuum correlation bound. This bound is an additional input.

## Fixed grid

Let $m=2^l$ with $l\ge1$, $n=m^4$. In the unit Euclidean ball take the centered grid
$$
 \mathcal P_m=\left\{\left(\frac{2j_i-m-1}{4m}\right)_{i=0}^3:
                    1\le j_i\le m\right\}.
$$
The maximum radius is less than $1/2$ and nearest spacing $1/(2m)$. Use a primary basis as in [the two-insertion inequality](fusion.md#precise-inputs), enlarged as necessary to be closed under axis reflections. Write $V_{\mathbf a}$ for the projection to the homogeneous thermal primary subspace of
$$
 \prod_{y\in\mathcal P_m}\mathcal O_{a_y}(y)|0\rangle
$$
in unit vacuum radial quantization. The product denotes the interior Euclidean state. For $0<q<1/(4m)$ put
$$
 T_{N,m}(q)=\sum_{\mathbf a} q^{2\sum_y d_{a_y}}\,\|V_{\mathbf a}\|^2 .
 \tag{1}
$$
One can also use the squared norm of the corresponding map restricted to products of unit vectors in the primary spaces. The argument needs only inputs related to one another by reflections. The squared norm in (1) is a sufficient majorant. For example the full vacuum amplitude with independent small spheres of radius $q$ centered at the grid points and an output sphere of radius one gives a majorant when the positive squared state sum, including descendants, is available. No assertion of a uniform rank bound is implicit in the geometry.

Assume ordinary sewing for these separated insertions and reflection positivity in time and space. For every $0<R\le R_0<1/2$ one has
$$
 \boxed{\displaystyle F_N(qR)^n\le T_{N,m}(q) F_N(R)}
 \tag{2}
$$
where $F_N(r)=\sum r^{2d_a}|b_a|^2$.

Indeed use the one-point test $X=\sum_a v_a (qR)^{d_a}\mathcal O_a$, $\sum |v_a|^2\le1$, with finite support. Start at a single corner of $R\mathcal P_m$. Reflect across the bisecting plane between it and the next position along the first axis. Reflection Cauchy–Schwarz with the identity gives a two-insertion expectation at least $|\langle X\rangle|^2$. Take the whole existing string and reflect across the next bisecting plane to double its length repeatedly. Repeat along each successive axis. At each step the new product consists of the old one and its reflected adjoint; its expectation is at least the square of the modulus of the old expectation. For the time direction the original set lies in one open semicircle relative to each chosen reflection plane, since the entire grid has time width below $1/2$. Spatial reflections are ordinary transfer reflections. Thus all steps are valid thermal positivity tests. The final expectation is at least $|\langle X\rangle|^n$.

Cut at the centered radius $R$. After rescaling to the unit ball the weights of the input primaries are $q^{d_a}$. Each reflected coefficient vector has norm at most one. The vacuum interior projected state therefore has norm at most $\sqrt{T_{N,m}(q)}$, by (1). The thermal exterior on this subspace has norm $\sqrt{F_N(R)}$. Taking the supremum over $v$ proves (2).

Consequently for $\alpha=\log n/\log(1/q)$ and $0<r\le R_0$,
$$
 \log F_N(r)\le \frac{\log T_{N,m}(q)}{n-1}
              + n(r/R_0)^\alpha \log F_N(R_0) .
 \tag{3}
$$
Use the same iteration as [for two insertions](fusion.md#rank-preserving-inequality). One may choose any fixed $1<\alpha<4$, then take $m$ sufficiently large and $q=m^{-4/\alpha}$. The ratio of input radius to nearest spacing, $2mq$, tends to zero with $m$. Only **one** sufficiently large fixed grid needs to be used. Thus the pair of estimates
$$
 \log F_N(R_0)=O(N^2),\qquad \log T_{N,m}(q)=O(\log N)
 \tag{4}
$$
would suffice for (A) of [the extrapolation argument](extrapolation.md#setup) with this exponent, by [the unfiltered vacuum curl estimate](evaluation.md#an-unfiltered-current-bound) and Cauchy–Schwarz. This does not supply the separate genus remainder or planar spectral estimates in that argument.

## Truncating the vacuum sum

For an alternative, the polynomial bound in (4) only needs to hold on energies up to **any fixed positive multiple** of $N^2$ if one has coarser exponential bounds at fixed geometry. Here is the precise statement. In (1) write
$$
 T_{N,m}^{\le H}(q)=
 \sum_{\mathbf a,c:\ \sum d_{a_y}+d_c\le H}
 q^{2\sum_y d_{a_y}}|\langle c,V_{\mathbf a}\rangle|^2
$$
with $c$ an output primary label. Suppose for some fixed $q'<q$ and $\delta>0$
$$
 \log F_N(R_0)+\log T_{N,m}(q')=O(N^2),
 \qquad T_{N,m}^{\le \delta N^2}(q)=O(N^p).
 \tag{5}
$$
Then the conclusion about the small-radius exponent still holds.

To see this, at $r=q R$ use the **optimizing** vector with coefficients $\overline{b_a}r^{d_a}/\sqrt{F_N(r)}$ in a real component basis, with the usual conjugations in a complex basis. One can first take finite truncations without renormalizing. Reflections preserve dimensions and norms within each dimension. At the output the evaluation vector has coefficients $R^{d_c} b_c$. In the grid expectation isolate the sum below $H=\delta N^2$, bounded by $\sqrt{T_{N,m}^{\le H}(q)F_N(R)}$. On the complement extract the factor
$$
 \left[\max\left(\frac{r q}{R_0 q'},\frac R{R_0}\right)\right]^H
$$
using $r^{d_a}q^{d_a}=(r q/(R_0 q'))^{d_a}R_0^{d_a}(q')^{d_a}$ at the inputs and $R^{d_c}=(R/R_0)^{d_c}R_0^{d_c}$ at the output. Cauchy–Schwarz bounds the remaining contraction by
$$
 \sqrt{T_{N,m}(q')}\, F_N(R_0)^{(n+1)/2},
$$
since $F_N(r)\ge1$. The resulting estimate is independent of the finite truncations. Take a sufficiently small fixed $R_1\le R_0$ so that the high contribution is bounded by one at all $R\le R_1$, using (5). Passing to the optimizing limit gives
$$
 F_N(qR)^{n/2}\le
 1+\sqrt{T_{N,m}^{\le H}(q)F_N(R)} .
$$
Because the identity is present, this only adds a fixed factor to (2) with the truncated sum. Iterating from $R_1$ proves the claim. This version does not require that the full vacuum partition function at $q$ be polynomial in rank.

There is no proof here of (4) or (5) for the interacting family. In particular ordinary factorization of any fixed number of **fixed fields** says nothing uniform about the sum over high input and output energies. The spacing argument concerns the geometry of the proposed input and avoids interpreting a high-temperature sphere trace as polynomial in rank.
