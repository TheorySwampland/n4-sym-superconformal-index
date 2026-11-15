# Physical flux transport and its polar frame

A pure on-shell sphere boost does not rotate the extremal first-order Clifford state. The actual constant-five-form coefficient in the canonically normalized massive supercharge frame transforms by a **congruence**,

\[
\boxed{M(\eta)=S(\eta)^{\mathsf T}A S(\eta)
=Ae^{\eta\gamma_s},\qquad
\operatorname{polar}M(\eta)=A,}
\tag{1}
\]

where $A=\gamma_1\gamma_2\gamma_3\gamma_4$, $s$ is a sphere direction, and $S=e^{\eta\gamma_s/2}$. The inverse-boost convention replaces $\eta$ by $-\eta$ and gives the same constant polar factor. This fixes the physical on-shell sphere transport; an additional unknown internal polar-frame derivative is not needed there.

The result does not identify the full raw SFT off-shell field completion or its local scalar action. In particular, it does not replace the separately specified radial off-shell continuation and its nontrivial $B(x)$ angle.

## Actual supercharge coefficient

The [constant-flux compression](constant-flux-level-bound.md) gives the projected physical vertex

\[
P_nV_FP_n=t_F^{ab}P_nQ_{L,a}Q_{R,b}P_n.
\tag{2}
\]

Both charges have the same Majorana–Weyl chirality in type IIB. At a massive rest momentum their real positive super-Poincaré metric can be put in the form

\[
\{Q_{L,a},Q_{L,b}\}=\{Q_{R,a},Q_{R,b}\}=2m\delta_{ab},
\qquad \{Q_L,Q_R\}=0.
\tag{3}
\]

The charge-conjugation matrix in the RR bispinor and the rest spinor metric are absorbed together in this orthonormal identification. The fixed Freund–Rubin coefficient is then proportional to $A$, up to the already retained overall source phase. It is not necessary to discard a charge-conjugation factor or pretend that a Lorentz boost is orthogonal in this metric.

For a physical momentum with $p_s=m\sinh\eta$ and $p^0=m\cosh\eta$, choose the convention

\[
G(p)=p^0\mathbf1+p_s\gamma_s
=m e^{\eta\gamma_s}=mSS^{\mathsf T}.
\tag{4}
\]

The opposite sign convention for the spatial term simply uses $S^{-1}$. The real $SO(9)$ Clifford matrices may be chosen symmetric, so $S$ is the positive square root of $G(p)/m$. Both left and right supercharges are canonically normalized by the same transformation,

\[
Q_L=\sqrt m\,S q_L,
\qquad Q_R=\sqrt m\,S q_R,
\qquad \{q_{L,a},q_{L,b}\}=\{q_{R,a},q_{R,b}\}=2\delta_{ab}.
\tag{5}
\]

The source tensor is held fixed in the spacetime frame while the external momentum is varied. Substituting (5) into (2) gives $m q_L^{\mathsf T}(S^{\mathsf T}AS)q_R$. This proves the congruence in (1). A similarity transformation with one inverse would transform one of the two covariant charge indices contragrediently and would not normalize the physical type-IIB bilinear in (2).

Equivalently, start with an arbitrary rest spinor metric $G_*$ and a matrix $B$ with $G_*=BB^{\mathsf T}$. The coefficient in the orthonormal charge basis is $B^{\mathsf T}t_FB=A$. Its momentum-dependent factorization is $BS$, and the coefficient becomes $S^{\mathsf T}AS$. This makes the index and charge-metric bookkeeping independent of a special gamma representation.

The rotationless Lorentz transport of the physical massive Hilbert space realizes (5), up to a common little-group orthogonal change of basis. On a single boost ray that change can be fixed to the identity. Boosting the background simultaneously would instead compensate the two spinor transformations; that is a different comparison from varying momentum in the fixed source.

## Exact polar factor

The Clifford algebra gives

\[
A^{\mathsf T}=A,\qquad A^2=1,
\qquad
\{A,\gamma_a\}=0\ (a=1,\ldots,4),
\qquad
[A,\gamma_s]=0\ (s=5,\ldots,9).
\tag{6}
\]

For an AdS boost, $S^{\mathsf T}AS=A$. For a sphere boost,

