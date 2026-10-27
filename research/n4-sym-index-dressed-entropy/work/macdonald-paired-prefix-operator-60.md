# Paired prefix operator and exact normal-jet support

Date: 2026-10-27. Batch 60, from commit 7cf92a3. The complete signed input-length polynomial has an exact transformation to Cauchy matrices at physical small-nome parameters. On an alphabet with \(a\) antipodal pairs and \(R\) unpaired letters, its wall value reduces exactly to the rank-\(R\) kernel. More generally, its \(j\)-th normal coefficient contains no input length above \(R+2j\), before any triangle inequality.

The determinant jet also reduces termwise to matrices on at most \(R+2j\) indices. That rank reduction alone does not remove all spectator dependence from their entries. When a length prefix reaches \(R+2J\), however, its jets through order \(J\) equal those of the full Cauchy kernel, whose pair correction has an explicit product and uses at most \(2j\) pair centers at order \(j\).

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The starting identity is the [completed length-prefix polynomial](macdonald-growing-length-polar-packet-59.md), with the [refined Cauchy normalization](macdonald-completed-two-row-minor-58.md) retained. This is a new exact algebraic calculation, with no input-size cutoff, numerical work, old rerun, independent review, report edit, or commit.

## Physical matrix transformation

For an alphabet \(U=(U_1,\ldots,U_N)\), write
\[
C_q(U)_{ij}=\frac1{1-qU_i/U_j},\qquad
D_U=\operatorname{diag}(U_1,\ldots,U_N),\qquad
A_N=\frac{N(N-1)}2.
\]
Use the physical variables
\[
x=-\sqrt{1-h},\qquad y=x/p,\qquad\theta=x^{-1},
\]
and define
\[
T_N(h)=C_{1/p}(U)^{-1}C_{x/p}(U),
\qquad
\Phi_N(u,h;U)=x^{-A_N}\det(T_N(h)-uI).
\tag{1}
\]
The refined identity is
\[
\Phi_N(u,h;U)
=\sum_{r=0}^{N}(u;x^{-1})_{N-r}\,
\mathcal L_{N,r}(U;x/p,x^{-1}),
\tag{2}
\]
where \(\mathcal L_{N,r}\) is the complete input-length-\(r\) kernel, already summed over every partition size.

Entrywise inversion gives
\[
C_{1/p}=-pD_U^{-1}C_p^{\,T}D_U,
\qquad
C_{x/p}=-(p/x)D_U^{-1}C_{p/x}^{\,T}D_U.
\]
Consequently, with
\[
\mathsf A_N(x,p)=C_p(U)^{-1}C_{p/x}(U),
\]
one has
\[
\boxed{
T_N
=x^{-1}D_U^{-1}
\bigl(C_{p/x}C_p^{-1}\bigr)^T D_U,
\qquad
e_k(T_N)=x^{-k}e_k(\mathsf A_N).
}
\tag{3}
\]
Thus only small-nome matrices are needed in the characteristic coefficients. This is a generic-parameter rational identity; it does not assert that the separate inverse \(C_p^{-1}\) is uniformly conditioned at \(p=0\).

For a length cutoff \(0\le L<N\), the completed prefix becomes
\[
\boxed{
\mathcal L_{N,\le L}^{\mathrm{phys}}
=x^{-LN+L(L+1)/2}
\sum_{k=0}^{L}
(-1)^{L-k}x^{-k}
\begin{bmatrix}N-k-1\\L-k\end{bmatrix}_{x}
e_k(\mathsf A_N).
}
\tag{4}
\]
To obtain (4), insert (3) into the batch-59 prefix and use
\[
\begin{bmatrix}n\\m\end{bmatrix}_{x^{-1}}
=x^{-m(n-m)}
\begin{bmatrix}n\\m\end{bmatrix}_{x}.
\]
The signed \(k\)-sum remains intact.

## Partial-pair quotient at the wall

Let
\[
U=(v_1,-v_1,\ldots,v_a,-v_a,W_1,\ldots,W_R),
\qquad N=2a+R,
\tag{5}
\]
with pair centers and free letters fixed independently of \(h\). All identities are first proved at generic distinct nonzero letters and then extended as rational identities.

