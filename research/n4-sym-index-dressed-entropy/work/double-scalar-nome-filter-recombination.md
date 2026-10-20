# Nome filter recombination

Date: 2026-10-20. The central and diffuse collective filters can be paired on each actual nome-polar stratum before a norm is taken. Their sum removes the filter and every filter derivative from that stratum, including at higher-order mixed nome poles. This cancels the large filter factors produced by far row alphabets. It leaves an unfiltered physical nome current, whose action and interaction with the other polar contributions still require control.

The filters are the actual polynomials of [collective core filter](double-scalar-collective-core-filter.md). The physical first-nome current is [first nome row](double-scalar-first-nome-row.md). No independent smaller-rank source or modified root trace is introduced.

## Common physical deformation

For the complete \(N\)-slot alphabet \(Z\), write

$$
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2},
\qquad
D_K(q)=\sum_{j=\lceil K\tau\rceil}^{K}
\binom Kj q^j(1-q)^{K-j},
\qquad
C_K(q)=1-D_K(q).
\tag{1}
$$

The exact identity

$$
\boxed{C_K(Q_N(Z))+D_K(Q_N(Z))=1}
\tag{2}
$$

holds on every complex physical alphabet, including a long nome row. No closeness of \(Q_N\) to the central plateau is needed.

Let \(\Omega_N\) denote the unchanged physical meromorphic form, including the full source, balancing parameters, all physical slots, and the original-root Fourier factor. The two filtered forms obey

$$
\Omega_N C_K(Q_N)+\Omega_N D_K(Q_N)=\Omega_N.
\tag{3}
$$

Both filters are polynomials in a holomorphic gauge-invariant statistic. They add no pole divisor. Consequently one may use the same punctured contour homotopy, the same stopping rule, and the same Leray tubes for both terms of (3). Every endpoint, transition face, and intersection current then has a common orientation and physical alphabet.

For each resulting linear current \(\mathcal T\), including a nome-polar current or one of its boundary pieces,

$$
\boxed{
\mathcal T[\Omega_N C_K(Q_N)]
+\mathcal T[\Omega_N D_K(Q_N)]
=\mathcal T[\Omega_N].
}
\tag{4}
$$

This is a stratumwise identity of the actual deformation. It does not require a sum over deficits or an assumed cancellation between unrelated cycles.

If the central and diffuse pieces were previously represented by different deformations, their chains must first be returned to this common homotopy, retaining the connecting faces. Equal filter polynomials alone do not identify differently truncated currents.

## Higher-order nome pole

Near a fixed physical nome wall, take a local normal coordinate

$$
z=1-p^Aq^B t^\ell.
\tag{5}
$$

Suppose an actual grouped local term has order \(h\) and is written

$$
\Omega_N=z^{-h}A(z),
\qquad
A(z)=\sum_{a\ge0}A_a z^a.
\tag{6}
$$

All tangential variables, the inherited form factors and the remaining integration current stay in \(A_a\). The coefficient may be current-valued. This notation assumes that the other local poles have been kept separately or that a specified residue flag has already been chosen.

On the same full physical alphabet, put

$$
C(z)=C_K(Q_N(Z(z)))=\sum_{b\ge0}C_bz^b,
\qquad
D(z)=D_K(Q_N(Z(z)))=\sum_{b\ge0}D_bz^b.
\tag{7}
$$

The exact normalized jets satisfy

$$
C_0+D_0=1,\qquad C_b+D_b=0\quad(b\ge1).
\tag{8}
$$

The coefficient of \(z^{-j}\), \(1\le j\le h\), in the sum of the two filtered principal parts is therefore

$$
\begin{aligned}
\sum_{a+b=h-j}A_aC_b
+\sum_{a+b=h-j}A_aD_b
&=\sum_{a+b=h-j}A_a(C_b+D_b)
\\
&=A_{h-j}.
\end{aligned}
\tag{9}
$$

Thus

$$
\boxed{
\operatorname{PP}_{z=0}[\Omega_N C_K(Q_N)]
+\operatorname{PP}_{z=0}[\Omega_N D_K(Q_N)]
=\operatorname{PP}_{z=0}\Omega_N.
}
\tag{10}
$$

Every derivative of the moving row alphabet and every derivative of the high-degree filter cancels in (9). The identity does not estimate those derivatives separately. In particular, a mixed nome wall with a double pole does not retain a derivative of \(C_K\) after pairing.

The same argument applies to a prescribed multivariable residue flag: for a multi-index \(\gamma\), the normalized filter jets obey \(C_\gamma+D_\gamma=\mathbf1_{\gamma=0}\). One may also differentiate an inherited clipping current, provided both filtered terms use that same current. Because (3) holds before differentiating the chain, its resulting face distributions are paired as well.

## Actual row current

For a simple first-nome row, the scalar principal coefficient contains the full alphabet

$$
Z_{\rm row}
=
\{v,t_0v,\ldots,t_0^{L-1}v\}
\cup Z_{\rm retained},
\qquad
t_0^L=p^{-1}.
\tag{11}
$$

Let \(\mathcal U_L\) denote its exact theta-dressed original-root current, with all \(L\) row slots still counted in \(Q_N\). Its two filtered residues obey the particularly direct identity

$$
\mathcal U_L[C_K(Q_N(Z_{\rm row}))]
+\mathcal U_L[D_K(Q_N(Z_{\rm row}))]
=\mathcal U_L[1].
\tag{12}
$$

The first-nome row theorem supplies the scalar residue and spectator theta factors on the right-hand side. Equation (12) applies without a sparse-external bound for the individual filters. At deeper nome layers, where the row can leave the collective plateau, (9) is the corresponding higher-order statement.

The original marked root remains \(v\). The auxiliary row slots are not inserted into its Fourier trace, and no global shift of the root contour is used. Pairing the filters is an algebraic operation on the same physical current.

## Continuation identity and scope

For a common scalar continuation, split the complete polar current into nome pieces \(\mathcal P_{\rm nome}\) and the other pieces \(\mathcal P_{\rm other}\), retaining their shared intersection prescription. Summing the central and diffuse contour identities gives

$$
\mathcal I_{\rm inner}
=
\mathcal I_{\rm outer}^{C}
+\mathcal I_{\rm outer}^{D}
+\mathcal P_{\rm nome}^{\,1}
+\mathcal P_{\rm other}^{C}
+\mathcal P_{\rm other}^{D}.
\tag{13}
$$

The superscript \(1\) means that the nome pieces have been paired by (4) before estimating. The other pieces may be paired too, but (13) does not require doing so.

Large individual values of \(C_K(Q_N)\) and \(D_K(Q_N)\) on a far alphabet therefore do not constitute a large contribution to the paired nome current. Their cancellation is exact, including the jets needed by higher-order poles. It cannot justify an estimate of the central nome term by itself.

The remaining analytic problem is the unfiltered physical nome current on the right-hand side of (13), together with its original-root pairing, successive-layer and multirow interactions, and possible cancellation with the other scalar polar pieces. Recombination removes the filter-growth obstruction from that problem; it does not establish the required outward action bound or a lower bound for the complete index.
