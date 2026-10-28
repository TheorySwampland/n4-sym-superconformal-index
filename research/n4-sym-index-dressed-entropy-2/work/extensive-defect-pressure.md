# An evaluated family inside the extensive-defect current

Date: 2026-10-28. Eleventh analytic batch. Status: an additional complete contact family and an entire-filtered extensive-defect sum are evaluated, with one exact complementary current. The universal entropy equality remains unresolved. The full entry and tenth continuation were reread. No numerical scan, unchanged-proof rerun, or shared-report edit was performed.

A further legal contour deformation evaluates a family that began at the **maximal old defect \(R=N\)**. Through every integer rank, the new hierarchy contains a branch with at most six particles outside quartets and a branch whose new defect fraction tends to \(1/36\). The whole new family with new defect at most \(N/18\) has raw upper pressure \(4/243\), with all original source modes and radial Gaussian masks retained.

A supplementary entire insertion evaluates the complete extensive-defect sum with the factor \(e^{-64P_1P_{-1}}\). The exact remainder contains \(1-e^{-64P_1P_{-1}}\) inside every assigned contact integral. These two results preserve the previous common raw error cap \(12/625\). They do not evaluate the retained signed pressure.

The complete derivations are [extensive-defect-contact.md](extensive-defect-contact.md) and [extensive-defect-filter.md](extensive-defect-filter.md).

## Original current and scope

Retain

