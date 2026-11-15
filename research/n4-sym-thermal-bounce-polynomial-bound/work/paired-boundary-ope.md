# Paired marginal boundary response and the bulk OPE

The common boundary connection is tested by a signed functional that annihilates both local tensor factors. This gives exact cancellation of state-independent identity terms and of all contact terms localized strictly on either side of the cut. It also explains why subtracting the ordinary thermal and vacuum marginal two-point functions does not yet estimate the actual paired response: the remaining cluster straddles the cut, where the test functional contains inverse local modular weights.

For the physical SYM marginal primary, the stress-tensor Wilson coefficient is exactly $-4/(5\pi^2)$ in the convention below. Its homogeneous ordinary thermal contribution has no noncontact zero-spatial-momentum short-time singularity. The Konishi channel is symmetry allowed, although its separated Born coefficient in the marginal-primary OPE vanishes. These are useful actual-theory constraints; none removes the cross-cut modular estimate.

## The signed boundary functional

At a common finite regulator, let $\mathcal H=\mathcal H_B\otimes\mathcal H_E$, let $R,S$ be the global thermal and vacuum states, and write their local restrictions as $\rho,\sigma$. For a differentiable paired divergence $D_q(\rho\Vert\sigma)$, define Hermitian gradients by

\[
\dot D_q=\operatorname{Tr}(G_\rho\dot\rho)+\operatorname{Tr}(G_\sigma\dot\sigma).
\tag{1}
\]

Additive scalar ambiguities in the gradients do not affect the commutators below. A common global generator $A$ changes both states by $-i[A,\cdot]$. Consequently its paired contribution is

\[
\boxed{
\dot D_q\big|_A=\operatorname{Tr}(A\mathcal C_q),\qquad
\mathcal C_q=-i\left([R,G_\rho\otimes1]+[S,G_\sigma\otimes1]\right).
}
\tag{2}
\]

This is the same functional retained in [conditional-midpoint-response.md](conditional-midpoint-response.md). Simultaneous local-unitary invariance of the divergence implies

\[
[\rho,G_\rho]+[\sigma,G_\sigma]=0.
\]

Together with cyclicity of the partial trace on $B$, this gives

\[
\boxed{\operatorname{Tr}_E\mathcal C_q=0,
\qquad\operatorname{Tr}_B\mathcal C_q=0.}
\tag{3}
\]

The operator $\mathcal C_q$ is Hermitian and generally signed. It is not $R-S$, a thermal density matrix, or an escort density matrix.

At $q=1$, for example, one may use

\[
G_\rho=\log\rho-\log\sigma+1,\qquad
G_\sigma=-\Omega_\sigma^{-1}(\rho),
\tag{4}
\]

where $\Omega_\sigma$ is the Kubo–Mori map. Thus the second term already contains the inverse *local* modular response, even at ordinary relative-entropy order. For $q>1$, the gradients contain the corresponding inverse local vacuum powers.

## Exact contact cancellation and causal support

Equation (3) has the direct consequence

\[
\boxed{\operatorname{Tr}\mathcal C_q(X_B\otimes1+1\otimes Y_E)=0.}
\tag{5}
\]

In particular, adding a state-independent scalar counterterm to the generator changes no paired response. Any regulated local counterterm whose complete localization lies strictly inside one factor is also annihilated. This includes identity, stress, and Konishi counterterms when their smearing is wholly on that side. These statements are exact identities before taking a continuum limit.

Define the distributional marginal test functional

\[
\mathcal B_q(t,x)=\operatorname{Tr}[\mathcal C_q M_s(t,x)].
\tag{6}
\]

Under the stated relativistic locality and time-slice identification, it vanishes whenever the insertion belongs entirely to the ball algebra or its spacelike complement. Its possible support is therefore the causal boundary region

\[
\boxed{\bigl||x|-R\bigr|\leq|t|.}
\tag{7}
\]

The common connection contribution is precisely the signed pairing

\[
\mathcal J_{q,\partial}
=\int dt\,d^3x\,k_\beta(t)\mathcal B_q(t,x),
\qquad
k_\beta(t)=-\frac{\operatorname{sgn}t}{e^{2\pi|t|/\beta}+1}.
\tag{8}
\]

A regulator that does not have exact relativistic support must retain its locality error; (7) is not asserted for an arbitrary lattice discretization without that limit.

There is no cancellation between the two time directions at $\theta=0$. If the regulator preserves the ordinary time-reversal symmetry, then $R,S$ and their functional gradients are time-reversal even, whereas antiunitarity changes the sign of $\mathcal C_q$ in (2). The CP-even marginal primary therefore obeys

\[
\boxed{\mathcal B_q(-t,x)=-\mathcal B_q(t,x).}
\tag{9}
\]

