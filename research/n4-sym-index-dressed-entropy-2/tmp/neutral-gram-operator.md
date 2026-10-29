# Actual neutral Gram weight and complete endpoint cancellation

Date: 2026-10-28. Fifteenth exploration, baseline \(\texttt{e8f2f40}\). Status: the actual neutral Gram operator has a uniform lower weight on every canonical character. A complete scalar-condensation argument then proves that the positive canonical degree endpoint in the actual signed pairing exceeds the complete exterior ceiling at both small targets. Its entire signed complement has the opposite amplitude to exponential relative accuracy through every rank, with a gap greater than \(1/200\). The endpoint and complement have equal original local and complete Gaussian rates, but their common rate is not assigned a closed value. The original exterior rate remains unknown. Additional exact fusion and Casimir identities retain all finite-character boundaries. These are not nuclear-norm lower bounds or positive-state lower bounds for the index. New derivations await independent review.

The unit entry, fifteenth coordination, [complete column fold](neutral-global-resummation.md), and [whole exterior](../work/neutral-exterior-pressure.md) were read. The old norm obstruction and complete exterior ceilings are inputs. The new work below concerns the actual neutral Gram pairing. The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, commit, or delegation was performed.

## Exact pairing and the positive endpoint

Retain

\[
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)},\qquad
E(X)=\exp\left[-\sum_{m\ge1}\frac{f_m(X)}m\right].
\tag{1}
\]

The actual neutral weight is

\[
\chi_N(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le L_N}\frac{Q_N(U)^k}{k!},
\qquad
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\]
\[
a_m=\Lambda\mathfrak q^m,\quad
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor,\quad
L_N=\lceil\Theta N^2\rceil,\quad
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560(1+2B)^2}.
\tag{2}
\]

Every mode is included, and \(0\le\chi_N\le1\). Let \(\mathcal A_N(a)\) be the complete, physical-coefficient-first matrix with every \(SU(N)\) determinant-column lift and every off-diagonal entry summed, as defined in the previous record. Then

\[
b_N(a)=\operatorname{Tr}\bigl(G_N^\chi\mathcal A_N(a)\bigr),
\qquad
G_N^\chi(\lambda,\mu)
=\int_{SU(N)}\chi_N\,s_\lambda\overline{s_\mu}\,dU.
\tag{3}
\]

The original exterior is \(e_N=b_N-b_N^\Omega\), with its complete evaluated patch retained. No external phase mask is inserted into the coefficient-first matrix.

For pure-electric charges \(a=(A,B_2,B_3,0)\) with nonnegative entries, put \(D=A+B_2+B_3\). Define the complete positive endpoint array

\[
\boxed{
\mathcal P_N(a)=
\sum_{\substack{\lambda\vdash D\\\ell(\lambda)\le N-1}}
G_N^\chi(\lambda,\lambda)\,
\mathcal A_N(a)_{\lambda\lambda}.}
\tag{4}
\]

Set \(\mathcal P_N(a)=0\) on the other original charges. The diagonal entries in (4) are nonnegative: maximal physical cycle degree forces every letter to be one of \(x,u,v\), and the original SU factor contributes its vacuum term only at this endpoint. Every such canonical diagonal has no higher determinant-column lift left within the physical grading budget.

This is the actual Gram-weighted endpoint of the fully folded coefficient operator. It is not obtained by replacing \(G_N^\chi\) by the identity.

More explicitly, the [complete fold, equations (14)–(16)](neutral-global-resummation.md), applies after the original SU subtraction. At a pure-electric charge, \(D_{\max}=A+B_2+B_3=j(a)/2\). A canonical label with last row zero and size \(D_{\max}\) forces the unfolded degree to equal \(D_{\max}\), with zero determinant-column lift. The singlet factor \(E=\operatorname{PE}[-f]\) can then contribute only its constant term, and every \(f_\nu\) factor must contribute its minimal-grade three-scalar letter. The same-charge SU subtraction, fermionic terms, and every lower-degree or other canonical block remain in the complement. The rank-\((N-1)\) scalar integral below appears only after summing these actual folded diagonal entries; it is not substituted for an unprojected SU scalar contribution.

Define its entire exterior complement by the exact array identity

