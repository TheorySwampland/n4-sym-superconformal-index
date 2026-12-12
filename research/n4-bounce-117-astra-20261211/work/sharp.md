# The five-thirds depth is sharp for local positive thermal two-point data

## Statement

The power in [the corner estimate](corner.md) cannot in general be improved by imposing four-dimensional microcausality, both positive transfer spectra and much of the free thermal OPE. The following example also works with **finite** comparison contours. It does not realize the vacuum operator algebra or the sphere Gibbs prescription of [#117](../input/problem.md), and cannot decide the proposition.

Use the [locality construction](locality.md) with the free cubic plasma $F$ as reference. Write $L=L_0(N+1)^2$ with $L_0$ a fixed sufficiently large constant. Take any integer $m=m_N$ with
$$
 m/\log L\longrightarrow\infty,\qquad m/L\longrightarrow0 .
$$
We construct normalized local two-point data with the following properties.

* Both physical spectral measures are within relative error $e^{-cL}$ of those of $F$. The new data satisfy KMS, the relativistic tube, locality and clustering, and the spatial threshold condition.
* All angular OPE terms through dimension $N$ and all integer-dimensional terms at **every** energy are identical to those of $F$. The added terms have noninteger dimensions. The continuation uses the upper lift of the problem.
* With the definitions of [the sector test](sector.md),
  $$
  \begin{aligned}
  A&=1+\log(2+M_N(49/50))\asymp L,\\
  \Omega&=\epsilon L^{5/3}m^{-2/3},\qquad
  P\le C(1+\Omega)^C,\\
  \log|H_N^\gamma(z_b)|&=m\log 2+O(\log L).
  \end{aligned}
  \tag{1}
  $$
  Both hypotheses (2) of the sector test hold at these cutoffs, with some fixed $\epsilon>0$ and an error exponent independent of $N$. The measure can be supported on the real and critical rays. The distinction from a single ray is essential.

For example $m=\lceil(\log L)^2\rceil$ disproves any general implication with cutoff power strictly below $5/3$. More precisely, $A^{5/2}\Omega^{-3/2}\asymp m$ in this example, so even the order of the logarithmic allowance is relevant.

## A peak on a corner

Put $a=3/4$, $\rho=2-a=5/4$, $\theta=\pi/8$, and define the entire functions
$$
 E_\rho(z)=\sum_{j\ge0}\frac{z^j}{\Gamma(1+\rho j)},\qquad
 J(z)=\Gamma(1+\rho)\frac{1-E_\rho(-z)}{z}.
$$
Here $J(0)=1$ and $J'(0)=-\Gamma(1+\rho)/\Gamma(1+2\rho)<0$. We use the Mittag-Leffler estimates
$$
 |J(z)|\le C e^{C |z|^{1/\rho}},\qquad
 |J(z)|+|J'(z)|\le\frac C{1+|z|}\quad (|\arg z|\le\pi a/2).
 \tag{2}
$$
The first follows directly by Stirling and applies to the derivative as well. For the second, use Hankel's reciprocal gamma contour to sum $E_\rho(\zeta)$ initially with contour circle of radius greater than $|\zeta|^{1/\rho}$. The integrand is $e^t t^{\rho-1}/(t^\rho-\zeta)$ with the usual factor $1/(2\pi i)$. For $|\zeta|\ge2$, $\zeta=-z$, take rays at either $\pm 2\pi/3$ or $\pm 3\pi/4$, choosing the pair for which $\rho$ times the angles stay a fixed angular distance from $\zeta$. Both pairs map to arguments strictly inside $(-\pi,\pi)$. Reducing the circle radius to one gives an $O(1/|\zeta|)$ integral and at most one residue $e^{\zeta^{1/\rho}}/\rho$. The latter is bounded even on the edges since $|\arg\zeta|\ge\pi\rho/2$. Differentiating the fixed contour and the residue on each angular patch gives the derivative estimate. The compact remainder is immediate. See also [the Mittag-Leffler survey](https://doi.org/10.1155/2011/298628).

Let $\lambda=L/m$, $s=z-z_b$, and take $B,D$ sufficiently large **fixed** constants specified below, rounding $D L$ up to an integer $d_L$. Set
$$
 U(z)= e^{-B L s}(1+s)^{-d_L}
       \left[2 J\left(\lambda^\rho e^{-i\theta}
                                \frac{s}{1+s}\right)\right]^m,\qquad
 U_-(z)=\overline{U(\bar z)} .
 \tag{3}
$$
The sector $\mathcal W$ of [the finite contour](sector.md) is the translate of $-\pi/4<\arg s<\pi/2$. The argument of $s/(1+s)$ lies between the argument of $s$ and zero there. Thus (2) bounds the bracket by $C/(1+\lambda^\rho\min(1,|s|))$ and its $z$ derivative by the same bound times $C\lambda^\rho$. Also $|1+s|\ge1$ and $\Re s\ge0$. For $U_-$, the distance $|z-\bar z_b|$ is bounded below on this sector by an absolute constant. Its argument in $J$ need not be in the good angle. But $|1+z-\bar z_b|\ge1+c_0$, and the first bound of (2) costs at most $e^{C L}$ after taking the power. Choose $D$ so large that $U_-$ and its derivative are $O(e^{-2L})$ on $\mathcal W$, also at $z_b$ by continuity. Any polynomial cost for differentiation, with fixed $B$, is harmless. The main values are
$$
 U(z_b)=2^m,\qquad
 U'(z_b)=2^m[-B L-d_L+m\lambda^\rho e^{-i\theta}J'(0)] .
 \tag{4}
