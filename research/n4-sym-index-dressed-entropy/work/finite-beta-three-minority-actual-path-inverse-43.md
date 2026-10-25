# Actual-path inverse for the adjacent three-minority cell

Date: 2026-10-25. Batch 43. The adjacent primitive \((3,5)\) cell and its complementary \((5,3)\) cell have uniformly bounded acoustic-weighted physical Bloch inverses along the same actual complete-source coarse coupling paths for every sufficiently large stage at which the fixed fractions \(3/8\) and \(5/8\) occur. Their primitive eight-site bounds have the same constant, uniform in the stage and in the original regulators admitted by the coarse-contour construction. The required period-\(4M\) realizations retain all particle directions and inherit bounds with the explicit period factor \(M/2\).

The proof joins the [adjacent endpoint theorem](finite-beta-three-minority-adjacent-endpoint-43.md) to the [complete frequency certificate](finite-beta-three-minority-all-frequency-bloch-42.md), then uses the actual-path estimate from the [outer-color clearance theorem](finite-beta-outer-color-coarse-path-clearance-39.md). No coupling detour, source truncation, regulator replacement, frequency scan, or computation subprocess is used. This analytic deduction supplies the spectral input for these two fractions to the existing [conditional varying-array inverse theorem](finite-beta-actual-weighted-strain-inverse-42.md); it does not reprove that inverse theorem or certify the other primitive color fractions.

## Endpoint input and normalization

Use the primitive dimension \(l=8\), with three minority and five majority roots. In the accessory chart \(A(z)=z^3+z^2+r z+q\), the adjacent branch is labeled at zero coupling by

\[
r_{\mathrm{adj}}(0)=\sqrt2-1,
\qquad
q_{\mathrm{adj}}(0)=(\sqrt2-1)^3.
\tag{1}
\]

The endpoint theorem proves that this branch has a regular, stationary-nondegenerate limit at \(\lambda=1\). Its unique escape branch instead has the zero-coupling label

\[
r_{\mathrm{esc}}(0)=-1-\sqrt2,
\qquad
q_{\mathrm{esc}}(0)=-(1+\sqrt2)^3.
\tag{2}
\]

Thus the adjacent branch is not the escape branch. After fixing common root scale, the implicit-function theorem gives a holomorphic adjacent cell in a neighborhood of \(\lambda=1\), with eight distinct nonzero roots and invertible seven-dimensional stationary optical block. The branch identification in the endpoint theorem matches this local cell to the adjacent holomorphic branch on \(|\lambda|<1\). That identification is used here as a proved input.

Let \(J_\lambda(\theta)\) be the full eight-dimensional physical frozen symbol with its logarithmic Bloch gauge retained. Set

\[
s=\theta(1-\theta),
\qquad
c=\frac{4\pi^2}{64},
\qquad
\det J_\lambda(\theta)=c^8sP(s,\lambda).
\tag{3}
\]

The normalized nonacoustic polynomial \(P\) is monic of degree seven in \(s\). It is the physically normalized quotient \(P_H/\det K\), not the unnormalized coefficient determinant. All eight particle directions remain in (3); only the universal scalar acoustic factor is displayed separately.

At zero frequency the physical kernel is common translation. In the notation of the [kernel-aligned factorization](finite-beta-kernel-aligned-bloch-schur-42.md),

\[
P(0,\lambda)=8\det C_0(\lambda),
\qquad
C_0=-\mathcal B_0|_{\mathbf1^\perp},
\qquad
\mathcal B_\theta=\frac{8^2}{4}M(\theta).
\tag{4}
\]

In particular \(P(0,1)\ne0\) by the endpoint theorem.

## One neighborhood for every frequency

The complete batch-42 norm is

\[
N(s,\lambda^2)=\prod_{\alpha=1}^{7}P_\alpha(s,\lambda),
\]

and its exact certificate gives

\[
N(s,1)\ne0,
\qquad 0<s\le\frac14.
\tag{5}
\]

Passing from (5) to the selected endpoint factor requires more than polynomiality of the complete norm. The [relative-collision and norm-degree theorem](finite-beta-bloch-branch-norm-degree-42.md) proves that every coefficient of every normalized branch factor stays bounded at a finite coupling, including \(\lambda=1\). This remains true for an escaping cell because the normalized Bloch entries depend on bounded relative root quotients. It does not assert bounded physical logarithmic gauges for that escaping branch.

Fix \(s>0\) and approach \(1\) from inside the coupling disk. The adjacent factor has its regular holomorphic limit, while the other six factors remain bounded. If \(P(s,1)\) vanished, their product would tend to zero, contradicting (5). Thus no zero–pole cancellation can hide a zero of the selected factor. Together with (4), this proves

