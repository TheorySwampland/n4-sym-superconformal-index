# Joint soft current and exact theta pencil

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact joint-spectrum theorem, an enlarged complete physical packet class, and an all-rank theta-pencil branch identity, awaiting independent review. The exploration entry and fourteenth coordination were read in full. No numerical scan or unchanged-proof review was used. The selected isolated standard determinants remain an established input; they are not reopened here.

The entire order-three soft sector can now be treated jointly. Two distinct order-three inverse pairs have a polynomial joint lower bound on compact quotient geometry, so they cannot both be exceptional. Every compact label whose full retained soft set has exponent three therefore admits one complete physical packet with zero upper quadratic pressure. Every other equation remains in the hard density, and the gamma period carry and transported branch pieces remain present. No one-pair bounds are multiplied.

There is also a general nonlinear identity: every regular zero of any actual standard character eigenvalue produces an entire projective theta pencil of genuine Bethe solutions, at that critical parameter. A separate exact cyclic-six calculation excludes a joint order-three/order-six collision. The primitive order-six current at nearby noncritical parameters, higher-order mixed soft sets, and original global incidence remain outside the pressure theorem.

## Exact joint statement

Let $H$ be a standard subgroup of order $N$, with its reduced quotient shape in a fixed compact set $K$. Let $\chi,\psi$ be order-three characters with $\psi\notin\{\chi,\chi^{-1}\}$. They are independent over $\mathbb F_3$. Pass to the intermediate torus

\[
E_0=E_\tau/(\ker\chi\cap\ker\psi)
=\mathbb C/\omega(\mathbb Z+\sigma\mathbb Z),
\qquad\beta=\alpha/\omega.
\tag{1}
\]

The image of $H$ is the full nine-point group $E_0[3]$. The normalized intermediate shape remains in a compact family depending only on $K$, and $|\omega|\asymp_KN^{-1/2}$. The [joint-order-three proof](../tmp/joint-order-three-current.md) establishes, at every regular flavour point,

\[
\boxed{
\max\{|\Lambda_\chi|,|\Lambda_\psi|\}
\ge c_K\sqrt N\,
\operatorname{dist}(\beta,E_0[2])^3.}
\tag{2}
\]

The distance in (2) uses the normalized period lattice $\mathbb Z+\sigma\mathbb Z$. For a physical torsion centre of order dividing $T$, with the surviving prime part excluding the low torsion divisors, this gives

\[
\boxed{
\max\{|\Lambda_\chi|,|\Lambda_\psi|\}
\ge c_K\sqrt N\,T^{-3}.}
\tag{3}
\]

The same estimate holds after the much smaller common real phase perturbation used in the selected regulator, because its normalized displacement is $o(T^{-1})$. The estimate concerns the actual full eigenvalues, including every period carry and character term.

The inherited intrinsic hard/soft threshold is

\[
c_K\sqrt N\,\exp[-E_N],\qquad
E_N=C_K\{T^2+T\log(NT+e)\}.
\tag{4}
\]

For polylogarithmic $T$, it is smaller than (3) at every sufficiently large rank. Thus the complete intrinsic soft set contains at most one order-three inverse pair. This is a joint spectral exclusion, not an assumption about which pairs should be retained.

## Complete nine-coset algebra

The proof keeps all eight nontrivial characters of the quotient in (1). Work first on a normalized curve

\[
Y^2=4X^3-g_2X-g_3,\qquad
\Delta=g_2^3-27g_3^2\ne0,
\]

with $H=E[3]$. A character pair is determined by its kernel line $K_e=\{0,t,-t\}$, where $e=\wp(t)$. With the additive logarithmic normalization, let $\lambda_{K_e}$ denote its eigenvalue. Evenness of the complete pair kernel and the exact quotient norm give

