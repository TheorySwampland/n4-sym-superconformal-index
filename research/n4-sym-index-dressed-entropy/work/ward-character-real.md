# Real character trace and positivity obstruction

The thermal pairing in [ward-thermal-slice.md](ward-thermal-slice.md) does not directly give the tail-dependent character estimate proposed in [ward-physical-character.md](ward-physical-character.md). A stronger shortcut would make the complete power-sum diagonal a positive trace functional at real parameters. That shortcut is false: an exact degree-five diagonal is negative at strict real parameters. The same example does not violate the normalized near-row character estimate. This note records the rational certificate and the remaining distinction; it establishes no general near-row bound. The new calculation awaits independent review.

## Character target

On degree $d$, let

$$
d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad
X_\mu=\sum_{\nu\vdash d}\chi^\mu(\nu)d_\nu
=\operatorname{Tr}(\mathsf K_\mu\mathsf R_\xi),
$$

where $\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu$. There is no factor $z_\nu^{-1}$ in this ordinary trace. Write $f^\mu=\dim\mu$.

If every $d_\nu$ were nonnegative at real $0<q,u,\xi<1$, character boundedness would imply

$$
|X_\mu|\le f^\mu\sum_\nu d_\nu
=f^\mu\sum_{\lambda\vdash d}R_\lambda
\le f^\mu p(d),
\tag{1}
$$

because every cell factor of $R_\lambda$ lies in $(0,1)$. This would give a particularly strong real pointwise bound, even with no tail cost. It would still require a separate argument for the grand-fugacity coefficient norm and the independent complex tangential variables. The premise of (1), however, already fails.

## Exact negative diagonal

Take

$$
q=\frac12,\qquad u=\frac56,
\qquad \nu=(2,1,1,1).
$$

The complete regular Ward diagonal satisfies

$$
\boxed{\qquad
\lim_{\xi\uparrow1}\frac{d_\nu(\xi;q,u)}{1-\xi}
=-\frac{1723200355584}{1480992183273239}<0.
\qquad}
\tag{2}
$$

All nonempty spectral eigenvalues have the common factor $1-\xi$, and their remaining denominators are nonzero at $\xi=1$ for these strict parameters. Thus the limit exists and (2) proves negativity throughout a real interval immediately below one. An explicit interior value is

$$
\boxed{\qquad
d_{(2,1,1,1)}\!\left(\frac{999}{1000};\frac12,\frac56\right)
=-\frac{8614052070070289271808}
{8150767951357419555913741875}<0.
\qquad}
\tag{3}
$$

In particular, let $K$ be the diagonal projection onto this power-sum vector. It is positive in every positive power-sum-diagonal Hermitian metric, but $\operatorname{Tr}(K\mathsf R_\xi)<0$ at (3). Therefore the complete real trace functional on these central diagonal multipliers is not positive.

## Rational certificate

Order the degree-five power basis by

$$
(5),\ (4,1),\ (3,2),\ (3,1,1),\ (2,2,1),\ (2,1,1,1),\ (1^5).
\tag{4}
$$

Put $M_m=(1-q^m)(1-u^m)$. The matrix $A$ of the standard modified Macdonald zero mode

$$
D_0f
=\operatorname{CT}_z
\exp\left(-\sum_{m\ge1}\frac{z^mp_m}{m}\right)
f(p_m+M_mz^{-m})
$$

is obtained by the finite formula

