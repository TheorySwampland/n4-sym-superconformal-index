# Full BRST image of the relative-trace NS seed

The earlier two-term gauge seed needs a cubic superghost correction. In the explicit oscillator convention below, the corrected seed obeys

\[
\boxed{
\Lambda_{\rm II}=c_1\left(\beta_{-3/2}
+2\beta_{-1/2}L_{-1}^{\rm m}
-\beta_{-1/2}^{2}\gamma_{-1/2}\right)|-1;V\rangle,
\qquad
Q_B\Lambda_{\rm II}=\frac12c_1|-1;N\rangle,
}
\tag{1}
\]

where $V$ is the matter momentum primary of weight $-1$ and

\[
N=\left(G_{-3/2}+2G_{-1/2}L_{-1}^{\rm m}\right)V.
\tag{2}
\]

The image in (1) contains no residual $bc$ or $\beta\gamma$ excitation. Both the seed and image obey the small-Hilbert-space and chiral Siegel conditions on this shell. This is a complete chiral BRST-image calculation, rather than only a matter-null identity. It does not establish that the actual full quadratic interaction source has the completed representative (1).

## Mode and phase convention

The BRST current and picture normalization are those of [the superstring-field review, equations (2.12)–(2.13)](https://arxiv.org/html/1703.06410#S2.SS1) and the identical CCY PCO convention. Write $G$ for the matter supercurrent with $\{G_r,G_s\}=2L^{\rm m}_{r+s}+\cdots$. The source's $T_F$ is $-G/2$, so the BRST matter-supercurrent coefficient is $t=-1/2$.

For transparent mode arithmetic use

\[
[\gamma_r,\beta_s]=\delta_{r+s,0},
\qquad\{b_m,c_n\}=\delta_{m+n,0}.
\tag{3}
\]

These $\beta$ coordinates differ by a minus sign from the review's ordering $\beta_{\rm rev}=\partial\xi e^{-\phi}$: $\beta=-\beta_{\rm rev}$ and $\gamma=\gamma_{\rm rev}$. The stress tensor is changed consistently to

\[
T_{\beta\gamma}=-\frac32\beta\partial\gamma-\frac12\gamma\partial\beta.
\tag{4}
\]

Fix the picture-vacuum cocycle as well. If $F_\varphi$ is the matter fermion parity, use

\[
\Phi_\varphi^{\rm mode}=(-1)^{F_\varphi+1}e^{-\phi}\varphi.
\tag{4a}
\]

For an even matter field $\chi$, the minus sign in (4a) cancels the phase of $\beta$, giving

\[
c_1\beta_{-1/2}\Phi_\chi^{\rm mode}
=c\partial\xi e^{-2\phi}\chi=:Y\chi.
\tag{4b}
\]

For the odd matter descendant $G_{-1/2}\chi$ or $N$, (4a) instead gives the positive standard $c e^{-\phi}$ vertex. The same grading makes a matter $G$ act on $\Phi^{\rm mode}$ without an extra superghost-vacuum sign; the script only counts the $bc$ signs when moving $G$ past $c_1$.

Thus (3) is a phase convention, not a different ghost theory. Ordered superghost strings and their vacuum must both be converted. With (4a), (1) has the following review/local-mode representative:

\[
c_1\left(\beta_{{\rm rev},-3/2}
+2\beta_{{\rm rev},-1/2}L_{-1}^{\rm m}
+\beta_{{\rm rev},-1/2}^{2}\gamma_{{\rm rev},-1/2}\right)e^{-\phi}V.
\tag{5}
\]

The relative cubic sign in (5) is plus; the vacuum phase cancels the overall minus from the linear $\beta$ terms. The normalization of the pure matter image is fixed by $t=-1/2$, and (4b) fixes its sign relative to the local inverse-PCO seed. No ordered $\beta\gamma$ string is identified across conventions without (3)–(5).

## Commutators used in the full calculation

Keep $t$ symbolic temporarily. The relevant exact BRST commutators are

\[
\begin{aligned}
[Q_B,\beta_r]={}&tG_r
+\sum_n\left(\frac n2-r\right)c_{-n}\beta_{n+r}
-2t^2\sum_s\gamma_{-s}b_{r+s},\\
[Q_B,\gamma_r]={}&-\sum_n\left(\frac{3n}{2}+r\right)c_{-n}\gamma_{n+r}.
\end{aligned}
\tag{6}
\]

The coefficient of the $b\gamma^2$ term is $-t^2$, giving $-1/4$ in CCY. The three pieces of the first line respectively retain the matter supercurrent, the ghost stress tensor and the nonlinear ghost term. Dropping the last piece would lose the $\gamma_{-1/2}$ output below.

Let $\Phi_V=|-1;V\rangle$ include the superghost vacuum but no $c_1$, and set $\Omega_V=c_1\Phi_V$. Positive $\beta$ and $\gamma$ modes annihilate the picture-minus-one vacuum. For a matter superprimary of weight $h$,

\[
Q_B\Omega_V=(h-\tfrac12)c_0\Omega_V.
\tag{7}
\]

For its matter derivative,

\[
Q_B\Omega_{L_{-1}V}
=(h+\tfrac12)c_0\Omega_{L_{-1}V}
+2h\,c_{-1}\Omega_V
-t\gamma_{-1/2}\Omega_{G_{-1/2}V}.
\tag{8}
\]

The last two terms use $L_1L_{-1}V=2hV$ and $G_{1/2}L_{-1}V=G_{-1/2}V$. Equations (6)–(8), with fermionic ghost order retained, determine every output of the finite seeds considered here.

## Ghost remainder of the old seed

Put $h=-1$ and abbreviate $b_\beta=\beta_{-1/2}$, $g=\gamma_{-1/2}$. The old seed was

\[
\Lambda_0=c_1(\beta_{-3/2}+2b_\beta L_{-1}^{\rm m})\Phi_V.
\]

In the canonical ordering with $c_1$ first, its full image at $t=-1/2$ is

\[
\boxed{
\begin{aligned}
Q_B\Lambda_0={}&\frac12c_1\Phi_N
+2c_1c_{-1}b_\beta\Phi_V
-\frac12g\Phi_V
+c_1b_\beta g\Phi_{G_{-1/2}V}.
\end{aligned}}
\tag{9}
\]

The last three terms are actual ghost excitations, not matter descendants that may be discarded. The cubic seed $X=c_1b_\beta^2g\Phi_V$ has precisely their image:

\[
\boxed{Q_BX
=2c_1c_{-1}b_\beta\Phi_V
-\frac12g\Phi_V
+c_1b_\beta g\Phi_{G_{-1/2}V}.}
\tag{10}
\]

Subtracting (10) from (9) proves (1). For general $t$, the last two coefficients in (9)–(10) are $-2t^2$ and $-2t$, while the matter image is $-t c_1\Phi_N$; the cancellation does not rely on setting $t$ before the calculation.

One useful intermediate sign check is

\[
[Q_B,b_\beta^2]=2b_\beta[Q_B,b_\beta]-2t^2b_{-1}.
\tag{11}
\]

The second term in (11) comes from the commutator of $b_\beta$ with the $\gamma$ in (6). Replacing the left side by twice the first term would miss the $g\Phi_V$ contribution in (10).

## Off-shell formula

The same fixed seed has a useful exact continuation. Let $h=-1+\ell$, retain the coefficients in (1), and denote the resulting seed by $\Lambda_{\rm II}(\ell)$. Then

\[
\boxed{
Q_B\Lambda_{\rm II}(\ell)
=\frac12c_1\Phi_N
+\ell\left[c_0\Lambda_{\rm II}(\ell)
+4c_{-1}\beta_{-1/2}c_1\Phi_V\right].}
\tag{12}
\]

With $c_1$ first, the last line equals

\[
-\ell c_1\left[
c_0(\beta_{-3/2}+2\beta_{-1/2}L_{-1}^{\rm m}-\beta_{-1/2}^2\gamma_{-1/2})
+4c_{-1}\beta_{-1/2}\right]\Phi_V.
\tag{13}
\]

Thus pure-matter closure is an on-shell property. The matter descendant itself satisfies

\[
G_{1/2}N=4\ell L_{-1}^{\rm m}V,
\qquad G_{3/2}N=10\ell V
\tag{14}
\]

at matter central charge $15$. The off-shell ghost terms in (12) must travel with it in a Ward identity; setting them to zero before a momentum derivative can lose a finite contact.

As a separate normalization check, a superprimary $\chi$ of arbitrary weight $h_\chi$ obeys

\[
Q_B(c_1\beta_{-1/2}\Phi_\chi)
=\frac12c_1\Phi_{G_{-1/2}\chi}
-h_\chi c_1c_0\beta_{-1/2}\Phi_\chi.
\tag{15}
\]

This agrees with the local inverse-PCO calculation after its phase dictionary is fixed.

## Small Hilbert space and Siegel condition

The corrected seed has ghost number zero, picture minus one and total level $L_0=0$ at $h=-1$. Every term contains $c_1$ and no $c_0$, so $b_0\Lambda_{\rm II}=0$. The $\beta,\gamma$ oscillators preserve the small Hilbert space; their bosonized expressions contain no undifferentiated $\xi$. Hence $\eta_0\Lambda_{\rm II}=0$.

Equation (1) gives $b_0Q_B\Lambda_{\rm II}=0$ as well. Off shell, (12) instead gives

\[
b_0Q_B\Lambda_{\rm II}(\ell)=\ell\Lambda_{\rm II}(\ell),
\tag{16}
\]

exactly as required by $\{b_0,Q_B\}=L_0$. The matter image at $\ell=0$ is the already established zero-norm superprimary, so its BRST transform vanishes; this checks nilpotency on the constructed seed without deleting a ghost remainder.

Tensoring this chiral seed with the opposite physical chiral factor, and adding the right-moving counterpart, gives an allowed on-shell closed NSNS gauge parameter with level matching and both small-Hilbert-space conditions. Off shell, the opposite chiral BRST variation must also be retained; (12) is a chiral identity, not a replacement for that full closed-string equation.

## Relative-trace representative and remaining source test

The matter completion required earlier was $N_C=-C N/(3a^0)$, with $(a^0)^2=2$. In the present convention its exact BRST gauge parameter is therefore

\[
\boxed{\Lambda_C=-\frac{2C}{3a^0}\Lambda_{\rm II},
\qquad Q_B\Lambda_C=c_1\Phi_{N_C}.}
\tag{17}
\]

The factor two is the CCY supercurrent normalization; the cubic superghost term is indispensable. This replaces the earlier uncompleted two-term candidate seed.

Equation (17) proves that the **completed** relative-trace representative has a full BRST preimage. It does not prove that the isolated metric source already equals that representative, or that the RR-squared and auxiliary parts of the actual fluctuation equation supply its companion fields. Their comparison with the explicit image and with the off-shell remainder (12) is the remaining dynamical source calculation.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/ns-typeii-brst-seed.py`. The script evaluates the complete finite ghost-mode commutators in (6)–(8), including both signs of the bosonic superghost contraction and the $bc$ ordering. It derives (9), (10), (12) and (15) with symbolic $t$, then substitutes $t=-1/2$. The command exits with code zero. The earlier matter-null checks are used as inputs and are not rerun.
