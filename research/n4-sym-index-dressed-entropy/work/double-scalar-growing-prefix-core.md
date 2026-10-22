# Growing mixed prefix on the signed core

Date: 2026-10-23. The rare-color argument extends to a growing actual mixed-row prefix. At fixed sufficiently small temperature, a prefix of length \(H_N=o(N)\) has a uniform compact-core norm with logarithmic allowance \(O_\beta(N+H_N\log N)\), provided its physical height \(H_N\delta_N\) stays in a fixed small source tube. A scalar radius \(\delta_N=dN^{-b}\) with \(0<a\le b<1\) and \(H_N=\lfloor N^a\rfloor\) then gives a filtered suppression of order \(\exp[-cN^{2-b}]\) for the complete sparse-core part.

This is a growing-rank estimate for the coupled physical current with its genuine endpoints and original source. It is not a bound for the complete closed prefix. The shrinking sparse threshold and the unresolved signed complement are explicit below. In fact, [mixed complement obstruction](double-scalar-mixed-complement-obstruction.md) proves that the zero-deficit physical diffuse total variation already grows like \(\exp[cN^2\log(1/\delta_N)]\). Thus the old absolute-complement estimate cannot close this growing-prefix route at a fixed temperature.

The exact current is [mixed-chamber row current](double-scalar-mixed-chamber-row-current.md), equation (21). The fixed-prefix input and trace bookkeeping are [mixed finite prefix](double-scalar-mixed-prefix-core.md). The signed analytic input is [finite-color compact core](double-scalar-finite-color-compact-core.md), with its complete endpoint matrices and common physical source. The new deduction has not undergone separate review.

## Uniform hypothesis

Fix the physical temperature \(\beta>0\), the compact chemical boxes, the mean-cover geometry, and a source height \(h_*>0\). Choose \(\beta\) within the original signed-core temperature and Gaussian-source reserve. Choose \(h_*\) sufficiently small relative to both the physical source width and the external mean-separation margin. These choices are independent of \(N\), \(H_N\), and the scalar gaps.

Let

\[
2\le H_N=o(N),\qquad
|t|=e^{\delta_N},\qquad |u|=e^{-\varepsilon_N},
\qquad 0<\varepsilon_N\le\delta_N/2,
\]
\[
(H_N+C_0)\delta_N\le h_*\beta.
\tag{1}
\]

Retain the original independent physical coordinates
\((t,u,w,p)\), \(q=tuw/p\), the complete two-scalar regular source, and the original all-\(N\) collective insertion when present. The abelian factor is divided out exactly once before transverse extraction.

Define the guard logarithm

\[
L_N=\log\frac{C H_N}{\varepsilon_N},
\qquad
L_N+\log N=o(N),
\tag{2}
\]

where the constant is large enough that \(L_N\ge1\). The estimate applies in particular to every polynomial choice of \(H_N\), \(\delta_N\), and \(\varepsilon_N^{-1}\) satisfying (1).

Choose a fixed sufficiently small \(\kappa_*>0\), and set

\[
F_N=\left\lfloor
\frac{\kappa_*N}{1+\beta^2L_N}
\right\rfloor.
\tag{3}
\]

The good-mean cover is the original phase-only cover on all physical slots, with its final sparse allowance reduced to \(F_N\). Its grid and interval widths remain fixed. The elementary cover identities require only an upper bound on \(F_N/N\), so this decreasing allowance does not change their interval margins or coefficient normalization. The definition uses the same conservative factor in the initial occupancy threshold and the same reserve for width refinement as [clump decomposition](clump-decomposition.md), equations (4)–(11) and (34)–(39).

## Actual sparse current

For each \(0\le D<H_N\), expand the annular current into its complete physical circle products:

\[
\mathcal T_{N,D}^{t|u,SU}
=\frac{c(t,u)^N}{\mathcal A_1}
\sum_{\mathbf n,\mathbf n^\pm}
\frac{(-1)^{\sum_jn_j^-}}{(N-D)!\prod_jn_j^+!n_j^-!}
\int_{C_0^{N-D}\times
\prod_jC_{j\delta_N+\eta_j}^{n_j^+}
C_{j\delta_N-\eta_j}^{n_j^-}}\Omega_N,
\qquad
\eta_j=\frac{j\varepsilon_N}{8H_N}.
\tag{4}
\]

