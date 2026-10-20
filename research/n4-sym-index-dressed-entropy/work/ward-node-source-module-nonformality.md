# Source-product module nonformality

The invariant normalized source is naturally a differential graded module over the polynomial algebra on the source products. Its derived fiber at the source-product origin is exactly the enlarged Littlewood complex. This observation makes a generalized determinantal resolution relevant, but also identifies a concrete obstruction: the source is not formal as a module over that polynomial algebra, already at native rank one, with two letters in each source alphabet, in parameter degree \(q^1u^0\).

In this example the derived fiber has eight total Betti dimensions, whereas separately resolving the ordinary homology groups gives twenty-four. Nonzero hyper-Tor differentials account for the difference. Thus a global resolution that starts from the degree-zero corank formula, or from the separate higher homology modules, must retain extension data. The calculation below is elementary and has not received independent review.

## Derived source-product fiber

Fix finite auxiliary spaces \(F,G\), and write

\[
A=\operatorname{Sym}(F\otimes G).
\]

Its generator \(c_{ij}\) acts on the normalized source complex \(\mathcal P_N(F,G)\) by multiplication by \(a_i b_j\). The generators have source bidegree \((1,1)\), parameter bidegree \((0,0)\), and homological degree zero.

The enlargement in [the Littlewood source note](ward-node-enlarged-littlewood-source.md) adjoins precisely the odd generators with differential \(a_i b_j\). Therefore there is an exact identification

