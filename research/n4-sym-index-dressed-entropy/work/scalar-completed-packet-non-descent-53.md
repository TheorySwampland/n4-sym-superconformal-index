# A completed physical packet and its non-descent

Date: 2026-10-27. Batch 53. The normalized scalar kernel has a nonzero covariance on a packet made from the actual vacuum and first-flavor source coefficients. Its kernel is therefore not stable under the physical first-letter insertion, even after the complete signed string assembly. For the actual maximal-string factor, an explicit compatible packet has zero completed current but acquires a nonzero current after multiplication.

There is also a concrete closure: retaining the completed current together with its actual \(N\)-string contribution gives a two-current packet on which that factor and its inverse act with subquadratic coefficient cost. The obstruction is descent from this packet to its completed component alone. The finite-degree witness below is an exact algebraic obstruction, not a quadratic entropy-loss theorem.

## The actual physical packet

Let \(\chi=\chi_{\mathrm{adj}}\),
\[
D_N(x)=\prod_{j=2}^N(1-x^j),
\qquad E_N=\frac{N(N-1)}2,
\]
and define the normalized complete scalar functional
\[
\mathscr L_N[F]
=D_N(x)\int_{SU(N)}\operatorname{PE}[x\chi(z)]F(x,z)\,dU.
\tag{1}
\]
It is first defined for \(|x|<1\) and then continued as in [the complete string formula](scalar-chain-continuation.md). For a finite physical coefficient insertion, (1) is a polynomial. Its exterior string representation includes every composition with its original sign and normalization.

The full residual source is
\[
\mathcal A=\operatorname{PE}[g\chi],
\qquad
g=(1-x)\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p.
\tag{2}
\]
Its transverse vacuum and first \(u\)-coefficient are exactly
\[
A_0=1,
\qquad
A_u=B:=(1-x)\chi.
\tag{3}
\]
Thus the following packet uses actual original-charge source coefficients, rather than an independently chosen gauge test:
\[
b_N(x)=x-x^N,
\qquad
F_N(x,z)=B(x,z)-b_N(x)A_0.
\tag{4}
\]
Here \(A_u\) and \(A_0\) are extracted coefficient insertions with different original transverse labels. Equations involving \(F_N\) are identities on their generated linear module; \(F_N\) is not asserted to be a single physical index coefficient. To retain one homogeneous original charge, use \(uF_N=uA_u-u b_NA_0\), assigning the common \(u\) label to both terms.

The adjoint harmonic polynomial is \(x+\cdots+x^{N-1}\), so
\[
\mathscr L_N[1]=1,
\qquad
\mathscr L_N[B]=b_N,
\qquad
\boxed{\mathscr L_N[F_N]=0.}
\tag{5}
\]
For every string composition \(\ell\), use the compatible pullback \(F_N(\mathcal O_\ell)\). The family is obtained from the same global physical packet (4) on every composition; its entries are not independently assigned marks.

## The completed kernel is not an insertion ideal

The exact adjoint-square harmonic identity in [the scalar degree calculation](scalar-degree.md) gives
\[
\begin{aligned}
\mathscr L_N[B^2]
={}&1+x^2-x^{N-1}-x^N-2x^{N+1}
+x^{2N-1}+x^{2N}.
\end{aligned}
\tag{6}
\]
Subtracting \(b_N^2\) proves the exact completed covariance
\[
\boxed{
\mathscr L_N[BF_N]
=\mathscr L_N[B^2]-\mathscr L_N[B]^2
=(1-x^{N-1})(1-x^N).
}
\tag{7}
\]
This is nonzero for generic \(x\) at every \(N\ge2\). Hence the kernel of the completed functional is not an ideal under multiplication by the actual first physical source coefficient.

The second moment also occurs in an actual unprojected four-charge coefficient. Direct extraction from (2) gives
\[
A_{(1,1,0)}=(1+x)(B^2-B).
\tag{8}
\]
The two first-order flavor letters and the \(p,q\) pair produce the square term; the direct \(uv\) and \(pq=xuv\) letters produce the linear subtraction. Equation (7) therefore does not introduce an unsigned representation sector in place of the physical source.

For real \(0<x<1\), the normalized scalar kernel in (1) is a probability measure. Equation (7) is then its actual variance of the real observable \(B\). This interpretation is used only to explain the covariance; the polynomial identity (7) holds at complex scalar fugacity by continuation.

## The maximal-string contribution

Set the length cutoff to \(L=N-1\). The only composition with a string longer than \(L\) is the actual one-string composition \((N)\). All other compositions retain the factor one. Introduce
\[
T_N(x)=\sum_{j=0}^{N-1}x^{-j},
\qquad
\Delta_N=(1-x)S_N(x)S_N(x^{-1})
=(1-x^N)T_N(x),
\tag{9}
\]
where \(S_N(x)=1+x+\cdots+x^{N-1}\). On the \(N\)-string, the actual long-source factor from [batch 52](scalar-long-string-source-factor-52.md) is
\[
\mathcal E_N=\operatorname{PE}[h\Delta_N],
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\tag{10}
\]
It includes both interaction orientations and every source mode. Its center dependence cancels because there is only one string.

For a compatible ratio-invariant insertion \(F\), the complete normalized \(N\)-string contribution is
\[
\begin{aligned}
\mathscr J_N[F]
&=(-1)^{N-1}(x;x)_N x^{-E_N}
\oint\frac{F(z,xz,\ldots,x^{N-1}z)}{1-x^N}\frac{dz}{2\pi iz}\\
&=(-1)^{N-1}x^{-E_N}(x;x)_{N-1}
F(1,x,\ldots,x^{N-1}).
\end{aligned}
\tag{11}
\]
This is an actual term of the completed signed continuation. Its sign, scalar denominator, SU normalization, and center integral have all been retained.

