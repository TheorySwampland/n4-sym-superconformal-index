# Outer folded seam and marked population completion

Date: 2026-10-22. Enlarging the folded core to its full interval does not identify the two outer strip faces. The internal seam at physical angle zero cancels exactly between the two binary charts. The remaining faces at angles \(\pm\gamma\) attach to the next core-cap population with opposite incidence. Their source multipliers and fusion marks must remain.

There is an explicit rank reduction for the surviving outer fusion face. For a fixed outlier mark, its complete full-core integral is a radial integral of a full-strip source with one charge-two insertion:

$$
\boxed{
\mathcal E_N^{\rm out}
=(N-1)r_{\delta_N}
\int_{e^{\beta/2+3i\gamma}}^{t/p}
\mathscr Z_{N-2}^{[2]}(z)\frac{dz}{2\pi iz},
\qquad
V_t(x)=W(x)W(x/t).
}
\tag{1}
$$

The original \(N\)-dependent regulator, full gamma kernel, fugacity normalization, and ordered fusion mark are retained. The right side is not an ordinary index at rank \(N-1\). Below, a marked Ward relation reduces its spectator rank further. No bound or nonvanishing assertion for this enlarged-core integral is made. These deductions await independent review.

## Physical parameter cells

Fix the actual \(N\), \(\delta_N=\beta/N^2\), and the admissible steepness \(C_N=\exp[(N-1)\log^2N]\). Let \(F_C\) be the full shortest-path map from the angle torus to the legal coupled physical cycle. Its dependence on every angle is retained; it is not replaced by a product map on a cap cell.

Write the positively oriented angle circle as

$$
T=J+D,\qquad
J=[-\gamma,\gamma],\qquad D=[\gamma,9\gamma],
\qquad
\partial D=-\partial J.
\tag{2}
$$

The strip image is \(\Gamma:p\to1\to p^{-1}\). Fold it using \(\xi\in[-\gamma,0]\), \(q=-\xi/\gamma\), \(w=p^q\), and the two charts

$$
\theta=\xi+\eta\gamma,\qquad \eta=0,1.
\tag{3}
$$

Their common boundary \((q,\eta)=(0,0)\) and \((1,1)\) has the same physical angle \(\theta=0\). The full coupled map takes the same value there, including when another particle moves through a contact. The two parameter-boundary orientations are opposite, so these internal faces cancel as currents, without a source multiplier or midpoint assumption.

The uncanceled boundaries are \((q,\eta)=(0,1)\), at \(\theta=\gamma\), and \((1,0)\), at \(\theta=-\gamma=9\gamma\). They are the outgoing and incoming ends of \(\Gamma\). They are also the incoming and outgoing ends of \(D\). Thus their cancellation requires the next cap cell.

Partitioning the folded cube into ordered \(q\)-cells does not change this conclusion. Adjacent internal ordering faces cancel with the permutation of their particle labels and marks. On an ordered chamber, only its smallest-coordinate face \(q=0\) and largest-coordinate face \(q=1\) are outer faces. Weyl permutation carries their labels; it does not identify their physical endpoints.

## The exact source defect

For this calculation only, consider the naive product source before contact completion, with core labels \(1,\ldots,K\), \(K=N-1\), and outlier \(z_o\). Put

$$
\lambda_j=
\frac{A_j^{\rm core}}{R(z_o/w_j)},\qquad
A_j^{\rm core}=\prod_{k\ne j}R(w_j/w_k),\qquad
A_o=\prod_jR(z_o/w_j).
\tag{4}
$$

The binary sum is exactly

$$
\mathscr S_K(\mathbf w;z_o)
=\mathcal W_N(\mathbf w,z_o)
\prod_{j=1}^K(1+\lambda_j^{-1}).
\tag{5}
$$

All multipliers are elliptic in every core coordinate. Hence

$$
\mathscr S_K(w_1,\ldots,pw_j,\ldots;z_o)
=\lambda_j\,\mathscr S_K(\mathbf w;z_o).
\tag{6}
$$

