# Sharp auxiliary-cell certificate

Date: 2026-10-27. Batch 55. The exploration entry and current report opening were read. Keeping the individual vertex rates gives an exact rational maximum for each rectangular Hölder envelope. Optimizing the four Hölder weights gives a further improvement: choose one of the two diagonals from the sign of a single mixed difference, then maximize two concave quadratics over their triangles. This uses the same physical vertex certificates and introduces no new auxiliary vertex, moment solve, or circle estimate.

The formulas below apply to the actual positive finite-\(N\) shape integral through [the exact Hölder theorem](one-nome-auxiliary-convex-cover-52.md). The numerical values listed later are discovery data only. This note contains no numerical worker, new physical interval certificate, or change to an earlier file.

## Actual interpolation

Suppose the four vertices of a rectangular auxiliary cell have genuine bounds

\[
 K_N(v_{ij})\le C_{ij}N^p e^{N^2U_{ij}},
 \qquad i,j\in\{0,1\}.
 \tag{1}
\]

Write \(v=(x_0+h_xt,y_0+h_ys)\), \(0\le t,s\le1\), and set \(q=h_x^2>0\), \(r=h_y^2>0\). Any nonnegative barycentric weights \(w_{ij}\) with the correct mean give

\[
 K_N(v)\le C_*N^p
 \exp\!\left[
 N^2\left\{\sum_{ij}w_{ij}U_{ij}
 +q\,t(1-t)+r\,s(1-s)\right\}\right],
 \quad C_*=\max C_{ij}.
 \tag{2}
\]

The variance term depends only on the two marginals \(t,s\), not on their coupling. Consequently all the improvements below retain the original centered coarea measure, full physical source, and exact affine auxiliary dependence.

## Exact bilinear maximum

For product weights, introduce

\[
 A=U_{10}-U_{00}+q,\qquad
 B=U_{01}-U_{00}+r,\qquad
 C=U_{11}-U_{10}-U_{01}+U_{00}.
 \tag{3}
\]

The envelope is

\[
 E(t,s)=U_{00}+At+Bs+Cts-qt^2-rs^2.
 \tag{4}
\]

Define the one-dimensional exact maximum

\[
 \Phi_q(z)=\max_{0\le t\le1}(zt-qt^2)
 =
 \begin{cases}
 0,&z\le0,\\
 z^2/(4q),&0\le z\le2q,\\
 z-q,&z\ge2q.
 \end{cases}
 \tag{5}
\]

The maximum on the four edges is

\[
 M_{\partial}=
 \max\left\{
 U_{00}+\Phi_q(A),\
 U_{01}+\Phi_q(A+C),\
 U_{00}+\Phi_r(B),\
 U_{10}+\Phi_r(B+C)
 \right\}.
 \tag{6}
\]

These edge maxima already include all four vertices. Set

\[
 D=4qr-C^2,\qquad
 n_t=2rA+CB,\qquad n_s=CA+2qB.
 \tag{7}
\]

If \(D>0\), \(0\le n_t\le D\), and \(0\le n_s\le D\), include the additional candidate

\[
 M_{\rm int}
 =U_{00}+\frac{rA^2+CAB+qB^2}{D}.
 \tag{8}
\]

Otherwise omit it. The exact whole-square maximum is the maximum of (6) and the eligible candidate (8).

Indeed, the Hessian is \(\left(\begin{smallmatrix}-2q&C\\C&-2r\end{smallmatrix}\right)\). When \(D>0\), its unique stationary point is \((n_t/D,n_s/D)\), and (8) is its value. When \(D<0\), no interior local maximum is possible. When \(D=0\), an interior stationary maximum extends along a null direction to the boundary; the edge calculation already includes its value. Thus the singular case needs no inverse or limiting convention.

For the existing half-unit cells, \(q=r=1/4\), so \(D=1/4-C^2\). Every branch and candidate in (5)–(8) is rational whenever the input upper rates are rational.

## Better four-vertex weights

The complete family of weights with the required marginals is

\[
 w_{11}=\lambda,\quad w_{10}=t-\lambda,\quad
 w_{01}=s-\lambda,\quad w_{00}=1-t-s+\lambda,
 \qquad
 \max(0,t+s-1)\le\lambda\le\min(t,s).
 \tag{9}
\]

Its envelope differs from (4) only by replacing \(Cts\) with \(C\lambda\). Hence the best four-vertex Hölder bound uses

\[
 \lambda_*=
 \begin{cases}
 \max(0,t+s-1),&C\ge0,\\
 \min(t,s),&C\le0.
 \end{cases}
 \tag{10}
\]

