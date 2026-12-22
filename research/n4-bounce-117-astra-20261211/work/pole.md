# Motion of the dimension-three screening poles

## Model and conclusion

For the **classical** planar AdS black brane in standard quantization the entire spectrum of the dimension-three radial problem obeys condition (1) of [the finite spectral test](mode.md). The conclusion uses no estimate on the residues. It will be used only to specify subsets of the real spectral axis. We do not assume any identification of the finite-rank poles or cuts with the classical poles.

Use units in which $z_h=1$ and the Euclidean time period is $\pi$. The starting operator follows from the scalar conjugation in [the old geometric calculation][old] and the KK identification in [the old screening calculation][screen]. Write $f(z)=1-z^4$ for $0<z<1$. The Matsubara frequency in these units is $x=2n$, $n\ge1$. After extracting $z^3$ from the scalar wave function, the screening squared mass operator is
$$
 -z^{-3}\partial_z(z^3 f\partial_z)+9z^2+\frac{x^2}f
$$
in $L^2(z^3 dz)$ with regular boundary and horizon conditions. Conjugate to $L^2(dz)$ by $u=z^{3/2}\psi$ and subtract $x^2$. The resulting operator is
$$
 H_x=-\partial_z(f\partial_z)+U+x^2 V,\qquad
 U=\frac3{4z^2}+\frac94z^2,\qquad V=\frac{z^4}f .
 \tag{1}
$$
Indeed the extra potential from the density is $3f/(4z^2)+3f'/(2z)$. Use the positive Friedrichs form and let $e_j(x)$ denote its increasing eigenvalues. In $\beta=1$ units choose the closed sets
$$
 \Sigma_n=\{\pi d_j(2n):j\ge1\},\qquad
 d_j(x)=\sqrt{x^2+e_j(x)}-x .
 \tag{2}
$$
Including all modes is allowed even if some residues vanish.

## Three elementary spectral estimates

The form domain is common for $x\ge2$. The potentials tend to infinity at both ends, so control of the $L^2$ tails together with compactness on interior intervals gives compact resolvent. The eigenvalues are simple by the scalar separated Sturm–Liouville problem. At zero the two behaviors are $z^{3/2},z^{-1/2}$, while near one they are $(1-z)^{\pm x/4}$ to leading order, with the negative behavior excluded for $x\ge2$. The form is analytic locally in $x$, so differentiation gives $xe_j'(x)=2x^2\langle V\rangle_j$. Equivalently apply the isolated-eigenvalue perturbation formula to the resolvent of the common closed form.

First, with absolute constants,
$$
 e_j(x)\ge c x^{2/3},\qquad
 \#\{j:e_j(x)\le E\}\le 1+C x^{-1/2} E^{3/4}
 \quad(0<E\le C_0 x)
 \tag{3}
$$
for $x$ sufficiently large depending on $C_0$. The lower bound follows by minimizing $3/(4z^2)+x^2z^4$. For the count split at $b=(2E/x^2)^{1/4}$ with a free boundary there. On $z>b$ the potential exceeds $E$. On $z<b$ the kinetic coefficient is at least $1/2$ for large $x$, so the count is bounded by that for a Neumann interval of length $b$ with kinetic coefficient $1/2$.

Second, use the vector field $\chi=zf$. The virial identity for the skew generator $\chi\partial_z+\chi'/2$ in a normalized eigenfunction reads
$$
 0=\int_0^1 \left[(2f\chi'-\chi f')|u'|^2
       -\left(\chi(U'+x^2 V')+\tfrac12(f\chi'')'\right)|u|^2\right]dz .
$$
For example take the real part of twice the pairing of the eigenvalue equation with the skew generator, integrating the kinetic term by parts. The endpoint terms vanish by the regular powers above and the linear zeros of $\chi$. The identities and estimates
$$
 2\chi'-\chi f'/f=2-6z^4,\qquad
 \chi V'=4V,\qquad -\chi U'\le2U,\qquad
 |(f\chi'')'|\le C
$$
give $4x^2\langle V\rangle_j\le2(e_j-x^2\langle V\rangle_j)+C$. Hence
$$
 x e_j'(x)\le\tfrac23 e_j(x)+C .
 \tag{4}
$$

Third, on every fixed window $0<d_j(x)\le J$ one has
$$
 d_j(x)\ge c_J x^{-1/3},\qquad
 d_j'(x)\le -c_J d_j(x)/x
 \tag{5}
$$
for sufficiently large $x$. The first estimate uses $e_j=2xd_j+d_j^2$ and (3). Differentiating the same identity gives
$$
 2x(x+d_j)d_j'=x e_j'-2xd_j
 \le -\tfrac23 xd_j+\tfrac23 d_j^2+C.
$$
The last two terms are negligible compared with $xd_j$ by the lower bound just obtained. In particular a branch crossing a bounded offset window moves downward there and cannot return through its lower edge.

## Excluding common locations among comparable modes

Fix $J$ and use $w=n^{-5/12}$, so that $\eta=1/12$ in [mode (1)](mode.md). Let $0\le q_0\le J$. Count bad integers $k\in[n,2n]$ with $|\pi d_j(2k)-q_0|<w$ for some $j$. If there are any, $q_0\ge c_J n^{-1/3}$ by (5), so $w=o(q_0)$ uniformly. Any such branch must have $e_j(2n)\le C n q_0$ since $e_j$ is increasing. Thus (3) gives at most $1+C_J n^{1/4}q_0^{3/4}$ branches. Each spends an interval of length at most $C_J n w/q_0$ in the window by (5). The number of bad integers divided by $n$ is bounded by
$$
 C_J(1+n^{1/4}q_0^{3/4})(1/n+w/q_0)
 \le C_J'(n^{-3/4}+n^{1/3}w)=o(1).
$$
Thus there are at least two good integers uniformly in $q_0$. This proves the required geometric property for the classical sets.

## Use and limitation

For [#117](../input/problem.md) this specifies a concrete family of excluded neighborhoods in a **positive** test of the exact plasma. If the measured weight on compact subsets of their complement is polynomial at each fixed label, the test does not charge the weights in sufficiently small fixed neighborhoods of any of the classical poles. The classical spectrum itself supplies no bound on the exact off-pole measure. In particular the order of limits in the proof of [mode (2)](mode.md) takes bounded spectral windows and subsequences of the actual normalized correlators first, and only then compares the integer labels of the limiting data. No WKB interchange involving the rank or the coupling has been made.

[old]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/geometric-midpoint.md
[screen]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/charged-screening.md
