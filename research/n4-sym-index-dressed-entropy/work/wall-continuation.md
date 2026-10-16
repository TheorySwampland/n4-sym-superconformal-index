# Semilinear continuation across the chiral wall

Date: 2026-10-17. The common-mass characteristic of [wall-transport.md](wall-transport.md) extends to the physical far-wall mass path if its magnetic contour and residues are transported together. A change of magnetic coordinate fixes the moving gamma divisor exactly. The resulting insertion is holomorphic at every magnetic pole, and its finite residue jets satisfy the same exponential-in-rank bound as its contour norm. Combining this with [wall-scalar.md](wall-scalar.md) preserves the negative action of order \(N/\beta^2\).

For a fixed interior wall interval, the exact physical modular coefficients satisfy the required smallness estimate on enlarged annuli. The constants in the transport need not grow exponentially with the annulus radius: multiplicative annular margins control the divided difference, and only explicit mass factors produce a polynomial loss in \(\beta^{-1}\). This gives an upper bound for the analytic continuation of the full completed semilinear wall functional. No lower bound, compact-core identification, or compact-exterior estimate is asserted.

## Completed functional and statement

Put
\[
n=N-1,\qquad
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},\qquad
t=\frac13+s,\qquad c=-\frac tn,
\]
\[
d=t-c=\frac{Nt}{n},\qquad r=s-c=d-\frac13,
\qquad \mu=\frac{2i}{3}-\frac{ir}{\tau}.
\tag{1}
\]
The real physical path can be written
\[
\mu=-a+i\left(\frac23+\frac a{\sqrt3}\right),
\qquad a=\frac{3r}{4b}.
\tag{2}
\]
Let \(Z_n^{\mathrm{tr}}\) have the delta-function trace normalization of [wall-duality.md](wall-duality.md). Its electric level is \(n-1/2\), and its magnetic Gaussian coefficient is \(\kappa=n-3/2\).

Write the full remaining modular insertion as
\[
e^{A_N(z;\mu)+R_B(x;\mu)},\qquad
R_B=\sum_jx_jB_j(z;\mu),\qquad \sum_jx_j=0.
\tag{3}
\]
Here \(B\) is projected to zero sum. The periodic part includes the external hyperbolic vector polynomial after extracting its scalar \(e^{2\pi iNt/\tau}\). It also includes the transformed theta, heavy-gamma, light \(E_\tau\), Cartan, and Pochhammer products. As in wall-transport.md, a chosen normally convergent power-sum expression specifies the periodic symbol.

Start with the completed functional in its one-sided pole-safe domain. Continue that functional along (2), with the magnetic contour prescribed below; denote the result by
\[
\mathfrak J_N(\mu)
=\left(Z_n^{\mathrm{tr}}[e^{A_N+R_B}]\right)^{\mathrm{cont}}.
\tag{4}
\]
This definition does not identify a fixed far-wall electric contour with the original compact elliptic core.

Retain the external and light scalars by setting
\[
\mathfrak W_N(t)
=\exp\left\{
\frac{\pi iN^2t^2}{n\tau^2}+\frac{2\pi iNt}{\tau}
+\pi i\left[\frac{3n}{2}(\mu-i)^2+\frac n4\right]
\right\}\mathfrak J_N(\mu).
\tag{5}
\]
Fix \(0<\rho<1/12\) and
\[
-\rho\le s\le\frac16-\rho.
\tag{6}
\]
For sufficiently small fixed \(\beta\), and sufficiently large \(N\), the full completed continuation satisfies
\[
\boxed{
|\mathfrak W_N(t)|
\le K_{\beta,\rho}n^2
\exp\left[
-\frac{3\sqrt3\pi^3(1/3-\rho)^2}{2\beta^2}N
+\frac{3\pi^2}{2\beta}N
+N\delta_{\beta,\rho}
\right],
}
\tag{7}
\]
where
\[
\delta_{\beta,\rho}
\le C_\rho\beta^{-P}e^{-c_\rho/\beta}
\tag{8}
\]
for fixed positive constants \(P,c_\rho\). The constant \(K_{\beta,\rho}\) and the eventual rank threshold may depend on fixed \(\beta\), but not on \(s\). In particular, (7) is \(e^{-cN/\beta^2}\) for all sufficiently large ranks at each sufficiently small fixed \(\beta\).

