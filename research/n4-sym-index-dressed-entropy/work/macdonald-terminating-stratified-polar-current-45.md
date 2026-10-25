# Stratified polar current on the terminating slice

Date: 2026-10-25. Batch 45. Every polar coefficient of the complete defining-chamber scalar current factors through an antipodal-pair restriction. More precisely, an insertion vanishing whenever \(j\) disjoint antipodal pairs are imposed has pole order at most \(j-1\). Thus the coefficient of \(h^{-j}\) depends only on the insertion on a genuine \(j\)-pair alphabet. The complete polar functional annihilates the ordinary antipodal factor \(E_{0,N}=\prod_{i<k}(Z_i+Z_k)\), and hence the larger wheel factor \(E_{a,N}\), in every rank.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The only prior analytic input is the directed-flow denominator theorem in [the highest-current proof](macdonald-terminating-highest-current-42.md#directed-flow-denominator). The new step is a finite cycle-breaking identity and an elementary intersection of coordinate ideals. No numerical computation, contour reassignment, or limiting-integrand argument is used. The theorem below has a complete argument and remains subject to independent review.

## Current and restriction

Fix \(a\ge0\), \(0<|p|<1\), and

\[
u=p^{a+1},\qquad t=-p^{-a}s,\qquad h=1-s^2,
\qquad s\longrightarrow1,\qquad m=\lfloor N/2\rfloor.
\tag{1}
\]

Use precisely the current of the highest-current theorem:

\[
K_{a,s}(r)=\prod_{k=0}^{a}\frac{1-p^kr}{1+sp^{-k}r},
\qquad
c_a(s)=\frac{(p;p)_a}{\prod_{k=0}^{a}(1+sp^{-k})},
\]

\[
\mathcal I_{N,a}[F](s)
=\frac{c_a(s)^N}{N!}\operatorname{CT}_{\mathrm{phys}}
F(Z)\prod_{i\ne k}K_{a,s}(Z_i/Z_k).
\tag{2}
\]

The constant term is continued from \(|s|<|p|^a\). Write \(\mathscr L_N=\mathbb C[Z_1^{\pm1},\ldots,Z_N^{\pm1}]\) and \(\Lambda_N^{\pm}=\mathscr L_N^{S_N}\). The coefficients may also depend rationally on \(p\), wherever they are defined.

For \(1\le j\le m\), let \(\mathfrak I_j\subset\mathscr L_N\) be the ideal of Laurent polynomials vanishing on every locus obtained by imposing \(j\) disjoint antipodal pairs. Equivalently,

\[
\mathfrak I_j
=\bigcap_{M\in\operatorname{Match}_j(N)}
\bigl(Z_i+Z_k:\{i,k\}\in M\bigr),
\tag{3}
\]

where \(\operatorname{Match}_j(N)\) is the finite set of matchings with \(j\) edges. The coordinate variables remain invertible. For symmetric insertions it suffices to use one fixed restriction:

\[
\mathcal R_jF
=F(y_1,-y_1,\ldots,y_j,-y_j,W_1,\ldots,W_{N-2j}).
\tag{4}
\]

Indeed symmetry transports this restriction to every matching, so

\[
\ker\mathcal R_j=\mathfrak I_j\cap\Lambda_N^{\pm}.
\tag{5}
\]

Each ideal in (3) is the exact kernel of its restriction: the quotient simply replaces one coordinate of each pair by the negative of the other. In particular these are reduced algebraic loci, without imposed transverse jets.

## Theorem

For every finite Laurent polynomial \(F\in\mathfrak I_j\),

\[
\boxed{
\operatorname{ord}_{h=0}^{\mathrm{pole}}\mathcal I_{N,a}[F]
\le j-1.
}
\tag{6}
\]

Consequently, for every \(k\ge j\),

\[
\boxed{[h^{-k}]\,\mathcal I_{N,a}[F]=0.}
\tag{7}
\]

The bound holds for finite Laurent insertions with coefficients holomorphic in \(h\) whose restriction in (4) vanishes identically in \(h\), and coefficientwise for any formal source with such finite Laurent coefficients. The general pole bound is \(m\), as in the highest-current theorem.

For a fixed, symmetric, \(h\)-independent insertion, define

\[
L_j(F)=[h^{-j}]\,\mathcal I_{N,a}[F].
\]

Then there is a unique linear functional \(\mathcal T_j\) on the image of \(\mathcal R_j\) such that

\[
\boxed{L_j=\mathcal T_j\mathcal R_j,\qquad 1\le j\le m.}
\tag{8}
\]

This is an exact factorization of the complete continued coefficient, including connected contacts. It does not identify \(\mathcal T_j\) with an ordinary constant term, a positive measure, or an ordinary rank-\(N-2j\) Macdonald adjoint.

## Cycle breaking

Set

\[
Q_{a,s}(r)=\prod_{k=1}^{a}\frac{1-p^kr}{1+sp^{-k}r},
\qquad V_{a,s}(Z)=\prod_{i\ne k}Q_{a,s}(Z_i/Z_k),
\qquad D_a(s)=c_a(s)(1+s).
\]

The Cauchy identity used in the preceding proof gives, first in the original punctured chamber,

\[
\mathcal I_{N,a}[F]
=\frac{D_a(s)^N(-s)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\mathrm{phys}}
\left[FV_{a,s}\prod_{i=1}^{N}
\frac1{1+sZ_i/Z_{\sigma(i)}}\right].
\tag{9}
\]

The scalar prefactor is holomorphic near \(s=1\). In each permutation term, call the displayed permutation edges color zero, with weight \(-s\). The other denominator edges, from \(V_{a,s}\), have color \(k\ge1\) and weight \(-sp^{-k}\). A simple directed cycle of length \(\ell\) and total color \(K\) has the possible denominator

\[
1-(-s)^\ell p^{-K}.
\tag{10}
\]

The directed-flow theorem bounds the continued constant-term denominator by the product of (10), once for each simple directed cycle. A finite Laurent numerator changes the divergence of the flow and does not change this denominator bound. At \(s=1\), (10) can vanish only when \(K=0\) and \(\ell\) is even. The zero-color graph is a disjoint union of permutation cycles. If \(e=e(\sigma)\) is the number of even cycles of \(\sigma\), this gives pole order at most \(e\).

Choose one directed edge \(i_c\to k_c=\sigma(i_c)\) from each even cycle \(c\), and write

\[
\ell_c=Z_{i_c}+Z_{k_c}.
\]

The chosen pairs are disjoint, since they belong to disjoint permutation cycles. For each such edge the exact identity is

\[
\boxed{
\ell_c
=Z_{k_c}(1+sZ_{i_c}/Z_{k_c})+(1-s)Z_{i_c}.
}
\tag{11}
\]

The first term cancels that edge denominator and breaks its even zero-color cycle; the second supplies a factor \(1-s\). This gives the exact recursion, with all other factors retained,

\[
\operatorname{CT}_{G}\frac{\ell_cH}{\prod_{e\in G}(1-q_er_e)}
=\operatorname{CT}_{G\setminus c}
\frac{Z_{k_c}H}{\prod_{e\in G\setminus c}(1-q_er_e)}
+(1-s)\operatorname{CT}_{G}
\frac{Z_{i_c}H}{\prod_{e\in G}(1-q_er_e)}.
\tag{12}
\]

Here \(G\setminus c\) means deletion of the selected edge, and the notation on every constant term means continuation of its original geometric-series expansion. Identity (12) is first an identity of those convergent series. Cancellation of a denominator is therefore not a choice of a different expansion at the wall.

Apply (11) to a product \(\prod_{c\in S}\ell_c\) from any subset \(S\) of the even cycles. In a term that cancels \(b\) of its selected denominators, the remaining graph has exactly \(e-b\) even zero-color cycles, while the scalar numerator contains \((1-s)^{|S|-b}\). Removing edges cannot create another zero-color cycle. A cycle containing a positive-color edge remains nonresonant at the wall, since then \(|p|^{-K}>1\). The flow bound thus gives

\[
\boxed{
\operatorname{ord}_{h=0}^{\mathrm{pole}}
\operatorname{CT}_{\mathrm{phys}}
\left[
\Bigl(\prod_{c\in S}\ell_c\Bigr)H\,
V_{a,s}\prod_i(1+sZ_i/Z_{\sigma(i)})^{-1}
\right]
\le e-|S|.
}
\tag{13}
\]

Pole order here is bounded below by zero when the expression is holomorphic. The local coordinates \(h\) and \(1-s\) differ by the unit \(1+s\), so the cancellation has the same order in either coordinate. More explicitly, each surviving even-cycle denominator is \(1-s^{2d}\), and \((1-s)/(1-s^{2d})\) is holomorphic at one. This proves (13) for the prescribed continuation, including every positive-color connection between the cycles.

## Coordinate ideal

Fix a permutation with \(e\ge j\) even cycles and the \(e\) chosen disjoint edges above. Membership \(F\in\mathfrak I_j\) implies

\[
F\in\bigcap_{\substack{J\subset\{1,\ldots,e\}\\|J|=j}}
(\ell_c:c\in J).
\tag{14}
\]

The linear forms \(\ell_1,\ldots,\ell_e\) are independent: they use disjoint coordinate pairs. Change linear coordinates from each pair \((Z_{i_c},Z_{k_c})\) to \((\ell_c,Z_{k_c})\). Before localizing, the elementary monomial-ideal identity is

\[
\boxed{
\bigcap_{|J|=j}(\ell_c:c\in J)
=\left(\prod_{c\in S}\ell_c:\ |S|=e-j+1\right).
}
\tag{15}
\]

A monomial belongs to the intersection precisely when its support in the \(\ell\)-variables meets every \(j\)-element subset. This is equivalent to its support containing at least \(e-j+1\) different \(\ell\)-variables, which proves (15). The other coordinates act as arbitrary coefficient variables. Localizing at the original coordinates preserves finite intersections and ideal products, so (15) also holds in the Laurent ring \(\mathscr L_N\).

Consequently there is a finite decomposition

\[
F=\sum_{|S|=e-j+1}\left(\prod_{c\in S}\ell_c\right)H_S,
\qquad H_S\in\mathscr L_N.
\tag{16}
\]

Each summand has pole order at most

\[
e-(e-j+1)=j-1
\]

by (13). If \(e<j\), the original permutation term already has pole order at most \(j-1\). Summing the finite number of terms in (9) proves (6). The same ideal identity over the ring of holomorphic parameter germs proves the version with holomorphic finite Laurent coefficients. Formula (7) follows, and (5) then gives (8).

## Wheel ideal and normal deformation

At \(j=1\), all pair linear factors are distinct and prime in the Laurent polynomial ring. Therefore

\[
\mathfrak I_1
=\left(E_{0,N}\right),\qquad
E_{0,N}(Z)=\prod_{i<k}(Z_i+Z_k).
\tag{17}
\]

For a symmetric insertion the quotient by \(E_{0,N}\) remains symmetric. The entire polar current consequently factors through the single antipodal restriction

\[
\Lambda_N^{\pm}/E_{0,N}\Lambda_N^{\pm}
\lhook\joinrel\longrightarrow
\mathbb C[y^{\pm1},W_1^{\pm1},\ldots,W_{N-2}^{\pm1}]^{S_{N-2}}.
\tag{18}
\]

For the wheel factor of the [finite source intertwiner](ward-native-wheel-source-intertwiner-44.md),

\[
E_{a,N}(Z)=\prod_{i<k}\prod_{\ell=-a}^{a}(Z_i+p^\ell Z_k),
\qquad E_{0,N}\mid E_{a,N}.
\]

Thus for every integer \(q\ge1\), every rank, and every finite insertion with holomorphic coefficients,

\[
\boxed{
\operatorname{PP}_{h=0}\mathcal I_{N,a}[E_{0,N}^{q}F(h)]
=\operatorname{PP}_{h=0}\mathcal I_{N,a}[E_{a,N}^{q}F(h)]
=0.
}
\tag{19}
\]

This upgrades the highest-order annihilation in that note to full holomorphy, including \(N\ge4\). The additional shifted pair components are unnecessary for the polar quotient on this exact terminating slice.

For \(N=1\), the same holomorphy statement holds directly from (2), with the empty product \(E_{0,1}=E_{a,1}=1\); there is no polar current.

Fixed ideal divisibility and divisibility only at the special fiber must still be distinguished. Suppose a holomorphic finite Laurent insertion \(G(h)\) has \(G(0)\in(E_{0,N})\). Write

\[
G(h)=E_{0,N}Q+hR(h).
\]

In the expansion of \(G(h)^qF(h)\), every term containing \(E_{0,N}\) has a holomorphic current by (19). The only remaining term is \(h^qR(h)^qF(h)\). Hence

\[
\boxed{
\operatorname{ord}_{h=0}^{\mathrm{pole}}
\mathcal I_{N,a}[G(h)^qF(h)]
\le\max(m-q,0).
}
\tag{20}
\]

This bound keeps the normal deformation. A single factor that belongs to the wheel ideal only at \(h=0\) need not make the nearby current holomorphic when \(m>1\).

## Complete normal coefficient

For a holomorphic finite insertion \(F(h)=\sum_{r\ge0}h^rF_r\), the exact principal part is

\[
\boxed{
\operatorname{PP}_{h=0}\mathcal I_{N,a}[F(h)]
=\sum_{j=1}^{m}h^{-j}
\sum_{r=0}^{m-j}
\mathcal T_{j+r}\bigl(\mathcal R_{j+r}F_r\bigr).
}
\tag{21}
\]

Each \(\mathcal T_k\) concerns the current at a fixed insertion; the normal Taylor coefficient \(F_r\) is then restricted to \(k=j+r\) antipodal pairs. This retains all insertion jets that can contribute to the scalar residue. It does not replace a normal-dependent source by its value at the wall.

For any integer mode \(n\), restriction gives the literal alphabet identity

\[
\mathcal R_jp_n(Z)
=p_n(W)+(1+(-1)^n)\sum_{c=1}^{j}y_c^n.
\tag{22}
\]

In particular both first modes lose all paired coordinates:

\[
\mathcal R_jp_1=p_1(W),\qquad
\mathcal R_jp_{-1}=p_{-1}(W),
\qquad
\mathcal R_j(p_1p_{-1})^q=(p_1(W)p_{-1}(W))^q.
\tag{23}
\]

Every original finite first-mode filter can therefore be restricted before expansion, at its complete degree. More generally (21) applies coefficientwise to the complete transverse source in [the terminating source formula](macdonald-terminating-source-slice-41.md#full-transverse-source-at-highest-normal-order): each fixed transverse coefficient is a finite Laurent polynomial whose coefficients are holomorphic at \(s=1\). Its normal derivatives are retained in (21), and even-mode contributions in those derivatives retain the pair centers according to (22).

The result is an algebraic factorization of every polar coefficient on the exact scalar slice. No norm or positivity of \(\mathcal T_j\), bounded inverse for the restriction, uniform convergence of the formal source, or estimate in independent parameters away from the slice is proved here. The remaining quantitative problem is the norm of these reduced current functionals on their actual restriction images.
