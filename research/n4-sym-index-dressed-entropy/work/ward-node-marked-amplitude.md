# Quadratic amplitude for marked node homology

Date: 2026-10-20. The Littlewood summands that can survive with \(h\) endomorphism marks have homological degree at most \(h^2\), uniformly in the matrix rank. More precisely, the degree is at most \(m(2H-m)\), where \(m\) counts successful rim-strip removals and \(H\) is the largest prefix difference between the modified middle highest weight and the endpoint Cartan highest weight. The derived normalization by \(2h\) marked Koszul maps therefore has no homology above degree \(h^2+2h\). There are fewer than \(14^h\) possible crossing diagrams.

These statements bound the homological range and the number of crossing shapes. They do not bound the symmetric-group multiplicities or the complete normalized character. The derivation below awaits independent review.

## Setup

Use the matrix complex and marked covariant from [ward-node-invariant.md](ward-node-invariant.md) and [ward-node-connected.md](ward-node-connected.md):

\[
K_N=\mathbb C[X_{ij},Y_{ij}]\otimes\Lambda(\Theta_{ij}),
\qquad d\Theta=XY,
\qquad
\mathcal M_{N,h}
=\left(K_N\otimes\operatorname{End}(\mathbb C^N)^{\otimes h}\right)^{GL_N}.
\tag{1}
\]

The homological degree of each \(\Theta\) is one. For the normalized complex, let

\[
\mathcal C_{N,h}
=\operatorname{Koszul}(A_1,\ldots,A_h,B_1,\ldots,B_h;\mathcal M_{N,h}),
\qquad
A_i(T)=TX,\quad B_i(T)=YT.
\tag{2}
\]

All homological degrees are nonnegative and the differentials lower degree.

