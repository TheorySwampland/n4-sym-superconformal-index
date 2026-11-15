# Four-R source tested by a superghost descendant

A new ghost-sector test has a nonzero quadratic RR kernel. With the explicit normalization below, in string units $\alpha'=4$, $m=1$, the full-source round finite component is

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K_{\partial\phi,\partial\widetilde\phi}^{\Sigma}
=\frac{64\pi}{\sqrt2}.}
\tag{1}
\]

The test is not a physical unit RR state, and it is nonprimary. Equation (1) is a raw specified-section correlator, not yet a coefficient of the complete modified SFT source. Its local-section dependence is explicit below; the physical-RR external pairing conversion is not imported into this ghost component.

## Specified state and source

At the outgoing puncture use a superghost descendant on each chirality,

\[
D=c:\partial\phi e^{-\phi/2}:S_{\rm ground}e^{ip\cdot X},
\qquad
\widetilde D=\widetilde c:\bar\partial\widetilde\phi e^{-\widetilde\phi/2}:\widetilde S_{\rm ground}e^{ip\cdot X}.
\tag{2}
\]

The momentum is the same first-massive momentum as the incoming state. The total chiral weight of $D$ is zero, but it is not primary. The ground-spinor bispinor at the bra is fixed to

\[
-\frac14F,\qquad F=(C^\dagger i\Gamma^{01234})_+.
\tag{3}
\]

The factor $1/4$ normalizes only its sixteen-dimensional spinor coefficient; it does not declare a physical norm for the superghost descendant. The minus sign is the chosen analytic outgoing-polarization convention. The incoming physical BMP scalar uses the existing integer tensor $T_{M9}$ with coefficient $T_{M9}/(9\sqrt{128})$.

First take $F$ at each background puncture. This is called the unit-$\Gamma^0A$ convention below, with $A=\Gamma^{1234}$. The literal sum of the unit null sources has coefficient $\sqrt2F$ at each puncture, and doubles the kernel. That latter kernel is denoted $\mathcal K^\Sigma$, consistently with the previous full-source reduced notation. Reinstating the physical bispinor strength requires the corresponding stripped source coefficient; the two conventions are not different backgrounds.

All displayed numerical kernels are in $\alpha'=4,m=1$ and in the explicitly given vertex normalization. No additional factor $m^2$ or physical external-RR factor $1/4$ is assumed for this unphysical bra.

## Superghost factor and one-current matter block

Put the bra at infinity, the backgrounds at $1,z$, and the incoming massive ket at zero. All four R vertices have picture $(-1/2,-1/2)$, so no PCO is inserted.

The [superghost bra derivation](rr-superghost-descendant-bra.md) gives the correct factor for the local map $z_1=1/w$:

\[
\frac{\langle D(\infty)\cdots\rangle_{\rm ghost}}
{\langle G(\infty)\cdots\rangle_{\rm ghost}}
=-\frac{1+z}{2},
\qquad G=c e^{-\phi/2}S_{\rm ground}e^{ipX}.
\tag{4}
\]

It includes the nonprimary compensator $:\partial\phi e^{-\phi/2}:-3e^{-\phi/2}/(2z_1)$ before taking infinity. The closed factor is $|1+z|^2/4$.

At rest, the incoming massive vertex's transverse $i\partial X_N S$ term has no nonzero momentum contraction with the ground-state bra. The remaining incoming term is its one-current descendant. The four-spin/primary-superghost kernel is

\[
K(z)=K_A/z+K_B/(z-1),
\]

with the same two exact four-spin tensors as in [mixed-rr-external.md](mixed-rr-external.md). A ket current at zero acts by $-t_2-z^{-1}t_3$; its massive-vertex coefficient supplies the compensating minus sign. Thus only a single affine-current Ward action is needed on each chiral side. No two-current or prior physical four-point contraction is rerun.

After contraction of the two full Freund–Rubin spinor tensors, the specified ground bra and the incoming scalar, the base one-current kernel has matrix

\[
\boxed{N=\begin{pmatrix}-112&0&56\\0&-64&8\\56&8&-64\end{pmatrix}}
\tag{5}
\]

on $(z^{-1},z^{-2},(z-1)^{-1})$, with common factor $1/\sqrt2$ in the unit-source convention. Equation (4) then supplies the descendant kernel.

## Exact raw kernel

With $f=(1,z^{-1},z^{-2},(z-1)^{-1})^{\mathsf T}$, the unit-source result is

\[
\boxed{\mathcal K_{DD}^{0}(z,\bar z)
=\frac1{\sqrt2}f(z)^{\mathsf T}
\begin{pmatrix}
-16&-12&2&-4\\
-12&-44&-16&32\\
2&-16&-16&4\\
-4&32&4&-64
\end{pmatrix}f(\bar z).}
\tag{6}
\]

