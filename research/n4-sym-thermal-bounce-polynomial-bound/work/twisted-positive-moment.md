# Twisted protection and positive vacuum moments

The Drukker–Plefka twist gives an exact positive two-point reconstruction in an R-invariant state, but its protected pairing is not the physical positive norm needed for high vacuum moments. For the actual polarization, the physical adjoint leaves the common-supercharge family. An explicit Gram matrix has zero twisted norm and strictly positive physical norm; a product-state version gives the same obstruction at four points. These statements hold independently of any thermal Ward-identity issue.

The result does not exclude every possible infinite-frame comparison. It identifies the additional positive high-moment theorem that such a construction would have to supply. The ordinary adjoint cannot be replaced by the cohomological pairing in the moment step of [conformal-moment-localization.md](conformal-moment-localization.md).

## Polarization and physical adjoint

Use the normalized real-line restriction of the first construction in [Drukker and Plefka, section 2](https://arxiv.org/html/0901.3653v2#S2):

\[
Y(t)=\frac1{\sqrt2}
\bigl(2it,0,0,0,i(1-t^2),1+t^2\bigr),
\qquad \mathcal C_J(t)=\mathcal O_J(Y(t),t).
\tag{1}
\]

The operator is homogeneous of degree $J$ in $Y$. For real $s,t$,

\[
Y(s)\cdot Y(t)=(s-t)^2,
\qquad
Y(s)^*\cdot Y(t)=(1+st)^2,
\qquad
Y(t)^*=t^2Y(-1/t).
\tag{2}
\]

The first contraction makes the normalized twisted two-point function constant. The second is the one appearing in a physical adjoint pairing.

For a dimension-$J$ scalar primary, radial adjunction sends the point $t$ to $1/t$ and contributes $|t|^{-2J}$. Using homogeneity and (2),

\[
\boxed{
\mathcal C_J(t)^{\dagger_{\rm rad}}
=\mathcal O_J\bigl(Y(-1/t),1/t\bigr).
}
\tag{3}
\]

The polarization on the right is attached to the opposite point from the one prescribed by (1). In particular, (3) is not $\mathcal C_J(1/t)$.

Spatial antipodal rotation after radial reflection would move the insertion to $-1/t$ and restore the twisted family. An internal $SO(6)$ rotation flipping scalar direction 1 and one unused direction also restores the polarization at $1/t$. Both modifications insert a nontrivial unitary into the physical pairing. Neither is the ordinary radial adjoint.

The exceptional origin–infinity pair does give the usual positive protected chiral-ring norm. Collapsing products into a chiral primary at the origin and taking its adjoint at infinity remains legitimate. It is different from alternating adjoints of fields at independently varying times.

## The twisting charges are not physical adjoints

This distinction can be checked directly on the supercharges, without guessing a Euclidean conjugation convention. Drukker–Plefka use the common charges

\[
\mathcal Q^+=Q-\dot{\overline S},
\qquad
\mathcal Q^-=\dot{\overline Q}-S.
\]

In their Appendix B oscillator realization, suppressing contracted indices,

\[
Q=a^\dagger c,
\qquad S=c^\dagger a,
\qquad\dot{\overline Q}=-b^\dagger d,
\qquad\dot{\overline S}=d^\dagger b.
\tag{4}
\]

The standard positive-Hilbert-space oscillator star therefore gives

\[
\boxed{(\mathcal Q^+)^\dagger=S+\dot{\overline Q},}
\qquad
\{\mathcal Q^+,(\mathcal Q^+)^\dagger\}
=N_a+N_b+N_c+N_d=2(D+\dot D)\geq0.
\tag{5}
\]

Here $D,\dot D$ are the spacetime and R-symmetry generators in their Eq. (B.6). By contrast, their two common twisting charges anticommute with each other. Thus $\mathcal Q^-$ is not the physical adjoint of $\mathcal Q^+$.

The cohomological translation is $\mathcal Q$ exact. Consequently twisted insertions at different positions can differ by $\mathcal Q$-exact vectors while still having distinct positive physical norms. The physical Hodge projection discards these vectors; it does not upper-bound their norms. Equation (5) identifies the relevant positive operator rather than equating the two nilpotent twisting charges with an adjoint pair. The source of (4)–(5) is [Drukker–Plefka, Appendix B, Eqs. (B.6)–(B.10)](https://arxiv.org/html/0901.3653v2#A2).

The enhanced supersymmetry of the line does not fix the full adjoint problem. Rename the reflected coordinate in (3) as $u$. The two polarization families at the same point are $Y(u)$ and $Y(-u)$. If one conformal supercharge annihilated both families on open intervals, its affine Killing spinor $\epsilon(u)=\epsilon_0+u\gamma_1\epsilon_1$ would have to annihilate their difference,

\[
[Y(u)-Y(-u)]\cdot\Phi(u)=2\sqrt2\,iu\Phi^1(u).
\]

The scalar supersymmetry variation contains the invertible matrix $\rho^1\gamma^5$. It follows that $\epsilon_0+u\gamma_1\epsilon_1=0$ on an interval, hence $\epsilon_0=\epsilon_1=0$. Polynomial continuation of the Killing-spinor conditions justifies using the two open intervals. Thus no nonzero charge closes the entire line family together with its physical radial-adjoint family. Special isolated insertion configurations are not excluded by this argument.

## An exact positive-norm obstruction

For physical Euclidean reflection across time zero, prepare the negative-time states with insertions $\mathcal C_3(-s)$, $s>0$. Their physical Gram kernel, fixed by the protected ordinary two-point function, is

\[
\boxed{
G(s,t)=\left(\frac{1+st}{s+t}\right)^6.
}
\tag{6}
\]

Replacing the reflected polarization by the twist-prescribed one gives instead

\[
K_{\rm tw}(s,t)=1.
\tag{7}
\]

For example, at $s=1,t=2$ the two matrices are

\[
G=\begin{pmatrix}1&1\\1&(5/4)^6\end{pmatrix},
\qquad
K_{\rm tw}=\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\tag{8}
\]

The difference of the two prepared states has twisted norm zero but physical squared norm $(5/4)^6-1>0$. There is no finite constant $C$ for which $G\leq C K_{\rm tw}$ as quadratic forms. This is an exact finite-rank, all-coupling two-point calculation, rather than an inference from a sign problem.

The analogous radial Gram kernel for real $|s|,|t|<1$ is

\[
G_{\rm rad}(s,t)=\left(\frac{1+st}{1-st}\right)^6,
\tag{9}
\]

whereas the cohomological kernel again is constant. Taking one point at the origin makes the same null-vector mismatch explicit.

For the planar reflection in (6), let $R$ be a proper $SO(6)$ rotation by $\pi$ in the plane of scalar directions 5 and an unused direction 2. It obeys $R Y(-s)^*=Y(s)$. Consequently

\[
K_{\rm tw}(s,t)=\langle s|U_R|t\rangle,
\qquad U_R^2=I.
\tag{10}
\]

$U_R$ is unitary and has both signs on the physical scalar representation. Its projectors $\Pi_\pm=(1\pm U_R)/2$ have Gram kernels $(G\pm K_{\rm tw})/2$. Computing their positive norms therefore still requires $G$; the protected difference does not determine their sum. An indefinite insertion also cannot generally be turned into a Schatten bound: a vector with $\langle v|U_R|v\rangle=0$ may have $\|v\|>0$, and (8) gives such a vector in the actual field-theory state space.

There is a direct four-point version. Fix $0<c<t$ and compare product states created by $\mathcal C_3(-\epsilon)\mathcal C_3(-t)$ and $\mathcal C_3(-c)\mathcal C_3(-t)$. The position-independent twisted four-point pairing is a constant rank-one matrix. For the physical Gram matrix, the identity OPE of the conjugate pair at $\pm\epsilon$ gives

\[
G_{11}\sim(2\epsilon)^{-6}G(t,t),
\qquad \epsilon\downarrow0,
\tag{11}
\]

while the off-diagonal entry and $G_{22}$ remain finite because all their insertions remain separated. Thus the product-state difference has positive physical norm and zero twisted norm. The obstruction already affects positive product moments; it is not repaired by moving from two to four protected insertions.

## The R-invariant two-point reconstruction does work

There is a useful positive kinematical identity which must be separated from the failed high-moment step. Continue the polarization to a real Lorentzian time parameter,

\[
Y_L(t)=Y(it),
\qquad Y_L(t)^*\cdot Y_L(s)=(1+ts)^2.
\]

For a time test function $h$, set

\[
A_h=\int dt\,h(t)\mathcal O_3(Y_L(t),t).
\]

In an R-invariant positive state $\rho$, the irreducible half-BPS two-point tensor is unique. With $O$ the normalized Hermitian component of problem 117, expanding $(1+ts)^6$ gives

\[
\boxed{
\rho(A_h^\dagger A_h)
=\sum_{k=0}^6\binom6k\,
\rho\!\left(O_{t^kh}^{\dagger}O_{t^kh}\right)
\geq\rho(O_h^\dagger O_h).
}
\tag{12}
\]

All fields and time variables can be rescaled by a fixed reference length; the polynomial weights change accordingly. Compact test functions, or the sufficiently decaying midpoint filter, make these weights admissible whenever the corresponding smeared fields exist. Equation (12) uses ordinary physical adjoints and positivity. It supplies a valid thermal norm embedding into a twisted-polarization smear.

The needed vacuum moments are now $\langle(A_h^\dagger A_h)^n\rangle_0$. They contain alternating physical-conjugate polarizations at independently integrated times. Equations (3)–(11) show why these are not the common-$\mathcal Q$ protected correlators. Taking real and imaginary parts, or projecting to finitely many R components, does not replace their physical adjoints by the cohomological involution.

## Finite and infinite reconstruction

The physical kernel (6) is strictly positive definite at any finite collection of distinct positive times. Indeed,

\[
G(s,t)=\frac1{5!}\sum_{k=0}^6\binom6k
\int_0^\infty d\lambda\,\lambda^5
\bigl[s^k e^{-\lambda s}\bigr]
\bigl[t^k e^{-\lambda t}\bigr],
\tag{13}
\]

and even the $k=0$ term is strictly positive by linear independence of the exponentials. A finite sum of weighted constant twisted kernels has finite rank and cannot dominate this kernel on arbitrary finite sets of times. Thus a finite frame obtained only from such protected pairings cannot provide the proposed norm comparison.

Equation (13) also exhibits the limitation of that statement: an infinite positive frame reconstructs the two-point kernel exactly. It is not excluded. But it reconstructs already-known two-point data; it gives no comparison of the ordinary mixed-polarization $2n$-point tensors with protected twisted moments. A positive extension to those tensors would be a new theorem, not a consequence of the kernel decomposition.

An abstract Gaussian matrix model can likewise define positive Hankel moments for the constant twisted correlators. Its positivity does not identify its norm with the physical norm in (6) or with $\langle(A_h^\dagger A_h)^n\rangle_0$. The null vector in (8), and the product-state version (11), forbid that identification as a uniform upper estimate.

## Scope of protection and remaining requirement

The original Drukker–Plefka argument makes these twisted correlators position independent. Its coupling-independence argument is stated for the zero-instanton perturbative sector, with instanton corrections left unevaluated. Even granting the stronger protection needed at arbitrary rank and moment order would not remove the positive-norm mismatch above. The decisive two-point identity and the ordinary identity-OPE singularity do not depend on that stronger assumption.

Positive protected norms at the origin and infinity, including collapsed chiral-ring products, remain available. They do not equal the moments of a time-filtered physical field: time smearing introduces distinct insertion times and noncommuting products, while a sharp-time four-dimensional point composite is not a finite-norm substitute. The known protected-family energy estimate remains consistent with this distinction.

The usable result is (12), together with the exact obstruction to its proposed vacuum-moment completion. To reach the midpoint through this route one still needs a positive high-moment comparison for the mixed physical-adjoint configuration, or independent control of the discarded $\mathcal Q$-exact physical norms. Superprotected twisted $n$-point functions alone do not supply it.
