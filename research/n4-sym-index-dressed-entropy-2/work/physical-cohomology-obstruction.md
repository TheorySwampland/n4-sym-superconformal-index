# Physical cohomology and charge-conjugation cancellation

Date: 2026-10-28. Status: exact auxiliary-index derivation and a fixed-charge obstruction; the original local entropy equality remains unresolved. No numerical calculation or independent review was performed.

Charge conjugation gives a protected refinement of the original index, but it does not remove the original cancellation. For every \(N\ge3\), the two charge-conjugation sectors have opposite nonzero signed coefficients at \(a=(2,1,0,0)\), and those coefficients cancel in the physical index. This is an actual symmetry decomposition after gauge projection, rather than a decomposition of a positive majorant. The example has fixed charges and therefore does not refute the proposed \(N^2\)-scale entropy equality.

The new classical-cohomology discriminant relation discussed below supplies a separate support restriction. Its scalar degree is already quadratic in rank, and the relation gives neither local coefficient control nor an injective scalar-dressing operation.

## Protected symmetry refinement

Let \(C\) act on each adjoint letter by

\[
C(X)=-X^T.
\tag{1}
\]

It commutes with the supercharge and the physical charges. Its insertion defines the charge-conjugation-twined index

\[
\mathcal I_N^C(X)=\operatorname{Tr}_{\mathcal H_Q}
(-1)^F C X^{\pi(Z)}
=\sum_a c_N^C(a)X^a.
\tag{2}
\]

