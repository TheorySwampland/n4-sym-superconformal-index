# Whole-source exchange for the full Ward ratio

The exact two-copy representation of the full Ward ratio gives a finite exchange with an arbitrary Schur multiplication source. The source remains inside one partial trace, before Macdonald spectral absolute values. Its total Schur coefficient mass, weighted by symmetric-group dimensions, is at most $(2^{n+1}-1)f^\alpha$ for a source $s_\alpha$ of degree $n$. This is an algebraic source bound, not a bound for the inserted partial trace. No primitive power-sum lift is used. These derivations are new and await independent review.

## Convention

Use the modified Macdonald realization and the exact identity established in [ward-partial-trace.md](ward-partial-trace.md) and [ward-thermal-slice.md](ward-thermal-slice.md):

$$
\mathsf R_\xi
=\Delta_\xi\Delta_{qu\xi}^{-1}
=c_\xi\operatorname{Tr}_X\!\left[\Gamma_*(T_\xi\otimes1)\right],
\qquad c_\xi=(\xi u;u)_\infty,
\tag{1}
$$

where

$$
T_\xi P_\lambda(X;q,0)=\xi^{\lambda_1}P_\lambda(X;q,0),
\tag{2}
$$

and the algebra homomorphism $\Gamma_*$ acts by

$$
\Gamma_*p_m(X)=u^mp_m(X)+p_m(Y),\qquad
\Gamma_*p_m(Y)=p_m(Y)-(1-u^m)p_m(X).
\tag{3}
$$

Thus its second substituted alphabet is $Y+(u-1)X$. Here $u-1$ is a virtual alphabet, so $p_m[u-1]=u^m-1$.

For a symmetric polynomial $F[X]$, possibly with polynomial dependence on $u$, define the inserted operator

$$
\boxed{
\mathcal I_F
=c_\xi\operatorname{Tr}_X\!\left[
M_{F[X]}\,\Gamma_*(T_\xi\otimes1)
\right].
}
\tag{4}
$$

The displayed order is essential: multiplication by $F[X]$ acts after $\Gamma_*$. If $F$ is homogeneous of degree $\ell$, then $\mathcal I_F$ raises external degree by $\ell$. In particular, $\mathcal I_1=\mathsf R_\xi$.

All identities are coefficientwise in $\xi,u$ on polynomial external inputs. To check the partial trace is finite in this sense, let the external input have degree $d$. A contributing term from $P_\lambda[uX+Y]$ must use at most $d+\ell$ letters from $Y$, by internal degree balance. It therefore carries at least $u^{|\lambda|-d-\ell}$. At a fixed $u$ degree, only finitely many $\lambda$ contribute. This is the same formal domain as (1), with a finite extra insertion.

## Schur exchange

For every partition $\alpha$,

$$
\boxed{
\mathsf R_\xi M_{s_\alpha[Y]}
=\sum_{\beta\subseteq\alpha}
M_{s_\beta[Y]}\,
\mathcal I_{\,s_{\alpha/\beta}[(u-1)X]}.
}
\tag{5}
$$

Indeed, $T_\xi\otimes1$ commutes with multiplication by $s_\alpha[Y]$. The algebra-homomorphism property of $\Gamma_*$ then replaces this source by

$$
s_\alpha[Y+(u-1)X]
=\sum_{\beta\subseteq\alpha}
s_\beta[Y]s_{\alpha/\beta}[(u-1)X].
$$

Taking the internal partial trace and pulling out the external multiplication proves (5), with no change of operator order. The term $\beta=\alpha$ is $M_{s_\alpha}\mathsf R_\xi$, so deleting it gives the commutator.

Since $\mathsf R_\xi=1+O(\xi)$, its formal inverse exists on each external degree. Consequently the exact conjugation is

$$
\boxed{
\mathsf R_\xi M_{s_\alpha}\mathsf R_\xi^{-1}
=\sum_{\beta\subseteq\alpha}
M_{s_\beta}\,
\mathcal I_{\,s_{\alpha/\beta}[(u-1)X]}
\mathsf R_\xi^{-1}.
}
\tag{6}
$$

The inverse is on the right. Equation (5) is preferable when inserting the source into a retained trace, since it introduces no inverse operator.

## Elementary current

Put

$$
E_Y(v)=\sum_{r\ge0}e_r[Y]v^r,
\qquad
\sum_{\ell\ge0}Q_\ell[X;u]z^\ell
=\exp\!\left(\sum_{m\ge1}\frac{1-u^m}{m}p_m[X]z^m\right).
\tag{7}
$$

Thus $Q_\ell[X;u]$ is the one-row Hall–Littlewood $Q$ polynomial and $Q_0=1$. The full elementary source obeys

$$
E_{Y+(u-1)X}(v)
=E_Y(v)\frac{E_X(uv)}{E_X(v)}
=E_Y(v)\sum_{\ell\ge0}(-v)^\ell Q_\ell[X;u].
$$

Consequently, with $\mathcal I_\ell=\mathcal I_{Q_\ell}$,

$$
\boxed{
\mathsf R_\xi E_Y(v)
=E_Y(v)\sum_{\ell\ge0}(-v)^\ell\mathcal I_\ell,
\qquad
[\mathsf R_\xi,M_{e_r}]
=\sum_{\ell=1}^r(-1)^\ell M_{e_{r-\ell}}\mathcal I_\ell.
}
\tag{8}
$$

