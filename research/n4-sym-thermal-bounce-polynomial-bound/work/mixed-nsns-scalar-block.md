# Mixed RR insertion on the complete NSNS scalar block

The mixed constant-five-form four-point matrix is now explicit on the two NSNS scalar components entering the leading flat Konishi primary. The new $44\leftrightarrow84$ entry completes the earlier [44 calculation](mixed-rr-four-point.md) and [84 calculation](mixed-rr-three-form.md). Its on-shell residue is diagonal in the physical NSNS primary direction $B$ and the orthogonal direction $D$. Every matrix entry has zero finite part in the specified round power/log subtraction, although the $84$ entry contains nonzero off-level propagation.

This is the complete two-dimensional NSNS block of this four-point insertion. The accompanying [external RR calculation](mixed-rr-external.md) now also permits the leading flat Konishi four-point component to be assembled below. The background/degenerate-state terms in the string-field equation remain separate, so this is not a complete Konishi kinetic mass. No known Konishi dimension is used to choose a coefficient.

## State and kernel convention

Use the normalized reflected states $|44\rangle=V_1/\sqrt{44}$ and $|84\rangle=V_2/\sqrt{84}$, with the BMP vertex and right-moving reflection conventions fixed in the preceding notes. Set

\[
|B\rangle=\frac{\sqrt{44}|44\rangle+\sqrt{84}|84\rangle}{\sqrt{128}},
\qquad
|D\rangle=\frac{\sqrt{84}|44\rangle-\sqrt{44}|84\rangle}{\sqrt{128}}.
\tag{1}
\]

The full primary is $|K\rangle=-(|B\rangle+|R\rangle)/\sqrt2$, with the physical massive RR state $|R\rangle=V_3/16$.

Put the two massive vertices at zero and infinity, the raised constant RR vertex at one, and the unraised RR vertex at $z$. The null flux Clifford matrices are $F_\pm=\Gamma^\pm\Gamma^{1234}$, with $\Gamma^\pm=(\Gamma^0\pm\Gamma^9)/\sqrt2$, and $m^2=4/\alpha'$. The kernels below strip the same common prefactor as [the 44 note](mixed-rr-four-point.md): an ordered physical amplitude is