This refinement is the charged index introduced by [Zwiebel, arXiv:1111.1773v2](https://arxiv.org/html/1111.1773v2). Here it is only an auxiliary diagnostic; the target remains the untwined coefficient \(c_N(a)\).

Projecting onto the two \(C\)-eigenspaces gives exact signed coefficients

\[
c_{N,+}(a)=\frac{c_N(a)+c_N^C(a)}2,
\qquad
c_{N,-}(a)=\frac{c_N(a)-c_N^C(a)}2.
\tag{3}
\]

Both are integers. Since \(C\) commutes with the physical differential, each is an Euler characteristic of a separate subcomplex and is protected. Their sum can nevertheless cancel. Such a cancellation is not the same operation as removing a \(Q\)-exact pair within one symmetry sector.

## Exact integral on the original gauge group

An exact representation of (2) can be obtained without a folded-group character identity. For \(U\in SU(N)\), define the linear map on \(\mathfrak{sl}_N\)

\[
T_U(A)=-UA^TU^{-1},
\qquad W=UU^{-T}=U\overline U.
\tag{4}
\]

The Haar projector onto gauge invariants commutes with \(C\). The super-Fock trace therefore gives

\[
\boxed{
\mathcal I_N^C(X)
=\int_{SU(N)}dU\,
\exp\!\left[
\sum_{m\ge1}\frac{f(X^m)}m
\operatorname{Tr}_{\mathfrak{sl}_N}(T_U^m)
\right].}
\tag{5}
\]

The complete original letter \(f\), all Adams modes, and the \(SU(N)\) subtraction are retained. Equation (5) is the trace of the singlet projector followed by the symmetry action; it does not posit any positivity.

The traces appearing here are elementary:

\[
\boxed{
\operatorname{Tr}_{\mathfrak{sl}_N}(T_U^{2k})
=\operatorname{Tr}W^k\operatorname{Tr}W^{-k}-1,
\qquad
\operatorname{Tr}_{\mathfrak{sl}_N}(T_U^{2k+1})
=1-\operatorname{Tr}W^{2k+1}.}
\tag{6}
\]

Indeed \(T_U^2=\operatorname{Ad}_W\). On the full matrix space, the trace of \(A\mapsto LA^TR\) is \(\operatorname{Tr}(LR^T)\). For the odd power, this gives \(-\operatorname{Tr}W^{2k+1}\); the identity matrix has eigenvalue \(-1\), producing the added one after passing to traceless matrices. The even formula similarly subtracts the identity eigenvalue one. Since \(W\) is unitary, the even trace can also be written \(|\operatorname{Tr}W^k|^2-1\).

As a direct normalization check, the pure-scalar specialization is

\[
\mathcal I_N^{C,\mathrm{sc}}(x)
=\prod_{r=2}^{N}\frac1{1-(-x)^r},
\tag{7}
\]

because \(C\operatorname{Tr}X^r=(-1)^r\operatorname{Tr}X^r\). For \(N=2\), charge conjugation is an inner gauge transformation and hence \(\mathcal I_2^C=\mathcal I_2\). These checks use exact invariant-ring facts, not finite-rank sampling.

## Actual cancellation between symmetry sectors

Let \(s_\lambda\) denote the three-variable polynomial flavor character. The [flavor-character note](flavor-character.md) proves that the ordinary slice at total electric degree three and spin difference zero is

\[
F_{N;3,0}=s_{(3)}-s_{(2,1)}+s_{(1,1,1)}
=x_1^3+x_2^3+x_3^3,
\qquad N\ge3.
\tag{8}
\]

The same invariant tensors determine the \(C\)-refinement exactly. There are three contributing sectors.

| Sector | Ordinary contribution | Charge-conjugation action |
| --- | --- | --- |
| Three scalar letters | \(s_{(3)}+s_{(1,1,1)}\) | Minus on the symmetric adjoint trilinear; plus on the antisymmetric adjoint trilinear |
| One scalar and one negative degree-two letter | \(-s_{(2,1)}-s_{(1,1,1)}\) | Plus on the unique adjoint bilinear invariant |
| The negative \(p\) and \(q\) letters | \(+s_{(1,1,1)}\) | Plus on the same bilinear invariant |

The trilinear signs follow directly by reversing the matrix trace under (1). The invariant bilinear form \(\operatorname{Tr}(AB)\) is preserved by this Lie-algebra automorphism, including its super-Fock realization when both letters are odd. Consequently

\[
\boxed{
F_{N;3,0}^{C}=-s_{(3)}-s_{(2,1)}+s_{(1,1,1)},
\qquad
F_{N;3,0}^{+}=-s_{(2,1)}+s_{(1,1,1)},
\qquad
F_{N;3,0}^{-}=s_{(3)}.}
\tag{9}
\]

For example, for every \(N\ge3\),

\[
\boxed{
c_N(2,1,0,0)=0,
\quad c_N^C(2,1,0,0)=-2,
\quad c_{N,+}(2,1,0,0)=-1,
\quad c_{N,-}(2,1,0,0)=1.}
\tag{10}
\]

The same four values hold at \((1,1,1,0)\). For \(N=2\), the symmetric trilinear is absent, so (9) instead has \(F^-_{2;3,0}=0\), consistently with the inner nature of \(C\).

Equation (10) rules out two shortcuts. Charge conjugation is not determined by the four original index charges, and the twined index is not obtained from the ordinary index by a phase redefinition of its fugacities: such a phase cannot turn a zero coefficient into \(-2\). Separating the \(C\) sectors and taking their norms also retains information that the required signed sum can erase.

More precisely, for any nonnegative weight \(w(a)\), including the complete four-charge Gaussian weight,

\[
\boxed{
\sum_a w(a)|c_N(a)|^2
+\sum_a w(a)|c_N^C(a)|^2
=2\sum_a w(a)\bigl(|c_{N,+}(a)|^2+|c_{N,-}(a)|^2\bigr).}
\tag{11}
\]

Thus a lower bound on the positive symmetry-sector sum alone is not a lower bound on the original norm. A useful additional estimate would have to control the imbalance after the two sectors are added. The fact that there are only two sectors does not make this projection invertible. Equation (10) gives a concrete kernel element, but it does not establish an exponential loss in an interior intensive-charge window.

## Scope of the proposed physical parity rule

[Kim–Lee–Lee–Song, arXiv:2610.20340v1, Section 2.4](https://arxiv.org/html/2610.20340v1#S2.SS4) organize classical graviton cohomologies by charge conjugation and letter number \(Y\): their parity is \((-1)^Y\). The suggested opposite parity for fortuitous classes is a conjecture supported there by low-rank results. It is not an established statement about every original four-charge sector. The same paper explains that \(Y\) and the BMN level are classical gradings, rather than generic quantum conserved charges.

Even the conjectured rule has a different consequence from the needed sign statement. In the classical BMN sector, put \(J=J_1+J_2\) and use the source's grading relation

\[
Y=j/2-J,
\qquad (-1)^F=(-1)^J.
\tag{12}
\]

At a fixed BMN index charge, write \(\epsilon=(-1)^{j/2}\). The graviton rule gives \((-1)^F C=\epsilon\), while the conjectured fortuitous rule gives \((-1)^F C=-\epsilon\). If adopted in that sector, it would turn the \(C\)-twined supertrace into \(\epsilon\) times graviton dimension minus fortuitous dimension. The ordinary supertrace would still contain the difference of the two \(C\) populations. No lower bound for that difference follows from their total dimension.

Neither this conditional BMN interpretation nor the fixed-charge computation above assumes the unsigned atlas statement. The full index also includes both derivative directions and non-BMN letters, which must be retained in the original problem.

## Discriminant support does not provide local dressing

A distinct recent primary result is the classical-cohomology relation in [Kibe–van Leuven–Mathieson, arXiv:2610.22332v1, Section 6.2, equation (110)](https://arxiv.org/html/2610.22332v1#S6.SS2). For a non-Coulomb multi-trace class represented by \(F\), it gives

\[
\Delta^kF=Q_0H,
\qquad
\Delta=\prod_{a<b}(\zeta_a-\zeta_b)^2,
\tag{13}
\]

for a sufficiently large integer \(k\). The \(\zeta_a\) are the eigenvalues of one scalar. The result concerns classical cohomology; a bound on the smallest \(k\) in terms of rank and charges is explicitly left open in that paper's discussion.

There are two direct limitations for the present coefficient problem. First, for \(SU(N)\),

\[
\deg_\Phi\Delta=N(N-1).
\tag{14}
\]

Already one multiplication moves the scalar intensive charge by \(1-1/N\), which does not shrink in the rank limit. Clearing denominators with \(\Delta^k\) is therefore not a local detector for the original window.

Second, annihilation of a cohomology class is not an injective dressing map and does not turn (13) into a scalar recurrence for its Euler-character coefficient. For a module annihilated by a homogeneous element of degree \(d\), the two-term multiplication complex has both kernel and cokernel; when multiplication is zero, its Euler identity is only \((1-x^d)\chi_M=\chi_M-x^d\chi_M\). Dropping the kernel would discard exactly the possible large contribution. In (13) the exponent is moreover class dependent, so a single uniformly annihilating map on the whole quadratic-charge window is not supplied.

The support interpretation is useful: after inverting the scalar discriminant, these classes disappear, so any corresponding entropy must remain on the eigenvalue-collision locus. Turning that observation into a bound requires quantitative control of the signed contributions on its rank strata. The available relation does not supply that control or a sign theorem.

## Continuation target

The exact quantities (5), (9), and (11) make a physical noncancellation question explicit. A viable refinement route must estimate the full \(C\)-sector imbalance after gauge projection and four-charge localization, rather than infer it from a parity conjecture or from a positive refined norm. A viable support route must quantify the discriminant-torsion filtration at quadratic charges while retaining all its Euler-character terms. No such estimate, and no new entropy upper or lower rate, is established here.
