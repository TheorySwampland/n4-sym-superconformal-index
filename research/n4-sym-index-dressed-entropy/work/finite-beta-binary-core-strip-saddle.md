# The signed binary-core strip integral

Date: 2026-10-20. The complete binary lift packet of a uniform folded core has a nonzero one-outlier strip integral at the actual finite regulator. Its two leading saddles are exactly \(u=\pm1/2\), and their phases agree. The result remains stable after all \(2^K\) core boxes are integrated with polynomial width \(N^{-5}\). This is an actual signed physical subcurrent, with no omitted binary lift or source mode. The cap and the remaining full core integral are outside this theorem.

The calculation uses the [exact affine pair form](finite-beta-affine-pair-normal-form.md) and the binary lift interface of [the fixed-population insertion](finite-beta-many-outlier-local-insertion.md). It goes beyond the finite representation in [the core-lift norm](finite-beta-core-lift-isogeny-norm.md) by evaluating its strip integral and proving core-box stability. The new result awaits independent review.

## Full source

Let

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},\qquad K=N-1.
\tag{1}
$$

Retain the complete physical pair \(W_N\) and its multiplier \(R_N\), so that

$$
W_N(px)=R_N(x)W_N(x),\quad
R_N(px)=R_N(x),\quad
R_N(x^{-1})=R_N(x)^{-1},\quad R_N(1)=-1.
\tag{2}
$$

The affine pair factorization is

$$
W_N(p^x)
=c_N\exp[i\pi x^2+x h_N(w)+v_N(w)](2\sin\pi x)^2,
\qquad w=e^{2\pi ix},
\tag{3}
$$
$$
c_N=e^{2S_{\delta_N}-i\pi/6},\qquad
h_N(w)=\sum_{n\ge1}C_{n,N}(w^n-w^{-n}),\qquad
v_N(w)=\sum_{n\ge1}V_{n,N}(w^n+w^{-n}).
\tag{4}
$$

The coefficients, parameter branches, and scalar \(S_\delta\) are explicit in the affine pair note. In particular,

$$
R_N(p^x)=-w e^{h_N(w)}.
\tag{5}
$$

Write

$$
\epsilon=e^{-\pi\sqrt{15}/2}<0.003.
$$

The established coefficient estimate gives, uniformly along the actual regulator sequence,

$$
|C_{n,N}|\le
\frac{6\epsilon^n}{n(1-\epsilon^5)}.
\tag{6}
$$

All subsequent Fourier sums converge normally on fixed annuli containing the unit circle. No first-mode replacement is made.

Define the even primitive

$$
P_N(u)=
\sum_{n\ge1}\frac{C_{n,N}}{2\pi i n}
\left(e^{2\pi inu}+e^{-2\pi inu}\right),
\qquad
P_N'(u)=h_N(e^{2\pi iu}).
\tag{7}
$$

The full lift factor can be divided by its known simple zero:

$$
J_N(w)=\frac{1-w e^{h_N(w)}}{1-w}.
\tag{8}
$$

The quotient is continued at \(w=1\). It is holomorphic and nonzero on a fixed annulus. More explicitly, for \(1/2\le|w|\le2\), (6) gives

$$
|h_N(w)|\le
\frac{12}{1-\epsilon^5}
\sum_{n\ge1}\frac{(2\epsilon)^n}{n},
$$
$$
\left|\frac{h_N(w)}{w-1}\right|
\le
\frac{12}{1-\epsilon^5}
\sum_{n\ge1}(2\epsilon)^n.
\tag{9}
$$

Using \(|w|\le2\) in (8), these bounds imply \(|J_N(w)-1|<0.2\). Hence

$$
g_N(w):=\log J_N(w)
\tag{10}
$$

has a single analytic branch given by the power series of \(\log(1+(J_N-1))\) throughout that annulus. Let its constant Laurent coefficient be

