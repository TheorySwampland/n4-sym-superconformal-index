# Flavor depth of the signed collision remainder

Date: 2026-10-28. Sixth analytic batch. Status: new exact signed-sector reduction and a local lower bound for that sector inside the inherited ordinary-core region, awaiting independent review. The original entropy equality and a lower bound at a previously uncontrolled intensive charge remain unresolved. No numerical study, report edit, or commit was performed.

The complete flavor-character sector of subquadratic effective determinant depth has zero quadratic entropy, even though its individual weights can lie in an interior four-charge window. Removing this sector preserves both original local rates and every fixed-strength complete Gaussian rate. The proof applies the exact flavor Weyl difference to the inherited full-index facet-strip estimate, then uses the polynomial dimension of a three-row flavor representation.

This reduction combines with the flavor-equivariant collision/normal kernel from [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md). At the benchmark, one actual cohomology subspace can simultaneously retain a joint scalar collision of multiplicity greater than $N/14$, the stated extensive normal-order condition, and a fixed positive fraction of determinant depth. Its complete discarded error keeps the same strict gap below gravity.

No one-parity or new benchmark noncancellation theorem for this retained subspace is obtained. Inside the established ordinary-core region, its actual rectangular signed multiplicities inherit the full positive entropy locally, after choosing fixed positive collision and normal cutoffs. This identifies an entropy-carrying family in the supported sector without moving its charge. Two companion constructions give an exact exterior filtration and a finite derivative-completion target; they also identify why isolated BMN multiplicities and a pair-fermion saturation argument do not supply the missing signed lower rate.

## Input and scope

The [unit entry](../ENTRY.md) was reread in full, together with the [current report](../output/report.md), [signed complex](signed-cohomology-complex.md), [collision reduction](torsion-collision-entropy.md), [flavor asymptotic](flavor-asymptotic.md), [flavor transport](flavor-dressed-transport.md), [sign-anchor obstruction](noncancellation-anchor.md), and [scalar Green resummation](scalar-green-pressure.md). This note applies the Markdown style skill.