The full reduced sum kernel is $\mathcal K_{DD}^{\Sigma}=2\mathcal K_{DD}^{0}$. Its massive logarithmic residues are $-88/\sqrt2$ at zero and infinity, and its background-collision residue is $-128/\sqrt2$. Such signed residues are permitted for this unphysical test; no positivity assertion is made.

The same round three-disc integral as in the previous notes gives

\[
\int_{D_\epsilon}\mathcal K_{DD}^{\Sigma}d^2z
=-\frac{128\pi}{\sqrt2}\epsilon^{-2}
-\frac{1216\pi}{\sqrt2}\log(1/\epsilon)
+\frac{64\pi}{\sqrt2}+o(1),
\tag{7}
\]

where $d^2z=2\,d\Re z\,d\Im z$. The finite constant follows from the four mixed pole integrals through
$2\pi[-M_{03}-M_{30}+M_{23}+M_{32}]$, proving (1).

## Explicit local-section dependence

The full descendant has $L_1D=-3G/2$. Thus the actual local-coordinate factor acts as

\[
e^{-sL_1}D=D+\frac{3s}{2}G,
\tag{8}
\]

and replaces the chiral factor (4) by $[-(1+z)+3s]/2$. The holomorphic and antiholomorphic parameters must be kept separately; an SFT section can have $s=s(z,\bar z)$.

Define

\[
T_s=\begin{pmatrix}
-1/2&0&-1/2\\
(3s-1)/2&-1/2&0\\
0&(3s-1)/2&0\\
0&0&(3s-2)/2
\end{pmatrix}.
\tag{9}
\]

The exact raw section dependence is

\[
\boxed{\mathcal K^0_{s_L,s_R}(z,\bar z)
=\frac1{\sqrt2}f(z)^{\mathsf T}T_{s_L}N T_{s_R}^{\mathsf T}f(\bar z).}
\tag{10}
\]

When the section parameters vary with the modulus, they remain inside this integrand. Endpoint jets alone do not determine its finite integral.

For constant parameters only, the round finite part can be written explicitly:

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K^0_{s_L,s_R}
=\frac\pi{\sqrt2}\left[32-48(s_L+s_R)+72s_Ls_R\right].}
\tag{11}
\]

The full reduced sum doubles (11). For conjugate parameters, the bracket equals $72|s_L-2/3|^2$. This exhibits dependence on the chosen test representative; no special value is selected as a physical subtraction convention.

The lower-test kernels required by (8) are also fixed by (5). Let $E$ embed the three columns of (5) into rows $1,2,3$ of the four-component basis $f$, and let $T_0$ be (9) at zero. Then

\[
M_{GG}=ENE^{\mathsf T},\quad
M_{GD}=ENT_0^{\mathsf T},\quad
M_{DG}=T_0NE^{\mathsf T},\quad
M_{DD}=T_0NT_0^{\mathsf T}.
\tag{12}
\]

All have the same common $1/\sqrt2$. Their round finite matrix in the $(D,G)$ test labels is

\[
\frac{32\pi}{\sqrt2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
\tag{13}
\]

for the unit source. Equations (10)–(13) specify exactly which lower-state data must accompany a section change.

There is also a distinct excision effect for this new kernel. Its double-simple Laurent coefficient is $-16/\sqrt2$ at each massive endpoint in the unit convention. The already proved [puncture counterterm formula](nonlinear-puncture-counterterm.md) therefore gives $-64\pi\Re a_2/\sqrt2$ per endpoint for a fixed-density cutoff change $w=z+a_2z^2+\cdots$; the full reduced sum doubles it. This is separate from the change of external descendant representative in (8), and the two must not be conflated.

## Source status and reproduction

The calculation supplies a concrete nonzero component in the requested superghost test sector and all lower-state kernels needed for its local-coordinate transformation. A complete modified SFT source still requires its actual plumbing-compatible functions $s(z,\bar z)$, the associated local power/log subtraction and the full ghost-block pairing. The physical RR external normalization conversion is not assigned to this test by analogy. Equation (1) is therefore recorded as a raw round component only.

The new command `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-phi-ghost-four-point.py` completed with exit code zero. It builds only the one-ket-current tensors, retains the BPZ superghost factor, contracts the specified spinor coefficients using exact Gaussian-integer arithmetic, and writes [rr-phi-ghost-four-point.json](rr-phi-ghost-four-point.json). No earlier physical four-point calculation or Clifford verification was rerun. The separate [bra note](rr-superghost-descendant-bra.md) records the local-map derivation. No physical mass is asserted.
