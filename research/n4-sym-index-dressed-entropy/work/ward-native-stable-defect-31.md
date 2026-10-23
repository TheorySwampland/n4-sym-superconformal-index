# Stable packet and finite-rank defect

Date: 2026-10-23. The generic normalized-packet positivity conjecture remains open. This note derives its positive coefficientwise stable-rank limit, the first finite-rank correction, an exact second-geometric-degree reduction, and rank-uniform obstructions to replacing the proposed denominator \((1-h)^{2r}\) by \((1-h)^r\). These are complete finite-rank identities; none is an entropy-window theorem.

## Stable product

Use the packet of [ward-native-normalized-packet-conjecture-30.md](ward-native-normalized-packet-conjecture-30.md):

\[
\mathcal S_{N,r}=\frac1{(h;h)_\infty}
\int_{U(N)}X_1^r\exp\!\left(\sum_{m\ge1}\frac{f_mX_m}{m}\right)dU,
\quad
f_m=1-\frac{(1-q^m)(1-u^m)}{1-h^m}.
\]

Write

\[
\mathcal F_{N,r}=\frac{\mathcal S_{N,r}}{(1-h)^{2r}},
\qquad
\mathcal G_{N,r}=\frac{\mathcal S_{N,r}}{(1-h)^r}.
\tag{1}
\]

The conjecture concerns \(\mathcal F\). The weaker normalization \(\mathcal G\) is only a diagnostic here.

For a partition \(\lambda\), let \(z_\lambda=\prod_m m^{m_m(\lambda)}m_m(\lambda)!\), \(f_\lambda=\prod_m f_m^{m_m(\lambda)}\), and

\[
H_N(\gamma)=\sum_{\substack{\mu\vdash|\gamma|\\\ell(\mu)\le N}}
\chi^\mu(\gamma)^2.
\]

The full source-marked Haar expansion is

\[
\int X_1^r\exp\!\left(\sum_m\frac{f_mX_m}{m}\right)dU
=\sum_\lambda\frac{f_\lambda}{z_\lambda}
H_N(\lambda\cup1^r).
\tag{2}
\]

The source adds \(r\) fixed points to the cycle type. It does not restrict the bath partitions. Since \(f_m\) has minimum total \((q,u,h)\)-degree \(m\), every coefficient of total degree \(d\) is stable once \(N\ge d+r\).

In the stable range, character orthogonality gives \(H_\infty(\lambda\cup1^r)=z_{\lambda\cup1^r}\). If \(a=m_1(\lambda)\), the ratio of centralizers is \((a+r)!/a!\), so summing the fixed-point multiplicity yields

\[
\sum_{a\ge0}\frac{(a+r)!}{a!}f_1^a
=\frac{r!}{(1-f_1)^{r+1}}.
\]

Every other cycle length contributes \((1-f_m)^{-1}\). Consequently

\[
\boxed{
\mathcal S_{\infty,r}
=\frac{r!(1-h)^r}
{(q;q)_\infty(u;u)_\infty(1-q)^r(1-u)^r},
}
\]

\[
\boxed{
\mathcal F_{\infty,r}
=\frac{r!}
{(q;q)_\infty(u;u)_\infty(1-q)^r(1-u)^r(1-h)^r}.
}
\tag{3}
\]

Thus every stable coefficient of the proposed normalized packet is nonnegative. For fixed \(r\le N\), this settles all coefficients of total degree at most \(N-r\). It does not control a box with degree growing past that bound. Also \(\mathcal G_{\infty,r}\) is independent of \(h\), so its positive-geometric-degree coefficients are entirely finite-rank effects.

## First rank correction

Let \(0\le r\le N\), and set \(k=N+1-r\). At total cycle size \(|\lambda|+r=N+1\), exactly one representation is omitted by the rank restriction: the sign representation \((1^{N+1})\). Its character square is one on every cycle type. Therefore the first nonzero homogeneous correction is

