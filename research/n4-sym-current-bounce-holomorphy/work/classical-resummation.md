# Classical current resummation and planar mixing

The exact classical current provides a complete example in which an infinite momentum-space OPE fixes an exponentially small spectral sector through Borel singularities. Every thermal inverse-frequency coefficient is real, yet their resummation produces the oscillation responsible for the bounce. This calculation also exposes a limitation of dropping protected multitrace terms before the thermal planar limit: anomalous dimensions that vanish with \(N\) can multiply thermally enhanced one-point functions and leave finite logarithmic contributions. The calculation does not establish finite-coupling Borel summability or the exact current mixing coefficients.

## Convention

Use \(\beta=1\), \(A=\pi^3/12\), and the current normalization in [the classical benchmark](classical-benchmark.md). The retarded convention agrees with [the current tensor calculation](current-tensor.md):

\[
R(t)=-i\theta(t)\int d^3x\,
\langle[j_1(t,\mathbf x),j_1(0)]\rangle,
\qquad
G_R(\nu)=\int_0^\infty dt\,e^{i\nu t}R(t).
\]

Consequently \(\rho(\nu)=-2\operatorname{Im}G_R(\nu+i0)\) and the separated vacuum response is \(R_{\rm vac}(t)=4A/(\pi t^3)\) for \(t>0\). With the positive Euclidean spatial-current convention, \(G_R(iq)=-G_E(q)\), modulo contact terms. These signs are the opposite of the retarded convention in [A thermal product formula, section 9.2](../input/arxiv-2304.12339v2/source/submission.tex); the spectral response and two-sided function are unchanged.

The exact retarded frequency function in these conventions is

\[
G_R(\nu)=\frac A\pi\left\{
2\pi i\nu+\nu^2\left[
\psi\!\left(\frac{(1-i)\nu}{4\pi}\right)
+\psi\!\left(-\frac{(1+i)\nu}{4\pi}\right)
\right]\right\},
\]

up to local contact terms. Its imaginary part gives exactly

\[
\rho_\infty(\nu)=
\frac{2A\nu^2\sinh(\nu/2)}{\cosh(\nu/2)-\cos(\nu/2)}.
\]

## Exact positive time response

Define

\[
S_2(u)=\sum_{n=1}^{\infty}n^2e^{-nu}
=\frac{e^{-u}(1+e^{-u})}{(1-e^{-u})^3},
\qquad \operatorname{Re}u>0.
\]

The two lower-half-plane QNM families are \(\nu_n^+=2\pi(1-i)n\) and \(\nu_n^-=-2\pi(1+i)n\). Taking their digamma residues and using the Fourier kernel \(e^{-i\nu t}\) gives, for \(t>0\),

\[
\boxed{
R_\infty(t)=16iA\pi^2\left[
(1+i)S_2\bigl(2\pi(1+i)t\bigr)
-(1-i)S_2\bigl(2\pi(1-i)t\bigr)
\right].
}
\]

The residue sum converges absolutely at positive real \(t\). The rational expression for \(S_2\) supplies its meromorphic continuation; the use of QNMs here follows from the exact digamma function, not from a conjectured asymptotic spectrum. The vacuum term at the origin is \(4A/(\pi t^3)\).

Expanding \(S_2\), or equivalently twice differentiating the Bernoulli series for \((e^u-1)^{-1}\), yields

\[
\boxed{
R_\infty(t)=\frac{4A}{\pi t^3}
-\frac{4A}{\pi}\sum_{p=1}^{\infty}
(-1)^p4^p(4p-1)(4p-2)\zeta(4p)\,t^{4p-3}.
}
\]

Write the regular coefficient as

\[
r_p=-\frac{4A}{\pi}(-1)^p4^p(4p-1)(4p-2)\zeta(4p).
\]

Every \(r_p\) is nonzero. For example, \(r_1=16A\pi^3/15\). The nearest nonzero singularities are at \((\pm1\pm i)/2\), so this series has radius exactly \(1/\sqrt2\). Its large-order growth, \(|r_p|\sim(4A/\pi)4^p(4p-1)(4p-2)\), gives the same radius directly.

At each first-quadrant point

\[
t_n=\frac{n(1+i)}2,\qquad n\geq1,
\]

the principal part is

\[
\operatorname{PP}_{t=t_n}R_\infty(t)
=\frac{2A}{\pi(t-t_n)^3}.
\]

There are no lower-order Laurent poles. The first point \(t_1=(1+i)/2\) maps to the specified two-sided bounce by \(z=t_1+i/2=1/2+i\). Indeed, \(R(t)=-i[C(t+i/2)-C(t-i/2)]\) on the appropriate positive-time continuation, consistent with the principal part \(2iA/[\pi(z-z_b)^3]\) of the two-sided response.

## Factorial momentum expansion

Let

\[
\delta R(t)=R_\infty(t)-\frac{4A}{\pi t^3},
\qquad
L(q)=\int_0^\infty dt\,e^{-qt}\delta R(t),
\qquad q>0.
\]

