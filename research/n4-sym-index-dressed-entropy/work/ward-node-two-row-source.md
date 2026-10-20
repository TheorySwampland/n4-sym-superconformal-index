# Two-row source at the original node

Date: 2026-10-20. The completed numerator \(\Phi_N\) with at most two rows on one side has a joint coefficient-majorant operator norm bounded independently of native rank and source degree. The proof groups the ordinary Macdonald change of basis with differences of the complete node eigenvalue before taking norms. Restoring the source Cauchy factor gives a polynomial bound for the entire two-row strip of the original source matrix \(P_N\). This derivation has not received independent review.

## Source and statement

Use the original node and its completed source from [the one-row calculation](ward-node-row-source.md):

\[
\begin{aligned}
P_N(F,G;q,u)
&=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}+(1-u)FZ+(1-q)GZ^{-1}
\right],\\
\Phi_N(F,G;q,u)
&=\operatorname{Exp}[-FG]P_N(F,G;q,u).
\end{aligned}
\tag{1}
\]

Write their homogeneous Schur coefficient matrices as \(P_{N,r}\) and \(\Phi_{N,r}\). For any such matrix \(T\), let

\[
\overline T(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}
\left|[q^au^b]T_{\alpha\beta}(q,u)\right|Q^aU^b.
\tag{2}
\]

The operator norm is the Euclidean norm in the Schur basis. Let \(E_{\le2,r}\) project onto partitions of \(r\) with at most two rows. For every \(0\le Q,U<1\), there is a finite \(A(Q,U)\), independent of \(N,r\), such that

\[
\boxed{
\|E_{\le2,r}\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A(Q,U),
\qquad N,r\ge0.
}
\tag{3}
\]

Every row selected in (3) is supported only on source partitions with at most two columns. For the original source,

\[
\boxed{
\|E_{\le2,r}\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
\le256A(Q,U)(r+1)^7.
}
\tag{4}
\]

Swapping \(q,u\) and \(F,G\) gives the corresponding entire column-strip bounds with \(A(U,Q)\). Thus the completed two-row strip has source base \(1\), while the original two-row strip has polynomial source-degree growth and a rank-independent background.

## Two-row change of basis

Put \(t=u^{-1}\), initially at generic parameters. The operator \(\mathsf B_N\) from the one-row note is diagonal in the ordinary Macdonald basis \(P_\lambda(\,\cdot\,;q,t)\), with complete node eigenvalue \(a_{N,\lambda}(q,u)\). Its Schur coherent kernel after the substitution \(J=\Psi_{-1}\) is \(\Phi_N\). In degree \(r\),

