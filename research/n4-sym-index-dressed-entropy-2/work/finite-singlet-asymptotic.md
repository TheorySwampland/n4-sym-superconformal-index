# Finite singlet asymptotic and complete degree cancellation

Date: 2026-10-28. Ninth analytic batch. Status: an evaluated complete degree packet and its signed lower-degree complement, a full original-norm upper bound above gravity, and an exact cross-degree source resummation with a quantified failure of its absolute-hook comparison. The final original singlet norm remains unevaluated at the gravitational rate. The full entry, current report, eighth source map, and saved finite singlet carrier were read. No new cutoff, numerical scan, independent review, shared-report edit, or commit was introduced.

## Evaluated result

Retain the original target and notation

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75},\qquad
c=1+2b=\frac{4463}{3375}.
\tag{1}
\]

The complete original four-charge Gaussian norm has the proved upper bound

\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
\le U_\kappa
:=\frac{2403}{9800}+2b\log6
+\frac{3\log^26}{4\kappa}
<\frac56,
\quad\kappa\ge4096.}
\tag{2}
\]

This is above \(S_\star\), so it does not decide the entropy proposition.

Inside the exact finite carrier from [singlet-localized-pressure.md](singlet-localized-pressure.md), put

\[
b_N=\lfloor bn\rfloor,\qquad
D_N=n+2b_N,\qquad a_N=(n,b_N,b_N,0).
\tag{3}
\]

The entire minimal-physical-grade packet of ordinary degree \(D_N\), with every retained diagram and cycle included, has exact coefficient rate

\[
\boxed{
S_{\rm id}=c\log c-2b\log b>\frac{22}{25}.}
\tag{4}
\]

Its complete original four-charge Gaussian norm has an evaluated limit \(\Psi_\kappa\), stated in (11). The entire lower-ordinary-degree contribution at the same physical grade has this same norm limit and cancels the first packet with exponential relative accuracy:

\[
\boxed{
\limsup_N\frac1n
\log\frac{\|P_N+Q_N\|_{\kappa,\alpha_\star}}
{\|P_N\|_{\kappa,\alpha_\star}}
\le U_\kappa-\Psi_\kappa<-\frac7{150}.}
\tag{5}
\]

At the original charge sequence (3),

\[
Q_N(a_N)/P_N(a_N)
=-1+O\left(e^{-(7/150-o(1))n}\right).
\tag{6}
\]

Thus the cancellation across ordinary degrees is an evaluated feature of this interior finite singlet calculation, not an assumption about the expected gravity answer. Taking a positive norm separately in those degrees cannot provide a subgravity upper bound.

The remaining work addressed the complete cross-degree source rather than adding another label restriction. Scalar branching and the exact rational source factorization give a convergent signed-hook resummation with the original rank wall retained. Its natural absolute-hook comparison still fails on a strict physical family: the original full index has zero pressure, whereas that comparison has pressure at least

\[
8\sum_{m\ {\rm odd}}\frac{(1/4)^m}{m(1+(1/4)^m)^2}
>\frac{32}{25}.
\tag{7}
\]

Every physical source mode is present in this test. The complete signed hook sum, and the smaller residual in (5), remain unevaluated at the requested target.

## Original carrier and meaning of the degree

The finite array before its overall minus sign is

\[
F_N=\mathsf P_{j\le3n}\left[
E(X)\sum_{(\lambda,\nu)\in\mathcal R_N}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu(X)\right],
\tag{8}
\]

where \(E=\operatorname{PE}[-f]\), \(f_\nu=\prod_m f(X^m)^{\nu_m}\), and the saved carrier imposes

\[
\begin{gathered}
N<D=|\lambda|=|\nu|\le3n/2,\qquad
\ell(\lambda)>N,\qquad f^\lambda>e^{7n/15},\\
\sum_m\nu_m>n/25,\qquad
\nu_1+\nu_2+\nu_3>n/200.
\end{gathered}
\]

The exact coefficient relation is \(c_N=e_N-F_N\), with complete Gaussian error rate at most \(7/15\) for \(\kappa\ge4096\). This existing reduction is used at its recorded status; none of its cutoffs is tightened here.

