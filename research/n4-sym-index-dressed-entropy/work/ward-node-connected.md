# Derived marked fiber and stable Ward cancellation

The factors $M_m=(1-q^m)(1-u^m)$ in the connected Ward insertion have an exact realization as a derived Koszul fiber of a matrix covariant complex. In stable rank that fiber is the conjugation representation $\mathbb C[\mathfrak S_h]$ times one copy of the unmarked axis background. This proves the full stable Gaussian cancellation without taking absolute values. At finite rank the normalized marked homology is supported on configurations containing the node origin, and the correction to the stable character is the derived fiber of the trace-identity complex. No uniform estimate for that object is proved here. These deductions complement the unmarked formality theorem and marked counterexample in [ward-node-invariant.md](ward-node-invariant.md); they have not received independent review.

## Marked matrix character

For $V=\mathbb C^N$, put

$$
K_N=\mathbb C[X_{ij},Y_{ij}]\otimes\Lambda(\Theta_{ij}),
\qquad d\Theta=XY,
\qquad \deg(X,Y,\Theta)=(q,u,qu).
\tag{1}
$$

The exterior degree is the homological degree. For $h\ge1$, define the complex of marked covariants

$$
\mathcal M_{N,h}=
\left(K_N\otimes\operatorname{End}(V)^{\otimes h}\right)^{GL(V)}.
\tag{2}
$$

The symmetric group $\mathfrak S_h$ permutes the endomorphism slots. If $g_\nu$ has cycle type $\nu\vdash h$, its trace on these slots, evaluated at a unitary matrix $U$, is

$$
\operatorname{Tr}\left(g_\nu\operatorname{Ad}(U)^{\otimes h}\right)
=\prod_{m\ge1}|p_m(U)|^{2n_m(\nu)}.
\tag{3}
$$

Let $\chi_{q,u}^{\mathrm E}(-;g)$ denote the bigraded Euler trace of $g$. Write

$$
Z_N(\mathbf c)=\int_{U(N)}\exp\left(\sum_{m\ge1}c_m\frac{|p_m(U)|^2}{m}\right)dU,
\qquad c_m=q^m+u^m-(qu)^m.
$$

The Molien Euler character and (3) give the exact formal identity

$$
\chi_{q,u}^{\mathrm E}(\mathcal M_{N,h};g_\nu)
=\left.\left(\prod_m m^{n_m(\nu)}\right)
\partial_{\mathbf c}^{\mathbf n(\nu)}Z_N(\mathbf c)
\right|_{\mathbf c=\mathbf c(q,u)}.
\tag{4}
$$

Thus the tensor marks retain the actual holonomy insertion, including its permutation character. Replacing them by coordinate functions $\operatorname{Tr}(X^m)$ would not give (4).

## Koszul realization of the normalization

On the $i$th endomorphism slot define the even chain maps

$$
A_i(T)=TX,\qquad B_i(T)=YT.
\tag{5}
$$

They have weights $q,u$ respectively. All $2h$ maps commute, including $A_iB_i=B_iA_i$, and they commute with the differential of (1). They are equivariant for simultaneous conjugation; relabeling slots relabels the pairs $(A_i,B_i)$.

Let

$$
R_h=\mathbb C[a_1,\ldots,a_h,b_1,\ldots,b_h],
\qquad \deg a_i=q,\quad\deg b_i=u,
$$

act by (5). Define

$$
\boxed{\quad
\mathcal C_{N,h}
=\mathbb C\mathbin{\otimes^{\mathbf L}_{R_h}}\mathcal M_{N,h}
=\operatorname{Koszul}(A_1,\ldots,A_h,B_1,\ldots,B_h;\mathcal M_{N,h}).
\quad}
\tag{6}
$$

The Koszul differential and the original differential are totalized with the usual sign. If $g_\nu$ permutes the slots, its alternating trace on the exterior generators is

$$
\det(1-qg_\nu)\det(1-ug_\nu)
=\prod_m(1-q^m)^{n_m(\nu)}(1-u^m)^{n_m(\nu)}.
\tag{7}
$$

Consequently, without any regular-sequence assumption,

$$
\boxed{
\chi_{q,u}^{\mathrm E}(\mathcal C_{N,h};g_\nu)
=\left.\left(\prod_m m^{n_m(\nu)}M_m^{n_m(\nu)}\right)
\partial_{\mathbf c}^{\mathbf n(\nu)}Z_N(\mathbf c)
\right|_{\mathbf c=\mathbf c(q,u)}.
}
\tag{8}
$$

