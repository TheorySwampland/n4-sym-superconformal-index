# Sphere limit of a local supersymmetry insertion

## Result

The connected global-supercharge insertion used in [thermal supersymmetry pairing](thermal-susy-pairing.md) admits a local double-supervariation representation in the flat theory. The canonical sphere prescription requires one extra term before that representation can be identified with the thermodynamic limit. At a finite-radius regulator, let

\[
[H_R,q_R]=\delta_Rq_R,\qquad
a_R=\beta\delta_R,\qquad
h_R=\{q_R,q_R^\dagger\},\qquad
W_R=[q_R,q_R^\dagger],
\]

where \(\delta_R\) is real. For every even insertion \(B_R\) with the required thermal products,

\[
\boxed{
\langle W_RB_R\rangle_{R,c}
=\frac{\langle\{q_R^\dagger,[B_R,q_R]\}\rangle_R}{1+\cosh a_R}
-\tanh(a_R/2)\langle h_RB_R\rangle_{R,c}.}
\tag{1}
\]

This is an ordinary Gibbs-trace identity, with no supersymmetric-state assumption. If \(\delta_R=O(R^{-1})\), the local double variation has a finite flat limit, and

\[
\tanh(a_R/2)\langle h_RB_R\rangle_{R,c}\longrightarrow0,
\tag{2}
\]

then the connected sphere insertion converges to that local definition. A sufficient condition for (2), at fixed \(N,\lambda,\beta\), is \(\langle h_RB_R\rangle_{R,c}=o(R)\). The ordinary local Gibbs limit in the question does not by itself supply this connected global-charge estimate. The derivation below isolates it without replacing the thermal trace by a supertrace.

## Finite-radius trace identity

Suppress \(R\) for this calculation and write \(\rho=Z^{-1}e^{-\beta H}\). All products are understood with a common regulator for which trace cyclicity is valid. The energy-shift relation gives

\[
\rho q=e^{-a}q\rho,\qquad
q\rho=e^a\rho q,\qquad
q^\dagger\rho=e^{-a}\rho q^\dagger.
\tag{3}
\]

Both \(qq^\dagger\) and \(q^\dagger q\) commute with \(H\). Put

\[
A_B=\langle qq^\dagger B\rangle,\qquad
C_B=\langle q^\dagger qB\rangle,
\qquad
D_B=\langle\{q^\dagger,[B,q]\}\rangle.
\]

Cyclicity and (3) imply

\[
\langle q^\dagger Bq\rangle=e^aA_B,\qquad
\langle qBq^\dagger\rangle=e^{-a}C_B,\qquad
\langle Bqq^\dagger\rangle=A_B.
\]

Expanding the double variation therefore gives

\[
\begin{aligned}
D_B
&=\langle q^\dagger Bq-q^\dagger qB+Bqq^\dagger-qBq^\dagger\rangle\\
&=(1+e^a)A_B-(1+e^{-a})C_B\\
&=(1+\cosh a)\langle WB\rangle
+\sinh a\langle hB\rangle.
\end{aligned}
\tag{4}
\]

In particular, \(D_1=0\) gives

\[
\boxed{\langle W\rangle=-\tanh(a/2)\langle h\rangle.}
\tag{5}
\]

The sphere expectation of \(W\) is consequently not generally zero. Applying (4) to \(B-\langle B\rangle\mathbf1\) leaves \(D_B\) unchanged and yields (1). Nilpotence of \(q\) is not needed for this trace calculation; it enters other supermultiplet identities separately. Nor does this calculation identify \(h\) with \(H\). The actual sphere superalgebra and the chosen normalization of the charge determine \(h\).

For \(a=0\), (4) reduces to

\[
\langle WB\rangle=\frac12D_B,
\qquad \langle W\rangle=0,
\tag{6}
\]

which is the conserved-flat-charge relation. Using (6) at finite \(R\) would discard the second term of (1).

## Local double variation

For a homogeneous local operator \(A\), define the graded supersymmetry derivations by

\[
\delta_qA=[q,A]_{\rm gr},\qquad
\delta_{q^\dagger}A=[q^\dagger,A]_{\rm gr}.
\]

When \(B\) is even,

\[
\{q^\dagger,[B,q]\}=-\delta_{q^\dagger}\delta_qB.
\tag{7}
\]

Thus the local flat-space functional is

