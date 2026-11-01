# Finite-rank orientation moment formula

The spectator Grassmann integral in [caloron-orientation.md](caloron-orientation.md) has an exact generating function at arbitrary rank. It separates the rank-exponential scalar weight from the polynomial cost of any fixed-degree insertion. In particular, the orientation contraction needed by two minimal-spectator cubic profiles is nonzero at every $N\geq3$, not only in the explicit $SU(3)$ calculation.

This is a statement about the specified semiclassical orientation action at fixed moduli. It does not provide the complete thermal measure, a screened insertion, or control at growing 't Hooft coupling. The normalized Grassmann functional below is not a positive probability measure on the bilinears themselves.

## Convention and Gaussian identity

Set $M=N-2$ and introduce $\nu_u^A,\bar\nu_u^A$, $u=1,\ldots,M$, $A=1,\ldots,4$. Use the same conventions as the orientation note:

\[
Q^{AB}=\sum_u\bar\nu_u^A\nu_u^B,
\qquad
F^{AB}=\frac{Q^{AB}-Q^{BA}}{2\sqrt2},
\qquad
\mathcal E=\epsilon_{ABCD}F^{AB}F^{CD}.
\tag{1}
\]

The orientation action is $a\mathcal E$, with its known scalar coefficient $a=a_\nu$ at the chosen moduli. Choose the Berezin orientation so that the one-spectator result is $\int e^{-a\mathcal E}=12a^2$, as in the explicit calculation.

Let $\Sigma_I$, $I=1,\ldots,6$, be antisymmetric $4\times4$ matrices whose nonzero upper-triangular entries are

\[
\begin{array}{c|cc}
I&\text{first entry}&\text{second entry}\\ \hline
1&(12)=1&(34)=1\\
2&(12)=i&(34)=-i\\
3&(13)=1&(24)=-1\\
4&(13)=i&(24)=i\\
5&(14)=1&(23)=1\\
6&(14)=i&(23)=-i
\end{array}
\tag{2}
\]

They obey

\[
\sum_I(\Sigma_I)_{AB}(\Sigma_I)_{CD}=2\epsilon_{ABCD},
\qquad
\Sigma(x)^\dagger\Sigma(x)=|x|^2I\quad(x\in\mathbb R^6),
\qquad
\det\Sigma(z)=(z\cdot z)^2,
\tag{3}
\]

where $\Sigma(z)=\sum_Iz_I\Sigma_I$. The determinant identity follows immediately from its Pfaffian. Define the commuting even bilinears

\[
B_I=\sum_u\bar\nu_u^A(\Sigma_I)_{AB}\nu_u^B.
\]

Equation (3) gives $\sum_IB_I^2=4\mathcal E$. Gaussian integration of these nilpotent quantities is a finite polynomial identity:

\[
e^{-a\mathcal E}
=\pi^{-3}\int_{\mathbb R^6}d^6x\,
e^{-|x|^2+i\sqrt a\,x\cdot B}.
\tag{4}
\]

For any complex $4\times4$ source matrix $J$, integrating the spectator coordinates first gives the exact generator

\[
\boxed{
Z_M(a,J)
:=\int d^{8M}\nu\,
e^{-a\mathcal E+\sum_u\bar\nu_u J\nu_u}
=\pi^{-3}\int d^6x\,e^{-|x|^2}
\det\!\left(i\sqrt a\,\Sigma(x)+J\right)^M.
}
\tag{5}
\]

Both sides are finite polynomials. The square-root choice in (4)–(5) is immaterial after integration, and the identity extends to complex $a$. No positivity assumption for the original fermionic integral is being made.

## Partition factor and antisymmetric source

At $J=0$, equations (3) and (5) reduce the answer to a six-dimensional radial Gaussian moment:

\[
\boxed{
Z_M(a,0)
=a^{2M}\frac{\Gamma(2M+3)}{\Gamma(3)}
=\frac{(2M+2)!}{2}\,a^{2M}.
}
\tag{6}
\]

This gives $1$, $12a^2$, and $360a^4$ for $M=0,1,2$. The factorial is independent of temperature at fixed collective-coordinate convention; the entire thermal-to-vacuum orientation ratio therefore comes from the already computed change of $a$.

For $J=\Sigma(j)$, completing the Gaussian moment gives an explicit normalized source polynomial:

\[
\boxed{
\frac{Z_M(a,\Sigma(j))}{Z_M(a,0)}
={}_1F_1\!\left(-2M;3;\frac{j\cdot j}{a}\right)
=\frac{L_{2M}^{(2)}(j\cdot j/a)}{L_{2M}^{(2)}(0)}.
}
\tag{7}
\]

For example, write $i\sqrt a\,x+j=i\sqrt a\,(x-ij/\sqrt a)$. The Gaussian moment of $[(x-ij/\sqrt a)^2]^{2M}$ is $(2M)!L_{2M}^{(2)}(j^2/a)$. This identity may also be obtained directly by expanding the finite polynomial and applying Gaussian pairings.