The orientation in (5) matters for the stable description below. Under the trace pairing $T\mapsto\operatorname{Tr}(TZ_i)$, right multiplication by $X$ inserts $X$ immediately before $Z_i$, while left multiplication by $Y$ inserts $Y$ immediately after it. The opposite pair has the same Euler factor (7), but its action on normal open words is not free: left multiplication by $X$ kills the nonzero word $Y$ modulo $XY=0$.

## Stable normal word

Consider the free associative differential graded algebra

$$
\mathcal A_h=T(x,y,\theta,z_1,\ldots,z_h),
\qquad d\theta=xy,
$$

where $\theta$ has degree one and the other letters have degree zero. Retain only multidegree one in every $z_i$. The stable trace complex is the corresponding marked part of the free graded-commutative algebra on nonconstant cyclic words, with graded cyclic signs.

This description follows from the differential graded trace invariant theorem and its stable form in [Berest–Ramadoss, Theorems 3.1, 4.2 and 7.5](https://arxiv.org/pdf/1304.1753). In this case its homology can also be computed directly. Expand every $\theta$ into $xy$. For a fixed expanded word, each lift is a choice of occurrences of $xy$ to replace by $\theta$. Distinct occurrences never overlap, because the final letter $y$ differs from the initial letter $x$. If there is at least one occurrence, these lifts form the tensor product of nonempty two-term complexes with nonzero differential, and hence an acyclic cube. For a cyclic word one takes coinvariants by its finite rotation stabilizer, which is exact in characteristic zero. Words with no occurrence survive in degree zero. Taking the free graded-commutative algebra preserves this homology calculation degree by degree.

An unmarked normal cyclic word is a pure power of $x$ or a pure power of $y$. A marked normal cyclic word consists of marks separated by intervals $y^a x^b$. Hence the stable marked homology has the following explicit description. Put

$$
\mathcal B_\infty=\mathbb C[t_1,t_2,\ldots,s_1,s_2,\ldots],
\qquad \deg t_j=q^j,\quad\deg s_j=u^j.
$$

There is an $R_h$-linear, $\mathfrak S_h$-equivariant identification

$$
H_0(\mathcal M_{\infty,h})
\cong \mathcal B_\infty\otimes\mathbb C[\mathfrak S_h]\otimes R_h,
\qquad H_{>0}(\mathcal M_{\infty,h})=0.
\tag{9}
$$

Here $\mathfrak S_h$ acts on its group algebra by conjugation and on $R_h$ by simultaneous permutation of the variable pairs. The basis vector for $\sigma\in\mathfrak S_h$ is the product of traces whose ordered mark lists are the cycles of $\sigma$. On the edge $i\to\sigma(i)$ the general interval is

$$
Z_iY^{\alpha_i}X^{\beta_{\sigma(i)}}Z_{\sigma(i)},
\tag{10}
$$

generated freely by $b_i^{\alpha_i}a_{\sigma(i)}^{\beta_{\sigma(i)}}$. This also proves the asserted $R_h$ freeness in (9), with no choice of cyclic base point.

Taking the derived fiber of (9) now gives the stable cancellation as a homological identity:

$$
\boxed{
\mathcal C_{\infty,h}\simeq
\mathcal B_\infty\otimes\mathbb C[\mathfrak S_h]
\quad\text{in homological degree zero}.
}
\tag{11}
$$

It retains just one unmarked background, independent of $h$.

## Centralizer trace and Gaussian subtraction

Set

$$
Z_\infty(q,u)=\operatorname{Hilb}\mathcal B_\infty
=\prod_{m\ge1}\frac1{(1-q^m)(1-u^m)},
\qquad z_\nu=\prod_m m^{n_m(\nu)}n_m(\nu)!.
$$

Conjugation by $g_\nu$ fixes precisely its centralizer in $\mathfrak S_h$, of size $z_\nu$. Equations (9)–(11) therefore give

$$
\begin{aligned}
\chi^{\mathrm E}_{q,u}(\mathcal M_{\infty,h};g_\nu)
&=Z_\infty\,z_\nu\prod_mM_m^{-n_m(\nu)},\\
\chi^{\mathrm E}_{q,u}(\mathcal C_{\infty,h};g_\nu)
&=Z_\infty\,z_\nu.
\end{aligned}
\tag{12}
$$

Dividing the second line by $Z_\infty\prod_m m^{n_m(\nu)}$ leaves $\prod_m n_m(\nu)!$. These are exactly the moments of independent normalized exponential variables, one for each mode. Thus their connected cumulant vanishes unless all the mode labels agree; for $r$ occurrences of one mode it equals $(r-1)!$. This is the term subtracted by $\log\prod_m(1-c_m)$ in the definition of $\log F$.

For completeness, at finite rank or after grand summation let $Z$ denote the corresponding partition function and, for a nonempty set of labeled mode insertions $B$, define

$$
\mathfrak m_B=
\left.\frac{\prod_{i\in B}M_{m_i}}{Z}
\left(\prod_{i\in B}\partial_{c_{m_i}}\right)Z\right|_{\mathbf c=\mathbf c(q,u)}.
$$

Equation (8) expresses this quantity as the normalized Euler trace of the matching marked fiber, divided by $\prod_{i\in B}m_i$. The connected expression is exactly

$$
\left.\prod_{i=1}^rM_{m_i}
\partial_{c_{m_1}}\cdots\partial_{c_{m_r}}\log Z\right|_{\mathbf c=\mathbf c(q,u)}
=\sum_{\pi\in\Pi_r}(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{B\in\pi}\mathfrak m_B.
\tag{13}
$$

Subtracting the stable value just identified gives the connected Ward quantity. Formula (13) is an identity; bounding its blocks separately does not preserve the single-background property of (11).

## Finite-rank trace identity

Let $\mathcal T_{\infty,h}$ be the stable marked trace complex used above. Evaluation on $N\times N$ matrices is surjective degree by degree by the differential graded trace invariant theorem. Its kernel is a differential subcomplex $\mathcal I_{N,h}$, so

$$
0\longrightarrow\mathcal I_{N,h}\longrightarrow
\mathcal T_{\infty,h}\longrightarrow\mathcal M_{N,h}
\longrightarrow0.
\tag{14}
$$

All maps respect the corrected $R_h$ action. Applying the derived fiber gives a distinguished triangle

$$
\mathbb C\mathbin{\otimes^{\mathbf L}_{R_h}}\mathcal I_{N,h}
\longrightarrow\mathcal B_\infty\otimes\mathbb C[\mathfrak S_h]
\longrightarrow\mathcal C_{N,h}\longrightarrow.
\tag{15}
$$

Thus the finite-rank correction to (12) is exactly the Euler character of the first term of (15). The acyclic-cube contraction proving (9) is not known to preserve $\mathcal I_{N,h}$. It cannot simply be pushed through the finite-rank quotient: [ward-node-invariant.md](ward-node-invariant.md) exhibits nonzero marked higher homology already for one mark at $N=2$, and families with $h$ marks in homological degree $2h-1$.

The character at parameter degree $(0,0)$ is another necessary normalization check. For $N\ge h$, it is the conjugation character of $\mathbb C[\mathfrak S_h]$, of dimension $h!$ at the identity. Its matching-cycle trace is $z_\nu$, however, and the mode factors in (8) turn this into $\prod_m n_m(\nu)!$. A bound on total marked dimension would erase precisely the cancellation needed for the connected target.

## Support at the node origin

There is a finite-rank support statement specific to the normalized fiber. Let $h>0$ and identify the unmarked invariant ring with

$$
\mathcal B_N=\mathbb C[\operatorname{Sym}^N\{xy=0\}]
$$

as in [ward-node-invariant.md](ward-node-invariant.md). Then

$$
\boxed{\quad
\operatorname{Supp}_{\mathcal B_N}H_\bullet(\mathcal C_{N,h})
\subseteq
\{\text{configurations containing the node origin}\}.
\quad}
\tag{16}
$$

Here support is set-theoretic; the assertion supplies no uniform bound on the thickness of that support.

To prove it, first form the marked Koszul complex before taking invariants. Its homology is a finite module over $\mathbb C[X,Y]/(XY)$: the complex is bounded with finite free terms over $\mathbb C[X,Y]$, and multiplication by every entry of $XY$ is null-homotopic using the original exterior generators. Finite generation of invariant covariants makes the invariant homology a finite $\mathcal B_N$-module. Taking invariants is exact, and it commutes with localization and completion at invariant ideals.

Put $f=\det(X+Y)$. A closed orbit in $\{XY=0,f\ne0\}$ is a direct sum of nonzero $X$-axis and nonzero $Y$-axis simple representations. Indeed, every simple representation of $\mathbb C\langle x,y\rangle/(xy)$ is one-dimensional: $\operatorname{im}Y$ is an invariant subspace, so either $Y=0$ or $Y$ is invertible and $X=0$; the remaining one-variable algebra has only one-dimensional simple modules.

Write $V=U\oplus W$ for the nonzero $X$ and nonzero $Y$ blocks. Formally near this closed orbit, the disjoint invertible and zero spectra allow block diagonalization of $X$. The Sylvester map between the two blocks is invertible, so the change-of-basis directions are removed and the residual group is $GL(U)\times GL(W)$. We may write

$$
X=\begin{pmatrix}A&0\\0&D\end{pmatrix},
\qquad
Y=\begin{pmatrix}E&F\\C&B\end{pmatrix},
\qquad A,B\text{ invertible}.
\tag{17}
$$

The equations $XY=0$ are $(AE,AF,DC,DB)$. Invertible changes of Koszul generators replace these by the regular coordinates $(E,F,D)$ and zero. For example, the excess generator

$$
\Theta_{WU}-\Theta_{WW}B^{-1}C
$$

has differential $DC-DBB^{-1}C=0$. Rescale the other generators by $A^{-1}$ and $B^{-1}$ and eliminate the regular coordinates. The completed local differential graded base is therefore quasi-isomorphic to

$$
\widehat{\mathbb C[A,B,C,\det(A)^{-1},\det(B)^{-1}]}\otimes\Lambda(\eta),
\qquad d=0.
\tag{18}
$$

Both the coordinate generators of $C$ and the excess odd generators $\eta$ transform as

$$
\operatorname{Hom}(U,W)^*=U\otimes W^*.
\tag{19}
$$

The matrices on this base are $X=\operatorname{diag}(A,0)$ and $Y=\left(\begin{smallmatrix}0&0\\C&B\end{smallmatrix}\right)$. For one marked slot, the two commuting Koszul maps factor into the complexes for $Y$ on $V$ and $X^*$ on $V^*$. Using $B^{-1}$ and $A^{-1}$ contracts their invertible blocks. Their remaining kernel and cokernel copies are $U$ and $W^*$ respectively. Thus each surviving mark is a copy of $U\otimes W^*$ in homological shifts $0,1,1,2$.

Under the relative central subgroup $(tI_U,I_W)$, every generator in (19) and every surviving mark has weight $+1$, while the $A,B$ background has weight zero. Every formal series term with $h$ marks therefore has weight at least $h>0$. Its invariant part vanishes. If $U=0$ or $W=0$, one marked Koszul map is invertible and the complex is already acyclic. This proves vanishing of the completed invariant homology at every closed quotient point with $f\ne0$. Finite generation and faithful completion imply

$$
H_\bullet(\mathcal C_{N,h})[f^{-1}]=0.
\tag{20}
$$

On the diagonal node configuration, $f=\prod_i(x_i+y_i)$, so its zero set is exactly the origin-incidence locus. This proves (16).

Equivalently, if $e_p(X),f_q(Y)$ are elementary characteristic coefficients, this reduced locus has ideal

$$
J_N=(e_p(X)f_{N-p}(Y):0\le p\le N),
\qquad \mathcal B_N/J_N\cong\mathcal B_{N-1}.
\tag{21}
$$

The finite modules in (16) are annihilated by some power of $J_N$, but the argument does not bound that power in $N$ or $h$. It also does not factor the module over $\mathcal B_{N-1}$ or control its permutation character. Such a controlled filtration would be a substantive strengthening.

## Remaining estimate

The concrete analytic task is to bound the connected, matching-cycle Euler traces of the derived trace-identity fiber in (15), with one parameter-dependent background factor. The stable freeness in (9) and origin support in (16) establish where the cancellation occurs and where its finite-rank defect can remain. Neither supplies a uniform bound on the multiplicity or thickness of the defect. A finite-rank contraction, resolution, or connected expansion that retains the permutation character would be new input. The exact source-preserving analytic representations and the positive-real diagonal estimate in [ward-grand-fermion.md](ward-grand-fermion.md) offer complementary ways to test such an input.