$$
In particular the real parts of the three coefficients have the same strict sign.

## Real Laplace data with small variation

Although (3) has a complex center, $U+U_-$ is a real signed Laplace transform on the positive real axis with very small total variation. To see it put $w=(1+s)^{-1}$. Expand the bracket to power $m$ in (3) as an entire series $\sum_{j\ge0} c_j w^j$. On $|w|\le4$ it is bounded by $e^{C_1 L}$ by (2), hence $|c_j|\le e^{C_1L}4^{-j}$. For $l=d_L+j$ use the gamma integral
$$
 e^{-B L s}(1+s)^{-l}
 =\int_0^\infty e^{-z(BL+t)}
      e^{z_b(BL+t)}\frac{t^{l-1}e^{-t}}{\Gamma(l)}\,dt .
$$
Adding the conjugate gives a real measure $\eta$ supported on $M\ge BL$, with
$$
 U(z)+U_-(z)=\int e^{-Mz}\,d\eta(M),\qquad
 \int e^{M/8}\,|d\eta(M)|\le e^{-10L}.
 \tag{5}
$$
Here choose $B$ after $D$ large enough to absorb $C_1$ and the fixed constant in the last bound. The gamma identity extends (5)'s representation to $\Re z>-1/2$ and continuously to the edge, since at $-1/2$ the exponential growth in $t$ cancels only the factor from $e^{z_b(BL+t)}$, leaving the summable coefficients and gamma probabilities. The displayed small norm itself is only claimed with $1/8$.

