# Quantum high moments of the free conformal cubic

There is a concrete four-dimensional CFT obstruction to applying the commuting cubic Gaussian estimate in [entropy-to-moment.md](entropy-to-moment.md) directly to the exact midpoint filter. In one free conformal scalar theory, the filtered normalized dimension-three primary has

\[
\boxed{
\left[\beta^{6p}\langle O_{f_\beta}^{2p}\rangle_\Omega\right]^{1/p}
\geq c\,p^4
}
\tag{1}
\]

for all sufficiently large integers $p$, with a fixed $c>0$. In contrast, a normalized commuting Gaussian cubic obeys a $p^3$ upper bound for these squared-field moments. The quantum filtered field remains polynomially bounded: the energy-compression theorem in [conformal-moment-localization.md](conformal-moment-localization.md) gives a $Cp^6$ upper bound in this free theory. The exact asymptotic exponent is not determined here.

## A positive Wick graph

Use one canonically normalized massless real scalar in four dimensions and the scalar conformal primary

\[
O=\frac{(2\pi)^3}{\sqrt6}:\!\phi^3\!:,
\qquad \langle O(x)O(0)\rangle=|x|^{-6}.
\tag{2}
\]

At zero spatial separation its elementary vacuum Wightman contraction has the positive-frequency representation

\[
W(t_i-t_j)=\frac1{4\pi^2}\int_0^\infty \omega\,e^{-i\omega(t_i-t_j-i0)}\,d\omega,
\qquad i<j.
\tag{3}
\]

Fix $\beta=1$ temporarily and put $F(\omega)=\widehat f_1(\omega)=\operatorname{sech}^{1/2}(\omega/2)>0$. In the Wick expansion of

\[
\mu_{2p}=\int\prod_{i=1}^{2p}f_1(t_i)\,dt_i\,
\langle O(t_1)\cdots O(t_{2p})\rangle,
\]

every graph is a loopless degree-three multigraph on the ordered vertices. Orient each edge from its lower-numbered endpoint to its higher-numbered endpoint. Performing the time integrations gives one factor $F$ at each vertex, evaluated at the difference between its total outgoing and incoming edge energies. Every graph integral is nonnegative because all edge energies have positive measure and $F$ is positive. It is therefore legitimate to retain one graph in a lower bound.

For $p\geq2$, choose:

* Two parallel edges on each pair $(1,2),(3,4),\ldots,(2p-1,2p)$.
* A single edge on each pair $(2,3),(4,5),\ldots,(2p-2,2p-1)$.
* One single edge from $1$ to $2p$.

Every vertex has degree three. Let $u_j$ be the total energy in doubled pair $j$, let $v_j$ be the energy on the connector from $2j$ to $2j+1$, and let $w$ be the energy on the long edge. Splitting the total energy of a doubled pair gives the exact measure

\[
\int_{x,y>0}xy\,\delta(u-x-y)\,dx\,dy=\frac{u^3}{6}.
\tag{4}
\]

The normalized cubic coefficient at the $2p$ vertices and the elementary propagator coefficient at the $3p$ edges together give $6^{-p}$. Retaining a single labeled Wick contraction therefore yields

\[
\begin{aligned}
\mu_{2p}\geq{}&36^{-p}
\int_0^\infty w\,dw
\prod_{j=1}^p(u_j^3du_j)
\prod_{j=1}^{p-1}(v_jdv_j)\\
&\quad\times F(u_1+w)F(u_p+w)
\prod_{j=1}^{p-1}F(u_j-v_j)F(v_j-u_{j+1}).
\end{aligned}
\tag{5}
\]

All omitted Wick multiplicities are positive; no multiplicity estimate is needed for (5).

## The high-energy region

Restrict the integration to

\[
u_1=L\geq1,\qquad
u_j\in[L,L+1]\ (j\geq2),\qquad
v_j\in[L,L+1],\qquad 1\leq w\leq2.
\]

On this region every internal filter argument has modulus at most one. Set

\[
m=F(1)=\operatorname{sech}^{1/2}(1/2)>0.
\]

The $2p-2$ internal filter factors are at least $m^{2p-2}$. Since $F(x)\geq e^{-|x|/4}$,

\[
F(u_1+w)F(u_p+w)
\geq e^{-(2L+5)/4}.
\]

The polynomial measure in (5) contributes at least $L^{3p+p-1}=L^{4p-1}$; all the restricted $u_j,v_j$ windows have length one. Integrating $w$ gives $3/2$. Thus

\[
\boxed{
\mu_{2p}\geq
\frac32 e^{-5/4}m^{2p-2}36^{-p}
\int_1^\infty L^{4p-1}e^{-L/2}\,dL.
}
\tag{6}
\]

The integral equals $2^{4p}\Gamma(4p,1/2)$, and $\Gamma(4p,1/2)\geq\frac12\Gamma(4p)$ for all sufficiently large $p$. Consequently

\[
\mu_{2p}\geq C_0\left(\frac{4m^2}{9}\right)^p\Gamma(4p).
\tag{7}
\]

Stirling's bound gives $\Gamma(4p)^{1/p}\asymp p^4$. Conformal scaling restores the factor $\beta^{-6p}$, proving (1).

## Scope

The field (2) is a bona fide local scalar primary of dimension three in a unitary four-dimensional CFT. The filter is exactly the midpoint filter of problem 117, rather than a specially chosen nonanalytic sampling function. The argument uses positive-energy Wightman contractions and the positivity of that filter's Fourier transform. It does not replace the quantum product by a classical Gaussian random variable.

The lower bound is proved for the single real scalar cubic (2). For a general cubic species tensor, individual Wick graphs acquire color contractions that need not all be nonnegative. Selecting one graph would then need a separate positivity argument. No lower bound for the SU($N$) chiral cubic is asserted here.

Dividing $O_{f_\beta}$ by its fixed finite vacuum standard deviation cannot change the power $p^4$. Hence even after reference-variance normalization there cannot be a bound $\langle |O_{f_\beta}|^{2p}\rangle^{1/p}\leq C p^3$ with a $p$-independent constant. This refutes only that specific Gaussian-chaos extrapolation. It does not refute a polynomial high-moment bound, a rank-polynomial midpoint bound, or the continued endpoint proposition.

For context, factorially enhanced quantum moments of time-averaged free fields are also studied in [Fewster and Ford, arXiv:1508.02359](https://arxiv.org/abs/1508.02359). Their stress-tensor calculation is not needed for the explicit cubic graph derivation above.
