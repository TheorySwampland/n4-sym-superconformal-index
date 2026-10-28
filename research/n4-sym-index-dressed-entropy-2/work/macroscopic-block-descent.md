# Macroscopic block descent with the complete gluing cone

Date: 2026-10-28. Twelfth analytic batch. Status: exact ordinary-invariant block assembly and an evaluated original-charge cancellation theorem, awaiting independent review. The entry and eleventh continuation were read in full. The ordinary-core amplitude is used at the pinned input's recorded evidence status. No new equality region or counterexample is proved.

There is a finite-charge assembly of one rank-\(m\) block with all its abelian spectators. Its correction is an actual mapping cone of ordinary restriction, including the scalar finite cover, every original current mode, all normal orders, and the connecting maps. At every sufficiently small-temperature equal-electric ordinary-core point, this entire gluing cone has the full known original local entropy. It cancels the scalar-extended rank-\(N\) index down to a strictly smaller complete block contribution. The cancellation is also evaluated at the fixed physical fugacity, and its remaining block contribution has a full Gaussian gap.

The corresponding denominator-cleared comparison for the actual single-operator torsion is also finite charge. Its source-dependent scalar shift is too large for a quadratic-charge lower embedding. On every macroscopic transverse window, that construction's entire block Euler array is already the Euler array of its gluing cone. This is a precise limitation of the available torsion comparison, not an assertion that every possible transfer must fail.

## Ordinary invariant complex

Use the exact original relative complex

\[
C_N=C^\bullet\!\left(
\mathfrak{sl}_N[\mathbb C[z_+,z_-]\otimes
\Lambda(\theta_1,\theta_2,\theta_3)],
\mathfrak{sl}_N;\mathbb C\right),
\qquad
\operatorname{sch}C_N=\mathcal I_N.
\tag{1}
\]

All invariants in (1) are ordinary constant-group invariants. Its differential is the complete original \(Q\). Every original charge piece is finite. Write

\[
x=x_1,\quad u=x_2,\quad v=x_3,\quad p=y,
\qquad q=xuv/p,
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)},
\qquad g=f-x,
\qquad Z_{\rm ab}=\operatorname{PE}[f].
\tag{2}
\]

The abelian relative current complex \(A_{\rm ab}\) has zero differential and complete supercharacter \(Z_{\rm ab}\). It includes its scalar and every positive derivative mode.

Fix \(2\le m<N\), put \(s=N-m\), and take the ordered Levi type

\[
\lambda=(m,\underbrace{1,\ldots,1}_{s}).
\tag{3}
\]

The center of this Levi has dimension \(s\). Thus its ordinary relative complex is exactly

\[
C_\lambda\cong C_m\otimes A_{\rm ab}^{\otimes s},
\qquad
\operatorname{sch}C_\lambda
=\mathcal I_m Z_{\rm ab}^{s}.
\tag{4}
\]

The center factors in (4) belong to the Levi target. They are not an extra decoupled \(U(1)\) in the original \(SU(N)\) observable. The nonabelian block retains its full traceless matrix complex; no scalar Jordan direction inside it has been discarded.

## Finite scalar extension

Let

\[
R_N=\mathbb C[P_2,\ldots,P_N]
\]

be the scalar invariant ring. Let \(R_\lambda\) be the ordered factor-coefficient ring for a monic degree-\(m\) factor and \(s\) monic linear factors, with total trace zero. The [finite spectral restriction theorem](torsion-finite-stratum.md), equations (8)–(9), gives a homogeneous finite free extension \(R_N\to R_\lambda\). Its exact free-basis polynomial is

\[
\boxed{
K_{N,m}(x)
=\frac{\operatorname{Hilb}R_\lambda}
{\operatorname{Hilb}R_N}
=\prod_{j=m+1}^{N}\frac{1-x^j}{1-x}
=\prod_{j=m+1}^{N}(1+x+\cdots+x^{j-1}).}
\tag{5}
\]