$$
g_{0,N}=\frac1{2\pi}\int_0^{2\pi}g_N(e^{i\theta})\,d\theta.
\tag{11}
$$

This is an explicit, convergent scalar of the complete source. It is not a free normalization. The companion [elliptic-root calculation](finite-beta-one-lift-elliptic-root.md) also gives a closed theta expression for \(e^{g_{0,N}}\), together with the two other roots of \(1+R_N\); their numerical locations are unnecessary for this proof.

## The complete binary packet

Fold the core to

$$
s_j=\frac{j+1/2}{K},\qquad
\widetilde w_j=p^{s_j},\qquad 0\le j<K.
\tag{12}
$$

At this grid every core-only Bethe factor is one. Therefore every binary core lift \(s_j\mapsto s_j-\eta_j\), \(\eta_j\in\{0,1\}\), has the same core-core pair weight. Summing all its one-outlier interactions gives exactly

$$
H_{K,N}(u)
:=
\prod_{j=0}^{K-1}
\left[
W_N(p^{u-s_j})+
W_N(p^{u-s_j+1})
\right].
\tag{13}
$$

Thus the full conditional strip integral of the binary core packet is

$$
\mathfrak B_{K,N}
=-\frac{L}{2\pi i}\int_{-1}^{1}H_{K,N}(u)\,du.
\tag{14}
$$

The minus sign records the physical strip orientation \(u:1\to-1\). All core lifts and the outlier remain on the legal product strip; the coupled correction vanishes there.

There is an exact reflection identity. If
\(G_N(x)=W_N(p^x)+W_N(p^{x+1})\), then

$$
G_N(-1-x)=G_N(x).
\tag{15}
$$

Pairing \(s_j\) with \(1-s_j\) proves

$$
H_{K,N}(-u)=H_{K,N}(u).
\tag{16}
$$

The same finite product also obeys

$$
H_{K,N}(u+1/K)
=R_N(p^{u+1/(2K)})H_{K,N}(u).
\tag{17}
$$

These identities keep the exact finite-regulator source and the whole binary sum.

## Uniform reduction on the strip

The unlifted core source is

$$
F_{0,K,N}(u)=\prod_{j=0}^{K-1}W_N(p^{u-s_j}).
$$

Three elementary midpoint identities give its asymptotic uniformly on a fixed complex neighborhood of the real strip:

$$
\prod_j(2\sin\pi(u-s_j))^2=4\cos^2(\pi Ku),
\tag{18}
$$
$$
\sum_j(u-s_j)^2
=K(u^2-u+1/3)-\frac1{12K},
\tag{19}
$$
$$
\sum_j(u-s_j)h_N(e^{2\pi i(u-s_j)})
=KP_N(u)+r_{K,N}(u),\qquad
r_{K,N}=O(K^{-1}).
\tag{20}
$$

Every fixed derivative of the remainder in (20) is also \(O(K^{-1})\). To see this, for \(n\notin K\mathbb Z\),

$$
\sum_{j=0}^{K-1}s_j e^{-2\pi ins_j}
=-\frac1{2i\sin(\pi n/K)}.
\tag{21}
$$

The paired \(n,-n\) contribution is consequently

$$
\frac{C_{n,N}}{2i\sin(\pi n/K)}
\left(e^{2\pi inu}+e^{-2\pi inu}\right).
$$

For \(n\le K/2\), replace \(1/(2i\sin(\pi n/K))\) by \(K/(2\pi in)\), with error \(O(n/K)\). All larger modes, including multiples of \(K\), have exponentially small total contribution by (6). The periodic \(v_N\) sum likewise contains only multiples of \(K\), and is exponentially small.

On the other hand, the exact division (8) gives

$$
\prod_j[1+R_N(p^{u-s_j})]
=
(1+e^{2\pi iKu})
\exp[Kg_{0,N}+O(Ke^{-cK})].
\tag{22}
$$

