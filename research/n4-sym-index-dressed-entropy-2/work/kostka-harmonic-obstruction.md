# Exponential low-degree Kostka multiplicity

Date: 2026-10-28. Status: new analytic obstruction to a uniform subquadratic low-scalar-degree Kostka or Green bound, awaiting independent review. The original signed coefficient entropy remains unresolved. No numerical study was used.

The [unit entry](../ENTRY.md), [input](../input/81-n4-sym-index-dressed-entropy.md), and [report](../output/report.md) were read in full. This note applies the Markdown style skill.

## Result

Write

\[
K_{\mu\lambda}(x)=\sum_{r\ge0}k_{\mu\lambda,r}x^r,
\qquad
T_\lambda(A)=\sum_\mu\sum_{r+s\le A}
k_{\mu\lambda,r}k_{\mu\lambda,s}.
\tag{1}
\]

Fix an integer $t\ge1$. For every $N\ge2$, put

\[
k=t(N-1),\qquad
\lambda_N=(k^N),\qquad
R=\frac{tN(N-1)}2,\qquad
A_N=2R=|\lambda_N|.
\tag{2}
\]

Then

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log T_{\lambda_N}(A_N)
\ge c_t,
\qquad
c_t=\log\frac{4(t+1)^2}{2t+1}-\frac32>0.
}
\tag{3}
\]

The positivity follows at $t=1$ from $16/3>e^{3/2}$, and $4(t+1)^2/(2t+1)$ increases with $t>0$. For example, $e<11/4$ and $(11/4)^3<(16/3)^2$ prove the first strict inequality without decimal evaluation.

For $t=5$, the shape and cutoff satisfy

\[
|\lambda_N|=A_N=5N(N-1),\qquad
\ell(\lambda_N)=N,
\qquad
c_5=\log\frac{144}{11}-\frac32>0.
\tag{4}
\]

Thus the obstruction occurs within $D\le6N^2$ and retained scalar degree $A\le5N^2$, the scales relevant at $\alpha_*=(5,3,3,0)$. The full Kostka degree bound remains cubic:

\[
n(\lambda_N)
=\frac{tN(N-1)^2}{2}=O_t(N^3).
\tag{5}
\]

The multinomial dimension from the existing shape exclusion is also large:

\[
\log\frac{(Nk)!}{(k!)^N}
=Nk\log N+O_t(N\log N),
\qquad
\frac1{N^2}\log M_{\lambda_N}=t\log N+o(1).
\tag{6}
\]

In particular, this family is not removed by the condition $M_\lambda\le e^{3N^2}$ for large $N$. At $t=5$ it also lies above the existing small-$D$ exclusions.

## Harmonic identification

Let $\mathcal P_N=S(\mathfrak{gl}_N^*)$ with its conjugation action of $GL_N$, and let $\mathcal H_N$ be its graded harmonic factor. For a dominant integral highest weight $\eta=(\eta_1\ge\cdots\ge\eta_N)$ with $\sum_i\eta_i=0$, write

\[
m_\eta(x)=\sum_{r\ge0}m_{\eta,r}x^r
\]

