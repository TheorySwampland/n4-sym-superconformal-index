# Analytic hard elimination with the complete retained source

Date: 2026-10-22. The actual hard subset from the uniform wall spectral decomposition has a common analytic elimination tube while all soft characters remain as variables and equations. Its radius is at least \(\exp[-C(H+\log^2(k+1))]\). On that tube the complete partial-residue source, including its growing-order jets and physical period corrections, has the source bound required by the single-pair toric interface.

The bound applies to ordinary charts, the actual weighted physical bases, and the complete pair-collision quotient. The source normalization keeps the factor \(F^{d+1}\) on an ordinary chart and the corresponding \(d+1\) powers of the resolved base and collision units. No soft determinant or soft equation is divided out. This is a source and regular-elimination result; it supplies no isolating collar for the remaining nonlinear target. These deductions await independent review.

## Statement and retained dimension

Use the physical cyclic wall parameters and actual regulator of [the sublinear soft-set theorem](finite-beta-cyclic-sublinear-soft-set.md). In particular,

\[
N=3k,\qquad \delta_k=\frac{\beta}{9k^2},\qquad
\omega=\frac wk,\qquad H=\frac{k\,\operatorname{Im}\tau}{|w|^2},
\qquad 5\mid m,\quad w=m\tau+r.
\tag{1}
\]

Let \(\mathscr S\) be its transpose-invariant soft set, let \(d=|\mathscr S|\), and put

\[
\mathscr H=\{1,\ldots,k-1\}\setminus\mathscr S,\qquad
h=|\mathscr H|=k-1-d,\qquad q=2+3d.
\tag{2}
\]

Thus \(3h\) variables are eliminated and \(q\) variables remain after removing common translation. The two zero-mode coordinates are both retained. The soft set consists of complete three-dimensional Fourier blocks; no choice of eigenvector within one of these blocks is needed.

The hard spectral input is

\[
\left|\log\left|\prod_{n\in\mathscr H}c_{k,n}\right|\right|
\le Ck\log(k+1),\qquad
e^{-C\log^2(k+1)}\le |c_{k,n}|\le k^C.
\tag{3}
\]

On every chart of the actual wall atlas there are Fourier coordinates
\((x,y)\in\mathbb C^{3h}\times\mathbb C^q\), centered at the packet curve, such that the selected hard equations have a unique holomorphic graph

\[
G_{\mathscr H}(x,y)=0
\quad\Longleftrightarrow\quad x=X(y),
\qquad \|y\|_\infty<2\rho_k,
\tag{4}
\]

inside the specified hard-variable tube. Uniformly over the wall label and chart,

\[
\boxed{\rho_k\ge
\exp[-C(H+\log^2(k+1))].}
\tag{5}
\]

The actual \(q\) remaining equations are
\[
f(y)=G_{\rm retained}(X(y),y);
\tag{6}
\]
they are all kept. Let \(\Sigma(y)\,dy_1\wedge\cdots\wedge dy_q\) be the complete holomorphic source obtained by this hard partial residue in the inherited physical source and target frames. Then

\[
\boxed{\sup_{\|y\|_\infty<2\rho_k}|\Sigma(y)|
\le \exp[Ck\log(k+1)].}
\tag{7}
\]

After an inessential fixed shrink of \(\rho_k\), the holomorphic source, logarithmic target unit, retained target, and complete local period and cutoff representative have the following growing-order allowance:

\[
\boxed{
\log\|\text{retained source and transport data through order }L\|
\le Ck\log(k+1)
+CL\,[H+\log^2(k+1)+\log(L+1)].
}
\tag{8}
\]

Here the norm is the sum of absolute coefficient norms in the chosen local Fourier and Koszul frames. It can use ordinary real derivatives; factorial-normalized holomorphic coefficients satisfy the smaller Cauchy bound below. Formula (8) includes the lower Dolbeault components of the transported source, but excludes a contraction by the unresolved target \(f\).

