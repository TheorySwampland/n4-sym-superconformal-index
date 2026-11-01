# Majorana hopping and spatial reflection

This note checks the fermionic cross-plane algebra of a continuous-time Wilson candidate with the sixteen real adjoint fermions of dimensionally reduced ten-dimensional SYM. It gives positive cross-plane coupling matrices after the crossing adjoint link has been reduced to the identity. It also identifies the spatial spin structure needed by this reflection on a finite torus. The gauge-link reduction, Gauss projection, bosonic domain argument, and continuum identification are separate requirements; the calculation here does not establish them.

## Clifford convention

Take nine real symmetric $16\times16$ matrices,

\[
\gamma_a^{\mathsf T}=\gamma_a,
\qquad \{\gamma_a,\gamma_b\}=2\delta_{ab}I,
\qquad a,b=1,\ldots,9.
\tag{1}
\]

The first three directions are spatial and the remaining six label the adjoint scalars. This is the real Majorana–Weyl convention used for ten-dimensional SYM in [Danielsson–Ferretti–Sundborg, section 3.1, Eq. (3)](https://arxiv.org/html/hep-th/9603081#S3.SS1). Reducing six spatial directions gives sixteen real fermion components per adjoint color in four dimensions, without adding fermion flavors.

Let $\chi_x$ denote the column of these Majorana operators and define

\[
B:=\gamma_4\gamma_5\gamma_6.
\tag{2}
\]

Then

\[
B^{\mathsf T}=-B,
\qquad B^2=-I,
\qquad \{B,\gamma_j\}=0\quad(j=1,2,3).
\tag{3}
\]

The product of three internal matrices is important: a single real symmetric internal gamma matrix would not supply the real antisymmetric matrix needed for an onsite Majorana Wilson mass. The choice (2) breaks part of the internal rotation symmetry at nonzero lattice spacing.

## Continuous-time Wilson candidate

For the gauge-free calculation define spatial shift operators $T_j$, their antisymmetric differences, and the symmetric Wilson operator by

\[
D_j=\frac{T_j-T_j^{\mathsf T}}{2a},
\qquad
W_r=\frac r{2a}\sum_{j=1}^3(2I-T_j-T_j^{\mathsf T}),
\]

\[
M=\sum_{j=1}^3\gamma_jD_j+BW_r,
\qquad
H_F=\frac i4\chi^{\mathsf T}M\chi.
\tag{4}
\]

Here the Majoranas are normalized by $\{\chi_A,\chi_B\}=2\delta_{AB}$. The matrix $M$ is real antisymmetric, so $H_F$ is Hermitian. Adjoint gauge transport replaces the shifts by real orthogonal covariant shifts. The cross-plane analysis below assumes the crossing transport has been set to the identity by a separately justified gauge argument; an arbitrary unintegrated transport matrix is not positive semidefinite merely because it is orthogonal.

For a bond oriented from $x$ to $x+\hat n$, (4) contributes

\[
H_{x,x+\hat n}=i\kappa\,
\chi_x^{\mathsf T}(\gamma_n-rB)\chi_{x+\hat n},
\qquad \kappa=\frac1{4a}>0.
\tag{5}
\]

Other canonical normalizations change the positive prefactor $\kappa$ without affecting the sign criterion.

In the free theory, the Hermitian one-particle symbol $iM(k)$ obeys

\[
[iM(k)]^2=
\left[
\sum_{j=1}^3\frac{\sin^2(k_ja)}{a^2}
+\frac{r^2}{a^2}
\left(\sum_{j=1}^3[1-\cos(k_ja)]\right)^2
\right]I.
\tag{6}
\]

Thus nonzero $r$ removes the naive spatial doublers, while the Wilson term is $O(a)$ at fixed physical momentum. This is a free-symbol calculation, not a proof that the interacting continuum theory requires no tuning.

## Reflection and cross-plane matrix

Reflect the normal coordinate by $\vartheta_n x_n=1-x_n$ and define the anti-linear algebra reflection

\[
\Theta_n(i)=-i,
\qquad
\Theta_n(\chi_x)=\gamma_n\chi_{\vartheta_nx}.
\tag{7}
\]

It preserves the Clifford relations and the adjoint, and $\Theta_n^2=I$. Redefining the Majorana basis on the negative half by the real orthogonal matrix $\gamma_n$ makes this a generator-exchange reflection of the kind used in the finite-Majorana reflection-positivity theorem.

For a bond from the negative half to the positive half, write $\chi_+=\chi_1$ and $\chi_-=\chi_0$. Equation (5) becomes

\[
H_{0,1}
=i\kappa\,\Theta_n(\chi_+)^{\mathsf T}
(I-r\gamma_nB)\chi_+.
\tag{8}
\]

The matrix

\[
S_n:=\gamma_nB
\]

is real symmetric and satisfies $S_n^2=I$. Consequently

\[
J_{\rm near}=\kappa(I-rS_n)\geq0
\qquad\text{for}\qquad |r|\leq1.
\tag{9}
\]

At $r=1$, this is twice a positive projection times $\kappa$. In the graded convention with twist $\zeta=-i$, (8) is exactly

\[
H_{0,1}=-\sum_{A,B}(J_{\rm near})_{AB}
\,\Theta_n(\chi_{+,A})\circ\chi_{+,B}.
\]

This is the sign required by [Jaffe–Janssens, Eq. (4.6) and Theorems 4.2–4.4](https://arxiv.org/html/1506.04197v2#S4). Their sufficient criterion is positivity of this cross-plane coefficient matrix together with reflection invariance and fermion parity invariance. The criterion concerns the ordinary Gibbs trace. It does not require a nonnegative fermion determinant or Pfaffian.

The full kinetic and Wilson terms in (4) are reflection invariant. For a tangential $j$, $\gamma_n\gamma_j\gamma_n=-\gamma_j$ compensates anti-linearity. For the normal direction, $\gamma_n\gamma_n\gamma_n=\gamma_n$, and reversing the derivative supplies the other minus sign. Since $\gamma_nB\gamma_n=-B$, the Wilson term is also invariant. The same Clifford sign makes an onsite Yukawa term with an internal $\gamma_I$, $I=4,\ldots,9$, reflection covariant when the scalar coordinates are reflected evenly. The detailed color/gauge transformation is not part of this note.

## Second interface and spatial spin structure

On a torus with $2L$ sites in the normal direction, choose representatives

\[
x_n=-L+1,\ldots,0,1,\ldots,L,
\qquad
\Lambda_+=\{1,\ldots,L\}.
\]

There are two interfaces: the near bond $(0,1)$ and the far bond $(L,-L+1)$. Let the boundary condition be

\[
\chi_{x+2L\hat n}=\eta_n\chi_x,
\qquad \eta_n=+1\ \text{or}\ -1.
\]

The far bond has the opposite orientation relative to the positive half. Using the Majorana anticommutation relation and $(\gamma_n-rB)^{\mathsf T}=\gamma_n+rB$ gives

\[
\begin{aligned}
H_{L,-L+1}
&=i\kappa\eta_n\,
\chi_L^{\mathsf T}(\gamma_n-rB)\chi_{\vartheta_nL}\\
&=-i\kappa\eta_n\,
\Theta_n(\chi_L)^{\mathsf T}(I+rS_n)\chi_L.
\end{aligned}
\tag{10}
\]

Its cross-plane coefficient is therefore

\[
J_{\rm far}=-\eta_n\kappa(I+rS_n).
\tag{11}
\]

For **antiperiodic spatial fermions**, $\eta_n=-1$, both (9) and (11) are positive semidefinite when $|r|\leq1$. For periodic spatial fermions, the far matrix is negative semidefinite and nonzero. Hence this particular reflection fails the cross-plane criterion on the periodic torus. By the necessity direction of the cited finite-Majorana theorem, it cannot be reflection positive at every sufficiently small inverse temperature. This does not rule out every other reflection choice or prove failure of a positivity statement restricted only to scalar observables.

Antiperiodicity is a spatial spin-structure choice. The Gibbs functional remains $\operatorname{Tr}e^{-\beta H}$, without a fermion-parity insertion. Its usual imaginary-time path representation has thermal antiperiodic boundary conditions independently of the spatial choices. This distinction agrees with the finite-volume setup of [Kikukawa–Usui, section II, Eqs. (1)–(9)](https://arxiv.org/html/1005.3751v2#S2): their reflection direction is antiperiodic, while transverse directions may be periodic. Their proof is not a blanket statement of reflection positivity in each of those periodic transverse directions.

For a chessboard construction using all three spatial coordinate directions, the calculation recommends antiperiodic fermions in each spatial direction. Moving an antiperiodic seam is implemented by local fermion sign transformations; these preserve onsite even operators and merely move the signs of hopping bonds. Thus scalar observables can retain translation symmetry even when a particular seam convention is not translation invariant. Perpendicular spin reflections anticommute on an individual Majorana, but their compositions differ only by fermion parity and agree on the even scalar algebra.

## Result and remaining identification

The real sixteen-component Wilson candidate has explicit positive fermion cross-plane matrices for $0<|r|\leq1$ and antiperiodic spatial boundary conditions. The reflected sign check is performed directly on a continuous-time Majorana Hamiltonian, so it does not rely on identifying a Euclidean lattice transfer operator with a guessed Hamiltonian.

This establishes the fermionic algebra needed by a candidate regulator. Completing the regulator still requires a compatible gauge-link reflection and Gauss projection, a treatment of unbounded bosonic operators, and control of counterterms induced by the Wilson symmetry breaking. Finally, the antiperiodic spatial torus construction has not been identified with the sphere-to-flat Gibbs limit prescribed in problem 117. No ultraviolet or mass-uniform conclusion follows from the cross-plane calculation alone.
