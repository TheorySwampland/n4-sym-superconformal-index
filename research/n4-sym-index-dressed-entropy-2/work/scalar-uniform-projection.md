# An exact reference for uniform scalar pressure

Date: 2026-10-28. Status: exact complete-trace reduction with an explicit physical activity radius; the required uniform signed bound is not proved. This is neither a confinement theorem nor an obstruction to confinement.

Choosing the actual angular nome as the Macdonald reference parameter puts every residual activity strictly inside the unit disk at the fixed transverse radius \(t=2/9>e^{-\pi/2}\), uniformly over all four physical phases. The reference normalization and every rank multiplier have subquadratic logarithmic cost. The remaining problem is the completed product trace of two noncommuting operators. Its small individual spectra do not supply a bound on that signed trace.

## Exact physical reference

The [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. Retain the original independent variables \((x,u,v,p)\), the balance relation \(q=xuv/p\), and
\[
 f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
                   {(1-p^m)(1-q^m)}.
 \tag{1}
\]
Use the actual \(p\), including its phase, as the ordinary Macdonald derivative parameter. Define
\[
 b_m=\frac{x^m-p^m}{1-p^m},\qquad
 a_m=\frac{1-x^m}{1-p^m},\qquad
 H_m=1-\frac{(1-u^m)(1-v^m)}{1-q^m}.
\]
Then
\[
 \boxed{
 H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},
 \qquad f_m=b_m+a_mH_m.}
 \tag{2}
\]
No original fugacity has been specialized, and all four independent phases remain free.

The finite and stable Macdonald norm identities used in [cohomological-assembly.md](cohomological-assembly.md) give
\[
 D_N(x)I_N(x,u,v,p)
 =R_N(p,x)e^{-G}\,
       \operatorname{Tr}^{\mathrm{comp}}
                \bigl(C_N(p,x)T_H\bigr),
\]
\[
 D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
 R_N(p,x)=\frac{(px;p)_\infty}{(px^N;p)_\infty},
 \qquad G=\sum_{m\ge1}\frac{a_mH_m}{m}.
 \tag{3}
\]
The trace is initially the finite-rank Macdonald diagonal expansion, coefficientwise in its source, and is completed by the original marked matrix integral. This defines its analytic continuation to the physical source. No absolute convergence of the unrestricted Macdonald shape sum is assumed here.

In the Macdonald basis with parameters \((p,x)\), the rank operator has multiplier
\[
 d_{N,\lambda}(p,x)
 =\prod_{(i,j)\in\lambda}
       \frac{1-p^{j-1}x^{N-i+1}}
            {1-p^jx^{N-i}}
 \quad(\ell(\lambda)\le N),
 \tag{4}
\]
and zero on longer partitions. The physical substitution acts on power sums by
\[
 T_Hp_\nu=H_\nu p_\nu,\qquad
 H_\nu=\prod_mH_m^{\nu_m}.
\]
At complex \(p,x\), these are distinct diagonalizations. Formula (3) is a signed assembly, with the original \(SU(N)\) singlet factor retained.

The analytic continuation of the exact reference partition is legitimate on \(|p|,|x|<1\):
\[
 Z_N^{\mathrm{ref}}
 =\prod_{j=2}^N
       \frac{(px^{j-1};p)_\infty}{(x^j;p)_\infty}
 =\frac{R_N(p,x)}{D_N(x)}.
 \tag{5}
\]
The denominators in the displayed finite-rank formulas do not vanish in this strict domain.

## Explicit physical activity radius

On the full physical torus
\[
 |x|=r<1,\qquad |u|=|v|=|p|=t<1,\qquad |q|=rt\le t,
\]
equation (2) gives
\[
 |H_m|\le B(t^m),\qquad
 B(t)=\frac{3t+t^2}{1-t}.
 \tag{6}
\]
Moreover \(B(t^m)\le B(t)^m\). Indeed
\[
 B(t)=t\left(3+\frac{4t}{1-t}\right),
\]
and the factor in parentheses is increasing and at least one.

The condition \(B(t)<1\) is exactly
\[
 t<\sqrt5-2.
\]
In particular, at the explicit fixed radius \(t=2/9\),
\[
 \boxed{
 B(2/9)=\frac{58}{63}<1,\qquad
 |H_m|\le(58/63)^m}
 \tag{7}
\]
uniformly over the entire four-phase torus. Hence every power-sum eigenvalue of the source operator in homogeneous symmetric-function degree \(D\) has modulus at most \((58/63)^D\).

