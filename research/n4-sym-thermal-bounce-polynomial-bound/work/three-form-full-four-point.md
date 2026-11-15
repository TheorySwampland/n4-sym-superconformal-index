# Full-flux three-form diagonal four-point component

For the unit reflected NSNS $84\otimes84$ scalar, the full Freund–Rubin source has round finite part

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K^{0,0}_{84,84}
=-32\pi m^2.}
\tag{1}
\]

The massive-channel logarithmic residues are $84m^2$ at both zero and infinity, and the background-collision residue at one is $32m^2$. These are the full-source reduced quantities, in the same source normalization as [rr-full-diagonal-four-point.md](rr-full-diagonal-four-point.md). The mixed-only zero cannot be used for this diagonal entry.

## Full source and intersection count

Retain the normalized scalar, six-fermion correlator and gamma convention of [mixed-rr-three-form.md](mixed-rr-three-form.md). In particular,

\[
|84\rangle=\frac1{\sqrt{84}}\sum_{|I|=3}r_I|I\rangle_L|I\rangle_R,
\quad
K_\pm=-\frac m{\sqrt2}(1\pm\Gamma^{09})A,
\quad A=\Gamma^{1234}.
\tag{2}
\]

The full source is

\[
\boxed{K_0=K_++K_-=-\sqrt2mA.}
\tag{3}
\]

A unit $\Gamma^0A$ source would instead give $-mA$ in this raised kernel, so its quadratic kernel and every integral below are exactly one half of the displayed full-source values. This factor is separate from external-state normalization.

For ordered triples $I,J$, let $t=|I\cap J|$ and $C_{IJ}=\Gamma_I\Gamma_J$. The reflected full trace is independent of the pair:

\[
r_Ir_J\operatorname{tr}_{16}(K_0C_{IJ}K_0C_{IJ}^\dagger)
=32m^2.
\tag{4}
\]

Unlike the mixed-null trace, there is no exclusion based on membership of direction nine. The number of ordered pairs at intersection $t$ is

\[
N_t=\binom93\binom3t\binom6{3-t},
\qquad (N_0,N_1,N_2,N_3)=(1680,3780,1512,84).
\tag{5}
\]

These counts sum to $84^2$. Multiplication by the two six-fermion factors $1/8$ and the scalar normalization $1/84$ gives coefficients

\[
\frac{32N_t}{64\cdot84}
=\left(10,\frac{45}{2},9,\frac12\right).
\tag{6}
\]

Thus no new Clifford sum or repetition of the mixed-channel check is required: (4)–(6) directly count the complete full-source contraction.

## Complete kernel

With $x=z/(1-z)$, the reduced kernel is

\[
\begin{aligned}
\mathcal K^{0,0}_{84,84}(z,\bar z)
=\frac{m^2}{|z|^4}\Bigg[&10|1-z|^4
+\frac{45}{2}|1-z|^2|1+z|^2\\
&+9|1+z|^4
+\frac{|1+z|^6}{2|1-z|^2}\Bigg].
\end{aligned}
\tag{7}
\]

The last term contains the nonzero background collision. For the common rational basis

\[
f(z)=\left(1,z^{-1},z^{-2},(z-1)^{-1}\right),
\]

the four holomorphic factors multiplying the coefficients (6) have coefficient vectors

\[
v_0=(1,-2,1,0),\quad v_1=(-1,0,1,0),\quad
v_2=(1,2,1,0),\quad v_3=(-1,4,1,-8).
\tag{8}
\]

For example,

\[
\frac{(1+z)^3}{z^2(1-z)}=-1+\frac4z+\frac1{z^2}-\frac8{z-1}.
\]

Consequently

\[
\boxed{\mathcal K^{0,0}_{84,84}=m^2f(z)^{\mathsf T}M_{84}f(\bar z),
\qquad
M_{84}=\begin{pmatrix}
42&-4&-4&4\\
-4&84&0&-16\\
-4&0&42&-4\\
4&-16&-4&32
\end{pmatrix}.}
\tag{9}
\]

