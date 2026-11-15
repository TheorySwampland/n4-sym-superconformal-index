# Enlarged invariant first-order five-form block

The explicit metric source $W$ belongs to a separate closed first-order flux block. The exact constant-five-form cubic map gives

\[
\boxed{\widehat V|W\rangle=4|C\rangle,
\qquad \widehat V|C\rangle=4|W\rangle,\qquad
\|C\|=1,\quad C\perp B,D.}
\tag{1}
\]

Here $\widehat V$ has the common flux coefficient stripped and uses the existing normalization $\widehat V R=8B$, $\widehat V B=8R$. The complete product-invariant first-massive bosonic scalar space has dimension $15$ and exact spectrum

\[
\boxed{\operatorname{spec}\widehat V
=\{+8,-8,+4^{\times3},-4^{\times3},0^{\times7}\}.}
\tag{2}
\]

In particular, the two original bright eigenvalues are simple within this full invariant space. The nonzero metric source outside $R$ is not degenerate with them at first order. It requires a state correction; it need not cancel against a four-point term to preserve the perturbative eigenproblem.

## Complete invariant basis

The [RR subgroup decomposition](rr-subgroup-decomposition.md) gives six chiral components, with left projectors $\Pi_{A,\pm}$, $\Pi_{S,\pm}$ and $\Pi_{0,\pm}$. Their dimensions are $24,24,32,32,8,8$. Define the unit reflected RR channels by projecting the unit $R$ and dividing by $\sqrt{d_\alpha/128}$.

The [NSNS basis](ns-invariant-basis.md) gives four channels in $44\otimes44$ and five in $84\otimes84$. Their dimensions and reflection signs are

| NSNS channel | Dimension | Reflection sign |
| --- | ---: | ---: |
| AdS traceless tensor | $9$ | $+1$ |
| Sphere traceless tensor | $14$ | $+1$ |
| Mixed tensor | $20$ | $-1$ |
| Relative trace | $1$ | $+1$ |
| AdS three-form | $4$ | $-1$ |
| AdS selfdual two-form times sphere vector | $15$ | $+1$ |
| AdS antiselfdual two-form times sphere vector | $15$ | $+1$ |
| AdS vector times sphere two-form | $40$ | $-1$ |
| Sphere three-form | $10$ | $+1$ |

Every channel is the reflected projector divided by the square root of its dimension, using the symmetric-matrix Frobenius metric in the $44$ and ordered increasing triples in the $84$. The full $B$ has coefficient $\sqrt{d_j/128}$ in each of these nine channels. The full $R$ likewise has coefficient $\sqrt{d_\alpha/128}$ in each RR channel.

There are no additional invariant $44\otimes84$ or $84\otimes44$ states: their chiral product-group irreducible components do not match. Thus these nine NSNS and six RR channels exhaust the invariant bosonic space at this flat level. A five-form insertion changes NSNS to RR or RR to NSNS, giving an off-diagonal $9$-by-$6$ block.

## Actual cubic tensor

The calculation uses the same zero-background-momentum BMP vertices and inverse-picture normalization as [konishi-flux-mixing.md](konishi-flux-mixing.md). It replaces the special RR scalar tensor there by each exact projected tensor; it does not infer a new map from representation dimensions alone.

In the existing Clifford convention let $F=C^\dagger i\Gamma^{01234}$, $U_i=\Gamma_iC$, and $T_{\alpha,lj}$ be the projected integer-scaled RR tensor, before division by its unit-state factor $9\sqrt{d_\alpha}$. The $44$ contraction uses

\[
\operatorname{Tr}\left(P_+F U_iT_{\alpha,lj}^{\mathsf T}U_k^{\mathsf T}\right),
\tag{3}
\]

contracted against the reflected $44$ channel projector in $ij;kl$. For a three-form basis element $I=(i,j,k)$, define the three nonzero matrices

\[
Y_{I,i}=\Gamma_j\Gamma_k\Gamma^0C,
\quad Y_{I,j}=\Gamma_k\Gamma_i\Gamma^0C,
\quad Y_{I,k}=\Gamma_i\Gamma_j\Gamma^0C.
\tag{4}
\]

The $84$ contraction is

\[
\sum_{r\in I,\ s\in J}
\operatorname{Tr}\left(P_+F Y_{I,r}T_{\alpha,sr}^{\mathsf T}Y_{J,s}^{\mathsf T}\right),
\tag{5}
\]

contracted against its reflected ordered-triple projector. The fixed vertex and external-state factors give denominators $18\sqrt{d_jd_\alpha}$ and $36\sqrt{d_jd_\alpha}$ in (3) and (5), respectively, with the common analytic phase chosen as in the original positive $B$–$R$ coupling. These normalizations are inherited from the earlier full cubic calculation, not adjusted to the new $W$ map.

All projector denominators are kept explicitly. The remaining traces are Gaussian integers and are accumulated exactly. Only chiral matrices and finite coefficient tensors are formed.

## Complete matrix

Write the normalized NSNS-to-RR coupling as

\[
M_{j\alpha}=\frac{L_{j\alpha}}{\sqrt{d_jd_\alpha}},
\qquad
\widehat V=\begin{pmatrix}0&M\\M^{\mathsf T}&0\end{pmatrix}.
\tag{6}
\]

The columns below have order $(A_-,A_+,S_-,S_+,0_-,0_+)$; the rows have the order in the NSNS table above:

\[
\boxed{L=\begin{pmatrix}
36&36&0&0&0&0\\
0&0&56&56&0&0\\
30&30&32&32&18&18\\
0&0&0&0&4&4\\
6&6&0&0&10&10\\
0&60&48&0&12&0\\
60&0&0&48&0&12\\
60&60&96&96&4&4\\
0&0&24&24&16&16
\end{pmatrix}.}
\tag{7}
\]

