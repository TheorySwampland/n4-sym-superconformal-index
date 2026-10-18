# Quantitative compact source amplitude

Date: 2026-10-18. Scaling every modular source coefficient by one auxiliary complex parameter upgrades the compact source bound to an amplitude comparison with the pure compact core. The comparison is uniform in rank and through the first electric decay approaching zero. The pure asymmetric trace cube already differs exponentially little from its completed Gaussian normalization. Together these facts give the central amplitude, including its phase. A whole-index conclusion additionally uses the explicit sparse and diffuse rank thresholds in [scalar-onset.md](scalar-onset.md); there is no uniform finite-rank claim at a scalar pole. These new deductions await independent review.

## Compact functional

Use the actual compact trace contour and exact normalization of [squashed-source.md, equations (2)–(5)](squashed-source.md):

$$
\mathcal K_N(F)=\frac{J_{N,d}^{\mathcal S}[F]}{Z_{SU,N,d}^{\infty}[1]},
\qquad
\mathcal S=\zeta[-R_-,R_+],\qquad
R_{\min}\asymp D/\beta,
\tag{1}
$$

where the endpoint ratios are fixed and the trace section is exactly $\sum_i x_i=0$. In particular $\mathcal K_N(1)$ is not assumed to equal one. Let the source on the fixed good period circle be

$$
\mathcal R_N=\sum_j a_j(P_j-1),
\qquad P_j=p_j^+p_j^-.
\tag{2}
$$

The index $j$ includes the two modular species and positive mode number. All scalar terms $-a_j$ in (2) are retained. The independent three electric flavors enter their exact coefficients; they do not change the compact one-body theorem.

For the weighted one-body norm in squashed-source.md, write

$$
W_j=e^{h m(j)}\ge1,
\qquad s_{\rm HS}=2\sum_jW_j\sqrt{|a_j|},
\qquad a_*=\sum_j|a_j|.
\tag{3}
$$

The source coefficient estimates on the good circle give

$$
s_{\rm HS}^2\le C e^{-\gamma/\beta},
\qquad a_*\le s_{\rm HS}^2/4.
\tag{4}
$$

The second inequality follows directly by squaring the nonnegative sum in (3). The first follows from the fixed real bracket margins and the normalized small-divisor estimate. Those margins remain fixed when the first positive electric decay tends to zero: the central chiral real arguments stay near $1/3$, while the other electric and period decays stay in their fixed compact domains. The fixed-period chart holds $\Delta_1$ constant, so its good circle does not shrink with that decay.

The arbitrary-amplitude compact one-body estimate is

$$
|\mathcal K_N(e^F)|\le e^{C_0+C_1 X(F)^2},
\tag{5}
$$

with $C_0,C_1$ independent of $N$ and of sufficiently small $\beta$. Increase $C_1$ to at least one. The norm width can be chosen proportional to $\beta^{-1}$, with the geometric slack fixed by first choosing $D$ small. This is the finite-contour theorem of squashed-source.md, including its actual trace projection and both endpoint curtains.

## Parameter disk

Define, for $z\in\mathbb C$,

$$
f_N(z)=\mathcal K_N(e^{z\mathcal R_N}).
\tag{6}
$$

For finitely many modes, the exact complex Gaussian decoupling gives

$$
e^{z\mathcal R_N}
=e^{-z\sum_j a_j}\,
\mathbb E\exp\!\left[
\sum_j\sqrt{z a_j}
\left(Z_jp_j^++\overline Z_jp_j^-\right)\right].
\tag{7}
$$

Either square root can be used separately at each $z$; the result and the estimate do not require a holomorphic square-root choice. The random one-body norm is at most $\sqrt{|z|}Y$, where $Y=2\sum_jW_j\sqrt{|a_j|}|Z_j|$. The weighted Gaussian estimate in [compact-source-hs.md](compact-source-hs.md) gives

