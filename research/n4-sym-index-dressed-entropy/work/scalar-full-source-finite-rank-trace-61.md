# Collective source trace and finite fermion boundary

Date: 2026-10-27. Batch 61. The complete mixed source can be contracted collectively, without estimating each self-Cauchy descendant. The intermediate Macdonald norms combine into one finite-rank trace. A change to the Schur trace removes those norms entirely and leaves an explicit numerical rank filter. Thermal commutators then localize every source coefficient of original transverse degree at most \(K\) to the first \(K\) fermion levels.

This localization is exact for growing \(K\), including \(K=O(N^2)\). It gives the detailed algebraic input for the [complete signed-assembly transfer](scalar-dense-assembly-finite-head-transfer-61.md), which applies the construction to the original interior scalar functional before continuation. That companion retains the SU factor and proves the scalar coefficient transfer bound. The remaining problem is a collective signed operator norm after substituting the original physical source; no small bound for that operator is asserted here.

There is also an all-order Wick bound at real \(0<y<1\). Its norm through independent mode cost \(K\) is \(e^{O(\sqrt K+\log K)}\), uniformly in the rank. This auxiliary bound is separate from the original scalar coefficient norm.

## One collective Macdonald contraction

Keep the original relation and grading
\[
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p,
\qquad H(u^bv^cp^d)=b+c+d.
\tag{1}
\]
Every monomial of \(h\) has positive \(H\), and every monomial of its \(m\)-th Adams substitution \(h_m\) has \(H\ge m\).

For an ordinary core of rank \(n\), put
\[
y=x^{-1},\qquad a=xu,\qquad X=xh,
\qquad
E=(1-x)(h-u)=-(1-y)(X-a).
\tag{2}
\]
Here \(a\) is an auxiliary monomial; \(q\) continues to denote the original dependent fugacity in (1). The complete source is retained. In the swapped Macdonald basis of [batch 59](scalar-full-face-complete-paired-bound-59.md), with parameters \((a,a^2)\), define
\[
\Pi_a(A,B)=\operatorname{PE}[(1+a)AB],
\qquad
B_m=y^m+\frac{E_m}{1+a^m}.
\tag{3}
\]
Thus all the self-Cauchy descendants of [batch 60](scalar-full-source-collective-closure-60.md) combine into the single kernel \(\Pi_a(W,BW^{-1})\).

Let \(\mathsf S_B\) be the plethystic operator on symmetric functions given by
\[
\mathsf S_Bp_m=B_mp_m.
\]
Let \(\Pi_n^{(a)}\) project onto the Macdonald basis vectors with at most \(n\) rows. On that subspace the finite Macdonald difference operator \(\mathsf D_n(-a)\) has eigenvalue
\[
A_{n,\lambda}(a)
=\prod_{i=1}^n\left(1-a^{\lambda_i+2(n-i)+1}\right).
\tag{4}
\]
The complete scalar-normalized exterior core, before the extra scalar power \(y^{n(n-1)/2}\), is exactly
\[
\boxed{
\mathcal Z_n
=\frac{(y;y)_n(1-ya)}{1-a}\,
\operatorname{PE}[-E]\,
\operatorname{Tr}\!
\left(\Pi_n^{(a)}\mathsf D_n(-a)\mathsf S_B\Pi_n^{(a)}\right).
}
\tag{5}
\]
Indeed, expand the single kernel by Cauchy, apply \(\mathsf S_B\) to the second Macdonald function, and take its diagonal coefficient. The finite torus norm combines with its dual normalization into (4), by the exact identity in batch 59. There is only one diagonal trace; no product of separately estimated source insertions remains.

Equation (5) can initially be read coefficientwise in the positive physical source grading, with \(|y|<1\). An unrestricted stable trace would discard the finite-rank filter and cannot replace (5). In particular, the actual physical phases do not require \(|B_m|<1\).

## Numerical rank filter

The complete contraction has a simpler equivalent form. In the gauge integral, absorb the finite Macdonald weight:
\[
(1-a)^n\Delta_a(W)\Pi_a(W,BW^{-1})
=\Delta_{\mathrm{Haar}}(W)
\operatorname{PE}[b\,P(W)P(W^{-1})],
\qquad
b_m=y^m-(1-y^m)X_m.
\tag{6}
\]
The equality follows from \(b=(1+a)B-a\). The prefactor in (5) also simplifies:
\[
\frac{1-ya}{1-a}\operatorname{PE}[-E]
=\operatorname{PE}[(1-y)X].
\]