The proof below first establishes continuation for general small analytic source kernels. It then checks the physical Fourier margin needed for (8). No relative estimate against a possibly vanishing continued pure integral is used.

## Characteristic with a moving divisor

Use \(T\in[0,1]\) for the insertion evolution parameter. The all-orders construction in wall-transport.md starts with
\[
J_T(F;\mu)=Z_n^{\mathrm{tr}}[e^{TR_B}F]
\]
and gives a virtual-alphabet characteristic with initial mass \(\mu_0\). The letters initially consist of the \(N\) roots of
\[
z^{N-3}(z-A)^3-(-1)^{N+1}v,
\qquad A=e^{-2\pi\mu_0},\qquad v=e^{2\pi y},
\tag{9}
\]
with weight \(+1\), together with the extra letter \(v\), of weight \(-1\). The characteristic is symmetric and holomorphic at root collisions.

Write \(\mu_T(\mu_0,y)\) for its final mass, \(p(T)\) for the signed moments, and \(G_T\) for its scalar transport coefficient. On fixed enlarged analytic domains, a source norm \(\epsilon\) gives
\[
\mu_T-\mu_0=O(\epsilon/N),\qquad
\partial_{\mu_0}\mu_T=1+O(\epsilon/N),\qquad
\partial_y\mu_T=O(\epsilon/N).
\tag{10}
\]
The logarithmic letter displacement is \(O(\epsilon/N)\). The periodic scalar bound, with the mass dependence displayed, is
\[
|G_T|\le CN(1+|\mu|)\epsilon.
\tag{11}
\]
The norm and domain dependence of these constants are addressed below. For now the mass domain is compact.

For fixed target mass \(\mu\), solve \(\mu_T(\mu_0,y)=\mu\). The characteristic formula is
\[
J_T(F;\mu)=\int
\frac{\mathcal C_n(\mu_0)}{\partial_{\mu_0}\mu_T}
e^{\pi i\kappa y^2-3\pi i\mu_0y}
\Gamma_h(i-\mu_0-y)^3
e^{-\int_0^T G_u\,du}F(p(T),\mu)\,dy,
\tag{12}
\]
initially in the one-sided domain. Here the exact contact factor is
\[
\mathcal C_n(\mu)=\zeta^{n(n-1)}e^{i\pi/4}
\exp\left\{\pi i\left[
-\frac32(n+1)\mu^2+3ni\mu-\frac12(n^2-3n+1)
\right]\right\}.
\tag{13}
\]
The gamma poles in (12) solve \(y+\mu_0(y)=i(m+1)\). Their small displacement must be retained near a residue cycle.

## Fixed-pole coordinate

Define
\[
q=y+\mu_0(T,\mu,y)-\mu,\qquad
\Delta_T(q)=\mu_0(T,\mu,y(q))-\mu.
\tag{14}
\]
The functions \(\mu_0-\mu\) and its first derivative are \(i\)-periodic in \(y\), holomorphic on a larger strip, and \(O(\epsilon/N)\). Thus (14) is biholomorphic between nested strips and obeys \(q(y+i)=q(y)+i\). In particular \(\Delta_T\) is also \(i\)-periodic.

The light factor is now exactly
\[
\Gamma_h(i-\mu_0-y)^3=\Gamma_h(i-\mu-q)^3.
\tag{15}
\]
Let
\[
\mathsf A=\partial_{\mu_0}\mu_T,\qquad
\mathsf B=\partial_y\mu_T,
\]
where the partial derivatives precede inversion of the mass map. Implicit differentiation gives \(\partial_y\mu_0=-\mathsf B/\mathsf A\). Therefore the mass and coordinate Jacobians combine to
\[
\frac1{\partial_{\mu_0}\mu_T}\frac{dy}{dq}
=\frac1{\mathsf A-\mathsf B}
=1+O(\epsilon/N).
\tag{16}
\]

