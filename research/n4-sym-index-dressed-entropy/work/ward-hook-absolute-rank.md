# Absolute rank variation of the hook integral

For suitable strict complex tangential parameters, the absolute unitary integrals in the hook representation grow at least exponentially in $N^2$. A smooth eigenvalue density with only its first Fourier mode nonzero proves this for every real hook thermal point in the natural domain, including every scaling $h=e^{-CT}$, $z=T$ with $C>1$ and sufficiently small $T$. Thus no fixed $C>3$ can justify taking absolute values inside the integrals before the grand-rank sum. This is a statement about absolute variation, not divergence of the complete signed trace. The proof below is new and awaits independent review.

## Statement

Fix real $h,z>0$ with $h(1+z)<1$, and strict complex parameters $|q|,|u|<1$. In the convention of [ward-hook-resummation.md](ward-hook-resummation.md), put

$$
A_m=h^m\bigl(1-(-z)^m\bigr),\qquad
M_m=(1-q^m)(1-u^m),\qquad
a_m=1-\frac{M_m}{1-A_m}.
$$

The signed and absolute finite-rank integrals are

$$
I_N=\mathbb E_{U(N)}\exp\left[\sum_{m\ge1}\frac{a_m}{m}
|\operatorname{Tr}U^m|^2\right],\qquad
J_N=\mathbb E_{U(N)}\exp\left[\sum_{m\ge1}\frac{\operatorname{Re}a_m}{m}
|\operatorname{Tr}U^m|^2\right].
\tag{1}
$$

Thus $J_N$ is the integral of the absolute value of the integrand defining $I_N$. Assume

$$
\operatorname{Re}M_1<0.
\tag{2}
$$

For every fixed $0<\eta<1/2$, define

$$
E=-\frac{\eta^2\operatorname{Re}M_1}{1-h(1+z)}>0.
$$

Then

$$
\boxed{\liminf_{N\to\infty}\frac{\log J_N}{N^2}\ge E.}
\tag{3}
$$

In particular, $\sum_{N\ge0}r^N J_N$ diverges for every $r>0$.

Condition (2) occurs strictly inside the tangential bidisk. For any $0<\varepsilon<\pi/2$, take $q=u=re^{i\varepsilon}$ with $r<1$ sufficiently close to one: at $r=1$,

$$
\operatorname{Re}(1-e^{i\varepsilon})^2
=-2\cos\varepsilon(1-\cos\varepsilon)<0,
$$

and strict negativity persists by continuity. No tangential parameter is set on the unit circle in (3).

## Smooth test density

Consider the probability density

$$
w(\theta)=\frac{1+2\eta\cos\theta}{2\pi},\qquad 0\le\theta<2\pi.
\tag{4}
$$

It is bounded above and below by positive constants. Its Fourier moments are $\widehat w(1)=\widehat w(-1)=\eta$ and $\widehat w(m)=0$ for $|m|\ge2$.

The natural source condition gives $|A_m|\le h^m+(hz)^m\le[h(1+z)]^m$. Since

$$
a_m=\frac{q^m+u^m-(qu)^m-A_m}{1-A_m},
$$

the coefficients $a_m$ decay exponentially. Therefore

$$
V(\theta)=\sum_{m\ge1}\frac{\operatorname{Re}a_m}{m}\cos(m\theta)
$$

is a smooth bounded interaction kernel. Its energy on (4) is

$$
\iint V(\theta-\phi)w(\theta)w(\phi)\,d\theta\,d\phi
=\eta^2\operatorname{Re}a_1.
$$

The logarithmic Haar energy is

$$
\iint\log|e^{i\theta}-e^{i\phi}|\,
w(\theta)w(\phi)\,d\theta\,d\phi
=-\sum_{m\ge1}\frac{|\widehat w(m)|^2}{m}
=-\eta^2.
$$

The Fourier identity can be obtained first with Abel regularization and then by integration, since the logarithmic singularity is integrable. The total energy is consequently

$$
\eta^2(\operatorname{Re}a_1-1)
=-\frac{\eta^2\operatorname{Re}M_1}{1-h(1+z)}=E.
\tag{5}
$$

No higher Fourier mode contributes. Thus a negative first-mode stiffness cannot be repaired by summing the other modes on this density.

## Finite-rank lower bound

Let $F$ be the cumulative distribution of (4), and choose quantile points

$$
\theta_j=F^{-1}\!\left(\frac{j-1/2}{N}\right),\qquad 1\le j\le N.
$$

