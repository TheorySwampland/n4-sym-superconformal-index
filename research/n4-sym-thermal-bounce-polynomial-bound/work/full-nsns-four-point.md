# Full-source NSNS scalar four-point matrix

The full Freund–Rubin source gives a nonzero finite four-point matrix on the two NSNS scalar components. In the same reduced full-source convention as the [RR diagonal calculation](rr-full-diagonal-four-point.md),

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K^{\Sigma}_{\rm NS}
=-32\pi m^2|84\rangle\langle84|
=\pi m^2\begin{pmatrix}-21&\sqrt{231}\\\sqrt{231}&-11\end{pmatrix}_{B,D}.}
\tag{1}
\]

The massive-channel residues are $128m^2|B\rangle\langle B|$ at each endpoint, and the background-collision residue is $32m^2\mathbf1_2$. The mixed-only zero therefore does not extend to the full source. These are finite components in an explicit round prescription; the physical string-field conversion and background/local-coordinate terms remain part of their common dictionary.

## Source convention

Let $A=\Gamma^{1234}$ and use the null matrices of [mixed-rr-four-point.md](mixed-rr-four-point.md),

\[
K_\pm=\Gamma^\pm A\slashed p,
\qquad \Gamma^\pm=(\Gamma^0\pm\Gamma^9)/\sqrt2.
\]

This note uses the literal sum at each background puncture,

\[
K_\Sigma=K_++K_-=-\sqrt2mA.
\tag{2}
\]

Thus $\mathcal K^\Sigma$ is the sum of the two same-null and two mixed kernels with their actual source signs. The physical bispinor factor stripped from this convention is the same common $\zeta_B^2/2$ that multiplies a unit-null ordered pair. The older `full` option of `mixed-nsns-cross.py` instead uses $\Gamma^0A$ at both punctures: its reduced kernel is **one half** of $\mathcal K^\Sigma$. This is a change in the stripped source normalization, not a different physical Freund–Rubin field.

All external NSNS scalar vertices retain their established unit normalization and right reflection. The coefficient convention agrees with the full RR matrix: its massive residue and background residue can therefore be compared directly before inserting the common physical amplitude prefactor.

## Full 44 contraction

Set $x=z/(1-z)$. The two-fermion spin factors are

\[
L_{jb}=x\delta_{jb}+\tfrac12\Gamma_j\Gamma_b,
\qquad
R_{ld}=\bar x\delta_{ld}+\tfrac12\Gamma_d\Gamma_l.
\]

Contract $\operatorname{tr}_{16}(K_\Sigma L_{jb}K_\Sigma R_{ld})$ with the exact normalized scalar weight

\[
W_{jb;ld}=\frac{r_lr_d}{44}
\left[\frac{95}{36}\delta_{jl}\delta_{bd}
+\frac{85}{324}\delta_{jb}\delta_{ld}
-\frac19\delta_{jd}\delta_{bl}\right].
\tag{3}
\]

The normalization $\sum_{j,l}W_{jj;ll}=1$ gives the coefficients of $|x|^2,x,\bar x$ immediately: $32,16,16$ in units of $m^2$. For the constant term use $A\Gamma_iA^{-1}=r_i\Gamma_i$ and

\[
\operatorname{tr}_{16}(\Gamma_j\Gamma_b\Gamma_d\Gamma_l)
=16(\delta_{jb}\delta_{dl}-\delta_{jd}\delta_{bl}+\delta_{jl}\delta_{bd}).
\]

The reflected signs cancel on each nonzero contraction. The remaining tensor contraction is

\[
81\frac{95}{36}+81\frac{85}{324}-63\left(-\frac19\right)=242,
\]

and its prefactor $8/44$ gives $44$. Hence the new full-source result is

\[
\boxed{\mathcal K^\Sigma_{44}(z)
=\frac{m^2}{|z|^2}
\left[32|x|^2+16x+16\bar x+44\right].}
\tag{4}
\]

Its residues at zero, one and infinity are $(44,32,44)m^2$. In particular, the collision at one is no longer regular.

For

\[
f(z)=(1,z^{-1},z^{-2},(z-1)^{-1})^{\mathsf T},
\tag{5}
\]

write $\mathcal K_{ab}^\Sigma=m^2f(z)^{\mathsf T}M_{ab}f(\bar z)$. Equation (4) gives

\[
M_{44}=\begin{pmatrix}
0&0&0&0\\0&44&0&-16\\0&0&0&0\\0&-16&0&32
\end{pmatrix}.
\tag{6}
\]

The sign in its cross entries follows from $x/z=-1/(z-1)$.

## Full 84 and cross component

The independent [full three-form calculation](three-form-full-four-point.md) sums the actual overlap classes in the six-fermion correlator. Its full-source coefficients of $|1+2x|^{2t}$ are

\[
(c_0,c_1,c_2,c_3)=(10,45/2,9,1/2),
\tag{7}
\]