The contact and Gaussian shifts have an exact cancellation. Substituting \(y=q-\Delta_T\) and \(\mu_0=\mu+\Delta_T\) into their ratio gives
\[
\boxed{
\frac{\mathcal C_n(\mu_0)}{\mathcal C_n(\mu)}
\frac{e^{\pi i\kappa y^2-3\pi i\mu_0y}}
{e^{\pi i\kappa q^2-3\pi i\mu q}}
=\exp\left\{-\pi in\left[
(2q+3\mu-3i)\Delta_T+\frac12\Delta_T^2
\right]\right\}.
}
\tag{17}
\]
Consequently (12) becomes
\[
\boxed{
J_T(F;\mu)=\mathcal C_n(\mu)
\int_{\mathcal C(\mu)}M_{n,\mu}(q)\,\Lambda_T(q)\,dq,
}
\tag{18}
\]
where
\[
M_{n,\mu}(q)=e^{\pi i\kappa q^2-3\pi i\mu q}
\Gamma_h(i-\mu-q)^3,
\tag{19}
\]
\[
\Lambda_T(q)=
\frac{F(p(T),\mu)}{\mathsf A-\mathsf B}
\exp\left\{-\int_0^T G_u\,du
-\pi in\left[(2q+3\mu-3i)\Delta_T+\frac12\Delta_T^2\right]\right\}.
\tag{20}
\]
Every factor in (20) is holomorphic at the gamma poles. No quotient of gamma functions is estimated near a pole or zero.

On the bounded real strip, (10)–(11) imply
\[
|\Lambda_T(q)|
\le C\|F\|_{\mathrm{ps}}
\exp\left[CN(1+|\mu|)\epsilon+C\epsilon|q|\right].
\tag{21}
\]
For the chosen power-sum representative, all factors other than the explicit \(q\Delta_T\) term are periodic. One can also record
\[
\Lambda_T(q+i)=\Lambda_T(q)e^{2\pi n\Delta_T(q)}.
\tag{22}
\]
Thus its extra growth along an imaginary ladder is only \(e^{O(\epsilon)}\) per step, rather than \(e^{O(N\epsilon)}\) per step.

## Continued contour and residue jet

Use the same continued \(q\)-cycle as in wall-scalar.md. Its poles are fixed at
\[
q_m=i(m+1)-\mu
=a+i\left(m+\frac13-\frac a{\sqrt3}\right),
\qquad d_m=3(m+1).
\tag{23}
\]
They cross the fixed \(\pi/6\) tilt at \(a=(\sqrt3/2)(m+1/3)\). For negative \(a\), no pole crosses. For positive \(a\), analytic continuation equals a reference contour integral plus the positively oriented residues already specified in wall-scalar.md.

Choose the reference contour with bounded real part and vertical tails outside the real parts of every pole on the compact mass path. Near a crossing, fixed small detours in the first quadrant stay uniformly separated from the pole and retain strict Gaussian decay. The inverse image under (14) specifies the cycle in the original \(y\)-coordinate. It is a pole-safe homotopy from \(T=0\), including the small moving residue circles. This is how the mass characteristic transports the cycle, rather than discarding its pole motion.

The extra tail factor in (21) is harmless. On a vertical tail \(\operatorname{Re}q=\pm L\), the gamma modulus grows at most as \(e^{C_{\beta,\rho}|\operatorname{Im}q|}\), while the magnetic Gaussian decays as \(e^{-2\pi\kappa L|\operatorname{Im}q|}\). Its convergence and the contour estimate persist for sufficiently large rank.

For a crossed pole put
\[
H_m(q)=(q-q_m)^{d_m}\Gamma_h(i-\mu-q)^3.
\tag{24}
\]
It is holomorphic on a fixed-radius disk around \(q_m\). At each fixed \(\beta\), only finitely many \(m=O(\beta^{-1})\) can cross. On slightly enlarged disks, (21) and Cauchy estimates give, for every required derivative,
\[
\left|\partial_q^j[H_m(q)\Lambda_T(q)]_{q=q_m}\right|
\le C_{\beta,\rho,j}
\|F\|_{\mathrm{ps}}
e^{CN(1+|\mu|)\epsilon}.
\tag{25}
\]
Their order and the constants may depend on fixed \(\beta\), but no new power of \(N\) is introduced by the insertion jets.

