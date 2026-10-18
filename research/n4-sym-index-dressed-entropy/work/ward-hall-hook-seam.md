# Hall hook trace and periodic source obstruction

The complete hook trace on the Hall axis has an exact mixed Macdonald Gram representation and a full-fugacity expansion by Hall–Littlewood length boundaries. Neither representation is positive: the first boundary block already has an artificial pole. A separate two-current calculation rules out replacing the hook twist by an ordinary scalar thermal winding with deterministic coherent sources. This last obstruction concerns a specified representation class, not every possible determinant or auxiliary-space construction. The derivations below have not undergone independent review.

## Gram representation

Set the original tangential parameter $q=0$, take $0<|u|<1$, and put $t=u^{-1}$. Write

$$
c_m=h^m(1-(-z)^m),\qquad
\Psi_c p_\nu=\prod_{m\in\nu}c_m\,p_\nu,\qquad
Z_c=\prod_{m\geq1}(1-c_m)^{-1}.
$$

After the power-sum diagonal conjugation from modified to ordinary Hall–Littlewood functions, the Ward operator has eigenvalue

$$
\mathsf R_\xi P_\lambda(X;0,t)
=(\xi;u)_{\ell(\lambda)}P_\lambda(X;0,t).
$$

The conjugation commutes with $\Psi_c$, so it does not change its trace against $\mathsf R_\xi$. With the bilinear Macdonald form

$$
\langle p_\nu,p_\mu\rangle_{a,t}
=\delta_{\nu\mu}z_\nu\prod_{m\in\nu}\frac{1-a^m}{1-t^m},
\qquad
Q_\lambda(X;0,t)=b_\lambda(0,t)P_\lambda(X;0,t),
$$

orthogonality gives the exact identity

$$
\boxed{
\mathcal G:=\operatorname{Tr}(\Psi_c\mathsf R_\xi)
=\sum_\lambda h^{|\lambda|}(\xi;u)_{\ell(\lambda)}
b_\lambda(0,t)
\langle P_\lambda(X;0,t),P_\lambda(X;0,t)\rangle_{-z,t}.
}
\tag{1}
$$

Indeed, inserting $\Psi_c/h^{|\lambda|}$ multiplies each power-sum norm by $\prod_{m\in\nu}(1-(-z)^m)$, which changes the first Macdonald parameter from $0$ to $-z$. Equation (1) is degreewise algebraic and retains every $\xi$ coefficient and complex phase. The basis in the two arguments remains $P_\lambda(0,t)$; it does not become the orthogonal basis $P_\lambda(-z,t)$.

For real $0<u,z<1$, the new form is indefinite: its power-sum diagonal has sign $(-1)^{\ell(\nu)}$. Even the normalized spectral weights can be negative. The one-row generating identity is

$$
\sum_{d\geq0}
\langle Q_{(d)},Q_{(d)}\rangle_{-z,t}v^d
=\exp\!\left(\sum_{m\geq1}
\frac{(1-t^m)(1-(-z)^m)}m v^m\right)
=\frac{(1-tv)(1+zv)}{(1-v)(1+tzv)},
\tag{2}
$$

where the degree-zero term is $1$. Since $b_{(d)}=1-t$ for $d\geq1$, the degree-$d$ row contribution to the trace without $\mathsf R_\xi$ is

$$
h^d(1+z)\sum_{j=0}^{d-1}(-z/u)^j.
\tag{3}
$$

It is negative for even $d$ when $0<u<z<1$. Thus these Hall spectral weights cannot themselves define a positive branching measure throughout the desired parameter range. This does not imply that the recombined trace is unbounded.

## Length boundary

Let $\Pi_{\leq L}$ be the spectral projector onto $\ell(\lambda)\leq L$, and set $r_L=(\xi;u)_L$, $r_\infty=(\xi;u)_\infty$. The scalar identity $r_L-r_{L+1}=\xi u^Lr_L$ telescopes to

$$
\boxed{
\mathsf R_\xi
=r_\infty I+\sum_{L\geq0}\xi u^Lr_L\Pi_{\leq L}.
}
\tag{4}
$$

On an eigenvector of length $\ell$, the right-hand sum starts at $L=\ell$ and equals $r_\ell-r_\infty$. Consequently, for $F=\mathcal G/r_\infty$,

$$
\boxed{
F-Z_c
=\sum_{L\geq0}\frac{\xi u^L}{(\xi u^L;u)_\infty}
\operatorname{Tr}(\Psi_c\Pi_{\leq L}).
}
\tag{5}
$$