The label \(\lambda\) is an ordinary Schur diagram from the exact gauge-singlet/Frobenius assembly. It is not a Macdonald row label. The ordinary degree \(D\) is not an original conserved charge: a fermionic or derivative term can contribute to a fixed physical grade from a smaller \(D\). This distinction is central to (5).

The norm throughout this note is

\[
\|v_N\|_{\kappa,\alpha_\star}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
e^{-2\kappa|a-n\alpha_\star|^2/n}.
\tag{9}
\]

All four charges are included. The rank limit is taken first at fixed \(\kappa\), and only afterward may \(\kappa\to\infty\). The two independent gauge integrations implicit in the singlet norm have already been completed into (8); no gauge-diagonal replica is substituted.

## Complete packet evaluation

The proof is in [singlet-hard-wall.md](singlet-hard-wall.md). Its essential finite-rank estimate is elementary and avoids an unproved limit-shape transfer.

Since \(D_N>N^2\) eventually, a diagram of degree \(D_N\) and its transpose cannot both fit in the \(N\times N\) square. They have equal symmetric-group dimensions, and \(\sum_\lambda(f^\lambda)^2=D_N!\). Therefore the forbidden \(N\)-row wall carries at least one half of the identity-cycle Plancherel mass. Removing the diagrams with \(f^\lambda\le e^{7n/15}\) costs at most

\[
\epsilon_N=\frac{p(D_N)e^{14n/15}}{D_N!}
=e^{-cn\log n+O(n)}.
\]

The identity cycle survives both count conditions in (8). Its retained weight is at least \(1/2-\epsilon_N\).

At physical grade \(2D_N\), the degree-\(D_N\) source uses only the exact minimal-grade letters \(x^m+u^m+v^m\), and the SU factor contributes only its vacuum. Every retained cycle product is therefore positive in these three variables. Its colorings inject into unrestricted colorings of \(D_N\) labelled positions. Consequently, for every nonnegative electric triple with sum \(D_N\), the complete packet satisfies

\[
\boxed{
\left(\frac12-\epsilon_N\right)
\frac{D_N!}{a_1!a_2!a_3!}
\le P_N(a_1,a_2,a_3,0)
\le p(D_N)\frac{D_N!}{a_1!a_2!a_3!}.}
\tag{10}
\]

This has already summed all retained diagrams and cycles at the degree in question. Uniform Stirling bounds and the polynomial number of electric triples prove

\[
\boxed{
\lim_N\frac1n\log\|P_N\|_{\kappa,\alpha_\star}
=\Psi_\kappa,}
\tag{11}
\]
\[
\Psi_\kappa=
\max_{\substack{\gamma_i\ge0\\\gamma_1+\gamma_2+\gamma_3=c}}
\left[c\log c-\sum_i\gamma_i\log\gamma_i
-\kappa\sum_i(\gamma_i-\alpha_{\star,i})^2\right].
\]

The unique maximizer is \((c-2z_\kappa,z_\kappa,z_\kappa)\), where

\[
\log\frac{c-2z_\kappa}{z_\kappa}
=6\kappa(z_\kappa-b),\qquad b<z_\kappa<c/3.
\]

Thus (11) is an explicit strictly concave one-dimensional optimization. It also has the quantitative localization limit

\[
S_{\rm id}\le\Psi_\kappa
\le S_{\rm id}+\frac{\log^2(1/b)}{6\kappa},
\qquad
\lim_{\kappa\to\infty}\Psi_\kappa=S_{\rm id}.
\tag{12}
\]

At the charge sequence (3), (10) gives the rate (4) directly. The elementary inequalities
\(4/25<b<1/6\), \(c\log c>2b\), and \(\log6>7/4\) imply \(S_{\rm id}>22/25\). This is much larger than \(S_\star<1/2\), but it is a packet rate, not an index lower bound.

## Actual signed cancellation

The complete-index estimate (2) comes from one fixed legal transverse radius, \(t=1/6\), using the full-mode Haar bound

