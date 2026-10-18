# Signed scalar transport

Date: 2026-10-17. Scalar finite differences give an exact inequality between separated coefficient blocks, with no positivity assumption on the index. A single factor (1-t^N) has a lossless block inequality; a band of scalar factors has subexponential conditioning and can resolve shrinking intensive windows. The established undressed local entropy also survives every scalar annihilator considered here. These statements give a precise target-or-defect alternative, not a lower bound on a dressed plateau.

## Coefficient norm

Write (t=x_1) and

\[
I_N(t,z,w,p)=\sum_{k\ge0,\,\beta}c_N(k,\beta)t^kz^{\beta_2}w^{\beta_3}p^{\beta_4}.
\tag{1}
\]

The original fourth label \(\beta_4\) may be negative. Fix any finite transverse label set \(B\), and for a scalar integer interval \(A\) define

\[
\|c_A\|_B=\sum_{\beta\in B}\sum_{k\in A}|c(k,\beta)|.
\tag{2}
\]

Coefficients are combined before taking absolute values. All following inequalities also hold for complex vector-valued sequences with an arbitrary norm, so summing over \(B\) introduces no sign assumption. Put \(c(k,\beta)=0\) for \(k<0\).

## Disjoint scalar path

Define the exact defect

\[
b(k,\beta)=c(k,\beta)-c(k-N,\beta),
\qquad b=[t^k](1-t^N)I_N.
\tag{3}
\]

For integers \(a,L\ge0\), let

\[
A=[a,a+N-1],\quad T=[a+L,a+L+N-1],\quad
F=[a+N,a+L+N-1].
\]

An interval with its upper endpoint below its lower endpoint is empty. Then

\[
\boxed{\quad \|c_A\|_B\le\|c_T\|_B+\|b_F\|_B.\quad}
\tag{4}
\]

For each \(k\in A\), there is exactly one \(k'\in T\) congruent to \(k\) modulo \(N\), and \(k'\ge k\). Telescoping gives