Their empirical measures converge to $w(\theta)d\theta$. Since $w$ is bounded above and below, their circular separations satisfy

$$
c\frac{\min(|i-j|,N-|i-j|)}{N}
\le d_{\mathbb S^1}(\theta_i,\theta_j)
\le C\frac{\min(|i-j|,N-|i-j|)}{N}
$$

for fixed positive constants $c,C$. Continuity of $V$ gives

$$
\frac1{N^2}\sum_{i,j}V(\theta_i-\theta_j)
\longrightarrow\eta^2\operatorname{Re}a_1.
$$

The logarithmic Vandermonde sum also converges:

$$
\frac2{N^2}\sum_{i<j}\log|e^{i\theta_i}-e^{i\theta_j}|
\longrightarrow-\eta^2.
\tag{6}
$$

Here is a direct control of its singularity. Away from a fixed diagonal band, the kernel is continuous and ordinary empirical-measure convergence applies. In a band of circular width $\delta$, the separation bounds control the absolute discrete contribution by

$$
\frac{C}{N}\sum_{k\le C\delta N}\left(1+\log\frac Nk\right)
=O\!\left(\delta\log\frac1\delta\right)
+O\!\left(\frac{\log N}{N}\right).
$$

The continuous band has the same vanishing $O(\delta|\log\delta|)$ bound. Taking $N\to\infty$ and then $\delta\downarrow0$ proves (6).

Now restrict the Weyl integration formula for $J_N$ to disjoint arcs of radius $N^{-3}$ around these quantiles, with one labeled eigenangle in each arc. Pair separations remain at least $c/(2N)$ for large $N$. The derivative of the logarithmic pair kernel is therefore $O(N)$, so perturbing every angle in its arc changes the total logarithmic Vandermonde by $O(1)$. The smooth interaction changes by $O(N^{-1})$. Equations (5)–(6) show that the full logarithm of the integrand on this region is

$$
N^2E+o(N^2).
$$

The arc volume and the Weyl normalization contribute only

$$
\log\frac{(2N^{-3})^N}{N!(2\pi)^N}=-O(N\log N).
$$

Integrating over this region proves $\log J_N\ge N^2E-o(N^2)$, hence (3).

## Disk threshold

For completeness, for $0\le Q,U\le1$ the exact first-mode disk minimum is

$$
\min_{|q|\le Q,\,|u|\le U}\operatorname{Re}[(1-q)(1-u)]
=\begin{cases}
(1-Q)(1-U),&Q+U\le1,\\[1mm]
(1-Q^2-U^2)/2,&Q+U\ge1.
\end{cases}
\tag{7}
$$

For fixed $q$, minimizing over $u$ gives $1-\operatorname{Re}q-U|1-q|$. The minimum can be taken on $|q|=Q$ by separate harmonic minimization. With $x=1-\operatorname{Re}q$, minimize $x-U\sqrt{2x-1+Q^2}$ on $[1-Q,1+Q]$; its stationary point has $|1-q|=U$, which gives (7).

Thus nonnegative stiffness for every mode throughout the two disks holds exactly when $Q^2+U^2\le1$: necessity follows from $m=1$, and sufficiency from $Q^{2m}+U^{2m}\le Q^2+U^2$. For a translation-invariant quadratic action, positivity on all probability densities requires every mode stiffness to be nonnegative, since a small cosine perturbation isolates any chosen mode. This criterion concerns the real action and does not assert an optimal domain for the signed integral.

## Scope

For $h=e^{-CT}$ and $z=T$, every $C>1$ satisfies the natural source condition for sufficiently small $T$, and

$$
E=\frac{-\eta^2\operatorname{Re}M_1}{(C-1)T+O(T^2)}>0.
$$

Hence increasing $C$ beyond three does not remove absolute grand-rank divergence. The obstruction already holds at $z=0$, with denominator $1-h$ in (3).

The factors $Z_A/G$ in the complete hook representation are finite, nonzero, and independent of $N$ at fixed strict fugacities in this domain; they cannot change divergence of the absolute rank variation. They can still participate in the recombined signed formula. In particular, $|I_N|\le J_N$ provides no lower bound on $|I_N|$ from (3). This note proves neither divergence of $\sum_N\xi^NI_N$ nor failure of the desired coefficient bound for the actual Ward trace. Any successful continuation must preserve cancellations within the integrals or in their formally recombined grand-rank representation.
