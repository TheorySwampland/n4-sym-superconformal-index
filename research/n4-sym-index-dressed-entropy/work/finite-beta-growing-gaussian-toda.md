# Macroscopic source order in canonical Gaussian Toda

Date: 2026-10-22. The complete first-mode Gaussian average has an exact canonical Toda equation whose bilinear source kernel annihilates equal source orders. The actual balanced-regulator rank weights have an explicit uniform residue-class expansion: a split forbidden at the exact fifth root reappears with a polynomial suppression relative to its ordinary binomial factor. Independently, every source truncation through $k=o(N^2)$ has zero quadratic upper rate. An explicit finite band of source orders proportional to $N^2$ must therefore carry any sufficiently large positive rate.

These are uniform identities and bounds for the actual scalar canonical problem after the full Gaussian average. They do not prove the signed dominance needed to obtain its large-rank rate at the physical coupling. No larger-rank first-mode value is computed here. The [script](finite-beta-growing-gaussian-toda.py) and [data](finite-beta-growing-gaussian-toda.json) check the new rank-weight expansion and display scale constants and consequences of the frozen finite-rank certificates. The deductions await independent review.

The Gaussian transform, its binomial product, and first-order propagation were already established at the root in [root-recurrence.md](root-recurrence.md). The conditional canonical bilinear equation is [finite-beta-canonical-toda-convolution.md](finite-beta-canonical-toda-convolution.md). The uniform scalar product estimate below is a consequence of the stronger exact decomposition in [finite-beta-length-phase.md](finite-beta-length-phase.md). These existing results are inputs, not new claims of this note.

## Actual canonical equation

Keep

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\frac\beta{N^2},\qquad q_N=\zeta e^{-\delta_N},
\qquad
\gamma_N=(1-q_N)\left[1-\frac{(1-p\zeta^2e^{\delta_N/2})^2}{(1-p)^2}\right],
\quad p=e^{-\beta-i\pi/5}.
\tag{1}
$$

For a fixed $q$ with $0<|q|<1$, let

$$
H_n(w;q)=\left\langle e^{xP_1+yP_{-1}}\right\rangle_{n,q},\quad w=xy,
\qquad
U_n(\gamma;q)=\mathscr B H_n
=\left\langle e^{\gamma P_1P_{-1}}\right\rangle_{n,q}.
\tag{2}
$$

Here $\mathscr B\sum f_kw^k=\sum k!f_k\gamma^k$. The actual first-mode value is $U_N(\gamma_N;q_N)$. Every lower-rank function in the equation for that value retains the same $q_N$, rather than replacing it by $q_n$. The rooted coefficient and pair ratio are respectively $e^{-\gamma_N}U_N$ and $e^{-N\gamma_N}U_N$; these exact factors do not change an $N^2$ rate.

For entire transformed functions define

$$
(F\star G)(\gamma)
=\sum_{a,b\ge0}\binom{a+b}{a}F_aG_b\gamma^{a+b}
=\frac1{2\pi i}\oint_{|z|=\rho}
F\left(\frac\gamma{1-z}\right)G\left(\frac\gamma z\right)
\frac{dz}{z(1-z)},\qquad 0<\rho<1.
\tag{3}
$$

The contour formula follows by extracting the coefficient of $z^b$ from $(1-z)^{-a-1}$. It is locally uniform in $\gamma$ for entire $F,G$. Thus it supplies an ordinary entire-function interpretation of the binomial product at every fixed rank. Define the removable operators

$$
\mathsf D F=\frac{F(\gamma)-F(0)}\gamma,
\qquad
\mathsf M F=\gamma\partial_\gamma(\gamma F),
\qquad
\mathsf K(F,G)=\frac12\partial_\gamma(F\star G)
-2\mathsf M(\mathsf DF\star\mathsf DG).
\tag{4}
$$

Put $\lambda_m=q(q^m+q^{-m}-2)/(1-q)^2$. The exact fully averaged canonical equation is

$$
\boxed{
(\partial_\gamma-\lambda_n)U_n
=\sum_{j=1}^{n-1}{n\brack j}_{q^{-1}}
\left[\frac{\lambda_{2j-n}}2(U_j\star U_{n-j})
-\mathsf K(U_j,U_{n-j})\right],
\qquad U_n(0;q)=1.
}
\tag{5}
$$

This is a finite triangular system in canonical rank, valid at the actual complex $\gamma_N$ without a small-coupling expansion. To prove it, apply $\mathscr B$ to the existing conditional canonical equation. Coefficient comparison gives $\mathscr B\mathcal L_w=\partial_\gamma\mathscr B$, $\mathscr B\partial_w=\mathsf D\mathscr B$, and $\mathscr B(wf)=\mathsf M\mathscr Bf$. Its conditional bilinear expression satisfies