For any generic \(q\), put
\[
\mathsf B_q(U)=C_q(U)^{-1}C_{-q}(U).
\]
Let \(P\) exchange the two indices in each antipodal pair. For a paired column \(j\),
\[
C_{-q}e_j=C_qe_{Pj},
\qquad
\mathsf B_qe_j=e_{Pj}.
\tag{6}
\]
The paired-column subspace is therefore invariant, and, with paired indices first,
\[
\mathsf B_q(U)=
\begin{pmatrix}
P&B\\
0&K_R
\end{pmatrix}.
\tag{7}
\]

The quotient \(K_R\) can also be identified exactly. Let \(V_\pm\) denote the \(2a\)-letter paired alphabet. The Cauchy Schur complement after eliminating \(V_\pm\) has the form
\[
S_q(W_i,W_j)
=\ell_q(W_i)\,C_q(W_i,W_j)\,r_q(W_j),
\tag{8}
\]
where
\[
\ell_q(w)=
\prod_{\alpha\in V_\pm}
\frac{\alpha-w}{1-qw/\alpha},
\qquad
r_q(w)=
q^{2a}
\prod_{\alpha\in V_\pm}
\frac{\alpha^{-1}-w^{-1}}{1-q\alpha/w}.
\tag{9}
\]
This follows by dividing the bordered Cauchy determinant by its paired block determinant.

Because \(V_\pm\) is antipodally symmetric,
\[
\ell_{-q}(w)=\ell_q(w),\qquad
r_{-q}(w)=r_q(w).
\]
Taking the Schur-complement ratio in (7) consequently gives
\[
\boxed{
K_R
=\operatorname{diag}(r_q(W))^{-1}
\mathsf B_q(W)
\operatorname{diag}(r_q(W)).
}
\tag{10}
\]
Thus the quotient is diagonally similar to the same Cauchy operator on the free alphabet. In particular,
\[
\det(\mathsf B_q(U)-uI)
=(-1)^a(1-u^2)^a
\det(\mathsf B_q(W)-uI).
\tag{11}
\]

At the physical wall \(h=0\), take \(q=1/p\). Then \(T_N(0)=\mathsf B_{1/p}(U)\). The scalar signs from \(x^{-A_N}\), (11), and the rank-\(R\) prefactor cancel:
\[
\boxed{
\Phi_N(u,0;V_\pm,W)
=(1-u^2)^a\Phi_R(u,0;W).
}
\tag{12}
\]
Since
\[
(u;-1)_{N-r}=(1-u^2)^a(u;-1)_{R-r}
\quad(0\le r\le R),
\]
comparison in the polynomial basis of distinct degrees proves
\[
\boxed{
\left.\mathcal L_{N,r}(V_\pm,W;x/p,x^{-1})\right|_{h=0}
=
\begin{cases}
\mathcal L_{R,r}(W;-1/p,-1),&r\le R,\\
0,&r>R.
\end{cases}
}
\tag{13}
\]
Every input length is included in this exact compression. In particular, a fully paired alphabet has \(\mathcal L_{N,0}=1\) and \(\mathcal L_{N,r}=0\) for every \(r>0\) at the wall.

## Determinant divisibility of a normal jet

Write
\[
T_N(h)=T_0+\sum_{n\ge1}h^nT_n.
\]
Equation (6) gives \(a\) independent \(+1\) eigenvectors and \(a\) independent \(-1\) eigenvectors of \(T_0\). Hence
\[
\operatorname{rank}(T_0-I)\le N-a,\qquad
\operatorname{rank}(T_0+I)\le N-a.
\]
Every \((N-k)\)-minor of \(T_0-uI\) is divisible by
\[
(u-1)^{(a-k)_+}(u+1)^{(a-k)_+}
=(u^2-1)^{(a-k)_+}.
\tag{14}
\]
For example, at \(u=1\) the constant part of that submatrix has rank at most \(N-a\), so its determinant requires at least \(a-k\) columns from the term proportional to \(u-1\). The argument at \(u=-1\) is identical.

A coefficient \(h^j\) of the determinant uses at most \(j\) perturbed columns. The analytic scalar \(x^{-A_N}\) does not weaken the resulting divisibility. Therefore
\[
\boxed{
[h^j]\Phi_N(u,h;V_\pm,W)
\quad\text{is divisible by}\quad
(1-u^2)^{(a-j)_+}.
}
\tag{15}
\]

