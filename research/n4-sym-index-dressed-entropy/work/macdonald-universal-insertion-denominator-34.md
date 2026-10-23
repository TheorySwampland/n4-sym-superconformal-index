# A universal denominator for the physical Macdonald insertion

Date: 2026-10-23. Every finite symmetric Laurent-polynomial insertion into the physical Macdonald axis has an antipodal pole of order at most \(\lfloor N/2\rfloor\), independently of the insertion degree. The statement includes the original polynomial filters. It follows from a published denominator theorem for Weyl-character multiplicities and avoids the singular Macdonald-basis change at the wall. Applied to the actual second-nome correction, it gives the same bound for every fixed \(q^D u^b\) coefficient. Analytic resummation in \(u\) or \(q\) requires the local meromorphy condition stated below.

## Primary theorem and parameter convention

The primary reference is John R. Stembridge, [*Graded multiplicities in the Macdonald kernel, Part I*](https://public.websites.umich.edu/~jrs/papers/gradmult.pdf), revised 7 June 2005, Theorem 6.1, printed page 37; the kernel and its constant term are on printed pages 3–4. His parameter \(q\) is our first nome \(p\), not the physical second nome \(q\).

Here is the theorem in our notation. For an irreducible root system with exponents \(e_1,\ldots,e_r\), write

\[
\Delta_{\Phi}(p,t)
=\prod_{k\ge0}\left(\frac{1-p^{k+1}}{1-tp^k}\right)^r
\prod_{\alpha\in\Phi}\prod_{k\ge0}
\frac{1-p^{k+1}e^\alpha}{1-tp^ke^\alpha}
=\sum_{\lambda\in Q_+}C_\lambda(p,t)\chi_\lambda.
\tag{1}
\]

For every dominant root-lattice weight \(\lambda\), there are finite integers \(A_e\ge0\) and a polynomial \(N_\lambda(p,t)\) such that

\[
\frac{C_\lambda(p,t)}{C_0(p,t)}
=\frac{N_\lambda(p,t)}{\prod_{e\in\operatorname{Exp}(\Phi)}(pt^e;p)_{A_e}},
\qquad
C_0(p,t)=\prod_{e\in\operatorname{Exp}(\Phi)}
\frac{(pt^e;p)_\infty}{(t^{e+1};p)_\infty}.
\tag{2}
\]

Exponents are counted with their root-system multiplicities. The finite denominator need not be minimal. Equations (1)–(2) are the cited input; the physical application and the deductions below are ours.

## Physical kernel and universal denominator

Let \(G=U(N)\) or \(SU(N)\), and write

\[
X_n^U(Z)=p_n(Z)p_{-n}(Z),\qquad
X_n^{SU}(Z)=p_n(Z)p_{-n}(Z)-1.
\]

With normalized Haar measure, define the physical axis moment by

\[
\mathcal M_N^G[F](t;p)
=\int_GdZ\,F(Z)
\exp\!\left[\sum_{n\ge1}\frac{t^n-p^n}{n(1-p^n)}X_n^G(Z)\right].
\tag{3}
\]

This is the original index first specialized to the physical \(q=0\), then to \(u=0\). The exponential for \(SU(N)\) is exactly (1) with root system \(A_{N-1}\): the zero weights have multiplicity \(N-1\), and the other weights are \(z_i/z_j\), \(i\ne j\). Weyl integration and character orthogonality give

\[
\mathcal M_N^{SU}[\chi_\lambda^*]=C_\lambda(p,t).
\tag{4}
\]

Characters outside the root lattice have zero moment, because the kernel is invariant under the finite center. Every symmetric Laurent polynomial on the \(SU(N)\) torus has a finite Weyl-character expansion, so (4) handles every such insertion without a parameter-dependent basis change.

For type \(A_{N-1}\), the exponents in (2) are precisely \(1,2,\ldots,N-1\). Define

\[
\mathcal D_N^{SU}(t;p)=\prod_{j=2}^N(t^j;p)_\infty,
\qquad
\mathcal D_N^U(t;p)=\prod_{j=1}^N(t^j;p)_\infty.
\tag{5}
\]

The entire infinite product in the numerator of \(C_0\) cancels the finite denominator in (2):

\[
\boxed{
\mathcal D_N^{SU}(t;p)\,C_\lambda(p,t)
=N_\lambda(p,t)
\prod_{e=1}^{N-1}(p^{A_e+1}t^e;p)_\infty.
}
\tag{6}
\]

For fixed \(0<|p|<1\), the right side is entire in \(t\). A finite character expansion therefore proves that \(\mathcal D_N^{SU}\) clears every polynomial moment. If the insertion coefficients themselves depend holomorphically on \(t\) near a point, the cleared moment is holomorphic near that point as well.

The physical abelian factor on this axis is

\[
\mathfrak c(t;p)=\frac{(p;p)_\infty}{(t;p)_\infty}.
\tag{7}
\]

For a common-rotation-invariant insertion, \(\mathcal M_N^U[F]=\mathfrak c\,\mathcal M_N^{SU}[F]\). Thus \(\mathcal D_N^U\) clears the \(U(N)\) moment, with an extra entire scalar \((p;p)_\infty\) in (6). An arbitrary \(U(N)\) Laurent insertion is first projected onto total central charge zero; its other components integrate to zero. The relation with a single abelian factor is used only for the central-charge-zero insertion, as required for the actual paired power sums and original filters.

All these equalities are first established in the original inside domain \(|t|<1\). Their meromorphic continuations therefore describe the transported physical contour. They do not select a fixed torus after crossing poles or discard any crossed residue.

## Antipodal pole ceiling

Fix \(0<p<1\), an integer \(a\ge1\), and the local coordinate

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
t=t_0(1-h)^{1/2}.
\tag{8}
\]

