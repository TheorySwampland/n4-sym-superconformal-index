# Enlarged Littlewood source and Cauchy transfer

The complete normalized marked source is the Euler character of a differential graded subalgebra of a larger Littlewood complex. The omitted generators form precisely one exterior copy of the product of the two source alphabets. Consequently the original source is obtained from the enlarged Littlewood Euler character by multiplication by the ordinary Cauchy kernel. This operation transfers an exponential operator bound \(A_NL^r\) for the degree-\(r\) Schur multiplicity matrix to \(A_N(1+L)^r\), with the same background factor. The larger complex has an explicit multiplicity-free decomposition before restriction to the diagonal matrix group, but the required bound after that restriction remains unproved. The deductions below have not received independent review.

## Source complex

Let \(V=\mathbb C^N\), and use

\[
K_N=\operatorname{Sym}(\operatorname{End}V\oplus\operatorname{End}V)
\otimes\Lambda(\operatorname{End}V),
\qquad d\Theta=XY,
\qquad \deg(X,Y,\Theta)=(q,u,qu).
\tag{1}
\]

Write the two complexes of free \(K_N\)-modules

\[
U_Y=[\,uV\xrightarrow{Y}V\,],
\qquad
U_X=[\,qV^*\xrightarrow{X^*}V^*\,],
\tag{2}
\]

with their source terms in homological degree one. The normalized marked fiber is

\[
\mathcal C_{N,r}
=\left(K_N\otimes U_Y^{\otimes r}
\otimes U_X^{\otimes r}\right)^{GL(V)}.
\tag{3}
\]

The tensor products in (2)–(3) are taken over \(K_N\); the displayed vector spaces denote free modules. The independent graded permutations of the two tensor powers give the \(\mathfrak S_r\times\mathfrak S_r\) action from [the degree-zero fiber note](ward-node-degree-zero-fiber.md). Its restriction to the diagonal subgroup is the original mark permutation.

For finite auxiliary spaces \(F,G\), put

\[
\mathcal P_N(F,G)=
\left(
K_N\otimes
\operatorname{Sym}(F\otimes U_Y)
\otimes\operatorname{Sym}(G\otimes U_X)
\right)^{GL(V)}.
\tag{4}
\]

Here \(\operatorname{Sym}\) is graded symmetric: its odd generators form an exterior algebra. Scalar matrices in \(GL(V)\) give the \(F\)-generators weight \(+1\) and the \(G\)-generators weight \(-1\), so the invariant character has equal \(F\)- and \(G\)-degrees. Let

\[
P_N(F,G;q,u)=\chi^{\mathrm E}_{q,u}(\mathcal P_N(F,G))
=\sum_{r\ge0}\sum_{\alpha,\beta\vdash r}
(P_{N,r})_{\alpha\beta}(q,u)\,
s_\alpha(F)s_\beta(G).
\tag{5}
\]

The coefficient matrix \(P_{N,r}\) is exactly the Euler multiplicity matrix of (3), by the characteristic-zero Schur decomposition of tensor powers. This uses the graded permutation action; replacing it by an ungraded action on the odd factors would change the character.

## Enlargement

Consider the general-linear Littlewood complex

