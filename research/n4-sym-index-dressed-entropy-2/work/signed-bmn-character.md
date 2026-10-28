# BMN character and exact derivative completion

Date: 2026-10-28. Sixth analytic batch. Status: exact finite-rank signed recovery, finite derivative bicomplex, and an evaluated boundary family, awaiting independent review. No new positive quadratic coefficient lower bound is obtained. No numerical study was used.

The [entry](../ENTRY.md) was reread in full, together with the [current report](../output/report.md), [signed complex](signed-cohomology-complex.md), [collision reduction](torsion-collision-entropy.md), [flavor asymptotic](flavor-asymptotic.md), [flavor transport](flavor-dressed-transport.md), and [scalar Green resummation](scalar-green-pressure.md). This note applies the Markdown style skill.

## Exact recovery

The zero-derivative BMN complex is a cohomological retract of the complete classical complex before the five bookkeeping weights are collapsed to the physical four charges. This does not give a signed coefficient injection. At a physical charge $a=(a_1,a_2,a_3,v)$, the complete coefficient is

\[
\boxed{
c_N(a)=\sum_{s=\max(0,-v)}^{\min(a_1,a_2,a_3)}
e_N\bigl(a_1-s,a_2-s,a_3-s;s+v,s\bigr),
}
\tag{1}
\]

where $e_N(n_1,n_2,n_3;r,s)$ is the signed Euler coefficient in the five independent bookkeeping degrees. An empty sum is zero. Every term in (1) belongs to an actual finite-dimensional cohomology piece of the full complex. The terms can have opposite signs even when the zero-derivative class survives in cohomology.

There is an exact flavor version. Let $e_N^{r,s}(\nu)$ be the signed polynomial $GL_3$ multiplicity of highest weight $\nu$ in the sector with derivative degrees $(r,s)$. For a physical flavor partition $\lambda=(\lambda_1\ge\lambda_2\ge\lambda_3\ge0)$ and spin difference $v$,

\[
\boxed{
m_N(\lambda,v)
=\sum_{s=\max(0,-v)}^{\lambda_3}
e_N^{s+v,s}\bigl(\lambda-(s,s,s)\bigr).
}
\tag{2}
\]

The number of admissible sectors is

\[
1+\min(\lambda_3,\lambda_3+v)
\tag{3}
\]

when the right side is positive. Formula (3) counts admissible sectors; it does not assert that each sector is nonzero. At $v=0$, a depth-zero flavor projection keeps only BMN cohomology. At determinant depth of order $N^2$, there are order $N^2$ admissible balanced derivative sectors. A parity or signed lower theorem for only the BMN term does not evaluate (2).

## Derived matrix complex

Put $\mathfrak g=\mathfrak{sl}_N$ and $B=\Lambda(\theta_1,\theta_2,\theta_3)$. The BMN complex is

\[
C_N^{\rm B}=C^\bullet(\mathfrak g[B],\mathfrak g;\mathbb C).
\tag{4}
\]

It has three even traceless matrix generators $X_i$, three odd generators $\Psi_{ij}=-\Psi_{ji}$, and one even generator $F$. Their weights and differential can be normalized as

\[
\begin{gathered}
\operatorname{wt}(X_i)=x_i,\qquad
\operatorname{wt}(\Psi_{ij})=x_ix_j,\qquad
\operatorname{wt}(F)=x_1x_2x_3,\\
dX_i=0,\qquad d\Psi_{ij}=[X_i,X_j],\\
dF=[X_1,\Psi_{23}]+[X_2,\Psi_{31}]+[X_3,\Psi_{12}].
\end{gathered}
\tag{5}
\]

Gauge invariants are taken after forming this differential algebra. Its ordinary derived homological degrees are $0,1,2$ for $X,\Psi,F$. At total theta degree $h$, these equal $h$ minus the Chevalley–Eilenberg cochain degree, so the homological parity is exactly the physical parity.