The only imported entropy estimate in the new flavor-depth proof is the full coefficient-norm facet strip from [normalized-pieri.md at the input-pinned commit `fa83ee2`](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/normalized-pieri.md#boundary-window-consequence). It is used at that note's recorded evidence status; its operator and heap estimates are not independently re-established here. The present unit already uses the same rank-uniform input in [projected-wrapping-pressure.md](projected-wrapping-pressure.md).

For each fixed $K>0$, this input supplies a function

\[
\Phi_K(\delta)
=2\pi\sqrt{K\delta}
+O_K\!\left(\delta\log(e/\delta)\right),
\qquad \Phi_K(\delta)\longrightarrow0
\quad(\delta\downarrow0),
\tag{1}
\]

such that the complete signed index coefficient mass in a bounded charge strip of width $\delta N^2$ next to a support facet has upper rate at most $\Phi_K(\delta)$. The bound is uniform in gauge rank before the external charge scale is taken large. Exact electric permutations and $p\leftrightarrow q$ transfer it to every support facet. No bound on an unsigned gauge integral is substituted.

## Effective determinant depth

Let $n=N^2$, $v=a_4$, and

\[
F_{N;s,v}(x)
=\sum_{a_1+a_2+a_3=s}c_N(a_1,a_2,a_3,v)x^a
=\sum_{\substack{\lambda\vdash s\\\ell(\lambda)\le3}}
m_N(\lambda,v)s_\lambda(x).
\tag{2}
\]

The exact original coefficient support is

\[
\mathscr C=\{a:a_i\ge0,\ a_i+a_4\ge0\text{ for }i=1,2,3\},
\qquad j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{3}
\]

With $\rho=(2,1,0)$, the exact six-term Weyl formula is

\[
m_N(\lambda,v)
=\sum_{w\in S_3}\operatorname{sgn}(w)
c_N(\lambda+\rho-w\rho,v).
\tag{4}
\]

This is the complete signed SU index identity proved in [flavor-character.md](flavor-character.md).

Define

\[
\boxed{
d_{\rm fl}(\lambda,v)
=\lambda_3-\max(0,-v)
=\min(\lambda_3,\lambda_3+v).
}
\tag{5}
\]

If $d_{\rm fl}<0$, every coefficient on the right side of (4) is unsupported: its third electric coordinate is $\lambda_3-(w\rho)_3\le\lambda_3$, and its third coordinate plus $v$ is at most $\lambda_3+v$. Thus $m_N(\lambda,v)=0$ unless $d_{\rm fl}\ge0$.

The same condition follows at the cochain and cohomology representation level. Give the fine degrees of a coefficient generator by its theta multiplicities and its two nonnegative derivative degrees $(r,s)$. Under the original relation $q=x_1x_2x_3/p$, a polynomial flavor partition $\nu$ becomes $\nu+(s,s,s)$ and $v=r-s$. Therefore each physical highest weight obeys $\lambda_3\ge\max(0,-v)$.

This effective depth is a property of a flavor representation together with its spin difference. It is not the smallest electric coordinate of every weight in that representation. A representation with $\lambda_3=0$ can have balanced positive electric weights, so its removal is not merely removal of coefficients situated on a support facet.

For any depth threshold $D_N\ge0$, define the complete flavor projection

\[
\mathcal I_N^{\le D_N}
=\sum_{\substack{\lambda,v\\0\le d_{\rm fl}(\lambda,v)\le D_N}}
m_N(\lambda,v)s_\lambda(x)p^v,
\qquad
\mathcal I_N^{>D_N}=\mathcal I_N-\mathcal I_N^{\le D_N}.
\tag{6}
\]

These are coefficientwise finite signed series. They are the supercharacters of the corresponding isotypic subspaces of the exact classical cohomology. They preserve the original four-charge completion and include the entire source and SU factor. Taking absolute values only after this projection is essential.

## Finite coefficient inequality

Let $e_{N,D_N}(a)$ denote the coefficients of $\mathcal I_N^{\le D_N}$. Put

\[
U_{N,D_N}(J)
=\sum_{\substack{a\in\mathscr C\cap\mathbb Z^4\\
j(a)\le J\\
\min(a_3,a_3+a_4)\le D_N}}|c_N(a)|.
\tag{7}
\]

Then, for every $N\ge2$ and every $J\ge0$,

\[
\boxed{
\sum_{j(a)\le J}|e_{N,D_N}(a)|
\le6(J+2)^3 U_{N,D_N}(J).
}
\tag{8}
\]

To prove this, first take the complete coefficient norm of each Schur polynomial. Its coefficients are nonnegative, and Weyl's dimension formula gives

\[
\|s_\lambda\|_1=s_\lambda(1,1,1)
=\frac{(\lambda_1-\lambda_2+1)
(\lambda_1-\lambda_3+2)
(\lambda_2-\lambda_3+1)}2
\le(J+2)^3
\tag{9}
\]

on physical grade $j\le J$. Indeed, if $s=|\lambda|$, then $s\le j$: for $v\ge0$, $j=2s+3v\ge s$, and for $v<0$, the support condition gives $s\ge-3v$, again yielding $j\ge s$.

Now apply (4). Each Weyl-shifted coefficient has the same $s$, $v$, and physical grade as $m_N(\lambda,v)$. Moreover,

\[
\min\{a_3,a_3+v\}
=d_{\rm fl}(\lambda,v)-(w\rho)_3
\le D_N.
\tag{10}
\]

Terms outside $\mathscr C$ vanish. For each fixed $w$, the shift $\lambda\mapsto\lambda+\rho-w\rho$ is injective. Summing over its six choices and using (9) proves (8). No enlargement of the strip width is necessary.

All weights of $s_\lambda$ satisfy $a_i\ge\lambda_3$. Thus the projected series itself retains the support cone (3), including when $v<0$. In particular, every finite physical-grade prefix in (8) is finite.

## Local rate transfer

Let $D_N/n\to0$. For each fixed $K$, (1) and (8) imply

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\left(1+\sum_{j(a)\le Kn}|e_{N,D_N}(a)|\right)=0.
}
\tag{11}
\]