Here \(\prod_j(1-e^{2\pi i(u-s_j)})=1+e^{2\pi iKu}\), and midpoint sampling of the analytic Laurent series of \(g_N\) retains only its multiples of \(K\). The remainder and its fixed derivatives are exponentially small on a smaller fixed neighborhood.

Combining (18)--(22), without dividing by any vector zero, gives

$$
\boxed{
H_{K,N}(u)
=
8c_N^K
e^{K(g_{0,N}+i\pi/3)-i\pi/(12K)}
\cos^3(\pi Ku)\,
e^{K[i\pi u^2+P_N(u)]}
a_{K,N}(u),}
\tag{23}
$$

where \(a_{K,N}=1+O(K^{-1})\), with the same bound for every fixed analytic derivative. This is a uniform multiplicative analytic factorization through the zeros of the cosine.

The extra cosine in (23) is the effect of the complete binary core sum. It changes the actual strip saddle; replacing this factor by its value at the triangular-core saddle would give the wrong asymptotic.

## The actual saddle and its sign

The real part of \(P_N\) has strict global maxima at the half-integers. This fact follows from the full coefficient bound and the physical first coefficient, rather than from a numerical fit.

At \(\delta=0\), the exact dual parameters give

$$
C_{1,0}
=
\frac{-i\epsilon-2\epsilon^2-\epsilon^4-2i\epsilon^3}
{1+i\epsilon^5},
\qquad
|C_{1,0}+i\epsilon|<3\epsilon^2.
\tag{24}
$$

Equation (6) gives

$$
\sum_{n\ge2}n|C_{n,0}|
\le
\frac{6\epsilon^2}{(1-\epsilon)(1-\epsilon^5)}.
\tag{25}
$$

Normal analyticity in \(\delta_N\to0\) therefore implies, for all sufficiently large \(N\),

$$
-\operatorname{Im}C_{1,N}
-\sum_{n\ge2}n|C_{n,N}|
\ge\frac{\epsilon}{2}.
\tag{26}
$$

For real \(u\), the elementary inequality

$$
|\cos(2\pi nu)-(-1)^n|
\le n^2[1+\cos(2\pi u)]
$$

and (7) yield

$$
\boxed{
\operatorname{Re}P_N(1/2)-\operatorname{Re}P_N(u)
\ge\frac{\epsilon}{2\pi}[1+\cos(2\pi u)].}
\tag{27}
$$

Thus the only maxima on \([-1,1]\) are \(u=\pm1/2\), with a uniform quadratic loss.

Expand

$$
\cos^3(\pi Ku)
=\frac38(e^{i\pi Ku}+e^{-i\pi Ku})
+\frac18(e^{3i\pi Ku}+e^{-3i\pi Ku}).
\tag{28}
$$

For the two first harmonics, the phases are

$$
\Phi_\pm(u)=i\pi u^2+P_N(u)\pm i\pi u.
\tag{29}
$$

Since \(h_N(-1)=0\), their stationary points are exactly
\(u=\mp1/2\). Both have the same value

$$
\Phi_\pm(\mp1/2)=P_N(1/2)-i\pi/4.
\tag{30}
$$

Their common second derivative is

$$
D_N=2\pi i+P_N''(1/2)
=2\pi i+
4\pi i\sum_{n\ge1}nC_{n,N}(-1)^n.
\tag{31}
$$

Equation (26) implies \(\operatorname{Re}D_N\le-2\pi\epsilon<0\). The square root \(\sqrt{2\pi/(-D_N)}\) below is consequently fixed by the analytic Gaussian integral with \(\operatorname{Re}(-D_N)>0\).

The derivative bound from (6) is much smaller than \(2\pi\), so (29) has no other real stationary point. The last two harmonics in (28) have no stationary point on \([-1,1]\). Away from the two maxima, (27) gives an exponential loss. Near a maximum with a nonstationary phase, repeated integration by parts gives arbitrary inverse powers of \(K\); the complete phase is differentiated, so the \(K\)-dependent real envelope is not treated as an amplitude. The endpoints have the strict exponential loss in (27). These estimates justify keeping only the two matching saddle contributions.