Use the ordinary Hall inner product, with orthonormal Schur functions and
\(\langle p_\kappa,p_\kappa\rangle=z_\kappa\). Let \(\Pi_n\) be projection onto Schur partitions with at most \(n\) rows, and define
\[
\Gamma_b p_\kappa=b_\kappa p_\kappa,
\qquad
\kappa=(1^{k_1}2^{k_2}\cdots),
\qquad
b_\kappa=\prod_m b_m^{k_m},
\qquad
z_\kappa=\prod_m m^{k_m}k_m!.
\tag{7}
\]
Then the full SU core is
\[
\boxed{
\mathcal Z_n
=(y;y)_n\operatorname{PE}[(1-y)X]\,
\operatorname{Tr}(\Pi_n\Gamma_b)
=(y;y)_n\operatorname{PE}[(1-y)X]
\sum_\kappa w_n(\kappa)b_\kappa,
}
\tag{8}
\]
where
\[
w_n(\kappa)
=\frac1{z_\kappa}
\sum_{\substack{\lambda\vdash|\kappa|\\\ell(\lambda)\le n}}
\chi^\lambda(\kappa)^2,
\qquad
0\le w_n(\kappa)\le
\min\!\left\{1,\frac{n^{2\ell(\kappa)}}{z_\kappa}\right\}.
\tag{9}
\]
The first upper bound is character orthogonality. For the second, the same numerator is the Haar integral of \(|p_\kappa(W)|^2\), and \(|p_m(W)|\le n\).

Consequently
\[
\sum_\kappa w_n(\kappa)|b_\kappa|
\le
\exp\!\left[n^2\sum_{m\ge1}\frac{|b_m|}{m}\right].
\tag{10}
\]
At fixed finite rank this is a convergent collective full-source contraction whenever the displayed sum is finite, including the physical strict transverse chamber with \(|y|<1\). A large value of one \(b_m\) does not invalidate it. Replacing \(w_n\) by one would instead produce the generally invalid stable product \(\prod_m(1-b_m)^{-1}\).

The bound (10) is coarse and is not a subquadratic estimate. Its role is to justify the complete finite-rank contraction without a small-\(|b_1|\) assumption. All fugacity dependence has been separated from the numerical filter \(w_n\).

## Exact rank-boundary identity

The following argument uses real \(0<y<1\) for positivity. Let \(\boldsymbol\xi,\boldsymbol\eta\) be auxiliary alphabets with independent power sums \(\xi_m,\eta_m\), and write
\[
\Pi(\boldsymbol\xi,\boldsymbol\eta)
=\exp\sum_{m\ge1}\frac{\xi_m\eta_m}{m}.
\]
Define the skew-Schur kernel
\[
\mathscr K_n(\boldsymbol\xi,\boldsymbol\eta;y)
=\sum_{\ell(\lambda)\le n}y^{|\lambda|}
\sum_{\mu\subseteq\lambda}
s_{\lambda/\mu}[\boldsymbol\xi]\,
s_{\lambda/\mu}[\boldsymbol\eta].
\tag{11}
\]
The scalar partition function is
\[
Z_n(y)=\mathscr K_n(0,\boldsymbol\eta;y)
=\sum_{\ell(\lambda)\le n}y^{|\lambda|}
=\frac1{(y;y)_n}.
\tag{12}
\]
Skew Cauchy gives the exact boundary identity
\[
\boxed{
\mathscr K_n(\boldsymbol\xi,\boldsymbol\eta;y)
=\Pi(y\boldsymbol\xi,\boldsymbol\eta)\,
\mathscr K_n(y\boldsymbol\xi,\boldsymbol\eta;y)
-\mathscr R_n(\boldsymbol\xi,\boldsymbol\eta;y),
}
\tag{13}
\]
with
\[
\mathscr R_n
=\sum_{\substack{\ell(\mu)\le n\\\ell(\lambda)>n}}
y^{|\lambda|}
s_{\lambda/\mu}[\boldsymbol\xi]\,
s_{\lambda/\mu}[\boldsymbol\eta].
\tag{14}
\]
Terms with \(\mu\not\subseteq\lambda\) vanish. To obtain (13), extend the outer \(\lambda\) sum after fixing \(\mu\), apply skew Cauchy, and subtract exactly the partitions that cross the row cutoff. Thus the remainder is an explicit rank-boundary current.

