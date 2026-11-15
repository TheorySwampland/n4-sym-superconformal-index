# NS metric ghost contact from the BRST Ward identity

The metric insertion has a concrete ghost contact that cancels its nonzero matter coupling to the NS null descendants. In the product TT representative, the contact is $+kS_{as}/7$ in each of the twenty mixed AdS/sphere tests and $-k\operatorname{tr}_A S/7$ in the relative-trace test. These values follow from the full off-shell BRST seeds, the calculated matter insertion and an exactly vanishing background-source Ward matrix element.

This closes these specific three-point constraint tests. It does not reconstruct every component of the second-order string field or supply a physical mass.

## Ward matrix element

Let $W_h$ be the quadratic TT NSNS background, $|S\rangle$ a physical first-massive symmetric tensor on the tested chirality, and $\Lambda$ one of the gauge seeds in [ns-brst-ghost-seed.md](ns-brst-ghost-seed.md). The other chirality is held as the compatible physical spectator. The exact cubic BRST identity relates

\[
\{Q_B\Lambda,W_h,S\}
\quad\hbox{to}\quad
-\{\Lambda,Q_BW_h,S\},
\tag{1}
\]

since the ket is BRST closed. All terms use the same off-shell local-coordinate and picture-changing prescription. No assumption that the metric background is BRST closed is made: its nonzero $Q_BW_h$ is retained on the right side.

For this TT background, the positive matter supercurrent constraints vanish and $Q_BW_h$ has the $c_0+\widetilde c_0$ mass-shell structure, with coefficient $L_0h\propto\Box h$. The latter is a **constant** tensor proportional to $J_{\rm prod}$; it has no remaining $X$ dependence.

The right side of (1) vanishes in the tests below. On the tested chirality the gauge seed has $\phi$ charge $-2$, while the other two vertices each have charge $-1$. The one PCO must therefore contribute its $e^{2\phi}$ ghost term, which contains no matter supercurrent or spatial $\partial X$. The massive tensor ket contains one spatial $\partial X^a$. Neither the mixed seed nor the relative-trace seed supplies a spatial derivative; the latter's $L_{-1}e^{ipX}$ derivative is timelike at rest. The constant background source and timelike momentum exponentials also provide no contraction partner. Thus

\[
\boxed{\{\Lambda,Q_BW_h,S\}=0.}
\tag{2}
\]

This is a ghost-charge and Wick-contraction statement about the actual constant background source, not its omission from the Ward identity.

## Mixed matter contribution

For $a\in\{1,\ldots,4\}$ and $s\in\{5,\ldots,9\}$ use the unit-coefficient null matter state

\[
N_{as}=\psi_{-1/2}^0\psi_{-1/2}^a\psi_{-1/2}^s
-\frac1{a^0}\left(\alpha_{-1}^a\psi_{-1/2}^s
-\alpha_{-1}^s\psi_{-1/2}^a\right),
\quad (a^0)^2=2.
\tag{3}
\]

The same-chirality connection and the tidal term contribute respectively

\[
a^0(d_a-d_s)S_{as},
\qquad
\frac2{a^0}(H_{aa00}-H_{ss00})S_{as},
\tag{4}
\]

to $\langle N_{as}|U_h^{\rm matter}|S\rangle$, with $d_i=H_{0ii0}-H_{ii00}$. The current-zero-mode and CM/spin frame terms preserve the symmetric $\alpha\psi$ tensor or give a tensor with only one temporal index; neither pairs with (3). Combining (4) gives the exact matter result

\[
\boxed{\langle N_{as}|U_h^{\rm matter}|S\rangle
=\frac2{a^0}(H_{0aa0}-H_{0ss0})S_{as}.}
\tag{5}
\]

The canonical matter part of $Q_B\Lambda_{as}$ is $\tfrac12G_{-1/2}\chi=-a^0N_{as}/2$. For the product TT Hessian, $H_{0aa0}=k/7$ and $H_{0ss0}=0$. Hence its contribution to the left side of (1), in the same reduced source normalization, is

\[
\boxed{\mathcal A^{\rm matter}_{as}=-\frac{k}{7}S_{as}.}
\tag{6}
\]

Equation (2) and the full BRST identity then evaluate the ghost contribution:

\[
\boxed{\mathcal A^{\rm ghost}_{as}=+\frac{k}{7}S_{as},
\qquad \mathcal A^{\rm matter}_{as}+\mathcal A^{\rm ghost}_{as}=0.}
\tag{7}
\]

The ghost term is the off-shell $-h\,c\partial c\partial\xi e^{-2\phi}\chi$ in the exact seed image. It cannot be removed by setting $h=0$ before evaluating the distributional quadratic-background insertion. Its first and second momentum derivatives survive even at the external shell.

## Relative-trace matter contribution

Use the unit-coefficient relative null state

\[
N_C=\psi_{-3/2}^0
-\frac1{a^0}\alpha_{-1}^0\psi_{-1/2}^0
-\frac1{3a^0}\sum_{i=1}^9\alpha_{-1}^i\psi_{-1/2}^i,
\tag{8}
\]

and write $C=(k/5)\operatorname{tr}_A S$ for the connection coefficient of the ket. The three nonzero matter contributions are

\[
\begin{array}{c|c}
\text{term}&\langle N_C|U|S\rangle\\\hline
\text{same-chirality connection}&a^0C\\
\text{tidal}&-4C/(21a^0)\\
\text{CM/spin frame}&-16C/(7a^0).
\end{array}
\tag{9}
\]

For the frame entry, its left tensor source has temporal-temporal coefficient and spatial trace both equal to $12C/7$. This follows from the exact boost weights $4k/7$ on AdS directions and $2k/5$ on sphere directions. The null bra weights those entries by $-1/a^0$ and $-1/(3a^0)$. The tidal spatial trace is $4C/7$. The current-zero-mode term has zero overlap with (8).

Thus

\[
\langle N_C|U_h^{\rm matter}|S\rangle=-\frac{10C}{21a^0}.
\tag{10}
\]

The corrected type-II seed in the companion note has canonical matter image $\tfrac12N_{\rm II}=-3a^0N_C/2$. Its matter Ward contribution is consequently

\[
\boxed{\mathcal A^{\rm matter}_C=\frac{5C}{7}
=\frac{k}{7}\operatorname{tr}_A S.}
\tag{11}
\]

The seed contains no spatial derivative, including its new $\beta^2\gamma$ component, so (2) applies. The **sum** of the explicit off-shell ghost terms in its full BRST image is therefore

\[
\boxed{\mathcal A^{\rm ghost}_C=-\frac{k}{7}\operatorname{tr}_A S,
\qquad \mathcal A^{\rm matter}_C+\mathcal A^{\rm ghost}_C=0.}
\tag{12}
\]

Equation (12) evaluates their combined contact through the exact Ward identity. It does not assign that value to just one of the two off-shell ghost structures in the corrected type-II image.

## Closed off-shell continuation

In a level-matched closed continuation, the spectator chiral vertex is also off shell. Therefore $Q_B(\Lambda_L\otimes V_R)$ includes $\Lambda_L\otimes Q_RV_R$ as well as $(Q_L\Lambda_L)\otimes V_R$. The former is not zero as a state away from the shell.

Its matrix element in these particular metric tests vanishes: the spectator side would have four $c$ ghosts and total $\phi$ charge $-3$. The required matter part of its PCO supplies no $b$ to saturate those four $c$ insertions, while a ghost $b e^{2\phi}$ term has the wrong total $\phi$ charge. Thus retaining the full closed BRST image does not alter (7) or (12). This explicit selection is needed; the right-hand variation cannot simply be declared on shell while varying the common momentum.

## Result boundary and reproduction

The matter coupling to these null descendants was nonzero. The complete ghost terms make their actual metric Ward matrix elements vanish, as required by (1)–(2). The calculation supplies a concrete piece of the missing raw-matter-to-BRST dictionary in the rank-$21$ NS connection sector. It does not prove that every quadratic RR and metric source component has been reconstructed, or that a displayed radial subtotal is a physical mass.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/ns-mixed-ward-contact.py`. It evaluates the new matter Ward entries using the finite oscillator algebra, verifies all twenty mixed tests and the relative-trace test, and checks their component coefficients. The ghost values (7) and (12) follow from the separately derived full seed identity and the exact vanishing argument (2), rather than being presented as an independent numerical ghost correlator. The command exits with code zero.
