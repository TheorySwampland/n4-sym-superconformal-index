# A contraction inside the large-field fermion kernel

Date: 2026-10-28. Seventh analytic batch. Status: an exact sign-sensitive operator inequality and a canonical comparison lemma; no bound for the remaining physical Gaussian annulus is obtained. The new deductions await independent review.

The complete multiplicative commutator is a positive contraction on a substantial favorable source cone: if every active Gaussian mode has \(h_m\le0\) real, then

\[
0<C(A,B)\le I.
\tag{1}
\]

This retains the negative physical source sign, rather than replacing it by its absolute activity. A contraction would give a sharp, subquadratic canonical bound if the one-particle kernel were \(L_xC\). The actual kernel is \(L_xe^BC\), and its triangular factor cannot be deleted from that inequality. An explicit exact one-mode canonical coefficient shows why a field-independent extension is false even on the favorable cone.

These results narrow the needed inequality. They do not control the macroscopic Gaussian field range, imply deconfinement, or settle either small-radius entropy test.

## Exact setup and scope

The unit [entry](../ENTRY.md) was reread in full. The exact kernel and its prescribed canonical-before-Gaussian completion are those of [fermion-cluster-pressure.md](fermion-cluster-pressure.md) and [constructive-scalar-pressure.md](constructive-scalar-pressure.md). The current central estimate is [gaussian-fermion-bound.md](gaussian-fermion-bound.md). No child was spawned for this focused task, and no numerical or old-proof check was run.

On \(H=\ell^2(\mathbb Z_{\ge0})\), let \(S\) be the unilateral shift and \(L_xe_j=x^je_j\). Write

\[
A=\sum_{m\ge1}\frac{a_m}{m}S^m,\qquad
B=\sum_{m\ge1}\frac{b_m}{m}(S^*)^m,\qquad
A_x=\sum_{m\ge1}\frac{x^ma_m}{m}S^m,
\]
\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{2}
\]

The original physical \(h_m\) is retained in every mode. Finite mode sections suffice for the proofs below; the summable full fields pass to the limit in the same trace-class completion as the parent note.

The exact fixed-field determinant is

\[
\Xi(\kappa)
=\det(1+\kappa L_xe^Be^{A-A_x})
=\det(1+\kappa L_xe^BC),
\qquad
C=e^{-B}e^{-A}e^Be^A.
\tag{3}
\]

For \(E_N=N(N-1)/2\), the complete original index is recovered by

\[
I_N=(1-x)e^{-G}x^{-E_N}
\mathbb E\bigl([\kappa^N]\Xi(\kappa)\bigr),
\tag{4}
\]

with all source modes and the full \(SU(N)\) factor. The original representation does not permit replacing \(C\) by its determinant or dropping \(e^B\).

The constructive parent now reduces the unknown full pressure to the macroscopic field annulus in [gaussian-boundary-pressure.md](gaussian-boundary-pressure.md). Its weighted central field and its annular field norm are different definitions; no estimate below identifies them. The bulk directional budget \((|h_m|+\operatorname{Re}h_m)/2<1\) is not, by itself, an inequality for (3).

## Exact contraction on the negative source cone

Suppose \(h_m\le0\) for every active mode. Choosing the imaginary square root in (2) gives

\[
B=-A^*.
\tag{5}
\]

Put \(U=e^A\). It is multiplication on Hardy space by an invertible analytic function \(u\), with analytic inverse \(1/u\). The Toeplitz product identity therefore gives

\[
W:=e^{-A^*}e^A=T(\overline u^{-1}u).
\tag{6}
\]

On the circle, the symbol \(\overline u^{-1}u\) has modulus one. Compression of its unitary multiplication operator to Hardy space gives

\[
\|W\|\le1.
\tag{7}
\]

The complete boundary commutator is exactly

\[
\begin{aligned}
C
&=e^{A^*}e^{-A}e^{-A^*}e^A\\
&=W^*W.
\end{aligned}
\tag{8}
\]

It is invertible and positive, and (7) proves (1). This proof holds for arbitrary field size. It has no factor involving \(N\), \(1/(1-|x|)\), or an exponential of the field norm.

Equivalently, analytic Toeplitz multiplication is hyponormal:

\[
U^*U\ge UU^*.
\]

Order reversal under inversion gives

\[
(U^*U)^{-1}\le(UU^*)^{-1},
\]

and congruence by \(U\) gives

\[
C=U^*(U^*U)^{-1}U\le I.
\]

The existing exact determinant formula now has the expected sign:

\[
\det C=
\exp\left(\sum_m\frac{a_mb_m}{m}\right)
=\exp\left(-\sum_m\frac{|a_m|^2}{m}\right)\le1.
\tag{9}
\]

The condition in (5) is a cone of fixed auxiliary field directions, not a statement that the complete physical torus has all \(h_m\le0\). No transverse phase region is discarded.

## What a canonical contraction would imply