$$
\mathfrak B_w(f,g)
=\frac12\mathcal L_w(fg)-2wf'g',
\tag{6}
$$

which transforms precisely to (4). All fixed-rank conditional functions and the finitely many products involved have order at most one half in $w$, with finite prefactors. Their Gaussian integrals therefore converge locally uniformly in $\gamma$, justifying the transformation as an entire identity. For $n=1$, (5) gives $U_1=e^\gamma$, as required.

## Growing-order bilinear kernel

For nonnegative integers $a,b$ with $a+b>0$, the exact transformed monomial kernel is

$$
\boxed{
\mathsf K(\gamma^a,\gamma^b)
=\frac{(a-b)^2}{2}\frac{(a+b-1)!}{a!b!}\,
\gamma^{a+b-1}.
}
\tag{7}
$$

For $a=b=0$ it is zero. Indeed the inverse transforms of the two monomials are $w^a/a!$ and $w^b/b!$; direct substitution in $\mathfrak B_w$ gives $(a-b)^2w^{a+b-1}/(2a!b!)$, and Gaussian averaging multiplies by $(a+b-1)!$. Equal source orders therefore cancel exactly in this term, including arbitrarily large equal orders.

With $u=\gamma/(1-z)$, $v=\gamma/z$, and $J=F(u)G(v)$, there is an equivalent exact contour kernel:

$$
\boxed{
\mathsf K(F,G)
=\frac1{2\pi i}\oint\left[
\frac{(1-2z)^2}{2}\partial_\gamma J
+\frac{2z(1-z)}\gamma J
\right]\frac{dz}{z(1-z)}.
}
\tag{8}
$$

To obtain (8) from (4), write $\mathsf DF(u)\mathsf DG(v)=z(1-z)[J-E]/\gamma^2$, where $E=F(0)G(v)+G(0)F(u)-F(0)G(0)$. The extra terms integrate to $2\partial_\gamma\oint E\,dz-2\oint E\,dz/\gamma=0$, because $\oint E\,dz/(2\pi i)=F(0)\gamma G_1$.

If a local exponential ansatz gives $J=\exp[N^2\mathcal E(z,\gamma)+o(N^2)]$ with controlled derivatives, the derivative part of (8) has principal factor $N^2(1-2z)^2\partial_\gamma\mathcal E/2$. It vanishes at the balanced contour point $z=1/2$. This statement identifies the exact kernel behind a prospective dominant balance; it does not assume that such an ansatz holds for the actual solution.

At $a+b=\kappa N^2$ and $a/(a+b)\to\theta\in(0,1)$, the binomial factor in (7) has logarithm

$$
\log\binom{a+b}{a}
=\kappa N^2\bigl[-\theta\log\theta-(1-\theta)\log(1-\theta)\bigr]+o(N^2).
\tag{9}
$$

The remaining factor is $(a-b)^2/[2(a+b)]$. It vanishes on the exact diagonal and is generally of order $N^2$ for a macroscopic imbalance. Near the diagonal it can be smaller without changing the binomial exponential scale. Thus the Gaussian source allocation supplies a quadratic entropy scale inside the actual equation, while retaining a nontrivial Toda cancellation. Neither factor makes the complex products in (5) positive.

## Uniform rank weight

Set $C_r=\prod_{s=1}^r(1-\zeta^s)$ and $C_0=1$. For $0\le n\le N$, write $n=5M+r$. The exact length-weight decomposition cited above implies, uniformly in this entire range,

$$
(q_N;q_N)_n
=C_r(25\delta_N)^M M!\,
e^{-\delta_N n^2/4}\,[1+O_\beta(N^{-1})].
\tag{10}
$$

For completeness, the nonresonant factor has logarithmic expansion $\log(1-\zeta^s e^{-x})=\log(1-\zeta^s)+x\zeta^s/(1-\zeta^s)+O(x^2)$, while a resonant factor is $x\exp[-x/2+O(x^2)]$. Summing through $n$ gives an error bounded by a constant times $\delta_N n+\delta_N^2n^3=O(N^{-1})$. The identity $\sum_{s=1}^4\zeta^s/(1-\zeta^s)=-2$ gives the quadratic term in (10). The finite product identity retains a consistent radial logarithm, so the estimate includes phase.

For a canonical split $k=5J+s$, put

$$
\varepsilon=\mathbf1_{s>r},\qquad
u=r-s+5\varepsilon,\qquad
n-k=5(M-J-\varepsilon)+u.
$$

