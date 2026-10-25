# Finite-window bound for the first surviving projected source family

Date: 2026-10-25. Batch 44, starting from \(\texttt{3ee47cb}\). At depth \(a=1\), the first shorter source cycle survives in the lowest scalar principal coefficient. Its entire explicit polar family nevertheless has only \(e^{O(N)}\) absolute coefficient growth in every fixed quadratic window, with the original central or diffuse filter retained. The auxiliary \(U(N)\) bound is polynomial; the complete \(SU(N)\) abelian quotient supplies the \(e^{O(N)}\) factor.

The estimate uses the literal binomial filter on the unit nome circle and Parseval's identity. It retains cancellations within the degree-\(O(N^2)\) filter before taking absolute coefficients. A radius obstruction to an infinite weighted source norm does not replace the required finite-window calculation.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The [completed contact calculation](macdonald-first-merged-source-cycle-44.md), including the [normal confluence](macdonald-depth-one-confluent-source-44.md), supplies the actual polar family below. No numerical computation is needed for this bound.

## Actual projected family

Let \(N\ge6\) be even, \(\ell=N-2\), and \(m=N/2\). Work on

\[
u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2.
\]

For the original filter write

\[
f_N(X)=B_N(1-X/N^2),
\]

where \(B_N\) is either the prescribed central binomial tail \(C_K\) or its complement \(D_K=1-C_K\). Keep the original degree \(K=K_N\), threshold \(J_N\), and rank normalization:

\[
C_K(Q)=\sum_{j=0}^{J_N}\binom Kj Q^j(1-Q)^{K-j},
\qquad 0\le J_N<K.
\tag{1}
\]

Define

\[
Y_\ell(p)
=
\left(\sum_{j=0}^{\ell-1}(-p^{-1})^j\right)
\left(\sum_{j=0}^{\ell-1}(-p)^j\right),
\qquad
G_N(p)=f_N(Y_\ell(p)).
\tag{2}
\]

The completed source-family calculation gives

\[
\boxed{
\mathcal P_N^U(p,z)
=\frac{p^{N^2}G_N(p)}
{2(1+z p^{-\ell})}.
}
\tag{3}
\]

It is the polar subtraction at \(z=-p^\ell\) of the actual coefficient \([h^{-1}]\mathcal I_N^U[f_N(X_1)]\). No higher normal principal coefficient has a pole from this local family. Thus its contribution to the required cleared normal projection is exactly

\[
h^{m-1}\mathcal P_N^U.
\tag{4}
\]

For \(SU(N)\), the complete physical quotient, followed by normal projection, gives

\[
\boxed{
\mathcal P_N^{SU}(p,z)
=\mathcal P_N^U(p,z)/\mathcal A_1(p,z),
\qquad
\mathcal A_1(p,z)=\mathcal I_1^U(-p^{-1},p^2,z;p).
}
\tag{5}
\]

This uses the full source-dependent abelian factor. The reason only its normal value appears is that all positive normal powers multiply \(h^{-1}\) into the regular sector.

## Exact filter coefficient estimate

For \(|p|=1\), the factors in (2) are complex conjugates, so

\[
0\le Y_\ell(p)
=\left|\sum_{j=0}^{\ell-1}(-p)^j\right|^2
\le\ell^2<N^2.
\tag{6}
\]

Consequently \(1-Y_\ell(p)/N^2\in[0,1]\). Both original binomial filters are probabilities on this interval, and hence

\[
|G_N(p)|\le1\qquad (|p|=1).
\tag{7}
\]

The Laurent degree of \(G_N\) is at most

\[
B=K(\ell-1).
\]

Parseval's identity and Cauchy–Schwarz now give

\[
\sum_{v=-B}^{B}|[p^v]G_N|^2
=\frac1{2\pi}\int_0^{2\pi}|G_N(e^{i\theta})|^2\,d\theta
\le1,
\]

and therefore

\[
\boxed{
\|G_N\|_{\ell^1(\mathbb Z)}
\le\sqrt{2K(\ell-1)+1}.
}
\tag{8}
\]

Although its Laurent bandwidth can be \(O(N^3)\), the exact filtered polynomial has only polynomial coefficient norm. Expanding the central filter into separately bounded monomials before (7) would discard this cancellation.

The same argument applies to
\[
(Y_\ell/N^2)^r\,f_N(Y_\ell)
\]
with any \(r\ge0\): replace \(K\) in (8) by \(K+r\). In particular normalized first-mode marks through \(r=O(N^2)\) are covered. No analogous uniform claim is made for unnormalized \(Y_\ell^r\).

## Auxiliary group

The source coefficients of (3) are

\[
[z^D]\mathcal P_N^U
=\frac{(-1)^D}{2}\,p^{N^2-\ell D}G_N(p).
\]

A Laurent monomial shift does not change an unweighted coefficient norm. For every finite source cutoff \(D_*\),

\[
\boxed{
\sum_{D=0}^{D_*}\sum_{v\in\mathbb Z}
\left|[p^vz^D]\mathcal P_N^U\right|
\le
\frac{D_*+1}{2}\sqrt{2K(\ell-1)+1}.
}
\tag{9}
\]

This already controls every smaller joint nome window. If \(K,D_*=O(N^2)\), its logarithm is \(O(\log(N+1))\).

