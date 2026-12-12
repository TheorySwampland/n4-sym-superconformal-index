# A finite spectral test away from moving screening poles

## The estimate

Use the hypotheses and notation of [the screening alternative](threshold.md), including the spacetime expansion (2), the local phase test $\mathcal V$ at an arbitrarily small fixed $b$, and the positive spatial measure. No gap at dimension two or four is assumed. Put
$$
 \nu_n(dq)=d\alpha_n(\lambda_n+q),\qquad q\ge0,\qquad \lambda_n=2\pi |n|.
$$
For each positive integer $n$ choose a closed set $\Sigma_n\subset[0,\infty)$ of offsets above the threshold. The following property of the sets alone will suffice.

For each fixed $J<\infty$, for every sufficiently large integer $n$, and for every $q_0\in[0,J]$, there are **two distinct integers** $n_1,n_2\in[n,2n]$ such that
$$
 \operatorname{dist}(q_0,\Sigma_{n_i})\ge n^{-1/2+\eta}
 \quad(i=1,2)
 \tag{1}
$$
for some fixed $0<\eta<1/2$. The two labels can depend on $q_0$. The [classical black-brane screening sets](pole.md) satisfy this condition. There is no hypothesis on how close successive poles are *within just one* of the sets.

**Theorem.** There exist finite constants $C,J_0,n_0$ and $\delta_0>0$ such that
$$
\begin{aligned}
D &\le C\left[1+\mathcal V+
  \sum_{n=1}^{n_0}\nu_n\{0\le q\le J_0:\operatorname{dist}(q,\Sigma_n)\ge\delta_0\}\right],\\
|H_N^\gamma(z_b)| &\le |\mathcal D_N|+D_{0,N}/8+C D .
\end{aligned}
\tag{2}
$$
Here $D=1+\mathcal B_s$ and $\mathcal D_N$ have the meanings in [threshold](threshold.md). Constants are common to the entire class of correlators with the indicated normalization, for fixed test choices and sets. The existence proof does not compute their sizes. Only sufficiently high positive labels are needed, since changing finitely many $\Sigma_n$ to the entire half-line preserves (1).

In particular for the fixed SYM sequence a polynomial bound on the positive spectral weight over each compact set **disjoint** from the classical screening locations at each fixed positive Matsubara label would suffice for the first line together with polynomial control of the arbitrarily local phase test. Neither the degree nor the constant of that bound needs to be uniform in the chosen label or compact set. No estimate on the near-pole weights, convergence of pole residues, or uniform exchange of a high-frequency and large-rank limit is required. This is one possible use of (2). The exact plasma has not been shown to satisfy the off-pole bound, the phase bound or the remaining endpoint estimate.

## Normalization and compactness