There is also a direct finite matrix reduction. In a determinant term choose the perturbed column set \(S\), with \(|S|\le j\), and let \(s\) be the number of paired blocks meeting \(S\). Every untouched pair has its two columns supported only on its own two rows, by (6). Laplace expansion removes that pair with factor \(u^2-1\). The remaining determinant has size
\[
R+2s\le R+2j.
\tag{16}
\]
This is an exact reduction of each column term. The surviving entries \(T_n\) can still depend on spectator pair centers through \(C_{1/p}^{-1}\); reduced matrix size alone is not a spectator norm estimate.

## All-length jet support before norms

The determinant divisibility transfers to individual completed length kernels:
\[
\boxed{
\mathcal L_{N,r}(V_\pm,W;x/p,x^{-1})
=O\!\left(h^{\,\lceil(r-R)_+/2\rceil}\right).
}
\tag{17}
\]
Equivalently,
\[
[h^j]\mathcal L_{N,r}(V_\pm,W;x/p,x^{-1})=0
\qquad\text{if }r>R+2j.
\tag{18}
\]

Here is a proof retaining the changing Pochhammer weights in (2). A coefficient \(h^s\) of \((u;x^{-1})_m\) can differentiate at most \(s\) of its factors. At either root \(u=\pm1\), it therefore loses at most \(s\) of the zeros present at \(h=0\). In particular it is divisible by
\[
(1-u^2)^{(\lfloor m/2\rfloor-s)_+}.
\tag{19}
\]

Proceed by induction on \(j<a\). Suppose (18) is known at all orders \(\nu<j\). Each lower-order contribution in (2) has \(r\le R+2\nu\), so \(\lfloor(N-r)/2\rfloor\ge a-\nu\). Multiplication by the order-\((j-\nu)\) Pochhammer coefficient leaves the common divisor \((1-u^2)^{a-j}\), by (19).

At order \(j\), the terms with \(r\le R+2j\) also have that divisor in their zeroth-order weight. Subtract these terms and the known lower orders from (15). The remaining tail is
\[
\sum_{r>R+2j}
(u;-1)_{N-r}[h^j]\mathcal L_{N,r}.
\]
It is divisible by a polynomial of degree \(2(a-j)\), but has strictly smaller degree. It must vanish. The weights have distinct degrees, so every displayed coefficient is zero. For \(j\ge a\), the assertion is vacuous because \(R+2j\ge N\). This proves (17).

The argument takes normal coefficients only after the infinite input-size completion. It does not truncate total symmetric-function degree or interchange an infinite partition sum with a continued physical coefficient.

The same determinant divisibility and input-length cutoff hold for any analytic alphabet \(U(h)\) whose value \(U(0)\) has the form (5). At generic \(p\) and generic wall letters, \(C_{1/p}(U(0))\) is invertible and the Cauchy entries have no pole, so \(T_N(h;U(h))\) is analytic. Equations (14)–(16) use only the paired-column eigenspaces of \(T_N(0;U(0))\); all higher derivatives of the moving alphabet are included in its perturbation columns. The Pochhammer induction is unchanged. Hence
\[
[h^j]\Phi_N(u,h;U(h))
\in(1-u^2)^{(a-j)_+}\mathbb C(p,U^{(\le j)}(0))[u],
\qquad
[h^j]\mathcal L_{N,r}(U(h);x/p,x^{-1})=0
\quad(r>R+2j).
\]
These are rational identities in the finite alphabet jets. They extend to repeated pair centers by the completed kernel's removable or confluent specialization, wherever that specialization is defined; no inverse of a singular Cauchy matrix is used at the repeated-center point. Integer-height deformations are included. The exact off-wall factorizations (21) and (24), and their stated pair-center support, continue to require a fixed antipodal alphabet.

## Exact off-wall factorization for a fully paired alphabet

When \(R=0\), write the paired alphabet as \((V,-V)\), with \(V=(v_1,\ldots,v_a)\). In the even/odd parity basis,
\[
C_q(V,-V)\sim
\begin{pmatrix}
2C_{q^2}(V^2)&0\\
0&2qD_VC_{q^2}(V^2)D_V^{-1}
\end{pmatrix}.
\tag{20}
\]
Consequently, for
\[
B=C_{1/p^2}(V^2)^{-1}C_{x^2/p^2}(V^2),
\]
the two blocks of \(T_{2a}\) are \(B\) and \(xD_VBD_V^{-1}\).