\[
\boxed{\lambda_{K_e}=\tfrac32(D_H-D_{K_e}),
\qquad D_G=\partial_\beta\log\wp'_{E/G}(\beta).}
\tag{5}
\]

The quotient functions retain the original differential. The physical eigenvalues are $\Lambda_\chi=\lambda_{K_e}/(2\pi i\omega)$.

The cyclic three-isogeny has the exact coordinate

\[
\phi_e(X)=X+\frac{M_e}{X-e}+\frac{P_e}{(X-e)^2},
\quad M_e=6e^2-g_2/2,\quad P_e=4e^3-g_2e-g_3,
\]
\[
e^4-\frac{g_2}{2}e^2-g_3e-\frac{g_2^2}{48}=0.
\tag{6}
\]

Applying the second cyclic quotient reduces every additional moving zero to the cubic polynomial

\[
\boxed{
F_e(X)=8eX^3+(12e^2-3g_2)X^2+2eg_2X
+12e^4-7e^2g_2-8eg_3.}
\tag{7}
\]

For distinct nonzero kernel coordinates, scale $e=1$, $f=r$ and set $g_2=w$. Their division relations imply

\[
A(r,w)=w^2-24rw+48r(1+r+r^2)=0.
\]

If $R(r,w)=\operatorname{Res}_X(F_1,F_r)$ after the corresponding substitution for $g_3$, the exact elimination identity is

\[
\boxed{
\operatorname{Res}_w(R,A)
=2^{26}3^3r^3(r-1)^{12}(r+3)^6(3r+1)^6.}
\tag{8}
\]

At the only remaining candidate ratios $r=-3,-1/3$, the common factor forces $\Delta=0$. The nonsingular alternative branches have no common moving zero. If one kernel coordinate is zero, $g_2=0$ and that eigenvalue has no additional moving zero. The [new exact certificate](../tmp/joint-order-three-certificate.py) verifies these rational identities; it is not a numerical scan.

The forced zero sets of two different lines intersect only in $E[2]$. Every crossed forced zero outside that intersection is an actual pole of the other eigenvalue, with fixed nonzero residue. Consequently

\[
Z(\lambda_{K_e})\cap Z(\lambda_{K_f})=E[2]
\tag{9}
\]

for regular zero loci, with no nonsingular or CM exception hidden in (9).

At the origin,

\[
\lambda_{K_e}(\beta)
=9(4e^2-3g_2)\beta^3+O(\beta^5).
\tag{10}
\]

Two distinct lines never have simultaneous vanishing of this cubic coefficient. At every nonzero half-period, at least one eigenvalue has a nonzero linear coefficient. Compactness of the finite cover remembering the two kernel lines makes those joint coefficients uniformly nonzero. Fixed pole residues control the remaining punctures. These facts prove the quantitative lower bound (2), rather than only qualitative noncoincidence.

## Actual complete current class

Let $\mathcal C_N^{(3)}$ be the nonbasic compact standard labels for which **every** retained soft character has order three. The theorem above proves that the whole set is empty or one inverse pair. It does not replace the full set by selected pairs or discard another soft equation.

If the set is empty, retain the complete isolated standard residue. Otherwise use the single complete physical packet of the [order-three parity theorem](../tmp/coupled-order-three-parity.md). Every other actual character remains in the full hard determinant and its analytic density. That density includes the original $SU(N)$ normalization and the full gamma numerator $\mathcal Z_H$.

The source is handled in its actual period lift. If $h+h_{-h}=n_h+\ell_h\tau$, the exact correction is

\[
\mathcal Z_{\rm can}
=\mathcal Z\exp\!\left[-\frac12\sum_h\ell_h\log A_h\right].
\tag{11}
\]

It is inversion-invariant. On the fixed equal-log-target fiber, restoring the original source multiplies the entire group by one known bounded factor, common to all roots and tending to one at the physical target. No off-shell ellipticity of the original gamma source is assumed.

In the small-eigenvalue regime, the exact retained map has the common-factor coordinates

\[
G=(C(x,y)x,C(x,y)y).
\]

The two equal logarithmic targets reduce the complete fiber to $x=y=t$ and $t c(t)=\eta$, with $c(t)=C(t,t)$ even. The entire three-root group, including the transported branch pieces in its zero-target limit, is the concrete contour

\[
\boxed{\mathcal P_H(\eta)
=e^{\beta_H\eta/2}
\oint_{|t|=r}
\frac{h_H(t)}{c(t)[t c(t)-\eta]}\frac{dt}{2\pi i}.}
\tag{12}
\]

Here $h_H$ is the full transformed hard density and canonical gamma source, and $e^{\beta_H\eta/2}$ restores the original source. All three roots remain in this group. Its limit includes the cancellation of the isolated standard inverse-square singularity against both transported branch contributions. The larger-eigenvalue regime is handled by the complete isolated residue bound from the same theorem.

Writing

\[
\rho_h=c_KT^{-2}N^{-3/2}e^{-E_N},\qquad
r=c_K\min(T^{-70},T^{-6}\rho_h),
\]

the resulting complete packet satisfies

\[
\boxed{
|\mathcal P_H|
\le C_K\max(1,N^{-1}T^{24}r^{-4})
|\mathcal Z_H|e^{C_KNE_N}.}
\tag{13}
\]

For polylogarithmic $T$, the additional logarithmic cost is $o(N^2)$. The inherited all-label numerator theorem therefore gives the new whole-sector statement

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{H\in\mathcal C_N^{(3)}}|\mathcal P_H|\right)=0.}
\tag{14}
\]