\[
\boxed{
\mathcal R_N^{\rm ext}(a)=e_N(a)-\mathcal P_N(a).}
\tag{5}
\]

It includes every other diagonal, every off-diagonal term, every lower physical cycle degree, every column lift, every non-electric original charge, and the complete \(-b_N^\Omega\) contribution.

At the all-rank sequence

\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),
\tag{6}
\]

the result below gives

\[
\boxed{
\liminf_N N^{-2}\log\mathcal P_N(a_N)
>\begin{cases}
313193/421875,&B=544/3375,\\[2mm]
5730154253/16637500000,&B=1035/21296.
\end{cases}}
\tag{7}
\]

These constants exceed the complete exterior ceilings \(733/1000\) and \(337/1000\), respectively, by more than \(1/200\). Consequently the whole signed complement obeys

\[
\boxed{
\mathcal R_N^{\rm ext}(a_N)
=-\mathcal P_N(a_N)
\left[1+O(e^{-N^2/200})\right].}
\tag{8}
\]

All sufficiently large integer ranks are included. Equation (8) is an actual signed cancellation inside the completed Gram pairing and its assigned exterior, not a comparison with a norm relaxation.

## A uniform lower bound for the actual Gram diagonal

Put

\[
\sigma_B=\sqrt{\frac{2\kappa_B^\star}{a_1}}.
\tag{9}
\]

For every canonical character \(\lambda\), the diagonal in (3) equals its normalized \(U(N)\) integral, since \(\chi_N|s_\lambda|^2\) is invariant under common rotation. Let \(\mu_\lambda\) be the probability measure

\[
d\mu_\lambda(U)=|s_\lambda(U)|^2\,dU.
\]

For any fixed \(v\ge0\),

\[
\boxed{
\int e^{vN(p_1+p_{-1})}\,d\mu_\lambda
\ge
\int e^{vN(p_1+p_{-1})}\,dU.}
\tag{10}
\]

To prove this exact finite-rank statement, expand
\[
e^{vNp_1}=\sum_\nu c_\nu s_\nu,\qquad
c_\nu=(vN)^{|\nu|}\frac{\dim\nu}{|\nu|!}\ge0.
\]
The Littlewood–Richardson product \(s_\lambda s_\nu\) contains \(s_{\lambda+\nu}\) with coefficient one. The map \(\nu\mapsto\lambda+\nu\) is injective, and all these partitions have length at most \(N\) when \(\nu\) does. Thus
\[
\|s_\lambda e^{vNp_1}\|_{L^2(U(N))}^2
\ge\sum_{\ell(\nu)\le N}c_\nu^2
=\|e^{vNp_1}\|_{L^2(U(N))}^2.
\]
This is (10), uniformly over every label, including labels of size \(O(N^2)\).

For \(0<v<1/2\), the complete Haar linear-source pressure is \(v^2\). The Schur bound gives the upper estimate; quantile boxes for
\((1+2v\cos\theta)d\theta/(2\pi)\) give the matching all-rank lower estimate. Hence
\[
\int e^{vN(p_1+p_{-1})}dU
=\exp[N^2v^2+o(N^2)].
\tag{11}
\]

Let \(\mathcal E_\sigma=\{\operatorname{Re}p_1/N\ge\sigma_B\}\). Since \(|p_1|\le N\), (10)–(11) imply, for every fixed \(v>2\sigma_B\),

\[
\mu_\lambda(\mathcal E_\sigma)
\ge
\exp[-N^2(2v-v^2+o(1))],
\tag{12}
\]

uniformly in \(\lambda\). Indeed the complement contributes at most
\(e^{2v\sigma_BN^2}\), while the whole exponential is at most \(e^{2vN^2}\).

On \(\mathcal E_\sigma\), \(Q_N\ge2\kappa_B^\star N^2\). The lower Poisson deletion is therefore at most
\[
\exp[-\kappa_B^\star(1-\log2)N^2+o(N^2)].
\]
The complete upper Poisson tail is uniformly exponentially small because
\[
Q_N\le A_\Lambda N^2,\qquad
A_\Lambda=-\Lambda\log(1-\mathfrak q)<\Theta.
\]
Thus \(\chi_N\ge1/2\) on \(\mathcal E_\sigma\) for all sufficiently large ranks. Combining with (12), and then taking \(v\downarrow2\sigma_B\), proves