\[
P(s,1)\ne0,
\qquad 0\le s\le\frac14.
\tag{6}
\]

Consequently

\[
m_1=\min_{0\le s\le1/4}|P(s,1)|>0.
\]

Holomorphy of the local cell and compactness of the frequency interval allow one choice \(0<r<1/2\) such that the cell is regular and stationary-nondegenerate on a neighborhood of \(\overline{B(1,2r)}\), and

\[
|P(s,\lambda)|\ge\frac{m_1}{2},
\qquad
|\lambda-1|\le2r,
\qquad
0\le s\le\frac14.
\tag{7}
\]

The same coupling ball works for the complete closed physical frequency interval. In particular, its radius does not shrink as a frequency approaches an acoustic endpoint.

With local logarithms fixed, the finite-symbol formula for \(J_\lambda(\theta)\) is holomorphic in \(\lambda\) and in its continued frequency variable. For \(0<\theta<1\), equation (3) gives

\[
\boxed{
sJ_\lambda(\theta)^{-1}
=\frac{\operatorname{adj}J_\lambda(\theta)}
{c^8P(s,\lambda)}.
}
\tag{8}
\]

The right side extends through \(\theta=0,1\). Equations (6)–(7) also give a joint open neighborhood of \(\{1\}\times[0,1]\) on which this analytic continuation has no denominator zero; only the real interval is needed for the physical symbol. Hence the acoustic-weighted inverse is bounded on the smaller closed coupling ball uniformly over all physical frequencies.

The extension retains the acoustic mode rather than projecting it away. Its two endpoint values are

\[
\left.sJ_\lambda(\theta)^{-1}\right|_{\theta=0,1}
=-\frac{\mathbf1\mathbf1^T}{4\pi^2}.
\tag{9}
\]

Indeed the universal physical acoustic slope is \(-4\pi^2/8\), and the endpoint translation projector is \(\mathbf1\mathbf1^T/8\). The optical contribution vanishes after multiplication by \(s\). Frequency reflection gives the same conclusion at \(\theta=1\).

## Glued coupling domain

Let

\[
\mathcal U=\{|\lambda|<1\}\cup B(1,2r).
\tag{10}
\]

The stationary-cover theorem supplies the adjacent holomorphic cell on the first disk, while the endpoint theorem supplies it on the second. Fixing common scale to agree on their overlap, the two branches coincide there by the endpoint identification and uniqueness of local continuation. The overlap is connected, so the identity theorem gives a single branch on \(\mathcal U\).

This union of overlapping disks is simply connected. Its roots are distinct and nonzero everywhere. They can therefore be labeled holomorphically on \(\mathcal U\), and each labeled root has a holomorphic logarithm. Common logarithmic translation may be fixed by trace centering. The resulting physical Bloch gauges and their inverses are bounded on every compact subset of \(\mathcal U\).

On the first disk, batch 42 and stationary nondegeneracy give \(P(s,\lambda)\ne0\) for \(0\le s\le1/4\). Equation (7) supplies the second disk. Thus (8) gives an acoustic-weighted physical inverse on every compact subset of \(\mathcal U\), including compact sets crossing the unit circle near \(1\).

## Fixed compact set containing the actual path

Retain the complete source and the original regulator \(\delta_N=\beta/N^2\) under the assumptions of the [exact coarse-path construction](finite-beta-outer-color-coarse-path-clearance-39.md). Write its coupling as

\[
\lambda_{M,N}(t)=
\left[
\Sigma_{M,N}(y_{M,N}(t))
-\frac{i}{M\pi}\log\bigl(2\sin\pi y_{M,N}(t)\bigr)
\right]^{-1}.
\tag{11}
\]

The source bound is

\[
|\Sigma_{M,N}-1|\le3K_M,
\qquad
K_M=\frac{100\,400^{-M}}{(1-5\,400^{-M})^2}.
\tag{12}
\]

The path theorem proves, uniformly in the admitted original regulators,

\[
\Re\frac1{\lambda_{M,N}(t)}
>1-\delta_M,
\qquad
\delta_M=\frac1M+3K_M,
\qquad 0<t<1.
\tag{13}
\]

Both endpoint limits of the coupling are zero, and
\(\lambda_{M,N}(1-t)=\lambda_{M,N}(t)\). No expansion of the endpoint logarithm or real-crossing location will be needed.

Put

\[
R=\sqrt{1-\frac{r^2}{2}}<1,
\qquad
\mathcal K=
\overline{B(0,R)}\cup\overline{B(1,r)}
\Subset\mathcal U.
\tag{14}
\]