For heights below the fixed small-nome threshold, the selected soft set is empty and the established compact-modulus atlas gives the same result. The argument below concerns \(H\) above that fixed threshold, where the actual horizontal wall flavor is near one of the four primitive fifth roots.

## Analytic input from the physical factors

The wall geometry in [the controlled-wall trace](finite-beta-cyclic-controlled-wall-trace.md) is uniform for

\[
A=A_0e^\nu,\qquad A_0^5=1,\quad A_0\ne1,\qquad
\nu=-\frac{\beta}{18kw},\qquad |P|=e^{-2\pi H}.
\tag{9}
\]

Its geometric conclusions use this actual flavor and the nome, independently of whether the full spectrum is quantitatively controlled. In particular, the branch separation, residual normal coordinate, weighted base chart, and complete pair quotient have coordinate and inverse bounds \(k^Ce^{CH}\). The ordinary chart excludes base and collision cores of radius at least \(k^{-C}e^{-CH}\).

These bounds give a common analytic, rather than merely fixed-order smooth, input. In the local particle coordinates before hard elimination, choose

\[
a_k\ge k^{-C}e^{-CH}.
\tag{10}
\]

On an ambient polydisk of radius \(a_k\), the resolved Bethe logarithms are holomorphic. After factoring the explicit physical base poles or pair vector zeros, the physical source coefficient is a nonvanishing holomorphic unit \(U\). With \(\ell^\infty\) operator norms, one can arrange

\[
\|DG\|+\|D^2G\|+\|D\log U\|
\le M_k,\qquad M_k\le k^Ce^{CH}.
\tag{11}
\]

The constants in (10)--(11) are independent of the number of retained variables.

To verify the analytic assertion, use the physical product rather than a bound on its absolute value. Each Bethe logarithm is a sum of \(O(k)\) logarithms of fixed-nome theta factors. The physical numerator is a product of \(O(k^2)\) fixed-nome gamma factors and explicit coordinate and target units. On representatives in a fixed annulus, their zero and pole divisors form a fixed finite list of elliptic translates. A clearance \(\epsilon\) from those divisors bounds their logarithmic derivatives by a fixed power of \(\epsilon^{-1}\). The quotient geometry gives \(\epsilon\ge k^{-C}e^{-CH}\). Summing the derivatives and changing Fourier coordinates introduces only powers of \(k\).

At a physical base, the cross-triple divisors have polynomial clearance independently. Indeed the actual additive flavor is

\[
\alpha_\delta
=-\frac25+\frac{\tau+1/10}{18k^2},
\tag{12}
\]

so its two coefficients in the original lattice have denominator dividing \(180k^2\). A nonzero difference of the finitely many flavor classes and torsion points therefore has fixed-lattice distance at least \(k^{-C}\). The self-triple pole and its blowup Jacobian are canceled exactly, leaving the nonzero factor \(1/\xi_r\) and regular physical units.

At a pair collision, factor each vector zero before passing to the squares. The even source and the odd target divided by the difference have convergent power series in each square. A polydisk in those square variables has radius a fixed power of the original difference radius, still of the form (10). Cauchy estimates for these convergent series give (11). This operation does not differentiate a product to an order proportional to \(k\).

The logarithmic target factor

\[
u_\ell=\prod_{i=1}^{3k-1}\frac{\ell_i}{1-e^{\ell_i}}
\tag{13}
\]

is included in \(U\). The logarithms vanish at the packet. Shrinking (10) by a power of \(k\) keeps every \(\ell_i\) in a fixed disk where each factor in (13) is a holomorphic unit. Its logarithmic derivatives obey (11) as well.

This derivation is the reason an estimate through arbitrary order can use one common analytic radius. It does not extrapolate a fixed-\(J\) estimate with an unknown dependence on \(J\).

## Uniform hard inverse

At a packet point, the selected hard Jacobian
\[
\mathcal A=\partial_xG_{\mathscr H}(0,0)
\tag{14}
\]
is block diagonal in the nonzero characters. Each block has fixed size three. On an ordinary chart its determinant is
\[
\det L_n=c_{k,n}F(\lambda),\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{15}
\]
The ordinary chart clearance gives \(e^{-CH}k^{-C}\le |F|\le k^Ce^{CH}\). The entries have bounds (11), so fixed-size adjugates and (3) give