\[
\delta_N=\frac1{\log(N+e)},\qquad
x=e^{-\delta_N+i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad f_m=x^m+(1-x^m)h_m.
\tag{1}
\]

All transverse phases are free. Let \(\chi\) be any bounded measurable function of the original Gaussian radii, \(|\chi|\le1\), including the same phase-dependent annulus

\[
\chi_{\rm ann}=\mathbf1_{\{N/200<W_0<10N\}},
\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|.
\tag{2}
\]

The tenth-batch [complete hierarchy](complete-quarter-contact.md) gives

\[
I_N[\chi]=\mathcal Q_N[\chi]
+\mathcal D_N^{\rm old}[\chi],
\tag{3}
\]

where \(\mathcal Q_N\) is the entire family with old defect \(R\le N/18\), of raw cap \(4/243\), and \(\mathcal D_N^{\rm old}\) contains every other bulk and contact history. Its currents have the actual row-length kernel

\[
K_{ab}=\frac1{1-x^{L_a}z_a/z_b},
\]

with the original fixed-rank normalization

\[
\frac{(1-x)e^{-G}x^{-N(N-1)/2}}{N!},
\qquad G=\sum_m(1-x^m)h_m/m.
\tag{4}
\]

All further contour steps are performed at fixed rank and finite source cutoff before Gaussian averaging. The proved complete-mode bounds remove that cutoff afterward. No grand-rank average is interchanged with canonical extraction.

## New contacts from a maximal-defect history

Put

\[
a=\lceil N/2\rceil,\quad b=\lfloor N/2\rfloor,\quad
k=\lfloor a/3\rfloor,\quad
d_0=a-3k,\quad d_1=b-3k,\quad S=k+d_1.
\tag{5}
\]

The old history \((m,j_1,j_2,j_3)=(2k,k,0,0)\) has

| Length, height | Multiplicity |
| --- | --- |
| \((1,0)\) | \(d_0\le2\) |
| \((1,3/2)\) | \(S\) |
| \((2,0)\) | \(k\) |
| \((3,0)\) | \(k\) |

It has no quartets, so \(R_{\rm old}=N\). Its exact coefficient is

\[
c_*=(-1)^k C(a,b,2k)C(a-2k,k,k),
\qquad C(P,Q,j)=\binom Pj\binom Qj j!.
\tag{6}
\]

Call this assigned current \(\mathcal C_N^*\), including its coefficient.

First move its \(S\) inner singletons from height \(3/2\) to \(13/4\). This crosses the pair-row wall at height two and the triple-row wall at height three. Triples created at the first wall are included at the second.

For each resulting branch, split the remaining pair centers into two prescribed halves and move one half from zero to \(9/4\). The complete new wall list is

| Step | Moving height | Contact |
| --- | --- | --- |
| Singleton move | \(2\) | Pair plus singleton gives a triple at height \(0\) |
| Singleton move | \(3\) | Triple plus singleton gives a quartet at height \(0\) |
| Pair move | \(1\) | Outer singleton plus pair gives a triple at height \(0\) |
| Pair move | \(5/4\) | Reverse contact with a singleton at \(13/4\) gives a triple at \(5/4\) |
| Pair move | \(2\) | Two pairs give a quartet at height \(0\) |

The reverse contact is essential. Its equation is \(z_{\rm single}=x^2z_{\rm pair}\); the moving-variable logarithmic residue and the determinant contraction both have sign \(-1\), so the matching coefficient is positive. Its new root is \(x^{-2}z_{\rm single}\), with no extra radial normalization factor.

Let \(\nu=(\alpha,\beta,\gamma,c,d)\) be the five matching counts. Their complete ranges and signed coefficients \(b_\nu\) are recorded in the contact companion, equations (8), (12), and (15). In particular,

\[
\boxed{
\mathcal C_N^*[\chi]
=\sum_\nu c_*b_\nu\mathcal F_{\nu,N}^{\rm new}[\chi],
\qquad
R_\nu^{\rm new}=N-4(\beta+d).
}
\tag{7}
\]

Every zero-matching branch and every crossing endpoint is included.

The final center heights belong to \(\{0,5/4,9/4,13/4\}\); row endpoints belong to \(\{1,2,3,4,17/4\}\). Hence every scalar denominator has radial clearance at least \(1/4\). All actual source particles lie between heights zero and \(13/4\), so no regular-source pole is crossed. There are at most \((N+1)^5\) grouped branches, with

\[
\sum_\nu|c_*b_\nu|\le(N+1)^5N^{14N}.
\tag{8}
\]

The source estimate uses the actual new contours. Exact original Gaussian-angle integration and complete quartet cancellation give

\[
\left|\mathbb E\left[\chi\prod_aw_{L_a}(z_a)\right]\right|
\le
\exp\left[\frac{16}{3}(R_\nu^{\rm new})^2
+60\delta_NN^2\right].
\tag{9}
\]

The same conservative complete-mode envelope as in the tenth batch applies because the new source strip is narrower than that envelope. The scalar determinant, matching variation, and original normalization have only \(o(N^2)\) logarithmic cost.

## A genuinely extensive evaluated family

One allowed branch is

\[
\alpha=0,\qquad \beta=\min(k,S),\qquad
\gamma=c=0,\qquad d=\lfloor k/2\rfloor.
\tag{10}
\]

It has \(R_{\rm new}\le6\) at every rank, although \(R_{\rm old}=N\). At \(N=12K\), it yields exactly \(3K\) quartets. Its coefficient is nonzero, and its full-source current is the already evaluated interior quartet period with a new explicit combinatorial coefficient.

Another allowed branch, through every sufficiently large integer rank, is

\[
\alpha=\lfloor k/36\rfloor,\qquad
\beta=S-\alpha,\qquad
\gamma=c=0,\qquad
d=\lfloor(k-\alpha)/2\rfloor.
\tag{11}
\]

It satisfies

\[
R_{\rm old}/N=1,\qquad
R_{\rm new}/N\longrightarrow1/36.
\tag{12}
\]

Thus the new evaluated family contains extensive matching counts and extensive new defect counts. It is not a larger numerical cutoff applied to the old family.

Let \(\mathcal U_N^\le\) and \(\mathcal U_N^>\) be the complete sums in (7), separated by \(R_{\rm new}\le N/18\) and \(R_{\rm new}>N/18\). Equations (8)–(9) imply

\[
\boxed{
\limsup_NN^{-2}\log(1+\sup_X|\mathcal U_N^\le[\chi]|)
\le\frac4{243}.
}
\tag{13}
\]

The bound holds for both arcs, every transverse phase, and every bounded original radial mask.

Define the exact replacement current

\[
\mathcal D_N^{\rm new}[\chi]
=\mathcal D_N^{\rm old}[\chi]
-\mathcal C_N^*[\chi]
+\mathcal U_N^>[\chi].
\tag{14}
\]

Then

\[
\boxed{
\mathcal D_N^{\rm old}[\chi]
=\mathcal U_N^\le[\chi]+\mathcal D_N^{\rm new}[\chi].
}
\tag{15}
\]

Every other old history and every unselected new branch remains in (14). No contact endpoint or deformed bulk lies outside this identity.

## An entire insertion on the whole remaining sum

The second companion evaluates

\[
\Phi_0(z)=e^{-64P_1(z)P_{-1}(z)}.
\tag{16}
\]

On the original unitary gauge contour it is positive and at most one. For any bounded original radial mask, exact Gaussian-angle integration bounds the complete source by
\(\exp[\sum_m|g_m||P_m|^2/m]\). Including the scalar modulus and (16) gives the gauge coefficients

\[
\alpha_m=\operatorname{Re}x^m+|g_m|
-64\mathbf1_{\{m=1\}}.
\]

The complete physical phase estimate proves

\[
\alpha_1<0,\qquad
\max(\alpha_m,0)\le1-\frac{1-r_N^m}{16}
\quad(m\ge2).
\tag{17}
\]

The tail also obeys \(\max(\alpha_m,0)\le r_N^m+16t^m\). Positive Gaussian linearization and the Haar strong Szegő bound consequently yield

\[
\boxed{
|I_N[\chi;\Phi_0]|
\le2e^{16/3}
\exp[O(\delta_N^{-1}\log(1/\delta_N))].
}
\tag{18}
\]

This is a completed original-mask estimate, not an estimate in a substituted Gaussian convention.

The insertion is entire in the nonzero gauge coordinates and symmetric in the original particles, so it is transported through every listed residue by direct substitution. If the actual particle heights lie in \([0,H]\), then

\[
\operatorname{Re}(P_1P_{-1})
\ge-N^2\sinh^2(H\delta_N/2).
\]

For the old and new contour tables, \(H=23/4\) is a common conservative bound. Therefore

\[
|\Phi_0|\le e^{O(\delta_N^2N^2)}.
\tag{19}
\]

This proves that both complete near-quartet sums retain their cap \(4/243\) after the insertion. Subtracting them from (18) gives a bound for the **entire** filtered remainder:

\[
\boxed{
\limsup_NN^{-2}\log
(1+\sup_X|\mathcal D_N^{\rm new}[\chi;\Phi_0]|)
\le\frac4{243}.
}
\tag{20}
\]

All remaining defect counts, source modes, scalar denominators, and Gaussian tails are included in (20). The notation means insertion inside each assigned integral; it is not multiplication of the integrated current by a scalar.

The exact unestimated current is

\[
\boxed{
\mathcal D_N^{(11)}[\chi]
:=\mathcal D_N^{\rm new}[\chi;1-\Phi_0].
}
\tag{21}
\]

Equations (15) and (20) give the exact decomposition

\[
\mathcal D_N^{\rm old}[\chi]
=\mathcal U_N^\le[\chi]
+\mathcal D_N^{\rm new}[\chi;\Phi_0]
+\mathcal D_N^{(11)}[\chi].
\tag{22}
\]

The first two terms together have cap \(4/243\). The last term is one explicit signed sum. It is not identified with the complement of the all-mode filter used by the contour route.

## Original coefficient and common remainder

Every estimate is uniform on the original four-phase torus restricted only to the two quarter-root arcs. A restricted Fourier coefficient \(e_N(a)\), for every \(a\in\mathbb Z^4\), therefore obeys

\[
|e_N(a)|\le
\exp\left[
N^2\left(\frac4{243}+o(1)\right)
+\delta_Na_1+\log4\,(a_2+a_3+a_4)
\right]
\tag{23}
\]

at \(t=1/4\). At the saved target

\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=8\pi\sqrt2/75,
\]

