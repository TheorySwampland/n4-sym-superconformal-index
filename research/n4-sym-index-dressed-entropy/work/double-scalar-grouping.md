# Double scalar Young grouping

Date: 2026-10-18. A finite inward peeling of the actual common gauge torus gives an exact expansion into ordered Young-diagram clusters with free centers. A size-dependent packing of the center circles then gives a meromorphic continuation to an exterior scalar annulus of width $O(N^{-1})$, while every gauge ratio remains in a fixed annulus. No auxiliary framing or JK prescription is assumed. The original source and Weyl normalization are retained. This is an algebraic and contour result, not a sharp signed-pressure estimate; the new derivation awaits independent review.

The local corner identity is from [double-scalar-corner.md](double-scalar-corner.md). The physical normalization and joint scalar-root structure are from the frozen [double-scalar-pole.md](double-scalar-pole.md).

## Functional and cluster weight

Put

$$
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)},
\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
$$

For a symmetric, common-scale-invariant function $F$, initially holomorphic on a fixed annulus of gauge ratios, define

$$
\mathcal Z_N[F]
=\frac{c(t,u)^N}{N!}
\oint_{\mathbb T^N}
\prod_{i\ne j}W(z_i/z_j)F(z_1,\ldots,z_N)
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{1}
$$

The initial chamber is $|t|,|u|<1$. The full physical $U(N)$ index has $F=e^{R_N}$, where

$$
R_N=\sum_{m\ge1}\frac{a_m}{m}(1-t^m)(1-u^m)p_m p_{-m},
\qquad
a_m=1-\frac{1-w^m}{(1-p^m)(1-(tuw/p)^m)}.
\tag{2}
$$

For $SU(N)$ divide (1) by $c e^A$, where $A=R_1$. Thus the final $SU(N)$ formula has $c^{N-1}$ and the insertion $e^{R_N-A}$. No scalar, transverse, or vector contribution has been removed from this insertion.

For a Young diagram $\lambda\subset\mathbb Z_{\ge0}^2$, put $\chi_{ij}=t^iu^j$. The root box is $(0,0)$. Let $a_\lambda(s)$ and $l_\lambda(s)$ be its arm and leg lengths, with the $t$ direction along a row. Define

$$
\mathcal E_\lambda(t,u)
=\prod_{s\in\lambda}
\left(1-t^{a_\lambda(s)+1}u^{-l_\lambda(s)}\right)
\left(1-t^{-a_\lambda(s)}u^{l_\lambda(s)+1}\right),
$$

$$
\boxed{
C_\lambda(t,u)
=\frac{(1-tu)\displaystyle\prod_{s\in\lambda\setminus\{(0,0)\}}
(1-\chi_s^{-1})(1-tu\chi_s)}
c(t,u)^{|\lambda|}\mathcal E_\lambda(t,u)}.
\tag{3}
$$

In particular $C_{(1)}=1$. All identities below are first taken at generic parameters and then as meromorphic identities. Individual factors in (3) are not assigned independent values at a parameter collision.

There is an entirely local definition of the same weight. Set $C_{(1)}=1$. With

$$
P_\lambda(w)
=\prod_{s\in\lambda}W(w/\chi_s)W(\chi_s/w),
$$

adding an addable box $a$ gives

$$
C_{\lambda\cup\{a\}}
=C_\lambda\,
\operatorname*{Res}_{w=\chi_a}P_\lambda(w)\frac{dw}{w}.
\tag{4}
$$

The residue in (4) is the coefficient after multiplying by $1-\chi_a/w$, with no extra sign. The corner product makes it explicit:

$$
\operatorname*{Res}_{w=\chi_a}P_\lambda(w)\frac{dw}{w}
=\frac{(1-\chi_a^{-1})(1-(tu\chi_a)^{-1})
\prod_{r\in\operatorname{Rem}(\lambda)}
(1-tu\chi_r/\chi_a)(1-\chi_r/\chi_a)}
{\prod_{b\in\operatorname{Add}(\lambda)\setminus\{a\}}
(1-\chi_b/\chi_a)
\prod_{b\in\operatorname{Add}(\lambda)}
(1-\chi_b/(tu\chi_a))}.
\tag{5}
$$

