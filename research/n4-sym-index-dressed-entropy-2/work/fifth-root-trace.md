# Fifth-root trace and mixed jet filtration

Date: 2026-10-28. Status: exact algebraic selection rule and an accompanying signed-error reduction, awaiting independent review. The fixed benchmark entropy remains unresolved.

The complete Hall–Littlewood source trace has a mixed scalar/flavor filtration at the formal fifth root. Repeated groups of five equal parts force zeros that cannot be removed by varying only one of the two relative flavor directions. This excludes whole macroscopic shape families from the complete fifth-root principal part at the formal center. The rule keeps the full source, every source order, and the original SU factor; it is not an isolated-cycle statement.

The [companion resonant-source estimate](fifth-root-operator.md) gives an actual error bound on the original four-phase integral: within a scalar arc of width $N^{-2}$ about the fifth root, retaining $O(N^2/\log N)$ insertions of the complete fifth-multiple regular source makes the omitted contribution exponentially small at any prescribed quadratic rate. The same statement holds after arbitrary selections of complete Newton-rank layers. Neither result evaluates the retained nonresonant signed trace or establishes its local coefficient entropy.

## Input and exact trace

The [unit entry](../ENTRY.md), [authoritative input](../input/81-n4-sym-index-dressed-entropy.md), and [current report](../output/report.md) were read in full. The old unit at `fa83ee2` and the cache at `3849a09` are read-only inputs. The previously established root-rank descent and shallow-layer deletion are not claimed as new results below.

Use the original independent variables $(x,u,v,p)$ and impose $q=xuv/p$. Put

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The insertion marker $w$ is attached once to each regular-source occurrence and is not Adams-substituted. Thus

\[
I_N(w)=(1-x)\int_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right)
\exp\!\left(w\sum_{m\ge1}\frac{g_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right)dU,
\]
\[
P_N(w)=D_N(x)I_N(w),\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\tag{2}
\]

At $w=1$ this is exactly the specified SU index. The equivalence of the SU and U integrals uses central-phase invariance, and the factor $1-x$ is the scalar part of the SU subtraction.

Let $P_\lambda(\cdot;x)$ be the Hall–Littlewood basis of the symmetric-function ring, and set

\[
\mathcal T_w p_\nu=w^{\ell(\nu)}h_\nu p_\nu,
\qquad h_\nu=\prod_{m\ge1}h_m^{\nu_m},
\qquad a_\lambda(w)=[P_\lambda]\mathcal T_wP_\lambda.
\tag{3}
\]

The power sums in (3) are abstract symmetric-function generators; $p$ without a subscript remains the physical angular fugacity. Write $\ell=\ell(\lambda)$ and

\[
c_{N,\ell}(x)=\frac{(x;x)_N}{(x;x)_{N-\ell}}
\quad(\ell\le N).
\]

The established finite-rank formula is

\[
\boxed{
P_N(w)=e^{-wG}
\sum_{\ell(\lambda)\le N}c_{N,\ell(\lambda)}(x)a_\lambda(w).}
\tag{4}
\]