$$
\mathbb E e^{tY^2}\le\frac1{1-ts_{\rm HS}^2},
\qquad ts_{\rm HS}^2<1.
\tag{8}
$$

Equations (5), (7), and (8) imply the cutoff-independent bound

$$
\boxed{
|f_N(z)|\le
\frac{e^{C_0+|z|a_*}}{1-C_1|z|s_{\rm HS}^2},
\qquad C_1|z|s_{\rm HS}^2<1.
}
\tag{9}
$$

There is no $N^2$ loss in (9). In particular the source's diagonal terms have not been estimated separately as an $N$-dependent constant.

For each fixed $N$, the physical series (2) converges uniformly on the actual compact contour: its coefficient decay has the annular slack used in (3), while each power-sum product grows at most exponentially in its mode there. Consequently its finite truncations converge uniformly to $\mathcal R_N$, and $e^{z\mathcal R_N}$ converges locally uniformly in $z$. The contour carries a finite complex measure at each fixed rank. Therefore $f_N$ is entire, the finite-cutoff functionals converge locally uniformly to it, and (9) passes to the exact source. This argument takes no infinite source onto a completed noncompact contour and does not require total-variation bounds uniform in rank.

If $s_{\rm HS}=0$, the source vanishes and the following comparison is immediate. Otherwise put

$$
R=\frac1{2C_1s_{\rm HS}^2}.
\tag{10}
$$

Take $\beta$ small enough that $R\ge2$. By (4) and (9),

$$
\sup_{|z|=R}|f_N(z)|
\le 2e^{C_0+1/(8C_1)}=:B,
\tag{11}
$$

where $B$ is independent of $N,\beta$ and the first electric decay. Cauchy's formula now gives the quantitative difference

$$
\begin{aligned}
f_N(1)-f_N(0)
&=\frac1{2\pi i}\int_{|z|=R}
\frac{f_N(z)}{z(z-1)}\,dz,\\
|f_N(1)-f_N(0)|
&\le\frac B{R-1}
\le4BC_1s_{\rm HS}^2
\le C e^{-\gamma/\beta}.
\end{aligned}
\tag{12}
$$

This is an absolute estimate for the complex normalized amplitude, so it controls its phase as well as its modulus.

## Pure asymmetric cube

Set $A_0=\min(R_-,R_+)\cos\theta$. The exact endpoint and FI comparison in [squashed-contour.md, equations (12)–(17)](squashed-contour.md) gives

$$
f_N(0)
=1+O\!\left(\frac N{A_0}e^{-cNA_0^2}\right)
+O(e^{-cN^2A_0}).
\tag{13}
$$

Both physical endpoints remain in this estimate; symmetry of $R_-$ and $R_+$ is not assumed. The completed Fourier moment matrix is unitary after exact diagonal balancing. Its finite-segment error is at most $CA_0^{-1}e^{-cNA_0^2}$ in operator norm, so the determinant's relative error is $O(NA_0^{-1}e^{-cNA_0^2})$. Its exact FI factor is a decaying Gaussian, permitting integration of this relative error without multiplying by the FI-window length. The compact high-FI curtains and the completed Gaussian FI tail give the second error in (13).

For the fixed sufficiently small upper temperature and fixed endpoint ratios, (13) implies $f_N(0)=1+O(e^{-cN})$ uniformly over the actual asymmetric cubes. Combining it with (12) proves, on the good period circle,

$$
\boxed{
\frac{J_{N,d}^{\mathcal S}[e^{\mathcal R_N}]}
{Z_{SU,N,d}^{\infty}[1]}
=1+O(e^{-\gamma/\beta})+O(e^{-cN}).
}
\tag{14}
$$

## Holomorphic continuation

The auxiliary family $f_N(z)$ is needed only on the good circle. In its interior the two separate modular coefficient ladders can be singular, and no holomorphic logarithm of their grouped source is assumed.