$$
A_{\nu',\nu}
=\sum_{\substack{\sigma\subseteq\nu,\ \tau\vdash|\sigma|\\
\nu'=\nu-\sigma+\tau}}
\left[\prod_m\binom{a_m(\nu)}{a_m(\sigma)}\right]
\frac{(-1)^{\ell(\tau)}}{z_\tau}
\prod_m M_m^{a_m(\sigma)}.
\tag{5}
$$

Here $\sigma\subseteq\nu$ means containment of multisets of parts, and $a_m$ is a part multiplicity. Formula (5) simply chooses the power-sum factors replaced by the translation and restores equal total degree from the exponential.

The known eigenvalue is

$$
e_\lambda=1-(1-q)(1-u)\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}.
$$

At the parameters in (2), the seven eigenvalues, ordered as in (4), are distinct and equal to

$$
\left(
\frac{161}{192},\frac{223}{288},\frac34,
\frac{157}{216},\frac{77}{108},
\frac{1813}{2592},\frac{10901}{15552}
\right).
\tag{6}
$$

Define two rational matrices, with $0\le k\le6$, by

$$
V_{k\lambda}=e_\lambda^k,
\qquad B_{k\nu}=(A^k)_{\nu\nu}.
$$

The Vandermonde matrix $V$ is invertible, and

$$
W=V^{-1}B
\tag{7}
$$

is exactly the matrix of spectral-projector diagonals. This follows by writing $(A^k)_{\nu\nu}=\sum_\lambda e_\lambda^k W_{\lambda\nu}$. No numerical eigenvectors enter the calculation.

Finally set

$$
g_\lambda
=\frac{\displaystyle\prod_{\substack{(i,j)\in\lambda\\(i,j)\ne(1,1)}}
(1-q^{j-1}u^{i-1})}
{\displaystyle\prod_{(i,j)\in\lambda}(1-q^ju^i)}.
$$

Then the endpoint vector is $L_\nu=\sum_\lambda g_\lambda W_{\lambda\nu}$, giving (2). Replacing $g_\lambda$ by the exact eigenvalue $R_\lambda(999/1000)$ gives (3). Equations (4)–(7) and these finite cell products are a complete rational-arithmetic certificate.

## Near-row comparison

For the same parameters, the scalar and first-tail character traces have endpoint limits

$$
\lim_{\xi\uparrow1}\frac{X_{(5)}}{1-\xi}
=\frac{1436946173438976}{958289059765037}
\approx1.49949136828,
\tag{8}
$$

$$
\lim_{\xi\uparrow1}\frac{X_{(4,1)}}{4(1-\xi)}
=-\frac{25006213396224}{73714543058849}
\approx-0.339230392790.
\tag{9}
$$

The second formula uses $\chi^{(4,1)}(\nu)=a_1(\nu)-1$ and $f^{(4,1)}=4$. In particular,

$$
\lim_{\xi\uparrow1}\frac{X_{(4,1)}}{4X_{(5)}}
=-\frac{5225706889}{23099057572}
\approx-0.226230307133.
\tag{10}
$$

Thus the failure of diagonal positivity is compatible with a substantially smaller dimension-normalized character trace. It does not refute the tail-dependent hypothesis.

## Thermal limitation

In the positive $q$-Whittaker Fock metric used by the real thermal argument, $\mathsf K_\mu/f^\mu$ is a contraction because it is diagonal in powers and $|\chi^\mu(\nu)|\le f^\mu$. Inserting this contraction into the existing beam-splitter trace norm still charges $u^{-d/2}$ to the entire external degree. It does not replace that factor by a cost depending on $d-\mu_1$.

Tracing an unmarked geometric external bath first also exposes a concrete limitation. The one-mode partial trace replaces the internal multiplier by

$$
w_m=\frac{u^m-h^m}{1-h^m}.
\tag{11}
$$

For real $0<h<u<1$ these multipliers are nonnegative. Their positivity fails once $h>u$, before the first-row generating radius reaches one. Taking their absolute values does not resolve this: $|w_1|=(h-u)/(1-h)$ becomes unbounded as $h\uparrow1$. The exact scalar trace nevertheless has radius one by its spectral formula, so the missing cancellation is in this completed bath trace.

The remaining plausible target is to transport the finite character marks through that completed scalar trace before estimating them. The near-row character expansion uses only marks of weighted degree at most the tail size. A bound for those completed marked traces, with cost tied to the tail, would address the character hypothesis. Neither the separate beam-splitter trace norm nor positivity of the complete power-sum diagonal establishes such a bound.
