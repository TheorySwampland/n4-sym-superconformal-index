# A complete radial source kernel

The fixed-background massive-scalar response in [first-massive-source.md](first-massive-source.md) has an exact generating kernel. It permits an estimate of an entire analytic source, rather than estimates of separately chosen curvature coefficients. A source analytic out to a radius proportional to the inverse string curvature has a response cost of order $\exp[O(\sqrt n)]$ at string level $n$, preserving the favorable $\exp[-O(\lambda^{1/4}\sqrt n)]$ factor of the restricted heavy-scalar model. A further real-support representation would improve the response cost to a constant times its measure norm.

These are proved statements about the stated radial operator. The full string source has not been shown to satisfy either representation. Kinetic corrections, Ramond–Ramond mixing, resonant packets, and an exact finite-rank remainder remain additional inputs.

## Generating function

Use $w=(z/z_0)^4$, $h=\Delta/4>1$, and $H=h(h-1)$. For the classical radial operator

\[
\mathscr L_h=w^2\partial_w[(1-w)\partial_w]-H,
\]

let $\mathscr I_h[J]=\mathscr B_h[J]/\mathscr B_h[w^2]$ be the meromorphically normalized horizon-regular, boundary-normalizable response defined in the earlier note. For nonresonant $h$ its monomial values are

\[
p_q(h):=\mathscr I_h[w^q]
=\frac{(2-h)_{q-2}(h+1)_{q-2}}{[(q-1)!]^2},\qquad q\geq2.
\tag{1}
\]

