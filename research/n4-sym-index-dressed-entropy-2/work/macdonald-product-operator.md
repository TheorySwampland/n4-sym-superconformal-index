# Partial control of the actual Macdonald product

Date: 2026-10-28. Status: exact complete subtrace bounds and a physical metric diagnostic. The requested uniform signed pressure bound is not established.

The [entry](../ENTRY.md), [actual-reference reduction](scalar-uniform-projection.md), and [scalar-phase target](scalar-phase-uniformity.md) were read in full. This note keeps the original source and SU factor. It does not infer an index pressure from the modulus of a gauge integrand or from the separate spectra of the two trace operators.

Two parts of the product trace can be controlled without a common normal metric. The full one-row shape sector has only polynomial rank growth on the entire physical torus at transverse radius $2/9$, including all of its unbounded symmetric degrees and every source order. A monomial-activity specialization has subquadratic growth for the whole shape trace. Neither result controls the remaining physical product. A degree-two calculation shows why a simultaneous positive normal metric does not extend even to an actual physical family with subunit activities.

## Reference and target

Use the actual $p$ as Macdonald derivative parameter and set

\[
b_m=\frac{x^m-p^m}{1-p^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},
\qquad q=xuv/p.
\]

Then $f_m=b_m+A_mH_m$. Write

\[
G=\sum_{m\ge1}\frac{A_mH_m}{m},\qquad
\mathcal T_N=\operatorname{Tr}^{\rm comp}(C_N(p,x)T_H).
\]

The imported exact formula is

\[
D_N(x)I_N=R_N(p,x)e^{-G}\mathcal T_N.
\tag{1}
\]

On $|x|=e^{-\tau/N^2}$ and $|u|=|v|=|p|=t=2/9$, the linked reference note proves

\[
|H_m|\le\rho^m,\qquad \rho=\frac{58}{63}<1,
\qquad
|d_{N,\lambda}|\le K_t^N.
\tag{2}
\]

The other factors in (1) have uniformly subquadratic logarithmic cost. Thus an actual bound below the specified small gravitational surplus is still needed for the completed product, with all four phases free.

## Complete one-row sector

Let $\lambda=(D)$, including $D=0$. Its stable Macdonald norm factor and rank multiplier are

\[
b_{(D)}(p,x)=\frac{(x;p)_D}{(p;p)_D},
\qquad
d_{N,(D)}(p,x)
=\frac{(x^N;p)_D}{(p x^{N-1};p)_D}.
\tag{3}
\]

The standard one-row generating function is

\[
\sum_{D\ge0}Q_{(D)}(X;p,x)z^D
=\exp\left(\sum_{m\ge1}
\frac{A_m p_m(X)z^m}{m}\right).
\tag{4}
\]

The power sums in (4) are abstract symmetric-function generators. The diagonal coefficient of the complete physical substitution is therefore

\[
a_{(D)}
=\frac{c_D}{b_{(D)}(p,x)},
\qquad
c_D=[z^D]\exp\left(\sum_{m\ge1}
\frac{A_mH_m z^m}{m}\right).
\tag{5}
\]

One can derive (5) directly by expanding (4) in power sums and using the stable Macdonald bilinear norm. It retains all physical Adams modes that enter this degree and all orders of their physical derivative expansions.

Put

\[
M_t=\prod_{j\ge1}\frac{1+t^j}{1-t^j}<\infty.
\]

For $D\ge1$, the ratio of the first numerator and denominator factors in $d_{N,(D)}/b_{(D)}$ is exactly

\[
\frac{1-x^N}{1-x}=1+x+\cdots+x^{N-1}.
\]

All its remaining factors have strictly positive powers of $p$. Hence, uniformly for $|p|\le t$ and $|x|<1$,

\[
\boxed{\left|\frac{d_{N,(D)}}{b_{(D)}}\right|
\le N M_t^2,\qquad D\ge1.}
\tag{6}
\]

There is no inverse distance to a scalar root in (6). The cancellation is performed before the absolute estimate.

Since $|A_m|\le2/(1-t)$, equations (2) and (5) give the complete coefficient majorant

\[
\sum_{D\ge0}|c_D|
\le\exp\left(\sum_{m\ge1}\frac{|A_mH_m|}{m}\right)
\le(1-\rho)^{-2/(1-t)}.
\tag{7}
\]

Combining (6)–(7) yields

\[
\boxed{
\sum_{D\ge0}|d_{N,(D)}a_{(D)}|
\le1+N M_t^2\bigl((1-\rho)^{-2/(1-t)}-1\bigr).}
\tag{8}
\]

