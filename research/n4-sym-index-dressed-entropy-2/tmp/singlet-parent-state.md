# Singlet route checkpoint

This recovery checkpoint is superseded by [singlet-residual-pressure.md](../work/singlet-residual-pressure.md) and its final companions. The pending statuses and working suggestions below are retained only as recovery history.

Tenth exploration batch after commit `f1f8579`. Coordination checkpoint only, not proof evidence. The original problem remains unresolved.

## Current task

Evaluate the smaller completed residual of the original four-charge Gaussian singlet norm at \(\alpha_\star=(1,544/3375,544/3375,0)\), \(S_\star=8\pi\sqrt2/75\). Seek a genuine signed determinant, involution, or degree-generating continuation reducing its rate. Preserve all physical modes, the rank wall, the full SU factor, and rank-before-localization order. Do not replace the signed hook assembly by its disproved absolute majorant. No new cutoff is the main objective.

The parent deliverable is `work/singlet-residual-pressure.md`, not yet written. Existing helpers are working on `work/singlet-fermionic-residual.md` (finite signed fermionic/combinatorial compression) and `work/singlet-degree-continuation.md` (degree-marker growth and continuation). A separate research team owns the periodic Schur/cylindric-process construction; interfaces have been shared to avoid duplication.

## Proved input

* `work/singlet-localized-pressure.md`: finite original carrier, physical grade \(j\le3N^2\), ordinary degree \(N<D\le3N^2/2\), forbidden ordinary Schur length \(\ell(\lambda)>N\), symmetric-group dimension \(f^\lambda>e^{7N^2/15}\), cycle count \(\sum\nu_m>N^2/25\), first-three count \(\nu_1+\nu_2+\nu_3>N^2/200\). Complete error cap \(7/15\) for \(\kappa\ge4096\), gravity gap greater than \(1/150\). Ordinary Schur labels are not Macdonald row labels.
* `work/finite-singlet-asymptotic.md` and `work/singlet-hard-wall.md`: full original Gaussian upper \(U_\kappa=2403/9800+(1088/3375)\log6+3\log^26/(4\kappa)<5/6\) for \(\kappa\ge4096\). At \(b_N=\lfloor(544/3375)N^2\rfloor\), \(D_N=N^2+2b_N\), the entire retained minimal-grade packet has a uniform multinomial sandwich. Its exact coefficient rate is \(S_{\rm id}=(1+2b)\log(1+2b)-2b\log b>22/25\). Its full Gaussian limit \(\Psi_\kappa\) is explicit. The complete lower-ordinary-degree complement on the same physical grade has the same limit and cancels the packet with relative gap greater than \(7/150\). The smaller residual is still unknown.
* `work/singlet-short-resummation.md`: exact finite cross-degree scalar and signed-hook completion. After restoring only already-controlled cycle omissions, define finite branching polynomials \(B^{\rm car}_{N,\eta}(x)\) retaining the forbidden/high-dimension wall. The coefficient target is \(-P_{j\le3n}E[B_\varnothing+(1-x)\sum B_\eta T^{(d)}_{\eta\rho}(x)s_\rho[h]]\), with \(T=\sum_k(-x)^k g(\eta,(d-k,1^k),\rho)\), all physical \(h_m=(f_m-x^m)/(1-x^m)\), \(q=xuv/p\).
* Same note: the global absolute-hook transfer fails even after all scalar degrees and the actual rank wall are completed. On strict physical family \(x=r_N\to1,u=v=t=1/4,p=-t,q=-r_Nt\), the original raw pressure is zero. Positive hook powers complete to a scalar-vacuum mixture with source \(\widetilde g_m=(1-(-r_N)^m)h_m\ge0\), whose exact pressure is \(8\sum_{m\text{ odd}}t^m/[m(1+t^m)^2]>32/25\). The absolute-hook majorant is at least this large. Every source mode and the original SU factor remain. This is not an original localized lower bound.
* Degree marker: replacing \(f_m\) by \(z^mf_m\), with the SU factor unmarked, gives scalar reference \(y=zx\) and residual \(h_m^{(z)}=z^m(1-x^m)h_m/(1-z^mx^m)\). For real \(0\le z\le1\), the Möbius multiplier lies in the disk centered at \(z^m/(1+z^m)\) with that radius. Thus \(|h_m^{(z)}|\le|h_m|\) and \(\operatorname{Re}h_m^{(z)}\le(|h_m|+\operatorname{Re}h_m)/2<31/32\) at \(t\le1/4\). This controls the stable Gaussian precision only, not the finite-rank wall.

