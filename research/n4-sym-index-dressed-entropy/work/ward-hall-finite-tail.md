# Full Hall character estimate at fixed tail

The width reduction in [ward-hall-width.md](ward-hall-width.md) gives a complete grand-fugacity bound for every fixed number of boxes below the first row. Its constant is independent of the external degree and of the strict Hall radius, but grows faster than exponentially in the tail size. This new derivation awaits review. It does not prove the uniform tail hypothesis needed for the physical application.

## Statement

Retain \(X_\mu(\xi;0,u)\) and the joint Taylor coefficient norm from the companion note. Put

\[
C(\rho,U)=\frac{(-\rho;U)_\infty}
{(U;U)_\infty(\rho U;U)_\infty},
\qquad 0\leq\rho,U<1.
\]

For \(k\geq1\), define

\[
C_k=(k!)^2(2k+1)^{k(k+1)}
(k+1)^{k+3}(2k)^{2k}.
\tag{1}
\]

Then, for every partition \(\mu=(d-k,\tau)\), \(|\tau|=k\geq1\),

\[
\boxed{\qquad
\|X_\mu(\xi;0,u)\|_{\rho,U}
\leq C(\rho,U)C_k\,p(d)\dim\mu.
\qquad}
\tag{2}
\]

Here \(\log C_k=O(k^2\log(k+1))\). All radius dependence is confined to the single prefactor \(C\). The scalar \(k=0\) trace is already controlled directly by its eigenvalues; the one-box estimate in the companion note is sharper for \(k=1\).

## Prefix defect

Consider a nonzero Bernstein transition \(\alpha\to\beta\) in \(B_rh_r^\perp\), with horizontal-strip remainder \(\nu\) and insertion row \(\ell\). Straightening gives

\[
\beta_i=
\begin{cases}
\nu_i-1,&i<\ell,\\
r+\ell-1,&i=\ell,\\
\nu_{i-1},&i>\ell.
\end{cases}
\]

Horizontal-strip interlacing implies \(\beta_i\leq\alpha_i\) before the insertion row and \(\beta_i\geq\alpha_i\) after it. Thus all coordinate losses precede all coordinate gains. Equal total size gives

\[
\Delta_r(\alpha,\beta):=\sum_{i=1}^r(\alpha_i-\beta_i)\geq0,
\qquad
\max_r\Delta_r(\alpha,\beta)=d-|\alpha\cap\beta|.
\tag{3}
\]

This also holds for every nonzero matrix entry of \(T_u=D_u-\operatorname{diag}(u^{\lambda_1})\), because such an entry has at least one Bernstein contribution.

Let \(\lambda^{(0)}\to\cdots\to\lambda^{(j)}\) be a path retained by contraction against \(\mathsf K_\mu\), and put \(\delta=d-|\lambda^{(0)}\cap\lambda^{(j)}|\leq k\). The width theorem already gives \(j\leq k\). Prefix losses add along the path and are nonnegative at each step. Hence

\[
\begin{aligned}
0&\leq\Delta_r(\lambda^{(0)},\lambda^{(a)})
\leq\Delta_r(\lambda^{(0)},\lambda^{(j)})\leq\delta,\\
0&\leq\Delta_r(\lambda^{(a-1)},\lambda^{(a)})\leq\delta.
\end{aligned}
\tag{4}
\]

Equations (3)–(4) bound the intersection deficit of each individual step by \(k\). The finite-defect identity in [ward-hall-operator-obstruction.md](ward-hall-operator-obstruction.md), equation (10), therefore bounds every insertion row by \(k+1\). Consequently:

* Rows strictly below row \(k+1\) are nondecreasing throughout the path.
* Each intermediate entry in the first \(k+1\) rows differs from its initial value by at most \(k\), because an entry difference is the difference of two prefix losses in \([0,k]\).
* Every transition polynomial has coefficient norm at most \(k+1\) at \(U\leq1\). There are at most \(k+1\) possible insertion rows, and inverse straightening fixes at most one inserted integer and one remainder for each row.