The same upper bound holds for any selection of complete one-row degrees. Its original index contribution is obtained by multiplying by the unchanged $R_Ne^{-G}/D_N$ from (1), so it has uniformly subquadratic upper pressure on the whole four-phase torus. All $D\ge0$ have been summed; this is not a bounded-degree calculation.

The one-row class was already among the harmless shape classes of earlier coefficient reductions. Equation (8) is recorded here because it is a direct completed-product estimate at the actual complex reference and shows explicitly how a seemingly dangerous scalar denominator cancels. It does not give a bound for the complementary multirow trace.

## A complete commuting specialization

If the source is a monomial alphabet,

\[
H_m=z^m,\qquad |z|\le\rho<1,
\]

then $T_H$ acts by the scalar $z^D$ on every homogeneous degree $D$. It therefore commutes with every degree-preserving rank operator, without any metric assumption. The complete trace obeys

\[
\begin{aligned}
|\mathcal T_N|
&\le\sum_{\ell(\lambda)\le N}
|d_{N,\lambda}|\,|z|^{|\lambda|}\\
&\le K_t^N\prod_{m\ge1}(1-\rho^m)^{-1}.
\end{aligned}
\tag{9}
\]

This is a genuine all-shape, all-degree subquadratic bound for that specialization. It has an original physical realization: $u=q$ and $p=xv$ give $H_m=v^m$ exactly. These are dependent physical fugacities, so (9) is not a full-transverse phase theorem.

For generic physical activities, $H_\nu$ depends on the power-sum partition, not only on its degree. Replacing it by $\rho^{|\nu|}$ inside the signed trace is precisely the unproved operation; the commuting argument in (9) does not justify it.

## Actual physical failure of a common positive normal metric

The degree-two Macdonald vectors are

\[
P_{(2)}
=\frac{(1-x)(1+p)}{2(1-px)}p_1^2
+\frac{(1+x)(1-p)}{2(1-px)}p_2,
\qquad
P_{(1,1)}=\frac{p_1^2-p_2}{2}.
\tag{10}
\]

At generic parameters their rank eigenvalues are distinct. If both $C_N$ and $T_H$ were normal in one positive Hermitian inner product, and $H_1^2\ne H_2$, the power sums $p_1^2,p_2$ would be orthogonal, as would the two vectors in (10). Their positive squared norms $U,V$ would consequently satisfy

\[
\frac UV
=\frac{(1+x)(1-p)}{(1-x)(1+p)}.
\tag{11}
\]

Consider the actual physical family

\[
x=i r_N,\qquad
u=v=-t,\qquad p=i t,\qquad q=r_Nt,
\qquad r_N=e^{-\tau/N^2}.
\tag{12}
\]

It lies on the original transverse torus and obeys the balance relation. Along ranks $N\equiv2\pmod4$, the two degree-two rank eigenvalues have distinct limits

\[
d_{N,(2)}\longrightarrow
\frac{2(1+i t)}{(1+t)(1+i t^2)},\qquad
d_{N,(1,1)}\longrightarrow
\frac{2(1-i)}{(1+t)(1-i t)}.
\tag{13}
\]

Their inequality follows by cross multiplication: the difference contains the nonzero factor $i(t^2-1)$. Meanwhile

\[
H_1\longrightarrow-\frac{3t+t^2}{1-t},
\qquad H_2\longrightarrow t^2,
\]

so $H_1^2\ne H_2$. The right side of (11) tends to

\[
\frac{2t+i(1-t^2)}{1+t^2}.
\tag{14}
\]

Its imaginary part is positive. At $t=2/9$ it is $77/85$. Hence (11) cannot hold for positive real $U/V$, also for all sufficiently large ranks in the stated subsequence.

This is an obstruction to that simultaneous-normal-metric construction on an actual subunit-activity physical family. It is not an exponential operator-norm lower bound, does not exclude a nonnormal or source-weighted trace estimate, and gives no positive pressure for the signed index.

## Unfinished norm bridge

The calculations above do not provide a uniform bound for

\[
\sum_{\substack{\ell(\lambda)\le N\\\ell(\lambda)\ge2}}
d_{N,\lambda}(p,x)
[P_\lambda]T_HP_\lambda
\tag{15}
\]

after its completed physical assembly. The spectral bound $K_t^N$ and the activity bound $\rho^{|\nu|}$ cannot be multiplied across their distinct eigenbases. Equation (9) closes that step only when the source is scalar on every degree, while (8) closes one complete shape class by a separate exact cancellation.

No estimate below the required full-phase gravitational surplus, and no full-transverse good scalar set with sufficiently small exception, was obtained here. The larger-regulator freedom and favorable exceptional physical tubes remain available inputs, but neither has been converted into a norm bound for (15). The universal entropy statement remains unresolved.

No finite-rank experiment, generic numerical test, or independent review was performed for this note.
