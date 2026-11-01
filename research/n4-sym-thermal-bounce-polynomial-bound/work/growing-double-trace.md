# Growing double-trace window

## Scope

This note derives uniform algebraic bounds for the published leading supergravity mixing matrices and their first string correction. It treats a growing collection of double-trace supermultiplets, rather than another fixed-dimensional block. The strongest new estimate is an $O(t^3/N^2)$ bound for the normalized $p=2\leftrightarrow p=3$ cross-species matrix element and its complex evolution, despite an $O(t^8/N^2)$ worst spectral width.

These are bounds on retained perturbative vacuum data. The sources do not supply the uniform remainder needed to turn them into bounds for exact SYM data with dimension growing with rank. Nor does growing double-trace twist control the growing number of stress tensors in $T^n$.

## Exact bound for the retained supergravity matrix

Use the singlet eigenvalue formula from [*Unmixing Supergravity*, arXiv:1706.08456v2](https://arxiv.org/html/1706.08456v2), with the convention recorded in [the fixed-block note](resonant-block.md):

$$
\Gamma^{(0)}_{t,\ell}
=\frac2{N^2}U_{t,\ell}\operatorname{diag}(\eta_i)U_{t,\ell}^{\mathsf T},
\qquad
\eta_i=-\frac{2P_tQ_{t,\ell}}{(\ell+2i-1)_6},
$$

$$
P_t=(t-1)_4,
\qquad Q_{t,\ell}=(t+\ell)_4,
\qquad i=1,\ldots,t-1.
$$

Here $t\geq2$, and singlet spin $\ell$ is nonnegative and even. Since $U$ is orthogonal and every eigenvalue is negative,

$$
\boxed{\|\Gamma^{(0)}_{t,\ell}\|
=\frac{4P_tQ_{t,\ell}}{N^2(\ell+1)_6}.}
$$

This equality does not require estimating individual entries of a growing mixing matrix. For fixed $t$, it decreases with $\ell$: the logarithmic derivative of $Q_{t,\ell}/(\ell+1)_6$ is negative, since the four positive reciprocal terms can be paired with four of the six negative ones. It increases with $t$. Therefore, for all $2\leq t\leq T$ and all allowed spins,

$$
\boxed{B_0(T,N):=\sup\|\Gamma^{(0)}_{t,\ell}\|
=\frac{(T-1)_4(T)_4}{180N^2}
\sim\frac{T^8}{180N^2}.}
$$

The supremum is attained at $t=T$, $\ell=0$, $i=1$. Direct sums over the growing family have the same operator-norm bound; the number of states does not multiply it.

## Width and internal gap

For $t\geq3$, the exact width of one retained supergravity block is

$$
W_{t,\ell}
=\frac{4P_tQ_{t,\ell}}{N^2}
\left[\frac1{(\ell+1)_6}-\frac1{(\ell+2t-3)_6}\right].
$$

The smallest adjacent eigenvalue gap is the last one. Setting $x=\ell+2t-5$ gives

$$
\boxed{g_{t,\ell}
=\frac{24P_tQ_{t,\ell}(2\ell+4t-3)}{N^2(\ell+2t-5)_8}.}
$$

To see this, use

$$
\frac1{(x)_6}-\frac1{(x+2)_6}
=\frac{6(2x+7)}{(x)_8}.
$$

The difference decreases with $x>0$, as is also immediate from the positive beta-integral representation of $1/(x)_6$. At fixed spin and large $t$,

$$
g_{t,\ell}\sim\frac{3t}{8N^2},
$$

whereas for $\ell\gg t$,

$$
g_{t,\ell}\sim\frac{48(t-1)_4}{N^2\ell^3}.
$$

There is consequently no positive internal-gap bound uniform over unrestricted spin. Whole-cluster estimates avoid inverse internal gaps. In the retained family, distinct classical singlet levels differ by at least two, so $B_0\ll1$ is sufficient to keep clusters with distinct classical dimensions separate. Several families with the same classical dimension must still be grouped together.

## First string correction and its actual crossover

[Drummond, Nandan, Paul and Rigatos, arXiv:1907.00992v2](https://arxiv.org/html/1907.00992v2), §4.2, gives

$$
\eta^{(3)}_{t,\ell,i}
=-\frac{\zeta(3)}{840}
(t-1)^2t^3(t+1)^4(t+2)^3(t+3)^2
\,\delta_{\ell,0}\delta_{i,1},
$$

with no correction to the leading mixing matrix at this order, $\mathbb C^{(3)}=0$. The correction enters the dimension as $2\lambda^{-3/2}\eta^{(3)}/N^2$. Thus it is a rank-one negative perturbation of each spin-zero block in the same eigenbasis.

Dividing by the first supergravity eigenvalue gives the exact ratio of the two retained contributions:

$$
\boxed{R(t,\lambda)
=\frac{3\zeta(3)}{7\lambda^{3/2}}
(t-1)t(t+1)^2(t+2)(t+3).}
$$

The retained matrix

$$
\Gamma^{\rm ret}=\Gamma^{(0)}+\lambda^{-3/2}\Gamma^{(3)}
$$

therefore satisfies, uniformly for $t\leq T$,

$$
\boxed{\|\Gamma^{\rm ret}\|\leq B_0(T,N)[1+R(T,\lambda)],}
$$

with equality for the largest spin-zero block. For the positive matrices $A_0=-\Gamma^{(0)}$ and $A=-\Gamma^{\rm ret}$, one also has the useful Loewner inequality

$$
A_0\leq A\leq[1+R(T,\lambda)]A_0.
$$

On the specified trajectory $\lambda=\sqrt N$, a cutoff $T=N^\alpha$ gives

$$
B_0=O(N^{8\alpha-2}),
\qquad
R=O(N^{6\alpha-3/4}),
\qquad
\|\lambda^{-3/2}\Gamma^{(3)}\|=O(N^{14\alpha-11/4}).
$$

The first string correction becomes comparable to supergravity at $T\asymp N^{1/8}$. At that scale both displayed dimension corrections are still only $O(N^{-1})$. The extrapolated supergravity width would not become order one until $T\asymp N^{1/4}$. Thus the first demonstrated obstruction to extending the supergravity description is string sensitivity, rather than broad overlapping dimension clusters. The $N^{2/7}$ scale discussed in §6 of *Unmixing Supergravity* compares the anomalous correction with the entire classical dimension; it is a different criterion.

For $T=o(N^{1/8})$, the known string/supergravity ratio tends to zero uniformly. To interpret this as a conservative window below the first massive-string scale, the total dimension $2T+L$ should also be $o(N^{1/8})$ when spins up to $L$ are included. The matrix formulas themselves make sense at arbitrarily high spin, but that algebra does not establish a uniform exact effective-field-theory error bound there.

## Improved bound in the actual probe species

The worst eigenvalue is much larger than the averaged shift seen by a fixed light external species. The correct averages are recorded in [Bissi, Manenti and Vichi, arXiv:2010.15126v1](https://arxiv.org/html/2010.15126v1), §5.1 and §5.3. In the normalized bare-species basis, for $t\geq3$,

$$
(A_0)_{22}
=a_{t,\ell}:=\frac{4(t-1)_4}{N^2(\ell+1)(\ell+2t+2)},
$$

$$
(A_0)_{33}
=a_{t,\ell}
\left[1+\frac{5(t-2)(t+3)}{(\ell+t-1)(\ell+t+4)}\right].
$$

The bracket lies between one and six. Positivity of $A_0$ implies

$$
\boxed{|(\Gamma^{(0)})_{23}|
\leq\sqrt{(A_0)_{22}(A_0)_{33}}
\leq\sqrt6\,a_{t,\ell}.}
$$

For fixed spin this is $O(t^3/N^2)$, rather than the $O(t^8/N^2)$ full norm. The same argument and the Loewner inequality give an extra factor at most $1+R(T,\lambda)$ when the retained string term is included.

This estimate extends to the full exponential of the retained mixing matrix. Let $e_2,e_3$ be the two unit species vectors, $z=-\epsilon+i\theta$ with $\epsilon\geq0$, and $d=2t+\ell$. Since $\langle e_2,e_3\rangle=0$ and $A\geq0$,

$$
e^{-zA}-I=A^{1/2}f_z(A)A^{1/2},
\qquad
f_z(x)=\frac{e^{-zx}-1}{x},
$$

where $f_z(0)=-z$. The integral formula for $f_z$ gives $|f_z(x)|\leq|z|e^{\epsilon\|A\|}$. Consequently

$$
\boxed{
\left|\langle e_2,e^{z(dI+\Gamma^{\rm ret})}e_3\rangle\right|
\leq e^{-\epsilon d}|z|e^{\epsilon B}
[1+R(T,\lambda)]\sqrt6\,a_{t,\ell},
}
$$

where $B=B_0(T,N)[1+R(T,\lambda)]$. This bound uses neither individual eigenvectors nor eigenvalue denominators and holds throughout the growing retained family.

For fixed $\epsilon>0$, radial damping removes even the polynomial loss in the cutoff. Indeed,

$$
a_{t,\ell}\leq\frac{2(t+2)^3}{N^2},
\qquad
\sup_{t\geq3}(t+2)^3e^{-2\epsilon t}
\leq e^{4\epsilon}\left(\frac3{2e\epsilon}\right)^3.
$$

Hence the direct-sum operator from the whole $p=3$ species subspace to the whole $p=2$ species subspace obeys the cutoff-independent retained-model bound

$$
\boxed{
\|\Pi_2e^{zD_{\rm ret}}\Pi_3\|
\leq\frac{27\sqrt6\,|z|}{4e^3\epsilon^3N^2}
e^{\epsilon B+4\epsilon}[1+R(T,\lambda)].
}
$$

For $T=o(N^{1/8})$, the last factors tend to one. If instead radial damping shrinks as $\epsilon=1/N$, the simpler bound $O(T^3/N^2)$ is more useful than the displayed $\epsilon^{-3}$ estimate.

This is a quantitative vacuum statement for a growing complete collection of species blocks in the retained coefficient model. It does not identify $\Pi_2$ with the full thermal exterior state, and component superdescendants and other trace sectors are not included automatically.

## Why thermal factorization does not close the growing family

Growing $t$ in the double-trace spectrum mainly increases derivative degree or constituent Kaluza–Klein charge. It does not increase the number of stress tensors. In a pure quadratic sector, let

$$
\mathcal D_k=\sum_{a+b=k}q_{ab}(\partial^a A)(\partial^b B),
\qquad k>0.
$$

Homogeneity implies

$$
\langle\mathcal D_k\rangle_{\beta,\rm disc}
=\sum_{a+b=k}q_{ab}
(\partial^a\langle A\rangle_\beta)
(\partial^b\langle B\rangle_\beta)=0.
$$

Every monomial differentiates at least one factor. Flat-space conformal-primary improvements preserve derivative degree within the same constituent sector. Mixing with different constituent content at the same dimension is a separate operation and cannot be ignored.

Thus the $O(c_N)$ disconnected thermal expectation of a normalized stress pair occurs at zero derivative degree. Positive-derivative stress pairs start with renormalized connected coincidence data. For half-BPS bottom components $\mathcal O_p$, R symmetry already kills the individual one-point functions even at derivative degree zero. Fixed-order large-rank counting suggests $O(1)$ connected coefficients at each fixed degree, but it gives no bound on their growth with degree.

Physical-strip positivity controls a different derivative problem. Its symmetric spectral representation implies, for $0<a<\beta/2$,

$$
0\leq G_N^{(2k)}(\beta/2)
\leq\frac{(2k)!}{a^{2k}}G_N(\beta/2+a),
$$

using $\cosh(a\omega)\geq(a\omega)^{2k}/(2k)!$. These are derivatives at separated insertions. Extracting a renormalized double-trace one-point function requires coincidence subtraction and operator mixing, which do not preserve this positivity. The estimate therefore cannot presently supply the missing growing-degree thermal bound.

## Limit of the result

The published all-twist coefficient formulas yield explicit uniform norms, internal gaps, a string-correction crossover, and a sharper cross-species evolution bound. None supplies an exact remainder for $t=t_N\to\infty$. Even before that remainder issue, the thermal vector in a growing derivative family is controlled by connected coincidence data rather than the nonzero factorized stress expectation.

Consequently this batch establishes no polynomial transport bound for an exact growing complete thermal subfamily of problem 117. It does identify a usable vacuum ingredient and a concrete limit: the retained vacuum estimate is uniform below $T=o(N^{1/8})$, while the corresponding thermal overlap estimate and the growing-trace-number $T^n$ sector remain separate missing inputs.
