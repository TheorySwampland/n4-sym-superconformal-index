# A quantitative screening alternative for the scalar

## Statement

Suppose a family of scalar correlators of [#117](../input/problem.md) has the standard additional space-time properties specified below. We prove that, once the local branch data and one scalar window near dimension two are controlled, the *only* possible large physical contribution apart from a spatial constant is a free massless pole in a normalized limit. A quantitative version tests the positive screening spectrum at just one fixed Matsubara frequency. Its threshold neighborhood can shrink as an inverse power of the central charge.

Use $\beta=1$. Write $G(\tau,r)$ at Euclidean time $\tau$ and spatial radius $r$. The physical correlator on the original time axis is $g(z)=G(z,0)$. Use
$$
Z=\tau+ir,\qquad W=\tau-ir,\qquad \lambda_n=2\pi|n| .
$$
The symbol $\lambda_n$ here refers only to a Matsubara frequency, never to the Yang–Mills coupling. At fixed rank assume the following.

* There is a spatial transfer representation at real $r>0$
  $$
  G(\tau,r)-D_0
   =\frac1r\sum_{n\in\mathbb Z} e^{2\pi i n\tau}
     \int_{\lambda_n}^{\infty} e^{-mr}\,d\alpha_n(m),\qquad
  \alpha_n\ge0,\quad\alpha_{-n}=\alpha_n .
  \tag{1}
  $$
  $D_0\ge0$ is a spatial constant. It vanishes with clustering. Keep the physical KMS strip positivity from [the midpoint argument](midpoint.md). The mass threshold in (1) follows in a causal tempered theory with Matsubara identification by holomorphy of the retarded Fourier–Laplace transform in $\Im\omega>|\Im\mathbf k|$ and Stieltjes inversion of the separated spatial representation. See [Caron-Huot–Moore](https://arxiv.org/abs/2209.02641v2) and the [parallel current derivation][local]. Here it suffices to take (1) as input.
* The scalar thermal expansion
  $$
  G(\tau,r)=(ZW)^{-3}+
   \sum_{E>0,\ j\in 2\mathbb Z}
    a(E,j) Z^{(E-6+j)/2}W^{(E-6-j)/2}
  \tag{2}
  $$
  holds on the lifted unit bidisc with absolute convergence on strict compact subdomains, and agrees with the Euclidean values. $a(E,j)=a(E,-j)$ is real. The coefficient is grouped at exact dimension and angular weight. It has $E\ge2+|j|$. This is the four-dimensional primary unitarity bound for nonzero spin, together with the singlet scalar bound two of the $\mathcal N=4$ OPE under consideration. Only even symmetric traceless spin can occur. In particular $\sum_j a(E,j)=a_{E,N}$ of the question. The bidisc property follows from the ordinary norm-convergent radial sewing on a ball with a strict margin, as in [the current calculation][local]. This stronger spatial input is kept explicit.
* In the overlap $\Im Z>0,\Im W<0$ the arguments in (2) are positive and negative, respectively. Equation (1) there is holomorphic since $|\Im\tau|<\Re r$. The reversed overlap uses $r\mapsto-r$. At any real $\tau\notin\mathbb Z$ the even continuation in $r$ through zero holds uniformly in radius of analyticity on closed real subintervals avoiding the integers. This follows also by periodizing the germ (2) using exchange and KMS. No rank-uniform bound is part of these hypotheses.

Fix an arbitrarily small $0<b<1/4$ and a nonnegative integer $k$. Define
$$
\begin{aligned}
\mathcal V &=
\sup_f\left|\sum_{E>0,j}
  b^E\sin(\pi E/2)\,a(E,j) f(E,j)\right|,\\
|\partial_E^h f(E,j)|&\le(1+E+|j|)^{-k}
\qquad(0\le h\le k).
\end{aligned}
\tag{3}
$$
Use complex tests $C^k$ in $E\ge 2+|j|$ separately for each $j$. This finite-order test allows cancellation within a dense cluster. At $k=0$ the cost is the absolute phase-weighted sum. The test uses only **real** angular OPE data. Choose a smooth even $\chi$ equal to one for $|x|\le1/4$ and zero for $|x|\ge1/2$. Put
$$
A_2^\chi=\sum_E\chi(E-2)a(E,0),\qquad
\Xi=1+|A_2^\chi|+\mathcal V .
$$
For every fixed integer $n_*$ and every $0<\delta\le1$, the following estimate holds with constants depending only on these fixed choices:
$$
\boxed{\displaystyle
 |H_N^\gamma(z_b)|
 \le |\mathcal D_N|+\frac{D_{0,N}}8+
 C\big[\delta^{-960}\Xi_N+
 \alpha_{n_*,N}([\lambda_{n_*},\lambda_{n_*}+\delta])\big] .}
\tag{4}
$$
Here $\mathcal D_N$ is the *single* signed phase difference at the required radius in [strip (4)](strip.md). In particular (3) is needed only locally near the puncture. No estimate at the endpoint radius of the angular expansion is required in this proof. The finite power in (4) is intentionally coarse.

The large exponent is harmless to the existential question. A polynomial bound on $\mathcal V_N$, a lower bound $|E-2|\ge c_N^{-p}$ on visible dimensions in the support of $\chi(E-2)$, and a screening gap of at least $c_N^{-q}$ above threshold for just **one** fixed mode imply a polynomial bound on the physical term under clustering. Indeed the scalar window can be bounded using (3) with $b^{-E}\chi(E-2)/\sin(\pi E/2)$ smoothly cut off at half the lower gap. The first $k$ derivatives cost only a power of the inverse gap. Use $\delta=c_N^{-q}/2$ in (4). A bound on $\mathcal D_N$ would then settle the question. The gaps can instead be replaced by the corresponding weight bounds in (4). These rank estimates have not been proved for the SYM sequence.

## Controlling the scale by a spatial test

Subtract $D_0$ from $G$ throughout the proof. The subtraction is a regular $E=6$ term in (2), with zero phase. On the spatial axis the positive measure is
$$
 G(0,r)=\int_0^\infty e^{-x r}w(x)\,dx,\qquad
 w(x)=\sum_n\alpha_n([\lambda_n,x]).
$$
Use zero for empty intervals. The density $w$ is nonnegative and nondecreasing. Use the real even test $a$ of [midpoint (4)](midpoint.md), taking **ten** convolutions instead of six, each supported on $[0,d/10]$ before autocorrelation. Its support radius $d$ will be a sufficiently small fixed number. Then $\widehat a(x)\asymp_d(1+x^2)^{-10}$. Define
$$
\mathcal B_s=\int_0^\infty x\widehat a(x) w(x)\,dx,\qquad D=1+\mathcal B_s .
$$
Finiteness at fixed rank follows from $G(0,r)\sim r^{-6}$ and positivity. This is the commutator test in spatial quantization. Equivalently it is the boundary pairing
$$
\mathcal B_s=\lim_{s\downarrow0}\frac1{2i}\int a'(t)
 [G(0,s+it)-G(0,s-it)]\,dt .
\tag{5}
$$
Monotonicity controls the mass below one by that between one and two. For $0<r<1$ the high-frequency part of $G(0,r)$ is bounded by $C D r^{-19}$ by comparison of weights. Thus (1) gives
$$
 |G(\tau,r)|\le C D (\Re r-|\Im\tau|)^{-19}
 \quad(0<\Re r-|\Im\tau|<1,\quad\Re r>0).
\tag{6}
$$
At real $\tau$ in a closed subinterval of $(0,1)$ the bound extends to $|r|<r_1$ for a small fixed $r_1$ as $C D$. Use the even holomorphic disk in $r$, the two signs of (6), and multiply on a circle of radius $2r_1$ by $(1+r^2/(4r_1^2))^{19}$ to cancel the two exceptional directions. In particular $|g(1/2)-D_0|\le C D$ in the original notation. Physical positivity at $\Re z=1/2$ bounds $|g(-z_b)-D_0|$ by the same estimate, since the subtracted constant is the spatial atom at zero momentum there. Alternatively the unsubtracted bound $|g(-z_b)|\le g(1/2)\le D_0+CD$ suffices. It remains to control $D$.

In the rest of the proof divide the subtracted correlator and all its measures by $D$, using $G_*$ and $\alpha_{n,*}$ for the rescaled data. Set $\epsilon=\Xi/D$. The case $\epsilon\ge1$ needs no further work.

## The local meromorphic part

There is a radius $b_1>0$ and a holomorphic $P(\tau,r)$ in $|\tau|,|r|<b_1$, even separately in both variables, such that
$$
 G_*(\tau,r)=\frac{P(\tau,r)}{(\tau^2+r^2)^2}+\mathcal E(\tau,r),
 \qquad
 P(0,0)=0,\quad \sup |P|\le C,\quad
 |\mathcal E|\le C\epsilon\min(|Z|,|W|)^{-8}.
\tag{7}
$$
The error estimate is on the lifts with arguments of magnitude at most $2\pi$. All constants are independent of the rank. We provide details because a bound merely on the real Euclidean section would not suffice to control the frequency moments below.

In (2) replace each radial power $\rho^E$ by $\sum_{l\ge2,\ l\ {\rm even}}\chi(E-l)\rho^l$, where $\rho^2=ZW$ with the indicated logs. Preserve the angular weight $(Z/W)^{j/2}$ and the factor $(ZW)^{-3}$. The allowed rounded terms have $l\ge2+|j|$, so multiplication by $(ZW)^2$ turns them into ordinary Taylor monomials. Remove the $l=2$ term into the error. The remainder in the replacement is a test in (3) after division by $b^E\sin(\pi E/2)$. At an even $l$ the quotient extends smoothly by the integral of the derivative of the exponential in $E$. For $|Z|,|W|\le b/2$, writing $s=\min(|Z|,|W|)$, its first $k$ derivatives are bounded by
$$
 C_k 2^{-E} s^{-6-1/2}(1+|\log s|)^{k+1}.
$$
Indeed the unrounded powers before $(ZW)^{-3}$ have nonnegative exponents summing to $E$, and the shift has size at most $1/2$. The log and fixed polynomial costs fit inside $C s^{-8}$. Together with the identity and removed window this proves the error assertion. The resulting Taylor sum $P$ exists individually at each rank by the convergence hypothesis. This smooth rounding uses the idea in the [signed current calculation][signed].

For a uniform bound use the opposite wedges as in [the real-edge argument][edge], here including the origin after clearing the poles. Fix $W=tZ$ with $-2\le t\le-1$ and a circle $|Z|=b/5$. Its nonreal points use the two opposite lifts. By (6) the normalized $G_*$ costs at most $C|\Im Z|^{-19}$. The error in (7) is bounded there. Multiplication of $P$ by $(1-25Z^2/b^2)^{19}$ therefore bounds it on the whole circle. On half the disk $P$ itself is uniformly bounded. The degree-$l$ coefficient along this line is a polynomial of degree at most $l$ in $t$, bounded by $C(10/b)^l$ on $[-2,-1]$. Ordinary interpolation at $l+1$ equal-spaced nodes bounds its coefficients by $C(C_1/b)^l$ with absolute $C_1$. In fact the sum of the coefficient norms of the Lagrange basis is at most $3^l l^l 2^l/l!$. The two-variable Taylor series is thus uniformly bounded on a smaller fixed bidisc. Decrease $b_1$ to convert to $\tau,r$. This proves (7). The radius $b_1$ is independent of $d$, so choose $d<b_1/10$ in (5).

### A boundary estimate

If a holomorphic error on $0<\Re r<r_2,\ |\Im r|<r_2$ is bounded by $C\epsilon(\Re r)^{-8}$, then against a time test of scale $h<r_2/4$ of the form $h^{-1}\eta(t/h)$ supported on $[-h,h]$ its boundary pairing costs at most $C_\eta\epsilon h^{-8}$. Against $2j$ derivatives of the test there is an additional $h^{-2j}$. To verify this, rescale to $h=1$ and take nine holomorphic primitives on the half-rectangle, with constants fixed at real part one. Integrating toward the boundary first produces an inverse seventh power, eventually a logarithm, and finally a bounded primitive continuous to the boundary. Integrate the test by parts nine times. The same proof applies to fixed sufficiently differentiable compact tests such as $a'$.

On the spatial axis the principal part in (7) is $p/r^2$ plus an even holomorphic function, where $p=[r^2]P(0,r)$. In (5) that regular part vanishes by evenness, and $r^{-2}$ has Laplace density $x$. The boundary estimate gives
$$
 1-1/D=p\int_0^\infty x^2\widehat a(x)\,dx+O(\epsilon).
\tag{8}
$$
Consequently $p$ has a positive lower bound whenever $\epsilon$ is sufficiently small. This also prevents loss of all information in normalization.

## A residue formula with a uniform error

Write the analytic division of $P$ near zero as
$$
 P(\tau,r)=K(r)+(\tau^2+r^2)F(r)+(\tau^2+r^2)^2 U(\tau,r).
$$
Here $K(r)=P(ir,r)$, $F$ is the derivative in the variable $\tau^2$ there, $K(0)=0$ and $U$ is regular. These functions are even and uniformly bounded on smaller fixed neighborhoods, by (7) and Taylor's formula. Put
$$
 B(r)=\frac{\pi K(r)}{2r^2},\qquad
 A(r)=\pi F(r)+B(r),\qquad
 A(0)+B(0)=\pi p .
\tag{9}
$$
For $\lambda=\lambda_n$ and $r$ in a fixed small right half-disk one has
$$
\begin{aligned}
 L_n(r)&=\int e^{-mr}\,d\alpha_{n,*}(m)\\
       &=[A(r)+\lambda r B(r)]e^{-\lambda r}+h_n(r)+\Theta_n(r),\\
 h_n(-r)&=-h_n(r),\qquad
 |\Theta_n(r)|\le C\epsilon(\Re r)^{-8}.
\end{aligned}
\tag{10}
$$
Here $h_n$ extends holomorphically through the whole small disk. Constants and radii are independent of $n$.

Indeed for real $r>0$ multiply the $n$th Fourier coefficient of $G_*$ on $[-1/2,1/2]$ by $r$. On $|\tau|<b_1/2$ use (7), observing that $\min(|Z|,|W|)\ge\Re r$ for real $\tau$. The error is $\Theta_n$. Complete the two principal integrals to the whole real line with their continuous frequency $\lambda$. Their Fourier transforms are $\pi e^{-\lambda r}/r$ and $\pi(1+\lambda r)e^{-\lambda r}/(2r^3)$ before multiplication by $r$ and by their respective analytic factors. The added tails, the regular $U$ contribution and the original integral away from zero are even holomorphic functions of $r$ before the factor $r$, by uniform separation and the circle estimate following (6). They give $h_n$. This proves (10) first for real $r$ and then by uniqueness. The $\tau$ contours in the finite pieces have never left the real axis.

## Four positive moments at two frequencies

Take a real smooth even test $\psi$ supported on $[-1,1]$ with $\widehat\psi(0)=1$ and $0\le\widehat\psi\le1$. A normalized autocorrelation of a nonnegative bump works. For $0<h\ll1$ use the moments
$$
 M_j(n)=\int (m^2-\lambda^2)^j\widehat\psi(hm)\,d\alpha_{n,*}(m),
 \qquad 0\le j\le4 .
$$
These are finite moments by (6) and positivity. The measured variable $m^2-\lambda^2$ is nonnegative by (1). In the range $h(1+\lambda)\le1$, equation (10) gives
$$
\begin{aligned}
 M_j(n)&=P_j(\lambda)+
 O\left(h^2(1+\lambda)^{2j+2}+\epsilon h^{-8-2j}\right),\\
 P_j(\lambda)&=\left.
 (\partial_r^2-2\lambda\partial_r)^j[A(r)+\lambda r B(r)]
 \right|_{r=0}.
\end{aligned}
\tag{11}
$$
In fact apply $(\partial_r^2-\lambda^2)^j$ to the Laplace transform and average its boundary value against $h^{-1}\psi(t/h)$ at $r=it$. The odd term integrates to zero. Transfer derivatives of the error to the test and use the boundary estimate, absorbing powers of $h\lambda$. For the explicit exponential, the zeroth-order value is $P_j$ by conjugation, the first-order term averages to zero and on the imaginary segment two extra derivatives cost $C(1+\lambda)^{2j+2}$ in total. This proves (11) without assuming finite unsmeared moments of the individual modes.

Let $Q$ be a large positive integer and suppose $\epsilon\le Q^{-160}$. Take $h=Q^{-8}$ at every mode. Throughout $0\le |n|\le Q$ the error in (11) is $O(Q^{-6})$. Denote the derivatives at zero by $A_i=A^{(i)}(0)$ and $B_i=B^{(i)}(0)$. The following powers are important:
$$
\begin{aligned}
 P_0 &= A_0,\\
 P_1 &= A_2-2\lambda^2 B_0,\\
 P_2 &= A_4+(4A_2-12 B_2)\lambda^2,\\
 P_3 &=-24 B_2\lambda^4+O((1+\lambda)^2),\\
 P_4 &= O((1+\lambda)^4).
\end{aligned}
\tag{12}
$$
The notation $A_i$ in (12) refers solely to derivatives, not to low OPE windows. These formulas follow by expanding the binomial in (11) and using evenness. All fixed derivatives are bounded uniformly.

* At $n=Q$, Cauchy–Schwarz gives $M_1^2\le M_0 M_2$, hence $|B_0|\le C/Q$. Hölder gives $M_3\le M_0^{1/4} M_4^{3/4}$, hence $|B_2|\le C/Q$.
* At $n=\lfloor\sqrt Q\rfloor$ one now has $M_1=O(1)$. Interpolation on the **nonnegative** variable yields $M_2\le M_1^{2/3}M_4^{1/3}=O(Q^{2/3})$. Thus $|A_2|\le C Q^{-1/3}$.
* At any fixed $n_*$, (8)–(12) imply $M_0\ge c>0$ and $0\le M_1\le C_{n_*} Q^{-1/3}$. The constants hold for $Q$ sufficiently large independently of rank.

On $m>\lambda_{n_*}+\delta$ the variable $m^2-\lambda_{n_*}^2$ is at least $\delta^2$. Thus
$$
 c\le\alpha_{n_*,*}([\lambda_{n_*},\lambda_{n_*}+\delta])
           + C_{n_*}\delta^{-2}Q^{-1/3}.
$$
Choose $Q=\lceil C_2\delta^{-6}\rceil$ with $C_2$ sufficiently large. If $\epsilon\le Q^{-160}$, the threshold mass is at least $cD/2$ before normalization. Otherwise $D< Q^{160}\Xi\le C\delta^{-960}\Xi$. This proves (4).

## Rigidity in a large-amplitude limit

For any sequence with $\epsilon=\Xi/D\longrightarrow0$ the normalized spatial measures actually satisfy
$$
 \alpha_{n,*}\ \longrightarrow\ A_*\delta_{\lambda_n}
 \quad\text{vaguely at every fixed }n,\qquad
 A_*=\frac{\pi}{\int_0^\infty x^2\widehat a(x)\,dx}>0 .
\tag{13}
$$
To see this, take $Q\to\infty$ with $\epsilon\le Q^{-160}$. The filtered masses $M_0$ converge to $A_*$ by (8), (9), (11) and $B_0\to0$. The filtered measure concentrates at threshold since $M_1\to0$. On each compact mass interval its filter converges uniformly to one. This proves (13).

For each fixed positive $r$ the contribution of masses above $L$ is uniformly at most $C_r e^{-Lr/2}$ by the positive bound at $r/2$. The Matsubara support bound leaves only finitely many modes below $L$. Thus at real positive spatial separation
$$
 G_*(\tau,r)\ \longrightarrow\
 \frac{A_*}{r}\sum_n e^{2\pi i n\tau-\lambda_n r}
 =\frac{A_*}{\pi}\sum_{k\in\mathbb Z}\frac1{(\tau+k)^2+r^2}.
$$
The circle argument after (6) gives the same limit at zero space for real $0<\tau<1$, by normality and uniqueness. Physical strip positivity gives the extension to compact parts of the strip, so in particular
$$
 \frac{g(-z_b)-D_0}{D}\ \longrightarrow\
 \frac{\pi A_*}{\cosh^2(\pi/2)} .
\tag{14}
$$
In this paragraph $g$ again includes the static term. In applying normality one can use the positive subtracted measure since $D_0$ is the atom at spatial momentum zero for the midpoint, determined by the spatial limit in (1). Equivalently at real time separation the same atom is independent of that separation by (1), and its temporal measure is static by positivity of the second derivative. Equation (14) is strictly positive and real. Thus if the phase difference also costs $o(D)$, a large contribution of this type cannot cancel against the nonnegative spatial constant at the selected point.

The data hypotheses alone allow adding an arbitrary positive multiple of this massless image covariance. Its changed local powers begin at $E=4$ and are all exactly even. It explains the need for a threshold test in (4) without a separate low-window estimate. The normalized limit is not asserted to occur in SYM.

[local]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/c26907f559bce93f2b1299706534fd0de1b2d2f0/research/n4-bounce-116-astra-20261211/work/local.md
[signed]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/13c9b7c616c32827023d772886dd912975974eb5/research/n4-bounce-116-astra-20261211/work/signed.md
[edge]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/d119386d95d170de8f9c94a75fd938b7bfd47689/research/n4-bounce-116-astra-20261211/work/branch.md
