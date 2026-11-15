# Current modular remainder after image subtraction

The first unprotected scalar gives an explicit local continuation test after removing the current identity pole. Free-field matching fixes the leading Konishi thermal coefficient of the specified normalized current. Current conservation then makes its traced coefficient start one order later in coupling; its null-coordinate monodromy starts at order \(\lambda^2\).

Finite local OPE subtraction can make a radial image remainder bounded, or arbitrarily finitely differentiable, under the finite-\(N\) radial norm hypothesis. It does not necessarily make that remainder holomorphic at the image. The crossed endpoint of the complete reconstruction is governed by twist rather than dimension. In particular, the highest-spin Konishi output in the actual local supersymmetry Ward projection retains the bottom's twist, despite the two-dimension improvement in ordinary high-frequency degree.

The computed coefficient is a weak-coupling result. It neither establishes a surviving coefficient on the strong-coupling tail nor obstructs the target corridor, which avoids the ordinary image itself.

## Actual Konishi bottom coefficient

Use the canonical conventions of [the protected current calculation](current-protected-exchange.md), with \(d_A=N^2-1\), three complex scalars \(Z_i^a\), and

\[
\mathcal K_{\rm can}=\sum_{i,a}|Z_i^a|^2,
\qquad
C_J=\frac{3d_A}{8\pi^4}.
\tag{1}
\]

The chosen generator gives scalar charges \((t_1,t_2,t_3)=(1/2,-1/2,0)\). Let \(D_0(x)=1/(4\pi^2x^2)\). For one complex scalar the exact free Wick contraction is

\[
\langle j_{S\mu}(x)j_{S\nu}(0)\rangle
=2\bigl(\partial_\mu D\,\partial_\nu D
-D\,\partial_\mu\partial_\nu D\bigr).
\tag{2}
\]

At short Euclidean separation, \(D_\beta=D_0+I_B+O(T^4x^2)\), where \(I_B=T^2/12\). The term linear in \(I_B\) is

\[
\frac{I_B}{\pi^2}
\frac{\delta_{\mu\nu}-4x_\mu x_\nu/x^2}{(x^2)^2}.
\tag{3}
\]

The singlet projection of the scalar bilinear is

\[
\sum_{i,a}t_i^2|Z_i^a|^2
\longmapsto\frac16\mathcal K_{\rm can}.
\tag{4}
\]

There is no dimension-two fermion bilinear contribution. Equations (1)–(4) give the vacuum-normalized scalar-current coefficient and the free thermal mean

\[
\boxed{
a_{K,\rm can}^{(0)}=\frac{4\pi^2}{9d_A},
\qquad
\langle\mathcal K_{\rm can}\rangle_0
=3d_AI_B=\frac{d_A}{4}T^2.}
\tag{5}
\]

Their product is independent of the normalization chosen for the exchanged operator. Write it, at a renormalization scale of order \(T\), as

\[
\boxed{A_K(\lambda)=\frac{\pi^2}{9}+O(\sqrt\lambda).}
\tag{6}
\]

The error allows the thermal scalar screening correction; the vacuum Wilson coefficient itself has ordinary perturbative corrections. With \(C_K=3d_A/(16\pi^4)\), the equivalent free unit-normalized coefficients are

\[
a_{\widehat K}^{(0)}=\frac1{3\sqrt{3d_A}},
\qquad
b_{\widehat K}^{(0)}=\pi^2\sqrt{\frac{d_A}{3}}.
\tag{7}
\]

The unique engineering-dimension-two singlet fixes the leading Konishi identification. These formulas concern a matched local operator and an ordinary thermal mean; they do not use a supersymmetric thermal state or a coupling derivative of the pressure.

## Exact scalar tensor and traced suppression

For a scalar singlet of exact dimension \(\Delta\neq3\), current conservation fixes the homogeneous one-point contribution to

\[
G_{\mu\nu}^{\Delta}(x)
=A_\Delta\beta^{-\Delta}
(x^2)^{(\Delta-6)/2}
\left[\delta_{\mu\nu}
-\frac{6-\Delta}{3-\Delta}\frac{x_\mu x_\nu}{x^2}\right],
\tag{8}
\]

