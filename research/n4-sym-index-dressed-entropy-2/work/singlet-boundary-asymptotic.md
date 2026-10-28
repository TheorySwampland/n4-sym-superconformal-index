# Scalar-pole completion of the singlet boundary

Date: 2026-10-28. Twelfth analytic batch, after commit `0d46575`. Status: a complete scalar-pole current with an exactly absent local complement and an exponentially small full Gaussian remainder; a compatible finite determinant functional equation; and a separately evaluated macroscopic joint-marker contact. The retained scalar packet and the original endpoint rate remain unresolved. The unit entry and eleventh continuation were reread. No numerical scan, independent review, shared-report edit, commit, or new source cutoff was performed. One exact rational calculation checked the new fixed constants.

## Result

The entire original small-target coefficient is carried by one completed scalar determinant-pole packet. Every transverse determinant pole stays in an explicitly controlled complementary current. No individual residue, gauge configuration, transverse phase, derivative level, or SU term is omitted.

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
H(a)=a_2+a_3+a_4,\qquad w(a)=a_1-2H(a).
\tag{1}
\]

The original coefficient array has an exact decomposition

\[
\boxed{c_N=s_N^{\rm sc}+o_N.}
\tag{2}
\]

Here \(s_N^{\rm sc}\) is the complete crossed scalar-pole current defined in (12). The complementary array has the exact support

\[
\boxed{
o_N(a)\ne0\quad\Longrightarrow\quad
H(a)\ge N^2,
\qquad w(a)\le1-2N^2.}
\tag{3}
\]

Since \(H(\alpha_\star)=1088/3375<1\), the whole complement is identically zero on every sufficiently small original target window, through all sufficiently large integer ranks. Its complete original four-charge Gaussian norm has the quantitative bound

\[
\boxed{
\limsup_N\frac1n\log\|o_N\|_{\kappa,\alpha_\star}
<-590,\qquad\kappa\ge4096.}
\tag{4}
\]

This is an ordinary logarithmic norm estimate, not a negative added-one pressure. Consequently both original local rates equal those of \(s_N^{\rm sc}\) exactly, and both added-one full Gaussian rates agree at every fixed \(\kappa\ge4096\). The rank limit still precedes strong localization.

The same construction evaluates the complete non-scalar pole packet: it vanishes in the target windows and has full Gaussian rate below \(-35\). The scalar packet itself has no improved signed rate. The original complete ceiling remains below \(81/100\), above \(S_\star=8\pi\sqrt2/75\).

The [joint-marker companion](singlet-joint-sector.md) gives another evaluated complete crossing. The entire order-\(\lfloor n/2\rfloor\) Taylor contact of the actual finite carrier at the physical marker \(z=p\) is zero in the target windows and has full Gaussian rate below \(-28\). Its whole remaining contour preserves the original error ceiling. This contact is separate from the scalar-pole packet in (2); no unproved intersection is used.

## Exact finite determinant factor

Keep the full physical source and its original SU factor:

\[
q=xuv/p,\qquad
f_m=x^m+g_m,
\qquad
g_m=(1-x^m)\left[1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}\right],
\]
\[
E(X)=\operatorname{PE}[-f]
=(1-x)e^{-G},\qquad G=\sum_{m\ge1}g_m/m.
\tag{5}
\]

Write

\[
A=p+q-pq,\qquad
L=(1-p)(1-q)f
=x+u+v-xu-xv-uv-p-q+2pq.
\]

Then the complete letter identity is \(f=Af+L\). The [functional companion](singlet-sector-functional.md) proves this identity's coefficient and sector transport, including the entire derivative-bearing background

\[
\mathscr H_N(U,X)
=\operatorname{PE}[Af\,U\otimes U^{-1}].
\tag{6}
\]

Every derivative mode remains in (6). Only the residual finite alphabet \(L\) has lost the two derivative denominators.

Let \(W=U\otimes U^{-1}\), of dimension \(n\). The complete Adams sum of \(\lambda L\) is the finite rational function