Since \(\delta_M\to0\), choose a stage threshold \(M_*\) such that
\(\delta_M\le r^2/4\) for every \(M\ge M_*\). For a nonzero coupling value on any such path, set \(a=\Re(1/\lambda)\). The exact identity

\[
|\lambda-1|^2=1-(2a-1)|\lambda|^2
\tag{15}
\]

shows that if \(|\lambda-1|\ge r\), then

\[
\begin{aligned}
|\lambda|^2
&\le\frac{1-r^2}{1-2\delta_M}\\
&\le\frac{1-r^2}{1-r^2/2}
\le1-\frac{r^2}{2}=R^2.
\end{aligned}
\tag{16}
\]

The denominators are positive because \(r<1/2\). If instead \(|\lambda-1|<r\), the coupling lies in the other disk in (14). The zero endpoint values also belong to \(\mathcal K\). Therefore

\[
\boxed{
\lambda_{M,N}([0,1])\subset\mathcal K,
\qquad M\ge M_*,
}
\tag{17}
\]

uniformly over the original regulators covered by the coarse-path estimates.

This fixed compact containment controls more than the exterior excursion alone. Every part away from the endpoint ball lies in one strict compact subdisk, while all exterior coupling values lie in the same regular endpoint neighborhood. The proof applies to the undetoured complete-source path.

## Stage-uniform primitive bound

All root coordinates and logarithmic gauges of the selected branch are bounded on \(\mathcal K\). Define

\[
m_{\mathcal K}
=\min_{\lambda\in\mathcal K,\ 0\le s\le1/4}|P(s,\lambda)|>0,
\qquad
L_{\mathcal K}
=\max_{\lambda\in\mathcal K,\ 0\le\theta\le1}
\|J_\lambda(\theta)\|_2<\infty.
\tag{18}
\]

For an eight-dimensional matrix,
\(\|\operatorname{adj}J\|_2\le\|J\|_2^7\). Equations (8), (17), and (18) give

\[
\boxed{
\sup_{\substack{M\ge M_*\\N\ \mathrm{admitted}\\0\le t\le1\\0<\theta<1}}
\theta(1-\theta)
\left\|J_{8,\lambda_{M,N}(t)}(\theta)^{-1}\right\|_2
\le
C_*:=c^{-8}\frac{L_{\mathcal K}^7}{m_{\mathcal K}}
<\infty.
}
\tag{19}
\]

The constant depends on the fixed primitive adjacent branch and the chosen compact domain, but not on the stage, regulator, or path parameter. The seven-dimensional zero-frequency optical inverse has the finite bound

\[
D_*=
\sup_{\lambda\in\mathcal K}
\left\|
\left(J_{8,\lambda}(0)|_{\mathbf1^\perp}\right)^{-1}
\right\|_2<\infty.
\tag{19a}
\]

These are bounds for the physical symbol; they do not omit the logarithmic gauge or transfer an unweighted coefficient-matrix norm without its changes of basis.

## Complementary fraction on the same path

The inversion and color-exchange argument in the [endpoint theorem](finite-beta-three-minority-adjacent-endpoint-43.md) identifies the complementary adjacent branch without changing the actual coupling path. Root inversion \(w_i\mapsto w_i^{-1}\) sends \(\lambda\mapsto-\lambda\) and transposes the normalized matrix \(\mathcal B_\theta\) at the same frequency. Reflection of the adjacent zero-coupling word is a rotation of that word, so continuation identifies the inverted family with the same adjacent branch at the reversed coupling. Exchanging the two colors reverses the coupling sign again and turns the fraction \(3/8\) into \(5/8\).

Choose the complementary logarithms as the negatives of the original logarithms, with the common translation and particle labeling matched. The physical Bloch gauge is then inverted along with the roots. Consequently, for a fixed particle permutation \(\mathsf P\),

\[
J_{8,\lambda}^{(5,3)}(\theta)
=
\mathsf P
\left(J_{8,\lambda}^{(3,5)}(\theta)\right)^T
\mathsf P^{-1}.
\tag{19b}
\]

Both transpose and unitary permutation preserve the Euclidean operator norm. They also preserve the trace-zero optical restriction at frequency zero. Thus the complementary branch obeys (19) and (19a) on the same actual path with exactly the same constants \(C_*\) and \(D_*\). No separate continuation path or new frequency certificate is needed.

## Required period at the fraction \(3/8\)

The assembly uses

\[
x_p=\frac{p+1/2}{M},
\qquad
L=4M.
\]

For \(M=4q\) with \(q\) odd, the integer

\[
p=\frac{3q-1}{2}
\]