The source pole has radius \(|p|^\ell\), which can stay strictly below one at the entropy nome scale. Equation (9) shows why that radius does not imply positive pressure in the prescribed joint coefficient window: the high source powers carry exact Laurent shifts in \(p\), and the original filtered coefficient vector remains small.

## Complete abelian source

The exact abelian factor from the [highest-current source formula](macdonald-terminating-complete-source-bound-42.md) is

\[
\mathcal A_1(p,z)
=\frac{p(1-p)}{2(1+p)}\,\Psi_1(p,z),
\]

\[
\Psi_1(p,z)
=\prod_{j\ge1}\prod_{b\in\{1,1,p,p^{-1}\}}
\left(\frac{1+bz^j}{1-bz^j}\right)^{(-1)^{j-1}}.
\tag{10}
\]

Its inverse has the decomposition

\[
\boxed{
\mathcal A_1^{-1}
=
\left(2p^{-1}+4\sum_{n\ge0}p^n\right)\Psi_1^{-1}.
}
\tag{11}
\]

For a fixed source coefficient,

\[
\operatorname{supp}_p[z^D]\Psi_1^{-1}
\subset[-D,D].
\tag{12}
\]

Indeed each Laurent source letter \(p^{\pm1}z^j\) uses at least one source degree per unit of nome degree. The inherited source series therefore has finite Laurent coefficients before the fixed rational factor in (11) is restored.

Use the absolute Laurent coefficient norm in \(p\), and let the source radius be \(R=e^{-\tau}\), \(\tau>0\). The two rational factors \((1+x)/(1-x)\) and its inverse have the same coefficient majorant. Thus

\[
\begin{aligned}
\log\|\Psi_1^{-1}\|_{p:\ell^1,\,z:R}
&\le4\sum_{j\ge1}\log\frac{1+R^j}{1-R^j}\\
&\le\frac{\pi^2}{\tau}.
\end{aligned}
\tag{13}
\]

The integral of \(\log((1+e^{-x})/(1-e^{-x}))\) over \(x>0\) is \(\pi^2/4\). Comparing the positive decreasing summand with that integral proves the second inequality.

Removing the source weights through degree \(D_*\), and choosing
\(\tau=\pi/\sqrt{D_*+1}\), gives

\[
\boxed{
\sum_{D=0}^{D_*}
\|[z^D]\Psi_1^{-1}\|_{\ell^1(\mathbb Z)}
\le \exp\!\bigl(2\pi\sqrt{D_*+1}\bigr).
}
\tag{14}
\]

This is an actual joint coefficient estimate and includes every negative nome power in the physical abelian source.

## Special-unitary window

Fix a joint window

\[
|v|\le P_*,\qquad 0\le D\le D_*.
\tag{15}
\]

By (2), (3), and (12), only a finite portion of the rational tail in (11) can contribute to this window. It is enough to retain its nome powers through

\[
M=P_*+N^2+K(\ell-1)+(\ell+1)D_*+2.
\tag{16}
\]

Every omitted positive power exceeds the largest cancellation permitted by the filter bandwidth, the geometric source shift, and the finite abelian Laurent support. Its truncated coefficient norm is at most \(4(M+2)\).

Applying the coefficient convolution inequality only after this exact truncation yields

\[
\boxed{
\begin{aligned}
\sum_{\substack{|v|\le P_*\\0\le D\le D_*}}
\left|[p^vz^D]\mathcal P_N^{SU}\right|
&\le
2(M+2)(D_*+1)
\sqrt{2K(\ell-1)+1}\\
&\qquad\times
\exp\!\bigl(2\pi\sqrt{D_*+1}\bigr).
\end{aligned}
}
\tag{17}
\]

For \(K,P_*,D_*=O(N^2)\), one has \(M=O(N^3)\), and therefore

\[
\boxed{
\log\!\left(
1+
\sum_{\substack{|v|\le P_*\\0\le D\le D_*}}
\left|[p^vz^D]\mathcal P_N^{SU}\right|
\right)
=O(N+\log(N+1)).
}
\tag{18}
\]

The estimate is uniform in the prescribed binomial threshold. Its \(U(N)\) counterpart is polynomial by (9).

At first-scalar charge \(k=O(N^2)\), the full scalar-residue factor acts on the contribution (4) by

\[
-\frac{(-1)^kp^k}{2}
[h^{m-1}](1-h)^{-k/2-1}
h^{m-1}\mathcal P_N^G
=-\frac{(-1)^kp^k}{2}\mathcal P_N^G.
\tag{19}
\]

The extra monomial leaves (9) unchanged. Replacing \(P_*\) by \(P_*+|k|\) in (16) proves the same \(e^{O(N)}\) bound for (17). Thus this family is controlled at the actual required scalar charge and at every normal order it contributes to.

## Remaining current

Equations (9) and (18) bound the first source family that survives the normal projection, with the complete original filter and complete special-unitary division. The result is restricted to depth \(a=1\) and even \(N\ge6\).

The independent-\(u\) coefficient problem is not addressed. Other shorter source cycles, mixed nome shifts, and the source-holomorphic remainder of the projected current still require control. Subtracting the family (3), or (5), leaves those questions intact; the present estimate does not imply an upper bound for their sum or settle the original entropy proposition.
