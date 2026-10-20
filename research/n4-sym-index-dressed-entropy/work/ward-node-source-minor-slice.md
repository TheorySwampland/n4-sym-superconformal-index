# Derived source-minor slice and nonfree positive homology

An invertible \(k\times k\) minor of the source matrix \(C=ab\) does give an exact reduction of the normalized source complex from matrix rank \(N\) to \(N-k\). The residual complex is a partially enlarged Littlewood complex: the surviving cross-block entries of \(X,Y\) become new framed variables, with nonzero product differentials. It is generally not a smaller node complex tensored with a passive exterior factor. Already at \(N=2,k=1\), the invariant positive homology has a nonzero class supported at the node origin.

This calculation concerns localization at a source minor, not a formal slice at a closed orbit of the matrix pair. It does not supply the global Schur-matrix estimate in [the finite source pole note](ward-node-finite-source-pole.md). The derivation is new and has not received independent review.

## Localized complex

Use the matrix convention

\[
a:\mathbb C^N\longrightarrow\mathbb C^m,\qquad
b:\mathbb C^n\longrightarrow\mathbb C^N,
\]

with normalized Koszul differential

\[
d\Theta=XY,\qquad d\alpha=aY,\qquad d\beta=Xb.
\tag{1}
\]

Thus the even coordinate ring is \(\mathbb C[X,Y,a,b]\), and the odd equation module has rank \(N^2+mN+Nn\). This is the complex before \(GL_N\) invariants in [the enlarged source construction](ward-node-enlarged-littlewood-source.md).

Fix \(1\le k\le\min(N,m,n)\), and partition the frames into selected and remaining rows or columns:

\[
a=\begin{pmatrix}a_0\\a_1\end{pmatrix},\qquad
b=\begin{pmatrix}b_0&b_1\end{pmatrix},
\qquad
T=a_0b_0\in GL_k.
\tag{2}
\]

Set \(s=N-k\). On this open set,

\[
\mathbb C^N=\operatorname{im}(b_0)\oplus\ker(a_0).
\tag{3}
\]

The selected columns identify the first summand with \(\mathbb C^k\). Choosing a basis of the second summand puts the frames in the form

\[
b_0=\begin{pmatrix}I_k\\0\end{pmatrix},\qquad
a_0=\begin{pmatrix}T&0\end{pmatrix},\qquad
a_1=\begin{pmatrix}A&a'\end{pmatrix},\qquad
b_1=\begin{pmatrix}B\\b'\end{pmatrix}.
\tag{4}
\]

The remaining gauge group is \(GL_s\). The independent base coordinates are

\[
\mathcal R_0=
\mathbb C[T,\det(T)^{-1},A,B],
\qquad
\dim(T,A,B)=k(m+n-k).
\tag{5}
\]

This is a quotient-stack chart: choosing the basis of \(\ker(a_0)\) introduces exactly the remaining \(GL_s\) action. No quotient by a further \(GL_k\) is needed.

## Exact Koszul elimination

Write the \(X,Y\) matrices in \(k+s\) blocks. The selected equations \(Xb_0\) and \(a_0Y\), after multiplying the latter by \(T^{-1}\), are precisely the entries of

\[
X_{00},\ X_{10},\ Y_{00},\ Y_{01}.
\tag{6}
\]