in the coefficient convention of [current OPE](current-ope.md). The singular basis at \(\Delta=3\) must be replaced before taking that limit. For Konishi, \(\Delta_K=2+\gamma_K\), where

\[
\gamma_K=\frac{3\lambda}{4\pi^2}+O(\lambda^2).
\tag{9}
\]

This is the same convention used in [the thermal descendant normalization](konishi-thermal-leading.md) and its cited Konishi renormalization analysis.

At purely temporal separation \(\delta\), the spatial component has

\[
G_{11}^{K}(\delta)
=A_K\beta^{-\Delta_K}\delta^{-4+\gamma_K}.
\tag{10}
\]

The Euclidean trace, however, has coefficient

\[
\begin{aligned}
T_K
&=\left[4-\frac{6-\Delta_K}{3-\Delta_K}\right]A_K\\
&=\frac{3(2-\Delta_K)}{3-\Delta_K}A_K
=-\frac{3\gamma_K}{1-\gamma_K}A_K.
\end{aligned}
\]

Consequently,

\[
\boxed{T_K=-\frac{\lambda}{4}+O(\lambda^{3/2}).}
\tag{11}
\]

The free scalar contribution cancels in the trace; the interacting projection does not. This extra anomalous-dimension factor must be retained when applying the trace reconstruction to this sector.

## Local monodromy with its coefficient

A full radial winding \(\delta\mapsto e^{2\pi i}\delta\) gives

\[
(\mathsf M-1)G_{11}^{K}
=(e^{2\pi i\gamma_K}-1)
A_K\beta^{-\Delta_K}\delta^{-4+\gamma_K}.
\tag{12}
\]

Expanding first in weak coupling at fixed nonzero \(\delta/\beta\),

\[
\boxed{
(\mathsf M-1)G_{11}^{K}
=\frac{i\pi\lambda}{6}\beta^{-2}\delta^{-4}
+O(\lambda^{3/2})\,\beta^{-2}\delta^{-4},}
\tag{13}
\]

where the fixed-coordinate error can contain the higher-order anomalous-dimension logarithms. Equation (12), rather than an expansion in \(\lambda\log(\delta/\beta)\), is the appropriate form when approaching the image at fixed coupling.

The null-coordinate winding used in inversion is different. For the traced scalar sector,

\[
g_{\rm tr}^{K}(z,\bar z)
=T_K\beta^{-\Delta_K}(z\bar z)^{-2+\gamma_K/2},
\]

and \(\bar z\mapsto e^{2\pi i}\bar z\), with \(z\) fixed, gives

\[
(\mathsf M_{\bar z}-1)g_{\rm tr}^{K}
=(e^{i\pi\gamma_K}-1)
T_K\beta^{-\Delta_K}(z\bar z)^{-2+\gamma_K/2}.
\tag{14}
\]

Its leading weak-coupling coefficient is therefore

\[
\boxed{
(\mathsf M_{\bar z}-1)g_{\rm tr}^{K}
=-\frac{3i\lambda^2}{16\pi}\,
\beta^{-2}(z\bar z)^{-2}
+O(\lambda^{5/2})\,\beta^{-2}(z\bar z)^{-2}.}
\tag{15}
\]

The trace's full radial winding has twice this leading coefficient. The protected identity and stress terms have integer local powers, so subtracting their complete local contributions does not remove (12) or (14). A subtraction of the Konishi sector itself can remove them.

These are perturbative coefficients of an actual current-channel contribution. They exclude a symmetry argument that makes this coefficient identically zero. They do not prove its nonzero exact value at every finite coupling. In particular, the weak limit used to derive them lies outside the target's \(\lambda\geq1\) strong-tail quantifier.

## Image remainder along vacuum modular flow

Use the exact central vacuum-ball flow in [thermal Regge transport](thermal-regge-transport.md), with ball radius \(a\):

\[
\mathcal F_a(-i\alpha)
=\cos^{-6}(\pi\alpha)G_\beta(a\tan\pi\alpha),
\qquad
\alpha_* =\pi^{-1}\arctan(\beta/a).
\]