\[
\boxed{
R_N(\lambda;U,X)
=\frac{
\det(1-\lambda xuW)\det(1-\lambda xvW)
\det(1-\lambda uvW)\det(1-\lambda pW)\det(1-\lambda qW)}
{\det(1-\lambda xW)\det(1-\lambda uW)
\det(1-\lambda vW)\det(1-\lambda pqW)^2}.}
\tag{7}
\]

This auxiliary \(\lambda\) marks only \(L\); the background (6) is frozen at its physical endpoint. It is distinct from the ordinary-degree marker, which marks the whole \(f\), and from the RH route's odd-source marker. At \(\lambda=1\), the full original integral is exactly

\[
I_N(X)=E(X)\int_{U(N)}\mathscr H_N(U,X)R_N(1;U,X)\,dU.
\tag{8}
\]

The unmarked \(E\) is not replaced by the SU factor of either split source.

## One complete scalar-pole transport

Use the actual complete physical torus

\[
|x|=r_N=e^{-1/\log(N+e)},\qquad
|u|=|v|=|p|=t=\frac14,\qquad |q|=r_Nt.
\tag{9}
\]

All independent phases are retained. For all sufficiently large ranks, \(r_N>3/4\). Choose

\[
\rho_N=\frac{1+r_N^{-1}}2,
\qquad 1<\rho_N<r_N^{-1}<2.
\]

For every unitary gauge matrix, the scalar determinant poles of (7) have modulus \(r_N^{-1}\). The \(u,v\) poles have modulus four, and the double-\(pq\) poles have modulus \(16/r_N\). Thus moving the auxiliary circle from \(|\lambda|=\rho_N\) to \(|\lambda|=2\) crosses precisely the complete scalar determinant family.

Define the literal outer current

\[
\boxed{
O_N(X)
=E\int_{U(N)}\mathscr H_N
\left[\frac1{2\pi i}\oint_{|\lambda|=2}
\frac{R_N(\lambda;U,X)}{\lambda-1}\,d\lambda\right]dU.}
\tag{10}
\]

The inner circle encloses the endpoint pole \(\lambda=1\) and no determinant pole. Cauchy's theorem gives the exact scalar packet

\[
C_N^{\rm sc}(X)
=E\int_{U(N)}\mathscr H_N
\sum_{\lambda\in\mathcal P_x(U,X)}
\operatorname{Res}_{\lambda}
\frac{R_N(\lambda;U,X)}{\lambda-1}\,dU,
\tag{11}
\]

where \(\mathcal P_x\) is the entire scalar family
\(\lambda=(x\,U_i/U_j)^{-1}\), with actual multiplicities. Equivalently, its sum is the outer-minus-inner auxiliary contour integral. This contour definition automatically retains all repeated and confluent poles, including the diagonal multiplicity, and is valid at every gauge matrix without an isolated-residue prescription.

Set

\[
\boxed{S_N^{\rm sc}=-C_N^{\rm sc}.}
\tag{12}
\]

Equations (8)–(11) prove the pointwise identity
\(I_N=S_N^{\rm sc}+O_N\) on (9). Taking the complete original four-variable Cauchy coefficient gives (2). The original index uses its original chamber. The outer array is defined by the displayed actual contours; it is a mixed Laurent current and is not silently reexpanded at the original scalar germ.

The finite rational kernel is uniformly regular on both auxiliary circles. Thus gauge and physical coefficient extraction can be applied to these completed contour integrals. No large-rank saddle statement is used to justify their order.

## Exact support of the whole outer current

The only positive-\(w\) monomial of the full letter is \(x\). Consequently

\[
g=f-x\text{ has }w\le0,\qquad
E=(1-x)E_{w\le0},
\qquad Af\text{ has }w\le0.
\tag{13}
\]

Every original monomial also has nonnegative transverse grade \(H\). These statements follow directly from the geometric derivative expansion: \(w(p)=-2\), \(w(q)=-1\), and every monomial of \(h\) has \(w\le-1\). They retain the complete source.

