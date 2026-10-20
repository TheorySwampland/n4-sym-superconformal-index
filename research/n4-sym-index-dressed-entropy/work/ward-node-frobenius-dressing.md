# Frobenius packet and thermal dressing

Date: 2026-10-20. The complete enlarged node source at \(q=u=0\) is a signed partial permutation in each Schur degree. Its nonzero entries have an explicit Frobenius-coordinate pairing, and its complete hook packets form a Fredholm determinant. The source at arbitrary \(q,u\) is an exact Gaussian dressing of that paired kernel. In this expansion, a packet with \(D\) Frobenius particles has no source-degree-\(r\) contribution below thermal degree \(D(N+D)-r\). These identities preserve the actual two-source correlation; they do not prove a uniform matrix norm estimate. The derivation awaits independent review.

## Origin kernel

Use the source convention of [the collision recursion](ward-node-source-recursion.md):

\[
\begin{aligned}
P_N(F,G;q,u)
&=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}+(1-u)FZ+(1-q)GZ^{-1}
\right],\\
\Phi_N(F,G;q,u)&=C(F,G)P_N(F,G;q,u),\\
C(F,G)&=\operatorname{Exp}[-FG].
\end{aligned}
\tag{1}
\]

All alphabet operations are plethystic. Put
\(\Phi_N^\circ=\Phi_N(\,\cdot\,;\,0,0)\), and let \(Jp_m=-p_m\). Define the Bernstein field acting on the \(F\)-alphabet by

\[
B(z)=\operatorname{Exp}[zF]\operatorname{Exp}[-F/z]^\perp,
\qquad B_0=[z^0]B(z).
\tag{2}
\]

Then the exact source identity is

\[
\boxed{\Phi_N^\circ(F,G)=B_0^{N,F}C(F,G).}
\tag{3}
\]

There is a direct proof from the Haar integral, independent of a singular Macdonald specialization. Normal ordering the product of \(N\) fields gives

\[
B(z_1)\cdots B(z_N)C(F,G)
=C(F,G)
\prod_{i=1}^N\operatorname{Exp}[z_iF+G/z_i]
\prod_{i<j}(1-z_j/z_i).
\tag{4}
\]

The last product is a polynomial in Laurent monomials. The remaining expression is symmetric in the \(z_i\), and the Weyl-denominator identity gives

\[
\frac1{N!}\sum_{\sigma\in\mathfrak S_N}
\prod_{i<j}(1-z_{\sigma(j)}/z_{\sigma(i)})
=\frac1{N!}\prod_{i\ne j}(1-z_i/z_j).
\tag{5}
\]

Taking all constant terms in (4), and using (5), gives the normalized Weyl integral in (1) at \(q=u=0\). This proves (3). Equivalently, Haar orthogonality gives

\[
\Phi_N^\circ
=C(F,G)\sum_{\ell(\lambda)\le N}s_\lambda(F)s_\lambda(G).
\tag{6}
\]

