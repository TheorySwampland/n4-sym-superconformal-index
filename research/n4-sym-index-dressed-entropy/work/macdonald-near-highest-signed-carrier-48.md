# Signed carrier extraction one order below the highest pole

Date: 2026-10-27. Batch 48, starting from `410cdb5`. At positive terminating depth one and every even rank, the complete polar coefficient one order below the highest pole has an exact rank-two reduction for every first-mode insertion that vanishes at zero. Its full-source joint coefficient window has a subquadratic bound. This includes the original central filter and every positively marked first-mode insertion at their full prescribed degree.

The mechanism keeps meromorphic continuation before coefficient extraction. The continued rank-two functional shifts Laurent exponents and contracts their unweighted coefficient norm. Its potentially large radial value therefore does not become an exponential coefficient cost.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The inputs are the defining-chamber Cauchy and flow argument of the [highest-current proof](macdonald-terminating-highest-current-42.md), the exact [cycle split](macdonald-zero-depth-carrier-bound-46.md), and the full-source [paired dressing identity](macdonald-paired-color-defect-47.md). The accompanying [complex-transfer obstruction](positive-depth-complex-transfer-obstruction-48.md) explains why a uniform compact determinant estimate cannot supply this coefficient bound. No numerical computation, old calculation, scan, or independent review is used.

## Current and exact reduction

Fix

\[
N=2m\ge4,\qquad j=m-1,\qquad
t=-p^{-1}s,\qquad u=p^2,\qquad
h=1-s^2,\qquad q=-sz,
\quad 0<|p|<1.
\tag{1}
\]

Retain the complete physical transverse source \(z\). Let

\[
\mathcal L^U_{N,j}(f;p,z)
=[h^{-j}]\mathcal I_N^U[f(X_N)],
\qquad X_N=p_1(Z)p_{-1}(Z),
\tag{2}
\]

where the current is continued from its defining chamber. Every statement involving \(z\) is coefficientwise before a finite source window is taken.

For every finite polynomial \(f\) with \(f(0)=0\),

\[
\boxed{
\mathcal L^U_{N,m-1}(f;p,z)
=\frac{p^{N^2-4}}{2^{m-1}(m-1)!}
\left.\mathcal I_2^U[f(X_2)]\right|_{h=0}.
}
\tag{3}
\]

The rank-two current on the right is holomorphic at \(h=0\) for such an insertion. It is the complete continued rank-two current with its full source, not an integral assigned a new contour at the wall.

## Completion of the contributing cycle

Use the ordinary Cauchy expansion of the depth-zero face kernel and put the entire colored weight and physical source in an insertion \(\mathcal W_N(h,p,z;Z)\). Thus

\[
\mathcal I_N^U[F]
=\frac{(-s)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\rm phys}
\left[
F\mathcal W_N
\prod_i(1+sZ_i/Z_{\sigma(i)})^{-1}
\right].
\tag{4}
\]

At each fixed source coefficient, the numerator of the extra weight is finite Laurent and normal-holomorphic; its zero-source denominator graph contains only the positive-color edges already present on the terminating slice. In particular, the directed-flow bound includes the connected colored contacts.

For a transposition cycle, the exact decomposition is

\[
\mathcal P_2(s)=\frac{\mathcal D_2}{h}+\mathcal H_2(s),
\tag{5}
\]

where \(\mathcal D_2\) imposes an antipodal pair and takes its center constant term. On a balanced monomial \(r^d\),

\[
\mathcal P_2(s)r^d=\frac{(-s)^{|d|}}{1-s^2},
\qquad
\mathcal H_2(1)r^d=-\frac12(-1)^{|d|}|d|.
\tag{6}
\]

These identities first hold in the convergent chamber. To use the regular remainder with the colored weight, temporarily give the even zero-color cycles separate parameters. The flow denominator has a simple resonant factor for each such cycle. Any cycle using a positive-color edge has nonzero total color and is nonresonant at the wall. The residue in each even-cycle parameter is its alternating-cycle evaluation, by the same monomial calculation and rational continuation used in the highest-current proof. Subtracting that residue removes its resonant factor. The remainders can therefore be specialized to the common physical parameter without introducing an extra normal pole. This retains the connected contacts when (5) is applied to the rational colored insertion.

A permutation with fewer than \(m-1\) even cycles cannot contribute to (2). There are only two possibilities with exactly \(m-1\) even cycles:

* \(m-1\) transpositions and two fixed points;
* one four-cycle and \(m-2\) transpositions.

The leading alternating evaluation of the second type pairs every letter. It has \(X_N=0\), so its contribution vanishes because \(f(0)=0\).

A perfect matching has \(m\) transpositions. Expanding (5), its contribution to \(h^{-(m-1)}\) comes from exactly one regularized pair and \(m-1\) singular pair evaluations. The term with all \(m\) pair evaluations is identically zero for every \(h\): it evaluates the fixed insertion at \(X_N=0\). Consequently no derivative of the colored dressing, source, or scalar prefactor from that term survives.

After the \(m-1\) actual pair evaluations, the wall weight obeys

\[
\mathcal W_N(0,p,z;Z_{\rm paired},W_1,W_2)
=p^{N^2-4}\mathcal W_2(0,p,z;W_1,W_2).
\tag{7}
\]

For the depth-one relative factor, (7) is the full-source paired identity. The Schur relative source at the wall contains only odd modes, so its paired letters cancel exactly and its remaining factor is the rank-two source. The pair centers therefore disappear from (7).

There are \(N!/[2^m(m-1)!]\) partial matchings with two fixed points, and the same number of perfect matchings with one distinguished transposition. Including the signs and \((-s)^{-\binom N2}\) in (4), their combined coefficient is

\[
\frac{p^{N^2-4}}{2^m(m-1)!}
\left(\mathcal H_2(1)-\frac14\operatorname{CT}\right)
\bigl[f(X_2)\mathcal W_2(0)\bigr].
\tag{8}
\]

The exact rank-two Cauchy formula, when its antipodal evaluation vanishes, is

\[
\left.\mathcal I_2^U[f(X_2)]\right|_{h=0}
=\frac12
\left(\mathcal H_2(1)-\frac14\operatorname{CT}\right)
\bigl[f(X_2)\mathcal W_2(0)\bigr].
\tag{9}
\]

Equations (8)--(9) prove (3). This counts every permutation capable of contributing at the required order; it does not select isolated pair residues from an incomplete current.

## Rank-two continued extraction

Write \(r=Z_1/Z_2\), so

\[
X_2=2+r+r^{-1}.
\]

For \(f(X)=XG(X)\), set

\[
A(p,r)=(1-r)(1-r^{-1})(1-pr)(1-p/r)
=(4-X_2)((1+p)^2-pX_2).
\tag{10}
\]

Let \(\mathcal B_2(p,z;r)\) denote the complete relative source at the depth-one wall:

\[
\boxed{
\mathcal B_2
=\exp\!\left[
\sum_{\substack{n\ge1\\n\ {\mathrm{odd}}}}
\frac{2z^n}{n(1+z^n)}
(2+p^n+p^{-n})(2+r^n+r^{-n})
\right].
}
\tag{11}
\]

For any finite Laurent polynomial, define the signed folding map

\[
\boxed{
\mathscr A_p\!\left(\sum_d H_d(p)r^d\right)
=\sum_d H_d(p)(-p^{-1})^{|d|}.
}
\tag{12}
\]

The rank-two current has the exact wall value

\[
\boxed{
\left.\mathcal I_2^U[f(X_2)]\right|_{h=0}
=-\frac{p^4(1-p)}{8(1+p)^3}
\mathscr A_p\!\left[A(p,r)G(X_2)\mathcal B_2\right].
}
\tag{13}
\]

To prove (13), use the original face normalization

\[
c(s)=\frac{1-p}{(1+s)(1+s/p)}.
\]

The zero-color pair denominator satisfies the exact identity

\[
\frac{X_2}{(1+sr)(1+s/r)}
=\frac1s-
\frac{(1-s)^2}{s(1+sr)(1+s/r)}.
\tag{14}
\]

The second term in (14) tends to zero after the continued constant term: the rank-two pole order is at most one, while its scalar numerator has a double zero. Normal derivatives of the source do not change the finite limit because the fixed factor \(X_2\) makes each such current holomorphic. The remaining colored pair is evaluated by the continued identity

\[
\operatorname{CT}_{\rm phys}
\frac{r^d}{(1+Tr)(1+T/r)}
=\frac{(-T)^{|d|}}{1-T^2},
\tag{15}
\]

first valid for \(|T|<1\), then continued to \(T=p^{-1}\). Finally,

\[
\frac{c(1)^2}{2(1-p^{-2})}
=-\frac{p^4(1-p)}{8(1+p)^3}.
\]