For real \(y\), (14) is a positive-definite kernel in the auxiliary coefficient space. Products with the Cauchy kernel preserve that order. Iterating (13), and using \(\mathscr K_n(y^J\boldsymbol\xi,\boldsymbol\eta;y)\to Z_n(y)\) coefficientwise, gives
\[
\boxed{
\mathscr K_n
\ \le_{\mathrm{PD}}\
Z_n(y)
\exp\sum_{m\ge1}
\frac{y^m\xi_m\eta_m}{m(1-y^m)}.
}
\tag{15}
\]
The corresponding exact remainder is the sum of
\(\mathscr R_n(y^j\boldsymbol\xi,\boldsymbol\eta;y)\), multiplied by the preceding finite products of Cauchy kernels. That identity remains coefficientwise valid for \(|y|<1\); its positive-definite interpretation requires real \(y\).

## All-order mixed moment

Let \(\nu=(\nu_m)\) be any finite multiindex, and set
\[
D(\nu)=\sum_m m\nu_m,\qquad |\nu|=\sum_m\nu_m.
\]
Taking the diagonal coefficient \(\boldsymbol\xi^\nu\boldsymbol\eta^\nu\) in (15) proves
\[
\boxed{
\sum_\kappa w_n(\kappa)y^{|\kappa|}
\prod_m\binom{k_m}{\nu_m}
\le
Z_n(y)\prod_m
\left(\frac{y^m}{1-y^m}\right)^{\nu_m}.
}
\tag{16}
\]
There is no restriction that \(D(\nu)\) remain fixed as \(n\) grows.

For completeness, the diagonal coefficient of (11) in the power-sum basis is the left side of (16) divided by
\(\prod_m m^{\nu_m}\nu_m!\). The coefficient of the Gaussian on the right side of (15) has the same divisor. This proves the mixed inequality, including its factorial normalization.

Temporarily treat \(X_m\) as independent variables. Expanding the exact raw trace in (8),
\[
\operatorname{Tr}(\Pi_n\Gamma_{y-(1-y)X})
=\sum_\nu(-1)^{|\nu|}c_{n,\nu}(y)X^\nu,
\]
gives
\[
\begin{aligned}
c_{n,\nu}(y)
&=y^{-D(\nu)}
\prod_m(1-y^m)^{\nu_m}
\sum_\kappa w_n(\kappa)y^{|\kappa|}
\prod_m\binom{k_m}{\nu_m},\\
0&\le (y;y)_n c_{n,\nu}(y)\le1.
\end{aligned}
\tag{17}
\]
The apparent negative power in this formula is removable. Only \(\kappa\) containing the selected cycles contribute.

Let \(z_{n,\nu}(y)\) be the coefficient after the full SU factor in (8). Convolution with
\(\exp[\sum_m(1-y^m)X_m/m]\) gives
\[
\boxed{
|z_{n,\nu}(y)|
\le
\exp\!\left[
\sum_{m\in\operatorname{supp}\nu}\frac{1-y^m}{m}
\right]
\le e\bigl(D(\nu)+1\bigr).
}
\tag{18}
\]
There are \(p(D)\) multiindices of cost \(D\). The elementary Euler-product bound
\(p(D)\le\exp[\pi\sqrt{2D/3}]\) therefore yields
\[
\boxed{
\sum_{D(\nu)\le K}|z_{n,\nu}(y)|
\le e(K+1)^2
\exp\!\left[\pi\sqrt{2K/3}\right].
}
\tag{19}
\]
For \(K=O(N^2)\), its logarithm is \(O(N)\), uniformly in \(n\). The independent variables here are bookkeeping for Adams modes, not replacement physical charges.

There is a precise consequence after the physical substitution \(X=xh\), if the scalar is first fixed at a positive real \(x=R>1\). Set
\[
\overline h(s)=\frac{4s+2s^2}{(1-s)^2},
\qquad r_*=\sqrt{10}-3,
\qquad \overline h(r_*)=1.
\tag{20}
\]
At original transverse weight \(t\), the coefficient norm of \(X_m\) is at most \(\overline h((tR^2)^m)\). This includes the scalar powers from \(q=Ruv/p\). Equations (17) and (8) consequently majorize the complete transverse coefficient array by
\[
M(tR^2),\qquad
M(s)=
\exp\sum_{m\ge1}\frac{\overline h(s^m)}m
\prod_{m\ge1}\frac1{1-\overline h(s^m)}.
\tag{21}
\]
For \(0\le s<r_*\), only the \(m=1\) factor approaches a pole at \(r_*\), and \(M(s)\le C/(1-s/r_*)\). Choosing \(t=(r_*/R^2)K/(K+1)\) proves, with a fixed enlargement of \(C\),
\[
\boxed{
\sum_{\substack{b,c,d\\0\le b+c+d\le K}}
\left|[u^bv^cp^d]\mathcal Z_n(R;u,v,p)\right|
\le C(K+1)(R^2/r_*)^K.
}
\tag{22}
\]
The case \(K=0\) is immediate. At \(R=e^{\kappa/N^2}\), the logarithmic upper bound is
\(K\log(3+\sqrt{10})+2\kappa K/N^2+O(\log(K+1))\).

