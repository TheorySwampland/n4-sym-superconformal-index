# Complete first-mode average at the actual coupling

Date: 2026-10-22. The complete first-mode Gaussian average is rigorously nonzero at ranks 5, 10, and 15 on the balanced fifth-root approach. Its normalized logarithmic modulus divided by $N^2$ is respectively $1.696177685393\ldots$, $1.623931491271\ldots$, and $1.611460252151\ldots$. These enclosures include the whole Gaussian integral at the actual complex coupling. They are neither conditional scalar samples nor derivatives at zero source. The calculation does not prove a large-rank limit or control the remaining physical modes.

The [script](finite-beta-first-mode-average.py) imports the frozen [scalar Toda implementation](finite-beta-scalar-toda.py) without modifying it. The [saved certificate](finite-beta-first-mode-average.json) includes Arb enclosures, the entire omitted averaged tail, and the root normalization. The exact recurrence input is derived in [the scalar Toda note](finite-beta-scalar-toda.md). The new step here is its full Gaussian average and a tail bound appropriate to that average. These deductions await independent review.

## Exact first-mode problem

Retain the actual finite-rank parameters

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t_N=\zeta e^{-\delta_N},\\
p=e^{-\beta-i\pi/5},\qquad
v_N=p\zeta^2e^{\delta_N/2},\qquad
a_{1,N}=1-\frac{(1-v_N)^2}{(1-p)^2},\qquad
\gamma_N=(1-t_N)a_{1,N}.
\end{gathered}
\tag{1}
$$

For the normalized scalar canonical functional, write

$$
F_N^{(1)}(\lambda)
=\left\langle e^{\lambda\gamma_N P_1P_{-1}}\right\rangle_{N,t_N}.
\tag{2}
$$

The rooted canonical normalization in [the source susceptibility note](finite-beta-source-class-susceptibility.md) gives, with only this mode retained,

$$
Q_N^{(1)}(\lambda)=e^{-\lambda\gamma_N}F_N^{(1)}(\lambda),\qquad
\frac{Z_N^{(1)}(\lambda)}{Z_N^{\mathrm{scalar}}}
=e^{-\lambda N\gamma_N}F_N^{(1)}(\lambda).
\tag{3}
$$

Thus the two diagonal subtractions are different and both are retained below. Equation (2) is evaluated at $\lambda=1$, without replacing $\gamma_N$ by its root limit.

The limiting parameters satisfy $a_{1,0}=0.739094349061\ldots+3.065469047586\ldots i$ and $\gamma_0=3.426135948\ldots+1.415266519\ldots i$. In particular, $\operatorname{Re}a_{1,0}<1$ does not put the physical angular source in the left half-plane. The existing nonresonant similarity and complex Laplace rotation are already given in [fermion-root.md](fermion-root.md) and [root-gaussian-entropy.md](root-gaussian-entropy.md); no new uniform estimate follows here from repeating those transformations.

## Gaussian resummation and entire tail

Let the scalar conditional entire function be

$$
\mathcal H_{N,t}(w)
=\left\langle e^{xP_1+yP_{-1}}\right\rangle_{N,t}
=\sum_{k\ge0}\frac{w^k}{(k!)^2}
\left\langle(P_1P_{-1})^k\right\rangle_{N,t},\qquad w=xy.
\tag{4}
$$

Rotational invariance eliminates unequal powers of $x$ and $y$. At fixed rank, the exact Gaussian average is

$$
\boxed{
F_N^{(1)}(1)
=\int_0^\infty e^{-u}\mathcal H_{N,t_N}(\gamma_Nu)\,du
=\sum_{k\ge0}k!\,[x^k]\mathcal H_{N,t_N}(\gamma_Nx).
}
\tag{5}
$$

This is a convergent entire-function expansion at fixed $N$. It does not use a numerical infinite Hall–Littlewood partition trace or an expansion requiring $|a_{1,N}|<1$.