If the first line of (2) is false, choose a sequence with the ratio of $D$ to the bracket tending to infinity while $n_0=J_0\to\infty$ and $\delta_0=1/J_0$. Divide the spatially subtracted correlators and their measures by $D$ as in [threshold](threshold.md#controlling-the-scale-by-a-spatial-test). The normalized measures at each fixed positive label tend to zero on all compact sets away from $\Sigma_n$. The normalized local phase cost and the normalized identity coefficient tend to zero.

The normalized total spectral mass below screening mass $L\ge1$ is $O((1+L)^{18})$ by evaluating (1) of the threshold note at $\tau=0,r=1/L$ and using (6) there. Extract a common vaguely convergent subsequence for all labels, including zero. The limit retains positive support. Write $\nu_n^*$ for the resulting offset measures, supported on $\Sigma_n$ for $n>0$. The total exponential tails at fixed positive $r$ are uniformly controlled by the estimate at $r/2$, and only finitely many labels occur below each mass. Thus the normalized functions converge at all real $r>0$, uniformly in real $\tau$, to the function $G_*$ given by (1) of the threshold note with these limiting measures and no spatial constant.

Use the argument for (7) of that note **without removing** the $l=2$ rounded power. Now $\epsilon=(1+\mathcal V)/D\to0$, and $P(0,0)$ is unrestricted. The proof of the uniform bound on the holomorphic numerator used just the positive spatial estimate and the error, so still applies. Take a further subsequence with $P$ converging normally on a fixed smaller bidisc. Thus at real sufficiently small separations, $r>0$,
$$
 G_*(\tau,r)=\frac{P(\tau,r)}{(\tau^2+r^2)^2}
 \tag{3}
$$
with $P$ holomorphic and even in $\tau,r$ separately. The spatial pole is nontrivial. In fact on $\tau=0$ the boundary pairing (5) of that note gives in the limit
$$
 1=\frac{P(0,0)}6\int_0^\infty x^4\widehat a(x)\,dx
    +[r^2]P(0,r)\int_0^\infty x^2\widehat a(x)\,dx .
 \tag{4}
$$
The two singular powers are $r^{-4},r^{-2}$. The regular even part contributes zero and the boundary estimate in that note bounds the error by $O(\epsilon)$.

For every real $r>0$ the limiting function retains time analyticity in $0<\Re\tau<1$ with bounds uniform in $r$ on compact substrips. To justify this, the spatial circle estimate following [threshold (6)](threshold.md) bounds the normalized real time-axis correlators away from the endpoints. In the physical temporal representation the spatial Fourier phases have modulus one. The subtracted spatial constant is a positive static atom, by spatial averaging at each real Euclidean time and uniqueness of its positive temporal representation. Thus the same bounds apply at real $r$ and complex time. Normality and convergence on the Euclidean real interval give the assertion. Periodic extension and (3) glue on the overlaps with a neighborhood of $\tau=0$ for small real $r$. In particular the two local poles at $\pm ir$ can be treated as ordinary meromorphic poles, independently of any unknown monodromy away from this neighborhood.

## Affine dependence after shifting the positive measure

Perform analytic division as in [threshold (9)](threshold.md):
$$
 P(\tau,r)=K(r)+(\tau^2+r^2)F(r)+(\tau^2+r^2)^2 U(\tau,r).
$$
Here $K$ need not vanish at zero. Set
$$
 T_n(r)=\int_{[0,\infty)}e^{-rq}\,d\nu_n^*(q).
$$
There are constants $0<s_0<s_1$, $a>0$ and functions $A,B$ such that uniformly on $s_0\le r\le s_1$
$$
 \boxed{\displaystyle
 T_n(r)= n A(r)+B(r)+O(e^{-a n}),\qquad
 A(r)=\frac{\pi^2 K(r)}r,\qquad
 B(r)=\pi F(r)+\frac{\pi K(r)}{2r^2}.}
 \tag{5}
$$
In fact for small fixed $b'>0$ take $0<s_0<s_1<b'/2$ and shift the $n$th Fourier integral in $\tau$ down to $\Im\tau=-b'$. Use $[-1/2,1/2]$ as fundamental interval. The sides cancel by periodicity. Equation (3) holds in a neighborhood of the crossing at zero and the rest of the shifted contour lies in compact physical substrips or their translates. There is a common bound along the contour. The only enclosed pole is at $-ir$. Multiplication by $r e^{\lambda_n r}$ removes the prefactor and the threshold exponential. Taking the residues for the simple and double poles gives (5), with the remaining integral bounded by $C e^{-2\pi n(b'-s_1)}$.

The useful feature is the **same** $A,B$ at all frequencies. In particular $T_n(s_0)=O(n)$, and for every two distinct $n_1,n_2\in[n,2n]$,
$$
 T_n(r)=\frac{n_2-n}{n_2-n_1}T_{n_1}(r)
       +\frac{n-n_1}{n_2-n_1}T_{n_2}(r)
       +O(n e^{-a n})
 \quad(s_0\le r\le s_1).
 \tag{6}
