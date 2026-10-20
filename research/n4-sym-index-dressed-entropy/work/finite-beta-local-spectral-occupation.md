# Signed occupation from a local spectral edge

Date: 2026-10-20. A complex trace-class spectrum admits an exact particle-hole formula for its rank-$N$ elementary symmetric function. This gives a conditional signed canonical asymptotic from either a sufficiently small gap ratio at the occupied edge or a common complex geometric progression in a logarithmic window around that edge. The latter condition allows every fixed edge ratio of modulus less than one and produces an explicit nonzero Euler-product prefactor. No separation assumption is imposed on the distant radial spectrum.

The spectral count and low-spectrum sum in [finite-beta-grand-spectral-reduction.md](finite-beta-grand-spectral-reduction.md) are accepted input. The results below do not prove the required macroscopic spectral hypotheses for the actual operator. These are new derivations awaiting independent review.

## Exact occupation identity

Let $(\lambda_j)_{j\ge1}$ be the nonzero eigenvalues of a trace-class operator, counted with algebraic multiplicity and ordered by decreasing modulus. Fix $n$ with $\lambda_n\ne0$, and write

$$
\Lambda_n=\prod_{j=1}^{n}\lambda_j,\qquad
h_j=\frac{\lambda_n}{\lambda_{n-j}}\quad(0\le j<n),\qquad
p_j=\frac{\lambda_{n+j}}{\lambda_n}\quad(j\ge1).
\tag{1}
$$

The finite sequence $h$ has $h_0=1$, and $p\in\ell^1$. Directly classifying an $n$-element subset by the number $k$ of occupied levels it replaces gives

$$
\boxed{
\frac{e_n(\lambda)}{\Lambda_n}
=\sum_{k=0}^{n}e_k(h)e_k(p)
=[z^0]\prod_{j=0}^{n-1}(1+zh_j)
             \prod_{j\ge1}(1+p_j/z).
}
\tag{2}
$$

The Laurent product converges normally on every compact annulus $0<|z|<\infty$. Thus (2) is an identity of complex quantities, with all phases retained.

Set

$$
H=\sum_{j=0}^{n-1}|h_j|,\qquad
P=\sum_{j\ge1}|p_j|,\qquad U=HP,\qquad
\mathcal B(U)=\sum_{k\ge0}\frac{U^k}{(k!)^2}.
\tag{3}
$$

Here $\mathcal B(U)=I_0(2\sqrt U)$ for real $U\ge0$. The elementary bound $e_k(a)\le(\sum a)^k/k!$ for nonnegative entries gives

$$
\boxed{
\left|\frac{e_n(\lambda)}{\Lambda_n}-1\right|
\le \sum_{k=1}^{n}e_k(|h|)e_k(|p|)
\le \mathcal B(U)-1.
}
\tag{4}
$$

In particular, $\mathcal B(U)<2$ implies $e_n(\lambda)\ne0$. The positive root of $\mathcal B(U)=2$ is approximately $0.8171226656$. If $U=o(1)$, then

$$
e_n(\lambda)=\Lambda_n[1+O(U)].
\tag{5}
$$

No common phase, normality, or positivity assumption appears in these statements.

## Gap at the physical occupied edge

Use the actual scalar operator

$$
A_{N,c}=D_{q_N}T(e^{Nc(z+z^{-1})}),\qquad
q_N=\zeta e^{-\beta/N^2},
\qquad \zeta=e^{2\pi i/5},
\tag{6}
$$

with the physical $c=c_N(y)$ and $0.6\le y\le6.6$ as in the accepted reduction. For a fixed $\epsilon>0$, that reduction gives

$$
m_N(\epsilon)=\#\{j:|\lambda_{j,N}|>e^{\epsilon N}\}\le C_\epsilon N,
\qquad
T_N(\epsilon)=
\sum_{|\lambda_{j,N}|\le e^{\epsilon N}}|\lambda_{j,N}|
\le C_\epsilon N^3e^{\epsilon N}.
\tag{7}
$$

All constants may be taken uniformly over the physical field interval.

Suppose, as an additional spectral hypothesis, that