Instead apply maximum modulus directly to the function

$$
\frac{J_{N,d}^{\mathcal S}[e^{\mathcal R_{N,d}}]}
{Z_{SU,N,d}^{\infty}[1]}-1.
\tag{15}
$$

At source strength one, the numerator is the original grouped physical compact integral after its exact scalar extraction. It is holomorphic throughout the fixed period disk. The physical compact domain is fixed because $s=\sqrt{\sigma\tau}$ is fixed; the chart holds $\Delta_1$ fixed and keeps the other positive decays away from zero. The pure normalization is an explicitly nonzero entire exponential. Thus (15) is holomorphic including equal and commensurate periods. Applying maximum modulus to (14) gives the same amplitude estimate throughout the disk.

Equivalently, one can continue $f_N(1)-f_N(0)$ and use (13) in the disk. Neither version continues the artificial complex source strength through a modular logarithm. The resulting compact estimate is uniform for every positive first decay, with a temperature threshold independent of its size.

## Whole-index scope

The zero-external part of the exact finite cover in [clump-decomposition.md, equations (28)–(31)](clump-decomposition.md) consists of $N$ center sectors. At each center, it is a fixed finite signed sum of actual asymmetric trace cubes. The signed coefficients sum exactly to one. Each cube satisfies the same estimate (14), and the exact physical scalar cancels the pure normalization. Hence the zero-external contribution has

$$
\frac{I_{N,0}}{N e^{(N^2-1)\mathcal F}}
=1+O_D(e^{-\gamma/\beta})+O_D(e^{-cN}).
\tag{16}
$$

The center sectors are disjoint on the gauge torus, despite their center separation $1/N$. Indeed all their deviations lie in $H_N\cap[-w,w]^N$ for one fixed $w<1/4$. If $q/N+x_i=q'/N+x_i'$ modulo integers, write $x_i-x_i'=(q'-q)/N+m_i$. Subtracting two such equations gives $|m_i-m_j|<4w<1$, so all $m_i$ equal one integer $m$. The two zero-trace conditions then imply $q'-q+Nm=0$, hence $q=q'$ for $0\le q,q'<N$. The compact source theorem is applied to this specific zero-trace branch, rather than to all trace branches in a torus cube.

The fixed-grid cube domains need not be exact translates from one center to another. Their common leading coefficient and phase in (16) follow from the exact coefficient sum and uniform comparison, rather than from equality of the finite-rank cube integrals. Translation preserves the original difference-density and oriented trace measure, so it introduces no additional center phase. In independent $SU(N)$ coordinates its Jacobian is $+1$; the coarea factor, complex scale factor $(-is)^{N-1}$, and pure framing are all independent of the center label.

For the full index, add the sparse and diffuse bounds of scalar-onset.md. They are uniform once the rank satisfies their explicit condition, in particular

$$
C\log\frac{CN}{1-|x_1|}
\le c\frac{ND^2}{\beta^2},
\tag{17}
$$

with a fixed fraction of the action gap reserved for the final exponential suppression. After the fixed hierarchy of $D,\kappa,\beta$ in that note, these terms contribute $O_\beta(e^{-c_\beta N})$ relative to the central scalar. Thus

$$
\boxed{
\frac{I_N}{N e^{(N^2-1)\mathcal F}}
=1+O_D(e^{-\gamma/\beta})+O_\beta(e^{-c_\beta N})
}
\tag{18}
$$

holds in the dominant physical box under the onset rank condition and its diffuse counterpart. It includes every polynomial approach of the first decay to zero, and more generally every sequence with $\log(1/(1-|x_{1,N}|))=o(N)$ at fixed temperature. The required starting rank can depend on the sequence. Equation (18) is not a finite-rank bound uniform over arbitrarily small positive first decays. For sufficiently small fixed $\beta$ and then sufficiently large rank in this domain, the normalized amplitude lies in a fixed disk around one and is nonzero.