These identities retain every power of $\xi$. For $\ell>0$, internal degree balance at $\xi=0$ gives $\mathcal I_\ell|_{\xi=0}=0$. This does not assert that $\mathcal I_\ell\mathsf R_\xi^{-1}/\xi$ is independent of $\xi$.

The inserted row has the finite hook expansion

$$
\boxed{
Q_\ell[X;u]
=(1-u)\sum_{j=0}^{\ell-1}(-u)^j
s_{(\ell-j,1^j)}[X],\qquad \ell\ge1.
}
\tag{9}
$$

It follows by expanding $H_X(z)E_X(-uz)$ with the Schur Pieri rule and telescoping the two hook contributions. At $0\le U\le1$, its unweighted Schur coefficient Wiener mass is

$$
(1+U)\sum_{j=0}^{\ell-1}U^j\le2\ell.
\tag{10}
$$

In particular, no factor $1/(1-u)$ occurs. This elementary current is in the modified realization fixed by (1)–(3); transferring a Hall-boundary Bernstein formula through a power-diagonal change of realization also transforms its multiplication source.

## Dimension-weighted source bound

For a homogeneous symmetric function $F[X;u]=\sum_{\nu\vdash\ell}a_\nu(u)s_\nu[X]$, define

$$
\|F\|_{\mathrm{Schur},f;U}
=\sum_{\nu\vdash\ell}f^\nu\|a_\nu\|_U,
\qquad
\|a\|_U=\sum_{k\ge0}|[u^k]a|U^k.
\tag{11}
$$

Here $f^\nu$ is the dimension of the irreducible symmetric-group representation indexed by $\nu$. For a skew shape $\theta$ of size $\ell$, let $f^\theta$ be its number of standard tableaux, equivalently the dimension of its skew representation. Then

$$
\boxed{
\left\|s_\theta[(u-1)X]\right\|_{\mathrm{Schur},f;U}
\le(1+U)^\ell f^\theta,
\qquad 0\le U\le1.
}
\tag{12}
$$

For a proof, the internal Cauchy identity gives

$$
s_\theta[AX]
=\sum_{\eta,\nu\vdash\ell}
g(\theta,\eta,\nu)s_\eta[A]s_\nu[X],
\tag{13}
$$

where $g(\theta,\eta,\nu)$ is the multiplicity of the irreducible $\nu$ in the tensor product of the skew representation $\theta$ with the irreducible $\eta$. Thus $g\ge0$ and

$$
\sum_\nu g(\theta,\eta,\nu)f^\nu=f^\theta f^\eta.
\tag{14}
$$

Equation (13) also follows directly by expanding $s_\theta$ in power sums and applying character orthogonality to each alphabet.

At $A=u-1$, only hooks survive. For $\eta=(a,1^b)$, $a+b=\ell>0$,

$$
s_\eta[u-1]=(-1)^b u^{a-1}(u-1),
\qquad
f^\eta=\binom{\ell-1}{b}.
\tag{15}
$$

The specialization follows, for example, from the skew expansion in the one-letter alphabets $u$ and $1$: a nonzero term requires the part remaining after removal of a row to be a column. Equations (13)–(15) imply

$$
\begin{aligned}
\left\|s_\theta[(u-1)X]\right\|_{\mathrm{Schur},f;U}
&\le f^\theta\sum_{b=0}^{\ell-1}
\binom{\ell-1}{b}(1+U)U^{\ell-b-1}\\
&=(1+U)^\ell f^\theta.
\end{aligned}
$$

The empty shape has norm one, giving (12) also at $\ell=0$.

Finally, for $n=|\alpha|$, cutting a standard tableau after its first $n-\ell$ entries gives

$$
\sum_{\substack{\beta\subseteq\alpha\\|\alpha/\beta|=\ell}}
f^\beta f^{\alpha/\beta}=f^\alpha.
\tag{16}
$$

Therefore the complete external/internal Schur coefficient mass of the source exchange (5) satisfies

$$
\boxed{
\sum_{\beta\subseteq\alpha}f^\beta
\left\|s_{\alpha/\beta}[(u-1)X]\right\|_{\mathrm{Schur},f;U}
\le f^\alpha\sum_{\ell=0}^{n}(1+U)^\ell
\le(2^{n+1}-1)f^\alpha.
}
\tag{17}
$$

This bound already incorporates the complete skew coproduct. A Jacobi–Trudi expansion or a separate lift of every primitive power sum is unnecessary.

## Remaining trace estimate

Equations (5), (8), and (17) control the finite source placed inside the exact two-copy representation. They do not bound the map $F\mapsto\mathcal I_F$, its norm between homogeneous degrees, or a physical activity trace containing it. The small source mass in (17) must not be identified with an operator norm for $\mathcal I_F$.

The remaining estimate is a uniform growth bound for the retained internal trace with these Schur insertions, after the required external creation, annihilation, and physical activity contractions have been performed. Taking absolute values of individual $q$-Whittaker or modified-Macdonald spectral projectors at that stage would discard the cancellation this representation preserves. Likewise, (6) does not provide an independent bound for $\mathsf R_\xi^{-1}$.

Thus the result removes the primitive-lift cost from the algebraic source expansion and gives an explicit dimension-weighted exponential source bound. The full grouped trace estimate remains open.
