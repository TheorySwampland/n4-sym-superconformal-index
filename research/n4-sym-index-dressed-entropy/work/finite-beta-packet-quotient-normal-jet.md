# The actual quotient normal jet and compact packet class

Date: 2026-10-20. The first normal jet at a coincident-packet point is determined by an explicit off-fiber correction to the Fourier determinant. In pair coordinates, let \(G=dL\) be the common odd logarithmic equation and let \(P_{\mathrm o}\) project onto the odd coordinate. The actual quotient block contains \(M_s-LP_{\mathrm o}\), not \(M_s\). Consequently its determinant and the physical reduced source obey

$$
\boxed{
\overline\Delta
=\frac{\displaystyle\prod_{s=1}^{k-1}
\det(\widetilde M_s-LP_{\mathrm o})}
{(2d^2)^{k-1}},
\qquad
\mathcal R=
\frac{\displaystyle\prod_s\det M_s}
{\displaystyle\prod_s\det(\widetilde M_s-LP_{\mathrm o})}.
}
\tag{1}
$$

Here \(\widetilde M_s\) is the original block in the pair basis. On the Bethe curve, \(\mathcal R=1\), but its normal derivative is generally nonzero. The correction is a sum of diagonal inverse-block entries, rather than a product of new inverse determinants.

Together with [whole physical-class transport](finite-beta-packet-full-class-transport.md), this determines the actual quotient source and all its first normal data. The collision charts can be joined to the ordinary packet charts and the physical \(0,\infty\) base charts using explicit Koszul maps and period-gauge homotopies. No unknown harmonic representative or global inverse operator is required. The resulting formula is a complete atlas description of the proper group trace; this note does not evaluate its signed value or give its large-rank asymptotics. The new deductions await independent review.

## Pair coordinate and full source

Take the two packets that coincide at the selected point over \(\lambda=-1\). In a local logarithmic lift write their particles and the third packet as

$$
u_{+,r}=b_r+d_r,\qquad
u_{-,r}=b_r-d_r,\qquad
u_{3,r}=c_r,\qquad 0\le r<k.
\tag{2}
$$

The fixed subgroup shifts in the \(r\)-coordinate are suppressed in this local notation. Remove common translation. For the logarithmic multipliers \(\ell_{\pm,r},\ell_{3,r}\), use

$$
H_r=\frac{\ell_{+,r}+\ell_{-,r}}2,\qquad
G_r=\frac{\ell_{+,r}-\ell_{-,r}}2,\qquad
T_r=\ell_{3,r},
\tag{3}
$$

and remove the one redundant target. The discrete Fourier transforms of the domain and target use the same normalization.

Independent pair swaps give the exact identities

$$
G_r=d_rL_r(b,x,c),\qquad x_r=d_r^2,
\tag{4}
$$

and make the remaining equations invariant in every \(d_r\). The complete source in these target coordinates is

$$
\Omega_G=
\left(\prod_{r=0}^{k-1}d_r^2\right)
U(b,x,c)\,d\boldsymbol b\wedge d\boldsymbol d\wedge d\boldsymbol c.
\tag{5}
$$

The coefficient \(U\) includes the physical elliptic-gamma factors, all source-coordinate determinants, and the exact target-change unit

$$
\det B\prod_{i=1}^{3k-1}
\frac{\ell_i}{1-e^{\ell_i}},
\tag{6}
$$

where \(B\) is the constant matrix selecting (3) from the original independent logarithms. Its first normal expansion is part of the calculation:

$$
\prod_i\frac{\ell_i}{1-e^{\ell_i}}
=(-1)^{3k-1}\left(1-\frac12\sum_i\ell_i+O(\ell^2)\right).
\tag{7}
$$

The older packet-source restriction alone does not include this target-change derivative. The source and target frames in the formulas below are always changed together.

The exact full-class quotient replaces (4) by \(L_r\) and sends (5) to

$$
\boxed{
\overline\Omega
=U(b,x,c)\,
d\boldsymbol b\wedge d\boldsymbol x\wedge d\boldsymbol c.
}
\tag{8}
$$

