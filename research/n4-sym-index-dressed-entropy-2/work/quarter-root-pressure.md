# Quarter-root block and physical trace obstruction

Date: 2026-10-28. Sixth analytic batch. The full entry was reread. Status: exact root-block reduction, quantified regulated rank multipliers, and an actual physical finite-degree trace obstruction. **No upper pressure bound for the complete regulated quarter-root arc is proved.** No numerical scan, report edit, commit, or independent review was performed.

## Target and result

The target is the complete signed SU index on

\[
x_N=i\exp\left(-\frac\tau{N^2}+i\delta_N\right),\qquad
|u|=|v|=|p|=t,\qquad q=x_Nuv/p,
\tag{1}
\]

uniformly over every transverse phase, with \(t=2/9\) and a quantified scalar arc. The [sharpened gravitational target](scalar-pressure-tolerance.md) now permits pressure below \(191/62500\), improving the previous sufficient cap \(1555/800000\). The results here do not establish either cap.

The exact center has a rank reduction modulo four. On the regulated arc \(|\delta_N|\le c/N^2\), the actual Macdonald rank multiplier of a partition of length \(\ell\) has the explicit bound

\[
\boxed{
|d_{N,\lambda}(p,x_N)|
\le K_t^{\ell}
\left(\frac{\tau+c}{2N}\right)^{\left\lceil(\ell-s)_+/4\right\rceil},
\qquad s=N\bmod4.}
\tag{2}
\]

Every fixed homogeneous source degree therefore reduces uniformly to rank \(s\). This does not sum the unbounded degree tail at the regulated point.

There is also a genuine physical obstruction to replacing the completed product trace by a product of its separate spectral bounds. At an explicit point on the \(t=2/9\), \(x=i\) torus, its degree-two trace exceeds that proposed bound. The failure persists on the actual regulator through all sufficiently large ranks \(N\equiv1\pmod4\). It concerns the physical trace coefficient, not an arbitrary example of two nonnormal matrices. It still does not imply positive pressure of the completed signed index.

## Exact actual-nome reference

Use the reference of [scalar-uniform-projection.md](scalar-uniform-projection.md), retaining the actual complex angular nome \(p\):

\[
a_m=\frac{1-x^m}{1-p^m},\qquad
H_m=1-\frac{(1-u^m)(1-v^m)}{1-q^m},
\qquad G=\sum_{m\ge1}\frac{a_mH_m}{m}.
\]

Then

\[
D_N(x)I_N
=R_N(p,x)e^{-G}\,
\operatorname{Tr}^{\mathrm{comp}}\bigl(C_N(p,x)T_H\bigr),
\tag{3}
\]
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
R_N(p,x)=\frac{(px;p)_\infty}{(px^N;p)_\infty},
\]
\[
d_{N,\lambda}(p,x)
=\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}{1-p^jx^{N-i}},
\qquad \ell(\lambda)\le N.
\tag{4}
\]

The operator \(C_N\) is diagonal in the Macdonald basis with parameters \((p,x)\); \(T_Hp_\nu=H_\nu p_\nu\) is diagonal in the power-sum basis. These are distinct diagonalizations.

At \(t=2/9\), the previously proved complete-source estimate is

\[
|H_m|\le(58/63)^m,
\]

uniformly over all phases. The reference factor and the entire singlet factor have rank-independent logarithmic bounds. Also \(\log|D_N(x_N)|=O_{\tau,c}(N\log(N+1))\) uniformly on (1). Therefore the desired regulated index pressure is equivalent to the pressure of the completed trace in (3), with no mode or SU subtraction omitted.

## Four-block multiplier bound

Set

\[
M_t=\prod_{j\ge1}\frac{1+t^j}{1-t^j},\qquad K_t=2M_t.
\]

In the first column of (4), the numerator is \(1-x_N^{N-i+1}\). Write \(s=N\bmod4\). Whenever \(i\equiv s+1\pmod4\), the exponent \(k=N-i+1\) is divisible by four and

\[
|1-x_N^k|
\le1-e^{-\tau k/N^2}+|1-e^{ik\delta_N}|
\le k\left(\frac\tau{N^2}+|\delta_N|\right)
\le\frac{\tau+c}{N}.
\tag{5}
\]