Every integer rank is retained, including ranks where the class is empty. Equation (14) bounds the complete local packet assigned by this explicit target construction. It does not assign its coefficient in the original global gauge cycle, omit the exterior of a continuous component, or remove a proper-face current. Those incidence and complement questions remain with the original-cycle route.

## Exact theta pencil at every regular spectral zero

The [new theta-pencil identity](../tmp/theta-pencil-current.md) is valid for every standard label and every nontrivial character, without a small-rank restriction. Let $Q_0(u)$ be the degree-$N$ theta section whose zeros are the standard configuration, in the fixed SU Abel class. Let $T_\chi$ be the completed Kronecker character trace, including its period-carry constant. Then

\[
Q_1(u)=Q_0(u)T_\chi(u)
\]

is a holomorphic section of the same line bundle, and

\[
\boxed{Q_a(u)=Q_0(u)-aQ_1(u)}
\tag{15}
\]

is an exact theta pencil. It contains every root of the section, rather than a selected subset of holonomies. The two sections have no common zero: at a standard zero, $Q_1$ is the nonzero product of $Q_0'$ with the actual character residue of $T_\chi$.

Write the quotient lattice as $L_H=\omega(\mathbb Z+\sigma\mathbb Z)$, set $z=u/\omega$ and $\beta=\alpha/\omega$, and use