\[
\boxed{
\liminf_N\inf_\lambda
\frac1{N^2}\log G_N^\chi(\lambda,\lambda)
\ge-4\sigma_B+4\sigma_B^2.}
\tag{13}
\]

The notation in (13) means one uniform eventual estimate for all canonical labels at each rank. No label subsequence is selected.

This is a property of the actual Poisson-band Gram operator. It is stronger than \(0\le G_N^\chi\le I\), and it does not bound the original signed trace from below.

## Complete scalar condensation in the surviving canonical block

The old exact endpoint identity is

\[
\sum_{\substack{\lambda\vdash D\\\ell(\lambda)\le N-1}}
\mathcal A_N(A,B_2,B_3,0)_{\lambda\lambda}
=[x^A u^{B_2}v^{B_3}]
\int_{U(N-1)}
\operatorname{PE}[(x+u+v)W]\,dV,
\qquad W=V\otimes V^{-1}.
\tag{14}
\]

The new lower estimate retains the entire scalar coefficient in (14), not only its first Adams mode. Writing
\[
\operatorname{PE}[xW]=\sum_{A\ge0}h_A[W]\,x^A,
\]
positivity of all unitary cycle coefficients gives

\[
[x^A u^{B_2}v^{B_3}]
\int\operatorname{PE}[(x+u+v)W]dV
\ge
\frac1{B_2!B_3!}
\int h_A[W]\,|\operatorname{Tr}V|^{2(B_2+B_3)}dV.
\tag{15}
\]

Here \(h_A[W]\ge0\) pointwise: its cycle expansion has factors
\(|p_m(V)|^{2k_m}/(m^{k_m}k_m!)\).

Use the same explicit GWW density as in the earlier operator record,

\[
\rho(\theta)=\frac3\pi\cos(\theta/2)
\sqrt{\frac13-\sin^2(\theta/2)}
\quad\text{on }\ |\sin(\theta/2)|\le1/\sqrt3,
\]

and zero otherwise. Its first moment is \(s_1=5/6\), and its positive logarithmic energy is
\[
I(\rho)=\sum_{m\ge1}\frac{|s_m|^2}{m}
=\frac14+\frac12\log3.
\tag{16}
\]

Crucially, its scalar critical density is strictly below one:

\[
\boxed{
\Sigma_\rho:=\sum_{m\ge1}|s_m|^2<1.}
\tag{17}
\]

Indeed Parseval gives \(1+2\Sigma_\rho=2\pi\int\rho^2d\theta\). With \(y=\sin(\theta/2)\),
\[
\int\rho^2d\theta
=\frac{18}{\pi^2}
\int_{-1/\sqrt3}^{1/\sqrt3}
\sqrt{1-y^2}\left(\frac13-y^2\right)dy
\le\frac8{\pi^2\sqrt3}.
\]
Thus \(1+2\Sigma_\rho\le16/(\pi\sqrt3)<3\). The last strict inequality follows, for example, from \(\pi>157/50\) and \(\sqrt3>173/100\).

Let \(\rho_t\) be its Poisson smoothing, \(0<t<1\), whose moments are \(s_m(t)=t^m s_m\). This density is analytic and strictly positive. Fix a finite head \(J\) and choose scalar cycle occupations
\[
k_m=\left\lfloor\frac{N^2|s_m(t)|^2}{m}\right\rfloor,
\qquad 1\le m\le J.
\]
Their total scalar degree is asymptotic to
\[
N^2\sum_{m\le J}|s_m(t)|^2<N^2.
\]

The remaining scalar charge is filled by one fixed higher mode \(M>J\), with a bounded residue adjustment in mode one. Such modes can be chosen along a sequence satisfying
\[
\frac1M\log|s_M|\longrightarrow0.
\tag{18}
\]
Otherwise all Fourier coefficients of the real density would decay exponentially, giving an analytic periodic density that vanishes on an open arc, which is impossible. This argument only chooses fixed modes before rank grows; it does not select rank subsequences.