At the common reference \(w_j=1\), the two actual outer endpoint sources differ by

$$
\boxed{
\mathcal W_N(1,\widehat{\mathbf w},z_o)
(\lambda_j^{-1}-\lambda_j)
\prod_{k\ne j}(1+\lambda_k^{-1}).
}
\tag{7}
$$

This is also \((1-\lambda_j)\mathscr S_K\). It is generally nonzero. On the outlier Bethe divisor \(A_o=1\),

$$
\prod_{j=1}^K\lambda_j=A_o^{-1}=1,
\tag{8}
$$

but (8) does not make any individual \(\lambda_j\) equal to one or make the sum of (7) vanish. At a simple outlier Bethe pole, transport of its residue multiplies its full source by \(\lambda_j(z_\alpha)\). At a confluent pole the corresponding weighted residue must be taken before separating terms.

The physical contact current is not itself given by (5) on a cap. Equation (7) identifies the precise source defect of a proposed naive folded-period identification; it is not used to omit the contact transgression.

## Complete marked outer trace

Use the finite-\(C\) completed fiber current of [ordered core-cell gluing](finite-beta-ordered-core-cell-gluing.md). A core path has the exact decomposition

$$
\Gamma_j=\gamma_j+L_j+R_j^+-R_j^-.
\tag{9}
$$

Here \(\gamma_j\) is its naive path, \(R_j^\pm\) are the radial endpoint connectors with their displayed orientations, and \(L_j\) is the closed residual loop. Retain the full tensor expansion of (9). A nonzero loop residue carries one scalar fusion mark \((o\mid i)\), with higher root \(o\) and child \(i\). A doubled-flavor loop has no residue in this fiber. Two scalar loop marks at the same outlier vanish through the vector zero between their two coincident children.

Thus the complete boundary transgression contains every nonempty radial endpoint set \(S\), followed by either no scalar mark or one scalar mark \(i\notin S\). Its integrand is the original full source or its indicated residue; all untouched coordinates remain on their specified paths. An average over sequential prism orders assigns a corner term equally to its \(|S|\) normal faces. This is a symmetric allocation of the same current, not a deletion of multi-contact terms.

Denote this complete lower current by \(\mathfrak b_{\rm full}\). The fusion transport adds the lower current \(\mathfrak e\) of the exact source-cancellation identity. On an outer normal face \(j\), every term of \(\mathfrak b_{\rm full}\) contains \(R_j\). At \(q_j=1\), both left endpoint connectors of that coordinate vanish: the unlifted endpoint has only right-outlier motion and the other lift is at angle zero. Therefore

$$
\operatorname{tr}_{q_j=1}\mathfrak b_{\rm full}=0,
\qquad
\operatorname{tr}_{q_j=1}\mathfrak e=0.
\tag{10}
$$

At \(q_j=0\), only its \(\eta_j=1\) endpoint can move. The complete trace \(\mathcal B_{o\mid j}^{\rm out}\) retains both left scalar and left doubled-flavor radial terms, every other radial endpoint mark, and every permitted single fusion mark. In particular, the isolated-contact two-insertion formula is only the one-radial-mark part of this trace.

Consequently the outer trace after internal-cell gluing has the form

$$
\boxed{
\int_{\partial\mathcal Q_*}
(\mathfrak b_{\rm full}-\mathfrak e)
=\sum_{j=1}^K\int_{\mathcal Q_{\widehat j,*}}
\left(\mathcal B_{o\mid j}^{\rm out}
-\mathcal E_{o\mid j}^{\rm out}\right),
\qquad
\mathcal Q_*=[-\gamma,0]^K.
}
\tag{11}
$$

The spectator measures and marks are inherited from their ordered physical tensor factors. This statement retains the multi-contact collars. The small-box estimate on the old connector does not by itself bound the enlarged \(\mathfrak b_{\rm full}\): a corner can have many radial marks.

## The full outer fusion source

Unlike the general radial tensor term, the fusion trace has a closed expression. For \(S\) equal to the spectators other than the outlier and the contacted child, retain

