# The full linear odd-supercurrent coefficient

The localized odd-frame estimate extends from the matter supercurrent to the sum of the matter and ghost supercurrents, in the same normalized linear slice. The additional ingredient is a collective local regularity estimate for the constrained ghost Green kernel. It bounds finite jets on all the separated sampling disks at once, without treating point evaluation as an \(L^2\) operation or assuming that the constrained kernel is holomorphic on those disks.

Adding auxiliary variables for these finite jets enlarges the external ghost Gaussian by only \(O(n)\) directions. Rescaling those variables, while keeping the external oscillator weight unchanged, restores a strict commuting-ghost contraction. Selecting one supercurrent at each chosen disk then costs a fixed factor per disk. Smearing and the already proved Cauchy–Binet estimate preserve an exponential valence bound.

The resulting theorem concerns the complete **linear** coupling to \(G_{\rm m}+G_{\rm gh}\) in the specified canonical free-field normalization. Scalar determinants and puncture conversion remain factored out. It does not construct a finite nonlinear supermoduli slice, its even-modulus shifts, or sewing corrections.

## Fixed frame and current

Choose one sufficiently small intrinsic hyperbolic boundary length \(L\), as allowed by [the ghost boundary contraction](string-ghost-boundary.md). Keep it fixed throughout this note. Let \(n\) be the original puncture number and \(r\leq n\) the odd dimension in one chirality.

Use the disjoint sampling bumps \(\chi_j\), \(1\leq j\leq M\leq C_Ln\), and their dual frame

\[
\widetilde\chi_\alpha=\sum_j\Lambda_{\alpha j}\chi_j,
\qquad
\mathscr LQ=I,
\qquad F=\mathscr L^\dagger,
\qquad Q^\dagger F=I
\tag{1}
\]

from [string odd frame](string-odd-frame.md). The superghost covariance is the one associated with this exact frame:

\[
G_F=G(1-FQ^\dagger),
\qquad DG_F=I-FQ^\dagger,
\qquad G_FD=I.
\tag{2}
\]

The \(bc\) system uses a fixed compatible localized zero-mode saturation and its corresponding reduced kernel. The same arguments apply to that negative-weight complex with \(a=1\). No covariance from a different odd constraint prescription is substituted.

For definiteness, take the conventional ghost supercurrent

\[
G_{\rm gh}=-c\,\partial\beta
-\frac32(\partial c)\beta-2b\gamma,
\tag{3}
\]

