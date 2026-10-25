# A positive envelope for optical frequency feedback

Date: 2026-10-25. Batch 45. In the positive escaping-cell chart, the two normalized cross-color maps have opposite frequency monotonicity. After the exact Gamma scaling of the triangular blocks, this gives a positive operator envelope throughout \(0\le\theta\le1/2\). A spectral-radius bound for that envelope is sufficient for the optical block to be a nonsingular M-matrix at every frequency in that interval. Physical frequency reflection treats the other half once the retained full determinant is controlled.

The envelope is a quantitative option. The separate [column-normalized log-convexity theorem](finite-beta-optical-frequency-log-convexity-45.md) gives the stronger qualitative reduction to the two endpoint optical M-matrix conditions. Neither criterion is verified uniformly over the growing catalog here, and optical invertibility still leaves the retained two-dimensional Schur determinant to control.

The inputs are the [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md) and [triangular frequency comparison](finite-beta-bloch-triangular-frequency-comparison-45.md). The [entry](../ENTRY.md) was reread in full. This is a new analytic derivation, with no computation subprocess, previous-certificate rerun, or independent review. The deduction awaits separate independent review.

## Optical block and cross map

Let \(1\le n\le k\), \(l=n+k\), \(\lambda=1+\delta\), and assume the actual real cell is in the positive chart

\[
A=z^n-\sum_{r=1}^n\alpha_rz^{n-r},
\qquad
B=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,
\qquad \alpha_r,\beta_q\ge0.
\]

Use \(\beta_0=1\), and put

\[
d=k\delta,\qquad e=n\delta,\qquad c=\lambda l,
\qquad 0\le\delta<1/(2k),\qquad0\le\theta\le1/2.
\tag{1}
\]

Delete only the two rows and columns associated with the constant coefficients \(A_0,B_0\) from \(\mathcal D_\theta=-H_\theta\operatorname{diag}(-I_n,I_k)\). This gives the \((l-2)\)-dimensional optical elimination block \(\mathcal M_\theta\). Its positive diagonal pivots, in deficit notation, are

\[
D_A(p,\theta)=(n-p+\theta)(p-d-\theta),
\quad1\le p<n,
\]

\[
D_B(h,\theta)=(h-\theta)(k-h-e+\theta),
\quad1\le h<k.
\tag{2}
\]

After row normalization, write

\[
\mathcal L_\theta=
\begin{pmatrix}
I-U_\theta&-V_\theta\\
-W_\theta&I-Z_\theta
\end{pmatrix}.
\tag{3}
\]

Here \(U_\theta\) and \(Z_\theta\) are nonnegative strictly triangular matrices, while \(V_\theta,W_\theta\) are the nonnegative cross maps. Their entries are

\[
(V_\theta)_{p,q}
=\alpha_r\left[1+
\frac{c(r-p+\theta)}{D_A(p,\theta)}\right],
\qquad r=k+p-q\in\{1,\ldots,n\},
\tag{4}
\]

and

\[
(W_\theta)_{h,r}
=\beta_{h-r}\left[1+
\frac{c(r-\theta)}{D_B(h,\theta)}\right],
\qquad 1\le r<n,\quad r\le h.
\tag{5}
\]

Entries outside the displayed index ranges vanish. The two constant-coefficient directions have not been discarded from the full spectral problem; they remain in its final Schur matrix.

## Opposite cross monotonicity

For a nonzero entry in (4), set \(v=r-p=k-q\). Then \(1\le v\le n-p\), and its nonconstant factor is

\[
\frac{v+\theta}{(n-p+\theta)(p-d-\theta)}.
\]

The ratio \((v+\theta)/(n-p+\theta)\) is nondecreasing in \(\theta\), and \((p-d-\theta)^{-1}\) increases. Therefore

\[
V_\theta\text{ is entrywise nondecreasing in }\theta.
\tag{6}
\]

For (5), the relevant factor is

\[
\frac{r-\theta}{(h-\theta)(k-h-e+\theta)}.
\]

Since \(r\le h\), the first ratio \((r-\theta)/(h-\theta)\) is nonincreasing, and the remaining reciprocal also decreases. Hence

\[
W_\theta\text{ is entrywise nonincreasing in }\theta.
\tag{7}
\]

This opposite monotonicity is exact. It does not make their product monotone.

## Normalized Gamma weight

Normalize the positive Gamma weights to equal one at the first index:

\[
\phi_A(p,\theta)
=\prod_{j=1}^{p-1}\left(1-\frac{\theta}{j-d}\right),
\qquad
\phi_B(h,\theta)
=\prod_{j=2}^{h}\frac{j}{j-\theta}.
\tag{8}
\]

Empty products are one. These weights differ from those in the triangular comparison only by a scalar on each color block, so the internal and resolvent comparisons remain valid. Put \(\Phi_A=\operatorname{diag}(\phi_A)\), \(\Phi_B=\operatorname{diag}(\phi_B)\), and use a tilde for the resulting positive diagonal similarity. In particular,

\[
\widetilde V_\theta=\Phi_A^{-1}V_\theta\Phi_B,
\qquad
\widetilde W_\theta=\Phi_B^{-1}W_\theta\Phi_A.
\tag{9}
\]

