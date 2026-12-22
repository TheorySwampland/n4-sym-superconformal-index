# Fixed energy and arbitrary trace mixing

This is a conditional large-rank theorem for the **whole contribution below a fixed energy**. It gives a way to deal with near-degenerate multi-traces without expanding individual eigenvectors, prescribing anomalous dimensions or assuming a nonresonance condition. Only finitely many orders of unprojected Euclidean vacuum data are needed for each fixed cutoff. An alternative uses vacuum energy transfer of bounded support. The hypotheses and the missing high-energy estimate are stated separately.

## A projection lemma

Let $f_N(s)=\int_{[0,\infty)} e^{-sE}\,d\mu_N(E)$, $s\ge0$, where $\mu_N$ are complex measures of total variation $O(N^p)$, $p\ge0$. Suppose for some fixed $L,\delta>0$ the supports avoid $(L-\delta,L+\delta)$ and have at most $d$ distinct points below $L$. Let $k\ge0$ be integral. Assume a sufficiently long expansion in an **ordinary real Euclidean** norm,
$$
 f_N(s)=\sum_{\ell=k}^{M-1} N^{-\ell}f_\ell(s)+O(N^{-M})
 \quad\text{in }L^1([0,\infty),e^{-s}ds).
 \tag{1}
$$
The coefficient functions need not be sums of pure exponentials. In particular polynomials in $s$ times exponentials are allowed. Then
$$
 \left|\int_{[0,L)} h(E)\,d\mu_N(E)\right|
 \le C_L N^{-k}\|h\|_{C^{d-1}([0,L])}
 \tag{2}
$$
if $d\ge1$. If $d=0$ the result is trivial. The required finite $M$ depends on the domain geometry and $k,p$, not on spacings within the cluster. For $h=1$ the cardinality condition is unnecessary.

**Proof.** Put
$$
 R_N(z)=\int\frac{d\mu_N(E)}{E-z},\qquad
 U=\mathbb C\setminus\big([0,L-\delta]\cup[L+\delta,\infty)\big),
$$
shrinking $\delta$ if necessary. The family is $O_K(N^p)$ on every compact of $U$. On a small closed disc $B$ in $\Re z<-1$ we have $R_N=\int_0^\infty e^{zs}f_N(s)\,ds$, so (1) gives a uniform expansion there. Take a fixed simple contour $\Gamma\subset U$ enclosing the low interval but no point of the high ray, disjoint from $B$.

There is $\omega>0$ such that a family bounded by $O(N^p)$ on compacta of $U$ and $O(N^{-M})$ on $B$ is $O(N^{p-(p+M)\omega})$ on $\Gamma$. For example take a bounded smooth domain compactly contained in $U$ containing $B$ and $\Gamma$, connected after removing $B$, and use the positive minimum of the inner harmonic measure on $\Gamma$. Apply this fact to
$$
 P(S) R_N,\qquad S R_N=R_{2N},\qquad
 P(X)=\prod_{\ell=k}^{M-1}(X-2^{-\ell}).
$$
All lower orders cancel on $B$. Choose $M$ with $p-(p+M)\omega<-k$. For dyadic ranks $N=2^j$ the resulting recurrence on $\Gamma$ has distinct roots $2^{-\ell}\le2^{-k}$, and a forcing of order $2^{-j(k+\eta)}$ for some $\eta>0$. Its solution is $O(2^{-jk})$ in the sup norm. Indeed a diagonalization of the fixed companion matrix bounds its $j$-th power by $C2^{-jk}$, and the geometric convolution with the forcing has the same bound.

For general $N$ take a dyadic $n$ with $n\le N<2n$. Interpolate the expansion on $B$ in $1/N$ from the $M$ dyadic values at $2^j n$, $0\le j<M$. The interpolation weights are uniformly bounded, since the scaled nodes are the fixed numbers $2^{-j}$ and the argument $n/N$ lies in $[1/2,1]$. The difference is $O(N^{-M})$ on $B$ and $O_K(N^p)$ on $U$. The same two-constants estimate now yields $R_N=O(N^{-k})$ on $\Gamma$ for all large ranks.

Interpolate $h$ by a polynomial on the distinct low atoms. Its Newton divided differences of order $j$ are bounded by $\sup |h^{(j)}|/j!$ by the simplex formula, also for complex $h$. On $\Gamma$ all factors in the Newton products are bounded by a fixed constant, giving a bound by $C_{L,d}\|h\|_{C^{d-1}}$. Contour integration of the interpolant times $-R_N/(2\pi i)$ proves (2). No factor inverse in the smallest splitting appears. Uniform extra parameters can be carried through the argument.