\[
\sum_{m\ge1}\frac1m
\frac{8t^{2m}(1+t^{2m})}{(1-t^{2m})^2}
\le\frac{296}{1225}+\frac1{280}
=\frac{2403}{9800}.
\tag{13}
\]

The scalar radius may be \(e^{-\tau/n}\) for this estimate. Its scalar Cauchy cost vanishes at the normalized rank scale. Four-charge Gaussian square completion adds \(2b\log6+3\log^26/(4\kappa)\), proving (2). The complete source and SU subtraction remain in this bound. It is a new upper comparison for the original norm, not for a diagonal gauge kernel.

Project (8) onto the exact physical grade \(j=2D_N\) only to identify its cancellation. No degree above \(D_N\) contributes there. Let \(Q_N\) be the whole retained contribution from \(D<D_N\), including all its physical source terms and nonvacuum SU shifts. Then

\[
\mathsf P_{j=2D_N}c_N
=\mathsf P_{j=2D_N}e_N-P_N-Q_N.
\tag{14}
\]

This grade projection is contractive in (9). Equations (2), (11), and the saved \(7/15\) error prove (5) and also the exact complement-norm limit

\[
\boxed{
\lim_N\frac1n\log\|Q_N\|_{\kappa,\alpha_\star}
=\Psi_\kappa,\qquad\kappa\ge4096.}
\tag{15}
\]

At (3), the same bounds yield (6). The lower-degree coefficient is eventually negative, with absolute rate \(S_{\rm id}\). The corresponding Hilbert-space vectors become oppositely aligned to exponential relative precision. This evaluates a complete cross-degree complement, rather than one arbitrary character term.

The old [two-scalar forbidden-tail example](forbidden-tail-pressure.md) already demonstrated cancellations on a support face. Equations (10)–(15) concern the specified interior small-charge target, its actual retained carrier, and the complete four-charge Gaussian norm. They are not an extrapolation of the old face result.

The residual \(P_N+Q_N\) is still only bounded above by \(U_\kappa\). Since \(U_\kappa>S_\star\), the quantified cancellation does not establish the gravity value or its failure.

## Complete scalar and hook resummation

The remaining source calculation sums ordinary degrees before making any positive estimate. Write