Combining (10) with ${n\brack k}_{q^{-1}}=q^{-k(n-k)}(q;q)_n/[(q;q)_k(q;q)_{n-k}]$ gives the uniform actual-regulator formula

$$
\boxed{
{n\brack k}_{q_N^{-1}}
=\zeta^{-k(n-k)}\frac{C_r}{C_sC_u}
(25\delta_N)^\varepsilon
\frac{M!}{J!(M-J-\varepsilon)!}
e^{\delta_N k(n-k)/2}\,[1+O_\beta(N^{-1})].
}
\tag{11}
$$

In particular, when $N=5M$ and $k=5J+s$,

$$
\begin{aligned}
{N\brack5J}_{q_N^{-1}}
&=\binom MJ e^{\delta_N k(N-k)/2}[1+O(N^{-1})],\\
{N\brack5J+s}_{q_N^{-1}}
&=\binom MJ\,5\delta_N(M-J)
\frac{(-1)^{s-1}\zeta^{s(s+1)/2}}{1-\zeta^s}
e^{\delta_N k(N-k)/2}[1+O(N^{-1})],\quad 1\le s\le4.
\end{aligned}
\tag{12}
$$

The second identity uses $C_sC_{5-s}=5(-1)^{s-1}\zeta^{s(s-1)/2}(1-\zeta^s)$. For a split bounded away from either endpoint, the second line is suppressed by order $1/N$ relative to $\binom MJ$, with a nonzero complex coefficient. At the exact root it is zero. Thus setting $q_N=\zeta$ before analyzing the growing-source equation removes actual couplings between macroscopic residual ranks. The ordinary binomial factor itself has only an $O(N)$ logarithm, and the extra exponential in (11) is bounded uniformly; these rank weights do not supply an $N^2$ exponent by themselves.

The linear propagation is also uniformly bounded on compact coupling sets. Exactly,

$$
\lambda_m(q_N)
=\left[\frac{\sin(m\pi/5+im\delta_N/2)}
{\sin(\pi/5+i\delta_N/2)}\right]^2.
\tag{13}
$$

For $|m|\le N$, nonresonant classes approach the values $1$ or $(3+\sqrt5)/2$ with error $O(N^{-1})$. For $m=5j$,

$$
\lambda_{5j}(q_N)
=-\frac{(5j\delta_N)^2}{4\sin^2(\pi/5)}[1+O(N^{-2})].
\tag{14}
$$

Consequently the factors $e^{\lambda_n\gamma}$ in the variation-of-constants solution of (5) remain bounded for bounded $\gamma$. Any positive quadratic growth must be generated by the coupled bilinear forcing and its final signed sum, rather than by an isolated linear propagator.

## Uniform source-order band

Write the actual fully averaged source expansion as

$$
U_N(\lambda\gamma_N;q_N)=\sum_{k\ge0}T_{N,k}\lambda^k,
\qquad
|T_{N,k}|\le B_N\frac{(N^2|\gamma_N|)^k}{k!},
\quad
B_N=\prod_{j=1}^N\frac{|1-q_N^j|}{1-|q_N|^j}.
\tag{15}
$$

The bound follows from the normalized scalar angular variation and $|P_1|\le N$. It is the averaged, single-factorial bound. The resonant factors in $B_N$ cancel exactly. With $M=\lfloor N/5\rfloor$, the elementary inequality $1-e^{-x}\ge xe^{-x}$ gives

$$
B_N\le
\left(\frac{2e^{\beta/N}N^2}{\beta}\right)^{N-M}
\frac{5^M M!}{N!},\qquad
\log B_N\le\frac45N\log N+O_\beta(N).
\tag{16}
$$

Therefore, for every nonnegative integer sequence $K_N=o(N^2)$,

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+\left|\sum_{k=0}^{K_N}T_{N,k}\right|\right)=0.
}
\tag{17}
$$

Indeed the largest term below $K_N$ has logarithm at most $K_N[1+\log(N^2|\gamma_N|/K_N)]$, which is $o(N^2)$; the number of terms and (16) have subquadratic logarithms. This excludes every subquadratic source-degree truncation, not only each fixed connected order, as a mechanism for positive quadratic pressure.

Let $G=|\gamma_0|$ and $\Psi(a)=a[1+\log(G/a)]$. For fixed $0<a<G<b$, Stirling's formula and the geometric Poisson-tail estimate imply

$$
\begin{aligned}
\limsup_N\frac1{N^2}\log\left|\sum_{k\le aN^2}T_{N,k}\right|&\le\Psi(a),\\
\limsup_N\frac1{N^2}\log\left|\sum_{k>bN^2}T_{N,k}\right|&\le\Psi(b).
\end{aligned}
\tag{18}
$$

