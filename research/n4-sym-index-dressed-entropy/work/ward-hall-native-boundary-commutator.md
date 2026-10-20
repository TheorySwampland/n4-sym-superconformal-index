# Native boundary commutator for the Hall source

The complete finite Macdonald source can be rewritten in the native finite $q$-Whittaker Hilbert space. Its bath factors into a scalar reciprocal Pochhammer product and an ordinary degree trace. Every virtual cycle factor $1-u^m$ then becomes an exact thermal commutator. Elementary multiplication identifies the common boundary through which all mixed commutators pass, and its reproducing kernel is explicit. These are identities for arbitrary rank and arbitrary source degree. The uniform coefficient estimate for higher commutators remains open. This derivation awaits independent review.

## Native pairing

Let $N\geq1$, $Z=z_1+\cdots+z_N$, and let $\mathcal T_{N,h}$ be the normalized finite Macdonald constant term with parameters $(h,0)$. For real $0<h<1$ it defines the positive native finite $q$-Whittaker pairing. Write

\begin{equation}
P_\lambda=P_\lambda(Z;h,0),\qquad
v_\lambda^{\mathrm{fin}}=\prod_{i=1}^{N-1}(h;h)_{\lambda_i-\lambda_{i+1}},
\qquad
v_\lambda^{\mathrm{st}}=v_\lambda^{\mathrm{fin}}(h;h)_{\lambda_N}.
\tag{1}
\end{equation}

Partitions are padded to length $N$. The two quantities in (1) are the normalized finite and stable squared norms. Let $\mathcal H_N(h)$ be the polynomial space with the finite norm, $L$ its degree operator, and $M_f$ multiplication by a symmetric polynomial $f$. Every adjoint below is taken in this finite $(h,0)$ pairing. It is a compressed polynomial adjoint, not unrestricted multiplication by $f(Z^{-1})$.

The bath elimination in [the thermal-source note](ward-hall-thermal-source.md) gives, for a symmetric Laurent insertion $F$,

\begin{equation}
W_N(h,u)\mathbb E_{N;h,u}[F]
=\mathcal T_{N,h}\left(
\Omega\left[\frac{uZZ^{-1}}{1-h}\right]F
\right),
\qquad
W_N=\frac{1}{(u;u)_N(u^Nh;h)_\infty}.
\tag{2}
\end{equation}

Here $\mathbb E_{N;h,u}$ is the normalized finite Macdonald constant-term expectation. Multiplying the native density by the displayed Cauchy bath proves (2), including its diagonal factors $z_i/z_i=1$.

For $\eta\vdash r$, internal Cauchy contraction of the two coherent source alphabets gives

\begin{equation}
\mathcal C_{N,\eta}
:=W_N\left\langle K_{N,r}(A,B),s_\eta[AB]\right\rangle
=\mathcal T_{N,h}\left(
\Omega\left[\frac{uZZ^{-1}}{1-h}\right]
s_\eta\left[\frac{(u-1)ZZ^{-1}}{(1-h)^2}\right]
\right).
\tag{3}
\end{equation}

Consequently,

\begin{equation}
\mathcal C_{N,\eta}
=(-1)^r\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
\prod_{m\in\nu}\frac{1-u^m}{(1-h^m)^2}\,
\mathcal T_{N,h}\left(
\Omega\left[\frac{uZZ^{-1}}{1-h}\right]
p_\nu(Z)p_\nu(Z^{-1})
\right).
\tag{4}
\end{equation}

The factor $1/z_\nu$ in (4) belongs to the single Schur expansion in (3). This is distinct from contracting a paired Cauchy kernel with $s_\eta[AB]$, where the two Hall pairings cancel both centralizers. The latter normalization was corrected in [the rank-one bath-shift note](ward-hall-rank-one-bath-shift.md): its arbitrary-rank $u=0$ endpoint has the factor $p(r)\leq2^{r-1}$, while the rank-one theorem is unchanged.

## Bath factorization

For homogeneous $f,g$ of equal degree, put

\begin{equation}
\mathcal I_N(f,g)=\mathcal T_{N,h}\left(
\Omega\left[\frac{uZZ^{-1}}{1-h}\right]f(Z)g(Z^{-1})
\right).
\tag{5}
\end{equation}

Native Macdonald Cauchy expands the bath as
$\sum_\lambda u^{|\lambda|}P_\lambda(Z)P_\lambda(Z^{-1})/v_\lambda^{\mathrm{st}}$. Therefore

