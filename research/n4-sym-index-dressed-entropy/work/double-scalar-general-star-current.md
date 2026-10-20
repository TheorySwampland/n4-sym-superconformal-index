# General star current

Date: 2026-10-20. The completed positive-auxiliary period of a star has outgoing capacity one, independently of its number of auxiliaries. Its polar part retains the full original-leaf Vandermonde and has one common return shift and one color divided difference. On a guarded endpoint patch, a single trace-tangent integration by parts gives a one-logarithm bound, including every patch face, with constants exponential in the square of the number of exceptional slots. The far patch faces remain explicit artificial cuts. Neither their global cancellation nor a bound for the remaining regular period is established here. The deduction awaits independent review.

The six-slot calculation and its exact outgoing orientation are in [star cloud completion](double-scalar-star-cloud-completion.md). This note extends that completed polar current, rather than the designated attachment sum, to an arbitrary number of leaves and positive auxiliaries.

## Complete period

Use the physical pair factor \(Q\), logarithmic residues \(R_b\), and three-slot quantities

$$
C_{3,b}=R_b^2Q(b^2),\qquad
G_b(z)=Q(z)Q(bz)Q(b^2z),\qquad
\mathcal B_3(b)=\{w,w/b,w/b^2\}
\tag{1}
$$

from the six-slot calculation. There are \(k\ge1\) original positive leaves \(v_1,\ldots,v_k\), one original inverse anchor \(w\), \(m\ge1\) positive auxiliaries, and one negative auxiliary \(q\). All remaining physical slots and the inherited source are retained.

After the common inverse residue \(q=w/b\), choose a positive-phase contour \(\Gamma\) enclosing every root node \(tv_i,uv_i\) and both outgoing nodes \(q/t,q/u\). Its boundary must clear all other poles throughout the parameter patch; pair images of the positive patch must be excluded. Write \(O\) for the outgoing circles and \(\gamma_{\mathcal R}=\Gamma-O\) for the root-only relative cycle.

At an outgoing capture \(x=q/c\), the full density contains \(Q(x/w)=Q(bc)\). The wrong color vanishes by \(Q(tu)=0\). Two captures at the one remaining node \(x=w/b^2\) vanish by the positive-auxiliary coincidence zero. These are identities at generic nodes, continued meromorphically with the full source. Consequently,

$$
\boxed{
\frac{\gamma_{\mathcal R}^{\,m}}{m!}
=\frac{\Gamma^m}{m!}
-\frac{\Gamma^{m-1}O_b}{(m-1)!}
}
\tag{2}
$$

as functionals on this full post-inverse-residue density. The higher outgoing powers vanish; equation (2) is not an identity for arbitrary test densities without those wheel and coincidence factors.

There is an actual primitive source of the common assignment coefficient. Equation (11) of [growing wall subset](double-scalar-growing-wall-subset.md) contains

$$
\frac{(-1)^m\rho^m}{m!(D-m)!}\,
P_{D-m}(A^-_1,\ldots,A^-_{D-m}).
\tag{3}
$$

Every \(m\)-node assignment has the same prewall residual current. Occupancies zero, one, and two at an original root belong to this same coefficient; only repeating an identical generic node vanishes. Taking the same negative-\(q\) residue of the entire functional preserves the identity. A negative residue selected or stopped differently for different positive assignments is not justified by (3).

## Polar factor

The outgoing term in (2), including the negative-\(q\) residue, is exactly

$$
\boxed{
-C_{3,b}
\prod_{i<j}Q(v_i/v_j)
\prod_{i=1}^kG_b(v_i/w)\,
\mathcal H_b^{k,m}(V,w),
}
\tag{4}
$$

where

$$
\begin{aligned}
\mathcal H_b^{k,m}
={}&\frac1{(m-1)!}\int_{\Gamma^{m-1}}
\prod_{a<c}Q(x_a/x_c)
\prod_{a,i}Q(x_a/v_i)
\prod_aG_b(x_a/w)\\
&\qquad{}\times
\mathcal F_N(V,\mathcal B_3(b),x_1,\ldots,x_{m-1};\mathcal X)
\prod_a\frac{dx_a}{2\pi i x_a}.
\end{aligned}
\tag{5}
$$