These are \(2Nk\) distinct polynomial variables, hence a regular sequence. Eliminating their Koszul factors is a quasi-isomorphism, including in the presence of the remaining equation factors: filter the tensor product by the latter factors, whose terms are free, and resolve the quotient by the regular sequence (6). This is the standard regular-sequence Koszul elimination described in [Stacks, Lemma 15.31.2](https://stacks.math.columbia.edu/tag/062F) and the tensor-product argument of [Lemma 15.31.13](https://stacks.math.columbia.edu/tag/0669).

The surviving matrices are

\[
X=\begin{pmatrix}0&P\\0&X'\end{pmatrix},\qquad
Y=\begin{pmatrix}0&0\\H&Y'\end{pmatrix}.
\tag{7}
\]

The remaining equation list is exactly

\[
\begin{array}{c|c}
\text{original block}&\text{residual differential}\\ \hline
XY&
\begin{pmatrix}PH&PY'\\X'H&X'Y'\end{pmatrix}\\[3pt]
a_1Y&\begin{pmatrix}a'H&a'Y'\end{pmatrix}\\[3pt]
Xb_1&\begin{pmatrix}Pb'\\X'b'\end{pmatrix}.
\end{array}
\tag{8}
\]

In particular, the cross-block matrices \(P:\mathbb C^s\to\mathbb C^k\) and \(H:\mathbb C^k\to\mathbb C^s\) remain. Their parameter weights are \(q,u\), respectively. They are not removed by the selected equations.

Equivalently, form

\[
\mathsf L=\begin{pmatrix}X'\\P\\a'\end{pmatrix},
\qquad
\mathsf R=\begin{pmatrix}Y'&H&b'\end{pmatrix}.
\tag{9}
\]

The residual Koszul complex imposes every entry of \(\mathsf L\mathsf R\) except the bottom-right block \(a'b'\). Its odd rank is

\[
s^2+s(m+n)+k(m+n-k)
=N^2+(m+n-2k)N.
\tag{10}
\]

Thus, after \(GL_N\) invariants and localization at \(\det T\), (1) is quasi-isomorphic to \(\mathcal R_0\) tensored with the \(GL_s\)-invariant Koszul complex (8). In characteristic zero, taking invariants preserves the quasi-isomorphism.

One can also describe (8) as the normalized rank-\(s\) source with new left frames \((P,a')\) and right frames \((H,b')\), enlarged by the odd products

\[
PH,\qquad Pb',\qquad a'H,
\tag{11}
\]

while still omitting the odd products \(a'b'\). The number of extra product equations in (11) is \(k(m+n-k)\). They generally have nonzero differentials; replacing them by a zero-differential exterior algebra is not justified.

When \(m=n=k\), there are no \(a',b'\). The residual complex is the full Littlewood complex on the product of an \(N\times s\) matrix with an \(s\times N\) matrix, with diagonal \(GL_s\) acting on the \(X',Y'\) blocks. The original rank has decreased, but the outer product equation matrix still has size \(N\times N\).

## Rank stratum distinction

On the chart (4), the source matrix itself is

\[
C=ab=
\begin{pmatrix}
T&TB\\
A&AB+a'b'
\end{pmatrix}.
\tag{12}
\]

Consequently,

\[
\operatorname{rank}C=k
\quad\Longleftrightarrow\quad
a'b'=0.
\tag{13}
\]

The open-minor reduction (8) does not impose the right side of (13). Restricting to the ordinary rank-\(k\) source stratum imposes these additional even relations in the coefficient ring. A derived restriction requires the corresponding derived tensor product. Simply adjoining odd generators of differential \(a'b'\) describes a derived zero locus in the ambient residual coordinates; it must not be silently identified with ordinary restriction to the rank stratum.

In particular, localization at a source minor and formal restriction to an origin-multiplicity stratum of the node background are different operations.

## Minimal invariant homology

Take

\[
N=2,\qquad k=m=n=1.
\]

There is a harmless base factor \(\mathbb C[T,T^{-1}]\). The residual gauge group is \(GL_1\), and (8) becomes

\[
\mathbb C[x,y,p,h]\otimes
\Lambda(\theta,\alpha,\beta,\gamma),
\qquad
\begin{cases}
d\theta=xy,\\
d\alpha=py,\\
d\beta=xh,\\
d\gamma=ph.
\end{cases}
\tag{14}
\]

The parameter weights of \(x,p\) are \(q\), those of \(y,h\) are \(u\), and all four odd equation generators have weight \(qu\). The residual \(GL_1\) weights of \(p,\alpha\) are \(-1\), those of \(h,\beta\) are \(+1\), and \(x,y,\theta,\gamma\) are invariant.

Put

\[
z=ph,\qquad
\delta=h\alpha,\qquad
\epsilon=p\beta,\qquad
\zeta=\alpha\beta.
\tag{15}
\]

As a module, the invariant complex is free over \(\mathbb C[x,y,z]\), with basis

\[
\Lambda(\theta,\gamma)
\otimes\langle 1,\delta,\epsilon,\zeta\rangle.
\tag{16}
\]

The degrees of the second factor are \(0,1,1,2\). This is a module decomposition, not an exterior-algebra decomposition: for example, \(\delta\epsilon=z\zeta\). Its differential is

\[
d\delta=zy,\qquad
d\epsilon=zx,\qquad
d\zeta=y\epsilon-x\delta.
\tag{17}
\]

The invertible triangular basis change

\[
\delta'=\delta-y\gamma,\qquad
\epsilon'=\epsilon-x\gamma
\tag{18}
\]

gives \(d\delta'=d\epsilon'=0\) and
\(d\zeta=y\epsilon'-x\delta'\).
As a complex of free modules, (16) now splits into the Koszul factors on \(z,xy\) and the residual three-term module complex. Since \(z,xy\) is regular in \(\mathbb C[x,y,z]\), eliminate these two factors and write

\[
\mathcal B_1=\mathbb C[x,y]/(xy).
\]

The remaining complex is

\[
\mathcal B_1\zeta
\xrightarrow{\ \zeta\mapsto y\epsilon'-x\delta'\ }
\mathcal B_1\delta'\oplus\mathcal B_1\epsilon'
\xrightarrow{\ 0\ }\mathcal B_1.
\tag{19}
\]

The first map is injective: its kernel is
\(\operatorname{Ann}(x)\cap\operatorname{Ann}(y)=(y)\cap(x)=0\).
Therefore the complete invariant homology is

\[
\boxed{
\begin{aligned}
H_0&=\mathcal B_1,\\
H_1&=
\frac{\mathcal B_1\delta'\oplus\mathcal B_1\epsilon'}
{\mathcal B_1(x\delta'-y\epsilon')},\\
H_i&=0\qquad(i\ge2).
\end{aligned}}
\tag{20}
\]

Here

\[
\deg(\delta')=qu^2,\qquad
\deg(\epsilon')=q^2u.
\]

The class

\[
\tau=x\delta'=y\epsilon',
\qquad
\deg(\tau)=q^2u^2,
\tag{21}
\]

is nonzero and satisfies \(x\tau=y\tau=0\). For example, nonvanishing follows by mapping \(H_1\) to the three-dimensional module with basis \(\delta',\epsilon',\tau\), actions \(x\delta'=\tau\), \(y\epsilon'=\tau\), and all other \(x,y\) actions zero. Those actions respect \(xy=0\) and the relation in (20).

Hence \(H_1\) is not a free \(\mathcal B_1\)-module. A tensor product of the rank-one node complex with a finite-dimensional passive zero-differential factor would have free \(\mathcal B_1\)-homology, so such a splitting is ruled out even after taking gauge invariants.

The ordinary positive-homology Hilbert series is explicitly

\[
\operatorname{Hilb}H_1
=\frac{qu^2}{1-u}
+\frac{q^2u}{1-q}
+q^2u^2
=B_1(q,u)(qu^2+q^2u-q^2u^2),
\tag{22}
\]

where \(B_1=(1-qu)/((1-q)(1-u))\). Thus the complete localized Euler character, with the Laurent base factor suppressed, is

\[
B_1(q,u)(1-qu^2-q^2u+q^2u^2).
\tag{23}
\]

The negative term in the second expression for (22) is a presentation relation; the first expression displays the nonnegative homology coefficients.

## Maximal source rank

At the other endpoint \(k=N\), the residual matrix rank \(s\) is zero. All the differentials in (8) vanish. Therefore the localized homology is a free exterior algebra over \(\mathcal R_0\), with

\[
N(m+n-N)
\tag{24}
\]

odd generators. In particular, when \(m=n=N\),

\[
H_\bullet
\cong
\mathbb C[T,\det(T)^{-1}]
\otimes\Lambda^\bullet(\mathbb C^{N^2}),
\tag{25}
\]

and every exterior generator has parameter weight \(qu\). The total parameter-weighted dimension of the exterior fiber is
\((1+QU)^{N^2}\).

Equation (25) is a local statement after source localization. It is not a lower bound for the global Schur operator norm: the localization permits inverse source determinants, and chart coordinates do not retain the complete \(GL_m\times GL_n\) Schur decomposition. It does show that taking raw dimensions of the local exterior fibers introduces a quadratic-rank exponential before any global representation-theoretic cancellation or grouping.

## Consequence

The source-minor cover gives an exact algebraic reduction, but it does not reduce the problem to a node of rank \(N-k\) with uniformly small passive corrections. The surviving cross-block frames have active product differentials, and their invariant homology can contain torsion on lower node strata. Any global estimate built from this cover must control these modules and the source-equivariant gluing, rather than only count the number of minors or exterior generators.

No estimate of the form
\(\exp[O(N\log(r+2))+O(N\log(N+2))]\)
for the full Schur matrix follows from the local calculation. A filtration allowing determinantal or other nonfree modules remains possible; the calculation identifies an explicit module that such a filtration must accommodate.
