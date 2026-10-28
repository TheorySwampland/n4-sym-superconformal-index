# Deep collision pressure and the divisor interface

Date: 2026-10-28. Eleventh analytic batch. Status: a complete fixed-phase pressure bound, growing-block coefficient removal, and a finite module interface, awaiting independent review. The entry, tenth continuation, and saved derived-divisor interface were read. No original coefficient-window equality or counterexample is established.

At the fixed scalar phase \(\pi\), with \(x_N=-e^{-N^{-4}}\), the entire reflected quotient and actual shifted \(Q\)-torsion each have zero added-one quadratic pressure, uniformly over every transverse phase at radius \(t\le1/4\). This is a new fixed-phase result; it does not extend a Taylor expansion from the shrinking unit-root layer.

The complete torsion image on collision blocks of size \(M_N=o(N)\) has zero original local and Gaussian rate. Fixed-fraction versions also give subgravity coefficient errors: \(M_N=\lfloor N/10\rfloor\) at the benchmark and \(M_N=\lfloor N/160\rfloor\) at the small target. The reflected quotient and larger-collision torsion remain in one signed array.

Finally, the single Gauss-law two-extension yields an actual charge- and parity-preserving map from its cokernel cohomology to the original cohomology. Its kernel and cokernel have zero ordinary-dimension rate. This supplies a rigorous interface for the saved derived \(E\)-channel, retaining both homology endpoints. It does not evaluate the remaining divisor residuals or identify the reflected and torsion summands separately.

## Exact signed sector

Use the full principal-slice algebra \(\mathscr B_N\), the original invariant complex \(C_N\), and

\[
A=\mathsf D_1=[\Phi,-],\qquad
C_N=\ker A,\qquad
\mathscr C_N=\mathscr B_N/A\mathscr B_N.
\tag{1}
\]

The cokernel is a module complex. Put

\[
\mathscr T_N=\operatorname{tors}_{R_N}\mathscr C_N,
\qquad
\mathsf H_N^T=H_Q(\mathscr T_N),
\qquad R_N=\mathbb C[P_2,\ldots,P_N].
\tag{2}
\]

The [single-cokernel identity](gauss-law-correction-entropy.md) is

\[
\boxed{
\mathcal I_N=\mathcal E_N^{(1)}
+\mathcal S_N+x^{-1}\operatorname{sch}\mathsf H_N^T.}
\tag{3}
\]

Here \(\mathcal E_N^{(1)}\) has zero original local and complete Gaussian rate, while

\[
\mathcal S_N
=\frac{x^{-1}\mathcal H_N(x^{-1};X)}{D_N(x)},
\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j),
\tag{4}
\]
\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}[(s+g(X))\chi_{\rm adj}(U)].
\tag{5}
\]

The physical \(g(X)=f(X)-x\) is held fixed when the independent reference \(s\) is varied. All derivative modes, the balance relation \(q=xuv/p\), and the traceless subtraction remain.

## Fixed antipodal pressure

The [fixed-phase companion](fixed-phase-cokernel.md) proves the following complete bound. Let

\[
r_N=e^{-N^{-4}},\qquad x_N=-r_N,\qquad
|u|=|v|=|p|=t,\quad q=x_Nuv/p,\quad 0<t\le1/4.
\tag{6}
\]

Then, uniformly over all transverse phases,

\[
\boxed{
\begin{aligned}
\frac1{N^2}\log\!\left(1+|\mathcal S_N|\right)&\longrightarrow0,\\
\frac1{N^2}\log\!\left(1+\left|
x_N^{-1}\operatorname{sch}\mathsf H_N^T\right|\right)
&\longrightarrow0.
\end{aligned}}
\tag{7}
\]

The same bound holds for the original index and the explicit auxiliary term. It is an added-one pressure statement; eventual nonvanishing is not asserted here.

The proof first controls the correct reference polynomial on an inside real interval, then extrapolates that polynomial with a controlled cost. It never substitutes a unit-torus expansion for the reflected root cone.

Choose the larger transverse radius

\[
t_1=\frac4{15},\qquad
s=-v,\quad \frac9{10}\le v\le r_N.
\tag{8}
\]