Indeed, \(R_\lambda\) has the \(SL_m\) generators of degrees \(2,\ldots,m\) and \(s\) scalar centers of degree one. Equation (5) follows by dividing its Hilbert series by \(\prod_{j=2}^N(1-x^j)^{-1}\). In particular,

\[
K_{N,m}(1)=\frac{N!}{m!},
\qquad
\deg K_{N,m}
=d_{N,m}
=\frac{N(N-1)-m(m-1)}2
=ms+\frac{s(s-1)}2.
\tag{6}
\]

The finite permutation-cover cost is therefore explicit and has scalar degree \(O(N^2)\). It is not a count of independent localized charts.

Ordinary matrix restriction gives a polynomial, charge-preserving chain map

\[
r_{N,m}:R_\lambda\otimes_{R_N}C_N\longrightarrow C_\lambda,
\qquad a\otimes c\longmapsto a\,\rho_\lambda(c).
\tag{7}
\]

No resultant denominator is needed in (7). Define the complete gluing complex by

\[
\boxed{
\mathcal G_{N,m}
=\operatorname{Cone}(r_{N,m}),
\qquad
\gamma_{N,m}=\operatorname{sch}H_Q(\mathcal G_{N,m}).}
\tag{8}
\]

The cone uses the usual parity reversal on its source. Every term has finite original charge pieces. The cone's exact triangle, not a decomposition into separately localized Euler series, gives

\[
\boxed{
\mathcal I_m Z_{\rm ab}^{s}
=K_{N,m}\mathcal I_N+\gamma_{N,m}.}
\tag{9}
\]

This is an equality of the original four-charge series, with its original coefficient prescription. Every overlap, failure of surjectivity, restriction kernel, and connecting map remains in the single object (8).

## Support and normal thickness

Write the factorization as \(P(T)=P_0(T)\prod_{i=1}^s(T-t_i)\), and let

\[
\mathcal R_{N,m}
=\prod_{i=1}^{s}P_0(t_i)
\prod_{1\le i<j\le s}(t_i-t_j),
\qquad \deg_x\mathcal R_{N,m}=d_{N,m},
\tag{10}
\]

up to a harmless overall sign. The saved full off-block contraction proves that (7) becomes a quasi-isomorphism after inverting (10). Its positive-letter filtration is finite at each transverse degree

\[
D=a_2+a_3+a_4,
\tag{11}
\]

and therefore includes the nonlinear differential and every inter-block normal power. Reductivity keeps ordinary invariant projection exact. Consequently

\[
\boxed{
H_Q(\mathcal G_{N,m})[\mathcal R_{N,m}^{-1}]=0.}
\tag{12}
\]

Every class in (12) is killed by some power of the cross-resultant. There is no uniform annihilator exponent, reduction to the reduced collision variety, or nilpotent-thickness truncation.

The cone is the collision correction for the macroscopic **block assembly**. It need not be supported on a single root of multiplicity \(m\): a boundary point can arise when a spectator meets one eigenvalue inside that block. It is not identified with the canonical single-operator cokernel torsion, or with the previously retained larger-collision kernel. Those are different objects.

## Imported ordinary-core input

Fix a sufficiently small positive \(\beta\) and the strict physical equal-angular radius

\[
b=(2\beta/3,2\beta/3,2\beta/3,\beta),
\qquad X(\vartheta)=e^{-b+i\vartheta}.
\tag{13}
\]

In particular \(b_1>0\), and the balanced \(q\) decay is \(\beta>0\). At the maximizing phase \(\vartheta_*\), use the pinned ordinary-core quantities

\[
F_*=F(X(\vartheta_*)),\qquad P=\operatorname{Re}F_*>0,
\qquad \alpha=-\nabla_bP,
\qquad S=P+b\cdot\alpha
=\widehat s_{\rm dress}(\alpha)>0.
\tag{14}
\]

