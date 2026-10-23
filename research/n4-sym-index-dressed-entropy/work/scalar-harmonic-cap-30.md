# Refined scalar harmonic cap

Date: 2026-10-23. The full exact signed coefficient array has an explicit upper rate bound independent of one scalar charge. Its proof uses the positive harmonic multiplicities of finite-dimensional \(SU(N)\) representations only after isolating the signed physical insertion. It does not assert positivity of the index or monotonicity of its lower rate under dressing.

The entry and specified input were read in full. The balanced numerator calculation in [exact-projection-probe-30.md](exact-projection-probe-30.md) motivated the refined decomposition below. The resulting coefficient bound retains every original charge, rather than bounding a signed projection.

## Exact refined numerator

Set

\[
x_1=u,\qquad x_2=tr,\qquad x_3=t/r,\qquad y=tw,
\qquad q=ut/w.
\tag{1}
\]

The map of coefficient labels is injective:

\[
(a_1,a_2,a_3,a_4)\longmapsto
(L,K,d,v)=(a_1,a_2+a_3+a_4,a_2-a_3,a_4).
\tag{2}
\]

The support cone gives \(K\ge0\), \(L\ge0\), and finitely many \(d,v\) at each \(K\). Write \(f=u+g\), with \(g=\sum_{k\ge1}t^kg_k\). Direct expansion gives

\[
\begin{aligned}
g_k={}&(r+r^{-1})(1-u)
\sum_{j=0}^{k-1}u^jw^{k-1-2j}
 +(u-1)(w^k+u^kw^{-k})\\
&+\sum_{j=1}^{k-1}(u^{j+1}-u^{j-1})w^{k-2j}.
\end{aligned}
\tag{3}
\]

Every monomial in (3) has nonnegative scalar degree at most \(k+1\). There are exactly \(3k+1\) positive monomials and \(3k+1\) negative monomials, with multiplicity. Denote their sums by \(B_k,F_k\), respectively. After setting \(u=r=w=1\), both sums equal \(3k+1\); they are kept separate before this substitution.

Put

\[
D_N(u)=\prod_{j=2}^N(1-u^j),\qquad H_N(u)=D_N(u)^{-1}.
\]

For every \(K\ge0\), there is a finite Laurent polynomial in \(r,w\), polynomial in \(u\), such that

\[
\boxed{
[t^K]\mathcal I_N(u,tr,t/r,tw)
=H_N(u)P_{N,K}(u,r,w).}
\tag{4}
\]

Moreover,

\[
\boxed{
\deg_uP_{N,K}=(N+1)K,\qquad
[u^{(N+1)K}]P_{N,K}=w^{-K}.}
\tag{5}
\]

Here \(P_{N,0}=1\), so (5) also covers \(K=0\).

To prove these statements, expand the physical insertion

\[
\operatorname{PE}[g\chi_{\rm adj}]
\]

as the signed character of symmetric powers associated with \(B_k\) and exterior powers associated with \(F_k\). Its \(t^K\) coefficient is a finite signed sum of monomials \(u^br^dw^v\chi_V\). Every summand with \(R\) elementary adjoint factors has

\[
R\le K,\qquad b\le K+R,
\qquad V\subset\mathfrak{sl}_N^{\otimes R}.
\tag{6}
\]

Kostant's harmonic decomposition gives

\[
\int_{SU(N)}\operatorname{PE}[u\chi_{\rm adj}]\chi_V\,dU
=H_N(u)h_V(u),
\quad h_V\in\mathbb Z_{\ge0}[u],
\quad h_V(1)=\dim V^T\le\dim V.
\tag{7}
\]

The dual representation can equivalently be used in (7); its zero-weight dimension and the relevant degree bounds agree. The invariant generator degrees are \(2,\ldots,N\). The harmonic multiplicity is the zero-weight Kostka–Foulkes polynomial; its nonnegative coefficients and value at one are standard forms of Kostant's theorem. See [Stembridge, *Kostka–Foulkes Polynomials of General Type*, Sections 2–3](https://public.websites.umich.edu/~jrs/papers/kostka.pdf).

For completeness, the degree bound needed here follows directly from the root-partition expression. If an irreducible highest weight \(\lambda\) occurs in \(V\), then \(\lambda\le R\theta\), where \(\theta\) is the highest root. Its harmonic polynomial has degree \(\operatorname{ht}\lambda\le R(N-1)\). Indeed, in

\[
h_\lambda(u)=\sum_{\sigma\in W}(-1)^\sigma
\mathcal P_u\bigl(\sigma(\lambda+\rho)-\rho\bigr),
\tag{8}
\]

each positive-root partition contains at most the height of its weight many roots, and the identity Weyl term uniquely has maximal height. Its highest coefficient is one, obtained by partitioning into simple roots. Equations (6)–(8) give \(b+\deg h_V\le K+NR\le(N+1)K\).

Equality requires \(R=K\), so every elementary letter has transverse degree one. The unique letter in \(g_1\) of scalar degree two is the positive monomial \(u^2w^{-1}\chi_{\rm adj}\). Thus the leading term comes solely from \(w^{-K}\operatorname{Sym}^K\mathfrak{sl}_N\). Its highest-weight representation \(K\theta\) occurs once, and its harmonic polynomial is monic of degree \(K(N-1)\). This proves (5), including noncancellation of that leading term.

## Absolute numerator bound

Let \(\|P\|_1\) be the sum of absolute values of all its coefficients in \(u,r,w\). Define a positive series