Put \(\delta_J(t)=1-\sum_{m\le J}|s_m(t)|^2>0\). The higher occupation is
\(k_M/N^2\to\delta_J(t)/M\). On quantile boxes for \(\rho_t\), Stirling's formula for this single positive term of \(h_{N^2}[W]\) yields the lower exponent

\[
\sum_{m\le J}\frac{|s_m(t)|^2}{m}
+\frac{\delta_J(t)}M
\left[1+\log\frac{t^{2M}|s_M|^2}{\delta_J(t)}\right].
\tag{19}
\]

Take the all-rank limit first, then take \(M\) through the fixed-mode choices in (18), then \(J\to\infty\). The bound tends to
\[
I(\rho_t)+2(1-\Sigma_{\rho_t})\log t.
\tag{20}
\]
Finally \(t\uparrow1\) makes this approach \(I(\rho)\). Every choice of \(t,J,M\) is fixed before the rank limit. The rank \(N-1\) in (14) changes the exponent only by \(o(N^2)\).

The scalar coefficient therefore supplies the complete Haar-energy cost of the chosen profile. In (15), the Haar contribution \(-I(\rho_t)\) cancels (20) in the limit. The transverse first-cycle occupations and their factorials give

\[
\boxed{
\liminf_NN^{-2}
\log\left[
\sum_{\substack{\lambda\vdash D_N\\\ell(\lambda)\le N-1}}
\mathcal A_N(a_N)_{\lambda\lambda}
\right]
\ge \mathcal R_{\rm sc}(B),}
\]
\[
\boxed{
\mathcal R_{\rm sc}(B)
=2B\left[1+\log\frac{25}{36B}\right].}
\tag{21}
\]

This is a complete scalar condensation argument. No scalar coefficient is replaced by its boundary value before its remaining charge is filled.

## Actual endpoint exceeds the complete exterior ceiling

Because all entries summed in (14) are nonnegative, the uniform actual-Gram estimate (13) can be multiplied into the whole sum. Thus

\[
\boxed{
\liminf_NN^{-2}\log\mathcal P_N(a_N)
\ge\mathcal R_{\rm sc}(B)-4\sigma_B+4\sigma_B^2.}
\tag{22}
\]

The old fixed parameter condition \(M>10(1+2B)/B\) gives
\[
\mathfrak q>1-\frac{B}{200(1+2B)}.
\]
Since
\[
\sigma_B^2=
\frac{6S_B^3}{2560(1+2B)^2\mathfrak q},
\]
fixed rational bounds prove

\[
\sigma_{544/3375}<3/250,\qquad
\sigma_{1035/21296}<13/5000.
\tag{23}
\]

For transparency, use
\[
S_{544/3375}<2904/6125,\qquad
S_{1035/21296}<23/154.
\]
After substituting the preceding rational lower bound on \(\mathfrak q\), the positive gaps in the two squared comparisons (23) are
\[
\frac{117993182157}{110887689910812500},
\qquad
\frac{25539234997613}{93613109836925000000}.
\]

The logarithm bounds
\[
\log\frac{25}{36(544/3375)}>29/20,\qquad
\log\frac{25}{36(1035/21296)}>53/20
\tag{24}
\]
follow from the rational comparisons
\[
e^{29/20}<43/10<84375/19584,\qquad
e^{53/20}<71/5<26620/1863.
\]
One exact certificate for each exponential is its degree-twenty Taylor sum plus the geometric remainder
\[
\frac{x^{21}/21!}{1-x/22}.
\]
Both rational differences from the displayed upper bounds are positive. This is a fixed algebraic certificate, not a parameter scan.

Equations (22)–(24) prove (7). Their gaps from the inherited complete Gaussian ceilings are, respectively,
\[
\frac{313193}{421875}-\frac{733}{1000}
=\frac{31669}{3375000}>\frac1{200},
\]
\[
\frac{5730154253}{16637500000}-\frac{337}{1000}
=\frac{123316753}{16637500000}>\frac1{200}.
\tag{25}
\]

The exterior coefficients themselves have the complete upper bounds below these two ceilings. Therefore the exact complement (5) has the relative asymptotic (8).