including the $t=3$ term that produces the collision at one. Equivalently,

\[
\boxed{M_{84}=\begin{pmatrix}
42&-4&-4&4\\-4&84&0&-16\\-4&0&42&-4\\4&-16&-4&32
\end{pmatrix}.}
\tag{8}
\]

Its endpoint power coefficients are both $42m^2$ and its logarithmic residues are $(84,32,84)m^2$.

The already calculated full $44$–$84$ chiral polynomial is $3696|1+x|^2$ for the unit $\Gamma^0A$ source. Retaining its derivative factor $m^2/2$, external normalization $1/\sqrt{44\cdot84}$, and the factor two from (2) gives

\[
\boxed{\mathcal K^\Sigma_{44,84}
=\mathcal K^\Sigma_{84,44}
=\frac{4\sqrt{231}\,m^2}{|z|^2}.}
\tag{9}
\]

This entry has zero background-collision residue and zero round finite part. The gamma-order and raised-vertex transpose required for (9) are retained in [mixed-nsns-scalar-block.md](mixed-nsns-scalar-block.md); that earlier complete cross contraction is not rerun here.

## Finite integral and local scale

Use

\[
d^2z=2\,d\Re z\,d\Im z,
\qquad
D_\epsilon=\{|z|>\epsilon,\ |z-1|>\epsilon,\ |z|<\epsilon^{-1}\}.
\tag{10}
\]

For the basis (5), the only finite constants needed are the mixed pole integrals

\[
\operatorname{FP}\int f_0(z)f_3(\bar z)d^2z=-2\pi,
\qquad
\operatorname{FP}\int f_2(z)f_3(\bar z)d^2z=2\pi,
\tag{11}
\]

and their transposes. The remaining basis integrals have zero finite constant after their local power and logarithmic divergences are removed. Consequently

\[
\operatorname{FP}\int f^{\mathsf T}Mf\,d^2z
=2\pi[-M_{03}-M_{30}+M_{23}+M_{32}].
\tag{12}
\]

Equations (6), (8) and (9) give finite parts $0,-32\pi m^2,0$, proving (1). The complete asymptotic matrix is

\[
\boxed{
\begin{aligned}
\int_{D_\epsilon}\mathcal K^\Sigma_{\rm NS}\,d^2z
={}&168\pi m^2\epsilon^{-2}|84\rangle\langle84|\\
&+\left[1024\pi m^2|B\rangle\langle B|+128\pi m^2\mathbf1_2\right]
\log(1/\epsilon)\\
&-32\pi m^2|84\rangle\langle84|+o(1).
\end{aligned}}
\tag{13}
\]

The $44$ and $84$ logarithmic coefficients are respectively $480\pi m^2$ and $800\pi m^2$. The separate background-collision contribution is present in both.

Under local radius changes $\rho_0,\rho_1,\rho_\infty$, with the power counterterms changed consistently,

\[
\boxed{\delta\operatorname{FP}\mathcal K^\Sigma_{\rm NS}
=-512\pi m^2|B\rangle\langle B|\log(\rho_0\rho_\infty)
-128\pi m^2\mathbf1_2\log\rho_1.}
\tag{14}
\]

This states the finite change under these specified rescalings, not arbitrary nonlinear local-coordinate changes. The first term belongs to the massive-channel state/stub dictionary; the second belongs to the massless background dictionary. They must be retained separately.

## Bright diagonal and scope

For reference, the full $B$ diagonal matrix is

\[
M_{BB}=\begin{pmatrix}
441/16&-21/8&-21/8&21/8\\
-21/8&128&0&-16\\
-21/8&0&441/16&-21/8\\
21/8&-16&-21/8&32
\end{pmatrix},
\tag{15}
\]

with round finite part $-21\pi m^2$. Combining this with the existing RR diagonal finite part $-16\pi m^2$ gives the reduced four-point finite component

\[
\operatorname{FP}\mathcal K^\Sigma_{(B\pm R)/\sqrt2}
=-\frac{37}{2}\pi m^2.
\tag{16}
\]

Ramond parity excludes a $B$–$R$ matrix element with two RR backgrounds. Equation (16) does not yet include the common physical amplitude prefactor, the fluctuation equation's factor $1/2$, the metric insertion, or the projected-state term. It is a finite component for the fixed leading flat packet, not an extracted mass.

The common source normalization, the nonzero collision residue and the matrix in (1) are now fixed. The local-action/background subtraction must use those same conventions; no finite constant was chosen to reproduce a known Konishi dimension.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/full-nsns-four-point.py`. It evaluates the new full-source $44$ trace from (3), assembles the full $84$ and cross components, and computes the exact kernel, residue and finite matrices. The command exits with code zero and writes [full-nsns-four-point.json](full-nsns-four-point.json). The separate [three-form script](three-form-full-four-point.py) establishes the full $84$ overlap coefficients and finite pole contribution without importing the earlier mixed computation.
