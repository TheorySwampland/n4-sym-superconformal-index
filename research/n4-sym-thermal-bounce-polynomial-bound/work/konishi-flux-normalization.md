# Normalization of the constant five-form mixing

The linear five-form mixing computed from the Bargheer–Minahan–Pereira (BMP) massive vertices has mass-squared eigenvalue shifts $\pm2m|f|$, where $m=2/\sqrt{\alpha'}$ and $f$ is the coefficient of the conventional type-IIB Freund–Rubin field strength. In particular, $f=4/L$ gives $\pm8m/L$. The magnitude is fixed by the massless metric backreaction, rather than fitted to the Konishi dimension. The conversion between BMP and Cho–Collier–Yin (CCY) picture-changing conventions is essential. The remaining overall RR source phase is kept explicit; this note does not independently assign the two analytic BMP eigenvectors to the upper and lower mass branches.

This is a flat-background, first-order flux calculation. It fixes a projected mixing matrix and the corresponding factorization contribution. It does not determine the irreducible four-point massive-RR/five-form/two-graviton contact term, or its complete black-brane continuation.

## Convention

Use Lorentz signature $\eta=\operatorname{diag}(-,+,\ldots,+)$, with indices $0,\ldots,4$ in the AdS tangent space and $5,\ldots,9$ in the sphere tangent space. Choose orientation so that

\[
F_5=f\bigl(e^{01234}+e^{56789}\bigr)
\]

is self-dual. The conventional Einstein equation is

\[
R_{MN}=\frac1{96}F_{MPQRS}F_N{}^{PQRS}.
\tag{1}
\]

Consequently

\[
R_{MN}=\frac{f^2}{4}s_M\eta_{MN},
\qquad
s_M=\begin{cases}-1,&0\leq M\leq4,\\+1,&5\leq M\leq9.\end{cases}
\tag{2}
\]

The flat RR vertex is parameterized in the BMP convention by

\[
t_F=\zeta_B C^\dagger H,
\qquad H=i\Gamma^{01234}.
\tag{3}
\]

Its overall phase is chosen with the reality convention for the RR field. The physically relevant normalization below concerns $|\zeta_B|$; reversing the RR field and state phases reverses the off-diagonal mixing sign without changing either eigenvalue magnitude.

BMP's massless NSNS vertex in picture $(-1,-1)$ has coefficient $\phi_{MN}\psi^M\widetilde\psi^N$, after stripping the common external string coupling. Its picture-zero leading term is $(2/\alpha')\phi_{MN}\partial X^M\bar\partial X^N$. Comparing with the sigma-model term $(2\pi\alpha')^{-1}\delta g_{MN}\partial X^M\bar\partial X^N$ gives

\[
\delta g_{MN}=4\pi\phi_{MN,B}.
\tag{4}
\]

These vertex formulas and the massless RR/RR/NSNS contraction are in [BMP, section 2 and Appendix C.2](https://arxiv.org/html/1311.7461v2#S2).

## Picture conversion

CCY's NSNS background in their equations (3.4) and (3.6) changes under picture raising by the leading coefficient $1/(2\alpha')$, whereas BMP's corresponding coefficient is $2/\alpha'$. Thus the physical matter action of the CCY picture-changing operator is half the BMP action in each chiral sector. On the physical RR subspace,

\[
\mathcal G_C=\frac14\mathcal G_B,
\qquad \mathcal G=\mathcal X_0\widetilde{\mathcal X}_0.
\tag{5}
\]

The consistent coefficient conversion is

\[
\Psi_{{\rm NS},C}=4\Psi_{{\rm NS},B},
\qquad
\Psi_{{\rm R},C}=2\Psi_{{\rm R},B},
\qquad \zeta_C=2\zeta_B.
\tag{6}
\]

It preserves the physical metric: CCY's $\delta g=\pi\phi_C$ becomes (4). It also preserves the coefficient $2\pi$ multiplying the matter three-point function in the projected equations. Indeed, the NSNS first-order equation contains one background RR coefficient and one fluctuating RR coefficient, whose factors multiply to four and cancel the NSNS factor four. The RR equation instead contains the factors $\tfrac14\times2\times4=2$, cancelling its left-hand factor two. The second-order NSNS background equation contains $\zeta_C^2=4\zeta_B^2$ and behaves identically.

The purely NSNS cubic supplies a further consistency check: it requires one PCO in each chirality. Its additional factor $1/4$ combines with its two input-field factors $4^2$ to give four, again matching the output NSNS field factor. Thus (6) is a consistent convention change, rather than an adjustment of only the mixing channel.

This follows directly from [CCY, equations (2.10), (2.16), (2.24), and (3.4)–(3.7)](https://arxiv.org/html/1811.00032#S2.SS3.SSS1). The extra RR propagator operator $\mathcal G$ is part of the formalism, not an optional polarization factor; see also [Sen, section 4.4](https://arxiv.org/html/1501.00988#S4.SS4).

Equivalently, keeping the raw CCY RR coefficient while using a BMP-normalized RR ket gives a relative RR kinetic norm four. The corresponding unit RR ket is half that raw ket. Multiplying the positive-chirality restriction of CCY's $(1+\Gamma)$ into a BMP amplitude without this kinetic conversion is the spurious factor of two.

## Backreaction calibration

The massless BMP three-point contraction with two identical vertices (3) is

\[
T_{MN}=-\frac12\operatorname{Tr}_{16}
\left[t_F\Gamma_M C\,t_F^{\mathsf T}(\Gamma_N C)^{\mathsf T}\right]
=8\zeta_B^2s_M\eta_{MN}.
\tag{7}
\]

In particular, at $\zeta_B=1$ the diagonal is

\[
(8,-8,-8,-8,-8,8,8,8,8,8),
\]

and every off-diagonal entry vanishes. Its metric trace vanishes, so this source has no dilaton-trace component. The same Clifford calculation is included in the companion flux-mixing computation.

The background equation contains the factor $1/2$ for its two identical RR insertions. CCY's equation (2.21) has a **plus** sign before its matter correlator. Let $\epsilon T_{MN}$ denote that correlator after translating the analytic BMP polarization and cocycle/source phases, where $|\epsilon|=1$. The projected equation is therefore

\[
L_0\phi_{MN,B}+\pi\epsilon T_{MN}=0,
\qquad L_0=-\frac{\alpha'}4\Box.
\tag{8}
\]

In harmonic gauge, $R^{(1)}_{MN}=-\tfrac12\Box\delta g_{MN}$. Combining (4), (7), and (8) gives

\[
R^{(1)}_{MN}=-\epsilon\frac{64\pi^2\zeta_B^2}{\alpha'}s_M\eta_{MN}.
\tag{9}
\]

Matching the physical reality condition requires $-\epsilon\zeta_B^2$ to be positive for real $f$. The exact source-phase translation has not been computed here, so it would be incorrect to replace the plus sign in CCY's equation by an unexplained minus sign. Taking magnitudes of (9) and (2) nevertheless fixes the normalization without that phase ambiguity:

\[
\boxed{|\zeta_B|=\frac{\sqrt{\alpha'}|f|}{16\pi},
\qquad |\zeta_C|=\frac{\sqrt{\alpha'}|f|}{8\pi}.}
\tag{10}
\]

CCY's displayed pp-wave flux parameter is rescaled relative to (1): their metric has $R_{++}=8\mu^2$, while their displayed five-form coefficient is $\mu$. In convention (1), that coefficient is $4\mu$. Their $N_1=\sqrt{\alpha'}/(4\pi)$ together with the chiral factor two gives $|\zeta_C|=2N_1|\mu|$, exactly (10), not $|\zeta_B|$. The two normalization magnitudes therefore agree after (6).

## Massive mixing

Let $|44\rangle$, $|84\rangle$, and $|R\rangle$ be the BMP unit kets associated with $V_1/\sqrt{44}$, $V_2/\sqrt{84}$, and $V_3/16$, with the AdS right-moving reflection retained. Define

\[
|B\rangle=\frac{\sqrt{44}|44\rangle+\sqrt{84}|84\rangle}{\sqrt{128}}.
\]

The direct cubic contraction gives the stripped matter coefficient

\[
\langle B,F,R\rangle=8\zeta_B.
\tag{11}
\]

The $2\pi$ sphere bracket therefore supplies $16\pi\zeta_B$ in the dimensionless mass-shell equation. Since $L_0=\alpha'(p^2+m^2)/4$ near the first massive shell, the off-diagonal mass-squared coefficient is

\[
\boxed{|\kappa|=\frac{64\pi|\zeta_B|}{\alpha'}
=\frac{4|f|}{\sqrt{\alpha'}}=2m|f|.}
\tag{12}
\]

On real physical fields, Hermiticity makes the two off-diagonal entries complex conjugates. Their eigenvalue shifts are consequently $\pm|\kappa|$. A relative field rephasing puts this matrix into $m^2\mathbf1-|\kappa|\sigma_x$ form. Which of the analytic BMP combinations $|B\rangle\pm|R\rangle$ has that lower eigenvalue requires the source-phase translation left explicit above.

As a check only, setting $f=4/L$ gives the lower eigenvalue $m_-^2L^2=m^2L^2-8mL+O(1)$, hence $\Delta_-=mL-2+O((mL)^{-1})$. This agrees with the known Konishi asymptotic. That asymptotic was not used in the magnitude calibration (7)–(12), and this check does not complete the independent source-phase identification.