On \(|\lambda|=2\), invert only the scalar determinant. Since \(\det W=1\) and its eigenvalue multiset is reciprocal,

\[
\frac1{\det(1-\lambda xW)}
=(-\lambda x)^{-n}
\frac1{\det(1-(\lambda x)^{-1}W)}.
\tag{14}
\]

The inverse reference has modulus at most \(2/3\). All other determinant denominators in (7) retain their ordinary convergent expansion. Put

\[
M_N(\lambda;U,X)
=R_N(\lambda;U,X)\det(1-\lambda xW)
=\sum_{k\ge0}M_{N,k}(U,X)\lambda^k.
\tag{15}
\]

Every finite letter in \(L-x\) has \(H\ge1\) and \(w\le-1\). Therefore every monomial in \(M_{N,k}\) satisfies

\[
H\ge k,\qquad w\le-k.
\tag{16}
\]

The expansion in (15) converges absolutely on the outer circle: its non-scalar denominator arguments have modulus at most \(1/2\) or \(1/8\). The finite numerator factors need no continuation.

Expand the remaining scalar factor and the endpoint kernel as

\[
\frac1{\det(1-(\lambda x)^{-1}W)}
=\sum_{d\ge0}h_d[W]\,(\lambda x)^{-d},
\qquad
\frac1{\lambda-1}=\sum_{j\ge0}\lambda^{-j-1}.
\tag{17}
\]

The complete outer auxiliary integral retains only

\[
k=n+d+j\ge n.
\tag{18}
\]

Its background and SU factor have \(H\ge0\), so (16)–(18) prove \(H\ge n\) for every coefficient of \(O_N\). Moreover, the scalar prefactor and inverse scalar term contribute \(w=-n-d\); equation (13) allows at most one additional unit; and (16) gives \(w\le-k\) for the remaining factor. Hence

\[
w\le1-n-d-k\le1-2n.
\]

This proves both assertions in (3). The \(H\ge n\) condition appears only after the entire outer auxiliary angle has been integrated. It is a completed cancellation statement, not a restriction imposed on the original source or gauge domain.

In particular, the entire outer contribution vanishes at every original charge window whose intensive transverse grade stays strictly below one. This local statement is more general than the single target in (1); it does not by itself evaluate the retained scalar packet at any of those centers.

## Complete Gaussian tail of the exterior

The support result alone is not used as a norm estimate. The following complete bound controls all distant charges of the mixed current.

The full source envelope at \(t=1/4\) is

\[
|g_m|\le\frac{64}{3}t^m,
\qquad |f_m|\le1+\frac{64}{3}t^m.
\]

Since \(|A_m|\le2t^m+t^{2m}\), summing every mode gives

\[
\begin{aligned}
\sum_{m\ge1}\frac{|A_mf_m|}{m}
&\le2\log\frac43+
\frac{131}{3}\log\frac{16}{15}
+\frac{64}{3}\log\frac{64}{63}\\
&\le\frac23+\frac{131}{45}+\frac{64}{189}
=\frac{3701}{945}<4.
\end{aligned}
\tag{19}
\]

The non-scalar finite factor in (15) has, on \(|\lambda|=2\), the uniform bound

\[
|M_N(\lambda)|
\le\left[
\frac{(3/2)^4(9/8)}{(1/2)^2(7/8)^2}
\right]^n
=\left(\frac{1458}{49}\right)^n
<32^n.
\tag{20}
\]

The scalar prefactor \((2r_N)^{-n}\) is at most one and may be dropped in this upper estimate. The exact positive scalar partition controls the remaining gauge factor:

\[
\int_{U(N)}
\left|\det(1-(\lambda x)^{-1}W)^{-1}\right|dU
\le Z_N^{\rm sc}((2r_N)^{-1})
\le Z_\infty^{\rm sc}(2/3)<\infty.
\tag{21}
\]

The unmarked \(E=(1-x)e^{-G}\) is uniformly bounded on (9), independently of rank. Also \(|\lambda-1|\ge1\) on the outer circle. Equations (19)–(21) therefore give

