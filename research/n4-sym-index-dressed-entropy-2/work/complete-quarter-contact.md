# Complete quarter-contact current

Date: 2026-10-28. Tenth analytic batch. Status: evaluated complete near-quartet family through all integer ranks, with an exact complementary current and original four-charge error transfer. New derivations await independent review. The full entry and ninth continuation were reread. No numerical search, unchanged-proof rerun, or shared-report edit was performed.

The assigned perfect-quartet contact from the ninth batch extends to a complete hierarchy containing every partial matching and deformed bulk. On both quarter-root arcs, the sum of all histories with at most \(N/18\) particles outside quartets has raw upper pressure

\[
\boxed{\frac4{243}<\frac{12}{625}<\frac{27}{1000}.}
\tag{1}
\]

This holds through every integer rank, for all transverse phases at \(t\le1/4\), and for every bounded original radial Gaussian mask. In particular, it applies to the same original macroscopic Gaussian annulus used in the preceding remainder. The extensive-defect sum is now one explicit signed current containing every other history. Its value remains uncontrolled.

The incidence proof is [quarter-contact-defect.md](quarter-contact-defect.md); the complete source and charge estimate is [quarter-contact-source.md](quarter-contact-source.md). This parent records their joint scope and the exact compatibility with the earlier phase and gauge-moment cuts.

## Original current and scope

Use the original four independent fugacities \(x,u,v,p\), with