Define $P_{h-1}(1-2x)$ by its branch analytic at $x=0$. The hypergeometric representation is $P_{h-1}(1-2x)={}_2F_1(1-h,h;1;x)$; see [DLMF, equation 14.3.1](https://dlmf.nist.gov/14.3.E1). The coefficient of $x^{m+1}$ in $1-P_{h-1}(1-2x)$ is $H(2-h)_m(h+1)_m/[(m+1)!]^2$. Therefore

\[
\boxed{
K_h(x):=\sum_{m\geq0}p_{m+2}(h)x^m
=\frac{1-P_{h-1}(1-2x)}{Hx},\qquad |x|<1,
}
\tag{2}
\]

with $K_h(0)=1$. In particular,

\[
\mathscr I_h\!\left[\frac{w^2}{1-xw}\right]=K_h(x)
\tag{3}
\]

whenever the source series and response are defined by this convergent expansion. Equation (2) includes the alternating factors $r(r-1)-H$ of the radial recurrence; taking their absolute values before summation loses that information.

## Analytic source theorem

Suppose $j$ is holomorphic on a neighborhood of $|w|\leq R$, where $R>2$, and $J(w)=w^2j(w)$. Write $A_R=\sup_{|w|=R}|j(w)|$. Cauchy's coefficient formula and the absolutely convergent series (2) give

\[
\boxed{
\mathscr I_h[J]
=\frac1{2\pi i}\oint_{|w|=R}j(w)K_h(1/w)\frac{dw}{w}.
}
\tag{4}
\]

This also defines the continuous extension of the polynomial response to this analytic-source class. The meromorphic boundary coefficient agrees with it away from resonance: in the initial domain $1<h<2$ the usual boundary integrals converge and one may sum under them, after which analytic continuation in $h$ gives the identity. It is not a claim that an arbitrary asymptotic derivative expansion converges.

For real $\nu\geq0$, the Laplace integral

\[
P_\nu(z)=\frac1\pi\int_0^\pi
\left(z+\sqrt{z^2-1}\cos\phi\right)^\nu d\phi
\tag{5}
\]

holds initially for $z>1$; see [DLMF, equation 14.12.7](https://dlmf.nist.gov/14.12.E7). It extends analytically to $\operatorname{Re}z>0$, with the power continued from positive real $z$. There the expression in parentheses never meets the nonpositive real axis: solving for $z$ at a nonpositive real value of that expression forces $\operatorname{Re}z\leq0$. The integral is even in the square root, so the apparent branch at $z=1$ is removable.

For $|x|=\rho<1/2$ and $z=1-2x$,

\[
\left|z+\sqrt{z^2-1}\cos\phi\right|
\leq1+2\rho+2\sqrt{\rho(1+\rho)}
=\exp[2\operatorname{arsinh}\sqrt\rho].
\]

Using $\nu=h-1$ in (2)–(5) proves

\[
\boxed{
|\mathscr I_h[J]|
\leq A_R\frac R{h(h-1)}
\left[1+\exp\!\left(2(h-1)\operatorname{arsinh}R^{-1/2}\right)\right].
}
\tag{6}
\]

The same bound applies to a source taking values in a finite-dimensional Hilbert space, with $A_R=\sup\|j(w)\|$, by the norm of the contour integral. The constant does not count degenerate species.

For example, in the retained flat-string mass scaling $h=\Lambda\sqrt n/2$, $\Lambda=\lambda^{1/4}$, choose $R=\rho_0\Lambda^2$ with fixed $\rho_0>0$. For $h\geq2$ and $R>2$, equation (6) gives the explicit bound

\[
|\mathscr I_h[J]|
\leq\frac{8\rho_0A_R}{n}
\left[1+e^{\sqrt{n/\rho_0}}\right].
\tag{7}
\]

Here $h(h-1)\geq h^2/2$ and $\operatorname{arsinh}u\leq u$ suffice. Polynomial dependence of $A_R$ on $n$ and rank would retain the level-summable envelope from [string-residue-bound.md](string-residue-bound.md). Equation (7) uses the stated model mass relation; it does not assert its uniform accuracy for all exact string levels at finite rank.

The analytic-source hypothesis has a direct physical meaning. The contour reaches $w=O(\Lambda^2)$, where $\alpha'W=O(1)$ in the classical background. A controlled analytic source there is an all-order string-curvature input. Knowing finitely many on-shell amplitudes or formal curvature coefficients does not establish it. The theorem specifies a target for a complete background calculation without requiring a separate positive estimate for every local invariant.

## A coupled constant mass matrix

The kernel also treats an entire finite scalar mixing block if its radial operator has the form

\[
\boldsymbol{\mathscr L}
=w^2\partial_w[(1-w)\partial_w]I-\mathbf H,
\qquad \mathbf H=\mathbf H^\dagger>0,
\tag{7a}
\]

with a constant mass matrix. Define $\mathbf h=(I+\sqrt{I+4\mathbf H})/2$ and assume $\mathbf h\geq h_*I$ for some $h_*>1$. Every polynomial in (1) becomes the same polynomial in $\mathbf H$; diagonalization proves the vector contour identity with $K_{\mathbf h}(1/w)$. Arbitrarily small internal gaps require no division.

There is an estimate suited to a radially damped level sum. Suppose the source is $w^2\mathbf j(w)$ and

\[
A_{R,b}=\sup_{|w|=R}\|e^{-b\mathbf h}\mathbf j(w)\|,
\qquad b\geq0.
\]

Set $\eta_R=2\operatorname{arsinh}R^{-1/2}$. If $a-b>\eta_R$, the spectral theorem and (6) imply

\[
\boxed{
\|e^{-a\mathbf h}\boldsymbol{\mathscr I}[w^2\mathbf j]\|
\leq A_{R,b}\frac R{h_*(h_*-1)}
\left[e^{-(a-b)h_*}
+e^{-(a-b-\eta_R)h_*-\eta_R}\right].
}
\tag{7b}
\]

Indeed the scalar weighted kernel obeys this bound at every $h\geq h_*$; both exponentials and $1/[h(h-1)]$ decrease there. Equation (7b) has no dependence on the block dimension or the largest mass. It extends to a spectral direct sum when $e^{-b\mathbf h}\mathbf j(w)$ is a holomorphic Hilbert-space vector with the stated contour norm: the bounded weighted kernel defines the resulting contour integral directly. An unweighted infinite source need not exist as a Hilbert-space vector.

This extension retains constant Hermitian mass mixing before evaluating the response. It does not prove that the actual coupled string equation has (7a): curvature-dependent mixing, first-derivative terms, and a nontrivial kinetic matrix require additional treatment. Nor does it remove the common thermal resonance factor that was divided out when defining $\mathscr I$.

## A real-support improvement

For $0\leq x<1/2$, the base in (5) is

\[
1-2x+2i\sqrt{x(1-x)}\cos\phi,
\]

whose modulus is at most one. Consequently $|P_{h-1}(1-2x)|\leq1$. Write $y(x)=P_{h-1}(1-2x)$. Its differential equation is

\[
\big[x(1-x)y'(x)\big]'+Hy(x)=0.
\]

Integrating from zero and using $|y|\leq1$ gives $|y'(x)|\leq H/(1-x)$. A second integration, together with $|1-y|\leq2$, proves

\[
\boxed{
|K_h(x)|\leq
\min\left\{\frac{-\log(1-x)}x,\frac2{Hx}\right\},
\qquad0<x<\tfrac12.
}
\tag{8}
\]

In particular, $|K_h(x)|\leq2\log2$ throughout $0\leq x\leq x_*<1/2$, including the continuous value at zero. If the entire source has a finite signed or complex measure representation

\[
j(w)=\int_{[0,x_*]}\frac{d\mu(x)}{1-xw},
\tag{9}
\]

then uniform convergence and (8) yield

\[
\boxed{|\mathscr I_h[w^2j(w)]|\leq2\log2\,\|\mu\|_{\rm TV}.}
\tag{10}
\]

An atom at zero contributes its mass exactly. The result also holds for vector measures, using their total-variation norm. Positivity of $\mu$ is unnecessary, but a bound on its total variation is necessary; a large cancellation in its total mass is not enough.

No such source representation has been derived for the Konishi field or the complete string-level source. In particular, positivity of a four-graviton residue does not imply (9). A source containing only nontrivial even powers of $w$ cannot in general be represented by a positive measure on positive $x$: the vanishing linear moment would force that measure to be supported at zero. Sources with poles on the negative $w$ axis instead sample $K_h(-x)$, whose Laplace integrand can grow as $\exp[2(h-1)\operatorname{arsinh}\sqrt x]$. The sign and location of the source's analytic structure therefore matter.

## Scope at resonance and under field redefinition

For each fixed source polynomial, $\mathscr I_h[J]$ is a polynomial in $H$ and has no thermal sine pole. For the analytic class above, (4) remains finite at positive integer $h$. This is finiteness of the normalized functional, not removal of the pole in $\mathscr B_h[w^2]$ or of operator mixing. A complete physical contribution at resonance still requires the coupled packet discussed in [resonant-transfer.md](resonant-transfer.md).

The polynomial identity $\mathscr I_h[\mathscr L_hF]=0$ extends to analytic local redefinitions $F$ whose expansion starts at $w^2$ and converges on a larger disk, by coefficientwise convergence and (4). Away from resonance the normalizable coefficient is unchanged. At an integer $h$, a local redefinition may itself contain $w^h$ and change the separated dictionary, so the earlier resonant qualification still applies.

The new result is the exact kernel (2), its contour bound (6), and the real-support bound (10). They organize a complete radial source and preserve cancellations between its curvature orders. The missing physical input is a uniform norm bound on an actually matched source, with the corrected kinetic operator and background included. This note does not determine the proposition's truth value.