\[
\boxed{
\sup_{\text{all physical phases}}|O_N(X)|
\le C\exp[(15/2)n],}
\tag{22}
\]

with a rank-independent \(C\), for every sufficiently large integer rank. This estimates the complete current, not a selected scalar residue.

Put \(\delta_N=-\log r_N\), \(\beta=\log4\), and
\(\lambda_N=(\delta_N,\beta,\beta,\beta)\). The actual Cauchy coefficients of (10) obey, for every \(a\in\mathbb Z^4\),

\[
|o_N(a)|\le C\exp[(15/2)n+\lambda_N\cdot a].
\tag{23}
\]

Complete the original Gaussian square, and use the exact halfspace \(H(a)\ge n\). An exponential tilt of the resulting full lattice Gaussian gives

\[
\boxed{
\limsup_N\frac1n\log\|o_N\|_{\kappa,\alpha_\star}
\le\frac{15}{2}+\beta H(\alpha_\star)
+\frac{3\beta^2}{4\kappa}
-\frac\kappa3
\left(1-H(\alpha_\star)-\frac{3\beta}{2\kappa}\right)_+^2.}
\tag{24}
\]

The shifted Gaussian center is
\(\alpha_\star+\lambda_N/(2\kappa)\); its transverse shift is
\(3\beta/(2\kappa)\). The lattice factor is polynomial in rank, so no physical charge tail has been discarded in (24).

For \(\kappa\ge4096\), elementary rational bounds suffice:

\[
\beta H(\alpha_\star)<\frac{91}{200},\qquad
\beta^2<2,\qquad
1-H(\alpha_\star)-\frac{3\beta}{2\kappa}>\frac23.
\]

Consequently,

\[
\limsup_N\frac1n\log\|o_N\|_{\kappa,\alpha_\star}
<8-\frac{4\kappa}{27}
\le-\frac{16168}{27}<-590.
\tag{25}
\]

This proves (4). Only the weaker support \(H\ge n\) was needed for this certificate; the simultaneous \(w\) restriction in (3) remains available.

## Completed non-scalar packet

The finite determinant is balanced: both its numerator and denominator have five adjoint determinants, and both weight products are \((pq)^3\). Thus

\[
R_N(\lambda)=1+O(\lambda^{-1})
\quad\text{as }\lambda\to\infty.
\tag{26}
\]

On any sufficiently large auxiliary circle enclosing every determinant pole, the endpoint-kernel integral is exactly one. Let \(T_N^{\rm tr}\) denote the full pole packet between \(|\lambda|=2\) and that large circle. It contains the complete \(u,v\), and double-\(pq\) families, with all collisions handled by one common contour. Then

\[
\boxed{T_N^{\rm tr}=B_N-O_N,\qquad
B_N=E\int_{U(N)}\mathscr H_N\,dU.}
\tag{27}
\]

The [functional companion](singlet-sector-functional.md) proves

\[
\operatorname{supp}B_N\subset\{w\le1\},\qquad
\limsup_N\frac1n\log\|B_N\|_{\kappa,\alpha_\star}<-35.
\tag{28}
\]

Its proof uses a common strict physical grading torus and an exact Gaussian halfspace penalty, with every derivative mode retained. Equations (3), (25), and (27) therefore show

\[
\boxed{
T_N^{\rm tr}\text{ is zero in sufficiently small target windows},
\qquad
\limsup_N\frac1n\log
\|T_N^{\rm tr}\|_{\kappa,\alpha_\star}<-35.}
\tag{29}
\]

This is a completed physical-current statement. It does not assign the original-germ coefficients of an isolated \(u\)-pole to the mixed chamber of (10). The original physical contours, the outer contour, and the entire intervening pole families specify the equality (27).

## Transfer of the original rate

For every sufficiently small fixed original charge window around \(\alpha_\star\), equation (3) gives exact eventual equality of arrays:

\[
\boxed{c_N(a)=s_N^{\rm sc}(a)
\quad\text{through every sufficiently large integer rank.}}
\tag{30}
\]