for its multiplicity in $\mathcal H_N$. Hesselink's theorem gives the graded multiplicity as the alternating positive-root partition function; its proof also records Kostant's separation into the harmonic factor and polynomial invariants. See [Hesselink, *Characters of the Nullcone*, theorem and Section 3](https://pure.rug.nl/ws/portalfiles/portal/3431452/1980MathAnnHesselink.pdf#page=2).

For any $k\ge-\eta_N$, the type-A Kostka formula therefore gives

\[
\boxed{
m_\eta(x)=K_{\eta+(k^N),(k^N)}(x).
}
\tag{7}
\]

Indeed, adding the same $k$ to every coordinate cancels from $w(\mu+\rho)-(\lambda+\rho)$ when $\mu=\eta+(k^N)$ and $\lambda=(k^N)$. The positive-root partition sum is then exactly the zero-weight harmonic formula. The equivalence between this Kostka formula and the Hall–Littlewood change of basis is developed in [Nelsen–Ram, Section 3](https://arxiv.org/pdf/math/0401298#page=21).

The invariant degrees for $\mathfrak{gl}_N$ are $1,\ldots,N$. Consequently, if $m^{\mathcal P}_{\eta,R}$ denotes the multiplicity in degree $R$ of $\mathcal P_N$, then

\[
m^{\mathcal P}_{\eta,R}
=\sum_{r=0}^{R}p_N(R-r)m_{\eta,r},
\tag{8}
\]

where $p_N(j)=[z^j]\prod_{i=1}^N(1-z^i)^{-1}$. Since $p_N(j)\le p(R)$ for $0\le j\le R$,

\[
\sum_{r=0}^{R}m_{\eta,r}
\ge\frac{m^{\mathcal P}_{\eta,R}}{p(R)}.
\tag{9}
\]

Here $p(R)$ is the ordinary partition number. The elementary bound $\log p(R)=O(\sqrt R)$ is sufficient. For example, evaluating its Euler product at $e^{-R^{-1/2}}$ gives this estimate directly.

## A large bounded-weight component

Let

\[
\delta_N=(N-1,N-2,\ldots,0),
\qquad B_N=\frac{N(N-1)}2,
\qquad \gamma=t\delta_N.
\tag{10}
\]

The Schur Cauchy identity decomposes the polynomial ring degree by degree:

\[
\mathcal P_{N,R}
\cong\bigoplus_{\substack{\alpha\vdash R\\\ell(\alpha)\le N}}
V_\alpha\otimes V_\alpha^*.
\tag{11}
\]

Since $|\gamma|=tB_N=R$, it contains the complete component $V_\gamma\otimes V_\gamma^*$. Weyl's dimension formula gives

\[
\dim V_\gamma
=\prod_{i<j}\frac{t(j-i)+(j-i)}{j-i}
=(t+1)^{B_N},
\]

and hence

\[
\dim(V_\gamma\otimes V_\gamma^*)
=(t+1)^{2B_N}.
\tag{12}
\]

Every weight of $V_\gamma$ has each coordinate between $0$ and $k=t(N-1)$. One can see this from semistandard tableaux: any fixed letter occurs at most once in each of the $k$ columns. Thus every highest weight $\eta$ occurring in its tensor product with the dual belongs to

\[
\mathcal E_{N,k}
=\{\eta\in\mathbb Z^N:\eta_1\ge\cdots\ge\eta_N,
\ \sum_i\eta_i=0,\ -k\le\eta_i\le k\}.
\tag{13}
\]

In particular,

\[
|\mathcal E_{N,k}|\le(2k+1)^N.
\tag{14}
\]

Write $b_\eta$ for the multiplicity in this one tensor component. If $M_{N,t}$ is any common dimension upper bound for the representations in (13), then (12) implies

\[
\sum_{\eta\in\mathcal E_{N,k}}b_\eta
\ge\frac{(t+1)^{2B_N}}{M_{N,t}}.
\tag{15}
\]

No estimate of a signed character is used in this step.

## Dimension bound

For $\eta\in\mathcal E_{N,k}$, put $y_i=\eta_i+N-i$. These are distinct real numbers in an interval of length

\[
L=(2t+1)(N-1).
\tag{16}
\]

Weyl's dimension formula becomes

\[
\dim V_\eta
=\frac{\prod_{i<j}(y_i-y_j)}{\prod_{j=1}^{N-1}j!}.
\tag{17}
\]

Here is a standalone bound on the numerator. On any interval of length $L$, choose monic polynomials $P_j$ obtained by rescaling the Chebyshev polynomials. They obey

\[
P_0=1,\qquad
\sup |P_j|\le2(L/4)^j\quad(j\ge1).
\]

The determinant $\det(P_{j-1}(y_i))_{1\le i,j\le N}$ equals the Vandermonde determinant, because replacing monomials by monic polynomials is triangular with diagonal one. Hadamard's inequality applied to its columns gives

\[
\prod_{i<j}|y_i-y_j|
\le N^{N/2}2^{N-1}(L/4)^{B_N}.
\tag{18}
\]

Therefore one may take

\[
M_{N,t}
=\frac{N^{N/2}2^{N-1}
\bigl((2t+1)(N-1)/4\bigr)^{B_N}}
{\prod_{j=1}^{N-1}j!}.
\tag{19}
\]

The elementary sum

\[
\log\prod_{j=1}^{N-1}j!
=\sum_{j=1}^{N-1}(N-j)\log j
=\frac{N^2}{2}\log N-\frac{3N^2}{4}
+O(N\log N)
\]

now yields

\[
\log M_{N,t}
\le\left(\frac34+\frac12\log\frac{2t+1}{4}\right)N^2
+O_t(N\log N).
\tag{20}
\]

## Low-degree multiplicity

Set $M_\eta(R)=\sum_{r=0}^Rm_{\eta,r}$. Since $b_\eta\le m^{\mathcal P}_{\eta,R}$, equations (9) and (15) imply

\[
\sum_{\eta\in\mathcal E_{N,k}}M_\eta(R)
\ge\frac{(t+1)^{2B_N}}{p(R)M_{N,t}}.
\tag{21}
\]

For each $\eta\in\mathcal E_{N,k}$, the partition $\mu=\eta+(k^N)$ has nonnegative parts, length at most $N$, and size $Nk=|\lambda_N|$. By (7), all pairs of harmonic degrees $r,s\le R$ contribute to (1) with $A_N=2R$. Cauchy–Schwarz and (14) therefore prove the finite-rank estimate

\[
\begin{aligned}
T_{\lambda_N}(2R)
&\ge\sum_{\eta\in\mathcal E_{N,k}}M_\eta(R)^2\\
&\ge
\frac{(t+1)^{4B_N}}
{(2k+1)^N p(R)^2 M_{N,t}^2}.
\end{aligned}
\tag{22}
\]

The logarithms of $(2k+1)^N$ and $p(R)^2$ are $O_t(N\log N)$. Inserting (20) into (22) proves (3) through all integer ranks.

There is also an individual-coefficient consequence. The number of possible pairs $(\eta,r)$ in (21) is at most $(2k+1)^N(R+1)=\exp[O_t(N\log N)]$. Thus there exist partitions $\mu_N$ and degrees $0\le r_N\le R$ for which

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log k_{\mu_N,\lambda_N,r_N}
\ge\frac{c_t}{2}>0.
}
\tag{23}
\]