\[
J s_\lambda=(-1)^rs_{\lambda'}.
\tag{5}
\]

List the two-row partitions in dominance order as

\[
\lambda_b=(r-b,b),
\qquad 0\le b\le n:=\lfloor r/2\rfloor.
\]

Let \(C_{kb}\) be the coefficient of \(s_{\lambda_k}\) in \(P_{\lambda_b}\), and let \(D=C^{-1}\) on this block. Stable Macdonald-to-Schur triangularity implies \(C_{kb}=0\) for \(k<b\). It also shows that the entire row of \(\mathsf B_N\) indexed by a two-row partition is contained in this block: every partition dominating a two-row partition has at most two rows. Consequently,

\[
(\mathsf B_N)_{kb}
=\sum_{j=b}^k C_{kj}a_{N,\lambda_j}D_{jb},
\qquad k\ge b,
\tag{6}
\]

and all other columns of a selected row vanish. The multiplication by \(J\) in (5) converts these two-row columns into two-column source partitions.

Define

\[
A_d=\frac{(t;q)_d}{(q;q)_d},
\qquad
c_i^{(d)}=\frac{A_iA_{d-i}}{A_d},
\qquad c_{-1}^{(d)}=0.
\]

The two-variable one-row formula and the rectangle shift give

\[
P_{(r-b,b)}(x,y;q,t)
=(xy)^b\sum_{i=0}^{r-2b}c_i^{(r-2b)}x^{r-2b-i}y^i.
\]

Since \(s_{(r-k,k)}(x,y)=(xy)^kh_{r-2k}(x,y)\), comparison of consecutive monomial coefficients yields

\[
\boxed{
C_{kb}=c_{k-b}^{(r-2b)}-c_{k-b-1}^{(r-2b)}.
}
\tag{7}
\]

Specializing to two variables loses only Schur functions with more than two rows, so these are the required stable Schur coefficients.

The inverse has the explicit form

\[
\boxed{
D_{kb}
=t^{k-b}
\frac{(q/t;q)_{k-b}}{(q;q)_{k-b}}
\frac{(q^{r-2k+1};q)_{k-b}}
{(tq^{r-2k+1};q)_{k-b}},
\qquad k\ge b.
}
\tag{8}
\]

For completeness, (8) follows by setting the two parameters to \(q,t\) in the continuous \(q\)-ultraspherical connection formula. The polynomial with parameter \(q\) is \(h_d(x,y)\), while the polynomial with parameter \(t\) is \(A_dP_{(d)}(x,y;q,t)\). With \(j=k-b\) and \(d=r-2k\), the normalization simplifies by

\[
\frac{1-tq^d}{1-t}
\frac{(t;q)_d}{(q;q)_d}
\frac{(q;q)_{d+j}}{(qt;q)_{d+j}}
=
\frac{(q^{d+1};q)_j}{(tq^{d+1};q)_j}.
\]

This proves (8) directly from the connection identity. See Cohl, Costas-Santos and Wakhare, [“On a generalization of the Rogers generating function,” Section 5, equation (24)](https://arxiv.org/html/1805.10149v1#S5).

## Contour bound for the two matrices

Choose auxiliary radii

\[
Q<v<w<1,\qquad U<w.
\tag{9}
\]

Such radii exist for every strict \(Q,U\). Work on \(|q|=v\), \(|u|=w\), so \(|t|=w^{-1}\). Constants in the rest of this section depend only on \(v,w\).

There are positive constants \(a_*,a^*\) such that

\[
a_*\le |A_d|\le a^*
\qquad(d\ge0).
\tag{10}
\]

Indeed, for \(d\ge1\), separate \(1-t\) from \((t;q)_d\). Its absolute value lies between \((1-w)/w\) and \((1+w)/w\). The remaining factors have \(|tq^j|\le v^j/w<1\), \(j\ge1\), so their upper and lower infinite products converge to finite positive constants. The same argument applies to \((q;q)_d\).

For \(1\le i\le d/2\), equation (7) can be written

\[
c_i^{(d)}-c_{i-1}^{(d)}
=
\frac{A_{i-1}A_{d-i}}{A_d}
\left[
\frac{1-tq^{i-1}}{1-q^i}
-
\frac{1-tq^{d-i}}{1-q^{d-i+1}}
\right].
\tag{11}
\]

Subtract \(1\) from each ratio in brackets. Since \(d-i\ge i\), (10) gives

\[
|C_{kb}|\le K_Cv^{k-b-1}
\quad(k>b),
\qquad C_{bb}=1.
\tag{12}
\]

Every finite product in (8), apart from its displayed power of \(t\), is bounded above and below by convergent products independent of \(r,k,b\). In particular,

\[
|D_{kb}|\le K_Dw^{-(k-b)}
\quad(k\ge b).
\tag{13}
\]

The separate inverse matrix therefore need not have a uniform norm. The next step retains its product with the eigenvalue differences.

## Eigenvalue difference and grouped estimate

The complete boundary product in [the boundary-eigenvalue note](ward-node-boundary-eigenvalue.md) supplies, uniformly in \(N,\lambda\),

\[
|a_{N,\lambda}(q,u)|\le\mathcal B(v,w),
\qquad
\mathcal B(v,w)
=\prod_{\substack{a,b\ge0\\a+b>0}}
(1-v^aw^b)^{-1}.
\tag{14}
\]

For an addable box in row \(i\), the same note proves

\[
\|(1-E_i)a_{N,\lambda}\|_{v,w}
\le
\mathcal B(v,w)(1+vw)v^{\lambda_i}w^{i-1}.
\tag{15}
\]

Write \(a_j=a_{N,\lambda_j}\). For \(0\le j<n\), both \(\lambda_j\) and \(\lambda_{j+1}\) are obtained by adding one box to

\[
\kappa_j=(r-j-1,j).
\]

Subtracting the two addable-box differences in (15) gives

\[
|a_j-a_{j+1}|
\le
\mathcal B(v,w)(1+vw)
\left(v^{r-j-1}+wv^j\right)
\le K_av^j.
\tag{16}
\]

Here \(r-j-1\ge j+1\). Summing adjacent differences yields

\[
|a_j-a_k|\le \frac{K_a}{1-v}v^j
\qquad(k>j).
\tag{17}
\]

For \(k>b\), subtract \(a_k(CD)_{kb}=0\) inside (6). This is the grouping that is performed before estimating the change of basis:

\[
\begin{aligned}
(\mathsf B_N)_{kb}
&=\sum_{j=b}^{k-1}C_{kj}(a_j-a_k)D_{jb},\\
|(\mathsf B_N)_{kb}|
&\le K v^{k-1}
\sum_{j=b}^{k-1}w^{-(j-b)}
\le K'v^b\left(\frac vw\right)^{k-b-1}.
\end{aligned}
\tag{18}
\]

On the diagonal, \(|(\mathsf B_N)_{bb}|=|a_b|\le\mathcal B(v,w)\). Set \(\theta=v/w<1\). The positive matrix with diagonal \(\mathcal B(v,w)\) and lower entries \(K'v^b\theta^{k-b-1}\) has every row and column sum at most

\[
K_0=\mathcal B(v,w)+\frac{K'}{1-\theta}.
\tag{19}
\]

This is independent of the size of the block, and hence of \(r,N\).

The entries of \(\Phi_{N,r}\), and therefore those of \(\mathsf B_N\), are analytic throughout the strict \(q,u\) bidisk by the original integral (1). The possible singularities of the two separate Macdonald transition matrices cancel in the complete product. Applying two-variable Cauchy estimates to each grouped entry on the torus (9) multiplies its scalar majorant by at most

\[
\mathcal C(Q,U;v,w)
=\frac1{(1-Q/v)(1-U/w)}.
\tag{20}
\]

The same row and column sums thus bound the entrywise Taylor majorant. Schur's test proves (3), for example with \(A(Q,U)=\mathcal C(Q,U;v,w)K_0\), enlarged if necessary to include degree zero. The column permutation and common sign in (5) preserve the operator norm.

## Restoring the Cauchy factor

The identity \(P_N=\operatorname{Exp}[FG]\Phi_N\) gives

\[
(P_{N,r})_{\alpha\beta}
=
\sum_{n=0}^r
\sum_{\substack{\gamma\vdash r-n\\\lambda,\mu\vdash n}}
c_{\gamma\lambda}^{\alpha}
c_{\gamma\mu}^{\beta}
(\Phi_{N,n})_{\lambda\mu}.
\tag{21}
\]

If \(\alpha\) has at most two rows, a nonzero \(c_{\gamma\lambda}^{\alpha}\) forces both \(\gamma,\lambda\) to have at most two rows. The support statement following (6) then forces \(\mu\) to have at most two columns.

Two elementary Littlewood–Richardson estimates suffice to sum the whole resulting strip. First, the tensor product rule for two-row partitions in two variables has multiplicities at most one, and at most \(r+1\) summands:

\[
\sum_{\ell(\alpha)\le2}c_{\gamma\lambda}^{\alpha}\le r+1.
\tag{22}
\]

Second, if \(\gamma\) has at most two rows and \(\mu\) has at most two columns, then every \(\beta\) with \(c_{\gamma\mu}^{\beta}>0\) satisfies \(\beta_3\le2\). To see this without a cancellation, write \(\mu'=(a,b)\). The positive Pieri product \(e_ae_b\) contains \(s_\mu\). Adding its two vertical strips to \(\gamma\) increases every row by at most two, proving the claimed support for \(s_\gamma s_\mu\).

Use the positive supersymmetric specialization \(2|2\), defined by

\[
\sum_{j\ge0}h_j[2|2]z^j
=\frac{(1+z)^2}{(1-z)^2},
\qquad
h_0[2|2]=1,\quad h_j[2|2]=4j\ (j\ge1).
\]

Every Schur function in the \((2,2)\)-hook has a positive integer value at this specialization, and every Schur function outside the hook vanishes. The two-row Jacobi–Trudi formula shows

\[
s_\gamma[2|2]\le16(r+1).
\]

Explicitly, for \(\gamma=(a,b)\) with \(b\ge2\), the value is \(16(a-b+1)\); the cases \(b=0,1\) follow directly from the displayed \(h_j\). This specialization is invariant under partition conjugation, so the same bound holds for \(s_\mu[2|2]\). Positivity and the established hook support imply

\[
\sum_\beta c_{\gamma\mu}^{\beta}
\le s_\gamma[2|2]s_\mu[2|2]
\le256(r+1)^2.
\tag{23}
\]

There are at most \((r+1)^4\) choices of \(n,\gamma,\lambda,\mu\) with these row and column constraints. Every entry of \(\overline\Phi_{N,n}\) used in (21) is at most \(A(Q,U)\), by (3). Summing all entries in the selected rows of the coefficient-majorant version of (21), and applying (22)–(23), gives

\[
\sum_{\substack{\alpha\vdash r\\\ell(\alpha)\le2}}
\sum_{\beta\vdash r}
(\overline P_{N,r})_{\alpha\beta}
\le256A(Q,U)(r+1)^7.
\tag{24}
\]

The total entry sum bounds the operator norm, proving (4).

## Scope

The estimates include every column in a selected two-row source strip, and hold jointly in the two independent tangential parameters. They do not use bounds on individual Macdonald spectral projectors. The only inverse-matrix growth used in the proof is canceled by a complete eigenvalue difference in (18).

This is a fixed two-row result. A general fixed-row extension would require an analogous grouped estimate for the coupled multivariable connection coefficients and mixed eigenvalue differences; neither an estimate for three rows nor a bound for the full source matrix is established here. The two-row strip alone does not close the unrestricted thermal contraction.
