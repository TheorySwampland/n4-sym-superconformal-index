# Star cloud completion

Date: 2026-10-20. A local completion of the six-slot star removes its apparent return–core intersection. The required completion includes both positive-auxiliary root assignments and the outgoing poles of the negative auxiliary. The full source is retained throughout. Two outgoing captures vanish by the scalar wheel, so the completed current is a regular two-auxiliary period minus a single outgoing-capture period. The latter has two simple return denominators with one common shift, the original double leaf zero, and only one color divided difference. A trace-preserving integration by parts bounds this packet and all six faces of a guarded endpoint box by one logarithm. Three faces are physical endpoints and three are artificial cuts; none is omitted.

The assertion is local to a complete pole patch with the contour and nonreturn guards stated below. It does not assert that every clipped component of the global sector has this pole patch or its common coefficient. The deduction awaits independent review.

The exact designated-attachment calculation, its nonzero skew residue, and the twelve-term attachment cancellation are in [double-scalar-three-axis-star.md](double-scalar-three-axis-star.md). The designated eight-color packet alone does not have the estimate proved here.

## Complete local period

Use the physical rational kernel

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z}.
\tag{1}
$$

The original root labels are \(v,w,r\). There are three auxiliary labels: a negative auxiliary \(q\) and two positive auxiliaries \(x_1,x_2\). Let