\[
\mathcal L(E,E';V)
=\operatorname{Sym}(E\otimes V\oplus E'\otimes V^*)
\otimes\Lambda(E\otimes E'),
\tag{6}
\]

whose differential contracts \(V\) against \(V^*\). Assign weights \(q,u,qu\) to its three displayed generator spaces. Take

\[
E=V^*\oplus q^{-1}F,
\qquad
E'=V\oplus u^{-1}G.
\tag{7}
\]

The inverse powers in (7) only specify weights of summands. After expansion, every actual generator of (6) has nonnegative \(q,u\)-degree.

Besides the old \(X,Y,\Theta\), the even generators are

\[
a\in F\otimes V,\qquad b\in G\otimes V^*,
\]

both of parameter degree zero. The new odd generators and their differentials are

\[
\begin{array}{c|c|c}
\text{space}&\text{weight}&\text{differential}\\ \hline
F\otimes V&u&aY\\
V^*\otimes G&q&Xb\\
F\otimes G&1&ab.
\end{array}
\tag{8}
\]

The first two rows are precisely the two normalized source complexes in (4). Omitting only the last row therefore gives a differential graded subalgebra \(\widetilde{\mathcal P}_N\) of (6), and \((\widetilde{\mathcal P}_N)^{GL(V)}=\mathcal P_N\). As graded representations,

\[
\mathcal L(E,E';V)
=\widetilde{\mathcal P}_N\otimes\Lambda(F\otimes G).
\tag{9}
\]

The differential in the extra exterior factor is generally nonzero. Equation (9) is not asserted to be a tensor-product decomposition of complexes.

Let

\[
\Phi_N(F,G;q,u)
=\chi^{\mathrm E}_{q,u}
\left(\mathcal L(E,E';V)^{GL(V)}\right).
\]

Euler characters depend only on the graded terms, so (9) gives the exact identity

\[
\boxed{
\Phi_N(F,G;q,u)
=P_N(F,G;q,u)
\prod_{a,b}(1-f_ag_b).
}
\tag{10}
\]

Equivalently,

\[
\boxed{
P_N(F,G;q,u)
=\Phi_N(F,G;q,u)\,
\sum_\gamma s_\gamma(F)s_\gamma(G).
}
\tag{11}
\]

These are formal identities degree by degree. They require no regular-sequence or homology-vanishing assumption.

## Exact branching formula

The homology of (6) is given by [Sam–Snowden–Weyman, Corollary 5.15](https://arxiv.org/html/1209.3509#S5.SS5): the nonzero summand with endpoint labels \((\lambda,\mu)\) is

\[
S_\lambda(E)\otimes S_\mu(E')
\otimes S_{[\tau_N(\lambda,\mu)]}(V)
\]

in degree \(i_N(\lambda,\mu)\). The broader constant-coefficient simple-spectrum statement is [Kapranov–Pimenov, Theorem 1.3.7](https://arxiv.org/html/1504.00339#S1.SS3). In the present three-block case the latter theorem supplies no additional quantitative estimate beyond the explicit Littlewood decomposition.

For an admissible rational pair \(\tau\), define the diagonal branching multiplicity

\[
d_N(\eta,\zeta;\tau)
=\dim\operatorname{Hom}_{GL(V)}
\left(S_{[\tau]}(V),
S_\eta(V)\otimes S_\zeta(V)^*\right).
\tag{12}
\]

Expand the endpoint Schur functors in (7). The balanced degree-\(r\) Schur coefficient matrix of \(\Phi_N\) is exactly

\[
\boxed{
(\Phi_{N,r})_{\alpha\beta}
=
\sum_{\substack{\lambda,\mu,\eta,\zeta\\
|\lambda|-|\eta|=|\mu|-|\zeta|=r}}
(-1)^{i_N(\lambda,\mu)}
q^{|\lambda|-r}u^{|\mu|-r}
c_{\eta,\alpha}^{\lambda}
c_{\zeta,\beta}^{\mu}
d_N\!\left(\eta,\zeta;\tau_N(\lambda,\mu)\right).
}
\tag{13}
\]

The sum omits acyclic Littlewood labels and representations vanishing in the relevant dimensions. For a fixed parameter bidegree and source degree it is finite. In particular, \(\ell(\eta),\ell(\zeta)\le N\) and the displayed Littlewood–Richardson coefficients enforce \(\ell(\lambda),\ell(\mu)\le N+r\).

Deleting the sign in (13) gives a coefficientwise nonnegative matrix \(\widetilde\Phi_{N,r}\), the ordinary total-homology multiplicity matrix. It dominates the coefficientwise absolute value of \(\Phi_{N,r}\). Simple spectrum of the larger group does not remove either the Littlewood–Richardson coefficients or \(d_N\) in (13); these are the precise multiplicities that need control.

## Quantitative Cauchy transfer

Give each homogeneous symmetric-function space \(\Lambda_r\) the Hall inner product, so its Schur basis is orthonormal. Let

\[
m_{a,b}:\Lambda_a\otimes\Lambda_b\longrightarrow\Lambda_{a+b}
\]

be multiplication. Comparing Schur coefficients in (11) yields

\[
P_{N,r}
=\sum_{k=0}^r
m_{r-k,k}\left(I_{\Lambda_{r-k}}\otimes\Phi_{N,k}\right)
m_{r-k,k}^*.
\tag{14}
\]

The exact operator norm is

\[
\boxed{\quad
\|m_{r-k,k}\|^2=\binom rk.
\quad}
\tag{15}
\]

To prove it, the Hall adjoint of multiplication is coproduct. On \(p_\nu\), with \(\nu\vdash r\), the operator \(m_{r-k,k}m_{r-k,k}^*\) acts by the scalar

\[
[t^k]\prod_{j\ge1}(1+t^j)^{m_j(\nu)}.
\tag{16}
\]

Interpret this as the number of unions of labeled cycles of a permutation of type \(\nu\) whose total size is \(k\). Such a union is a \(k\)-element subset of its \(r\) points, so (16) is at most \(\binom rk\). Equality occurs for \(\nu=(1^r)\). The power-sum basis is orthogonal, proving (15).

For a matrix-valued parameter series \(B(q,u)\), define its nonnegative coefficient majorant

\[
\overline B(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}
\left|[q^au^b]B_{\alpha\beta}\right|Q^aU^b.
\tag{17}
\]

The Littlewood–Richardson entries of \(m_{a,b}\) are nonnegative. Thus (14), coefficientwise majorization, monotonicity of the operator norm for nonnegative matrices, and (15) give

\[
\|\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
\le
\sum_{k=0}^r\binom rk
\|\overline\Phi_{N,k}(Q,U)\|_{\mathrm{op}}.
\tag{18}
\]

Consequently, if

\[
\|\overline\Phi_{N,k}(Q,U)\|_{\mathrm{op}}
\le A_N(Q,U)L^k
\qquad(k\ge0),
\tag{19}
\]

then

\[
\boxed{
\|\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_N(Q,U)(1+L)^r.
}
\tag{20}
\]

Only one copy of \(A_N\) appears. An estimate with \(\widetilde\Phi_{N,k}(Q,U)\) in place of \(\overline\Phi_{N,k}(Q,U)\) is a stronger sufficient hypothesis.

To retain the original mark permutation, put \(v_\nu=(\chi^\alpha(\nu))_{\alpha\vdash r}\). The diagonal \(\mathfrak S_r\) trace of (3) is

\[
v_\nu^{\mathsf T}P_{N,r}v_\nu,
\qquad
\|v_\nu\|_2^2=z_\nu.
\tag{21}
\]

Therefore its joint parameter Wiener norm is at most

\[
\left\|v_\nu^{\mathsf T}P_{N,r}v_\nu\right\|_{Q,U}
\le z_\nu\|\overline P_{N,r}(Q,U)\|_{\mathrm{op}}.
\tag{22}
\]

This estimate retains the matching-cycle normalization and avoids a raw \(r!\) dimension estimate.

## Moment bridge and thermal scope

The normalized marked source (5) is a moment source at the original node background. It is not the fixed-thermal paired source \(\mathcal C^0_{N,\eta}(q,h,u)\) in [the adaptive-radius criterion](ward-adaptive-grand-radius.md).

To state the exact bridge, put

\[
I_N(\mathbf d)
=\int_{U(N)}
\exp\left(\sum_{m\ge1}d_m\frac{|p_m(U)|^2}{m}\right)dU,
\qquad
M_m=(1-q^m)(1-u^m),
\qquad c_m=1-M_m.
\tag{23}
\]

For independent activities \(a_m\), write \(a_\nu=\prod_m a_m^{m_m(\nu)}\), and let \(\Psi_{\mathbf a}p_\nu=a_\nu p_\nu\). Taylor expansion of the exponential and the exact marked Euler identity give

\[
\boxed{
I_N(\mathbf c+\mathbf M\mathbf a)
=\sum_\nu\frac{a_\nu}{z_\nu}
\chi^{\mathrm E}_{q,u}(\mathcal C_{N,|\nu|};g_\nu)
=\sum_{r\ge0}
\operatorname{Tr}_{\Lambda_r}
\left(P_{N,r}\Psi_{\mathbf a}\right).
}
\tag{24}
\]

The empty partition supplies the unmarked vacuum. Indeed, the coefficient of \(a_\nu\) in the first expression is
\(\prod_m M_m^{m_m(\nu)}|p_m|^{2m_m(\nu)}/z_\nu\) under the background integral. For the second equality, \(p_\nu/\sqrt{z_\nu}\) is Hall-orthonormal and its Schur coordinates are \(v_\nu/\sqrt{z_\nu}\), so (21) applies.

Suppose the full Euler matrix satisfies

\[
\|\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_N(Q,U)D^r.
\tag{25}
\]

If \(\mathfrak a_m\) is a coefficient-norm bound for \(a_m\), then (22)–(24) imply

\[
\left\|I_N(\mathbf c+\mathbf M\mathbf a)\right\|
\le A_N(Q,U)
\prod_{m\ge1}\frac1{1-D^m\mathfrak a_m},
\tag{26}
\]

provided \(D^m\mathfrak a_m<1\) for every \(m\) and
\(\sum_mD^m\mathfrak a_m<\infty\). This is a direct activity domain. Already the one-letter thermal choice \(a_m=h^m\), at \(|h|\le H\), requires \(DH<1\) in this majorant. Thus an arbitrary universal base \(D\) does not give control near \(H=1\), and does not establish the adaptive fixed-thermal criterion. That implication still needs an additional thermal resummation or a quantitatively small source base.

For completeness, a small base would have a concrete consequence. The physical moment activities are

\[
a_m
=1-\frac{1-z^m}{(1-s^m)(1-h_{\rm phys}^m)}.
\tag{27}
\]

At radii \(S,H,Z<1\), their coefficient norms obey

\[
\mathfrak a_m
\le\frac{S^m+H^m+(SH)^m+Z^m}
{(1-S^m)(1-H^m)}
\le a_*^m,
\qquad
a_*=\frac{S+H+SH+Z}{(1-S)(1-H)}.
\tag{28}
\]

Hence \(Da_*<1\) implies convergence of the product in (26). If also
\(\log A_N(Q,U)=o(N^2)\), this gives zero \(N^2\) pressure in that direct domain; rank-independent scalar transfers do not affect it.

Taking \(S=H=s\), \(Z=s^2\), and \(s>e^{-\pi}\) sufficiently close to \(e^{-\pi}\), this domain crosses the geometric threshold whenever

\[
\boxed{
D<
\frac{(1-e^{-\pi})^2}
{2e^{-\pi}(1+e^{-\pi})}
\approx10.15.
}
\tag{29}
\]

Here the two angular inverse-temperature bounds both equal \(-\log s<\pi\). This conclusion is conditional on the full matrix bound (25). In particular, a hypothetical enlarged-source bound (19) would enter (29) with \(D=1+L\), not with an unspecified source base absorbed into the background.

## Remaining bound

For the direct moment-source route, a sufficient missing estimate is (19) with a numerical \(L\) independent of strict radii and a background satisfying

\[
\log A_N(Q,U)=o(N^2).
\tag{30}
\]

The source reduction and the Cauchy transfer preserve both requirements, but yield only the direct activity domain (26) unless supplemented as explained above. Formula (13) gives an explicit representation-theoretic target for proving the matrix estimate. The degree-zero quotient controls only \(H_0(\mathcal C_{N,r})\). Neither it, the multiplicity-free full-Levi decomposition, nor the bound on the number of Littlewood crossing patterns controls the full Euler matrix or the operator norm of the diagonal branching sum in (13). No estimate of the form (19), (25), or (30), and no implication to the arbitrary-base adaptive fixed-thermal criterion, is proved here.
