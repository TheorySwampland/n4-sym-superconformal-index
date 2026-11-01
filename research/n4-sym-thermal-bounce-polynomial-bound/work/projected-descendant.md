# Projected fermionic descendant and its spectral matrix

This note retains the energy projections in the supercharge reduction of [supercharge-contact.md](supercharge-contact.md). A time-frequency filter produces an exact positive spectral matrix involving only bounded intermediate energies. The matrix is not fixed by a current central charge: an explicit free-field contraction already gives a nonzero Konishi channel. Its coefficient is not asserted to be protected at interacting coupling.

## A filter preserving the compressed operator

Let $D\geq0$ be cylinder energy, $P_E=1_{[0,E]}(D)$, and $\Xi$ the gauge-invariant fermionic descendant at a fixed spatial point. All identities below can first be read at a regulator or between finite-energy vectors; a continuum use requires the corresponding renormalized point-field matrix elements.

Choose a smooth compactly supported frequency function $\widehat f$ equal to one on $[-F,E]$, with

\[
\widehat f(\omega)=\int_{\mathbb R}dt\,f(t)e^{it\omega},
\qquad
\operatorname{supp}\widehat f\subset[-L,L].
\]

Define

\[
\Xi_f=\int_{\mathbb R}dt\,f(t)e^{itD}\Xi e^{-itD}.
\tag{1}
\]

For energy eigenvectors $|a\rangle,|b\rangle$,

\[
(\Xi_f)_{ab}=\widehat f(E_a-E_b)\Xi_{ab}.
\]

Therefore

\[
\boxed{P_E\Xi_fP_F=P_E\Xi P_F.}
\tag{2}
\]

The outgoing energy of $\Xi_fP_F$ is at most $F+L$. No unbounded-energy sum is needed to define this compressed block once the finite-energy field matrix elements exist.

Positivity gives the useful exact reduction

\[
\begin{aligned}
\|P_E\Xi P_F\|^2
&=\|P_F\Xi_f^\dagger P_E\Xi_fP_F\|\\
&\leq\|P_F\{\Xi_f^\dagger,\Xi_f\}P_F\|.
\end{aligned}
\tag{3}
\]

Unlike an instantaneous canonical anticommutator, the operator on the right uses

\[
\{\Xi_f,\Xi_f^\dagger\}
=\int dt\,ds\,f(t)\overline{f(s)}
\{\Xi(t),\Xi^\dagger(s)\}.
\tag{4}
\]

An equal-time CAR identity does not determine the unequal-time kernel in (4).

## The exact retained spectral matrix

Write

\[
\mathcal M_f=P_F\{\Xi_f^\dagger,\Xi_f\}P_F.
\]

For $E_a,E_b\leq F$, its entries are

\[
\begin{aligned}
(\mathcal M_f)_{ab}
=\sum_n\Big[&
\overline{\widehat f(E_n-E_a)}\widehat f(E_n-E_b)
\overline{\Xi_{na}}\Xi_{nb}\\
&+\widehat f(E_a-E_n)\overline{\widehat f(E_b-E_n)}
\Xi_{an}\overline{\Xi_{bn}}\Big].
\end{aligned}
\tag{5}
\]

Only $E_n\leq F+L$ can contribute. On one energy eigenstate $|h\rangle$, this reduces to

\[
\langle h|\mathcal M_f|h\rangle
=\sum_n\left[
|\widehat f(E_n-E_h)|^2|\Xi_{nh}|^2
+|\widehat f(E_h-E_n)|^2|\Xi_{hn}|^2\right].
\tag{6}
\]

The two terms are positive Gram matrices, so (5) is positive. But an operator-norm estimate requires its largest eigenvalue, including the off-diagonal matrix elements between arbitrary heavy states. A calculation of one diagonal expectation, the vacuum expectation, or the trace over the block does not supply a uniform norm bound without an additional estimate. Equation (5) states the precise positive heavy-state four-point datum needed by (3).

## A nonzero Konishi channel

At zero coupling and $SU(N)$ rank $N\geq3$, take

