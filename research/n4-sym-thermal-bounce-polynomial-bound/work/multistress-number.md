# Growing stress number

This route tests whether an all-order resummation of stress tensors supplies the missing growing-sector estimate in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). No finite-rank normalized bound for the full thermal coefficients or their resonant packets was obtained. The useful result is more specific: existing all-order formulas concern classical minimal-twist limits or special nonunitary probes, and a known matter interaction changes the physical dimension-three coefficients while remaining invisible to those special probes.

## Stress number versus twist

At leading large rank in four dimensions, a product of $n$ stress tensors with no derivatives has dimension $4n$ and spins up to $2n$. The highest-spin component has twist $2n$ and is the minimal-twist member. Increasing $n$ is different from increasing the derivative degree of a double-trace operator, the subject of [growing-double-trace.md](growing-double-trace.md).

In a homogeneous thermal state, the leading factorized contribution of no-derivative products can survive for every fixed $n$. Positive-derivative products have no corresponding disconnected flat-space expectation. This selection leaves an infinite family of no-derivative products with different index contractions; it does not select only the spin-$2n$ component.

At zero spatial separation the temporal Gegenbauer factor in four dimensions is $C_J^{(1)}(1)=J+1$. Lower spins are therefore not suppressed by a lightcone expansion parameter. In fact, the first logarithm in the [dimension-eight block](resonant-block.md) comes entirely from the spin-zero and spin-two residues. The minimal-twist spin-four coefficient has no pole at external dimension three. Thus even an exact bound on every minimal-twist contribution would omit the first known resonant logarithm of the local observable.

## What the all-order results compute