Here is the bound that justifies (5) and certifies its truncation. The scalar Cauchy expansion on the unitary torus is $\sum_\lambda t^{|\lambda|}|s_\lambda(U)|^2$. Taking its modulus termwise and then using the positive scalar integral at $|t|$ proves the normalized angular variation estimate

$$
\|\mu_{N,t}\|_{\mathrm{TV}}
\le B_N(t):=\prod_{j=1}^N\frac{|1-t^j|}{1-|t|^j}.
\tag{6}
$$

This is an upper bound for angular variation. Since $|P_1|\le N$ on the original torus, its moments obey $|\langle(P_1P_{-1})^k\rangle|\le B_NN^{2k}$. Consequently the absolute Gaussian integral of the series in (4) is at most $B_Ne^{N^2|\gamma_N|}$, which proves the fixed-rank exchanges in (5).

Put $\mu=N^2|\gamma_N|$ and suppose $K+2>\mu$. If $b_k=[x^k]\mathcal H_{N,t_N}(\gamma_Nx)$, define $S_K=\sum_{k=0}^Kk!b_k$. The complete averaged remainder satisfies

$$
\boxed{
|F_N^{(1)}(1)-S_K|
\le R_K
:=B_N\frac{\mu^{K+1}}{(K+1)!}
\frac1{1-\mu/(K+2)}.
}
\tag{7}
$$

The factorial in (7) has one power. A conditional Bessel-series tail with two factorials cannot be reused after the Gaussian average. The script therefore computes this new Poisson-series tail independently of the conditional tail routine.

For the coupling derivative, put $r=\mu/(K+2)$ and $T=B_N\mu^{K+1}/(K+1)!$. The corresponding bound is

$$
\left|\left.\partial_\lambda F_N^{(1)}(\lambda)\right|_{\lambda=1}
-\sum_{k=0}^K k\,k!b_k\right|
\le T\left(\frac{K+1}{1-r}+\frac{r}{(1-r)^2}\right).
\tag{8}
$$

Every finite coefficient is propagated by Arb through the exact scalar Toda recurrence. Adding a square containing the complex disk of radius $R_K$ gives the displayed full-value enclosure.

## Certified value

The following decimal intervals are rounded outward from the saved balls. The last column bounds the averaged tail divided by the modulus of the computed polynomial.

| $N$ | $K$ | Working bits | $N^{-2}\log|F_N^{(1)}(1)|$ | Relative tail upper bound |
| --- | --- | --- | --- | --- |
| 5 | 502 | 1172 | $[1.69617768539307231,1.69617768539307233]$ | $6.45\times10^{-168}$ |
| 10 | 1775 | 3242 | $[1.62393149127111371,1.62393149127111373]$ | $2.81\times10^{-498}$ |
| 15 | 3749 | 6264 | $[1.61146025215143268,1.61146025215143269]$ | $8.68\times10^{-959}$ |

Each full-value ball excludes zero. Restoring (3) gives:

| $N$ | $N^{-2}\log|Q_N^{(1)}(1)|$ | $N^{-2}\log|Z_N^{(1)}(1)/Z_N^{\mathrm{scalar}}|$ |
| --- | --- | --- |
| 5 | $[1.56087859132724967,1.56087859132724969]$ | $[1.01968221506395911,1.01968221506395912]$ |
| 10 | $[1.58978171906638896,1.58978171906638898]$ | $[1.28243376922386618,1.28243376922386620]$ |
| 15 | $[1.59625511289336807,1.59625511289336809]$ | $[1.38338316328046360,1.38338316328046361]$ |

The fully averaged logarithmic coupling derivative divided by $N^2$ is approximately $2.852804671156+1.606362549168i$, $2.863003544018+1.580246887074i$, and $2.864978072087+1.575441421439i$. These are derivatives at the nonzero, fully sourced value, after evaluating (5); they are not used to infer that value.

