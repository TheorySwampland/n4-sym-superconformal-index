# Harmonic-budget obstruction to optical positivity

Date: 2026-10-25. Batch 46, baseline `91b79cd`. Positivity of the escape-chart coefficients, radial separation, and the exact scalar harmonic budget do not imply that the half-frequency optical block is a nonsingular M-matrix. They do not even imply its invertibility. This failure occurs for odd coprime color counts in the dyadic catalog, at couplings \(\delta=O(l^{-4})\), below every fixed positive scale \(t/l^2\).

The examples below are **not stationary solutions**. Thus they are an obstruction to deriving the desired endpoint theorem from those scalar inputs alone, and are not counterexamples to the actual stationary-catalog conjecture. A successful endpoint proof must use additional stationary coefficient equations, or another consequence that excludes these examples.

The [entry](../ENTRY.md) was reread in full. Inputs are the [column-normalized optical pencil](finite-beta-optical-frequency-log-convexity-45.md), [harmonic budget and annulus](finite-beta-positive-escape-annulus-45.md), and [positive signed multiplication map](finite-beta-positive-sylvester-matrix-45.md). This is a new analytic construction, with no computation, previous-certificate rerun, or independent review.

## Positive pair in the odd coprime catalog

Fix \(0<a<1\). Take

\[
n=9,\qquad k>9\text{ odd},\qquad 3\nmid k,\qquad l=k+9,
\]

and consider the positive-chart polynomials

\[
A(z)=z^9-a,\qquad B(z)=z^k+bz^3-1,\qquad b\ge0.
\tag{1}
\]

The sequence \(k=2^h-9\), \(h\ge5\), has exactly these properties and gives dyadic cell size \(l=2^h\). Thus the minority count and majority count are both odd and coprime.

Every minority root has modulus \(r_0=a^{1/9}<1\). If

\[
r_0^k+br_0^3<1,
\tag{2}
\]

then the unique positive root of \(B\) is larger than \(r_0\). Every majority root has at least that modulus, by the positive-coefficient root bound. Thus (2) gives strict radial separation. It holds uniformly for large \(k\) on every interval \(0\le b\le Ck^{-1/3}\), with fixed \(C\).

Define the actual root power sums

\[
u_m=\sum_{A(a_i)=0}a_i^m,\qquad
v_m=\sum_{B(b_j)=0}b_j^{-m},
\qquad
\varepsilon(b)=\sum_{m\ge1}u_mv_m.
\tag{3}
\]

They are nonnegative, and the sum converges under (2). Set the coupling by

\[
\boxed{\delta(b)=\frac{2\varepsilon(b)}{9k}.}
\tag{4}
\]

Consequently the scalar identity \(\varepsilon=nk\delta/2\) holds exactly. This is a definition of the coupling for the constructed pair; it does not impose the other stationary equations.

## Exact budget and asymptotic tuning

Let

\[
V_b(z)=\frac{3bz^3+kz^k}{1-bz^3-z^k}.
\]

The reciprocal-majority generating series gives

\[
\varepsilon(b)=\sum_{A(a_i)=0}V_b(a_i).
\tag{5}
\]

For \(b=O(k^{-1/3})\), the denominators in (5) remain uniformly bounded away from zero. Removing the \(z^k\) term changes the sum by \(O(k r_0^k)\), uniformly on such intervals. The nine values \(a_i^3\) consist of the three roots of \(w^3=a\), each repeated three times. Hence, with \(q=ab^3\),

\[
\boxed{
\varepsilon(b)=\frac{27q}{1-q}+O(k r_0^k),
\qquad q=ab^3.
}
\tag{6}
\]

The leading expression follows directly by expanding
\(3bw/(1-bw)\) and summing over those three roots. At \(b=0\), coprimality gives the exact value

\[
\varepsilon(0)=\frac{9k a^k}{1-a^k},
\qquad
\delta(0)=\frac{2a^k}{1-a^k}.
\tag{7}
\]

The generating series in (3) has nonnegative coefficients in \(b\), with a strictly positive \(b^3\) coefficient. Therefore \(\varepsilon(b)\) is continuous and strictly increasing on the separated interval.

In particular, for every fixed \(t>0\) and all sufficiently large \(k\), there is a unique small positive \(b=b_{k,t}\) satisfying

\[
\delta(b_{k,t})=\frac{t}{(k+9)^2}.
\tag{8}
\]

To see existence, (7) is exponentially smaller than the target, while values \(q=C/k\) bracket it for suitable fixed positive \(C\). Equations (6) and (8) give

\[
q_{k,t}=a b_{k,t}^3\sim\frac{t}{6k}.
\tag{9}
\]

No stationary coefficient equation was used in this tuning.

## A retained optical cycle

Use ascending output degree as the common row and column coordinate for the signed coefficient pencil. The minority variation column \(A_i\) has coordinate \(i\), while the majority variation column \(B_j\) has coordinate \(9+j\). The optical principal block deletes exactly coordinates zero and nine.

At frequency \(\theta=1/2\), column normalization gives

\[
\mathcal M_{1/2}D_{1/2}^{-1}=I-N_{1/2},\qquad N_{1/2}\ge0,
\tag{10}
\]

whenever \(0\le\delta<1/(2k)\). Its support contains the directed cycle

\[
1\longrightarrow4\longrightarrow7\longrightarrow10\longrightarrow1.
\tag{11}
\]

The first three edges are minority-column multiplications by the coefficient \(b=[z^3]B\); the last is majority-column multiplication by \(a=-[z^0]A\). Every vertex in (11) is optical. The corresponding normalized multipliers are

