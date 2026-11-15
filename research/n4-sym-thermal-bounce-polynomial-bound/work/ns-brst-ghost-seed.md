# Full NS BRST gauge seed

The NS connection's matter-null completions have explicit small-Hilbert-space BRST gauge seeds. The mixed seed has a pure canonical matter image on shell, but a nonzero ghost term proportional to its off-shell weight. The relative-trace seed needs one additional cubic superghost monomial; omitting it leaves three ghost components even on shell.

These are full free-$Q_B$ identities for the specified seeds. They do not assert that the actual complete quadratic SFT source equals those BRST images. Their off-shell ghost terms do, however, enter the concrete metric Ward test in [ns-mixed-ward-contact.md](ns-mixed-ward-contact.md).

## Fixed mode convention

Use matter modes with $\{G_r,G_s\}=2L_{r+s}$ plus the standard central term, matter central charge $15$, and ghost modes

\[
\{b_m,c_n\}=\delta_{m+n,0},\qquad
[\gamma_r,\beta_s]=\delta_{r+s,0}.
\tag{1}
\]

All positive $\beta,\gamma$ modes annihilate the picture-minus-one vacuum. The BRST matter-supercurrent coefficient is $t=-1/2$, matching the CCY PCO term $-e^\phi G/2$. Relative to the review ordering $\beta_{\rm r}=\partial\xi e^{-\phi}$, $\gamma_{\rm r}=\eta e^\phi$, the explicit dictionary is $\beta=-\beta_{\rm r}$, $\gamma=\gamma_{\rm r}$ and $\Phi_\varphi^{\rm mode}=(-1)^{F_\varphi+1}e^{-\phi}\varphi$, with $F_\varphi$ the matter Grassmann parity. Thus an even seed $\chi$ has $c_1\beta_{-1/2}\Phi_\chi=Y\chi$, whereas its odd descendant has $c_1\Phi_{G\chi}=c e^{-\phi}G\chi$. This fixes the relative local signs rather than silently commuting odd ghost factors. The detailed convention and mode derivation are in [ns-typeii-brst-seed.md](ns-typeii-brst-seed.md).

Let $\Phi_\chi=|-1;\chi\rangle$ denote the matter state $\chi$ tensored with the picture-minus-one ghost vacuum, before inserting $c_1$. The gauge-seed phase is fixed by the positive matter coefficient in (3) below. In its local bosonized representation, write

\[
Y=c\partial\xi e^{-2\phi},\qquad
Z_\chi=c\partial c\,\partial\xi e^{-2\phi}\chi.
\tag{2}
\]

An overall simultaneous gauge-seed phase has no effect on the following Ward cancellation. The relative sign between the canonical matter and ghost terms is fixed.

## Mixed seed at arbitrary weight

Take $\chi$ to be an even matter superprimary of weight $h$. For the actual mixed component it is the transverse continuation of $\psi^a\psi^s e^{ipX}$, with $h=1+\alpha'p^2/4$. Its polarization is transported transversely when momentum is varied; freezing a spatial polarization while giving it a component along $p$ would violate the superprimary hypothesis.

The exact identity is

\[
\boxed{
Q_B\bigl(c_1\beta_{-1/2}\Phi_\chi\bigr)
=\frac12c_1G_{-1/2}\Phi_\chi
-h\,c_1c_0\beta_{-1/2}\Phi_\chi.}
\tag{3}
\]

Equivalently, in the fixed local seed phase,

\[
\boxed{Q_B(Y\chi)
=\frac12c e^{-\phi}G_{-1/2}\chi-hZ_\chi.}
\tag{4}
\]

No other ghost component occurs. The local derivation uses $Q_BY=0$: the matter-supercurrent and $b\gamma^2$ pieces have no pole with $Y$, and its weight-zero reparametrization terms cancel. The $c\partial\chi$ term is killed by the $c$ already in $Y$, while the weight term gives the second term in (4). The only surviving supercurrent product gives the first term. The mode calculation independently verifies (3) for symbolic $h$ and symbolic $t$, with matter coefficient $-t$.