\[
\delta_N=\frac1{\log(N+e)},\qquad r_N=e^{-\delta_N},
\qquad x=r_Ne^{i(\sigma\pi/2+\eta)},\quad
\sigma\in\{1,-1\},\quad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

No transverse phase is fixed. The positive arc includes the unstable family \(u=v=it\), \(p=te^{-i\pi/4}\), \(q=r_Nte^{-i\pi/4}\), at \(\eta=0\). The negative arc uses the same estimates directly: replacing \(i\) by \(-i\) preserves quartet cancellation and every radial bound. No conjugation property of a mask is needed.

With the original independent standard complex Gaussians \(Z_m\), put

\[
w(z)=\exp\!\left[
\sum_{m\ge1}\sqrt{\frac{h_m}{m}}
\big((1-x^m)Z_mz^m+\overline{Z_m}z^{-m}\big)
\right],\qquad
w_L(z)=\prod_{j=0}^{L-1}w(x^jz).
\tag{3}
\]

Let \(\chi\) be any measurable function of all original radii \((|Z_m|)_m\), with \(|\chi|\le1\). It may also depend on rank and the external fugacities. The original mask

\[
\chi_{\rm ann}=\mathbf1_{\{N/200<W_0<10N\}},
\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|
\tag{4}
\]

is retained without a field redefinition.

For lengths \(L_a\), center heights \(h_a^{\rm ctr}\), and \(\sum_aL_a=N\), define

\[
\begin{aligned}
\mathcal F_N(\boldsymbol L,\boldsymbol h^{\rm ctr};\chi)
={}&\frac{(1-x)e^{-G}x^{-E_N}}{N!}\\
&\times
\int_{\prod_a|z_a|=r_N^{h_a^{\rm ctr}}}
\det\!\left[\frac1{1-x^{L_a}z_a/z_b}\right]
\mathbb E\!\left[\chi\prod_aw_{L_a}(z_a)\right]
\prod_a\frac{dz_a}{2\pi iz_a},
\qquad E_N=\frac{N(N-1)}2.
\end{aligned}
\tag{5}
\]

The singleton configuration at height zero is exactly \(I_N[\chi]\), the masked original \(SU(N)\) index. The global \(N!\), \(x^{-E_N}\), and single factor \((1-x)e^{-G}\) remain unchanged after every contact. All contact identities are fixed-rank identities at a finite source cutoff before Gaussian averaging; the proved complete-mode envelope then removes the cutoff.

## Complete hierarchy

Set

\[
a=\lceil N/2\rceil,\qquad b=\lfloor N/2\rfloor,\qquad
C(p,q,j)=\binom pj\binom qj j!.
\tag{6}
\]

Move the \(b\) singleton centers from height zero to \(3/2\), keeping the other \(a\) stationary. Retain every matching count \(m\), \(0\le m\le b\), at the height-one wall. The resulting centers consist of \(a-m\) singletons at height zero, \(b-m\) singletons at height \(3/2\), and \(m\) pairs at height zero.

For each such term, put \(u_m=\lceil m/2\rceil\), \(v_m=\lfloor m/2\rfloor\). Keep \(u_m\) pair centers fixed and move the other \(v_m\) to height \(11/4\). The complete wall list is

| Moving height | Stationary row | Merged string |
| --- | --- | --- |
| \(1\) | Singleton at height \(0\) | Triple at height \(0\) |
| \(2\) | Pair at height \(0\) | Quartet at height \(0\) |
| \(5/2\) | Singleton at height \(3/2\) | Triple at height \(3/2\) |

Let \(j_1,j_2,j_3\) be the three matching counts. The allowed history \(\gamma=(m,j_1,j_2,j_3)\) satisfies

\[
0\le j_1\le\min(a-m,v_m),\qquad
0\le j_2\le\min(u_m,v_m-j_1),
\]
\[
0\le j_3\le\min(b-m,v_m-j_1-j_2).
\tag{7}
\]

Its final center table is

| Length, center height | Multiplicity |
| --- | --- |
| \((1,0)\) | \(a-m-j_1\) |
| \((1,3/2)\) | \(b-m-j_3\) |
| \((2,0)\) | \(u_m-j_2\) |
| \((2,11/4)\) | \(v_m-j_1-j_2-j_3\) |
| \((3,0)\) | \(j_1\) |
| \((3,3/2)\) | \(j_3\) |
| \((4,0)\) | \(j_2\) |

The precise coefficient is

\[
\begin{aligned}
c_\gamma={}&(-1)^{m+j_1+j_2+j_3}
C(a,b,m)\,C(a-m,v_m,j_1)\\
&\times C(u_m,v_m-j_1,j_2)\,
C(b-m,v_m-j_1-j_2,j_3).
\end{aligned}
\tag{8}
\]

Write \(\mathcal F_{\gamma,N}\) for (5) with this table. The exact full identity is

\[
\boxed{I_N[\chi]=\sum_\gamma c_\gamma\mathcal F_{\gamma,N}[\chi].}
\tag{9}
\]

The incidence proof retains the post-wall boundary value of every unmatched contour. A contact at \(z_b=x^{L_a}z_a\) has unit logarithmic residue, contracts a determinant row and column with sign \(-1\), and concatenates the two one-body strings. Thus no additional radial power or singlet factor is introduced. New triple and quartet rows meet their next possible walls beyond the terminal height \(11/4\); reverse moving-row walls cannot occur. All partial matchings, their intersections, and separated bulk terms are included in (9).

Every final denominator has radial exponent

\[
e_{ab}=L_a+h_a^{\rm ctr}-h_b^{\rm ctr},
\qquad |e_{ab}|\ge\frac14.
\tag{10}
\]

For \(\delta_N\le1/100\), this gives

\[
\left|\frac1{1-x^{L_a}z_a/z_b}\right|\le\frac8{\delta_N},
\qquad
|\det K^\gamma|
\le\left(\frac{8\sqrt N}{\delta_N}\right)^N.
\tag{11}
\]

Negative exponents are kept on their actual exterior side. No exterior constant term is replaced by an interior one. The physical source is analytic throughout the bounded logarithmic strip used by the contours. The number of grouped histories is at most \((N+1)^4\), and

\[
\sum_\gamma|c_\gamma|\le(N+1)^4N^{8N}.
\tag{12}
\]

Consequently all scalar denominators and intersection multiplicities cost only \(o(N^2)\). The original factor \(x^{-E_N}\) contributes at most \(\delta_NN^2/2\), also \(o(N^2)\).

## Evaluated full source

The defect count of a history is

\[
R_\gamma=N-4j_2
=\sum_a(L_a\bmod4).
\tag{13}
\]

It counts original particles outside complete quartets; it is not a return count, a source degree, or a cohomological rank.

Define the actual string moments

\[
P_m^+=\sum_a z_a^mS_{L_a}(x^m),\qquad
P_m^-=\sum_a z_a^{-m}S_{L_a}(x^{-m}),
\qquad S_L(y)=\sum_{j=0}^{L-1}y^j.
\tag{14}
\]

These moments need not be conjugates. Conditional integration of the original Gaussian angles gives the exact Bessel product with argument
\(2|Z_m|\sqrt{g_mP_m^+P_m^-/m}\).
Only after this integration does the bound \(|\chi|\le1\), followed by the full radial Gaussian integral, give

\[
\left|\mathbb E\!\left[\chi\prod_aw_{L_a}(z_a)\right]\right|
\le\exp\!\left[\sum_{m\ge1}\frac{|g_m|\,|P_m^+P_m^-|}{m}\right].
\tag{15}
\]

The source companion proves, uniformly over every allowed center and transverse phase,

\[
\boxed{
\sum_{m\ge1}\frac{|g_m|\,|P_m^+P_m^-|}{m}
\le\frac{16}{3}R_\gamma^2+60\delta_NN^2.
}
\tag{16}
\]

For \(4\nmid m\), the quartet alphabet cancels at the exact root and is \(O(m\delta_N)\) on the whole arc. For \(4\mid m\), the factor \(1-x^m\) in the original source is \(O(m\delta_N)\). The geometric physical envelope \(|h_m|\le8t^m\) sums all remaining modes, including the height factors on the nonunit center contours. No source truncation, scalar-mode deletion, or Gaussian-tail deletion occurs.

Combining (11), (12), and (16) proves that any complete selected family with \(R_\gamma\le\rho N+o(N)\) satisfies

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\!\left(1+\sup_X
\left|\sum_{\gamma\ {\rm selected}}c_\gamma
\mathcal F_{\gamma,N}[\chi]\right|\right)
\le\frac{16}{3}\rho^2.
}
\tag{17}
\]

