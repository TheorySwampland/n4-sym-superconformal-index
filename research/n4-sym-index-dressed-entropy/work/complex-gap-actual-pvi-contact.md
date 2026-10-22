# Actual Painlevé contact criterion for the opposite residue pair

Date: 2026-10-22. The remaining integral monodromy problem has an exact local formulation in the nilpotent-infinity chart of Painlevé VI. The special soft connection is precisely the locus where the apparent-singularity coordinate meets the moving pole. The converse uses both opposite residue pairs and is stronger than identifying the scalar equation as a generic Heun equation.

At a candidate \(m_0\), the Painlevé coordinate satisfies

$$
\boxed{
y(m_0)=m_0,\qquad y'(m_0)=1,\qquad
h=-\frac12m_0(m_0-1)y''(m_0).
}
\tag{1}
$$

The actual integral tuple has an infinite pure-braid orbit, as proved in [the companion tuple note](complex-gap-actual-tuple-braid-orbit.md). Thus finite algebraic orbit classification does not turn this contact condition into a finite algebraic calculation. No additional interior target is excluded or constructed here. The precise remaining gap is stated below; the derivation awaits independent review.

## Actual connection and scalar equation

Use the fixed coordinate in which the poles are \(0,1,m,\infty\). The soft family is

$$
\frac{d\Phi}{dt}=A(t;m,h)\Phi,
\qquad
A(t;m,h)=\frac{E_{12}}{t(1-t)}
+\frac{hE_{21}}{t-m}.
\tag{2}
$$

Its residues are

$$
A_0=E_{12},\qquad A_1=-E_{12},\qquad
A_m=hE_{21},\qquad A_\infty=-hE_{21}.
\tag{3}
$$

Every residue eigenvalue is zero, and all four residues are nonzero when \(h\ne0\). The underlying logarithmic bundle is trivial. Eliminating the second component gives

$$
\bigl(t(1-t)Y'\bigr)'=\frac{h}{t-m}Y.
\tag{4}
$$

In the standard Heun scalar notation, its parameters are

$$
a=m,\qquad q=-h,\qquad
(\alpha,\beta,\gamma,\delta,\epsilon)=(0,1,1,1,0).
\tag{5}
$$

The scalar exponent differences are \(0,0,1,1\). They must not be substituted for the four matrix residue differences when choosing the Painlevé parameters: the latter are all zero. The scalar difference one at \(m\) is produced by cancellation of the numerator zero of \(A_{12}\) with its denominator factor \(t-m\), not by a semisimple matrix residue.

The remaining target can be represented by

$$
M_0=\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},
\quad
M_1=\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix},
\quad
M_m=\begin{pmatrix}2&-\varepsilon\\\varepsilon&0\end{pmatrix},
\qquad \varepsilon\in\{1,-1\}.
\tag{6}
$$

Here \(M_mM_1M_0=M_1\), so \(M_\infty=M_1^{-1}\). All local traces are \(+2\), all local matrices are nonidentity, and

$$
\operatorname{tr}(M_0M_1)=3,\qquad
\operatorname{tr}(M_0M_m)=3,\qquad
\operatorname{tr}(M_1M_m)=1.
\tag{7}
$$

The infinity stem here is the cyclically shifted one. The earlier literal relation \(D_{\rm old}C_{\rm old}B_{\rm old}A_{\rm old}=I\) becomes

$$
M_0M_mM_1M_\infty^{\rm old}=I,
\qquad M_\infty^{\rm old}=M_m^{-1}.
$$

Keeping the three finite matrices in (6) fixed, the finite boundary shift to \(M_mM_1M_0\) changes the infinity stem according to

$$
\boxed{
M_\infty^{\rm new}
=M_0^{-1}M_\infty^{\rm old}M_0
=M_1^{-1},
\qquad
M_mM_1M_0M_\infty^{\rm new}=I.
}
$$