This bounds the deficit of each individual step. It does not bound the intersection deficit between the original shape and every intermediate shape: their coordinate losses need not form one prefix.

## Path count

Fix the initial shape, the path length \(j\leq k\), and endpoint deficit \(\delta\leq k\). The histories of the first \(k+1\) rows have at most

\[
(2k+1)^{j(k+1)}
\leq(2k+1)^{k(k+1)}
\]

possibilities. The remaining rows only gain boxes. Their total gain \(L\) is at most \(\delta\), since the total endpoint gain relative to the original partition is \(\delta\).

Encode a lower-row history by adding these \(L\) boxes one at a time in a fixed admissible order at each stage, and recording the stage of each addition. At each addition there are at most \(d+1\leq2d\) possible addable cells and at most \(j\leq k\) possible stages. Counting all such encodings overcounts admissible histories and gives

\[
\sum_{L=0}^{\delta}(2kd)^L
\leq(k+1)(2k)^k d^\delta.
\]

Thus the number of Schur paths under consideration is at most

\[
(2k+1)^{k(k+1)}(k+1)(2k)^k d^\delta.
\tag{5}
\]

The same overcount includes the length-zero path.

## Character multiplicity

Pieri's rule makes \(S^\mu\) a constituent of
\(\operatorname{Ind}_{S_{d-k}\times S_k}^{S_d}
(\mathbf1\otimes S^\tau)\).
Frobenius reciprocity and restriction to \(S_{d-k}\times S_k\) therefore imply

\[
g_{\mu,\alpha,\beta}
\leq
\sum_{\substack{\eta\subseteq\alpha\cap\beta\\|\eta|=d-k}}
\dim\operatorname{Hom}_{S_k}
\left(S^\tau,S^{\alpha/\eta}\otimes S^{\beta/\eta}\right).
\]

Each skew representation in a summand has \(k\) cells, hence dimension at most \(k!\). If \(\delta=d-|\alpha\cap\beta|\), obtaining \(\eta\) removes \(k-\delta\) boxes from \(\alpha\cap\beta\). Choosing a removal chain bounds the number of possible \(\eta\) by \(d^{k-\delta}\). Thus

\[
\boxed{\qquad
g_{\mu,\alpha,\beta}
\leq(k!)^2d^{k-\delta}.
\qquad}
\tag{6}
\]

No multiplicity-free restriction is assumed.

## Completion of the bound

For each path, the complete scalar divided difference has norm at most \(C(\rho,U)\rho^j\leq C(\rho,U)\), by equation (8) of the width note. Its transition-polynomial product has norm at most \((k+1)^j\leq(k+1)^k\). Combine these estimates with (5)–(6), then sum over at most \(k+1\) values each of \(j,\delta\), and over the \(p(d)\) possible initial shapes:

\[
\|X_\mu\|_{\rho,U}
\leq C(\rho,U)p(d)
(k!)^2(2k+1)^{k(k+1)}
(k+1)^{k+3}(2k)^k d^k.
\]

The hook comparison in [ward-character-test.md](ward-character-test.md), equation (16), and \(\binom dk\geq(d/k)^k\) give

\[
\dim\mu
\geq2^{-k}\binom dk f^\tau
\geq\left(\frac d{2k}\right)^k,
\qquad
d^k\leq(2k)^k\dim\mu.
\tag{7}
\]

This proves (2).

## Remaining uniformity

The proof takes absolute values of individual paths. Its top-row history count alone costs \((2k+1)^{k(k+1)}\), so the resulting \(C_k\) does not establish a bound \(B^{\kappa_*(\tau)}\) with \(B\) independent of the Hall radius. In particular, \(\kappa_*(\tau)=k\) for a row or column tail.

The grouped fixed-width transition polynomials in equation (11) of the width note retain cancellations that this counting proof discards. Improving their estimate, or replacing the top-row history count by an appropriate dimension identity, remains necessary for a uniform tail result. The fixed-tail theorem concerns \(q=0\) only and does not establish a physical neighborhood with two nonzero Macdonald parameters.