$$
|\lambda_{N,N}|\ge e^{\sigma N},
\qquad \sigma>\epsilon,
\qquad
t_N=\frac{|\lambda_{N+1,N}|}{|\lambda_{N,N}|}.
\tag{8}
$$

If the spectrum terminates at rank $N$, take $t_N=0$. Since the first $N$ eigenvalues belong to the large group in (7), the exact normalized unoccupied sum obeys

$$
P_N
\le [m_N(\epsilon)-N]t_N
  +\frac{T_N(\epsilon)}{|\lambda_{N,N}|}.
\tag{9}
$$

Consequently

$$
\boxed{
U_N\le
H_N\left[C_\epsilon Nt_N+
C_\epsilon N^3e^{-(\sigma-\epsilon)N}\right]
\le C_\epsilon N^2t_N+
C_\epsilon N^4e^{-(\sigma-\epsilon)N}.
}
\tag{10}
$$

Thus $t_N=o(N^{-2})$ suffices for the actual signed product asymptotic (5) at $n=N$. In particular, a macroscopic gap

$$
t_N\le e^{-\delta N},\qquad \delta>0,
\tag{11}
$$

gives

$$
\boxed{
e_N(A_{N,c})
=\left(\prod_{j=1}^{N}\lambda_{j,N}\right)
\left[
1+O\!\left(
N^2e^{-\delta N}
+N^4e^{-(\sigma-\epsilon)N}
\right)
\right].
}
\tag{12}
$$

The first bound in (10) is preferable when the effective occupied sum $H_N$ is much smaller than $N$. The power $N^{-2}$ is a sufficient consequence of using only the count (7) and ordering; it is not asserted to be a necessary gap size.

This result requires $N$ exponentially large eigenvalues and a gap after the $N$th one. The previously proved first-eigenvalue asymptotic alone does not supply either condition.

## Absolute occupation pressure

There is a consequence under the occupancy hypothesis $|\lambda_{N,N}|\ge e^{\sigma N}$ alone, with $\sigma>\epsilon$. Ordering gives $t_N\le1$, so (10) yields $U_N\le C_\epsilon N^2+o(1)$. Since

$$
\mathcal B(U)=\sum_{k\ge0}\frac{U^k}{(k!)^2}
\le\left(\sum_{k\ge0}\frac{U^{k/2}}{k!}\right)^2
=e^{2\sqrt U},
$$

the positive occupation expansion satisfies