\[
\begin{aligned}
U_1&=1+\frac{3(k+12+9\delta)}{(3/2)(15/2-k\delta)},\\
U_4&=1+\frac{3(k+6+9\delta)}{(9/2)(9/2-k\delta)},\\
U_7&=1+\frac{3(k+9\delta)}{(15/2)(3/2-k\delta)},\\
W_1&=1+\frac{9(3+k\delta)}{(k-3/2)(3/2-9\delta)}.
\end{aligned}
\tag{12}
\]

These formulas are direct instances of the two column-normalized expressions in the [optical frequency theorem](finite-beta-optical-frequency-log-convexity-45.md). The cycle product is exactly

\[
\mathcal C_k=ab^3 U_1U_4U_7W_1=qU_1U_4U_7W_1.
\tag{13}
\]

For \(\delta=O(k^{-2})\),

\[
\frac{U_1}{k}\longrightarrow\frac4{15},\qquad
\frac{U_4}{k}\longrightarrow\frac4{27},\qquad
\frac{U_7}{k}\longrightarrow\frac4{15},\qquad W_1\longrightarrow1.
\]

Thus

\[
\boxed{\mathcal C_k\sim\frac{64}{6075}qk^3.}
\tag{14}
\]

A nonnegative matrix dominates the matrix supported only on any one of its directed cycles. Therefore

\[
\rho(N_{1/2})\ge\mathcal C_k^{1/4}.
\tag{15}
\]

For the exactly tuned coupling (8), equations (9) and (14) give

\[
\boxed{
\frac{\mathcal C_k}{k^2}\longrightarrow\frac{32t}{18225}>0.
}
\tag{16}
\]

Consequently \(\rho(N_{1/2})>1\) for large \(k\). This already rules out an implication from the scalar budget and separation to half-frequency M-matrix positivity, even at any fixed positive \(t/l^2\).

## An actual optical singularity below that scale

The same family yields an optical singularity with all the scalar inputs intact. Choose a fixed

\[
C>\frac{6075}{64},\qquad
b_k^+=\left(\frac{C}{ak^3}\right)^{1/3}.
\tag{17}
\]

On \(0\le b\le b_k^+\), retain the exact definition (4). Equations (6) and monotonicity give

\[
0<\delta(b)\le\delta(b_k^+)=\frac{6C}{k^4}(1+o(1)).
\tag{18}
\]

The entire interval remains radially separated and satisfies \(\delta<1/(2k)\). At its upper endpoint, (14) gives

\[
\mathcal C_k(b_k^+)\longrightarrow\frac{64C}{6075}>1,
\qquad \rho(N_{1/2}(b_k^+))>1
\tag{19}
\]

for sufficiently large \(k\).

At \(b=0\), the only nonzero multiplication steps are the monic majority term and the constant minority term. On the full coordinate set \(\{0,\ldots,l-1\}\), their directed support is the permutation

\[
m\longmapsto m+k\pmod l.
\tag{20}
\]

Because \(\gcd(k,l)=\gcd(k,9)=1\), this is one directed cycle. Deleting the two retained coordinates zero and nine breaks it into directed paths. The optical matrix \(N_{1/2}(0)\) is therefore nilpotent, regardless of its positive edge multipliers, and

\[
\rho(N_{1/2}(0))=0.
\tag{21}
\]

The optical entries and their spectral radius are continuous in \(b\). Equations (19) and (21) therefore give a \(b_k^*\in(0,b_k^+)\) with

\[
\boxed{
\rho(N_{1/2}(b_k^*))=1,
\qquad \det\mathcal M_{1/2}(b_k^*)=0,
\qquad \delta_k^*=O(k^{-4}).
}
\tag{22}
\]

The middle conclusion uses Perron's theorem: the spectral radius one is an eigenvalue of the nonnegative matrix. In particular,

\[
l^2\delta_k^*\longrightarrow0.
\tag{23}
\]

This is an optical coefficient-pencil singularity for the constructed nonstationary pair. The coefficient-to-physical Bloch conjugacy requires stationarity, so (22) is not a physical Bloch instability claim.

## Input preserved and input missing

Every pair in the construction has the positive companion tensor used in the annulus theorem. Its trace budget is exactly (4), and its cross-resultant obeys

\[
\det(I-C_A\otimes C_{\widetilde B})
=\exp\left(-\sum_{m\ge1}\frac{u_mv_m}{m}\right)
\ge e^{-\varepsilon(b)}>0.
\tag{24}
\]

The signed Sylvester multiplication map has a nonnegative inverse by separation. The stronger [trace-to-Perron bound](finite-beta-positive-trace-perron-bound-46.md) also applies, since it uses exactly these positive matrix inputs. Thus none of those estimates alone excludes (22).

The missing restriction is concrete. In (1), the coefficient of degree \(k\) in the stationary bilinear equation has the unique contribution \(A_0B_k=-a\), because \(k>9\) is odd and not divisible by three. Its stationary weight is \(-9k(1+\lambda)\), so its residual is \(9ka(1+\lambda)>0\). These pairs cannot solve the stationary system at the displayed positive coupling.

The construction therefore identifies a necessary distinction in the endpoint proof: a bound for optical return cycles must use the stationary recurrence that creates the omitted coefficients, rather than only positivity, root separation, a protected multiplication inverse, and the total harmonic budget. The all-frequency optical theorem remains available once the two actual stationary endpoint estimates are established.