Writing \(F_n(q)=\pi i\kappa q^2-3\pi i\mu q\), Leibniz expansion of
\[
\operatorname{Res}_{q_m}(M_{n,\mu}\Lambda_T)
=\frac1{(d_m-1)!}
\partial_q^{d_m-1}
\left[e^{F_n(q)}H_m(q)\Lambda_T(q)\right]_{q=q_m}
\]
therefore yields
\[
\boxed{
\left|\operatorname{Res}_{q_m}(M_{n,\mu}\Lambda_T)\right|
\le C_{\beta,\rho}\,n^{3m+2}\|F\|_{\mathrm{ps}}
e^{\operatorname{Re}F_n(q_m)+CN(1+|\mu|)\epsilon}.
}
\tag{26}
\]
The polynomial rank power is exactly the one of the uninserted pole.

The equality in (18) first holds on the open one-sided mass domain by wall-transport.md. Its right side, with these continued cycles, is analytic along the physical path and supplies its continuation. The source and virtual-alphabet flow are holomorphic on a common neighborhood. Finite Fourier sources and periodic polynomial insertions give the identity directly; normally convergent sources and periodic analytic insertions follow by approximation on the enlarged domains. This does not require a uniformly pole-free electric product contour for negative \(\operatorname{Re}\mu\).

## Scale of the analytic domain

The far-wall mass has \(|\mu|=O(\beta^{-1})\), so a compact-domain theorem alone would not prove that its error is small compared with the scalar gap. The following domain choices keep the relevant constants explicit.

Set
\[
H=\frac{3\pi}{2b}=\frac{3\pi^2}{\beta},\qquad
r_*=\frac16-\frac\rho2.
\tag{27}
\]
For (6) and \(n\ge1/\rho\), one has \(|r|\le r_*\). Hence
\[
e^{-Hr_*}\le|A|\le e^{Hr_*}.
\]
Use a bounded magnetic contour in \(|\operatorname{Re}q|\le Hr_*/(2\pi)+L_0\), with a fixed additive margin. Its \(v\)-annulus has
\[
e^{-Hr_*-\ell}\le|v|\le e^{Hr_*+\ell}
\tag{28}
\]
for a fixed \(\ell\).

All roots of (9) lie in
\[
e^{-Hr_*-L}<|z|<e^{Hr_*+L}
\tag{29}
\]
for a sufficiently large fixed \(L>\ell\) and \(N\ge7\). The upper-boundary estimate follows from \(|z-A|\ge|z|/2\). On the lower boundary, the polynomial-to-constant ratio is at most
\[
8\exp\left[-(N-5)Hr_*-(N-3)L+\ell\right]<1.
\tag{30}
\]
Thus no estimate involving \(|A|^3\) in a rank-independent inner radius is needed. Both \(A\) and \(z_c=A(1-3/N)\) lie inside slightly enlarged versions of (29), with fixed multiplicative margins.

Newton identities, followed by the same high-mode estimate as in wall-symbol.md, give a power-sum ball
\[
|p_{\pm m}|\le M D^m,\qquad
D=e^{Hr_*+O(1)},\qquad p_0=n,
\tag{31}
\]
with fixed \(M\). Choose the kernel annulus and each nested power-sum ball by further fixed multiplicative factors. The largest pair-mode weight is then
\[
R_zD=e^{2Hr_*+O(1)}.
\tag{32}
\]
These domains also include the residue circles and a fixed complex mass neighborhood; their extra widths alter only the \(O(1)\) term in (32).