The supremum includes both scalar arcs and all transverse phases in (2). There is no divisibility condition on \(N\). At \(\rho=0\), every uniformly sublinear-defect family has zero quadratic rate. At \(\rho=1/18\), (17) gives (1).

## One signed extensive-defect remainder

Define the two complete sums

\[
\mathcal Q_N[\chi]
=\sum_{R_\gamma\le N/18}c_\gamma\mathcal F_{\gamma,N}[\chi],
\qquad
\mathcal D_N^{\rm contact}[\chi]
=\sum_{R_\gamma>N/18}c_\gamma\mathcal F_{\gamma,N}[\chi].
\tag{18}
\]

Then

\[
\boxed{I_N[\chi]=\mathcal Q_N[\chi]
+\mathcal D_N^{\rm contact}[\chi].}
\tag{19}
\]

The rightmost term is one exact signed current, with every crossing endpoint and separated bulk contribution not contained in the evaluated family. No unlisted contact cap remains outside (18). The source and scalar factors in every term are complete. Its signed value is the remaining problem; applying (17) with defect fraction of order one gives no sufficiently small bound.

For \(N=4K\), the history \((m,j_1,j_2,j_3)=(2K,0,K,0)\) is the previously evaluated perfect-quartet current. The present theorem adds all nearby defect histories, including the necessary leftover strings at ranks not divisible by four. It does not replace their actual contours by a smaller-rank index.

## Exact overlap with the previous remainder

Use the saved phase sets and original-cycle gauge masks in [joint-gaussian-remainder.md](joint-gaussian-remainder.md). Let \(\mathcal F_N^{\rm phase}\) be its complete-index phase union and \(\mathcal S_N\cup\mathcal Q_N^{\rm phase}\) its signed-annulus phase union. Set

\[
\mathcal D_N^{\rm phase}
=\mathcal F_N^{\rm phase}\cup\mathcal S_N
\cup\mathcal Q_N^{\rm phase}.
\]

The saved full-index and annulus estimates imply the exact phase-only decomposition

\[
I_N=\mathcal E_N^{\rm phase}
+\mathbf1_{(\mathcal D_N^{\rm phase})^c}I_N^{\rm ann},
\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{\rm phase}\|_\infty)
\le\frac{12}{625}.
\tag{20}
\]

Here \(\mathcal E_N^{\rm phase}\) contains the saved complete-index phase error, together with the annulus contribution on the remaining controlled annulus phases. It does not yet contain the low gauge-moment piece.

Let \(\mathcal B_N\) be the union of the two scalar quarter-root arcs in (2). Let \(I_N^{\rm ann,lo}\) and \(I_N^{\rm ann,hi}\) be the previously defined original-unitary low and high gauge-moment contributions. Their sum is the original annulus. Define

\[
\begin{aligned}
\mathcal R_N^{(10)}={}&
\mathbf1_{(\mathcal D_N^{\rm phase})^c\cap\mathcal B_N}
\mathcal D_N^{\rm contact}[\chi_{\rm ann}]\\
&+\mathbf1_{(\mathcal D_N^{\rm phase})^c\cap\mathcal B_N^c}
I_N^{\rm ann,hi},
\end{aligned}
\tag{21}
\]

