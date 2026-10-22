# Fermionic coherent source and signed physical deformation

Date: 2026-10-23. The complete native thermal packet has an exact fermionic determinant on the Schur slice, and an exact signed heat insertion into that determinant throughout the strict physical domain $h=quw$. The Fourier occupation expansion admits complementary-product cancellation before any absolute value, and an auxiliary crossing gives an entire cofactor with alternating negative-level occupations. The free-slice moment bound is rank independent but does not enlarge the known accretive domain. Away from that slice, the new representation retains the complete bath, all source marks, and both inverse heat factors; its genuinely nonaccretive large-rank contraction remains unbounded. The derivation awaits separate review.

## Source normalization

Use the complete Haar contraction in [the native accretive packet](ward-native-accretive-thermal-packet.md#complete-cauchy-contraction). For $h=qu$, put

$$
P=(h;h)_\infty,\qquad
\theta(z;h)=(z;h)_\infty(h/z;h)_\infty,
\qquad
f_m=1-\frac{(1-q^m)(1-u^m)}{1-h^m}
=\frac{q^m+u^m-2h^m}{1-h^m}.
\tag{1}
$$

Initially assume $0<|q|,|u|<1$, so $|h|<|q|<1$. For a finite coherent mark

$$
V(z)=\sum_{m\ge1}(x_mz^m+y_mz^{-m}),
\tag{2}
$$

define

$$
\Phi_N[V]
=\int_{U(N)}
\exp\!\left(\sum_{i=1}^NV(z_i)\right)
\exp\!\left(\sum_{m\ge1}\frac{f_m}{m}p_m(Z)p_m(Z^{-1})\right)dU.
\tag{3}
$$

The same definition applies when $\sum_m(|x_m|+|y_m|)<\infty$. All pairings in (3) are bilinear in the fugacities. In particular, the native packet and its coherent generating function are

$$
\begin{aligned}
\mathcal S_{N,r}(q,qu,u)
&=P^{-1}\left.
\partial_{x_1}^{\,r}\partial_{y_1}^{\,r}\Phi_N[V]
\right|_{V=0},\\
P^{-1}\Phi_N[xz+yz^{-1}]
&=\sum_{r\ge0}\frac{(xy)^r}{(r!)^2}
\mathcal S_{N,r}(q,qu,u).
\end{aligned}
\tag{4}
$$

The second line uses central $U(1)$ invariance. Thus extraction of $[x^ry^r]$ requires the factor $(r!)^2$; differentiation does not.

## Exact determinant

Let $a\in\mathbb C^*$ be an auxiliary parameter such that

$$
a\notin h^{\mathbb Z},\qquad aq^N\notin h^{\mathbb Z}.
\tag{5}
$$

On $L^2(\mathbb T,dz/(2\pi iz))$, define the convolution operator

$$
K_a(z,w)
=P^2\frac{\theta(aqz/w;h)}{\theta(a;h)\theta(qz/w;h)}
=\sum_{n\in\mathbb Z}\lambda_n(z/w)^n,
\qquad
\lambda_n=\frac{q^n}{1-ah^n}.
\tag{6}
$$

The bilateral series converges absolutely on $|z|=|w|=1$. Its positive tail is geometric in $|q|$, and its negative tail is geometric in $|u|$; consequently $K_a$ is trace class. The Fourier identity and Frobenius determinant used here are [Hatsuda–Okazaki, equations (30), (48), and (51)](https://arxiv.org/html/2208.01426#S3). Their odd theta function is $-z^{-1/2}P\theta(z;h)$, and their Kronecker function is the negative of the kernel in (6). Keeping these conversions gives

$$
\boxed{
\Phi_N[V]
=q^{-N(N-1)/2}\frac{\theta(a;h)}{\theta(aq^N;h)}
[\kappa^N]\det\bigl(1+\kappa M_{e^V}K_a\bigr).
}
\tag{7}
$$

Here $M_{e^V}$ is multiplication by $e^{V(z)}$. No positivity assumption appears in (7), and the result is independent of $a$.

For the normalization, the Weyl integral in (3) is

$$
\Phi_N[V]
=\frac{P^{2N}}{N!}
\oint_{\mathbb T^N}\prod_i\frac{dz_i}{2\pi iz_i}\,
e^{\sum_iV(z_i)}
\frac{\prod_{i\ne j}\theta(z_i/z_j;h)}
{\prod_{i,j}\theta(qz_i/z_j;h)}.
\tag{8}
$$

Indeed, $u=h/q$ pairs the two denominator Pochhammer products into theta functions, including their diagonal terms. The multiplicative Frobenius identity in these conventions is

$$
P^{2N}
\frac{\prod_{i\ne j}\theta(z_i/z_j;h)}
{\prod_{i,j}\theta(qz_i/z_j;h)}
=q^{-N(N-1)/2}\frac{\theta(a;h)}{\theta(aq^N;h)}
\det_{i,j}K_a(z_i,z_j).
\tag{9}
$$

Integrating its Fredholm minor proves (7). In particular, at rank one and zero mark both sides give

$$
\Phi_1[0]=\frac{P^2}{\theta(q;h)}
=\frac{(h;h)_\infty^2}{(q;h)_\infty(u;h)_\infty}.
\tag{10}
$$

This check fixes both the sign of the Fourier eigenvalue and the rank-dependent power of $q$.

## Signed occupation formula

For a finite set $\mathcal O\subset\mathbb Z$ of cardinality $N$, write

$$
A=\mathcal O\cap\mathbb Z_{\ge0},\qquad
B=\{j\ge1:-j\in\mathcal O\}.
$$

For a symbol $g$, use its Fourier coefficient $g_k=\oint z^{-k}g(z)\,dz/(2\pi iz)$, and define the selected Toeplitz minor

$$
T_{\mathcal O}(g)=\det\bigl[g_{n-m}\bigr]_{n,m\in\mathcal O}.
\tag{11}
$$

The exterior trace expansion of (7) is

$$
\Phi_N[V]
=\frac{q^{-N(N-1)/2}}{\theta(aq^N;h)}
\sum_{|\mathcal O|=N}
\mathcal C_{\mathcal O}(a;q,u)\,T_{\mathcal O}(e^V),
\tag{12}
$$

where the coefficient has the exact complementary-product form

$$
\boxed{
\begin{aligned}
\mathcal C_{\mathcal O}(a;q,u)
&=\theta(a;h)\prod_{n\in\mathcal O}\lambda_n\\
&=(-a^{-1})^{|B|}
q^{\sum_{n\in A}n}u^{\sum_{j\in B}j}
\prod_{\substack{n\ge0\\n\notin A}}(1-ah^n)
\prod_{\substack{j\ge1\\j\notin B}}(1-h^j/a).
\end{aligned}
}
\tag{13}
$$

To see the cancellation, use

$$
\lambda_{-j}=\frac{-a^{-1}u^j}{1-h^j/a},\qquad
\theta(a;h)
=\prod_{n\ge0}(1-ah^n)\prod_{j\ge1}(1-h^j/a).
\tag{14}
$$

Every occupied Fourier mode cancels its own denominator. Equation (13) is signed and remains an identity before any modulus or majorant. In particular, replacing the kernel by its absolute Fourier sum before combining it with $\theta(a;h)$ discards a useful cancellation.

For each occupation, Andréief's identity gives

$$
T_{\mathcal O}(e^V)
=\frac1{N!}\oint_{\mathbb T^N}
\prod_i\frac{dz_i}{2\pi iz_i}\,
e^{\sum_iV(z_i)}
\left|\det\bigl[z_i^{n}\bigr]_{i,n\in\mathcal O}\right|^2.
\tag{15}
$$

The unmarked integral equals one. Thus every selected Slater state has the same normalization, and all marks remain in its exact principal Toeplitz minor. This is also the coherent insertion mechanism underlying [Drukker's Schur-index line-operator formulation](https://arxiv.org/abs/1510.02480); (11)–(15) specify its normalization for the present paired source.

## Auxiliary crossing

The apparent singularity at $a=1$ has a signed occupation interpretation. Assume first that $\theta(q^N;h)\ne0$. Then

$$
\theta(a;h)\sim(1-a)P^2,\qquad
\lambda_0=(1-a)^{-1},
\tag{C1}
$$

while the regular eigenvalues at that point are

$$
\lambda_n^{\rm reg}=\frac{q^n}{1-h^n}\quad(n>0),
\qquad
\lambda_{-j}^{\rm reg}=\frac{-u^j}{1-h^j}\quad(j>0).
\tag{C2}
$$

Only occupations containing the zero level survive the product $\theta(a;h)\prod_{n\in\mathcal O}\lambda_n$. Consequently (12) becomes

$$
\boxed{
\begin{aligned}
\Phi_N[V]
={}&\frac{q^{-N(N-1)/2}P^2}{\theta(q^N;h)}
\sum_{\substack{J\subset\mathbb Z\setminus\{0\}\\|J|=N-1}}
(-1)^{|J\cap\mathbb Z_{<0}|}T_{J\cup\{0\}}(e^V)\\
&\hspace{15mm}\times
\prod_{n\in J\cap\mathbb Z_{>0}}\frac{q^n}{1-h^n}
\prod_{j:\,-j\in J}\frac{u^j}{1-h^j}.
\end{aligned}
}
\tag{C3}
$$

This identity retains the sign for each occupied negative level. It supplies no positive occupation interpretation, even when $q,u$ are positive real numbers.

There is an equivalent Fredholm cofactor with no exposed inverse. Let $K_{\rm reg}$ be the trace-class operator with the eigenvalues in (C2), and zero eigenvalue at level zero; let $\Pi_0$ be projection onto the constant Fourier mode. Put

$$
\mathfrak C(\kappa;V)
=\left.\frac{\partial}{\partial t}
\det\bigl(1+\kappa M_{e^V}K_{\rm reg}+tM_{e^V}\Pi_0\bigr)
\right|_{t=0}.
\tag{C4}
$$

The determinant is affine in $t$. The rank-one expansion at $a=1$ gives

$$
\Phi_N[V]
=\frac{q^{-N(N-1)/2}P^2}{\theta(q^N;h)}
[\kappa^{N-1}]\mathfrak C(\kappa;V).
\tag{C5}
$$

Thus no invertibility assumption on $1+\kappa M_{e^V}K_{\rm reg}$ is needed. A determinant-times-resolvent expression, where defined, is only one representation of the entire cofactor (C4).

More generally, the crossing $a\to h^{-k}$ pins level $k$, since

$$
\lim_{a\to h^{-k}}\theta(a;h)\lambda_k
=(-1)^kq^kh^{-k(k+1)/2}P^2.
\tag{C6}
$$

Shifting every occupied level by $k$ leaves its selected Toeplitz minor unchanged. The shift factors cancel against theta quasiperiodicity in the rank scalar, recovering the same formula. At the parameter locus $\theta(q^N;h)=0$, (C3) and (C5) mean their analytic continuation after the numerator and denominator are combined; the generic auxiliary formula (7) avoids this apparent quotient singularity altogether.

## Rank-independent bound

Fix $Q,U\in(0,1)$ and work first on $|q|=Q$, $|u|=U$. Set

$$
H=QU,\quad s=\sqrt H,\quad
\alpha=-\log Q,\quad\beta=-\log U,\quad
L=\alpha+\beta=-\log H.
\tag{16}
$$

For each rank and each parameter phase choose

$$
k=\left\lceil\frac{N\alpha}{L}\right\rceil,
\qquad |a|=s,
\qquad b=aq^Nh^{-k}<0.
\tag{17}
$$

The last condition uniquely fixes the phase of $a$. With $\delta=k-N\alpha/L\in[0,1)$, one has

$$
s\le |b|\le s^{-1}.
\tag{18}
$$

The closed annulus in (18) contains only one possible theta-zero modulus from $h^{\mathbb Z}$, namely $1$. Since $b$ is negative real, it avoids that zero as well. Also $|a|=s$ avoids every modulus $H^j$, so both conditions in (5) hold even for complex $h$.

Let

$$
M_H=(-s;H)_\infty^2,
\qquad
m_H=(1+s)(s;H)_\infty^2.
\tag{19}
$$

The product definition of theta gives

$$
|\theta(b;h)|\ge m_H.
\tag{20}
$$

Indeed, its first factor is $|1-b|=1+|b|\ge1+s$, and both remaining product families are bounded below termwise by $1-H^{j-1/2}$ for $j\ge1$. The complementary product in (13), including all unoccupied modes, is bounded above by $M_H$. Therefore

$$
\sum_{|\mathcal O|=N}|\mathcal C_{\mathcal O}|
\le M_H E_N,
\qquad
E_N=e_N\!\left(\{Q^n:n\ge0\}\cup\{s^{-1}U^j:j\ge1\}\right).
\tag{21}
$$

There is no factor raised to the rank in this bound: occupation uses each Fourier mode at most once, and its denominator has already cancelled exactly.

Choosing $m$ negative modes gives the elementary symmetric function explicitly:

$$
E_N
=\sum_{m=0}^N
\frac{
Q^{(N-m)(N-m-1)/2}H^{-m/2}U^{m(m+1)/2}
}{(Q;Q)_{N-m}(U;U)_m}.
\tag{22}
$$

Completing the square yields

$$
E_N\le
\frac{
e^{-\alpha\beta N^2/(2L)+\alpha N/2}
}{(Q;Q)_\infty(U;U)_\infty}
\sum_{m=0}^N e^{-L(m-N\alpha/L)^2/2}.
\tag{23}
$$

The Gaussian lattice sum is at most $1+\sqrt{2\pi/L}$. On the other hand, theta quasiperiodicity gives

$$
\theta(h^kb;h)=(-b)^{-k}h^{-k(k-1)/2}\theta(b;h),
$$

and therefore

$$
|\theta(aq^N;h)|
=|\theta(b;h)|
\exp\!\left(\frac{\alpha^2N^2}{2L}-\frac{L\delta^2}{2}\right).
\tag{24}
$$

Multiplication by $Q^{-N(N-1)/2}$ in (12) cancels both the quadratic and the linear rank exponent in (23)–(24). Consequently

$$
\frac{Q^{-N(N-1)/2}}{|\theta(aq^N;h)|}
\sum_{|\mathcal O|=N}|\mathcal C_{\mathcal O}|
\le C(Q,U),
\tag{25}
$$

where the following explicit constant is independent of $N$:

$$
C(Q,U)=
\frac{
e^{L/2}(1+\sqrt{2\pi/L})(-s;H)_\infty^2
}{
(1+s)(s;H)_\infty^2
(Q;Q)_\infty(U;U)_\infty
}.
\tag{26}
$$

For a finite family of nonnegative integers $r_m,t_m$, equation (15) gives

$$
\left|
\left.
\prod_m\partial_{x_m}^{r_m}\partial_{y_m}^{t_m}
T_{\mathcal O}(e^V)\right|_{V=0}
\right|
\le N^{\sum_m(r_m+t_m)},
\tag{27}
$$

because $|p_m(Z)|\le N$ on the torus. Combining (25)–(27) proves

$$
\boxed{
\left|
\left.
\prod_m\partial_{x_m}^{r_m}\partial_{y_m}^{t_m}
\Phi_N[V]\right|_{V=0}
\right|
\le C(Q,U)N^{\sum_m(r_m+t_m)}.
}
\tag{28}
$$

The complete coherent mark obeys

$$
|\Phi_N[V]|
\le C(Q,U)
\exp\!\left(N\sum_m(|x_m|+|y_m|)\right).
\tag{29}
$$

In particular, the normalization in (4) gives

$$
\boxed{
|\mathcal S_{N,r}(q,qu,u)|
\le A(Q,U)N^{2r},
\qquad
A(Q,U)=\frac{C(Q,U)}{(H;H)_\infty}.
}
\tag{30}
$$

The source cost in (30) is exactly $N^{2r}$, with no factorial extraction loss. Holomorphy and the maximum modulus principle extend (28)–(30) from the phase torus to $|q|\le Q$, $|u|\le U$, including the axes. The auxiliary phase need not depend holomorphically on the parameters because it is used only for a pointwise bound on that torus.

For completeness, if $0<Q<Q_+<1$ and $0<U<U_+<1$, Cauchy extraction on the larger bidisc gives the reduced Taylor coefficient norm

$$
\sum_{a,b\ge0}
\bigl|[q^au^b]\mathcal S_{N,r}(q,qu,u)\bigr|Q^aU^b
\le
\frac{A(Q_+,U_+)}{(1-Q/Q_+)(1-U/U_+)}N^{2r}.
\tag{31}
$$

These are coefficients after the substitution $h=qu$. Equation (31) does not estimate the independent three-variable coefficient norm in $(q,h,u)$.

## Scope of the free bound

The slice in this note is entirely accretive. For $|q|,|u|<1$,

$$
\left(\frac{(1-q^m)(1-u^m)}{1-q^mu^m}\right)^{-1}
=\frac1{1-q^m}+\frac1{1-u^m}-1
\tag{32}
$$

has strictly positive real part, since each of its first two terms has real part greater than $1/2$. Its reciprocal also has positive real part. Thus $\operatorname{Re}f_m<1$ for every mode. A direct Haar–Gaussian majorant already gives a rank-independent bound on each compact Schur bidisc; the bound in (30) is not a new nonaccretive region.

What (7), (12), and (13) add is an exact representation of the full signed coherent source, with its auxiliary parameter, rank scalar, complementary Fourier occupation, and each selected Slater minor kept together. Any extension away from $h=qu$ must control the additional interaction while preserving enough of that structure. The free bound alone supplies no estimate at an independent thermal radius or at a general physical deformation $h=quw$.

## Actual physical deformation

Now let $0<|q|,|u|,|w|<1$, retain the actual native nome $h=quw$, and put

$$
v=uw,
\qquad h=qv,
\qquad
d_m=\frac{u^m(1-q^m)(1-w^m)}{1-h^m}.
\tag{D1}
$$

The complete actual and balanced activities differ exactly by $d_m$:

$$
1-\frac{(1-q^m)(1-u^m)}{1-h^m}
=\left(1-\frac{(1-q^m)(1-v^m)}{1-h^m}\right)+d_m.
\tag{D2}
$$

The reference in (D2) therefore uses the same nome $h$ as the actual source, with the balanced pair $(q,v)=(q,uw)$. The thermal fugacity $q$, the factor $P^{-1}=(h;h)_\infty^{-1}$, and the rank are unchanged.

For the mark convention (2), define the commuting heat operator

$$
\mathsf H_{\mathbf d}
=\exp\left(\sum_{m\ge1}\frac{d_m}{m}
\frac{\partial^2}{\partial x_m\partial y_m}\right).
\tag{D3}
$$

Differentiation inserts $p_m(Z)p_m(Z^{-1})$, so the exact actual coherent Haar integral is

$$
\boxed{
\Phi_N^{\mathrm{actual}}[V;q,u,w]
=\mathsf H_{\mathbf d}\,\Phi_N[V;q,v],
\qquad
\mathcal S_{N,r}(q,quw,u)
=P^{-1}\left.
\partial_{x_1}^{\,r}\partial_{y_1}^{\,r}
\mathsf H_{\mathbf d}\Phi_N[V;q,v]\right|_{V=0}.
}
\tag{D4}
$$

Here $\Phi_N[V;q,v]$ is the balanced function in (3), with its second parameter replaced by $v$. The full bath has already been contracted into the Haar activity in (D2); no thermal sector is dropped in (D4). In particular, the source coefficient still requires $(r!)^2$ if written as $[x_1^ry_1^r]$ instead of derivatives.

At fixed rank, (D4) is an analytic identity throughout the strict physical domain, including nonaccretive parameters. Indeed, $\sum_m|d_m|/m<\infty$, and the torus has $|p_m(Z)|\le N$. The heat series is dominated by $\exp(N^2\sum_m|d_m|/m)$, uniformly on bounded coherent marks. This justifies its termwise action on the complete integral and on each fixed-rank occupation sum. It is not a subquadratic rank estimate.

## Signed determinant contraction

Applying (D4) to (7) gives the exact full physical formula

$$
\boxed{
\mathcal S_{N,r}(q,quw,u)
=\frac{q^{-N(N-1)/2}\theta(a;h)}{P\theta(aq^N;h)}
\left.\partial_{x_1}^{\,r}\partial_{y_1}^{\,r}
\mathsf H_{\mathbf d}
[\kappa^N]\det\bigl(1+\kappa M_{e^V}K_a(q,v)\bigr)
\right|_{V=0}.
}
\tag{D5}
$$

The reference Fourier tails are now $q^n$ and $v^j=(uw)^j$. Neither the thermal sum nor the physical deformation has become an independent positive measure in (D5).

An equivalent occupation formula makes the complete signed contraction explicit. Define

$$
\begin{aligned}
J_{\mathcal O,r}(\mathbf d)
={}&\frac1{N!}\oint_{\mathbb T^N}
\prod_i\frac{dz_i}{2\pi iz_i}\,
p_1(Z)^r p_1(Z^{-1})^r\\
&\times\exp\left(\sum_{m\ge1}\frac{d_m}{m}
p_m(Z)p_m(Z^{-1})\right)
\left|\det[z_i^n]_{i,n\in\mathcal O}\right|^2.
\end{aligned}
\tag{D6}
$$

Then

$$
\boxed{
\mathcal S_{N,r}(q,quw,u)
=\frac{q^{-N(N-1)/2}}{P\theta(aq^N;h)}
\sum_{|\mathcal O|=N}
\mathcal C_{\mathcal O}(a;q,v)J_{\mathcal O,r}(\mathbf d).
}
\tag{D7}
$$

The complementary coefficient $\mathcal C_{\mathcal O}$ is the signed product (13), evaluated at $(q,v)$. At $a\to1$, only occupations containing level zero survive, with the alternating sign in (C3). Thus (D5) also has the exact cofactor form

$$
\mathcal S_{N,r}(q,quw,u)
=\frac{q^{-N(N-1)/2}P}{\theta(q^N;h)}
\left.\partial_{x_1}^{\,r}\partial_{y_1}^{\,r}
\mathsf H_{\mathbf d}
[\kappa^{N-1}]\mathfrak C(\kappa;V;q,v)
\right|_{V=0}.
\tag{D8}
$$

The heat insertion commutes with taking this auxiliary crossing after the complete factor $\theta(a;h)$ is retained. No inverse of the Fredholm operator is required. At $\theta(q^N;h)=0$, the quotient in (D8) must be continued as a whole; (D5) with generic $a$ remains the regular representation. Taking norms of that theta denominator or of separate occupied levels would destroy a removable cancellation.

## Forward and inverse heat factor

The deformation contains four geometric alphabets with their actual signs. If

$$
\mathsf T_t
=\exp\left(\sum_{m\ge1}\frac{t^m}{m}
\frac{\partial^2}{\partial x_m\partial y_m}\right),
$$

then the identity

$$
d_m=\sum_{k\ge0}
\left[(uh^k)^m-(quh^k)^m-(uwh^k)^m+(h^{k+1})^m\right]
$$

gives the complete commuting factorization

$$
\boxed{
\mathsf H_{\mathbf d}
=\prod_{k\ge0}
\mathsf T_{uh^k}\mathsf T_{h^{k+1}}
\mathsf T_{quh^k}^{-1}\mathsf T_{uwh^k}^{-1}.
}
\tag{D9}
$$

The inverses are the signed exponential operators with the opposite quadratic differential generator. They are retained in (D9), rather than estimated as independent positive heat kernels. At finite rank their action is the convergent pair product

$$
\prod_{i,j=1}^N
\frac{(quz_i/z_j;h)_\infty(uwz_i/z_j;h)_\infty}
{(uz_i/z_j;h)_\infty(hz_i/z_j;h)_\infty},
\tag{D10}
$$

which multiplies the balanced density to give the original activity. Every denominator parameter in (D10) is strictly inside the unit disk, so the equal-radius eigenvalue contour remains legal; the signs in the inverse factors and in the cofactor are algebraic, not a prescription for moving that contour.

## Remaining signed estimate

The full strict-domain identity (D7) does not yet imply a useful large-rank bound. Estimating every Slater insertion separately gives only

$$
|J_{\mathcal O,r}(\mathbf d)|
\le N^{2r}\exp\left(N^2\sum_{m\ge1}
\frac{(\operatorname{Re}d_m)_+}{m}\right),
\tag{D11}
$$

and the rank-uniform balanced estimate then retains this quadratic exponential. The reference bound cannot remove it after the occupation sum has been replaced by absolute values.

The separate [balanced neighborhood estimate](ward-balanced-native-source-neighborhood-27.md) controls an actual fixed neighborhood of $w=1$ by accretivity, with complete normalization and all-mode marks. It does not cover the target corner scale. Outside that domain, the unresolved object is the combined signed sum in (D7), or equivalently the heat action on the entire cofactor in (D8). A qualifying estimate must retain cancellation between the complementary occupations and both inverse heat factors. No nonaccretive subquadratic rank bound, and no strict source constant for the corner criterion, is asserted here.