For any bounded contraction \(T\) on \(H\), and \(r=|x|<1\),

\[
s_j(L_xT)\le s_j(L_x)=r^j,\qquad j=0,1,\ldots.
\]

The exterior-power trace inequality consequently gives

\[
\begin{aligned}
\left|[\kappa^N]\det(1+\kappa L_xT)\right|
&\le e_N\bigl(s_0(L_xT),s_1(L_xT),\ldots\bigr)\\
&\le e_N(1,r,r^2,\ldots)\\
&=\frac{r^{E_N}}{(r;r)_N}.
\end{aligned}
\tag{10}
\]

After the exact canonical free normalization, this becomes

\[
\boxed{
\left|(x;x)_N x^{-E_N}
[\kappa^N]\det(1+\kappa L_xT)\right|
\le\frac{|(x;x)_N|}{(r;r)_N}
\le\frac{(-r;r)_\infty}{(r;r)_\infty}.}
\tag{11}
\]

If \(r=e^{-\delta}\), the last logarithm is at most

\[
\frac{\pi^2}{4\delta}.
\tag{12}
\]

Thus a genuine contraction of the full canonical one-particle kernel after the scalar \(L_x\) would control every Gaussian field at subquadratic cost for \(\delta=1/\log(N+e)\). This observation retains the finite fermionic projection; it does not replace the problem by an unrestricted boson trace norm.

In (3), however, (1) controls \(C\), while (10) requires control of \(e^BC\). The free identity

\[
\det(1+\kappa L_xe^B)=\det(1+\kappa L_x)
\]

does not imply that inserting \(C\) preserves (11).

## Why the triangular factor cannot be ignored

There is an elementary obstruction to an argument using only \(0<C\le I\), triangularity of \(e^B\), and equality of the free determinants. In dimension two, let

\[
L=\begin{pmatrix}1&0\\0&x\end{pmatrix},\qquad
e^B=\begin{pmatrix}1&b\\0&1\end{pmatrix},
\]
\[
C_\epsilon=
\frac12
\begin{pmatrix}
1+\epsilon&1-\epsilon\\
1-\epsilon&1+\epsilon
\end{pmatrix},
\qquad 0<\epsilon<1.
\tag{13}
\]

Then \(0<C_\epsilon\le I\), and the triangular background has the same eigenvalues as \(L\). Nevertheless,

\[
[\kappa]\det(1+\kappa Le^BC_\epsilon)
=\frac{(1+\epsilon)(1+x)+(1-\epsilon)b}{2},
\tag{14}
\]

which is unbounded in \(b\). This is an algebraic counterexample to that inference, not a physical source or an index-entropy counterexample.

The exact correlated kernel also rules out the strongest possible field-independent extension. Retain only the first auxiliary mode, choose

\[
a=b=iR,\qquad R>0,\qquad x=ir,\quad 0<r<1.
\tag{15}
\]

Then \(B=-A^*\), so (1) holds. Direct extraction of the first canonical coefficient in the original Cauchy integral gives

\[
\begin{aligned}
(1-x)[\kappa]\Xi(\kappa)
&=\operatorname{CT}_z
\exp\bigl((1-x)az+bz^{-1}\bigr)\\
&=\sum_{\ell\ge0}
\frac{\bigl(-(1-x)R^2\bigr)^\ell}{(\ell!)^2}\\
&=I_0\!\left(2R\sqrt{-(1-x)}\right).
\end{aligned}
\tag{16}
\]

The series identification is [DLMF 10.25.2](https://dlmf.nist.gov/10.25.E2). The square root in (16) has positive real part, because \(-(1-ir)=-1+ir\) lies strictly in the second quadrant. The fixed-ray [Bessel asymptotic](https://dlmf.nist.gov/10.40.E1) therefore gives

\[
\log\left|(1-x)[\kappa]\Xi\right|
=2R\operatorname{Re}\sqrt{-1+ir}
+O_r(\log(R+1)).
\tag{17}
\]

It grows without bound despite \(C\le I\) and a negative source direction. The exact physical relation between the commutator and the triangular factor does not remove all field growth.

This example uses canonical rank one and a single auxiliary mode. It disproves a field-independent inequality of the form (11) for (3). It does not rule out the required large-\(N\) quadratic Gaussian budget with a subquadratic rank correction, and it does not establish positive pressure for the original signed index.

## Remaining inequality

The missing estimate must retain the correlation of \(e^B\), \(C\), the scalar energy rotation, and the finite canonical projection. A bound on \(C\) alone, a trace norm for the unrestricted boson oscillator, or the free triangular determinant does not provide it.

The favorable-source contraction (1) gives an exact sign-sensitive structure which a successful bound can preserve. The separate finite-wedge route is testing bounded current commutators; it is not assumed here. No inequality controlling the actual macroscopic Gaussian annulus, and no improvement of its physical pressure bound, has been obtained in this auxiliary task.