The same conclusion holds at the prescribed window and Gaussian levels. Every fixed sufficiently small original window contains \(a_N\) through all large ranks. The two triangle inequalities give
\[
\left|
\sum_W|\mathcal R_N^{\rm ext}(a)|
-\sum_W\mathcal P_N(a)
\right|
\le\sum_W|e_N(a)|.
\tag{26}
\]
The lower witness (7) and the complete exterior upper bound show that the two window norms have the same lower and upper quadratic rates, with their difference exponentially smaller by more than \(1/200\) after the window shrinks. For the full Gaussian norm, use the corresponding norm triangle inequality; the point witness has Gaussian weight \(e^{-o(N^2)}\), and the exterior bound holds for every fixed \(\gamma\ge4096\). Hence the complete Gaussian rates also agree and the same cancellation gap holds.

The complete Gaussian norms of the endpoint are finite: \(G^\chi_{\lambda\lambda}\le1\) bounds \(\mathcal P_N\) by the positive rank-\((N-1)\) three-bosonic coefficient in (14). Its entire Cauchy value at \(x=u=v=1/4\) is bounded uniformly in rank by the convergent Schur product \(\prod_{m\ge1}(1-3\cdot4^{-m})^{-1}\). Thus \(\mathcal P_N(A,B_2,B_3,0)\le C\,4^{A+B_2+B_3}\) on its whole support. This controls every Gaussian charge tail, not only the target window.

No exact numerical value for the common endpoint/complement rate is asserted. Their sum is the actual exterior, whose signed rate remains unestimated.

## Multiplication structure and exact zero-paired packet

The actual Gram operator has additional exact structure. On
\(\mathcal H_N=L^2_{\rm class}(SU(N))\), let \(T_m\) denote multiplication by \(p_m\). Then
\[
\mathsf Q_N=\sum_{m\ge1}\frac{a_m}{m}T_m^\dagger T_m
\]
converges in operator norm, is nonnegative, and is bounded by \(A_\Lambda N^2\). The actual Gram operator is the spectral multiplier

\[
\boxed{
G_N^\chi=e^{-\mathsf Q_N}
\sum_{K_N^\star<k\le L_N}\frac{\mathsf Q_N^k}{k!}.}
\tag{27}
\]

It commutes with every character multiplier. The neutral weight is inversion-even, so its character matrix is real symmetric; the Hilbert-space and earlier Gram-matrix conventions consequently give the same trace pairing.

For a finite matrix unit,
\[
|s_\lambda\rangle\langle s_\mu|
=|s_\lambda\overline{s_\mu}\rangle\langle1|
-[M_{\overline{s_\mu}},|s_\lambda\rangle\langle1|].
\]
Summing the complete folded coefficient matrix yields

\[
\boxed{
\mathcal A_N(a)=|F_{N,a}\rangle\langle1|-\mathcal K_N(a),
\qquad
F_{N,a}(U)=[X^a]e^{S_N(X,U)},}
\]
\[
\boxed{\operatorname{Tr}(G_N^\chi\mathcal K_N(a))=0.}
\tag{28}
\]

Every term of the finite commutator sum \(\mathcal K_N(a)\) is retained. Equation (28) is an exact global cancellation in the actual pairing, valid before any asymptotic or norm. The remaining rank-one vector is the complete signed physical coefficient function, not its modulus.

A finite character compression does not commute with this multiplication. If \(P\) is a finite character projection,
\[
[PGP,PTP]
=PT(1-P)GP-PG(1-P)TP.
\tag{29}
\]
These two complete excursion terms cannot be discarded. The exact normal form (28) uses the full multiplication operators, so its cancellation has no omitted compression boundary.

## Casimir forcing and the two exact degree endpoints

Let \(C_N\) be the positive \(SU(N)\) quadratic Casimir, with
\[
c_\lambda=N|\lambda|
+\sum_i\lambda_i(\lambda_i-2i+1)-|\lambda|^2/N.
\]
This eigenvalue is invariant under adding a full determinant column. The cut-and-join identity for the full two-variable kernel therefore folds without a missing column term:

\[
\boxed{
[C_N,\mathcal A_N(X)]
=\sum_{m,n\ge1}
(f_{m+n}-f_mf_n)
\left(
T_mT_n\mathcal A_N(X)T_{-(m+n)}
-T_{m+n}\mathcal A_N(X)T_{-m}T_{-n}
\right).}
\tag{30}
\]