Each \(\phi_A\) decreases with \(\theta\), whereas each \(\phi_B\) increases. Equations (6)–(9) consequently give

\[
\boxed{
\widetilde V_\theta\text{ increases entrywise},
\qquad
\widetilde W_\theta\text{ decreases entrywise}.
}
\tag{10}
\]

Let

\[
R_A=(I-U_0)^{-1},\qquad R_B=(I-Z_0)^{-1}.
\]

These are finite nonnegative triangular sums; their existence requires no optical M-matrix hypothesis. The triangular comparison proves

\[
(I-\widetilde U_\theta)^{-1}\le R_A,
\qquad
(I-\widetilde Z_\theta)^{-1}\le R_B
\tag{11}
\]

entrywise throughout (1).

## A complete-interval certificate

For \(0\le a\le b\le1/2\), define the nonnegative matrix on the \((n-1)\)-dimensional minority optical space

\[
\boxed{
Q_{[a,b]}
=R_A\widetilde V_bR_B\widetilde W_a.
}
\tag{12}
\]

The exact transformed return operator is

\[
Q_\theta
=(I-\widetilde U_\theta)^{-1}
\widetilde V_\theta
(I-\widetilde Z_\theta)^{-1}
\widetilde W_\theta.
\]

All factors are nonnegative. Equations (10)–(11) prove

\[
0\le Q_\theta\le Q_{[a,b]},
\qquad a\le\theta\le b.
\tag{13}
\]

Therefore

\[
\boxed{
\rho(Q_{[a,b]})<1
\quad\Longrightarrow\quad
\mathcal M_\theta\text{ is a nonsingular M-matrix for every }
\theta\in[a,b].
}
\tag{14}
\]

Indeed, eliminating either triangular block in (3) gives an identity minus the nonnegative return operator. Its inverse is the nonnegative Neumann series when the spectral radius is below one. Positive row scaling and diagonal similarity preserve the M-matrix conclusion.

In particular, the single exact inequality

\[
\rho\bigl(R_A\widetilde V_{1/2}R_BW_0\bigr)<1
\tag{15}
\]

certifies the whole half-frequency interval. A finite cover by intervals satisfying (14) is another sufficient certificate. These are interpolation bounds on operators throughout each interval, not inferences from sampled frequencies. When \(n=1\), the minority optical space is empty and the remaining block is already triangular; the return condition is vacuous.

The envelope also bounds inverses. For example, the minority block of the transformed inverse is bounded entrywise by

\[
(I-Q_{[a,b]})^{-1}R_A.
\tag{16}
\]

The other blocks follow by multiplication by \(\widetilde V_b\), \(R_B\), and \(\widetilde W_a\). Restoring the positive diagonal pivots and Gamma weights gives a coefficient inverse bound. Physical inverse bounds additionally require the root and logarithmic gauges and the final two-dimensional Schur factor.

## A closed-cycle obstruction to stationary-only domination

The two cross maps do not compensate monotonically on every closed cycle. Take \(n=3,k=5\), minority row \(p=1\), and majority row \(h=3\). The two-edge return uses the coefficient product \(\alpha_3\beta_2\). At \(\delta=0\), its kernel multiplier is

\[
\left(1+\frac{8\cdot2}{2}\right)
\left(1+\frac{8\cdot1}{6}\right)=21
\quad\text{at }\theta=0,
\]

whereas at \(\theta=1/2\) it is

\[
\left(1+\frac{8(5/2)}{5/4}\right)
\left(1+\frac{8(1/2)}{25/4}\right)
=\frac{697}{25}>21.
\tag{17}
\]

These are limiting kernel multipliers; the coefficient product vanishes at the degenerate cell itself. On the actual local positive escaping branch at sufficiently small \(\delta>0\), \(\alpha_3\beta_2>0\), and the strict inequality persists by continuity. Every positive diagonal similarity cancels around this closed cycle, so Gamma scaling cannot remove the increase.

Equation (17) is a specific obstruction to domination of all frequency return weights by their stationary values. It is not a Bloch instability claim and does not contradict a two-endpoint log-convexity theorem. A stationary optical estimate must be supplemented by an explicit margin, a weighted feedback budget, the endpoint criterion, or a verified envelope such as (14).

## Scope

The [real positive-cell existence theorem](finite-beta-positive-cell-degree-continuation-45.md) and annular separation give useful stationary information, but they do not themselves verify (14) uniformly over the catalog or identify an analytic continuation on the actual complex path. The [column-normalized optical interpolation theorem](finite-beta-optical-frequency-log-convexity-45.md) reduces qualitative optical invertibility to its two endpoint M-matrix conditions; the present envelope offers entrywise inverse control when its stronger sufficient inequality is available.

Even after optical invertibility is established, the full \(l\)-dimensional determinant contains the retained two-dimensional Schur factor and its acoustic normalization. The complete growing-catalog spectral hypothesis therefore still requires actual branch continuation and a uniform zero-location or clearance theorem for that final factor. No local-slope uniformity is assumed here.