This proves (13) with the prescribed continuation. Replacing (15) by a compact-contour expansion with multiplier \((-p)^{|d|}\) would give a different functional.

## Carrier difference and full source norm

For the surviving two-letter alphabet, define

\[
\Phi_k(X)=T_k(X/2-1),\qquad
f_k(X)=\Phi_k(X)-(-1)^k,\qquad k\ge1.
\tag{16}
\]

Then \(f_k(0)=0\) and

\[
\Phi_k(X_2)=\frac{r^k+r^{-k}}2.
\]

The divided polynomial \(G_k=f_k/X\) is

\[
G_k(X_2)
=\frac{(-1)^{k-1}k}{2}
+\sum_{\ell=1}^{k-1}
(-1)^{k-1-\ell}(k-\ell)\Phi_\ell(X_2),
\qquad
\boxed{\|G_k\|_{\ell^1(r)}=\frac{k^2}{2}.}
\tag{17}
\]

Although (12) can grow radially like \(|p|^{-k}\), it contracts the joint unweighted Laurent coefficient norm. It sends each monomial \(p^u r^d\) to one signed monomial \((-1)^{|d|}p^{u-|d|}\). Coefficient collisions can only reduce the absolute norm.

For completeness, (11) has a source product with a constant number of letters. Let

\[
\mathcal E_2=\{1,1,p,p^{-1}\}\cdot\{1,1,r,r^{-1}\},
\qquad |\mathcal E_2|=16.
\]

Then

\[
\mathcal B_2
=\prod_{b\ge1}\prod_{a\in\mathcal E_2}
\left(\frac{1+az^b}{1-az^b}\right)^{(-1)^{b-1}}.
\tag{18}
\]

At source radius \(e^{-\eta}\), the absolute Laurent norm in \(p,r\) is bounded by

\[
\prod_{b\ge1}
\left(\frac{1+e^{-\eta b}}{1-e^{-\eta b}}\right)^{16},
\qquad
\log\|\mathcal B_2\|\le\frac{4\pi^2}{\eta}.
\]

The last inequality follows by expanding the logarithm in odd powers and using \((e^{\eta n}-1)^{-1}\le(\eta n)^{-1}\). Choosing \(\eta=2\pi/\sqrt{D+1}\) proves

\[
\boxed{
\sum_{d=0}^{D}\|[z^d]\mathcal B_2\|_{\ell^1(p,r)}
\le e^{4\pi\sqrt{D+1}}.
}
\tag{19}
\]

The coefficient at source degree \(d\) has \(p\)- and \(r\)-bandwidths at most \(d\). Since \(\|A\|_{\ell^1(p,r)}\le16\), equations (17)--(19) give

\[
\boxed{
\sum_{d=0}^{D}
\left\|[z^d]\mathscr A_p[A G_k\mathcal B_2]\right\|_{\ell^1(p)}
\le8k^2e^{4\pi\sqrt{D+1}}.
}
\tag{20}
\]

Its \(p\)-support is contained in

\[
[-k-2D-1,\ D+2].
\tag{21}
\]

These are finite Laurent bounds obtained after the actual colored continuation.

## Actual unitary coefficient window

Combining (3) and (13) gives the exact all-rank carrier difference

\[
\boxed{
\mathcal L^U_{N,m-1}(f_k)
=-\frac{p^{N^2}}{2^{m+2}(m-1)!}
\frac{1-p}{(1+p)^3}
\mathscr A_p[A G_k\mathcal B_2].
}
\tag{22}
\]

The physical shift is \(p^{N^2}\). In particular the radial factor \(p^{-k}\) in the folded polynomial is retained as a shift inside the prescribed nome window.

For integers \(P,D\ge0\), define

\[
\|F\|_{P,D}
=\sum_{d=0}^{D}\sum_{|\nu|\le P}
|[p^\nu z^d]F|,
\qquad
S_a(M)=
\begin{cases}
\sum_{b=0}^{M}(b+1)^a,&M\ge0,\\
0,&M<0.
\end{cases}
\]

Because

\[
\frac{1-p}{(1+p)^3}
=\sum_{b\ge0}(-1)^b(b+1)^2p^b,
\]

only \(b\le M_U:=P-N^2+k+2D+1\) can enter the window in (22). Therefore

\[
\boxed{
\|\mathcal L^U_{N,m-1}(f_k)\|_{P,D}
\le
\frac{2^{1-m}k^2}{(m-1)!}
S_2(P-N^2+k+2D+1)
e^{4\pi\sqrt{D+1}}.
}
\tag{23}
\]