For odd \(j\), no factor of \((t_0^j;p)_\infty\) vanishes. For even \(j\), exactly one factor vanishes, namely the one with index \(k=aj\), and

\[
1-p^{aj}t^j=1-(1-h)^{j/2}=\frac j2h+O(h^2).
\tag{9}
\]

Consequently both products in (5) have the local form

\[
\mathcal D_N^G(t(h);p)=h^m d_N^G(h;p),
\qquad m=\lfloor N/2\rfloor,
\qquad d_N^G(0;p)\ne0.
\tag{10}
\]

Combining (6) and (10) gives the finite-insertion theorem:

\[
\boxed{
\operatorname{pole}_{h=0}\mathcal M_N^G[F]\le\lfloor N/2\rfloor
\quad\text{for every finite symmetric Laurent polynomial }F.
}
\tag{11}
\]

The degree of \(F\) may depend arbitrarily on \(N\). Its coefficients must be holomorphic at the stated wall; no estimate of their magnitude is asserted. In particular the original central or diffuse polynomial filter can be inserted unchanged, including its prescribed degree, threshold, and rank normalization.

This is a bound for the complete moment. Individual Macdonald multiplication coefficients and norm factors can have extra poles at the same point; (6) proves their cancellation after the exact finite sum. The unfiltered axis itself has the sharper order one at even rank and zero at odd rank, as proved in [the axis aggregate](double-scalar-macdonald-axis-aggregate-34.md). Equation (11) does not assert saturation for a general insertion.

## Actual positive-nome coefficient

Retain the balanced physical chart \(t=x_1\), \(u=x_2\), \(p=y\), \(q=tux_3/p\). The complete single-letter function satisfies the exact decomposition

\[
f(t,u;p,q)
=\frac{t-p}{1-p}+\frac{(1-t)u}{1-p}
+\frac{q}{1-q}\frac{(1-t)(1-u)}{1-p}
\left(\frac{p}{tu}-1\right).
\tag{12}
\]

For either group, introduce the background and the correction

\[
\begin{aligned}
\mathcal T^G(u;Z)
&=\exp\!\left[\sum_{n\ge1}\frac{(1-t^n)u^n}{n(1-p^n)}X_n^G(Z)\right],\\
\mathcal E^G(q,u;Z)
&=\exp\!\left[\sum_{n\ge1}\frac{q^n}{n(1-q^n)}
\frac{1-t^n}{1-p^n}(1-u^n)
\left(\frac{p^n}{t^nu^n}-1\right)X_n^G(Z)\right],\\
Q_D^G(u;Z)&=[q^D]\mathcal E^G(q,u;Z).
\end{aligned}
\tag{13}
\]