This radius exceeds the proposed threshold \(e^{-\pi/2}\). An elementary exact check is
\(\pi>31/10\) and
\[
 e^{31/20}>
 1+\frac{31}{20}+\frac{(31/20)^2}{2}
 +\frac{(31/20)^3}{6}+\frac{(31/20)^4}{24}
 >\frac92,
\]
which implies \(e^{-\pi/2}<2/9\). No numerical optimization is used.

## Uniform reference and rank bounds

Put
\[
 M_t=\prod_{j\ge1}\frac{1+t^j}{1-t^j},\qquad K_t=2M_t.
\]
Both constants are finite. For \(|p|\le t\), \(|x|\le1\), equation (3) gives
\[
 M_t^{-1}\le |R_N(p,x)|\le M_t.
 \tag{8}
\]
Indeed, the numerator and denominator factors have moduli between \(1-t^j\) and \(1+t^j\), and the same argument applies to the reciprocal.

Every column in (4) has at most \(N\) cells. Therefore
\[
 \boxed{
 |d_{N,\lambda}(p,x)|
 \le
 \left[\prod_{j\ge1}
       \frac{1+t^{j-1}}{1-t^j}\right]^N
 =K_t^N,}
 \tag{9}
\]
uniformly in the partition degree and scalar phase. This is a bound on the exact rank multipliers, not an operator-norm assertion in a metric where \(T_H\) is also normal.

The constants are explicit:
\[
 \log M_t
 \le2\sum_{j\ge1}\frac{t^j}{1-t^j}
 \le\frac{2t}{(1-t)^2}.
\]
At \(t=2/9\),
\[
 \log M_t\le\frac{36}{49},\qquad
 \log K_t\le\log2+\frac{36}{49}.
 \tag{10}
\]

The complete new singlet exponential also has a rank-independent bound. Equations (2) and (7) give
\[
 \sum_m\frac{|a_mH_m|}{m}
 \le\frac{2}{1-t}
       \sum_m\frac{B(t)^m}{m}.
\]
Thus, at \(t=2/9\),
\[
 \boxed{|G|\le\frac{18}{7}\log\frac{63}{5}.}
 \tag{11}
\]
This includes every source mode and the physical dependent fugacity.

Finally take \(r_N=e^{-\tau/N^2}\). Uniformly over the scalar phase,
\[
 \prod_{j=2}^N(1-r_N^j)\le |D_N(x)|\le2^{N-1},
 \qquad
 \bigl|\log|D_N(x)|\bigr|
 =O_\tau(N\log(N+1)).
 \tag{12}
\]
Equations (8), (11), and (12) prove that the scalar, reference, and singlet factors in (3) have uniformly subquadratic logarithmic cost in both directions.

## Remaining signed estimate

Let
\[
 \mathcal T_N(x,u,v,p)
 =\operatorname{Tr}^{\mathrm{comp}}
       \bigl(C_N(p,x)T_H\bigr).
\]
At \(t=2/9\), equation (3) and the two-sided bounds above imply
\[
 \frac1{N^2}\log\left(1+
       \sup_{\mathbb T^4}|I_N|\right)
 -
 \frac1{N^2}\log\left(1+
       \sup_{\mathbb T^4}|\mathcal T_N|\right)
 \longrightarrow0.
 \tag{13}
\]
The suprema are on the same original physical torus, including \(q=xuv/p\).

Thus the desired uniform subquadratic bound is exactly the same question for one completed Macdonald product trace whose source eigenvalues decay geometrically as in (7), while the rank multipliers satisfy (9). These estimates do not prove the product-trace bound. The two operators are not diagonal in the same positive orthonormal basis at generic complex \(p,x\), and no complete contraction of their biorthogonal matrix elements has been established.

In particular, replacing the completed trace by a sum of the moduli of its shape entries, or multiplying bounds on the separate eigenvalues as though the operators commuted, would be an unproved step. No such replacement is made here. Nor is failure of that replacement evidence for positive signed pressure.

The covariance comparison on a finite mode set does not close this gap: its condition \(|g_m|<1-\operatorname{Re}x^m\) degenerates near moving scalar resonances. The present reference removes that particular activity restriction but leaves the complete nonnormal assembly unevaluated. A full signed bound for (13), or an actual signed deconfinement theorem in this radius range, is still needed.

No uniform-index bound, coefficient counterexample, or signed-pressure obstruction is claimed. The formulas are recorded as an exact route with a concrete radius and a precisely identified missing estimate.