Here \(S_2(M)=(M+1)(M+2)(2M+3)/6\) for \(M\ge0\). If its argument is negative, the whole window vanishes by support. For \(P,D,k=O(N^2)\), the logarithm of one plus (23) is \(O(N)\), uniformly over this prescribed degree range.

## Complete special-unitary quotient

The highest coefficient \([h^{-m}]\mathcal I_N^U[f_k]\) is zero. Consequently, at the next polar order, dividing by the full abelian current requires only its wall value; no omitted normal derivative can multiply a higher nonzero pole of this insertion.

Write

\[
\mathcal B_{\mathrm{ab}}(p,z)
=\exp\!\left[
\sum_{\substack{n\ge1\\n\ {\mathrm{odd}}}}
\frac{2z^n}{n(1+z^n)}(2+p^n+p^{-n})
\right].
\]

The abelian wall factor is exactly

\[
\mathcal A(0,p,z)
=\frac{p(1-p)}{2(1+p)}\mathcal B_{\mathrm{ab}}(p,z).
\]

Thus

\[
\boxed{
\mathcal L^{SU}_{N,m-1}(f_k)
=-\frac{p^{N^2-1}}{2^{m+1}(m-1)!(1+p)^2}
\mathcal B_{\mathrm{ab}}^{-1}
\mathscr A_p[A G_k\mathcal B_2].
}
\tag{24}
\]

The abelian inverse contributes four additional Euler letters to the source majorant. The joint product has twenty letters, giving

\[
\sum_{d=0}^{D}
\left\|[z^d]\mathcal B_{\mathrm{ab}}^{-1}
\mathscr A_p[A G_k\mathcal B_2]\right\|_{\ell^1(p)}
\le8k^2e^{2\pi\sqrt{5(D+1)}}.
\]

Its support remains inside (21), because the two convolved source degrees add to at most \(D\). Using \((1+p)^{-2}=\sum_{b\ge0}(-1)^b(b+1)p^b\) proves

\[
\boxed{
\|\mathcal L^{SU}_{N,m-1}(f_k)\|_{P,D}
\le
\frac{2^{2-m}k^2}{(m-1)!}
S_1(P-N^2+k+2D+2)
e^{2\pi\sqrt{5(D+1)}}.
}
\tag{25}
\]

Here \(S_1(M)=(M+1)(M+2)/2\) for \(M\ge0\). The physical shift is \(p^{N^2-1}\). This is again \(e^{O(N)}\) through quadratic source, nome, and carrier windows.

## Original central filter and positive mark

Keep the original rank normalization and literal filter:

\[
g(X)=\left(\frac X{N^2}\right)^r
B_K\!\left(1-\frac X{N^2}\right),
\qquad d=K+r,
\]

where \(B_K\) is the central binomial filter or its diffuse complement. If the filter is central, or if \(r\ge1\), then \(g(0)=0\). On the two-letter compact interval, its exact Chebyshev expansion can therefore be written

\[
g(X)=\sum_{k=1}^{d}c_k\bigl(\Phi_k(X)-(-1)^k\bigr).
\tag{26}
\]

The [compact source presentation](macdonald-polar-quotient-source-basis-45.md) gives

\[
\sum_{k=1}^{d}|c_k|
\le\sqrt{2d+1}\,\lambda^r A,
\qquad \lambda=\frac4{N^2},
\]

with

\[
A=
\begin{cases}
\min\{1,2^K\lambda^{K-J}\},&B_K=C_K,\\
1,&B_K=D_K.
\end{cases}
\tag{27}
\]

The right sides of (23) and (25) increase with \(k\). Multiplying either bound at \(k=d\) by \(\sqrt{2d+1}\lambda^rA\) consequently bounds the complete actual insertion (26). This retains the original filter at its full quadratic degree, the entire transverse source window, the appropriate unitary or special-unitary normalization, and the physical nome shift.

The unmarked diffuse insertion has \(g(0)=1\). Its scalar baseline \(\mathcal L_{N,m-1}(1)\) is not bounded by the difference theorem and is not assumed to be small. Likewise, lower polar orders with a macroscopic residual alphabet remain open. The present theorem controls one complete positive-depth polar layer for all zero-at-zero first-mode insertions; it does not settle the full positive-depth carrier maximum or the original entropy assertion.