For \(d=\alpha_*-\alpha\downarrow0\), the local distance to the image is

\[
\delta=\beta-a\tan\pi\alpha
=\frac{\pi(a^2+\beta^2)}a\,d+O(d^2).
\]

Any term (10) or its scalar analogue therefore contributes

\[
\boxed{
\mathcal F_{a,\Delta}(-i\alpha)
\sim
A_\Delta\beta^{-\Delta}
\frac{\pi^{\Delta-6}(a^2+\beta^2)^{\Delta-3}}{a^\Delta}
d^{\Delta-6}.}
\tag{16}
\]

For the identity this reproduces the known sixth-order pole. For the weak-coupling Konishi bottom, removing that pole leaves a \(d^{-4+\gamma_K}\) contribution. Its leading free matching coefficient is \([9\pi^2\beta^2a^2(a^2+\beta^2)]^{-1}\). The nonzero Jacobian of the modular coordinate map leaves its local monodromy multiplier unchanged.

At strong coupling the known spectral growth \(\Delta_K=2\lambda^{1/4}+O(1)\) makes any surviving scalar Konishi term bounded at this local image once \(\Delta_K>6\). A noninteger power can still be nonholomorphic there. The coefficient on that strong tail has not been determined by (6), and the bounded branch point at an ordinary image would in any case be different from a singularity on the target corridor.

## What finite local subtraction can accomplish

There is a finite-\(N\) local remainder theorem under the radial-normalizability hypothesis used in [radial monodromy](radial-monodromy.md). Let \(D\) be the self-adjoint radial dilatation operator, let the thermal exterior define a bounded radial functional \(B\), and choose a fixed separated current-pair state \(\psi_{r_0}\) at radius \(r_0\). Local scaling gives the fused state at smaller complex radius \(\delta\) as

\[
\psi_\delta=(\delta/r_0)^{D-6}\psi_{r_0}.
\]

After subtracting every state below a dimension cutoff \(D_0\), write

\[
\mathcal R_{D_0}(\delta)
=B\!\left[P_{D\geq D_0}(\delta/r_0)^{D-6}\psi_{r_0}\right].
\]

For \(|\delta|<r_0\), the spectral theorem gives

\[
\boxed{
|\mathcal R_{D_0}(\delta)|
\leq\|B\|\,\|\psi_{r_0}\|
\left|\frac{\delta}{r_0}\right|^{D_0-6}.}
\tag{17}
\]

The phase \(e^{i\arg\delta D}\) is unitary, so the same bound holds after every fixed local radial winding. Cauchy estimates on disks of radius proportional to \(|\delta|\) give derivative bounds of order \(|\delta|^{D_0-6-m}\). At fixed finite \(N\), a discrete sphere spectrum with finite multiplicity below \(D_0\) makes this a finite dimension subtraction. The norm in (17), its local realization, and any planar uniformity are extra hypotheses; the problem assumes none of them for an unintegrated local trace.

Thus a cutoff \(D_0>6\) gives a bounded local remainder, \(D_0>5\) gives absolute integrability along a radial path, and a sufficiently larger cutoff gives any prescribed finite derivative regularity. Through the nonsingular coordinate map used in (16), the same conclusions hold locally at the modular image point.

Holomorphy is a stricter requirement. If the first remaining combined projected coefficient has noninteger dimension \(\Delta_*\), its monodromy has leading term

\[
(e^{2\pi i\Delta_*}-1)c_*\delta^{\Delta_*-6}.
\tag{18}
\]

For \(c_*\neq0\), this is nonzero even when \(\Delta_*>6\) and the remainder tends to zero. Integer-dimension logarithmic terms have the analogous nontrivial logarithmic monodromy. If infinitely many such projected coefficients survive, no finite dimension subtraction removes them all. The present calculations do not establish that full nonvanishing statement for the exact current at any fixed strong coupling.