On this configuration, the packet (4) evaluates to
\[
\begin{aligned}
F_N(\mathcal O_N)
&=\Delta_N-(1-x)-(x-x^N)\\
&=(1-x^N)(T_N-1).
\end{aligned}
\tag{12}
\]
Consequently
\[
\boxed{
\mathscr J_N[F_N]
=(-1)^{N-1}x^{-E_N}(x;x)_N(T_N-1)\ne0.
}
\tag{13}
\]
The completed physical current in (5) vanishes, while its actual maximal-string component does not.

## Exact non-descent of the long factor

Multiply every composition by its actual long factor at cutoff \(N-1\), and denote the resulting completed functional by \(\mathscr L_N^{\mathcal E}\). Since only the \(N\)-string changes, the full signed assembly gives exactly
\[
\boxed{
\mathscr L_N^{\mathcal E}[F]
=\mathscr L_N[F]+(\mathcal E_N-1)\mathscr J_N[F].
}
\tag{14}
\]
In particular \(\mathscr L_N^{\mathcal E}[F_N]=(\mathcal E_N-1)\mathscr J_N[F_N]\), even though \(\mathscr L_N[F_N]=0\).

The first physical \(u\)-coefficient of \(\mathcal E_N\) is \(\Delta_N\). Equations (9), (13), and (14) give the explicit nonzero coefficient
\[
\boxed{
[u]\mathscr L_N^{\mathcal E}[F_N]
=(-1)^{N-1}x^{-E_N}(x;x)_N
(1-x^N)T_N(T_N-1).
}
\tag{15}
\]
For the homogeneous packet \(uF_N\), the same displayed expression is \([u^2]\mathscr L_N^{\mathcal E}[uF_N]\). Thus restoring the original charge label preserves the non-descent identity while moving its displayed first-order change to transverse degree two.

No other composition contributes at this order to the change, because its long factor is exactly one. Thus (15) cannot be removed by a missing sign or an omitted completion term. The inverse long factor gives the negative of (15) at first order and has the same non-descent obstruction.

There is therefore no operator depending only on \(\mathscr L_N[F]\) that reproduces \(\mathscr L_N^{\mathcal E}[F]\) for every packet in the scalar-polynomial module generated by the physical coefficients \(A_0,A_u\). The zero packet and \(F_N\) have the same completed image but different transformed images. In particular, no norm bound for such a descended linear operator can hold on this module. This is a statement on a compatible physical source family after the complete kernel and signed assembly, not merely on arbitrary gauge marks before integration.

## A closed two-current packet

Keeping the actual missing component does give an exact closure. Define
\[
\mathbf C_N[F]=
\begin{pmatrix}\mathscr L_N[F]\\\mathscr J_N[F]\end{pmatrix}.
\]
On this packet the maximal-string factor acts by
\[
\boxed{
\mathbf C_N^{\mathcal E}
=\begin{pmatrix}1&\mathcal E_N-1\\0&\mathcal E_N\end{pmatrix}
\mathbf C_N,
\qquad
\mathbf C_N
=\begin{pmatrix}1&\mathcal E_N^{-1}-1\\0&\mathcal E_N^{-1}\end{pmatrix}
\mathbf C_N^{\mathcal E}.
}
\tag{16}
\]
The formula also applies after the family has been multiplied: only the \(N\)-string component changes, so no renewed compatibility assumption is needed to compose the two matrices.

At scalar radius \(|\log R|\le\kappa/N^2\) and fixed strict transverse radii, the effective endpoint count is \(Q=2N\). The complete coefficient-norm theorem of batch 52 therefore gives
\[
\|\mathcal E_N\|,\ \|\mathcal E_N^{-1}\|\le e^{C_{\beta,\kappa}N}.
\tag{17}
\]
The two matrices in (16) consequently have coefficient convolution norm at most \(1+2e^{C_{\beta,\kappa}N}\) on the sum of the two current norms. This is an invertible bounded operator on a concrete post-kernel packet. Its loss is subquadratic, and no gauge marks remain hidden in the packet.

For the actual complete source itself, the maximal-string current is also subquadratic. On that string,
\[
\mathcal A(\mathcal O_N)
=\operatorname{PE}[h\{\Delta_N-(1-x)\}],
\]
whose grouped source coefficient count is at most \(2N+2\). Its full weighted coefficient norm is \(e^{O_{\beta,\kappa}(N)}\). The scalar prefactor in (11) has coefficient norm at most
\[
R^{-E_N}\prod_{j=1}^{N-1}(1+R^j)=e^{O_\kappa(N)}.
\]
Thus
\[
\boxed{\quad
\|\mathscr J_N[\mathcal A]\|_{\mathrm{original\ charge}}
\le e^{O_{\beta,\kappa}(N)}.
\quad}
\tag{18}
\]
This is an upper bound for the complete signed physical maximal-string period after its kernel. It is not a lower bound for that sector's contribution to the index.

The component can have negative scalar powers. The norm uses their actual Laurent weights in the original four variables; it does not treat the component as a separate index with the physical support cone.

The maximal-string packet therefore illustrates both conclusions precisely. It closes after retaining one genuine additional period, and that period has no quadratic coefficient entropy for the actual source. Nevertheless the exact operator cannot descend to the completed scalar image alone, as (15) proves. Extending closure to compositions containing long strings together with short strings requires their joint physical marked currents; equations (7) and (15) rule out eliminating that information by compatibility alone. The separate [physical marked-packet gap](scalar-physical-marked-packet-gap-53.md) addresses quadratic post-kernel loss. The finite-degree witness here does not establish such a loss or settle the general four-charge capture comparison.
