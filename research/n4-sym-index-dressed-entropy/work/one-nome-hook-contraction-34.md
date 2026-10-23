# Complete hook contraction and a bounded-width source sector

Date: 2026-10-23. Every hook source character, with arbitrary arm and leg lengths and the complete elliptic-nome bath retained, has an absolutely convergent contracted trace uniformly in gauge rank at the physical target. The same holds for all source partitions with at most six columns. Their finite-rank defects decay exponentially. These sectors supplement the large-Durfee contraction from batch 33; they do not settle the remaining signed trace. The entry and current report continuation were read. The derivation awaits separate review.

## Complete source kernel

Keep the full source and operator of [the exact trace](one-nome-whittaker-trace-31.md). At $x=i e^{-1.3}$, $q=p^{50}$ and $pq=x^3$, set

$$
H(z)=\exp\sum_{m\ge1}\frac{h_mz^m}{m}
=\frac{(x^2z;q)_\infty^3(qz;q)_\infty}
{(xz;q)_\infty^3(pqz;q)_\infty},
\qquad E(z)=H(-z)^{-1}.
\tag{1}
$$

These are the complete and elementary generating functions of the exact virtual alphabet $A-B$ from [the source filtration](one-nome-source-superhook-33.md). Hook Jacobi–Trudi gives

$$
\mathcal K(u,v)=\sum_{a,b\ge0}s_{(a+1,1^b)}(A-B)u^av^b
=\frac{H(u)E(v)-1}{u+v}.
\tag{2}
$$

The apparent singularity at $u=-v$ is removable because $H(u)E(-u)=1$. The already certified inequalities $|x|<273/1000$ and $|q|<219/10000$ imply that $H$ is analytic on $|u|\le7/2$ and $E$ on $|v|\le13$: the denominator arguments of $H$ have modulus below one, while the nearest possible poles of $E$ have moduli $|x|^{-2}$ and $|q|^{-1}$, both greater than $13$.

Let $M$ be the maximum of $|\mathcal K|$ on $|u|=7/2$, $|v|=12$. Cauchy's estimate proves

$$
|s_{(a+1,1^b)}(A-B)|\le M(2/7)^a(1/12)^b.
\tag{3}
$$

This retains every nome level.

## Complete hook sector

Write $C_{N,\lambda}=\operatorname{Tr}(D_N\mathsf K_\lambda)$, where $\mathsf K_\lambda p_\nu=\chi^\lambda(\nu)p_\nu$. The [weighted operator bound](one-nome-whittaker-hall-duality-32.md) gives

$$
|C_{N,\lambda}|\le p(d)K_2(p)2^d f^\lambda,\qquad \lambda\vdash d.
\tag{4}
$$

Here $p(d)$ is the partition number. A hook of size $d=a+b+1$ has dimension $\binom{d-1}{b}$. Thus (3) and the binomial theorem yield

$$
\sum_{a+b=d-1}f^{(a+1,1^b)}
|s_{(a+1,1^b)}(A-B)|
\le M(31/84)^{d-1}.
$$

Consequently

$$
\boxed{\sum_{\substack{\lambda\vdash d\\\operatorname{Durfee}(\lambda)=1}}
|s_\lambda(A-B)C_{N,\lambda}|
\le\frac{84M K_2(p)}{31}\,p(d)(31/42)^d.}
\tag{5}
$$

Partition numbers grow subexponentially, so the complete hook contribution is absolutely summable uniformly in $N$. Include the complete Cartan factor $C(1)$ when defining this physical sector $I_N^{\mathrm{hook}}$, and define its stable value by replacing $D_N$ with the identity. Since $D_N=I$ below degree $N$,

$$
\boxed{
|I_N^{\mathrm{hook}}-I_\infty^{\mathrm{hook}}|
\le \frac{84M}{31}|C(1)|(K_2(p)+1)
\mathcal Z(155/168)(4/5)^N,}
\tag{6}
$$

where $\mathcal Z(t)=\prod_{j\ge1}(1-t^j)^{-1}$. This follows from $31/42=(4/5)(155/168)$ and the partition generating function.

## Source width at most six

Let $M_E=\max_{|z|=13}|E(z)|\ge1$. For $\lambda_1\le k$, dual Jacobi–Trudi padded to size $k$ gives