Its normalization follows from the complementary Koszul map and the finite degree \(2^k\); there is no residual degree factor in (8). The map transports the complete physical cocycle, including its lower Dolbeault terms and its overlap homotopies.

## Off-fiber Fourier block

On the packet fixed surface set

$$
b_r=b,\qquad d_r=d,\qquad c_r=c
\tag{9}
$$

after the fixed subgroup shifts. The common odd target is \(G=dL\). For a nonzero Fourier mode let \(\widetilde M_s\) be the derivative of \((H,G,T)\) with respect to \((b,d,c)\). It is a constant conjugate of \(M_s\), so

$$
\det\widetilde M_s=\det M_s.
\tag{10}
$$

Differentiating \(L_r=G_r/d_r\) at a uniform point gives

$$
\delta L_r
=\frac1d\left(\delta G_r-L\,\delta d_r\right).
\tag{11}
$$

This equality is valid away from the Bethe fiber. Changing the odd domain coordinate to \(x_r=d_r^2\) supplies \(\delta d_r=\delta x_r/(2d)\). Therefore, in the indicated pair order,

$$
\boxed{
\overline J_s=
\operatorname{diag}(1,d^{-1},1)
\left(\widetilde M_s-LP_{\mathrm o}\right)
\operatorname{diag}(1,(2d)^{-1},1),
\qquad
P_{\mathrm o}=\operatorname{diag}(0,1,0).
}
\tag{12}
$$

Thus

$$
\boxed{
\det\overline J_s
=\frac{\det(\widetilde M_s-LP_{\mathrm o})}{2d^2}.
}
\tag{13}
$$

Equation (12) is a formula on the punctured surface. Its extension at \(d=0\) is the derivative of the holomorphic quotient map in the variables \(x_r\), so every entry extends holomorphically there. Equivalently, parity makes the numerator in (13) divisible by \(d^2\) throughout the two-dimensional surface, not only after restriction to the curve.

On the Bethe curve \(L=0\), (13) reduces to the on-curve determinant relation. With the complete-curve factorization \(\det M_s=c_s(\lambda+1)^2/\lambda\), and the local expansion \(\lambda+1=-2F_0(1)d+O(d^2)\), it gives

$$
\left.\det\overline J_s\right|_{d=0,C}
=-2F_0(1)^2c_s.
\tag{14}
$$

The regularity of the complete quotient blocks, including their zero mode, is the geometric input from [the all-\(k\) collision calculation](finite-beta-packet-collision-full-mode.md). No separate invertibility of an even subblock is assumed here.

## Exact reduced source comparison

On the punctured packet surface, first eliminate all nonzero original Fourier modes. In the pair zero-mode coordinates, write the resulting source as

$$
\Omega_{\mathrm o}^{\mathrm{red}}
=S_{\mathrm o}(b,d)\,db\wedge dd.
\tag{15}
$$

This source uses the logarithmic targets \((H,G)\) and includes (6). Its transverse denominator is \(\Delta=\prod_{s\ne0}\det M_s\). Fixed translation and Fourier normalization factors are retained in \(S_{\mathrm o}\).

Instead quotient all pairs first and eliminate the nonzero quotient modes. The quotient fixed surface has coordinates \((b,x=d^2)\), residual targets \((H,L)\), and transverse determinant \(\overline\Delta\) in (1). Its exact source is

$$
\boxed{
\overline\Omega^{\mathrm{red}}
=2^{k-1}\,
\frac{S_{\mathrm o}(b,d)}{d^2}\,
\mathcal R(b,d)\,db\wedge dx,
\qquad x=d^2.
}
\tag{16}
$$

To verify every factor, on the fixed surface the quotient source coefficient before elimination is the original coefficient divided by \(d^{2k}\). Its transverse denominator is the numerator in (1) divided by \((2d^2)^{k-1}\). Their quotient is precisely (16). The same Fourier transforms in source and target cancel their fixed determinants on both routes. The translation convention is also unchanged.