Here \(N-D\ge n_1\ge\cdots\ge n_{H_N-1}\ge0\), \(\sum_jn_j=D\), and \(n_j^++n_j^-=n_j\). The density is the full original \(N\)-slot density, including every physical scalar wheel.

Apply the good-mean identity to each product in (4), after its whole closed scalar pairing has been transported to these radii. Let \(\mathcal C_{N,D}^{\le F_N}\) be the resulting sum of its actual sparse conditional-core terms, including the central term and every retained endpoint. Let

\[
\mathcal R_{N,D}^{>F_N}
=\mathcal T_{N,D}^{t|u,SU}
-\mathcal C_{N,D}^{\le F_N}.
\tag{5}
\]

This is an exact decomposition. It does not continue the individual restricted terms in \(\mathcal C\) through a scalar wall. The full period in (4) is continued first, and the phase-only cover is applied afterward at the target radius.

All trace and mean factors are those of mixed-prefix-core (4)–(6). In particular, the closed U-period admits a new full physical mean disintegration before its single abelian division. The original-root trace is not reassigned within a hard chart. Every conditional core uses its actual real angular mean and its complete asymmetric interval.

There are at most \(D\) slots outside the original radial color zero. The number of monotone depth profiles is at most the number of compositions of \(D\), hence at most \(2^{D-1}\) for \(D\ge1\). Splitting their annular signs costs at most \(2^D\) before factorials. Thus profile and sign entropy is \(O(D)\); it does not grow like \(N\log H_N\).

## Growing rare-color pencil

After first-layer exposure of \(f\le F_N\) genuine external providers, let \(m\ge N-Cf\) be the retained signed rank. Its color-zero population \(q_0\) satisfies

\[
q_0\ge m-D=N-o(N).
\tag{6}
\]

The shifted light masses are uniformly guarded because every physical radial offset is bounded by \(h_*\beta\). A single pair of clearing polynomials works for the entire bounded offset range. Its expensive row space still has dimension \(d=O(f)\), independent of the number of colors. The common matrix identity is

\[
T_-T_+\mathsf X_c
=\mathsf Y_*+\mathsf E_c+\mathsf D_c,
\tag{7}
\]

where \(\mathsf E_c\) has that common \(d\)-row support and \(\mathsf D_c\) is the true full-rank endpoint correction. The bounds on \(\mathsf D_c\) and on the finite Gaussian remainder are uniform over this compact offset range.

Extract each nonzero occupied color at radius \(N^{-1}\), and the majority color at radius one. There are at most \(2D\) occupied exceptional colors. Therefore

\[
\left|\sum_cz_c\right|\le1+\frac{2D}{N},
\qquad
\left(1+\frac{2D}{N}\right)^m\le e^{2D},
\tag{8}
\]

and the coefficient cost is at most \(N^D\). Exterior powers of the whole pencil give the low-Fourier bound without division by \(\sum_cz_c\). In particular, growing the color list changes the signed low-Fourier allowance only by

\[
D\log N+CD.
\tag{9}
\]

The original field source is still decoupled on all \(N\) physical slots. The common source corner is factored before the color coefficient is taken. Its surviving field coefficient is \(O(f)\), from the expensive rows and actual external or exposed slots, and is not \(O(f+D)\) merely because a retained bulk variable has another radial color.

For high Fourier, retain the endpoint vector zeros of the majority color. If \(s_0\) majority variables are on roofs, their two endpoint populations give total degree at least

\[
K_{q_0-s_0,1},\qquad K_{q,1}=\lceil q^2/2\rceil.
\tag{10}
\]

The roof exponential supplies the missing powers by
\[
K_{q_0,1}-K_{q_0-s_0,1}\le m s_0.
\tag{11}
\]

The exceptional endpoint and roof variables remain in the amplitude. Their contour assignments cost \(e^{CD}\); their cross-pair factors cost at most \(e^{C_\beta ND}\), uniformly in the scalar gaps, because all offsets are in the fixed compact tube and the first layers were exposed before this deformation. Since \(D=o(N)\), this last cost fits the same fixed \(CM^2\) allowance used for the high-Fourier tail. In particular, it does not require an \(H_N\)-dependent cutoff.

Thus the exact compensated Fourier current obeys

