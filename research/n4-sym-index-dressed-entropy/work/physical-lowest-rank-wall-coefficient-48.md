# The physical lowest rank-wall coefficient

Date: 2026-10-27. Batch 48, baseline `410cdb5`. The exploration entry was reread in full. The lowest partition on the actual rank wall has a coefficient that can be evaluated at the complete physical source. Its magnitude is asymptotic to a nonzero constant times $N^2e^{-13N/10}$, and its phase has four distinct limiting directions as $N$ varies modulo four. The same coefficient survives the retained bath-degree cutoff and the frozen native Taylor operation, with an explicitly bounded error of order $e^{-87N^2/10}$.

Its determinant character cancels identically in the actual coarea integral. On a compact center disk whose omitted outer region is controlled by the existing boundary theorem, this canonical wall summand consequently has only linear-in-$N$ exponential decay. This rules out a common rank-independent half-plane sign or a strictly negative $N^2$ rate for every individual retained wall summand. It does not bound the signed sum of the wall, the correction $\Delta_N^{\mathrm{fin}}$, or a middle annulus separated from the center origin. No new numerical computation or old certificate rerun is used. The derivation awaits separate review.

## Actual source coefficient on the lowest wall

Use the full physical source

$$
p_*=e^{-13/170-5\pi i/102},\qquad q_*=p_*^{50},
\qquad \xi=ie^{-13/10},\qquad \xi^3=p_*q_*,
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p_*^m)(1-q_*^m)},
\qquad C_* =\prod_{m\ge1}(1-f_m)\ne0.
\tag{1}
$$

Before rank specialization, the two-alphabet source kernel has the canonical Schur expansion

$$
\exp\left(\sum_{m\ge1}\frac{f_m}{m}p_m(X)p_m(Y)\right)
=\sum_{\lambda,\mu}A_{\lambda\mu}(f)s_\lambda(X)s_\mu(Y),
$$
$$
A_{\lambda\mu}(f)
=\sum_{\nu\vdash d}\frac{f_\nu}{z_\nu}
\chi^\lambda(\nu)\chi^\mu(\nu),
\qquad |\lambda|=|\mu|=d.
\tag{2}
$$

The lowest partition of length $N$ is $\lambda=(1^N)$. Its character is the sign character, whose square is one. Therefore its exact diagonal coefficient is

$$
\boxed{
w_N:=A_{(1^N),(1^N)}(f)
=[z^N]E(z),\qquad
E(z)=\exp\left(\sum_{m\ge1}\frac{f_mz^m}{m}\right).
}
\tag{3}
$$

This is a coefficient at the specified physical source. No modulus is applied to the source before extracting it.

The complete meromorphic continuation of $E$ is

$$
E(z)=\prod_{a\ge1}(1-p_*^az)
\prod_{b\ge1}(1-q_*^bz)
\prod_{a,b\ge0}
\left[\frac{1-\xi^2p_*^aq_*^bz}{1-\xi p_*^aq_*^bz}\right]^3.
\tag{4}
$$

Its unique nearest pole is $z_0=\xi^{-1}$, of order three. In fact,

$$
H(z)=(1-\xi z)^3E(z)
\tag{5}
$$

is holomorphic on $|z|<(|\xi p_*|)^{-1}$, and

$$
\begin{aligned}
H(z_0)={}&
\prod_{a\ge1}(1-p_*^a/\xi)
\prod_{b\ge1}(1-q_*^b/\xi)\\
&\cdot
\frac{\displaystyle\prod_{a,b\ge0}(1-\xi p_*^aq_*^b)^3}
{\displaystyle\prod_{\substack{a,b\ge0\\(a,b)\ne(0,0)}}(1-p_*^aq_*^b)^3}
\ne0.
\end{aligned}
\tag{6}
$$

