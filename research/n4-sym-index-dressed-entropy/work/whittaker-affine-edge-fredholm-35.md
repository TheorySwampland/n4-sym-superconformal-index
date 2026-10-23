# Affine edge Fredholm reduction of the coherent source

Date: 2026-10-23. The complete affine determinant is a Fredholm determinant of an explicit oblique projection. That projection is a uniformly bounded, uniformly trace-class edge perturbation of the Hardy band. A theta factorization identifies every auxiliary charge coefficient, and the ordinary Toeplitz factor admits the exact Borodin–Okounkov formula with its analytic hypotheses verified. This reduces the asymptotic problem to a source-conjugated edge determinant and a specified charge projection. It does not establish the large-rank pressure at the physical activity.

The exploration entry was read in full and the current batch-34 report was reviewed. The fixed target is

$$
p=\exp\left(-\frac{39}{510}-\frac{5\pi i}{102}\right),\qquad
u_0=\frac{16}{25}e^{-i\pi/16},\qquad \eta=\frac67.
$$

No rank sample or numerical calculation is used here. The theta normalization, operator bounds, and Borodin–Okounkov formula received an independent algebraic review.

## Theta pairing

Use the complete source from the [canonical determinant](whittaker-coherent-canonical-sector-34.md):

$$
L(z)=\sum_{m\ge1}\frac{\alpha_mz^m}{m},
\quad \alpha_m=|1-p^m|^{-1},\qquad
V_t(z)=L(tz)+L(t/z),\quad t^2=u_0,
$$

$$
A(z)=e^{L(z)},\qquad f_N(z)=e^{NV_t(z)}.
\tag{1}
$$

It is analytic and nonzero on $|t|<|z|<|t|^{-1}$. Define the degree-$N$ theta sections

$$
\psi_j(z;y)=
\sum_{k\in\mathbb Z}
y^kp^{N\binom{k}{2}+jk}z^{Nk+j},
\qquad 0\le j<N.
\tag{2}
$$

They obey the exact automorphy relation

$$
\psi_j(pz;y)=y^{-1}z^{-N}\psi_j(z;y).
\tag{3}
$$

Thus they are sections of one degree-$N$ line bundle on $\mathbb C^*/p^{\mathbb Z}$. The moment matrix is a mixed polynomial/theta pairing:

$$
M_{ij}(y)=\oint_{|z|=1}
z^{-i}f_N(z)\psi_j(z;y)\frac{dz}{2\pi iz},
\qquad
Z_N(u_0)=\operatorname{CT}_y\det M(y).
\tag{4}
$$

It is not a positive theta Gram matrix. In particular, the finite polynomial test functions in (4) are not another orthonormal family on the elliptic curve.

## Exact projection

Work in $L^2(\mathbb T)$ with Fourier basis $e_j(z)=z^j$. Let $P_N$ be the orthogonal projection onto $e_0,\ldots,e_{N-1}$. It is convenient to center the theta energy:

$$
E_j^{c}(k)=\frac N2k^2+
\left(j-\frac{N-1}{2}\right)k,
$$

$$
J_{N,y}e_j=
\sum_{k\in\mathbb Z}y^kp^{E_j^{c}(k)}e_{j+Nk},
\qquad 0\le j<N.
\tag{5}
$$

A fixed logarithm of $p$ is used in this interpretation. Write $M^c(y)=M(\sqrt p\,y)$ for the centered moment matrix. Its constant term is unchanged. Every numerical formula can remain in the integer gauge.

Only $k=0$ in (5) lies in the Hardy band. Hence

$$
P_NJ_{N,y}=I_{\operatorname{ran}P_N},\qquad
K_{N,y}:=J_{N,y}P_N,\qquad K_{N,y}^2=K_{N,y}.
\tag{6}
$$

Sylvester's finite-rank determinant identity gives the exact reformulation

$$
\boxed{
Z_N(u_0)=\operatorname{CT}_y
\det_{L^2(\mathbb T)}
\bigl[I+(M_{f_N}-I)K_{N,y}\bigr].
}
\tag{7}
$$

Here $M_{f_N}$ is multiplication by $f_N$. The unperturbed determinant is one. Every affine winding remains inside $K_{N,y}$.

Put $R_{N,y}=K_{N,y}-P_N$. Then

$$
R_{N,y}P_N=R_{N,y},\quad P_NR_{N,y}=0,\quad R_{N,y}^2=0,
$$

$$
K_{N,y}=(I+R_{N,y})P_N(I-R_{N,y}).
\tag{8}
$$

