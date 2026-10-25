# Actual carrier bound at zero depth

Date: 2026-10-25. Batch 46, starting from `91b79cd`. At depth \(a=0\), the actual unbathed continued polar functional has norm \(e^{O(N\log N)}\) on every Chebyshev carrier of degree \(O(N^2)\), uniformly over every polar order. The proof constructs a compact-cycle representation of the complete coefficient; it does not infer a functional bound from factorization through a quotient.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The Cauchy expansion is the one used in the [complete highest-current proof](macdonald-terminating-highest-current-42.md), and the carriers and literal filter are those of the [polar source presentation](macdonald-polar-quotient-source-basis-45.md). No old calculation, numerical scan, or independent review is rerun. The result below concerns the complete face current at \(a=0\), with arbitrary finite first-mode insertions. The full physical transverse bath and positive depth \(a\ge1\) are separate extensions.

## Current and bound

Set

\[
t=-s,\qquad h=1-s^2,\qquad s\longrightarrow1,
\qquad m=\lfloor N/2\rfloor.
\]

At \(a=0\), the terminating current is independent of \(p\):

\[
\mathcal I_N^{(0)}[F](s)
=\frac1{N!(1+s)^N}\operatorname{CT}_{\mathrm{phys}}
F(Z)\prod_{i\ne k}\frac{1-Z_i/Z_k}{1+sZ_i/Z_k}.
\tag{1}
\]

The physical constant term in (1) is continued from \(|s|<1\). For \(1\le j\le m\), write

\[
L_{N,j}^{(0)}(F)=[h^{-j}]\mathcal I_N^{(0)}[F],
\qquad n=N-2j.
\]

When \(n\ge1\), define the actual polynomial insertion

\[
\Phi_{j,k}(X_N)=T_k\!\left(\frac{2X_N}{n^2}-1\right),
\qquad X_N=p_1(Z)p_{-1}(Z),\qquad k\ge0.
\tag{2}
\]

It is bounded by one on the \(j\)-pair alphabet, although it generally is not bounded by one on the full rank-\(N\) torus. Put

\[
D_{N,k}=1+N^2+Nk.
\]

Then the complete continued coefficient satisfies the explicit bound

\[
\boxed{
\left|L_{N,j}^{(0)}(\Phi_{j,k}(X_N))\right|
\le
2^{2N+1}\bigl(16D_{N,k}\bigr)^{m-j}
(2k+1)^{(n-1)/2}.
}
\tag{3}
\]

In particular, uniformly for \(k\le cN^2\) and all allowed \(j\), the logarithm of one plus the left side is \(O_c(N\log(N+1))\). This is a bound on the actual carrier functional. Its dependence on degree is polynomial, with exponent \(O(N)\).

## Exact cycle multiplier

Write \(C_N=\binom N2\). The Cauchy identity gives

\[
\mathcal I_N^{(0)}[F]
=\frac{t^{-C_N}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\mathrm{phys}}
\left[F\prod_i(1-tZ_i/Z_{\sigma(i)})^{-1}\right].
\tag{4}
\]

For a cycle \(C=(v_0,\ldots,v_{L-1})\), let \(\mathcal P_C(s)\) denote its constant-term operator, leaving variables outside \(C\) unchanged. On a monomial \(Z^b\), this operator is zero unless

\[
\sum_{i\in C}b_i=0.
\tag{5}
\]

When (5) holds, the edge multiplicities in the original geometric series solve

\[
b_{v_r}+c_r-c_{r-1}=0.
\]

There is a unique integral solution with \(c_r\ge0\) and \(\min_r c_r=0\). Every nonnegative solution is \((c_r+q)_r\), \(q\ge0\). Define

\[
\kappa_C(b)=\sum_{r=0}^{L-1}c_r\ge0.
\]

Consequently the complete cycle multiplier is exactly

\[
\boxed{
\mathcal P_C(s):Z^b\longmapsto
\mathbf1_{\sum_C b_i=0}
\frac{(-s)^{\kappa_C(b)}}{1-(-s)^L}
\,Z^{b|_{C^c}}.
}
\tag{6}
\]

This is first a convergent-series calculation for \(|s|<1\), then its unique rational continuation. Also,

\[
\kappa_C(b)\le L\sum_{i\in C}b_i^+.
\tag{7}
\]

Indeed the range of any partial-sum solution is at most the total positive charge on the cycle. Shifting its minimum to zero puts every \(c_r\) between zero and that total charge.