[Fitzpatrick and Huang, arXiv:1903.05306v2](https://arxiv.org/html/1903.05306v2#S4.SS2), §4.2, give a classical recursion for lowest-twist data:

\[
a_{n,m}=\frac1{4(m-nd)}\left[
\frac{[2(m+n-1)-nd][2(m+n-1-\Delta)+(1-n)d]}{m-\Delta}
a_{n,m-1}
-4f_0(1-\Delta+m)a_{n-1,m+1}\right],
\]

with $a_{0,m}=\delta_{m0}$ and $-n\leq m\leq(d-2)n/2$. In its four-dimensional convention, the highest coefficient is $a_{n,n}=(-4)^n c_{\rm OPE}(4n,2n)$. This is an operational all-$n$ construction in a minimally coupled classical bulk problem. It is not finite-rank spectral data, and its positive-integer external-dimension poles require mixing with light-scalar double traces.

For example, the same source obtains the exceptionally simple coefficients

\[
a_{n,n}\big|_{\Delta=-1}
=\frac{2^{2n+1}f_0^n}{\Gamma(n+2)\Gamma(3n+3)}.
\]

They define an entire series in the relevant near-lightcone variable. The general-dimension radius and coefficient power investigated in §4.4, including the numerical four-dimensional radius approximately $-15.756$, are a numerical conjecture/fit. That radius belongs to a variable involving the near-lightcone angle and $f_0t^4$; it is not the radius $r_b$ of the local time continuation in #117.

[Huang, arXiv:2406.07458v3](https://arxiv.org/html/2406.07458v3#S3), §§3–4, resums the corresponding minimal-twist contributions for special nonunitary dimensions $\Delta=-1,-2,-3$. One of the transformed all-order formulas is

\[
R_n(s)\big|_{\Delta=-1}
=\frac{2}{\Gamma(n+2)[s(s-1)(s-2)]^{n+1}}.
\]

The source does not extend this result to a complete correlator at physical dimension three; light-scalar double-trace contributions remain outside the construction. [Karlsson et al., arXiv:1909.05775v3](https://arxiv.org/html/1909.05775v3), instead give an operational lightcone ansatz and explicit double- and triple-stress solutions. Triple-stress data already have a pole at $\Delta=3$. The all-order leading and next-to-leading Regge singularities in [Karlsson, arXiv:1912.01577v2](https://arxiv.org/html/1912.01577v2) are another asymptotic sector, not a bound on the full local complex-time function at a fixed point.

These formulas are useful classical inputs. None provides a rank-uniform error after restoring finite string length, finite-rank mixing, all spins, and the complementary OPE sectors.

## Matter dependence at the physical dimension

Minimal-twist independence from the **pure gravitational action** is weaker than independence from all higher-derivative couplings. [Fitzpatrick et al., arXiv:2007.07382v1](https://arxiv.org/html/2007.07382v1#S4), §§2.1 and 4.2–4.3, exhibit neutral quadratic probe interactions such as $\nabla^2\phi\,\nabla^2\phi^*W^2$ that change these coefficients. In the source's conventions, its spin-four double-stress coefficient is

\[
p_{8,4}(\Delta)
=\frac{f_0^2}{\Delta-2}\left[
\frac{\Delta(7\Delta^2+6\Delta+4)}{201600}
-\frac{(a_1+a_2)\Delta(\Delta+1)(\Delta+2)(\Delta+3)}{462}
\right].
\]

Direct substitution at the physical dimension gives

\[
\boxed{p_{8,4}(3)=f_0^2\left[\frac{17}{13440}-\frac{60}{77}(a_1+a_2)\right].}
\]

Its triple-stress expression likewise gives the residue

\[
\boxed{\operatorname*{Res}_{\Delta=3}p_{12,6}
=f_0^3\left[\frac{249}{3203200}-\frac{180}{1001}(a_1+a_2)\right].}
\]

The parameters $a_1,a_2$ are the source's local EFT couplings; they have not been identified with actual values in the specified SYM compactification. No nonzero correction in SYM is being asserted from this general example. The conclusion is that a claimed protection argument must constrain these couplings or their combined effects, rather than invoking minimal twist alone.

The correction has a factor $(\Delta+1)(\Delta+2)(\Delta+3)$. It vanishes for every special external dimension in the exact negative-dimension resummation, but not at $\Delta=3$. Those special solutions therefore cannot determine this allowed correction by themselves. For the charged cubic scalar, R symmetry forbids a linear $\phi W^2$ source, but permits neutral quadratic combinations of the probe and its conjugate. Supersymmetry may impose further relations in the full string theory; none supplying the required all-$n$ bound is derived here.

This matters for resonant packets as well as isolated coefficients: the residue fixes a logarithmic contribution after the pole cancellation, so an unbounded or unaccounted sequence of matter-dependent residues cannot be repaired simply by grouping the planar poles.

## Fixed-order thermalization is not a uniform estimate

[Karlsson, Parnachev and Tadić, arXiv:2102.04953v3](https://arxiv.org/html/2102.04953v3), §§2 and 3.3, relate fixed-order multistress one-point functions to heavy-state coefficients using leading large-$C_T$ factorization. In the unit-normalized highest-spin family this gives the leading factor

\[
b_{T^n}\sim\frac{b_T^n}{\sqrt{n!}},\qquad b_T=O(\sqrt{c_N}).
\]

The normalization, its corrections, and its error constants depend on $n$. The same paper's free-adjoint light coefficient contains

\[
\lambda_{\mathcal O_\Delta\mathcal O_\Delta T^n}
=\left(-\frac43\right)^n
\frac{\Gamma(\Delta+1)}{\sqrt{n!}\,C_T^{n/2}\Gamma(\Delta-n+1)}
\]

at leading large rank in that free example. At $\Delta=3$ it vanishes for $n>3$. The universality comparison with interacting holographic data fixes the leading **large-external-dimension** power at each order; it does not transfer the free falling-factorial answer to an interacting fixed-dimension-three probe.

There is a simple quantitative reason not to replace fixed-order factorization by an all-order inequality. For a positive random variable

\[
X_c=\sqrt c\,\exp\!\left(\frac{\xi}{\sqrt c}-\frac1{2c}\right),
\qquad \xi\sim\mathcal N(0,1),
\]

one has exactly

\[
\mathbb E X_c=\sqrt c,
\qquad
\frac{\mathbb E X_c^n}{(\mathbb E X_c)^n}
=\exp\!\left[\frac{n(n-1)}{2c}\right].
\]

Every fixed moment factorizes with relative error $O_n(c^{-1})$, but the ratio is exponential for $n$ of order $c$. This is a probability example, not a thermal CFT model. It isolates the missing uniformity in using fixed-$n$ factorization for a growing OPE tail. In a field theory, connected cumulants, operator normalization, and mixing add further data to control.

Finite-rank trace identities do not provide a hard cutoff on stress number. They relate color traces, not arbitrary powers of a bosonic scalar such as a stress component. Already in a free adjoint theory at fixed rank, normal-ordered stress powers have nonzero highest-field-degree monomials for arbitrarily large $n$. A surviving single bosonic mode has nonzero Fock vectors at every particle number. The free cubic probe's truncation is a selection rule in its finite-letter OPE, not an absence of high stress powers from the theory; interacting eigenoperators need not preserve that free letter grading.

## Remaining quantitative target

An all-order route to the original proposition must bound complete dimension-grouped or near-degenerate packets, with all contributing spins and matter-induced terms, on a range growing with rank and with a controlled complementary tail. The classical minimal-twist recursion provides some coefficients but no such uniform envelope. The first dimension-eight logarithm also shows why the missing lower-spin terms cannot be assumed harmless at zero spatial separation.

No finite-$N$ inequality for the full packet mass, transport cost, or Riesz norm follows from the located resummations. The concrete next input would be a bound on the full probe-dependent multiparticle coupling and thermal cumulant distribution, or a controlled bulk resummation including the allowed matter interactions. The special negative-dimension solution, heavy-state universality, and finite-rank trace algebra do not supply that input.
