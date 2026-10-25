# Positive-mass contour for the regularized Chern–Simons density

Date: 2026-10-25. The complex density in [the regularized action theorem](finite-beta-cs-regularized-descent-43.md) has a unique positive-mass contour in an explicit rectangle. Its imaginary coordinate is strictly increasing, so it avoids every nonzero integer pair divisor. It carries the same complete physical action as the straight-support density. Symmetric midpoint quantiles give trace-zero configurations at every integer rank, with a uniform action quadrature estimate.

This supplies the positive-mass realization missing from that theorem. The contour is open between its two soft endpoints; no original gauge integration cycle, full physical critical point, or contributing thimble is asserted. The new derivation awaits separate independent review.

## Rectangle

Retain
\begin{equation}
0<d\le\frac1{20},\qquad
t=d-2\pi i,\qquad
\kappa=\frac{d}{2\pi},\qquad
\eta=\frac1\pi\operatorname{arcosh}(e^{d/2}),\qquad
a=1+i\eta.
\tag{1}
\end{equation}
The differential of the positive-half measure from batch 43 is
\begin{equation}
\rho_d(r)\,dr=-\frac{2i}{t}\Theta_d(r)\,dr,\qquad
\Theta_d(r)=\arccos\left(-e^{-d/2}\cos\pi r\right).
\tag{2}
\end{equation}
On the rectangle
\begin{equation}
\mathcal R_d=\{r=x+iy:0\le x\le1,\ 0\le y\le\eta\},
\tag{3}
\end{equation}
the argument $z=-e^{-d/2}\cos\pi r$ satisfies
\begin{equation}
\Im z=e^{-d/2}\sin(\pi x)\sinh(\pi y)\ge0,\qquad
|z|^2=e^{-d}\left(\cos^2\pi x+\sinh^2\pi y\right)\le1.
\tag{4}
\end{equation}
Take the principal inverse cosine, continued from the rectangle interior to its boundary, and write
\begin{equation}
\Theta_d(r)=\theta-iv,\qquad 0\le\theta\le\pi,\quad v\ge0.
\tag{5}
\end{equation}
Since $|\cos(\theta-iv)|^2=\cos^2\theta+\sinh^2v$, equation (4) gives
\begin{equation}
\sinh v\le\sin\theta,\qquad 0\le v\le\theta.
\tag{6}
\end{equation}
Thus
\begin{equation}
\rho_d(r)=
\frac{\theta-\kappa v-i(v+\kappa\theta)}{\pi(1+\kappa^2)},
\qquad
\Re\rho_d>0,\quad\Im\rho_d<0
\tag{7}
\end{equation}
everywhere in the rectangle except the outer corner $a$, where the density vanishes.

The inverse-cosine branch points on the rectangle are its two top corners $i\eta$ and $a$. At the first, $\Theta_d=\pi$ and the density remains nonzero. At the second it vanishes as a square root. The density is holomorphic in the interior and near the bottom side, and continuous on the closed rectangle.

Let $F_d$ be its primitive with $F_d(0)=0$. Normalization and evenness of the batch-43 density give
\begin{equation}
F_d(a)=\frac12.
\tag{8}
\end{equation}
The original straight segment from $0$ to $a$ lies in the rectangle, so (8) is the endpoint value of this same primitive and sheet.

## Unique mass graph

Put $\varphi(x,y)=\Im F_d(x+iy)$. Along the bottom, $\Theta_d(x)$ is real and positive, hence
\begin{equation}
\varphi(x,0)=-\kappa\Re F_d(x)<0\qquad(0<x\le1).
\tag{9}
\end{equation}
Along the top, equations (7) and (8) give
\begin{equation}
\varphi(x,\eta)
=-\int_x^1\Im\rho_d(s+i\eta)\,ds>0\qquad(0\le x<1).
\tag{10}
\end{equation}
Also $\partial_y\varphi=\Re\rho_d>0$ except at the outer corner. Therefore each $0<x<1$ has exactly one $y=y_d(x)\in(0,\eta)$ with $\varphi(x,y)=0$. The implicit-function theorem makes the graph analytic in its open interval; continuity and the vertical boundary signs give
\begin{equation}
y_d(0)=0,\qquad y_d(1)=\eta.
\tag{11}
\end{equation}
Its slope is
\begin{equation}
\boxed{\quad
y_d'(x)=\frac{v+\kappa\theta}{\theta-\kappa v},
\qquad
\kappa\le y_d'(x)\le\frac{1+\kappa}{1-\kappa}<2.
\quad}
\tag{12}
\end{equation}
The inequalities use (6). In particular its initial slope is exactly $\kappa$ and its imaginary coordinate is strictly increasing.