Let $\langle\cdot\rangle_a$ mean division by (6). Odd moments of $B$ vanish, and the exact even tensor is

\[
\boxed{
\langle B_{I_1}\cdots B_{I_{2k}}\rangle_a
=\frac{(-1)^k2^k(2M)_{\underline{k}}}{(3)_k a^k}
\sum_{\text{pairing}}\prod_{(r,s)}\delta_{I_rI_s}.
}
\tag{8}
\]

Here $(2M)_{\underline{k}}$ is a falling factorial, and the expression vanishes for $k>2M$. In particular, $SU(4)$ invariance and differentiation in $a$ yield

\[
\boxed{
\langle F^{AB}F^{CD}\rangle_a
=-\frac{M}{12a}\epsilon^{ABCD},
\qquad
\langle\mathcal E\rangle_a=-\frac{2M}{a}.
}
\tag{9}
\]

The negative sign is legitimate for a normalized Grassmann functional. At $M=1$, (9) reproduces the independently evaluated integral $\int\mathcal E F^{12}F^{34}=1$ and $Z_1=12a^2$.

## General fixed-degree source bound

The arbitrary matrix source in (5) also controls bilinears not projected to the six-dimensional antisymmetric component. For source directions $J_1,\ldots,J_d$, view the determinant power as a determinant on a $4M$-dimensional block-diagonal space. Multilinearity in its columns and the Hadamard determinant bound give, for real $x$,

\[
\left|D^d\det(i\sqrt a\,\Sigma(x)+J)^M\big|_{J=0}
[J_1,\ldots,J_d]\right|
\leq (4M)_{\underline d}
(\sqrt{|a|}|x|)^{4M-d}\prod_i\|J_i\|.
\tag{10}
\]

This uses the unitary-up-to-scale property in (3). The number of ordered choices of columns is $(4M)_{\underline d}$, so no unrecorded factorial is hidden in (10).

Odd $d$ vanishes after the Gaussian integral by $x\mapsto-x$. For $d=2k\leq4M$ and $a\ne0$, dividing (10) by $|Z_M(a,0)|$ proves

\[
\boxed{
\left|D^{2k}_J\frac{Z_M(a,J)}{Z_M(a,0)}\Big|_{J=0}
[J_1,\ldots,J_{2k}]\right|
\leq
\frac{(4M)_{\underline{2k}}\Gamma(2M+3-k)}
{\Gamma(2M+3)|a|^k}
\prod_i\|J_i\|.
}
\tag{11}
\]

For $M\geq k$, a convenient coarse version is

\[
\left|\langle Q(J_1)\cdots Q(J_{2k})\rangle_a\right|
\leq\left(\frac{16M}{|a|}\right)^k\prod_i\|J_i\|,
\qquad Q(J)=\sum_u\bar\nu_uJ\nu_u.
\tag{12}
\]

Thus a fixed-degree insertion adds only a fixed power of rank after factoring (6), uniformly on compact complex moduli sets where $a$ stays away from zero. This is not an estimate for degree growing with rank, and it does not preclude an exact cancellation between several insertion terms.

## Use in the cubic channel

Closed spectator-color chains can be reduced to the $4\times4$ flavor bilinears before using (5). For example, if $P^{AB}_{uv}=\nu_u^A\bar\nu_v^B$, direct Grassmann reordering gives

\[
\operatorname{tr}_{\rm color}
(P^{A_1B_1}\cdots P^{A_dB_d})
=-Q^{B_1A_2}Q^{B_2A_3}\cdots Q^{B_dA_1}.
\tag{13}
\]

Identity color loops supply explicit powers of $M$. The finite number of scalar fields and propagators in the minimal-Yukawa cubic two-point insertion therefore permits finite-degree reductions of this kind; one must still perform its actual color and core-spinor contractions. Equation (12) bounds the resulting fixed-degree orientation factors rather than replacing those contractions.

In particular, the product of the two minimal-spectator cubic profiles uses the exact contraction

\[
\langle F^{12}F^{34}\rangle_{a_\nu}
=-\frac{N-2}{12a_\nu},
\]

which is nonzero for every $N\geq3$ when $a_\nu\ne0$. This extends one ingredient of the $SU(3)$ overlap calculation to arbitrary rank. On the relevant complex paired divisor, any claimed vanishing of the full residue must come from the complete profile/core contraction or the sum of terms, not from this orientation contraction alone.

The thermal-to-vacuum factor from (6) remains exactly $(1+2x^2)^{2N-4}$, as used in [caloron-determinant.md](caloron-determinant.md). The generator does not replace the classical instanton action, the nonzero-mode determinant, the core measure, infrared screening, or the analytic continuation. It isolates the rank cost of the finite-degree spectator insertions needed to test the actual pole mechanism.

## Reproduction

Run `uv run work/caloron-rank-moment.py` from the research-unit directory. The script checks the explicit matrix identities in (3), the source-polynomial normalization, and the first general moments. Equations (4)–(12) provide the arbitrary-rank argument; the finite checks are not a substitute for it.
