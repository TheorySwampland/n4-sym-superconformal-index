# Complete local Bethe residue group

Date: 2026-10-28. Status: exact analytic consequence of the full physical rank-three kernel, awaiting independent review. The entry and current report were reread for this continuation. This is a complete local grouping result; it does not evaluate the original global index current or establish an entropy bound.

Near the actual scalar common-zero configuration, the multiplicity-two base point and its moving ordinary Bethe root form an exactly evaluable closed residue group. Its combined residue has a nonzero pole when the twist is removed along an open cone of directions. Thus the singularity of the previously isolated base residue is not canceled merely by adding every neighboring twisted root. The group must still be combined with the assigned branch and cap currents of the original contour.

## Full physical germ

The physical kernel and its local divisor are imported from [the pinned Bethe-current closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md), read at `fa83ee2`. Keep

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},
\qquad tv^2=p^2.
\tag{1}
\]

Here \(0<\delta<\beta\); the original rank-three regulator \(\delta=\beta/9\) is included. Let \(\Gamma(z)=\Gamma_e(z;p,p)\), \(\theta(z)=\theta(z;p)\), and

\[
W(z)=\frac{\Gamma(tz)\Gamma(t/z)
\Gamma(vz)^2\Gamma(v/z)^2}
{\Gamma(z)\Gamma(1/z)},
\]
\[
\mathcal R(z)
=-z\frac{\theta(tz)\theta(vz)^2}
{\theta(t/z)\theta(v/z)^2}.
\tag{2}
\]

These are the full elliptic functions; no source mode or physical factor is removed. Put \(a=p/v\), so \(t=a^2\), and use quotient coordinates

\[
z_0=1,\qquad z_1=te^u,\qquad z_2=ae^w.
\tag{3}
\]

The point \((u,w)=(0,0)\) lies in the original one-period polyannulus. The pair multiplier has

\[
\mathcal R(te^u)=\frac{c_t}{u}\,r_t(u),
\qquad
\mathcal R(ae^w)=c_a w^2r_a(w),
\qquad r_t(0)=r_a(0)=1,
\tag{4}
\]

where \(c_t,c_a\ne0\) and the two \(r\)'s are analytic units. Write \(c=c_tc_a\ne0\). The exact quotient multipliers are

\[
A_1=\frac{a_0(u,w)(u-w)^2}{u},
\qquad
A_2=\frac{b_0(u,w)w^2}{(u-w)^2},
\]
\[
a_0(u,w)=c\,r_t(u)r_a(u-w),
\qquad b_0(u,w)=\frac{r_a(w)}{r_a(u-w)}.
\tag{5}
\]

The cleared full physical twisted form is therefore exactly

\[
\Psi_{\kappa_1,\kappa_2}
=\frac{p_0(u,w)(u-w)^2}{f_1f_2}
\frac{du\,dw}{(2\pi i)^2},
\tag{6}
\]
\[
f_1=u-\kappa_1a_0(u,w)(u-w)^2,
\qquad
f_2=(u-w)^2-\kappa_2b_0(u,w)w^2,
\tag{7}
\]

with the analytic unit

\[
p_0(u,w)
=u\,W(te^u)W(ae^w)W(ae^{u-w}),
\qquad p_*:=p_0(0,0)\ne0.
\tag{8}
\]

For an explicit physical normalization, put

\[
K_t=\lim_{u\to0}uW(te^u).
\]

Then \(p_*=K_tW(a)^2\), and all factors in

\[
\frac{p_*}{2c}
=\frac{K_tW(a)^2}{2c_tc_a}
\tag{9}
\]

are fixed nonzero limits of the full displayed elliptic kernel. This fixes the phase of the result below; it is not an unspecified normalization of a toy local model. The logarithmic coordinate map (3) has unit Jacobian for the two normalized gauge differentials.

The exact physical continuous Bethe branch at \(\kappa_1=\kappa_2=1\), proved from the degree-three elliptic divisor in the pinned note, implies

\[
\partial_wb_0(0,0)=-2c.
\tag{10}
\]