\[
T_\chi(u)=\omega^{-1}e^{\kappa z}
\frac{\theta'(0)\theta(z+\eta)}{\theta(z)\theta(\eta)},
\qquad\theta=\theta_1(\,\cdot\,;\sigma).
\]

Here $\eta$ is the nonperiodic dual character point and $\kappa$ is its exact unitary multiplier exponent. After a common Gaussian factor is removed, the two sections are $\theta(z)$ and $e^{\kappa z}\theta(z+\eta)$. Define

\[
w_v(z)=\theta(z+v)\theta(z+\eta)
-e^{\kappa v}\theta(z+v+\eta)\theta(z),
\qquad r=e^{\kappa\beta}.
\]

The full nonlinear Hirota defect obeys the exact identity

\[
\boxed{
\begin{aligned}
&w_{2\beta}(z)w_\beta(z-\beta)^2
-w_{2\beta}(z-2\beta)w_\beta(z)^2\\
&\quad=
\frac{r^2\theta(2\beta)\theta(\beta)^2\theta(\eta)}{\theta'(0)}
\,(2\pi i\omega\Lambda_\chi)\,
\theta(z)\theta(z+\eta)\theta(2z+\eta).
\end{aligned}}
\tag{16}
\]

The eigenvalue in (16) is the complete physical eigenvalue, with every winding and alias term. The proof does not assume that its flavour zeros are torsion. The left side is a degree-six theta section, odd under $z\mapsto-z-\eta$. Its four reflection-fixed zeros, together with $0$ and $-\eta$, determine the displayed theta product. Differentiation at zero gives precisely the eigenvalue factor and fixes its normalization.

For a section $Q$ with the complete set of Bethe roots $u_i$, the actual self-factor $R_\alpha(0)=-1$ gives

\[
A_i=-\frac{Q(u_i+2\alpha)Q(u_i-\alpha)^2}
{Q(u_i-2\alpha)Q(u_i+\alpha)^2}.
\tag{17}
\]

Substituting a root of (15) converts (17) exactly to the ratio of the two terms on the left of (16). Therefore, at a regular standard configuration with $\theta(\beta)\theta(2\beta)\ne0$,

\[
\boxed{
\Lambda_\chi(\alpha)=0
\quad\Longleftrightarrow\quad
\text{every regular member of the projective pencil }[Q_0:Q_1]
\text{ satisfies every original Bethe equation}.}
\tag{18}
\]

The fixed Abel class preserves the SU constraint on local lifts. Globally, permutations and period carries are retained. The infinity member is a translated standard section. The symmetric full gamma source restricts to a single-valued meromorphic function on this physical pencil because its period monodromy is $\prod_iA_i^{k_i}=1$ on the solutions. Its contact poles and normal residue density are not thereby bounded or discarded.

For a character of order $d$, the translated theta sections $q_j(z)=e^{j\kappa z}\theta(z+j\eta)$, $j\bmod d$, form $d$ distinct standard vertices in the same fixed Abel class. At $\Lambda_\chi=0$, translation carries each adjacent-vertex line to another exact critical Bethe pencil. Their regular pieces form a projective $d$-cycle, with the standard vertices and all singular/contact members retained in its closure. This supplies global critical branch geometry; it does not prove a nearby-flavour smoothing or assign the original cycle to that polygon.

For nonzero $\Lambda_\chi$, equation (16) still measures the entire nonlinear pencil defect exactly. It does not make the full multi-variable Bethe map a scalar multiple of that eigenvalue. In particular, the existence of a complete pencil at the critical flavour does not prove persistence of a common factor at nearby noncritical flavours.

## First mixed cyclic-six sector

The joint theorem removes the proposed simultaneous-order-three mechanism on compact quotient geometry. A higher-order soft character is not controlled by (3), even when an order-three character is also present. The entire mixed set must remain in the coupled equations and their transported current.

The [cyclic-six companion](../tmp/finite-quotient-multisoft-current.md) treats the first mixed quotient jointly. If $t$ has order six and $K_j=\partial_u\log R_\beta(jt)$, its complete additive spectrum is

\[
\lambda_1=K_1+3K_2+2K_3,\qquad
\lambda_2=3(K_1+K_2),\qquad
\lambda_3=4K_1+2K_3.
\tag{19}
\]

The character orders are six, three, and two. The third mode is already controlled. A simultaneous zero of the first two would require $K_2=-K_1$ and $K_3=K_1$.

On the nonsingular Tate curve with $t=(0,0)$ and parameter $c$, this requirement fixes a candidate flavour line. Its discriminant is exactly

\[
-\frac{27648c^9(c+1)^6}{(3c^2+6c-1)^3},
\tag{20}
\]

which cannot be the zero discriminant of an actual tangent line. A homogeneous treatment includes the exceptional slope charts. With the low-torsion clearance retained, the joint estimate is

\[
\boxed{
\max\{|\Lambda_\chi|,|\Lambda_{\chi^2}|\}
\ge c_K\sqrt N\,T^{-25},
\qquad \operatorname{ord}\chi=6.}
\tag{21}
\]

Thus the two inverse pairs cannot both remain intrinsically soft. If the remaining pair has order three, the complete packet above applies with every other equation retained. A remaining primitive order-six pair requires its own complete current; (21) is not a pressure bound for that current.

The actual primitive jet is instructive. At the nonsingular Tate parameter $c=1$, the primitive eigenvalue has eight regular moving Weierstrass abscissae, hence sixteen flavour points. Exact elimination of the order-three and order-two hard modes gives a nonzero mixed cubic at all of them, but the axial quintic vanishes at all of them. The [saved exact algebra certificate](../tmp/cyclic-six-jet-certificate.py) retains every hard response; it evaluates the entire algebraic zero set rather than scanning roots.

The new identity (18) explains this vanishing through exact Bethe pencils, rather than inferring a branch from finite jets. Both inverse-character pencils are smooth and transverse at a regular primitive spectral zero. When the mixed cubic is nonzero, the critical reduced ideal has a common nodal factor and a locally invertible quotient vector.

The [cyclic-six branch current](../tmp/cyclic-six-branch-current.md) makes that consequence concrete at the sixteen regular critical points above. In theta-section coordinates the two branches are exact axes. After eliminating every hard equation, the full reduced map is $G=ab\,L$, with $DL(0)$ invertible. The canonical full source, including the actual gamma period carry and hard normal determinant, has the required inversion parity. A complete equal-log-target group therefore contains all three roots and has the bounded contour form

\[
\mathcal R(\eta)=
\oint_{|t|=r}\frac{h(t)}{c(t)[t c(t)-\eta]}\frac{dt}{2\pi i},
\qquad c(t)=c_2t^2+c_4t^4+\cdots.
\tag{22}
\]

Its physical-target limit exists and is exactly

\[
\boxed{\mathcal R(0)=c_2^{-2}
\left[h_4-2\frac{c_4}{c_2}h_2+
\left(3\frac{c_4^2}{c_2^2}-2\frac{c_6}{c_2}\right)h_0\right].}
\tag{23}
\]

This is an actual full-source critical-parameter cancellation, not a constant-source model. The original source-restoration factor is common to all three roots and tends to one at zero target. Every transported root and the limiting branch pieces remain in (22). The constants here are local to the stated auxiliary critical curve and flavour points. No common-factor persistence at nearby noncritical flavours, uniform all-rank supporting-family pressure, or original global incidence follows from (22)–(23).

The full physical source on a larger finite-coset chart also requires the normal determinant and every newly encountered branch. A source estimate alone does not provide that current. Any mixed set outside (3) or (21), and every primitive higher-order current not completed by a proved target construction, remains explicit in the complement.

No structural countermodel is used as a substitute for the physical current in this batch. The selected isolated standard sum remains evaluated by the earlier regulator theorem, while the higher-order mixed current, original global incidence, and nonstandard complement remain unestimated here. The original four-charge entropy equality is not decided by (14).