All products converge. None of the chiral factors vanishes by modulus. A vector factor $p_*^a=\xi=\omega^2p_*^{17}$ would require $a=17$ by modulus and then $1=\omega^2$, which is impossible. Likewise $q_*^b=\xi$ would require $50b=17$. Thus the pole in (3) is not cancelled by a vector zero.

## Exact leading polynomial and signed asymptotic

Write $H_j=H^{(j)}(z_0)$ for $j=0,1,2$. Subtracting the complete principal part at $z_0$ gives

$$
\boxed{
w_N=\xi^N\left[
H_0\binom{N+2}{2}-\frac{H_1}{\xi}(N+1)
+\frac{H_2}{2\xi^2}\right]+\varepsilon_N.
}
\tag{7}
$$

For every fixed radius

$$
|\xi|^{-1}<R_1<(|\xi p_*|)^{-1},
$$

the remainder obeys an explicit Cauchy bound

$$
|\varepsilon_N|\le M_{R_1}R_1^{-N},
\tag{8}
$$

where $M_{R_1}$ is the maximum on $|z|=R_1$ of $E(z)$ minus its displayed principal part. This difference is holomorphic inside that circle. The complete product (4) supplies finite upper bounds for $M_{R_1}$ without any rank scan.

Since $H_0\ne0$, equations (7)--(8) imply the physical signed asymptotic

$$
\boxed{
w_N=\frac{H_0}{2}N^2i^Ne^{-13N/10}
\left(1+O(N^{-1})\right).
}
\tag{9}
$$

In particular, $w_N\ne0$ for all sufficiently large $N$, and

$$
\lim_{N\to\infty}\frac{\log|w_N|}{N^2}=0,
\qquad
\lim_{N\to\infty}\frac{\log|w_N|}{N}=-\frac{13}{10}.
\tag{10}
$$

After division by the fixed nonzero factor $H_0$, the four rank subsequences have arguments tending to $0,\pi/2,\pi,3\pi/2$. Hence there is no rank-independent phase rotation that places every sufficiently large $w_N$ in one closed half-plane. This statement concerns this actual coefficient sequence; it does not exclude a different, rank-dependent phase organization of the full wall.

## The coefficient survives both finite cutoffs

Return temporarily to the native variable $p$ and freeze $g_*=f_1(p_*)$, as in [the retained finite bath family](frozen-first-mode-degree-exclusion-45.md). Define

$$
W_N(p;g_*)=[z^N]
\exp\left(g_*z+\sum_{m\ge2}\frac{f_m(p)z^m}{m}\right),
$$
$$
\boxed{
v_N=\left(T_{348N^2}^{(p)}[C(p)W_N(p;g_*)]\right)(p_*).
}
\tag{11}
$$

Every term in this coefficient has total Schur degree $N$ and bath degree at most $N$. Therefore it is retained when the canonical bath is restricted to $d<72N^2$. Equation (11) includes the scalar normalization inside the native Taylor operation and leaves the physical first mode exact.

At $p=p_*$, $W_N(p_*;g_*)=w_N$. The single-pair genus-one bound proved in batch 45, on $|p|=19/20$, $|z|=2$, is

$$
\left|\exp\sum_{m\ge2}\frac{f_m(p)z^m}{m}\right|\le e^{41},
\qquad |C(p)|\le e^{64}.
$$

The entire factor $e^{g_*z}$ is bounded by $e^{2|g_*|}$. Cauchy's estimate in $z$, followed by the existing native remainder estimate $\log[(19/20)/|p_*|]>1/40$, gives

$$
\boxed{
|v_N-C_*w_N|
\le41e^{105+2|g_*|}\,2^{-N}e^{-87N^2/10}.
}
\tag{12}
$$

Thus the actual retained coefficient satisfies

$$
\boxed{
v_N=\frac{C_*H_0}{2}N^2i^Ne^{-13N/10}
\left(1+O(N^{-1})\right).
}
\tag{13}
$$

The coefficient itself has a proved linear-in-rank suppression, but no strictly negative $N^2$ rate. Its four limiting phase directions remain present after both finite cutoffs.