The Littlewood decomposition in [Sam–Snowden–Weyman, Section 5](https://arxiv.org/html/1209.3509#S5) expresses a nonzero endpoint summand, indexed by partitions \((\lambda,\mu)\), as

\[
S_\lambda(V^*)\otimes S_\mu(V)
\otimes S_{[\alpha,\beta]}(V)
\quad\text{in degree }i_N(\lambda,\mu),
\qquad
(\alpha,\beta)=\tau_N(\lambda,\mu).
\tag{3}
\]

Only \(\ell(\lambda),\ell(\mu)\le N\) occur. The pair \((\alpha,\beta)\) is admissible, meaning \(\ell(\alpha)+\ell(\beta)\le N\). Define zero-padded weights

\[
\eta_j=\lambda_j-\mu_{N+1-j},
\qquad
\zeta_j=\alpha_j-\beta_{N+1-j},
\qquad 1\le j\le N.
\tag{4}
\]

Here \(\eta\) is the endpoint Cartan highest weight and \(\zeta\) is the middle highest weight.

For \(N\ge2\), put

\[
H=\max_{1\le k<N}
\sum_{j=1}^k(\zeta_j-\eta_j).
\tag{5}
\]

The existing marked selection rule is

\[
\zeta\preceq\eta+h(e_1-e_N),
\quad\text{hence}\quad H\le h,
\tag{6}
\]

whenever (3) contributes to \(H_\bullet(\mathcal M_{N,h})\). Indeed, \(\eta+h(e_1-e_N)\) is the highest weight of the Cartan component of the endpoint tensor product with \(\operatorname{End}(V)^{\otimes h}\); every constituent is dominated by it.

## Theorem

Suppose \((\lambda,\mu)\) is nonacyclic under the general-linear modification rule and let \(m\) be its number of successful simultaneous rim-strip removals. Then every prefix difference in (5) is nonnegative, \(0\le m\le H\), and

\[
\boxed{\quad
i_N(\lambda,\mu)\le m(2H-m)\le H^2.
\quad}
\tag{7}
\]

Consequently,

\[
\boxed{\quad
H_i(\mathcal M_{N,h})=0\quad(i>h^2),
\qquad
H_j(\mathcal C_{N,h})=0\quad(j>h^2+2h).
\quad}
\tag{8}
\]

These bounds hold for every \(N\ge1\) and \(h\ge0\). They are statements about total homology, with the symmetric-group actions retained.

## One rim strip

Consider a successful modification step with input partitions \((\widetilde\lambda,\widetilde\mu)\) of lengths \(r,s\le N\). Its common strip length is

\[
L=r+s-N-1\ge1.
\tag{9}
\]

Let \(w,v\) be the widths of the strips removed from \(\widetilde\lambda,\widetilde\mu\), respectively, and \(p,q\) their top rows. Write

\[
R_i=\widetilde\lambda_i-\widetilde\lambda'_i,
\qquad
S_i=\widetilde\mu_i-\widetilde\mu'_i,
\qquad
A(k)=\sum_{i\le k}R_i,\quad B(k)=\sum_{i\le k}S_i.
\tag{10}
\]

The bottom-left rim strip in \(\widetilde\lambda\) removes its entire bottom row. In each preceding row that it meets, it removes the boxes from column \(\widetilde\lambda_{i+1}\) through column \(\widetilde\lambda_i\). Therefore

\[
R_i=
\begin{cases}
0,&i<p,\\
\widetilde\lambda_i-\widetilde\lambda_{i+1}+1,&p\le i<r,\\
\widetilde\lambda_r,&i=r,\\
0,&i>r,
\end{cases}
\quad
w=\widetilde\lambda_p,
\quad
L=w+r-p.
\tag{11}
\]

In particular,

\[
A(k)=
\begin{cases}
0,&k<p,\\
L-r+k+1-\widetilde\lambda_{k+1},&p\le k<r,\\
L,&k\ge r.
\end{cases}
\tag{12}
\]

The analogous formulas hold for \(B\), with \(r,p,w,\widetilde\lambda\) replaced by \(s,q,v,\widetilde\mu\).

Set

\[
a=N+1-s,\qquad b=r-1.
\tag{13}
\]

Then \(b-a+1=L\), \(p=a+w\), and \(q=N+1-r+v\). The change in the endpoint prefix weight caused by this step is exactly

\[
D(k)
=\sum_{j\le k}
\left[
(\widetilde\lambda'_j-\widetilde\mu'_{N+1-j})
-(\widetilde\lambda_j-\widetilde\mu_{N+1-j})
\right]
=L-A(k)-B(N-k).
\tag{14}
\]

For \(a\le k\le b\), equation (12) gives

\[
A(k)\le k-a,\qquad B(N-k)\le b-k.
\tag{15}
\]

The inequalities also hold in the respective zero-prefix cases. Thus

\[
D(k)\ge L-(b-a)=1\qquad(a\le k\le b).
\tag{16}
\]

For \(k<a\), one has \(A(k)=0\) and \(B(N-k)=L\). For \(k>b\), one has \(A(k)=L\) and \(B(N-k)=0\). Hence

\[
\boxed{\quad
D(k)>0\ \Longleftrightarrow\ k\in I:=[a,b],
\qquad D(k)\in\mathbb Z_{\ge0}.
\quad}
\tag{17}
\]

The interval is contained in \(\{1,\ldots,N-1\}\). At the point \(k=p-1=a+w-1\in I\), the first prefix is zero, while (15) bounds the second by \(L-w\). Thus \(D(k)\ge w\). Likewise, at \(k=N-q+1=b-v+1\in I\), the second prefix is zero and \(D(k)\ge v\). Consequently,

\[
M:=\max_kD(k)\ge\max(w,v),
\qquad
w+v-1\le2M-1.
\tag{18}
\]

The left side of the final inequality is the homological increment of this modification step.

## Nested prefix

Apply the construction above to successive steps \(t=1,\ldots,m\), obtaining \(D_t,I_t,M_t\). A successful bottom-left strip removes the entire bottom row from both partitions, so both lengths strictly decrease. It follows that the nonempty integer intervals are nested:

\[
I_1\supsetneq I_2\supsetneq\cdots\supsetneq I_m.
\tag{19}
\]

The endpoint prefix changes telescope:

\[
\sum_{t=1}^mD_t(k)=\sum_{j=1}^k(\zeta_j-\eta_j).
\tag{20}
\]

This proves nonnegativity of all the final prefix differences. At a maximizer of \(D_t\), every preceding \(D_u\), \(u<t\), contributes at least one by (17) and (19); all subsequent terms contribute nonnegatively. Therefore

\[
M_t+t-1\le H.
\tag{21}
\]

Any point of \(I_m\) receives at least one from each step, so \(m\le H\). Summing (18) now gives

\[
\begin{aligned}
i_N(\lambda,\mu)
&=\sum_{t=1}^m(w_t+v_t-1)\\
&\le\sum_{t=1}^m(2H-2t+1)\\
&=m(2H-m)
=H^2-(H-m)^2
\le H^2.
\end{aligned}
\tag{22}
\]

If \(m=0\), the input pair is already admissible, \(\zeta=\eta\), and \(i_N=H=0\). This proves (7).

## Marked consequence

For \(N\ge2\), combine (7) with the necessary condition (6) to obtain the first assertion in (8). Each bidegree is finite-dimensional, and taking \(GL_N\) invariants is exact, so the Littlewood decomposition applies directly to the marked homology.

Filter the total complex (2) by marked Koszul degree. Its first homology page consists of

\[
H_i(\mathcal M_{N,h})
\otimes\Lambda^j(\mathbb C^h\oplus\mathbb C^h),
\qquad 0\le j\le2h,
\tag{23}
\]

with the appropriate \(q,u\) degree shifts. Since \(i\le h^2\), every nonzero term has total homological degree at most \(h^2+2h\). The bounded spectral sequence proves the second assertion in (8). The filtration respects the independent permutations of the left and right cone factors from [ward-node-degree-zero-fiber.md](ward-node-degree-zero-fiber.md), so no character projection is discarded.

For \(N=1\), the original matrix complex is the Koszul complex of the nonzero divisor \(xy\), and its homology is concentrated in degree zero. The same spectral sequence gives the stronger normalized bound \(j\le2h\). For \(h=0\), (8) agrees with unmarked invariant formality.

## Crossing count

Write \(a_i=\lambda_i^{\mathsf t}\) and \(b_j=\mu_j^{\mathsf t}\). As recalled in [ward-node-invariant.md](ward-node-invariant.md), the nonacyclic modification has crossing diagram

\[
\mathscr D_N(\lambda,\mu)
=\{(i,j):a_i+b_j\ge N+i+j\},
\qquad
|\mathscr D_N(\lambda,\mu)|=i_N(\lambda,\mu).
\tag{24}
\]

This is a Young diagram. Hence the number of possible crossing shapes for a contributing \(h\)-marked summand is at most

\[
\sum_{d=0}^{h^2}p(d).
\tag{25}
\]

For any \(\varepsilon>0\), the partition product gives

\[
\begin{aligned}
\sum_{d=0}^{h^2}p(d)
&\le e^{\varepsilon h^2}
\prod_{n\ge1}(1-e^{-\varepsilon n})^{-1},\\
\log\prod_{n\ge1}(1-e^{-\varepsilon n})^{-1}
&=\sum_{\ell\ge1}\frac1{\ell(e^{\varepsilon\ell}-1)}
\le\frac{\pi^2}{6\varepsilon}.
\end{aligned}
\tag{26}
\]

Taking \(\varepsilon=\pi/(\sqrt6\,h)\) yields, for \(h\ge1\),

\[
\boxed{\quad
\#\{\text{possible crossing shapes}\}
\le\exp\!\left(\pi\sqrt{\frac23}\,h\right)<14^h.
\quad}
\tag{27}
\]

This counts crossing shapes only. Many endpoint pairs and multiplicity spaces can share the same crossing shape.

## Linear-bound example

The bound \(i_N\le2H-1\) fails. Take

\[
N=12,\qquad
\lambda=\mu=(4^5,2^3,1^4).
\tag{28}
\]

The first modification removes strips of length \(11\) and width \(4\) from each partition, leaving \((4^4,1^3)\). The second removes the bottom box from each, leaving the admissible pair

\[
\alpha=\beta=(4^4,1^2).
\tag{29}
\]

Thus \(m=2\), \(i_N=7+1=8\). The endpoint and middle weights are

\[
\eta=(3^4,2,0^2,-2,-3^4),
\qquad
\zeta=(4^4,1^2,-1^2,-4^4).
\tag{30}
\]

Their prefix difference has maximum \(H=4\), so \(i_N=2H\). This example concerns the combinatorial quantity \(H\); it does not assert that four marks realize the corresponding middle representation.

## Remaining estimate

The theorem removes the matrix rank from the homological range and bounds the number of crossing shapes by a universal exponential in the mark count. It does not bound the size of any individual multiplicity space, the parameter-degree sum at a fixed crossing shape, or the matching-cycle trace after the marked Koszul differential.

In particular, (8) and (27) do not by themselves imply a universal activity radius with a single thermal background or a prefactor of size \(\exp(o(N^2))\). A permutation-preserving multiplicity estimate remains necessary.