\[
\boxed{
\mathcal L(E,E';V)^{GL(V)}
\cong
\mathcal P_N(F,G)\otimes_A^{\mathbf L}\mathbb C,
\qquad
\mathbb C=A/(F\otimes G).
}
\tag{1}
\]

Indeed, the ordinary Koszul resolution of \(\mathbb C\) over \(A\) is free, and tensoring it with \(\mathcal P_N\) gives exactly those extra odd generators and their differentials. Taking \(GL(V)\) invariants commutes with this construction because the source-product Koszul factors are invariant and taking invariants is exact in characteristic zero.

The identity of Euler characters

\[
\Phi_N=P_N\prod_{i,j}(1-f_i g_j)
\tag{2}
\]

is consequently the Euler-character shadow of a derived-fiber identity. It is stronger than a formal numerator identity, but it does not identify the enlarged homology with the direct sum of the ordinary Tor groups of the separate source homology modules.

The relevant spectral sequence is

\[
E^2_{p,j}
=\operatorname{Tor}^A_p\!\left(H_j(\mathcal P_N),\mathbb C\right)
\Longrightarrow
H_{p+j}\!\left(\mathcal L(E,E';V)^{GL(V)}\right),
\tag{3}
\]

with homological differential

\[
d_s:E^s_{p,j}\longrightarrow E^s_{p-s,j+s-1}.
\tag{4}
\]

It respects parameter degree, source degree, and both source general-linear groups.

## First parameter degree at rank one

Take \(N=1\) and \(\dim F=\dim G=2\). Write the scalar matrix coordinates as \(x,y\), the even source coordinates as \(a_i,b_j\), and the odd right-source coordinates as \(\beta_j\), so

\[
d\beta_j=xb_j.
\]

In parameter degree \(q^1u^0\), neither \(y\), the odd matrix generator, nor the odd left-source generators can occur. The invariant source complex in this parameter degree is exactly the two-term complex

\[
\mathcal K=[\,M_1\xrightarrow{\mu}D\,],
\tag{5}
\]

where \(M_1\) is in homological degree one and \(D\) in homological degree zero. Here

\[
\begin{aligned}
D
=\bigoplus_{r\ge0}\operatorname{Sym}^rF\otimes\operatorname{Sym}^rG
=A/(\Delta),\\
&\Delta=c_{11}c_{22}-c_{12}c_{21},\\
&M_1
=\bigoplus_{r\ge1}
\operatorname{Sym}^rF\otimes
\bigl(G\otimes\operatorname{Sym}^{r-1}G\bigr).
\end{aligned}
\tag{6}
\]

The copy of \(D\) in (5) is multiplied by \(x\); that common parameter weight is suppressed. A generator \(n_{ij}=a_i\beta_j\) of \(M_1\) maps to \(c_{ij}=a_i b_j\).

The image of \(\mu\) is the positive-degree ideal \(D_+\). Hence

\[
H_0(\mathcal K)=\mathbb C.
\tag{7}
\]

Multiplication on the \(G\) factor gives

\[
H_1(\mathcal K)
=M
=\bigoplus_{r\ge2}
\operatorname{Sym}^rF\otimes S_{(r-1,1)}G.
\tag{8}
\]

There is no other homology. Formula (8) also agrees with the \(q^1u^0\) part of the rank-one hook calculation in [the fixed-rank Euler note](ward-node-low-rank-euler-matrix.md).

Here and below \(A(-d)\) means that its free generator has balanced source degree \(d\).

## Minimal resolution of the derived object

The module \(D\) has the elementary free resolution

\[
0\longrightarrow
A(-2)\otimes\det F\otimes\det G
\xrightarrow{\Delta}
A
\longrightarrow D\longrightarrow0.
\tag{9}
\]

The module \(M_1\) has the resolution

\[
0\longrightarrow
A(-2)\otimes\det F\otimes G\otimes G
\longrightarrow
A(-1)\otimes F\otimes G
\longrightarrow M_1\longrightarrow0.
\tag{10}
\]

In coordinates the four relations in (10) are

\[
c_{1j}n_{2l}-c_{2j}n_{1l},
\qquad j,l\in\{1,2\}.
\tag{11}
\]

For completeness, fix \(l\). The two relations have coefficient matrix

\[
\begin{pmatrix}
-c_{21}&-c_{22}\\
c_{11}&c_{12}
\end{pmatrix},
\tag{12}
\]

whose determinant is \(\Delta\). Thus the relation map is injective over the polynomial ring \(A\). The proposed cokernel surjects onto the module with degree-\(r\) piece \(\operatorname{Sym}^rF\otimes\operatorname{Sym}^{r-1}G\). Both have Hilbert series

\[
\frac{2z-2z^2}{(1-z)^4}
=\frac{2z}{(1-z)^3}
=\sum_{r\ge1}r(r+1)z^r.
\]

This proves exactness for each \(l\), and hence (10).

Lift \(\mu\) to a chain map from (10) to (9). On the degree-zero free generators it sends \(n_{ij}\) to \(c_{ij}\). On the relation spaces it sends

\[
\det F\otimes G\otimes G
\longrightarrow
\det F\otimes\det G
\tag{13}
\]

by the exterior projection of the two \(G\) factors: applying \(\mu\) to (11) gives

\[
c_{1j}c_{2l}-c_{2j}c_{1l},
\]

which is zero for \(j=l\), \(\Delta\) for \((j,l)=(1,2)\), and \(-\Delta\) for \((j,l)=(2,1)\).

The surjective constant map (13) cancels one free pair in the total resolution of (5). Its kernel is \(\det F\otimes\operatorname{Sym}^2G\). The resulting minimal free complex representing \(\mathcal K\) is

\[
\boxed{
0\longrightarrow
A(-2)\otimes\det F\otimes\operatorname{Sym}^2G
\xrightarrow{d_2}
A(-1)\otimes F\otimes G
\xrightarrow{d_1}
A
\longrightarrow0.
}
\tag{14}
\]

Its terms have homological degrees two, one, and zero. It represents a complex with the two homology modules (7)–(8), rather than a resolution of one module.

The map \(d_1\) sends \(n_{ij}\) to \(c_{ij}\). A basis for the image of \(d_2\) is

\[
\begin{aligned}
v_{11}&=c_{11}n_{21}-c_{21}n_{11},\\
v_{12}&=c_{11}n_{22}-c_{21}n_{12}
       +c_{12}n_{21}-c_{22}n_{11},\\
v_{22}&=c_{12}n_{22}-c_{22}n_{12}.
\end{aligned}
\tag{15}
\]

These are syzygies of \(d_1\). They are linearly independent over the fraction field of \(A\), as is already seen after setting \(c_{11}=c_{22}=1\), \(c_{12}=c_{21}=0\). Thus \(d_2\) is injective. Every differential entry in (14) has positive source degree, so the complex is minimal.

Tensoring (14) with \(\mathbb C=A/A_+\) kills both differentials. By (1), the enlarged Littlewood homology in this parameter degree is therefore

\[
\boxed{
\begin{array}{c|c|c}
\text{homological degree}&\text{source degree}&\text{representation}\\ \hline
0&0&\mathbf1\\
1&1&F\otimes G\\
2&2&\det F\otimes\operatorname{Sym}^2G.
\end{array}
}
\tag{16}
\]

Its total ordinary dimension is \(1+4+3=8\). Its Euler source character, after restoring the parameter weight, is

\[
q\left(
1-s_{(1)}(F)s_{(1)}(G)
+s_{(1,1)}(F)s_{(2)}(G)
\right).
\tag{17}
\]

## Nonformality and hyper-Tor cancellation

The complex \(\mathcal K\) is not formal as a graded \(A\)-module. If it were quasi-isomorphic to the direct sum of its homology modules with zero differential, its derived fiber would contain

\[
\operatorname{Tor}^A_4(\mathbb C,\mathbb C)
=\Lambda^4(F\otimes G)\ne0
\tag{18}
\]

in total homological degree four. Equation (14) shows that its actual derived fiber vanishes above degree two. This proves nonformality. In particular, the full source cannot have a parameter-graded \(A\)-linear formality quasi-isomorphism.

The complete cancellation is also explicit. Put \(W=F\otimes G\), so

\[
\Lambda^2W
=\bigl(\det F\otimes\operatorname{Sym}^2G\bigr)
\oplus
\bigl(\operatorname{Sym}^2F\otimes\det G\bigr).
\]

The first summand maps injectively into the Koszul syzygies of the four variables \(c_{ij}\), by (15). Quotienting the ordinary Koszul resolution by this free summand gives the minimal resolution

\[
0\longrightarrow A(-4)\otimes\Lambda^4W
\longrightarrow A(-3)\otimes\Lambda^3W
\longrightarrow A(-2)\otimes\operatorname{Sym}^2F\otimes\det G
\longrightarrow M\longrightarrow0.
\tag{19}
\]

Exactness follows from exactness of the four-variable Koszul complex and injectivity of (15). Its Betti dimensions are \(3,4,1\), in source degrees \(2,3,4\). Resolving \(H_0=\mathbb C\) gives Betti dimensions \(1,4,6,4,1\). Thus the \(E^2\) page of (3), in this one parameter degree, has total dimension

\[
16+8=24.
\]

Only rows \(j=0,1\) are present, so only \(d_2\) can be nonzero. Comparing with (16) forces the following ranks:

\[
\begin{array}{c|c|c|c}
\text{source degree}&\text{domain }(p,j)&\text{target }(p,j)&
\operatorname{rank}d_2\\ \hline
2&(2,0)&(0,1)&3\\
3&(3,0)&(1,1)&4\\
4&(4,0)&(2,1)&1.
\end{array}
\tag{20}
\]

The degree-two domain has dimension six, leaving the three-dimensional representation in the last row of (16). The degree-three and degree-four pairs cancel completely.

## Consequence for a global corank resolution

The exact degree-zero source in [the corank note](ward-node-degree-zero-corank.md) identifies its ordinary multiplicity spaces as lower-rank node backgrounds. Equation (1) clarifies the additional datum required to pass from that statement to the enlarged source: a derived \(A\)-module, including the extensions between its homology groups.

A resolution of each \(H_j(\mathcal P_N)\) separately gives the \(E^2\) page of (3), not the enlarged homology. The example (20) proves that degeneration of this spectral sequence cannot be assumed even at the first positive parameter degree. It also shows why a determinantal resolution can become much larger when the differential linking homology modules is discarded.

This does not rule out a generalized Lascoux resolution of the full differential graded source, a filtration that retains the required extensions, or a positive upper bound using the \(E^2\) page. In the latter case the extra Tor multiplicity must be estimated; it does not disappear merely because the degree-zero corank decomposition has a single node bath.

No bound on those extension-compatible Betti multiplicities, no rank-uniform single-bath estimate, and no subquadratic rank prefactor is proved here. The concrete new obstruction is the explicit nonformality and nonzero hyper-Tor differential (20).
