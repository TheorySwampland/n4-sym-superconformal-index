# Complete residual fibre and the cost of scalar descent

Date: 2026-10-28. Fourteenth analytic batch, baseline 937bbcf. Status: new complete signed scalar-boundary amplitude, a polynomial finite-cover descent theorem, and an actual cohomological obstruction to applying a degree-independent conductor to the full cokernel. New derivations await independent review. **The original four-charge entropy rate remains unresolved.**

The unit entry, specified question, and fourteenth coordination were read in full. The Markdown style skill is applied. Two independent children investigated the complete trace residual and derived scalar descent. No numerical scan or unchanged-proof review was performed. The main report and git integration remain with the research lead.

The first result evaluates the entire scalar-normalized residual at macroscopic transverse charge after setting the scalar fugacity to one. Its coefficient is nonzero and has an explicit exponential scale proportional to \(N\), hence zero \(N^2\) pressure. The second route separates an exact degree-independent finite-group descent identity from the actual principal-slice cokernel, whose canonical diagonal image has arbitrarily high collision poles. Those large poles already occur in an explicit opposite-parity module with identically zero complete Euler array. Thus a classwise denominator estimate can lose the very cancellation needed for the signed problem.

## Original remainder

Retain
\[
q=xuv/p,\qquad
f_m=x^m+(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},
\]
\[
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N=\prod_{j=2}^N(1-x^j),
\]
\[
A=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
=e^{-G}\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
\tag{1}
\]
The completed [maximizing-root theorem](maximizing-root-pressure.md) supplies
\[
U_N=I_N-A/D_N,\qquad
P_N=D_NI_N,\qquad
R_N=D_NU_N=P_N-A.
\tag{2}
\]
The complete reference array \(A/D_N\) has zero original local and fixed-strength Gaussian pressure at every fixed target. Consequently \(U_N\) preserves both lower and upper original pressures exactly. This is an input; the present work does not repeat its proof.

The exact Hall–Littlewood expression is
\[
R_N=e^{-G}\operatorname{Tr}\bigl((C_N(x)-1)T_h\bigr).
\tag{3}
\]
At transverse degree \(H=a_2+a_3+a_4\), only symmetric-function degrees at most \(H\) occur. The complete identity subtraction in (3) is essential: this is not merely the sum of diagrams whose length exceeds \(N\). At nonreal \(x\), no positive Haar metric or absolute character sum replaces the trace.

## Evaluated complete macroscopic transverse coefficient

The [trace-residual companion](../tmp/trace-relation-residual.md) proves, through every fixed rank,
\[
P_N(1;u,v,p)=1,\qquad
R_N(1;u,v,p)
=1-\frac{(p;p)_\infty(uv/p;uv/p)_\infty}
{(u;u)_\infty(v;v)_\infty}.
\tag{4}
\]
This is a scalar fugacity boundary value after multiplication by the full scalar Casimir denominator. It is not a derived geometric fibre, and it does not extract a specified scalar charge.

For completeness, the normalized scalar Haar measure is positive when \(0<x<1\). The full remaining source satisfies
\[
|G|+\sup_U\left|
\sum_m\frac{g_m}{m}|\operatorname{Tr}U^m|^2
\right|
\le C_t(N^2+1)(1-x)
\tag{5}
\]
on each compact strict transverse chamber. At fixed rank the complete normalized expectation therefore tends uniformly to one. Transverse Cauchy extraction gives (4) coefficientwise. Equivalently, each transverse coefficient uses finitely many blocks of (3). No rank-dependent inward limit is exchanged with this boundary specialization.

Let \(\mathfrak p(k)\) be the ordinary partition number, with value zero at negative integers, and let \(\epsilon(k)\) be the coefficient of \(z^k\) in \((z;z)_\infty\). For every \(L>0\),
\[
\boxed{
[u^Lv^Lp^0]R_N(1)
=-\mathcal A_L,\qquad
\mathcal A_L
=\sum_{k=0}^L\epsilon(k)^2\mathfrak p(L-k)^2
=\sum_{r\in\mathbb Z}
\mathfrak p\!\left(L-\frac{r(3r-1)}2\right)^2>0.
}
\tag{6}
\]
The nonnegative terms arise only after the exact signed constant term in \(p\) has been taken. Both complete Euler products and both partition products are retained.

Euler's pentagonal identity and the primary Hardy–Ramanujan asymptotic, cited and used with their complete tail in the companion, give
\[
\boxed{
\mathcal A_L\sim
\frac{(2/3)^{1/4}}{48}
L^{-7/4}
\exp\!\left(2\pi\sqrt{\frac{2L}{3}}\right).
}
\tag{7}
\]
Thus, for any fixed \(b>0\) and \(L_N=\lfloor bN^2\rfloor\),
\[
[u^{L_N}v^{L_N}p^0]R_N(1)
\sim-\frac{(2/3)^{1/4}}{48b^{7/4}}
N^{-7/2}
\exp\!\left(2\pi\sqrt{\frac{2b}{3}}\,N\right).
\tag{8}
\]
This includes \(b=544/3375\) and every sufficiently large integer rank. The entire three-charge array in (4) also has zero added-one local and full Gaussian quadratic pressure at every fixed transverse target. A fixed transverse Cauchy radius proves that statement before the radius is sent to one; all charge tails remain.