$$
A_k^S=\prod_{\ell\in S,\ \ell\ne k}R(w_k/w_\ell),
\qquad
\Psi_S(z)=\mathcal W_S
\prod_{k\in S}V_t(z/w_k)
\left[1+\frac{Q_t(z/w_k)}{A_k^S}\right],
\tag{12}
$$

where

$$
V_t(x)=W(x)W(x/t),\qquad
Q_t(x)=R(x)R(x/t),\qquad V_t(px)=Q_t(x)V_t(x).
\tag{13}
$$

At \(q_j=0\), the two endpoints of the fusion primitive are

$$
z_-=z_D(3\gamma)=e^{\beta/2+3i\gamma},
\qquad z_+=t/p,
\tag{14}
$$

so

$$
\mathcal E_{o\mid j}^{\rm out}
=r_{\delta_N}\int_{z_-}^{z_+}\Psi_S(z)\frac{dz}{2\pi iz}.
\tag{15}
$$

The radial orientation is outward. Equation (15) has no contact-steepness parameter.

The hole factors in (12) can be removed from the notation by exact unfolding, not by replacing them by midpoint values. Define

$$
\mathscr Z_m^{[2]}(z)=
\int_{\Gamma^m}
\left[\prod_{a<b}W(w_a/w_b)\right]
\left[\prod_{a=1}^mV_t(z/w_a)\right]
\prod_{a=1}^m\frac{dw_a}{2\pi iw_a},
\qquad \mathscr Z_0^{[2]}=1.
\tag{16}
$$

Shifting a spectator by \(p^{-1}\) multiplies its ordinary core source by \((A_k^S)^{-1}\) and its fused interaction by \(Q_t(z/w_k)\). Summing its two positively oriented strip lifts gives exactly the bracket in (12). Integrating all folded spectator coordinates therefore gives (16), with \(m=K-1\). The \(K\) possible child labels are equal after their source and orientation are permuted together. This proves (1).

If instead the core is integrated once on an ordered chamber with its \(1/K!\) convention, the factor \(K\) in (1) converts to \(1/(K-1)!\) for the spectator integral. The original physical \(N!\) and all original fugacity factors must still be retained. The regulator in every \(W,V_t,Q_t,r_{\delta_N}\) remains \(\delta_N\), not a regulator recomputed at the reduced number of integration variables.

The radial product in (16) is regular on its entire domain. The higher root has phase \(3\gamma\), the child phase \(\gamma\), and a spectator runs through \([-\gamma,\gamma]\). The only possible scalar incidence in the radial range is \(z=t/p\), \(w=p^{-1}\). There \(W(z/w)\) has a simple pole and \(W(z/(tw))\) has a double vector zero, so their product has a removable zero. The possible doubled-flavor phase at spectator angle zero has the wrong radial height; all descendants are outside the height range. Spectator collisions produce vector zeros and no poles. Thus (16) is an ordinary full-strip insertion, without a hidden spectator-pole prescription.

For a simple calibration, \(N=2\) has no spectators and

$$
\mathcal E_2^{\rm out}
=\frac{r_{\delta_2}}{2\pi i}\left(\frac\beta2-\delta_2\right)\ne0.
\tag{17}
$$

An outer fusion face therefore does not vanish merely because the folded interval has been completed.

## Degree-four multiplier and a marked rank step

Write the balanced flavor as \(t=a^2\), \(v=p/a\). The divisor of \(R\) is
\(2[a]+[a^{-2}]-2[a^{-1}]-[a^2]\). Cancellation in the product (13) gives

$$
\boxed{
(Q_t)=[a^{-2}]+2[a^3]+[1]
-2[a^{-1}]-[a^2]-[a^4].
}
\tag{18}
$$

It is a degree-four elliptic multiplier at the actual regulator. This is the complete fused multiplier, not a scalar-only interaction.

Define the source with one additional fixed unit mark \(c\) by