Extend $y_d$ oddly to $[-1,1]$ and define
\begin{equation}
\Gamma_d=\{r_d(x)=x+iy_d(x):-1\le x\le1\}.
\tag{13}
\end{equation}
The density differential extends evenly across zero and onto the reflected rectangle, so its primitive extends oddly. On the graph,
\begin{equation}
\frac{dF_d(r_d(x))}{dx}
=\frac{|\rho_d(r_d(x))|^2}{\Re\rho_d(r_d(x))}
=:w_d(x)>0.
\tag{14}
\end{equation}
Thus $F_d$ maps $\Gamma_d$ bijectively and in order onto $[-1/2,1/2]$. The resulting measure is positive, has total mass one, and has zero first moment by odd reflection. It is a positive measure on a complex contour, not the modulus of the complex straight-support measure.

Its density in the horizontal coordinate obeys the uniform bound
\begin{equation}
\boxed{\quad
w_d(x)=\frac{\theta^2+v^2}{\pi(\theta-\kappa v)}
\le\frac{2}{1-\kappa}<3.
\quad}
\tag{15}
\end{equation}
The outer endpoint density is zero; it is strictly positive in the interior.

## Pair divisor and transport

For $x>x'$, equation (12) gives
\begin{equation}
\Im(r_d(x)-r_d(x'))\ge\kappa(x-x')>0.
\tag{16}
\end{equation}
Consequently
\begin{equation}
\boxed{\quad
|\sin\pi(r_d(x)-r_d(x'))|
\ge\sinh(\pi\kappa|x-x'|)
\ge\frac d2|x-x'|.
\quad}
\tag{17}
\end{equation}
No two distinct points differ by a nonzero real integer. The protected internal seam has a lower bound of order $d$, whereas the straight segment has slope of order $\sqrt d$. These scales should not be interchanged in a rank-dependent construction.

An explicit common homotopy from the straight segment is
\begin{equation}
r_{d,s}(x)=x+i[(1-s)\eta x+s y_d(x)],\qquad 0\le s\le1.
\tag{18}
\end{equation}
Endpoints and oddness are fixed. Since $\eta>\kappa$ on (1), every interpolating graph has slope at least $\kappa$ and less than $2$. The pair bound (17) holds throughout the homotopy. The positive and negative halves stay in their respective rectangles, with no intervening density branch point.

Every pair difference has imaginary part of modulus at most $2\eta$. Its periodic exponential therefore lies between $e^{-4\pi\eta}$ and $e^{4\pi\eta}$, within the normally convergent annulus of the complete physical modular source. The affine pair identity then gives no additional zero or pole in this region beyond the protected sine factors.

Holomorphic transport preserves all moments of the density differential and the complete pair action. The positive-contact logarithm is continued along (18), retaining the integer seam. At the diagonal, remove a thin strip first: the density is bounded and the only singularity is logarithmic, so the discarded integral and its boundary flux tend to zero. Away from that strip, (17) gives the required single-valued holomorphic continuation of the simultaneous product-contour homotopy.

The exact moment identities, shifted-bare force equation, and full action formula of [batch 43](finite-beta-cs-regularized-descent-43.md) therefore hold on $\Gamma_d$. In particular
\begin{equation}
\boxed{\quad
\Re\left(\mathcal E_\delta[\Gamma_d]-S_\delta\right)
<-\frac{d^2}{40},
\qquad 0\le\delta\le\beta/4.
\quad}
\tag{19}
\end{equation}
The action in (19) has the physical Gaussian coefficient one and retains every physical source mode. The measure is stationary only for the shifted bare coefficient $(-2\pi i)/t$.

## Soft endpoint

Set
\begin{equation}
h_d=\pi\sqrt{1-e^{-d}},\qquad
K_d=-\frac{2i}{t}\sqrt{-2i h_d},\qquad
\alpha_d=\arctan\kappa.
\tag{20}
\end{equation}
Choose the square root with argument $-\pi/4$, so $\arg K_d=-\pi/4-\alpha_d$. Expansion of the inverse cosine gives
\begin{equation}
\rho_d(r)=K_d(a-r)^{1/2}[1+O_d(a-r)],
\qquad
\frac12-F_d(r)=\frac23K_d(a-r)^{3/2}[1+O_d(a-r)].
\tag{21}
\end{equation}
The second expression is positive real on the mass contour. Hence
\begin{equation}
\arg(a-r)\longrightarrow\frac\pi6+\frac23\alpha_d.
\tag{22}
\end{equation}
In cumulative mass the endpoint is a $2/3$-power branch, whose coefficient scales as $d^{-1/6}$ for small $d$. Endpoint and bulk quantile spacings need not have the same order.

## Interior seam

The graph is much closer to the real line in the interior than its endpoint height suggests. Integrating the Cauchy–Riemann equation vertically gives the exact graph identity
\begin{equation}
\int_0^{y_d(x)}\Re\rho_d(x+iv)\,dv
=\kappa\Re F_d(x).
\tag{22a}
\end{equation}
On every fixed interval $0\le x\le1-\epsilon$, the integrand tends uniformly to $1-x$ and $\Re F_d(x)\to x-x^2/2$. Divide (22a) by $\kappa$ to obtain
\begin{equation}
\boxed{\quad
\frac{y_d(x)}d\longrightarrow
\frac{x(2-x)}{4\pi(1-x)}
\quad}
\tag{22b}
\end{equation}
uniformly on that interval. At $x=0$ the formula is interpreted by continuity. Uniform convergence follows also directly from the uniform continuity of the principal inverse cosine on the closed upper unit disk; the denominator is bounded below away from the outer endpoint.

For an internal pair with horizontal separation one, odd reflection consequently gives
\begin{equation}
\frac{\Im[r_d(x)-r_d(x-1)]}{d}
\longrightarrow
\frac1{4\pi}\left(\frac1{x(1-x)}-1\right),
\qquad 0<x<1,
\tag{22c}
\end{equation}
uniformly on compact subintervals. Its minimum limiting coefficient is $3/(4\pi)$ at $x=1/2$. Thus the interior folded separation is of order $d$, while the endpoint displacement is of order $\sqrt d$. The new quantile construction must retain both scales; replacing the interior separation by the endpoint height would give an incorrect microscopic protection estimate.

## Every integer rank

For each $N\ge2$, define the unique midpoint quantiles on $\Gamma_d$ by
\begin{equation}
F_d(r_{N,j})=\frac{j-(N+1)/2}{N},\qquad 1\le j\le N.
\tag{23}
\end{equation}
Oddness gives $r_{N,N+1-j}=-r_{N,j}$ and therefore exact trace zero at every integer rank. The density bound (15) implies
\begin{equation}
\Re(r_{N,j}-r_{N,i})\ge\frac{j-i}{3N}\qquad(j>i).
\tag{24}
\end{equation}
Together with (17),
\begin{equation}
\boxed{\quad
|\sin\pi(r_{N,j}-r_{N,i})|\ge\frac{d(j-i)}{6N}.
\quad}
\tag{25}
\end{equation}

Let $K_\delta(r)=\log W_\delta(p^r)$ denote the complete pair logarithm on the same sheet. There is a constant $C$, independent of $N,d,\delta$ in their stated ranges, such that
\begin{equation}
\boxed{\quad
\left|
\frac1{N^2}\sum_{i<j}K_\delta(r_{N,j}-r_{N,i})
-\mathcal E_\delta[\Gamma_d]
\right|
\le C\frac{\log(eN/d)}{dN}.
\quad}
\tag{26}
\end{equation}
The constant pair factor, vector, Gaussian, and full modular source are all included.

To prove this, partition cumulative mass $u\in[-1/2,1/2]$ into the $N$ midpoint cells. Let $\Delta_i$ be their horizontal widths, with $\sum_i\Delta_i=2$. The complete source and Gaussian derivatives are uniformly bounded on the strip. The sine derivative, (12), and (17) give
\begin{equation}
|\partial_xK_\delta(r_d(x)-r_d(x'))|
\le\frac{C}{d|x-x'|}.
\tag{27}
\end{equation}
Cells separated by $k\ge2$ have horizontal distance at least $(k-1)/(3N)$. Their error before multiplication by cell mass $N^{-2}$ is at most $CN(\Delta_i+\Delta_j)/(d(k-1))$. Summing widths and then the harmonic series gives $C\log(eN)/(dN)$.

For equal or neighboring cells, the continued logarithm satisfies
\begin{equation}
|K_\delta(r_d(x)-r_d(x'))|
\le C+2\log\frac{C}{d|x-x'|}.
\tag{28}
\end{equation}
By (15), $|x(u)-x(u')|\ge|u-u'|/3$. Integrating (28) over the $O(N)$ such cell pairs gives $O(\log(eN/d)/N)$. Their discrete neighboring terms obey the same bound by (25); the diagonal is omitted only on the discrete side. This proves (26), including the endpoint cells.

## Joint limit and scope

If $d_N\downarrow0$ and
\begin{equation}
\frac{N d_N^3}{\log(eN/d_N)}\longrightarrow\infty,
\tag{29}
\end{equation}
then with the original $\delta_N=\beta/N^2$, equations (19) and (26) give, for every sufficiently large integer rank,
\begin{equation}
\Re\left[
\frac1{N^2}\sum_{i<j}K_{\delta_N}(r_{N,j}-r_{N,i})
-S_{\delta_N}
\right]\le-\frac{d_N^2}{80}.
\tag{30}
\end{equation}
For example $d_N=N^{-1/4}$ satisfies (29) once it enters (1). The complex normalized pair action still converges to $S_0$: the continuum difference is $O(d_N^2|\log d_N|)$, and (26) tends to zero.

This gives explicit trace-zero positive-mass configurations with controlled complete action at every large integer rank. It does not produce a signed neighborhood integral, full physical Newton correction, closed integration chain, or noncancellation of a complementary cycle. Those remain separate obligations.

## Reproduction

[The focused program](finite-beta-cs-positive-mass-contour-44.py) solves the mass-level equation at fourteen points for two positive values of $d$. It checks the primitive's imaginary part, the explicit slope and density formulas, the endpoint mass, and all sampled reflected pair bounds. [The saved data](finite-beta-cs-positive-mass-contour-44.json) are high-precision diagnostics, not interval certificates; the proof above does not rely on numerical root finding.