The [recorded complete amplitude](flavor-asymptotic.md), equations (2)–(8), imports the old unit's [quantitative core theorem](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md) at commit `fa83ee2`. The inputs needed here are precisely

\[
\sup_{\vartheta\in\mathbb T^4}|\mathcal I_n(X(\vartheta))|
\le\exp[n^2P+o(n^2)],
\tag{15}
\]
\[
\mathcal I_n(X(\vartheta_*))
=n e^{(n^2-1)F_*}(1+r_n),
\qquad |r_n|\le\varepsilon_\beta+o(1)<\tfrac12,
\tag{16}
\]

and, at every sufficiently large integer \(n\), an original charge \(a_n=n^2\alpha+O_\beta(1)\) satisfying

\[
|c_n(a_n)|\ge\exp[n^2S-o(n^2)].
\tag{17}
\]

Equations (15)–(17) concern the complete original signed index. Their contour and phase-gap proofs are not repeated here. The new argument below does not require derivatives of the amplitude error, a single fixed-sign coefficient, or a rank subsequence.

Take any integer sequence

\[
\frac{m_N}{N}\longrightarrow\theta\in(0,1),
\qquad s_N=N-m_N,
\qquad \Delta_\theta=(1-\theta^2)P>0.
\tag{18}
\]

Both \(m_N\) and \(N\) obey the all-integer-rank input.

## Complete fixed-phase cancellation

At a fixed \(x\) with \(|x|<1\), (5) gives

\[
K_{N,m_N}(x)
=(1-x)^{-s_N}\left[1+O_x(|x|^{m_N})\right],
\qquad \log|K_{N,m_N}(x)|=O_x(N).
\tag{19}
\]

The abelian factor \(Z_{\rm ab}\) is nonzero on the strict physical chamber: its defining logarithm converges absolutely. Its \(s_N\)-th power has logarithmic modulus \(O_\beta(N)\). Therefore, at the single fixed fugacity \(X_*=X(\vartheta_*)\), (16) proves

\[
\lim_N\frac1{N^2}\log
|\mathcal I_{m_N}(X_*)Z_{\rm ab}(X_*)^{s_N}|
=\theta^2P,
\tag{20}
\]
\[
\lim_N\frac1{N^2}\log
|K_{N,m_N}(x_*)\mathcal I_N(X_*)|=P.
\tag{21}
\]

Apply the exact identity (9), before any absolute value. It gives the evaluated entire-cone asymptotic

\[
\boxed{
\gamma_{N,m_N}(X_*)
=-K_{N,m_N}(x_*)\mathcal I_N(X_*)
\left[1+O\!\left(e^{-\Delta_\theta N^2+o(N^2)}\right)\right].}
\tag{22}
\]

In particular its pressure is \(P\), while its sum with the scalar-extended original index has the smaller pressure \(\theta^2P\). This is cancellation of the complete signed gauge amplitudes of the actual complexes in (8)–(9), including their full source. No individual collision chart was assigned an Euler character after localization.

## Finite inverse and original-window transfer

Let

\[
d_N(a)=[X^a]\,K_{N,m_N}(x)\mathcal I_N(X),
\qquad
J_{N,m}(x)=K_{N,m}(x)^{-1}.
\tag{23}
\]

The inverse has its prescribed expansion at \(x=0\):

\[
J_{N,m}(x)
=(1-x)^{N-m}\prod_{j=m+1}^N(1-x^j)^{-1}
=\sum_{k\ge0}J_{N,m;k}x^k.
\tag{24}
\]

For every fixed \(A>0\), its entire coefficient prefix satisfies

\[
\boxed{
\sum_{0\le k\le AN^2}|J_{N,m_N;k}|
\le\exp[O_{A,\theta}(N)].}
\tag{25}
\]

To prove (25), take \(r_N=e^{-1/N}\). Since eventually \(m_N\ge\theta N/2\),