For details, fix $\delta>0$. Eventually $D_N\le\delta n$. Split (7) into $v\ge0$ and $v<0$. The first part lies in $a_3\le\delta n$. Apply the exact spin exchange

\[
(a_1,a_2,a_3,v)\longmapsto
(a_1+v,a_2+v,a_3+v,-v)
\tag{12}
\]

to the second part; its third coordinate is then at most $\delta n$. This transformation preserves $j$. In either strip, all remaining coordinates are bounded by a constant times $Kn$ using (3). The inherited estimate therefore bounds the limsup in (11) by $\Phi_K(\delta)$, after harmless adjustment of $K$. Send $\delta\downarrow0$. The added one supplies the lower bound zero, and the polynomial in (8) costs $o(n)$.

A fixed original window lies in $j\le Kn$ for some fixed $K$. Write $c_N=e_{N,D_N}+r_{N,D_N}$ for the coefficient decomposition (6). The triangle inequality in both directions gives

\[
\left|\log\left(1+\sum_W|c_N|\right)
-\log\left(1+\sum_W|r_{N,D_N}|\right)\right|
\le\log\left(1+\sum_W|e_{N,D_N}|\right).
\]

Using (11), taking the prescribed rank limit first, and then shrinking the window proves

\[
\boxed{
D_N=o(N^2)
\quad\Longrightarrow\quad
s_-^{>D_N}(\alpha)=s_-(\alpha),\qquad
s_+^{>D_N}(\alpha)=s_+(\alpha).
}
\tag{13}
\]

This holds through all integer gauge ranks, including vanishing coefficient windows. It does not rely on a signed lower bound already being known.

For a fixed positive fraction $D_N=\lfloor\delta n\rfloor$, the same proof gives a local error cap $\Phi_K(\delta)$ rather than zero. Since this cap tends to zero with $\delta$, every proposed positive entropy $S$ can be tested after a sufficiently small fixed positive determinant-depth cutoff. The exact conclusion is equality of the clipped rates $\max\{E,s_\pm\}$, with $E$ any valid error cap; a rate below $E$ is not claimed to be preserved.

## Complete Gaussian transfer

The projection also preserves the full Gaussian target after removing subquadratic depth. For every fixed $\kappa>0$ and $\alpha$,

\[
\boxed{
\lim_{N\to\infty}\frac1{2n}
\log\left(1+\sum_a|e_{N,D_N}(a)|^2
e^{-2\kappa|a-n\alpha|^2/n}\right)=0
\quad\text{if }D_N=o(n).
}
\tag{14}
\]

Here is an explicit tail justification. The global estimate in [four-charge-localization.md](four-charge-localization.md) gives, for each fixed $b>0$,

\[
|c_N(a)|\le e^{nC_b+bj(a)}.
\tag{15}
\]

Every flavor projection, with any selected set of $(\lambda,v)$, consequently obeys

\[
|e_N(a)|\le6(j(a)+2)^5e^{nC_b+bj(a)}.
\tag{16}
\]

Indeed, there are at most $(s+1)^2$ three-row partitions of $s$, each Schur weight multiplicity is at most (9), and every six-term Weyl difference has the bound (15) at unchanged physical grade. The polynomial in (16) can be absorbed into a constant times $e^{j(a)}$.

On $j(a)\le Kn$, equation (11) bounds the Gaussian norm by $e^{o(n)}$. On its complement, put $u=a/n-\alpha$ and $\gamma=(b+1)(2,2,2,3)$. Since the squared norm of the coefficient vector of $j$ is $21$, $j(a)>Kn$ implies

\[
|u|^2>\frac{(K-j(\alpha))^2}{21}
\qquad(K>j(\alpha)).
\]

