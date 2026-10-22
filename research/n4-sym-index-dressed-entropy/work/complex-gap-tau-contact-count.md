# Holomorphic contact divisor of the actual Painlevé branch

Date: 2026-10-22. For the fixed marked all-nilpotent branch in [the actual Painlevé contact construction](complex-gap-actual-pvi-contact.md), the movable divisor can be classified completely. Every zero of \(\Sigma'\) is double, every pole of \(\Sigma\) is simple with a prescribed residue, and every canonical bundle jump is a simple zero of the isomonodromic tau function. Consequently

$$
\boxed{\mathcal F=\tau_{\mathrm{iso}}\sqrt{-\Sigma'}}
\tag{1}
$$

is holomorphic on the simply connected principal modulus domain. Its zeros are exactly the genuine opposite-pair contacts, all simple. It is nonzero at every canonical bundle jump. The sign of the square root and the nonzero constant multiplying \(\tau_{\mathrm{iso}}\) do not affect the divisor.

This gives an exact contour formula for the contact count without an unknown bundle-jump correction. It does not evaluate that count or exclude an additional contact. The derivation below awaits independent review.

## Fixed branch and global analytic input

Keep the precise peripheral marking and infinity-stem convention of the [contact construction](complex-gap-actual-pvi-contact.md). The finite monodromy matrices are

$$
M_0=\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},\qquad
M_1=\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix},\qquad
M_m=\begin{pmatrix}2&-\varepsilon\\\varepsilon&0\end{pmatrix},
\qquad M_\infty=M_1^{-1},
\tag{2}
$$

where \(\varepsilon=\pm1\) gives conjugate representatives. The representation is irreducible. All local canonical residue eigenvalues are zero, with nonzero nilpotent residue at each pole. No braid, integer exponent shift, or change of canonical extension is made in this note.

Let \(U\) be a simply connected marked modulus domain avoiding \(0,1,\infty\), for example

$$
\mathcal D=\mathbb C\setminus\bigl((-\infty,0]\cup[1,\infty)\bigr).
$$

Write \(\Theta\subset U\) for the locus where the nilpotent canonical extension is not holomorphically trivial. The standard Schlesinger–Malgrange theorem supplies meromorphic continuation of the Schlesinger solution and a holomorphic tau function whose zero locus is exactly \(\Theta\), with

$$
\frac{\tau_{\mathrm{iso}}'}{\tau_{\mathrm{iso}}}=\mathcal H,
\qquad
\mathcal H=\frac{\operatorname{tr}(A_mA_0)}m+
\frac{\operatorname{tr}(A_mA_1)}{m-1}.
\tag{3}
$$

Meromorphic continuation for the Schlesinger system with arbitrary residue spectra is discussed in [Katsnelson–Volok, §4, especially Remark 4.6](https://arxiv.org/pdf/math/0506328#page=36). The tau zero and nontrivial-bundle correspondence is recalled in [Bertola, §1–2](https://arxiv.org/pdf/0902.4716#page=2), whose general Riemann–Hilbert formulation also allows Jordan local exponents; see also the [corrigendum](https://arxiv.org/pdf/1601.04790). Here the deformation is the fixed Schlesinger, or isoprincipal, deformation. No assertion about an arbitrary resonant isomonodromic deformation is needed.

Set

$$
d=m(m-1),\qquad \Sigma=d\mathcal H.
$$

The matrix calculation in the contact construction gives the meromorphic identity

$$
\boxed{
(d\Sigma'')^2+
4\Sigma'(m\Sigma'-\Sigma)((m-1)\Sigma'-\Sigma)=0.
}
\tag{4}
$$

The actual solution is nonconstant: at each known negative-real boundary anchor its third derivative is nonzero. Equivalently, one such regular anchor already excludes the constant solutions of the squared scalar equation. Equation (4) is used only for this actual branch.

## Local zero

Let \(m_0\in U\) be a point where \(\Sigma\) is holomorphic and \(\Sigma'(m_0)=0\). Put \(z=m-m_0\), \(d_0=m_0(m_0-1)\ne0\).

First, \(\Sigma(m_0)\ne0\). Otherwise a first nonzero term \(\Sigma=c z^n+\cdots\), \(n\ge2\), would give order \(2n-4\) for \((d\Sigma'')^2\) and order \(3n-3\) for the other term in (4). These unequal orders cannot cancel. An identically zero germ is excluded by nonconstancy.

Now write \(\Sigma'=a z^k+\cdots\), \(a\ne0\), \(k\ge1\), and \(s=\Sigma(m_0)\ne0\). The two terms in (4) have orders \(2k-2\) and \(k\). Hence \(k=2\), and their leading coefficients give

$$
\boxed{
\Sigma'(m)=-\frac{s^2}{d_0^2}z^2+O(z^3).
}
\tag{5}
$$

In particular every ordinary zero of \(\Sigma'\) is exactly double. The canonical-extension and tau correspondence below shows that such a point lies outside \(\Theta\). The opposite-pair converse therefore applies and recovers the actual soft connection with

$$
h=-s\ne0.
\tag{6}
$$

## Local pole and canonical bundle jump

Suppose \(\Sigma=c z^{-p}+\cdots\), with \(p\ge1\). The leading orders of the two terms in (4) are \(-2p-4\) and \(-3p-3\). Since \(m_0(m_0-1)\ne0\), their coefficients cannot vanish independently. Equality of the orders forces \(p=1\). The leading coefficient equation is

$$
4d_0^2c^2-4d_0c^3=0,
$$

so \(c=d_0\). Thus every movable pole has the form

$$
\boxed{
\Sigma(m)=\frac{d_0}{z}+s_0+O(z),\qquad
\mathcal H(m)=\frac1z+O(1).
}
\tag{7}
$$

By (3), every zero of \(\tau_{\mathrm{iso}}\) is therefore simple. Conversely a zero of that tau function produces a pole of \(\mathcal H\), and hence of \(\Sigma\). The three loci coincide:

$$
\boxed{
\Theta=\{\tau_{\mathrm{iso}}=0\}
=\{\Sigma\text{ has a pole}\}.
}
\tag{8}
$$

In particular there is no bundle jump at which \(\Sigma\) remains finite. This removes the canonical-chart qualification from a finite zero of \(\Sigma'\): all such zeros are automatically ordinary points of the canonical trivial-bundle chart.

The possible nontrivial bundle type can also be identified directly. Since the determinant connection has trivial canonical extension, the rank-two bundle splits as \(\mathcal O(k)\oplus\mathcal O(-k)\), \(k\ge0\). For \(k>0\), the second fundamental form of the positive line is a section of

$$
\operatorname{Hom}(\mathcal O(k),\mathcal O(-k))
\otimes\Omega^1_{\mathbb P^1}(0+1+m+\infty)
\simeq\mathcal O(2-2k).
$$

It is nonzero by irreducibility, so \(k\le1\). Every point of \(\Theta\) therefore has bundle type \(\mathcal O(1)\oplus\mathcal O(-1)\). The unit residue in (7) further proves that the one-dimensional isomonodromic family meets the tau divisor with multiplicity one.

## Global square root

Equations (5) and (7) show that the meromorphic function \(-\Sigma'\) has only double zeros and double poles on \(U\). Since \(U\) is simply connected, it has a meromorphic square root

$$
q_{\mathrm{c}}^2=-\Sigma',
\tag{9}
$$

unique up to one global sign. The even local orders remove the apparent sign monodromy around its zeros and poles. The symbol \(q_{\mathrm{c}}\) is unrelated to the original endpoint modulus \(q\).

At a contact and at a bundle jump, respectively,

$$
q_{\mathrm{c}}(m)
=\pm\frac{s}{d_0}z+O(z^2),
\qquad
q_{\mathrm{c}}(m)
=\pm\frac{\sqrt{d_0}}z+O(z).
\tag{10}
$$

The second expansion has no constant term because differentiating the Laurent expansion of \(\Sigma\) produces no \(z^{-1}\) term. The square root of \(d_0\) in that local formula is just a choice of one of the two residues.

The square root is also natural in the rank-one residue description. Locally write \(A_m=u u^{\mathsf T}\Omega\), \(A_\infty=v v^{\mathsf T}\Omega\), where \(\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). Then

$$
-\Sigma'=\operatorname{tr}(A_mA_\infty)
=-\det(u,v)^2,
$$

so \(q_{\mathrm{c}}=\pm i\det(u,v)\). The divisor argument above establishes its continuation through points where a particular vector factorization or residue frame ceases to be convenient.

## Apparent-coordinate artifact

In the local infinity normalization \(A_\infty=-\eta E_{21}\), use the entries and quantities of the contact construction:

$$
A_0=\begin{pmatrix}a&b\\c&-a\end{pmatrix},\quad
A_1=\begin{pmatrix}\delta&e\\f&-\delta\end{pmatrix},\quad
D=mb+(m-1)e,\quad J=ae-\delta b.
$$

Here \(\eta\ne0\) is fixed, and the diagonal entry is denoted by \(\delta\) to distinguish it from \(d=m(m-1)\). Polynomial continuation of the nilpotence identities gives

$$
q_{\mathrm{c}}^2=\eta(b+e),\qquad
J^2=-be\,q_{\mathrm{c}}^2,\qquad
D'=b+e.
\tag{11}
$$

Thus, where \(beD\ne0\),

$$
\frac JD=q_{\mathrm{c}}\frac{\sqrt{-be}}D.
\tag{12}
$$

At a genuine contact, \(e=-b\), \(D=b\ne0\), and the last factor is a nonzero local unit, with value \(\pm1\). This recovers the simple contact coordinate \(J/D\) locally. Globally, however, \(J/D\) has additional zeros and poles even on a regular Fuchsian chart.

* If \(b=0\), nilpotence gives \(a=0\). Irreducibility forces \(e\ne0\), and nilpotence of \(A_m\) then gives \(c=\eta\), hence \(A_0=-A_\infty\) and \(A_m=-A_1\). At this point \(J=0\), \(D=(m-1)e\ne0\), and Schlesinger differentiation gives \(J'=-\eta e^2/m\ne0\). Therefore \(J/D\) has a simple zero at the apparent collision \(y=0\), while \(q_{\mathrm{c}}^2=\eta e\ne0\).
* If \(e=0\), the analogous calculation gives \(A_1=-A_\infty\), \(A_m=-A_0\), \(J'=\eta b^2/(m-1)\ne0\), and a simple zero of \(J/D\) at \(y=1\). Again \(q_{\mathrm{c}}\ne0\).
* If \(D=0\), irreducibility forces \(b,e\ne0\), and \(b+e=e/m\ne0\). Consequently \(D'\ne0\), \(J\ne0\), and \(J/D\) has a simple pole. The square root \(q_{\mathrm{c}}\) is regular and nonzero there.

Thus \(q_{\mathrm{c}}\) removes the false zeros at \(y=0,1\) and the false pole at \(D=0\). Its remaining poles are precisely the canonical bundle jumps.

## Holomorphic contact function

Define \(\mathcal F=\tau_{\mathrm{iso}}q_{\mathrm{c}}\). At a bundle jump,

$$
\tau_{\mathrm{iso}}(m)=\tau_{\mathrm{iso}}'(m_0)z+O(z^2),
\qquad
\mathcal F(m_0)=\pm\tau_{\mathrm{iso}}'(m_0)\sqrt{d_0}\ne0.
\tag{13}
$$

Hence \(\mathcal F\) extends holomorphically and nonvanishingly through every point of \(\Theta\). Away from \(\Theta\), the tau function is nonzero, so the simple zeros of \(\mathcal F\) are exactly the contacts of the actual branch. In divisor notation,

$$
\boxed{
\operatorname{div}(q_{\mathrm{c}})=\mathcal C-\Theta,
\qquad
\operatorname{div}(\tau_{\mathrm{iso}})=\Theta,
\qquad
\operatorname{div}(\mathcal F)=\mathcal C,
}
\tag{14}
$$

where both \(\mathcal C\) and \(\Theta\) are reduced divisors on \(U\).

Eliminating \(\Sigma\) gives a formula without a meromorphic square-root argument:

$$
\boxed{
\mathcal F^2
=d(\tau_{\mathrm{iso}}')^2
-d\tau_{\mathrm{iso}}\tau_{\mathrm{iso}}''
-d'\tau_{\mathrm{iso}}\tau_{\mathrm{iso}}'.
}
\tag{15}
$$

The holomorphic expression on the right has only double zeros and is nonzero on the canonical tau divisor. It determines \(\mathcal F\) up to sign on \(U\).

## Exact contact count and missing boundary datum

For a positively oriented contour \(\Gamma=\partial V\) bounding a relatively compact domain \(V\Subset U\), with no contact on \(\Gamma\), the number of contacts is

$$
\boxed{
N_{\mathcal C}(V)
=\frac1{2\pi i}\oint_\Gamma
\left(\frac{\Sigma}{m(m-1)}+
\frac{\Sigma''}{2\Sigma'}\right)\,dm.
}
\tag{16}
$$

Indeed, the integrand is \(\mathcal F'/\mathcal F\). At a contact it has residue \(+1\). At a bundle jump its two apparent residues are \(+1\) and \(-1\), so the singularity is removable. Thus even a bundle jump on the contour can be crossed using this removable continuation. One may equivalently use

$$
N_{\mathcal C}(V)
=N_\Theta(V)+\frac1{4\pi i}\oint_\Gamma
\frac{\Sigma''}{\Sigma'}\,dm,
\tag{17}
$$

when the separate terms are defined, but (16) avoids estimating the number of bundle jumps.

For the principal domain, the existing compact reduction guarantees that a relatively compact contour can enclose every interior contact. To turn (16) into an explicit integer, the missing datum is the boundary winding of the actual \(\mathcal F\), or equivalently the integral of the actual continued scalar expression in (16). This requires control of the fixed marked branch on an enclosing contour, including its chosen slit-lip continuations. The known negative-real boundary anchors must be excluded by indentations if such a contour is moved toward that boundary. Their local multiplicity is now known, but their existence alone does not determine the winding on the remaining contour pieces.

The transformed logarithmic derivative

$$
-\frac{\mathcal F'}{\mathcal F}
=-\frac{\Sigma}{m(m-1)}-\frac{\Sigma''}{2\Sigma'}
\tag{18}
$$

has residue \(-1\) at a real boundary contact and has no bundle-jump pole. It is therefore a concrete transformed quantity whose boundary-pole sign is compatible with a Pick representation. No positivity of its imaginary part, positive measure representation, or positive kernel follows from the divisor computation. Proving such a property would require additional information about this actual branch; it is not supplied by (4), (14), or the real boundary anchors. The result established here is the complete local divisor classification and the exact count formula (16), with the global boundary winding still unevaluated.
