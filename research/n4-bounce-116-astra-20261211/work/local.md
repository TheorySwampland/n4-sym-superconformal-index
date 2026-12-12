# Local current input and trace positivity

This note gives the finite-rank physical conditions used in [the analytic continuation theorem](cross.md). It also identifies a single positive scalar transfer quantity controlling its outer integral. The steps are deductions in a unitary local thermal CFT with the specified radial sewing and Euclidean reconstruction properties. The open-strip limit assumptions in [#116](../input/problem.md) by themselves are not axioms establishing all those properties.

## Radial input

For a fixed rank assume ordinary radial quantization on a ball of diameter \(b_0<1\) embedded in the thermal cylinder. Assume the normalized exterior functional is a bounded bra on that sphere (or becomes one inside any strictly smaller sphere), and that the interior state from two separated vacuum currents at opposite points of separation \(b<b_0\) has finite norm. These are the thermal sewing and vacuum four-point inputs used for the scalar in [Komargodski, §§1–2](https://arxiv.org/pdf/2609.31309v3#page=6). Translation invariance allows centering the ball at the midpoint.

The Euclidean trace is convenient because the contraction of the two vector indices is rotation invariant. Write \(D_0\) for the radial Hamiltonian with vacuum energy zero and \(M\) for a rotation generator in the plane of time and separation. In a unitary four-dimensional conformal representation,
\[
 [D_0,M]=0,\qquad |M|\le D_0 .
\]
Indeed on a primary the maximal plane weight is at most \(j_L+j_R\le\Delta\), and at each descendant level the dimension increases by one for each vector derivative. The same bound holds in the identity representation. For \(\rho^2=ZW,\ e^{2i\varphi}=Z/W\) with independent logarithms, use \(\log\rho=(\log Z+\log W)/2\) and \(\varphi=(\log Z-\log W)/(2i)\). The pair at Euclidean separation \(\rho\) and angle \(\varphi\) is obtained from the pair at separation \(b\) by
\[
 (\rho/b)^{-6}\,e^{\log(\rho/b)D_0}e^{i\varphi M}.
\]
The sign convention for \(M\) amounts to the choice of orientation. On every compact with \(\max(|Z|,|W|)<b\), the absolute eigenvalue after removing the scalar factor is bounded by
\[
 \left(\frac{|\rho|e^{|\Im\varphi|}}{b}\right)^{D_0}
 =\left(\frac{\max(|Z|,|W|)}{b}\right)^{D_0}.
\]
A strict margin beats every fixed polynomial in \(D_0\), so the matrix element and its derivatives converge normally. Choosing \(b,b_0\) for each compact and using uniqueness gives the lifted bidisc for \(g_N\). No bound uniform in rank on the exterior norm follows. In particular its identity normalization and its norm must be distinguished.

## A positive transfer measure for the Euclidean trace

Use the noncompact separation direction \(x_1\) as Euclidean transfer time \(r\), with transverse momentum \(\mathbf p\in\mathbb R^2\) and compact momentum \(\omega_n=2\pi n\). Assume spatial reflection positivity, the ordinary reconstruction by simultaneous energy and momentum spectral measures with finite separated two-point norms, and a tempered causal real-time response with the usual KMS Matsubara identification. For \(n\ne0\) its current-visible transfer spectrum obeys
\[
 E^2\ge|\mathbf p|^2+\omega_n^2.
 \tag{1}
\]
For the mass threshold see [Caron-Huot and Moore, §II and footnote 1](https://arxiv.org/html/2209.02641v2#S2), and for the thermal angular domain see [Iliesiu et al., §§3.4–3.5](https://arxiv.org/html/1802.10266v2). We use the following derivation to specify the scope.

The retarded Fourier–Laplace transform is holomorphic for \(\Im\omega>|\Im\mathbf k|\) by causal support and temperedness. At \(\omega=i|\omega_n|\) this gives scalar screening mass at least \(|\omega_n|\) in the Euclidean momentum continuation. More precisely use noncompact Euclidean rotations to write the separated spatial spectral representation in the mass variable \(m\) of the reconstructed \(2+1\) dimensional vacuum, with \(E^2=m^2+|\mathbf p|^2\). At \(\mathbf p=0\), a positive mass component below \(|\omega_n|\) in any reflected diagonal would have a Stieltjes singularity in the forbidden strip in \(k_1\). Stieltjes inversion, after enough subtractions, excludes such weight. Polarizations invisible at rest can be handled by rotating the tensor and using nearby momenta. Equivalently, at fixed real \(\mathbf p\), rotate the Euclidean vector first at real momentum. The scalar tensor form factors are analytic in \(k_1^2+|\mathbf p|^2\) down to \(-\omega_n^2\) by the zero-transverse-momentum argument, with the transverse-longitudinal difference divisible by \(\mathbf k^2\) at zero by analyticity and rotations. The strip in \(k_1\) thus extends to \(|\Im k_1|<\sqrt{\omega_n^2+|\mathbf p|^2}\). A zero-energy atom would give a delta distribution instead of an analytic function and is excluded as well. Local contact polynomials do not affect this reasoning. Negative frequencies use the advanced function.

In a spectral fiber let \(A_0,A_1,\mathbf A_\perp\) be the current amplitudes, with the Euclidean convention before the auxiliary Wick rotation. They may be vectors in a multiplicity space. Equivalently factor the positive matrix measure for the reflected currents relative to its trace measure. Reflection across \(x_1=0\) is odd for \(j_1^E\) and even for the other three components. The Euclidean trace consequently has weight
\[
 d\zeta=\big(\|A_0\|^2+\|\mathbf A_\perp\|^2-\|A_1\|^2\big)\,d\eta
\]
relative to a positive measure \(d\eta\). The Ward identity at separated points gives
\[
 E A_1=i\omega_n A_0+i\mathbf p\cdot\mathbf A_\perp .
\]
It holds on the spectral support by conservation of the reconstructed current, or by uniqueness of the Laplace transform away from \(r=0\). Therefore (1) and Cauchy–Schwarz give
\[
 d\zeta\ \ge\
 \left(1-\frac{\omega_n^2+|\mathbf p|^2}{E^2}\right)
 (\|A_0\|^2+\|\mathbf A_\perp\|^2)\,d\eta\ \ge\ 0 \qquad(n\ne0).
 \tag{2}
\]
Thus even with the negative reflected component, the full nonstatic trace has a positive transfer measure. Multiplying by \(\omega_n^2\) and integrating over \(\mathbf p\) gives precisely (1) of [the cross theorem application](cross.md). Finiteness of the differentiated norm for any \(r>0\) follows from the undifferentiated component norms at \(r/2\) and \(|\omega_n|\le E\). The complex transfer factor has modulus at most
\[
 \exp[-E\min(\Im Z,-\Im W)] .
\]
In particular *one* trace function controls its own transfer arm. This does not assert positivity of the trace in the physical-time Hilbert space at general spatial momentum.

## The integration identity

On the real interval away from coincidence, use
\[
 \partial_\tau^2G_{00}=-\sum_{a=1}^3\partial_a\partial_\tau G_{a0}.
\]
Integrate over a ball of radius \(L\). There is no inner surface or contact at \(r=0\) when \(0<\tau<1\). The outer flux is \(O_N(L^2e^{-2\pi L})\) for \(L\) large, since differentiation removes the static mode and (1) applies to each mixed component by spectral Cauchy–Schwarz. This proves vanishing of the integrated second derivative of the density term without ever integrating the static susceptibility. Spatial rotation equates the three ball integrals of spatial diagonal components. Local uniform convergence of the given ball limit justifies differentiation. This is (2) of [the continuation theorem](cross.md).

The derivative is applied to the **full** separated correlator before any spatial integral. The nonzero-frequency sum in the transfer channel is only used at \(r>0\). Individual Matsubara terms can have nonintegrable ultraviolet behavior near \(r=0\), including contact ambiguities. No separate integrated Matsubara value is used.