Equation (22) takes absolute values after evaluating the scalar variable. It is not the norm obtained by taking the absolute value of every scalar Laurent coefficient. Equations (15)–(19) also do not extend their positivity argument to complex \(y\). For example, the first independent-mode coefficient of the full SU core is \(y^n-y\), whose scalar coefficient norm is not bounded by its value on the positive real axis.

## Thermal commutator

The scalar coefficient problem has an exact finite-operator reduction that does not use the preceding positivity argument. Let \(S e_j=e_{j+1}\) be the unilateral shift on \(\ell^2(\mathbb Z_{\ge0})\). On the \(n\)-fermion space put
\[
\mathsf A_m=d\Gamma(S^m),\qquad
\mathsf A_m^*=d\Gamma((S^*)^m),\qquad
\mathsf H=d\Gamma(\operatorname{diag}(0,1,\ldots)),
\qquad E_n=\frac{n(n-1)}2.
\tag{23}
\]
The Schur partition \(\lambda\) corresponds to occupied levels
\(\{\lambda_i+n-i:1\le i\le n\}\). Its thermal weight is \(y^{|\lambda|}=y^{\mathsf H-E_n}\). Multiplication by \(p_m\), followed by the finite-rank projection, is exactly \(\mathsf A_m\): multiplying the Schur alternant by \(p_m\) sums the determinants obtained by raising one occupied exponent by \(m\), with the fermionic reordering sign.

For a finite \(\nu\), define
\[
\mathsf B_\nu=\prod_m(\mathsf A_m^*)^{\nu_m},
\qquad
\delta_m(T)=[T,\mathsf A_m],
\qquad
\boxed{\mathsf C_\nu=
\left(\prod_m\delta_m^{\nu_m}\right)\mathsf B_\nu.}
\tag{24}
\]
The creators commute, so the derivations in (24) commute. For any bounded product needed here, thermal cyclicity gives
\[
\operatorname{Tr}\!\left(
y^{\mathsf H-E_n}[T,\mathsf A_m]\right)
=(1-y^m)
\operatorname{Tr}\!\left(
y^{\mathsf H-E_n}T\mathsf A_m\right).
\tag{25}
\]
Both sides are analytic for \(|y|<1\). Repeating (25), and using the commutation of the remaining creators, proves
\[
\boxed{
\prod_m(1-y^m)^{\nu_m}
\operatorname{Tr}\!\left[
y^{\mathsf H-E_n}\mathsf B_\nu
\prod_m\mathsf A_m^{\nu_m}
\right]
=\operatorname{Tr}\!\left[
y^{\mathsf H-E_n}\mathsf C_\nu
\right].
}
\tag{26}
\]
The original gauge moment has the ordering
\(\mathsf B_\nu\prod_m\mathsf A_m^{\nu_m}\). Thus (26) removes exactly the factors supplied by the residual scalar letter, with no auxiliary inverse determinant.

In particular, the exterior core (8) has the exact operator form
\[
\mathcal Z_n
=(y;y)_n\operatorname{PE}[(1-y)X]\,
\operatorname{Tr}\!\left[
y^{\mathsf H-E_n}
\sum_\nu
\frac{(-1)^{|\nu|}X^\nu}
{\prod_m m^{\nu_m}\nu_m!}\,
\mathsf C_\nu
\right].
\tag{27}
\]
This identity is coefficientwise in the source and retains all its orders.

## Exact support at growing degree

The finite support is a property of the full unilateral-shift commutators. It must be proved before replacing the shift by a finite matrix.

Order the lowering factors by nondecreasing shift and label them as
\(d\Gamma((S^*)^{r_1}),\ldots,d\Gamma((S^*)^{r_s})\), and label the raising derivations by their shifts. Expanding (24) by Leibniz distributes all raising derivations among the lowering factors. Each summand is an ordered product of \(d\Gamma(T_j)\), where
\[
T_j=
\left(\prod_{m\in I_j}\delta_m^{(1)}\right)(S^*)^{r_j},
\qquad
\delta_m^{(1)}(T)=[T,S^m].
\tag{28}
\]
The labeled sets \(I_j\) partition the raising derivations, so this prescription includes their exact multiplicities.