Equation (8) evaluates a complete signed macroscopic transverse sum, rather than one diagram or one ordinary-degree layer. It rules out an exact acyclic pairing that annihilates the whole residual. It permits a pairing with an unpaired subquadratic boundary term. The scalar harmonic degree at these transverse charges can be of order \(N^3\), so the evaluated sum does not determine the original scalar-charge window at \(a_1\asymp N^2\).

There is also an exact support obstruction:
\[
\boxed{
[H=1]U_N
=-\frac{x^N}{D_N}
\left(u+v-p-\frac{xuv}{p}\right).
}
\tag{9}
\]
The scalar Haar moment is exactly \((1-x^N)/(1-x)\), and every higher Adams mode is excluded from this calculation by its transverse degree. At \(x=\zeta e^{-\tau/N^2}\), \(|x^N|\to1\). The full residual therefore has no quadratic minimum regular grade. This first layer has zero coefficient pressure and is absent from small windows at positive macroscopic transverse charge; it is not the entropy carrier.

## A degree-independent polynomial finite-cover theorem

There is a valid finite-cover mechanism that at first appears capable of removing the old degree-dependent pole loss. Its exact domain matters.

Let
\[
S=\mathbb C[\lambda_1,\ldots,\lambda_N]/
\left(\sum_i\lambda_i\right),\qquad
W=S_N,\qquad R=S^W.
\tag{10}
\]
Fix an ordered block partition \(I_1\sqcup\cdots\sqcup I_k=\{1,\ldots,N\}\), with \(|I_a|=n_a\), and let
\[
H=S_{n_1}\times\cdots\times S_{n_k},\qquad
R_H=\prod_{a<b}\prod_{\substack{i\in I_a\\j\in I_b}}
(\lambda_i-\lambda_j).
\tag{11}
\]
Here \(R_H\) denotes the ordered cross-resultant, not a coefficient remainder. Its scalar degree is
\[
e_H=\sum_{a<b}n_an_b
=\frac12\left(N^2-\sum_an_a^2\right).
\tag{12}
\]

Let \(C\) be any complex of \(S\)-modules with a semilinear \(W\)-action commuting with its differential \(Q\), and suppose \(Q\lambda_i=0\). Every coefficient and every cohomological degree of \(C\) is retained. Consider the polynomial descent map
\[
\mu:S^H\otimes_R C^W\longrightarrow C^H,\qquad
s\otimes F\longmapsto sF.
\tag{13}
\]
There is an explicit \(R\)-linear chain map \(\sigma\) in the opposite direction satisfying
\[
\boxed{\mu\sigma=R_H\,\mathrm{id}_{C^H},
\qquad
\sigma\mu=R_H\,\mathrm{id}_{S^H\otimes_R C^W}.}
\tag{14}
\]
In particular, both kernel and cokernel of the induced cohomology map are killed by one cross-resultant, independently of matter degree.

To prove this, set
\[
K(\lambda,z)
=\prod_{a<b}\prod_{\substack{i\in I_a\\j\in I_b}}
(z_i-\lambda_j)
=\sum_\kappa a_\kappa(\lambda)z^\kappa.
\tag{15}
\]
Every coefficient \(a_\kappa\) belongs to \(S^H\). If \(w\notin H\), take the first block that \(w\) does not preserve. Some index in that block is sent to a later block, so one factor in \(K(\lambda,w\lambda)\) vanishes. If \(w\in H\), that value is \(R_H\). Therefore, for \(F\in C^H\),
\[
\sum_{w\in W}K(\lambda,w\lambda)\,wF
=|H|R_HF.
\tag{16}
\]
Define
\[
\sigma(F)
=\frac1{|H|}
\sum_\kappa a_\kappa(\lambda)\otimes
\sum_{w\in W}w(\lambda^\kappa F).
\tag{17}
\]
The second factor is \(W\)-invariant. Formula (16) gives the first identity in (14). For \(s\in S^H\) and \(F\in C^W\), the scalar trace \(\sum_w w(\lambda^\kappa s)\) belongs to \(R\), so it can be moved across the tensor sign. Applying (16) to \(s\) gives the second identity.

Both maps commute with \(Q\), since \(Q\) commutes with the group action and kills the scalar coordinates. The finite-group invariant functors are exact in characteristic zero. Also \(S^H\) is flat over \(R\): the usual free scalar cover \(S/R\) has \(S^H\) as the image of its \(R\)-linear averaging idempotent. Thus this argument retains every cohomology and every derived base-change term; no higher Tor is being suppressed.

For one-dimensional blocks, \(R_H\) is the Vandermonde \(\Delta=\prod_{i<j}(\lambda_i-\lambda_j)\), of degree \(N(N-1)/2\). The expansion (15) uses at most \((N+1)^N\) monomials. The combinatorial cost is subquadratic, but the scalar shift (12) is generally quadratic and cannot itself be called negligible in a fixed intensive window.

