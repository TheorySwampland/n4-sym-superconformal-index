# Seventh-batch source record

Date: 2026-10-28. Completed integration of the nine original seventh-batch packages, the added canonical-cycle package, and two large-field auxiliaries, based on commit 638fc95f2c8f93dbe56f77267eae8ccd3781f81b. The unit [entry](../ENTRY.md) was reread in full, together with the [original problem](../input/81-n4-sym-index-dressed-entropy.md), [input authority](../input/README.md), and [sixth source record](sixth-source.md). The old-unit and cache pins remain fa83ee2114784bf15feb4deebdc192b9a7d71d37 and 3849a09b2b61bb6bf30c028093dedc8b27f6e213.

This synthesis applies the Markdown style skill and performs no proof review, numerical rerun, main-report edit, or commit. The new analytic derivations await independent review. A saved draft is not treated as a completed route; the completion ledger below records the distinction.

## Direct scalar-radius freedom

The [Gaussian parent](gaussian-boundary-pressure.md) and [small-charge contour parent](small-charge-contour.md) make explicit a one-sided freedom already present in the original Cauchy formula. Any scalar radius \(r_N=e^{-\delta_N}\to1\) is legal for a new coefficient upper estimate, while the strict transverse radii remain fixed at \(t<1\). The exact bound is

\[
|c_N(a)|\le M_N^{(\delta)}(t)
\exp\{\delta_Na_1+\beta(a_2+a_3+a_4)\},
\qquad \beta=-\log t,
\]

where \(M_N^{(\delta)}\) is the complete signed supremum on that actual four-phase torus. The scalar contribution divided by \(N^2\) vanishes on every fixed intensive window. Consequently

\[
s_\pm(\alpha)\le P_\pm^{(\delta)}(t)
+\beta(\alpha_2+\alpha_3+\alpha_4).
\]

An upper estimate along one infinite rank subsequence can therefore contradict the stipulated liminf equality. This does not discard subsequences from the definition or prove a limit. An all-rank upper estimate controls the limsup.

Choices such as \(\delta_N=N^{-1/2}\) or \(1/\log(N+e)\) are legal here. In the notation \(\delta_N=\tau_N/N^2\), this only requires \(\tau_N=o(N^2)\). The previous [pressure-invariance theorem](giant-small-source-pressure.md) proves a different, two-sided statement in the narrower regime \(\tau_N\to\infty\), \(\tau_N=o(N)\). No equality with the old pressure is asserted for the slower inward radii.

The [sharp gravitational tolerance](scalar-pressure-tolerance.md) is unchanged. Complete signed pressure below \(27/1000\) at \(t=1/4\), or below \(191/62500\) at \(t=2/9\), would suffice at the respective fixed interior charges. Those constants remain conditional allowances until the full complement is bounded.

## Complete row and phase remainder

The final [multirow parent](multirow-signed-pressure.md) and companions [multirow-determinant-pressure.md](multirow-determinant-pressure.md) and [multirow-source-pressure.md](multirow-source-pressure.md) establish an all-degree, all-source estimate for the actual-\(p\) Macdonald expansion. Its exact diagonal source pairing is

\[
a_\lambda
=\frac{\langle F_\lambda,T_VF_\lambda\rangle_{\rm Hall}}
{c_\lambda c'_\lambda},
\qquad
F_\lambda=J_\lambda[X/(1-x);p,x],
\qquad
V_m=(1-p^m)(1-x^m)H_m.
\]

The pairing is bilinear, without complex conjugation. Scalar root denominators cancel jointly with the rank factor into Gaussian multinomials. The remaining positive-\(p\) hook products are uniformly bounded in the unbounded symmetric degree. Only after this cancellation is the complete physical source compared with a positive Schur kernel.

The source comparison uses [Haiman's Macdonald positivity theorem](https://arxiv.org/abs/math/0010246), the \(x=1\) specialization recorded as [Macdonald's equation (3.13)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf#page=21), and nonnegative Kronecker coefficients. Its bosonic and fermionic majorants retain the exterior involution, leaving the odd-mode constant

\[
C_t=
2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{3t^m+4t^{2m}+t^{3m}}{m(1-t^m)^3}.
\]

For any selected family \(\Sigma_N\) with row length \(\ell(\lambda)\le L_N\le N\),

\[
\sum_{\lambda\in\Sigma_N}|d_{N,\lambda}a_\lambda|
\le N!\,\mathfrak A_t^N e^{C_tL_N^2}.
\]

Every symmetric degree and source order is summed. Taking \(L_N=N\) proves absolute convergence of the full finite-rank physical shape series, locally uniformly in the strict chamber. The remaining scalar/reference factors cost \(o(N^2)\) on the stated fixed and pressure-equivalent regulators, and the complete SU singlet exponent has the uniform bound
\[
|G|\le\frac{2(3+t)}{(1-t)^2}[-\log(1-t)].
\]
The full-row majorant \(C_t\) is valid but too large for the gravitational tests.

The elementary complete-series estimates \(C_{2/9}<4\) and \(C_{1/4}<5\) give actual full-phase pressure caps \(1/400\) for \(\ell\le N/40\) at \(2/9\), and \(5/196\) for \(\ell\le N/14\) at \(1/4\). At \(1/4\), the inherited all-mode [Herglotz tube theorem](macdonald-product-resummation.md) also gives complete-index cap \(12/625\) on
\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\}.
\]
The exact current retained on one common torus is
\[
\mathbf1_{\mathcal U^c}(I_N-I_N^{\ell\le\lfloor N/14\rfloor}).
\]
Its discarded current is \(\mathbf1_{\mathcal U}I_N+\mathbf1_{\mathcal U^c}I_N^{\ell\le\lfloor N/14\rfloor}\), with upper pressure at most \(5/196\). This common-current construction controls the overlap; no unrelated coefficient bound is restricted to a phase set.

At \(\alpha_\star=(1,544/3375,544/3375,0)\), \(S_\star=8\pi\sqrt2/75\), the discarded local coefficient rate is below gravity by more than \(73/49000\). The complete four-charge Gaussian correction is \(3\log^2(4)/(4\kappa)\), preserving the strict gap for \(\kappa\ge1024\). This yields exact target-decision equivalence for the retained high-row phase complement, with the original order of limits and added one. Its signed pressure remains unevaluated.

Two final companions delimit the benefit of slower radial damping. [multirow-radial-rank.md](multirow-radial-rank.md) proves an \(O_t(\log N)\) upper logarithmic cost for every exact rank multiplier at \(r_N=e^{-1/\log(N+1)}\), uniformly in all partition degrees and phases. For \(\ell(\lambda)\le\rho N\), fixed \(\rho<1\), the multiplier and inverse tend uniformly to one with error \(e^{-\Theta(N/\log N)}\). Multiplying that error by the available absolute source sum still leaves cap \(C_t\rho^2\), so zero-cost replacement in the signed trace does not follow.