The factor \(2^{k-1}\) in (16) is a comparison between two different partial-elimination routes. It counts the local sign-pattern branches represented by the complete pair quotient. It is not an additional factor in the full trace identity (8). At \(k=1\), (16) is the ordinary one-pair square quotient. At \(k>1\), applying that one-pair rule to one chosen labeled branch would miss this complete-orbit comparison.

The coefficient in (16) is holomorphic at the collision whenever the quotient transverse determinant is a unit there. This follows directly from (8) and the quotient implicit-function theorem. It should be evaluated there through that holomorphic expression, not by separately dividing the punctured factors in (16).

## First normal correction

The matrix determinant lemma gives, wherever the original blocks are invertible,

$$
\det(\widetilde M_s-LP_{\mathrm o})
=\det M_s\,(1-L\psi_s),
\qquad
\psi_s=(\widetilde M_s^{-1})_{\mathrm o\mathrm o}.
\tag{17}
$$

Hence the exact meromorphic correction is

$$
\boxed{
\mathcal R=\prod_{s=1}^{k-1}(1-L\psi_s)^{-1},
\qquad
\mathcal R=1+L\Psi+O(L^2),
\qquad
\Psi=\sum_{s=1}^{k-1}\psi_s.
}
\tag{18}
$$

The expansion is taken normally to \(C\); derivatives of \(\psi_s\) do not enter its first coefficient because \(L|_C=0\).

Use any regular quotient normal coordinate \(h\) and tangent coordinate \(q\), and write

$$
L=h\,\lambda_0(q)+O(h^2).
\tag{19}
$$

Define the naive one-pair quotient of the punctured original source, with its complete-orbit factor retained, by

$$
\widehat\Omega
=2^{k-1}\frac{S_{\mathrm o}}{d^2}\,db\wedge dx
=(\widehat\omega_0+h\widehat\omega_1+O(h^2))\,dh\wedge dq.
\tag{20}
$$

Let the actual quotient source in the same coordinates be
\(\overline\Omega^{\mathrm{red}}
=(\overline\omega_0+h\overline\omega_1+\cdots)\,dh\wedge dq\).
Then

$$
\boxed{
\overline\omega_0=\widehat\omega_0,\qquad
\overline\omega_1
=\widehat\omega_1+\widehat\omega_0\,\lambda_0\Psi.
}
\tag{21}
$$

This is the missing first-normal term. It follows from the exact off-fiber equations and preserves the complex phase. The individual terms on the right can be meromorphic at the collision; their sum is the holomorphic quotient jet. In particular, their poles must not be bounded separately there.

The derivative can also be calculated without a punctured inverse block. If \(\overline\Omega^{\mathrm{red}}=\overline S\,db\wedge dx\), \(h=H(b,x)\), \(q=x\), and \(F=\partial_bH\ne0\), then

$$
\boxed{
\overline\omega_0=\frac{\overline S}{F},\qquad
\overline\omega_1=
\frac{\partial_b\overline S}{F^2}
-\frac{\overline S\,\partial_bF}{F^3}.
}
\tag{22}
$$

Here \(\overline S\) is obtained directly from (8) divided by \(\prod_s\det\overline J_s\), with all fixed normalizations retained. Its logarithmic derivative contains

$$
\partial_b\log U
-\sum_s\operatorname{tr}
\left(\overline J_s^{-1}\partial_b\overline J_s\right).
\tag{23}
$$

At a collision, (22)–(23) are the regular formulas. Equation (21) identifies their relation to the meromorphic ordinary chart.

The source unit (7) contributes its own term
\(-\tfrac12\overline\omega_0\partial_h\sum_i\ell_i\).
It is already included when \(U\) is defined by (5)–(6). It must not be added a second time.

## Reference comparison

The scalar reference previously used on the ordinary packet surface has the same restricted source as the physical one and the denominator \(\Delta\). Convert that reference to the same logarithmic targets and pair coordinates before comparing it with (16). Applying the same quotient factor to physical source and reference preserves the first-jet cancellation:

$$
\partial_h\!\left[
\mathcal R(\widehat\omega_{\mathrm{phys}}
-\widehat\omega_{\mathrm{ref}})
\right]_{C}
=
\partial_h(\widehat\omega_{\mathrm{phys}}
-\widehat\omega_{\mathrm{ref}})_{C},
\tag{24}
$$

