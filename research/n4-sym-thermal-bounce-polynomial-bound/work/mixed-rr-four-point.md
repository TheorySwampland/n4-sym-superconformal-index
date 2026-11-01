# Mixed RR four-point component

The mixed constant-five-form four-point integrand can be calculated explicitly for the normalized, reflected $44\otimes44$ NSNS scalar at the first massive level. Its reduced spinor trace is $4m^2/|z|^2$ per ordered pair of unit null fluxes. The only divergences are the two on-shell massive-channel logarithms. The finite component after round three-disc Hadamard subtraction is exactly zero, and its change under independent local subtraction scales is also explicit. This is a calculated component in a specified subtraction prescription; it does not set the complete physical quadratic Konishi operator to zero.

## Vertex and flux convention

Use Lorentz signature $(-,+,\ldots,+)$ and massive rest momentum $p=(m,\mathbf0)$, with $m^2=4/\alpha'$. Write

\[
A=\Gamma^{1234},\qquad G=\Gamma^{09},\qquad
\Gamma^\pm=\frac{\Gamma^0\pm\Gamma^9}{\sqrt2},\qquad
K_\pm=\Gamma^\pm A\slashed p
=-\frac m{\sqrt2}(1\pm G)A.
\tag{1}
\]

Thus $G^2=A^2=1$, $[G,A]=0$, and $K_+K_-=K_-K_+=0$. The sign of $\slashed p$ in (1) is a convention for the incoming momentum; all displayed traces are quadratic in it.

The conventional physical flux is

\[
F=F_++F_-,\qquad
F_\pm=\frac f2(e^0\pm e^9)\wedge(e^{1234}\pm e^{5678}).
\]

In the positive-chirality BMP convention of [konishi-flux-normalization.md](konishi-flux-normalization.md), its bispinors are

