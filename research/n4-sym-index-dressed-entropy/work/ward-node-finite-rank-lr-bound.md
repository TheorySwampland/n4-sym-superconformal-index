# Finite-rank Littlewood–Richardson bound

Date: 2026-10-20. The stable rational tensor-product coefficient is an upper bound for the diagonal branching multiplicity at every rank. An elementary proof uses traceless tensors and the first fundamental theorem for \(GL_N\). Equality does not persist at arbitrary finite rank. Moreover, the positive replacement can grow with the rank even at source degree two and with the crossing diagram fixed to \((2,1)\). The thermal weight suppresses the example below, so it obstructs an unweighted factor estimate rather than the desired thermally summed estimate. These deductions have not received independent review.

## Branching bound

Let \(V=\mathbb C^N\), let \(\eta,\zeta\) be partitions with at most \(N\) rows, and let \((a,b)\) be an admissible rational pair, meaning \(\ell(a)+\ell(b)\le N\). Define

\[
d_N(\eta,\zeta;(a,b))
=\dim\operatorname{Hom}_{GL(V)}
\left(S_{[a,b]}(V),S_\eta(V)\otimes S_\zeta(V)^*\right).
\tag{1}
\]

Then

\[
\boxed{
d_N(\eta,\zeta;(a,b))
\le
\sum_\gamma c_{a,\gamma}^{\eta}c_{b,\gamma}^{\zeta}.
}
\tag{2}
\]

In particular, a nonzero multiplicity requires

\[
a\subseteq\eta,\qquad b\subseteq\zeta,\qquad
|\eta|-|a|=|\zeta|-|b|\ge0.
\tag{3}
\]