The notation \(M_\infty\) in this note means \(M_\infty^{\rm new}\), not the old marked matrix \(A_{\rm old}\). The finite pair triple (7), the residue equations, and the sigma calculation are unchanged by this explicitly recorded stem transition.

The two signs in (6) are simultaneous \(SL_2(\mathbb C)\) conjugates. The representation is irreducible because \(M_0\) and \(M_1\) have distinct fixed lines.

## Isomonodromic chart

Fix the representation (6), including its peripheral marking. On any open set where its nilpotent canonical extension is trivial and admits a holomorphic Fuchsian realization, choose a constant gauge with

$$
A_\infty=-\eta E_{21},\qquad \eta\ne0.
\tag{8}
$$

The quantity \(\eta\) is held fixed under the deformation. It is a gauge normalization and is not the varying accessory parameter \(h\) of the soft slice.

Write

$$
A_0=\begin{pmatrix}a&b\\c&-a\end{pmatrix},
\qquad
A_1=\begin{pmatrix}d&e\\f&-d\end{pmatrix},
\qquad
A_m=\eta E_{21}-A_0-A_1.
\tag{9}
$$

Each residue remains nilpotent. Set

$$
D=mb+(m-1)e,\qquad
J=ae-db.
\tag{10}
$$

Since the upper-right residue sum vanishes, the upper-right entry of the connection is

$$
A_{12}(t)=
\frac{-Dt+mb}{t(t-1)(t-m)}
=-D\frac{t-y}{t(t-1)(t-m)},
\qquad
y=\frac{mb}{D},
\tag{11}
$$

on the chart \(D\ne0\). Away from \(y\in\{0,1,m\}\), the scalar equation has an apparent singularity at \(t=y\).

With the moving pole denoted by \(m\), the Schlesinger equations are

$$
A_0'=\frac{[A_m,A_0]}m,
\qquad
A_1'=\frac{[A_m,A_1]}{m-1},
\qquad
A_m'=-A_0'-A_1'.
\tag{12}
$$

The nilpotent-infinity case is included explicitly in Mazzocco's treatment of the resonant all-parabolic system; its reduced equation is \(PVI_{\mu=0}\), with parameters \((1/2,0,0,1/2)\). See [Mazzocco, §5, especially equations (5.15) and the discussion after (5.19)](https://arxiv.org/pdf/math/9901054#page=23). The direct elimination below fixes the coordinate and parameter convention needed here without relying on a diagonalizable residue at infinity.

## Direct Painlevé reduction

On the open set \(be\ne0\), nilpotence gives

$$
c=-\frac{a^2}{b},\qquad f=-\frac{d^2}{e},
\qquad
\boxed{J^2=-\eta be(b+e).}
\tag{13}
$$

The upper-right components of (12) give

$$
b'=\frac{2J}{m},\qquad
e'=-\frac{2J}{m-1},\qquad
D'=b+e.
\tag{14}
$$

Let \(d_m=m(m-1)\). Equations (10)–(14) imply