\[
[\text{degree }k](\mathcal F_{N,r}-\mathcal F_{\infty,r})
=-[\text{degree }k]\sum_{\lambda\vdash k}\frac{f_\lambda}{z_\lambda}.
\]

Put \(H_j(q,u)=\sum_{a=0}^j q^a u^{j-a}\), and \(H_{-1}=0\). The leading power sums are \(q^m+u^m-h^m\), whose complete-function series is

\[
\exp\!\left(\sum_{m\ge1}\frac{(q^m+u^m-h^m)v^m}{m}\right)
=\frac{1-hv}{(1-qv)(1-uv)}.
\]

Hence

\[
\boxed{
\mathcal F_{N,r}-\mathcal F_{\infty,r}
=-H_k(q,u)+hH_{k-1}(q,u)+O_{\ge k+1}.
}
\tag{4}
\]

Here \(O_{\ge j}\) means terms of total degree at least \(j\). The same leading correction applies to \(\mathcal G\), because the two normalizing factors have constant term one. Already this first defect has both signs. Thus a proof of generic positivity cannot simply declare every finite-rank correction positive.

## Second geometric coefficient

For comparison with [the complete first-geometric-degree proof](ward-native-first-normalized-deformation-31.md), the next degree has the following exact reduction. This formula was also obtained by the parallel deformation route; no independent positivity conclusion is asserted for it. Define rational-face functions

\[
R_{N,r}(q,u)=\int X_1^r
\exp\!\left[\sum_{m\ge1}\frac{q^m+u^m-q^mu^m}{m}X_m\right]dU,
\]

\[
T_{N,r}(q,u)=\int X_1^rX_2
\exp\!\left[\sum_{m\ge1}\frac{q^m+u^m-q^mu^m}{m}X_m\right]dU.
\]

Set \(a=(1-q)(1-u)\) and \(b=(1-q^2)(1-u^2)\). Expanding the logarithmic deformation and the scalar normalization through \(h^2\) gives

\[
\boxed{
[h^2]\mathcal F_{N,r}
=(2r^2+3r+2)R_{N,r}
-(2r+2)aR_{N,r+1}
+\frac{a^2R_{N,r+2}-bT_{N,r}}2.
}
\tag{5}
\]

It retains every \(q,u\) degree. In contrast with first order in \(h\), the right side involves the paired second-cycle source \(X_2\). Positivity of separate scalar-source packets does not by itself determine the sign of this coupled expression.

## Generic obstruction for the weaker normalization

For every \(N\ge3\), already at source degree \(r=1\),

\[
\boxed{[q\,u^{N-2}h^2]\mathcal G_{N,1}=-1.}
\tag{6}
\]

The \(q\leftrightarrow u\) image is another witness. This is a statement about the complete bath and both nonzero flavor degrees. It is not the negative fixed-bath example from the previous batch. It proves that the proposed exponent \(2r\) cannot be reduced to \(r\), even at \(r=1\). It does not prove positivity at exponent \(2r\), and it is not a sharpness statement over arbitrary real exponents.

Here is a direct derivation. Introduce

\[
C_j[f]=[v^j]\exp\!\left(\sum_{m\ge1}\frac{f_mv^m}{m}\right),
\qquad L=q+u-h,
\]

\[
B=(q+u)h-h^2-qu,
\qquad f_1=L+B+O_{\ge3}.
\]

Here \(L\) is a virtual alphabet: its \(m\)-th power sum is \(q^m+u^m-h^m\), rather than the ordinary power \((q+u-h)^m\). At cycle size \(|\lambda|=N\), the missing sign representation contributes \(-C_N[f]\). At \(|\lambda|=N+1\), the missing representations are the sign representation and the conjugate of the standard representation. On the source-marked cycle type \(\lambda\cup1\), the latter has character square \(m_1(\lambda)^2\). Differentiating the fixed-point cycle index therefore gives the complete correction through total degree \(N+1\):

\[
\Delta T=-C_N[f]
-C_{N+1}[f]-f_1C_N[f]-f_1^2C_{N-1}[f]
+O_{\ge N+2}.
\tag{7}
\]