The physical source still uses \(x=-r_N\). Its complete scalar-reference coefficient is
\(f_{{\rm ref},m}=s^m+g_m(x,u,v,p)\).
The companion proves, for every mode and every transverse phase at radius \(t_1\),

\[
\operatorname{Re}f_{{\rm ref},m}
\le
\frac{19}{20}(\sqrt{r_N})^m
+\frac1{20}(-\sqrt{r_N})^m.
\tag{9}
\]

The estimates behind (9) are explicit. The first mode obeys
\(\operatorname{Re}\mathcal C_1>3/20\), hence
\(\operatorname{Re}f_{{\rm ref},1}\le4/5\).
Odd modes \(m\ge3\) have
\(|g_m|\le9(4/15)^m<(9/10)^m\).
For even modes, the bound
\[
|h_{2k}|
\le\frac{14912}{43681}
\left(\frac{16}{225}\right)^{k-1}
\le\frac12\left(\frac9{10}\right)^k
\]
implies \(\operatorname{Re}f_{{\rm ref},2k}\le r_N^k\).

Hölder applied to the two real scalar references in (9), with their exact finite-rank scalar integrals, gives

\[
\boxed{
\sup_{\substack{s\in[-r_N,-9/10]\\
\text{all transverse phases at }t_1}}
|\mathcal H_N(s;X)|
\le\exp[O(N\log N)].}
\tag{10}
\]

The \(SU(N)\) subtraction contributes only a polynomial factor in \(1-r_N\). Both real scalar integrands are positive, so this step is an ordinary finite-rank integral bound.

Now expand in the common transverse degree \(D=a_2+a_3+a_4\). The completed Borel identity gives

\[
\deg_s\mathcal H_{N,D}(s;X)\le(N-1)D.
\tag{11}
\]

Cauchy extraction at radius \(t_1\) bounds its interval norm by
\(\exp[O(N\log N)]t_1^{-D}\). The reflected point is
\(s=x_N^{-1}=-r_N^{-1}\), whose distance beyond the left endpoint is \(O(N^{-4})\). Bernstein–Walsh extrapolation of a degree-\((N-1)D\) polynomial across this distance costs at most

\[
\exp(16D/N)
\tag{12}
\]

for all sufficiently large ranks. At the physical radius \(t\le1/4\), the complete degree sum converges uniformly because
\[
\frac{t}{t_1}\le\frac{15}{16},
\qquad
\frac{15}{16}e^{16/N}<1
\]
eventually. This proves the full reflected bound, not a fixed-degree truncation.

Division by \(D_N(x_N)\) costs only \(\exp[O(N\log N)]\). The original term is already covered by (10) at \(s=x_N\), and the explicit auxiliary factor has the same subquadratic bound. The exact subtraction (3) therefore proves the torsion estimate in (7).

This argument uses a new legal radius sequence. It does not assume equality with pressure on a slower scalar regulator. It controls the fixed antipodal slice; the other scalar phases needed for a complete coefficient integral remain.

## Growing collision blocks

For \(1\le M_N\le N\), let \(Z_{N,>M_N}\) be the scalar-base locus where some root has multiplicity greater than \(M_N\). Define

\[
\mathsf K_{N,>M_N}^T
=\Gamma_{Z_{N,>M_N}}\mathsf H_N^T.
\tag{13}
\]

The [growing-block theorem](growing-collision-torsion.md) supplies an exact sequence

\[
0\longrightarrow\mathsf K_{N,>M_N}^T
\longrightarrow\mathsf H_N^T
\longrightarrow V_{N,\le M_N}^T
\longrightarrow0.
\tag{14}
\]

The quotient is one actual common restriction image. It contains every allowed block chart, all normal orders and nilpotent thickness, and all overlap conditions. It is not a sum of separately localized Euler series.

On a factorization chart, the Chinese-remainder basis matrix has determinant equal to the cross-resultant. A transverse-degree-\(D\) representative acquires at most the \(D\)-th power of that denominator. Clearing it shifts scalar degree by at most
\[
\left[\frac{N(N-1)}2+M_N-1\right]D.
\]
The scalar factorization base still has only \(N-1\) positive-weight variables. This gives the complete dimension norm