$$
s_\lambda(A-B)=\det[e_{\lambda'_i-i+j}(A-B)]_{i,j=1}^k.
$$

Every nonzero determinant term has total index $d$. Cauchy's estimate therefore implies $|s_\lambda(A-B)|\le k!M_E^k13^{-d}$. Also $f^\lambda=f^{\lambda'}\le k^d$, by Schur–Weyl decomposition of $(\mathbb C^k)^{\otimes d}$. There are at most $p(d)$ shapes. Taking $k=6$ in (4) proves

$$
\boxed{\sum_{\substack{\lambda\vdash d\\\lambda_1\le6}}
|s_\lambda(A-B)C_{N,\lambda}|
\le6!M_E^6K_2(p)p(d)^2(12/13)^d.}
\tag{7}
$$

This is summable uniformly in rank. With the same complete Cartan normalization,

$$
\boxed{
|I_N^{\mathrm{width}\le6}-I_\infty^{\mathrm{width}\le6}|
\le6!M_E^6|C(1)|(K_2(p)+1)
\mathcal P_2(240/247)(19/20)^N,}
\tag{8}
$$

where $\mathcal P_2(t)=\sum_{d\ge0}p(d)^2t^d<\infty$. Indeed $12/13=(19/20)(240/247)$; also $\mathcal P_2(t)\le\mathcal Z(\sqrt t)^2$.

The two sectors overlap. Removing their intersection from either one combines them without double counting.

## First signed boundary

In degree $N$, the exact rank correction is $D_N-I=p\Pi_{e_N}/(1-p)$, where $\Pi_{e_N}$ is the stable bilinear projection and $\langle e_N,e_N\rangle_p=1-p$. Frobenius expansion gives

$$
C_{N,\lambda}-C_{\infty,\lambda}
=\frac{p}{(1-p)^2}s_\lambda[1-p]
=\begin{cases}
p(-p)^b/(1-p),&\lambda=(N-b,1^b),\\
0,&\operatorname{Durfee}(\lambda)>1.
\end{cases}
\tag{9}
$$

For every $N\ge2$, the hook $(N-1,1)$ therefore has correction $-p^2/(1-p)$, whose coefficient at $p^2$ is negative. Characterwise nome positivity cannot be assumed.

Substitute $v=-pu$ in (2). The complete signed hook sum is

$$
\sum_{a+b=N-1}(-p)^b s_{(a+1,1^b)}(A-B)
=\frac1{1-p}[z^N]\frac{H(z)}{H(pz)}.
$$

Together with (9), this reproduces the full first-degree defect
$p(1-p)^{-2}[z^N]H(z)/H(pz)$, now resolved into its signed character mechanism. It is a first-boundary identity, not an estimate of all degrees.

## Giambelli and the remaining contraction

Giambelli holds for the source coefficients, but not for the contracted functional $C_{N,\lambda}$. Already in the stable sector,

$$
C_{\infty,(1)}=1,\quad C_{\infty,(2)}=2,\quad
C_{\infty,(1,1)}=0,\quad C_{\infty,(2,1)}=1,\quad
C_{\infty,(2,2)}=3.
$$

These are sums of ordinary character values over cycle partitions. For example, $s_{22}=p_1^4/12+p_2^2/4-p_1p_3/3$ gives $C_{\infty,22}=2+2-1=3$. A determinant of the individual hook traces would instead give $C_{\infty,21}C_{\infty,1}-C_{\infty,2}C_{\infty,11}=1$. The same failure holds for the actual $D_N$ at every $N\ge5$, since these degrees lie below $N$. Higher-Durfee contraction must retain correlated hook insertions.

Combining (5), (7), and the established sector $v(\lambda)\ge d$, the unresolved signed source can be restricted to

$$
\boxed{v(\lambda)<d,\qquad
\operatorname{Durfee}(\lambda)\ge2,\qquad\lambda_1\ge7.}
\tag{10}
$$

The earlier upper bound on Durfee size still applies. Arbitrarily long arms remain, including the complete $(3,3)$-hook family. The [full-nome hook resummation](one-nome-source-hook-resummation-34.md) proves that the complete absolute Schur variation has exact exponential rate

$$
S=\frac{3r+3r^2+|q|(1+|p|)}{1-|q|}
=1.1066903578\ldots>1.
$$

The same note identifies $C_{\infty,\lambda}$ as a multiplicity in the conjugation representation of the symmetric group and proves that the actual stable absolute character contraction has limsup exponential rate $S$. Thus the full character sum cannot be summed absolutely uniformly in $N$, even though its hook, bounded-width, and large-Durfee sectors above are controlled. This conclusion concerns absolute summation; the signed power-sum source retains its established contraction. No full signed contraction of (10), or confinement theorem at $\theta=1.3$, is asserted here.