The exact positive comparison in [multirow-radial-comparison.md](multirow-radial-comparison.md) retains both the radial Gaussian multinomial and \(F_\lambda(t,r_N)\). Its complete artificial positive-source recovery has lower pressure at least \(319/343\) at \(t=2/9\) and \(65/54\) at \(t=1/4\), whenever \(\log(1/(1-r_N))=o(N)\). A cosine-density Jensen calculation retains all modes and the recovered SU factor. These floors hold on every infinite rank subsequence and exclude this particular positive alphabet comparison from meeting the small gravitational allowance. They do not lower-bound the physical signed trace, its supremum, or an index coefficient.

## Central Gaussian amplitude and complete annulus

The final [Gaussian parent](gaussian-boundary-pressure.md) integrates [gaussian-fermion-bound.md](gaussian-fermion-bound.md) and [gaussian-connected-resummation.md](gaussian-connected-resummation.md). Its fixed-rank canonical Gaussian representation and full physical SU factor are inherited from [fermion-cluster-pressure.md](fermion-cluster-pressure.md). Coefficient extraction precedes Gaussian averaging, and the infinite mode limit is justified at fixed rank.

Write \(f_m=x^m+(1-x^m)h_m\), \(G=\sum_m(1-x^m)h_m/m\), and use independent standard circular Gaussians \(Z_m\), with the same square root in \(a_m=\sqrt{mh_m}Z_m\), \(b_m=\sqrt{mh_m}\overline Z_m\). At
\[
\delta_N=\frac1{\log(N+e)},\qquad |x|=e^{-\delta_N},\qquad 0<t\le1/4,
\]
the actual contribution of
\[
W_s=\sum_m(e^{sm}+1)\sqrt{|h_m|}|Z_m|
\le\frac{N}{64\log^2(N+e)},\qquad s=\tfrac12\log2,
\]
satisfies
\[
D_N(x)I_N^{\rm cen}
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
+O(e^{-cN/\log(N+e)}).
\]
This is uniform over every physical phase. The leading amplitude is bounded above and away from zero, so this actual central contribution has zero quadratic pressure. The full index may still have a much larger complementary contribution, or cancellation against the center.

The proof retains the complete trace-class boundary commutator, a weighted localization bound, exact triangular conjugation, and a canonical half-level contour. Free scalar extraction costs cancel to \(e^{O(1/\delta_N)}\). The full physical stable Gaussian precision obeys \(\operatorname{Re}(1-h_m)\ge153/800\); this controls the commutator determinant average, not the remaining nonnormal resolvent at macroscopic field size.

The annulus theorem uses the different, unweighted norm
\[
W_0=\sum_m\sqrt{|h_m|/m}\,|Z_m|.
\]
It proves \(\mathcal A=\sum_m|h_m|/m\le8/3\), \(\mu=\mathbb EW_0<3\), and
\[
\log\mathbb Ee^{vW_0}\le v\mu+\mathcal A v^2/4.
\]
The variance convention is derived directly by Rayleigh integration by parts. The complete conditional signed gauge integral has bound \(B_Ne^{3NW_0}\), with \(\log B_N=o(N^2)\). This holds whenever the companion's scalar-product condition holds, in particular for \(\delta_N\ge\tau/N^2\) and for the slow radius above.

The actual outer sector \(W_0\ge10N\) has raw upper rate at most \(-15/2\). The actual inner sector \(W_0\le\epsilon N\) has rate at most \(3\epsilon\). The complete annulus \(\epsilon N<W_0<10N\) therefore obeys
\[
|P_N-P_N^{\rm ann,\epsilon}|\le3\epsilon+o(1).
\]
Both full-phase pressure limits are recovered by taking the rank limit before \(\epsilon\downarrow0\). For a fixed \(\epsilon\), the sharper upper relation is the maximum of the annulus rate and \(3\epsilon\). Thus \(\epsilon=1/200\) at \(1/4\), or \(1/2000\) at \(2/9\), leaves the discarded sector below the respective gravitational allowance. The signed annulus is still uncontrolled.

These Gaussian sectors are not silently intersected with the Macdonald row/phase current or a collision kernel. No such common decomposition has been proved. The full-index antipodal theorem below permits a common phase-current exclusion by subtraction, and the signed-tail auxiliary permits subtraction of the complete central amplitude; neither identifies arbitrary restricted Gaussian sectors.

The final overlap addendum [gaussian-phase-remainder.md](gaussian-phase-remainder.md) proves one genuine simultaneous Gaussian/phase remainder on the same slow torus, at \(t=1/4\). Set \(\epsilon=1/200\), and let
\[
\mathcal C_N=\mathcal U\cup\mathcal V\cup\mathcal A_N,
\quad
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\},
\quad
\mathcal V=\{|\arg x|_{\mathbb T}\le1/200\},
\quad
\mathcal A_N=\{|\arg x-\pi|_{\mathbb T}\le9\delta_N/1600\}.
\]
The complete-index caps on these regions are respectively \(12/625\), \(4/225\), and zero. Together with inner-field cap \(3/200\) and outer-field cap \(-15/2\), the exact retained/error decomposition is
\[
\mathcal R_N=\mathbf1_{\mathcal C_N^c}I_N^{\rm ann},
\qquad
\mathcal E_N=\mathbf1_{\mathcal C_N}I_N
+\mathbf1_{\mathcal C_N^c}(I_N^{\rm in}+I_N^{\rm far}).
\]
It has \(I_N=\mathcal E_N+\mathcal R_N\) pointwise and discarded raw cap \(12/625\). The field event retains its actual phase dependence. This uses full-index estimates on the removed phases and controls the overlap by exact subtraction; it does not transport a restricted Gaussian contour.

At \(\alpha_\star=(1,544/3375,544/3375,0)\), its discarded original coefficient cap is
\[
E_\star=\frac{1088}{3375}\log4+\frac{12}{625},
\qquad S_\star-E_\star>\frac{39}{5000}.
\]
The entire four-charge Gaussian cap adds \(3\log^2(4)/(4\kappa)\); the remaining gap is greater than \(621/320000\) for \(\kappa\ge256\). Square completion includes every charge tail, including negative charges introduced by the phase indicator. Exact threshold identities for both rank limits make the fixed-target equality equivalent to that for \(\mathcal R_N\). No claim that a finite-strength Gaussian pressure equals \(S_\star\) is needed. This result has no Macdonald row restriction and is not identified with the separate high-row remainder.

## Complete antipodal amplitude and common phase current

The final [antipodal parent](quarter-root-signed-amplitude.md) integrates [quarter-root-canonical.md](../tmp/quarter-root-canonical.md) and [quarter-root-gaussian.md](../tmp/quarter-root-gaussian.md). Despite the filenames, the new complete amplitude is at the nontrivial root \(-1\); the generic quarter-root canonical problem remains open.