The divided-difference estimate is uniform in the large scale of the annulus. In the notation of wall-transport.md,
\[
d_b(z)=-\frac1{2\pi iN}
\frac{z-A}{z-z_c}\,[b(z)-b(z_c)].
\tag{33}
\]
On either annular boundary, \(|(z-A)/(z-z_c)|\) is bounded by a constant depending only on the multiplicative margin. The removable singularity at \(z_c\) and the maximum principle therefore give \(\|d_b\|\le C\|b\|/N\), independently of \(|A|\). Laurent coefficient estimates between nested multiplicative annuli give the same bound for logarithmic derivatives and contractions. The exceptional \(p_0=n\) term is still compensated by \(1/N\).

The common-mass derivatives have the same property: \(\partial_\mu A=-2\pi A\), and the annular margins scale with \(A\). Cauchy estimates on a fixed additive mass neighborhood control the symmetric initial moments and the source. The resolvent norm, characteristic existence time, and Jacobian bounds consequently have constants independent of the radius in (29). The only unbounded mass factor in the transport scalar is explicit in \(-n(\mu-i)\lambda\), giving (11). In particular, it costs \(1+\beta^{-1}\), rather than an unspecified exponential in \(\beta^{-1}\).

## Physical Fourier margin

Let \(h=e^{-2\pi i/\tau}\), so \(|h|=e^{-H}\). The slow central-chiral coefficient has modulus \(e^{-H/3}\); its complementary coefficient has modulus \(e^{-2H/3}\). The exact core coefficients are those in [cardy-lower.md, equation (19)](cardy-lower.md). Their \(m\)-derivative introduces only a polynomial factor in \(\beta^{-1}\) and Fourier degree.

The directional one-body factors can be read directly from the exact modular products. At the core center their moduli are
\[
\begin{array}{c|cc}
\text{factor} & z^m\text{ coefficient} & z^{-m}\text{ coefficient}\\ \hline
\text{light }E_\tau & (|h|/|A|)^m & (|h||A|)^m\\
\text{heavy opposite chiral} & e^{-H(2/3+r)m} & e^{-H(1/3-r)m}.
\end{array}
\tag{34}
\]
The denominators \(1-h^m\) are uniformly bounded away from zero. Constant coefficients have the same geometric bounds, with polynomial factors coming from the linear arguments of the exact \(\psi\) series. The external vector polynomial has the convergent logarithm
\[
\log\prod_j(1-\eta z_j)^2
=-2\sum_{m\ge1}\frac{\eta^m}{m}p_m,
\qquad |\eta|=e^{-H(1/3+r)}.
\tag{35}
\]
Its remaining transformed theta factors carry at least one extra \(h\)-factor and have a larger margin.

After weighting the core pair modes by (32), their slowest decay exponent is
\[
H\left(\frac13-2r_*\right)=H\rho.
\tag{36}
\]
The heavy negative mode in (34), weighted by the enlarged one-body radius, has the same worst bound. Every other mode in (34)–(35), and every transformed vector factor, has at least this margin. All fixed extra annular widths merely contribute \(e^{O(m)}\).

It follows that the semilinear source norm, including any fixed finite number of Fourier and mass derivatives needed by the transport, satisfies
\[
\epsilon_{\beta,\rho}
\le C_\rho\beta^{-p}e^{-c_\rho/\beta},
\tag{37}
\]
with \(c_\rho>0\). For example, any \(c_\rho<3\pi^2\rho\) is allowed after reducing the upper bound on \(\beta\). The nonconstant periodic kernel obeys the same estimate on (31). Its retained scalar term has size at most \(CN\epsilon_{\beta,\rho}\), after enlarging the polynomial factor in (37). Thus
\[
\|e^{A_N}\|_{\mathrm{ps}}
\le\exp[CN\epsilon_{\beta,\rho}].
\tag{38}
\]
Equations (11), (21), and (38) produce (8), absorbing the extra factor \(1+\beta^{-1}\) into \(P\). This checks the physical source on the magnetic symbol domain. On the initial electric domain, the separate convergence and strict tail slope condition are those already established in wall-contour.md and wall-transport.md; subsequent negative-real-mass values are supplied by analytic continuation (18).

## Combination with the scalar gap