This lemma uses a rank expansion on an entire real radial ray in the weighted norm (1). A leading asymptotic at each fixed separation does not establish (1). If the measures themselves have fixed bounded support and bounded cardinality, (2) for support lying below $L$ follows instead just from $O(N^{-k})$ values of $f_N$ at $s=0,1,\ldots,d-1$, by the same interpolation in $e^{-E}$. For a cutoff inside that support with a surrounding gap use a smooth cutoff multiplying $h$ and interpolate on the full finite spectrum.

## Vacuum words

Fix a finite coupling and a low-energy cut $L$ separated by a fixed gap from the spectra under consideration, including the nonnegative even integers. Use the full conformal Hilbert space, restricted if desired to a symmetry sector containing the projections needed for the thermal matrix element. Write $P$ for the spectral projection of the radial Hamiltonian $D_0$ onto $[0,L)$. Assume $\operatorname{rank}P$ bounded at the ranks used. Work with the full low space or project the words and pair to a common invariant subspace with compatible vacuum estimates. Nothing here requires a fixed gap between individual states below $L$.

Use a finite collection of vacuum test vectors $W_i$ prepared by words of $k_i$ unit-normalized single-trace insertions in the radial interior, with fixed separations or smearings. Subtract internal vacuum contractions as follows. For an ordered word $A_I$ on a finite index set $I$ define
$$
 A_I=\sum_{J\subseteq I}\langle A_{I\setminus J}\rangle_{\rm vac}\,{:A_J:},
 \qquad {:A_\varnothing:}=1
 \tag{3}
$$
preserving the original order. Take $W_i={:A_{I_i}:}|0\rangle$. The vacuum expectation with any other insertions is a sum over cumulant partitions in which **no block is entirely internal to the marked word**. This follows by collecting the union of all such internal blocks in the ordinary partition expansion and using (3) inductively. The same rule applies to two disjoint marked words. All fields used for this argument can be taken bosonic, or grouped with the usual graded signs. In a bosonic sector a word containing separate odd single traces requires the graded version of (3), with the Koszul sign for extracting the subword contracted to the vacuum. The block counting is unchanged under consistent graded permutation signs.

