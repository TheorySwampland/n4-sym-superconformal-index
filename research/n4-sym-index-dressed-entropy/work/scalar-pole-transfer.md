# Scalar pole transfer

Date: 2026-10-18. A component formed from complete principal parts at scalar roots of order \(o(N)\) admits signed \(L^2\) transport between arbitrarily narrow fixed intensive windows, with conditioning \(\exp[O(N\log^2N)]\). The remaining index estimate is a relative norm of the omitted component on the source and target windows. No bound for that actual residual is established here.

The onset theorem in [scalar-onset.md](scalar-onset.md) gives exact coefficient rate \(S_0\) at a fixed high-density onset and upper rate \(S_0\) everywhere on its outward scalar ray. The theorem below supplies a sufficient, computable condition for the missing lower transport. It uses the scalar module factorization already proved in [scalar-module.md](scalar-module.md).

## Recurrence transfer

Let

\[
F(t)=\prod_{\nu=1}^{d}(1-\lambda_\nu t)
=\sum_{j=0}^d f_jt^j,\qquad |\lambda_\nu|=1.
\]

Repeated roots are allowed. A Hilbert-space-valued sequence \(s_k\), extended to all integer \(k\), is a homogeneous \(F\)-sequence if

\[
\sum_{j=0}^d f_js_{k-j}=0\qquad(k\in\mathbb Z).
\tag{1}
\]

Let \(A\) be any finite set of source indices, and let \(T=[v-d+1,v]\) be a target block of length \(d\), with \(a:=\min A\) and \(\max A\leq v\). Put \(J=v-a\). There is an explicit linear transfer map \(M_{A,T}\) such that

\[
s_A=M_{A,T}s_T,\qquad
\|M_{A,T}\|_{2\to2}\leq
\|F\|_1
\sum_{j=0}^{J}|[t^j](F^{\mathrm{rev}})^{-1}|
\leq 2^d\binom{J+d}{d},
\tag{2}
\]

where

\[
F^{\mathrm{rev}}(t)=f_d^{-1}t^dF(t^{-1}).
\]

In particular,

\[
\boxed{\|s_A\|_2\leq
2^d\binom{J+d}{d}\,\|s_T\|_2.}
\tag{3}
\]

No positivity or phase restriction on \(s\) enters this statement.

To construct \(M\), reverse the target data: \(y_j=s_{v-j}\), \(0\leq j<d\). Write \(g_j=[t^j]F^{\mathrm{rev}}\), and form the startup forcing

\[
b_i=\sum_{j=0}^{i}g_jy_{i-j},
\quad 0\leq i<d,\qquad b_i=0\quad(i\geq d).
\tag{4}
\]

With \(h_j=[t^j](F^{\mathrm{rev}})^{-1}\), the unique backward homogeneous extension is

\[
x_r=\sum_{i=0}^{\min(r,d-1)}h_{r-i}b_i,
\qquad (M_{A,T}y)_k=x_{v-k}\quad(k\in A).
\tag{5}
\]

Indeed \(x_r=s_{v-r}\), and the reversed recurrence makes its forcing vanish for \(r\geq d\). Young's convolution inequality on \(\ell^2\) gives the first bound in (2), with no additional square-root dimension factor. Since every root has unit modulus,

\[
\|F\|_1\leq2^d,\qquad
|h_j|\leq\binom{j+d-1}{d-1}.
\]

Summing the latter inequality proves the second bound in (2).

For \(J=O(N^2)\) and \(d=o(N^2)\),

\[
\log\!\left(2^d\binom{J+d}{d}\right)
=O\!\left(d+d\log(1+N^2/d)\right)=o(N^2).
\tag{6}
\]

Thus any specified pole component of subquadratic recurrence degree has subexponential block conditioning. The source need not itself be a \(d\)-block; (3) also controls its whole window.

## Complete low-order projection

For \(SU(N)\), set

\[
E_N(t)=\prod_{j=2}^N(1-t^j),\qquad
C_{N,\beta}(t)=\frac{P_{N,\beta}(t)}{E_N(t)}.
\]

The multiplicity of a scalar root \(\zeta\) of order \(d\) in \(E_N\) is