The matrix is the exact weighted sum $\sum_tc_tv_tv_t^{\mathsf T}$ with (6). All three collision regions are retained.

## Local residue

At zero, the leading power coefficient is $42m^2$ and the radial logarithmic coefficient is $84m^2$. At one, the only radial logarithmic term is $32m^2/|z-1|^2$. At infinity, use the local coordinate $w=1/z$ and include the measure Jacobian. The leading power is again $42m^2$, while the logarithmic coefficient is

\[
m^2(M_{11}+M_{33}+M_{13}+M_{31})
=m^2(84+32-16-16)=84m^2.
\tag{10}
\]

In particular, reading only $M_{11}$ at infinity happens to give the right answer here because the other three entries cancel; their cancellation is part of the full kernel. The equality of the two massive residues also follows from the inversion relation of (7).

## Round finite integral

Use

\[
d^2z=2\,d\Re z\,d\Im z,
\quad
D_\epsilon=\{|z|>\epsilon,\ |z-1|>\epsilon,\ |z|<\epsilon^{-1}\}.
\tag{11}
\]

The rational-basis integrals give

\[
\operatorname{FP}\int f_0(z)f_3(\bar z)d^2z=-2\pi,
\qquad
\operatorname{FP}\int f_2(z)f_3(\bar z)d^2z=2\pi,
\tag{12}
\]

and the same values with $z,\bar z$ interchanged. Their radial derivation is direct: the first receives angular mode $-1$ only at $|z|<1$, while the second receives $|z|^{-4}$ only at $|z|>1$. The small excluded disk about one gives no finite constant for these locally integrable cross terms. All other basis products have zero finite constant after their power or logarithmic divergence is subtracted in (11).

Thus

\[
\operatorname{FP}\int\mathcal K^{0,0}_{84,84}d^2z
=2\pi m^2[-M_{03}-M_{30}+M_{23}+M_{32}]
=-32\pi m^2.
\tag{13}
\]

The complete asymptotic is

\[
\boxed{\int_{D_\epsilon}\mathcal K^{0,0}_{84,84}d^2z
=168\pi m^2\epsilon^{-2}
+800\pi m^2\log(1/\epsilon)
-32\pi m^2+o(1).}
\tag{14}
\]

The logarithmic coefficient is $4\pi m^2(84+32+84)$, including the massless-background collision.

If the local radii become $\rho_0\epsilon$, $\rho_1\epsilon$ and $(\rho_\infty\epsilon)^{-1}$, subtract the power term $84\pi m^2(\rho_0^{-2}+\rho_\infty^{-2})\epsilon^{-2}$. The finite shift is then

\[
\boxed{\delta\operatorname{FP}
=-336\pi m^2\log(\rho_0\rho_\infty)
-128\pi m^2\log\rho_1.}
\tag{15}
\]

The massive and background terms belong to different parts of the state/local-coordinate dictionary. The factor $1/2$ in the quadratic fluctuation equation and the physical flux normalization have not been folded into (13)–(15).

## Reproduction and scope

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/three-form-full-four-point.py`. The new exact computation uses the full pair count (5), constructs (9) from four finite coefficient vectors, and derives the collision coefficients and finite part. It exits with code zero. It neither imports nor reruns the earlier mixed Clifford calculation.

The script's `full_kernel_data()` returns the counts, coefficients, rational matrix, residue dictionary, and integral coefficients. Loading it with `runpy.run_path` defines this function without executing the verification command, allowing the full NSNS matrix assembly to consume the same source normalization.

Equation (13) is a definite modified four-point component in the stated round scheme. It must be combined with the canonical state correction, metric source and background subtraction in that same scheme before extracting a physical quadratic eigenvalue. The local collision term is nonzero and cannot be inferred from the regular mixed-only kernel.