\[
\boxed{
\begin{aligned}
\sum_a\dim(V_{N,\le M_N}^T)_a\,r^{a_1}t^{D(a)}
\le{}&
2^{N-1}(1-r)^{-(N-1)}\\
&\times
\exp\!\left[(NM_N-1)
F\!\left(t r^{-L_{N,M_N}}\right)\right],
\end{aligned}}
\tag{15}
\]

where

\[
L_{N,M}=\frac{N(N-1)}2+M-1,\qquad
F(t)=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2}.
\tag{16}
\]

Choose the auxiliary coefficient radius \(r=e^{-N^{-3}}\). Then
\(r^{-L_{N,M}}=1+O(N^{-1})\), uniformly for \(M\le N\), and the scalar-base factor has logarithm \(O(N\log N)\). This absorbs the prescribed gluing pole depth without an uncontrolled radial debit.

If \(\delta=\limsup M_N/N\), (15) gives the original local cap

\[
\boxed{
s_+^{V^T}(\alpha)
\le
\inf_{0<t<1}
\left[-D(\alpha)\log t+\delta F(t)\right]_+,}
\tag{17}
\]

and the complete Gaussian cap

\[
\boxed{
\limsup_NG^{V^T}_{N,\kappa}(\alpha)
\le
\inf_{0<t<1}
\left[-D(\alpha)\log t+\delta F(t)
+\frac{3\log^2t}{4\kappa}\right]_+.}
\tag{18}
\]

Both estimates retain every charge tail. In particular,

\[
\boxed{
M_N=o(N)
\quad\Longrightarrow\quad
s_\pm^{V^T}=0,\qquad
G^{V^T}_{N,\kappa}(\alpha)\longrightarrow0.}
\tag{19}
\]

The stronger collision threshold applies to the torsion channel only. The reflected quotient in (3) is kept with its signs.

## Entropy-relevant fixed fractions

At the benchmark \(\alpha_{\rm B}=(5,3,3,0)\), choose
\(M_N=\max\{1,\lfloor N/10\rfloor\}\) and \(t=1/2\). The complete bound \(F(1/2)<37/2\) yields

\[
\boxed{
s_+^{V^T}(\alpha_{\rm B})<6.05,
\qquad
\limsup_NG^{V^T}_{N,\kappa}(\alpha_{\rm B})<6.073
\quad(\kappa\ge16).}
\tag{20}
\]

Both are below \(\pi\sqrt{15}/2\).

At the small target

\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=\frac{8\pi\sqrt2}{75},
\tag{21}
\]

choose \(M_N=\max\{1,\lfloor N/160\rfloor\}\) and \(t=1/4\). Summing the first two modes and a geometric tail gives
\(F(1/4)<39/10\). The image's raw allowance is therefore below \(39/1600\).
The saved gravitational allowance exceeds \(27/1000\), so

\[
\boxed{
S_\star-s_+^{V^T}(\alpha_\star)>\frac{21}{8000}.}
\tag{22}
\]

The complete Gaussian square-completion term leaves

\[
\boxed{
S_\star-\limsup_NG^{V^T}_{N,\kappa}(\alpha_\star)
>\frac1{600},\qquad \kappa\ge2048.}
\tag{23}
\]

These are bounds on an actual discarded torsion image. They do not lower-bound or separately identify the entropy of either retained summand.

Define their combined signed remainder by

\[
\mathcal R_{N,M}
=\mathcal S_N+
x^{-1}\operatorname{sch}\mathsf K_{N,>M_N}^T.
\tag{24}
\]

Equations (3) and (14) show that its error from the original index is exactly
\(\mathcal E_N^{(1)}+x^{-1}\operatorname{sch}V_{N,\le M_N}^T\).
For \(M_N=o(N)\), both original local rates and every fixed-strength Gaussian rate agree with those of (24). For the fixed fractions in (20)–(23), the corresponding gravitational equality test is preserved because the complete error lies strictly below gravity.

## Complete retained sector at the fixed phase

The fixed-phase result also applies after a growing-block removal. Use
\[
M_N=o(N),\qquad x_N=-e^{-N^{-4}}
\]
in (15). The stronger scalar radius still makes
\(t r_N^{-L_{N,M_N}}=t[1+O(N^{-2})]\). Its whole weighted coefficient norm has logarithm \(o(N^2)\).

