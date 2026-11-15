# Full-flux diagonal RR four-point component

The full Freund–Rubin source has a nonzero diagonal RR four-point finite component. In the same reduced canonical convention as [mixed-rr-external.md](mixed-rr-external.md), the round finite part is

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K^{0,0}_{RR}
=-16\pi m^2.}
\tag{1}
\]

The massive-channel radial logarithmic residues are $128m^2$ each, and the background-collision residue is $32m^2$. Thus the full-flux diagonal calculation cannot inherit the mixed-only zero or omit the background-collision dictionary.

## Exact rational kernel

The source at both background punctures is $F_0=F_++F_-$. With $f(z)=(1,z^{-1},z^{-2},(z-1)^{-1})$, the explicit all-unraised Ward contraction gives

\[
\boxed{\mathcal K^{0,0}_{RR}(z,\bar z)
=m^2f(z)^{\mathsf T}
\begin{pmatrix}
256/9&-2&-14/9&2\\
-2&128&0&-16\\
-14/9&0&256/9&-2\\
2&-16&-2&32
\end{pmatrix}f(\bar z).}
\tag{2}
\]

The two self-null and two mixed terms enter with their actual full-source signs. The canonical external RR normalization and analytic massive-bra sign are inherited unchanged from the completed diagonal mixed component. No vanishing-residue approximation was made.

## Round finite integral

Use the same measure and three-disc domain,

\[
d^2z=2\,d\Re z\,d\Im z,
\qquad D_\epsilon=\{|z|>\epsilon,\ |z-1|>\epsilon,\ |z|<\epsilon^{-1}\}.
\tag{3}
\]

For the basis above, the only nonzero finite cross integrals are

\[
\operatorname{FP}\int f_0(z)f_3(\bar z)d^2z
=\operatorname{FP}\int f_3(z)f_0(\bar z)d^2z=-2\pi,
\]

\[
\operatorname{FP}\int f_2(z)f_3(\bar z)d^2z
=\operatorname{FP}\int f_3(z)f_2(\bar z)d^2z=2\pi.
\tag{4}
\]

These follow directly by expanding $(\bar z-1)^{-1}$ on the two radial regions. For example, the first integral receives the constant angular mode $-1$ only at $|z|<1$, while $z^{-2}(\bar z-1)^{-1}$ receives $r^{-4}$ only at $|z|>1$. The small disk about one has zero contribution to these analytic cross terms. The remaining basis integrals have zero finite constant after their indicated power or logarithmic divergence is subtracted.

Consequently a coefficient matrix $M$ has finite part $2\pi[-M_{03}-M_{30}+M_{23}+M_{32}]$. Applying this to (2) gives (1). More explicitly,

\[
\int_{D_\epsilon}\mathcal K^{0,0}_{RR}d^2z
=\frac{1024\pi m^2}{9}\epsilon^{-2}
+1152\pi m^2\log(1/\epsilon)
-16\pi m^2+o(1).
\tag{5}
\]

The logarithmic coefficient is $4\pi m^2(128+32+128)$; it includes the background collision at one.

If the local cutoff radii become $\rho_0\epsilon$, $\rho_1\epsilon$ and $(\rho_\infty\epsilon)^{-1}$, with their power counterterms adjusted consistently, the finite change is

\[
\boxed{\delta\operatorname{FP}
=-512\pi m^2\log(\rho_0\rho_\infty)
-128\pi m^2\log\rho_1.}
\tag{6}
\]

The two parts belong to different entries of the field/local-coordinate dictionary. The established massive-channel compensation does not by itself remove the final term.

## Product-background stub term

The product TT background has $\Box h^{\rm TT}=8kJ_{\rm prod}$. Its common stub change is therefore

\[
r^{2L_0}h^{\rm TT}
=h^{\rm TT}-4\alpha'k\log r\,J_{\rm prod}.
\tag{7}
\]

Since $(J_{\rm prod})_{00}=-1$, the constant metric insertion in (7) has raw normalized rest scalar contribution

\[
-\delta h_{00}m^2=-16k\log r.
\tag{8}
\]

This is nonzero, unlike the earlier mixed representative with $J_{00}=0$. Equations (6)–(8) identify the terms that must be paired in a single massless-background subtraction prescription. The relation between the reduced four-point normalization, the background local coordinate and the physical quadratic fluctuation coefficient must be retained explicitly; no extra finite constant is chosen here to reproduce a mass.

## Reproduction and scope

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-full-diagonal-four-point.py`. It reuses the established chiral Ward tensor but evaluates only the new full-source diagonal contraction, without rerunning the earlier mixed or $W$–$R$ contractions. Gaussian-integer checks give the rational matrix (2), and the command exits with code zero.

Equation (1) is a definite round finite component in a specified reduced convention. It is not yet the complete physical quadratic RR diagonal and cannot be combined with a different field, coordinate or stub convention by adding numbers alone.