For comparison, the exact scalar-root rank identity gives $F_{5M}^{(1)}(1)=1$ at $t=\zeta$ for every fixed finite first-mode coupling. The regulated certificates above therefore retain the nonuniform dependence on $t_N$ that is lost by setting $t=\zeta$ before the rank limit. The three ranks do not establish an asymptotic rate. The [mixed connected calculation](finite-beta-mixed-connected-correlation.md) independently shows why fixed connected orders cannot be treated as a Gaussian hierarchy: in class zero, several distinct fixed orders have a nonzero $1/N$ leading term.

## Remaining-mode radius

The first-mode certificate supplies a concrete center for a perturbation problem, but the elementary variation estimate reaches only a very small neighborhood of that center. For arbitrary additional coefficients $d_m$, $m\ge2$, with $D=\sum_{m\ge2}|d_m|<\infty$, let

$$
F_N(\gamma_N,d)
=\left\langle
e^{\gamma_NP_1P_{-1}+\sum_{m\ge2}d_mP_mP_{-m}}
\right\rangle_{N,t_N}.
\tag{9}
$$

Because $\operatorname{Re}\gamma_N>0$, (6) gives the exact sufficient estimate

$$
\frac{|F_N(\gamma_N,d)-F_N^{(1)}(1)|}{|F_N^{(1)}(1)|}
\le A_N\bigl(e^{N^2D}-1\bigr),\qquad
A_N=\frac{B_Ne^{N^2\operatorname{Re}\gamma_N}}{|F_N^{(1)}(1)|}.
\tag{10}
$$

Thus the full perturbed value is nonzero whenever

$$
D<\frac1{N^2}\log(1+A_N^{-1}).
\tag{11}
$$

The same statement applies to the rooted coefficient after its nonvanishing deterministic exponential factor is restored. The following simple radii are strictly smaller than the certified right-hand side of (11):

| $N$ | Sufficient radius for $D$ | Actual $|c_{2,N}|$, where $c_{2,N}=(1-t_N^2)a_{2,N}/2$ |
| --- | --- | --- |
| 5 | $10^{-25}$ | $0.50414427927858\ldots$ |
| 10 | $8\times10^{-94}$ | $0.50881469458556\ldots$ |
| 15 | $4\times10^{-202}$ | $0.50974748922237\ldots$ |

The actual second mode alone lies outside these sufficient balls. Their small size is a limitation of the available upper bound on the tilted variation; it is not a lower bound for that variation and does not prove that a sharper complex cluster argument fails. A phase-sensitive relative estimate for the actual higher-mode perturbation is still required. The first-mode values cannot currently be promoted to values or lower bounds for the full physical source.

## Independent check and reproduction

At rank one, the Gaussian-averaged recurrence agrees with the exact answer $F_1^{(1)}(1)=e^{\gamma_1}$. At rank two, the normalized scalar angular density has Fourier series $1-(1-t)\sum_{j\ge1}t^{j-1}\cos(j\theta)$, giving the independent identity

$$
F_2^{(1)}(1)
=e^{2\gamma_2}\left[
I_0(2\gamma_2)-(1-t_2)\sum_{j\ge1}t_2^{j-1}I_j(2\gamma_2)
\right].
\tag{12}
$$

This check used 600 working bits, 250 averaged Taylor terms, and 200 Bessel terms. The independent Bessel tail was bounded using $|I_j(2\gamma)|\le|\gamma|^j e^{|\gamma|^2/(j+1)}/j!$. The difference enclosures contain zero, with radii below $4.3\times10^{-176}$ at rank one and $7\times10^{-171}$ at rank two. These are checks of normalization and Gaussian contraction, separate from the rigorous recurrence and tail bound used at the reported ranks.

Reproduce the main certificate from the repository root with

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-first-mode-average.py \
    --rank 5 10 15 \
    --output research/n4-sym-index-dressed-entropy/work/finite-beta-first-mode-average.json
```

No Fourier-mode cutoff is used for the retained first mode, no conditional sample is substituted for its Gaussian average, and no large-rank conclusion follows from these three finite-rank certificates.