Using $\gamma\cdot u\le\kappa|u|^2/2+|\gamma|^2/(2\kappa)$ and keeping half of the remaining Gaussian for the lattice sum bounds the logarithmic norm rate of the tail by

\[
C_b+(b+1)j(\alpha)+\frac{21(b+1)^2}{2\kappa}
-\frac\kappa{84}(K-j(\alpha))^2.
\tag{17}
\]

This tends to $-\infty$ as $K\to\infty$. The residual Gaussian lattice sum is polynomial in $N$. Thus (14) includes the entire charge tail. The same choice of $K$ works uniformly for $\alpha$ in a fixed compact set and $\kappa\ge\kappa_0>0$.

The weighted $\ell^2$ triangle inequality, with an extra coordinate one for the added one, now gives

\[
G_{N,\kappa}(\alpha)
-G^{>D_N}_{N,\kappa}(\alpha)\longrightarrow0.
\tag{18}
\]

For fixed $D_N=\lfloor\delta n\rfloor$, first choose $K$ in (17) so that the tail has negative rate, and then use the prefix cap $\Phi_K(\delta)$. The Gaussian low-depth error can therefore also be made arbitrarily small by a fixed positive $\delta$, uniformly on a compact set and for $\kappa\ge\kappa_0$.

## Common collision remainder

The [sixth collision construction](macroscopic-collision-geometry.md) defines the actual cohomology subspace

\[
\mathcal J_N
=K_{N,>M_N}\cap
\operatorname{im}[H^\bullet(F_N)\longrightarrow H_N],
\quad M_N=\max\{1,\lfloor N/14\rfloor\},
\tag{19}
\]

where $F_N$ requires more than $R_N=\lfloor n/10\rfloor$ off-block factors for every selected partition with Levi color dimension at most $n/24$. Its quotient obeys an ordinary dimension bound, before taking physical Euler signs. At the benchmark it gives complete coefficient error below $6.071$ and complete Gaussian error below $6.082$ for $\kappa\ge16$.

The maps and ideals defining (19) act only on color indices and retain every flavor and derivative species. They therefore commute with the physical polynomial $GL_3$ action and the spin-difference action. In each finite grade, these actions are semisimple. Let $P_{\le D_N}$ and $P_{>D_N}$ denote their isotypic projections in (6), and set

\[
\boxed{\mathcal J_N^{>D_N}=P_{>D_N}\mathcal J_N.}
\tag{20}
\]

Applying the exact isotypic projection to $0\to\mathcal J_N\to H_N\to H_N/\mathcal J_N\to0$ gives

\[
0\longrightarrow\mathcal J_N^{>D_N}
\longrightarrow P_{>D_N}H_N
\longrightarrow P_{>D_N}(H_N/\mathcal J_N)
\longrightarrow0.
\tag{21}
\]

Consequently the error in replacing the full index by the signed character of (20) is exactly

\[
\boxed{
\operatorname{sch}H_N-\operatorname{sch}\mathcal J_N^{>D_N}
=\operatorname{sch}(P_{\le D_N}H_N)
+\operatorname{sch}\bigl(P_{>D_N}(H_N/\mathcal J_N)\bigr).
}
\tag{22}
\]

The first term is the low-depth error controlled above. The second is an actual subspace of the discarded quotient, so its ordinary dimension in every physical charge cannot exceed that of the quotient. In particular, flavor projection does not enlarge any of the previously proved weighted dimension or Gaussian bounds. This controls the overlap directly; no commutation of unrelated phase masks is assumed.

Choose a sufficiently small fixed $\delta>0$ and $D_N=\lfloor\delta n\rfloor$ so that the low-depth caps are smaller than those of the quotient. Equations (19)–(22) then retain the same strict benchmark caps:

\[
\lim_{\epsilon\downarrow0}\limsup_N L^{\rm error}_{N,\epsilon}(\alpha_*)<6.071,
\qquad
\limsup_NG^{\rm error}_{N,\kappa}(\alpha_*)<6.082
\quad(\kappa\ge16).
\tag{23}
\]