\[
\Xi_\alpha=T_{abc}\psi_{\alpha a}Z_bZ_c,
\qquad
C(x)=\langle Z_a(x)Z_a^\dagger(0)\rangle
=\frac1{4\pi^2|x|^2},
\tag{7}
\]

with no sum in the definition of $C$, and let $S_{\alpha\dot\beta}(x)$ denote the single-color Weyl-fermion propagator. The invariant tensor $T$ is symmetric and nonzero. Contracting the fermion pair and either two or one scalar pairs gives the separated OPE terms

\[
\Xi_\alpha(x)\overline\Xi_{\dot\beta}(0)
\supset
2\|T\|_{\mathrm{HS}}^2S_{\alpha\dot\beta}(x)C(x)^2I
+4S_{\alpha\dot\beta}(x)C(x)
\sum_{c,e}M_{ce}:Z_cZ_e^\dagger:(0),
\tag{8}
\]

where

\[
M_{ce}=\sum_{a,b}T_{abc}\overline{T_{abe}}
=\frac{\|T\|_{\mathrm{HS}}^2}{d_A}\delta_{ce},
\qquad d_A=N^2-1.
\tag{9}
\]

The second equality follows from invariance and irreducibility of the adjoint representation, with the coefficient fixed by taking the trace.

Choose $Z=(X_1+iX_2)/\sqrt2$ and define the free scalar singlet

\[
K_{\mathrm{un}}=\sum_{I=1}^6\sum_a:(X_I^a)^2:.
\]

The $SO(6)$-singlet component of $\sum_a:Z_aZ_a^\dagger:$ is $K_{\mathrm{un}}/6$. Its normalized version is

\[
\widehat K=\frac{4\pi^2}{\sqrt{12d_A}}K_{\mathrm{un}},
\qquad
\langle\widehat K(x)\widehat K(0)\rangle=|x|^{-4}.
\tag{10}
\]

Thus the identity and scalar-singlet terms in (8) can be displayed as

\[
\boxed{
\Xi_\alpha(x)\overline\Xi_{\dot\beta}(0)
\supset
2\|T\|_{\mathrm{HS}}^2S_{\alpha\dot\beta}(x)C(x)^2
\left[I+\frac{2|x|^2}{\sqrt{3d_A}}\widehat K(0)+\cdots\right].
}
\tag{11}
\]

The coefficient is nonzero at every such finite rank. Other R-symmetry channels, descendants, and higher operators are not displayed. The scalar singlet is the free limit of the Konishi primary. At nonzero coupling its dimension and normalized OPE coefficient must be renormalized; (11) does not state a nonrenormalization theorem.

The same nonclosure is visible in the actual stress-tensor current algebra: [Anselmi, *The N=4 Quantum Conformal Algebra*, discussion following Eq. (1)](https://arxiv.org/html/hep-th/9809192) explicitly includes the Konishi multiplet and other anomalous-dimension multiplets in the stress-tensor OPE in addition to its protected identity and stress-tensor terms. Therefore passing from the descendant to a current Ward identity does not leave only a central term and global charges.

## What the Ward identity still leaves free

For an exact relation $\Xi=[Q,\mathcal O_3]$ with $[D,Q]=Q/2$, the energy projections give

\[
P_E\Xi P_F
=Q P_{E-1/2}\mathcal O_3P_F
-P_E\mathcal O_3P_{F+1/2}QP_F.
\tag{12}
\]

The superconformal algebra bounds the two charge factors by square roots of the corresponding energies. Equation (12), together with the special-supercharge relation in [supercharge-contact.md](supercharge-contact.md), relates compressed primary and descendant matrix elements. It does not supply an independent bound on either one: the Ward equations retain the reduced OPE coefficients between the external supermultiplets.

In particular, a current central charge fixes the protected vacuum/current normalization, while (5) retains the Konishi channel and all other allowed intermediate families. Even the nonzero free coefficient in (11) would require a bound on the heavy-state compressed Konishi operator; at interacting coupling additional OPE data enter. This is the specific unresolved datum in the retained-projection route. The time filter removes an unbounded intermediate-energy sum, but does not turn the composite anticommutator into a c-number CAR estimate.