the local gap below gravity is greater than

\[
\frac{27}{1000}-\frac4{243}
=\frac{2561}{243000}.
\tag{24}
\]

Full-lattice Gaussian square completion adds \(3\log^24/(4\kappa)\), while the scalar addition tends to zero. For \(\kappa\ge256\), the complete four-charge Gaussian gap exceeds \(1/250\). All charge tails, including negative charges introduced by the restrictions, are retained.

Use the precise phase sets of [complete-quarter-contact.md](complete-quarter-contact.md), equations (20)–(23). On the portion of the two arcs outside the controlled phase union, replace its old extensive-defect current by (21), adding the first two terms of (22) to its error. Outside those arcs, retain its original-unitary high gauge-moment current.

This gives

\[
\boxed{
I_N=\mathcal E_N^{(11)}+\mathcal R_N^{(11)},\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{(11)}\|_\infty)
\le\frac{12}{625}.
}
\tag{25}
\]

The old hard gauge-moment mask remains only outside the contact arcs. On the arcs, (21) has the unchanged original radial Gaussian mask and the explicitly transported analytic insertion \(1-\Phi_0\). No row restriction or unproved intersection with another filtered current is introduced. The common local gap \(39/5000\) and complete Gaussian gap \(621/320000\), for \(\kappa\ge256\), remain unchanged.