## The actual cokernel is not this polynomial descent problem

The original one-operator carrier is
\[
\mathscr C_N=\mathscr B_N/\mathsf D_1\mathscr B_N,
\qquad
\mathsf D_1=[\Phi,-],
\tag{18}
\]
with the full principal-slice coefficient algebra and original differential. The [one-constraint theorem](gauss-law-correction-entropy.md) gives
\[
I_N=\mathcal E_N^{(1)}
+x^{-1}\operatorname{sch}H_Q(\mathscr C_N),
\tag{19}
\]
where \(\mathcal E_N^{(1)}\) has zero original local and full Gaussian pressure. The canonical torsion and reflected quotient remain together in the second term.

The [derived-residual companion](../tmp/derived-residual-growth.md) constructs explicit closed classes in (18) whose canonical ordered-cover images are not polynomial in the normalized diagonal matter variables. Write
\[
P(t)=\prod_i(t-\lambda_i),\qquad
F=\sum_i\frac{y_i}{P'(\lambda_i)},\qquad
G_\psi=\sum_i\frac{\eta_i}{P'(\lambda_i)}.
\tag{20}
\]
The \(y_i\) and \(\eta_i\) are the traceless diagonal components of the second scalar and its pair fermion. The companion fixes the companion-matrix orientation and proves that the principal entries \(Y=Y_{N1}\) and \(\Psi=\Psi_{N1}\) have images \(F\) and \(G_\psi\).

At every generic collision divisor \(\lambda_i=\lambda_j\), \(F\) and \(G_\psi\) have genuine simple poles. Their leading numerators contain \(y_i-y_j\) and \(\eta_i-\eta_j\), respectively. Hence \(F^d\) and \(G_\psi F^{d-1}\) have exact pole order \(d\). Their nonzero localized Cartan images also certify that the corresponding cokernel cohomology classes are not exact.

With scalar Casimirs \(\mathsf P_r=\operatorname{Tr}\Phi^r\), the companion gives the opposite-parity pair
\[
E_d=\mathsf P_3Y^d,\qquad
O_d=\mathsf P_2\Psi Y^{d-1},
\qquad d\ge1.
\tag{21}
\]
Both have original weight
\[
x^{3-(N-1)d}u^d.
\tag{22}
\]
All powers in (21) are formed in \(\mathscr B_N\) before projection: the module cokernel is not asserted to be an algebra. Since
\[
QY=0,\qquad Q\Psi=c\,\mathsf D_1Y,
\]
\[
Q(\Psi Y^{d-1})
=\frac c d\,\mathsf D_1(Y^d),
\tag{23}
\]
the odd representative is closed modulo \(\mathsf D_1\mathscr B_N\), as is the even one. The full original differential and all other source modes remain in this argument.

Each class freely generates a module over the closed scalar invariant ring, also after adjoining the indicated independent invariants of the third scalar. Their localized images prove injectivity of multiplication by those ring elements. The two modules have the same graded character and opposite parity. Their complete direct sum therefore has
\[
\boxed{\operatorname{sch}\bigl(M_d^{\mathrm{even}}
\oplus M_d^{\mathrm{odd}}\bigr)=0}
\tag{24}
\]
at every original charge.

Nevertheless, a scalar polynomial clearing the entire ordered-cover image of either generator must be divisible by \(\Delta^d\). Its degree is at least
\[
\boxed{d\,\frac{N(N-1)}2.}
\tag{25}
\]
Multiplying by suitable closed powers of \(\mathsf P_2,\mathsf P_3\) and third-scalar invariants places \(d\asymp N^2\) members inside every fixed interior window about \((a,b,c,0)\) with \(a,b,c>0\), through all sufficiently large integer ranks. The dressing factors do not vanish on any generic collision divisor. The scalar clearing cost remains \(\Theta(N^4)\), including at the two requested targets.

Thus one cannot apply (14) to the complete physical cokernel by treating its canonically transformed matter generators as polynomial diagonal variables. Finite Weyl descent controls a different polynomial lattice; it does not remove the poles already present in (20). The obstruction concerns the full carrier and its reflected, generically nonzero channel. It does not prove that a torsion-only map must have the same pole loss.

Equation (24) is equally important: the high pole cost is compatible with exact complete Euler cancellation. No unsigned count of these classes, their nilpotent thickness, or their required denominators supplies a lower bound on the signed index. A useful descent estimate must perform the relevant parity cancellation before clearing individual cohomology classes.

## Remaining original estimate

The exact scalar-boundary amplitude (8) is a completed macroscopic transverse result. It leaves the scalar-charge extraction and the required inward-regulator uniformity unresolved. The explicit paired modules (24) demonstrate that a severe classwise geometric cost can disappear from the signed Euler sum; they do not exhaust the reflected quotient or the canonical torsion.

The remaining current is still the full \(U_N\), equivalently the complete one-operator cokernel in (19) up to its proved zero-pressure error. Its coherent macroscopic regular-degree sum, original four-charge window, and complete Gaussian pressure have not been evaluated at either requested target. No new original equality region, full coefficient cap, or counterexample is established.