\[
\sum_{k\ge0}|J_{N,m_N;k}|r_N^k
\le(1+r_N)^{s_N}
\prod_{j=m_N+1}^N(1-r_N^j)^{-1}
\le\exp[O_\theta(N)].
\tag{26}
\]

Multiplying by \(r_N^{-AN^2}=e^{AN}\) proves the claim. This estimates a scalar inverse, not a truncated physical source.

Every original letter has nonnegative \(a_1\), so both \(c_N\) and \(d_N\) vanish for \(a_1<0\). The exact inverse identity is consequently a finite sum at each original charge:

\[
c_N(a)=\sum_{k=0}^{a_1}J_{N,m_N;k}\,d_N(a-ke_1).
\tag{27}
\]

On the fixed physical torus (13), positivity of the coefficients of \(K\) gives \(|K(x)|\le K(e^{-b_1})\le(1-e^{-b_1})^{-s_N}\). The complete Cauchy bound (15) therefore yields, uniformly over every charge,

\[
|d_N(a)|\le\exp[b\cdot a+N^2P+o(N^2)].
\tag{28}
\]

Apply (27) at the all-rank witness \(a_N\) in (17). Fix \(\epsilon>0\). The full part with \(k\ge\epsilon N^2\) has, by (25) and (28), the bound

\[
\sum_{\epsilon N^2\le k\le a_{N,1}}
|J_{N,m_N;k}d_N(a_N-ke_1)|
\le\exp[(S-b_1\epsilon)N^2+o(N^2)].
\tag{29}
\]

Because \(b_1>0\), this cannot account for (17). The remaining terms, all at charges within \(\epsilon N^2+O_\beta(1)\) of \(N^2\alpha\), therefore contain one \(d_N\) coefficient of size \(\exp[N^2S-o(N^2)]\). Their inverse weights have only the prefix cost (25). The local upper bound follows from (28). Thus the original-order local rates satisfy

\[
\boxed{s_-^{d}(\alpha)=s_+^{d}(\alpha)=S.}
\tag{30}
\]

All integer ranks are taken first, with a fixed original four-charge window; only then is its width sent to zero. The successful lattice position can depend on rank, as allowed by the original observable. No sign assumption on the coefficients of either factor was used.

## Evaluated coefficient cancellation

Define the complete block coefficient array

\[
b_N^{\rm block}(a)
=[X^a]\,\mathcal I_{m_N}(X)Z_{\rm ab}(X)^{s_N}.
\tag{31}
\]

The abelian factor is uniformly bounded on the entire strict physical torus, with logarithmic cost \(O_\beta(N)\). Applying (15) at rank \(m_N\) gives

\[
\sup_{\vartheta\in\mathbb T^4}
|\mathcal I_{m_N}(X(\vartheta))Z_{\rm ab}(X(\vartheta))^{s_N}|
\le\exp[\theta^2PN^2+o(N^2)].
\tag{32}
\]

The complete block array therefore has original local cap

\[
\boxed{
s_+^{\rm block}(\alpha)
\le b\cdot\alpha+\theta^2P
=S-\Delta_\theta<S.}
\tag{33}
\]

The right side is positive at the equal-electric point in (14). Combining the exact coefficient identity \(\gamma_N=b_N^{\rm block}-d_N\) with (30)–(33), using the two window triangle inequalities, proves

\[
\boxed{
s_-^{\gamma}(\alpha)=s_+^{\gamma}(\alpha)=S,
\qquad
s_+^{d+\gamma}(\alpha)\le S-\Delta_\theta.}
\tag{34}
\]

Thus the whole gluing cone and the whole scalar-extended original index each have the full inherited signed entropy, and their exact sum loses at least \(\Delta_\theta\) in the original coefficient-window exponent. The statement includes the original four charges, the added one, and the prescribed order of limits.

There is also a complete Gaussian estimate for the cancelling sum. Parseval on (13) and (32) gives

\[
\sum_a|b_N^{\rm block}(a)|^2e^{-2b\cdot a}
\le\exp[2\theta^2PN^2+o(N^2)].
\tag{35}
\]