## Why a direct pair reference does not close the rest

The signed occupation exploration also tested a direct pair reference before any further quartet contacts. Its scalar parameter is \(Y=x^2\), and its exact full activity is

\[
H_m=h_m(1+x^{-m}).
\tag{26}
\]

On the native boundary family \(x=i\), \(u=v=it\), \(p=q=te^{-i\pi/4}\), one has \(H_1=g_1\), with

\[
\operatorname{Re}g_1-1
=
\frac{(1-t^2)\bigl[2(1+\sqrt2)t-1-t^2\bigr]}
{(1-\sqrt2t+t^2)^2}.
\tag{27}
\]

At the two requested radii this is

\[
\frac{15(8\sqrt2-9)}{(17-4\sqrt2)^2}>0
\quad(t=1/4),
\qquad
\frac{77(36\sqrt2-49)}{(85-18\sqrt2)^2}>0
\quad(t=2/9).
\tag{28}
\]

Continuity preserves the strict sign at sufficiently small positive \(\delta\). Thus a Gaussian stable reference requiring \(\operatorname{Re}H_1<1\) fails on the actual pair sector. This is an obstruction to that reference, not a lower bound on the finite-rank signed current.

The complementary-alphabet identity for triples retains two distinct diagonal Cauchy blocks and its actual contour sides. Moving those species to a common circle adds nonzero quartet contacts. A finite-species determinant can organize the matching coefficients, but its central canonical projection has not been estimated; it is not a smaller-rank contraction. No signed occupation theorem beyond the completed families above is inferred.

## Remaining current and periodic interface

The periodic-return team controls a different grouping. Its return order is not \(R_{\rm old}\) or \(R_{\rm new}\). A common deck rotation preserves its difference-moment product; independent deck averaging only projects Laurent charges modulo four. Thermal shifts change the radial contours and require the actual new incidence demonstrated here. No map between those cycles has been established.

The eleventh result evaluates a new family at maximal old defect, then a complete analytic-filtered piece of the remaining current, all through integer ranks and with the original masks. The exact residual (21), together with the preceding original-cycle contribution outside the arcs, still has no sufficiently small signed pressure bound. No full unstable-family amplitude, enlarged full-index equality region, or entropy counterexample is claimed.