Here zero sums have logarithm $-\infty$. Thus, if the complete value has a positive limsup rate $P>\max\{\Psi(a),\Psi(b)\}$, the signed middle band $aN^2<k\le bN^2$ has exactly the same limsup rate. This follows from the triangle inequality in both directions after removing the two exponentially smaller pieces.

At the actual limiting coupling, certified arithmetic gives

$$
\begin{gathered}
G=3.70693766532791864\ldots,\qquad eG=10.07650129489127898\ldots,\\
\Psi(1/2)=1.50167664459570021\ldots,\qquad
\Psi(7/20)=1.17600988159554648\ldots,\qquad
\Psi(11)=-0.96458080583606961\ldots.
\end{gathered}
\tag{19}
$$

In particular, the existing formal one-mode candidate $P=1.621933770118411\ldots$, if established, must be carried by $N^2/2<k\le11N^2$. The tail beyond $11N^2$ is already exponentially negligible by a proved uniform bound. No positive lower rate is assumed or concluded in (17)–(19).

## Signed saddle interface

The exact radial identity remains

$$
U_N(\gamma_N;q_N)
=N^2\int_0^\infty e^{-N^2y}
H_N(N^2\gamma_Ny;q_N)\,dy.
\tag{20}
$$

If a uniform analytic conditional asymptotic with action $S(c)$ is established on a contributing contour, $c=\sqrt{\gamma y}$ gives the stationary condition $c=\gamma m_1(c)$, where $S'(c)=2m_1(c)$. The existing scalar branch has $y_*=2.866576839349347+1.571604018843207i$. The [two-mode response calculation](finite-beta-two-mode-resummation.md) supplies the numerical scalar susceptibility $D_1=1-\gamma_0m_1'(c_*)=0.955937711675499+0.070524531605188i$. The radial curvature and stationary source-order cumulant are then

$$
\left.\partial_y^2\bigl[S(\sqrt{\gamma_0y})-y\bigr]\right|_{y_*}
=-\frac{D_1}{2y_*},\qquad
\kappa_*=y_*,\qquad
\kappa_2=y_*\frac{1+\gamma_0m_1'(c_*)}{1-\gamma_0m_1'(c_*)}
=3.33963703591278+1.25861983156844i.
\tag{21}
$$

These are local stationary formulas, conditional on the uniform signed asymptotic. Their complex values are not a probability distribution on source orders. The full-average derivative already certified at rank 15 is close to $y_*$; no new rank probe is needed to observe that agreement.

The exact scalar factor and the radial Gaussian prefactor also explain a material part of the finite-rank shift in the frozen values. A nondegenerate radial saddle multiplies a conditional amplitude by a factor of order $N$, since (20) has an $N^2$ measure factor and a width of order $N^{-1}$. Using the exact scalar product, the quantity

$$
\log|U_N|-\log|(q_N;q_N)_N|-\log N-N^2(1.621933770118411)
\tag{22}
$$

is $0.68986834\ldots$, $0.61361221\ldots$, and $0.57641866\ldots$ at the already certified ranks 5, 10, and 15. This is a diagnostic using the old numerical saddle action, whose error is not interval-certified; no bound on the residual amplitude or its rank limit is inferred.

## Remaining uniform estimate

Equations (5), (7), (11), and (17) keep the actual regulator, canonical conditioning, and all Gaussian source orders. They identify the coupled scales that a uniform argument must control: source allocation of order $N^2$, canonical rank splits of order $N$, and cancellations within the full complex bilinear sum. Replacing the rank coefficients by their exact-root values deletes nonzero couplings in (12). Replacing the bilinear term by a product deletes the cancellation in (7). Bounding all terms by their moduli gives an upper estimate and does not establish the signed branch.

What remains unproved is a uniform noncancellation or connection estimate for the actual solution of (5) on this macroscopic band, or an equivalent uniform conditional asymptotic on a valid Gaussian saddle contour with a strict complementary action gap. The nondegenerate local branch and the finite-rank certificates do not supply that global statement. Consequently the one-mode $N^2$ rate, the relative control of the physical higher modes, and the full physical-source lower bound remain open here.

The saved arithmetic checks (11) at ranks 200, 202, 400, and 402 and five split residue classes; every recorded $N$ times relative error is below $0.64$. These checks concern explicit scalar weights, not new first-mode canonical probes, and the proof of uniformity is independent of them. Reproduce them and the frozen-data diagnostic with

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-growing-gaussian-toda.py
```