For fixed \(0<t\le1/4\), \(\delta_N\to0\), \(N\delta_N^2\to\infty\), and
\[
x=-e^{-\delta_N+i\eta},\qquad
|\eta|\le\frac9{1600}\delta_N,
\qquad |u|=|v|=|p|=t,\quad q=xuv/p,
\]
the actual original index satisfies
\[
D_N(x)I_N
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}[1+o(1)]
\]
uniformly over all transverse phases and every integer rank. The leading amplitude is bounded above and away from zero, so the index is eventually nonzero throughout the arc. Its error is
\[
O\!\left(e^{-N\delta_N/16384+C/\delta_N}\right)
+O(e^{-N\delta_N}/\delta_N).
\]
The full raw logarithmic rate, including a lower bound on the signed modulus, tends uniformly to zero. Legal examples are \(\delta_N=1/\log(N+e)\) and \(N^{-1/3}\).

The proof uses the positive scalar reference \(y=-e^{-\delta_N}\) and exact rebasing
\[
f_m=y^m+(1-y^m)k_m,\qquad
k_m=h_m+\frac{x^m-y^m}{1-y^m}(1-h_m).
\]
It keeps all additional scalar modes in \(k_m\). The complete canonical Hall–Littlewood evaluation has an all-field half-variance bound. On the stated arc,
\[
\kappa(k_m)\le63/64,\qquad
|k_m|\le H_tt^m+\frac1{64}e^{-m\delta_N/2}.
\]
The slower tail has total cost \(O(1/\delta_N)\). A complete weighted Gaussian product controls every rare field, while the low-degree coherent approximation has error \(e^{-cN\delta_N}\). The exact return to physical scalar normalization cancels the infinite scalar products and restores \(q=xuv/p\). Thus this is a complete signed amplitude, with no omitted macroscopic Gaussian annulus.

At the common slow radius \(\delta_N=1/\log(N+e)\), the parent also extends the earlier row/flavor-tube estimates directly, without invoking old pressure equality. The row theorem already holds for every strict \(|x|\); the Herglotz remainder is bounded by \(O(\delta_N\log(1/\delta_N))\), with the other normalized scalar costs vanishing. Its tube cap remains \(12/625\).

With \(t=1/4\), \(L_N=\lfloor N/14\rfloor\), and
\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\},
\qquad
\mathcal A_N=\{|\arg x-\pi|_{\mathbb T}\le9\delta_N/1600\},
\]
the final common current is
\[
\mathcal R_N'
=\mathbf1_{\mathcal U^c\cap\mathcal A_N^c}
(I_N-I_N^{\le L_N}).
\]
The discarded current
\[
\mathbf1_{\mathcal U\cup\mathcal A_N}I_N
+\mathbf1_{\mathcal U^c\cap\mathcal A_N^c}I_N^{\le L_N}
\]
has upper pressure at most \(5/196\). The newly removed high-row part is controlled as full index minus the already bounded low-row part on the same torus. This is not a row/Gaussian-field intersection.