\begin{equation}
\mathcal I_N(f,g)
=\sum_{\ell(\lambda)\leq N}
\frac{u^{|\lambda|}}{(h;h)_{\lambda_N}}\,
\frac{\langle fP_\lambda,gP_\lambda\rangle_{N;h,0}}
{v_\lambda^{\mathrm{fin}}}.
\tag{6}
\end{equation}

The final quotient is the $\lambda$th diagonal matrix element of $M_g^*M_f$. Decompose
$\lambda=\alpha+(k^N)$ with $\alpha_N=0$. Rectangle translation gives
$P_\lambda=e_N^kP_\alpha$, where $e_N=z_1\cdots z_N$. Multiplication by $e_N$ is an isometry on the unitary torus, and the finite norm in (1) is unchanged. Thus the diagonal quotient in (6) is independent of $k$.

Its weighted bottom-row sum is
$\sum_{k\geq0}u^{Nk}/(h;h)_k=(u^N;h)_\infty^{-1}$, whereas the same sum in the ordinary degree trace is $(1-u^N)^{-1}$. Their ratio proves the exact identity

\begin{equation}
\boxed{
\mathcal I_N(f,g)
=\frac{1}{(u^Nh;h)_\infty}
\operatorname{Tr}_{\mathcal H_N(h)}
\left(u^L M_g^*M_f\right).
}
\tag{7}
\end{equation}

Both the trace and adjoint in (7) use the native $(h,0)$ space. For $f=g=1$, the ordinary trace is $(u;u)_N^{-1}$, recovering $W_N$. For positive-degree $f,g$, the proof uses the multiplication Gram diagonal; it does not replace a compressed adjoint by Laurent multiplication at the boundary.

These identities can first be read for real $0<h,u<1$ and fixed source degree. Multiplication by a fixed polynomial is bounded on the finite unitary torus, and the degree trace is convergent. Their coefficientwise extensions then follow from the native polynomial and rational identities.

## Whole cycle commutator

Put $M_m=M_{p_m}$ and $A_m=M_m^*$. The $M_m$ commute, and their adjoints $A_m$ commute. If $A$ has degree $-m$ and $C$ has degree $m$, graded trace cyclicity gives

\begin{equation}
\operatorname{Tr}(u^L C A)=u^m\operatorname{Tr}(u^L A C),
\qquad
\operatorname{Tr}(u^L[A,C])
=(1-u^m)\operatorname{Tr}(u^L A C).
\tag{8}
\end{equation}

For $\nu=(m_1,\ldots,m_\ell)$ define

\begin{equation}
\mathfrak B_\nu
=\operatorname{ad}_{A_{m_\ell}}\cdots\operatorname{ad}_{A_{m_1}}
\left(M_{m_1}\cdots M_{m_\ell}\right),
\qquad \operatorname{ad}_A(C)=[A,C].
\tag{9}
\end{equation}

Its degree is zero. The order of the adjoint operations is immaterial because the $A_m$ commute. Successive use of (8) gives

\begin{equation}
\boxed{
\operatorname{Tr}(u^L\mathfrak B_\nu)
=\left(\prod_{m\in\nu}(1-u^m)\right)
\operatorname{Tr}(u^L M_\nu^*M_\nu).
}
\tag{10}
\end{equation}

At each step the remaining operator has exactly the degree required by (8). The untouched adjoints commute with the chosen adjoint, so no additional term appears. Combining (4), (7), and (10) proves

\begin{equation}
\boxed{
\mathcal C_{N,\eta}
=\frac{(-1)^r}{(u^Nh;h)_\infty}
\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
\frac{\operatorname{Tr}(u^L\mathfrak B_\nu)}
{\displaystyle\prod_{m\in\nu}(1-h^m)^2}.
}
\tag{11}
\end{equation}

Every virtual Hall factor is now a thermal commutator before any parameter coefficient norm is taken. The complete scalar bath and all cycle centralizers remain present.

## Explicit boundary kernel

Let $S=M_{e_N}$ and $P_0=I-SS^*$. The operator $S$ is an isometry, with range spanned by partitions whose bottom row is positive. Thus $P_0$ projects onto $\lambda_N=0$.

The finite reproducing kernel is
$\mathscr K_N(Z,W)=\sum_\lambda P_\lambda(Z)P_\lambda(W)/v_\lambda^{\mathrm{fin}}$.
Put $d=e_N(Z)e_N(W)$. Decomposing $\lambda=\alpha+(k^N)$, its bottom sum is $(1-d)^{-1}$; the corresponding bottom sum in stable Cauchy is $(d;h)_\infty^{-1}$. Hence