The empty period at \(m=1\) is understood. The source \(\mathcal F_N\) retains the original insertion and spectator current, with their existing analytic norm; it is not replaced by an isolated scalar activity. Both sides have exactly \(k+m+2\) displayed physical slots. The Fourier phase marks only the \(k+1\) original roots.

On the cubic-return chart, every \(G_b(v_i/w)\) has one simple denominator \(1-b^3v_i/w\). The other denominators must have clearance on the chosen patch. The coefficient \(C_{3,b}\) has only one color pole. Pairing \(b=t,u\) therefore gives one divided difference of the entire expression (4), irrespective of \(k\) or \(m\). A common-node continuation can use the scalar pair \((e^s,tu\,e^{-s})\); all pair factors and the physical source move together. The logarithmic color interpolation must retain the exterior prescription.

Before any original-root residue,

$$
\prod_{i<j}Q(v_i/v_j)
=\Delta_k(P)^2\,q_0(P;t,u),
\qquad
\Delta_k(P)=\prod_{i<j}(P_i-P_j),
\tag{6}
$$

where \(q_0\) is holomorphic on the local leaf cloud. Thus the actual completed polar current has the numerator used below, including at color confluence.

For a fixed contour clearance \(\rho\), the period in (5) has the elementary bound

$$
\|\mathcal H_b^{k,m}\|
\le \exp\!\left[C(k+m)^2\bigl(1+|\log\rho|\bigr)\right]
\|\mathcal F_N\|_{\mathrm{tube}}.
\tag{7}
$$

Here the contour length, pair factors, and all nonreturn factors have their stated bounds on the contour. The estimate follows from at most \(O((k+m)^2)\) factors and \(m-1\) contour integrations; the normalization introduces no loss. The width of the positive patch can be independent of \(k,m\): all forward and outgoing nodes lie in one prescribed coordinate cloud, and positive-patch pair ratios remain near one. Increasing their number does not enlarge that cloud. This assertion requires the common contour guard; it does not construct that guard for an arbitrary clipped sector.

## Endpoint patch

Let the original additive coordinates be

$$
x_{v_i}=B-P_i,\qquad x_w=A+Y,
\qquad
0\le P_i,Y\le a,
\tag{8}
$$

where \(a\) is the local patch size and \(B-A\) is the original endpoint separation. These are distinct quantities. The near faces \(P_i=0,Y=0\) are original endpoint faces. The far faces \(P_i=a,Y=a\) are patch cuts unless an actual boundary happens to coincide with them.

Up to a constant phase, the original trace is

$$
\Phi_\ell(P,Y)=e^{i\ell(-\sum_iP_i+Y)}.
\tag{9}
$$

Absorbing the regular factors of (4) into \(H_s\), its common-node current is

$$
J_s=
\int_{\Omega_a}\Phi_\ell H_s
\frac{\Delta_k(P)^2}{\prod_i A_{i,s}}\,dP\,dY,
\quad
A_{i,s}=P_i+Y+\zeta_s,
\quad
\Omega_a=[0,a]^{k+1}.
\tag{10}
$$

Assume the exterior interpolation has \(E=\inf_s|\operatorname{Im}\zeta_s|>0\), and that \(H_s\) has the stated nonreturn and source bounds on this patch. The real part of \(\zeta_s\) may place a return outside, at, or inside the patch.

The coherent vector field

$$
V=\frac1{k+1}\sum_{i=1}^k\partial_{P_i}
+\frac{k}{k+1}\partial_Y
\tag{11}
$$

satisfies \(VA_{i,s}=1\), \(V\Phi_\ell=0\), and \(V\Delta_k(P)=0\). Therefore