\[
f_m=x^m+(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p.
\tag{16}
\]

Let \(H\) be the specialization with power sums \(p_m(H)=h_m\). For an ordinary Schur source diagram \(\eta\), define

\[
B_{N,\eta}(x)=
\int_{U(N)}
\exp\left(\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right)
s_\eta[U\otimes U^*],dU.
\tag{17}
\]

The original rank wall is retained by the actual rank-\(N\) integral. Equivalently, one may expand it by finite-rank Littlewood–Richardson branching. Schur Cauchy gives the exact whole-source identity

\[
\mathcal I_N
=E(X)\sum_\eta B_{N,\eta}(x)s_\eta[(1-x)H].
\tag{18}
\]

The empty diagram contributes the full scalar vacuum
\(Z_N^{\rm sc}(x)=(x;x)_N^{-1}\). This formula has already summed the pure-scalar cycles and their ordinary degrees. Its label \(\eta\) is a new source channel; it is not identified with the forbidden diagram \(\lambda\) in (8) or with a Macdonald row.

There is an exact finite version for the actual retained target. First restore the two cycle-count selections whose complete errors are already below \(7/15\); this restores controlled terms rather than making a new deletion. Keep the forbidden high-dimension family \(\mathcal C_N(D)\) with \(N<D\le M_N:=\lfloor3n/2\rfloor\). For \(|\eta|=d\), define

\[
\begin{aligned}
b_{\lambda,\eta}
&=\sum_{\substack{\mu\vdash D\\\mu/\eta\text{ horizontal}}}
g(\lambda,\lambda,\mu),\\
B_{N,\eta}^{\rm car}(x)
&=\sum_{D=d}^{M_N}x^{D-d}
\sum_{\lambda\in\mathcal C_N(D)}b_{\lambda,\eta}.
\end{aligned}
\tag{18a}
\]

One-letter Schur branching proves that the finite coefficient array is exactly

\[
\boxed{
\sum_a r_N^{\rm comp}(a)X^a
=-\mathsf P_{j\le3n}\left[
E(X)\sum_{d=0}^{M_N}\sum_{\eta\vdash d}
B_{N,\eta}^{\rm car}(x)s_\eta[(1-x)H]
\right].}
\tag{18b}
\]

Its complete error relative to the original array remains at most \(7/15\) for \(\kappa\ge4096\). The original physical coefficient, including \(E\) and the dependent \(q\), is taken before its squared Gaussian norm. Equation (18b) sums every scalar degree and the selected hard wall into finite polynomials with nonnegative integer coefficients; their evaluation at complex \(x\), and the remaining source factors, still retain their signs. No bound for their signed norm is inferred from that coefficient positivity.

For \(|\eta|=d>0\), the finite internal-product identity and the specialization \(s_\rho[1-x]=0\) off hooks give

\[
\boxed{
s_\eta[(1-x)H]
=(1-x)\sum_{k=0}^{d-1}(-x)^k
J_{\eta,k}(H),}
\tag{19}
\]
\[
J_{\eta,k}(H)
=\sum_{\rho\vdash d}
g\bigl(\eta,(d-k,1^k),\rho\bigr)s_\rho[H].
\]

Here \(g\) is a Kronecker coefficient. The factor \((-x)^k\) retains the source cancellation exactly; it is not replaced by a modulus in (18).

The companion [singlet-short-resummation.md](singlet-short-resummation.md) proves finite-rank convergence of the completed hook assembly on the target transverse radii. One may use
\(|B_{N,\eta}(x)|\le Z_N^{\rm sc}(|x|)s_\eta[1^{N^2}]\), the Hall Cauchy norm of the geometrically decaying complete source, and

\[
\|s_{(d-k,1^k)}*\cdot\|_{\Lambda^d}
\le\binom{d-1}{k}.
\]

At each fixed rank the gauge Schur factor has polynomial growth in \(d\), while the summed hook factor grows at most \((1+|x|)^{d-1}\). A source radius between \(t\) and \(1/(1+|x|)\) is available for \(t\le1/4\). Thus (18)–(19) are completed analytic identities with every physical mode present, not formal interchanges of divergent tails.

This convergence argument is not a uniform large-rank norm bound: the polynomial degree of its gauge estimate grows with rank. The evaluated test below shows that replacing the completed hook sum by absolute hook components would in fact be too large.

## Evaluated absolute-hook failure on the full source

Take the strict physical family

\[
x=r_N=e^{-1/\log(N+e)},\qquad
u=v=t=\frac14,\qquad p=-t,\qquad q=-r_Nt.
\tag{20}
\]

Every actual \(h_m\) in (16) is nonnegative. For odd \(m\),

\[
h_m\longrightarrow\frac{4t^m}{(1+t^m)^2},
\]

while for even \(m\),

\[
h_m=\frac{t^m(1-r_N^m)}{1-r_N^mt^m}\longrightarrow0.
\tag{21}
\]

The original regular source \(g_m=(1-r_N^m)h_m\) has
\(\sum_m g_m/m=O(1/\log N)\). The positive scalar reference and complete source comparison therefore give zero pressure for the original full index on (20).

In contrast, replace \((-r_N)^k\) by \(r_N^k\) in the **completed signed** hook expression (19), without yet taking absolute values of the remaining coefficients. The finite hook identity resums this plus-hook expression exactly to

\[
\boxed{
E(X)\left[
\frac{2r_N}{1+r_N}Z_N^{\rm sc}(r_N)
+\frac{1-r_N}{1+r_N}\widetilde Z_N
\right],}
\tag{22}
\]

where \(\widetilde Z_N\) is the full rank-\(N\) gauge integral with scalar reference \(r_N^m\) and all regular modes

\[
\widetilde g_m=(1-(-r_N)^m)h_m\ge0.
\tag{23}
\]

Every absolute-hook majorant is at least the modulus of this completed plus-hook sum, by the triangle inequality. Positivity of \(h_m\) is enough for (23); Schur positivity of the physical specialization \(H\) is not assumed.

The entire positive gauge model (23) has the evaluated pressure

\[
\boxed{
\lim_N\frac1n\log\widetilde Z_N
=A(t):=8\sum_{m\ {\rm odd}}
\frac{t^m}{m(1+t^m)^2}.}
\tag{24}
\]

The upper bound follows from \(|\operatorname{Tr}U^m|\le N\) against the exact scalar reference. For the lower bound, Jensen's inequality on a fixed narrow eigenangle density retains all modes; the scalar Haar energy tends to zero as \(r_N\to1\), and narrowing the density afterward makes every regular moment tend to one. Geometric source decay justifies the full-mode limit. The scalar vacuum, the two coefficients in (22), and the full original SU factor have subquadratic logarithms.

At \(t=1/4\), already the first term of (24) is \(32/25\), and the remaining odd modes are positive. This proves the full-source lower floor (7) for the absolute-hook majorant, despite zero pressure of the original signed index on exactly the same physical family.

On the exact original two-scalar coefficient face, \(h_m=t^m\), the companion gives an even more transparent equality: the absolute-hook completion itself has pressure \(\log((1+t)/(1-t))\), while the original signed two-scalar index has pressure zero. The strict family (20) is the stronger whole-bath test; the face is not used as an interior entropy counterexample.

Thus (18) genuinely sums the ordinary degrees and retains the hard wall, but its remaining hook signs cannot be discarded at a subquadratic cost. This is a quantified failure of that particular proposed completion, not a lower bound for the original localized norm.

## Degree-generating homotopy

One additional exact check locates the missing transfer more precisely. Insert an auxiliary ordinary-degree marker \(z^D\) in the Frobenius U-trace, leaving the common SU factor \(E(X)\) unmarked. This replaces \(f_m\) by \(z^mf_m\). With scalar reference \(y=zx\), its exact residual is

\[
h_m^{(z)}
=\frac{z^m(1-x^m)}{1-z^mx^m}h_m,
\qquad 0\le z\le1.
\tag{25}
\]

For real \(a\in[0,1]\) and \(|w|<1\), the Möbius factor
\(a(1-w)/(1-aw)\) lies in the disk centered at \(a/(1+a)\) with that radius. Indeed its displacement from the center is
\(\frac{a}{1+a}\frac{a-w}{1-aw}\), whose modulus is at most the radius. Hence

\[
|h_m^{(z)}|\le|h_m|,
\qquad
\operatorname{Re}h_m^{(z)}
\le\frac{|h_m|+\operatorname{Re}h_m}{2}<\frac{31}{32}.
\tag{26}
\]

The final physical half-variance bound is the saved all-phase theorem in [quarter-root-canonical.md](../tmp/quarter-root-canonical.md), equations (24)–(27). The complete stable Gaussian precision therefore stays positive throughout this real degree homotopy, with the same geometric mode decay. The full stable product is uniformly summable.

The actual hard-wall correction at rank \(N\) is not bounded by (26). The marker is auxiliary, not a new original fugacity whose endpoint may be changed in Cauchy extraction; the original observable still requires \(z=1\). Pole-free continuation of the stable product does not imply a uniform bound for the finite-rank signed trace. Equations (18)–(26) therefore identify a concrete remaining signed correction rather than provide the missing pressure theorem.

## Remaining quantity

The finite original carrier has not been replaced by an unsigned source norm, a Kostka Gram, or a diagonal replica. Its degree packet and complete lower-degree complement have the evaluated norms (11) and (15), and their actual cancellation is quantified by (5). The full original norm has the complete upper cap (2), which still exceeds gravity.

A successful next estimate must control the residual after this cross-degree cancellation. In the exact resummed representation it must retain the signed hook assembly and the finite-rank wall; neither its absolute completion nor the stable Gaussian product alone supplies that estimate. No full-index upper bound below \(S_\star\), original-index lower bound at a new density, or entropy counterexample is established in this batch.