One convenient exact coordinate system describes a state by its multipliers relative to the weights $\sqrt{d/128}$. The forward and reverse matrices are then

\[
F_{NR}=\operatorname{diag}(d_j^{-1})L,
\qquad
F_{RN}=\operatorname{diag}(d_\alpha^{-1})L^{\mathsf T}.
\tag{8}
\]

They are rational and adjoint in the weighted metrics $\operatorname{diag}(d)/128$. Exact diagonalization gives eigenvalues $64,16,16,16,0,0$ for $F_{RN}F_{NR}$, proving (2). The all-ones vectors represent $B$ and $R$, and (8) sends each to eight times the other. The NSNS multiplier vector with entries $21$ in the four $44$ channels and $-11$ in the five $84$ channels is $\sqrt{231}D$ and is in the kernel.

## Actual source map

From the intrinsic multipliers in [rr-offpacket.md](rr-offpacket.md), the metric source has the particularly simple expression

\[
\boxed{\sqrt{70}\,W=(10E_A-8E_S+2E_0)R.}
\tag{9}
\]

Its RR multiplier vector is $(10,10,-8,-8,2,2)$. Applying the exact matrix (8) gives

\[
\sqrt{70}\,\widehat V W:
\quad (80,-64,8,16,40,16,16,-8,-32)
\tag{10}
\]

in NSNS multiplier coordinates, and a second application gives sixteen times the vector in (9). Define

\[
\boxed{C=\frac1{\sqrt{70}}\sum_{j=1}^9
c_j\sqrt{\frac{d_j}{128}}\,|j\rangle,
\quad c=(20,-16,2,4,10,4,4,-2,-8).}
\tag{11}
\]

The weighted square sum of $c$ is $70$. Its weighted sums within each of the $44$ and $84$ sectors vanish separately. Consequently $C$ is unit and orthogonal to both full scalar directions $|44\rangle,|84\rangle$, and hence to $B,D$. Its probabilities in those sectors are $13/16$ and $3/16$.

Equations (9)–(11) prove (1). The minimal first-order closure generated by $B,R,W$ is four-dimensional, $\operatorname{span}\{B,R,C,W\}$. Retaining the original dark state gives the invariant five-dimensional space

\[
\operatorname{span}\{B,R,C,W,D\},
\qquad
\widehat V\big|=\begin{pmatrix}
0&8&0&0&0\\8&0&0&0&0\\
0&0&0&4&0\\0&0&4&0&0\\
0&0&0&0&0
\end{pmatrix}.
\tag{12}
\]

This is a proved closure under the first-order constant-flux operator. It is not asserted to close under every quadratic interaction.

## Radial derivative and state-correction entry

The prescribed off-shell rest family also permits a complete tensor-level derivative statement. With $x=E/m$, every RR angular channel has the same raw scalar factor $x$ and the same canonical image factor $x^{-2}$. The zero-momentum $44$ cubic uses the derivative-pair part and has no additional power of $E$; the $84$ cubic uses one fermionic part on each chirality and has two additional powers. Therefore the entire rectangular matrix, not only its original scalar compression, obeys

\[
\boxed{M(x)=D(x)M(1),
\qquad
D(x)=\operatorname{diag}(x^{-1}\mathbf1_4,x\mathbf1_5).}
\tag{13}
\]

The reverse block is $M(1)^{\mathsf T}D(x)$ in the same canonical real-energy pairing. Write $\Sigma=D'(1)=\operatorname{diag}(-\mathbf1_4,+\mathbf1_5)$. The exact matrix gives

\[
F_{RN}\Sigma B=\frac52R,
\qquad
\boxed{\langle W,\partial_x\widehat V(1)B\rangle=0.}
\tag{14}
\]

This zero is stronger than a derivative of the earlier three-dimensional compression. Each full $44$ and $84$ scalar separately maps only to $R$, and the common powers in (13) cannot generate $W$ from them. Similarly $\partial_x\widehat V R$ lies in $\operatorname{span}\{B,D\}$, while $\widehat V W=4C$ is orthogonal to that span. Both terms of the Hermitian kinematic state correction thus vanish between $W$ and $R$:

\[
\boxed{\langle W,\{\widehat V,\partial_x\widehat V\}R\rangle=0.}
\tag{15}
\]

This concerns the explicit radial image extension. It does not set every off-diagonal state-correction entry to zero.

## Consequence for perturbative mixing

In the fixed physical mass-squared normalization, $\widehat V$ is multiplied by $mf/4$. The two blocks in (12) have couplings $2mf$ and $mf$. The original bright states $(B+sR)/\sqrt2$ have first-order eigenvalue $2smf$, whereas the new block has eigenvalues $\pm mf$. The distance to that block is at least $m|f|$.

Hence a specified order-$f^2$ source along $W$ produces a controlled order-$f/m$ state admixture. Its feedback through the first-order gap begins at order $f^3/m$, rather than changing the quadratic eigenvalue by itself. The nonzero metric source does not prove that the scalar fluctuation problem is inconsistent or that a same-order off-diagonal cancellation is mandatory. The complete quadratic diagonal and its covariant local-action identification remain separate requirements.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-enlarged-flux.py`. The new exact calculation contracts all nine-by-six cubic components, verifies the full invariant spectrum, computes $\widehat VW$ and $\widehat V^2W$, and checks (14)–(15). It writes the exact matrix and channel metadata to [rr-enlarged-flux.json](rr-enlarged-flux.json). The command exits with code zero.

The separate [NSNS projector module](ns-invariant-basis.py) exposes only definitions on import; no previous background or Clifford verification is rerun. No physical mass value or desired curvature constant is used as input.