\[
M=A H,\qquad H=e^{\eta\gamma_s}>0,
\qquad M^{\mathsf T}M=H^2.
\tag{7}
\]

The positive factor has eigenvalues $e^\eta,e^{-\eta}$, each eightfold, because $\gamma_s^2=1$ and $\operatorname{tr}\gamma_s=0$. Thus

\[
M(M^{\mathsf T}M)^{-1/2}=AHH^{-1}=A.
\tag{8}
\]

Every derivative of this orthogonal polar factor along the sphere boost ray vanishes exactly. This conclusion follows from positivity and commutation, not from a truncation at zero momentum.

## Extremal Clifford state

Rotate the right canonical charges by $A$. The Hermitian flux bilinear becomes a positive-weight sum of commuting left-right Majorana pairs. After diagonalizing $H$ by one common real orthogonal rotation, its coefficients are $e^\eta$ and $e^{-\eta}$. All coefficients remain positive at every finite real rapidity.

The minimum and maximum are therefore the same joint Clifford states with all pair eigenvalues equal, for every $\eta$. Equivalently, the annihilation operators formed from $q_L\mp iAq_R$ have the same vacuum or fully occupied state. The common orthogonal diagonalization of $H$ changes the basis of these annihilation operators but not their joint kernel. The stripped extreme magnitudes are

\[
\operatorname{tr}H=16\cosh\eta.
\tag{9}
\]

At the first massive level each chiral physical space has $44+84$ bosons and $128$ fermions, hence dimension $256$. The closed space has dimension $256^2=2^{16}$ and is one irreducible module of the thirty-two real massive supercharges. There is consequently no multiplicity-space ambiguity for its two extreme states. The already calculated unique rest bright states $(B\pm R)/\sqrt2$ realize them, with the source phase determining which sign labels the upper or lower branch. Their normalized internal Clifford states are unchanged by the sphere boost in the canonical charge frame.

This argument concerns the complete physical level, not merely a projection onto the fifteen product-invariant scalar components. Those smaller invariant components are not separately preserved once a particular sphere momentum is selected, but the full-module extremal statement still applies.

## Physical polarization and radial continuation

For a pure sphere boost the AdS projection of the momentum is purely timelike. The physical four-direction reflection therefore remains reflection of the same four AdS spatial axes. It commutes with the sphere boost, giving

\[
R_{\rm little}(p)=R_{\rm little}(0).
\tag{10}
\]

Thus the canonical charge conclusion is compatible with the explicit massive polarization construction. The spacetime tensor and spinor wavefunctions still undergo their ordinary Lorentz transport, and their associated frame derivatives remain part of the background operator. Equation (8) states that no *additional* momentum-dependent internal polar rotation of the extreme flux state is required along this ray.

The distinction from the radial off-shell family is essential. Along (4), $q=-p^2=m^2$ is fixed. The earlier family varies the rest energy at zero spatial momentum and therefore varies $q$; its canonical SFT cubic components scale as $x^{-1}$ and $x$ and rotate $B(x)$. The physical BRST-cohomology compression (2) and the massive Clifford representation do not determine such an off-shell extension. Consequently the constant on-shell polar factor neither contradicts nor replaces that radial calculation.

## Reproduction and remaining dictionary

The exact script [flux-polar-frame.py](flux-polar-frame.py) constructs real symmetric $16\times16$ $SO(9)$ gamma matrices, checks the Clifford algebra, and evaluates both boost congruences and the polar identity. Its sphere result is $M=A\exp(\eta\gamma_s)$ with constant orthogonal factor $A$. It uses no known Konishi dimension or curvature mass.

The on-shell sphere flux frame is therefore fixed, while the radial extension is already specified in the accompanying image-frame calculation. The remaining local-action problem is reconstruction of the full second-order BRST fluctuation, including the ghost and superconformal-descendant metric outputs and the compatible RR picture image, as the shifted scalar vertex in CCY equation (2.33). The picture-changing/1PI slice and finite field dictionary must describe that same completed fluctuation. A finite rest scalar subtotal cannot be promoted to a physical mass merely by combining it with (8). Conversely, the sphere polar frame should no longer be listed as an unspecified physical rotation that could supply an arbitrary finite correction.