$$
\frac{D'}D=\frac{m-y}{d_m},
\qquad
y'=\frac{y(y-1)}{d_m}+\frac{2J}{D}.
\tag{15}
$$

Put

$$
v=y'-\frac{y(y-1)}{d_m}.
$$

Using \(b=yD/m\), \(e=(1-y)D/(m-1)\) in (13) gives

$$
\boxed{
D=-\frac{d_m^2v^2}
{4\eta y(y-1)(y-m)}.
}
\tag{16}
$$

Taking a logarithmic derivative of (16) and inserting (15) eliminates \(D,J\). The resulting equation is

$$
\begin{aligned}
y''={}&\frac12\left(
\frac1y+\frac1{y-1}+\frac1{y-m}
\right)(y')^2\\
&-\left(
\frac1m+\frac1{m-1}+\frac1{y-m}
\right)y'\\
&+\frac{y(y-1)(y-m)}{2m^2(m-1)^2}
\left(1+\frac{m(m-1)}{(y-m)^2}\right).
\end{aligned}
\tag{17}
$$

This is \(PVI(1/2,0,0,1/2)\). The derivation is valid on the ordinary chart; the original matrix equations provide its continuation through the collision \(y=m\). In particular that collision must be treated in the resolved matrix chart, rather than by inserting it into the singular expression (17).

## Opposite-pair converse

Suppose \(y(m_0)=m_0\), where \(m_0\notin\{0,1\}\), and the holomorphic Fuchsian realization is irreducible. Equation (11) gives \(e=-b\). Nilpotence of \(A_m\), whose upper-right entry then vanishes, forces its diagonal entries to vanish, so \(d=-a\).

One has \(b\ne0\): otherwise every residue is lower triangular, contradicting irreducibility. Nilpotence of \(A_0,A_1\) now gives

$$
c=-a^2/b,\qquad f=a^2/b,
$$

and therefore

$$
\boxed{A_1=-A_0,\qquad A_m=\eta E_{21}=-A_\infty.}
\tag{18}
$$

A constant lower-unipotent gauge, which preserves \(E_{21}\), sends \(A_0\) to \(bE_{12}\). A constant diagonal gauge then normalizes that coefficient to one. Its effect on \(A_m\) yields exactly (3), with

$$
\boxed{h=\eta b(m_0).}
\tag{19}
$$

Conversely, every soft connection (3) has \(D=1\), \(y=m\) in (11), after its infinity normalization. Thus, within the stated canonical trivial-bundle chart, diagonal contact is equivalent to the actual opposite-pair soft condition. No variable gauge, integer exponent shift, or apparent-pole insertion is used in this equivalence.

## Contact order and accessory recovery

Evaluate (12) at the normalized soft point \(m_0\). With \(H=\operatorname{diag}(1,-1)\),

$$
A_0'=-\frac h{m_0}H,\qquad
A_1'=\frac h{m_0-1}H,\qquad
A_m'=-\frac h{m_0(m_0-1)}H.
\tag{20}
$$

Hence \(b'=e'=0\), \(D'=0\), and \(y'=1\). Differentiating the upper-right equations once more gives

$$
b''=-\frac{2h}{m_0^2(m_0-1)},\qquad
e''=\frac{2h}{m_0(m_0-1)^2},\qquad D''=0.
\tag{21}
$$

Since \(y=mb/D\),

$$
\boxed{
y(m)-m=
-\frac{h}{m_0(m_0-1)}(m-m_0)^2
+O((m-m_0)^3).
}
\tag{22}
$$

This proves (1). As \(h\ne0\), the contact is exactly quadratic. The regularized coordinate

$$
\frac JD=\frac12\left(y'-\frac{y(y-1)}{m(m-1)}\right)
\tag{23}
$$

has a simple zero at the contact, with derivative

$$
\left(\frac JD\right)'_{m=m_0}
=-\frac h{m_0(m_0-1)}\ne0.
\tag{24}
$$

This avoids mistaking the double zero of \(y-m\) for a failure of local isolation. At the contact, the Schlesinger Hamiltonian expression also has the exact value

$$
\frac{\operatorname{tr}(A_0A_m)}m
+\frac{\operatorname{tr}(A_1A_m)}{m-1}
=-\frac h{m(m-1)}.
\tag{25}
$$

## Equivalent stationary condition

There is also a scalar accessory criterion that does not require selecting an apparent-coordinate chart. Define the Schlesinger Hamiltonian and its scaled form by

$$
\mathcal H(m)=
\frac{\operatorname{tr}(A_mA_0)}m
+\frac{\operatorname{tr}(A_mA_1)}{m-1},
\qquad
\Sigma(m)=m(m-1)\mathcal H(m).
\tag{26}
$$

On a regular local chart one may equivalently choose a nonvanishing local isomonodromic tau function by \(\tau'/\tau=\mathcal H\). This local definition does not assume that the same trivial-bundle chart extends through every point of the modulus domain.

Write

$$
X=\operatorname{tr}(A_mA_0),\quad
Y=\operatorname{tr}(A_mA_1),\quad
Z=\operatorname{tr}(A_m[A_0,A_1]).
$$

Schlesinger differentiation gives

$$
X'=\frac Z{m-1},\qquad Y'=-\frac Zm,
\qquad
\Sigma'=X+Y=-\operatorname{tr}(A_mA_\infty)
=\eta(A_m)_{12}.
\tag{27}
$$

The last equality uses \(A_\infty=-\eta E_{21}\) and \(A_m^2=0\). Thus, at an irreducible point of the canonical trivial-bundle chart, the argument proving (18) gives

$$
\boxed{
\Sigma'(m_0)=0
\quad\Longleftrightarrow\quad
y(m_0)=m_0
\quad\Longleftrightarrow\quad
\text{the connection has the opposite-pair soft form}.
}
\tag{28}
$$

At such a point, \(X=h\), \(Y=-h\), so

$$
\boxed{h=-\Sigma(m_0).}
\tag{29}
$$

The stationary point has the fixed local order

$$
\Sigma''(m_0)=0,\qquad
\Sigma'''(m_0)
=-\frac{2h^2}{m_0^2(m_0-1)^2}\ne0.
\tag{30}
$$

Indeed, (27) and (21) give these identities directly. Therefore the zero of \(\Sigma'\) is double, while the regularized contact (23) is simple.

The same trace variables give a closed sigma equation. Nilpotence of the three finite residues and their sum implies

$$
\operatorname{tr}(A_0A_1)=-X-Y=-\Sigma',
\qquad Z^2=4XY\Sigma'.
$$

Using \(m(m-1)\Sigma''=Z\),
\(X=m\Sigma'-\Sigma\), and
\(Y=\Sigma-(m-1)\Sigma'\), one obtains

$$
\boxed{
\bigl[m(m-1)\Sigma''\bigr]^2
+4\Sigma'\bigl(m\Sigma'-\Sigma\bigr)
\bigl((m-1)\Sigma'-\Sigma\bigr)=0.
}
\tag{31}
$$

This equation and the monodromy tuple specify another exact formulation of the remaining stationary-point problem. The equation alone does not choose the required isomonodromic branch.

## What the integral tuple does and does not determine

The actual tuple (6) is not in a finite character orbit. The companion proof exhibits a pure twist whose pair trace is

$$
2+F_{2k-2}^{\,2},\qquad k=1,2,\ldots,
\tag{32}
$$

where \(F_j\) is the Fibonacci sequence. These traces are unbounded. The resonant isomonodromy classification therefore excludes an algebraic Painlevé branch for this tuple; its nonidentity infinity monodromy and irreducibility exclude the exceptional commuting family. This concerns the actual all-parabolic branch, not a provisional tuple with different local traces, and does not identify any moment quantity with a Painlevé solution.

The matrix residue sector is the integer \(\mu=0\) sector of (17), so the Picard or Chazy formulas for the other exponent sector cannot be applied merely because the monodromy matrices have integer entries. An integral projective monodromy group also supplies no half-plane-valued developing map. Neither shortcut determines the contacts in (22).

The remaining problem is now precise: reconstruct the marked isomonodromic branch with (6), track its nilpotent canonical extension, and determine whether its regularized diagonal-contact divisor, equivalently \(\Sigma'=0\), meets the principal modulus domain. The reconstruction must stay in the canonical trivial-bundle chart at a proposed contact; a Painlevé coordinate or tau expression by itself does not verify that requirement across a bundle-jumping divisor. Within that chart, (18)–(24) and (28)–(30) recover the actual soft connection and its accessory parameter completely.

The preceding collision and compactness results make the interior candidate set finite, but they do not count these contacts. The infinite braid orbit and nonalgebraicity result do not imply that this finite set is empty. No further exclusion follows from the exact Painlevé reformulation established here.