$$
\mathcal D(v,w,r,q,x_1,x_2)
=\prod_{\{a,a'\}\subset\{v,w,r,q,x_1,x_2\}}Q(a/a')\,
F_N(v,w,r,q,x_1,x_2;\mathcal X).
\tag{2}
$$

The symmetric insertion \(F_N=e^{R_N}B_N\) and its spectator interactions remain unchanged. The product is over unordered labeled pairs; the symmetry \(Q(z)=Q(z^{-1})\) removes an ordering choice. The original-root Fourier phase involves \(v,w,r\) only. There is no trace over the auxiliary labels.

First take the inverse residue

$$
q=w/b,\qquad b\in\{t,u\}.
\tag{3}
$$

Its scalar residue is \(-R_b\). At fixed generic \(b\), the two positive variables have the first-layer root nodes

$$
\mathcal R=\{tv,uv,tr,ur\}
\tag{4}
$$

and the outgoing nodes

$$
\mathcal O=\{q/t,q/u\}.
\tag{5}
$$

Choose one closed positive-phase contour \(\Gamma\) enclosing both (4) and (5). It must exclude every other scalar pole of the integrand, including the other images of \(v,w,r,q\), and all pair images of the positive patch. Assume its boundary has a fixed clearance \(\rho>0\) throughout the local original-root chart and a small scalar-parameter neighborhood. The patch can be chosen smaller than the nonreturn separations; in the physical cubic-return chart these separations may be of order \(\beta\). Constants below may depend on that clearance and on the fixed physical regulators.

There is a separate guard on the explicit original-root factors after (3). For example, \(Q(v/w)Q(bv/w)\), at \(b=t\), can have a mixed divisor \(v/w=u/t\). A boundary clearance for \(\Gamma\) does not remove that divisor. The endpoint chart below keeps \(v,r\) near the upper endpoint and \(w\) near the lower endpoint, with a patch width smaller than their nonreturn separation. It does not cover the complete original-root cube, whose interior includes these near-diagonal contacts.

Let \(O\) denote the sum of positively oriented small circles around (5). At generic separated nodes, the root-only cycle is

$$
\gamma_{\mathcal R}=\Gamma-O.
\tag{6}
$$

This is a relative-cycle identity, not a claim that a root-only contour stays uniformly separated from the outgoing poles at a return. Transporting (6) through a crossing retains its outgoing Leray current. A swept patch with an additional active cut, stopping face, or pole on the boundary of \(\Gamma\) has an additional face contribution and is outside the stated local assertion until that contribution is included.

The positive variables have the inherited \(1/2!\) normalization. A residue expansion of \(\gamma_{\mathcal R}^2/2!\) includes all six unordered selections from (4): four assignments with one auxiliary at each leaf, and the two forks \(\{tv,uv\}\), \(\{tr,ur\}\). They have the same coefficient because they are residues of this single period. Thus this completion does not add arbitrary terms to the eight-color designated-assignment packet.

## Outgoing wheel and orientation

At an outgoing node \(x=q/c\), the inverse scalar residue is \(-R_c\). The full kernel also contains

$$
Q(x/w)=Q(1/(bc))=Q(bc).
\tag{7}
$$

For \(c\ne b\), (7) is the exact wheel zero \(Q(tu)=0\). The other factors are finite on the generic pole chart, so this outgoing residue vanishes as a meromorphic function with the full source retained. The only surviving node is

$$
x=q/b=w/b^2.
\tag{8}
$$

The two-positive-variable period on \(O^2\) vanishes as well. Selecting the two distinct nodes includes the wrong-color wheel in (7). Selecting the same surviving node twice gives two simple scalar poles and the double coincidence zero \(Q(x_1/x_2)\), hence a zero two-variable residue. Auxiliary pair images are excluded by the patch assumption.

These are generic residue identities, continued meromorphically to simultaneous contacts. They do not multiply a pointwise zero by an undefined infinite factor. Consequently,

$$
\boxed{
\frac1{2!}\int_{\gamma_{\mathcal R}^2}
=\frac1{2!}\int_{\Gamma^2}-\int_{\Gamma\times O_b}
}
\tag{9}
$$

when applied to the full post-(3) density. The factor two in the cross term cancels \(2!\). All integrals use \(dx/(2\pi i x)\).

Define

$$
C_{3,b}=R_b^2Q(b^2),\qquad
G_b(z)=Q(z)Q(bz)Q(b^2z),
\qquad
\mathcal B_3(b)=\{w,w/b,w/b^2\}.
\tag{10}
$$

The two inverse captures have positive product sign. Because the outgoing term is subtracted in (9), the exact completed packet at inverse color \(b\) is

$$
\boxed{
\mathcal W_b=\mathcal A_b-C_{3,b}\,
Q(v/r)G_b(v/w)G_b(r/w)\,\mathcal H_b(v,w,r),
}
\tag{11}
$$

where

$$
\mathcal A_b
=-\frac{R_b}{2!}
\int_{\Gamma^2}
\left.
\frac{\mathcal D(v,w,r,q,x_1,x_2)}{Q(q/w)}
\right|_{q=w/b}
\frac{dx_1}{2\pi i x_1}\frac{dx_2}{2\pi i x_2},
\tag{12}
$$

and

$$
\mathcal H_b(v,w,r)=
\int_\Gamma
Q(x/v)Q(x/r)G_b(x/w)\,
F_N(v,r,\mathcal B_3(b),x;\mathcal X)
\frac{dx}{2\pi i x}.
\tag{13}
$$

Equation (13) includes every pair left after extracting the two original-leaf interactions with \(\mathcal B_3\), their mutual \(Q(v/r)\), and the internal coefficient \(C_{3,b}\). In particular, its source still has six physical slots.

The contour \(\Gamma\) clears all poles of (12)–(13), including their outgoing images. With the separate original-root nonreturn guards just stated, their remaining explicit factors are holomorphic in the local endpoint chart except for the return factors displayed in (11). The scalar pair is summed only after (11); no separate divergent color activity is bounded.

## Return order and color order

For \(b=t\), the entire three-slot interaction telescopes to

$$
G_t(z)=
\frac{(1-z)(1-ut^3z)}
{(1-t^3z)(1-uz)}
\frac{(1-t^{-2}/z)(1-tu/z)}
{(1-t/z)(1-ut^{-2}/z)}.
\tag{14}
$$

The \(u\) formula interchanges the colors. On the chosen nonreturn chart, (14) has exactly one simple cubic-return denominator \(1-b^3z\). Thus the two leaf returns in (11) have the same scalar contact parameter.

The completed three-slot coefficient has one color pole:

$$
(\alpha-\beta)C_{3,e^\alpha}
\quad\text{is holomorphic at }\alpha=\beta,
\qquad
\alpha=\log t,\quad \beta=\log u.
\tag{15}
$$

The factor \(Q(t^2)\) cancels one of the two color poles suggested by \(R_t^2\). The analogous statement holds for \(u\).

After the two colors are paired, the second term of (11) is therefore a single divided difference of the complete three-slot-axis current. It is not a mixed derivative with one independent jet on each return wall. For a convenient common-node continuation, keep \(T=tu\), set the scalar pair to \((s,T/s)\), and use the corresponding complete kernel, coefficient and physical source. At \(s=t,u\) these give the two physical terms, because the full kernel and source are symmetric in the two scalar colors. All parameter derivatives of the physical source are retained. Equivalently, use a logarithmic interpolation with both scalar real parts positive.

The bulk term \(\mathcal A_t+\mathcal A_u\) is likewise one inverse-residue divided difference on a guarded contour. Its fixed-chart norm is controlled by the usual first-source-derivative norm, without a return singularity.

The remaining original-leaf factor satisfies

$$
Q(v/r)=(P-R)^2\,q_0(P,R;t,u)
\tag{16}
$$

in additive endpoint coordinates, with \(q_0\) holomorphic on this chart. This factor survives because the auxiliary current was completed before any original-root residue. Equations (11)–(16) are the actual source-preserving origin of the leaf zero and common return shift used next.

## Original trace and every patch face

Write the three original additive coordinates as

$$
x_v=B-P,\qquad x_w=A+Q,\qquad x_r=B-R,
\qquad 0\le P,Q,R\le a\ll L=B-A.
\tag{17}
$$

Here \(a\) is a fixed local patch width chosen to satisfy the nonreturn guards, and the contact shift is measured relative to the original endpoint separation \(L\). The faces \(P=Q=R=0\), taken individually, lie on the original endpoint boundary. The opposite faces at \(a\) are the three artificial cuts of this endpoint box.

The Fourier phase, up to a constant of modulus one, is

$$
\Phi=e^{i\ell(-P+Q-R)}.
\tag{18}
$$

After separating the simple multiplicative return factors in (14), the singular part of the paired term has the form

$$
J_s=
\int_{[0,a]^3}
\Phi\,H_s(P,Q,R)
\frac{(P-R)^2}{A_sB_s}\,dP\,dQ\,dR,
\tag{19}
$$

where

$$
A_s=P+Q+\zeta_s,\qquad
B_s=R+Q+\zeta_s.
\tag{20}
$$

The amplitude \(H_s\) contains \(q_0\), all regular factors from (14), (13), the canceled scalar coefficient, and the original physical source. The same shift \(\zeta_s\) occurs twice. Its imaginary part has a fixed nonzero sign on the exterior scalar interpolation; write \(E_{\min}=\inf_s|\operatorname{Im}\zeta_s|>0\).

Use the single vector field

$$
V=\frac13\partial_P+\frac23\partial_Q+\frac13\partial_R.
\tag{21}
$$

It obeys

$$
VA_s=VB_s=1,\qquad V\Phi=0,\qquad V(P-R)=0.
\tag{22}
$$

Therefore the one coherent wall derivative in the color difference has the exact identity

$$
\boxed{
\begin{aligned}
\partial_sJ_s={}&
\int_{[0,a]^3}
\Phi\frac{(P-R)^2}{A_sB_s}
\left(\partial_sH_s-\zeta_s'VH_s\right)\,d^3X
\\
&+\zeta_s'
\int_{\partial[0,a]^3}
\Phi H_s\frac{(P-R)^2}{A_sB_s}
(V\cdot n)\,dS .
\end{aligned}
}
\tag{23}
$$

All six patch faces remain. Their coefficients are \(\pm1/3\) on the \(P\) and \(R\) faces and \(\pm2/3\) on the \(Q\) faces, with the outward signs. This includes both the three physical endpoint faces and the three artificial cut faces. There is no derivative of the real Fourier phase and no derivative of the original double leaf zero.

Since \(A_s-B_s=P-R\),

$$
\boxed{
\frac{(P-R)^2}{A_sB_s}
=\frac{A_s}{B_s}+\frac{B_s}{A_s}-2.
}
\tag{24}
$$

This identity holds before integration, on the bulk and every face. For \(|\zeta_s|\le C a\), its absolute value is bounded by a constant times

$$
1+a\left(|A_s|^{-1}+|B_s|^{-1}\right).
\tag{25}
$$

Thus only a simple Cauchy denominator remains in each bound. For \(H_0=\sup|H_s|\), \(H_1=\sup|\partial_sH_s|\), \(H_V=\sup|VH_s|\), and

$$
\Lambda_E=\log(2+a/E_{\min}),
\tag{26}
$$

one obtains

$$
|J_s|\le C a^3 H_0\Lambda_E,
\tag{27}
$$

$$
\boxed{
|\partial_sJ_s|
\le C\left[
a^3\left(H_1+|\zeta_s'|H_V\right)
+|\zeta_s'|a^2H_0
\right]\Lambda_E .
}
\tag{28}
$$

The estimate is uniform for real \(\ell\), including when the real contact detunes from outside the endpoint box through its endpoint and into its interior. It is made before the remaining original real-trace Fourier integral; the retained signed core still supplies that integral's decay. A smooth localization can be included in \(H_s\); its derivatives cost the fixed inverse patch width. Such a localization does not justify discarding its derivatives or the matching cut incidence.

The derivative bound in (28) uses one physical direction of bounded norm. No factor proportional to the number of untouched roots is introduced by the wall transfer. A fixed \(\beta,\delta\) chart is sufficient here; this note does not require a uniform \(\delta\to0\) norm.

## Incidence and limit

The designated eight-color star has a nonzero return–core residue. Its cancellation requires the two fork attachments, whose coefficients are fixed by the common two-positive-variable period. Near a simultaneous return, a root-only contour is not uniformly separated from the outgoing negative-auxiliary poles. Equations (6)–(13) retain exactly that missing outgoing current; the wheel reduces it to one capture. Its orientation is the minus sign in (11).

Under the complete-patch assumptions, this gives an actual six-slot current on the endpoint box with the original source, the original three-root trace, the complete attachment sum, the outgoing capture, and all physical and artificial faces of that box. It has a logarithmic endpoint cost rather than a power of the scalar-color gap or of the return regulator.

What remains for a global application is incidence: every auxiliary piece being grouped must occur in the same swept relative current with the common inherited normalization, and no unaccounted clipping face may enter the chosen patch. Its artificial cuts must either be retained or canceled against neighboring patches with the inherited orientation. Extending the fixed inverse anchor over the complete original cube additionally encounters the original-root near-diagonal divisors described after (5); those may require the other inverse-anchor assignments. An arbitrary designated attachment, a contour stopped between the two colliding root nodes, or a patch whose boundary meets another pole cannot use (9) without its additional face current. The present calculation does not establish that all dense clipped components admit this local completion simultaneously.