\[
\|\mathcal A^{-1}\|_\infty
\le B_k,\qquad
B_k\le \exp[C(H+\log^2(k+1))].
\tag{16}
\]

The same bound holds in the physical base and complete pair quotient. Their exact hard block determinants are respectively

\[
\det\widetilde L_n^{\rm base}=\omega^3c_t(A,P)c_{k,n},
\qquad
\det\overline J_n^{\rm pair}=-2F_0(1)^2c_{k,n},
\tag{17}
\]

at the resolved point. Here \(c_t\) and \(c_t^{-1}\) are bounded, and \(F_0(1)^{\pm1}\) have polynomial bounds. The nearby block entries are holomorphic with (11). No separate even subblock of \(\overline J_n^{\rm pair}\) is inverted.

Changing between a unitary Fourier transform and the inherited cofactor convention changes the \(\ell^\infty\) norms by a power of \(k\). Assembling the \(3h\)-dimensional inverse therefore preserves (16), instead of multiplying \(h\) inverse bounds.

## Quantitative implicit graph

The character decomposition gives
\[
G_{\mathscr H}(0,0)=0,\qquad
\partial_yG_{\mathscr H}(0,0)=0.
\tag{18}
\]
In fact the hard equations vanish on the two-dimensional fixed packet surface. The second identity in (18) also covers all retained soft characters, because the linearized map preserves characters.

Choose

\[
\rho_k=c\,k^{-C_1}
\min\{a_k,(B_kM_k)^{-1},M_k^{-1}\},
\tag{19}
\]

with a sufficiently small fixed \(c\) and a sufficiently large fixed \(C_1\). This has the lower bound (5), even after any fixed number of further such shrinks.

For \(\|y\|_\infty<2\rho_k\), apply contraction to

\[
x\longmapsto x-\mathcal A^{-1}G_{\mathscr H}(x,y).
\tag{20}
\]

Equations (11), (18), and (19) show that it maps a hard-variable ball of radius \(O(\rho_k)\) to itself and has derivative norm at most \(1/2\). The resulting graph is holomorphic and obeys

\[
\|X(y)\|_\infty\le C B_kM_k\|y\|_\infty^2,\qquad
\|DX(y)\|_\infty\le1,\qquad
\|(\partial_xG_{\mathscr H})^{-1}\|_\infty\le2B_k.
\tag{21}
\]

All dimension factors in Taylor sums have already been included in the \(\ell^\infty\) operator bound (11); since the dimension is at most \(3k-1\), they cost only powers of \(k\). Uniqueness makes the graph equivariant under the actual cyclic action. It need not coincide with the packet surface when the soft variables are nonzero.

At every zero of the full Bethe system in this tube, the hard coordinates equal \(X(y)\), and the remaining equations are precisely (6). Thus the construction retains any nearby companion branch lying in the tube. It makes no assertion about the zero set on its boundary.

## Source comparison before taking norms

Include all coordinate and target determinants in the physical coefficient \(U\). The hard partial-residue source is exactly

\[
\Sigma(y)
=\left.
\frac{U(x,y)}{\det\partial_xG_{\mathscr H}(x,y)}
\right|_{x=X(y)}.
\tag{22}
\]

The denominator in (22) has only the hard equations. Let \(U_0=U(0,0)\). On the common tube,

\[
\left|\log\frac{U(X(y),y)}{U_0}\right|\le C,
\tag{23}
\]

after the fixed shrink in (19), because the logarithmic derivative of the complete product obeys (11). This comparison remains valid when \(U_0\) itself is exponentially small.

Likewise write
\[
\partial_xG_{\mathscr H}(X(y),y)=\mathcal A(I+E(y)),
\qquad \|E(y)\|_\infty\le\tfrac12.
\]
Since this matrix has size \(3h\le3k\),
\[
e^{-Ck}\le|\det(I+E(y))|\le e^{Ck}.
\tag{24}
\]

