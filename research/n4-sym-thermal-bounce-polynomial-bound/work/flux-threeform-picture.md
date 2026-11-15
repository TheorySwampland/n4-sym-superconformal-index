# Full picture image of the three-form charge residue

The actual charge residue in [flux-threeform-ghost.md](flux-threeform-ghost.md) has a nonzero $\eta e^{\phi/2}$ component after picture change. Keeping every CCY PCO term gives an explicit BRST transformation to the transverse gamma-traceless first-massive representative. The transformation is an on-shell statement; its off-shell continuation has an additional fixed $\ell c_0$ term that must be retained before momentum differentiation.

No original charge residue, its $L_1$ cancellation, or physical flux contraction is recomputed here. The new calculation is the full PCO image and its gauge conversion. It does not identify the complete CCY cubic bracket with that charge representative.

## Input and convention

Suppress the common charge cocycle and write

\[
S=S_\tau e^{ipX},\qquad
D=\frac i2\sum_a\epsilon_a\partial H_a\,S,
\qquad
b_C=c e^{-3\phi/2}\left(D-\frac12\partial\phi S\right).
\tag{1}
\]

Normal ordering is understood. Here $\epsilon_1=\epsilon_2=\epsilon_3=-1$, $\tau=\epsilon/2+(1,1,1,0,0)$, and the three selected fermion planes are transverse to the rest momentum. The first massive shell is $\alpha'p^2/4=-1$. Use

\[
\mathcal X=-\frac12e^\phi G
+c\partial\xi
-\frac14e^{2\phi}\partial\eta\,b
-\frac14\partial(e^{2\phi}\eta b).
\tag{2}
\]

The graded state phase is that of [rr-picture-relocation.md](rr-picture-relocation.md): for a positive-mode-constrained pure-matter preimage, $\mathcal X_0(c e^{-3\phi/2}B)=c e^{-\phi/2}G_0B/2$. All relative signs below are calibrated to that identity. A common rephasing of the charge representative changes every term together.

Set $\chi=G_0S$. At rest the momentum supercurrent only acts in a fermion plane outside the three selected planes. Its zero mode flips the corresponding spin charge $\tau_a=\epsilon_a/2$. Since $[J_{a,m},\psi_{a,r}^{\sigma}]=\sigma\psi_{a,m+r}^{\sigma}$ and the nonzero flip has $\sigma=-\epsilon_a$, the new positive-supercurrent coefficient is

\[
G_1D=\frac12\chi.
\tag{3}
\]

The previously computed $L_1D=-S/4$ is used below as input. The ground state has $G_{n>0}S=0$ and $G_0^2S=-S$ on this shell.

## Complete PCO Laurent coefficient

First leave the coefficient $a$ of $\partial\phi S$ arbitrary. The matter OPE through its constant term gives

\[
\left.\mathcal X_0\left[c e^{-3\phi/2}(D+a\partial\phi S)\right]\right|_{G}
=\frac12c e^{-\phi/2}
\left[G_0D+aG_{-1}S
+\partial\phi\left(G_1D+2aG_0S\right)\right].
\tag{4}
\]

In detail, the two relevant superghost products are

\[
e^{\phi(z)}e^{-3\phi/2}(0)
=z^{3/2}e^{-\phi/2}(0)[1+z\partial\phi(0)+\cdots],
\]

\[
e^{\phi(z)}:\partial\phi e^{-3\phi/2}:(0)
=z^{3/2}e^{-\phi/2}(0)
\left[\frac1z+2\partial\phi(0)+O(z)\right].
\tag{5}
\]

The positive $G_1D$ pole in the first line contributes at constant order. It cannot be discarded using the pure-matter preimage formula, because $D$ itself does not satisfy the positive constraints.

The $c\partial\xi$ PCO term has no constant coefficient: $c(z)c(0)$ starts at order $z$, and there is no $\eta$ in (1). The non-derivative $e^{2\phi}\partial\eta b$ term also has no constant coefficient. Its strongest allocation on the $\partial\phi$ source is $z^3(2/z)(1/z)=2z$, from the exponential zero, the $\partial\phi$ contraction, and the $bc$ pole.