At \(\alpha_\star=(1,544/3375,544/3375,0)\), the discarded original local rate is at most \((1088/3375)\log4+5/196\), below gravity by more than \(73/49000\). The slow scalar Gaussian correction \(\delta_N^2/(4\kappa)\) vanishes; the transverse correction remains \(3\log^2(4)/(4\kappa)\). The full four-charge Gaussian gap therefore holds for \(\kappa\ge1024\). The surviving \(\mathcal R_N'\) remains unestimated.

The canonical helper separately gives an exact theta factorization of the vacuum determinant on the half-level contour \(s=x^{-N+1/2}z\). Complex Poisson summation gives full-circle extraction cost
\[
[1+o(1)]\frac{(\delta^2+\vartheta^2)^{1/4}}{\delta^{1/2}}.
\]
This is \(O(N^{1/4})\) at \(\delta_N=N^{-1/2}\) and \(O(\sqrt{\log N})\) at the slow radius. The first choice is an extraction theorem, not an instance of the stronger amplitude hypothesis \(N\delta_N^2\to\infty\). The source-dependent nonnormal correction still remains in the canonical contour before Gaussian averaging.

The Gaussian helper supplies the exact directional tail budget
\[
\mathbb E[e^{Q_h}\mathbf1_{Q_h>RN^2}]
\le64e^{448/439}e^{-RN^2/62},
\qquad Q_h=\sum_m\kappa(h_m)|\xi_m|^2.
\]
It also proves that the available Wiener/singular-value boundary envelope exceeds its Gaussian threshold by a factor greater than nine at a physical confined Schur point, even after a fourth root. The sharp norm criterion is derived using the Gaussian logarithmic-Sobolev/Herbst estimate recorded in [Ledoux, Section 2.3](https://www.numdam.org/item/SPS_1999__33__120_0.pdf). The envelope failure does not imply index deconfinement. Full quarter-root and generic complex-scalar canonical control remain open.

## Nilpotent restriction image

The final [nilpotent parent](nilpotent-collision-pressure.md), [full slice companion](nilpotent-derived-slice.md), and [fibre companion](nilpotent-local-algebra.md) construct actual dg restriction maps from the original invariant complex \(C_N=S_N^{SL_N}\). At a nilpotent scalar \(e_\lambda\),
\[
c_\lambda=\dim\mathfrak{sl}_N^{e_\lambda}
=\sum_j(\lambda'_j)^2-1.
\]
Compensated scalar scaling is an inner gauge conjugation on the invariant domain, so these maps preserve the original four integer charges. The unprojected target retains every other matrix letter and the full nonlinear differential.

For a full Slodowy slice, all scalar normal coordinates have positive integer weights at most \(N\), while a positive-transverse-degree monomial obeys \(a_1\ge-(N-1)D\), \(D=a_2+a_3+a_4\). Thus the polynomial and formal slice have the same finite pieces at fixed original charge. Finite filtrations bound complete cohomology by kernel/cokernel alphabets of \(\operatorname{ad}_{e_\lambda}\); no formality or spectral-sequence collapse is assumed.

For a selected family with \(c_\lambda\le m_N\), the common actual image satisfies
\[
\sum_a\dim(V_N^{\mathcal S})_a r^{a_1}t^{D(a)}
\le2^{N-1}(1-r)^{-m_N}
\exp\{m_NF(tr^{-(N-1)})\},
\quad
F(t)=8\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2}.
\]
If \(m_N=o(N^2/\log N)\), its original local and complete Gaussian rates are zero, including every normal order. The principal nilpotent \(c_\lambda=N-1\) is included. The largest flavor-invariant kernel contained in the common kernel has only the proved polynomial quotient loss \((j+2)^8\), so it has the same zero-rate property.

At the larger fixed-fraction cutoff \(c_\lambda\le N^2/10\), the fibre evaluation image has benchmark local cap
\[
6\log2+\frac{37}{20}<\frac{121}{20}=6.05,
\]
and full Gaussian cap \(121/20+147/(400\kappa)<6.073\) for \(\kappa\ge16\). This fibre theorem does not retain arbitrary normal order at that fixed fraction.

Let \(\mathcal J_N^{(6)}\) denote the sixth-batch collision/normal/high-flavor-depth subspace. The actual seventh remainder
\[
\mathcal J_N^{(7)}
=\mathcal J_N^{(6)}\cap K_N^0
\cap\widetilde K_N^{\mathcal S}
\]
has a quotient injecting into the sum of the three controlled quotients. Its discarded benchmark rate consequently remains below \(6.071\) locally and \(6.082\) for the complete Gaussian at \(\kappa\ge16\). The fixed-fraction fibre kernel need not be flavor invariant; intersecting it after the high-depth condition still preserves membership in that high-depth subspace.

The local target Euler character is also explicit:
\[
\operatorname{sch}H(B_{N,\lambda})
=\operatorname{PE}[A_\lambda+(B_\lambda-A_\lambda)\mathcal C],
\quad
\mathcal C=\frac{(1-u)(1-v)}{(1-p)(1-q)},
\]
with \(B_\lambda-A_\lambda=(x-1)\chi_{\rm adj}^{\rm comp}\). For the principal type, \(A=\sum_{r=1}^{N-1}x^{-r}\), \(B=\sum_{r=2}^Nx^r\). This is the Euler character of the whole unprojected target, not of its image from original cohomology. The equality with a scalar-string local character does not identify global contour terms.

The [Gan–Ginzburg slice theorem](https://arxiv.org/html/math/0105225v3) is used only for its stated elementary slice context, not as an identification of its Hamiltonian reduction with the original gauge quotient. A rank-two example has a varying additive/multiplicative stabilizer, and its formal logarithm has infinitely many terms of the same compensated weight. Global gauge descent and orbit-boundary extension remain open. The new quotient has not been shown nonzero on the previously retained torsion kernel; this uncertainty does not weaken the actual image upper bounds but prevents claiming a strictly smaller nontrivial entropy carrier.

## Exact parity overlap in the retained collision kernel

The final [collision-parity parent](collision-parity-pressure.md) integrates [collision-weight-parity.md](collision-weight-parity.md), [collision-translation-parity.md](collision-translation-parity.md), and [collision-parity-module.md](collision-parity-module.md). Its initial same-charge theorem concerns the sixth-batch \(\mathcal J_N^{\rm high}\), with the fixed benchmark collision/normal cutoffs and fixed positive flavor-depth fraction. The saved compatibility addendum further transfers it through the all-normal nilpotent-slice kernel specified below.

At one sufficiently large fixed ordinary-core center \(\alpha_0=(a_0,a_0,a_0,0)\), the inherited [complete rectangular amplitude](flavor-asymptotic.md) extends uniformly to finitely many determinant offsets. The finite-offset proof obtains opposite signed multiplicities of size at least \(cN^{-9}e^{(N^2-1)S_0}\), where \(S_0=\widehat s_{\rm dress}(\alpha_0)\), inside the same fixed-cut retained space. The quotient dimension estimate lies strictly below \(S_0\) when the center is sufficiently large.

The new algebraic translation theorem makes this an exact same-charge result. Both \(P_+\) and \(P_-\) are injective on every nonvacuum piece of the full relative CE cohomology, by projective raising/lowering triples with positive weights
\[
H_+=a_1+a_2+a_3+2a_4,\qquad
H_-=a_1+a_2+a_3+a_4.
\]
The lowering maps are locally nilpotent. The argument uses the classical complex rather than quantum survival or unitarity. These translations preserve the collision/normal conditions and do not decrease effective flavor depth:
\[
P_+:(\lambda,v)\mapsto(\lambda,v+1),\qquad
P_-:(\lambda,v)\mapsto(\lambda+(1,1,1),v-1).
\]
Finitely many applications of \(P_+P_-\) align the opposite-sign rectangles to one exact label \((k_N+Q)^3\) at \(v=0\).

Thus the even and odd dimensions \(b_N,f_N\) of that same actual rectangular component both satisfy
\[
b_N,f_N\ge cN^{-9}e^{(N^2-1)S_0},
\qquad
b_N+f_N-|b_N-f_N|
\ge2cN^{-9}e^{(N^2-1)S_0}.
\]
This proves exponentially large absolute cancellation at one identical original charge and flavor label in the retained kernel. It proves no gap between the unsigned and signed entropy exponents; all three quantities may still have rate \(S_0\).

The exact same-charge result survives in
\[
\mathcal U_N=\mathcal J_N^{\rm high}\cap\widetilde K_N^{\mathcal S},
\qquad c_\lambda=o(N^2/\log N),
\]
where the nilpotent kernel retains every normal order and is flavor saturated. Its ordinary quotient has \(\exp[o(N^2)]\) dimension on every fixed quadratic prefix. An exact even, charge-graded, flavor-equivariant quotient injection therefore removes at most that amount from each aligned rectangular parity population. Each parity in \(\mathcal U_N\) remains at least \((c/2)N^{-9}e^{(N^2-1)S_0}\). Translations align the old-kernel populations before this dimension comparison; translation invariance of the nilpotent kernel is neither needed nor asserted. The result does not include the separate fixed-fraction fibre kernel \(K_N^0\), so it is not yet a parity theorem for the full \(\mathcal J_N^{(7)}\) defined above.

Macroscopic powers of the same injective translations give an explicit complete signed subspace with rate \(S_0\) at
\[
\alpha_{\rho,\sigma}
=(a_0+\sigma,a_0+\sigma,a_0+\sigma,\rho-\sigma),
\qquad \rho,\sigma\ge0.
\]
These are angular-dressed destinations of the source. The complementary Euler character is uncontrolled, so the transported subspace is not a full-index lower bound at a new density. Inclusion of those translated images in \(\widetilde K_N^{\mathcal S}\) is not asserted. Pure electric scalar dressing is not established.

The module companion gives a separate exact cancellation mechanism before high-depth projection. On \(M=\mathcal J_N\), let
\[
g=\operatorname{Tr}X^2,\quad E=\operatorname{Tr}(X^2Y),\quad
O=\operatorname{Tr}(\Psi_{12}X),\quad
W=\operatorname{Tr}X^4-g^2/N,\quad S=gW.
\]
An odd dg derivation has \(\delta O=g\), \(\delta E=0\), and \(\{\delta,m_O\}=m_g\). An even locally nilpotent dg derivation proves \(E\)-regularity away from \(W=0\). These are deductions from the full generating-field transformations of [Chang–Yin, equations (2.7)–(2.10)](https://arxiv.org/html/1305.6314v2#S2), including positive derivative order.

For \(\overline M=M/\operatorname{Tor}_S M\) and \(K=\ker\delta|_{\overline M}\), the finite-graded subquotient \(EK\oplus OK\) has identically zero signed character and the same local ordinary-dimension rates as \(\overline M\). The remaining finite identity is
\[
\operatorname{sch}M
=\operatorname{sch}\operatorname{Tor}_S M
+\operatorname{sch}(K/EK)
+\operatorname{sch}\bigl(\overline M/(K\oplus OK)\bigr).
\]
The last quotients are supported algebraically by the scalar divisors \(E\) and \(g\). Their signed entropy remains unestimated. Localization proves injectivity only; the displayed characters all use the original finite positive grading. High-depth projection is not assumed to commute with the odd derivation.

The weight companion further records polynomial \(GL(2|3)\) structure, actual column exclusion by a rank-two odd differential, and a representation-ring cancellation of typical hooks after the physical charge quotient. Its primary context is [Hemmer–Kujawa–Nakano](https://arxiv.org/pdf/math/0411390), [Molev](https://arxiv.org/html/1010.0463v2#S2), and [Moens–Van der Jeugt](https://www2.math.ethz.ch/EMIS/journals/JACO/Volume17_3/l66lh57578211177.fulltext.pdf). Occurrence of both particular typical hooks in the retained cohomology is not asserted. Neither those structures nor an assumed Hodge purity replaces the actual parity-overlap theorem or estimates the remaining signed coefficient.

## Completed angular fibre and radial limit

The final [small-charge contour parent](small-charge-contour.md) integrates [the signed angular fibre](../tmp/small-charge-p-fiber.md) and [the radial witness](../tmp/small-charge-radial-witness.md). At each fixed target
\[
\alpha_{2/9}=(1,1035/21296,1035/21296,0),
\qquad
\alpha_{1/4}=(1,544/3375,544/3375,0),
\]
there is an explicit smooth positive gauge density whose original transverse response equals the extracted charges. The physical phases are
\[
c_t=\frac{1-it}{1+it},\quad
x_N=r_Nc_t^2,\quad
u=v=-it,\quad
p_N=\sqrt{r_N}\,itc_t,\quad
p=p_Ne^{i\chi},\quad q=p_Ne^{-i\chi}.
\]
They lie in the complement of the conjugate-electric tube. The result holds for every scalar approach \(r_N\to1\).

Exact \(p\leftrightarrow q\) symmetry fixes the finite-rank saddle at \(\chi=0\). Complete source estimates prove that it is the unique dominant nondegenerate saddle on the full angular circle, uniformly on suitable quantile gauge boxes. The actual signed angular period has relative asymptotic
\[
\mathcal P_N(U)=
\frac{\exp[\sum_m f_m\chi_m(U)/m]}
{\sqrt{2\pi N^2\mathfrak d_N(U)}}[1+O(N^{-2})],
\qquad
\operatorname{Re}\mathfrak d_N\ge c>0.
\]
This gives eventual nonvanishing of the complete fibre, not only its formal saddle action. Every physical mode and the SU subtraction remain.

After angular integration, the gauge total variation has lower rates
\[
E_{2/9}=\frac{805}{17424},
\qquad
E_{1/4}=\frac{5539985177}{39682890675}.
\]
Adding the electric Cauchy weight puts both estimators above the corresponding actual gravitational entropy. Thus arbitrary homologous \(p\)-only contour changes, including gauge-dependent choices and completed crossed residues, cannot close the target if gauge modulus is taken afterward. The statement is not a lower bound on the original index or its coefficients.

Both witnesses have positive definite Hessian in all three transverse logarithmic-radius directions, and their exact charge-residual gradient vanishes. This blocks local radial descent at the witnesses. A finite common-radius move to \(3/4\), however, takes each fixed witness below gravity. That endpoint fact does not control the rest of the phase/gauge domain or an adaptive contour's transitions. Coupled gauge/electric cancellation and finite radial constructions remain possible.

## Complete rational-cycle source cover

The final [rational-cycle parent](rational-jet-pressure.md), [Hardy boundary companion](root-cycle-boundary.md), and [orbital bulk companion](root-cycle-bulk.md) complete the source estimate for a specific rooted cycle expression on the entire scalar circle. They do not bound its original single canonical coefficient.

For \(x=\zeta_de^{-\delta+i\eta}\), the exact relative Hardy-boundary determinant has the natural analytic \(1/d\) root
\[
\mathcal C_d(x;\xi)
=\exp\left[\sum_m b_{d,m}(x)h_m(x)|\xi_m|^2\right],
\qquad
b_{d,m}(x)=1-\frac1d\sum_{j=0}^{d-1}x^{-jm}.
\]
The branch is defined by this quadratic exponential and equals one at zero field. The exact Toeplitz-cycle identity precedes every Gaussian estimate. Negative orbital shifts, resonant covariance, and the full Hankel boundary sum are retained.

Physical accretivity gives
\[
\operatorname{Re}(1-h_m)\ge\kappa(t^m),\qquad
\kappa(t)=\left(\frac{1-t}{1+t}\right)^2(1-8t^2+8t^4)>0
\quad(0<t\le1/4).
\]
On an explicit neighborhood satisfying \(d(\delta+|\eta|)\le\omega_t\), the entire rooted boundary is uniformly in \(L^p\) for some \(p>1\), independent of the denominator. Its exact signed Gaussian value is
\[
\mathbb E\mathcal C_d
=\prod_{m\ge1}(1-b_{d,m}h_m)^{-1}.
\]
At the root, this is the physical product over \(d\nmid m\):
\[
\prod_{d\nmid m}
\frac{(1-p^m)(1-q^m)}{(1-u^m)(1-v^m)},
\qquad q=\zeta_duv/p.
\]
This evaluates the intermediate rooted boundary source, not a physical-index amplitude.

The orbital bulk majorant \(Y_d\) has a complete Gaussian quadratic moment with scale \(B_d\). Dirichlet approximation with
\[
Q=\lceil\delta^{-1/3}\rceil,\qquad
1\le d\le Q,\qquad
|\eta|\le\frac{2\pi}{dQ}
\]
ensures \(d(\delta+|\eta|)=O(\delta^{1/3})\) on the full scalar circle. The completed resonant/nonresonant estimate gives \(\sup B_d^2\le C_t\delta^{1/3}\). Hölder with the uniform boundary \(L^p\) margin then proves, for each fixed \(c\ge0\),
\[
\sup_{\text{all physical phases}}
\mathbb E\bigl[|\mathcal C_{d(\theta)}|e^{cNY_{d(\theta)}}\bigr]
\le K_t e^{K_{t,c}N^2\delta^{1/3}}.
\]
The supremum is outside expectation. In particular, the expression has zero quadratic upper pressure for \(\delta_N=1/\log N\). This closes the arithmetic cover and all-mode source integrability for that expression, including growing denominators. It does not establish a cover for the actual original-index pressure.

The final parent also records larger valid Gaussian comparison targets. With \(a_m=b_{d,m}h_m\) and \(v(z)=(|z|+\operatorname{Re}z)/2\),
\[
|\mathcal C_d|
\le\mathcal C_d^+
:=\exp\!\sum_m[\operatorname{Re}a_m]_+|\xi_m|^2
\le\mathcal M_d
:=\exp\!\sum_m v(a_m)|\xi_m|^2.
\]
The complete physical directional bound in [quarter-root-canonical.md](../tmp/quarter-root-canonical.md), equations (24)–(27), is \(v(h_m)<31/32\), with product budget \(32e^{128/129}\). The uniform root perturbation gives \(v(a_m)\le63/64\), \(\mathbb E\mathcal M_d\le32e^{1+128/129}\), and a uniform \(L^{127/126}\) margin. The all-phase zero source-pressure theorem therefore also holds for \(\mathcal C_d^+e^{cNY_d}\) and \(\mathcal M_de^{cNY_d}\), with the stated fixed \(c\). These enlarged targets avoid demanding negative quadratic decay. The source theorem alone gives no canonical comparison; the separate canonical result below closes the half-variance comparison only at the negative real two-cycle center.

The exact algebraic identity
\[
\prod_{a=0}^{d-1}\det(1+\omega_d^a sK)
=\det[1-(-s)^dK^d]
\]
controls a product of rotated grand determinants. It does not dominate one determinant or its rank-\(N\) coefficient. The actual cycle comparison has a resolvent-weighted boundary factor, absent from the evaluated unweighted relative determinant. The separate canonical-cycle task addresses this precise gap.

An unrooted substitute fails already at the physical quarter-root point \(x=i\), \(u=v=p=t=2/9\), \(q=it\), where \(h_1=(22-14i)/85\). Thus \(4\operatorname{Re}h_1=88/85>1\), and the absolute Gaussian integral of \(\mathcal C_4^4\) diverges, also on nearby regulated points. The original finite-rank canonical Gaussian integral remains convergent; the divergence belongs only to that majorant.

Finally, the exact first marked source coefficient is \((1-x^N)h_1\) before the SU factor and \((x-x^N)h_1\) after it. Its limit differs between \(N\delta_N\to0\), a finite value, and infinity. Exact root-center amplitudes therefore cannot be transferred to the slow inward regime even at first marked degree. This fixed-degree observation is not an interchange with the full source sum.

## Unequal flavor amplitude within the inherited region

The final [unequal-flavor parent](unequal-flavor-signed-asymptotic.md) evaluates complete virtual multiplicities \(m_N((A,k,k),0)\), including all derivative sectors and the original SU subtraction. For every sufficiently large fixed real \(s>1\), set
\[
B=\frac{s^3-s}{2},\qquad a_0=\frac{s^3}{2},\qquad
S_0=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\]
The fixed comparison is \(S_0\) on \((a_0+a,B,B,0)\), \(a\ge0\). At onset, nearest integers \(A_N\) to \((N^2-1)a_0\) and \(k_N\) to \((N^2-1)B\) obey
\[
\max_{q=0,1}|m_N((A_N+q,k_N,k_N),0)|
\asymp_s N^{-5}e^{(N^2-1)S_0}
\]
through every sufficiently large integer rank.

Exact \(x_2\leftrightarrow x_3\) averaging of the Weyl multiplier produces
\[
(1-x_2/x_1)(1-x_3/x_1)
\left[1-\tfrac12(x_3/x_2+x_2/x_3)\right].
\]
Its residual quadratic Gaussian moment is nonzero. The two neighboring first rows avoid conjugate-chart cancellation. The full-source amplitude and complement gap are imported from the pinned old [quantitative-core coefficient theorem](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), with its recorded sufficiently-large-\(s\) range.

On the strictly dressed side \(a>0\), fixed rational maximizing scalar phases give an endpoint lower amplitude \(c_{s,d}N^{-4}e^{((N-d)^2-1)S_0}\). The completed scalar-root filter includes every other root and the polynomial contribution before passing to a coefficient window. Its input is the pinned [scalar-dressed region theorem](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md), with the [endpoint](../../n4-sym-index-dressed-entropy/work/scalar-endpoint-amplitude.md) and [retained-residue](../../n4-sym-index-dressed-entropy/work/scalar-retained-residue.md) interfaces. Fixed-parameter approximation by nearby rational onsets gives the same local multiplicity rate \(S_0\) for every sufficiently large fixed real \(s\), without a rank/root-order interchange.

These are new complete signed representation asymptotics within an inherited original-index equality region. The result does not enlarge that region. In particular \(s=2\), which gives transverse charge \(B=3\), is outside the licensed sufficiently-large-\(s\) hypothesis.

The final [long-row companion](long-row-character-asymptotic.md) proves
\[
\sum_{L\ge0}m_N((k+L,k,k),v)x^L
=\frac{Q_{N;k,v}(x)}{\prod_{j=2}^N(1-x^j)}.
\]
In the stated macroscopic regime, \(Q\) is integral, monic, and has degree \(N(2k+v)\). The unique eventual quasipolynomial begins exactly at
\[
L=N(2k+v)-\frac{N(N+1)}2+2.
\]
The preceding discrepancy is \((-1)^{N-1}\). The proof retains the six-term physical Weyl difference and its dominant-row correction, using the pinned [scalar degree theorem](../../n4-sym-index-dressed-entropy/work/scalar-degree.md) and the harmonic character formula of [Hesselink](https://pure.rug.nl/ws/portalfiles/portal/3431452/1980MathAnnHesselink.pdf#page=2). The onset is cubic when \(k,v\) are macroscopic. Its top subcubic-width defect strip has zero quadratic rate, so this rules out exact early stabilization without ruling out approximate entropy behavior at quadratic row excess.

The final [Toeplitz-minor companion](unequal-flavor-determinant.md) gives another exact representation. For \(\lambda=(r+s,s,0)+c(1,1,1)\) and \(d_{\rm fl}=\min(c,c+v)\ge0\), its complete winding sum is restricted to
\[
-s-\min\!\left(d_{\rm fl},\left\lfloor\frac{r+d_{\rm fl}}2\right\rfloor\right)
\le k\le d_{\rm fl}.
\]
When \(r\ge d_{\rm fl}\), this is \(-s-d_{\rm fl}\le k\le d_{\rm fl}\), independent of further first-row growth. The finite character identity of [Bump–Diaconis](https://sites.math.washington.edu/~billey/classes/symmetric.functions/bump.diaconis.pdf#page=10) is used, not a fixed-symbol asymptotic.

At the central gauge point \(U=I_N\), with strict physical \(p=q=1/4\), a complete symbol-entry saddle differs from every fixed pole-jet truncation by an exponential rate gap at least \(2\log(10/9)\). That point has Haar measure zero. The entry is neither a gauge-integrated minor nor a completed physical winding sum, so it supplies no original coefficient lower or upper rate.

## Modular residual and completed contact sum

The final [modular parent](modular-signed-pressure.md) combines [modular-kernel-bound.md](modular-kernel-bound.md) and [modular-contour-transfer.md](modular-contour-transfer.md). The exact transformation is [Felder–Varchenko, Theorem 4.1](https://arxiv.org/pdf/math/9907061v2), with the conventions also compared to [Brünner–Regalado–Spiridonov](https://arxiv.org/abs/1611.03831v2). No Cardy approximation is used.

After the full numerator/vector cancellation and exact Cartan normalization,
\[
I_N=e^{-\pi i(N^2-1)\mathcal K}\mathfrak J_N,
\qquad
\mathcal K=\frac{\Delta_1\Delta_2\Delta_3}{\tau\sigma}.
\]
The contour companion's convention differs by the explicit factor \(e^{-\pi i(N-1)Q(0)}\), displayed in the parent. The anomaly is independent of the complex gauge difference, so the identity also holds on the actual deformed original cycles.

On \(x_N=e^{-\kappa/N^2}\), \(u=v=it\), \(p=t\), \(q=-x_Nt\), with \(t=2/9\) or \(1/4\), integer electric lift changes \((\ell,-\ell)\) keep the physical fugacities and all dual nomes fixed. Nevertheless the transformed signed integral and its represented-cycle total variation have ordinary logarithmic rates
\[
(16\ell^2-1)C(\beta),\qquad
C(\beta)=\frac{\pi^4}{4\beta(\beta^2+\pi^2)}>1,\qquad\beta=-\log t.
\]
Thus a remainder with the same small nomes can decay at rate \(-C\) or grow at \(15C\). The anomaly cancels that rate in the physical index. A negative ordinary logarithmic rate is not negative added-one pressure.

The parent additionally evaluates a complete family of actual deformed cycles. Moving \(k\) gauge circles to radius \(c=\sqrt t\), keeping the other \(N-k\) at one, gives
\[
\frac{I_N^{(k,c)}}{I_N^{\rm sc}(x_N)}
=x_N^{-k(N-k)}
\frac{{N\brack k}_{x_N}}{\binom Nk}[1+O(N^{-1})]
=e^{\kappa k(N-k)/(2N^2)}+O(N^{-1}).
\]
The error is uniform in \(0\le k\le N\) and every transverse phase. The first formula follows from the exact two-block scalar constant term and a complete regular-source relative estimate. The redundant common gauge circle has integral one and adds no U(1) theory.

With inward orientation the complete scalar-contact sum is
\[
I_N-I_N^{(k,c)}
=I_N^{\rm sc}(x_N)
\left[1-e^{\kappa k(N-k)/(2N^2)}+O(N^{-1})\right].
\]
For \(k/N\to\lambda\in(0,1)\), the leading coefficient is nonzero. The first-step helper also bounds the entire first contact family absolutely by \(O(N^{-1})\) relative to the original scalar amplitude. The parent evaluates the higher-contact signed sum, not the sum of absolute values of every expanded contact. Exact modular multiplication transfers the displayed lift-dependent rates to the completed residual cycles and contact difference.

These are actual cycle calculations near the positive scalar root, not a replacement by independent dual unit tori. The transformed variables follow correlated spirals or radial paths, with exact endpoint transition factors.

The parent also records an independent gauge-modulus obstruction at \(x_N=r_N(3+4i)/5\), \(u=v=it\), \(p=t\), \(q=-x_Nt\). For every \(r_N\to1\), the full original gauge total variation has lower rate \(253/7462>1/30\) at \(2/9\), or \(35/654>1/20\) at \(1/4\). Every mode is retained in a Jensen trial-density calculation. This concerns an upper estimator, not \(|I_N|\), and is weaker in scope than the separately completed angular-fibre obstruction.

The cited residue literature is retained at its explicit boundary: [Goldstein et al.](https://arxiv.org/html/2011.06605v4#S2.SS2) does not complete the needed fixed-radius primed pole domain and mixed-sign classes; [Van Leuven–Mathieson–Roy](https://arxiv.org/html/2511.10732v2#S3.SS3) does not prove the all-rank subsequent integrations; and the modular block scope in [2210.17551v3](https://arxiv.org/abs/2210.17551v3) does not supply the missing SU(N) family theorem. The parent records these source distinctions; this synthesis does not independently review them. Full nontrivial-phase residual control, cycle exchange, and complete coefficient entropy remain open.

## Actual canonical comparison and two physical obstructions

The final saved [canonical-cycle parent](canonical-cycle-comparison.md) integrates [canonical-cycle-physical.md](canonical-cycle-physical.md) and [canonical-cycle-exterior.md](canonical-cycle-exterior.md). It tests the actual single normalized coefficient
\[
F_N(x;\xi)
=\frac{[s^N]\det[1+sD_xT(e^{V_\xi})]}
{x^{N(N-1)/2}/(x;x)_N},
\qquad
D_N(x)I_N=e^{-G}\mathbb EF_N.
\]
The symmetric physical field has covariance \(g_m=(1-x^m)h_m\). All source couplings and the SU normalization remain. Choosing one nonzero auxiliary field is a point of the complete field space, not a physical source truncation.

The raw rooted-boundary comparison fails at \(x=-r_N\), \(u=v=-2/9\), \(p=2/9\), \(q=-2r_N/9\), with \(r_N=e^{-1/\log(N+e)}\). Here \(h_1\to-4/7\). The actual canonical coefficient at a real first field is a bounded-support characteristic function under a positive scalar probability measure. A Poisson–Jensen bound proves the existence of fields in the retained macroscopic annulus with
\[
\liminf_N\frac1{N^2}\log
\frac{|F_N|}
{|\mathcal C_2|e^{cNY_2}}
\ge\frac{32}7-\frac{8\pi}7\sqrt{\frac87}>\frac7{10}
\]
for every fixed \(c\). This excludes a uniform deterministic \(e^{o(N^2)}\) fieldwise comparison even after the complete linear orbital-bulk cost.

Clipping the negative real quadratic coefficients is also insufficient. At the physical Schur family
\[
x=-r_N,\quad u=p=t,\quad
v=t[-r_Nt+i\sqrt{1-r_N^2t^2}],\quad q=-r_Nv,
\]
the first source is \(h_1=iH_N\), \(H_N>0\). A sector Poisson bound for the complete canonical moment transform, combined with an original-contour positive event, produces a field with \(0.7N<W_0<10N\) and canonical logarithmic rate at least
\[
\gamma_0-o(1),\qquad
\gamma_0=
4\cos(1/2)-\log(4\pi)
-\frac{\sqrt2}{3\pi}-\frac{16\sqrt2}{14\pi}
=0.3147868148\ldots>0.
\]
Both \(|\mathcal C_2|\) and \(\mathcal C_2^+\) equal one there, while \(Y_2=O(\delta_NN)\). Thus the clipped fieldwise comparison fails at quadratic scale as well.

The strict violations persist on open analytic-field neighborhoods at each rank, excluding a deterministic almost-sure repair. Their Gaussian probabilities are not bounded from below at speed \(N^2\). These are not obstructions to a comparison after the full signed Gaussian average and do not establish positive index pressure. The half-variance factor \(\mathcal M_d\) has a positive quadratic allowance in the second example and is not disproved.

The same exterior proof establishes an actual all-mode, all-field canonical inequality at the antipodal scalar:
\[
|F_N(-r;\xi)|
\le(1+r)\exp\left[\sum_m
\frac{|h_m|+\operatorname{Re}h_m}{2}|\xi_m|^2\right].
\]
It uses the positive scalar measure and the exact Hall–Littlewood rank-operator bound \(0\le C_N(-r)\le(1+r)I\) from [extensive-trace.md](extensive-trace.md). The real linear field is a coherent norm; its infinite-rank norm gives precisely the half-variance exponent. The established physical product budget \(32e^{128/129}\) controls every Gaussian field and tail, so the full antipodal-slice added-one pressure is zero at the slow legal regulator.

The final two-cycle addendum also matches the precise completed source object:
\[
|F_N(-r;\xi)|
\le(1+r)\mathcal M_2(-r;\xi)e^{NY_2},
\]
with the same original-circle bulk \(Y_2\) and boundary half-variance \(\mathcal M_2\) as the phase-cover theorem. Its proof places the full even resonant field in the orbital norm and applies the coherent estimate to odd modes, whose multiplier \(b_{2,m}(-r)=(1+r^{-m})/2\ge1\). Thus the specified canonical-to-cycle transfer is closed at this negative real center, with no field cutoff or omitted resonant mode.

The helper also gives an actual narrow angular bound by comparison to that positive measure: on \(|\eta|\le a\delta_N\), \(a\le1/128\), its raw upper pressure is at most \(a^2/2\), and on \(|\eta|=o(\delta_N)\) it is zero. The complete antipodal-arc theorem recorded above is stronger and includes a nonzero relative amplitude. A saved quarter-root negative-\(h_1\) test has only a fixed-rank large-field asymptotic, nonuniform at field size \(N\); its inward completed allowance is \(O(\delta_N^2)\), not identically zero. It is recorded as exploratory and proves no counterexample to the enlarged envelope. No generic complex-scalar canonical comparison or higher-root conclusion is inferred from antipodal positivity.

## Favorable-source contraction and its limit

The final auxiliary [large-field-fermion-bound.md](large-field-fermion-bound.md) proves an exact arbitrary-field inequality when every active \(h_m\le0\) is real. Then \(B=-A^*\), and
\[
C=e^{-B}e^{-A}e^Be^A
=(e^{-A^*}e^A)^*(e^{-A^*}e^A),\qquad 0<C\le I.
\]
The contraction follows by compressing a unimodular Toeplitz symbol. It retains the negative source sign.

A genuine contraction \(T\) in the full one-particle kernel \(L_xT\) would give the normalized canonical bound \(e^{\pi^2/(4\delta)}\), subquadratic at the slow radius. The actual kernel is \(L_xe^BC\), and \(e^B\) cannot be discarded. The auxiliary gives both a finite-dimensional algebraic counterexample to that inference and an exact correlated one-mode canonical-rank-one coefficient
\[
(1-x)[\kappa]\Xi
=I_0(2R\sqrt{-1+ir}),\qquad x=ir,\quad a=b=iR.
\]
Its modulus grows exponentially linearly in \(R\), despite \(C\le I\). The series and fixed-ray asymptotic are identified with [DLMF 10.25.2](https://dlmf.nist.gov/10.25.E2) and [10.40.1](https://dlmf.nist.gov/10.40.E1).

This excludes a field-independent contraction transfer. It neither controls nor disproves a large-\(N\) quadratic Gaussian budget for the actual physical annulus. No full pressure conclusion is integrated from this auxiliary.

## Signed outer field and occupation-current bound

The final auxiliary [large-field-signed-trace.md](large-field-signed-trace.md) concerns the exact original-cycle complement \(I_N^{\rm out}=I_N-I_N^{\rm cen}\), where the center uses the weighted field cutoff \(W_s\), not the annulus norm \(W_0\).

The inherited complete source-arc bound gives zero pressure for this entire signed complement on every shrinking unit-root arc at the slow radius. Its fixed-arc caps are \(243/85750\) at \(t=2/9\), \(|\arg x|\le1/1000\), and \(4/225\) at \(t=1/4\), \(|\arg x|\le1/200\). These lie below the corresponding small-charge allowances. They are transferred full-index phase estimates, not a new full-index phase cover.

On the new antipodal arc, subtracting its complete stable amplitude from the all-phase central stable amplitude gives
\[
D_N(x)I_N^{\rm out}
=O(e^{-cN/\log(N+e)}).
\]
The same estimate holds for \(I_N^{\rm out}\), since scalar normalization has only \(O(\log N)\) logarithmic cost. The two complete amplitudes justify subtraction without identifying their different auxiliary-field organizations. This evaluates the signed integral of the entire original Gaussian complement. It does not bound its absolute Gaussian mass or an arbitrary smaller subannulus, whose components may cancel.

The independent finite-occupation calculation proves, for analytic raising current \(\mathsf A_N(a)\) on the \(N\)-fermion space,
\[
0\le[\mathsf A_N(a)^*,\mathsf A_N(a)]\le Q(a)I,
\qquad
\|\mathsf A_N(a)^*\psi\|^2
\le R(a)\langle\psi,\mathcal E_N\psi\rangle,
\]
\[
Q(a)=\sum_m|a_m|^2/m,\qquad
R(a)=\sum_m|a_m|^2/m^2.
\]
The bound is independent of rank and valid at arbitrary field amplitude. Hardy Hankel positivity, the fermionic occupation constraint, and the exact lowering current give the complete estimates, including their polarized commutator form.

For the physical Hermitian current, \(Q(a)=\sum_m\kappa(h_m)|Z_m|^2\), so the established directional Gaussian budget is retained. It has not been transferred to the ordered nonreal thermal trace. A positive Gibbs form estimate instead costs \(R(a)/\varepsilon\), \(\varepsilon<\delta_N\), whose Gaussian average diverges at a legal real confined point as \(\delta_N\to0\). This rejects that particular energy completion, not the actual ordered trace. The macroscopic annulus outside the controlled phase regions remains unbounded by this auxiliary.

## Completion ledger

All nine original parent packages, the added canonical-cycle package, and both large-field auxiliaries are final and integrated at their saved scope. The final radial-comparison, Gaussian/phase-overlap, row/antipodal-overlap, nilpotent/parity-compatibility, and exact two-cycle addenda are included. No unpublished progress or nonuniform exploratory quarter-root calculation is promoted to a result here.

The two synthesis files received artifact-only checks of local links, display delimiters, control characters, and whitespace. No proof or numerical result was rerun, no shared main report was edited, and no commit was made by this synthesis.

The universal entropy proposition and finite benchmark remain unresolved. The previously evaluated complete benchmark cap is still below \(8.133312\), while the fixed target is \(S_*=\pi\sqrt{15}/2\). No completed package above evaluates the full signed complement below the small-charge allowance or obtains a new benchmark lower rate.