\[
\mathcal A^{+,-}_{ab}
=-\frac{\alpha'^2\mu_+\mu_-}{32\pi}
\int d^2z\,\mathcal K^{+,-}_{ab}(z),
\qquad d^2z=2\,d\operatorname{Re}z\,d\operatorname{Im}z.
\tag{2}
\]

Both flux orderings give the same scalar matrix. The separate factor $1/2$ in the quadratic string-field fluctuation equation is retained when their sum is inserted there.

## Off-diagonal chiral contraction

For an ordered triple $I=(a,b,c)$ define

\[
\Gamma_I=\Gamma_a\Gamma_b\Gamma_c,
\qquad
D_{jI}=\delta_{ja}\Gamma_b\Gamma_c
-\delta_{jb}\Gamma_a\Gamma_c
+\delta_{jc}\Gamma_a\Gamma_b.
\]

With one fermion at zero and three at infinity, the stripped chiral spin correlator is

\[
M_{jI}(x)=\frac14\Gamma_I\Gamma_j+\frac x2D_{jI},
\qquad x=\frac z{1-z}.
\tag{3}
\]

The ordinary gamma order in (3) is essential. The RR current approaching the ket acts on the right of the bra three-form matrix. Interchanging $\Gamma_I$ and $\Gamma_j$ changes the relative sign between overlapping and disjoint indices. Diagonal closed-string contractions do not diagnose that error, because the two chiral signs then cancel.

The raised RR derivative now contracts with the single derivative of the $44$ vertex. A momentum contraction would leave that transverse derivative unpaired and vanish. The spin and ghost factors give $(1-z)/z$ in each chiral half. The derivative contraction relative to the common normalization in (2) contributes $2/\alpha'=m^2/2$.

If the left and right derivative indices are $i,k$, the raised polarization is $\Gamma_i^{\mathsf T}t_{F_+}\Gamma_k$. Charge-conjugation algebra therefore gives the trace in the order

\[
\operatorname{tr}_{16}
\left[F_+\Gamma_i M_{jI}(x)
F_-\operatorname{rev}\!\left(M_{lI}(\bar x)\right)\Gamma_k\right],
\tag{4}
\]

where $\operatorname{rev}$ reverses every Clifford product. In particular, the last $\Gamma_k$ cannot be moved through the right spin polynomial. This placement was invisible in the diagonal calculation, where that derivative contracted with a timelike momentum instead.

Let $r_i=-1$ for $i=1,\ldots,4$ and $r_i=1$ for $i=5,\ldots,9$, and let $r_I=\prod_{i\in I}r_i$. Contract (4) with $r_kr_l\Pi_{ij;kl}$ and sum the 84 ordered triples with weight $r_I$. The exact result before the scalar normalization is

\[
\sum_{i,j,k,l,I}r_kr_lr_I\Pi_{ij;kl}
\operatorname{tr}_{16}[\cdots]
=2464\,|1+x|^2.
\tag{5}
\]

The null normalization $1/\sqrt2$ on each $\Gamma^\pm$ is included. Dividing by $\sqrt{44\cdot84}$ and multiplying by $m^2/2$ and $|1-z|^2/|z|^2$ yields

\[
\boxed{\mathcal K^{+,-}_{44,84}(z)
=\mathcal K^{+,-}_{84,44}(z)
=\frac{4\sqrt{231}}3\frac{m^2}{|z|^2}.}
\tag{6}
\]

Swapping the two massive endpoints gives the same closed kernel after its conformal Jacobian. Swapping the two fluxes also gives (6).

There is a useful factorization check on the relative normalization. Replacing the two null matrices by the full $\Gamma^0\Gamma^{1234}$ gives $3696|1+x|^2$ in (5), hence the full-flux on-shell cross residue $2\sqrt{231}m^2$. The corresponding full-flux diagonal residues are $22m^2$ and $42m^2$. Their determinant vanishes and their positive cross entry is exactly $\sqrt{22\cdot42}\,m^2$, as required by the independently calculated first-level coupling through the single $R$ direction. This check fixes a relative sign, not an unknown physical mass correction.

## Complete NSNS matrix

Combining (6) with the two diagonal calculations gives

\[
\boxed{
\mathcal K_{\rm NS}^{+,-}(z)=m^2
\begin{pmatrix}
4/|z|^2&4\sqrt{231}/(3|z|^2)\\
4\sqrt{231}/(3|z|^2)&F_{84}(z)
\end{pmatrix},}
\tag{7}
\]

\[
F_{84}(z)=\frac{
\frac{10}{3}|1-z|^4+5|1-z|^2|1+z|^2+|1+z|^4
}{|z|^4}.
\tag{8}
\]

The matrix is regular at $z=1$. Its angular average, with $r=|z|$, is

\[
\langle\mathcal K_{\rm NS}^{+,-}\rangle_\theta
=m^2\left[
\frac{28}{3}(r^{-4}+1)|84\rangle\langle84|
+r^{-2}\mathsf R_{\rm NS}\right],
\tag{9}
\]

\[
\mathsf R_{\rm NS}
=\begin{pmatrix}4&4\sqrt{231}/3\\4\sqrt{231}/3&52/3\end{pmatrix}.
\]

Both massive-channel logarithmic residues equal $m^2\mathsf R_{\rm NS}$. In the $(B,D)$ basis,

\[
\boxed{\mathsf R_{\rm NS}=32|B\rangle\langle B|
-\frac{32}{3}|D\rangle\langle D|.}
\tag{10}
\]

The negative eigenvalue is allowed: this is a mixed, signed flux contraction, not a positive same-flux norm. In particular, it cannot be replaced by an absolute intermediate-state estimate.

The full-flux factorization check also determines the complementary same-null residue. With the unit null conventions used here,

\[
\mathsf R_{\rm full}=64|B\rangle\langle B|,
\qquad
\mathsf R_{+,+}=\mathsf R_{-,-}
=32|B\rangle\langle B|+\frac{32}{3}|D\rangle\langle D|.
\tag{10a}
\]

Indeed the full $\Gamma^0\Gamma^{1234}$ flux is the sum of the two unit null matrices divided by $\sqrt2$, so its residue is the sum of the same-null and mixed matrices. The $D$ logarithm cancels in that sum, exactly as required by its vanishing full-flux cubic. This cancellation is another reason not to interpret the isolated negative entry in (10) as a physical negative mass correction.

For completeness, the off-level radial coefficient in the same basis is

\[
|84\rangle\langle84|
=\frac1{32}
\begin{pmatrix}21&-\sqrt{231}\\-\sqrt{231}&11\end{pmatrix}_{B,D}.
\tag{11}
\]

Thus even though the on-shell residue is diagonal in $B,D$, the off-level radial part mixes them.

## Finite part and physical combination

On the round three-disc domain of the earlier notes,

\[
\int_{D_\varepsilon}\mathcal K_{\rm NS}^{+,-}\,d^2z
=\frac{112\pi m^2}{3\varepsilon^2}|84\rangle\langle84|
+8\pi m^2\mathsf R_{\rm NS}\log(1/\varepsilon)+o(1).
\tag{12}
\]

The removed disk at one gives only $O(\varepsilon^2)$ because the kernel is regular there. The angular nonzero modes do not contribute to the annulus integral. After subtracting the displayed power and logarithmic terms,

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K_{\rm NS}^{+,-}=0}
\tag{13}
\]