When \(C\ge0\), choose the diagonal joining \(v_{10}\) to \(v_{01}\). When \(C\le0\), choose the diagonal joining \(v_{00}\) to \(v_{11}\). At \(C=0\), either choice gives the same envelope. Formula (10) is pointwise no larger than the product-weight envelope, and is optimal among all four-vertex Hölder weight choices.

There is a finite rational maximum formula for this sharper bound as well. Retain the four edge maxima (6), add the diagonal maximum from the following table, and add each eligible triangle-interior candidate.

| Selected diagonal | Diagonal maximum |
| --- | --- |
| \(v_{10}\) to \(v_{01}\) | \(U_{01}+\Phi_{q+r}(U_{10}-U_{01}+q+r)\) |
| \(v_{00}\) to \(v_{11}\) | \(U_{00}+\Phi_{q+r}(U_{11}-U_{00}+q+r)\) |

On each triangle the envelope has the form \(d+at+bs-qt^2-rs^2\). Its only possible interior maximizer is

\[
 t_*=\frac{a}{2q},\qquad s_*=\frac{b}{2r},
 \qquad
 V_*=d+\frac{a^2}{4q}+\frac{b^2}{4r}.
 \tag{11}
\]

Include \(V_*\) precisely when \((t_*,s_*)\) belongs to the triangle shown below; otherwise omit it.

| Diagonal | Triangle | \(d\) | \(a\) | \(b\) |
| --- | --- | --- | --- | --- |
| \(v_{10}\) to \(v_{01}\) | \(0\le t,s\le1,\ t+s\le1\) | \(U_{00}\) | \(A\) | \(B\) |
| \(v_{10}\) to \(v_{01}\) | \(0\le t,s\le1,\ t+s\ge1\) | \(U_{00}-C\) | \(A+C\) | \(B+C\) |
| \(v_{00}\) to \(v_{11}\) | \(0\le t\le s\le1\) | \(U_{00}\) | \(A+C\) | \(B\) |
| \(v_{00}\) to \(v_{11}\) | \(0\le s\le t\le1\) | \(U_{00}\) | \(A\) | \(B+C\) |

Each triangle has a negative definite diagonal Hessian. Its maximum is therefore among its three edge maxima and its eligible stationary point. Combining the two triangles proves the rule. There are at most seven scalar candidates: four outer edges, one diagonal, and two interior points.

One may also fix either diagonal in advance and use its two rows regardless of the sign of \(C\). The result remains a valid Hölder bound; selecting the sign in (10) gives the smaller pointwise envelope.

## Outward arithmetic

Replace every vertex interval by a certified rational upper endpoint \(U_{ij}\), then perform the finite calculation above exactly. Suitable inputs include outward-rounded decimal strings or the exact rational values of already outward-rounded binary floating-point numbers. A denominator-limited rational approximation must itself be rounded upward.

No interval inversion is required: compute \(A,B,C,D\), eligibility tests, and candidate values from these fixed rational upper endpoints. This avoids an ambiguous determinant interval near \(D=0\). The final maximum can be stored as a rational number, with any displayed decimal rounded upward.

The [exact rational triangle helper](one-nome-auxiliary-triangle-bound-55.py) implements the corresponding finite candidate calculation with Fraction arithmetic. It is the cell-certificate interface once its inputs are genuine outward physical vertex bounds. Applying it to discovery inputs proves only the stated rational interpolation envelope of those inputs.

This is rigorous because all Hölder weights are nonnegative. Increasing any vertex upper rate can only increase a valid cell envelope. The pointwise minimum over allowed weights and its whole-cell maximum are also coordinatewise nondecreasing. Thus a single calculation at the upper endpoint vector controls every rate vector inside the supplied intervals, even when the maximizing point or optimal diagonal changes.

The same argument includes all physical tail, finite-arithmetic, radial-enclosure, and circle-partition errors: they must first be included in the corresponding vertex upper rates. The cell stage introduces only the exact geometric variance in (2).

## Discovery consequence

Applying the optimized two-triangle rule to the current rates in [the middle-region discovery data](one-nome-middle-fixed-witness-discovery-55.json) gives the following approximate whole-cell maxima supplied by the numerical discovery.

| Actual radius | Largest optimized triangle-cell value |
| --- | ---: |
| \(0.6\) | \(+0.033555263\) |
| \(0.65\) | \(-0.001086524\) |
| \(0.675\) | \(-0.019047660\) |
| \(0.71\) | \(-0.044896368\) |
| \(0.72\) | \(-0.054224127\) |
| \(0.73\) | \(-0.070983348\) |
| \(0.74\) | \(-0.085664504\) |

