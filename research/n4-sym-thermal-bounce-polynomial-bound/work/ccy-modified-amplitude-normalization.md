# Normalization of the CCY modified amplitude

The displayed definitions and worked calculations in [Cho–Collier–Yin, arXiv:1811.00032v4](https://arxiv.org/abs/1811.00032v4) require one factor $1/2$ multiplying the pole-subtracted four-point amplitude in the second-order fluctuation equation. They do not supply an additional factor $1/2$ inside the modified amplitude. The isolated prose statement after equation (2.35), “$1/2$ times the off-shell tree level 4-point amplitude”, is inconsistent with those equations and is treated here as an apparent textual typo. No author-issued correction is claimed.

This resolves a specific normalization question. It does not alter the finite local-coordinate convention or determine a physical mass.

## Equation-level definition

Use $V=V_{{\rm R},1}$, $\psi=\widehat\Psi^{(0)}_{\rm NS}$ and

\[
\Delta=\frac{b_0+\widetilde b_0}{L_0+\widetilde L_0}(1-\mathbb P),
\qquad \mathcal G=\mathcal X_0\widetilde{\mathcal X}_0.
\tag{1}
\]

The source's background solution (`vwsep`) and first-order fluctuation solution (`psirrsol`) are

\[
V_{{\rm NS},2}=W^{(2)}_{\rm NS}-\tfrac12\Delta[V,V],
\qquad
\widehat\Psi^{(1)}_{\rm R}=Y^{(1)}_{\rm R}-\Delta\mathcal G[V,\psi].
\tag{2}
\]

Insert them into its second-order equation (`secqbasft`). The terms beyond the explicit $W^{(2)}_{\rm NS}$ and $Y^{(1)}_{\rm R}$ terms are

\[
\frac12\left(
[V,V,\psi]-[\psi,\Delta[V,V]]-2[V,\Delta\mathcal G[V,\psi]]
\right).
\tag{3}
\]

After contraction with the external dual, the bracket inside parentheses is exactly the displayed definition of $\mathcal A'$ in equation (2.35), source label `modamp`. The outer factor $1/2$ is exactly the one in equation (2.34), source label `simpfinaleqn`.

Removing the intermediate-state projection from (3) reconstructs the full tree amplitude: the 1PI four-point contact appears with coefficient one, and the three exchange channels appear with their usual coefficients. The two equal channels involving one identical $V$ on each cubic vertex combine to the displayed coefficient two. No extra division by two occurs inside this definition. Such a division would already halve its 1PI contact coefficient, contradicting (2.35) and the source's initial definition of the string-field bracket as the 1PI amplitude.

## Ordered amplitude does not add a symmetry factor

Section 2.1 defines the symmetric off-shell amplitude by averaging the ordered amplitude over permutations. The ordered slice projects onto the entire labeled sphere moduli space; it is not a color-ordered partial integration region. Identical background fields make some terms in that average equal. They do not introduce a further factor $1/2$.

Equation (2.36), source label `offshellam`, gives an ordered amplitude with its explicit $-2\pi$ prefactor. The text following it constructs the ordered modified amplitude by removing the on-shell logarithmic contributions from that amplitude. It does not halve the remaining integral. Distinct off-shell slices can change finite terms by a field redefinition; that issue is separate from the universal combinatorial coefficient in (3).

## Worked pp-wave calculation

The source's equation (3.14), label `ampgs`, evaluates its full four-point amplitude as

\[
\mathcal A=4\alpha'^2k_-^2
\langle k',F'|k,F\rangle(\log\delta+\lambda).
\tag{4}
\]

After the collision logarithm is removed, equation (3.15), label `modlambd`, uses

\[
\mathcal A'=4\alpha'^2k_-^2\lambda'
\langle k',F'|k,F\rangle.
\tag{5}
\]

The coefficient has not acquired an additional half. Substituting (5) into equation (2.34) gives the four-point term $2\alpha'^2k_-^2\lambda'$. This is precisely the $8\alpha'\lambda'$ term inside the bracket multiplied by $\alpha'k_-^2/4$ in equation (3.16), label `ynszzeq`.

Thus the actual displayed computation implements $\tfrac12\mathcal A'$ once. Implementing the isolated prose factor as an extra half would give $4\alpha'\lambda'$ in that final bracket, contrary to the paper's result.

## Independent no-log statement

Section 4.2 supplies another direct normalization statement. Equation `eq:IntegratedFourPoint` starts with $\tfrac12\mathcal A$ on its left side. In the paragraph immediately following that equation, the authors identify $\mathcal A$ with $\mathcal A'$ when the relevant on-shell logarithms are absent. The subsequent conformal-weight shift uses that same $\tfrac12\mathcal A$ integral. This independently excludes an identity $\mathcal A'=\mathcal A/2$ in the no-subtraction case.

## Recorded resolution

The unit therefore uses the displayed definition (2.35), the outer factor in (2.34), and the explicit calculations (3.14)–(3.16). A reduced four-point integral is converted to the ordered/symmetrized amplitude with its stated common prefactor, its designated on-shell poles are subtracted, and the fluctuation equation then contributes one factor $1/2$. The prose discrepancy does not supply another factor. This conclusion uses the source's algebra and worked example; no known string spectrum or target mass is used to select it.

The version-locked author source was obtained from [the arXiv v4 source archive](https://arxiv.org/src/1811.00032v4). Its relevant file is `RRSFTv4.tex`, SHA-256 `1df361a1c7cab13286169bc925c88848035a1f4cebfcba54798823776e31dcd2`. The source labels above make the evidence reproducible without relying on the temporarily unavailable HTML rendering. The downloaded archive and extraction were kept in temporary storage; the research input authority is unchanged.