\[
m_d=
\begin{cases}
N-1,&d=1,\\
\lfloor N/d\rfloor,&2\leq d\leq N.
\end{cases}
\tag{7}
\]

Choose an integer cutoff \(1\leq q_N\leq N\). Define the retained component by its complete principal parts:

\[
S_{N,\beta}(t)=
\sum_{\substack{\zeta:\ \operatorname{ord}\zeta\leq q_N}}
\sum_{j=1}^{m_{\operatorname{ord}\zeta}}
\frac{A_{N,\beta;\zeta,j}}{(1-t/\zeta)^j}.
\tag{8}
\]

The coefficients are finite, explicit jets:

\[
\boxed{
A_{N,\beta;\zeta,j}
=[u^{m_d-j}]
\frac{u^{m_d}P_{N,\beta}(\zeta(1-u))}
{E_N(\zeta(1-u))},
\qquad d=\operatorname{ord}\zeta.
}
\tag{9}
\]

The fraction after multiplication by \(u^{m_d}\) is analytic at \(u=0\). Equation (9) needs derivatives only through order \(m_d-1\). Vanishing principal-part coefficients are allowed.

This projection retains every pole order at the selected roots, including their highest orders. Its coefficient sequence is a sum of

\[
A_{N,\beta;\zeta,j}
\binom{k+j-1}{j-1}\zeta^{-k},
\tag{10}
\]

which has a polynomial-exponential extension to all integer \(k\). One convenient annihilator is

\[
F_{N,q_N}(t)=
\prod_{d=1}^{q_N}(1-t^d)^{m_d}.
\tag{11}
\]

It may contain more multiplicity at a selected root than is necessary, but all its roots belong to the selected set. Write

\[
\ell_N=\sum_{d\leq q_N}m_d,\qquad
d_N=\deg F_{N,q_N}=\sum_{d\leq q_N}dm_d.
\]

Then

\[
\ell_N\leq N(1+\log q_N),\qquad d_N\leq Nq_N.
\tag{12}
\]

The product form gives a stronger version of (2). Its coefficient norm is at most \(2^{\ell_N}\), and its inverse has nonnegative coefficients. A monomial of degree at most \(J\) in that inverse is an occupation vector of \(\ell_N\) colored factors, with total occupation at most \(J\). Hence

\[
\boxed{
\|M_{A,T}\|_{2\to2}\leq
K_N(J):=
2^{\ell_N}\binom{J+\ell_N}{\ell_N},
\qquad |T|=d_N.
}
\tag{13}
\]

The reversed polynomial differs from (11) by no factor after its constant term is normalized, so the same inverse estimate applies backward. For \(J=O(N^2)\),

\[
\log K_N(J)=O(N\log^2N)=o(N^2).
\tag{14}
\]

If \(q_N=o(N)\), then \(d_N=o(N^2)\). Such a target block fits inside every fixed positive intensive window for all sufficiently large ranks. For example, \(q_N=\lfloor\sqrt N\rfloor\) retains complete principal parts at an increasing collection of scalar roots while using blocks of length at most \(N^{3/2}\).

## Endpoint residual

Define the actual residual coefficient sequence by

\[
r_{N,\beta}(k)=c_N(k,\beta)-[t^k]S_{N,\beta}(t).
\tag{15}
\]

Equivalently its generating function consists of the polynomial quotient in division by \(E_N\), together with all principal parts at roots of order greater than \(q_N\). This definition is canonical once the cutoff is chosen.

Fix the same finite transverse label set \(B\) on source and target, with any positive weights, and regard each scalar coefficient as a vector in \(\ell^2(B)\). The transfer map in (5) acts only on the scalar coordinate. Since it transfers the retained component exactly,

\[
c_A-M_{A,T}c_T=r_A-M_{A,T}r_T.
\tag{16}
\]

Put

\[
\mathfrak R_{A,T}
=\|r_A-M_{A,T}r_T\|_2.
\]

Then

\[
\boxed{
\|c_T\|_2\geq
\frac{\|c_A\|_2-\mathfrak R_{A,T}}{K_N(J)}.
}
\tag{17}
\]

The combined residual norm preserves cancellation between the two endpoint residuals. A simpler sufficient estimate is

\[
\mathfrak R_{A,T}
\leq\|r_A\|_2+K_N(J)\|r_T\|_2.
\tag{18}
\]

