# Full scalar four-point normalization and subtraction

**Correction:** the four-point normalization, finite matrix and logarithmic cancellations below are unchanged. The constant-packet accounting matrix (11) omitted the [same-chirality connection mode](same-chirality-connection.md): add $16k/9$ to its RR diagonal. Its bright expectation becomes $69497k/4536$. This remains a displayed matter subtotal, not a physical mass.

The full-source NSNS and RR scalar kernels now admit one common normalization and logarithmic subtraction dictionary. In the canonical on-shell $(B,D,R)$ packet, the computed round four-point mass-squared component is

\[
\boxed{D_4=\frac{k}{8}
\begin{pmatrix}
21&-\sqrt{231}&0\\
-\sqrt{231}&11&0\\
0&0&16
\end{pmatrix},\qquad k=f^2/16.}
\tag{1}
\]

Its bright expectation is $37k/16$. All massive-channel and background-collision logarithms cancel against the corresponding state and metric stub terms in the stated common coordinate family. Equation (1) is an actual interaction component, not a physical mass by itself.

## One full-source convention

Let $\mathcal K^\Sigma=\sum_{a,b=\pm}\mathcal K^{a,b}$, with unit null matrices $\Gamma^\pm\Gamma^{1234}$ as in the earlier mixed calculation. Because $\Gamma^++\Gamma^-=\sqrt2\Gamma^0$, this is twice the kernel obtained by inserting a unit $\Gamma^0\Gamma^{1234}$ at both background points. The distinction explains the factor two between the earlier NSNS `full` diagnostic and the recent RR sum calculation; it is not an external-state normalization change.

The conventional split field has $\mu_+=\mu_-=f/(4\sqrt2)$. The previously calibrated ordered-amplitude prefactor therefore gives

\[
\mathcal A^{(4)}_\Sigma
=-\frac{\alpha'^2 f^2}{1024\pi}
\int d^2z\,\mathcal K^\Sigma(z,\bar z).
\tag{2}
\]

The fluctuation equation has one factor $1/2$ multiplying the modified amplitude. Converting $L_0=\alpha'(p^2+m^2)/4$ to mass-squared units then yields

\[
\boxed{D_4=-\frac{k}{8\pi m^2}
\operatorname{FP}\int d^2z\,\mathcal K^\Sigma,
\qquad m^2=4/\alpha'.}
\tag{3}
\]

The [CCY normalization note](ccy-modified-amplitude-normalization.md) resolves the apparent additional half in an isolated prose sentence by the source's displayed definition and worked equations. No additional identical-background or ordering factor is inserted in (3). The canonical RR external-leg conversion was already included in its kernel and is not applied again.

## Complete computed finite matrix

The [NSNS calculation](full-nsns-four-point.md) gives

\[
\operatorname{FP}\mathcal K^\Sigma_{\rm NS}
=-32\pi m^2|84\rangle\langle84|
=\pi m^2\begin{pmatrix}
-21&\sqrt{231}\\\sqrt{231}&-11
\end{pmatrix}_{B,D}.
\tag{4}
\]

The [RR diagonal calculation](rr-full-diagonal-four-point.md) gives $-16\pi m^2$, while Ramond parity removes the NSNS–RR entries. Substitution into (3) proves (1). The [computed $W$–$R$ kernel](rr-offdiagonal-four-point.md) is zero for the full source, so this new diagonal finite term does not conceal an off-packet correction there.

The complete logarithmic residue matrices are

\[
\mathcal R_0=\mathcal R_\infty
=128m^2(P_B+P_R),
\qquad
\mathcal R_1=32m^2\mathbf1_{B,D,R}.
\tag{5}
\]

The nonzero $D$ entry in the background-collision residue is retained, even though $D$ is dark under the first-order full flux.

## Common stub cancellation

Let the three local cutoff radii be $\rho_0\epsilon$, $\rho_1\epsilon$ and $(\rho_\infty\epsilon)^{-1}$. After the power counterterms are transformed consistently, (3)–(5) give

\[
\delta D_4
=64k\log(\rho_0\rho_\infty)(P_B+P_R)
+16k\log\rho_1\,\mathbf1.
\tag{6}
\]

The projected-state calculation has the common massive cubic factor $r^{4\ell}$, while the local sewing radial factor is $\rho^{2\ell}$. Thus the corresponding massive local radii are $\rho_0=\rho_\infty=r^2$. The background state transforms with $r^{2L_0}$, corresponding to $\rho_1=r$ in the massless collision channel. In this common family,

\[
\delta D_4=256k\log r(P_B+P_R)+16k\log r\,\mathbf1.
\tag{7}
\]

The already calculated first-order state correction transforms as

\[
\delta K_{\rm kin}^{(2)}=-256k\log r(P_B+P_R).
\tag{8}
\]

For the product-invariant TT background,

\[
\delta h_{MN}=-4\alpha'k\log r(J_{\rm prod})_{MN}.
\]

Since $(J_{\rm prod})_{00}=-1$, its normalized constant metric coupling at rest is

\[
\delta U_h=-\delta h_{00}m^2=-16k\log r\,\mathbf1.
\tag{9}
\]

Equations (7)–(9) cancel exactly as a three-by-three matrix. The earlier mixed background had $J_{00}=0$ and could not test this last cancellation; the full source does.

The [nonlinear-puncture calculation](nonlinear-puncture-counterterm.md) also establishes that higher analytic cutoff jets with fixed leading scale give no finite shift for these particular full scalar kernels. Their relevant subleading double-pole coefficients vanish. This closes that fixed-density local-coordinate ambiguity; it does not claim invariance under an arbitrary change of off-shell field representatives, PCO boundary prescription or 1PI integration slice.

## Constant-packet accounting

At unit stub, the known kinematic state matrix is

\[
K_{\rm kin}^{(2)}=k\begin{pmatrix}
10&-\sqrt{231}&0\\-\sqrt{231}&0&0\\0&0&10
\end{pmatrix}.
\tag{10}
\]

Combining (1), (10) and the canonical metric matrix of [product-scalar-metric.md](product-scalar-metric.md) gives

\[
\boxed{K_{\rm constant\ packet}^{(2)}
=k\begin{pmatrix}
3097/252&-265\sqrt{231}/252&0\\
-265\sqrt{231}/252&149/84&0\\
0&0&9398/567
\end{pmatrix}.}
\tag{11}
\]

Its bright expectation is $65465k/4536$. It is still a constant-packet accounting matrix: the actual first-order eigenvector varies with momentum, and the center-of-mass differential operator acts on that dependence. The additional normal eigenframe terms are computed in [bright-radial-frame.md](bright-radial-frame.md). Treating (11) as the covariant mass would skip those derivatives.

No known spectrum value has entered the normalization, the subtraction cancellation or (11). The finite-level gap permits off-diagonal state corrections without changing the quadratic eigenvalue, but it does not remove the momentum-frame action on the bright branch.