This is an identity degreewise in $h$ and as a formal series in $\xi$, with $0<|u|<1$. On degree $d$, all projectors with $L\geq d$ are the identity, so their scalar tail can be summed before any infinite degree trace. Equation (5) alone does not authorize taking absolute values and interchanging the length and degree sums.

Summing (3) gives the first nontrivial boundary block exactly:

$$
\boxed{
\operatorname{Tr}(\Psi_c\Pi_{\leq1})
=1+\frac{(1+z)h}{(1-h)(1+hz/u)}.
}
\tag{6}
$$

Its pole at $h=-u/z$ and its negative powers of $u$ are artifacts of this spectral separation. The full Ward matrix on each homogeneous degree is polynomial in $u$, as explained in [the Jing divided-power note](ward-axis-resolvent.md) after parameter exchange. Thus a useful analytic implementation of (5) must retain cancellation between different length boundaries. Equation (6) gives an explicit target for that cancellation; it does not prove an analytic singularity of $F$. The broader obstruction to estimating individual rectangular projectors is recorded in [the stable hook note](ward-hall-stable-hook-obstruction.md).

## Periodic source obstruction

In the Jing frame define

$$
\mathcal V_u(x)
=\exp\!\left(\sum_{m\geq1}\frac{p_mx^m}{m}\right)
\exp\!\left(\sum_{m\geq1}(u^m-1)x^{-m}\partial_{p_m}\right),
\qquad
\langle A\rangle_c=Z_c^{-1}\operatorname{Tr}(\Psi_cA).
$$

For one oscillator, normalized thermal trace obeys

$$
\frac{\operatorname{Tr}(c^{p\partial_p}e^{ap}e^{b\partial_p})}
{\operatorname{Tr}(c^{p\partial_p})}
=\exp\!\left(\frac{ab c}{1-c}\right).
\tag{7}
$$

Normal ordering the two currents and applying (7) mode by mode yields, for $x=x_2/x_1$,

$$
\boxed{
\frac{\langle\mathcal V_u(x_1)\mathcal V_u(x_2)\rangle_c}
{\langle\mathcal V_u(x_1)\rangle_c\langle\mathcal V_u(x_2)\rangle_c}
=\frac{1-x}{1-ux}
\exp\!\left[\sum_{m\geq1}
\frac{(u^m-1)c_m}{m(1-c_m)}(x^m+x^{-m})\right].
}
\tag{8}
$$

The identity may be read as a graded formal current identity, or on an annulus where the mode sums converge. The rational prefactor is the ordinary current contraction; the exponential is the thermal covariance contribution.

Now replace $\Psi_c$ by a scalar thermal winding $w^D$ multiplied by any deterministic product of coherent $\Gamma_+$ and $\Gamma_-$ sources, including signed or complex source alphabets. A finite such product normal orders to a scalar times $\exp(\sum A_mp_m)\exp(\sum B_m\partial_{p_m})$. Equation (7), with these fixed sources included, adds linear terms to the logarithm of the current generating function. Those terms cancel from the connected ratio in (8). The covariance remains exactly (8) with $c_m$ replaced by $w^m$. The same conclusion holds for convergent limits of these deterministic products.

Therefore matching this current hierarchy at generic $u$ requires

$$
\frac{c_m}{1-c_m}=\frac{w^m}{1-w^m},
\quad\text{hence}\quad c_m=w^m\quad(m\geq1).
$$

For the hook twist and $h\neq0$, the first two modes already imply

$$
w=h(1+z),\qquad
h^2(1-z^2)=h^2(1+z)^2,
$$

so $z=0$ or the degenerate $z=-1$. A nontrivial hook twist therefore cannot be absorbed into deterministic coherent sources at one scalar thermal winding.

[He–Wheeler, Corollary 3.2](https://arxiv.org/html/2310.03527#S3) gives a finite-rank contour formula for an ordinary periodic Hall–Littlewood length observable. The calculation above prevents importing its ordinary source realization unchanged. More generally, [Koshida, Corollary 1.4](https://arxiv.org/html/2001.04607v3) retains a thermal pair factor in its determinant expansion; an ordinary Fredholm form follows there in the zero-temperature specialization. These references do not provide the missing hook covariance transformation.

## Remaining scope

Equation (1) turns the problem into a mixed Gram trace, while (5) retains the complete fugacity dependence but exposes cancellations that separate boundary bounds lose. Equation (8) excludes a single scalar thermal winding with deterministic coherent sources as an exact current-level realization. It leaves mixtures, quadratic source couplings, auxiliary spaces, and identities that emerge only after constant-term extraction open. None of these statements proves or disproves the required full hook trace majorant or its joint $h,\xi$ coefficient norm.