For example, if the right side is at most \((1-\delta)\|c_A\|_2\), then

\[
\|c_T\|_2\geq\delta K_N(J)^{-1}\|c_A\|_2.
\tag{19}
\]

This criterion requires residual control on two coefficient windows. It does not require an absolute defect bound at every scalar charge between them, as in the sufficient full-corridor condition of [scalar-transport.md](scalar-transport.md). Formula (16) also gives a cancellation-preserving finite linear expression in the original endpoint coefficients; replacing it by a sum of individual recurrence forcing norms would lose this distinction.

## Onset application

Let \(A_N(\epsilon)\) and \(U_N(\epsilon)\) be scalar source and target windows around the onset and a fixed later point on the same scalar ray. Use the same transverse window \(B_N(\epsilon)\), and choose \(q_N=o(N)\). At every fixed \(\epsilon>0\), a target \(d_N\)-block \(T_N\) fits in \(U_N(\epsilon)\) eventually. The source-to-target distance and \(J\) are \(O(N^2)\).

There are only polynomially many coefficient labels in these windows: the three transverse coordinates contribute \(O(N^6)\) labels, and the scalar coordinate contributes \(O(N^2)\). In the unweighted norm used for the coefficient envelope, the onset's \(L^1\) coefficient norm and its \(L^2\) norm therefore have the same \(N^2\) exponential rate. One may apply (17) to the whole source window. Alternatively, cover that window by polynomially many \(d_N\)-blocks, selecting one whose \(L^1\) mass is at least the total divided by the block count. The inequality

\[
\|c_A\|_2\geq
\frac{\|c_A\|_1}{\sqrt{d_N|B_N(\epsilon)|}}
\tag{20}
\]

then gives a source block with the same exponential rate. The final covering block may overlap its predecessor, which avoids an uncovered short remainder.

Suppose the actual residual has a strict upper entropy gap below \(S_0\) on both entire source and target windows, uniformly for all sufficiently large \(N\) and sufficiently small fixed \(\epsilon\). The selected source block need not be known in advance: its residual norm is bounded by that of the complete source window. Equations (14), (18), and the onset lower bound make the residual term exponentially smaller than the source norm. Equation (17) transfers the source lower rate to the target block, and hence to the full target window.

Taking \(N\to\infty\) first and then \(\epsilon\downarrow0\) gives the desired lower rate \(S_0\). Together with the upper bound in scalar-onset.md, this would prove equality along the outward ray. More generally, a direct relative estimate \(\mathfrak R_{A,T}\leq(1-\delta_N)\|c_A\|_2\) suffices whenever \(\log\delta_N^{-1}=o(N^2)\).

No such estimate for (15) or (16) has been established for the actual index. In particular, the polynomial quotient can persist through scalar degree \(O(N^3)\), and the omitted principal parts may cancel the retained part in either endpoint window. Allowing \(q_N\to\infty\) eventually includes every fixed-order scalar root, but does not prove that those roots carry the onset entropy.

## Gram criterion

For any chosen finite pole set with multiplicities, let \(v(k)\) be the row vector of basis functions in (10), and define

\[
G_W=\sum_{k\in W}v(k)^*v(k).
\tag{21}
\]

The best squared uniform transfer constant between two windows is

\[
\inf\{C^2:G_A\preceq C^2G_T\}.
\tag{22}
\]

It is finite exactly when \(\ker G_T\subseteq\ker G_A\). If \(G_T\) is positive definite, it equals

\[
\lambda_{\max}\!\left(G_T^{-1/2}G_AG_T^{-1/2}\right).
\tag{23}
\]

These finite matrices provide a checkable alternative when a more tailored pole selection is available. The explicit recurrence bound above guarantees subexponential conditioning for the indicated low-order projection without evaluating these matrices.

For the full denominator, the pole-space dimension is \(\deg E_N=N(N+1)/2-1\). Arbitrarily short intensive windows cannot uniformly observe that whole space. The exact proper-rational obstruction, which retains every scalar pole, is recorded separately in [scalar-pole-observation.md](scalar-pole-observation.md). Thus subtracting only the polynomial quotient does not by itself justify a local lower bound; a controlled projection or an actual-vector observability estimate is still needed.
