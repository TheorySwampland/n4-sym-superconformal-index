# A globally matched first-order theta unfolding

Date: 2026-10-28. Fifteenth analytic batch. Status: a new exact first-order unfolding identity and a globally matched formal deformation of the translated critical polygon, awaiting independent review. The exploration entry and fifteenth coordination were read in full. No numerical scan or unchanged certificate was rerun.

The full critical polygon has a first-order deformation that satisfies every original cleared Bethe equation, including the matching at its standard nodes. It is the first variation of an explicit convergent theta series. Its parameter is tied to the physical flavour by one scalar, which is nonzero at every inherited regular cyclic-six critical point. Thus the first-order normal responses on different critical pencils can be matched globally; they need not be selected independently.

The construction is an ambient family of complete degree-$N$ root divisors. It solves the physical equations modulo the square of the deformation parameter. It does not prove an actual Bethe curve at a nonzero parameter, estimate its source or normal product, or construct its original transported current.

## Normalization and statement

Keep the original torus, standard subgroup, and character notation of [the exact theta-pencil theorem](theta-pencil-current.md):

\[
L_0=\mathbb Z+\tau\mathbb Z,
\qquad L_H=\omega(\mathbb Z+\sigma\mathbb Z),
\qquad z=u/\omega,
\]
\[
\eta=u_0\sigma-v_0,\qquad
\kappa=2\pi i u_0,\qquad
d=\operatorname{ord}\chi.
\tag{1}
\]

All sections below are multiplied by the common nonzero Gaussian factor when viewed on the original torus. This factor cancels from the balanced Bethe ratio. Set