$$
The two coefficients are at most $n$ in modulus. We need no bound for a signed spectral measure after analytic continuation to imaginary $r$.

## Resolving moving gaps

We detail a positive polynomial test that converts (6) to concentration at resolution slightly coarser than $n^{-1/2}$ on bounded offset intervals. Choose $c>0$ sufficiently small that $c\log 7<a/2$. Choose a fixed integer $p$ with $2p\eta>5$, and set $m=\lfloor c n/p\rfloor$. With $\ell=s_1-s_0$ put
$$
 X=e^{-\ell q/n},\qquad
 \theta(q)=\arccos(2X-1),\qquad
 U_m(v)=\left|\frac1m\sum_{l=0}^{m-1} e^{ilv}\right|^{2p}.
$$
For $q_0\in[0,J]$ use
$$
 P_{q_0}(X)= U_m(\theta(q)-\theta(q_0))
           +U_m(\theta(q)+\theta(q_0)).
$$
This is a nonnegative polynomial in $X$ on $[0,1]$, of degree at most $p(m-1)\le cn$, taking $c<1$. Its coefficient absolute sum is at most $2\cdot7^{cn}$. Indeed $U_m$ has nonnegative Fourier coefficients summing to one, the symmetrization leaves cosines in $\theta(q)$, and $\|\mathsf T_j(2X-1)\|_{\ell^1}\le7^j$ follows from the Chebyshev recurrence.

For $q$ with $|\theta(q)-\theta(q_0)|\le m^{-1}$ the first term is bounded below by a positive constant depending only on $p$. On the other hand, when $|q-q_0|\ge n^{-1/2+\eta}$ both terms are bounded by $C_{p,J} n^{-2p\eta}$. Indeed on $0<q\le J+1$ the derivative
$$
 \theta'(q)=\frac{\ell}{n}\sqrt{\frac{e^{-\ell q/n}}{1-e^{-\ell q/n}}}
$$
is at least $c_J/\sqrt n$ for large $n$, and use monotonicity for larger $q$. For two angles in $[0,\pi]$ the distance of their sum to $2\pi\mathbb Z$ is at least the distance of their difference to that set. The elementary geometric-sum estimate now applies.

Integrate $e^{-s_0q}P_{q_0}(X)$ against the three measures in (6). Each monomial tests a point $s_0+j\ell/n$ in the allowed interval, so the error is at most $C n e^{-a n}7^{cn}$. Choose $n_1,n_2$ by (1). Both comparison measures then see only the small tail of the polynomial. Using $T_{n_i}(s_0)=O(n)$ and (6) shows
$$
 \int_{|\theta(q)-\theta(q_0)|\le1/m} e^{-s_0q}\,d\nu_n^*(q)
 \le C_{p,J}n^{2-2p\eta}+C n e^{-a n/2}.
 \tag{7}
$$
Cover $[0,J]$ by $O_J(\sqrt n)$ such intervals since $\theta(J)=O_J(n^{-1/2})$. Thus for every fixed $J$ the weighted mass in $[0,J]$ tends to zero. This conclusion is absolute, with no division by $n$.

For $s_0<r<s_1$ the tail above $J$ in $T_n(r)/n$ is at most $C e^{-(r-s_0)J}$. First take $n\to\infty$, then $J\to\infty$, obtaining $A(r)=0$. Hence $K$ vanishes identically and $T_n(s_0)=O(1)$ by (5). Repeat the tail comparison without division by $n$ to obtain $B=0$, and hence $F=0$. This makes the right side of (3) regular, contradicting (4). It proves (2).

## Scope

The estimates are in terms of the exact physical thermal spectra and real scalar OPE data, even when the sets used in the test are chosen from a comparison model. Replacing the spectra themselves by a classical pole approximation would require a different limit theorem. Equally, a family supported near thresholds $q=O(1/n)$ does not satisfy (1) at $q_0=0$, so this result does not discard the massless alternative by positivity alone.