Incomparable addable boxes have no mutual scalar pole at generic parameters, so their two residues commute. Every two Young growth orders are related by swaps of such boxes. Hence (4) is independent of the growth order. Cancelling the changed row and column factors in $\mathcal E_\lambda$ shows that (3) obeys (4); the value at one box fixes its normalization.

The hook factors in (3) also agree with the standard framed localization weight in [Felder and Müller-Lennert, Theorem 1](https://arxiv.org/html/1709.05232v2#S2.Thmtheorem1). That theorem concerns a framed integral and is only a useful normalization comparison here. The proof below uses the original unframed torus.

## Exact ordered expansion

Let $(\lambda_1,\ldots,\lambda_k)$ be an ordered list of nonempty Young diagrams, with

$$
\ell_\alpha=|\lambda_\alpha|,
\qquad
\sum_{\alpha=1}^k\ell_\alpha=N,
\qquad
n_\alpha=\sum_{\beta=\alpha}^k\ell_\beta,
\qquad
s_\alpha=\sum_{\beta<\alpha}\ell_\beta.
$$

For centers $v_1,\ldots,v_k$, write

$$
V_\lambda(v)=\bigcup_{\alpha=1}^k
\{v_\alpha\chi_s:s\in\lambda_\alpha\},
$$

$$
\mathcal K_\lambda(v)
=\prod_{\alpha<\beta}
\prod_{s\in\lambda_\alpha,\,r\in\lambda_\beta}
W\!\left(\frac{v_\alpha\chi_s}{v_\beta\chi_r}\right)
W\!\left(\frac{v_\beta\chi_r}{v_\alpha\chi_s}\right).
\tag{6}
$$

Choose $h>0$ below the source's gauge-annulus width, and take the packed center circles

$$
\boxed{
|v_\alpha|=r_\alpha,
\qquad
\log r_\alpha
=-\frac hN\left(s_\alpha+\frac{\ell_\alpha}{2}-\frac N2\right).
}
\tag{7}
$$

Then the exact expansion is

$$
\boxed{
\mathcal Z_N[F]
=c(t,u)^N
\sum_{k=1}^N
\sum_{\substack{\lambda_1,\ldots,\lambda_k\ne\varnothing\\
\sum_\alpha|\lambda_\alpha|=N}}
\frac{\prod_{\alpha=1}^k C_{\lambda_\alpha}(t,u)}
{\prod_{\alpha=1}^k n_\alpha}
\oint_{\prod_\alpha\{|v_\alpha|=r_\alpha\}}
\mathcal K_\lambda(v)F(V_\lambda(v))
\prod_\alpha\frac{dv_\alpha}{2\pi iv_\alpha}.
}
\tag{8}
$$

The ordering in (8) matters. In particular, it is not valid to replace $\prod n_\alpha$ by $\prod\ell_\alpha$ while leaving a single ordered contour integral. For $N=3$, the size orders $(2,1)$ and $(1,2)$ have weights $1/3$ and $1/6$, respectively. Their center cycles are different.

## Inward peeling proof

Write $\delta_t=-\log|t|$, $\delta_u=-\log|u|$, and $\delta_* =\max(\delta_t,\delta_u)$. It suffices to prove (8) in the nonempty open chamber

$$
0<\delta_t,\delta_u,
\qquad
N\delta_*<\frac{g}{4N},
\qquad
0<g<h,
\tag{9}
$$

with generic radii of distinct scalar contents. A small generic perturbation avoids simultaneous corner-crossing radii; the final rational identity removes this temporary restriction.

Freeze the largest remaining label as an anchor on the current common circle. Shrink all other remaining circles together by the factor $e^{-g/N}$. Internal pairs of moving variables retain equal radii, so no scalar pole between them crosses. Residues can only attach a moving variable to a cluster already anchored on a fixed circle.

For one cluster, the exact corner product is

$$
P_\lambda(w)
=\frac{(1-w^{-1})(1-(tu w)^{-1})
\prod_{r\in\operatorname{Rem}(\lambda)}
(1-tu\chi_r/w)(1-\chi_r/w)}
{\prod_{a\in\operatorname{Add}(\lambda)}
(1-\chi_a/w)(1-\chi_a/(tu w))}.
\tag{10}
$$

The first denominator gives positive addable contents $w=\chi_a$. The second gives reverse contents $w=\chi_a/(tu)$. The latter never cross the moving frontier:

* If $a=(i,j)$ has $i,j\ge1$, its reverse content is the already occupied southwest box $(i-1,j-1)$.
* If $a=(i,0)$, its reverse content is $t^{i-1}/u$, radially outside the already occupied axis box $(i-1,0)$.
* If $a=(0,j)$, the analogous reverse content is $u^{j-1}/t$.

Every occupied box was captured before the present inward frontier, so all these reverse contents are on its outer side. When a new positive corner first becomes addable, its radius is smaller than that of the last parent which made it addable. Its subsequent crossing is therefore in the forward direction. This proves inductively that every actual residue cluster is a Young diagram, with one simple residue per new box. In particular, the repeated-content reverse pole exhibited in double-scalar-corner.md is present algebraically but is never crossed by this homotopy.

The chamber (9) has a second role. Every possible content in a diagram of at most $N$ boxes, and every possible next addable content, lies above $e^{-N\delta_*}>e^{-g/N}$ relative to its anchor. Thus the whole cluster stage finishes before the remaining common circle reaches its next prescribed radius. No positive or reverse pole of a finished cluster can attach another variable at a later stage.

After this shrink, freeze the largest surviving label on the new circle and repeat. There are at most $N$ stages and $N-1$ residues, all within total logarithmic spread $g$. Each term ends with an ordered list of Young clusters whose centers initially lie on circles $1,e^{-g/N},\ldots,e^{-g(k-1)/N}$. The insertion $F$ is simply evaluated at the residue configuration; its symmetry is retained among all unassigned labels at every step.

If a stage starts with $n$ labels and its anchored cluster has $\ell$ boxes, there are

$$
\binom{n-1}{\ell-1}(\ell-1)!
=\frac{(n-1)!}{(n-\ell)!}
$$

assignments of the other labels to its distinct contents. The radial order of those contents specifies one actual crossing history. Their residues give $C_\lambda$ by (4). Multiplying over the stages and retaining the original $1/N!$ gives

$$
\frac1{N!}\prod_{\alpha=1}^k
\frac{(n_\alpha-1)!}{(n_\alpha-\ell_\alpha)!}
=\frac1{\prod_{\alpha=1}^k n_\alpha}.
\tag{11}
$$

All signs are the usual positive signs in an outer-circle integral minus an inner-circle integral. Complex signs within $C_\lambda$ remain untouched. This proves (8) on the initial center cycles.

## Packing and exterior continuation

For each fixed ordered size list, deform its center radii to (7) while still in (9). After an immaterial common rescaling, interpolate their logarithmic radii linearly. Both the initial and final lists are ordered; every adjacent center gap stays at least $\min(g,h)/N$. The scalar displacement of any cluster member is at most $N\delta_*$. Making the open chamber (9) smaller if necessary therefore keeps every intercluster scalar denominator away from zero during this deformation. The source remains in a gauge-ratio annulus of total width at most $h+2N\delta_*$. This is a deformation of closed center tori, with no new residue.

Now fix these packed circles. Let $t_0,u_0$ have unit modulus, and write

$$
t=t_0e^\sigma,\qquad u=u_0e^\tau,
\qquad
|\Re\sigma|,|\Re\tau|\le\frac bN,
\qquad h>4b.
\tag{12}
$$

A member of a cluster of size $\ell$ has radial displacement at most $b(\ell-1)/N$ from its center. For $\alpha<\beta$, the center gap is

$$
\log r_\alpha-\log r_\beta
=\frac hN\left(\frac{\ell_\alpha+\ell_\beta}{2}
+\sum_{\alpha<\gamma<\beta}\ell_\gamma\right).
$$

Consequently the logarithmic radius gap between any member of cluster $\alpha$ and any member of cluster $\beta$ is at least

$$
\frac1N\left[
\left(\frac h2-b\right)(\ell_\alpha+\ell_\beta)+2b
\right]>\frac bN.
\tag{13}
$$

Neither ratio can therefore equal $t^{\pm1}$ or $u^{\pm1}$. Every denominator in the intercluster kernel (6) remains nonzero on the closed center tori throughout (12). All cluster members have total logarithmic spread less than $h+2b$. If this lies inside the source's holomorphy annulus, every integral in (8), without its explicit factor $\prod C_\lambda$, is holomorphic in the parameter domain.

Thus (8) supplies the meromorphic continuation of the original inward functional to (12), including the simultaneous exterior region $|t|,|u|>1$. The only termwise parameter poles are in the finite rational cluster weights. The continuation does not shrink a gauge contour to zero, and its gauge span is $O(h+b)$ rather than $O(Nh)$ or $O(N^2\delta_*)$.

For the physical source (2), choose a strict remaining-fugacity chamber with geometric decay of $a_m$. Taking $h$ and $b$ below that fixed decay margin keeps the complete Fourier series normally convergent on the swept gauge annulus. The balance dependence of $a_m$ must be included in this choice; no Fourier truncation is required.

## Collision and deficit

At $t=u$ or at roots of unity, individual hook factors in (3) may vanish. Formula (8) prescribes grouping before taking such a limit: first sum the relevant shape terms on their common size-dependent center cycle, and retain the meromorphic continuation of the finite total expression. No absolute estimate of individual divergent shape terms is implied. At fixed remaining physical charge, the exact Ward rational form in double-scalar-pole.md independently shows that all mixed scalar divisors cancel in the complete result; the separate scalar-root poles are genuine and must remain.

For an ordered cluster list, define its deficit by

$$
D=\sum_\alpha(\ell_\alpha-1)=N-k.
\tag{14}
$$

The actual support now consists of Young diagrams, so its labeled square-grid graph has degree at most four. At a common scalar phase $t_0=u_0=\zeta\ne1$, the real-phase configuration therefore obeys the previously conditional bound

$$
\sum_v d_{\mathbb T}(\arg v,c)^2
\ge\frac{\operatorname{dist}(\arg\zeta,2\pi\mathbb Z)^2}{8}D
\tag{15}
$$

for every comparison angle $c$. This is a support statement for the exact expansion. It does not itself control the signed center integral on the packed complex circles.

In particular, even the singleton centers in (7) span $h=O(1)$. Moving the full source to those circles can cost $O(hN^2)$, and the $O(N)$ radial-source estimate for diagrams with real unit-modulus centers cannot be applied here without another argument. The exterior width supplied by (12) is $O(N^{-1})$, including at finite deficit. Neither a fixed exterior annulus for the finite-deficit sector nor a sharp signed pressure bound follows from (8). Those are the next analytic tasks.

## Verification

The reproducible script [double_scalar_peeling_check.py](double_scalar_peeling_check.py) checks the corner recursion against (3) for all diagrams through size seven and compares (8) against the original common-torus integral for $N=2,3$ with

$$
F=1+0.17p_1p_{-1}+0.03p_2p_{-2},
\quad
t=0.983e^{0.73i},\quad u=0.977e^{0.51i},\quad h=0.6.
$$

The corner-weight relative error is below $6.1\times10^{-15}$. With 2048-point angular quadrature for the original integral and 256-point quadrature for each packed center integral, the relative discrepancies are $3.3\times10^{-15}$ and $1.2\times10^{-14}$, respectively. These checks include the ordered-composition weights and a nonconstant source; the proof is the finite contour argument above.