\[
q_j(z)=e^{j\kappa z}\theta(z+j\eta),
\qquad \theta(z)=\theta_1(z;\sigma),
\qquad C_\eta=\frac{\theta(\eta)}{\theta'(0)}.
\tag{2}
\]

Every $q_j$ is a section of the same original degree-$N$ line bundle. Its divisor is a translated standard grid. The character is nontrivial, so $C_\eta\ne0$. Fix a regular critical flavour $\alpha_c$, put $\beta_c=\alpha_c/\omega$, and use the actual spectral normalization

\[
\lambda(\alpha)=2\pi i\omega\Lambda_\chi(\alpha),
\qquad \lambda(\alpha_c)=0.
\tag{3}
\]

In particular, $\theta(\beta_c)\theta(2\beta_c)\ne0$. Keep $\tau,H,\chi$ fixed while varying the flavour. For the physical-flavour unfolding below assume $\lambda'(\alpha_c)\ne0$. A general parameter transverse to $\lambda=0$ works in the same way. The finite-order identity itself does not require that derivative to be nonzero.

The raw first-order section is

\[
\boxed{
Q_{a,\rho}=q_0+a q_1
+\rho\left(a^{-1}q_{-1}+a^2q_2\right)
+O(\rho^2).}
\tag{4}
\]

For a fixed finite nonzero $a$, track every simple root of $q_0+a q_1$ in (4). Let $F_\rho(z)$ denote the derivative of the actual logarithmic Bethe row at such a root, at $\rho=0$ and $\alpha=\alpha_c$. The root determines $a=-q_0(z)/q_1(z)$. The main exact identity is

\[
\boxed{F_\rho(z)=\Gamma_{\rm raw}J(z),}
\tag{5}
\]

where $J$ is the actual pencil residual from [the first-order trace calculation](nearby-pencil-trace.md):

\[
A_i(q_0+a q_1;\alpha)-1
=\lambda(\alpha)J(z_i;\alpha).
\tag{6}
\]

The scalar $\Gamma_{\rm raw}$ is independent of $a,z$, and the root label. Its exact normalization is specified below. Therefore the physical flavour choice

\[
\lambda(\alpha(\rho))
=-\Gamma_{\rm raw}\rho+O(\rho^2)
\tag{7}
\]

makes every original row equal to $1+O(\rho^2)$ on every compact regular part of the pencil. The sign in (7) uses the plus sign $q_0+a q_1$ in (4).

## Root-preserving variation and the degree-six clearing

Write $Q_a=q_0+a q_1$ and $P_a=a^{-1}q_{-1}+a^2q_2$. The physical row of a degree-$N$ theta section is exactly

\[
A_Q(z)=-\frac{Q(z+2\beta)Q(z-\beta)^2}
{Q(z-2\beta)Q(z+\beta)^2}
\quad\text{at }Q(z)=0.
\tag{8}
\]

This includes the physical self-factor $R_\alpha(0)=-1$ and all $N$ roots.

For a simple root, the derivative associated with any section variation $P$ includes its root motion. At the critical flavour, the derivative associated with $P=q_1$ is zero because the whole pencil is an exact Bethe branch. Consequently one may add a multiple of $q_1$ to $P_a$ without changing $F_\rho$. Choose the multiple that fixes the root:

\[
\widetilde P_a(w)=P_a(w)-\frac{P_a(z)}{q_1(z)}q_1(w),
\qquad \widetilde P_a(z)=0.
\tag{9}
\]

This proves, rather than assumes, that the stationary-root calculation gives the full physical derivative.

Define the same reduced Wronskians as in the exact pencil identity,

\[
w_v(z)=\theta(z+v)\theta(z+\eta)
-e^{\kappa v}\theta(z+v+\eta)\theta(z),
\]
\[
D(z)=w_{2\beta_c}(z-2\beta_c)w_{\beta_c}(z)^2,
\qquad r=e^{\kappa\beta_c}.
\tag{10}
\]

For a section $Q$, let

\[
\mathcal B_\beta(Q)(z)
=Q(z+2\beta)Q(z-\beta)^2
+Q(z-2\beta)Q(z+\beta)^2.
\tag{11}
\]

Substitution of $a=-q_0(z)/q_1(z)$ in (8) gives the exact clearing

\[
\boxed{
D(z)F_\rho(z)
=r^2\theta(z+\eta)^3
\,D_Q\mathcal B_{\beta_c}(Q_a)[\widetilde P_a](z).}
\tag{12}
\]

Indeed

\[
Q_a(z+v)=\frac{w_v(z)}{\theta(z+\eta)},\qquad
Q_a(z-v)=-e^{-\kappa v}
\frac{w_v(z-v)}{\theta(z+\eta)}.
\]

At the critical flavour the two products in (11) sum to zero at the root, so the logarithmic row derivative equals the linearized sum divided by minus the second product. This gives (12), including its sign.

Equation (12) cancels every shifted-root contact denominator. Its only remaining possible poles on the quotient torus are the endpoint fibers $q_0(z)=0$ and $q_1(z)=0$, coming from the powers of $a$ and the root-preserving correction. It introduces no pole from the root derivative $Q_a'(z)$.

The quotient translations multiply $q_j$ by one common theta multiplier times the $j$th power of the character multiplier. Since $a=-q_0/q_1$ transforms by the inverse character multiplier, the full expression $F_\rho$ is elliptic on $E_\sigma$. Thus $DF_\rho$, once the endpoint poles are removed, is a degree-six theta section with exactly the same multipliers as $D$:

\[
(DF_\rho)(z+1)=(DF_\rho)(z),
\]
\[
(DF_\rho)(z+\sigma)
=e^{-2\pi i(6z+3\eta+3\sigma)}(DF_\rho)(z).
\tag{13}
\]

## Endpoint cancellation from the full product identity

The endpoint cancellation uses the complete original Bethe map. Consider the two-parameter section

\[
q_0+a q_1+b q_{-1}
\tag{14}
\]

near the original standard divisor. Its roots are simple there. Restore the common SU translation if necessary, and let $g_h(a,b)$ be the local logarithmic Bethe row at the root near $h\in H$, with $g_h(0,0)=0$.

Character covariance and pair reciprocity give the exact identities

\[
g_h(a,b)=g_0(a\chi(h),b\chi(h)^{-1}),
\qquad \sum_{h\in H}g_h(a,b)=0.
\tag{15}
\]

Set $j_-(a)=\partial_b g_0(a,0)$. The constant term $j_-(0)$ is the actual inverse-character eigenvalue times its nonzero section-to-root scale. The pair kernel is even, so $\lambda_{\chi^{-1}}=\lambda_\chi=0$ at the critical parameter. Hence $j_-(0)=0$.

Differentiating the second identity in (15) with respect to $b$ gives

\[
\sum_{h\in H}\chi(h)^{-1}j_-(a\chi(h))=0.
\tag{16}
\]

The coefficient of $a$ is $N[a]j_-$, so it vanishes exactly. Therefore

\[
\boxed{j_-(a)=O(a^2).}
\tag{17}
\]

The row derivative $j_2(a)$ for an independent $q_2$ variation is holomorphic near $a=0$. Taking account of the moving root in each derivative, (4) gives

\[
F_\rho(z(a))=a^{-1}j_-(a)+a^2j_2(a)=O(a).
\tag{18}
\]

Here $z(a)=-C_\eta a+O(a^2)$ and $C_\eta\ne0$. Thus $F_\rho$ is holomorphic at $z=0$ and vanishes there. This is stronger than merely canceling its possible pole. The zero comes from the trivial-character coefficient in the complete product of the physical Bethe rows; no isolated equation is discarded.

## Reflection and the exact scalar

Put $Rz=-z-\eta$. The raw sections obey

\[
q_j(Rw)=-e^{-\kappa w-j\kappa\eta}q_{1-j}(w).
\tag{19}
\]

Consequently, if $a_R=e^{\kappa\eta}/a$, then

\[
Q_{a_R}(Rw)=-\frac{e^{-\kappa w}}{a}Q_a(w),
\qquad
P_{a_R}(Rw)=-\frac{e^{-\kappa w}}{a}P_a(w).
\tag{20}
\]

The common exponential cancels from (8), while reflection exchanges the positive and negative shifts. Hence

\[
F_\rho(-z-\eta)=-F_\rho(z).
\tag{21}
\]

This proves the same holomorphic zero at $z=-\eta$. At the critical flavour the exact pencil identity also gives $D(-z-\eta)=D(z)$. Thus $DF_\rho$ is odd under this reflection.

The endpoint argument and (12) show that $DF_\rho$ is a holomorphic degree-six section. Its odd reflection gives four zeros at $-\eta/2+E_\sigma[2]$, with the same multiplier check at the two representatives involving $\sigma$ as in the exact pencil theorem. Its two further zeros are $0,-\eta$. These six zeros are distinct as a divisor from the four reflection-fixed zeros because $\eta$ is not a period. Therefore

\[
DF_\rho=c\,\theta(z)\theta(z+\eta)\theta(2z+\eta)
\tag{22}
\]

for one constant $c$.

The exact residual in (6) is

\[
J(z)=\frac{K_\theta\theta(z)\theta(z+\eta)\theta(2z+\eta)}{D(z)},
\qquad
K_\theta=\frac{r^2\theta(2\beta_c)\theta(\beta_c)^2\theta(\eta)}{\theta'(0)}.
\tag{23}
\]

Its endpoint normalization is

\[
J(z)=z+O(z^2),
\tag{24}
\]

because $D(0)=r^2\theta(2\beta_c)\theta(\beta_c)^2\theta(\eta)^3$. Equations (22)–(24) prove (5), with the exact equivalent formulas

\[
\boxed{
\Gamma_{\rm raw}=F_\rho'(0)
=-\frac{j_-''(0)}{2C_\eta}.}
\tag{25}
\]

This is a finite derivative of the original full Bethe map in the explicit section coordinates (14). It has no inverse normal determinant in its definition.

There is a useful algebraic check on the normal direction itself. At a root of $Q_a$,

\[
\boxed{
\frac{P_a(z)}{q_0(z)}
=C_\eta^2\{\wp(z)-\wp(z+\eta)\}.}
\tag{26}
\]

It follows from $a=-q_0/q_1$ and the elementary theta addition formula. The two neighboring terms in (4) are both necessary for this difference and for the reflected endpoint cancellation.

## Relation to the actual mixed cubic

Suppose $d\ge5$, the primitive inverse pair is the only zero pair at the standard point, and the other actual modes have been eliminated by their nonzero normal block. Use quotient-displacement character coordinates $X,Y$ and the unchanged physical logarithmic output normalization, so that the linear term is $\lambda X$ in the $\chi$ output. Define the actual reduced mixed coefficient $\gamma$ by

\[
G_\chi(X,Y;\alpha_c)=\gamma X^2Y+O(\|(X,Y)\|^4),
\tag{27}
\]

after the pure axes have been identified with their exact theta pencils. Only the coefficient of $X^2Y$ is meant in (27); exact axial terms vanish in these adapted coordinates.

The raw section coordinates have tangent scales

\[
X=-C_\eta a+O(\|(a,b)\|^2),
\qquad Y=C_\eta b+O(\|(a,b)\|^2).
\tag{28}
\]

The section surface (14) satisfies the actual hard equations through total degree two: its pure quadratic pieces lie on the exact pencils, and its mixed quadratic character is trivial and is removed by the fixed SU direction and the exact product identity. Thus the soft coefficient of $a^2b$ agrees with the coefficient after actual hard elimination. This gives

\[
j_-(a)=\gamma C_\eta^3a^2+O(a^3),
\qquad
\boxed{\Gamma_{\rm raw}=-C_\eta^2\gamma.}
\tag{29}
\]

No inference from a hard inverse bound is used. If additional zero directions remain, (25) still defines the exact scalar and (5) still holds, but the two-variable interpretation (27) is not asserted.

The [inherited cyclic-six certificate](cyclic-six-branch-current.md) proves that the actual reduced mixed coefficient is nonzero at every one of its sixteen regular flavour points over the eight moving abscissae. Nonzero input/output rescalings do not change this fact. Its spectral numerator is squarefree and has no common zero with the flavour cubic or pole denominator, so $\lambda'(\alpha_c)\ne0$ there as well. Consequently both scalars needed in (7) are nonzero at all those points. This does not place a spectral zero at the selected physical supporting regulator.

## Convergent cyclic theta family

The raw sections must be normalized before gluing the $d$ edges. Write

\[
d\eta=M+K\sigma,\qquad M,K\in\mathbb Z,
\qquad d\kappa=2\pi iK.
\]

Theta quasiperiodicity gives

\[
q_{j+d}=C_d e^{-d\kappa\eta j}q_j,
\qquad C_d=(-1)^{M+K}e^{-\pi iK^2\sigma}.
\tag{30}
\]

Set

\[
M_d=C_d e^{\kappa\eta d(d-1)/2},\qquad
\widehat q_j=M_d^{-j/d}e^{\kappa\eta j(j-1)/2}q_j.
\tag{31}
\]

Then $\widehat q_{j+d}=\widehat q_j$. A choice of the $d$th root only rescales projective coordinates. The translation operator $f(z)\mapsto e^{\kappa z}f(z+\eta)$ cyclically permutes these sections up to one common scalar.

For $0<|t|<1$ define

\[
\boxed{
\mathcal Q(a,t;z)
=\sum_{j\in\mathbb Z}
a^jt^{j(j-1)/2}\widehat q_j(z).}
\tag{32}
\]

The coefficients $\widehat q_j$ are periodic in $j$, so the series converges normally on every compact subset of $a\in\mathbb C^*$ and on the original torus in a local line-bundle trivialization. It is a genuine holomorphic section of the original degree-$N$ line bundle. The $d$ cyclic sections are linearly independent by their distinct character weights. Their coefficients in (32) do not vanish simultaneously: their finite Fourier transforms are the scalar theta functions

\[
\sum_{j\in\mathbb Z}(\zeta^ka)^jt^{j(j-1)/2},
\qquad k=0,\ldots,d-1,\quad \zeta=e^{2\pi i/d}.
\]

The scalar theta zero set is $\zeta^ka\in-t^{\mathbb Z}$. For $d>1$ the conditions at $k=0,1$ cannot both hold, because $|t|<1$ and $\zeta\ne1$. Thus (32) is never the zero section. It satisfies the exact projective return

\[
\boxed{
\mathcal Q(t^da,t;z)
=a^{-d}t^{-d(d-1)/2}\mathcal Q(a,t;z).}
\tag{33}
\]

Thus its root divisor is well defined on the parameter elliptic curve $\mathbb C^*/t^{d\mathbb Z}$.

Near the $j$th edge, division by the common nonzero projective factor gives

\[
\mathcal Q_j(a,t)
=\sum_{\ell\in\mathbb Z}
a^\ell t^{\ell(\ell-1)/2}\widehat q_{j+\ell}
\]
\[
=\widehat q_j+a\widehat q_{j+1}
+t\left(a^{-1}\widehat q_{j-1}+a^2\widehat q_{j+2}\right)
+O(t^3).
\tag{34}
\]

At $t=0$ these are exactly the translated critical pencils. The two node branches are visible without a punctured expansion. With $t=ab$,

\[
\boxed{
\mathcal Q_j(a,b)
=\sum_{\ell\in\mathbb Z}
a^{\ell(\ell+1)/2}b^{\ell(\ell-1)/2}\widehat q_{j+\ell}.}
\tag{35}
\]

Every exponent in (35) is nonnegative. The series converges near $(a,b)=(0,0)$ and begins

\[
\mathcal Q_j(a,b)
=\widehat q_j+a\widehat q_{j+1}+b\widehat q_{j-1}
+a^3b\widehat q_{j+2}+ab^3\widehat q_{j-2}+\cdots.
\tag{36}
\]

The node is smoothed by the same parameter $ab=t$ at every vertex. Formulas (33)–(36) provide the gluing explicitly, rather than only specifying separate node principal parts.

In the $j=0$ chart, put $a_{\rm raw}=M_d^{-1/d}a$. The first-order term in (34) becomes the raw one in (4) with

\[
\rho=e^{\kappa\eta}t.
\]

Therefore the cyclically normalized scalar is

\[
\boxed{
\Gamma_{\rm cyc}=e^{\kappa\eta}\Gamma_{\rm raw}
=-e^{\kappa\eta}C_\eta^2\gamma.}
\tag{37}
\]

It is the same at every translated vertex. The root scales there have product $-e^{\kappa\eta}C_\eta^2$; the root chosen in (31) contributes reciprocal factors to the two scales and cancels from the product.

## Global first-order physical matching

Choose the actual flavour path by

\[
\boxed{
\alpha(t)=\alpha_c-
\frac{\Gamma_{\rm cyc}}{\lambda'(\alpha_c)}t+O(t^2),
\qquad
\lambda(\alpha(t))=-\Gamma_{\rm cyc}t+O(t^2).}
\tag{38}
\]

Equation (5), translation covariance, and (37) show that all physical rows of (32) are $1+O(t^2)$ on each compact regular open part of every central edge. This includes every root of the degree-$N$ section. It is one common flavour path for the whole polygon.

The node statement is also exact to this order. Near a standard vertex, the original roots remain simple and the original rows are holomorphic in the node coordinates $(a,b)$ from (35); the standard configuration is regular. Along $b=0$, the first-order identity on the adjacent edge makes the row residual divisible by $b^2$. This follows first for $a\ne0$ and then at $a=0$ by holomorphy. The other adjacent edge makes it divisible by $a^2$. Hence

\[
\boxed{A_i-1\in(a^2b^2)=(t^2)}
\tag{39}
\]

on the whole node chart. The same conclusion holds for local logarithms. The mixed cubic is precisely what fixes the nonzero coefficient in (38); it does not produce an unmatched first-order obstruction at a node.

There is a denominator-free formulation at every central contact and multiple-root member. Let $\mathscr D$ be the universal degree-$N$ root divisor of the nonzero sections (32). The projection of this divisor to the parameter family is finite and flat, including repeated-root fibers. The restriction of the holomorphic Hirota section (11) to $\mathscr D$ is therefore represented by a holomorphic section of a rank-$N$ bundle. On the dense simple regular locus, the physical calculation proves that this restriction is divisible by $t^2$. Its coefficients extend holomorphically in each edge chart; the node calculation gives the same statement in the charts (35). Thus

\[
\boxed{
\left.\mathcal B_{\alpha(t)}(\mathcal Q)\right|_{\mathscr D}
=0\pmod{t^2}.}
\tag{40}
\]

The finite-flat restriction retains multiplicities and the root-divisor jets at multiple-root fibers. Equation (40) is an identity for the cleared equations. It does not compute the full Bethe normal-residue jet, assign an isolated-root residue at a contact, or turn a meromorphic physical source into a holomorphic one.

This is a globally matched first-order Bethe deformation of the entire translated polygon. It proves the vanishing of its first-order gluing obstruction. No identity modulo $t^3$, no all-orders lifting, and no convergent physical Bethe smoothing at $t\ne0$ has been established.

## Original source and current scope

The sections (32) have a fixed original degree-$N$ line bundle. Their full Abel class, hence the local SU constraint after a common translation, is unchanged exactly. Root permutations and original-period carries must still be followed on this family. The exact full gamma automorphy is

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_iA_i(u)^{k_i}.
\tag{41}
\]

On the formal first-order solution it gives unit source carry modulo $t^2$ wherever the meromorphic products are defined. It gives no exact unit carry at a nonzero $t$ until actual Bethe equations are solved there. The separate [cycle trace calculation](nearby-pencil-trace.md) retains the exact unit gamma and hard-density holonomy on closed ordinary target fibers in the cyclic character sector; it is consistent with (41), and does not remove its target restrictions.

No normal inverse was used in the proof of (5) or (40). Additional normal degeneracies, independent soft characters, contact poles, and their excess currents therefore have not been excluded. They return as coupled equations and densities in any second-order lifting or residue construction. The nonzero mixed coefficient at the cyclic-six test points fixes (38), but provides no uniform normal determinant on the whole family or on the actual rank-dependent physical regulator.

A nearby full-current statement still has to retain the full gamma numerator, every normal factor, all unfolded roots and contacts, and the original level, side, deleted-corner, physical-base, proper-face, and transport currents. The ambient parameter curve (32) does not supply their incidence or their amplitude. The original basic cap with positive pressure remains part of that separate problem.

The new endpoint is the exact all-root identity (5), its nonzero normalized coefficient at the inherited cyclic-six points, and the globally matched first-order cleared solution (40). The first nontrivial unanswered lifting problem is now the complete order-$t^2$ obstruction on this family, followed by its source, normal-density, and original-current estimate.