## Current observation

The fermionic helper notes that the finite hook matrix is diagonal in cycle type with eigenvalue \(\prod_m(1-x^m)^{\nu_m}/(1-x)\). Merely completing exterior powers therefore does not bound its alignment with the scalar branching vector and original coefficient map. It is exploring a finite coefficient/Koszul compression.

The degree helper has FINALIZED `work/singlet-degree-continuation.md`, read in full by the parent. For the actual marked integral \(I_N(z)=E_{\rm orig}\int\operatorname{PE}[z^mf_m|\operatorname{Tr}U^m|^2]\), with the SU factor unmarked, it proves the full-phase raw cap
\[
C_t(z)=\sum_m\frac{[(1+\Psi(t^m))z^m-1]_+}{m},\qquad0\le z\le1.
\]
The same finite carrier has error at most \(7/15\), uniformly along this real path for \(\kappa\ge4096\). The marked stable gas has raw pressure zero, but its coefficient/Gaussian cap is only \(H\log4+3\log^24/(4\kappa)<7/15\), not zero.

At \(t=1/4\), \(z\le51/80\), the complete raw cap is at most \(137/6000\), and the actual marked Gaussian/carrier gap below gravity exceeds \(467/122880\). There is no endpoint transfer of this smaller cap.

At the independent endpoint torus \(t=2/15\), the exact rational full-mode constant is \(C_*=85656800608/566040864701<19/125\). The complete original/P+Q Gaussian cap is
\[
C_*+(1088/3375)\log(15/2)+3\log^2(15/2)/(4\kappa)
<3314691/4096000<81/100,\qquad\kappa\ge4096.
\]
This is a positive Haar improvement, not a new signed endpoint mechanism. It strengthens the known endpoint P/Q cancellation gap to more than \(7/100\), and proves robust cancellation for every \(z\in[99/100,1]\) with gap greater than \(1/20\). Do not repackage the prior cancellation as a newly solved residual.

The fermionic helper is FINALIZING `work/singlet-fermionic-residual.md`; the file was not present at the last check. Its latest exact finite-wall identity, for a row-wall Hall projection \(P\), \(Q=1-P\), creation/lowering currents \(A,B\), and \(q=\sum_m a_mb_m/m\), is
\[
e^{B_N}e^{A_N}=e^q e^{A_N}e^{B_N}-P e^B Q e^A P.
\]
Thermal intertwining gives a complete trace minus one wall-crossing compression with a final inverse vertex \(e^{-A_{x,N}}\), which prevents positivity. A justified two-pair displacement gives the optimized Gaussian mode budget
\[
B_m=\frac{|h_m|}{|1-x^m|}
+\operatorname{Re}\frac{h_m}{1-\overline{x}^m}.
\]
On the scalar boundary this is \((|g_m|+\operatorname{Re}g_m)/|1-x^m|^2\). A positive shifted real energy \(\operatorname{Re}(f_m-1)>0\) forces \(B_m>1\). Thus this particular finite-wall displacement cannot give an integrable Gaussian bound on the retained unstable set. It is a concrete mechanism limitation, not a new phase-pressure theorem. Read the final companion before using the operator formula.

The cohomological team reports no bounded same-charge pairing from the single \(D_1\) cokernel: its known odd homotopy shifts scalar charge, and contraction before ordinary invariants remains invalid. Its current reflected-quotient/torsion study is separate.

## Parent marker obstruction to write