## Exact constrained geometric factor

At rank $N$,

$$
s_{(1^N)}(z)=\det z,
\qquad
s_{(1^N)}(z)s_{(1^N)}(z^{-1})=1.
\tag{14}
$$

This holds for every nonzero complex eigenvalue configuration, including the actual Möbius-transformed contours. Consequently the canonical term with coefficient $v_N$ in (11) has, after transport and the actual trace constraint, exactly the pure-Haar geometric weight

$$
W_N(c;w)=(1-c^2)^{N^2-2}
\prod_j(1+cw_j)^{-N}(1+c/w_j)^{-N}.
\tag{15}
$$

No positivity assumption on the physical source is used. The coarea measure remains

$$
d\sigma_N=(N^2-|P_2|^2)\delta^{(2)}(P_1)\,d\mu_N.
$$

Let

$$
\mathcal J_N^{\rm Haar}(r_0)
=2\pi\int_0^{r_0}r e^{2i\psi(r)}(1+ir\psi'(r))
\int W_N(c(r);w)\,d\sigma_N(w)\,dr.
\tag{16}
$$

Exact global transport gives $\mathcal J_N^{\rm Haar}(1)=1$. The [actual boundary suppression theorem](one-nome-center-boundary-suppression-46.md), applied also to $G=1$, permits a common fixed $r_0<1$ for which the physical outer region and the pure-Haar outer region both have any prescribed rate $e^{-\eta N^2}$. For this choice,

$$
|\mathcal J_N^{\rm Haar}(r_0)-1|\le e^{-\eta N^2},
\qquad N\ge6.
\tag{17}
$$

The actual compact contribution of the canonical lowest wall term of the retained family is therefore

$$
\boxed{
v_N\mathcal J_N^{\rm Haar}(r_0)
=\frac{C_*H_0}{2}N^2i^Ne^{-13N/10}
\left(1+O(N^{-1})\right).
}
\tag{18}
$$

For the untruncated complete physical source, replace $v_N$ by $C_*w_N$; equation (12) controls the difference. This is an actual canonical summand of the constrained compact period, not merely a norm of an abstract wall projector.

A related exact identity holds for source-weighted Gram matrices. For partitions $\mu,\nu$ of length at most $N$ and any integrable complete transported insertion $F_N(c;w)$,

$$
\boxed{
\int F_N\,s_{\mu+(1^N)}(w)s_{\nu+(1^N)}(w^{-1})\,d\sigma_N
=\int F_N\,s_\mu(w)s_\nu(w^{-1})\,d\sigma_N.
}
\tag{19}
$$

The determinant factors cancel identically. The trace constraint and coarea factor give no additional geometric penalty to this shifted Gram block. Source coefficients, rather than support separation of the rank wall, must supply any estimate on its complete weighted sum.

## Scope for the signed correction

The commutator in [the constrained projection](centered-haar-finite-projection-47.md) is $[A_N^\dagger,A_N]=I-\Pi_{\ell(\lambda)=N}$. Its projector includes the lowest wall vector used above. Equations (12)--(18) show that neither a common rank-independent half-plane sign nor a strictly negative $N^2$ bound can hold term by term for all canonical retained wall contributions on the full compact center disk.

The disk in (16) includes $r=0$. This distinction matters: the calculation does not obstruct exponentially small pure-Haar weight on a middle annulus $r_1\le r\le r_2$ with $r_1>0$. No estimate of that annular weight is asserted here.

Finally, an individual canonical Schur term is not a lower bound on a signed sum. Finite-rank character relations and cancellation with other source terms remain available. The canonical coefficient was specified before rank specialization precisely to make (11) and (18) unambiguous; their existence does not determine the signed size of $\Delta_N^{\mathrm{fin}}$. The result identifies a concrete physical limitation of a wall-by-wall sign or quadratic-rate argument and supplies the exact retained coefficient that such an argument must accommodate.