\[
\begin{aligned}
\mathcal E_N^{(10)}={}&\mathcal E_N^{\rm phase}
+\mathbf1_{(\mathcal D_N^{\rm phase})^c\cap\mathcal B_N}
\mathcal Q_N[\chi_{\rm ann}]\\
&+\mathbf1_{(\mathcal D_N^{\rm phase})^c\cap\mathcal B_N^c}
I_N^{\rm ann,lo}.
\end{aligned}
\tag{22}
\]

Equations (19) and (20) give

\[
\boxed{
I_N=\mathcal E_N^{(10)}+\mathcal R_N^{(10)},\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{(10)}\|_\infty)
\le\frac{12}{625}.
}
\tag{23}
\]

On \(\mathcal B_N\), the contact remainder has the original radial mask and has no hard gauge-moment mask. Outside \(\mathcal B_N\), the previous gauge-moment restriction remains on the original unitary contour. Thus (21) is an exact disjoint assembly; it does not carry a nonanalytic gauge selection through a residue decomposition or intersect an unrelated row cutoff.

## Original charge and complete Gaussian transfer

The near-quartet family itself has a uniform Fourier bound on every original lattice charge \(a\in\mathbb Z^4\):

\[
|q_N(a)|\le
\exp\!\left[
N^2\left(\frac4{243}+o(1)\right)
+\delta_Na_1+\log4\,(a_2+a_3+a_4)
\right].
\tag{24}
\]

External phase restrictions and radial masks need not be holomorphic; their Fourier integrals are exact pieces of the original Cauchy extraction. The bound is uniform in \(a\), including negative charges introduced by these restrictions.

At the saved interior target

\[
\alpha_\star=\left(1,\frac{544}{3375},
\frac{544}{3375},0\right),\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\]

the certified allowance \(S_\star-(1088/3375)\log4>27/1000\) gives the local gap

\[
S_\star-\left(\frac{1088}{3375}\log4+\frac4{243}\right)
>\frac{2561}{243000}.
\tag{25}
\]

For the complete original four-charge Gaussian norm with weight
\(\exp[-2\kappa|a-N^2\alpha_\star|^2/N^2]\), square completion in all four coordinates adds \(3\log^24/(4\kappa)\); the scalar addition tends to zero. The shifted lattice factor has only polynomial growth. The entire near-quartet error therefore has gap greater than \(1/250\) for \(\kappa\ge256\), with every charge tail retained.

Since its raw cap is below \(12/625\), the assembled error in (23) preserves the preceding local gap \(39/5000\) and complete Gaussian gap \(621/320000\) for \(\kappa\ge256\). The original local and complete Gaussian rate questions are consequently carried by (21), subject to the same previously stated below-target error qualification.

## Periodic return connection

The separate [periodic-source representation](cylindric-periodic-source.md) integrates the Gaussian fields at each fixed return order and retains the canonical charge coefficient. Its four-multiple modes damp mismatch between the fourth-power pushforwards of two return-angle measures. The surviving sheet redistribution suggests a possible connection to the explicit strings in (9).

No cycle identification or comparison of its return count with \(R_\gamma\) has been established. The contact hierarchy is an exact finite-rank gauge-contour identity before Gaussian averaging. The periodic representation is a charge-projected finite-wall gap, and its whole infinite return expansion has not been interchanged with the Gaussian integral. Those distinctions must be preserved in any proposed bridge.

In particular, complete quartets kill nonresonant clock moments, but this observation alone does not identify the weights or incidence of a signed sheet sum. The exact extensive-defect current in (18) remains the object to evaluate on this route.

The bounded interface calculation gives a specific distinction. The deck rotations \(z,w\mapsto i^az,i^aw\) preserve radii and leave each periodic-return product \(A_mB_m\) unchanged. Independent deck averaging instead projects Laurent charges modulo four; it does not concatenate four source particles. Replacing these deck rotations by thermal shifts \(x^a\) changes the radii and requires additional wall incidence. No evaluated general-return sheet sum or legal transfer of (17) to that return remainder was obtained.

## Remaining target

The new result evaluates a complete family of original contact histories through all integer ranks, rather than one assigned perfect matching. It supplies a quantitative small pressure bound and an exact original coefficient transfer. The complementary extensive-defect current retains the deformed bulk and all contact intersections and has no evaluated pressure below the gravitational allowance. No full unstable-family amplitude, new full-index equality region, or entropy counterexample follows yet.