\begin{equation}
\boxed{
\mathscr K_N(Z,W)
=(hd;h)_\infty\Omega\left[\frac{ZW}{1-h}\right],
\qquad
\mathscr K_{N,0}(Z,W)
=(d;h)_\infty\Omega\left[\frac{ZW}{1-h}\right].
}
\tag{12}
\end{equation}

The second kernel represents $P_0$. Both identities are formal homogeneous kernel identities.

Write $E_j=M_{e_j}$ for $0\leq j\leq N$. Since
$e_j(Z^{-1})=e_N(Z)^{-1}e_{N-j}(Z)$, compression to the polynomial space gives

\begin{equation}
E_j^*=S^*E_{N-j}.
\tag{13}
\end{equation}

Multiplication commutes with $S$, and $S^*S=I$, so
$[S^*,E_s]=S^*E_s(I-SS^*)=S^*E_sP_0$. Therefore

\begin{equation}
\boxed{
[E_r^*,E_s]=S^*E_sP_0E_{N-r},
\qquad 0\leq r,s\leq N.
}
\tag{14}
\end{equation}

Every power-sum multiplier is a polynomial in the elementary multipliers by Newton's identity. The commutator product rule therefore expresses every mixed commutator in (9) through the single explicit projection $P_0$. This is an algebraic reduction, not a bound on the number or norm of those terms.

## First current

For $N\geq2$, introduce the gaps $n_i=\lambda_i-\lambda_{i+1}$, $1\leq i<N$, and the bottom coordinate $k=\lambda_N$. Then
$|\lambda|=\sum_{i<N}i n_i+Nk$. On the orthonormal gap basis, put

\begin{equation}
b_i|n_i\rangle=\sqrt{1-h^{n_i}}\,|n_i-1\rangle,
\qquad
b_i^*|n_i\rangle=\sqrt{1-h^{n_i+1}}\,|n_i+1\rangle,
\qquad
S|k\rangle=|k+1\rangle.
\tag{15}
\end{equation}

The native one-box Pieri coefficients and the finite norm ratios in (1) give

\begin{equation}
M_1=b_1^*+\sum_{i=1}^{N-2}b_i b_{i+1}^*+b_{N-1}S.
\tag{16}
\end{equation}

Cross commutators vanish. The diagonal commutators telescope using
$[b_i,b_i^*]=(1-h)h^{n_i}$, leaving the bottom boundary:

\begin{equation}
\boxed{
[M_1^*,M_1]=P_0(1-h^{n_{N-1}+1}),
\qquad
\operatorname{Tr}\left(u^L[M_1^*,M_1]\right)
=\frac{1}{(u;u)_{N-1}}\frac{1-h}{1-hu^{N-1}}.
}
\tag{17}
\end{equation}

For the trace identity, sum the independent geometric gap weights at $k=0$. The last gap contributes
$(1-u^{N-1})^{-1}-h(1-hu^{N-1})^{-1}$.
At $N=1$, $M_1=S$ and $[S^*,S]=P_0$; the trace formula in (17) remains valid after cancelling $(1-h)/(1-h)$. Thus the rank-one double thermal pole is preserved, while for larger rank the exact factor $1-h$ cancels one source denominator in (11).

## Remaining norm

The desired estimate is a joint coefficient bound of the form
$A(U)B^r f^\eta(1-H)^{-r}\mathcal Z(H)$, with $B$ independent of rank and the strict radii. Equations (11), (12), and (14) reduce this to higher thermal boundary commutators with an explicit kernel. The rank-one shift theorem and the corrected arbitrary-rank $u=0$ estimate already control two endpoints; neither proves the simultaneous arbitrary-rank, nonzero-$u$ case.

For a cycle type of size $r$ and length $\ell$, let $n_1$ count its parts equal to one. The inequality $2\ell-n_1\leq r$ shows that one exact thermal cancellation per first-mode cycle would suffice for the desired thermal power, provided all remaining combinatorial and occupancy costs are bounded by a universal exponential after division by $z_\nu$. The first current exhibits that cancellation, but its iteration has not been estimated.

Taking separate norms of elementary or Newton terms would discard the grouping in (11) and can reintroduce factorial or rank-dependent costs. The missing result is a bound for the complete iterated commutator trace, with its geometric occupation weights and cycle centralizer retained. No such all-degree norm theorem is claimed here.