Indeed, solving \(f_1=0\) at this twist gives \(u=cw^2+O(w^3)\); substituting in \(f_2\equiv0\) on the branch and comparing the cubic coefficient proves (10). The exact branch identity, rather than only (10), will be retained below.

## Exact elimination

Because \(\partial_uf_1(0,0)=1\), the first equation has a unique analytic solution

\[
u=U(w;\kappa_1)=w^2V(w;\kappa_1),
\qquad V(0;\kappa_1)=\kappa_1c,
\tag{11}
\]

jointly for \(w\) small and \(\kappa_1\) near one. On this graph define

\[
B(w;\kappa_1)=b_0(U(w;\kappa_1),w),
\]
\[
H(w;\kappa_1,\kappa_2)
=(1-wV(w;\kappa_1))^2-\kappa_2B(w;\kappa_1),
\tag{12}
\]

and

\[
L(w;\kappa_1)
=\frac{p_0(U(w;\kappa_1),w)
(1-wV(w;\kappa_1))^2}
{\partial_uf_1(U(w;\kappa_1),w)}.
\tag{13}
\]

Thus

\[
f_2(U(w;\kappa_1),w)=w^2H(w;\kappa_1,\kappa_2),
\qquad L(0;\kappa_1)=p_*.
\tag{14}
\]

The numerator of (6) has precisely the same \(w^2\) factor after eliminating \(f_1\). Consequently the complete two-variable residue group in any sufficiently small isolating neighborhood is the one-variable residue group of

\[
\frac{L(w;\kappa_1)}{H(w;\kappa_1,\kappa_2)}
\frac{dw}{2\pi i}.
\tag{15}
\]

This division cancels the numerator and denominator factors inside the exact residue calculation. It does not discard the base point: when \(H(0)\ne0\), it proves that the isolated multiplicity-two base point has zero residue.

Equations (10)–(12) give

\[
H(0;\kappa_1,\kappa_2)=1-\kappa_2,
\qquad
\partial_wH(0;\kappa_1,\kappa_2)
=2c(\kappa_2-\kappa_1).
\tag{16}
\]

More is true. The exact physical branch gives \(H(w;1,1)\equiv0\). Also \(H(0;\kappa_1,1)=0\) for every nearby \(\kappa_1\). Analytic division therefore yields an exact analytic function \(J\) such that

\[
\boxed{
H(w;\kappa_1,\kappa_2)
=(1-\kappa_2)B(w;\kappa_1)
+(1-\kappa_1)wJ(w;\kappa_1),
}
\tag{17}
\]
\[
B(0;\kappa_1)=1,
\qquad J(0;\kappa_1)=2c.
\tag{18}
\]

The second value follows from (16) with \(\kappa_2=1\). This exact factorization retains every higher physical Taylor coefficient in \(B,J,L\).

## Complete moving-root group

Fix \(\kappa_1\ne1\), close to one. For \(\kappa_2\) sufficiently close to one, there is a fixed small \(w\)-circle enclosing exactly one zero of \(H\), denoted \(w_*\). The analytic implicit-function theorem gives

\[
w_*(\kappa_1,\kappa_2)
=\frac{\kappa_2-1}{2c(1-\kappa_1)}
+O_{\kappa_1}((\kappa_2-1)^2).
\tag{19}
\]

For \(\kappa_2\ne1\), the full two-variable zero group consists of:

* The common base point \((u,w)=(0,0)\), of intersection multiplicity two and zero local residue.
* The ordinary simple Bethe point \((U(w_*;\kappa_1),w_*)\).

At \(\kappa_2=1\), they coalesce into the single common point of multiplicity three. No other local root is omitted. Define the complete group by the fixed boundary integral

\[
\mathscr R(\kappa_1,\kappa_2)
=\frac1{2\pi i}\oint_{|w|=r}
\frac{L(w;\kappa_1)}{H(w;\kappa_1,\kappa_2)}\,dw.
\tag{20}
\]

The radius is chosen after fixing \(\kappa_1\), before varying \(\kappa_2\). Equations (15) and (20) make this the actual grouped Grothendieck residue with its original positive orientation. For \(\kappa_2\ne1\), it is exactly