Completing the square over every original charge gives

\[
\boxed{
g_\kappa^{\rm block,+}(\alpha)
\le S-\Delta_\theta+\frac{|b|_2^2}{4\kappa}
\le S-\frac{\Delta_\theta}{2}
\quad\text{if}\quad
\kappa\ge\frac{|b|_2^2}{2\Delta_\theta}.}
\tag{36}
\]

No tail cutoff is present in (35)–(36). Exact finite-strength Gaussian rates for the two larger individual terms are not inferred from their local rates.

## Scalar-normalized block identity

For clarity, (9) can also be written directly as an exact decomposition of the original index. Since

\[
Z_{\rm ab}=(1-x)^{-1}\operatorname{PE}[g],
\]

one has

\[
\boxed{
\mathcal I_N
=\underbrace{
\frac{\mathcal I_m\operatorname{PE}[(N-m)g]}
{\prod_{j=m+1}^N(1-x^j)}
}_{\mathcal B_{N,m}}
-\frac{\gamma_{N,m}}{K_{N,m}}.}
\tag{37}
\]

Every term uses the original expansion at \(x=0\). Coefficientwise multiplication by \(1/K\) is finite because all three arrays before that multiplication have \(a_1\ge0\). The first term in (37) retains the complete rank-\(m\) index, all \(N-m\) abelian positive-\(D\) source towers, and the missing scalar generators of degrees \(m+1,\ldots,N\). Replacing it simply by \(\mathcal I_m\) would change the exact charge array.

At fixed strict scalar radius, both \(K\) and its inverse have absolute logarithmic size \(O_\beta(N)\). Therefore \(\mathcal B_{N,m_N}\) has the same canonical rate (20), local cap (33), and complete Gaussian cap (36). The full normalized correction \(-\gamma/K\) carries the original local entropy \(S\), by (17), (33), and (37).

Equation (37) is an Euler assembly, not a direct-sum decomposition of the original cohomology. It shows concretely why the full gluing correction cannot be omitted in a proposed lower-rank entropy embedding.

## The actual cokernel torsion comparison

Now return to the different object in [cokernel-torsion-asymptotic.md](cokernel-torsion-asymptotic.md):

\[
T_N=\operatorname{tors}_{R_N}
\left(\mathscr B_N/\mathsf D_1\mathscr B_N\right),
\qquad
\tau_N=\operatorname{sch}H_Q(T_N),
\qquad \mathsf D_1=[\Phi,-].
\tag{38}
\]

The quotient in (38) is a module cokernel. On the Levi (3), the center is \(\mathsf D_1\)-trivial, so flat tensoring gives the exact unlocalized factorization

\[
T_\lambda\cong T_m\otimes A_{\rm ab}^{\otimes s},
\qquad
\operatorname{sch}H_Q(T_\lambda)=\tau_m Z_{\rm ab}^{s}.
\tag{39}
\]

The saved equivariant contraction compares (38) and (39) after inverting \(\mathcal R_{N,m}\). At transverse degree \(D\), its actual restriction representatives have denominator dividing \(\mathcal R_{N,m}^{D}\). Clearing that prescribed denominator gives a polynomial chain map

\[
\phi_D:
x^{d_{N,m}D}
\left(R_\lambda\otimes_{R_N}T_{N,D}\right)
\longrightarrow T_{\lambda,D}.
\tag{40}
\]

The displayed shift makes the map degree zero in the original scalar charge. It commutes with the original \(Q\), and its localization is a quasi-isomorphism. Define \(\mathcal G^T_{N,m,D}=\operatorname{Cone}(\phi_D)\). Its cohomology is supported on the cross-resultant, with every annihilator order retained. Its exact original-charge Euler identity is

\[
\boxed{
Z_{\rm ab}^{s}\tau_m
=K_{N,m}(x)\,\mathsf S_{d_{N,m}}\tau_N
+\gamma^T_{N,m},}
\tag{41}
\]