\[
t_{F_0}=\zeta_B C^\dagger i\Gamma^{01234},\qquad
t_{F_\pm}=\frac{\zeta_B}{\sqrt2}C^\dagger i\Gamma^\pm A,
\qquad |\zeta_B|=\frac{\sqrt{\alpha'}|f|}{16\pi}.
\tag{2}
\]

The reduced traces below use unit $\Gamma^\pm A$ and therefore omit the factor $\zeta_B^2/2$ per ordered pair in (2). The common RR phase and ghost/picture normalization can instead be fixed by the same-null amplitude below. The two mixed orderings are retained separately until the final background expansion.

Put the ket NSNS vertex at zero, its bra at infinity, a raised RR vertex at one, and an unraised RR vertex at $z$. Their pictures are $(-1,-1)$, $(-1,-1)$, $(1/2,1/2)$, and $(-1/2,-1/2)$. The free spin correlator and the conversion of this amplitude into the modified amplitude are given in [Cho–Collier–Yin, equations (2.34)–(2.36), (3.14)–(3.15)](https://arxiv.org/html/1811.00032v4#S3.SS2).

At zero RR momentum, the derivative in each raised RR chiral vertex must contract with the massive momentum exponential. A contraction with a massive transverse derivative would leave its partner to contract with a purely timelike momentum, giving zero. The two massive derivatives therefore contract with each other. This establishes the reduction to the spin correlator without dropping an extra first-level derivative term.

## Rational kernel

For spatial vector indices $j,b=1,\ldots,9$, strip the common factors from the chiral correlator and define

\[
x=\frac z{1-z},\qquad
L_{jb}(x)=x\delta_{jb}+\frac12\Gamma_j\Gamma_b.
\]

The right-moving transpose reverses the gamma order. The ordered mixed trace is consequently

\[
\mathcal T_{jb;ld}(x,\bar x)
=\operatorname{tr}_{16}\left[
K_+L_{jb}(x)K_-
\left(\bar x\delta_{ld}+\frac12\Gamma_d\Gamma_l\right)
\right].
\tag{3}
\]

The full reduced integrand is $|z|^{-2}\mathcal T$. The trace has the form $a|x|^2+bx+c\bar x+d$. Since the adjacent products $K_+K_-$ and $K_-K_+$ vanish, cyclicity gives $a=b=c=0$ for any polarization contraction of (3). Only the two-fermion gamma terms remain.

As a simple nonzero example, take a normalized leading-spin polarization $e^{\otimes4}$ with $e=(e_1+ie_9)/\sqrt2$, and the conjugate bra. Then $L=P_e+x$, where $P_e=(1-i\Gamma^{19})/2$, and the right factor is $1-P_e+\bar x$. Direct Clifford multiplication gives

\[
\operatorname{tr}_{16}[K_+P_eK_-(1-P_e)]=4m^2.
\tag{4}
\]

For $e=(e_1+ie_2)/\sqrt2$, the entire mixed trace is zero. A normalization check uses the same-null $+$ pair and this latter polarization:

\[
\operatorname{tr}_{16}[K_+(P_e+x)K_+(1-P_e+\bar x)]
=8m^2(2|x|^2+x+\bar x),
\tag{5}
\]

which reproduces the rational polynomial in the cited equation (3.14).

## Reflected scalar projection

The normalized scalar component used in the Konishi construction has polarization

\[
\epsilon_{ij;kl}=\frac{r_kr_l}{\sqrt{44}}\Pi_{ij;kl},\qquad
\Pi_{ij;kl}=\frac12(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})
-\frac19\delta_{ij}\delta_{kl},
\]

where $r_i=-1$ for $i=1,\ldots,4$ and $r_i=1$ for $i=5,\ldots,9$. After contracting the massive derivative pairs, the remaining fermion polarization weight is

\[
\begin{aligned}
W_{jb;ld}
&=\frac{r_lr_d}{44}\sum_{i,k=1}^9\Pi_{ij;kl}\Pi_{ib;kd}\\
&=\frac{r_lr_d}{44}\left[
\frac{95}{36}\delta_{jl}\delta_{bd}
+\frac{85}{324}\delta_{jb}\delta_{ld}
-\frac19\delta_{jd}\delta_{bl}\right].
\end{aligned}
\tag{6}
\]

The state normalization is checked by $\sum_{j,l}W_{jj;ll}=1$. The scalar coefficient is obtained by contracting (3) with (6), not by selecting a single polarization tensor entry.

The term proportional to $\delta_{jb}\delta_{ld}$ vanishes. For the other two terms, gamma anticommutation combines their coefficients and gives

\[
d_{44}=-\frac1{64}\sum_{j\ne b}r_jr_b
\operatorname{tr}_{16}
\left[K_+\Gamma_j\Gamma_bK_-\Gamma_j\Gamma_b\right].
\tag{7}
\]

Only the ordered pairs $(j,b)=(i,9)$ and $(9,i)$, $i=1,\ldots,8$, survive. Each trace after multiplication by $r_jr_b$ is $-16m^2$. There are sixteen such pairs, so

\[
\boxed{(a,b,c,d)_{44}=(0,0,0,4m^2),\qquad
\mathcal K_{44}^{+,-}(z)=\frac{4m^2}{|z|^2}.}
\tag{8}
\]

The reverse flux ordering gives the same answer. Removing the right reflection makes the eight terms of opposite sign cancel and gives zero; that untwisted scalar is a different external state.

## Amplitude normalization and channel residue

For an absolute calibration, use the same-null CCY amplitude (5). With their metric-frequency parameters $\mu_\pm$, conventional five-form coefficients are $4\mu_\pm$. At massive rest, $k_-^2=m^2/2$. Their equation (3.14) therefore fixes the common reduced-trace prefactor to $-\alpha'^2\mu_a\mu_b/(32\pi)$. External wavefunction overlap is suppressed below. Equation (8) gives the ordered component

\[
\mathcal A_{44}^{+,-}
=-\frac{\alpha'^2m^2\mu_+\mu_-}{8\pi}
\int\frac{d^2z}{|z|^2}.
\tag{9}
\]

For the split physical flux in (2), $\mu_+=\mu_-=f/(4\sqrt2)$. The sum of the two ordered components is

\[
\mathcal A_{44}^{\times}
=-\frac{\alpha'^2m^2f^2}{128\pi}
\int\frac{d^2z}{|z|^2}.
\tag{10}
\]

These are coefficients in the quadratic four-point amplitude. The fluctuation equation contains an additional factor $1/2$ multiplying its four-point term. Equivalently, its mixed coefficient is the single ordered value because the two ordered values agree. The first-order degenerate-state correction in that equation must still be retained separately.

The measure is $d^2z=|dz\wedge d\bar z|=2\,d\operatorname{Re}z\,d\operatorname{Im}z$. For the reduced trace in (8), the logarithmic residues at zero and infinity are both $4m^2$, while the residue at one is zero. Thus the nonzero logs describe projected massive RR propagation; there is no massless RR-collision log in this particular matrix element. This does not remove the mixed NSNS background computed in [cross-flux-backreaction.md](cross-flux-backreaction.md).

## Subtracted finite component

Define the explicit domain

\[
D_\varepsilon=\{|z|>\varepsilon,\ |z-1|>\varepsilon,\ |z|<\varepsilon^{-1}\}.
\]

The annulus integral of $|z|^{-2}$ is $8\pi\log(1/\varepsilon)$. Removing the disk around one changes it by $O(\varepsilon^2)$, since this integrand is bounded there. Therefore

\[
\int_{D_\varepsilon}\mathcal K_{44}^{+,-}\,d^2z
=32\pi m^2\log(1/\varepsilon)+o(1),
\qquad
\boxed{\operatorname{FP}_{\rm round}\mathcal K_{44}^{+,-}=0.}
\tag{11}
\]

The corresponding finite parts of (9) and (10) vanish as well. This is a subtraction of a nonzero calculated correlator, not an inference from a small flux or a missing interaction.

There is also a channel interpretation: around either zero or infinity, the exact kernel contains only the logarithmic on-shell radial power. No higher radial powers survive in this particular mixed matrix element, and the remaining collision point is regular. After its physical on-shell block is subtracted, the radial remainder vanishes in the stated global round prescription. This describes a signed matrix element; it does not say that every off-level intermediate-state coupling vanishes or provide an absolute resolvent bound.

More generally, use local coordinates $q_0=z$, $q_1=z-1$, $q_\infty=1/z$ and excise $|q_j|<\rho_j\varepsilon$. For a rational kernel $|z|^{-2}(a|x|^2+bx+c\bar x+d)$, its local log residues are $d$, $a$, and $a-b-c+d$. Relative to the round subtraction its finite part changes by

\[
-4\pi\left[d\log\rho_0+a\log\rho_1
+(a-b-c+d)\log\rho_\infty\right].
\tag{12}
\]

In particular, the finite reduced trace (8) is $-16\pi m^2\log(\rho_0\rho_\infty)$. Equation (12) displays the finite local-coordinate dependence that cannot be suppressed when matching a string-field background and fluctuation dictionary.

The round prescription removes exactly the on-shell logarithms singled out by the CCY modified amplitude. Identifying its finite part with a chosen complete SFT integration slice requires the accompanying finite vertex and background convention. No convention-independent physical mass is extracted from (11).

## Scope and reproduction

The datum in this note is the exact mixed rational kernel for the normalized reflected $44\otimes44$ component, its two channel residues, and its finite part in an explicit subtraction scheme. The subsequent [complete leading Konishi calculation](mixed-nsns-scalar-block.md) combines the $84$ NSNS component, interference, and external RR component. The second-order background and degenerate-state corrections and their common dictionary remain necessary for a physical mass. None of them is determined by setting the finite component (11) to zero.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/mixed-rr-four-point.py`. It uses exact rational Clifford algebra, checks all $9^4$ scalar-projector contractions, reproduces the same-null calibration polynomial, and computes both reflected and untwisted scalar traces.