Consequently the discarded image has zero added-one pressure on this entire fixed antipodal torus. Subtract it from the full torsion estimate (7). The larger-collision torsion, and the complete retained signed sum (24), obey

\[
\boxed{
\sup_{\text{transverse phases}}
\frac1{N^2}\log\!\left(1+|\mathcal R_{N,M}(X)|\right)
\longrightarrow0
\quad
(x_N=-e^{-N^{-4}},\ t\le1/4,\ M_N=o(N)).}
\tag{25}
\]

For example, \(M_N=\lfloor N/\log(N+e)\rfloor\) is allowed. Thus (25) controls a complete sector containing the reflected quotient and genuinely large collision blocks, with its complete complement estimated. The statement is at one fixed scalar phase and on the displayed radius sequence. It does not control the original scalar-phase integral at an intensive density.

The known obstructions are retained. Simple-double torsion vanishes, but two disjoint double clusters can have a nonzero coefficient \(x^{-1}-1\), and a triple cluster has the nonzero \(SL_3\) coefficient \(x^{-2}-x^{-1}\). The growing-block theorem removes their completed image by a rate estimate, not by asserting that such strata vanish.

## An actual transgression to original cohomology

The saved derived-divisor construction is formulated on actual submodules of the original cohomology. There is now a controlled module interface from the cokernel presentation to that cohomology.

Let

\[
\mathscr M_N=x^{-1}\mathscr B_N,\qquad
\mathscr J_N=\operatorname{im}
(A:\mathscr B_N\longrightarrow\mathscr M_N),
\qquad
\mathscr A_N=x^{-1}\mathscr C_N.
\tag{26}
\]

There are two short exact sequences of original-charge complexes:

\[
0\to C_N\to\mathscr B_N\to\mathscr J_N\to0,
\qquad
0\to\mathscr J_N\to\mathscr M_N\to\mathscr A_N\to0.
\tag{27}
\]

Compose their connecting homomorphisms:

\[
\boxed{
\partial_N:H_Q^k(\mathscr A_N)
\longrightarrow H_Q^{k+2}(C_N).}
\tag{28}
\]

This map preserves every original charge and physical parity. Explicitly, represent a cokernel cycle by \(b\), choose \(c\) with \(Qb=Ac\), and take the original invariant class of \(Qc\). The scalar shift in \(\mathscr A_N\) makes the charges agree; the two differential steps preserve parity.

The long exact sequences give, degree by degree,

\[
\begin{aligned}
\dim\ker\partial_N^k
&\le
\dim H_Q^k(\mathscr M_N)
+\dim H_Q^{k+1}(\mathscr B_N),\\
\dim\operatorname{coker}\partial_N^k
&\le
\dim H_Q^{k+2}(\mathscr B_N)
+\dim H_Q^{k+1}(\mathscr M_N).
\end{aligned}
\tag{29}
\]

The complete unprojected principal-slice estimate bounds every term on the right at zero original local and Gaussian dimension rate. Hence the sum of the kernel and cokernel dimensions in (28) has zero rate too. This is stronger than equality of signed Euler series: (28) is a charge-preserving, even map with individually controlled kernel and cokernel.

The construction is natural for closed invariant multiplication and for the full saved operators that commute or supercommute with \(Q\), commute with \(A\), and fix \(\Phi\). In particular it applies to
\(E=\operatorname{Tr}(X^2Y)\), the odd actions \(\delta,\delta_2\), and the tangent derivation \(\nabla_\top\) from [divisor-derived-component.md](divisor-derived-component.md). Their formulas fix \(X\) and are color equivariant, so they descend to the full principal slice and the single-operator cokernel. No contraction is passed through ordinary invariants.

## Finite derived-divisor transport

Let \(M_N\subset H_Q(C_N)\) be either saved collision/normal ideal used at the small target or the benchmark, and define its actual pullback

\[
\widehat M_N=\partial_N^{-1}(M_N).
\tag{30}
\]

The map \(\widehat M_N\to M_N\) has kernel contained in \(\ker\partial_N\), and cokernel contained in \(\operatorname{coker}\partial_N\). It commutes with all the operators just described. The fine-positive sector and its \(\delta\)-kernel can therefore be transported with zero-rate errors.