There are exactly \(\lceil(\ell-s)_+/4\rceil\) such first-column factors. Every other first-column numerator is at most two. In every later column \(j\ge2\), the numerator is at most \(1+t^{j-1}\), while every denominator is at least \(1-t^j\). Bounding the complete product in each row by \(K_t\), then replacing each marked first-column factor two by the bound (5), proves (2).

In particular, on \(N\equiv0\pmod4\), every nonempty partition has at least one marked factor. For a macroscopic length \(\ell\ge\eta N\), equation (2) gives

\[
\log|d_{N,\lambda}|
\le-\frac\eta4N\log N+O_{t,\tau,c,\eta}(N).
\tag{6}
\]

This is a substantial rank-dependent suppression, but its logarithm is still \(o(N^2)\). Moreover the number of marked factors depends on length, not total degree. For example,

\[
d_{N,(D)}(p,x)
=\frac{(x^N;p)_D}{(px^{N-1};p)_D}
\tag{7}
\]

has only one marked factor when \(N\equiv0\pmod4\), however large \(D\) is. A degree-tail estimate cannot be inferred by replacing the length exponent in (2) with \(D/4\).

## Root specialization and fixed-degree convergence

The root specialization of ordinary Macdonald polynomials at arbitrary first parameter is supplied by Descouens–Morita. In their ordinary-Hall-dual normalization,

\[
Q'_{(j^4)}(Z;p,i)=(-1)^j(p_4\circ h_j)(Z),
\]