Multiplying (18) by the external and light factors in (5), the contact cancellation is exactly the one in wall-scalar.md. Up to a phase, the scalar outside the fixed-pole magnetic integral is
\[
\mathcal S_N(t)
=\frac{\pi iN^2t^2}{n\tau^2}
+\frac{2\pi iNt}{\tau}-\frac{3\pi i}{2}\mu^2.
\tag{39}
\]
At a crossed pole, the exact real action is
\[
\begin{aligned}
\operatorname{Re}[\mathcal S_N(t)+F_n(q_m)]
={}&-\frac{3\sqrt3\pi}{8b^2}
\left(\frac{2Nt}{3}-\frac n9\right)\\
&+\frac{3\pi}{2b}
\left[\frac{2Nt}{3}+\frac n9-nrm\right].
\end{aligned}
\tag{40}
\]
Every crossed pole has \(r>0\). Its height therefore improves the action. The ordinary saddle scalar has
\[
\operatorname{Re}\mathcal S_N(t)
=-\frac{3\sqrt3\pi}{8b^2}\frac{N^2t^2}{n}
+\frac{3\pi Nt}{2b}-\sqrt3\pi a^2-2\pi a,
\tag{41}
\]
and the last two terms are at most \(\pi/\sqrt3\).

For (6), write \(t_-=1/3-\rho\). Once \(n/9\ge Nt_-^2\), the leading gap of both (40) and (41) is at least
\[
\frac{3\sqrt3\pi^3t_-^2}{2\beta^2}N.
\tag{42}
\]
Their positive \(\beta^{-1}\) terms are at most \(3\pi^2N/(2\beta)\). The reference-contour estimate contributes only a compact-parameter prefactor and the error in (8).

Finally, the exact difference of the uninserted pole rates is
\[
\operatorname{Re}F_n(q_m)-\operatorname{Re}F_n(q_0)
=-2\pi nam.
\tag{43}
\]
In the finitely many crossing neighborhoods, every included residue has \(a\) bounded below by a positive constant. Therefore (43) absorbs the additional \(n^{3m}\) in (26) for all higher poles. The insertion error in (25) is common to this finite family. The total residue prefactor can consequently be bounded by \(K_{\beta,\rho}n^2\). This proves (7).

The marked-outlier measure remains \(i/(\tau\sqrt N)\), and the central pure-sector modulus is \(\sqrt N\). Summing over the \(N\) possible outlier labels leaves only \(|\tau|^{-1}\); integration over the finite interval (6) adds a bounded length. Neither changes the exponential conclusion.

## Scope and endpoint

The bound includes the complete semilinear modular insertion, its transported gamma divisor, and every magnetic residue crossed along the fixed interior physical path. The proof uses upper estimates only. It remains valid if the continued integral vanishes by cancellation.

The restriction away from \(s=1/6\) supplies the symmetric-annulus margin in (36). Directional annuli offer a sharper continuation: for \(r\ge0\), positive letter radii can scale as \(e^{Hr}\), while inverse-letter radii remain bounded for sufficiently large rank. The core pair weight then costs \(e^{Hr}\), leaving the larger gap \(H(1/3-r)\). The analogous choice is reversed for \(r<0\). This is not needed for the interior theorem (7); no endpoint claim is used there.

The remaining application to the original elliptic index still requires a compact-contour connection with a controlled exterior. Analytic continuation of a completed functional is not that connection. The present result removes the full insertion and moving magnetic poles as obstructions to the completed one-outlier upper bound; it does not finish the actual-index lower-bound argument.

## Product-completion limitation

There is a valid physical product-contour construction, but its direct magnetic absolute estimate does not supply the missing compact comparison. For \(\theta=\pi/6\), \(\sigma=e^{-i\theta}\), and \(u=\sigma^{-1}x\), the electric poles along (2) are
\[
u_m=\frac{2a}{\sqrt3}+\frac{m+2/3}{2}
-i\frac{\sqrt3}{2}(m+2/3).
\tag{44}
\]
Thus the finite rectangles \(|\operatorname{Im}u|\le\eta<1/\sqrt3\) are uniformly pole-free. Their FI shifts and endpoint curtains are the exact chains of [wall-boundary.md](wall-boundary.md). Likewise, a product completion that follows the straight electric ray until its real part exceeds \(\max(|a|,R\cos\theta)\) by a fixed margin, then turns vertically, crosses no light pole. Its exterior includes the straight bridges from the actual compact endpoint \(R\), as well as the vertical tails. Polynomial and coefficientwise semilinear identities admit this homotopy; the full insertion still requires the bounded-contour analytic-continuation argument, rather than a direct deformation of an exponentiated Fourier series along an unbounded ray.