Consequently

\[
\boxed{
\sup_{\|y\|_\infty<2\rho_k}|\Sigma(y)|
\le e^{Ck}\left|\frac{U_0}{\det\mathcal A}\right|.
}
\tag{25}
\]

The exact source and determinant are compared at the same packet point before either is estimated. Bounding their absolute values separately would introduce an unnecessary \(kH\) contribution and would not prove (7).

## Ordinary normalization and height budget

Set
\[
C_{\mathscr H}=\prod_{n\in\mathscr H}c_{k,n},
\qquad B_{\mathscr H}=\frac{kK_{k,s}}{C_{\mathscr H}}.
\tag{26}
\]

The wall source theorem and (3) give
\[
\log|B_{\mathscr H}|\le Ck\log(k+1).
\tag{27}
\]

In the inherited additive cofactor frame, the packet restriction of (22) is exactly

\[
\boxed{
\Sigma|_C=B_{\mathscr H}F(\lambda)^{d+1}.
}
\tag{28}
\]

Indeed the numerator is \(K_{k,s}F^k\), while the eliminated determinant is \(C_{\mathscr H}F^h\); their exponent difference is \(k-h=d+1\). The common translation normalization is the same factor \(k\) as in the full packet reduction. Equation (28) does not require invertibility of a selected soft coefficient.

The ordinary atlas has \(|F|\le k^Ce^{CH}\), so (25)--(28) give

\[
\log\sup|\Sigma|
\le Ck\log(k+1)+C(d+1)(H+\log(k+1)).
\tag{29}
\]

For the actual selected set, this extra cost is harmless. In the intermediate region,
\[
d\le C\sqrt{k}\log(k+1),\qquad H\le C_0\log(k+1);
\]
in the deep region,
\[
d\le5m,\qquad mH=\frac{ky\,m}{|w|^2}\le Ck.
\]
Thus, uniformly for sufficiently large \(k\),

\[
\boxed{
dH\le Ck,\qquad
d\log^2(k+1)\le Ck\log(k+1),\qquad H\le Ck.
}
\tag{30}
\]

Combining (29) with (30) proves (7) on ordinary charts. The factor in (28) has been bounded with its actual exponent, not suppressed.

## Physical base normalization

Let \(c_0\) and \(c_t\) be the actual double-zero and simple-pole coefficients of the reduced multiplier, and put \(g=c_0c_t\). They and their inverses are bounded in (9). Use the normalized actual base coordinates

\[
w^{\rm phys}=\omega\zeta,\qquad
\xi^{\rm phys}=(g/\omega)\eta,
\tag{31}
\]

and the same \(\omega\) scale for each nonzero center coordinate. The physical simultaneous blowup has canonical Jacobian \(\prod_r(w_r^{\rm phys})^2\). It cancels the actual scalar poles before any partial residue.

On the packet curve,
\[
\lambda=c_0\zeta^2[1+O(\zeta)],\qquad
E_{\rm b}(\zeta)=c_0\zeta^2F(\lambda(\zeta)),\qquad E_{\rm b}(0)=1.
\tag{32}
\]
The function \(E_{\rm b}\) is a holomorphic unit on the base core.

Before the scaling (31), eliminating only \(h\) blocks leaves
\(B_{\mathscr H}[(w^{\rm phys})^2F]^{d+1}\).
The zero-mode canonical form acquires the factor \(g\), and each retained three-dimensional nonzero mode acquires \(\omega g\). Hence the normalized base source has the exact curve anchor

\[
\boxed{
\Sigma_{\rm b}|_C
=B_{\mathscr H}\,
\omega^{3d+2}c_t^{d+1}E_{\rm b}(\zeta)^{d+1}.
}
\tag{33}
\]

The Fourier and orientation conventions in (33) are inherited from (28); a fixed relabeling transports its known phase as well. At the base, (33) is \(B_{\mathscr H}\omega^{3d+2}c_t^{d+1}\). In particular the partial reduction leaves \(d+1\) copies of the base unit. The single factor \(\omega^2c_t\) of the full reduction is recovered only when \(d=0\).

