# Formal multiplicity bound and its kinematic limit

The exact five-point kernel in [first-massive-source.md](first-massive-source.md) admits an all-multiplicity Selberg extension. Its normalized string correction is uniformly bounded in a useful scaling limit. However, that limit leaves the ten-dimensional on-shell kinematic variety once the multiplicity is sufficiently large. It therefore does **not** establish the geometric thermal-source bound proposed in [string-residue-bound.md](string-residue-bound.md).

## Symmetric period

Let $n$ punctures be integrated in the $(n+3)$-point first-massive-level amplitude of [Guillen et al., arXiv:2104.03314v2](https://arxiv.org/html/2104.03314v2#S4). There are $n+2$ massless legs, with endpoints fixed at zero and one, and the massive leg is at infinity. The ordering basis has $n!$ Parke–Taylor chains. The elementary partial-fraction identity is

\[
\sum_{\sigma\in S_n}{\rm PT}(0,z_{\sigma(1)},\ldots,z_{\sigma(n)},1)
=\frac{(-1)^{n-1}}{\prod_{i=1}^n z_i(1-z_i)}.
\tag{1}
\]

Set all independent massless pair invariants except the endpoint pair to $t$. The puncture-label permutations act by the regular permutation representation on the ordering basis, without extra orientation signs. The Koba–Nielsen weight, the period matrix, and the biadjoint matrix $m$ are invariant under this action. Consequently the normalized uniform vector $u_\sigma=1/\sqrt{n!}$ is an eigenvector of $m$, $S_0=m^{-1}$, and $G=S_0^{\mathsf T}IS_0$. Its multiplicity as the trivial representation is one.

Equation (1) reduces its untwisted period to

\[
I_n(t)=\frac1{n!\pi^n}\int_{\mathbb C^n}
\prod_i|z_i|^{2t-2}|1-z_i|^{2t-2}
\prod_{i<j}|z_i-z_j|^{2t}\prod_i d^2z_i.
\]

The complex Selberg formula, with parameters $\sigma=\tau=t$ and $\theta=t/2$, gives

\[
\boxed{I_n(t)=\prod_{j=0}^{n-1}
\frac{\gamma((j+1)t/2)}{\gamma(t/2)}
\frac{\gamma((j+2)t/2)^2}{\gamma((n+j+3)t/2)},}
\qquad\gamma(x)=\frac{\Gamma(x)}{\Gamma(1-x)}.
\tag{2}
\]

The exact real convergence range is $0<t<1/(n+1)$; the restriction from one puncture going to infinity is the strongest one. These statements follow from [Neretin, arXiv:2212.09112, equations (1.2)–(1.5)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11579084/).

The leading coefficient is

\[
I_n(t)\sim C_n t^{-n},\qquad
C_n=\frac{2^n(2n+2)!}{(n+2)!\,n!\,[(n+1)!]^2}.
\tag{3}
\]

The field-theory limit of the period matrix is $m$, and $m$ is homogeneous of degree $-n$ in the independent invariants. Thus its uniform eigenvalue is exactly $C_nt^{-n}$ on this formal slice. Therefore

\[
(S_0)_{\rm sym}=\frac{t^n}{C_n},\qquad
G_{\rm sym}=\frac{t^{2n}}{C_n^2}I_n(t)
=\frac{t^n}{C_n}F_n(t),\qquad
F_n(t)=\frac{t^n I_n(t)}{C_n}.
\tag{4}
\]

The values $C_1=2$ and $C_2=5/3$ reproduce the four-point scalar kernel and the five-point symmetric channel. This uses the source's same-ordering-basis field-theory normalization, not a polynomial KLT kernel with different orderings on the two sides.

## Uniform formal estimate

Gamma expansion gives

\[
\log F_n(t)=2\sum_{\substack{k\geq3\\k\ {m odd}}}
\frac{\zeta(k)}k P_{n,k}t^k,
\]

\[
P_{n,k}=2^{-k}\sum_{j=0}^{n-1}
\big[(n+j+3)^k+1-(j+1)^k-2(j+2)^k\big].
\tag{5}
\]

Every summand in (5) is positive for $k\geq3$: $n+j+3\geq2(j+2)$ and $(j+1)^k\leq(j+2)^k$. Also $P_{n,k}\leq2n(n+1)^k$. The first terms are

\[
\log F_n(t)=\zeta(3)\frac{n(n+1)(n+2)(3n+5)}{12}t^3
\]

\[
\quad+\zeta(5)\frac{n(n+1)(n+2)(5n^3+22n^2+34n+19)}{40}t^5+\cdots.
\]

With $x=(n+1)t<1$, the positive series proves

\[
0\leq\log F_n(t)
\leq\frac{4n\zeta(3)}3\frac{x^3}{1-x^2}.
\tag{6}
\]

In particular, if $t=\xi/n^2$ and $0<\xi<1/2$, the integrals converge for every $n\geq1$ and

\[
\boxed{0\leq\log F_n(\xi/n^2)
\leq\frac{32\zeta(3)\xi^3}{3n^2(1-4\xi^2)}.}
\tag{7}
\]

Thus $F_n\to1$ and the normalized string factor is uniformly bounded in multiplicity. The unnormalized field-theory factor is explicit as well: Stirling gives

\[
\frac{(\xi/n^2)^n}{C_n}
\sim\frac{\pi^{3/2}}2 n^{7/2}
\left(\frac\xi{8e^2}\right)^n.
\]

These are mathematical bounds on the formal symmetric period channel. They do not bound the full matrix norm or the polarization currents.

## Ten-dimensional Gram constraint

The massive on-shell relation determines the omitted endpoint invariant:

\[
h=s_{\rm endpoint}=-1-\frac{n(n+3)}2t.
\tag{8}
\]

For clarity choose units $\alpha'=4$, so twice the massless momentum Gram matrix has off-diagonal entries equal to the pair invariants and zero diagonal. On the standard representation of permutations of the $n$ internal massless legs it has eigenvalue $-t$ with multiplicity $n-1$. On the remaining space, use the two endpoint directions and the normalized uniform internal direction. The matrix is

\[
\begin{pmatrix}
0&h&\sqrt n\,t\\
h&0&\sqrt n\,t\\
\sqrt n\,t&\sqrt n\,t&(n-1)t
\end{pmatrix}.
\tag{9}
\]

Its endpoint-antisymmetric eigenvalue is $-h$. The other two eigenvalues have product $h(n-1)t-2nt^2$. For $t>0$, $h<0$, so both factors are nonzero, including $n=1$. Hence the full massless Gram matrix has rank $n+2$.

A set of ten-dimensional momenta, even complex momenta, has Gram rank at most ten. Therefore the positive symmetric slice is realizable only when

\[
\boxed{n\leq8.}
\tag{10}
\]

The unbounded-multiplicity limit in (7) is a formal continuation in Mandelstam variables beyond the ten-dimensional Gram variety. The worldsheet scalar period is still a well-defined meromorphic function there, but it is not an on-shell type-IIB amplitude channel at those multiplicities. In particular it cannot establish an all-orders thermal source norm by itself.

There is a second distinction even at allowed multiplicity. The physical polarization currents need not lie in the uniform ordering channel. The explicitly computed pure $44\otimes44$ scalar five-point amplitude in [first-massive-source.md](first-massive-source.md) already has a nonzero antisymmetric-channel coefficient despite identical external graviton polarizations. Thus permutation symmetry of the invariant slice does not remove the other ordering representations from a physical amplitude.

The attempted all-multiplicity estimate succeeds for the formal scalar period and fails to close the geometric thermal-source hypothesis. The actual five-point result remains valid, since its momenta require only Gram rank four. Extending it to all physical source multiplicities requires different realizable kinematics and control of the relevant polarization currents; no such extension is claimed here.