as a two-dimensional matrix. In the $84$ entry, this zero includes the cancellation of the opposite signed reduced-resolvent contributions from relative radial levels $-1$ and $+1$. It is not absence of off-level couplings.

Rescaling the local cutoff coordinates by positive $\rho_0,\rho_\infty$, with their power subtractions transformed consistently, gives

\[
\operatorname{FP}_{\rho}\mathcal K_{\rm NS}^{+,-}
=-4\pi m^2\mathsf R_{\rm NS}\log(\rho_0\rho_\infty).
\tag{14}
\]

There is no $\rho_1$ logarithm in this scalar block. General nonlinear changes of local coordinates can also shift finite terms associated with the power divergences; (14) states only the specified rescalings.

The remaining scale dependence is in the massive channels. Its cancellation belongs with the projected degenerate-state propagation and fluctuation dictionary in the [CCY second-order equation](https://arxiv.org/html/1811.00032v4#S2.SS3.SSS2). The mixed NSNS background still exists and must be included; its absence as a collision logarithm in (7) does not set its finite background matrix to zero. A convention-independent kinetic mass is not obtained by treating (13) as the entire string-field answer.

For a complete Konishi diagonal four-point insertion, Ramond parity removes the cross $B$–$R$ entries with two RR backgrounds. The remaining contribution is one half of the calculated $B$–$B$ kernel plus one half of the external $R$–$R$ kernel. The latter has now been evaluated in [the external RR note](mixed-rr-external.md), including its Lorentz-current descendant terms and the RR kinetic-picture normalization.

## Completed leading Konishi four-point component

Set $v(z)=(1,z^{-1},z^{-2})^{\mathsf T}$. In the common reduced normalization of (2), the two diagonal kernels are

\[
\mathcal K_{BB}=m^2v^\dagger C_Bv,
\qquad
C_B=\begin{pmatrix}
49/8&-49/16&-7/16\\
-49/16&32&-49/16\\
-7/16&-49/16&49/8
\end{pmatrix},
\tag{15}
\]

\[
\mathcal K_{RR}=m^2v^\dagger C_Rv,
\qquad
C_R=\begin{pmatrix}
64/9&-22/9&2/81\\
-22/9&32&-22/9\\
2/81&-22/9&64/9
\end{pmatrix}.
\tag{16}
\]

The first matrix follows by applying (1) to (7). The second is the complete projected external-RR four-point contraction; terms with a pole at $z=1$ cancel. Its on-shell residue agrees with propagation through the single $B$ direction established by the cubic calculation.

For the fixed leading flat primary $K=-(B+R)/\sqrt2$, the combined result is therefore

\[
\boxed{\mathcal K_K^{+,-}=m^2v^\dagger C_Kv,\qquad
C_K=\frac12(C_B+C_R)
=\begin{pmatrix}
953/144&-793/288&-535/2592\\
-793/288&32&-793/288\\
-535/2592&-793/288&953/144
\end{pmatrix}.}
\tag{17}
\]

Both $C_B$ and $C_R$ are real symmetric, strictly diagonally dominant, and have positive diagonal entries. Hence (17) is a positive Gram form for the reduced **unsubtracted** scalar kernel. The physical amplitude carries the common prefactor in (2). This positivity does not survive as a bound on an individual subtraction term, and is not positivity of the completed kinetic mass operator.

The angular average is particularly simple:

\[
\langle\mathcal K_K^{+,-}\rangle_\theta
=m^2\left[\frac{953}{144}(r^{-4}+1)+32r^{-2}\right].
\tag{18}
\]

Its two power divergences and its two on-shell logarithms give

\[
\int_{D_\varepsilon}\mathcal K_K^{+,-}d^2z
=\frac{953\pi m^2}{36\varepsilon^2}
+256\pi m^2\log(1/\varepsilon)+o(1).
\tag{19}
\]

Thus the round Hadamard finite part of the complete leading Konishi four-point component is zero. Under the restricted local-radius changes of (14), its finite part is $-128\pi m^2\log(\rho_0\rho_\infty)$. Opposite off-level radial contributions cancel in this finite prescription; they have not been discarded.

Equation (17) completes the four-point polarization calculation requested here. A scheme-invariant second-order kinetic mass still needs the accompanying NSNS background insertion, the projected first-order state correction, and their common local-coordinate/field convention. The nonzero source variation in the preceding sentence demonstrates why a zero round finite part cannot be identified with a zero physical mass correction. In particular, neither (17) nor (19) derives or fits the scalar coefficient $20/L^2$.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/mixed-nsns-cross.py` for (5); optional arguments `reverse`, `same`, and `full` select the reversed mixed order, one same-null pair, and the full-flux factorization check. The script keeps the current-OPE gamma order and the raised-vertex transpose explicit. The separate [three-form script](mixed-rr-three-form.py) computes (8). These are new four-point contractions; no earlier $44$ computation is rerun by the cross script.
