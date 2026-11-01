# Local energy chessboard obstruction

An exact finite quantum model distinguishes an interior-block chessboard estimate from a bound on the physical block energy. A source that includes the block's share of crossing bonds is not confined to a reflection half-algebra. Even for two coupled oscillators, its centered affine Gibbs functional cannot be bounded by the corresponding volume fraction of homogeneous thermal pressure. The obstruction is a genuine local vacuum response, before any continuum ultraviolet limit.

## Model

Take two canonical oscillators, with $[q_i,p_j]=i\delta_{ij}$, and

\[
H=\frac12(p_1^2+p_2^2)
+\frac{a^2}{2}(q_1^2+q_2^2)
+\frac{\kappa}{2}(q_1-q_2)^2,
\qquad a>0,\quad\kappa>0.
\tag{1}
\]

Reflection exchanges sites $1$ and $2$. Its physical half-bond energy is

\[
h_1=\frac12p_1^2+\frac{a^2}{2}q_1^2
+\frac{\kappa}{4}(q_1-q_2)^2,
\qquad h_2=\vartheta h_1,\qquad h_1+h_2=H.
\tag{2}
\]

All three terms in $h_1$ are positive. In particular, this example does not rely on an improved stress tensor with an indefinite local density. A finite oscillator occupation cutoff gives finite Hermitian matrices; the formulas below are the convergent oscillator-cutoff limit at fixed two-site spatial regulator. Strict inequalities persist for sufficiently large cutoffs.

Let $q_\pm=(q_1\pm q_2)/\sqrt2$, and similarly for $p_\pm$. The normal frequencies are $a$ and

\[
b=\sqrt{a^2+2\kappa}>a,
\qquad E_0=\frac{a+b}{2}.
\]

The local energy decomposes as

\[
h_1=\frac H2+D,
\qquad
D=\frac12(p_+p_-+a^2q_+q_-).
\tag{3}
\]

Acting on the normal-mode vacuum, $D$ creates exactly one quantum in each mode:

\[
D|0,0\rangle=d\,|1,1\rangle,
\qquad
d=\frac{a-b}{4}\sqrt{\frac ab},
\qquad
d^2=\frac{a(a-b)^2}{16b}>0.
\tag{4}
\]

For example, the pair-creation coefficients of $p_+p_-$ and $a^2q_+q_-$ are $-\sqrt{ab}/2$ and $a^2/(2\sqrt{ab})$, respectively. Their sum and the factor $1/2$ in (3) give (4).

## Failure of homogeneous pressure transfer

Define the affine source and homogeneous source at the same dimensionless parameter $t$ by

\[
F_1(t)=\frac{\operatorname{Tr}e^{-\beta(H-th_1)}}{\operatorname{Tr}e^{-\beta H}},
\qquad
F_H(t)=\frac{\operatorname{Tr}e^{-\beta(1-t)H}}{\operatorname{Tr}e^{-\beta H}}.
\tag{5}
\]

Reflection symmetry gives $\langle h_1\rangle_\beta=\langle H\rangle_\beta/2$, so the proposed inequality

\[
\log F_1(t)\stackrel{?}{\leq}\frac12\log F_H(t)
\tag{6}
\]

has equal value and slope on both sides at zero. It would therefore imply the same inequality for the second derivatives at zero.

Let $E_0(t)$ be the ground energy of $H-th_1$. Ordinary nondegenerate eigenvalue perturbation theory and (4) give

\[
E_0'(0)=-\frac{E_0}{2},
\qquad
E_0''(0)=-\frac{2d^2}{a+b}.
\tag{7}
\]

Equivalently, the zero-temperature spectral contribution to the Duhamel susceptibility is the same positive matrix-element sum. Consequently,

\[
\left.\frac{d^2}{dt^2}\log F_1(t)\right|_{t=0}
=\frac{2\beta d^2}{a+b}+o(\beta)
=\frac{\beta a(a-b)^2}{8b(a+b)}+o(\beta)
\quad (\beta\to\infty).
\tag{8}
\]

The homogeneous susceptibility, by contrast, is

\[
\left.\frac{d^2}{dt^2}\log F_H(t)\right|_{t=0}
=\beta^2\operatorname{Var}_\beta(H)
=\beta^2\left[
\frac{a^2e^{-\beta a}}{(1-e^{-\beta a})^2}
+\frac{b^2e^{-\beta b}}{(1-e^{-\beta b})^2}
\right].
\tag{9}
\]

It tends to zero exponentially. Thus (6) fails for sufficiently large but finite $\beta$ and sufficiently small nonzero $t$. This is already a finite-volume counterexample, with stable positive oscillator Hamiltonians and a positive local energy operator. The mechanism is absent only at $\kappa=0$, when $a=b$ and the two site energies commute independently with $H$.

## What a reflection step actually copies

Write a lattice Hamiltonian as

\[
H=\sum_{B=1}^{M}H_B+H_{\mathrm{cross}},
\]

where each $H_B$ belongs to one disjoint block algebra and $H_{\mathrm{cross}}$ contains the bonds between blocks. A block-algebra chessboard estimate, when its reflection-positivity assumptions hold, disseminates $H_B$ to $\sum_BH_B$. Its comparison partition function is therefore

\[
Z_{\mathrm{tile}}(t)
=\operatorname{Tr}\exp\left[-\beta\left((1-t)\sum_BH_B+H_{\mathrm{cross}}\right)\right],
\tag{10}
\]

not $Z((1-t)\beta)$. The physical source (2) instead includes a share of a crossing bond and does not belong to a single site algebra. The two source prescriptions cannot be interchanged in the reflection argument.

If $H_{\mathrm{cross}}\geq0$ and $0\leq t<1$, then

\[
(1-t)\sum_BH_B+H_{\mathrm{cross}}
=(1-t)H+tH_{\mathrm{cross}}\geq(1-t)H.
\]

Monotonicity of the partition trace in the Hamiltonian gives $Z_{\mathrm{tile}}(t)\leq Z((1-t)\beta)$. This can provide an uncentered upper bound for the interior-block source. Its slope is different from the slope of the homogeneous bound:

\[
\beta\langle H_B\rangle_\beta
=\frac\beta M\bigl(\langle H\rangle_\beta-\langle H_{\mathrm{cross}}\rangle_\beta\bigr).
\tag{11}
\]

After centering, a positive term proportional to $t\langle H_{\mathrm{cross}}\rangle_\beta/M$ remains. This comparison does not yield the quadratic centered estimate in [real-source-moment.md](real-source-moment.md). Moreover, the positivity assumption on the chosen crossing-bond decomposition must be checked; the reflection-positive split often moves the bond's on-site pieces into $H_B$, leaving an indefinite cross term.

## Subtraction

Subtracting the unperturbed vacuum energy from $H$, and $E_0/2$ from $h_1$, changes (5) only by a linear source factor. It leaves (8) unchanged. To remove the local vacuum curvature one would instead subtract the full source-dependent ground energy $E_0(t)$. That is a nonlinear source counterterm. The resulting ratio is no longer automatically a positive-measure moment-generating function, even though the original affine Gibbs functional has the finite-matrix BMV property.

The example therefore identifies both points that a continuum proof must address: crossing bonds in the reflection transfer, and positivity after nonlinear vacuum subtraction. It does not exclude a source-specific SYM inequality with additional terms, nor does it establish a bound for local multistress OPE packets.