Use \(\Phi_M(u;X,P;Z)\) for the polynomial defined by (1) with \(x,p,U\) replaced by arbitrary \(X,P,Z\). All scalar powers then cancel, giving
\[
\boxed{
\Phi_{2a}(u;x,p;V,-V)
=
\Phi_a(u;x^2,p^2;V^2)\,
\Phi_a(u/x;x^2,p^2;V^2).
}
\tag{21}
\]
This identity is exact off the wall.

The smaller kernels have Hall–Littlewood parameter \(x^{-2}\to1\). For a partition of length \(s\), its factor \(b_\lambda(x^{-2})\) has at least \(s\) zeros in \(h\), whereas \(P_\lambda\) is polynomial in its parameter. The same valuation holds after completion directly from the finite determinant: the smaller matrix is the identity at \(h=0\), so its order-\(j\) characteristic coefficient is divisible by \((1-u)^{(a-j)_+}\). The Pochhammer induction used above, now at parameter one, forces its completed length-\(s\) term to be \(O(h^s)\). Equation (21) therefore gives a second exact description of the finite normal-jet activity, while retaining the signed length weights.

## Prefix saturation and actual pair-center support

Let \(J\ge0\). Equation (18) implies that, whenever \(L\ge R+2J\),
\[
\boxed{
\mathcal L_{N,\le L}(V_\pm,W;x/p,x^{-1})
\equiv
\mathcal K_N(V_\pm,W;x,p)
\pmod{h^{J+1}},
}
\tag{22}
\]
where the complete Cauchy kernel is
\[
\mathcal K_N(U;x,p)
=\prod_{i,j}
\frac{1-p^{-1}U_i/U_j}{1-(x/p)U_i/U_j}.
\tag{23}
\]
If the cutoff reaches \(N\), equality is exact.

The right side has a concrete paired factorization. Define
\[
\Psi_h(t)=\frac{1-t}{1-(1-h)t}
=\left(1+h\frac{t}{1-t}\right)^{-1}.
\]
Then
\[
\boxed{
\begin{aligned}
\frac{\mathcal K_N(V_\pm,W;x,p)}
     {\mathcal K_R(W;x,p)}
={}&
\prod_{v\in V,w\in W}
\Psi_h\!\left(\frac{v^2}{p^2w^2}\right)
\Psi_h\!\left(\frac{w^2}{p^2v^2}\right)\\
&\times
\prod_{v,v'\in V}
\Psi_h\!\left(\frac{v^2}{p^2v'^2}\right)^2.
\end{aligned}
}
\tag{24}
\]
Every factor equals one at \(h=0\). A factor joining a pair center to a free letter uses one pair center; a pair-to-pair factor uses at most two. Hence the coefficient of \(h^j\) in this finite product is a sum supported on at most \(2j\) pair centers. This is actual variable support, unlike the rank statement (16).

The physical small-nome form of each activity is
\[
\frac{t}{1-t}
=-\frac1{1-p^2w^2/v^2}
\quad\text{when }t=v^2/(p^2w^2).
\tag{25}
\]
Thus its algebraic continuation is explicit; no expansion in unbounded negative nome powers is required.

For a fully paired alphabet, (24) is simply the squared pair-to-pair product. For a partial-pair alphabet it retains the entire free-letter kernel, without replacing it by a scalar.

## Full source and scope of the identity

The original filter satisfies
\[
X_N(V_\pm,W)=p_1(W)p_{-1}(W)=X_R(W).
\tag{26}
\]
The full source
\[
\mathcal S^G
=\exp\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n=
\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{27}
\]
is regular in \(h\) coefficientwise in its original \(z\)-degree. Its odd traces also depend only on \(W\). Its pair-dependent even modes retain the factor \(1-x^{2n}=O(h)\), and each such mode couples at most two pair centers. Therefore the same \(2j\)-center support applies to the combined pair-dependent correction from (24) and the source at normal order \(j\). The \(SU\) subtraction changes only the free scalar term.

Multiplying (17) or (22) by this source, the original filter, or any other coefficientwise regular finite insertion preserves the stated length cutoff. The physical monomial, full \(SU\) abelian inverse, and scalar-residue weights remain external exactly as in the preceding current formulas.

These statements concern completed kernels restricted to a paired alphabet and their normal jets. The one-boson functional and its inherited integration cycle have not been replaced by a new torus, and no bound for the remaining signed physical period is inferred solely from determinant divisibility. The result supplies an exact way to retain the length sum before estimation and identifies which finite jets can use the simpler complete Cauchy product.