Let $V(r,\varphi)$ be the [vacuum curl pair](diagonal.md#a-polynomially-weighted-bound-for-the-vacuum-curl-pair), including its $(2r)^8$ prefactor. Choose $0<r_0<1$. Consider the two real radial functions
$$
 G_{ij,N}(s)=\langle W_i|e^{-sD_0}|W_j\rangle,\qquad
 C_{i,N}(s,\varphi)=
 \langle W_i| V(r_0e^{-s},\varphi)\rangle-\mathcal E_{i,N}(e^{-s},\varphi).
 \tag{4}
$$
Here $\mathcal E$ consists of all partitions with the two curls in different blocks. For the empty word take $\mathcal E$ to be the identity matrix element instead. By (3) the second expression for a nonempty word is the fully connected $(k_i+2)$-point function with the same prefactor and component sum. For $G$ every block meets both words, since radial evolution scales the whole right word, preserving its vacuum contractions. Consequently the ordinary connected counting $O(N^{2-n})$ for $n$ normalized single traces gives the starting orders
$$
 G_{ij,N}\ \colon\ N^{-|k_i-k_j|},\qquad
 C_{i,N}\ \colon\ N^{-k_i}.
 \tag{5}
$$
Indeed the first partitions have at most $\min(k_i,k_j)$ blocks. The use of connected counting with commutators in [the earlier current study](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-source-entropy.md) concerns a different observable. Here the cancellation below is an exact spectral statement about two currents and any number of test insertions.

In fact $\mathcal E(t,\varphi)$ is an **even analytic** series in $t$ on a disc of radius strictly larger than one. Each disconnected block containing just one curl sees that local field applied to the vacuum, with all its other insertions exterior. The vacuum translation Taylor series of $B_i(\pm r_0 t e_\varphi)|0\rangle$ converges for $r_0|t|<1$, as follows by a slightly larger radial norm. Passing from moments to cumulants uses finitely many such functions and constants. Exchange of the two identical curls preserves the sum. The prefactor $t^8$ is also even. Thus the Laplace measure of $\mathcal E(e^{-s},\varphi)$ is supported entirely at nonnegative even integers, including for interacting test words. This statement is exact at each rank. In particular it is killed by $\sin(\pi E/2)$ before any large-rank limit.

## Low-energy theorem

Use the following finite-cutoff hypotheses.

* The two types of functions in (4) satisfy (1) starting at (5), to sufficiently many finite orders, uniformly for real $\varphi$. Their underlying spectral measures have variation at most polynomial in rank. For the Hilbert matrix elements the latter follows by Cauchy–Schwarz from polynomial fixed-separation vacuum norms. For $\mathcal E$ one may use those norms for the finitely many subwords and the single-curl state at a slightly larger radius, then Cauchy's estimate in $t$.
* The $P W_i$ form a basis of the required low space with Gram matrix $G^P$ whose inverse is uniformly bounded. One sufficient setting is a complete low generalized-free limit with independent projected word vectors and no additional low states. The basis condition is explicit here.
* The flat thermal one-point functional $b_N$ on the state-operator map satisfies $|b_N(PW_i)|\le C_L N^{k_i}$. This is a trace-counting bound on individual prepared words, with no sine factor and no assumption on signs. It may also be obtained by [the local Ward inequality](ward.md) applied to $D_0^{-1}(P-P_{\rm vac})W_i$ with the corresponding fluctuation estimate. The identity has expectation one.

Then the restriction of [the signed distributions](signed.md#statement) to $E<L$ is bounded on smooth tests, uniformly in rank, with a finite order allowed to depend on $L$. In particular a fixed finite cluster of arbitrarily many trace orders, satisfying these hypotheses, produces no divergence even if its level splittings are smaller than every power of $1/N$.

**Proof.** The projection lemma applied to (4) gives
$$
 G_{ij}^P=O(N^{-|k_i-k_j|}),\qquad
 \langle W_i|P\sin(\pi D_0/2)h(D_0)V(r_0,\varphi)\rangle
       =O_{L,h}(N^{-k_i}).
 \tag{6}
$$
The second estimate uses the even support just proved. For the first estimate $h=1$ in the lemma. For the second, the cardinality allowance includes all even atoms below the cut. In the case of exact degeneracy all coefficients at a common energy are grouped. A projection by a compact symmetry average can be made under the same uniform matrix-element bounds.

The inverse Gram matrix obeys the **same** off-diagonal powers as $G^P$. For example expand its cofactor. Each product of entries joining row and column labels $i,j$ contains a chain between them, with additional cycles, and costs at least $|k_i-k_j|$ in total exponent by the triangle inequality. The determinant is bounded away from zero by the finite basis hypothesis. Hence applying $b_N$ to the vector in (6) only costs
$$
 \sum_{i,j} O_L(N^{k_i})\, O_L(N^{-|k_i-k_j|})\,
                   O_{L,h}(N^{-k_j})=O_{L,h}(1).
 \tag{7}
$$
The empty word has zero sine overlap. Descendants have zero expectation by translation invariance. To get exactly the signed test, take the $m$-th real-angle Fourier coefficient and use $h(E)=(R/(2r_0))^E\phi(E,m)$ with $R=5/6$. Only $|m|\le L+4$ are needed. This proves the assertion with the seminorm from (2).

A version without a long expansion (1) is available when the exterior test operators are bandlimited in **cylinder energy transfer**. For example smear each cylinder insertion in real cylinder time by a Schwartz function of compact Fourier support, with spatial smearing and fixed Euclidean ordering. On the common invariant domain the matrix elements between cylinder energies vanish for transfers outside that support. Each subword acting on the vacuum then has energy bounded by the sum of the transfer bounds. The one-curl Taylor series in the disconnected blocks truncate too, since the exterior subwords can only couple to finitely many levels. If the state counts are uniformly bounded up to the resulting larger fixed energy, the last assertion of the projection lemma applies directly to (4). It only needs the leading power bounds (5) for finitely many $s$. This alternative requires the counting bounds for these **smeared** vacuum functions as well as the projected basis and thermal word conditions. A pointwise real Euclidean estimate alone does not give the time-smeared bounds.

## Scope

The result keeps the rank cancellations for whole finite spectral intervals. It uses no thermal expansion in $1/N$ of the current correlator and no planar limit of eigenvectors. The inputs for projected words and sufficiently long vacuum expansions were not supplied in [the question](../input/problem.md). Even granting those at every fixed $L$, both the interpolation order and the constants can grow with $L$. Boundedness on compactly supported tests alone does not imply the Schwartz bound needed in [the signed theorem](signed.md). A uniform high-dimensional estimate or a different way of passing the thermal tail remains essential.