\[
\mathscr R(\kappa_1,\kappa_2)
=\frac{L(w_*;\kappa_1)}
{\partial_wH(w_*;\kappa_1,\kappa_2)}.
\tag{21}
\]

Its holomorphic continuation to \(\kappa_2=1\) has the exact value

\[
\boxed{
\mathscr R(\kappa_1,1)
=\lim_{\kappa_2\to1}\mathscr R(\kappa_1,\kappa_2)
=\frac{p_*}{2c(1-\kappa_1)}\ne0.
}
\tag{22}
\]

The equality follows either from (21) or directly from the simple zero of \(H\) in (15). It sums the neighboring ordinary root and the base point before taking the limit. The pole in (22) therefore survives this complete local assembly.

## An open cone of twist directions

Put

\[
\varepsilon_i=1-\kappa_i,
\qquad \lambda=\varepsilon_2/\varepsilon_1,
\qquad \varepsilon_1\ne0.
\]

Equation (17) becomes

\[
H=\varepsilon_1\{wJ(w;\kappa_1)+\lambda B(w;\kappa_1)\}.
\tag{23}
\]

There is a fixed small disk in \(w\), a fixed neighborhood of \(\kappa_1=1\), and a fixed \(\lambda_0>0\) such that, for \(|\lambda|<\lambda_0\), the bracket has exactly one simple zero \(w_*(\kappa_1,\lambda)\) in that disk. It is analytic in these parameters and

\[
w_*=-\frac{\lambda}{2c}+O(\lambda^2),
\tag{24}
\]

uniformly for nearby \(\kappa_1\). Its group residue is exactly

\[
\boxed{
\mathscr R(\kappa_1,\kappa_2)
=\frac{\mathcal A(\kappa_1,\lambda)}{1-\kappa_1},
\qquad
\mathcal A(\kappa_1,0)=\frac{p_*}{2c},
}
\tag{25}
\]

where

\[
\mathcal A
=\left.
\frac{L}
{J+w\partial_wJ+\lambda\partial_wB}
\right|_{w=w_*}.
\tag{26}
\]

The function \(\mathcal A\) is analytic and, after shrinking the two fixed parameter neighborhoods, nonzero. In particular,

\[
\mathscr R
=\frac{p_*}{2c(1-\kappa_1)}[1+O(|\lambda|)],
\tag{27}
\]

uniformly as \(\kappa_1\to1\). The exact phase of the leading factor is (9); for \(\kappa_1=1-\varepsilon\), \(\varepsilon>0\), its scalar multiplier is positive. A common nonzero physical prefactor, including the original rank-three \(\mathcal I_1^2/3!\), changes neither the pole nor this absence of local cancellation.

Thus the divergent grouped contribution is not restricted to the single path \(\kappa_2=1\). It persists on a genuine open cone \(|1-\kappa_2|<\lambda_0|1-\kappa_1|\).

For comparison, along \(\kappa_1=\kappa_2=\kappa\ne1\),

\[
H=(1-\kappa)(B+wJ).
\]

Since \((B+wJ)(0;\kappa)=1\), a sufficiently small fixed disk contains no zero of this factor for \(\kappa\) near one. Its complete local group then consists solely of the multiplicity-two base point, whose residue is exactly zero. This does not conflict with (25): the moving root leaves the smaller local neighborhood when the twist ratio changes. It does show that a locally grouped twist-removal limit cannot be declared path independent without following its boundary current.

## Scope

This calculation supplies a concrete closed group of actual full-source residues, with every local twisted root included and its nonzero sum fixed. It strengthens the pinned isolated-base computation by proving that nearby-root grouping alone does not remove the singularity.

The group is not the complete current obtained from the original gauge torus. The exact twist completion in the pinned note retains proper-face caps and the assigned continuous-branch current. Their contribution and incidence remain necessary. The present result does not decide which global contribution cancels or absorbs (25), and it does not replace the separate untwisted component calculation in [the residue noncancellation note](residue-noncancellation.md).

Rank three is an exact physical obstruction to a proposed residue prescription, rather than a large-rank entropy statement. No all-rank coefficient lower bound, finite-density equality region, or counterexample to the target entropy follows. No numerical computation or independent review was performed.