$$
\mathscr Z_{m-1}^{[2;1]}(z;c)=
\int_{\Gamma^{m-1}}
\mathcal W_{m-1}(\mathbf w)
\prod_a V_t(z/w_a)W(c/w_a)
\prod_a\frac{dw_a}{2\pi iw_a}.
\tag{19}
$$

Homogeneity of the full source under common dilation implies
\(D_z\mathcal W^{[2]}=-\sum_aD_{w_a}\mathcal W^{[2]}\).
Integration by parts on the oriented strip gives the exact rank step

$$
\boxed{
D_z\mathscr Z_m^{[2]}(z)
=-\frac m{2\pi i}
\left[
V_t(pz)\mathscr Z_{m-1}^{[2;1]}(z;p^{-1})
-V_t(z/p)\mathscr Z_{m-1}^{[2;1]}(z;p)
\right].
}
\tag{20}
$$

Both fixed marks and their endpoint signs remain. Equivalently, the difference inside (20) is \(V_t(z)\) times the integral with external weight \(V_t(z/w)W(1/w)\) and insertion

$$
Q_t(z)\prod_aR(w_a)
-Q_t(z)^{-1}\prod_aR(w_a)^{-1}.
\tag{21}
$$

This is the charged version of the outer defect (7). Equations (1), (16), and (20) give a full-population conditional reduction to ordinary strip integrals with explicit marks. The external weight \(V_t\) fits [the weighted strip moment representation](finite-beta-full-strip-fresnel-endpoint.md), but the pure unweighted moment estimate cannot be applied to it without its own bound.

## Exact cap-population recursion

There is also a current identity that retains every contact regardless of its source size. Define

$$
\mathcal S_r=
\sum_{|B|=r}(F_C)_*
\left(D^B\times J^{B^c}\right),\qquad 0\le r\le N,
\tag{22}
$$

with coordinates in their fixed label order. Thus \(\mathcal S_r\) has exactly \(r\) cap angles. Let \(\mathcal A_r\) be the sum of its strip endpoint faces: for each \(B\), each \(j\notin B\) supplies \(\partial J_j\) with the tensor-boundary sign \((-1)^{j-1}\). Put \(\mathcal A_{-1}=\mathcal A_N=0\). Since \(\partial D=-\partial J\),

$$
\boxed{
\partial\mathcal S_r=\mathcal A_r-\mathcal A_{r-1},
\qquad
\partial\sum_{r=0}^m\mathcal S_r=\mathcal A_m.
}
\tag{23}
$$

This is an identity of the actual pushed-forward coupled currents. The next cap population cancels the preceding outer seam with the same source and particle marks. No quasiperiodic identification of the two complex endpoints is used.

For completeness, sum all currents with \(m\) specified free angle marks:

$$
\mathcal U_m=
\sum_{|M|=m}(F_C)_*(T^M\times J^{M^c}).
$$

Every cap set of size \(r\) is contained in \(\binom{N-r}{m-r}\) free-mark sets. Hence

$$
\boxed{
\mathcal U_m=\sum_{r=0}^m
\binom{N-r}{m-r}\mathcal S_r,
\qquad
\mathcal U_1=N\mathcal S_0+\mathcal S_1.
}
\tag{24}
$$

In particular, if \(P_N^{(1)}\) is the full-core current with one fixed free outlier mark, permutation symmetry gives the exact integral relation

$$
\boxed{
I_N=N\,P_N^{(1)}
-(N-1)I_N^{\rm all\ strip}
+\sum_{r=2}^N I_N^{(r\ {\rm cap})}.
}
\tag{25}
$$

The original common normalization is included uniformly. The subtraction in (25) removes the \(N\)-fold overcount of the all-strip population. It does not bound the populations with two or more cap angles.

These identities determine the outer completion. Internal collision or activation walls cannot remove the genuine outer term (1); source quasiperiodicity cannot identify its endpoints; and freeing one marked angle does not yet fill the entire physical cycle. What remains is an explicit mixed-charge strip problem and the next cap-population current, rather than an unspecified outer-face cancellation.