The obstruction appears in the signed minor estimate after releasing \(j\) electric coordinates. Its ranks are \(m=N-h\), \(h=j+1\), with three flavors and fixed level \(K=N-3/2\). A common magnetic contour with downslant central segment \(y=x-ix/\sqrt3\) and vertical ends beyond \(a\) is pole-safe along the entire physical path. However, for \(L=e^{i\pi/6}\ell\),
\[
\left|e^{\pi iKy^2+3\pi y+\pi iLy}\right|
=\exp\left[\frac{2\pi K}{\sqrt3}x^2+3\pi x\right]
\tag{45}
\]
on that segment. The FI coupling has modulus one. At \(x=a\), the gamma argument is exactly \(i-\mu-y=i/3\), so it supplies no compensating quadratic mass suppression. For every fixed \(h\) and \(a>0\), choose \(h\) disjoint intervals of width \(O(N^{-1})\) around distinct \(x_j=a-O_h(N^{-1})\). The gamma factors are bounded below, while the Vandermonde and measure lose only powers of \(N\). Therefore the absolute magnetic norm itself obeys
\[
\frac1{h!}\int_{\Gamma_{\downarrow}^h}
\left|\prod_{\alpha=1}^hM_L(y_\alpha)D_h(y)^2\right|
|d^hy|
\ge c_{a,h}N^{-h^2}
\exp\left[\frac{2\pi K}{\sqrt3}h a^2\right].
\tag{46}
\]
In particular, this cost cannot be improved to \(e^{O(h^2a^2)}\) by a sharper pointwise estimate on the same contour.

The exact pre-FI contact factor of [wall-minor.md, equation (5)](wall-minor.md) confirms that its leading mass cost is not canceled. On the physical path,
\[
\log|\mathcal P_{m,h}(L)|
=-\sqrt3\pi K a^2+\pi(K-3h)a
-\frac{\sqrt3\pi}{8}\ell^2+\frac{\sqrt3\pi}{4}\ell.
\tag{47}
\]
Adding the original \(n=N-1\) light-extraction scalar from (5) leaves
\[
\frac{\sqrt3\pi}{2}a^2-\pi(3h+1/2)a
-\frac{\sqrt3\pi}{8}\ell^2+\frac{\sqrt3\pi}{4}\ell,
\tag{48}
\]
with no negative \(Nh a^2\) term. Relative to the rank-one completed estimate, the common-contour absolute bound consequently adds a leading cost of order \(Nj a^2\). Compact exterior coordinates provide damping of order \(NjR^2\). If \(R\asymp\delta_{\rm cmp}/\beta\) and \(a\gg R\), this damping does not absorb the mass cost. Choosing \(j\le\kappa N\) with small \(\kappa\) does not repair the comparison: both terms are linear in \(Nj\), and the issue already occurs at fixed \(j\). The finite FI Gaussian in (47) does not change this conclusion. Thus the product-contour identities are useful, but this proposed far-wall absolute-minor estimate does not prove an actual compact upper bound.

Away from the light wall on the entire compact strip, a different local completion remains plausible. Treating that light factor as heavy gives the exact signed Chern--Simons level \(N-3\), as in [contour-tail.md](contour-tail.md). The completed periodic sectors at ranks \(N-1\) and \(N-2\) then vanish; the first potentially nonzero exterior minor occurs after two rank releases. A chamber-specific bounded completion can stay wholly on the compact side of the light pole line, so it need not be identified with the full hyperbolic straight-ray completion used above. The scalar action retains the far-cell gap of [wall-action.md](wall-action.md). There is no immediate pole or rank obstruction to this alternative, but its compact trace/FI comparison and full semilinear exterior estimate have not been proved here.