For $|y|=1$, different columns of $R_{N,y}$ have disjoint Fourier supports. With $q=|p|$,

$$
E_j^c(h)=\frac N2h(h-1)+hj+\frac h2,
$$
$$
E_j^c(-h)=\frac N2h(h-1)+h(N-1-j)+\frac h2.
$$

Summing the column norms therefore proves

$$
\boxed{
\|R_{N,y}\|_1
\le 2\sum_{h\ge1}\frac{q^{h^2/2}}{1-q^h},
\qquad
\|K_{N,y}\|^2
\le1+2\sum_{h\ge1}q^{h^2}.
}
\tag{9}
$$

Both bounds are uniform in rank and on the auxiliary unit circle. The similarity in (8) consequently has rank-uniform bounded factors.

The first two winding bands are explicitly

$$
R^+e_j=y\,p^{j+1/2}e_{j+N},\qquad
R^-e_j=y^{-1}p^{N-j-1/2}e_{j-N}.
\tag{10}
$$

They connect opposite edges of the Fourier band. The remaining winding bands satisfy

$$
\|R_{N,y}-R^+-R^-\|_1
\le
\frac{2q^{N+1}}
{(1-q^2)(1-q^{N+1/2})}.
\tag{11}
$$

These statements concern the unweighted projection. Multiplication by $e^{NV_t}$ can amplify edge modes; (11) alone does not justify dropping them from the determinant.

The possible amplification has an explicit rank scaling. The singular values of $R_{N,y}$, indexed by their disjoint residue columns rather than in decreasing order, are exactly

$$
\sigma_{N,j}^2=
\sum_{h\ge1}
\left[
q^{Nh(h-1)+2hj+h}
+q^{Nh(h-1)+2h(N-1-j)+h}
\right].
\tag{11a}
$$

Put $a=-\log q$ and $d_j=\min(j,N-1-j)$. The $h=1$ term and a uniform geometric bound give

$$
q^{d_j+1/2}\le \sigma_{N,j}
\le C_q q^{d_j+1/2},
\qquad
C_q^2=2\sum_{h\ge1}q^{h^2-1}.
\tag{11b}
$$

Thus $N^{-1}\log\sigma_{N,\lfloor Nx\rfloor}\to-a\min(x,1-x)$ for $0\le x<1$, with an $O(N^{-1})$ error uniform in $j$. The decay is exponential in distance from either Fourier edge, not faster.

For any maps $\mathcal C_N$ from the exterior Fourier space back to the band with
$\|\mathcal C_N\|\le\exp[(b+o(1))N]$, the singular-value determinant inequality and (11b) imply

$$
\begin{aligned}
\limsup_{N\to\infty}\frac1{N^2}
\log|\det(I+\mathcal C_NR_{N,y})|
&\le F_a(b),\\
F_a(b)
&=\int_0^1 [b-a\min(x,1-x)]_+\,dx\\
&=
\begin{cases}
0,&b\le0,\\
b^2/a,&0<b\le a/2,\\
b-a/4,&b\ge a/2.
\end{cases}
\end{aligned}
\tag{11c}
$$

Indeed, the upper bound is the Riemann-sum limit of
$N^{-2}\sum_j\log(1+e^{bN}\sigma_{N,j})$. It is sharp over arbitrary maps with the specified norm: choosing $\mathcal C_N=e^{bN}U_N^*$ for the polar isometry $R_{N,y}=U_N|R_{N,y}|$ realizes the positive determinant envelope. This sharpness does not assert that the actual source realizes it.

An amplification $e^{bN}$ can therefore activate a fraction
$\min(1,2b/a)$ of the band modes when $b>0$, producing an $N^2$ determinant logarithm despite the uniform trace bound (9). In (12) below the relevant map is specifically
$\mathcal C_N=T_N(f_N)^{-1}P_NM_{f_N}|_{\operatorname{ran}(I-P_N)}$.
Its norm and complex phase, rather than the unweighted trace norm of $R_{N,y}$, control the pressure. A subexponential bound on this map would force the edge factor's upper pressure to be at most zero; it would still not give a lower bound or exclude determinant zeros.

## Toeplitz factor and known identity

Let

$$
T_N(f_N)=P_NM_{f_N}P_N|_{\operatorname{ran}P_N}.
$$

Whenever this finite Toeplitz matrix is invertible, (4)–(8) give

