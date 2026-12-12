# Sharpness of the cutoff scale for thermal two-point data

In the class of conserved thermal two-point data studied in [the example](escape.md), the power $2/(1+\alpha)$ in [the finite-window theorem](cutoff.md#scale-of-the-cutoff) is sharp for $\alpha\ge1$. Even a bound of the form
$$
 \log^+\sum_{\Delta,m}r^\Delta|c_N(\Delta,m)|
       \le C(1+N^2r^\alpha)
 \quad(0<r<r_0)
 \tag{1}
$$
and **exact agreement with the free current** below $\lfloor N^{2/(1+\alpha)}\rfloor$ do not suffice. The example also permits a coarse bound at $2d_N$ with $d_N U_N$ a fixed positive constant. In particular the infinite growth condition on this product has content. This says nothing about optimality in SYM itself.

We change the flat radial factor in [the construction](escape.md#profile-in-the-right-half-plane). Write $D=\lfloor N^{2/(1+\alpha)}\rfloor$ for the cutoff in this note. Use the approximants indexed by $D$ there, and replace $u_D$ by
$$
 \widetilde u_D(r)=u_D(r) U_D(r),\qquad
 U_D(r)=[1-a(r)\Phi(D r)]^D .
 \tag{2}
$$
The limiting substitute for $u(r)$ is $\widetilde u(r)=u(r)\exp[-a(r)/r]$. We construct $\Phi$ so that $U_D$ is entire with a zero of order at least $D$ at zero, grows at most exponentially on a scale $D^2$ on the left, and is uniformly bounded on the right.

## An entire factor

Choose $\Phi(z)=\int_0^\infty p(t)e^{-zt}dt$ with $p$ smooth and compactly supported on $[0,\infty)$, equal to $e^{-t}$ near zero and with integral one. One can arrange
$$
 |1-\Phi(z)|\le1,\qquad
 |\Phi^{(j)}(z)|\le C_j(1+|z|)^{-j-1}\quad(\Re z\ge0).
 \tag{3}
$$
Indeed truncate $e^{-t}$ smoothly far to the right and restore the missing integral with a fixed bump supported in $(1,2)$. The $L^1$ errors with any fixed list of derivatives can be made arbitrarily small. Two integrations by parts make the transform error from $1/(1+z)$ at most $\epsilon(1+|z|)^{-2}$ for arbitrarily small fixed $\epsilon$, since the difference of densities vanishes near zero. Now
$$
 1-\left|\frac z{1+z}\right|^2
  =\frac{1+2\Re z}{|1+z|^2}\ge(1+|z|)^{-2}.
$$
This proves the first bound, and ordinary integration by parts proves the other bounds. The transform error decreases faster than any inverse power at infinity.

The fixed function $a$ of the earlier construction satisfies $a(0)=1$ and $|1-a(r)|\le C\min(1,|r|)$ on the right half-plane. Thus $|1-a(r)\Phi(D r)|\le1+C/D$ there, and the powers in (2) are bounded. For $0<|r|\le1$ each fixed derivative $U_D^{(j)}$ is bounded by $C_j |r|^{-2j}$. In fact a derivative of order $l\ge1$ of $a(r)\Phi(D r)$ costs at most $C_l D^{-1}|r|^{-l-1}$ by (3), and the factors $D$ in differentiating the power cancel these inverse powers. For $|r|\ge1$ the difference $U_D-1$ and its derivatives are rapidly decreasing uniformly by the rapid bounds for $a$ and (3).

On the closed right half-plane away from zero, $U_D\to\exp[-a(r)/r]$ with all fixed derivatives locally uniformly. The flatness bounds on $u_D$ at zero through arbitrarily high fixed orders absorb the derivative costs there. The limiting factor has bounded modulus near zero on the right since $\Re(a(r)/r)\ge-C$. Hence the product $\widetilde u_D$ satisfies the same uniform boundary estimates and convergence needed for both spectral comparisons and the strip limit of [the example](escape.md#bounds-in-both-spectral-representations). This variant only needs convergence, without a faster-than-any-power rate. At the prescribed singular point the limiting extra factor is analytic and nonzero. The argument for [the singular term](escape.md#local-singular-term) therefore works verbatim with $\widetilde u$ replacing $u$ in $g(0,0)$ and with the amplitudes chosen accordingly.

## Uniform growth at small radius

The change starts strictly above dimension $D$ by the zero in (2) and the half-integer factor in (3) of [the example](escape.md#profile-in-the-right-half-plane). On a complex radial disc $|\rho|\le s$ at any real Euclidean direction, with $s$ sufficiently small, all nonzero images in (4) there stay in the right half-plane, uniformly separated from zero. The product over them is uniformly bounded. For the zero image and $s\le c_0/D$ with $c_0$ small, Taylor's formula gives
$$
 |1-a(\rho)\Phi(D\rho)|\le C D s\le1.
$$
For $c_0/D\le s$ up to the fixed small upper radius the compact support of $p$ gives
$$
 \log^+\sup_{|\rho|\le s}|U_D(\rho)|
 \le C D+C D^2 s\le C_{\alpha,c_0}D^{1+\alpha}s^\alpha .
$$
The last inequality uses $\alpha\ge1$. Apart from its explicit $\rho^{1/2}$ factor, $u_D$ contributes at most $C e^{2Ds}$ and the same bound holds for $v_D$. Consequently after removing the half power, the entire scalar perturbation on this radial disc is bounded by
$$
 C\exp(C_\alpha D^{1+\alpha}s^\alpha).
$$
These estimates are uniform over real unit directions.

For clarity on the derivative count, at radial order $\ell+1/2$ the angular polynomial has degree at most $\ell$ before applying the eight derivatives for the tensor and its curl trace. A Cartesian derivative of a homogeneous term consists of one inverse power of $\rho$ times a radial-degree factor or an angular derivative, with bounded coordinate multipliers. Angular derivatives along rotations cost only a polynomial in $\ell+1$ by restricting to great circles and differentiating finite trigonometric sums. Repeating eight times therefore costs a fixed polynomial, increases angular degree by at most eight, and the lost radial power is precisely restored by stripping the curl prefactor $\rho^{-8}$. Bound the undifferentiated coefficient by Cauchy's estimate on $s=2r$. Summing at $r$ costs a convergent $\sum_\ell(1+\ell)^p2^{-\ell}$, including the number of angular weights. This proves (1), since $D^{1+\alpha}\le N^2$ and the free reference contributes a bounded absolute sum at small radii.

With $U_N=D$ in [the finite-window test](cutoff.md#the-two-tests), the low distributions reduce to those of the free reference with a cutoff, uniformly bounded for fixed weights strictly below one. Taking $d_N=c/D$ for sufficiently small fixed $c>0$, (1) gives its coarse bound with any preassigned positive $\theta$ at all sufficiently large $N$. But $d_N U_N=c$ does not tend to infinity. The limiting integrated function has the singularity (1) of [the example](escape.md#statement-and-limits-of-the-result). One can start the changes at any fixed multiple of $N^{2/(1+\alpha)}$ by changing the constant in (1).

In real Euclidean short-distance variables the extra factor behaves like $\exp(-1/r+O(1))$. This is the scale which a tangent-circle argument can attenuate by a fixed factor at a fixed radius, without forcing the discrepancy there to vanish.