For clarity, taking a \(\delta\)-kernel does not silently use exactness. If \(f:\widehat M\to M\) commutes with \(\delta\), then the kernel of the induced kernel map is contained in \(\ker f\). A class in its cokernel is controlled by \(\operatorname{coker}f\) and by the obstruction \(\delta\widehat m\in\ker f\), modulo \(\delta(\ker f)\). These are only fixed grading shifts of the already controlled error spaces.

Apply the complete two-term derived \(E\)-quotient to these kernel modules. It retains both
\[
K/EK
\quad\text{and}\quad
\Pi\operatorname{Ann}_K(E)\langle(2,1,0,0)\rangle.
\]
The cone of the induced map has cohomology bounded by the previous error spaces and their one fixed \(E\)-shift. Thus the complete derived homologies on the two sides again differ by zero-rate kernel and cokernel.

The saved finite segment has \(O(N^2)\) shifts
\((x_1^2x_2)^r\), with \(r/N^2\) in a fixed compact interval. The principal-slice error estimate is uniform for translated centers in that interval. A polynomial number of such shifts therefore preserves the zero local and complete Gaussian error. The finite segment formed on \(\widehat M_N\) has the same target error ceilings as the saved original segment.

This transports the actual derived construction, including its annihilator endpoint. It does not merely multiply an Euler identity by a formal inverse.

The internal cancellation from [divisor-derived-component.md](divisor-derived-component.md) applies directly on the transported derived module \(\widehat V_N\). With the saved multipliers
\[
g=P_2,\quad
D=g(P_4-g^2/N)-P_3^2,\quad
B=g^2\operatorname{Tr}(XY),
\]
and the equal-charge odd multiplier \(T\), it gives actual residuals
\[
\widehat{\mathcal T}_N=\operatorname{Tor}_{gD}\widehat V_N,
\qquad
\widehat{\mathcal R}_N,
\]
such that

\[
\boxed{
\operatorname{sch}\widehat V_N
=\operatorname{sch}\widehat{\mathcal T}_N
+\operatorname{sch}\widehat{\mathcal R}_N,
\qquad
E\widehat{\mathcal T}_N=E\widehat{\mathcal R}_N=0,
\quad BD\,\widehat{\mathcal R}_N=0.}
\tag{31}
\]

The omitted paired subquotient has identically zero signed coefficients. This uses the full odd-action and tangent-derivation identities on the transported module. It does not assert that its nonemptiness or a quadratic-charge witness transfers automatically through (28); zero-rate kernel and cokernel can affect isolated classes.

Neither residual in (31) has a new evaluated target entropy. Nor is (31) identified with a separate reflected or canonical torsion channel in (3). The two presentations remain distinct, with the actual map (28) supplying the stated common-density interface.

## Remaining phase and density

The eleventh batch gives an evaluated fixed-phase result for the entire retained reflected-plus-deep-torsion sector, with a controlled complete complement, and new fixed-fraction coefficient removals at both unresolved densities. It also makes the saved derived-divisor mechanism applicable to an actual cokernel-cohomology module with controlled error.

The other scalar phases, and the signed coefficient extraction involving them, remain unestimated. The new results do not improve the complete benchmark upper cap or establish the original entropy at either target.

## Source and scope

* [fixed-phase-cokernel.md](fixed-phase-cokernel.md) proves the complete antipodal scalar-reference bound, legal polynomial extrapolation, and full reflected/torsion pressure.
* [growing-collision-torsion.md](growing-collision-torsion.md) proves the bounded-pole common-image norm, growing threshold, complete Gaussian estimate, and the two fixed-fraction constants.
* [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) supplies the original single-cokernel identity and canonical torsion/free decomposition.
* [nilpotent-derived-slice.md](nilpotent-derived-slice.md) supplies the ordinary-dimension estimate used for the actual transgression errors.
* [divisor-derived-component.md](divisor-derived-component.md) and [divisor-segment-asymptotic.md](divisor-segment-asymptotic.md) supply the full saved \(E\)-channel, both endpoints, and the internal zero-Euler component. Equations (26)–(31) prove the new module interface without claiming a new rate for its residuals.

No unchanged proof or certificate was rerun. All new statements retain the original four charges, physical signs, all derivative modes, and the stated scalar completions.