Define the complete-source scalar

$$
\mathcal A_N
:=
c_N\exp[g_{0,N}+P_N(1/2)+i\pi/12].
\tag{32}
$$

Both \(\mathcal A_N\) and \(D_N\) are explicit, finite, and nonzero. Equations (23)--(31) prove

$$
\boxed{
\int_{-1}^{1}H_{K,N}(u)\,du
=
6\,\mathcal A_N^K
\sqrt{\frac{2\pi}{-K D_N}}\,
[1+O(K^{-1})].}
\tag{33}
$$

The coefficient \(6=8(3/8+3/8)\) includes both saddles and their equal phases. There is no parity restriction on \(K\). In particular, a pointwise zero of \(\cos^3(\pi Ku)\) at a half-integer for some ranks does not remove the stationary term of its Fourier components.

The physical strip orientation gives the final conditional answer

$$
\boxed{
\mathfrak B_{K,N}
=
-\frac{3L}{\pi i}\,
\mathcal A_N^K
\sqrt{\frac{2\pi}{-K D_N}}\,
[1+O(K^{-1})].}
\tag{34}
$$

This evaluates the complete binary core-lift sum before integration. It is not a sum of nonuniform asymptotic formulas for individual lift patterns.

## Stability of the complete core packet

Perturb the folded core to \(q_j=s_j+d_j\), with real \(|d_j|\le\eta_N\), and keep both strip lifts \(q_j\) and \(q_j-1\). Let

$$
A_j^{\rm core}(\mathbf q)
=\prod_{\ell\ne j}R_N(p^{q_j-q_\ell}).
\tag{35}
$$

At the exact grid these factors are one. The multiplier is analytic and nonzero in a fixed neighborhood of all real differences, so a logarithm near one satisfies

$$
a_j:=\log A_j^{\rm core}=O(K\eta_N)
\tag{36}
$$

uniformly in \(j\). The full binary sum at the perturbed core is exactly

$$
\mathcal W_K(p^{\mathbf q})\,
\prod_{j=0}^{K-1}
W_N(p^{u-q_j})
\left[1+e^{-a_j}R_N(p^{u-q_j})\right].
\tag{37}
$$

Thus changes in the core-core lift multipliers have not been discarded.

The factor in square brackets has one simple zero near the integer lattice. Write it as \(x=\chi_N(a_j)\), where

$$
\chi_N(a)=\frac{a}{\kappa_N}+O(a^2),\qquad
\kappa_N=
\left.\partial_x\log R_N(p^x)\right|_{x=0}\ne0.
\tag{38}
$$

The implicit equation is \(e^{-a}R_N(p^\chi)=-1\). Dividing by the zero gives

$$
1+e^{-a}R_N(p^x)
=
\left[1-e^{2\pi i(x-\chi_N(a))}\right]J_{N,a}(e^{2\pi ix}),
\tag{39}
$$

where \(J_{N,a}\) is holomorphic and nonzero on a fixed smaller annulus, and

$$
\|\log J_{N,a}-g_N\|=O(|a|).
\tag{40}
$$

The norm and any fixed number of derivatives are uniform. This follows from the nonvanishing bound for \(J_N\), the simple zero, and analytic division; it does not divide the original integrand by a vanishing vector factor.

Separate in (37) its two vector sine zeros and the additional zero in (39). Their three root sets are perturbations of the uniform midpoint roots, by respectively \(O(\eta_N)\), \(O(\eta_N)\), and \(O(K\eta_N)\). The elementary polynomial product bound at a uniform root grid gives

$$
\|\text{perturbed product}-\text{original product}\|_{|w|=1}
\le
C K^3\eta_N
\qquad\text{if }K^3\eta_N\ll1.
\tag{41}
$$

