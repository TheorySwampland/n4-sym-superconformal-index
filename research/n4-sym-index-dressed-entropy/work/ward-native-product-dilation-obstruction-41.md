# Product closure and dilation obstruction

Date: 2026-10-25. Batch 41. The degree-two positive cone is closed under ordinary products of homogeneous symmetric functions. A cross-dilation of the parameters is not closed, and an arbitrary diagonal reserve cannot repair its simplest failure. The identities below give a structural test for a proposed three-row recursion; they do not prove a cone for any new three-row native family.

## Product closure

Let \(D=\partial_{p_1}\). For a homogeneous symmetric function \(f\) of degree \(m\ge2\), define

\[
F_f=D^m f,
\qquad
D^{m-2}f=A_fs_2+B_fs_{11},
\qquad V_f=(A_f,B_f).
\tag{1}
\]

Use the three generators

\[
\mathbf d=(1,1),\qquad
\mathbf r=(1,h),\qquad
\mathbf s=(u,1).
\tag{2}
\]

A positive integral cone means
\(V_f=C_f\mathbf d+R_f\mathbf r+S_f\mathbf s\), with \(C_f,R_f,S_f\in\mathbb Z_{\ge0}[h,u]\). Such a cone already implies
\(F_f=A_f+B_f=2C_f+(1+h)R_f+(1+u)S_f\ge_{\rm coeff}0\).

For homogeneous \(f,g\) of degrees \(m,n\ge2\), the Leibniz rule gives the exact identity

\[
\boxed{
\begin{aligned}
V_{fg}={}&
\binom{m+n-2}{m-2}F_gV_f
+\binom{m+n-2}{m}F_fV_g\\
&+\binom{m+n-2}{m-1}F_fF_g\mathbf d.
\end{aligned}}
\tag{3}
\]

Indeed only derivative allocations leaving degrees \((2,0)\), \((0,2)\), and \((1,1)\) survive. In the last case \(D^{m-1}f=F_fp_1\), \(D^{n-1}g=F_gp_1\), and \(p_1^2=s_2+s_{11}\). Thus positive integral cones for \(f,g\) give a positive integral cone for their ordinary product, with an explicit additional diagonal coefficient in the last line of (3).

The degree-one case is particularly simple:

\[
\boxed{V_{p_1f}=F_f\mathbf d+(m-1)V_f.}
\tag{4}
\]

Consequently multiplying a two-row native function by \(p_1\) supplies the complete Hilbert polynomial \(F_f\) as a diagonal reserve. Formula (4) applies before isolating any individual summand in a Pieri expansion. Positivity of the product alone does not justify subtracting its other Pieri summands.

## Forced row reserve

Every positive cone satisfies

\[
A-B=(1-h)R+(u-1)S.
\]

Specializing at \(u=1\) forces

\[
\boxed{R(h,1)=\frac{A(h,1)-B(h,1)}{1-h}
\in\mathbb Z_{\ge0}[h].}
\tag{5}
\]

This value is independent of the choice of cone gauge. In particular, adding any polynomial multiple of \(\mathbf d\) leaves the right side of (5) unchanged.

For an integer \(L\ge1\), write \([L]_h=1+h+\cdots+h^{L-1}\). The cross-dilation \(u\mapsto h^Lu\) changes the column generator into

\[
\mathbf s_L=(h^Lu,1).
\]

Its forced row specialization is

\[
\frac{h^L-1}{1-h}=-[L]_h.
\tag{6}
\]

Hence \(\mathbf s_L\) has no positive cone. More strongly, \(\mathbf s_L+Q(h,u)\mathbf d\) has no positive cone for any polynomial \(Q\), even when \(Q\) has nonnegative coefficients. A diagonal reserve cannot repair this cross-dilation.

More generally, a proposed decomposition

\[
V=Q\mathbf d+W\mathbf r+G\mathbf s_L
\]

can have a positive cone only if

\[
\boxed{W(h,1)-[L]_hG(h,1)\ge_{\rm coeff}0.}
\tag{7}
\]

Thus a recursion containing a shifted column contribution must supply a suitable row reserve somewhere in the complete expression. A large diagonal term by itself cannot satisfy this necessary condition.

## Positive repair identity

There are two elementary repairs using the row generator:

\[
\boxed{
\begin{aligned}
\mathbf s_L+[L]_h\mathbf r
&=[L]_h\mathbf d+h^L\mathbf s,\\
\mathbf s_L+u[L]_h\mathbf r
&=hu[L]_h\mathbf d+\mathbf s.
\end{aligned}}
\tag{8}
\]

Both are exact polynomial identities with positive coefficients. They provide sufficient reserve conditions stronger than the necessary specialization (7).

For example, let \(V=C\mathbf d+R\mathbf r+S\mathbf s\) be a positive cone, and denote substitution \(u\mapsto h^Lu\) by a superscript \({}^{(L)}\). Applying (8) term by term gives

\[
\boxed{
V(h,h^Lu)+[L]_hS^{(L)}\mathbf r
=\bigl(C^{(L)}+[L]_hS^{(L)}\bigr)\mathbf d
+R^{(L)}\mathbf r+h^LS^{(L)}\mathbf s.
}
\tag{9}
\]

An alternative repair replaces the added row coefficient by \(u[L]_hS^{(L)}\), the new diagonal coefficient by \(C^{(L)}+hu[L]_hS^{(L)}\), and the new column coefficient by \(S^{(L)}\). Transposition gives the corresponding statements for \(h\mapsto u^Lh\), with row and column exchanged.

## Scope

The [all-two-row theorem](ward-native-all-two-row-positive-cone-40.md) can therefore be propagated through ordinary multiplication, and through parameter dilations accompanied by the explicit reserve in (8) or (9). For a genuine three-row Pieri or restriction formula, two separate issues remain: isolating the desired native summand from a positive product, and supplying the row or column reserve needed by any cross-dilated terms. These identities identify those obligations exactly; no endpoint scan or new three-row positivity claim is used.