\[
c(k,\beta)=c(k',\beta)
-\sum_{r=k+N,k+2N,\ldots,k'}b(r,\beta).
\tag{5}
\]

The paths belonging to different source indices are disjoint, and every path lies in \(F\). Taking norms proves (4). There is no multiplicative loss, and the target need not be a scalar prefix. Both blocks have intensive width \(O(N^{-1})\).

## Rank band

For \(0\le M<N\), put

\[
E_{M,N}(t)=\prod_{j=M+1}^N(1-t^j),\quad h=N-M,
\quad S=\deg E_{M,N}=\frac{h(2N-h+1)}2,
\qquad b=E_{M,N}c.
\tag{6}
\]

Let

\[
A=[a,a+S-1],\quad T=[a+L,a+L+S-1],\quad
F=[a+S,a+L+S-1].
\]

Define the nonnegative restricted partition coefficients and their prefix sum by

\[
p_{M,N}(k)=[t^k]E_{M,N}(t)^{-1},\qquad
G_{M,N}(K)=\sum_{k=0}^Kp_{M,N}(k).
\tag{7}
\]

The signed block inequality is

\[
\boxed{
\|c_A\|_B\le G_{M,N}(L+S-1)
\left(2^h\|c_T\|_B+\|b_F\|_B\right).
}
\tag{8}
\]

To prove it, write \(E_{M,N}=\sum_{j=0}^Sq_jt^j\), so \(q_{S-j}=(-1)^hq_j\). Reverse the sequence about \(K=a+L+S-1\): set \(x_r=c(K-r)\) for \(r\ge0\), and zero for negative \(r\). For \(f=E_{M,N}x\), the first \(S\) forcing terms have total norm at most \(2^h\|c_T\|_B\). For \(S\le r\le L+S-1\), reciprocity gives

\[
f_r=(-1)^hb(K-r+S).
\tag{9}
\]

These are precisely the forcing terms indexed by \(F\), in reverse order. Convolution with \(E_{M,N}^{-1}\), followed by the prefix norm bound, proves (8). The source block is contained in that reversed prefix. Positivity is used only for the explicit inverse partition kernel; the original coefficients and the defect remain signed.

## Uniform conditioning

Every monomial in \(E_{M,N}^{-1}\) corresponds to occupations \(r_j\ge0\). If its degree is at most \(K\), then \(\sum_jr_j\le\lfloor K/(M+1)\rfloor\). Hence

\[
G_{M,N}(K)\le
\binom{h+\lfloor K/(M+1)\rfloor}{h}.
\tag{10}
\]

For \(L=O(N^2)\) and \(h=o(N)\), equations (6) and (10) give

\[
S=o(N^2),\qquad
\log\left(2^hG_{M,N}(L+S-1)\right)
=O\!\left(h+h\log(1+N/h)\right)=o(N).
\tag{11}
\]

For fixed \(h\), the blocks have width \(O(N)\) and the cost is polynomial in \(N\). For arbitrary \(h\le N\) and \(K=O(N^2)\), comparison with unrestricted partitions gives

\[
G_{M,N}(K)\le(K+1)\exp\left(\pi\sqrt{2K/3}\right)=e^{O(N)}.
\tag{12}
\]

Indeed the Euler product at \(t=e^{-s}\) has logarithm at most \(\pi^2/(6s)\), and coefficient extraction followed by minimization of \(sK+\pi^2/(6s)\) proves (12). Across a polynomial scalar distance \(K=N^{O(1)}\), the simpler occupation bound \(G_{M,N}(K)\le(K+1)^h\) still gives \(\log G=O(N\log N)=o(N^2)\).

There is also an exact scalar lower-set comparison. Let \(D\) be any finite set of coefficient labels whose fiber at each transverse label is a scalar prefix, with maximal scalar degree at most \(K\). Then

\[
\|E_{M,N}c\|_D\le2^h\|c\|_D,
\qquad
\|c\|_D\le G_{M,N}(K)\|E_{M,N}c\|_D.
\tag{13}
\]

Thus scalar lower-set norms have the same \(N^2\) exponential rate before and after a rank-band annihilator. The same applies to the full scalar denominator. This does not identify the rate in a prescribed later local window.

## Entropy on the established open patch

Let \(\mathcal O\) be the open undressed charge set in [canonical-neighborhood.md](canonical-neighborhood.md), and let \(S(\alpha)\) denote its proved exact local entropy. For any rank-dependent subset \(R_N\subseteq\{1,\ldots,N\}\), set

\[
E_N(t)=\prod_{j\in R_N}(1-t^j),\qquad B_N=E_NI_N.
\tag{14}
\]

The exact local coefficient entropy of \(B_N\) is also \(S(\alpha)\) at every \(\alpha\in\mathcal O\).

To see this, restrict to the fixed fugacity neighborhood used for a given point of \(\mathcal O\). Its scalar coordinate satisfies \(|t|\le r<1\), independently of rank. Uniformly in \(R_N\),

\[
0<\prod_{j\ge1}(1-r^j)
\le |E_N(t)|
\le\prod_{j\ge1}(1+r^j)<\infty.
\tag{15}
\]

The products and their inverses also have uniformly bounded fixed derivatives on a smaller scalar disk. Multiplication by \(E_N\) therefore preserves the local nonzero canonical estimate and the whole-torus upper pressure. Its squared-coefficient pressure remains exactly the same function \(P\). The eight-tilt localization proof in canonical-neighborhood.md then applies unchanged, with the same charge gradient and entropy.

In particular, the full \(SU(N)\) scalar numerator

\[
P_N^{SU}=\prod_{j=2}^N(1-t^j)I_{SU(N)}
\tag{16}
\]

already has the positive local entropy established there. For \(U(N)\), the scalar product also includes \(j=1\). Scalar normalization does not automatically remove the known core entropy.

## Squared defect and phase

There is a sharper relative certificate in a Hilbert coefficient norm. Give the same finite transverse set \(B\) positive weights \(w_\beta\), and regard \(c_k=(c_N(k,\beta))_{\beta\in B}\) as a vector in \(\ell^2(B,w)\). For a scalar window \(W\) of width \(w\), integers \(m,q\ge1\), and \(|\eta|=1\), define

\[
A_j^2=\sum_{k\in W}\|c_{k+jm}\|^2,\quad
g_\eta(k)=c_k-\eta c_{k-m},\quad
E_\eta=\sum_{j=1}^q\sum_{k\in W}\|g_\eta(k+jm)\|^2.
\tag{17}
\]

Telescoping with the phase \(\eta\), followed by the triangle and Cauchy–Schwarz inequalities, gives

\[
|A_q-A_0|\le\sqrt{qE_\eta}.
\tag{18}
\]

Write \(\mu(l)=\#\{j\in[1,q]:l-jm\in W\}\), and put

\[
X=\sum_l\mu(l)\|c_l\|^2,\quad
Y=\sum_l\mu(l)\|c_{l-m}\|^2,\quad
R=\sum_l\mu(l)\sum_{\beta\in B}w_\beta
c_N(l,\beta)\overline{c_N(l-m,\beta)}.
\]

The optimal phase is \(\eta=R/|R|\) when \(R\ne0\), and the exact minimum is

\[
E_* =X+Y-2|R|
=(\sqrt X-\sqrt Y)^2+2(\sqrt{XY}-|R|),
\qquad A_q\ge A_0-\sqrt{qE_*}.
\tag{19}
\]

The two nonnegative terms record norm variation and failure of phase coherence. If \(qE_*\le(1-\delta)^2A_0^2\) for a fixed \(\delta>0\), the target norm is at least \(\delta A_0\). Conversely, an exponentially smaller target forces \(E_*\ge(1-o(1))A_0^2/q\). With \(m\asymp N\), \(q=O(N)\), and \(w=O(N^2)\), these comparisons cost only polynomial factors.

For weights \(w_\beta=e^{-2\boldsymbol\beta_\perp\cdot\beta}\), each summand in \(E_\eta\) is exactly a torus Parseval norm of the finite coefficient projection of \((1-\eta t^m)I_N\) onto \((W+jm)\times B\). The projection is taken before setting \(|t|=1\); scalar-boundary convergence is unnecessary. Neither boundedness of this insertion nor the known canonical patch currently gives the relative estimate in (19).

## Target or defect

Fix a proved source point \(\alpha^{(0)}=(a_0,\beta_0)\in\mathcal O\), and a later target \(\alpha^{(1)}=(a_1,\beta_0)\), with \(a_1>a_0\). The target may lie in a genuinely dressed plateau. Partition a small source scalar window into \(N\)-coefficient blocks, keeping the same transverse window. At least one block carries the source window norm divided by \(O(N)\). Apply (4) to that block and an \(N\)-coefficient block inside the target window. Alternatively use (8) with \(h=o(N)\); the number of blocks and the conditioning both cost zero at scale \(N^2\).

Consequently, rank by rank, source mass is bounded by a subexponential factor times the sum of target mass and exact defect mass in the intervening scalar corridor. A uniform strict upper entropy bound for that entire defect corridor below \(S(\alpha^{(0)})\) would imply

\[
s_-(\alpha^{(1)})\ge S(\alpha^{(0)}).
\tag{20}
\]

The defect upper bound must hold uniformly for all sufficiently large ranks and for the shrinking transverse windows used in localization. Without it, the rigorous conclusion is an alternative: target suppression forces an equally large defect contribution on the bridge. The two alternatives can occur on different rank subsequences, so a limsup dichotomy cannot be promoted to a liminf lower bound.

There is presently no established bridge-defect gap. The defect mass can concentrate arbitrarily close to the source, and (15) shows that the rank-band defect itself retains the known source entropy. Equations (4), (8), and (13) retain cancellation within every exact coefficient, but do not supply the further cancellation estimate needed for a dressed plateau. No plateau equality or positive dressed local lower rate is asserted here.