The parent has derived a NEW exact growth obstruction for the actual degree-marked index. It is not yet written in the final parent note. Use the strict original physical family
\[
x=-r_N,\quad u=v=-t,\quad p=t,\quad q=-r_Nt,
\quad t=1/4,\quad r_N=e^{-1/\log(N+e)}.
\]
The original marker value \(z=1\) has ordinary raw pressure zero by the complete antipodal amplitude theorem. Keep the original SU factor \(E=(1+r_N)e^{-G}\) unmarked; it is positive and bounded above and below uniformly in rank because \(G=\sum_m g_m/m\) has a uniform geometric source bound.

At the ACTUAL marker value \(z=-1\), write \(R=r_N^m\), \(s=t^m\). Then \(z^mf_m=r_N^m+b_{N,m}\), with every \(b_{N,m}\ge0\). For even modes,
\[
h_m=\frac{s(1-R)}{1-Rs},\qquad
b_{N,m}=\frac{s(1-R)^2}{1-Rs}\longrightarrow0.
\]
For odd modes,
\[
h_m=1-\frac{(1+s)^2}{(1-s)(1+Rs)}<0,\qquad
b_{N,m}=-(1+R)h_m\longrightarrow\frac{4s}{1-s}.
\]
The complete positive-source pressure theorem in `work/singlet-short-resummation.md`, Eq. (21), applies with the full geometric envelope. Hence the exact marked pressure is
\[
A_{\rm deg}(t)
=4\sum_{m\text{ odd}}\frac{t^m}{m(1-t^m)}
=2\log\prod_{k\ge1}\frac{1+t^k}{1-t^k}
>4/3\quad(t=1/4).
\]
This is the actual marked index, not an absolute-hook or first-mode substitute. It disproves a subquadratic uniform marker-unit-circle/disk bound, but gives no localized Gaussian lower bound at \(\alpha_\star\) and does not exclude a sector contour avoiding the negative marker.

There is an exact associated stable-product pole. The first original physical letter is
\[
f_1=1-\frac{(1+r_N)(1+t)^2}{(1-t)(1+r_Nt)}
\longrightarrow-\frac{1+3t}{1-t}.
\]
The stable marked product \(E\prod_m(1-z^mf_m)^{-1}\) has a genuine pole at \(z_*=1/f_1\in(-1,0)\) for all sufficiently large ranks, tending to \(-(1-t)/(1+3t)=-3/7\) at \(t=1/4\). The high-mode product converges and \(E\ne0\), so no cancellation removes this pole in the stable product. The finite-rank marked index is holomorphic on a disk of radius greater than one; its rank-wall correction must cancel the stable pole. This is why the positive-real degree precision estimate cannot be promoted to a uniform disk continuation.

The root and cylindric-process teams have received this result. The root asked to record the actual subgravity marker interval, the separate improved endpoint cap, and this concrete obstruction; no further optimization of the same positive radius bound is wanted. Synthesis is waiting for final saved paths and scope.

## Next step

Finish `work/singlet-residual-pressure.md` with the improved complete upper bound, marked initial interval and missing endpoint transfer, the NEW exact negative-marker growth/pole theorem above, and the finite-wall displacement limitation after reading its final companion. Do not claim the smaller residual is below gravity. Perform only artifact link/display/control-character checks. Notify root and synthesis with the exact \(\kappa\ge4096\) range and final paths. Both children should finish without more exploration once their notes are delivered.

Conversation recovery reference: current window is `01a18385-b386-7640-b5c1-1f5c1217484a`; this task is the tenth-batch message from root after the ninth final answer. Relevant message IDs were unavailable during this checkpoint. All required mathematical state is recorded above and in the named files.

## Work boundary

Only this unit and its temporary directory may be modified. Do not read `AGENTS2.md`, edit shared reports, commit, rerun unchanged proofs, or perform numerical scans. The full entry and ninth continuation/current report were reread at the start of this batch. The root task permits the two existing specialists and no grandchildren.