Hence both original local-window rates agree without an error ceiling. For the full Gaussian norm, the two norm triangle inequalities and (25) give, at every fixed \(\kappa\ge4096\),

\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
=\limsup_N\frac1n\log(1+\|s_N^{\rm sc}\|_{\kappa,\alpha_\star}),}
\tag{31}
\]

and the same equality with \(\liminf\). The exponential difference is below one while both augmented norms are at least one, so no clipped threshold is needed for (31).

The [functional companion](singlet-sector-functional.md) also supplies the exact connection to the previously retained positive-sector current. With the ordinary marker \(z\) on the complete source, it writes

\[
I_N(z)=B_N(z)+D_N(z),\qquad
D_N(z)=E\int\operatorname{PE}[zAf\,W]
\bigl(R_N(z)-1\bigr)dU.
\tag{32}
\]

The complete \(B_N(z)\) has the same negative Gaussian bound uniformly for \(|z|\le2\). After the already justified physical prefix, the three-edge current of (32) differs from the old finite carrier's current only by its saved subgravity error. Thus the old boundary, the finite determinant defect, and the complete scalar packet in (12) preserve the same original test through exact coefficient identities. They are not obtained by intersecting unrelated gauge masks.

## A macroscopic physical-marker contact

The [joint-sector companion](singlet-joint-sector.md) evaluates a separate complete contour crossing of the actual finite carrier. Let \(F_N(z;X)\) be that carrier with its existing physical prefix and unmarked SU factor, and put \(K_N=\lfloor n/2\rfloor\). Its full Taylor head about the moving physical point \(z=p\) is

\[
\mathcal H_N(X)
=\sum_{k=0}^{K_N-1}\frac{(1-p)^k}{k!}
\left.\partial_z^kF_N(z;X)\right|_{z=p}.
\tag{33}
\]

The entire head, including every charge shifted beyond the old prefix, has support
\(a_1-H(a)\le n/2+O(N)\).
The target has \(a_1-H(a)=(2287/3375)n+O(1)\). The companion consequently proves exact target-window vanishing and

\[
\boxed{
\limsup_N\frac1n\log
\|\mathcal H_N\|_{\kappa,\alpha_\star}<-28,
\qquad\kappa\ge4096.}
\tag{34}
\]

This is the whole residue of the order-\(K_N\) kernel at \(z=p\):

\[
\operatorname{Res}_{z=p}
\frac{(1-p)^{K_N}F_N(z;X)}{(z-1)(z-p)^{K_N}}
=-\mathcal H_N(X).
\tag{35}
\]

Moving from the saved positive rectangle, which excludes every physical \(|p|\le1/4\), to a fixed outer contour enclosing both \(p\) and one crosses exactly (35). The remaining integral is the entire Taylor tail

\[
\mathcal R_N^{(K)}
=\sum_{k=K_N}^{\lfloor3n/2\rfloor}
\frac{(1-p)^k}{k!}
\left.\partial_z^kF_N(z;X)\right|_{z=p}
=F_N(1)-\mathcal H_N.
\tag{36}
\]

The original array equals the negative of (36) plus the saved \(7/15\) error and the negligible head. Its signed rate is unknown. The order-\(K_N\) kernel can itself have an exponentially large modulus on a contour, so the evaluated contact is not promoted to a small bound for (36).

## Remaining scalar packet

The new completed complements have been evaluated: the auxiliary outer current and complete transverse determinant-pole packet vanish on the target windows and have negative full Gaussian rates, and the entire macroscopic physical-marker contact is also negligible. The scalar family in (11) still includes every repeated pole, gauge configuration, physical phase, and derivative-bearing background.

No signed asymptotic for that family has been obtained. Taking absolute values of individual scalar residues would discard its unresolved confluent and gauge cancellation. The known complete endpoint ceiling below \(81/100\) therefore remains the strongest available upper cap here; no original lower rate, entropy equality, or counterexample follows from this batch.