For finite alphabets, (6) is the equivariant numerator of the coordinate ring of matrices of rank at most \(N\). Its multiplicity-free syzygy interpretation is the Lascoux resolution; a primary research exposition with an explicit statement is [Pal, Theorem 4.2.2](https://arxiv.org/html/2606.14953v1#S4.SS2), which attributes the resolution to Lascoux's 1978 paper. The determinant below is a source form of that cancellation; its proof here uses (3), Bernstein straightening, and Giambelli.

## Paired Schur matrix

Write a partition of positive degree in Frobenius coordinates as
\(\lambda=(a_1,\ldots,a_D\mid b_1,\ldots,b_D)\), with both sequences strictly decreasing and nonnegative. Bernstein straightening, also described in [the hook trace calculation](ward-hook-resummation.md#frobenius-coordinate-action), gives

\[
B_0^Ns_\lambda=
\begin{cases}
(-1)^{ND}s_{(a_i-N\mid b_i+N)_{i=1}^D},
&a_D\ge N,\\
0,&a_D<N.
\end{cases}
\tag{7}
\]

The vacuum is fixed. Since

\[
C(F,G)=\sum_\beta(-1)^{|\beta|}
s_{\beta'}(F)s_\beta(G),
\]

equation (3) gives the following complete matrix rule. If
\(\beta=(c_i\mid d_i)_{i=1}^D\vdash r>0\), its column has precisely one nonzero entry when \(d_D\ge N\):

\[
\boxed{
(\Phi^\circ_{N,r})_{\alpha\beta}
=(-1)^{r+ND},
\qquad
\alpha=(d_i-N\mid c_i+N)_{i=1}^D.
}
\tag{8}
\]

If \(d_D<N\), the column is zero. The correspondence in (8) is injective and involutive on its domain, so every surviving row also has precisely one entry. In the ordinary source convention the matrix is \(B_0^N J\), not \(J B_0^N\).

Consequently its nonzero singular values are all one. In particular,

\[
\|\Phi^\circ_{N,r}\|_{\mathrm{op}}=
\begin{cases}
1,&r=0\ \text{or}\ r\ge N+1,\\
0,&1\le r\le N.
\end{cases}
\tag{9}
\]

The same statement holds for its entrywise absolute-value matrix. The first nonconstant entry is
\(-s_{(1^{N+1})}(F)s_{(1^{N+1})}(G)\).

Reparametrize the surviving pairs by two strictly decreasing nonnegative sequences \(a,b\) of the same length \(D\). Formula (8) becomes

\[
\boxed{
\Phi_N^\circ(F,G)
=\sum_{D\ge0}
\sum_{\substack{a_1>\cdots>a_D\ge0\\b_1>\cdots>b_D\ge0}}
(-1)^{\sum_i(a_i+b_i)+D}
s_{(a_i\mid b_i+N)}(F)
s_{(b_i\mid a_i+N)}(G).
}
\tag{10}
\]

The \(D=0\) summand is one. The common source degree of a term is

\[
r=\sum_i(a_i+b_i)+D(N+1)\ge D(N+D).
\tag{11}
\]

Thus the complete nonzero-entry count has the generating function

\[
\boxed{
\sum_{r\ge0}\operatorname{rank}(\Phi^\circ_{N,r})\,t^r
=\sum_{D\ge0}\frac{t^{D(N+D)}}{(t;t)_D^2}.
}
\tag{12}
\]

To see (12), subtract the staircase \((D-1,\ldots,0)\) from each of \(a,b\). Each remaining weakly decreasing nonnegative sequence contributes \((t;t)_D^{-1}\). In particular the Frobenius-particle number at source degree \(r\) is at most
\((\sqrt{N^2+4r}-N)/2\).

## Hook determinant

For a single hook, abbreviate
\(s_{(a\mid b)}=s_{(a+1,1^b)}\). Define the infinite matrix indexed by \(a,b\ge0\),

\[
H_N(F)_{ab}=(-1)^a s_{(a\mid b+N)}(F).
\tag{13}
\]

Then

\[
\boxed{
\Phi_N^\circ(F,G)
=\det\!\left(I-H_N(F)H_N(G)\right).
}
\tag{14}
\]

Equation (14) is a formal Fredholm determinant, defined degree by degree; only finitely many indices contribute at each degree. Cauchy–Binet expands its \(D\)-particle term as

\[
(-1)^D
\sum_{\substack{A,B\subset\mathbb Z_{\ge0}\\|A|=|B|=D}}
\det H_N(F)_{A,B}\det H_N(G)_{B,A}.
\tag{15}
\]

Giambelli identifies the two minors with the Schur functions in (10). Their row signs give \((-1)^{\sum a_i+\sum b_i}\). This proves (14).

The determinant is a statement about the complete correlated packet. An individual hook entry in (13) is not being assigned a uniformly bounded multiplication norm. In particular, (14) does not conflict with the [complete length-packet obstruction](ward-node-length-packet-obstruction.md), which concerns a different packet away from the origin.

## Exact thermal dressing

Put

\[
M_m=(1-q^m)(1-u^m),\qquad
\Delta_m=M_m^{-1}-1,
\qquad
Z_\infty(q,u)=\prod_{m\ge1}M_m^{-1}.
\tag{16}
\]

Let \(\mathcal S_q^F\) denote the plethystic substitution
\(p_m(F)\mapsto p_m(F)/(1-q^m)\), and define \(\mathcal S_u^G\) similarly. Define a two-source heat operator by

\[
\mathcal H_\Delta
=\exp\!\left[
\sum_{m\ge1}m\Delta_m
\frac{\partial^2}{\partial p_m(F)\partial p_m(G)}
\right].
\tag{17}
\]

The complete all-parameter source is

\[
\boxed{
\Phi_N(F,G;q,u)
=Z_\infty(q,u)\,
\mathcal S_q^F\mathcal S_u^G
\mathcal H_\Delta\,\Phi_N^\circ(F,G).
}
\tag{18}
\]

The order in (18) matters: the heat operator acts first. The expression is formal in \(q,u,F,G\), with a finite computation at each fixed thermal bidegree and source degree. Although \(Z_\infty\) and the separate operators introduce infinite axis products, their recombination equals the finite-rank source (1).

For a derivation, use one normalized mode
\[
x=p_m(F)/\sqrt m,\quad y=p_m(G)/\sqrt m,\quad
a=1-u^m,\quad b=1-q^m,\quad c=1-ab.
\]
The mode of the original source is obtained from its origin source by
\(e^{c\partial_x\partial_y}\), followed by \(x\mapsto ax,\ y\mapsto by\). The elementary Gaussian conjugation identity is

\[
e^{-xy}
\left.e^{c\partial_x\partial_y}\bigl(e^{xy}f(x,y)\bigr)
\right|_{x\mapsto ax,\ y\mapsto by}
=\frac1{ab}
\left.e^{\frac{c}{ab}\partial_x\partial_y}f(x,y)
\right|_{x\mapsto x/b,\ y\mapsto y/a}.
\tag{19}
\]

It follows, for example, by applying both sides to exponentials \(f=e^{vx+wy}\), whose coefficients span the polynomial ring. Taking the product over \(m\) proves (18).

This also explains why retaining the source correlation is essential. The undeformed kernel in (18) has operator norm one degree by degree, but the two inverse substitutions and the heat contraction are not separately degree-uniform contractions.

## Thermal particle constraint

Let \(\mathcal K^\circ_{N,D}\) be the complete \(D\)-summand of (10), and define its dressed packet by

\[
\mathcal K_{N,D}(q,u)
=Z_\infty\,
\mathcal S_q^F\mathcal S_u^G
\mathcal H_\Delta\,\mathcal K^\circ_{N,D}.
\tag{20}
\]

Then \(\Phi_N=\sum_D\mathcal K_{N,D}\) coefficientwise. For its source bidegree \((r,r)\), the exact thermal support restriction is

\[
\boxed{
[q^a u^b](\mathcal K_{N,D})_r=0
\quad\text{if}\quad
r+a+b<D(N+D).
}
\tag{21}
\]

Indeed, every monomial of
\[
\Delta_m=\sum_{\substack{i,j\ge0\\i+j\ge1}}q^{im}u^{jm}
\]
has total thermal degree at least \(m\). A heat contraction lowering the common source degree by \(k\) therefore costs thermal degree at least \(k\). The source degree before contraction is at least \(D(N+D)\) by (11). The substitutions and \(Z_\infty\) only add nonnegative thermal degree, proving (21).

At fixed \(r,a,b\), only
\[
D(N+D)\le r+a+b
\tag{22}
\]
can contribute. This constraint is on the actual correlated expansion. It is not obtained by assigning a cost to the net degree of an isolated boundary hook.

## Coherent interaction

The thermal operator in (18) has an explicit action on coherent source kernels:

\[
\mathcal S_q^F\mathcal S_u^G\mathcal H_\Delta
\operatorname{Exp}[AF+BG]
=
\operatorname{Exp}\!\left[
\frac{AF}{1-q}+\frac{BG}{1-u}+\Delta AB
\right],
\qquad
\Delta=\frac1{(1-q)(1-u)}-1.
\tag{23}
\]

Define the thermal lattice factor

\[
\Gamma(v;q,u)
=\operatorname{Exp}[\Delta v]
=\frac{1-v}{(v;q,u)_\infty}
=\prod_{\substack{i,j\ge0\\i+j\ge1}}(1-vq^iu^j)^{-1}.
\tag{24}
\]

If \(A=X-Y\) and \(B=X'-Y'\) are finite virtual difference alphabets, the contraction in (23) is exactly

\[
\operatorname{Exp}[\Delta AB]
=
\frac{
\prod_{x\in X,x'\in X'}\Gamma(xx')
\prod_{y\in Y,y'\in Y'}\Gamma(yy')
}{
\prod_{x\in X,y'\in Y'}\Gamma(xy')
\prod_{y\in Y,x'\in X'}\Gamma(yx')
}.
\tag{25}
\]

The usual hook generating field,
\[
\sum_{a,b\ge0}s_{(a\mid b)}(F)z^aw^b
=\frac{\operatorname{Exp}[(z-(-w))F]-1}{z+w},
\tag{26}
\]
therefore has an explicit thermal interaction with an opposite-source hook field. The shifted hooks in (13) are obtained by retaining the \(w\)-degrees at least \(N\) in (26) and dividing by \(w^N\), with the separate sign substitution \(z\mapsto-z\). For multiple fields, the interactions are products of the cross ratios in (25), while the complete undeformed packet remains the determinant minor in (15). This supplies a concrete deformation of the correlated Frobenius packet rather than independent norms for its hook entries.

Equations (18), (21), and (25) do not establish that the thermal dressing preserves a determinant or a partial permutation. Nor do they bound the complete dressed packet by \(\exp(C\sqrt{Nr})\) or \(\exp(O(N\log r))\). A successful estimate must control the thermal cross ratios together with the antisymmetric minors and the inverse source substitutions. Taking their separate absolute norms can introduce a radius-dependent exponential base in \(r\). The origin determinant and the thermal particle constraint identify precisely which coupled structure remains available before that loss.