The field pairing is real because both factors are Hermitian. Since $k_\beta$ is also odd, the future and past parts of (8) add. Its jump $k_\beta(t)=-\frac12\operatorname{sgn}t+O(t/\beta)$ cannot be discarded by a parity argument.

## Actual marginal stress coefficient

Use the separated Euclidean convention

\[
\langle M_s(x)M_s(0)\rangle_0=\frac{C_M}{(x^2)^4},
\qquad C_M=\frac{12c_N}{\pi^4},\qquad
C_T=\frac{40c_N}{\pi^4}.
\tag{10}
\]

The scalar-stress Ward identity fixes the coefficient of the primary stress tensor in the scalar OPE to

\[
-\frac{d\Delta C_M}{(d-1)S_dC_T}
\frac{x^\mu x^\nu}{(x^2)^{\Delta-d/2+1}}T_{\mu\nu}(0),
\qquad S_d=\frac{2\pi^{d/2}}{\Gamma(d/2)}.
\tag{11}
\]

This normalization follows from [Osborn and Petkou, hep-th/9307010v2, equations (6.14)–(6.20)](https://arxiv.org/pdf/hep-th/9307010), then contracting with the stress two-point tensor to pass from $T M$ to $M M$. For $d=\Delta=4$ and $C_M/C_T=3/10$, the relevant terms are

\[
\boxed{
M_s(x)M_s(0)
=\frac{12c_N}{\pi^4(x^2)^4}\,1
-\frac4{5\pi^2}\frac{x^\mu x^\nu}{(x^2)^3}T_{\mu\nu}(0)
+\frac{C_{MMK}}{C_K}(x^2)^{(\Delta_K-8)/2}K(0)+\cdots.
}
\tag{12}
\]

The ellipsis includes the descendants and further R-singlet conformal families. The displayed stress coefficient is exact and independent of rank and coupling; the thermal expectation multiplying it is unprotected. The ratio $C_{MMK}/C_K$ denotes the actual chosen Konishi normalization and is not fixed by $C_M$.

Because $T$ is traceless, the stress term has the useful distributional form, away from coincident contact prescriptions,

\[
-\frac4{5\pi^2}\frac{x^\mu x^\nu}{(x^2)^3}T_{\mu\nu}
=-\frac1{10\pi^2}T_{\mu\nu}\partial_\mu\partial_\nu\frac1{x^2}.
\tag{13}
\]

The Fourier transform of this Wilson tensor is therefore

\[
\boxed{\frac25\frac{p^\mu p^\nu}{p^2}T_{\mu\nu},}
\tag{14}
\]

using $\int d^4x\,e^{-ipx}/x^2=4\pi^2/p^2$. The distributional extension must remain consistent with the Ward identities; an arbitrary componentwise positive absolute value loses (13).

## What ordinary thermal subtraction does cancel

For comparison, define the connected ordinary difference

\[
\mathscr C_\beta(x)=\langle M_s(x)M_s(0)\rangle_{\beta,c}
-\langle M_s(x)M_s(0)\rangle_0.
\tag{15}
\]

Its state-independent identity Wilson coefficient cancels exactly. This is distinct from (6), which is a one-insertion modular functional. In a homogeneous isotropic thermal state,

\[
\langle T_{\tau\tau}\rangle_\beta=-\varepsilon,\qquad
\langle T_{ij}\rangle_\beta=\frac\varepsilon3\delta_{ij}.
\]

The stress contribution to (15) is

\[
\boxed{
\mathscr C_{\beta,[T]}(\tau,x)
=\frac{4\varepsilon}{5\pi^2}
\frac{\tau^2-|x|^2/3}{(\tau^2+|x|^2)^3}.
}
\tag{16}
\]

For $\tau>0$, the complete spatial integral of this homogeneous Wilson term is zero:

\[
\int_{\mathbb R^3}d^3x\,
\frac{\tau^2-|x|^2/3}{(\tau^2+|x|^2)^3}=0.
\tag{17}
\]

Indeed, the two pieces each integrate to $\pi^2/(4\tau)$. Equivalently, (14) at zero spatial momentum is the Euclidean constant $-2\varepsilon/5$, rather than a separated-time singularity. With a smooth source that is locally constant, this cancels the candidate universal $1/\tau$ short-distance term; cutting the Wilson coefficient off at a fixed spatial radius changes only less-singular terms. Equation (17) does not integrate the full thermal correlator outside its OPE domain.

A boundary source has an anisotropic, shrinking spatial support and does not obey this full-space cancellation. More fundamentally, replacing $\operatorname{Tr}(\mathcal C_qT)$ by $\langle T\rangle_\beta$ changes the functional. When a stress insertion is strictly localized on one side, its actual $\mathcal C_q$ pairing is zero by (5), not (16). The ordinary kernel is a diagnostic of what unsigned estimates discard, not the missing paired bound.

## Konishi is allowed but has no Born marginal-primary coefficient

R symmetry eliminates R-charged operators from the product of two singlet marginal primaries. It does not eliminate the Konishi scalar. In canonical free scalar variables, put

\[
K_0=\sum_{I=1}^6\sum_{A=1}^{N^2-1}:X_I^A X_I^A:,
\qquad
\langle K_0(x)K_0(0)\rangle_0
=\frac{3(N^2-1)}{4\pi^4|x|^4}.
\tag{18}
\]

Its unit-normalized version is $\widehat K=2\pi^2K_0/\sqrt{3(N^2-1)}$. The actual free thermal one-point function is

\[
\boxed{\langle\widehat K\rangle_\beta
=\frac{\pi^2\sqrt{N^2-1}}{\sqrt3}\,T^2,}
\tag{19}
\]

using $\langle:X^2:\rangle_\beta=T^2/12$ for one real canonical scalar. Thus the selected thermal symmetries do not force this singlet expectation to vanish.

Nevertheless, the *conformal marginal representative* is gauge-field quadratic at separated free points, modulo equations of motion, as recorded in [small-ball-marginal-response.md](small-ball-marginal-response.md). Its Born three-point contraction with two marginal insertions and one scalar $K_0$ vanishes:

\[
\boxed{C_{MMK}\big|_{\lambda=0}=0.}
\tag{20}
\]

This statement must not be transferred to a canonical density with unremoved scalar total derivatives. Interactions permit the singlet channel; its exact coefficient and thermal one-point function remain additional data. The weak-coupling dimension is

\[
\Delta_K=2+\frac{3\lambda}{4\pi^2}+O(\lambda^2),
\tag{21}
\]

as in [Bianchi, Kovacs, Rossi and Stanev, hep-th/0104016, equations (20), (24), and (27)](https://arxiv.org/pdf/hep-th/0104016). No all-coupling nonzero coefficient, descendant factor, or uniform thermal Konishi bound is inferred from this source.

## The remaining cross-cut estimate

There is a strong but strictly local consequence of (5). If two regulated marginal insertions and their full causal localization lie in one tensor factor, their product also has zero $\mathcal C_q$ pairing. Any bulk OPE contact extension supported a positive distance from the cut is therefore annihilated. If one chooses an OPE center and an enclosing localization ball wholly on one side, identity, stress, Konishi, and all other local terms are removed together.

A cluster straddling the cut is different. Its center-to-cut distance is at most its separation. There is then no uniformly enclosing one-side localization region in which to apply the bulk OPE against the modular functional. Inverse local vacuum weights can themselves have singular behavior at that cut. Ordinary OPE convergence for smooth finite-energy matrix elements does not provide a uniform bound for this family of tests. Passing the OPE through $\mathcal C_q$ in precisely this layer is the unproved step.

A concrete sufficient target can be stated without an unsigned variance. Set $\ell_j=2^{-j}\beta$, introduce a compatible smooth dyadic partition of the near-zero time region, and retain the *signed* shell pairings

\[
\mathfrak s_{q,j}
=\int_{\ell_j/2\lesssim |t|\lesssim\ell_j}dt
\int_{||x|-R|\lesssim|t|}d^3x\,
\chi_j(t,x)k_\beta(t)\operatorname{Tr}[\mathcal C_qM_s(t,x)].
\tag{22}
\]

A bound

\[
\boxed{|\mathfrak s_{q,j}|\leq A c_N^p2^{-\eta j},\qquad\eta>0,}
\tag{23}
\]

uniform over the required escort orders and physical regulators would make the ultraviolet boundary pairing Cauchy, with cost at most $Ac_N^p/(1-2^{-\eta})$. This criterion retains the exact cancellations (3)–(5). It does not demand separate finite norms for the two connection actions.

Simple codimension-two scaling explains a possible mechanism but does not prove (23): a state-dependent local contribution of dimension $\Delta$ would carry a shell power $\ell^{\Delta-2}$ after the identity piece is removed. Stress would then give a positive power and a dimension $2+\gamma$ singlet would give only $\ell^\gamma$. This count neither controls light-cone distributions nor establishes a boundary modular expansion, and it cannot be promoted to an estimate on (22). The unknown coefficient is tested by $\mathcal C_q$, not by an ordinary thermal expectation value. Likewise, the exact vanishing (20) does not quantify its interacting continuation.

The completed result is the exact localization of the paired functional, its genuine contact cancellations and time parity, and the explicit actual-theory stress and Born-Konishi data. What remains is a regulator-uniform cross-cut modular estimate such as (23), together with the independent conditional thermal midpoint control. Removing the identity divergence from an ordinary two-point function does not settle that remaining problem.