At the first massive shell, $h=0$, and $G_{-1/2}\chi=-a^0N_{as}$ in the notation of [ns-connection-null-completion.md](ns-connection-null-completion.md). Thus the BRST image is precisely the canonical matter-null vertex, with the displayed overall factor. The necessary gauge parameter can be rescaled by $-2T_{as}/a^0$ to produce the specified amplitude of $N_{as}$.

The off-shell term must not be dropped before the quadratic background's momentum derivatives act. Its coefficient has jets

\[
\partial_{p_\mu}h=\frac{\alpha'}2p^\mu,
\qquad
\partial_{p_\mu}\partial_{p_\nu}h=\frac{\alpha'}2\eta^{\mu\nu}.
\tag{5}
\]

Although $h=0$ on the external shell, multiplying derivatives of the momentum delta function by $h$ retains these jets. This is the source of the ghost contact in the companion Ward test.

## Corrected relative-trace seed

Write $\Phi=|-1;V\rangle$, where the matter primary $V=e^{ipX}$ has weight $h_V=-1+\ell$, and set $b=\beta_{-1/2}$, $g=\gamma_{-1/2}$ only in this section. The previously suggested seed without a cubic ghost term is

\[
\Lambda_0=c_1(\beta_{-3/2}+2bL_{-1}^{\rm m})\Phi.
\]

At $\ell=0$, its full BRST image is

\[
\begin{aligned}
Q_B\Lambda_0={}&\frac12c_1
(G_{-3/2}+2G_{-1/2}L_{-1}^{\rm m})\Phi\\
&+2c_1c_{-1}b\Phi-\frac12g\Phi
+c_1bgG_{-1/2}\Phi.
\end{aligned}
\tag{6}
\]

The last line is exactly $Q_B(c_1b^2g\Phi)$. Consequently the corrected seed is

\[
\boxed{\Lambda_{\rm II}
=c_1\left(\beta_{-3/2}+2bL_{-1}^{\rm m}-b^2g\right)\Phi.}
\tag{7}
\]

Its exact off-shell image is

\[
\boxed{
Q_B\Lambda_{\rm II}
=\frac12c_1N_{\rm II}\Phi
+\ell\left(c_0\Lambda_{\rm II}+4c_{-1}b c_1\Phi\right),
\quad N_{\rm II}=G_{-3/2}+2G_{-1/2}L_{-1}^{\rm m}.}
\tag{8}
\]

At $\ell=0$, this has only the canonical matter image, with $N_{\rm II}V=-3a^0N_C$. Off shell, $G_{1/2}N_{\rm II}V=4\ell L_{-1}V$ and $G_{3/2}N_{\rm II}V=10\ell V$. The explicit ghost remainder in (8) must therefore be retained. The cubic ghost correction in (7) is a genuine improvement over the candidate recorded in the earlier matter-only note.

## Small Hilbert space and gauge condition

Both seeds contain only $\beta,\gamma$ oscillators over the picture-minus-one vacuum, hence belong to the small Hilbert space; their bosonized representatives contain no $\xi$ zero mode. They have the correct picture and ghost number for chiral NS gauge parameters. Both obey $b_0\Lambda=0$.

Their BRST images obey

\[
b_0Q_B\Lambda_{\rm I}=h\Lambda_{\rm I},\qquad
b_0Q_B\Lambda_{\rm II}=\ell\Lambda_{\rm II},
\tag{9}
\]

as required by $\{b_0,Q_B\}=L_0$. On shell the images are also in Siegel gauge. Off shell, setting their $c_0$ terms to zero would violate (9). For a closed level-matched continuation, the other chiral factor has the same off-shell $L_0$, and the full $Q_B=Q_L+Q_R$ image includes its BRST variation as well. The particular extra right-side contribution vanishes in the metric Ward matrix element below by ghost and superghost charge counting; it is not discarded as a state identity.

## Verification boundary

The exact script [ns-typeii-brst-seed.py](ns-typeii-brst-seed.py) expands (6)–(8), verifies the cubic ghost cancellation and checks (3) for arbitrary $h$. The direct matter-null checks remain in the earlier script and are not rerun. This establishes the free BRST seed identities, including their off-shell ghost content. Reconstructing the entire interacting second-order field still requires the actual quadratic source and the compatible picture/propagator map.
