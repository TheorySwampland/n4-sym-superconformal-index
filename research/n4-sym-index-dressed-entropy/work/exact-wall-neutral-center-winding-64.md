# Exact-wall neutral-center winding

Batch 64. Baseline: `74733d0`.

After the [independent-anchor projection](exact-wall-independent-anchor-projection-63.md), every seeded neutral component can be removed exactly by its own center integration. It contributes a scalar pairing of its marked internal charge with integer divisor windings of the remaining nonneutral components. A zero pairing kills the entire projected path, even when other components are nonneutral. This is an exact mixed-sector selection rule; it does not estimate the remaining charged center integral.

## Internal degree

Keep one complete projected path and its inherited internal cycles. A component \(A\) of mass \(n_A\), occupation \(\nu_A\), and charge square \(q_A^2=\nu_A^{\mathsf T}V\nu_A\) has homogeneous physical factor

\[
 H_A(t)=\prod_{i<j}(t_i-t_j)^{v(g_i/g_j)},
 \qquad
 \deg H_A=\frac{q_A^2}{2}-n_A.
 \tag{1}
\]

Its \((n_A-1)\)-variable internal residue selects exactly Taylor degree

\[
 d_A=1-\frac{q_A^2}{2}
 \tag{2}
\]

from the complete holomorphic regular factor and external insertion. Thus \(q_A^2>2\) makes that projected path zero. All center circles remain separated from physical divisors, so external factors are indeed holomorphic in these internal offsets. Formula (2) is a necessary degree condition, not a bound on the size of a surviving residue.

Suppose now \(V\nu_A=0\). The exact neutral local identity from [the block matching calculation](exact-wall-neutral-block-matching-62.md) is

\[
 F_A=a_AH_A[1+O(t_A^2)],\qquad
 \operatorname{Res}_{\gamma_A}[F_A f\,dt_A]
 =a_A\sum_i\ell_{Ai}\partial_{t_{Ai}}f(0).
 \tag{3}
\]

Here the internal root offset and its \(\ell\) are zero. Define \(\lambda_{A,g}=\sum_{i:g_i=g}\ell_{Ai}\), and retain the nonzero neutral orbit constant

\[
 \prod_{g\in G}W(z/g)^{\nu_{A,g}}=K_A.
 \tag{4}
\]

## Center integral

Assume \(A\) is seeded, so its center \(s_A\) is integrated on its actual circle \(D_A\). Write every remaining particle as \(z_{Bj}=s_Bg_{Bj}e^{t_{Bj}}\), including the fixed-root component with \(s_B=1\). Let \(r_A,r_B\) be the corresponding center radii.

For these separated radii define the integer matrix

\[
 (\Omega_{AB})_{gh}
 =\oint_{|u|=r_A/r_B}
 D\log W(ug/h)\frac{du}{2\pi iu},
 \qquad D=z\partial_z.
 \tag{5}
\]

It is the winding number of the nonzero meromorphic function \(W(ug/h)\) along the indicated circle. No logarithm branch is chosen. All entries are constant under changes of center phases and sufficiently small internal offsets. Actual period shifts leave them unchanged because \(D\log W\) is exactly \(R\)-periodic. The finite torsion group and the separated fractional radial chambers give only finitely many such integer matrices, with a bound independent of rank.

Both sides of \(\Omega_{AB}\) annihilate \(\ker V\): differentiate the neutral orbit identity (4), integrate it, and use inversion symmetry for the other side. The identity extends to the whole kernel by linearity, as in the block matching calculation. Consequently

\[
 \sigma_A
 :=\sum_{B\ne A}\lambda_A^{\mathsf T}\Omega_{AB}\nu_B
 =\sum_{\substack{B\ne A\\V\nu_B\ne0}}
 \lambda_A^{\mathsf T}\Omega_{AB}\nu_B
 \tag{6}
\]

depends only on the nonneutral charge classes in \(\mathbb C^{200}/\ker V\), with their actual radial chambers. It is also unchanged by \(\lambda_A\mapsto\lambda_A-c\nu_A\), the change induced by a different internal root.

Let \(M\) be the number of particles outside \(A\), and let \(F_{A,\mathrm{rest}}\) be their complete cross product with \(A\). The exact removal identity is

\[
 \boxed{
 \oint_{D_A}
 \operatorname{Res}_{\gamma_A}
 [F_A F_{A,\mathrm{rest}}\,dt_A]
 \frac{ds_A}{2\pi is_A}
 =a_AK_A^M\sigma_A.
 }
 \tag{7}
\]

To prove it, collapse only \(t_A\). Equation (4) makes the entire cross product equal to \(K_A^M\), independently of every remaining offset. Its one surviving internal derivative from (3) is

\[
 a_AK_A^M
 \sum_{i\in A}\ell_{Ai}\sum_{j\notin A}
 D\log W(s_Ag_{Ai}/z_j).
 \tag{8}
\]

The center integral of each summand is precisely the corresponding entry of (5). Its constancy in all remaining offsets proves (7) as an identity of holomorphic germs, before any remaining internal residue is taken. Therefore every positive derivative of this integrated insertion is zero. The separated circles justify commuting this operation with the inherited residues and other center integrations. All high-order physical poles inside \(A\) have already been retained by (3).

## Selection and limit

Equation (7) removes each seeded neutral component without generating an analytic insertion on the remaining components. Its contribution is zero whenever \(\sigma_A=0\). Several seeded neutral components may be removed successively: they do not enter one another's sums in (6), and the cross constants are retained once, using \(K_A^{n_B}=K_B^{n_A}\). In particular, a forest with no nonneutral component and at least one seeded component vanishes immediately. The single neutral root component has zero unmarked internal residue separately.

The scalar satisfies

\[
 |\sigma_A|\le C\,M_{\mathrm{ch}}\sum_i|\ell_{Ai}|,
 \tag{9}
\]

where \(M_{\mathrm{ch}}\) is the total mass of nonneutral components and \(C\) bounds the fixed winding matrices. This incurs no extra transverse Taylor degree. The inherited projection coefficient, local scalar \(a_A\), and all physical orbit constants remain unchanged.

A neutral component containing the fixed physical root has no center integration, so (7) does not remove it. More generally, \(\sigma_A\) is not asserted to vanish for arbitrary nonneutral charge data. The all-singleton seeded forest still carries the full physical period, and neither (2) nor (7) controls that charged integral. These are the finite endpoints of the calculation; no rank computation or additional contour representation is used.