as recorded in [Kiritsis's author correction to equation (7.1.8)](https://users.physics.uoc.gr/~kiritsis/string-book/Errata-string-theory-kiritsis.pdf). Fixed normalization or sign changes accompanying another consistent ghost convention change only constants below. Every term contains one fermionic \(bc\) field and one commuting \(\beta\gamma\) field, with at most one derivative.

Define the canonical linear odd coefficient by

\[
\mathcal A_{\rm lin}
=[\theta^1\cdots\theta^r]
\left\langle\mathrm{external}\,
\exp\left(\sum_{\alpha=1}^r\theta^\alpha
\int\widetilde\chi_\alpha
[G_{\rm m}+G_{\rm gh}]\right)\right\rangle_{\rm can}.
\tag{4}
\]

The expectation means the normalized free matter block and the constrained ghost Gaussian, with its scalar determinant and zero-mode measure retained as separate factors. Equation (4) is not a definition of the missing nonlinear finite slice.

## Collective regularity of the localized projector

Fix nested disks around every sampling center,

\[
U_j\Subset V_j\Subset W_j,
\]

with the support of \(\chi_j\) inside \(U_j\). Choose the outer disks disjoint, or of a uniformly bounded overlap after a harmless enlargement. Their radius depends on the fixed \(L\), not on valence. Their normalized holomorphic metric and bundle frames have uniform coefficients.

For every fixed Sobolev order \(s\), the zero-mode inclusion and the localized dual-frame synthesis satisfy

\[
\boxed{
\|Qv\|_{H^s(\cup_jW_j)}
+\|Fv\|_{H^s(\cup_jW_j)}
\leq C_{L,s}\|v\|_{\ell^2}.}
\tag{5}
\]

For \(Q\), apply holomorphic interior estimates on slightly larger disks and sum using bounded overlap; its global \(L^2\) inclusion is isometric. For \(F\), the fixed smooth bumps have disjoint supports and a bounded coefficient synthesis matrix \(\Lambda^\dagger\). Differentiating them a fixed number of times changes the constant, not its dependence on the number of disks. The analogous statement for a core-cutoff \(bc\) frame follows from the same holomorphic estimate and the fixed cutoff derivatives.

This is a collective operator estimate. Bounding each basis zero mode separately and then summing its absolute value would introduce a spurious rank factor. Derivative constants may grow as \(L\) decreases; \(L\) has already been fixed.

## From the Green kernel to separated jets

In a holomorphic bundle frame on \(W_j\), choose cutoffs \(\eta_j,\zeta_j\) equal to one on \(V_j\), supported in \(W_j\), and set

\[
P_j(z,w)=\eta_j(z)\zeta_j(w)
\frac{1}{\pi(z-w)}.
\tag{5a}
\]

The bundle and Dolbeault-source frame factors are understood in this formula; they and their fixed derivatives are uniformly bounded in the chosen charts. Reverse the overall sign if the local ghost OPE convention requires it. Let \(P=\bigoplus_jP_j\), zero between distinct disks. It equals the universal local pole on \(V_j\times V_j\). Since \(\sup_z\int_{W_j}|z-w|^{-1}d^2w\leq C\delta\), and likewise with \(z,w\) interchanged, the fixed-disk Schur estimate and direct-sum support give

\[
\|P\|_{L^2\to L^2}\leq C_L.
\]

Thus the remainder \(R=G_F-P\), restricted to the core regions, has uniformly bounded \(L^2\) operator norm. On smaller product disks its distributional identities are

\[
D_zR(z,w)=-F(z)Q^\dagger(w),
\qquad D_w^{,t}R(z,w)=0.
\tag{6}
\]

The local delta functions have canceled. The remaining parametrix errors are of the explicit form \((\bar\partial\eta_j)(z)\zeta_j(w)/(\pi(z-w))\), or its right-variable counterpart. They vanish when that differentiated variable lies in \(V_j\); on an inner region in the other variable their supports are separated and all required derivatives are bounded. These local annular errors are distinct from the global finite-rank term \(FQ^\dagger\). The right identity is the local form of \(G_FD=I\).

More explicitly, restrict an \(L^2\) test input for \(R^\dagger\) to \(\cup W_j\). Its output in the right variable solves the homogeneous dual Cauchy equation on \(\cup V_j\), because the right delta term has canceled even when the other variable lies in the outer disk. The \(L^2\) bound for \(R\) and a fixed-buffer interior estimate therefore give, on slightly smaller intermediate disks,

\[
R^\dagger:L^2\longrightarrow H^s,
\qquad
R:H^{-s}\longrightarrow L^2,
\tag{7}
\]

with norm \(C_{L,s}\). The second statement is its dual, for distributions supported in those intermediate disks, with output controlled on the larger ones. For an input distribution \(v\in H^{-s}\), equation (5) gives \(\|Q^\dagger v\|\leq C_{L,s}\|v\|_{H^{-s}}\). On the inner output region the equation for \(Rv\) consequently has source \(-FQ^\dagger v\), whose \(H^{t-1}\) norm is bounded by \(C_{L,s,t}\|v\|_{H^{-s}}\). The \(L^2\) bound just obtained and another fixed-buffer interior estimate give

\[
\boxed{
\|R\|_{H^{-s}(\cup V_j)\to H^t(\cup U_j)}
\leq C_{L,s,t}.}
\tag{8}
\]

Use enough nested disks to leave a fixed interior margin at each step. All sums involve disjoint or bounded-overlap regions, so no valence factor enters (7)–(8).

For jets through order \(m\), choose \(s,t>m+1\), the two-dimensional Sobolev threshold for those point jets. At arbitrary points \(z_j\) in the prescribed small supports, the direct-sum point-jet distribution map into \(H^{-s}\) and evaluation map from \(H^t\) both have bounded norm. Hence

\[
\boxed{
\left\|
\bigl[\partial_z^\alpha\partial_w^\beta
R(z_i,z_j)\bigr]_{i,\alpha;j,\beta}
\right\|\leq C_{L,m},
\qquad |\alpha|,|\beta|\leq m.}
\tag{9}
\]

This proves point-jet control only after smoothing the operator in the appropriate negative and positive Sobolev spaces. It is not evaluation of an arbitrary \(L^2\) kernel. Off-diagonal disk entries in (9) are precisely those of the original constrained covariance. Its diagonal entries are locally Cauchy-regularized values.

For the particular current (3), the diagonal values are unnecessary. There is only one \(bc\) field and one \(\beta\gamma\) field at each selected insertion disk, and the two free systems have no cross covariance. Thus no same-disk self contraction contributes to a selected supercurrent monomial. Setting every same-disk covariance block to zero preserves that coefficient. Block-diagonal extraction has norm at most the full matrix norm, so the resulting off-diagonal matrix costs at most twice (9).

## Mixed core and external oscillator blocks

The external Poisson lift \(E_t\) and weighted holomorphic trace \(T_t\) were bounded explicitly in [the boundary note](string-ghost-boundary.md). Their supports are separated from all core sampling disks.

For boundary-input coefficients \(a\), \(u=G_FE_ta\) satisfies

\[
Du=-FQ^\dagger E_ta
\]

on the core disks. The same output interior estimate and (5) bound all required core jets of \(u\), collectively. Conversely, the bounded map \(T_tG_F\) on core \(L^2\) inputs has a right-variable holomorphic adjoint there. Interior regularity and duality extend it to core point-jet distributions. Therefore both mixed blocks obey

\[
\boxed{
\|W_{\rm ext,core}\|
+\|W_{\rm core,ext}\|
\leq C_{L,m,t}.}
\tag{10}
\]

The external oscillator weight remains fixed and positive. The number of core slots is \(O(n)\), since every sampling disk contributes only finitely many field/derivative labels. Equations (9)–(10) therefore also give \(O(n)\) Hilbert–Schmidt squares for every block with a core index.

## A finite-slot Gaussian estimate

Choose an external weight with enough of the already established level margin that the commuting-ghost covariance satisfies

\[
\|S_0\|\leq\kappa<1,
\qquad \|S_0\|_{\rm HS}^2\leq Cn.
\tag{11}
\]

A nonsymmetric \(\beta\gamma\) covariance can equivalently be placed in a symmetric squeeze matrix with its transpose block; this changes only fixed multiplicities in Hilbert–Schmidt bounds.

Adjoin auxiliary variables for the finite core jets. They are source labels for a Wick generating function, not new worldsheet punctures. With the same-disk blocks removed as above, their full bosonic squeeze has the form

\[
S_\varepsilon=
\begin{pmatrix}
S_0&\varepsilon B\\
\varepsilon B^T&\varepsilon^2C
\end{pmatrix},
\qquad \|B\|,\|C\|\leq M_L.
\tag{12}
\]

Only the added variables are scaled. For example, choose

\[
\varepsilon=\frac{1-\kappa}{8\max(1,M_L)}.
\]

Then

\[
\|S_\varepsilon\|\leq\frac{1+\kappa}{2}<1,
\qquad
\|S_\varepsilon\|_{\rm HS}^2\leq C_Ln.
\tag{13}
\]

The second estimate follows from (11) and the \(O(n)\) added rank, not a separate entrywise sum. The positive auxiliary bosonic Gaussian norm is at most \(e^{C_Ln}\). The fermionic \(bc\) Gaussian, enlarged by its corresponding finite jet slots, has the same exponential bound from its Hilbert–Schmidt norm; it does not require a contraction bound.

Coefficient extraction now factors over the insertion disks. A fixed-degree local polynomial costs at most a fixed factor per disk in normalized Fock monomials. There is no factorial involving the total degree over all disks. In the current (3) each chosen term uses precisely one bosonic slot and one fermionic slot, so undoing the scale in (12) costs only \(\varepsilon^{-1}\) per ghost-supercurrent insertion. The three local terms contribute another fixed finite factor.

Consequently, for any chosen set of at most \(r\leq n\) disjoint sampling disks and any positions inside their supports, the external weighted norm of the ghost Wick functional with one \(G_{\rm gh}\) at each selected position is bounded by

\[
\boxed{A_L^n.}
\tag{14}
\]

This avoids applying \(r\) unbounded field operators to one external Fock space with a level-slack parameter shrinking as \(r^{-1}\). The fixed external weight in (11) has not been rescaled.

## Smearing, matter choices, and the same dual frame

Equation (14) is uniform in the insertion positions. Actual smearing is therefore bounded by Minkowski's inequality, with factor

\[
\prod_{j\in I}\|\chi_j\|_{L^1}\leq C_L^{|I|}.
\tag{15}
\]

No holomorphic mean-value formula is used for the ghost current. This is essential because \(G_F\) is inhomogeneous on the support disks.

For \(G_{\rm m}+G_{\rm gh}\), expand the two choices at each selected disk. The matter choices are finite local matter-state insertions on disjoint disks, bounded by the existing matter theorem, uniformly over positions in the smaller supports. The ghost choices are bounded by (14). There are at most \(2^r\) choices before the three ghost terms are expanded, so this still costs only \(A_L^n\).

Finally use exactly the original sampling dual matrix \(\Lambda\). Alternation and Cauchy–Binet give

\[
\bigwedge_{\alpha=1}^r\mathcal G(\widetilde\chi_\alpha)
=\sum_{|I|=r}\det\Lambda_I
\bigwedge_{j\in I}\mathcal G(\chi_j),
\qquad
\sum_{|I|=r}|\det\Lambda_I|\leq e^{C_Ln},
\tag{16}
\]

where \(\mathcal G(\chi)=\int\chi(G_{\rm m}+G_{\rm gh})\). Each term uses one insertion per disjoint support, exactly as required above. The Berezin coefficient already includes the appropriate permutation factorial; none is reintroduced by the slot extraction.

In the normalized free-field convention of (4), there are constants \(A_L,a_L>0\) and a fixed positive external oscillator weight such that

\[
\boxed{
\|\mathcal A_{\rm lin}\|_t
\leq A_L^n
\exp\left[-a_L\alpha'\sum_i|p_i|^2\right]
\quad\text{for real Euclidean momenta}.}
\tag{17}
\]

For two distinguished complex current legs with imaginary parts \(\pm\eta\), the ghost factor is momentum independent. The matter calculation therefore supplies the extension

\[
\boxed{
\|\mathcal A_{\rm lin}\|_t
\leq A_L^n
\exp\left[-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2
+B_Ln\alpha'|\eta|^2\right].}
\tag{18}
\]

The same construction applies independently to both chiral sectors and their normalized conformal-block product, with a changed constant. A coincident left/right contact prescription or a nonlinear even-field shift is not added implicitly to that product.

## What is and is not included

The estimate now includes the entire linear matter-plus-ghost supercurrent in the same localized odd frame as the boundary covariance. It handles the first derivatives of ghost fields by collective elliptic regularity, and the number of insertions by finite-slot Gaussian coefficient extraction. Neither an uncontrolled point evaluation nor a fictitious ghost mean-value identity enters the proof.

The auxiliary jet slots change no scalar determinant and introduce no new actual worldsheet punctures. The canonical nonzero determinant, intrinsic antighost measure, and normalized odd zero-mode Jacobian must be retained as their previously specified factors. Their coherent conversion to sphere-CFT puncture vacua and determinant-line normalization is still a separate problem.

The finite nonlinear supermoduli slice requires even Beltrami shifts, associated stress-tensor/contact terms, and gluing data beyond (4). These terms are not part of this theorem. The result advances the all-valence linear coefficient; it does not establish the complete Type-II top-form, a bounded curved RR background, or the finite-coupling current's off-strip holomorphy.