To preserve every integer coefficient, use [the differentiated two-dimensional lift](locality.md#removing-every-integer-dimension-change). Fix e.g. $\nu=1/4$, let $W(z)=\int_0^1 6t(1-t)e^{-tz}dt$ and first put $g_*(z)=W(z)(U(z)+U_-(z))$. Thus $g_*$ is a superposition of the $g_M$ in that argument.

One can impose the additional exact zeros
$$
 g^{(j)}(0)=0,\qquad
 \sum_{n\ge1} n^{-k}g^{(j)}(n)=0\quad (0\le k,j<d=N+1)
 \tag{6}
$$
by adding a linear combination of $g_{L+i/d}$ for $0\le i<d(d+1)$ with total absolute coefficient at most $e^{-5L}$. Here are the quantitative details. Apply the system (1)–(3) of [the locality proof](locality.md#exact-cancellation-through-dimension-n) with $s=0$, base mass $L$ and the $W$ modification of its equation (6). In the scaled polynomial basis use $x=d(M-L)$. The transformation $S^{-1}A^{-1}$ on the first $d$ images removes the factors $e^{-Ln}$ and the Vandermonde mixing in $1/n$. Its remainder from $n>d$ is bounded by $e^{-L+O(d\log d)}$ on the auxiliary columns. Undoing the $W$-averages on polynomials costs $e^{O(d\log d)}$ as in that proof. The final inverse on the columns costs $\exp(C d^2+O(d\log d))$, with an absolute $C$. On the integrated right side the same transformed estimate holds **inside** the $M$-integral with bound $\exp(O(d\log d))(1+M)^d$ because $M\ge B L$, $x\ge0$, and $e^{-n(M-L)}\le1$. For the tail $n>d$ keep the additional $e^{-L}$ after $S^{-1}$. The integer powers of $d$ to degree $d$ are included in $\exp(O(d\log d))$. By (5) and $\sup_{M\ge0}(1+M)^d e^{-M/8}\le e^{O(d\log d)}$, the inverse therefore gives the asserted cost for large fixed $L_0$. All matrices are real. This also shows the correction and its first derivative are exponentially small on $\Re z\ge-1/2$. Denote the corrected function by $g$.

## The physical correlator and the selected lift

Take
$$
 G_N=F+\mathcal T_\nu[g]
$$
with precisely the superposition, periodization and radial derivative of [locality (4)](locality.md). By (5)–(6) the absolute perturbation to each measure is bounded by $e^{-c L}$ times the corresponding measure of $F$. The polynomial costs in mass of that proof are absorbed by (5). The same argument proves the tube, clustering, KMS and causality and the exact OPE matching from (6). Absolute convergence on compact radial subdisks follows from the image analyticity and the explicit central image (3). Indeed the only extra singularity of the latter factors before multiplication by the fractional power is outside the unit disk. At nonzero images the continued square roots have positive real part for $|r|<1$. For $r^2+2nr\cos\varphi+n^2$ to hit the negative real axis at nonreal $r$ would require $\Re r=-n\cos\varphi$, where the expression is $n^2-|r|^2>0$. All new powers have the same noninteger fractional part $4-2\nu$ modulo one.

At zero spatial separation the central contribution to $\mathcal T_\nu[g]$ is
$$
 -Q(z,0)^\nu g'(z)/z
    -\left.(u^{-1}\partial_u Q(z,u)^\nu)\right|_{u=0}\,g(z)
$$
with $Q$ as in that construction. Along the original lift $Q(z_b,0)^\nu$ is nonzero and $W(z_b)$ has positive real part. By (4) the derivative term dominates the undifferentiated term. All noncentral images are exponentially small at this point by their positive real parts and (5)–(6). The reference $F$ has a bounded endpoint. Thus the last line of (1) follows. This peak belongs to the specified determination, since the opposite value uses a regular physical kernel times the phase convention of the problem.

On the zero-space circle $|z|=99/100$ the analytic factor of the fractional-power perturbation after multiplication by $z^6$ is bounded by $\exp(C L)$ by (2)–(3), using $|1+z-z_b|$ bounded away from zero, and likewise for $U_-$. The usual image estimates hold there for both series. Cauchy on this circle before restoring the fractional power, and summation at $49/50$, give $A\le C L$. The matching lower bound will follow from the corner theorem.

## The finite contour test

We first give a useful representation on the sector $\mathcal W$. Use
$$
 w(z)=\frac{[e^{-i\theta}(z-z_b)]^{1/a}-1}
            {[e^{-i\theta}(z-z_b)]^{1/a}+1}.
$$
This maps $\mathcal W$ to the disk and $z_b$ to $-1$. For any nonnegative integer $j$ the function $w(z)^j$ is a complex Laplace transform supported on the two rays $0,-\pi/4$ of frequency argument, with
$$
 \int e^{(\Re\omega+\Im\omega)_+/2}\,|d\nu_j(\omega)|
       \le C(1+j)^2 .
 \tag{7}
$$
A constant term at zero is allowed. To prove this write $s=z-z_b$ and subtract $1+[(-1)^j-1](1+s)^{-2}$ from $w^j$. The remainder vanishes at zero and is $O_j(|s|^{-1/a})$ at infinity. On each straight edge its one-sided restriction in radius has $L_1$ norm $O(1+j)$ and the $L_1$ norm of its second derivative is $O((1+j)^2)$. Indeed $|w|=1$ there, and its first two derivatives are $O(r^{1/a-k})$ near zero and $O(r^{-1/a-k})$ at infinity for derivative order $k=1,2$. The subtracted rational term has the same integrability requirements. Extend the edge function by zero on the negative half-line. It is continuous, and its second derivative as a measure includes at most the jump of its first derivative at zero. Its Fourier transform therefore has $L_1$ norm $O((1+j)^2)$ by the two bounds.

Cauchy integration on the two edges now gives (7). More explicitly in coordinates $v=e^{-i\phi}s$ at an edge of angle $\phi$, the Cauchy kernel is a half-line Fourier integral with factor $e^{itv}$ for $\Im v>0$, $t>0$, or $e^{-itv}$ for $\Im v<0$. At $\phi=-\pi/4$ this gives $e^{-s t e^{-i\pi/4}}$, at $\phi=\pi/2$ it gives $e^{-s t}$. Passing from $s$ to $z$ multiplies the measure by $e^{z_b\omega}$. On each ray its modulus cancels exactly the weight in (7). The rational subtraction is a gamma integral on the positive ray. The small and large Cauchy arcs vanish by the indicated behavior. This proves the representation with a polynomial variation bound.

Return to the **full** positive-frequency part $p_N(z)$, with no static atom, and put $B_N(z)=p_N(z)$. It continues holomorphically throughout $\mathcal W$. On $\Re z>0$ use the positive integral. On $-1/2<\Re z<1/4$ use $G_N(z,0)-p_N(1-z)$, with the image determination from the overlap. In this part of the sector $|\Im z|$ can be large but the only integer on the boundary at issue is zero, and the sector does not contain it. The central $Q(z,0)$ factors are powers of $\pi/\sin(\pi z)$ and the derivative adds at most two inverse powers at zero. All these terms, away from the peak, are bounded by $C(1+|z|^{-6})$. At $z=0$ the sector coordinate $w$ has a regular analytic extension with nonzero derivative and a value of modulus one, so $1-|w|\le C|z|$ there. The nonzero images are absolutely bounded with their derivatives by (5)–(6), since $\Re(n\pm z)\ge n-1/2$. The small correction in (6) is bounded throughout, including at complex imaginary displacements. For the remainder of the sector $\Re z\ge1/4$ the positive Laplace integral is uniformly bounded. From (2)–(3) and the derivative estimate we obtain on $\mathcal W$
$$
 |B_N(z)|\le C(1-|w|)^{-6}+C(1+L)^C
      \left[\frac{C_2}{1+\lambda^\rho \min(1,|z-z_b|)}\right]^m .
 \tag{8}
$$
All constants are independent of $L,m$. The conjugate-center contribution is exponentially small on the part requiring continuation. The estimate uses the lift only where $\Re z<1/4$ and allows the sector to run into the lower half-plane at positive real part.

Write $B_N=\sum_{j\ge0} b_j w^j$. Fix $\Omega$ as in (1) with small constant $\epsilon$, and put $\eta=m/\Omega$. Since $L/m\to\infty$, $\eta\to0$. On $|w|=1-\eta$, $|z-z_b|\ge(\eta/2)^a$, and
$$
 \lambda^\rho\eta^a=\epsilon^{-a}.
$$
Choose $\epsilon$ sufficiently small that the bracket in (8) is at most $e^{-5}$. To bound the coefficients through degree $\Omega$ by a polynomial one needs to avoid amplifying the regular term by $e^{2m}$. We separate the peak before using this circle.

For each $z$ with $\Re z<1/4$ decompose the lifted expression into the two central terms built from $W(z)U(z)$ and the rest. Use a cutoff in $w$ followed by a Cauchy transform. Let $\chi(w)$ be a smooth real cutoff supported near $-1$, equal to one on a smaller neighborhood. Choose the support within $|z-z_b|<1/8$. Let $B_{\rm peak}$ denote the two central terms above on this support. There the branch of $Q^\nu$ is regular. Define on the disk
$$
 P_*(w)=\chi(w)B_{\rm peak}(z(w))-
    \frac1\pi\int_{|v|<1}
     \frac{(\partial_{\bar v}\chi)(v)B_{\rm peak}(z(v))}
          {w-v}\,d^2v .
$$
It is holomorphic by the Cauchy kernel identity. On the support of $\partial_{\bar v}\chi$, the peak is $O(e^{-cL})$ up to polynomial factors, because $|1+s|>1$ with a fixed margin there. The kernel has uniformly bounded area integral, so the correction is of that same small order throughout the disk. Now $B_N-P_*$ is holomorphic and bounded by $C(1-|w|)^{-6}$ throughout the disk, by the local remainder estimate and (8) outside the inner neighborhood. Its Taylor coefficients are $O((1+j)^6)$ by Cauchy on $|w|=1-1/(2+j)$. On $|w|=1-\eta$ the peak part is bounded by $C(1+L)^C e^{-5m}+C e^{-cL}$. Cauchy's inequality, $(1-\eta)^{-\Omega}\le e^{2m}$, and $m/\log L\to\infty$ imply
$$
 |b_j|\le C(1+j)^6\quad(0\le j\le\Omega).
$$
The same estimates show that the polynomial truncated at $\lfloor\Omega\rfloor$ has error $O(e^{-c'\Omega})$ on the fixed base disk $V$ of the sector test. Indeed $\sup_V |w|<1$ is fixed and the radius $1-\eta$ tends to one.

By (7) this polynomial admits a measure on the two rays of cost $O((1+\Omega)^9)$. Truncate it at $\Omega$ with error $O(e^{-c''\Omega})$ on $V$, by the polynomial variation and the fixed positive minimum of $\Re z,\Re(ze^{-i\pi/4})$ there.

Finally the actual positive measure on the real axis has mass $O((1+\Omega)^6)$ up to $\Omega$ and exponentially small Laplace tail on $V$, by domination by the free thermal spectrum. We have proved both requirements of the sector test. By [the upper bound (1)](corner.md) and the endpoint lower estimate, $m\lesssim A^{5/2}\Omega^{-3/2}$ since the logarithm of the cost is $O(\log L)$. This gives $A\gtrsim L$, proving (1).