\[
\frac{|\widetilde U_{\mathbf m}^{\ell}|}
{|Z_{U,M,b}^{\infty}|}
\le
\exp[mB+mX+CM^2+CD\log N]\,
\left(\frac{CM}{|\ell|}\right)^{K_{m-D,1}},
\qquad |\ell|\ge CM.
\tag{12}
\]

Eventually \(m-D\ge m/2\), so \(K_{m-D,1}\ge m^2/8\). One fixed cutoff \(\Lambda M\) therefore gives a quadratic tail after the original Gaussian-field integration. The factor \(e^{CD\log N}\) is \(e^{o(N^2)}\) under (1)–(2) and is absorbed into that tail. Initial radial Fourier factors are compensated exactly as in the finite-color theorem; all raw real angular characters remain outside.

## Uniform conditional estimate

The physical scalar and source use the exact full-rank identity

\[
\sum_{a<b}(w_a-w_b)^2
=N\sum_{i\in\mathrm{core}}\xi_i^2+NQ-U^2.
\tag{13}
\]

The rare radial colors in the retained core stay in this signed Gaussian operation. They are not each declared external, and they incur no artificial \(ND\) loss in the low-Fourier pressure estimate. The physical formal reference remains
\[
\mathcal M_N=\exp[(N^2-1)\mathcal F(-\delta_N,\varepsilon_N,b_\perp)].
\]

Every genuine external angle has the fixed mean separation. The \(O(Nf/\beta)\) physical allowance is absorbed by the initial compact temperature choice. The actual external radial displacement costs at most \(CNfh_*/\beta\); after reducing \(h_*\), this is absorbed by a fixed part of the same \(Nf/\beta^2\) coercivity. The source-field allowance is \(C(1+\epsilon_\beta f^2)\), as in the original common-source theorem.

The full scalar and inverse-wheel guards on (4) are \(c\varepsilon_N/H_N\) and \(c\varepsilon_N\), respectively. Apply them only to the exposed \(O(f)\)-slot raw block, not to the retained signed core. Combining these guards with (7)–(13) gives the uniform conditional bound

\[
\begin{aligned}
\log\frac{\|\mathcal K_{f,D}\|}{|\mathcal M_N|}
\le{}&
-c_\beta Nf
+C f^2(\beta^{-2}+L_N)
+Cf\log\frac{NH_N}{\beta\varepsilon_N}\\
&+C_\beta N+CD\log N+CD.
\end{aligned}
\tag{14}
\]

Here \(c_\beta\ge c/\beta^2\), after the fixed geometric margins are included. The constants are independent of \(N,D,H_N,\delta_N,\varepsilon_N\) subject to (1). The norm includes the actual raw coordinates and exact conditional endpoint matrices while retaining the large core signed.

Unlike the fixed-prefix notation \(C_{\beta,H,\delta,\varepsilon}N\), (14) displays every growing-prefix dependence. Its uniformity follows from using the same bounded color-offset interval in (7), the shrinking raw guard only in the displayed \(f\)-terms, and the actual coefficient extraction (8)–(9). No scalar-regulator norm is hidden in \(C_\beta\).

By (2), the term linear in \(f\) is \(o(Nf)\). By (3), the quadratic term is absorbed into a fixed fraction of \(c_\beta Nf\). Summing the true cover coefficient mass, its finite mean domains, the depth profiles and annular signs therefore proves

\[
\boxed{
\log\sum_{D<H_N}
|\mathcal C_{N,D}^{\le F_N}|
\le
(N^2-1)P(-\delta_N,\varepsilon_N,b_\perp)
C_\beta N+C H_N\log N.
}
\tag{15}
\]

This is the growing-prefix current estimate. It controls all its sparse conditional pieces with the full physical source and actual endpoints. Its statement does not include \(\mathcal R^{>F_N}\).

## Compatible shrinking radius and filter

Fix dressing slopes \(A_t,A_u>0\), and choose

\[
0<\lambda<\min(1/2,A_t/(2A_u)).
\tag{16}
\]

For any exponents
\[
0<a\le b<1,
\tag{17}
\]
take
\[
H_N=\lfloor N^a\rfloor,\qquad
\delta_N=dN^{-b},\qquad
\varepsilon_N=\lambda dN^{-b},
\tag{18}
\]
where \(d>0\) is fixed and small enough that \((H_N+C_0)\delta_N\le h_*\beta\) for all sufficiently large \(N\). The original inward/outer starting radii of order \(N^{-1}\) and the target radii (18) are joined inside the same fixed-prefix source domain; this is a continuation of each entire closed row term.

