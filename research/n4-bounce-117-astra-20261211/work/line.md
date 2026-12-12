# Removing all time-axis descendants before the thermal flat limit

## Result

There is a positive **vacuum three-point measure** which gives the full physical spectral measure of the cubic in the ordinary sphere-to-flat Gibbs prescription. It requires only lowest states of the Möbius subgroup on the time axis, with arbitrary degeneracies, and has no descendant factors in the final formula. Before taking the flat limit, the measure generally differs from the Gibbs answer. We prove vanishing of the total variation of the difference after any fixed physical exponential damping. The convergence is at each finite rank, with no ETH or rank-uniform assumption.

For context, [Gobeil et al.][Gobeil] analyze thermal conformal blocks and high-energy three-point data. [Mandrygin, 2612.15296v1][Mandrygin] uses analytic continuation of diagonal four-point blocks for **one-point** thermal blocks with scalar exchange and an even-spin external operator. That continuation is distinct from the local thermal two-point lift of [#117](../input/problem.md). Here the external field is on the axis and the modules in the trace are those for the **line subgroup**, so we can handle arbitrary four-dimensional spin and mixing together.

Use the standard conformal vacuum representation and ordinary canonical trace of the problem, including both fermion parities. The radius is one in the cylinder conventions below. Let $D$ be compact conformal energy with vacuum energy zero, $s=\beta/R$, $Z(s)=\operatorname{Tr}e^{-sD}$, $O=O_N$ at cylinder time zero and the chosen spatial point in unit-radius normalization. In addition to these inputs the proof uses the local vacuum-net conditions for [packing (2)](packing.md#A-useful-consequence-independent-of-a-thermal-upper-bound), or just the growth statement there. The uniform part of that argument is not needed.

Decompose the Hilbert space into unitary lowest-weight modules of the time-axis $\widetilde{SL(2,\mathbb R)}$. Choose orthonormal lowest vectors $|a\rangle$ of weights $h_a>0$ including a multiplicity label. Keep the invariant vacuum separately. Write
$$
 C_{ab}=\langle a|O|b\rangle,\qquad
 Z_{\rm low}(s)=\sum_a e^{-s h_a}=(1-e^{-s})(Z(s)-1).
$$
States that are primary only on the line may be descendants in the full four-dimensional algebra. There is no restriction to scalar primaries or to a superselection sector of the trace.

Define the measure on **signed** frequencies
$$
 \boxed{\displaystyle
 d\pi_s(\omega)=\frac{s^6}{Z_{\rm low}(s)}
       \sum_{a,b}e^{-s h_a}|C_{ab}|^2\,
          \delta_{s(h_b-h_a)}(d\omega) .}
 \tag{1}
$$
The matrix entries are vacuum three-point data, with derivatives where necessary. Let $d\mu_s$ be the corresponding sum over **all** energy eigenstates $i,j$, energies $E_i,E_j$, matrix $O_{ij}$, with denominator $Z(s)$ and including the vacuum. Thus $\int e^{-z\omega}\,d\mu_s$ is the actual unit-rescaled thermal two-point function on the sphere. The factor $s^6$ keeps the local, vacuum-normalized operator. Both measures have detailed balance.

For $0<\sigma<1$ the following limit holds, locally uniformly in $\sigma$:
$$
 \boxed{\displaystyle
 \lim_{s\downarrow0}\int_{\mathbb R}
        e^{-\sigma\omega}\,|d\mu_s-d\pi_s|=0 .}
 \tag{2}
$$
In particular the physical flat-strip answer, with the limit taken first, is
$$
 G_N(z)=\lim_{s\downarrow0}
       \frac{s^6}{Z_{\rm low}(s)}
       \sum_{a,b}e^{-s[(1-z)h_a+z h_b]}|C_{ab}|^2
       \qquad(0<\Re z<1,\ \beta=1).
 \tag{3}
$$
The positive measure in (1) is locally finite at each $s$, since it is a constant times a restriction of the full positive sum. No conjectural analytic continuation of the separate Gibbs summands is used.

## Matrix control of descendant level

Suppress $N$ and let all estimates be at fixed rank. By physical strip convergence, for $\sigma$ in a compact subinterval of $(0,1)$ the sum
$$
 \|O\|_{s,\sigma}^2 =
 \frac{s^6}{Z(s)}
  \sum_{i,j}e^{-s[(1-\sigma)E_i+\sigma E_j]}|O_{ij}|^2
$$
is bounded. It suffices to have convergence on the positive Euclidean interval, by convexity. The analogous sum with any fixed power of $|\omega|=s|E_j-E_i|$ inserted is bounded by increasing the interval slightly. Set $f(s)=\log Z(s)$ and
$$
 T_s=\frac{f(s)-f(2s)}{2s},\qquad s^3 T_s\longrightarrow\infty .
$$
Terms with either energy below $T_s$ are negligible even with fixed frequency powers and any fixed inverse power of $s$. Indeed for $E_i<T_s$, multiply and divide the summands by $e^{-s E_i}$ and compare with the same norm at $(2s,\sigma/2)$. The cost is bounded by $C e^{sT_s} Z(2s)/Z(s)=C e^{-sT_s}$. For $E_j<T_s$ use $(2s,(1+\sigma)/2)$.

Let $P$ raise the compact energy by one in the line representation and $K=P^\dagger$ lower it, $[K,P]=2D$. The standard basis is $|a,n\rangle=P^n|a\rangle/\sqrt{n!(2h_a)_n}$ with
$$
 K|a,n\rangle=\sqrt{n(2h_a+n-1)}\,|a,n-1\rangle .
$$
This also proves the stated partition identity. The decomposition follows by successively taking the orthogonal complement of the raised subspace at each energy. Positivity and $h_a\ge1$ keep every nonvacuum ladder infinite. The compact spectrum is discrete and locally finite. The point field on the line satisfies
$$
 [K,O]=[D,O]+3O
 \tag{4}
$$
on matrix entries since in plane coordinates $[K,O(x)]=(x^2\partial_x+6x)O(x)$ while $[D,O(x)]=(x\partial_x+3)O(x)$, evaluated at $x=1$.

Use $B=K D^{-1/2}$, zero on the vacuum, and $n$ also for the level operator, with $n=0$ on the vacuum. On a nonvacuum ladder,
$$
 B^*B=n+\frac{(h_a-1)n}{h_a+n},\qquad
 n\le B^*B\le 2n,\qquad
 0\le [B,B^*]\le2 .
$$
For the weighted norm of the commutator one has
$$
 \|[B,O]\|_{s,\sigma}
   \le C_N (s\sqrt{T_s})^{-1}+o(\sqrt s)=o(\sqrt s).
 \tag{5}
$$
In detail, its matrix entries are
$$
 (E_i+1)^{-1/2}[K,O]_{ij}
   +\left((E_i+1)^{-1/2}-E_j^{-1/2}\right)(OK)_{ij},
$$
omitting the second term for the vacuum in the second slot. The first term is bounded by the frequency moments and the low-energy estimate after (4). For $j=(b,n)$ with $n\ge1$ the ladder multiplier in the second term is at most $\sqrt2 E_j$. Multiplying this by the absolute difference of inverse square roots costs at most $\sqrt2 |E_i+1-E_j|/\sqrt{E_i+1}$. Relabel the matrix element of $O$ by $j'=(b,n-1)$, so the numerator is $|E_i-E_{j'}|$. This proves (5). Adjoint and $\sigma\mapsto1-\sigma$ give the same estimate for $[B^*,O]$.

Let $Y=s^3 e^{-s(1-\sigma)D/2}O e^{-s\sigma D/2}/\sqrt{Z(s)}$ and $\lambda=e^{-s/2}$. Moving the lowering operator past the weights gives
$$
 \|B Y-\lambda Y B\|_{\rm HS}
   +\|Y B^*-\lambda B^* Y\|_{\rm HS}=o(\sqrt s).
$$
These products are Hilbert–Schmidt for each $s$ by slightly weakening both thermal exponents. Let $X^2=\|B Y\|_{\rm HS}^2+\|Y B^*\|_{\rm HS}^2$. The commutator bound by two on each side gives
$$
 X\le \lambda\sqrt{X^2+4\|Y\|_{\rm HS}^2}+o(\sqrt s),
$$
hence $X=O_N(s^{-1/2})$ by squaring or solving the quadratic inequality. We obtain
$$
 \boxed{\displaystyle
  \sum_{i,j}|Y_{ij}|^2(n_i+n_j)\le C_N/s.}
 \tag{6}
$$
This rules out moving the mass of the local insertion into levels of the order of the total thermal energy. The bare partition-character formula for the ladder has no such conclusion about operator-weighted levels by itself.

## Interior of a pair of ladders

For two lowest vectors of weights $h,k$ the generating matrix element is
$$
 \langle a|e^{u K}O(1)e^{v P}|b\rangle=
 C_{ab}(1-u)^{-(3+h-k)}(1-v)^{-(3+k-h)}
                         (1-uv)^{-(h+k-3)} .
 \tag{7}
$$
It follows from the three-point function at $1/u,1,v$ with the radial factor $u^{-2h}$ fixed by the bra, first at positive ordered positions. Alternatively the three line Ward identities determine the Taylor coefficients. Transverse tensors are already contracted into $C_{ab}$ for that line ordering. Thus no new coefficient is needed at positive descendant level, even if the lowest vector is a full-algebra descendant.

Write $O_{a,m;b,n}=C_{ab} R_{mn}(h,k)$, and $D_*=h+k-3$. From (7),
$$
 R_{mn}=\sqrt{\frac{m!n!}{(2h)_m(2k)_n}}
 \sum_{j=0}^{\min(m,n)}
 \frac{(D_*)_j}{j!}
 \frac{(3+h-k)_{m-j}}{(m-j)!}
 \frac{(3+k-h)_{n-j}}{(n-j)!}.
 \tag{8}
$$
For fixed $H,W<\infty$, suppose
$$
 h,k\ge T_s/2,\qquad
 |h-k|\le W/s,\qquad
 m,n\le H/s.
$$
Then uniformly on these ranges,
$$
 R_{mm}=1+o(1),\qquad
 |R_{mn}|\le C\,\eta_s^{|m-n|}\quad(m\ne n),\qquad
 \eta_s=O_{H,W}((s^3 T_s)^{-1/2})\to0 .
 \tag{9}
$$
In fact the common factor to level $j$,
$$
 D_j=\frac{(D_*)_j}{\sqrt{(2h)_j(2k)_j}},
$$
has $\log D_j=O(j(1+|h-k|)/\min(h,k))=o(1)$ by comparing factors. The residual factorials and Pochhammer symbols after factoring $D_j$ in a term of (8) are bounded by
$$
 \frac{\big[(3+|h-k|+m)\sqrt{m/(2h)}\big]^{m-j}}{(m-j)!}
 \frac{\big[(3+|h-k|+n)\sqrt{n/(2k)}\big]^{n-j}}{(n-j)!}.
$$
Both bases are at most $\eta_s$ after increasing its constant. Sum the resulting geometric majorant. For $m=n$ the $j=m$ term is $D_m$, with all others $O(\eta_s^2)$. This proves (9).

To control the high frequency tail of the **lowest** measure we also need the lower estimate
$$
 (1-e^{-s})\sum_{n\ge0} e^{-sn}|R_{nn}(h,k)|^2
     \ge \frac{c}{(1+|s(h-k)|)^2}\qquad(h,k\ge T_s/2)
 \tag{10}
$$
uniformly over the difference. Put $V=1+|s(h-k)|$ and take $0\le n\le 1/(sV^2)$. The two bases above are at most $C V s^{-1}\sqrt{n/T_s}=o(1)$ and $|\log D_n|\le C n V/(s T_s)=o(1)$. If the range has only $n=0$, that term equals one exactly. This proves (10) by the geometric weight in the stated range.

## Summing without a multiplicity cost

The restriction of $\mu_s$ to pairs of lowest labels is $Z_{\rm low}(s)\pi_s/Z(s)$, a factor of order $s$. Consequently the $\pi_s$ terms with $h<T_s/2$ or $k<T_s/2$ are negligible by the low-energy estimate, including this inverse factor. For the remaining pairs, the level-diagonal part of $\mu_s$ at fixed $a,b$ is the corresponding $\pi_s$ entry multiplied by
$$
 (1-Z(s)^{-1})(1-e^{-s})\sum_n e^{-sn}|R_{nn}|^2 .
$$
The frequencies of all these terms are exactly $s(k-h)$. Therefore (10) bounds the tilted mass of $\pi_s$ with the extra weight $(1+|\omega|)^{-2}$ by a constant times the corresponding full tilted mass **without** that weight. Apply the comparison at $\sigma\pm\delta$ for a fixed margin $\delta>0$. This proves boundedness of $\int e^{-\sigma\omega}d\pi_s$ and uniform exponential tightness, both locally in $\sigma$. No estimate on the number of ladders is needed.

Now restrict to $n,m\le H/s$ and $|\omega|\le W$ in the full weighted sum. By (6) and the spectral tail the omitted mass has limit superior at most $C_N/H+C_N e^{-c W}$. Removing the low $E_i,E_j$ leaves lowest weights at least $T_s/2$ for small $s$. It is also harmless to remove directly those lowest weights below $T_s/2$ in this level range by the same estimate. The remaining pairs satisfy $|s(k-h)|\le W+2H$. At fixed $a,b$, the sum of the off-diagonal factors of the full measure relative to the lowest one is bounded by
$$
 C(1-e^{-s})\sum_{m,n\le H/s,\ m\ne n}
       e^{-s[(1-\sigma)m+\sigma n]}\eta_s^{2|m-n|}
  \le C_H\,\eta_s^2 .
$$
The uniform tilted bound just proved for $\pi_s$ shows these off-diagonal terms have total mass $o(1)$. On the diagonal (9) gives the factor $1-e^{-H}+o(1)$ relative to $\pi_s$ with the corresponding cutoffs, including the normalization $1-1/Z(s)$. The residual difference costs at most $C_N e^{-H}$ in the limit. First take $s\downarrow0$, then let $H,W$ grow. The triangle inequality proves (2) in total variation even in the presence of coincident frequencies and arbitrarily small gaps.

## The continued point as a test on the line data

A continuous version avoids any selection of atoms at the origin or a moving cutoff. For $\omega\ge0$ put
$$
 K_L(\omega)= e^{-i\omega/2}e^{\omega/2}\Pr(S_\omega\le L)
                     + e^{-(3-i)\omega/2},
$$
with the compound Poisson sum of [the frequency argument](frequency.md). Take any continuous taper $0\le\chi_L\le1$ equal to one through $44L$ and zero from $45L$ onwards. Define on the whole real axis
$$
 J_L(\omega)=\chi_L(|\omega|)\frac{K_L(|\omega|)}{1+e^{-|\omega|}} .
$$
This test is continuous and $J_L(0)=1$. Detailed balance, (2), and weak convergence of the exponentially damped full measures give
$$
 \mathcal T_{N,L}=\lim_{s\downarrow0}
 \frac{s^6}{Z_{\rm low}(s)}
    \sum_{a,b}e^{-s h_a}|C_{ab}|^2 J_L(s(h_b-h_a)).
 \tag{11}
$$
The limit exists for every fixed $N,L$. For the weak convergence, the physical Laplace bounds give exponential tightness on every interior vertical line, and the physical germ determines the unique limiting measure by Fourier uniqueness. In particular an atom formed by frequencies converging to zero is counted with its full weight. A nonzero test term in (11) has $|s(h_b-h_a)|\le45L$. This is a cutoff on the **difference**, not on either lowest weight.

Keeping the additional interval $[44L,45L]$ with the taper costs at most the same error bound as the discarded tail in [frequency (2)](frequency.md). With $B_N=1+M_N(49/50)$ this proves
$$
 \boxed{\displaystyle
 \left|H_N^\gamma(z_b)-\frac{i}{8}\mathcal T_{N,L}\right|
        \le C B_N(20/21)^L .}
 \tag{12}
$$
In particular taking $L_N\ge\max(1,\log B_N/\log(21/20))$ gives exactly the upper growth exponent in the question from the single weighted sum (11). This is a formulation entirely in terms of the positive squares of vacuum matrix elements and the ordinary Gibbs count, with a signed test. It has not established the rank dependence of that test. One cannot replace $J_L$ by its modulus or continue a separately undamped sphere trace. The flat limit in (11) is taken for the bounded physical test first.

[Gobeil]: https://arxiv.org/abs/1802.10537
[Mandrygin]: https://arxiv.org/abs/2612.15296v1