This integral converges at both ends: \(\delta R(t)=O(t)\) near zero and \(\delta R(t)=O(t^{-3})\) at large positive time. It represents the thermal part of \(G_R(iq)\) in a contact convention fixed by the subtraction. The usual Euclidean thermal response is \(-L(q)\). This is a diagnostic decomposition, not a redefinition or frequency-dependent normalization of the target observable.

Watson's expansion gives

\[
L(q)\sim\sum_{p=1}^{\infty}\frac{e_p}{q^{4p-2}},
\qquad
e_p=r_p\Gamma(4p-2)
=-\frac{4A}{\pi}(-1)^p4^p(4p-1)!\zeta(4p).
\]

Equivalently, in terms of Bernoulli numbers,

\[
e_p=\frac A\pi\frac{(-1)^p B_{4p}(64\pi^4)^p}{2p}.
\]

The coefficients grow factorially. The inverse-frequency expansion is therefore asymptotic, although the retarded time expansion has a finite nonzero convergence radius.

On the positive real frequency axis, the corresponding retarded expansion is

\[
G_R(\nu)\sim G_{R,\rm vac}(\nu)
-\sum_{p=1}^{\infty}e_p\nu^{2-4p}.
\]

Every displayed thermal coefficient is real. Thus this entire momentum OPE produces no continuum algebraic thermal correction to \(\rho=-2\operatorname{Im}G_R\). The exponentially small imaginary part is recovered by resummation, as follows.

## Exact Borel transform and Stokes residue

For the inverse-power series of \(L\), use the Laplace-Borel convention

\[
\mathcal B L(t)
=\sum_{p=1}^{\infty}\frac{e_p}{\Gamma(4p-2)}t^{4p-3}.
\]

The exact time expansion proves

\[
\boxed{\mathcal B L(t)=\delta R(t)}
\]

near zero, and the explicit meromorphic formula supplies its continuation. The positive-real-axis Borel sum is exactly \(L(q)\). For the positive Euclidean \(JJ\) response, both sides of this identity acquire an overall minus sign.

For \(\nu>0\), rotate the contour in

\[
\delta G_R(\nu)=\int_0^\infty dt\,e^{i\nu t}\delta R(t)
\]

from the positive real axis to the positive imaginary axis. The crossed poles are precisely \(t_n=n(1+i)/2\). The residue of the full integrand is

\[
\operatorname{Res}_{t=t_n}
\bigl[e^{i\nu t}\delta R(t)\bigr]
=-\frac{A\nu^2}{\pi}e^{i\nu t_n}.
\]

The arc limit is controlled directly by the exact formula. Choose quarter-circle radii \(R_m=(m+1/2)/\sqrt2\), which stay a fixed distance from the pole lattice. The \(S_2\) terms are uniformly bounded on those arcs and decay exponentially near the positive real direction. Away from that direction the Fourier factor contributes \(e^{-\nu R_m\sin\theta}\); the subtracted vacuum term is \(O(R_m^{-3})\). Splitting the arc at any fixed small positive angle proves that its integral vanishes. Hence the contour rotation does not rely only on knowing pole locations.

The regular series, continued meromorphically, obeys \(\delta R(it)=i\delta R(t)\). The rotated integral is therefore \(-L(\nu)\), which is real. Cauchy's theorem gives the exact identity

\[
\boxed{
\delta G_R(\nu)
=-L(\nu)-2iA\nu^2
\sum_{n=1}^{\infty}e^{-(1-i)n\nu/2},
\qquad \nu>0.
}
\]

Adding the vacuum contribution \(\operatorname{Im}G_{R,\rm vac}=-A\nu^2\) gives

\[
\rho_\infty(\nu)
=2A\nu^2\left[1+2\sum_{n=1}^{\infty}
e^{-n\nu/2}\cos(n\nu/2)\right].
\]

The bracket is the Poisson kernel and sums to \(\sinh(\nu/2)/[\cosh(\nu/2)-\cos(\nu/2)]\), reproducing the exact response. The first crossed Borel pole produces the leading thermal oscillation \(4A\nu^2e^{-\nu/2}\cos(\nu/2)\). The two-sided thermal factor then places its bounce at \(z_b\).

This establishes an exact classical relation between the complete momentum OPE and the bounce sector. A finite OPE truncation cannot perform this contour calculation. No assertion is made that the finite-coupling SYM OPE has the same Borel transform, the same singularity set, or a uniformly controlled summation prescription.

## Protected dimension selection rule

In the current trace normalization of [the tensor calculation](current-tensor.md), an ordinarily integrable pure block contributes

\[
\frac13T_{\Delta,J}W_{\Delta,J}t^{\Delta-3},
\qquad
W_{\Delta,J}=2\sin\pi(\Delta/2-3)I_{\Delta,J},
\]

where

\[
I_{\Delta,J}=\pi2^{\Delta-3}(J+1)
\frac{\Gamma((\Delta+J-2)/2)\Gamma((\Delta-J-4)/2)}
{\Gamma(\Delta-2)}.
\]

For even \(\Delta\) and twist \(\Delta-J>4\), \(I\) is finite and the sine vanishes. This is a termwise statement for a regular pure block. It does not cover lightcone endpoint distributions, singular OPE coefficients, or logarithmic blocks.