The derivative in the final PCO term instead makes precisely this allocation survive:

\[
-\frac a4\partial_z\left[
z^3\frac2z\frac1z\,\eta e^{\phi/2}S+O(z^2)
\right]
=-\frac a2\eta e^{\phi/2}S+O(z).
\tag{6}
\]

There is no surviving $c$ in (6), since $b$ contracted the source's only $c$. All explicit ghost allocations on the matter term $D$ start at positive powers of $z$.

Substituting $a=-1/2$ and (3) yields the full result

\[
\boxed{
\mathcal X_0b_C
=\frac12c e^{-\phi/2}G_0D
-\frac14c e^{-\phi/2}G_{-1}S
-\frac14c\partial\phi e^{-\phi/2}\chi
+\frac14\eta e^{\phi/2}S.
}
\tag{7}
\]

In particular, the last term is nonzero and has a fixed coefficient. It is not an adjustable contact or a pure matter state.

## Explicit full BRST image

Two small-Hilbert-space gauge seeds at picture $-1/2$ suffice:

\[
\Lambda_1=c\partial\xi e^{-3\phi/2}S,
\qquad
\Lambda_2=e^{-\phi/2}\chi.
\tag{8}
\]

Both have ghost number zero and total weight zero on this shell. Neither contains $c_0$ or a $\xi$ zero mode. In the mode convention of the Ramond gauge-lift note,

\[
\Lambda_1=c_1\beta_{-1}|-1/2;S\rangle,
\quad
\gamma_0|-1/2;S\rangle\leftrightarrow\eta e^{\phi/2}S,
\quad
\beta_{-1}\gamma_0|-1/2;\chi\rangle
\leftrightarrow\partial\phi e^{-\phi/2}\chi.
\tag{9}
\]

The full BRST images are

\[
\boxed{
\begin{aligned}
Q\Lambda_1={}&\frac12c e^{-\phi/2}
\left(G_{-1}S+\partial\phi\chi\right)
-\frac12\eta e^{\phi/2}S,\\
Q\Lambda_2={}&c e^{-\phi/2}
\left(L_{-1}\chi-\frac12\partial\phi\chi\right)
+\frac12\eta e^{\phi/2}S.
\end{aligned}}
\tag{10}
\]

The first identity follows from the complete $[Q,\beta_{-1}]$ commutator. The $c_0$ term in that commutator cancels the $L_0=-1$ term of $Q(c_1|-1/2;S\rangle)$. Its nonlinear-superghost term gives $-\gamma_0|-1/2;S\rangle/2$, and the $\beta_{-1}\gamma_0G_0S$ term gives the displayed $\partial\phi$ component. The second identity follows directly from the BRST variation of the weight-zero field $e^{-\phi/2}\chi$: its conformal derivative gives the first two matter/superghost terms, and its $\gamma G$ pole gives $-\eta e^{\phi/2}G_0\chi/2=+\eta e^{\phi/2}S/2$.

The ghost components in (10) cancel in their sum. Since $[G_0,L_{-1}]=G_{-1}/2$,

\[
Q(\Lambda_1+\Lambda_2)
=c e^{-\phi/2}\left(L_{-1}\chi+\frac12G_{-1}S\right)
=c e^{-\phi/2}G_0L_{-1}S.
\tag{11}
\]

Equation (7) therefore already has the simpler full-state identity

\[
\boxed{\mathcal X_0b_C
=\frac12c e^{-\phi/2}G_0D-\frac12Q\Lambda_1.}
\tag{12}
\]

The remaining matter state in (12) is BRST physical on shell, but its preferred transverse preimage still has to be specified.

## Transverse gamma-traceless representative