where \(\mathsf S_d\) multiplies transverse degree \(D\) by \(x^{dD}\). Equivalently it makes the substitution

\[
(x,u,v,p)\longmapsto(x,x^d u,x^d v,x^d p).
\tag{42}
\]

The balanced \(q=xuv/p\) acquires the same \(x^d\) factor. Thus this is a charge shear in the specified original coordinates, not an unrecorded regrading.

Every principal-slice source at degree \(D\) has scalar depth at least \(-(N-1)D\), and taking a module cokernel, its torsion subcomplex, and \(Q\)-cohomology cannot deepen that bound. The shifted source in (40), including all nonnegative free-basis shifts of \(K\), is consequently supported on

\[
a_1\ge\bigl(d_{N,m}-(N-1)\bigr)D.
\tag{43}
\]

For (18), \(d_{N,m_N}/N^2\to(1-\theta^2)/2>0\). Fix any original target with \(h=\alpha_2+\alpha_3+\alpha_4>0\). In every sufficiently small fixed window around it, \(D\ge hN^2/2\) and \(a_1=O(N^2)\). The right side of (43) has order \(N^4\). Therefore, eventually at **every** charge in that window,

\[
\boxed{
[X^a]\gamma^T_{N,m_N}
=[X^a]\,Z_{\rm ab}^{s_N}\tau_{m_N}.}
\tag{44}
\]

This is an exact statement about the complete torsion gluing cone, not a bound on a selected packet. The known finite scalar-cover degree \(O(N^2)\) does not turn the source of (40) into a lower embedding at these charges. A degree-zero trace through that same cover cannot by itself undo the shift in (40). All of the block value in this construction is already in its boundary term (44).

Equation (44) does not prove that the pole exponent \(D\) is necessary for every class. A better transfer would need a separate original-charge bound for its inverse or a new cancellation of these poles after the actual \(Q\)-cohomology. Scalar normalization alone, cochain weight resonance, and nonemptiness of a spectral open set supply no such statement. No target-charge witness in the saved derived-divisor channel is asserted here.

## Scope and source

The new result is the exact cone (8), its full fixed-phase cancellation (22), the finite-inverse original-window transfer (25)–(30), the evaluated complete coefficient cancellation (34), and the entire Gaussian remainder gap (36). These apply at the inherited ordinary-core point, with any fixed macroscopic block fraction \(0<\theta<1\). They do not evaluate a previously uncontrolled dressed window.

The torsion factorization (39)–(44) keeps the actual module cokernel, its canonical torsion, all \(Q\)-differentials, every scalar normal order, and the exact pole-degree cost. It identifies the charge obstruction in the presently available comparison; it supplies neither a new macroscopic torsion lower bound nor an estimate for the retained reflected-plus-deeper-torsion array.

* [signed-cohomology-complex.md](signed-cohomology-complex.md) supplies the original relative complex, ordinary invariant prescription, and finite original charge completion.
* [torsion-finite-stratum.md](torsion-finite-stratum.md), equations (7)–(18), supplies polynomial ordinary restriction, the finite free factor-coefficient extension, and the complete nonlinear off-block contraction. Its primary transformation sources are Chang–Yin and Kibe–van Leuven–Mathieson, pinned in that note.
* [flavor-asymptotic.md](flavor-asymptotic.md), equations (2)–(8), records the complete ordinary-core input used here. The original pinned derivation is [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), especially equations (6)–(7), (17), and its bounded-shift lower bound. Its evidence status is inherited, not upgraded by this note.
* [cokernel-torsion-asymptotic.md](cokernel-torsion-asymptotic.md), equations (1)–(6) and (22)–(25), supplies the actual torsion comparison and the prescribed resultant pole; [growing-collision-torsion.md](growing-collision-torsion.md) records its uniform block-size and scalar-depth form.

No numerical search, unchanged proof rerun, report edit, or commit was performed.