gives \(x_p=3/8\). Its reflected index \(p'=(5q-1)/2=M-1-p\) gives \(x_{p'}=5/8\). The required period is \(L=16q\), with color counts \((6q,10q)\) and \((10q,6q)\), respectively. Choose either exact periodic realization as

\[
\nu=2q=\frac M2
\]

repeats of the corresponding adjacent primitive eight-site cell. This realizes the prescribed counts while retaining all \(L=8\nu\) particle directions. The following estimates apply to both fractions with the same constants.

For real \(0<\Theta<1\), the unitary Fourier transform on the primitive copies gives

\[
J_{8\nu,\lambda}(\Theta)
\simeq_{\mathrm{unitary}}
\bigoplus_{m=0}^{\nu-1}
J_{8,\lambda}\!\left(\frac{\Theta+m}{\nu}\right).
\tag{20}
\]

There is no additional scale factor for these physical symbols. Put

\[
S=\Theta(1-\Theta),
\qquad
s_m=\frac{(\Theta+m)(\nu-m-\Theta)}{\nu^2}.
\]

The numerator \((\Theta+m)(\nu-m-\Theta)\) is concave in \(m\), so its minimum occurs at \(m=0\) or \(m=\nu-1\). Both endpoint values are at least \(\nu S\). Hence

\[
\frac{S}{s_m}\le\nu
\qquad(0\le m<\nu).
\tag{21}
\]

Combining (19)–(21) yields the required full-period estimate

\[
\boxed{
\Theta(1-\Theta)
\left\|J_{4M,\lambda_{M,N}(t)}(\Theta)^{-1}\right\|_2
\le\frac M2\,C_*,
\qquad
M=4q\ge M_*,
\quad q\ \text{odd}.
}
\tag{22}
\]

At \(\Theta=0\), only the \(m=0\) primitive block has a translation kernel. Its optical rank is seven, and each of the other \(\nu-1\) blocks is invertible by the complete frequency theorem. Thus the full zero-frequency rank is

\[
7+8(\nu-1)=4M-1.
\]

The acoustic eigenvalue comes from the first primitive block, so its slope is

\[
\frac1{\nu}\left(-\frac{4\pi^2}{8}\right)
=-\frac{4\pi^2}{4M}
=-\frac{\pi^2}{M}.
\tag{23}
\]

For \(M=4\), this reduces to the doubled sixteen-site statement. At larger stages the full period contains \(M/2\) primitive copies, rather than only two. The primitive bound (19) is stage-uniform; the explicit factor in (22) reflects the longer period's frequency normalization.

The zero-frequency inverse on the full trace-zero subspace also has an explicit bound. The unitary decomposition at \(\Theta=0\) consists of the primitive optical restriction in the \(m=0\) block and the full eight-dimensional blocks \(J_8(m/\nu)\), \(1\le m<\nu\). Only the first block is restricted by the global trace constraint. Since

\[
\frac m\nu\left(1-\frac m\nu\right)
=\frac{m(\nu-m)}{\nu^2}
\ge\frac{\nu-1}{\nu^2},
\]

equations (19) and (19a) give

\[
\boxed{
\left\|
\left(J_{8\nu,\lambda}(0)|_{\mathbf1^\perp}\right)^{-1}
\right\|_2
\le
\max\!\left(D_*,\,C_*\frac{\nu^2}{\nu-1}\right)
\le
\max(D_*,\,2C_*\nu)
=O(M).
}
\tag{24}
\]

Here \(\nu=M/2\ge2\), and the estimate is uniform on the same actual paths and admitted regulators. It controls all \(8\nu-1\) optical directions, including the nonzero primitive frequencies produced by folding.

## Scope

The adjacent endpoint theorem closes the exterior-coupling gap left by batch 42 for the fixed primitive fractions \(3/8\) and \(5/8\). Equations (17)–(24) give the full frozen Bloch condition, its acoustic-weighted inverse, and its zero-frequency optical inverse along the actual complete-source paths for every sufficiently large allowed stage and the original admitted regulators. Reflection retraces the same holomorphic branch and logarithms, so no return mismatch or coupling detour is introduced.

This note supplies the exact-path spectral input for these two fractions to the already established [actual weighted varying-array inverse](finite-beta-actual-weighted-strain-inverse-42.md) and its [conditional all-rank critical-array consequence](finite-beta-conditional-all-rank-critical-array-42.md). It does not itself prove that varying-array inverse. Applying the conditional result to a complete coarse stage still requires the corresponding spectral input for every other required fraction in its finite catalog. Original-cycle incidence and physical-cycle cancellation remain separate from that conditional critical-array construction.