\[
\boxed{
\mathcal L_q(B)=-\frac12\,\omega_\beta\!\left(\delta_{q^\dagger}\delta_qB\right).}
\tag{8}
\]

Equation (8) can be defined by the local supersymmetry transformation laws without assuming that either global supercharge is a finite-norm operator in the infinite-volume thermal representation. The transformation acts as a graded derivation on products. For an insertion such as \(B=\{\chi(x),\chi^\dagger(y)\}\), its double variation remains a sum of distributions supported at the original insertions; it does not itself introduce an integral over a charge density. Coincident products and contact terms require the same renormalization and distributional prescription as the current Ward identity.

The causal-buffer construction in [the local thermal Ward identity](local-thermal-susy-ward.md) is one regulated realization of this local charge action. Its temporally smeared partial charge agrees with the global transformation on insertions inside the buffer. Equation (8) uses that local action, rather than a bound on a sharp-time partial-charge norm. It does not remove the ordinary thermal Ward defect or give positivity to \(\mathcal L_q\).

When a conserved global charge and its products do exist, (6) proves \(\mathcal L_q(B)=\langle WB\rangle_c\). When only the local thermal state and local superderivations are available, (8) instead defines the candidate local insertion. Equivalence to the sphere limit is a separate statement, governed by (1).

## Thermodynamic condition

Take the thermodynamic limit in the order prescribed by [the question](../input/116-planar-n4-current-bounce-holomorphy.md), first at fixed \(N,\lambda,\beta\). Choose sphere charge components with \(\delta_R=O(R^{-1})\) and a normalization whose local action tends to the desired flat Poincaré-supercharge component. This condition is stated for an energy eigenoperator; a linear combination of sphere charge modes must first be decomposed and its cross terms retained.

For local insertions \(B_R\) converging in fixed orthonormal patches, assume the renormalized descendant limit

\[
D_{B,R}:=\langle\{q_R^\dagger,[B_R,q_R]\}\rangle_R
\longrightarrow
-\omega_\beta(\delta_{q^\dagger}\delta_qB)
=2\mathcal L_q(B).
\tag{9}
\]

Equation (1) can also be written exactly as

\[
\langle W_RB_R\rangle_{R,c}-\frac12D_{B,R}
=-\frac12\tanh^2(a_R/2)D_{B,R}
-\tanh(a_R/2)\langle h_RB_R\rangle_{R,c}.
\tag{10}
\]

The first term vanishes under (9); the second is exactly (2). This proves the stated sufficient criterion. A uniform \(O(1)\) bound on the connected charge insertion is more than sufficient, but has not been established here for the interacting SYM state. Convergence of a local expectation tests fields in fixed regions; it does not automatically bound an integral over the increasing sphere that appears in \(\langle h_RB_R\rangle_c\).

Connectedness is essential. A disconnected contribution \(\langle h_R\rangle\langle B_R\rangle\) can grow like the thermal volume \(R^3\), and multiplication by \(a_R=O(R^{-1})\) need not make it vanish. Equation (5) supplies precisely the corresponding nonzero \(\langle W_R\rangle\langle B_R\rangle\) term. Subtracting this contribution leads to (1), but does not bound the remaining connected covariance. No assertion about its growth follows just from the small curvature scale of \(\delta_R\).

For separated bilocal insertions, (9) and (2) should first hold after smearing in a fixed compact region, so that the limit is a statement about distributions. Passing further to a spatial Fourier transform, a spectral resolvent, or the contact-cancelled three-momentum difference requires control of the corresponding noncompact integrals and contacts. Finally, an estimate uniform in \(N\) is additional to this fixed-\(N\) thermodynamic criterion. None of these later bounds is implicit in (8).

## Consequence for the protected sector

The protected current-exchange calculation in [current protected exchange](current-protected-exchange.md) can be interpreted as a local supersymmetry calculation using (8), provided its renormalized local transformations are retained. This avoids treating a global charge insertion as an automatically defined local observable. To identify that local calculation with the canonical sphere limit of the connected \(W\)-inserted correlator, one still needs (9) and (2), followed by the distributional and integral limits appropriate to the resolvent.

The new result is the exact finite-radius correction and a precise sufficient flat-limit condition. It neither bounds the full Ward-error remainder nor establishes the common bounce neighborhood of the target current response.