One way to obtain (41) is to expand in the displaced roots. A product omitting \(r\) uniform roots is bounded on the unit circle by \(K^r\); the sum over choices then bounds the perturbation by \(\exp(CK^2d)-1\) when the maximal root displacement is \(d\). Apply this with \(d=O(K\eta_N)\). The estimate is absolute and remains valid at every root.

After those zeros are removed, the logarithm of the remaining analytic factor changes by \(O(K^2\eta_N)\): each of its \(K\) source factors changes by \(O(\eta_N+|a_j|)\). The original core pair factor changes relatively by \(1+O(K^3\eta_N)\), using the polynomial folded-grid clearance. Combining these facts gives a uniform absolute perturbation bound of the form

$$
C K^3\eta_N
|c_N|^K e^{K\operatorname{Re}(g_{0,N}+i\pi/3)}
e^{K\operatorname{Re}P_N(u)}
\tag{42}
$$

for the conditional one-outlier integrand, after its unchanged core value is divided out.

By (27), the integral of the envelope in (42) is
\(O(K^{-1/2}e^{K\operatorname{Re}P_N(1/2)})\). This is the same exponential and polynomial scale as the nonzero leading term (33). Consequently the full binary-packet strip integral changes relatively by

$$
O(K^3\eta_N).
\tag{43}
$$

No absolute sum over \(2^K\) individual lift contributions is used. Such an estimate would lose the cancellations that the polynomial factorization retains.

## The integrated physical subcurrent

Choose angle intervals of length

$$
\varepsilon_N=N^{-5}
\tag{44}
$$

around the folded core angles and around both of their strip lifts. Their corresponding additive perturbations satisfy \(\eta_N=O(\varepsilon_N)\). The boxes are disjoint for large \(N\). Leave the outlier unrestricted on the whole strip \(\Gamma:p\to1\to p^{-1}\), and take the union over all \(2^K\) core choices. Denote this physical subcurrent by \(\mathcal P_N^{\rm bin,strip}\).

All its coordinates lie on the legal strip, so the original coupled representative is exactly the product form. Let \(T_J=-L/\gamma\), with \(\gamma=\pi/5\), and let \(\mathscr N_{N,\delta_N}\) be the unchanged original fugacity and Weyl normalization. Integrating (37) over the folded box, using (34) and (43), yields

$$
\boxed{
\begin{aligned}
\int_{\mathcal P_N^{\rm bin,strip}}\Omega_N
={}&
\mathscr N_{N,\delta_N}\,
\mathcal W_K(\widetilde{\mathbf w})
\left(\frac{\varepsilon_NT_J}{2\pi i}\right)^K\\
&\times
\left[-\frac{3L}{\pi i}\,
\mathcal A_N^K
\sqrt{\frac{2\pi}{-K D_N}}\right]
[1+O(K^{-1})].
\end{aligned}}
\tag{45}
$$

The perturbation error is \(O(K^3\varepsilon_N)=O(N^{-2})\), smaller than the saddle error. Formula (45) includes all binary core lifts exactly once with their positive chain orientations.

The established grid weight has quadratic rate \(3\beta/2\). The factors \(\mathcal A_N^K\), the Gaussian coefficient, and the polynomial box volumes contribute at most \(O(N\log N)\) to its logarithm. Therefore

$$
\lim_{N\to\infty}\frac1{N^2}
\log\left|
\int_{\mathcal P_N^{\rm bin,strip}}\Omega_N
\right|
=\frac{3\beta}{2}.
\tag{46}
$$

This is a nonzero signed integral over the complete binary core-lift packet and one freely integrated strip coordinate. It is larger than a single prescribed triangular lift box, but still occupies a shrinking neighborhood of the uniform folded core.

The extra third harmonics in (28) would have their stationary points outside the strip. Their behavior on the physical cap cannot be inferred from the strip estimate, and a fixed short cap endpoint arc need not remain negligible after the complete core sum. Neither a complete-angle outlier formula nor a full-core pressure lower bound is asserted here.
