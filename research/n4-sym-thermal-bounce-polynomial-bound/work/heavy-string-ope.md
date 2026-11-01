# Heavy-string OPE contribution

Research date: 2026-11-01 UTC. This route combines a known planar vacuum structure constant with a sourced massive-scalar thermal model. The resulting exponential balance is favorable at the specified bounce radius, but the matching is **not a controlled estimate of the exact finite-rank SYM thermal coefficient**. It supplies neither a proof nor a counterexample to [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md).

The follow-up [string-residue bound](string-residue-bound.md) replaces a separate Hagedorn count by an exact coupling-weighted level identity and identifies a uniform higher-curvature source criterion. Exact thermal packet mixing and finite-rank remainders remain unresolved.

## Scale and vacuum coefficient

Put $\Lambda=\lambda^{1/4}$. The first massive string level contains the Konishi superprimary, with planar strong-coupling dimension

\[
\Delta_K=2\Lambda-2+2\Lambda^{-1}+\cdots.
\]

Thus $\Delta_K\asymp N^{1/8}$ along the chosen sequence. This is parametrically below the candidate wave-curvature scale $N^{3/16}$ discussed in the [bounce note](bounce-scaling.md). A spectrum threshold alone does not determine when these operators materially affect the correlator.

[Alday–Hansen–Silva, arXiv:2303.08834v2](https://arxiv.org/html/2303.08834v2#S4), equations (57)–(58), gives leading planar structure constants for two fixed-charge chiral primaries and a massive string superprimary. Unlike the earlier all-heavy geodesic calculation, the regime includes fixed external charge three: $p_i\ll\Lambda$. Specializing their formula to $p_1=p_2=3$, singlet R representation, first string level, and spin zero gives

\[
\widehat C_{33K}
\sim \pm\frac{\pi^{3/2}\Delta_K^7}
{\sqrt\lambda\,2^{\Delta_K+11}
\sin[\pi(\Delta_K-6)/2]}.
\tag{1}
\]

The hat uses the source's convention suppressing the overall $c^{-1/2}$ in a three-point coefficient. Restoring that factor gives the physical planar rank scaling. The specialization uses $a_{1,0}=1$, $S_{1,1,0}=\pi^3$, and $\Gamma(3)\Gamma(2)=2$. Fixed polarization factors do not affect the exponential rate. The normalized Hermitian combination in the problem has the same singlet coefficient as its charged/conjugate cross contraction.

Equation (1) is a leading large-$\lambda$ planar expression, not a uniform finite-$N$ inequality, particularly near its poles. Its robust displayed feature away from those poles is $2^{-\Delta_K}$ times powers of $\Delta_K$, $\lambda$, and the sine denominator. Higher string levels generally yield averaged vacuum data; the source's section 4.1 explains why these averages do not determine all individual eigenstate coefficients.

## Thermal model and exponential balance

For a scalar sourced by a $\varphi W^2$ coupling on a classical planar AdS black brane, [Grinberg–Maldacena, arXiv:2011.01004v3](https://arxiv.org/html/2011.01004v3#S4.SS1), equation (4.9) and Appendix A, gives the dimensionless thermal coefficient in the form

\[
b_\Delta^{\rm model}
=\mathcal A_N(\Delta)
\left(\frac{4\pi}{d}\right)^\Delta
\frac{\Gamma(h)^2}{\Gamma(2h)}
\frac{h(1-h)}{\sin\pi h},
\qquad h=\frac\Delta d.
\tag{2}
\]

Here $\mathcal A_N$ retains the bulk coupling and normalization conventions. The source's assumption is that the relevant coupling has power-law, rather than exponential, mass dependence. No estimate on the full string-theory coupling is silently included in $\mathcal A_N$. Vacuum normalization contributes only a power of $\Delta$: the source's normalization factor is $[2\pi^{d/2}\Gamma(\Delta-d/2+1)/\Gamma(\Delta)]^{1/2}$, equal to $[2\pi^2/(\Delta-1)]^{1/2}$ at $d=4$.

Duplication and Stirling give

\[
\frac{\Gamma(h)^2}{\Gamma(2h)}
=2^{1-2h}\sqrt\pi\,\frac{\Gamma(h)}{\Gamma(h+1/2)}
\sim2\sqrt\pi\,h^{-1/2}4^{-h}.
\]

Consequently the exponential part at $d=4$, in units $\beta=1$, is

\[
b_\Delta^{\rm model}
=\text{power-law prefactor}\times
\frac{(\pi/\sqrt2)^\Delta}{\sin(\pi\Delta/4)}.
\tag{3}
\]

The thermal coefficient by itself grows on this normalization scale; it is the product with the vacuum OPE coefficient and the radial weight that matters. Combining (1), (3), and $r_b=1/\sqrt2$ yields

\[
\left|C_{33K}\,b_{\Delta_K}^{\rm model}\,r_b^{\Delta_K}\right|
=\text{power-law prefactor}\times
\frac{(\pi/4)^{\Delta_K}}
{|\sin[\pi(\Delta_K-6)/2]\sin(\pi\Delta_K/4)|}.
\tag{4}
\]

Define $\kappa=\log(4/\pi)=0.241564475\ldots>0$. If the prefactor and reciprocal sine product were bounded by powers of rank, and the model were a uniform approximation to the relevant exact coefficient, then this contribution would be exponentially small:

\[
\left|C_{33K}b_{\Delta_K}r_b^{\Delta_K}\right|
\leq \operatorname{poly}(N)
\exp[-(2\kappa+o(1))N^{1/8}],
\qquad 2\kappa=0.483128951\ldots.
\tag{5}
\]

These hypotheses are not proved. Equation (4) nevertheless shows that the known exponential factors do not, by themselves, suggest amplification from an isolated nonresonant Konishi exchange. The radial envelope becomes neutral at $r_*=2\sqrt2/\pi=0.900316\ldots>r_b$. This number is only a property of the combined model envelope; it is not a claim about an actual singularity or convergence radius.

## Phase and resonance

The endpoint supplies $z_b^\Delta=r_b^\Delta e^{3\pi i\Delta/4}$. In a large-complex-$\Delta$ sector below the real axis, each reciprocal sine can be expanded using its dominant exponential. The vacuum denominator then supplies $e^{-i\pi\Delta/2}$, up to a constant phase, and the thermal denominator supplies $e^{-i\pi\Delta/4}$. These phases cancel the endpoint phase. The radial suppression in (4) remains.

This complex-mass check does not permit replacing either sine denominator by a pure phase for the actual real coupling sequence. On the real axis the thermal coefficient is real, and the denominators retain their resonance structure. The vacuum poles are associated with double-trace mixing; the thermal poles at $\Delta=4n$ are associated with multistress mixing. The finite-rank eigenbasis must resolve both effects. [Minahan–Pereira, arXiv:1410.4746v2, section 3](https://arxiv.org/html/1410.4746v2#S3) gives an explicit avoided-crossing calculation in a related large-charge Konishi/double-trace problem; its charges and mixing estimate cannot be transplanted to fixed external charge three. [Berenstein–Mancilla, arXiv:2211.05144, section 2](https://arxiv.org/html/2211.05144#S2) describes the logarithmic replacement of the resonant thermal expansion.

Even a precise leading formula $\Delta_K\sim2N^{1/8}$ does not give a lower bound on the exact sine product for every sufficiently large integer $N$. Its variation between neighboring ranks has a power-law scale, but this is not a Diophantine lower bound on the distance of the exact sequence to a resonance. A pole in the planar formula also cannot be interpreted as a large exact contribution. Resonant packets, rather than individual singular coefficients, are the appropriate objects for the [transport estimate](transport-bound.md).

## Conditional single-string sum

The exponential rate in (4) can defeat a Hagedorn multiplicity if it extends to a suitable uniform envelope. The flat type-II oscillator count has the leading growth

\[
d_n=\exp[4\pi\sqrt{2n}+O(\log n)].
\]

Indeed, one chiral sector with eight transverse bosons and eight fermions has $\log Z(e^{-t})=2\pi^2/t+O(\log t)$; the coefficient saddle gives $2\pi\sqrt{2n}$, and level-matched left and right sectors double it. With $\Delta\simeq2\sqrt n\,\Lambda$, this is $\exp[A\Delta/\Lambda+O(\log\Delta)]$, where $A=2\pi\sqrt2$. This agrees with the flat-space mass-density exponent in [Canneti, arXiv:2406.08405v3](https://arxiv.org/abs/2406.08405v3), section 3.2. It is a single-string counting law, not a bound on the entire finite-rank CFT spectrum.

Here is a precise sufficient statement. Suppose a proposed heavy family has $\Delta_i\geq a\Lambda_N$, $\Lambda_N=N^{1/8}$, and constants independent of rank obey

\[
|a_{i,N}r_b^{\Delta_i}|
\leq Kc_N^q(1+\Delta_i)^s e^{-\kappa\Delta_i},
\]

\[
\#\{i:j\leq\Delta_i<j+1\}
\leq Dc_N^b(1+j)^t e^{Aj/\Lambda_N},
\qquad j\geq0.
\tag{6}
\]

The coefficient bound must include the temporal tensor contraction, any species mixing, and a consistent treatment of resonances. For $\Lambda_N\geq2A/\kappa$, summing unit-width bins gives

\[
\sum_i|a_{i,N}r_b^{\Delta_i}|
\leq Cc_N^{q+b}
\sum_{j\geq a\Lambda_N-1}(1+j)^{s+t}e^{-\kappa j/2}
\leq C'c_N^{q+b}(1+\Lambda_N)^{s+t}
e^{-\kappa a\Lambda_N/2}.
\tag{7}
\]

The last inequality follows by writing $j=\lceil a\Lambda_N-1\rceil+m$ and bounding the remaining polynomially weighted geometric sum. Thus a uniform envelope of this kind would make the **whole specified heavy family**, rather than just its first member, negligible compared with any inverse power of rank.

This implication is rigorous; its physical assumptions are not established. The fixed-level, fixed-spin planar formula does not prove (6) when string level, spin, and rank all grow. The scalar thermal formula does not supply one for spinning states. A flat single-string density also does not control multitrace or black-hole states, and at finite rank an exact invariant single-string subspace is not supplied by these approximations. Applying (7) to a finite range of levels still leaves the rest of the OPE to estimate.

## Limitation and useful next datum

The main thermal obstacle is concrete. The saddle in the sourced-scalar calculation sits within proper distance $O(1/m)$ of the classical singularity. For a first massive string state, $m\sim\ell_s^{-1}$, so this is a string-scale region. Any fixed higher-curvature source changes polynomial factors in the elementary model, but this observation does not bound the infinite string correction, possible additional saddles, or the error on the real physical mass sequence. The favorable rate may survive; no uniform theorem establishing that survival was obtained here.

The next useful result would be a bound on a **complete resonant heavy packet** retaining a positive exponential margin smaller than $\log(4/\pi)$, together with a sufficiently uniform count or weighted sum. Such a bound would support removing that heavy contribution from the main problem. Without it, neither the sparse low-energy spectrum nor the large dimension of Konishi proves suppression of the exact continued thermal amplitude.

An individual large heavy coefficient would not prove a negative answer either: the proposition concerns the full signed continuation, and mixing can require compensating contributions. This route narrows the likely obstruction to resonance and uniform thermal control; it does not determine the proposition.