This is coefficientwise finite in the original positive physical grading. Write \(f_m=x^m+g_m\). The forcing is
\[
f_{m+n}-f_mf_n
=g_{m+n}-x^m g_n-x^n g_m-g_mg_n.
\]
It has transverse grade at least \(\min(m,n)\ge1\). Thus every nonresonant Casimir matrix element is forced by lower transverse grades, while the equal-Casimir blocks remain. Repeated commutators do not automatically increase that grade at every step.

For a precise endpoint identity, let \(J h(U)=h(U^{-1})\), and first replace \(\mathcal A_N(a)\) by
\[
\mathcal A_N^+(a)=
\tfrac12(\mathcal A_N(a)+J\mathcal A_N(a)J).
\]
This preserves its actual Gram trace and its pointwise diagonal. All dual character labels are included, even when they leave the original character-degree cutoff.

Let \(\mathcal A_N^{\rm res}\) retain every equal-Casimir block of \(\mathcal A_N^+\), and define the finite matrix
\[
\mathcal R_N(a)_{\lambda\mu}
=\begin{cases}
\mathcal A_N^+(a)_{\lambda\mu}/(c_\lambda-c_\mu),
&c_\lambda\ne c_\mu,\\
0,&c_\lambda=c_\mu.
\end{cases}
\]
All nonzero differences in the relevant center-charge blocks are nonzero even integers. Then
\[
\mathcal A_N^+=\mathcal A_N^{\rm res}+[C_N,\mathcal R_N].
\]
The kernel \(\mathcal R_N(U,V)\) is real and antisymmetric after the complete \(J\) symmetrization, so
\[
\mathcal R_N(U,U)=0.
\tag{31}
\]

Write \(\mathscr L_N=-C_N\) for the Haar diffusion generator and \(\Gamma_N\) for its carré du champ. Since \(G_N^\chi=M_{\chi_N}\),
\[
[G_N^\chi,C_N]
=M_{\mathscr L_N\chi_N}
+2\Gamma_N(\chi_N,\cdot).
\]
The zero-order term vanishes in its trace against \(\mathcal R_N\) by (31). With
\[
w_k(q)=e^{-q}q^k/k!,\qquad
\chi_N'(q)=w_{K_N^\star}(q)-w_{L_N}(q),
\]
the exact pairing is

\[
\boxed{
\operatorname{Tr}(G_N^\chi\mathcal A_N(a))
=\operatorname{Tr}(G_N^\chi\mathcal A_N^{\rm res}(a))
+2\int_{SU(N)}
\bigl(w_{K_N^\star}(Q_N)-w_{L_N}(Q_N)\bigr)
\left.
\Gamma_N\bigl(Q_N,\mathcal R_N(\cdot,V)\bigr)(U)
\right|_{V=U}dU.}
\tag{32}
\]

There is no gauge boundary on the compact group, and all spectral degeneracies remain in \(\mathcal A_N^{\rm res}\). Every physical mode is present in \(Q_N\); its derivatives converge because \(a_m\) decays geometrically. Equation (32) is a two-endpoint identity for the actual Gram pairing after full off-diagonal and column resummation.

The endpoint kernel in (32) contains a Casimir resolvent of the physical coefficient matrix. Its pointwise size is not controlled merely by the old endpoint estimate for \(e^{S_N}\). No subgravity bound for these resolvent endpoint terms, and no rate for the resonant trace, is inferred here. The full exterior remains (32) minus the saved complete patch \(b_N^\Omega\), with the earlier whole-torus overlap unchanged.

## Scope

The completed new cancellation is (8), with the original window and full Gaussian extensions (26). It uses the actual neutral Gram weight and the complete scalar coefficient, and its whole signed complement is explicitly retained. It strengthens the preceding norm obstruction into a genuine cancellation statement for the actual folded pairing.

Equations (28), (30), and (32) additionally identify exact multiplication, transverse-grade, and degree-endpoint relations. They do not replace the remaining signed exterior by a norm or omit its Casimir-resonant or gauge-density-boundary contribution.

The original entropy proposition remains unresolved. The lower bounds in (7) concern the named positive canonical endpoint, not the full index or its exterior.