## Singular cycle and regular remainder

Suppose \(L\) is even. Define the compact alternating-cycle functional

\[
\mathcal D_CF
=\operatorname{CT}_y
F\big|_{Z_{v_r}=(-1)^ry}.
\tag{8}
\]

For a balanced monomial, the parity identity

\[
\kappa_C(b)\equiv\sum_{r=0}^{L-1}r\,b_{v_r}\pmod2
\tag{9}
\]

follows by summing the balance equations. Thus the monomial multiplier of \(\mathcal D_C\) is exactly \((-1)^{\kappa_C(b)}\). Splitting \(s^\kappa=1+(s^\kappa-1)\) gives the operator identity

\[
\boxed{
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^L}+\mathcal H_C(s),
}
\tag{10}
\]

where \(\mathcal H_C\) has balanced-monomial multiplier

\[
(-1)^{\kappa_C(b)}
\frac{s^{\kappa_C(b)}-1}{1-s^L}.
\tag{11}
\]

The remainder is holomorphic at \(h=0\); its value there is
\(-(-1)^{\kappa_C(b)}\kappa_C(b)/L\). An odd cycle is already regular, with multiplier

\[
(-1)^{\kappa_C(b)}
\frac{s^{\kappa_C(b)}}{1+s^L}.
\tag{12}
\]

All the cycle operators act on disjoint variable sets. Expanding (10) over the even cycles of a permutation gives a finite sum indexed by subsets \(A\) of those cycles. Its singular denominator is

\[
\prod_{C\in A}(1-s^{|C|})^{-1},
\tag{13}
\]

and its insertion is first acted on by \(\mathcal D_A=\prod_{C\in A}\mathcal D_C\). Every other cycle contributes a holomorphic operator, (11) or (12). Therefore a term can contribute to \(h^{-j}\) only when

\[
|A|\ge j.
\tag{14}
\]

Equations (6) and (10), rather than a specialization of the limiting integrand, define this representation of the complete continued current.

## Compact insertion norm

For the carrier (2), every cycle selected into \(A\) cancels all its letters in both first modes: an even alternating cycle has equally many \(y\) and \(-y\). Let

\[
M=N-\sum_{C\in A}|C|.
\]

Then, exactly,

\[
\mathcal D_A\Phi_{j,k}(X_N)
=T_k\!\left(\frac{2X_M}{n^2}-1\right),
\qquad X_M=p_1(W)p_{-1}(W).
\tag{15}
\]

There is no residual dependence on the selected cycle centers. If (14) holds, \(M\le N-2|A|\le n\). On the remaining unit torus,

\[
0\le X_M=\left|\sum_{i=1}^{M}W_i\right|^2\le M^2\le n^2,
\]

so (15) is bounded by one. It is a Laurent polynomial of coordinate bandwidth at most \(k\), invariant under common rotation. If \(M\ge2\), set one remaining coordinate to one and apply Parseval and Cauchy--Schwarz in the other \(M-1\) coordinates. This gives

\[
\boxed{
\|\mathcal D_A\Phi_{j,k}\|_{\ell^1}
\le (2k+1)^{(M-1)/2}
\le (2k+1)^{(n-1)/2}.
}
\tag{16}
\]

For \(M=0\) or \(M=1\), the polynomial is a constant of modulus at most one, so the final bound in (16) still holds for \(n\ge1\). Fixing one coordinate does not merge Fourier coefficients because common rotation determines its exponent from the others.

Every monomial of (15) has total positive charge at most \(k\). Thus (7), summed over the remaining cycles, gives

\[
\sum_C\kappa_C(b)\le Nk.
\tag{17}
\]

This controls the actual multipliers of the regular cycle operators after the compact restriction has been made.

## Complete normal extraction

Take

\[
\rho=\frac1{16D_{N,k}},\qquad |h|\le\rho,
\qquad s=(1-h)^{1/2}
\tag{18}
\]

on the branch near one. For \(L=2d\le N\),

\[
\frac{1-s^L}{h}
=\sum_{r=0}^{d-1}(1-h)^r.
\]

Since \(N\rho\le1/16\), its modulus is at least \(d/2\). Hence

\[
\left|\frac h{1-s^L}\right|\le\frac2d\le2.
\tag{19}
\]

For \(0\le\kappa\le Nk\), elementary estimates on the same disk give