The quantitative scales are

\[
L_N=(a+b)\log N+O_{\lambda,d}(1),
\qquad
F_N\asymp_{\beta,\lambda,d}\frac{N}{\log N},
\qquad
\frac{H_N}{F_N}\longrightarrow0.
\tag{19}
\]

Keep the original coefficient filters and transverse extraction. On the dominant chemical boxes, (15) gives the filtered exponent relative to the original onset reference \(\mathcal E_N\)

\[
\begin{aligned}
\log|\mathfrak F_N(\mathcal C_{\mathrm{prefix}})|
-\mathcal E_N
\le{}&
-(A_t-\lambda A_u)dN^{2-b}
+C_\beta d^2N^{2-2b}\\
&+C_\beta N+C N^a\log N.
\end{aligned}
\tag{20}
\]

All three positive terms are \(o(N^{2-b})\). Consequently, for all sufficiently large \(N\),

\[
\boxed{
|\mathfrak F_N(\mathcal C_{\mathrm{prefix}})|
\le
\exp[\mathcal E_N-cN^{2-b}],
\qquad c>0.
}
\tag{21}
\]

For example, \(a=b=1/2\) gives \(H_N\asymp\sqrt N\), a fixed small total source height, scalar guard of order \(N^{-1}\), sparse threshold of order \(N/\log N\), and filtered suppression \(\exp[-cN^{3/2}]\). The selected fixed-order joint signal loses only \(O(N)\) relative to its onset reference, so the sparse prefix (21) is negligible on that comparison scale.

More generally, the same argument works whenever
\[
H_N=o(N),\quad
H_N\delta_N\le h_*\beta,\quad
N^2\delta_N\gg N+H_N\log N,\quad
N^2\delta_N^2=o(N^2\delta_N),
\tag{22}
\]
with polynomially controlled guards. For instance \(H_N=N/(\log N)^p\) and \(\delta_N=d(\log N)^p/N\) satisfy these conditions when \(p>1/2\). This follows from
\[
\frac{H_N\log N}{N^2\delta_N}
=d^{-1}(\log N)^{1-2p}\longrightarrow0.
\]

## Exact remainder and obstruction

The decomposition of the actual mixed coefficient operation has three terms:

\[
\mathfrak F_N(I_N^{\mathrm{mixed}})
=
\mathfrak F_N(\mathcal C_{\mathrm{prefix}})
+
\mathfrak F_N(\mathcal R_{\mathrm{prefix}})
+
\mathfrak F_N(\mathcal T_{D\ge H_N}^{\mathrm{start}}).
\tag{23}
\]

The first two terms come from transporting the entire closed prefix to (18) and only then decomposing it. The second term includes the actual complement of the sparse cover and the chemical region outside the boxes used in (15). The last term stays on the original radii \(c_t/N,c_u/N\), where the full first-wall sum is source-admissible. Its source, normalization, and inward Cauchy determinant are unchanged.

The present work proves (21), not an estimate for the other two terms in (23). The old complement ledger cannot be made uniform here: its \(\beta^2L_N\) allowance diverges at fixed \(\beta\), whereas the geometric exceptional fraction in (3) tends to zero. This failure is substantive, not just a coarse upper-bound artifact. The actual \(D=0\) mixed diffuse total variation in mixed-complement-obstruction (13) satisfies

\[
\log\|\nu_{N,\delta_N}^{(0)}\|_{\mathrm{diffuse}}
\ge
\frac{N^2}{16}\log(1/\delta_N)
-C_{\beta,\alpha}N^2-CN\log(N+1)
\quad (N\in4\mathbb N).
\tag{24}
\]

Thus it cannot be absorbed by an absolute geometric gap at fixed temperature. The scalar filter gain \(N^2\delta_N=o(N^2)\) does not change that conclusion.

A signed estimate for \(\mathcal R_{\mathrm{prefix}}\), or an exact recombination with the tail before taking norms, is therefore necessary. If the all-deficit row estimate (27) of mixed-chamber-row-current were established uniformly, its tail beyond (18) would have exponent \(-\gamma_\beta NH_N+O(N)\), which is also stronger than the selected signal's linear loss. That estimate is not supplied by (15): the growing sparse core remains separate from the diffuse signed cancellation and from the all-deficit row insertion.