The logarithm of the extra factor in (33) is bounded above by \(C(d+1)\log(k+1)+C(d+1)H\). Equations (10)--(25) apply to the actual holomorphic resolved source and map, using the first determinant in (17). Therefore (7) also holds on both the zero base and its inverse pole base.

## Complete pair quotient

Write \(\chi_r\) for the \(k\) matched particle differences and \(x_r=\chi_r^2\). The actual logarithmic target has the exact form

\[
(H,T,G),\qquad G_r=\chi_rL_r(b,c,x).
\tag{34}
\]

The physical vector zeros give a source factor \(\prod_r\chi_r^2\). The complementary Koszul map and the finite square trace transport the entire physical class to the holomorphic quotient target \((H,T,L)\) and its holomorphic source. They include all sign branches and source-weighted strata. No assertion that a chosen labeled branch is the complete local group is used.

On the packet curve, all \(\chi_r=\chi\), and the exact hard quotient determinant is
\[
\prod_{n\in\mathscr H}\det\overline J_n
=C_{\mathscr H}
\left[\frac{F(\lambda)}{2\chi^2}\right]^h.
\tag{35}
\]

In the paired source and target convention of [the quotient normal-jet identity](finite-beta-packet-quotient-normal-jet.md), the quotient source before hard elimination is the ordinary physical coefficient divided by \(\chi^{2k}\). Thus the inherited partial source has curve anchor

\[
\boxed{
\Sigma_{\rm p}|_C
=2^h B_{\mathscr H}
\left[\frac{F(\lambda(\chi))}{\chi^2}\right]^{d+1}.
}
\tag{36}
\]

Every fixed zero-mode frame factor is carried on both sides of (36). The unit satisfies

\[
\frac{F(\lambda(\chi))}{\chi^2}
\longrightarrow -4F_0(1)^2,
\tag{37}
\]

and \(F_0(1)^{\pm1}\) have polynomial bounds. The factor \(2^h\) is the exact comparison between these partial-elimination routes. It is not a new orbit multiplicity appended to the complete finite trace. For \(d=0\), (36) gives the established \(2^{k-1}\) full quotient comparison.

Off the curve, the quotient map retains the correction \(M_n-LP_{\rm o}\); equation (35) is not substituted for that actual map before differentiation. Equations (10)--(25) apply directly to the holomorphic quotient functions. They give (7), since the extra logarithmic cost in (36) is at most \(Ck+C(d+1)(H+\log(k+1))\).

The transition to an ordinary chart can be made étale on the whole retained tube. In a quotient curve parameter \(t\), the packet has \(x_r(t,0)=t\), after a fixed unit normalization. The hard graph and the geometric coordinate bounds give
\[
\max_r|x_r(t,y)-t|
\le \exp[C(H+\log^2(k+1))]\|y_{\rm normal}\|_\infty.
\tag{38}
\]
Choose a transition annulus \(\delta\le|t|\le2\delta\), where
\(\delta\ge k^{-C}e^{-CH}\), and shrink the full retained normal radius so that the right side of (38) is at most \(\delta/2\). Every \(x_r\) is nonzero throughout that annulus. The resulting radius still satisfies (5). The inner ramification region uses the holomorphic quotient representative; every period and target-unit transition is placed on this entire étale annulus.

## Arbitrary-order source and period data

Cauchy's estimate on the common polydisk, using (7), gives

\[
\left|\frac{\partial^\alpha\Sigma}{\alpha!}\right|
\le \exp[Ck\log(k+1)]\,\rho_k^{-|\alpha|}.
\tag{39}
\]

The remaining holomorphic targets and logarithmic target units have the same type of estimate. In particular, (39) holds when \(|\alpha|\) grows with \(k\); it does not use a fixed-order implicit differentiation formula.