A source-specific exponential modular spectral norm has the same limitation. If a representation \(\mathcal R(s)=\int e^{-i\omega s}d\nu(\omega)\) had \(\int e^{(\alpha_*+\eta)|\omega|}d|\nu|<\infty\) for some \(\eta>0\), it would be holomorphic through the image at \(s=-i\alpha_*\). A nonzero remaining branch of the form (18) excludes that stronger norm. This argument does not assume that the vacuum-modular spectral measure in a thermal state is positive; generally it is not. Boundedness after finite subtraction therefore does not by itself provide an enlarged absolute exponential spectral margin.

## Null endpoint and the surviving SUSY tensor channel

The radial dimension criterion is not the criterion for the reconstruction's crossed endpoint. At fixed nonzero \(z\), a traced spin-\(J\) primary of twist \(\tau=\Delta-J\) has leading angular behavior

\[
g_{\Delta,J}(z,\bar z)
\sim c_{\Delta,J}z^J(z\bar z)^{(\tau-6)/2}.
\tag{19}
\]

The fixed-product derivative used by the angular projector is \(\partial_z-(\bar z/z)\partial_{\bar z}\). It acts on the projected positive Laurent part of \((z-\bar z)g\), whose leading term is proportional to \(z^{J+1}(z\bar z)^{(\tau-6)/2}\); differentiation multiplies it by \((J+1)/z\) and does not improve the null power, including at \(J=0\). Absolute endpoint integrability in \(d\bar z\) needs

\[
\boxed{\tau>4,}
\tag{20}
\]

with lightcone-supported and resonant terms handled separately. The additional corner condition remains the \(\alpha+\gamma<2\) bound derived in [thermal Regge transport](thermal-regge-transport.md). A large dimension cutoff does not establish either condition when spin also grows.

The actual Konishi outputs of the local supersymmetry Ward projection illustrate the distinction:

| Component | Dimension | Spin | Twist | Generic null power |
| --- | --- | --- | --- | --- |
| Bottom \(K\) | \(2+\gamma_K\) | 0 | \(2+\gamma_K\) | \(\bar z^{-2+\gamma_K/2}\) |
| Scalar \(\mathcal S_K\) | \(4+\gamma_K\) | 0 | \(4+\gamma_K\) | \(\bar z^{-1+\gamma_K/2}\) |
| Tensor \(\mathcal T^K\) | \(4+\gamma_K\) | 2 | \(2+\gamma_K\) | \(\bar z^{-2+\gamma_K/2}\) |

The scalar descendant is integrable in this test for \(\gamma_K>0\). The spin-two output retains the bottom's twist. Its presence in the selected local Ward projection and its nonzero free thermal mean are already established:

\[
\mathcal T^K\longrightarrow T_S+\tfrac12T_F-T_V,
\qquad
\langle\mathcal T^K_{00}\rangle_0
=\frac{\pi^2d_A}{4}T^4.
\tag{21}
\]

See [the selected Konishi projection](konishi-current-projection.md). Its scalar partner also has a computed nonzero leading thermal mean in [the thermal Konishi calculation](konishi-thermal-leading.md). These statements concern the actual auxiliary Ward channel. They do not identify its Wilson tensor with that of the ordinary current trace without the complete Ward relation, and they do not prove an all-coupling nonzero coefficient.

More generally, the first allowed Ward output from a long superprimary can increase both dimension and spin by two. Its twist is then unchanged. Thus the established two-power improvement in ordinary fixed-direction high-frequency degree does not give a universal improvement of the continued lightcone endpoint. Supersymmetry has not removed the tensor channel responsible for this distinction.

## Consequence for continuation

There is now an explicit actual-current noninteger coefficient and monodromy after identity subtraction, with the traced suppression kept correctly. There is also a local finite-subtraction bound under a stated radial norm hypothesis. These settle two narrower questions: ordinary image subtraction can improve local boundedness, and boundedness need not restore the analytic strip required by a modular chaos argument.

For the target, the decisive unresolved estimate is still a complete transported-branch norm with twist and corner control. A finite number of individual radial OPE terms cannot be assumed to control an infinite low-twist spin sector. Conversely, failure of a particular absolute endpoint bound does not prove a genuine bounce singularity. The selected corridor avoids the image examined here, and the weak-coupling coefficient supplies no verdict for the whole large-finite-coupling tail. The proposition remains undecided; the new derivations have not received a separately commissioned independent review.