$$
\boxed{
\begin{aligned}
\partial_sJ_s={}&
\int_{\Omega_a}\Phi_\ell
\frac{\Delta_k(P)^2}{\prod_i A_{i,s}}
\left(\partial_sH_s-\zeta_s'VH_s\right)\,dP\,dY\\
&+\zeta_s'\int_{\partial\Omega_a}
\Phi_\ell H_s
\frac{\Delta_k(P)^2}{\prod_i A_{i,s}}
(V\cdot n)\,dS .
\end{aligned}
}
\tag{12}
$$

Every one of the \(2(k+1)\) patch faces is present. The leaf-face coefficients are \(\pm1/(k+1)\), and the center-face coefficients are \(\pm k/(k+1)\), with outward signs. Their total absolute coefficient is

$$
2\sum_j|V_j|=\frac{4k}{k+1}<4.
\tag{13}
$$

No original trace derivative or leaf-zero derivative occurs. In physical slot coordinates, \(V\) moves every leaf with speed at most one and the entire captured inverse axis with speed at most one. It is one bounded direction in the existing source tube. The color derivative likewise moves only the two captured inverse-axis positions with bounded speeds, together with the scalar parameters. Cauchy estimates can be taken before expanding either derivative; the field count does not grow with a jet order.

## Polynomial reduction

At distinct \(P_i\), partial fractions in \(Y+\zeta_s\) give

$$
\boxed{
\frac{\Delta_k(P)^2}{\prod_i(P_i+Y+\zeta_s)}
=\sum_{i=1}^k\frac{c_i(P)}{P_i+Y+\zeta_s},
\qquad
c_i(P)=
\frac{\Delta_k(P)^2}{\prod_{j\ne i}(P_j-P_i)}.
}
\tag{14}
$$

Each \(c_i\) is a polynomial:

$$
c_i(P)=
\pm\Delta_{k-1}(P_{\widehat i})^2
\prod_{j\ne i}(P_i-P_j),
\qquad
\deg c_i=(k-1)^2,
\qquad
\|c_i\|_{\mathrm{coeff},1}\le2^{(k-1)^2}.
\tag{15}
$$

Thus (14) extends through leaf collisions and contains no inverse leaf gap. Also \(Vc_i=0\), so the same reduction applies to the bulk and every face in (12).

Put \(d=(k-1)^2\), \(e=k+d=k^2-k+1\), and \(\Lambda_E=\log(2+a/E)\). On the cube, \(|c_i|\le(2a)^d\). On the bulk or any codimension-one face, at least one coordinate of each remaining simple denominator is free. Integrating that coordinate gives at most \(C\Lambda_E\), uniformly in its real shift. Consequently, with suprema over the parameter patch,

$$
|J_s|\le Ck\,2^d a^e\|H_s\|_\infty\Lambda_E,
\tag{16}
$$

and

$$
\boxed{
|\partial_sJ_s|
\le Ck\,2^d\Lambda_E
\left[
a^e\left(\|\partial_sH_s\|_\infty
+|\zeta_s'|\|VH_s\|_\infty\right)
+4|\zeta_s'|a^{e-1}\|H_s\|_\infty
\right].
}
\tag{17}
$$

The last term includes all faces with their coefficients (13). The estimate is uniform for real \(\ell\); it precedes the remaining original-trace Fourier integral. The single color divided difference is bounded by integrating (17) along its common-node path. Combined with (7) and fixed-width source estimates, the loss is \(\exp[O((k+m)^2)(1+|\log\rho|)]\) times one endpoint logarithm, with no \(D^{O(D^2)}\) factor.

## Remaining incidence

The conclusion concerns the completed outgoing polar term on an actual guarded patch. The other term \(\Gamma^m/m!\) in (2), after \(q=w/b\), can retain original–inverse-anchor poles such as \(v_i/w=u/t\). Clearance of the auxiliary contour alone does not bound these original-root divisors. They require a separate guard or a further completed current, and this note supplies neither globally.

Likewise, the far faces in (12) have not disappeared. Their cancellation requires the adjacent patch current with its actual coefficient and orientation. Equations (2)–(3) justify a common primitive attachment period and a common negative residue; they do not identify every assignment-dependent stopped current with that period. A complete dense-sector estimate still requires that incidence, the regular-period control, and the assembly of all patch cuts.