The selected partitions satisfy $0\le\mu_{N,i}\le2t(N-1)$ and $|\mu_N|=|\lambda_N|$. Thus the obstruction is already present in actual low-degree Kostka coefficients, rather than being produced only by summing an exponentially large set of shapes.

## Green consequence

Use the exact Green-polynomial convention of [the complete shape bound](fifth-root-shape-bound.md):

\[
X_\nu^\lambda(x)
=\sum_\mu K_{\mu\lambda}(x)\chi^\mu(\nu).
\]

Character orthogonality gives an exact polynomial identity,

\[
\sum_{\nu\vdash D}\frac{X_\nu^\lambda(x)^2}{z_\nu}
=\sum_\mu K_{\mu\lambda}(x)^2.
\tag{24}
\]

Since the right-hand side has nonnegative coefficients, the triangle inequality implies

\[
\boxed{
\sum_{\nu\vdash D}\frac1{z_\nu}
\sum_{a=0}^A\left|[x^a]X_\nu^\lambda(x)^2\right|
\ge T_\lambda(A).
}
\tag{25}
\]

The explicit family (2) therefore also rules out a uniform subquadratic bound for the complete unweighted low-degree Green-square norm. It applies after the entire cycle-type sum, not merely to one character estimate.

The physical trace contains the additional cycle-dependent source factors $g_\nu$, the scalar denominator, and the SU singlet factor. Equation (25) is not a lower bound on that completed trace or on any original index coefficient. It establishes the positive cost that a proposed bound for the Green/Kostka factor must confront. A useful remaining estimate can exploit the actual physical weights, signed assembly, or a nontrivial positive rate function; it cannot assume that the entire low-degree Kostka factor costs only $\exp[o(N^2)]$ throughout the required shape class.