\[
Z_N(t)=\prod_{k\ge1}
\left(\frac{1+t^k}{1-t^k}\right)^{(3k+1)(N^2-1)}
=\sum_{K\ge0}z_N(K)t^K.
\tag{9}
\]

Then

\[
\boxed{\|P_{N,K}\|_1\le z_N(K).}
\tag{10}
\]

The proof is finite at every \(K\). Keep the symmetric/exterior representation expansion used in (6), take the triangle inequality only between its summands, and apply \(h_V(1)\le\dim V\). The sum of these representation dimensions, with signs discarded and scalar/flavor weights set to one, is precisely (9): each positive letter supplies a symmetric algebra on \(N^2-1\) coordinates, while each negative letter supplies an exterior algebra of that dimension. This proves (10) without assigning an unsigned interpretation to \(c_N\).

Let

\[
A_N(L,K)=\sum_{\substack{0\le a_1\le L\\a_2+a_3+a_4=K}}
|c_N(a_1,a_2,a_3,a_4)|,
\]

where the support cone makes the sum finite. Equations (2), (4), and (10) give the rank-uniform exact estimate

\[
\boxed{A_N(L,K)\le
\left(\sum_{j=0}^{L}[u^j]H_N(u)\right)z_N(K).}
\tag{11}
\]

The scalar prefix factor is at most

\[
(L+1)\exp\!\left(\pi\sqrt{2L/3}\right).
\tag{12}
\]

This follows by comparison with unrestricted partitions. In particular, it costs \(e^{O(N)}\) when \(L=O(N^2)\). The simpler estimate \((L+1)^N\) also shows a zero \(N^2\) cost whenever \(\log(L+1)=o(N)\).

## Full coefficient rate cap

Define

\[
F(\beta)=\sum_{k\ge1}(3k+1)
\log\coth\frac{\beta k}{2},\qquad
\mathcal H(\kappa)=\inf_{\beta>0}
\{\beta\kappa+F(\beta)\}.
\tag{13}
\]

The series is finite for every \(\beta>0\). For every charge point \(\alpha\) in the support cone, the exact upper local rate in the question obeys

\[
\boxed{
s_+(\alpha)\le
\min_{i=1,2,3}\mathcal H
\!\left(\sum_{j\ne i}\alpha_j+\alpha_4\right).}
\tag{14}
\]

For \(i=1\), write \(\kappa=\alpha_2+\alpha_3+\alpha_4\). A four-charge window of radius \(\epsilon\) is contained in a scalar prefix of length \(O_\alpha(N^2)\) and in the transverse range \(0\le K\le(\kappa+3\epsilon)N^2\). Since (9) has positive coefficients,

\[
\sum_{K\le(\kappa+3\epsilon)N^2}z_N(K)
\le e^{\beta(\kappa+3\epsilon)N^2}Z_N(e^{-\beta}).
\]

Use (11)–(12), divide the logarithm by \(N^2\), take the prescribed upper rank limit, and then let \(\epsilon\downarrow0\). This gives \(s_+\le\beta\kappa+F(\beta)\). Optimizing and permuting electric charges proves (14). No rank subsequence, signed projection, or exchange of the two target limits is used.

The cap is uniform along each positive scalar dressing ray. It is also finite for all finite transverse intensive charges. Its endpoint behavior is

\[
\mathcal H(\kappa)
=\kappa\left(1+\log\frac8\kappa\right)+O(\kappa^2)
\quad(\kappa\downarrow0),
\tag{15}
\]

and

\[
\mathcal H(\kappa)
\sim3\left(\frac{21\zeta(3)}{16}\right)^{1/3}
\kappa^{2/3}
\quad(\kappa\to\infty).
\tag{16}
\]

For (15), \(F(\beta)=8e^{-\beta}+O(e^{-2\beta})\). For (16), expand \(\log\coth(x/2)=2\sum_{m\ge1,\,m\text{ odd}}e^{-mx}/m\). Then \(F(\beta)\sim(21/4)\zeta(3)\beta^{-2}\), and minimization gives the displayed constant.

The [check program](scalar_harmonic_cap_30.py), executed through uv, verifies (3) and its positive/negative monomial count exactly through transverse degree 20. All 30 completed balanced numerator rows from [the exact extension data](exact-scalar-extension-30.json) obey the corresponding consequence of (10). The [output](scalar-harmonic-cap-30.json) also illustrates \(\mathcal H(1/9)=0.5889289378\ldots\), \(\mathcal H(6)=11.68422860\ldots\), and the large-charge constant \(3.492443329\ldots\). These decimals are not used in the proof.

## Consequence for dressing transport

The scalar rationality does not by itself propagate a local lower bound. At \(K\asymp N^2\), the exact forcing polynomial (5) has degree \(\asymp N^3\). Thus the homogeneous recurrence supplied by \(D_N\) is not guaranteed to be active in a scalar window at \(a_1\asymp N^2\). Its signed forcing cannot be dropped as a bounded-degree correction.

The stronger conditional transport estimates already proved in [scalar-transport.md](scalar-transport.md) retain that forcing as a defect. They also show that the scalar-normalized numerator has the established positive ordinary-core entropy, so its entire contribution cannot be declared subexponential. Equations (10)–(14) supply an unconditional quantitative cap for it, but no strict defect gap relative to an arbitrary core entropy.

The new result is therefore the full refined numerator (4)–(5) and the actual signed coefficient upper bound (14). Neither establishes \(s_-(\alpha+ce_1)\ge s_-(\alpha)\), a dressed lower bound, or a counterexample to the proposed entropy formula. Angular recurrence complexity is treated separately in [angular-recurrence-obstruction-30.md](angular-recurrence-obstruction-30.md).