Write $a^\mu=\alpha_0^\mu=\sqrt{\alpha'/2}\,p^\mu$, so $a^2=-2$, and write $D=\psi_{-1}\cdot v$. Equations (3) and the previously established $L_1D$ give

\[
a\cdot v=\frac12\chi,
\qquad \psi_0\cdot v=-\frac12S,
\qquad \chi=a\cdot\psi_0S.
\tag{13}
\]

The ordinary transverse spinor-vector projection is

\[
v_\perp=v+\frac14a\chi,
\qquad
\psi_0^\perp=\psi_0+\frac12a(a\cdot\psi_0),
\qquad
v_T=v_\perp+\frac16\psi_0^\perp S.
\tag{14}
\]

Indeed $\psi_0^\perp\cdot v_\perp=-3S/4$ and $\psi_0^\perp\cdot\psi_0^\perp=9/2$, so the last term removes that trace. Thus $a\cdot v_T=\psi_0\cdot v_T=0$. The canonical preimage and its matter picture image are

\[
B_T=\psi_{-1}\cdot v_T
=D+\frac16(\psi_{-1}\cdot\psi_0)S
+\frac13(a\cdot\psi_{-1})\chi,
\qquad U_T=G_0B_T.
\tag{15}
\]

This is the transverse gamma-traceless representative associated with the input charge; no new unit-normalization convention is imposed. Using $G_{-1}S=(a\cdot\psi_{-1}+\alpha_{-1}\cdot\psi_0)S$ and $L_{-1}S=(a\cdot\alpha_{-1}+\psi_{-1}\cdot\psi_0/2)S$ gives

\[
U_T=G_0D+\frac13G_0L_{-1}S.
\tag{16}
\]

Combining (11), (12), and (16) proves the full canonical conversion:

\[
\boxed{
\mathcal X_0b_C
=\frac12c e^{-\phi/2}U_T
+Q\left(-\frac23\Lambda_1-\frac16\Lambda_2\right).
}
\tag{17}
\]

The gauge parameter in (17) is small-Hilbert and satisfies $b_0\Lambda=0$. Tensoring with the opposite on-shell physical chirality gives the corresponding allowed closed gauge variation with the standard graded tensor sign. Equation (17) does not discard the ghost terms: (10) identifies them inside the explicit exact state.

## Off-shell qualification

Along the fixed rest-energy continuation let $\ell=1+\alpha'p^2/4$. Then $G_0^2S=(\ell-1)S$, and the same first gauge seed obeys

\[
Q\Lambda_1
=\frac12c e^{-\phi/2}(G_{-1}S+\partial\phi\chi)
-\frac12\eta e^{\phi/2}S
+\ell c_0\Lambda_1.
\tag{18}
\]

The source's PCO Laurent coefficient is unchanged as a formula in its momentum-dependent $S,D,\chi$. Consequently its analytic identity is

\[
\boxed{\mathcal X_0b_C
=\frac12c e^{-\phi/2}G_0D
-\frac12Q\Lambda_1
+\frac\ell2c_0\Lambda_1.}
\tag{19}
\]

The last term is required; its momentum derivatives do not vanish merely because $\ell$ vanishes at the shell. For completeness, $Q\Lambda_2$ gains $\ell\partial c\,e^{-\phi/2}\chi$ and its $\eta$ coefficient becomes $(1-\ell)/2$. Hence the on-shell pure-matter identity (11) also has off-shell ghost corrections. The transverse projector (14) and canonical equation (17) were stated on shell; they are not used as an unqualified off-shell replacement.

## Remaining interaction comparison

The actual charge representative now has a fully evaluated chiral picture image, including its nonzero ghost term, and an explicit on-shell transformation to the canonical transverse representative. This closes that representative conversion. What remains is the equality between the complete CCY bracket in its chosen local-coordinate section and the charge representative, retaining its $bc$ coefficients, its analytic ghost terms, and the opposite chirality. The quadratic shifted-state reconstruction and physical mass do not follow from (17) alone.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/flux-threeform-picture.py` to reproduce the new Laurent coefficients, the gauge-image combination, and the retained off-shell term. The command exits with code zero. It does not rerun the original charge residue, old $L_1$ test, or Clifford flux calculation.