because their zeroth-order difference vanishes and \(\mathcal R|_C=1\). Thus the physical source-minus-reference identity in [the packet period calculation](finite-beta-packet-period-character.md) remains valid on their common regular locus.

The full reference jet does change by (21). Moreover, the scalar reference numerator need not vanish to order \(2k\) along the off-curve collision divisor \(d=0\). Its transformed source may therefore remain meromorphic, even though the physical expression (16) is holomorphic. Equation (24) does not authorize deleting those polar terms.

There are two legitimate ways to finish a compact calculation. One can use the actual holomorphic quotient jet (22) on the collision chart and the ordinary reference comparison only outside it, retaining the explicit overlap homotopy. Alternatively, one can keep the meromorphic reference everywhere and include its complete polar comparison with (16). Both are determined by the displayed functions. Merely continuing \(S_{\mathrm o}|_C\) or \(d_k(\lambda)\) does neither.

## Compact atlas and proper trace

Use ordinary packet charts away from the special divisor, the actual simultaneous blowup charts over \(0,\infty\), and the square-quotient charts above \(-1\). The base chart is

$$
u_r=w_r^2\xi_r,
\tag{25}
$$

with the full source and regular transverse block from [physical base extension](finite-beta-packet-base-extension.md). The factor \(w^2\) in each resolved block is the derivative of this actual coordinate change. All source and target units are retained before taking their normal derivatives. No base term is discarded or replaced by a scalar value on the \(\lambda\)-sphere.

For the collision cover, use the explicit period-gauge homotopy in [full-class transport](finite-beta-packet-full-class-transport.md):

$$
\alpha(\rho_1)-\alpha(\rho_0)=D H,\qquad
H=-\int_0^1(\sigma\cdot e)\,
\alpha(\rho_0+t\sigma)\,dt,\qquad
\sigma=\rho_1-\rho_0.
\tag{26}
$$

It makes \(\rho=0\) on an inner collision chart. There the whole class is the holomorphic source (8), so its finite quotient is smooth. Choose quotient coordinates \((t,y)\) with the curve \(y=0\) and \(x_r(t,0)=c_rt\), \(c_r\ne0\). On a transition annulus \(\delta\le|t|\le2\delta\), take the normal tube thin enough that

$$
|x_r-c_rt|<\frac12\min_j|c_j|\delta
\quad\text{for every }r.
\tag{27}
$$

Every \(x_r\) is then nonzero on the whole annulus. Thus the finite map is unramified on the support of the transition homotopy, not just on the reduced curve. Every ramification divisor meeting the supported inner tube lies in the zero-gauge core. This avoids any assertion that an arbitrary invariant smooth function of \(d\) is smooth in \(d^2\).

Regular-factor residues commute with the complementary maps, with changes of the holomorphic source coordinates, and with (26). Consequently these charts and their displayed transition homotopies give one actual proper source class on the resolved complete orbit group. If a single coarse quotient chart is inconvenient, the same construction is a finite compatible atlas, with finite pushforward on its quotient pieces.