For the full physical class, choose the original period representatives linear in the additive particle coordinates. Their pullbacks to \(x=X(y)\) have real-analytic extensions in independent holomorphic and antiholomorphic variables on a fixed shrink of the common polydisk. The integer coefficients of a reduced period representative have polynomial size in \(k\). The corresponding source character is an exact integer power of a Bethe character. An additional polynomial or \(e^{-CH}\) shrink of (19) keeps the product of that exponent with its logarithmic target displacement bounded.

Regular-factor trace carries these source transitions to the retained target complex. In the straightened coordinates \((G_{\mathscr H},y)\), only its \(q\) retained generators remain. Its local period data have size at most
\[
\exp[C(H+\log^2(k+1))].
\tag{40}
\]
This uses the assembled hard inverse (16), not a product of its \(h\) block norms. A local period flattening is the exact homotopy

\[
\alpha_f(\Sigma,\varpi+\sigma)-\alpha_f(\Sigma,\varpi)
=D_f\left[
-\int_0^1(\sigma\cdot e)\,
\alpha_f(\Sigma,\varpi+t\sigma)\,dt
\right].
\tag{41}
\]

It divides by no retained equation. The logarithmic target-unit replacement is likewise accompanied by the exact primitive
\[
u_\ell(\ell)-u_\ell(0)
=\sum_i\ell_i\int_0^1\partial_i u_\ell(t\ell)\,dt.
\tag{42}
\]
Thus both units and all their annular corrections remain in the represented class.

Use a product of fixed Gevrey-two cutoffs rescaled to \(\rho_k\). Its order-\(L\) derivatives are bounded by
\[
C^L(L!)^2\rho_k^{-L},
\tag{43}
\]
up to the polynomial-in-\(q\) choices of differentiated components. The reduced exterior exponential has degree at most \(q\). Its undifferentiated coefficient cost is bounded by
\[
Cq[H+\log^2(k+1)+\log(q+1)]
\le Ck\log(k+1),
\tag{44}
\]
using (30). Applying \(L\) derivatives to its products, to (41)--(42), and to the cutoffs adds at most
\[
CL[H+\log^2(k+1)+\log(L+1)].
\tag{45}
\]
For example, the factorials at total order \(L+q\) can be bounded using
\((L+q)!\le2^{L+q}L!q!\); the \(q!\) contribution belongs to (44).

These estimates prove (8). They also show why the exterior degree after hard elimination must be \(q\), not the original \(3k-1\). In a collision core the period gauge is flattened before finite trace; on its étale annulus the complementary transformation transports every component. On ordinary and base overlaps, regular-factor residues commute with the same source and target transformations. Their retained coordinate and target changes have size \(q\), so their determinant and complementary-minor costs are bounded by (44). Constant hard-block frame factors are already in the normalized scalar (22), rather than estimated again on overlaps.

## Consequence and remaining target problem

Equations (5) and (7) verify the common analytic radius and source hypotheses (25)--(26) of [the single-pair toric interface](finite-beta-wall-single-mode-toric-trace.md) for the actual selected hard subset. They apply more generally with every character in \(\mathscr S\) retained. A further elimination of directions inside a retained block requires its own quantitative inverse; it is not part of this theorem.

For any proposed trace construction whose total source and cutoff order is \(L\), its source contribution now has the explicit cost (8). For example, the prospective budget \(L=O(kd)\) remains subquadratic in the unbounded-label wall region: the deep range has \(d=O(m)\), giving \(kdH\le Ck^2/|w|=o(k^2)\) when \(|w|\to\infty\), while the intermediate range has \(H=O(\log k)\) and \(d=O(\sqrt{k}\log k)\), giving \(O(k^{3/2}\log^3 k)=o(k^2)\). The bounded-label wall groups already have their separate complete trace theorem.

An analytic tube on which the hard equations can be eliminated is not an isolating tube for the full Bethe zero set. The retained equations (6) can have small coefficients, additional branches, or positive-dimensional zero sets. No lower bound for them on a boundary has been proved here. The remaining task is a complete nonlinear soft-target construction or proper-group argument with an adequate collar, including all coupled soft characters. The common source radius and growing-order source budget no longer have to be assumed.