These are discovery values, not outward physical bounds. The improvement removes the previous positive bilinear indicator at \(r=0.65\), which was approximately \(+0.00731354\), without changing any vertex witness. The \(r=0.6\) indicator remains positive with these data.

## Common target slack

For a fixed cell rule, write \(M(U)\) for its exact maximum. This notation may denote the bilinear rule, either fixed triangulation, or the optimized diagonal rule. Every one obeys

\[
 U\le V\ \Longrightarrow\ M(U)\le M(V),\qquad
 M(U+\eta\mathbf1)=M(U)+\eta,
 \tag{12}
\]

and consequently

\[
 |M(U)-M(V)|\le\|U-V\|_\infty.
 \tag{13}
\]

The translation identity is exact because the weights sum to one. It gives a direct certification budget. If preliminary rational targets \(u\) have maximum cell value \(-m<0\), then all common-inflation targets \(T_j=u_j+\eta\), \(0\le\eta<m\), retain the whole-cell margin \(m-\eta\). Actual circle certificates must subsequently prove \(V_j\le T_j\).

For planning only, the supplied \(r=0.65\) discovery values allow common inflation \(1/4000\), leaving an approximate triangle-cell value \(-0.000836524\). At \(r=0.675\), common inflation \(0.003\) leaves approximately \(-0.016047660\), which is below \(-1/64\). These arithmetic planning margins become physical claims only after the complete vertex certificates and final rational cell check pass.

## Unequal target allocation

For the bilinear rule, or for a triangulation fixed separately on each cell, \(M_c(U)\) is convex in its vertex upper rates: it is a maximum of affine barycentric expressions. This yields a simple adaptive allocation without a coupled optimizer.

Choose a desired cell rate \(-\delta<0\) and preliminary rational caps \(u_j\) with \(M_c(u)<-\delta\) on every cell. For each vertex \(j\), choose a nonnegative rational increment \(d_j\) satisfying

\[
 M_c(u+d_je_j)\le-\delta
 \quad\hbox{for every cell incident to }j.
 \tag{14}
\]

The largest admissible increment can be approached from below by monotone rational bisection on \(0\le d_j\le-\delta-u_j\), using the exact finite candidate evaluator. No numerical matrix or circle calculation is involved.

Choose weights \(\alpha_j\ge0\) such that

\[
 \sum_{j\in c}\alpha_j\le1
 \quad\hbox{for every cell }c,
 \qquad
 T_j=u_j+\alpha_jd_j.
 \tag{15}
\]

Convexity proves \(M_c(T)\le-\delta\). Indeed, within cell \(c\), the target vector is the convex combination of \(u\) and the four individually feasible vectors \(u+d_je_j\), with weights \(1-\sum_{j\in c}\alpha_j\) and \(\alpha_j\).

The uniform choice \(\alpha_j=1/4\) is sufficient. For positive priority weights \(w_j\), the local rule

\[
 \alpha_j=
 \frac{w_j}{\max_{c\ni j}\sum_{k\in c}w_k}
 \tag{16}
\]

also satisfies (15). Larger weights can be assigned to vertices whose whole-circle enclosure is expensive. If a desired increment \(e_j\) is known and \(d_j>0\), one may instead take \(w_j=e_j/d_j\) and include \(1\) in the denominator's maximum; this never grants more than \(e_j\). Set \(\alpha_j=0\) when \(d_j=0\).

If the better diagonal is selected from preliminary rates, freeze that diagonal during this convex allocation. The pointwise optimized-diagonal maximum remains monotone and obeys (12)–(13), but need not be convex in \(U\). A final reselection of the better diagonal is safe and can only improve the already valid fixed-triangulation bound.

During circle certification, stop refining a vertex once its complete outward bound \(V_j\le T_j\). Replacing \(T_j\) by the smaller achieved \(V_j\) releases margin for unfinished vertices; their admissible increments can then be recomputed. The final implication requires only the actual inequalities \(V_j\le T_j\) and the exact cell check. Preliminary discovery values used to propose \(u\) are never treated as certified physical upper bounds.

## Integrated consequence

Once every actual vertex certificate has passed its individual cap and all exact cell maxima are at most \(-\delta\), the finite-\(N\) Hölder theorem gives the same whole-cell exponent \(-\delta\), with prefactor \(C_*N^p\). The established auxiliary localization and finite cell area then give the usual \(O(N^{p+2}e^{-\delta N^2})\) bound. For the current positive-moment comparison \(p=4\), this is \(O(N^6e^{-\delta N^2})\). No blanket \(1/8\) penalty is added after (4) or (10), because their variance term has already been included exactly.