Only \(f_1\) has a correction one degree above its leading part. Hence

\[
C_N[f]=C_N[L]+BC_{N-1}[L]+O_{\ge N+2},
\quad C_j[L]=H_j-hH_{j-1}.
\]

The weaker scalar normalization at \(r=1\) begins with \(1+2h\). Since the stable weak packet has no positive \(h\) degree, the target coefficient is the degree-\(N+1\) coefficient of

\[
-BC_{N-1}[L]-C_{N+1}[L]-LC_N[L]
-L^2C_{N-1}[L]-2hC_N[L].
\tag{8}
\]

The five displayed terms contribute respectively \(3,0,-1,-5,2\) to \([q u^{N-2}h^2]\). Their sum is \(-1\), proving (6).

## Critical source obstruction on the axis

A second family isolates source-induced finite-rank effects. On \(q=u=0\), define the exact Haar moments

\[
M_j=\int X_1^j dU,
\qquad V_j=\int X_1^jX_2 dU.
\]

Direct expansion through \(h^2\) gives

\[
[h]\mathcal G_{N,r}=(r+1)M_r-M_{r+1},
\]

\[
[h^2]\mathcal G_{N,r}
=\frac{(r^2+3r+4)M_r-2(r+2)M_{r+1}+M_{r+2}-V_r}{2}.
\tag{9}
\]

At \(r=N\), the only missing representation at size \(N+1\) is the sign representation. At size \(N+2\), the missing shapes are \((1^{N+2})\) and \((2,1^N)\). Thus

\[
M_N=N!,\quad M_{N+1}=(N+1)!-1,
\]

\[
M_{N+2}=(N+2)!-1-(N+1)^2,
\quad V_N=2N!-1-(N-1)^2.
\]

The last character square follows because the standard character is the number of fixed points minus one. Substitution into (9) yields

\[
\boxed{
\mathcal G_{N,N}(0,h,0)
=N!+h+(2-N)h^2+O(h^3).
}
\tag{10}
\]

For \(N\ge3\) this gives a negative coefficient at every rank. It extends the known \(N=3,r=3\) witness. The strong normalization remains compatible with positivity: multiplying (10) by \((1-h)^{-N}\) gives

\[
[h^2]\mathcal F_{N,N}(0,h,0)
=2+\frac{N(N+1)}2N!>0.
\]

The next source layer has an explicit stronger defect:

\[
\boxed{
\mathcal G_{N,N+1}(0,h,0)
=(N+1)!-1+N(N+1)h
-\frac{N(N+1)(2N-5)}2h^2+O(h^3).
}
\tag{11}
\]

For \(N\ge3\), its negative second coefficient is of order \(-N^3\). To verify (11), the additional omitted shapes at size \(N+3\) are the four shapes whose transposes are

\[
(n),\quad(n-1,1),\quad(n-2,1,1),\quad(n-2,2),
\qquad n=N+3.
\]

Their dimensions are

\[
1,\quad N+2,\quad\frac{(N+1)(N+2)}2,
\quad\frac{N(N+3)}2.
\]

At the cycle type \((2,1^{N+1})\), their character squares are the squares of

\[
1,\quad N,\quad\frac{(N-2)(N+1)}2,
\quad\frac{N(N-1)}2.
\]

The two latter character formulas follow respectively from the exterior square of the standard representation and from the permutation representation on two-element subsets minus the permutation representation on singletons. Inserting these omissions into (9) proves (11).

## Scope

The stable product (3) and first correction (4) supply exact rank/source benchmarks for a character-based coefficient implementation. Equations (6), (10) and (11) identify concrete finite-rank mechanisms that require more normalization than the stable-rank formula alone suggests. Equation (5) gives an exact all-flavor reduction of the next unresolved geometric degree.

All negative coefficients here belong to \(\mathcal G\), not the conjectured \(\mathcal F\). They are therefore structural obstructions to a weaker route, not counterexamples to the generic normalized-packet conjecture or to the original superconformal-index entropy statement.