A nonderivative product of \(p\) stress tensors has classical dimension \(4p\) and spin at most \(2p\). Its pure regular trace block therefore vanishes by this rule for \(p\geq3\), whereas the exact coefficient \(r_p\) above is nonzero for every \(p\). Any complete OPE account must consequently retain the appropriate logarithmic/resonant or lightcone endpoint sector; treating all high-order protected terms as ordinary zero-discontinuity blocks cannot reproduce the benchmark. Derivative multistress and other degenerate operators must be included before assigning the answer to individual families.

For example, if a trace logarithmic block is normalized as

\[
L_{p,J}\left.\partial_\Delta
\bigl[\rho^{\Delta-6}U_J(\tau/\rho)\bigr]\right|_{\Delta=4p},
\]

with \(4p-J>4\), its retarded coefficient is

\[
\frac{L_{p,J}}3W'_{4p,J}t^{4p-3}
=-\frac\pi3L_{p,J}I_{4p,J}t^{4p-3}.
\]

The exact \(r_p\) thus constrains an aggregate of these logarithmic weights and any remaining endpoint contributions. It does not identify the individual current OPE coefficients from zero-momentum data alone.

## Why a vanishing anomalous dimension can matter

Integer-dimension degeneracies require combining sectors before taking limits. For scalar external operators, [Analytic thermal bootstrap meets holography, section 2.3](https://arxiv.org/html/2510.20894#S2.SS3) describes cancellation of multistress/doubletrace coefficient poles into logarithmic blocks. For stress-tensor external operators, [Thermal Stress Tensor Correlators, OPE and Holography, section 3.1](https://arxiv.org/html/2206.05544#S3.SS1) exhibits anomalous dimensions suppressed by \(C_T^{-1}\) multiplying thermal OPE weights of order \(C_T^2\), leaving connected logarithms of order \(C_T\). These are source-backed mechanisms, not a computation of the specified current mixing matrix.

A current-specific large-\(N\) diagnostic can nevertheless be written. Normalize \(j\) and \(t=T/\sqrt{C_T}\) to have order-one vacuum two-point functions. At dimension eight, compatible scalar singlet operators include a derivative double-current \(X=[jj]\) and a double-stress \(Y=[tt]\). Let \(c\sim N^2\), and in a normalized basis write

\[
D=8\mathbf1+\frac\Gamma c,
\qquad
\lambda_{jj,X}=O(1),\quad\lambda_{jj,Y}=O(c^{-1}),
\qquad b_X=O(1),\quad b_Y=O(c).
\]

Suppressing tensor factors that are regular in the degenerate subspace, the combined thermal block contains

\[
\rho^2\lambda^T
\exp\!\left[\frac\Gamma c\log(\rho/\beta)\right]b.
\]

The off-diagonal term

\[
\rho^2\log(\rho/\beta)
\frac{\lambda_{jj,X}\Gamma_{XY}b_Y}{c}
\]

can remain order one. Setting \(\Gamma/c\) to zero before multiplying by the enhanced thermal vector loses it. Equivalently, in an eigenoperator basis, large weights of nearly degenerate blocks can cancel at leading order and leave their dimension derivative.

More generally, a normalized \([t^p]\) has a factorized one-point function of order \(N^p\). A mixing matrix element involving two currents and \(p\) stresses can scale as \(N^{-p}\), again producing an order-one thermal logarithm. This is large-\(N\) power counting, not a claim that the required matrix element is nonzero. Its exact value and nonvanishing in the selected current projection have not been established here. Uniform control as \(p\to\infty\) requires more than this fixed-\(p\) counting.

## Logarithm versus spectral power tail

The logarithmic mechanism is consistent with the absence of algebraic thermal spectral tails at infinite coupling. Analytic regularization of the Fourier transform gives, for integer \(n\geq0\) and nonzero momentum,

\[
\int d^4x\,e^{iq\cdot x}(x^2)^n\log(x^2)
=(-1)^{n+1}\pi^2 2^{4+2n}n!(n+1)!
(q^2)^{-n-2},
\]

modulo contact terms. This follows by differentiating the homogeneous Fourier transform at exponent \(n\), where its noncontact coefficient has a simple zero. At timelike nonzero \(q^2\), an integer rational power has no continuum imaginary part; its distributional singularity is lightcone-supported. Thus position-space logarithms can produce nonzero Euclidean inverse powers and retarded time coefficients while leaving the continuum spectral power expansion zero. [Thermal Stress Tensor Correlators near Lightcone and Holography, Appendix A](https://arxiv.org/html/2306.00787#A1) exhibits the analogous logarithm-to-rational-power mechanism for a different polarization and kinematic regime.

The finite-coupling task therefore requires control of the complete planar thermal OPE after mixing and thermal enhancement have been accounted for, and then control of its continuation or Borel remainder. The exact classical reconstruction supplies a benchmark for that control. It supplies no finite-coupling estimate and does not permit replacing the full thermal sum by the protected dimensions alone.