If \(I_j\ne\varnothing\), set \(s_j=\sum_{m\in I_j}m\). Then
\[
\boxed{
T_j e_k=0\quad(k\ge r_j),\qquad
\operatorname{ran}T_j\subseteq
\operatorname{span}\{e_0,\ldots,e_{s_j-1}\}.
}
\tag{29}
\]
The first commutator \([(S^*)^r,S^m]\) has input levels below \(r\) and output levels below \(m\). If (29) holds with total raising shift \(s\), the commutator with \(S^m\) keeps the input cutoff \(r\) and increases the output cutoff to \(s+m\). This proves (29) inductively.

Both \(r_j\) and \(s_j\) are at most \(D=D(\nu)\). Every factor hit by a derivation is therefore supported entirely below level \(D\). An unhit factor is a pure lowering shift.

Fix \(L\ge D\), let \(P_L\) project onto levels \(0,\ldots,L-1\), and define \(\mathsf C_\nu^{[L]}\) by the expansion (28): keep every hit factor, replace each unhit \((S^*)^{r_j}\) by \(P_L(S^*)^{r_j}P_L\), and take the same ordered sum of second-quantized products. This is an operator on the finite fermion algebra of the first \(L\) levels.

It has exactly the same diagonal entries as \(\mathsf C_\nu\), when lifted to the full \(n\)-fermion space. To see this, follow any sequence of one-particle moves contributing to a diagonal matrix element. All positive moves end below \(D\). If an occupied level outside the first \(L\) levels were lowered, the highest altered outside level could never be restored. Thus a diagonal return leaves every outside level untouched, and every contributing lowering move is already contained in the compression. Fermionic signs and multiplicities are unchanged.

Consequently
\[
\boxed{
\operatorname{Tr}\!\left[
y^{\mathsf H-E_n}\mathsf C_\nu\right]
=
\operatorname{Tr}\!\left[
y^{\mathsf H-E_n}\mathsf C_\nu^{[L]}\right],
\qquad L\ge D(\nu).
}
\tag{30}
\]
This is a statement about exact diagonal trace data, not an equality of the two infinite-space operators.

In particular, one must not recompute the commutators using a finite unilateral shift. Already \([S_L^*,S_L]\) contains an artificial upper-edge term, whereas \([S^*,S]\) has only the lower-edge projection. Definition (28) followed by compression avoids that error.

## Original physical source and signed assembly

For the original interior scalar functional, use thermal parameter \(x\), residual letter \(g=(1-x)h\), and the same \(\mathsf C_\nu\). The sign in (27) becomes positive, and the SU correction remains \(\operatorname{PE}[-g]\). Since every monomial of \(h_m\) has original degree at least \(m\), the complete prefix \(H\le K\) is represented by the single finite operator
\[
\boxed{
\mathsf O_{n,K}
=
\left[
\operatorname{PE}[-(1-x)h]\,
\sum_{D(\nu)\le K}
\frac{\prod_m h_m^{\nu_m}}
{\prod_m m^{\nu_m}\nu_m!}\,
\mathsf C_\nu^{[K]}
\right]_{H\le K}.
}
\tag{31}
\]
All monomials in this formula are grouped after imposing \(q=xuv/p\). The subtraction is the exact SU singlet correction. No positive-sector replacement or fixed-degree approximation has been made.

The companion [finite-head transfer](scalar-dense-assembly-finite-head-transfer-61.md) evaluates the canonical thermal trace of (31) as a finite scalar polynomial. Continuing that polynomial is the continuation of the original interior numerator and therefore includes all prescribed signed string compositions. At \(R_N=e^{\kappa/N^2}\), its transfer from the operator coefficient norm to the original scalar coefficient norm costs at most
\[
R_N^{nK}\!
\sum_{l=0}^{\min(n,K)}2^l\binom Kl
\le
\exp\!\left[
\frac{\kappa nK}{N^2}
+n\log(2K+1)
\right].
\tag{32}
\]
For \(n=N\) and \(K=O(N^2)\), this loss is \(e^{O(N\log N)}\).

Equation (32) is an upper transfer estimate. It is not an inverse on the thermal trace or a bound on the signed operator in (31). The collective operator coefficient norm after the original substitution remains to be controlled. Equations (24)–(31) remove the intermediate Macdonald norms and thermal denominators before that estimate is attempted; the real-\(y\) Wick result supplies separate all-order information but does not close the complex scalar problem.