Its normalization follows from Hall–Littlewood Cauchy and finite-variable orthogonality, as stated in [Huang, Section 2.2–2.3](https://arxiv.org/html/2610.18452v1#S2.SS2). The identification of the complete length trace with the marked Newton kernel is the pinned [joint rank and insertion reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md), used with its recorded evidence status. Formula (4) is a signed trace at complex $x$, not a positive sum.

All formulas can first be read at a fixed original transverse grading $H=b+c+d$. Every $h_m$ starts at transverse degree $m$, so only $|\lambda|\le H$ occurs. Each calculation is consequently finite before the complete formal series is restored.

## Root and flavor coordinate

Fix

\[
\zeta=e^{-2\pi i/5},\qquad
\delta=1-x^5,\qquad x=\zeta(1-\delta)^{1/5},
\]
\[
u=\zeta^2p(1+\eta),\qquad
v=\zeta^2p(1+\xi),\qquad
q=(x/\zeta)p(1+\eta)(1+\xi).
\tag{5}
\]

This is a local change of four independent variables whenever $p\ne0$. At $\delta=\eta=\xi=0$, it gives $q=p$ and $u=v=\zeta^2p$. The formal benchmark uses the additional value

\[
p_*=e^{-\pi/\sqrt{15}+i\pi/5}.
\tag{6}
\]

No specialization of $p$ is required in the algebra below.

The coordinate change does not identify the original transverse charges. Indeed,

\[
x^a u^b v^c p^d
=x^a\zeta^{2(b+c)}p^{H}(1+\eta)^b(1+\xi)^c,
\qquad H=b+c+d.
\tag{7}
\]

At fixed $H$, the original source cone gives $0\le b,c\le H$. The functions $(1+\eta)^b(1+\xi)^c$ form an invertible polynomial basis on these labels. Keeping every $\eta,\xi$ coefficient therefore keeps the original four-charge array. A finite jet at $\eta=\xi=0$ does not do so.

For a resonant mode $m=5k$, abbreviate

\[
X=x^m=(1-\delta)^k,\qquad
P=p^m,\qquad A=(1+\eta)^m,\qquad B=(1+\xi)^m.
\]

Then $u^m=PA$, $v^m=PB$, and $q^m=XPAB$. Direct use of the physical balance relation in (1) gives

\[
\boxed{
\frac{h_m}{1-x^m}
=\frac{PAB}{1-XPAB}
-\frac{P(A-1)(B-1)}{(1-X)(1-P)(1-XPAB)}.}
\tag{8}
\]

Since $A-1$ is divisible by $\eta$, $B-1$ by $\xi$, and $(1-X)/\delta$ is a unit with value $k$ at $\delta=0$, the resonant ratio has the form

\[
\frac{h_{5k}}{1-x^{5k}}
=A_k^{\rm reg}+\frac{\eta\xi}{\delta}B_k^{\rm reg},
\tag{9}
\]

with both functions holomorphic in the local variables and coefficientwise in the positive $p$ grading. For $5\nmid m$, the ratio $h_m/(1-x^m)$ is holomorphic directly. In particular, the full resonant source obeys $h_{5k}=0$ at the center, but (8) retains its response to both independent relative flavors.

## Full-source shape filtration

For a partition $\lambda$, let $m_j(\lambda)$ be the multiplicity of its part $j$, and define

\[
b_\lambda(x)=\prod_{j\ge1}(x;x)_{m_j(\lambda)},
\qquad
v_5(\lambda)=\sum_{j\ge1}\left\lfloor\frac{m_j(\lambda)}5\right\rfloor.
\tag{10}
\]

The integer $v_5(\lambda)$ counts repeated groups of five equal parts. It is not the Newton length or the source insertion count.

Let $\mathcal A$ denote the local holomorphic formal ring in $(\delta,\eta,\xi,p)$, with polynomial dependence on $w$ at each positive transverse degree. The new selection rule is

\[
\boxed{\qquad
a_\lambda(w)\in(\delta,\eta\xi)^{v_5(\lambda)}\mathcal A.
\qquad}
\tag{11}
\]

This includes every physical source mode and every marker order.

To prove it, expand $P_\lambda=\sum_{\nu\vdash|\lambda|}d_{\lambda\nu}(x)p_\nu$ and use the bilinear Hall–Littlewood scalar product

\[
\langle p_\nu,p_\mu\rangle_x
=\delta_{\nu\mu}z_\nu\prod_{m\ge1}(1-x^m)^{-\nu_m},
\qquad
\langle P_\lambda,P_\mu\rangle_x
=\frac{\delta_{\lambda\mu}}{b_\lambda(x)}.
\]

It gives the exact finite expression

\[
\boxed{
a_\lambda(w)=b_\lambda(x)
\sum_{\nu\vdash|\lambda|}
z_\nu d_{\lambda\nu}(x)^2w^{\ell(\nu)}
\prod_{m\ge1}
\left(\frac{h_m}{1-x^m}\right)^{\nu_m}.}
\tag{12}
\]

There is no complex conjugation in the square in (12). Replacing it by an absolute square would change the trace.

The factor $b_\lambda$ has scalar normal order exactly $v=v_5(\lambda)$. Every summand of (12), after (9), is a finite sum of terms

\[
\delta^{v-r}(\eta\xi)^r F_r,
\qquad F_r\in\mathcal A.
\tag{13}
\]

Some displayed exponents can be negative before summation. They cancel: the Hall–Littlewood basis is monic triangular over $\mathbb C[x]$, so its finite-degree change of basis and inverse are polynomial in $x$. Therefore the diagonal coefficient (3), with its physical analytic $h_m$, is holomorphic at $\delta=0$.

For the coefficient of $\eta^a\xi^b$, only $r\le\min(a,b)$ can appear in (13). If $\min(a,b)<v$, that coefficient is divisible by $\delta^{v-\min(a,b)}$ before any negative power arises. For larger $a,b$, holomorphy supplies the nonnegative valuation. Hence

\[
\operatorname{ord}_{\delta=0}[\eta^a\xi^b]a_\lambda
\ge\max\{v_5(\lambda)-\min(a,b),0\}.
\tag{14}
\]

The monomial inequalities in (14) are exactly membership in the ideal in (11). This proves the claim without estimating a Hall–Littlewood change-of-basis norm or assuming a positive metric at the nonreal root.

## Normal jet and complete pole

Write $N=5M+s$, $0\le s\le4$. For $\ell\le N$, define

\[
m_{N,\ell}=\left\lfloor\frac{N-\ell}{5}\right\rfloor,
\qquad
\kappa_{N,\ell}=M-m_{N,\ell}.
\tag{15}
\]

The rank factor $c_{N,\ell}$ in (4) has normal order $\kappa_{N,\ell}$, while $D_N$ has normal order $M$. Since the SU singlet exponential is a holomorphic unit, (11) proves

\[
e^{-wG}c_{N,\ell}a_\lambda
\in\delta^{\kappa_{N,\ell}}
(\delta,\eta\xi)^{v_5(\lambda)}\mathcal A.
\tag{16}
\]

Consequently the complete coefficient $[\delta^k\eta^a\xi^b]P_N$ receives only shapes satisfying

\[
\boxed{
\kappa_{N,\ell(\lambda)}
+\max\{v_5(\lambda)-\min(a,b),0\}\le k.}
\tag{17}
\]

Without the second term, (17) is the inherited fifth-root normal-jet rank cutoff $\ell\le s+5k$. The additional term is the mixed-flavor refinement.

For the unnormalized complete index, define the exact shape summand

\[
\mathcal J_{N,\lambda}(w)
=\frac{1-x}{(x;x)_{N-\ell(\lambda)}}e^{-wG}a_\lambda(w).
\tag{18}
\]

Its complete polar coefficients satisfy

\[
\boxed{
[\delta^{-j}]\mathcal J_{N,\lambda}(w)
\in(\eta\xi)^{[v_5(\lambda)-m_{N,\ell(\lambda)}+j]_+}
\mathcal A_{\eta,\xi,p,w},
\qquad1\le j\le m_{N,\ell(\lambda)}.}
\tag{19}
\]

To see this, divide (11) by $\delta^{m_{N,\ell}}$ and a scalar unit. A term with $(\eta\xi)^r$ can contribute to $\delta^{-j}$ only if $r\ge v_5-m_{N,\ell}+j$. Multiplying by the retained singlet unit cannot decrease that factor.

The same divisibility holds after summing any complete family of shapes for which the exponent in (19) is at least a prescribed integer. Thus it controls a whole selected signed trace block, not merely one diagonal amplitude.

At $\eta=\xi=0$, only shapes obeying

\[
\boxed{\qquad
\ell(\lambda)+5v_5(\lambda)\le N-5
\qquad}
\tag{20}
\]

can contribute to the entire fifth-root principal part. In particular, a rectangular shape $(k^{\ell})$ with $\ell>N/2$ has no such principal part: $v_5=\lfloor\ell/5\rfloor$ and $\ell+5\lfloor\ell/5\rfloor\ge2\ell-4>N-5$. These are macroscopic lengths. The statement is stronger than deleting shallow root layers, although it holds at the relative-flavor center and its controlled jets rather than after the full original flavor extraction.

## Sharp flavor return

The need to retain both relative flavors is explicit in a family whose size grows with rank. Take $N=10r$ and $\lambda=(1^{5r})$. Since $P_{(1^{5r})}=e_{5r}$,

\[
a_{(1^{5r})}(w)
=(x;x)_{5r}
\sum_{\nu\vdash5r}\frac{w^{\ell(\nu)}}{z_\nu}
\prod_m\left(\frac{h_m}{1-x^m}\right)^{\nu_m}.
\tag{21}
\]

At $x=\zeta$ with general $\eta,\xi$, the only power-sum partition with $r$ resonant factors and degree $5r$ is $(5^r)$. Also

\[
\lim_{\delta\to0}\frac{(x;x)_{5r}}{\delta^r}=5^r r!.
\]

Therefore

\[
a_{(1^{5r})}(w)\big|_{x=\zeta}=(w h_5)^r,
\]
\[
\boxed{
[\delta^{-r}]\mathcal J_{10r,(1^{5r})}(w)
=\frac{1-\zeta}{5^r r!}
e^{-wG(\zeta,\eta,\xi,p)}(w h_5(\zeta,\eta,\xi,p))^r.}
\tag{22}
\]

The complete physical resonant activity here is

\[
h_5(\zeta,\eta,\xi,p)
=-\frac{p^5((1+\eta)^5-1)((1+\xi)^5-1)}
{(1-p^5)(1-p^5(1+\eta)^5(1+\xi)^5)}.
\tag{23}
\]

Thus the polar coefficient vanishes at the center but returns at the exact mixed order $\eta^r\xi^r$, with nonzero coefficient for $0<|p|<1$ and nonzero $w$. The factor in (19) is sharp for this growing family. This algebraic example is not used as an entropy carrier or as a finite-rank experiment.

## Signed reduction on an actual tube

The [companion proof](fifth-root-operator.md) keeps all four phases on the legal torus

\[
|x|=e^{-\tau/N^2},\qquad |u|=|v|=|p|=t<1,
\qquad |\arg x-\arg\zeta|\le\delta_0/N^2.
\tag{24}
\]

Separate the regular gauge source into the modes divisible by five, $R_5$, and its complete complement. Then $|R_5|\le C_{t,\tau,\delta_0}$ uniformly over every unitary matrix and every algebraic rank at most $N$. If $\mathsf T_{<K}$ retains its insertion orders below $K$, that proof establishes, for arbitrary complete Newton-layer selections $F_{N,\Lambda}$,

\[
\limsup_N\frac1{N^2}\log
\sup_{(24)}|F_{N,\Lambda}-\mathsf T_{<K_N}F_{N,\Lambda}|
\le B_5(t)-c,
\qquad K_N=\left\lceil\frac{cN^2}{\log(N^2)}\right\rceil,
\tag{25}
\]

where

\[
B_5(t)=12\sum_{5\nmid m}\frac{t^m}{m(1-t^m)^2}<\infty.
\]

Orders at least $\varepsilon N^2$ of this resonant source are superexponentially small on (24). The result includes the low resonant modes $m=5,10,\ldots$ and cannot be obtained merely by choosing a large Adams cutoff.

The identity underlying the mixed ideal also gives the stronger bound $R_5=O(N^{-2})$ when the two independent relative-flavor phases have width $O(N^{-1})$ about $u=v=\zeta^2p$, with $\arg p$ unrestricted. In this four-dimensional shrinking tube, $K_N=\lceil cN^2/(2\log(N^2))\rceil$ has the same error rate.

For original coefficient windows, the error in (25) gains only the Cauchy rate $\beta(\alpha_2+\alpha_3+\alpha_4)$, $\beta=-\log t$. At the fixed benchmark this is $6\beta$. Choosing $c>B_5(t)+6\beta+A$ makes the window error have upper rate at most $-A$. The complete four-charge Gaussian norm has the same bound with the extra term $3\beta^2/(4\kappa)$, so its entire charge tail is controlled as well. The complementary phase integral stays exact.

## Benchmark boundary

At $\alpha_*=(5,3,3,0)$ the required comparison remains $\pi\sqrt{15}/2$. The new signed remainder does not bound the retained nonresonant assembly at that rate, and (20) does not establish a lower bound for any original four-charge window.

There are two distinct reasons to keep the limitations explicit.

* The exact root or any fixed number of relative-flavor jets misses information needed for original flavor coefficients at charges of order $N^2$. Formula (22) shows that entire polar blocks can return already at growing mixed flavor order. The coordinate change (7) is charge preserving only when its complete polynomial is retained.
* The complete root residue uses normal jets through order $\lfloor N/5\rfloor-1$. The constraints in (17) still permit macroscopic partition length and the unrestricted signed source. The small algebraic rank of the value at $x=\zeta$ cannot be substituted for those macroscopic jets.

The remaining object is now more specific: the complete signed nonresonant source trace, with the retained resonant insertion packet, organized by the mixed constraint (17) or equivalently the full polar coefficients (19). Its original four-charge norm must be estimated after assembly. No numerical optimization, finite-rank sampling, or independent review was performed for this note.