The upper bound is also stated in [Goncharov, Lemma 2.12](https://arxiv.org/html/2511.00303v1#S2.SS3). The argument below proves the inequality using the classical traceless Young-tensor construction and invariant tensor diagrams; it does not require semisimplicity of the abstract walled Brauer algebra.

Put \(A=|\eta|\), \(B=|\zeta|\), \(a_0=|a|\), \(b_0=|b|\), and \(k=A-a_0=B-b_0\). The equality of the two expressions for \(k\) is forced by scalar matrices. Write

\[
T^{p,q}=V^{\otimes p}\otimes(V^*)^{\otimes q},
\qquad
H^{p,q}=\bigcap_{i,j}\ker
\left(T^{p,q}\xrightarrow{\operatorname{contr}_{ij}}T^{p-1,q-1}\right).
\tag{4}
\]

The traceless Young-tensor construction gives

\[
\operatorname{Hom}_{GL(V)}
\left(S_{[a,b]}(V),H^{a_0,b_0}\right)
\cong [a]\boxtimes[b]
\tag{5}
\]

as an \(\mathfrak S_{a_0}\times\mathfrak S_{b_0}\)-module, where square brackets on the right denote Specht modules.

Every equivariant map from a copy of \(S_{[a,b]}(V)\) in \(H^{a_0,b_0}\) to \(T^{A,B}\) extends to \(T^{a_0,b_0}\), because finite-dimensional rational \(GL_N\)-representations are completely reducible. The first fundamental theorem expresses the extension as a linear combination of pairing diagrams. A diagram contracting two input legs vanishes on \(H^{a_0,b_0}\). Every surviving diagram propagates all \(a_0+b_0\) input legs and inserts \(k\) invariant output pairs.

If \(k<0\), no such diagram exists. If \(k\ge0\), insertion of the \(k\) output pairs and permutation of the outputs therefore gives a surjection

\[
\operatorname{Ind}_{
\mathfrak S_{a_0}\times\mathfrak S_{b_0}\times\Delta\mathfrak S_k
}^{\mathfrak S_A\times\mathfrak S_B}
\left([a]\boxtimes[b]\boxtimes\mathbf1\right)
\twoheadrightarrow
\operatorname{Hom}_{GL(V)}
\left(S_{[a,b]}(V),T^{A,B}\right).
\tag{6}
\]

Here the two copies of \(\mathfrak S_k\) permute the paired output slots simultaneously. One can see surjectivity by choosing any embedding of \(S_{[a,b]}(V)\) into \(H^{a_0,b_0}\), extending the desired map to \(T^{a_0,b_0}\), and applying the preceding diagram argument. Allowing every vector in the multiplicity space (5) supplies all restrictions of surviving diagrams.

Schur–Weyl duality identifies the multiplicity of \([\eta]\boxtimes[\zeta]\) in the target of (6) with (1). Frobenius reciprocity and ordinary Littlewood–Richardson restriction identify its multiplicity in the source with

\[
\begin{aligned}
&\dim\operatorname{Hom}_{
\mathfrak S_{a_0}\times\mathfrak S_{b_0}\times\Delta\mathfrak S_k
}
\left([a]\boxtimes[b]\boxtimes\mathbf1,
[\eta]\boxtimes[\zeta]\right)\\
&\hspace{30mm}=
\sum_{\gamma,\delta\vdash k}
c_{a,\gamma}^{\eta}c_{b,\delta}^{\zeta}
\dim\operatorname{Hom}_{\mathfrak S_k}(\mathbf1,[\gamma]\otimes[\delta])
=\sum_{\gamma\vdash k}c_{a,\gamma}^{\eta}c_{b,\gamma}^{\zeta}.
\end{aligned}
\tag{7}
\]

Finite-group representations are semisimple, so the surjection proves (2). Diagram relations at finite rank can only reduce these multiplicities.

## Equality and finite-rank correction

A sufficient stable range for equality in (2) is

\[
\ell(\eta)+\ell(\zeta)\le N.
\tag{8}
\]

Indeed, the universal rational-character product is

\[
s_\eta(V)s_\zeta(V^*)
=\sum_{a,b,\gamma}
c_{a,\gamma}^{\eta}c_{b,\gamma}^{\zeta}\,[a,b].
\tag{9}
\]

Every term on the right has \(a\subseteq\eta\), \(b\subseteq\zeta\), so (8) makes every label admissible. No specialization correction remains. Outside this range, the universal characters of inadmissible pairs may specialize to zero or signed admissible characters; they cannot simply be discarded.

There is also a direct finite-rank formula with no virtual characters. Choose an integer \(h\ge\max(\zeta_1,b_1)\), pad all partitions with zeros, and put

\[
\zeta^{\complement,h}_i=h-\zeta_{N+1-i},
\qquad
\theta_i=h+a_i-b_{N+1-i},
\qquad 1\le i\le N.
\tag{10}
\]

Both sequences are partitions. Determinant twisting gives

\[
S_\zeta(V)^*=\det(V)^{-h}S_{\zeta^{\complement,h}}(V),
\qquad
S_{[a,b]}(V)=\det(V)^{-h}S_\theta(V),
\]

and hence

\[
\boxed{
d_N(\eta,\zeta;(a,b))
=c_{\eta,\zeta^{\complement,h}}^\theta.
}
\tag{11}
\]

For example, \(N=2\), \(\eta=\zeta=(1,1)\), and \(a=b=(1)\) give \(d_2=0\), because the tensor product in (1) is trivial. The right side of (2) equals one. Thus the requirement that \(\eta,\zeta\) individually have at most \(N\) rows is insufficient for equality.

## Fixed-crossing obstruction

The finite-rank correction can matter quantitatively within one fixed Littlewood crossing diagram. For an integer \(j\ge2\), take

\[
N=2j-1,\qquad r=2,\qquad
\lambda=\mu=(2^j,1^{j+1}).
\tag{12}
\]

Both endpoint partitions have \(N+2\) rows, which is allowed in the degree-two enlarged source of [the exact branching formula](ward-node-enlarged-littlewood-source.md). The first modification step removes a border strip of length

\[
2\ell(\lambda)-N-1=2j+2
\tag{13}
\]

and width two from each partition. It leaves the admissible pair

\[
\tau_N(\lambda,\mu)
=\left((1^{j-1}),(1^{j-1})\right).
\tag{14}
\]

There is no further step. The homological degree is three. Equivalently, since \(\lambda^{\mathsf t}=(2j+1,j)\), the crossing diagram is exactly

\[
\mathscr D_N(\lambda,\mu)=\{(1,1),(1,2),(2,1)\},
\tag{15}
\]

independently of \(j\).

The constraints \(|\lambda|-|\eta|=2\), \(\eta\subseteq\lambda\), and \(\ell(\eta)\le N\) force

\[
\eta=\zeta=(2^j,1^{j-1}).
\tag{16}
\]

Indeed, the last two rows of \(\lambda\) must both be removed. Consequently the source labels are \(\alpha=\beta=(1,1)\), and each endpoint Littlewood–Richardson coefficient in the enlarged-source branching formula equals one.

The actual diagonal multiplicity is

\[
d_N\left(\eta,\eta;((1^{j-1}),(1^{j-1}))\right)=1.
\tag{17}
\]

To see this, \(S_\eta(V)=\det(V)\otimes\Lambda^jV\), so its endomorphism representation is \(\Lambda^jV\otimes(\Lambda^jV)^*\). Since \(N=2j-1\), ordinary exterior Pieri and a determinant twist give the multiplicity-free decomposition

\[
\Lambda^jV\otimes(\Lambda^jV)^*
=\bigoplus_{i=0}^{j-1}S_{[(1^i),(1^i)]}(V).
\tag{18}
\]

By contrast, the stable upper bound is

\[
\sum_\gamma
\left(c_{(1^{j-1}),\gamma}^{(2^j,1^{j-1})}\right)^2=j.
\tag{19}
\]

Vertical Pieri proves (19): the possible partitions are exactly

\[
\gamma=(2^{j-x},1^{2x}),
\qquad 0\le x\le j-1,
\tag{20}
\]

and every coefficient equals one. Thus the exact fixed-endpoint source matrix has operator norm one, while replacing \(d_N\) by its stable upper bound produces operator norm \(j\). This holds with \(r=2\) and crossing diagram \((2,1)\) fixed.

Therefore an estimate of the form \(C^r\), independent of rank, cannot hold for the unweighted stable-Littlewood–Richardson replacement of each crossing contribution. The discrepancy is already \(j=(N+1)/2\) in (12).

The parameter weight of this example is

\[
q^{|\lambda|-r}u^{|\mu|-r}
=q^{3j-1}u^{3j-1}.
\tag{21}
\]

For every fixed \(Q,U<1\), the weighted majorant is \(j(QU)^{3j-1}\), which is uniformly bounded in \(j\) and tends to zero. Hence the example does not contradict an estimate with one thermal background \(A_N(Q,U)\) satisfying \(\log A_N=o(N^2)\). It shows that a proof using (2) must exploit thermal summation or retain finite-rank cancellations before asserting a numerical source base.

## Skew multiplication factor

The same family also shows why long vertical parts cannot be discarded from the norm of an individual skew multiplication factor. Let

\[
A=\lambda/(1^{j-1}),\qquad
L_A:\Lambda_2\longrightarrow\Lambda_{2j},
\qquad L_A(f)=f^\perp s_A,
\tag{22}
\]

where the adjoint is for the Hall inner product. The removed shape \(A\) is a width-two ribbon of size \(2j+2\). The two-row ribbon identity after transposition gives

\[
s_A=e_{j+2}e_j-e_{2j+2}.
\tag{23}
\]

The coproduct identities for \(h_2=s_{(2)}\) and \(e_2=s_{(1,1)}\) imply

\[
\begin{aligned}
h_2^\perp s_A
&=e_{j+1}e_{j-1},\\
e_2^\perp s_A
&=e_j^2+e_{j+1}e_{j-1}+e_{j+2}e_{j-2}-e_{2j}.
\end{aligned}
\tag{24}
\]

Exterior Pieri expands \(e_p e_q\) as the sum of \(s_{(2^i,1^{p+q-2i})}\) for \(0\le i\le\min(p,q)\). Consequently, in the orthonormal basis \((s_{(2)},s_{(1,1)})\),

\[
\boxed{
L_A^*L_A=
\begin{pmatrix}
j&3j-2\\
3j-2&9j-9
\end{pmatrix}.
}
\tag{25}
\]

In particular, \(\|L_A\|_{\mathrm{op}}^2\ge9j-9\), while the source degree, ribbon width, and crossing diagram stay fixed. This factor estimate loses even more than the stable branching replacement with the endpoint row restrictions retained, whose norm is only \(j\) in (19). Neither unweighted estimate is uniform in the rank.
