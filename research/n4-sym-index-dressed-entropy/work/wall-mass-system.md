# Mixed-mass Ward transport

Date: 2026-10-17. Individual mass derivatives regularize the actual $3h$-flavor wall model without locating its critical points. The required inverse is a triangular Laurent operator with diagonal entries $K$, $N-q$, and $N-p$. It has norm $O(N^{-1})$ on one fixed analytic annulus, uniformly through arbitrary flavor collisions. This covers every fixed $h/N\le\kappa<1/4$ allowed by the magnetic estimate in [wall-rank.md](wall-rank.md). These new derivations await independent review.

The resulting Ward equation closes to all orders for a small analytic semilinear source. On the natural moment ball of size $h$, its kernel resolvent has operator norm $O(\epsilon)$, its coordinate and individual mass velocities are $O(h\epsilon/N)$, and its scalar cost is at most $\exp[O(Nh\epsilon)]$. The constants depend on the chosen analytic domains, not on $N$, $h$, flavor separation, or critical-root separation. The required physical Fourier smallness and strict completed-contour tail margin are verified below in [Physical Fourier estimate and initial completion](#physical-fourier-estimate-and-initial-completion) for $1/3-\rho\le|t_e|\le1/2-\rho$, $h\le\kappa_\rho N$, and sufficiently small $\beta$; the resulting finite-$\tau$ bound is stated in [Completed multiwall consequence](#completed-multiwall-consequence). The theorem does not identify a compact elliptic cycle with its hyperbolic completion.

## Actual flavor convention

Set

$$
n=N-h,\qquad f=3h,\qquad
p=\#\{e:\sigma_e=+1\},\qquad q=\#\{e:\sigma_e=-1\},
$$

$$
p+q=3h,\qquad \chi=p-q,\qquad K=N-\frac{3h}{2}.
$$

Every $e$ in this note labels one physical chiral flavor. For the equal-flavor index, each wall outlier supplies three coincident masses with the same sign. Treating the $3h$ masses independently first is legitimate in the holomorphic mixed duality; its coincident specialization is taken afterward. This is distinct from a changing-rank minor with only three light flavors.

Write the physical mass as $m_e$ and its oriented coordinate as

$$
\eta_e=\sigma_e m_e,\qquad a_e=e^{-2\pi\eta_e},\qquad
\delta_e=\eta_e-\sigma_e i.
$$

The electric density on $\sum_i x_i=0$ is

$$
W_\eta(x)=e^{-\pi iK\sum_i x_i^2}D_n(x)^2
\prod_{i=1}^n\prod_{e=1}^{3h}
\Gamma_h(\sigma_e x_i+m_e;i,i).
$$

Put $z_i=e^{2\pi x_i}$ and

$$
C_0=-2\pi iK,\qquad
H_e(z)=-\pi i\sigma_e\frac{z+a_e}{z-a_e},\qquad
C(z)=C_0+\sum_eH_e(z).
$$

The gamma logarithmic derivative from [wall-duality.md](wall-duality.md) gives the exact identities

$$
\partial_{x_i}\log W_\eta
=C(z_i)x_i+\sum_e\delta_e H_e(z_i)+V_i,
\qquad V_i=\partial_{x_i}\log D_n^2,
$$

$$
\partial_{\eta_e}\log W_\eta
=\sum_iH_e(z_i)(x_i+\delta_e).
$$

Thus an oriented mass derivative supplies precisely the same linear-in-$x_i$ coefficient as that flavor's spatial derivative. In physical mass coordinates its velocity is multiplied by $\sigma_e$.

## Pole-evaluation operator

For a holomorphic Laurent kernel $d$, define

$$
\boxed{\quad
\mathcal A d=C_0d+\sum_eH_e(z)\bigl[d(z)-d(a_e)\bigr]
=-2\pi i\,\mathcal T d,
\quad}
$$

$$
\mathcal T d=Kd+\frac12\sum_e\sigma_e
\frac{z+a_e}{z-a_e}\bigl[d(z)-d(a_e)\bigr].
$$

Every apparent pole is removable separately. Repeated $a_e$ cause no denominator involving a mass difference. This construction cancels the known flavor divisors directly, rather than dividing by $C(z)$ and subsequently interpolating at its unknown zeros.

Use the Wiener norm

$$
\|d\|_R=\sum_{m\in\mathbb Z}|d_m|R^{|m|},
\qquad d(z)=\sum_md_mz^m,
\qquad R>1.
$$

Let $A=\max_e\max(|a_e|,|a_e|^{-1})$ and $\rho=A/R<1$. The key triangular identity, for $m\ge1$, is

$$
\frac{z+a}{z-a}(z^m-a^m)
=z^m+a^m+2\sum_{j=1}^{m-1}a^jz^{m-j}.
$$

For the negative mode $-m$, the corresponding expression is minus the same formula after replacing $z,a$ by $z^{-1},a^{-1}$. Consequently $\mathcal T=\mathcal D+\mathcal E$, where

$$
\mathcal D z^m=
\begin{cases}
K,&m=0,\\
(N-q)z^m,&m>0,\\
(N-p)z^m,&m<0,
\end{cases}
$$

and the off-diagonal weighted column sum obeys

$$
\|\mathcal E\|_R\le \frac{3h\rho}{1-\rho}.
$$

For $h/N\le\kappa<1/3$, all three diagonal entries have modulus at least $(1-3\kappa)N$. Hence

$$
\|\mathcal D^{-1}\mathcal E\|_R
\le\frac{3\kappa\rho}{(1-3\kappa)(1-\rho)}.
$$

Choose

$$
\rho\le\frac{1-3\kappa}{1+3\kappa}.
$$

The last norm is at most $1/2$, so the Neumann inverse on this same fixed space proves

$$
\boxed{\quad
\|\mathcal T^{-1}\|_R\le\frac{2}{(1-3\kappa)N},
\qquad
\|\mathcal A^{-1}\|_R\le\frac{1}{\pi(1-3\kappa)N}.
\quad}
$$

In particular, $R\ge7A$ suffices for every fixed $\kappa<1/4$. An enlarged complex mass domain is handled by taking $A$ to be its uniform supremum. The inverse is then holomorphic in all masses by its uniformly convergent Neumann series. It has no loss from critical points approaching flavor poles, multiple critical points, or coincident flavor poles. Its algebraic range $\kappa<1/3$ is larger than the contour range used here; no improved magnetic-contour theorem is asserted.

There is also a direct functional-calculus expression. On strictly positive Laurent modes let $S_+z^m=z^{m-1}$ for $m\ge2$, $S_+z=0$; define $S_-$ analogously on strictly negative modes. Put

$$
F_+(t)=K+\frac12\sum_e\sigma_e\frac{1+a_et}{1-a_et},
\qquad
F_-(t)=K-\frac12\sum_e\sigma_e\frac{1+a_e^{-1}t}{1-a_e^{-1}t}.
$$

For $\mathcal T d=b$, its nonconstant parts are

$$
d_+=F_+(S_+)^{-1}b_+,
\qquad d_-=F_-(S_-)^{-1}b_-;
$$

the constant coefficient is then

$$
d_0=\frac1K\left[b_0-\frac12\sum_e\sigma_e
\bigl(d_+(a_e)-d_-(a_e)\bigr)\right].
$$

Here $\|S_\pm\|=R^{-1}$, and the same estimates justify the rational functional calculus. This formula also uses no critical-root factorization.

## Trace-preserving regularization

Let $b(z;p,\eta)$ be a covariant kernel, $p_m=\sum_i z_i^m$, $p_0=n$, and write

$$
\mathcal E_n[f]=nf_0+\sum_{m\ne0}f_mp_m,
\qquad
B_i=b(z_i)-\frac{\mathcal E_n[b]}n,
\qquad R_B=\sum_i x_iB_i.
$$

Solve $\mathcal A d=b$ pointwise in $(p,\eta)$, and set

$$
u_0=\frac{\mathcal E_n[d]}n,\qquad
v_i=d(z_i)-u_0,\qquad
u_e=u_0-d(a_e).
$$

Then $\sum_i v_i=0$ and, with $\lambda=C_0u_0-\mathcal E_n[b]/n$,

$$
\boxed{\quad
C(z_i)v_i+\sum_eH_e(z_i)u_e=B_i-\lambda.
\quad}
$$

The common $\lambda$ disappears after multiplication by $x_i$ and summation. Also,

$$
v_i+u_e=d(z_i)-d(a_e),
$$

so all periodic gamma terms are regular as well. Specifically, define

$$
\mathcal P_b
=\sum_e\delta_e\mathcal E_n\left[
H_e(z)(d(z)-d(a_e))\right]+\sum_i v_iV_i,
$$

$$
S_b=\operatorname{div}_{H_n}v+\sum_e\partial_{\eta_e}u_e+\mathcal P_b.
$$

For $\mathcal I_\eta[F]=n!^{-1}\int_{\Gamma_n}W_\eta F$, holomorphic integration by parts gives

$$
\boxed{\quad
\mathcal I_\eta[R_BF]
=\sum_e\partial_{\eta_e}\mathcal I_\eta[u_eF]
+\mathcal I_\eta\left[
-v\cdot\nabla_xF-\sum_eu_e\partial_{\eta_e}F-S_bF\right].
\quad}
$$

The required integration hypothesis is a pole-safe completed trace contour with a strict tail margin for the source and its analytic approximants. This is the same hypothesis as for the one-mass integration by parts in [wall-transport.md](wall-transport.md). No division by the uninserted integral is involved.

The Vandermonde contraction is regular at collisions because $v_i-v_j=d(z_i)-d(z_j)$. For $d=\sum_kd_kz^k$ it has the explicit symbol

$$
\sum_i v_iV_i
=2\pi\sum_{k\ne0}\operatorname{sgn}(k)d_k
\left[(n-|k|)p_k+
\sum_{j=1}^{|k|-1}p_{\operatorname{sgn}(k)j}
p_{k-\operatorname{sgn}(k)j}\right].
$$

The mass pole and collision pole cancellations therefore occur before any norm is taken.

## Uniform symbolic closure

Take the moment domain

$$
|p_m|\le MhD^{|m|}\quad(m\ne0),\qquad p_0=n,
$$

with $R>D>1$, and a fixed larger moment and mass domain for one final Cauchy shrink. All mass domains are product neighborhoods of fixed $\ell^\infty$ thickness, independent of the number of flavors. Kernel norms below include the supremum over these parameter domains.

The physical source class is linear in the power sums:

$$
b(z;p,\eta)=\sum_{m\ge1}\left[
b_m^+(\eta)z^m+b_m^-(\eta)z^{-m}
+c_m^+(\eta)z^mp_{-m}+c_m^-(\eta)z^{-m}p_m\right].
$$

Assume a weighted Fourier norm at a radius larger than $RD$, with the fixed derivative margin used in wall-transport.md, bounds the one-body coefficients by $h\epsilon$ and the pair coefficients by $\epsilon$. The estimate is uniform on the enlarged mass domain. Thus

$$
\|b\|+\|z\partial_zb\|\le Ch\epsilon.
$$

For a general kernel $c$ in the same space, let $d_c,u_{0,c},u_{e,c},v_c$ be its regularization above. The inverse estimate and the scaled moment ball give

$$
\|d_c\|+|u_{0,c}|+\max_e|u_{e,c}|
\le C_\kappa\frac{\|c\|}{N}.
$$

The power-sum velocity is

$$
\mathcal V_m(c)=2\pi m\left(
\mathcal E_n[z^m d_c]-u_{0,c}p_m\right),
$$

and satisfies

$$
|\mathcal V_m(c)|\le C_\kappa|m|\|c\|
\left[R^{-|m|}+\frac hN D^{|m|}\right].
$$

The first term is the exceptional contraction with $p_0=n$; it cannot be replaced by an extra factor $h$.

Define $\mathscr L_b c$ as the zero-mean covariant field obtained from the kernel

$$
2\pi z(d_c-u_{0,c})\partial_zb
+\sum_{m\ne0}\mathcal V_m(c)\partial_{p_m}b
+\sum_eu_{e,c}\partial_{\eta_e}b.
$$

Only the fixed source $b$ is differentiated. The last term has no additional flavor-count loss: for any fixed vector $u$, apply one-variable Cauchy to

$$
t\longmapsto b\left(z;p,\eta+t\frac{u}{\|u\|_\infty}\right)
$$

on the fixed mass thickness $\delta$. This yields

$$
\left\|\sum_eu_e\partial_{\eta_e}b\right\|
\le\delta^{-1}\|u\|_\infty\sup\|b\|.
$$

Together with the velocity bound and the Fourier margin, this proves on one fixed kernel space

$$
\boxed{\quad
\|\mathscr L_b c\|\le C_\kappa\epsilon\|c\|.
\quad}
$$

No new radius is lost on successive iterates. Derivatives of the resulting kernel are estimated only after one final shrink of the auxiliary mass and moment domains. The divergence formula from wall-transport.md, the displayed Vandermonde expression, and the regular gamma divided differences then give the sufficient scalar bound

$$
\|S_c\|\le C_\kappa N\|c\|.
$$

This intentionally coarse estimate allows the requested $Nh$ scale; no sharper scalar growth is needed here.

## All-order equation

For sufficiently small $\epsilon$, define

$$
c_t=(I+t\mathscr L_b)^{-1}b,
\qquad \|c_t\|\le C_\kappa h\epsilon,
\qquad 0\le t\le1.
$$

For $J_t(F;\eta)=\mathcal I_\eta[e^{tR_B}F]$, the Ward identity gives the exact closed evolution

$$
\boxed{\quad
\partial_tJ_t(F)
=\sum_e\partial_{\eta_e}J_t(u_{e,t}F)
+J_t\left[-v_t\cdot\nabla_xF
-\sum_eu_{e,t}\partial_{\eta_e}F-G_tF\right],
\quad}
$$

$$
G_t=S_{c_t}+t\mathcal E_n[(d_{c_t}-u_{0,t})B].
$$

In particular,

$$
\|d_{c_t}\|+|u_{0,t}|+\max_e|u_{e,t}|
\le C_\kappa\frac{h\epsilon}{N},
\qquad
|G_t|\le C_\kappa Nh\epsilon.
$$

This proves all-order symbolic transport for the actual $3h$-flavor system. For finite Fourier sources and polynomial tests, it is an exact formal equation. Analytic equality on a completed contour follows by the Taylor-coefficient and identity-theorem argument of wall-transport.md when the stated electric convergence margin holds; it does not require the kernel resolvent to converge pointwise on the whole electric contour.

## Characteristic on the actual mixed alphabet

The actual mixed insertion map is given in [wall-multiple-action.md, equations (29)–(36)](wall-multiple-action.md). With $P_+(z)=\prod_{\sigma_e=+1}(z-a_e)$, $P_-(z)=\prod_{\sigma_e=-1}(z-a_e)$, and $V=\prod_{j=1}^h v_j$, its degree-$N$ polynomial is

$$
Q_V(z)=z^{N-p}P_+(z)
-(-1)^{N+q+1}\frac{V}{\prod_{\sigma_e=-1}a_e}P_-(z).
$$

The electric power sums are represented by its $N$ roots with weight $+1$ and the $h$ magnetic letters with weight $-1$. Their total weight is $n=N-h$, and their signed product is one. For positive $m<N-q$, Newton's identities give the root sum $\sum_{\sigma_e=+1}a_e^m$; for negative $-m$ with $m<N-p$, the inverse-root sum is $\sum_{\sigma_e=-1}a_e^{-m}$. Subtracting the magnetic letters gives an $O(h)$ low-mode bound. The fixed root annulus from that note handles the remaining modes: because they start at $m\ge(1-3\kappa)N$, a fixed enlargement of the moment radius absorbs the factor $N+h$. Thus the displayed $MhD^{|m|}$ ball is the appropriate actual mixed-model domain, rather than an assumption imported from fixed-flavor minors.

Give every initial letter its indicated sign and evolve

$$
\dot\eta_{e,t}=-u_{e,t},\qquad
\dot z_{\ell,t}=-2\pi z_{\ell,t}
\bigl[d_{c_t}(z_{\ell,t})-u_{0,t}\bigr].
$$

The signed moments satisfy $\dot p_m=-\mathcal V_m(c_t)$, and the signed product remains one. Every logarithmic letter displacement and every individual mass displacement is $O(h\epsilon/N)$. Summing over the $N+h$ letters gives

$$
|p_{\pm m}(t)-p_{\pm m}(0)|
\le C_\kappa h\epsilon\,mC_1^m.
$$

A fixed moment radius larger than $C_1$ closes the scaled-ball bootstrap for small $\epsilon$. The flow is holomorphic through root collisions because its identical letter equations preserve permutation symmetry. Equal-mass triples also remain equal: their evaluations $d(a_e)$ and oriented mass velocities coincide.

The inverse map from final to initial masses is near the identity on the fixed mass polydomain. Directional Cauchy bounds its derivative in the $\ell^\infty\to\ell^\infty$ operator norm by $O(h\epsilon/N)$. Since there are $3h$ mass coordinates, its determinant costs at most

$$
\exp\left(O\left(\frac{h^2\epsilon}{N}\right)\right).
$$

The point-evaluation moment coordinates introduce no additional Jacobian. The scalar characteristic weight costs at most $e^{C_\kappa Nh\epsilon}$. Therefore the completed inserted functional is bounded by this factor times the absolute initial magnetic-density bound on the slightly enlarged mass domain and the test-symbol norm. One can state this without a nonzero denominator: if $\mathcal M(\eta,y)$ includes the contact and meson factors of the actual inserted duality, the sufficient initial quantity is

$$
\int_{\Gamma_m^h}
\sup_{\|\eta'-\eta\|_\infty\le C_\kappa h\epsilon/N}
|\mathcal M(\eta',y)|\,|d^hy|.
$$

Uniform pointwise contour bounds, such as those in wall-multiple-action.md, control this quantity when their pole and tail margins persist. No lower bound on a signed hyperbolic integral is required.

The remaining physical condition is quantitative: the heavy source must possess the required small Fourier norm on an annulus containing both the flavor poles and the complete magnetic root alphabet, with the additional fixed margins above. The next section checks this condition on an interior physical wall domain. A compact-to-completed contour comparison remains separate.

## Sharp physical annulus

Fix $0<\rho<1/12$ and restrict the external real coordinates to

$$
\frac13-\rho\le |t_e|\le\frac12-\rho.
$$

Take $h/N\le\kappa_\rho$, where $\kappa_\rho$ is sufficiently small that $\kappa_\rho<1/7$ and the conditional-center displacement is at most $\rho/2$. In the notation of wall-multiple-action.md,

$$
r_e=\sigma_e(t_e-c)-\frac13,
\qquad |r_e|\le r_*:=\frac16-\frac\rho2,
\qquad H=\frac{3\pi^2}{\beta},\qquad B=Hr_*.
$$

All flavor letters and all magnetic letters on the padded physical contour lie between $e^{-B-O(1)}$ and $e^{B+O(1)}$. The roots of $Q_V$ fit the same annulus with another fixed additive logarithmic margin; the factor $5B$ in the coarse root bound of wall-multiple-action.md is unnecessary here.

Indeed, on $|z|=e^{B+L}$, the ratio of the first term of $Q_V$ to its second term satisfies

$$
\log\left|\frac{z^{N-p}P_+(z)}
{V P_-(z)/\prod_-a_e}\right|
\ge (N-h-2q)B+(N-q)L-O(h).
$$

On $|z|=e^{-B-L}$ the corresponding upper bound is

$$
\log\left|\frac{z^{N-p}P_+(z)}
{V P_-(z)/\prod_-a_e}\right|
\le -(N-h-2p)B-(N-p)L+O(h).
$$

The implicit constants are independent of $\beta,N,h$ and the chirality split. Since $p,q\le3h$ and $\kappa_\rho<1/7$, a fixed sufficiently large $L$ gives the two strict Rouché inequalities. This also works on a fixed complex mass neighborhood. Therefore one may choose all kernel and moment domains with

$$
R=e^{B+O(1)},\qquad D=e^{B+O(1)},\qquad R>D,
\qquad RD=e^{2B+O(1)}.
$$

The inverse requirement $R\ge7\max_e(|a_e|,|a_e|^{-1})$ adds only a fixed $\log7$ margin. All inverse and logarithmic-derivative constants remain uniform in $B$, because their proofs use ratios of radii. The only unbounded explicit factors in the Ward scalar are the masses $\delta_e=O(1+\beta^{-1})$.

## Physical Fourier estimate and initial completion

The exact modular coefficient estimates in [wall-continuation.md, equations (34)–(37)](wall-continuation.md) apply separately to each external flavor and to the unchanged central pair kernel. The slow central coefficient is $e^{-H/3}$, while a pair moment costs $RD=e^{2B+O(1)}$. Thus its available exponent is

$$
\frac H3-2B=H\rho.
$$

For a positive-wall flavor with displacement $r_e$, the light correction has directional coefficients of moduli $(e^{-H}/|a_e|)^m$ and $(e^{-H}|a_e|)^m$. The opposite heavy chiral has coefficients $e^{-H(2/3+r_e)m}$ and $e^{-H(1/3-r_e)m}$. Their negative-wall counterparts exchange the two directions. Weighting by the one-body radius $e^{B+O(1)}$ leaves at least the same positive margin $H\rho$. The transformed vector factors have a larger margin after retaining their exact external-vector polynomial and scalar as in wall-multiple-action.md.

There are $h$ one-body contributions and one common pair kernel. Hence, including every fixed finite number of required Fourier and mass derivatives,

$$
\epsilon_{\beta,\rho}
\le C_\rho\beta^{-P}e^{-c_\rho/\beta},
\qquad 0<c_\rho<3\pi^2\rho,
$$

with one-body norm $h\epsilon_{\beta,\rho}$ and pair norm $\epsilon_{\beta,\rho}$. A fixed independent complex perturbation of every mass changes only the $O(1)$ annular margins. On the scaled moment ball, the remaining periodic heavy insertion has logarithmic norm at most $CNh\epsilon_{\beta,\rho}$: its pair terms cost $O(h^2\epsilon)$, its $p_0=n$ contractions cost $O(N\epsilon)$, and its one-body and scalar terms cost at most $O(Nh\epsilon)$.

For the initial analytic equality, take all $3h$ physical masses in a fixed neighborhood with $\operatorname{Re}m_e\ge m_0>0$ and imaginary parts strictly between zero and one. The bounded trace graph of [wall-contour.md](wall-contour.md) avoids both chiralities: fundamental poles lie in the lower-left quadrant, antifundamental poles in the upper-right quadrant, while every nonzero graph coordinate lies in quadrant II or IV. The positive real mass margin makes the gamma recurrence loss independent of rank; there is no $h\log N$ loss from a shrinking pole gap.

The proof of that note's convergence estimate then has $3h$ gamma factors per coordinate. Its effective Gaussian margin is

$$
K-\frac{3h}{2}=N-3h>0.
$$

Writing $a_{\rm e}$ for the fixed real-strip width of the electric graph, the tail slope is bounded above by

$$
-\left[c_\kappa N a_{\rm e}-C h\right]\|y\|_1
$$

after a fixed-rank integrable prefactor is removed. Choose $a_{\rm e}=O(\beta^{-1})$ within the spare central Fourier strip. The exact source on the actual $n$-letter electric alphabet has slope $O(N\epsilon_{\beta,\rho})$, so it preserves a strict margin for sufficiently small $\beta$, uniformly for $h/N\le\kappa_\rho$. This supplies the initial convergent completed functional and the polynomial-approximation argument needed by the Ward equation. Rank-uniform control of its electric total variation is neither asserted nor used.

## Completed multiwall consequence

Continue from the preceding open mass domain to the physical masses along the common padded magnetic contour $\mathcal C_A^h$ of wall-multiple-action.md. Its central line is

$$
\operatorname{Im}y+\frac{\operatorname{Re}y}{\sqrt3}=0,
$$

and every physical magnetic pole line has left side $\pm(m+1/3)$. The central pole margin is at least $\sqrt3/6$; the two vertical tails have fixed horizontal padding. A sufficiently small fixed complex perturbation of every mass preserves these margins, including through coincidences of different pole families. The characteristic shifts $O(h\epsilon_{\beta,\rho}/N)$ lie in that neighborhood. Thus the same contour continues the characteristic integral; simultaneous straightening of all moving gamma divisors is unnecessary.

The contact and meson factors remain phase-preserving factors in this argument. Their change from the target physical masses to the characteristic initial masses is estimated only after the exact contact cancellation with the target light scalar. On the central segment, the gamma logarithmic derivatives are $O(1+A)$, and on a vertical tail they are $O(1+A+|s|)$, where $A=O(\beta^{-1})$ is the horizontal contour bound. Since there are $3h^2$ magnetic gamma factors, the small mass shift adds at most

$$
C\frac{h^3}{N}(1+A)\epsilon_{\beta,\rho}
+C\frac{h^2}{N}\epsilon_{\beta,\rho}\sum_j|s_j|
$$

to their logarithmic bound. The contact and meson shifts cost at most $Ch^2(1+A)\epsilon_{\beta,\rho}$. These terms preserve the magnetic tail margin and are dominated by the allowed transport error $CNh(1+A)\epsilon_{\beta,\rho}$. The mass Jacobian has the smaller bound already proved above.

Retain the external vector as the polynomial representative used in wall-multiple-action.md. Its norm remains $\exp[CNh(1+A)]$ on the enlarged moment domain and along the characteristic. Thus its existing $O(Nh/\beta)$ action cost is unchanged. Exact external–external elliptic pairs remain the external scalar factors from that note, including at their coincidences.

Combining these estimates with its equation (46), the full heavy-inserted completed model has the logarithmic upper bound

$$
-\frac{c_*}{b^2}
\left(N\sum_ed_e^2-U^2-Kh r_*^2\right)
+C\frac{h^2}{b^2}+C\frac{Nh}{b}
+Ch\log(2+b^{-1})+Nh\delta_{\beta,\rho},
$$

where $b=\beta/(2\pi)$, $c_*=3\sqrt3\pi/8$, $U=\sum_e\sigma_e d_e$, and

$$
\delta_{\beta,\rho}\le C_\rho\beta^{-P'}e^{-c_\rho/\beta}.
$$

The notation $r_*$ here bounds every physical wall displacement; the fixed contour padding changes only the displayed $O(Nh/b)$ term. Decrease $\kappa_\rho$ to absorb the $h^2/b^2$ error and then choose a sufficiently small fixed upper bound on $\beta$. The same positive action gap as in wall-multiple-action.md gives

$$
\boxed{\quad
|\mathfrak W^{\mathrm{comp,full}}_{N,h}(t_1,\ldots,t_h)|
\le \exp\left(-c_\rho\frac{Nh}{\beta^2}\right),
\qquad
1\le h\le\kappa_\rho N.
\quad}
$$

Here $\mathfrak W^{\mathrm{comp,full}}$ means the specified analytically continued hyperbolic completion with its exact finite-$\tau$ heavy modular insertion, the light and classical scalars, the exact external vector, and the exact external–external elliptic pairs. Pure phases and the already specified Weyl and induced-measure normalizations are as in wall-multiple-action.md. The constants are uniform over the indicated interior real external domain for sufficiently large $N$ and sufficiently small fixed $\beta$.

This consequence removes the heavy insertion from the list of obstacles for these completed multiwall configurations. It does not identify their continued completion with an original compact elliptic contribution, and it does not estimate the corresponding exterior chain. Those are independent requirements for using the result in the actual-index lower bound.