$$
\boxed{
1\le
\frac{e_N(|\lambda_{1,N}|,|\lambda_{2,N}|,\ldots)}
{\prod_{j=1}^{N}|\lambda_{j,N}|}
\le e^{C_\epsilon' N}.
}
\tag{12a}
$$

Thus the full absolute canonical sum and the top-$N$ product have the same quadratic action:

$$
0\le
\frac1{N^2}\log
\frac{e_N(|\lambda_{1,N}|,|\lambda_{2,N}|,\ldots)}
{\prod_{j=1}^{N}|\lambda_{j,N}|}
\le\frac{C_\epsilon'}N.
\tag{12b}
$$

This controls occupation entropy without any local spectral gap. For the signed coefficient it gives the corresponding upper bound only. The remaining issue is cancellation at scale $e^{-O(N^2)}$ or worse. The finite-edge and geometric-edge criteria below provide sufficient conditions that exclude that loss.

## Finite edge certificate

A small adjacent ratio is not necessary if phases near the edge can be computed. Choose finite edge subsequences $h^{\rm e}$ and $p^{\rm e}$, and let $h^{\rm d},p^{\rm d}$ contain all discarded entries. Write

$$
Z_{\rm e}=\sum_{k\ge0}e_k(h^{\rm e})e_k(p^{\rm e}),\qquad
a=\|h^{\rm d}\|_1,\qquad b=\|p^{\rm d}\|_1.
\tag{13}
$$

For any $\rho>0$, put

$$
M_{\rm e}(\rho)=
\prod_{h_j\in h^{\rm e}}(1+\rho|h_j|)
\prod_{p_j\in p^{\rm e}}(1+|p_j|/\rho).
\tag{14}
$$

On $|z|=\rho$, the absolute sum of all nonconstant monomials in the discarded product is at most $\exp(\rho a+b/\rho)-1$. The coefficient formula (2) therefore gives

$$
\boxed{
\left|\frac{e_n(\lambda)}{\Lambda_n}-Z_{\rm e}\right|
\le M_{\rm e}(\rho)
\left[e^{\rho a+b/\rho}-1\right].
}
\tag{15}
$$

In particular, an explicitly computed complex $Z_{\rm e}$ certifies noncancellation whenever its modulus exceeds this radius. This permits destructive interference inside the edge block; the exact signed block is evaluated before the discarded part is bounded.

There is a useful alternative involving only the sums $H_{\rm e}=\|h^{\rm e}\|_1$ and $P_{\rm e}=\|p^{\rm e}\|_1$:

$$
\boxed{
\left|\frac{e_n(\lambda)}{\Lambda_n}-Z_{\rm e}\right|
\le
\mathcal B\!\left((H_{\rm e}+a)(P_{\rm e}+b)\right)
-\mathcal B(H_{\rm e}P_{\rm e}).
}
\tag{16}
$$

To justify the subtraction in (16), first expand $e_k(h)e_k(p)$ by the number of discarded entries on each side. Every term in the difference contains at least one discarded entry. Apply $e_\ell(x)\le\|x\|_1^\ell/\ell!$ separately to the four sequences, and only then sum. This gives

$$
\frac{[(H_{\rm e}+a)(P_{\rm e}+b)]^k
-(H_{\rm e}P_{\rm e})^k}{(k!)^2}
$$

at degree $k$. It is not obtained by subtracting two unrelated upper bounds.

## Geometric modulus envelope

Suppose an edge obeys the modulus bounds

$$
|h_j|\le r^j\quad(j\ge0),\qquad
|p_j|\le t\,r^{j-1}\quad(j\ge1),
\qquad 0<r<1,\quad t\ge0.
\tag{17}
$$

For this paragraph the first bound may be applied to a finite occupied sequence padded by zero. Equation (19) below assumes the second bound for every particle entry. If it holds only on a finite particle block, apply the geometric bound to that block and add the discarded-part radius from (15).

The elementary symmetric function of $(1,r,r^2,\ldots)$ is

$$
e_k(1,r,r^2,\ldots)
=\frac{r^{k(k-1)/2}}{(r;r)_k},
\qquad
(r;r)_k=\prod_{\ell=1}^{k}(1-r^\ell).
\tag{18}
$$

One direct proof writes increasing indices as $0\le i_1<\cdots<i_k$, subtracts $0,1,\ldots,k-1$, and sums the resulting nondecreasing sequence by its successive differences. Consequently (4) sharpens to

$$
\left|\frac{e_n(\lambda)}{\Lambda_n}-1\right|
\le F_r(t)-1,\qquad
F_r(t)=
\sum_{k\ge0}
\frac{t^k r^{k(k-1)}}{(r;r)_k^2}.
\tag{19}
$$

The series converges for every finite $t$. The bound is sharp as a modulus-envelope bound: positive geometric sequences attain its right-hand side in the infinite occupied limit. This does not make $F_r(t)<2$ an optimal universal zero-free threshold.

If $t=r$, decomposition of a partition into its Durfee square and the two remaining partitions gives

$$
F_r(r)=\sum_{k\ge0}\frac{r^{k^2}}{(r;r)_k^2}
=\frac1{(r;r)_\infty}.
\tag{20}
$$

Hence $(r;r)_\infty>1/2$, equivalently $r<0.3705997158\ldots$, is one sufficient phase-independent noncancellation condition. The signed theorem below avoids this small-ratio restriction.

For finite geometric blocks of lengths $L$ and $M$, define

$$
g_L(k)=r^{k(k-1)/2}{L\brack k}_r,
\tag{21}
$$

where ${L\brack k}_r=(r;r)_L/[(r;r)_k(r;r)_{L-k}]$ for $0\le k\le L$ and is zero otherwise. For this finite refinement take $t>0$, let $a$ be the discarded hole sum, and let $b$ be the discarded particle sum divided by $t$. Set

$$
G_{L,a}(k)=\sum_{i=0}^{\min(k,L)}
g_L(i)\frac{a^{k-i}}{(k-i)!}.
\tag{22}
$$

Here the particle entries are divided by $t$ before using $G_{M,b}$. The full correction is bounded by

$$
\sum_{k=1}^{n}t^kG_{L,a}(k)G_{M,b}(k),
\tag{23}
$$

and the radius around the exact signed block is bounded by

$$
\sum_{k=1}^{n}t^k
\left[G_{L,a}(k)G_{M,b}(k)-g_L(k)g_M(k)\right].
\tag{24}
$$

These finite expressions retain the exclusion constraint more accurately than the aggregate bound (4).

## Signed geometric edge

There is a stronger conditional statement based on complex ratios. Consider a sequence of spectra with $n=N\to\infty$, and suppose that for every fixed $j$,

$$
\frac{\lambda_{N,N}}{\lambda_{N-j,N}}\longrightarrow w^j
\quad(j\ge0),\qquad
\frac{\lambda_{N+j,N}}{\lambda_{N,N}}\longrightarrow w^j
\quad(j\ge1),
\qquad |w|<1.
\tag{25}
$$

In addition require normalized tail tightness:

$$
\lim_{L\to\infty}\limsup_{N\to\infty}
\left[
\sum_{j=L}^{N-1}
\left|\frac{\lambda_{N,N}}{\lambda_{N-j,N}}\right|
+
\sum_{j=L+1}^{\infty}
\left|\frac{\lambda_{N+j,N}}{\lambda_{N,N}}\right|
\right]=0.
\tag{26}
$$

These hypotheses say exactly that the two sequences in (1), padded by zero on the occupied side, converge in $\ell^1$ to

$$
h^\infty=(1,w,w^2,\ldots),\qquad
p^\infty=(w,w^2,w^3,\ldots).
\tag{27}
$$

The constant-term functional in (2) is continuous under this $\ell^1$ convergence. For example, on $|z|=1$ the difference of the two products is bounded by the total $\ell^1$ difference times an exponential of uniformly bounded $\ell^1$ norms. Applying (18) with complex $w$, which is justified by absolute convergence for $|w|<1$, gives

$$
\boxed{
\frac{e_N(A_N)}{\prod_{j=1}^{N}\lambda_{j,N}}
\longrightarrow
\sum_{k\ge0}\frac{w^{k^2}}{(w;w)_k^2}
=\frac1{(w;w)_\infty}\ne0.
}
\tag{28}
$$

The equality follows from the same partition decomposition as (20), first as a formal identity and then by absolute convergence in the unit disk. The Euler product is nonzero because $\sum_{\ell\ge1}|w|^\ell<\infty$ and no factor $1-w^\ell$ vanishes.

Thus every fixed complex edge ratio $|w|<1$ is allowed. The phase of the canonical coefficient is retained through both the occupied product and the Euler prefactor. Pointwise convergence (25) without the tail condition (26) is insufficient.

## Logarithmic window

For the physical operator, the tail requirement in (26) needs only local spectral information plus (7). Assume (8), and let $L_N<N$ satisfy

$$
L_N\longrightarrow\infty,\qquad Nr^{L_N}\longrightarrow0
\tag{29}
$$

for some fixed $r<1$. Suppose that for a fixed $C$,

$$
\left|\frac{\lambda_{N,N}}{\lambda_{N-j,N}}\right|
\le Cr^j\quad(0\le j\le L_N),\qquad
\left|\frac{\lambda_{N+j,N}}{\lambda_{N,N}}\right|
\le Cr^j\quad(1\le j\le L_N).
\tag{30}
$$

Ordering by modulus bounds every deeper occupied hole by $Cr^{L_N}$, so their total is at most $CNr^{L_N}$. Among particles beyond this window, at most $C_\epsilon N$ exceed $e^{\epsilon N}$; each has normalized modulus at most $Cr^{L_N}$. The remaining particles have total normalized modulus at most $C_\epsilon N^3e^{-(\sigma-\epsilon)N}$. Therefore

$$
\boxed{
\|h^{\rm d}_N\|_1+\|p^{\rm d}_N\|_1
\le C_\epsilon Nr^{L_N}
+C_\epsilon N^3e^{-(\sigma-\epsilon)N}
=o(1).
}
\tag{31}
$$

Together with the geometric bounds inside the window, this proves (26). In particular, $L_N=D\log N$ with $D>1/|\log r|$ suffices. The bounds (30) concern only $O(\log N)$ eigenvalues on either side of rank $N$. Adjacent ratios in the distant radial tail may tend to one.

A useful quantitative version follows from a slowly varying common ratio. Suppose $0<|w_N|\le r_0<1$, choose $r_0<r<1$, and assume for $|k|\le L_N$ whenever the ratio is used that

$$
\frac{\lambda_{N+k+1,N}}{\lambda_{N+k,N}}
=w_N(1+\eta_{k,N}),\qquad
|\eta_{k,N}|\le \frac{C(|k|+1)}N,
\qquad L_N=\lfloor D\log N\rfloor.
\tag{32}
$$

Products of $j$ adjacent ratios differ from $w_N^j$ by

$$
O\!\left(|w_N|^j\frac{j^2}{N}
e^{Cj^2/N}\right)
\qquad(1\le j\le L_N).
\tag{33}
$$

Their $\ell^1$ error over the window is $O(N^{-1})$. For large $N$, (32) also implies (30) with the chosen $r$. Equation (31) controls the complement, and the geometric model's own omitted tail is $O(r^{L_N})$. Uniform continuity of the product on $|z|=1$ now gives

$$
\boxed{
\frac{e_N(A_{N,c})}{\prod_{j=1}^{N}\lambda_{j,N}}
=\frac1{(w_N;w_N)_\infty}
+O\!\left(
N^{-1}+Nr^{L_N}
+N^3e^{-(\sigma-\epsilon)N}
\right).
}
\tag{34}
$$

If $D>2/|\log r|$, the error is $O(N^{-1})$. The prefactor stays bounded above and away from zero uniformly for $|w_N|\le r_0$, since

$$
\prod_{\ell\ge1}(1+r_0^\ell)^{-1}
\le\left|\frac1{(w_N;w_N)_\infty}\right|
\le\prod_{\ell\ge1}(1-r_0^\ell)^{-1}.
\tag{35}
$$

No convergence of $w_N$ is needed for (34). The fixed-disk condition $|w_N|\le r_0<1$ is essential to this uniform argument; it does not cover an edge ratio approaching the unit circle.

## Required spectral information

For the actual physical field, either route needs a lower bound on the $N$th eigenvalue at an exponential scale strictly above the cutoff in (7). The gap route then needs a sufficiently small ratio after that eigenvalue. The signed geometric route instead needs a common complex local ratio, controlled in a logarithmic neighborhood of rank $N$; the spectrum outside that neighborhood is handled by (7) and ordering.

The occupation identities and criteria apply verbatim to the complete physical analytic field under the bounded-profile conditions (34) or (39) of [finite-beta-grand-spectral-reduction.md](finite-beta-grand-spectral-reduction.md), provided the same new occupied-edge hypotheses hold uniformly on the chosen profile set. The accepted reduction supplies the required spectral count and low-spectrum sum there. This extension is a deterministic statement for each field; it makes no claim about noncancellation after the signed Gaussian average.

If one of these hypotheses is proved and

$$
\frac1{N^2}\sum_{j=1}^{N}\log|\lambda_{j,N}|
\longrightarrow \mathcal P(c),
\tag{36}
$$

then (12) or (28), with the corresponding uniformity, gives

$$
\frac1{N^2}\log|e_N(A_{N,c})|
\longrightarrow \mathcal P(c).
\tag{37}
$$

This is a canonical noncancellation theorem conditional on actual eigenvalue data. It does not infer the existence of $N$ large eigenvalues from the one-eigenvalue grand transition, nor does it determine their macroscopic product. It also does not control the subsequent higher-mode average or the signed physical field integral. Those remain separate requirements for the entropy proposition.