The coefficient \(Q_D^G\) is finite. It is polynomial in \(X_1^G,\ldots,X_D^G\) of weighted degree at most \(D\), where \(X_n\) has weight \(n\), and is a Laurent polynomial in \(u\) supported in \([-D,D]\). Indeed each factor of weight \(n\) costs at least \(q^n\), and its scalar \(u\)-dependence is

\[
(1-u^n)\left(\frac{p^n}{t^nu^n}-1\right)
=\frac{p^n}{t^n}u^{-n}-\frac{p^n}{t^n}-1+u^n.
\tag{14}
\]

Its coefficients belong to the ring generated over \(\mathbb Q[p,t,t^{-1}]\) by \((1-p^n)^{-1}\), \(1\le n\le D\). They introduce no additional \(t=t_0\) resonance.

For an unchanged original polynomial filter \(F_N\), the exact physical coefficient is

\[
[q^D]\mathcal I_N^G[F_N]
=\mathcal M_N^G[F_N\,\mathcal T^G(u;Z)\,Q_D^G(u;Z)].
\tag{15}
\]

At fixed \(b\ge-D\), the \(u^b\) coefficient of the insertion in (15) is a finite symmetric Laurent polynomial in \(Z\), with coefficients holomorphic at \(t_0\). This follows because each coefficient of \(\mathcal T^G\) is finite and (14) restricts the sum to finitely many background degrees. Hence

\[
\boxed{
\operatorname{pole}_{h=0}
[q^D u^b]\mathcal I_N^G[F_N]
\le\lfloor N/2\rfloor,
\qquad D\ge0,\quad b\ge-D.
}
\tag{16}
\]

Coefficients with \(b<-D\) vanish. Equivalently, multiplication by \(u^D\) makes the entire fixed-\(q^D\) series a formal power series in \(u\), and its product with \(\mathcal D_N^G\) is coefficientwise holomorphic at \(h=0\). The result has no \(O(D)\) loss in pole order.

The \(SU(N)\) statement in (13)–(16) uses \(X_n^{SU}=X_n^U-1\) throughout. Equivalently, the full physical \(U(1)\) index is divided out exactly once before extracting coefficients. Dividing each coefficient merely by the axis factor (7) would generally be incorrect, because the full abelian factor also has \(u\)- and \(q\)-dependence.

## Exact analytic interface

The finite-insertion theorem and (16) are unconditional. To pass from their formal coefficients to a function at generic nonzero \(u\), the following sufficient local statement is explicit:

> At fixed \(N,D\), the transported physical function \(g_D(h,u)=u^D[q^D]\mathcal I_N^G[F_N]\) is a meromorphic germ near \((h,u)=(0,0)\), and its polar set in that neighborhood is contained in \(h=0\).

This gives a finite integer \(M\), possibly depending on \(N,D\), such that \(h^M g_D\) is jointly holomorphic. Its finitely many negative Laurent coefficients in \(h\) are then holomorphic in \(u\). Equation (16) makes every Taylor coefficient of each Laurent coefficient of order greater than \(m\) vanish. The identity theorem gives

\[
\operatorname{pole}_{h=0}[q^D]\mathcal I_N^G[F_N](t,u;p,q)
\le m
\tag{17}
\]

on that germ, and then wherever those Laurent coefficients admit the specified meromorphic continuation in \(u\). No bound uniform in \(N\) is needed for this identity-theorem step.

For the full series in the second nome, the corresponding sufficient input is joint local meromorphy in \((h,q)\) near \((0,0)\), with all local poles supported on \(h=0\), at the chosen generic \(u\). Equivalently, some finite \(h^M\mathcal I_N^G\) must be jointly holomorphic on a common neighborhood. A moving polar divisor accumulating at \(q=0\) cannot be excluded merely by inspecting each Taylor coefficient, so (16) by itself does not establish this input.

Finally, a pole-order ceiling does not bound the magnitudes or scalar-charge support of its residues. It therefore does not alone establish the proposed support thickening or a zero quadratic-rank coefficient entropy. Those require quantitative information about the cleared moments or the completed physical residue, in addition to the universal cancellation proved here.