and repeated multiplicities split into these rectangular factors and a core with multiplicities below four. The normalization and factorization are given in [Macdonald polynomials at roots of unity, Theorem 3.1 and the factorization section](https://fpsac-archive.github.io/FPSAC06/SITE06/papers/11.pdf), with the final version identified as [Factorization formulas for Macdonald polynomials](https://arxiv.org/abs/math/0611522). These are identities at the root; they do not assert a uniform bound on its regulated infinite source tail.

For each fixed degree, the Macdonald basis and its ordinary-Hall dual have regular finite-dimensional specializations at \(x=i\), uniformly for \(|p|=t<1\). The denominators involving positive powers of \(p\) stay away from zero. The dual triangular normalizations preserve the basis at the root.

In (4), take \(x=i\) and \(N\equiv s\pmod4\). If \(\ell(\lambda)>s\), the factor with \((i,j)=(s+1,1)\) vanishes. If \(\ell(\lambda)\le s\), periodicity makes every factor equal to its rank-\(s\) counterpart. Hence, on every fixed homogeneous degree,

\[
\boxed{C_N(p,i)=C_s(p,i),\qquad s=N\bmod4,}
\tag{8}
\]

where \(C_0\) is the vacuum projector. This also proves the corresponding formal trace identity with the complete physical substitution \(T_H\), degree by degree.

On the actual regulated arc, \(x_N\to i\) and

\[
x_N^N=i^s\exp(-\tau/N+iN\delta_N)=i^s+O_{\tau,c}(N^{-1}).
\]

Finite-dimensional continuity, (2), and the physical dependence \(q=xuv/p\) therefore yield, for every fixed \(D\),

\[
\operatorname{Tr}_D(C_N(p,x_N)T_{H(x_N)})
=\operatorname{Tr}_D(C_s(p,i)T_{H(i)})
+O_{D,t,\tau,c}(N^{-1}),
\tag{9}
\]

uniformly over the full transverse phase torus and \(|\delta_N|\le c/N^2\). On \(N\equiv0\pmod4\), every fixed positive-degree trace therefore tends to zero. No growth bound for the constant in (9) as \(D\to\infty\) is supplied by this argument.

The companion [rational-block control](rational-block-control.md) completes the exact-center identity to the full physical transverse source, using its completed-current Wiener estimate. With its normalization \(P_N=D_NI_N\) for \(N\ge1\), and \(P_0=e^{-G_{\rm sc}}\), where

\[
G_{\rm sc}=\sum_{m\ge1}\frac{f_m-x^m}{m},
\]

that exact-center identity reads

\[
P_N(i,u,v,p)=P_s(i,u,v,p),\qquad s=N\bmod4.
\tag{10}
\]

In particular, its four complete center values are

\[
e^{-G_{\rm sc}},\qquad
1,\qquad
2I_2(i,u,v,p),\qquad
2(1+i)I_3(i,u,v,p),
\tag{11}
\]

in residue classes zero through three. Equation (10) is used only at the exact root. The missing step for this task is its radial and angular continuation at the physical regulator, not completion of the transverse source at the center.

## An actual physical degree-two failure

Let \(t=2/9\) and take the exact physical point

\[
x=i,\qquad u=v=t,\qquad
\omega=\frac{2-i\sqrt5}{3},\qquad
q=t\omega,\qquad p=\frac{it}{\omega}.
\tag{12}
\]

All transverse moduli equal \(t\), and \(pq=xuv\). Explicitly,

\[
p=\frac{-2\sqrt5+4i}{27},\qquad
q=\frac{4-2i\sqrt5}{27}.
\]

Keep the actual physical activities

\[
H_1=1-\frac{(1-u)(1-v)}{1-q},\qquad
H_2=1-\frac{(1-u^2)(1-v^2)}{1-q^2},
\qquad g'_m=\frac{1-i^m}{1-p^m}H_m.
\tag{13}
\]

The prime distinguishes this reference source from the original scalar-reference \(g_m=f_m-x^m\).

At a rank-one root block, \(C_1\) in degree two has eigenvalues

\[
d=\frac{(1-i)(1-ip)}{(1-p)(1-p^2)},\qquad0,
\tag{14}
\]

while the source operator has eigenvalues \(H_1^2,H_2\). The complete degree-two product trace is

\[
\boxed{\mathcal T_2
=\operatorname{Tr}_2(C_1T_H)
=\frac{(g'_1)^2+g'_2}{2}.}
\tag{15}
\]

For example, (15) follows directly from the one-row Macdonald generating identity. Its row norm is
\((i;p)_2/(p;p)_2=d\), so the rank multiplier cancels that normalization and leaves the degree-two coefficient of \(\exp(\sum_m g'_mz^m/m)\).

Substituting the exact point (12) gives

\[
|H_1|^4-|H_2|^2
=\frac{1041152}{887023143}>0,
\tag{16}
\]
\[
\boxed{
|\mathcal T_2|^2-|d|^2|H_1|^4
=\frac{18816(-999626+870801\sqrt5)}{3432501734945}>0.}
\tag{17}
\]

The last positivity already follows from \(\sqrt5>2\). These identities were evaluated by exact symbolic arithmetic with \(\texttt{uv run --with sympy python}\), without a phase scan or approximate optimization.

Thus the tempting trace estimate

\[
|\operatorname{Tr}_2(C_1T_H)|
\le\left(\sum|\operatorname{eig}C_1|\right)
\max|\operatorname{eig}T_H|
\tag{18}
\]

is false at actual physical fugacities. By (9) and the strict gap (17), it is also false for the corresponding physical degree-two traces at all sufficiently large regulated ranks \(N\equiv1\pmod4\), including their second small rank eigenvalue in the right side. The same statement persists uniformly on any arc \(|\delta_N|\le c/N^2\) after increasing the rank threshold.

This is not an obstruction to a weaker common operator bound with a subquadratic rank prefactor. It also does not obstruct an argument restricted to \(N\equiv0\pmod4\). At the exact rank-one center the complete trace is \(e^G\), whose product with the full singlet \(e^{-G}\) gives one; an individual degree-two term must not be promoted to an index lower pressure.

## Remaining pressure step

The complete center values (10)–(11), the finite-degree regulator limit (9), and the length suppression (2) do not bound the completed trace on the regulated arc. Such a bound needs uniform control of its remaining source degree, or a signed identity summing that tail before the regulator limit.

The geometric activity bound \(|H_\nu|\le(58/63)^{|\nu|}\) controls the source spectrum. Equation (2) controls the rank spectrum and its four-block zeros. Equation (17) shows within the physical model why those separate statements cannot simply be multiplied. No completed physical trace with positive quadratic pressure has been proved here either.

Consequently neither the improved pressure cap \(191/62500\) nor zero pressure is established on a quarter-root arc. The full-source exact-center theorem is available, and the explicitly quantified regulated remainder is now separated from it; its uniform signed tail remains the outstanding obligation.