The choice of $\delta$ exists by (1), (17), and the fixed strict margins; no optimized numerical value is asserted. Thus one remainder simultaneously has joint macroscopic scalar-collision support, the extensive normal representative condition, and effective flavor determinant depth greater than $\delta N^2$. Establishing the original benchmark entropy is equivalent to establishing it for this complete signed cohomology subspace. The rate of that subspace has not been evaluated.

## Exterior and derivative structure

The companion [exterior filtration](signed-parity-filter.md) is another exact operation on the full relative CE complex. If $k$ counts one selected undifferentiated pair-fermion $\Psi_{12}$ and $\ell$ is CE degree, the decreasing filtration $\ell+k\ge p$ has first differential

\[
\delta\Psi_{12}=[X_1,X_2].
\]

Its first page is the full remaining alphabet tensored with the Koszul homology of the commuting-pair ideal, followed by gauge invariants. A Jordan-stratum dimension and regular-sequence argument proves that this Koszul homology vanishes above $k=N-1$. The filtration is bounded at every original four-charge grade and recovers its signed Euler coefficient exactly. The induced intersection filtration on any actual collision kernel, including (19) or (20), has associated graded supported in those same $N$ exterior channels.

This is not a hard deletion of high-fermion monomials and not a single-parity theorem. The companion constructs actual even and odd cohomology classes at identical macroscopic flavor highest weights approaching the benchmark. They are Cartan visible and have already been discarded at the entropy scale, so they do not establish parity mixing in (20). They do show that representation labels alone cannot certify parity before the collision kernel is specified.

The second companion, [BMN derivative completion](signed-bmn-character.md), gives the exact recovery

\[
\boxed{
m_N(\lambda,v)
=\sum_{s=\max(0,-v)}^{\lambda_3}
e_N^{s+v,s}\bigl(\lambda-(s,s,s)\bigr),
}
\tag{24}
\]

where $e_N^{r,s}$ is the complete signed multiplicity in the fine derivative sector. Its finite bicomplex retains the BMN differential, the module action on positive currents, and the current bracket. The number of admissible sectors in (24) is $d_{\rm fl}(\lambda,v)+1$; nonzero contributions are not asserted for every sector.

Equation (24) explains the consequence of the new depth reduction. Any family isolated by removing balanced derivatives at spin zero has $\lambda_3=0$ and lies in the zero-rate sector. A representation family in (20), however, has a macroscopic admissible derivative interval. Its signed lower rate requires completing those terms. The BMN inclusion is a fine-graded cohomological retract, but that does not make its Euler coefficient a lower bound after the physical quotient: already $c_N(1,1,1,0)=-1+1=0$ for every $N\ge3$, with the two terms supplied by surviving BMN and current classes.

## Local lower in the supported sector

The known ordinary-core lower can be transferred to the new collision/normal sector at its original charge. This gives an actual signed multiplicity family in that sector, but no new intensive-charge region and no transport toward the dressed plateau.

Fix an equal-electric point

\[
\alpha_0=(a_0,a_0,a_0,0),\qquad
S_0=\widehat s_{\rm dress}(\alpha_0)>0,
\qquad j_0=6a_0,
\tag{25}
\]

in the sufficiently large-charge ordinary-core family of [flavor-asymptotic.md](flavor-asymptotic.md). Its imported complete two-saddle theorem gives, with $k_N$ nearest to $(n-1)a_0$,

\[
\max_{q=0,1}|m_N((k_N+q)^3,0)|
\ge c_0N^{-9}e^{(n-1)S_0}
\tag{26}
\]

for every sufficiently large integer $N$. The original ordinary-core upper rate is also inherited from that same pinned input. Neither contour theorem is re-established here.

Use the general collision and normal dimension bounds of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md), with $A_0=8\zeta(3)/9$. Choose the following fixed positive parameters:

\[
b_0=\frac{S_0}{8j_0},\qquad
\gamma=\min\left\{\frac14,\frac{S_0b_0^2}{16A_0}\right\},
\]
\[
\delta_0=z_0=
\min\left\{\frac14,\frac{S_0b_0^2}{32A_0}\right\},
\qquad
\rho_0=\min\left\{\frac18,
\frac{S_0}{16\log(1/z_0)}\right\}.
\tag{27}
\]

Define $\mathcal J_N(\gamma,\delta_0,\rho_0)$ as in (19), now with collision cutoff $\max\{1,\lfloor\gamma N\rfloor\}$, selected Levi color mass at most $\delta_0n$, and normal cutoff $\lfloor\rho_0n\rfloor$. These are all fixed positive fractions before $N\to\infty$. The quotient ordinary dimension, evaluated at physical charges approaching $\alpha_0$, has rate at most

\[
\max\left\{
b_0j_0+\frac{A_0\gamma}{b_0^2},\quad
b_0j_0+\frac{A_0(\delta_0+z_0)}{b_0^2}
+\rho_0\log(1/z_0)
\right\}
\le\frac{S_0}{4}.
\tag{28}
\]

The first bound is at most $3S_0/16$ and the second at most $S_0/4$. The numbers of restriction and normal targets contribute only $O(N)$ to the logarithm. A highest-weight multiplicity in a genuine quotient supermodule has absolute superdimension at most the ordinary dimension of its highest-weight charge space. Therefore the error between the full signed multiplicity and that of $\mathcal J_N(\gamma,\delta_0,\rho_0)$ is at most $e^{(S_0/4+o(1))n}$ for either partition in (26).

Subtracting that error from (26) proves the actual supported-sector lower

\[
\boxed{
\max_{q=0,1}
\left|m_{\mathcal J_N(\gamma,\delta_0,\rho_0)}
((k_N+q)^3,0)\right|
\ge\frac{c_0}{2}N^{-9}e^{(n-1)S_0}
}
\tag{29}
\]

for all sufficiently large integer ranks. Its matching upper rate is $S_0$, by the inherited ordinary-core upper theorem and (28). The successful determinant power can depend on rank; the maximum over two neighboring powers is necessary.

Choose a fixed flavor cutoff $0<\delta_{\rm fl}<a_0$ small enough that its local low-depth error cap from (1) is below $S_0/4$. Both rectangular partitions in (29) then lie in $P_{>\delta_{\rm fl}n}\mathcal J_N$ for all sufficiently large $N$. The exact Weyl extraction for this subspace shows that one of the twelve original charge positions supplied by the two six-term differences has absolute signed coefficient at least one sixth of the maximum in (29). Their intensive charges all tend to $\alpha_0$. The quotient estimate and the low-depth estimate also give the matching local upper rate. Thus the high-depth joint supported sector itself has both local rates equal to $S_0$ at $\alpha_0$.

Every class counted in this family belongs to cohomology supported on a joint collision of multiplicity greater than $\gamma N$, and has representatives obeying the extensive normal-order condition for the chosen Levi color bound. Equation (29) concerns its completed physical signed multiplicity, not its ordinary dimension or a BMN truncation. It is a local refinement of an established equality region. Its proof supplies no lower bound at the finite dressed benchmark or at any previously uncontrolled charge.

## Remaining lower problem

No lower bound at a previously uncontrolled intensive charge or interior entropy gap against gravity was proved. The supported family (29) uses the inherited ordinary-core signed amplitude at the same charge. The positive low-degree Kostka examples from the preceding batch do not supply a physical lower bound, and no such use is made here.

The new result is an actual signed-sector reduction with full coefficient and Gaussian control, and a compatible common remainder (20). A successful representation argument must estimate its signed multiplicities after the derivative completion (24) and the remaining finite differentials. An unsigned multiplicity, one surviving BMN class, a scalar determinant tower, or a flavor label without a kernel-specific parity theorem does not evaluate that object.