\[
|s^\kappa|\le e^{\kappa\rho}<2,
\qquad
\left|\frac{s^\kappa-1}{h}\right|\le2\kappa,
\qquad |1+s^L|\ge1.
\]

Together with (19), these prove the uniform multiplier bounds

\[
\boxed{
|\text{even regular multiplier}|\le4D_{N,k},
\qquad
|\text{odd multiplier}|\le2.
}
\tag{20}
\]

Also \(|t^{-C_N}|=|s^{-C_N}|<2\) on this disk.

Fix a permutation with \(e\) even cycles and \(o\) odd cycles, and a subset \(A\) of size \(b\ge j\). Multiplication by \(h^b\) makes its contribution holomorphic. Its supremum on (18), after applying the compact insertion norm, is at most

\[
2^{b+o+1}(4D_{N,k})^{e-b}
(2k+1)^{(n-1)/2}.
\]

The coefficient of \(h^{-j}\) is the Taylor coefficient of order \(b-j\) of that cleared expression. Cauchy's estimate therefore bounds it by

\[
2^{b+o+1}(4D_{N,k})^{e-b}
(16D_{N,k})^{b-j}
(2k+1)^{(n-1)/2}
\le
2^{N+1}(16D_{N,k})^{m-j}
(2k+1)^{(n-1)/2}.
\tag{21}
\]

There are at most \(2^e\le2^N\) subsets per permutation. Finally, summing absolute values over permutations costs at most \(N!\), which is canceled by the exact \(1/N!\) in (4). This proves (3).

In particular, no derivative of the original carrier is bounded on the full rank-\(N\) torus. That would lose the reduced-rank compact bound. The normal derivatives are taken only after the selected alternating cycles have been evaluated, and their degree dependence is carried by the explicit multipliers (20).

## Literal filter and first-mode source

Keep the original literal central or diffuse filter \(B_K\), threshold \(J<K\), and original normalization \(N^2\). For \(r\ge0\), put

\[
g_{N,K,r}(X)
=\left(\frac X{N^2}\right)^r
B_K\!\left(1-\frac X{N^2}\right),
\qquad d=K+r.
\]

For \(n=N-2j\ge2\), set \(\lambda_j=n^2/N^2\), and let

\[
A_{N,j}=
\begin{cases}
\min\{1,2^K\lambda_j^{K-J}\},&B_K=C_K,\\
1,&B_K=D_K.
\end{cases}
\]

The exact compact Chebyshev expansion from the source presentation has coefficient sum at most \(\sqrt{2d+1}\lambda_j^rA_{N,j}\). Applying the actual bound (3) to that expansion yields

\[
\boxed{
\left|L_{N,j}^{(0)}(g_{N,K,r}(X_N))\right|
\le
2^{2N+1}\bigl(16(1+N^2+Nd)\bigr)^{m-j}
(2d+1)^{n/2}\lambda_j^rA_{N,j}.
}
\tag{22}
\]

This retains the full prescribed filter and every prescribed first-mode mark. For \(d=O(N^2)\), its carrier cost has logarithm \(O(N\log N)\). The cases \(n=0,1\) reduce directly to the scalar value of the insertion, as in the source presentation.

The scalar-residue weights at charge \(q_N=O(N^2)\) have total norm \(e^{O(N\log N)}\), also established in that presentation. Thus including every required normal coefficient and summing a polynomial-size family of first-mode degrees preserves a total \(e^{O(N\log N)}\) bound for this unbathed depth-zero current. There is no nome-coefficient loss here because (1) has no \(p\)-dependence; a separate scalar Laurent monomial only shifts its coefficient location.

## Extension boundary

The compact representation (10)--(15) is the part absent from a bare quotient-factorization argument. It displays the surviving compact first-mode alphabet before any coefficient norm is taken, and bounds every regular cycle remainder through the normal orders that actually occur.

The physical transverse bath at \(a=0\) changes the matrix kernel and is not included in (1). Bounding it by its full unreduced Laurent coefficient norm can reintroduce quadratic pressure. An elliptic Cauchy representation can instead retain the complete bath inside the cycle kernel; that extension requires its own exact normalization and finite-source coefficient estimate.

At positive terminating depth \(a\ge1\), the extra positive-color denominator edges couple the permutation cycles. The factorization into independent multipliers (6) then no longer holds for the complete numerator and denominator. The algebraic stratified theorem remains valid there, but (3) is not asserted at positive depth. The remaining task is to control those completed cycle couplings or an alternative compact representation at comparable cost.