There is a fully explicit compact-localization formula for this class. After the regular factors have been eliminated, denote its two-equation representative by \(\alpha^\#\) and its differential by \(D\). The symbol includes the transition terms (26), rather than only the local scalar sources. Choose a cutoff \(\chi\) equal to one near the compact curve and supported in its finite-target tubular neighborhood. Choose any compatible smooth Koszul contraction \(s\) off the curve, satisfying \(\delta s=1\), and put

$$
\mathcal H=s(1+\bar\partial s)^{-1}.
\tag{28}
$$

The exterior series is finite. The proper trace is

$$
\boxed{
\mathfrak T_{\mathrm{group}}
=\frac1{(2\pi i)^2}
\int
\left[
\chi\alpha^\#
+(\bar\partial\chi)\mathcal H\alpha^\#
\right]_{(-2,2)}.
}
\tag{29}
$$

The orientation is the same as the two-equation continuous trace convention. On a compatible finite atlas, the integral means the usual partition-of-unity realization of the displayed class and its explicit overlap homotopies. Equation (29) is independent of the cutoffs and contractions: changing them is a compactly supported \(D\)-homotopy. It includes the whole collision orbit and both physical bases.

For concrete normal integration on a chart, write \(F_1=h\), \(F_2=h\phi\),
\(\Omega=(\omega_0+h\omega_1+\cdots)\,dh\wedge dq\), and
\(\phi=\phi_0+h\phi_1+\cdots\). In the logarithmic convention
\(\alpha=\Omega\exp[-D(\rho_1e_1+\rho_2e_2)]\), put
\(\beta_i=\bar\partial\rho_i\) and \(B=1+|\phi_0|^2\). The normal residue of (28) gives the local Serre density

$$
\begin{aligned}
\eta=dq\wedge\bigg[
&-\frac{\omega_0}{B}
(\beta_2-\overline{\phi_0}\beta_1)\\
&-\frac{\omega_1-\omega_0(\rho_1+\phi_0\rho_2)}{B^2}
\bar\partial\overline{\phi_0}\\
&+\frac{2\omega_0\phi_1\overline{\phi_0}}{B^3}
\bar\partial\overline{\phi_0}
\bigg].
\end{aligned}
\tag{30}
$$

The sign of the first line differs from an \(f_i=1-A_i\) formula because (30) uses logarithmic generators. Formula (7) and the target transformation must accompany that change. One obtains (30) directly as minus the normal residue of \((\mathcal H\alpha)_{\mathrm{top}}\); in particular the model \(\Omega=h\,dh\wedge dq\), \(\phi=q\), \(\rho=0\) has trace one.

Local densities such as (30) are combined with their transported overlap terms in (29). A chartwise scalar source with those overlap terms deleted is not the same class. Only the source zeroth and first normal coefficients, the map zeroth and first normal coefficients, the period coordinates and their first Dolbeault derivatives, and the explicit cutoff derivatives enter this construction.

This yields a practical finite-jet gluing theorem: once the actual quotient and base charts have regular transverse blocks, the ordinary packet data, (8), (12), (22), (25), and (26) determine the complete compact proper trace. No separate punctual collision summand or unspecified global primitive has to be appended. This theorem does not identify one labeled branch with an isolated proper component.

## Quantitative consequence

For an estimate, first perform the regular-factor residues and retain the complete transverse determinant product in the common source coefficient. Then use (22)–(23) on the collision chart, rather than bounding the two meromorphic terms in (21) separately. The additional first-normal correction on an overlap is the sum \(\Psi\) in (18). One should not replace it by a product of \(O(k)\) matrix norm estimates.

The phrase “first normal jet” refers to the quotient variables. If it is reconstructed from original particle coordinates at \(d=0\), a few higher derivatives are needed. Factor each vector zero as \(W(e^{2d_r})/d_r^2\) before differentiating; its first \(x_r\)-derivative uses the original source through order four. A quotient target \(G_r/d_r\), its Jacobian, and the first derivative of that Jacobian use the odd target through order five in the worst case. Mixed derivatives have the same fixed total-order bound. These operations do not require a derivative of order growing with \(k\): the \(k\) known square factors are removed factor by factor, and differentiating their remaining product gives sums of fixed-order logarithmic derivatives. Direct quotient formulas avoid this reconstruction altogether.

If the residual two-dimensional chart transitions, their first normal derivatives, the regular source and map jets, period data, and cutoff derivatives are bounded by \(\exp(O(k\log k))\) after the common coefficient has been extracted, (29)–(30) use no additional uncontrolled norm. The transition homotopy (26) is explicit and has fixed exterior degree after regular elimination. The number of charts and the full finite orbit multiplicity can be accounted for separately; an \(N!\) multiplicity is still \(\exp(O(k\log k))\) at \(N=3k\).

This is a conditional transfer of quantitative atlas estimates to the actual proper trace. It does not prove the required uniform chart estimates, nor a nonzero lower bound. Its role is to remove the previous full-class and first-normal ambiguity from that estimate.