For full $\mathfrak{gl}_N$ matrices, (5) is the explicit derived representation model of $\mathbb C[X_1,X_2,X_3]$ associated with the potential $\operatorname{Tr}X_1[X_2,X_3]$. The $\mathfrak{sl}_N$ complex removes its free central seven-generator factor. The matrix model and its cofibrant resolution are recorded in [D’Alesio, Example 3(3), equations (2.27)–(2.28)](https://inspirehep.net/files/7c32d3fb0ca32f6eae9851a0516a3a54#page=16). The full classical relative complex comes from [Chang–Yin, Section 3](https://arxiv.org/html/1305.6314v2#S3).

Thus replacing (5) by the ordinary commuting-matrix critical locus discards higher representation homology. The latter can have both parities at one electric charge. No purity or concentration theorem for that higher homology is supplied by the critical-locus description.

The BMN Euler character is the finite-rank signed integral

\[
\mathcal B_N(x)
=\int_{SU(N)}dU\,
\operatorname{PE}\!\left[
\left(\sum_i x_i-\sum_{i<j}x_ix_j+x_1x_2x_3\right)
\chi_{\rm ad}(U)\right],
\quad
\chi_{\rm ad}(U)=\operatorname{Tr}U\operatorname{Tr}U^{-1}-1.
\tag{6}
\]

This is the supercharacter of the derived complex, including the odd relation generators and the even syzygy generator. It is not the ordinary Hilbert series of commuting triples.

## Finite derivative bicomplex

Let

\[
L=\mathfrak g[B]\otimes\mathbb C[z_+,z_-],\qquad
L_0=\mathfrak g[B],\qquad
J=\mathfrak g[B]\otimes(z_+,z_-)\mathbb C[z_+,z_-].
\tag{7}
\]

Evaluation at $z_+=z_-=0$ and inclusion of the constant currents give the split extension $L=L_0\ltimes J$. In particular, the corresponding cochain pullback and restriction maps compose to the identity on $C_N^{\rm B}$. Therefore BMN cohomology injects into the full classical cohomology in fine derivative degree $(0,0)$.

Define

\[
W^q=\operatorname{Sym}_{\rm s}^{q}(\Pi J^\vee).
\]

The complete relative Chevalley–Eilenberg complex is the total complex of

\[
\boxed{
C^{p,q}=C^p(L_0,\mathfrak g;W^q),
\qquad d=d_0+d_J,
\qquad \deg(d_0)=(1,0),\quad\deg(d_J)=(0,1).
}
\tag{8}
\]

Here $d_0$ includes both the BMN bracket and the actual $L_0$ action on $W^q$. The term $d_J$ is the positive-current bracket. The extension is split, so there is no extension-cocycle differential of a third bidegree. The Lie superalgebra identities give $d_0^2=d_J^2=d_0d_J+d_Jd_0=0$.

This is also a direct verification: splitting a positive-derivative coefficient generator in the quadratic CE differential produces either one zero-derivative and one positive-derivative generator, or two positive-derivative generators. These are exactly the two terms in (8).

In fine degree $(n_1,n_2,n_3;r,s)$,

\[
0\le q\le r+s,\qquad 0\le p\le n_1+n_2+n_3.
\tag{9}
\]

Every positive-derivative generator costs at least one unit of $r+s$, and every BMN generator costs at least one theta unit. Thus (8) is a finite bicomplex in each such degree, including degrees proportional to $N^2$. Its spectral sequence can be taken with

\[
E_1^{p,q}=H^p(L_0,\mathfrak g;W^q).
\tag{10}
\]

No collapse is assumed. Because the total complex is finite in each degree, its Euler coefficient is already the Euler coefficient of (10). A cochain with bidegree $(p,q)$ and total theta degree $|n|$ has parity $p+q+|n|$ modulo two. Consequently the exact physical coefficient has the finite formula

\[
\boxed{
c_N(a_1,a_2,a_3,v)
=\sum_{s=\max(0,-v)}^{\min_i a_i}
(-1)^{a_1+a_2+a_3+s}
\sum_{p,q}(-1)^{p+q}
\dim E_{1,\,a-s\mathbf1;,s+v,s}^{p,q}.
}
\tag{11}
\]

The outer sign uses $|n|=a_1+a_2+a_3-3s$. Formula (11) is a finite representation-theoretic target for all missing derivative sectors. The coefficients in (10) are nontrivial $L_0$ modules. Replacing them by trivial copies according only to their dimensions would lose the mixed BMN/current differential.

To derive (1), a fine weight $x^n p^r q^s$ becomes $x^{n+s\mathbf1}p^{r-s}$ after $q=x_1x_2x_3/p$. Nonnegative $n,r,s$ give exactly the bounds in (1). To derive (2), use

\[
(x_1x_2x_3)^s s_\nu(x)
=s_{\nu+(s,s,s)}(x).
\tag{12}
\]

These steps retain the original four-charge completion; no independent derivative fugacity is kept in the final observable.

## Complete virtual insertion

The same recovery has a direct character form, useful without computing a spectral sequence. Set

\[
P(x)=(1-x_1)(1-x_2)(1-x_3),\qquad
f_{\rm B}=1-P(x),
\]

and, temporarily with $p,q$ independent,

\[
f_{\rm J}
=-P(x)\left(\frac1{(1-p)(1-q)}-1\right).
\tag{13}
\]

The exact full five-graded character is

\[
\mathcal E_N(x;p,q)
=\int dU\,\operatorname{PE}[f_{\rm B}\chi_{\rm ad}]
\sum_{r,s\ge0}p^rq^s V_{r,s}(x;U),
\]

where

\[
\boxed{
\sum_{r,s\ge0}p^rq^sV_{r,s}(x;U)
=\operatorname{PE}[f_{\rm J}\chi_{\rm ad}].
}
\tag{14}
\]

Each $V_{r,s}$ is a finite virtual gauge/flavor character. Its gauge constituents occur in sums of tensor powers $\mathfrak g^{\otimes q}$ with $q\le r+s$. Formula (14) is the full supercharacter of the coefficient modules in (8), retaining all their exterior signs. It is not a positive occupation replacement.

For every $(r,s)\ne(0,0)$,

\[
\boxed{V_{r,s}(x;U)\in P(x)\,R(SL_N)[x_1,x_2,x_3].}
\tag{15}
\]

Indeed, setting any $x_i=1$ makes every Adams transform of $f_{\rm J}$ vanish, so (14) becomes one. Every positive $(r,s)$ coefficient is therefore divisible by each $1-x_i$, hence by their product. Polynomial division by these monic factors is valid in the representation ring. This is a finite-difference structure, not a smallness estimate: fixed finite differences can retain quadratic exponential coefficients.

The first coefficients are explicit:

\[
V_{1,0}=V_{0,1}=-P\chi_{\rm ad},\qquad
\boxed{V_{1,1}=P^2\chi_{\rm ad}^2-P\chi_{\rm ad}.}
\tag{16}
\]

The mixed coefficient in (16) comes from the product of the two first-order terms and the single $(1,1)$ current mode. No Adams mode $m\ge2$ contributes to bidegree $(1,1)$.

For completeness, the ordinary coefficient-module size through total derivative degree $D$ is controlled uniformly. Forget parity and replace exterior generators by polynomial generators. There are $8(d+1)(N^2-1)$ generators of derivative degree $d\ge1$, so for $0<u\le1/2$ the logarithm of this ordinary majorant is at most $96(N^2-1)u$. For $1\le D\le48(N^2-1)$, evaluating at $u=D/[96(N^2-1)]$ gives

\[
\boxed{
\log\dim W_{\le D}
\le D\log\frac{96e(N^2-1)}D.
}
\tag{17}
\]

Here $W_{\le D}$ includes all theta degrees, derivative splits, and positive-current cochain numbers. Thus $D=o(N^2)$ gives a subquadratic coefficient-module size. This does not bound the inserted BMN cohomology in (10), whose module action remains essential. At $D=\Theta(N^2)$, (17) allows a quadratic exponent.

## Explicit opposite-parity completion

For every $N\ge3$, the complete physical coefficient at $a=(1,1,1,0)$ vanishes:

\[
\boxed{c_N(1,1,1,0)=(-1)+1=0.}
\tag{18}
\]

The two terms are precisely the two possible derivative sectors in (1).

In the BMN sector, the scalar invariant space at weight $x_1x_2x_3$ has basis $\operatorname{Tr}X_1X_2X_3$ and $\operatorname{Tr}X_1X_3X_2$. They are independent for $N\ge3$, as matrix units supported on a three-cycle show. The odd space has basis

\[
\operatorname{Tr}X_1\Psi_{23},\quad
\operatorname{Tr}X_2\Psi_{31},\quad
\operatorname{Tr}X_3\Psi_{12}.
\]

Their differentials are the same nonzero antisymmetric scalar trace, up to the chosen signs. The differential has rank one. There is no linear $F$ invariant because $F$ is traceless, and no nonzero multitrace term at this charge. Hence BMN cohomology has one even and two odd classes, with Euler coefficient $-1$.

The only other sector has $(r,s)=(1,1)$ and theta degree zero. Equation (16) at $x=0$ gives $\chi_{\rm ad}^2-\chi_{\rm ad}$. Since the traceless adjoint is a nontrivial irreducible representation,

\[
\int\chi_{\rm ad}\,dU=0,\qquad
\int\chi_{\rm ad}^2\,dU=1.
\]

Its Euler coefficient is therefore $+1$. On cochains, this is the even invariant formed from the two odd primitive currents. It is closed, and there is no invariant linear $(1,1)$ current that could make it exact.

The flavor refinement makes the same calculation transparent. At total electric degree three, BMN cohomology has signed character $s_{(3)}-s_{(2,1)}$. The current pair supplies $s_{(1,1,1)}$ after the physical determinant shift. Thus

\[
F_{N;3,0}(x)=s_{(3)}-s_{(2,1)}+s_{(1,1,1)}
=p_3(x),\qquad N\ge3.
\tag{19}
\]

The coefficient of $x_1x_2x_3$ in (19) is zero. This cancellation is between surviving cohomology classes in different fine derivative degrees. It requires no differential connecting those degrees and no assumption about quantum lifting. It is a finite-degree structural example, not a macroscopic lower or upper entropy statement.

## Evaluated depth-zero boundary

The exact depth-zero filter in (2) does isolate a signed BMN family at $v=0$, but that family has zero quadratic coefficient rate. There is an elementary direct bound independent of any black-hole asymptotic.

Set $x_3=0$ and write $x=x_1$, $y=x_2$. Then $f_{\rm B}=x+y-xy$. Apply the existing complete Hall–Littlewood trace with scalar reference $x$ and $h_m=y^m$. The diagonal source operator acts on a shape $\lambda$ by $y^{|\lambda|}$; summing partitions of fixed length gives

\[
\boxed{
\mathcal B_N(x,y,0)
=\frac{(1-x)(1-y)}{1-xy}
\sum_{\ell=0}^N
\frac{y^\ell}{(x;x)_{N-\ell}(y;y)_\ell}.
}
\tag{20}
\]

The prefactor is the complete SU subtraction. In particular, (20) is not an unsigned commuting-ring count. The identity follows from the trace convention already proved in [the complete shape bound](fifth-root-shape-bound.md); no new positivity theorem is assumed.

Each coefficient of either reciprocal Pochhammer factor is at most the ordinary partition number at the same degree. For a square prefix $0\le a,b\le L$, taking the coefficient norm in (20) gives, for example,

\[
\sum_{a,b\le L}|[x^ay^b]\mathcal B_N(x,y,0)|
\le4(N+1)(L+2)^3p(L+1)^2.
\tag{21}
\]

At $L=KN^2$, the logarithm of this bound is $O_K(N+\log N)$. For a depth-zero flavor partition $(a,b,0)$, the Weyl extraction reduces to

\[
e_N^{0,0}(a,b,0)
=[x^ay^b]\mathcal B_N(x,y,0)
-[x^{a+1}y^{b-1}]\mathcal B_N(x,y,0),
\tag{22}
\]

with negative powers interpreted as zero. Equations (2), (21), and (22) therefore give zero quadratic rate for this complete physical depth-zero highest-weight family. Its highest-weight labels lie on the electric boundary. They do not supply the missing interior entropy seed.

## Remaining signed target

Equations (8)–(11) and (14) control exactly which derivative sectors a finite-rank BMN calculation must complete. All original charge pieces remain finite, all current brackets remain present, and every Euler sign is explicit. At a macroscopic determinant depth, neither the number of admissible sectors nor the underlying coefficient-module size justifies dropping them.

No noncancelling macroscopic family was established. The derived commuting-matrix interpretation does not provide a parity concentration theorem, and (18) exhibits a precise way in which a nonzero BMN Euler coefficient disappears in the original four-charge coefficient. A successful lower argument must evaluate the completed alternating sum (11), or the equivalent signed insertions (14), at the required intensive charge. Ordinary derived dimensions, survival of one BMN class, or the zero-derivative critical locus alone do not evaluate that sum.