$$
\boxed{
\det M^c(y)
=\det T_N(f_N)\,
\det_{\operatorname{ran}P_N}
\left[I+
T_N(f_N)^{-1}P_NM_{f_N}R_{N,y}P_N
\right].
}
\tag{12}
$$

The second determinant is the precise source-conjugated edge correction. The product continues analytically across zeros of the Toeplitz factor, although the two separate factors need not be regular there.

The first factor has a known exact reduction. Set

$$
f_+(z)=e^{NL(tz)},\qquad f_-(z)=e^{NL(t/z)},\qquad
b=f_-/f_+,\quad c=f_+/f_-.
$$

For $i,j\ge N$, define

$$
\mathcal B_N(i,j)=\sum_{k\ge1}b_{i+k}c_{-j-k},
$$

where subscripts denote Laurent coefficients. Then

$$
\boxed{
\det T_N(f_N)=
\exp\left[N^2\sum_{m\ge1}\frac{\alpha_m^2u_0^m}{m}\right]
\det_{\ell^2(\{N,N+1,\ldots\})}(I-\mathcal B_N).
}
\tag{13}
$$

This is the [Borodin–Okounkov identity](https://arxiv.org/abs/math/9907165), in the Hankel-product formulation of [Basor–Widom](https://arxiv.org/pdf/math/9909010). Their analytic assumptions hold at each rank: $\log f_\pm$ are bounded on the circle and extend analytically across it, and the weighted square sum of their Fourier coefficients is finite. The factors have zero winding and unit constant normalization. Positivity is unnecessary for this exact identity.

Equation (13) is not a fixed-symbol Szegő asymptotic: its symbol depends exponentially on $N$. Neither $\mathcal B_N$ nor the edge correction in (12) has been shown negligible. Indeed, the exact formal identity proved in batch 34 is

$$
\log\frac{Z_N(u)}{Z_N^{\mathrm{Haar}}(u)}
\equiv
-N^2\sum_{m<N}
\frac{p^mu^m}{m|1-p^m|^2}
\pmod{u^N}.
\tag{14}
$$

The uniformly trace-class edge perturbation changes the quadratic pressure germ. Uniform trace-class size before conjugation cannot be substituted for control after insertion of the growing source.

There is also a concrete obstruction to the simplest circular small-norm use of (13). For $1<R<|t|^{-1}$, put

$$
s(R)=\max_\theta\Re\{L(tR^{-1}e^{-i\theta})-L(tRe^{i\theta})\}.
$$

Cauchy's coefficient estimate, $c_{-n}=b_n$, and the product of two Hilbert–Schmidt norms give

$$
\|\mathcal B_N\|_1
\le \frac{R^{-2}}{(1-R^{-2})^2}
\exp\{2N[s(R)-\log R]\}.
\tag{14a}
$$

Thus $s(R)<\log R$ at some radius would establish an exponentially small Hankel correction. At the target activity, no such radius exists. The real function defining $s(R)$ has mean zero and first Fourier coefficient
$\alpha_1(\bar t/R-tR)/2$. Its maximum is at least the modulus of this coefficient, since subtracting the function from its maximum gives a nonnegative function. Therefore

$$
s(R)\ge\frac{\alpha_1|t|}{2}(R-R^{-1})
\ge\alpha_1|t|\log R>\log R.
\tag{14b}
$$

The last strict inequality follows from
$|t|=4/5$ and
$|1-p|\le39/510+5\pi/102<4/5$.
This rules out that circular sufficient criterion; it does not rule out a deformed contour or show that the Hankel correction itself grows.

## Exact charge factor

The auxiliary projection admits a separate structural simplification. Let

$$
\mathcal A_N(z;p)
=(p;p)_\infty^{N-1}
\prod_{i<j}z_j\vartheta(z_i/z_j;p),
\qquad Z=\prod_i z_i.
$$

The determinant of the sections in the integer gauge satisfies

$$
\boxed{
\det[\psi_j(z_i;y)]_{i,j}
=\mathcal A_N(z;p)
\sum_{K\in\mathbb Z}
(-1)^{(N-1)K}p^{K(K-1)/2}(yZ)^K.
}
\tag{15}
$$

Here is a direct proof retaining the normalization. If $D(y)$ is the determinant on the left, shifting the column labels cyclically gives

$$
D(py)=(-1)^{N-1}(yZ)^{-1}D(y).
$$

Thus its Laurent coefficients satisfy
$D_{K+1}=(-1)^{N-1}p^KZD_K$. The affine denominator identifies $D_0=\mathcal A_N$, proving (15).

Define $C_N(z)=e^{NL(z)}$ and the actual determinant-charge insertion

$$
I_{N,K}(t)=
\mathcal T_{N,p}
\left[\left(\prod_i z_i\right)^K
\prod_i C_N(tz_i)C_N(t/z_i)\right].
$$

Andreief's identity and (15) give

$$
\det M(y)
=\sum_{K\in\mathbb Z}
(-1)^{(N-1)K}p^{K(K-1)/2}y^KI_{N,K}(t).
\tag{16}
$$

Inversion of every torus variable proves $I_{N,K}=I_{N,-K}$. At
$y=(-1)^{N-1}\sqrt p\,e^\lambda$, equation (16) becomes

$$
\sum_{K\in\mathbb Z}p^{K^2/2}I_{N,K}(t)e^{K\lambda},
\tag{17}
$$

which is even in $\lambda$. Thus $\lambda=0$ is an exact stationary charge point whenever its logarithm is defined. This symmetry preserves the full charge projection; it does not establish that the point dominates its contour or that the projected integral is nonzero.

At a macroscopic charge $K=N\nu$, the theta contribution has exponent $N^2\nu^2\log p/2$, while the inserted determinant adds $\nu\log z$ to the one-body potential. Consequently an asymptotic treatment of charge must keep that quadratic contribution and the charged equilibrium together. Replacing the constant term by evaluation at one auxiliary point would omit this saddle problem.

## Dressed theta coordinate and inverse contour

The neutral CDF map from the parallel equilibrium analysis is also an exact coordinate in the theta pairing. Define

$$
\Phi(z)=\frac{A(z)}{A(pz)}
=\exp\left[\sum_{m\ge1}\frac{\omega_mz^m}{m}\right],
\qquad
\omega_m=\frac{1-p^m}{|1-p^m|},
$$

$$
T_t(z)=z\frac{\Phi(tz)}{\Phi(t/z)},
\qquad
H_t(z)=\frac{zT_t'(z)}{T_t(z)}
=1+\sum_{m\ge1}\omega_mt^m(z^m+z^{-m}).
\tag{17a}
$$

In the integer theta gauge, set

$$
G_t(z)=\bigl[A(tz)A(pt/z)\bigr]^N,
\qquad
\chi_j(z;y)=G_t(z)\psi_j(z;y).
$$

Direct division gives

$$
\frac{G_t(pz)}{G_t(z)}
=\left[\frac{\Phi(t/z)}{\Phi(tz)}\right]^N,
\qquad
\boxed{\chi_j(pz;y)=y^{-1}T_t(z)^{-N}\chi_j(z;y).}
\tag{17b}
$$

This is an identity on the common analytic annulus and extends wherever both sides admit the same analytic continuation. Moreover,

$$
f_N(z)=G_t(z)\Phi(t/z)^N,\qquad
M_{ij}(y)=
\oint z^{-i}\Phi(t/z)^N\chi_j(z;y)\frac{dz}{2\pi iz}.
\tag{17c}
$$

Thus $T_t$ is the transition coordinate of the source-dressed theta sections, with every affine winding retained. It is not merely a phase inferred from the formal density.

Writing $y=e^{N\lambda}$, the transition in (17b) has modulus one precisely on

$$
|T_t(z)|=e^{-\Re\lambda}.
\tag{17d}
$$

In the centered/parity gauge
$y=(-1)^{N-1}\sqrt p\,e^{N\lambda}$, the exact level is
$q^{-1/(2N)}e^{-\Re\lambda}$; the flat theta factor changes its logarithm by $O(N^{-1})$. The macroscopic neutral level is therefore the unit circle in the $T_t$ coordinate. This identifies a candidate balanced gluing contour, without proving steepest descent or dominance.

The exact reciprocal identities are

$$
T_t(1/z)=T_t(z)^{-1},\qquad
H_t(1/z)=H_t(z),\qquad T_t(1)=1,\quad T_t(-1)=-1.
\tag{17e}
$$

Critical points and values occur in reciprocal pairs. On any admissible contour homologous to the original circle, $T_t$ has winding one because $T_t(z)/z$ is the exponential of a single-valued analytic Laurent function. The line-bundle degree remains $N$ even if this map ceases to be locally invertible. Consequently degree and charge symmetry do not by themselves detect a fold of the candidate contour.

For a closed inverse branch of $T_t(z)=e^{is}$, the local obstruction is a critical value on the target circle, $|T_t(z_{\mathrm{crit}})|=1$, rather than a zero of $H_t$ on the original $z$ circle. There is also a global obstruction if continuation reaches the boundary of its analytic domain. At chemical potential $\lambda$, the corresponding critical-value condition is
$|T_t(z_{\mathrm{crit}})|=e^{-\Re\lambda}$, with the explicit $O(N^{-1})$ centered-gauge shift above.

A sufficient condition controls both obstructions. Suppose two nested closed contours $\Gamma_-$ and $\Gamma_+$ bound an annulus on which $T_t$ is holomorphic and nonzero, and

$$
|T_t|<1\ \text{on }\Gamma_-,
\qquad
|T_t|>1\ \text{on }\Gamma_+,
\qquad
\operatorname{wind}(T_t\circ\Gamma_+,0)=1.
\tag{17f}
$$

For each $|\zeta|=1$, the outer winding of $T_t-\zeta$ is one and its inner winding is zero. The argument principle gives exactly one root, counted with multiplicity, between the contours. That root is therefore simple. The roots form a unique analytic closed inverse contour of degree one. Reciprocal contours can reduce the two modulus inequalities to one when the analytic domain respects inversion. These conditions have not been verified at $t^2=u_0$; absence of a critical value alone would not replace their control of escape from the domain.

## Finite-winding theorem with explicit hypotheses

The edge representation supplies a stronger asymptotic cutoff criterion than an absolute Hadamard bound. Let $M_N^{(H)}(y)$ retain $|k|\le H$ in the centered moment matrix. For $|y|=1$,

$$
\|R_{N,y}-R_{N,y}^{(H)}\|_1
\le
2\sum_{h\ge H+1}
\frac{q^{Nh(h-1)/2+h/2}}{1-q^h}
=O\left(q^{NH(H+1)/2}\right).
\tag{18}
$$

Write $v=\max_{|z|=1}\Re V_t(z)$. Suppose the finite-winding model has the uniform inverse bound

$$
\sup_{|y|=1}\|(M_N^{(H)}(y))^{-1}\|
\le e^{bN}.
\tag{19}
$$

Since $\|M_{f_N}\|=e^{Nv}$, the trace norm of the relative matrix error is

$$
O\left(
\exp N\left[
b+v-\frac{-\log q}{2}H(H+1)
\right]\right).
$$

If the bracket is strictly negative, the determinant perturbation inequality gives

$$
\frac{\det M_N^c(y)}{\det M_N^{(H)}(y)}
=1+O(e^{-cN})
\tag{20}
$$

uniformly on the auxiliary contour. A sufficiently large fixed winding cutoff can therefore suffice under an exponential-in-$N$ inverse bound. No growth of the cutoff with rank is intrinsically required by the theta kernel.

There remains a distinct projection condition. Put

$$
\mathfrak C_N=
\frac{
(2\pi)^{-1}\int_0^{2\pi}
|\det M_N^{(H)}(e^{i\theta})|\,d\theta
}{
|\operatorname{CT}_y\det M_N^{(H)}(y)|
}.
$$

If $\mathfrak C_N\le e^{o(N)}$, then (20) also transfers to the projected determinant with relative error tending to zero exponentially. More generally $\limsup N^{-1}\log\mathfrak C_N<c$ is sufficient. This extra hypothesis cannot be dropped when the charge sum is complex.

Equations (19) and the projection condition are concrete operator and one-dimensional contour estimates. Neither is established at $u_0$. They identify what a semiclassical or Riemann–Hilbert construction must control without assuming the desired pressure itself.

## Literature boundary and next step

The closest elliptic asymptotic results do not presently supply the missing estimates directly. [Bertola's elliptic steepest-descent theorem](https://arxiv.org/pdf/2108.11576) treats a fixed positive weight on a real oval of a real elliptic curve; the growing complex weight and mixed pairing in (4) are outside that theorem. [Katori's affine-theta ensembles](https://arxiv.org/abs/1804.07994) provide biorthogonal kernels and real-time Brownian realizations, but their un-tilted positive ensembles do not establish the present complex-time, $N$-scaled source asymptotic.

The exact reduction (12)–(13), together with (16), is a viable alternative to applying a fixed-weight theorem outside its hypotheses. The required new analysis is of the growing-source Hankel and edge operators, including their inverse growth, followed by the centered charge saddle. The independently developed complex-equilibrium lane can supply a candidate contour and exterior gap for that analysis. No such gap or charge noncancellation follows from the projection bounds (9), and no large-rank pressure or signed-index conclusion is claimed here.
