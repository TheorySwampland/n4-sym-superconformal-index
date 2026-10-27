# Charged-jet convolution and marked reciprocity

Date: 2026-10-27. Batch 62, from 8d73475. The charged cluster jets define a connected labelled coalgebra on finite Laurent insertions of total charge zero. Their iterates equal the ordered flag jet exactly, independent of the binary bracketing. Combined with the proved inherited-period binary identity, this gives the all-rank marked cluster formula and a closed expression for the original period using only reciprocal block operators. The whole original insertion remains inside every flag jet.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. The input is the exact local operator in [the completed cluster note](macdonald-completed-cluster-reciprocity-61.md#charged-boundary-jet). The analytic binary identity is proved separately in [marked cluster reciprocity](macdonald-marked-cluster-reciprocity-62.md), with the rational-map and chamber details in [affine flow cut reciprocity](macdonald-affine-flow-cut-reciprocity-62.md). This note supplies the operator-algebra deduction and exact normalization. No numerical calculation, old rerun, independent review, report edit, or commit is used.

## Finite binary operator

Work over \(\mathbb K=\mathbb Q(x,y)\). For a finite labelled set \(S\), let

\[
\mathcal C[S]
=\operatorname{span}_{\mathbb K}
\left\{U^\lambda:\lambda\in\mathbb Z^S,\
\sum_{i\in S}\lambda_i=0\right\},
\qquad \mathcal C[\varnothing]=\mathbb K.
\tag{1}
\]

Only finite linear combinations are used. Taking the total-charge-zero part initially loses no term of a gauge constant term. The normalized cross-pair series is

\[
\Psi(r;x,y)
=\frac{(1-r)^2(1-(y/x)r)(1-(x/y)r)}
{(1-xr)(1-r/x)(1-yr)(1-r/y)}
=\sum_{q\ge0}\psi_q(x,y)r^q,
\qquad\psi_0=1,
\tag{2}
\]

expanded at \(r=0\). Every \(\psi_q\) is a Laurent polynomial in \(x,y\). For an ordered decomposition \(S=A\sqcup B\), define

\[
\boxed{
\Delta_{A,B}F
=\operatorname{CT}_t
\left[
F(tU_A,U_B)
\prod_{i\in A,j\in B}\Psi(tU_i/U_j;x,y)
\right].
}
\tag{3}
\]

The output is naturally in \(\mathcal C[A]\otimes\mathcal C[B]\), identified with the Laurent polynomials balanced separately on \(A\) and \(B\).

Indeed, for a monomial \(U^\lambda\), put \(\lambda_A=\sum_{i\in A}\lambda_i\). The contributing edge exponents satisfy

\[
\sum_{i\in A,j\in B}q_{ij}=-\lambda_A,
\qquad q_{ij}\ge0.
\tag{4}
\]

There are no contributions if \(\lambda_A>0\); otherwise (4) is finite. Each output monomial has block charge zero in \(A\), hence also in \(B\). Its total Taylor degree is at most \(B(\lambda)=\frac12\sum_i|\lambda_i|\). This finiteness requires no analytic convergence assumption. The empty-set maps are the canonical identifications \(\Delta_{S,\varnothing}F=F\otimes1\) and \(\Delta_{\varnothing,S}F=1\otimes F\).

## Coassociativity with the expansion direction retained

For disjoint \(A,B,C\), abbreviate \(\Psi_{A,B}(t)=\prod_{i\in A,j\in B}\Psi(tU_i/U_j)\). The left bracketing is

\[
\begin{aligned}
&(\Delta_{A,B}\otimes\mathrm{id})\Delta_{A\sqcup B,C}F\\
&\quad=
\operatorname{CT}_{s,t}
F(stU_A,tU_B,U_C)
\Psi_{A,B}(s)\Psi_{A,C}(st)\Psi_{B,C}(t).
\end{aligned}
\tag{5}
\]

The right bracketing is initially

\[
\begin{aligned}
&(\mathrm{id}\otimes\Delta_{B,C})\Delta_{A,B\sqcup C}F\\
&\quad=
\operatorname{CT}_{r,v}
F(rU_A,vU_B,U_C)
\Psi_{A,B}(r/v)\Psi_{A,C}(r)\Psi_{B,C}(v).
\end{aligned}
\tag{6}
\]

Every \(\Psi\) in (6) is still expanded in its displayed argument at zero. In particular, this is not a new simultaneous analytic expansion in an arbitrary bidisk. The substitution \(r=st,\ v=t\) has an integral exponent matrix of determinant one and sends (6) to (5).

Here is the finite-coefficient justification. Let \(q_{AB},q_{AC},q_{BC}\) be the total Taylor degrees on the indicated cross-edge sets. Both bracketings select exactly

\[
\lambda_A+q_{AB}+q_{AC}=0,\qquad
\lambda_B-q_{AB}+q_{BC}=0,\qquad
\lambda_C-q_{AC}-q_{BC}=0.
\tag{7}
\]

The directed block graph is acyclic. Summing its two cut balances gives
\(q_{AB}+2q_{AC}+q_{BC}\le2B(\lambda)\), so there are finitely many assignments. Each has the same product of \(\psi_q\) coefficients and the same gauge monomial in either bracketing. Therefore

\[
\boxed{
(\Delta_{A,B}\otimes\mathrm{id})\Delta_{A\sqcup B,C}
=(\mathrm{id}\otimes\Delta_{B,C})\Delta_{A,B\sqcup C}.
}
\tag{8}
\]

Relabelling variables commutes with (3). The empty-set maps and (8) are the counit and coassociativity identities for a connected labelled coalgebra, graded by \(|S|\). Cocommutativity is not asserted: the Taylor direction distinguishes \((A,B)\) from \((B,A)\).

## Iteration is the ordered flag jet

For an ordered partition \(\pi=(B_1,\ldots,B_k)\) into nonempty blocks, set \(c_a=t_a\cdots t_{k-1}\) for \(a<k\), and \(c_k=1\). Every iterated binary map with this block order equals

\[
\boxed{
\begin{aligned}
\Delta_\pi F
&=\operatorname{CT}_{t_1,\ldots,t_{k-1}}
\left[
F(c_av_i)
\prod_{a<b}\prod_{i\in B_a,j\in B_b}
\Psi\!\left((c_a/c_b)v_i/v_j;x,y\right)
\right]\\
&=\operatorname{Jet}_\pi F.
\end{aligned}
}
\tag{9}
\]

For a direct proof, define the cumulative block charges
\(\alpha_j=\sum_{a\le j}\sum_{i\in B_a}\lambda_i\). The \(t_j\) constant term imposes

\[
\sum_{a\le j<b}\sum_{i\in B_a,l\in B_b}q_{il}
=-\alpha_j,\qquad 1\le j<k.
\tag{10}
\]

Each \(\alpha_j\) must be nonpositive. Summing gives

\[
\sum_{a<b}(b-a)
\sum_{i\in B_a,l\in B_b}q_{il}
=-\sum_{j=1}^{k-1}\alpha_j
\le(k-1)B(\lambda).
\tag{11}
\]

Thus (9) is finite and balanced on every block. Changes between nested scale systems are compositions of the unimodular substitution used in (5)–(6); equivalently, all bracketings impose the same block divergence constraints.

## Convolution and its inverse

For families of \(\mathbb K\)-linear functionals \(\varphi_S,\psi_S\) on \(\mathcal C[S]\), define

\[
(\varphi*\psi)_S(F)
=\sum_{A\sqcup B=S}
(\varphi_A\otimes\psi_B)(\Delta_{A,B}F).
\tag{12}
\]

The sum is over ordered decompositions, including empty blocks. Coassociativity makes convolution associative. Its unit \(\varepsilon\) is the identity on \(\mathcal C[\varnothing]\) and zero on every nonempty labelled set.

If \(\varphi_\varnothing=1\), write \(\varphi=\varepsilon+\varphi_+\). On rank \(N\), more than \(N\) positive-rank factors have zero convolution product. The geometric inverse is therefore finite degreewise:

\[
\boxed{
(\varphi^{*-1})_S(F)
=\sum_{k=1}^{|S|}(-1)^k
\sum_{\pi=(B_1,\ldots,B_k)}
\left(\bigotimes_{a=1}^k\varphi_{B_a}\right)
\operatorname{Jet}_\pi F,
\qquad S\ne\varnothing.
}
\tag{13}
\]

No multiplicativity of the functionals is needed. A bialgebra structure or Hopf-character assumption is unnecessary. Formula (13) is a convolution inverse for the connected coalgebra; calling it a Hopf antipode would require additional structure.

## Labelled period normalization and binary reciprocity

Let \(K_S(U;x,y)\) be the complete kernel in the cluster note. For \(N=|S|\), define

\[
\begin{aligned}
\mu_S(F)
&=x^{N^2}\operatorname{CT}_{\rm in}F(U)K_S(U;x,y),\\
\mu_S^\vee(F)
&=x^{-N^2}\operatorname{CT}_{\rm in}^{\vee}
F(U)K_S(U;x^{-1},y^{-1}),
\end{aligned}
\qquad
\mu_\varnothing=\mu_\varnothing^\vee=1.
\tag{14}
\]

Both periods use their own defining-chamber rational continuations. Insertion coefficients are held fixed on the reciprocal side, so both maps are \(\mathbb K\)-linear. With the scalar \(b=(x-y)/((1-x)(1-y))\), the normalization gives the rational identity

\[
x^{N^2}K_S=b^N\prod_{i<j}\Psi(U_i/U_j).
\tag{15}
\]

The rational pair and its Taylor coefficients are invariant under simultaneous parameter inversion:

\[
\Psi(r;x^{-1},y^{-1})=\Psi(r;x,y).
\tag{16}
\]

Thus both periods use the same coalgebra. Their different inherited integration classes remain entirely inside the functionals (14).

The inherited periods satisfy the exact binary identity

\[
\boxed{
\sum_{A\sqcup B=S}
(\mu_A\otimes\mu_B^\vee)(\Delta_{A,B}F)=0,
\qquad S\ne\varnothing,\quad F\in\mathcal C[S].
}
\tag{17}
\]

The [universal cut theorem](macdonald-marked-cluster-reciprocity-62.md#universal-cut-functional) proves (17). It first gives independent parameters to the original directed-root denominators, reduces cycles by rational partial fractions, and proves the forest identity by a leaf-color cancellation using the one-variable inward/outward constant-term relation. The complete identity is specialized only after this cancellation. In particular, the original expansion prescriptions are retained when an edge orientation is reversed; an annular period is not replaced by a fresh endpoint expansion.

Uniqueness of the convolution inverse now gives \(\mu^\vee=\mu^{*-1}\). A right inverse already suffices; it equals the unique two-sided inverse. Coassociativity supplies this algebraic conclusion, while the cut theorem supplies the independent analytic content of (17).

## Exact factorial and cross-rank factors

Write \(\mathcal I_A\) for the rank-\(|A|\) complete period normalized by \(1/|A|!\), and \(\mathcal I_B^\vee\) for the reciprocal-kernel period with insertion coefficients held fixed. Dividing (17) by \(N!x^{N^2}\) gives

\[
\boxed{
\begin{aligned}
0={}&\mathcal I_N[F]+x^{-2N^2}\mathcal I_N^\vee[F]\\
&+\sum_{\varnothing\ne A\subsetneq S}
\frac{|A|!|B|!}{N!}\,
x^{-2N|B|}
(\mathcal I_A\otimes\mathcal I_B^\vee)
\Delta_{A,B}F,
\qquad B=S\setminus A.
\end{aligned}
}
\tag{18}
\]

The exponent in the binary term is asymmetric because the reciprocal block contributes \(x^{-|B|^2}\), while the direct block contributes \(x^{|A|^2}\); their combined exponent after division is \(|A|^2-|B|^2-N^2=-2N|B|\).

The inverse (13) yields

\[
\boxed{
\begin{aligned}
\mathcal I_N[F]+x^{-2N^2}\mathcal I_N^\vee[F]
={}&\frac1{N!}\sum_{k=2}^{N}(-1)^k
\sum_{\pi=(B_1,\ldots,B_k)}
\left(\prod_a n_a!\right)
x^{-2\sum_{a<b}n_an_b}\\
&\hspace{25pt}\times
\left(\bigotimes_a\mathcal I_{B_a}\right)
\operatorname{Jet}_\pi F,
\qquad n_a=|B_a|.
\end{aligned}
}
\tag{19}
\]

For symmetric \(F\), all ordered partitions with a fixed ordered size composition are equal after relabelling. Their number is \(N!/\prod_an_a!\), cancelling the factorials in (19). This gives exactly the proposed ordered positive-composition formula, with the whole jet insertion retained inside the lower-rank periods. For \(F=1\), every jet is one and (19) reduces to the proved vacuum formula.

## Assembly from reciprocal periods

The two-sided inverse relation also gives \(\mu=(\mu^\vee)^{*-1}\). Define the normalized reciprocal block operator

\[
\mathcal R_A=x^{-2|A|^2}\mathcal I_A^\vee.
\tag{20}
\]

Since \(\mu_A^\vee=|A|!\,x^{|A|^2}\mathcal R_A\), applying (13) to \(\mu^\vee\) gives the closed finite assembly

\[
\boxed{
\mathcal I_N[F]
=\frac1{N!}
\sum_{k=1}^{N}(-1)^k
\sum_{\pi=(B_1,\ldots,B_k)}
\left(\prod_a n_a!\right)
x^{-2\sum_{a<b}n_an_b}
\left(\bigotimes_a\mathcal R_{B_a}\right)
\operatorname{Jet}_\pi F,
\qquad n_a=|B_a|.
}
\tag{21}
\]

Every block in (21) is a reciprocal-period operator. The complete original insertion stays inside \(\operatorname{Jet}_\pi\), and its parameter-dependent coefficients are held fixed by every reciprocal block. For a symmetric insertion, the labelled sum again reduces to ordered size compositions with the factorials cancelling. The original-rank physical monomial and the single full special-unitary scalar are applied externally once. Formula (21) is an exact finite identity for the actual continued original period, with no remaining original-period block on its right side.

## General defect identity and physical insertion

For arbitrary candidate functionals, one can measure a failure of the binary inverse by

\[
\mathfrak E=\mu*\mu^\vee-\varepsilon.
\tag{22}
\]

Associativity gives the exact identity

\[
\boxed{
\mu^\vee=\mu^{*-1}+\mu^{*-1}*\mathfrak E.
}
\tag{23}
\]

This optional algebraic identity isolates any failure of an ordered-cluster formula in the binary defect; there is no further defect associated with bracketing or scale coordinates. For the actual inherited period functionals (14), theorem (17) proves \(\mathfrak E=0\) at every rank, so (23) reduces to the inverse identity already used above.

All identities apply coefficientwise to the original bounded polynomial filter multiplied by a finite coefficient of the complete physical source. The jet acts on that whole insertion, including cross-block source terms. It does not replace it by a product of separately selected lower-rank sources or filters. Parameter-dependent insertion coefficients remain fixed. The physical monomial and the single full special-unitary scalar are applied externally once, after assembling the original-rank period; no separate abelian quotient is inserted at each block.

The resulting marked identities hold coefficientwise throughout the original source and nome windows and preserve any prescribed normal Laurent coefficient or finite jet. They do not by themselves estimate the coefficient norm of the signed flag assembly. That rate question remains separate from the exact closure established in (19) and (21).
