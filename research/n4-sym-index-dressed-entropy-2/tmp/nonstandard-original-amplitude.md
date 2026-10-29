# Original supporting amplitude and its complete remainder

Date: 2026-10-28. Fourteenth exploration batch, starting from `937bbcf`. Status: **the original supporting-index amplitude and the complete difference from the evaluated standard sum remain unresolved**. The new direct-contour result below quantifies a scalar-pole obstruction to a class of global gauge deformations. A complete amplitude is also obtained for the genuinely fused physical index, with its failure to identify the original clock current stated explicitly. No parameter scan or unchanged determinant review was performed.

The completed [standard-sum theorem](../work/soft-regulator-pressure.md) is an input. This note does not reopen its determinant problem. The full entry and [fourteenth coordination](fourteenth-coordination.md) were read.

## Fixed target

Keep the selected common physical family

\[
L=\log4,\quad \delta_N=\frac{2L}{2Q_N-1},\quad
\tau_N=-\frac5{24}+\frac{iQ_N\delta_N}{2\pi},
\]
\[
\alpha_N=-\frac{17}{36}+\frac1{Q_N}+t_N
+\frac{i\delta_N}{4\pi},\qquad
a_N=e^{2\pi i\alpha_N},\qquad
x_N=a_N^2,\quad u_N=v_N=p_N/a_N,\quad p_N=q_N=e^{2\pi i\tau_N}.
\tag{1}
\]

Here $Q_N\asymp\log^2N$ and $t_N$ is the selected much smaller real perturbation. All radii and the exact balance are those of the completed standard theorem. Write

\[
I_N=\int_{SU(N)}\exp\left[\sum_{m\ge1}\frac{f_m}{m}
(|\operatorname{Tr}U^m|^2-1)\right]dU,
\]
\[
f_m=x_N^m+g_m,
\quad g_m=(1-x_N^m)h_m,
\quad h_m=1-\frac{(1-u_N^m)^2}{(1-p_N^m)^2},
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

The complete grouped standard sum $S_N$ obeys

\[
S_N=\mathcal B_{\rm basic,N}
\left[1+O(e^{-(P_0-o(1))N^2})\right],
\qquad N^{-2}\log|S_N|\longrightarrow P_0>0.0270078920178706.
\tag{3}
\]

The exact complementary quantity for this direct route is $C_N=I_N-S_N$. No upper pressure below $P_0$ for $C_N$ is obtained here. In particular, (3) is not inserted into the original integral with an assumed incidence coefficient.

## Complete canonical determinant

The scalar Cauchy identity and a modewise complex Gaussian identity give a direct representation retaining the original gauge cycle. Let $Z_m$ be independent standard complex Gaussians and set

\[
V_Z(z)=\sum_{m\ge1}\sqrt{g_m/m}
\left(Z_mz^m+\overline Z_mz^{-m}\right).
\]

On the Hardy space, let $D_xe_j=x^je_j$ and let $T(e^{V_Z})$ be the Toeplitz operator of its boundary symbol. Then

\[
\boxed{
I_N=(1-x_N)e^{-G}x_N^{-N(N-1)/2}
\mathbb E\left[[s^N]\det\bigl(1+sD_{x_N}T(e^{V_Z})\bigr)\right].}
\tag{4}
\]

The canonical coefficient is taken before Gaussian averaging. The centre-invariance of the adjoint integrand identifies its normalized $SU(N)$ and $U(N)$ gauge integrals; the factor $(1-x)e^{-G}=e^{-\sum_m f_m/m}$ retains the original SU subtraction. At zero regular source,

\[
[s^N]\det(1+sD_x)=\frac{x^{N(N-1)/2}}{(x;x)_N},
\]

so (4) has the required scalar normalization $\prod_{j=2}^N(1-x^j)^{-1}$.

For every fixed rank, the complete source has geometric coefficient decay, and the Gaussian expectation of the absolute linear-source integrand is finite. Thus (4) follows first for finitely many modes and then by the original fixed-rank integral. It does not justify interchanging the Gaussian expectation with an unrestricted grand-rank Fredholm series.

The existing [central determinant theorem](../work/gaussian-fermion-bound.md) applies on this slower radial scale by its same explicit conditions

\[
\delta_N^{-1}=o(N\delta_N),\qquad
N\delta_N^3\longrightarrow\infty.
\]

The phase bounds used there only require the transverse radii to be at most $1/4$, which holds in (1). It evaluates an actual central part of (4), with normalized amplitude $e^{-G}\prod_m(1-h_m)^{-1}$, and leaves the original large-field complement. This observation is a regulator interface, not a new evaluation of that complement.

### Cost of extending the current norm estimate

The same boundary-determinant comparison contains the exact thermal similarity

\[
J=\sum_{m\ge1}\frac{b_m}{m(1-x^m)}(S^*)^m,
\qquad Q=e^{-J}.
\]

Its general absolute bound costs $e^{O(W/\delta_N)}$, while the useful low-row resolvent damping is $e^{-cN\delta_N}$. For a macroscopic field $W=cN$, this comparison has a positive exponent of order $NQ_N$, against damping of order $N/Q_N$.

Moving the free canonical Cauchy circle does not repair this estimate at zero quadratic cost. For an integer $K\ge N$, set $\rho=e^{\delta_N(K-1/2)}$. Its free positive Cauchy majorant satisfies the exact lower bound

\[
\boxed{
r_N^{-N(N-1)/2}\rho^{-N}
\prod_{j\ge0}(1+\rho r_N^j)
\ge \exp\left[\frac{\delta_N}{2}(K-N)^2\right],
\qquad r_N=e^{-\delta_N}.}
\tag{5}
\]

To prove (5), retain only $j=0,\ldots,K-1$ and replace $1+\rho r_N^j$ by $\rho r_N^j$; all powers simplify to the displayed square. Offsetting a similarity loss $e^{cW/\delta_N}$ by this free-resolvent mechanism requires $K-N\gtrsim W/\delta_N^2$ once $W=cN$. The Cauchy majorant then pays order

\[
W^2/\delta_N^3=\Theta(N^2Q_N^3).
\tag{6}
\]

Even if one improves the first nonresonant thermal denominator to its actual constant size $|1-x_N|\asymp1$, a remaining norm loss $e^{cW}$ requires $K-N\gtrsim W/\delta_N$ and still pays order $W^2/\delta_N=\Theta(N^2Q_N)$. These statements quantify the failure of this particular absolute resolvent method. They do not rule out a signed evaluation of the full determinant or its Gaussian average.

## A scalar-pole constraint on one-body gauge graphs

There is a direct obstruction before any auxiliary Bethe pole is introduced. Put

\[
x_N=e^{-\delta_N+i\phi_N},\qquad
\phi_N=\frac\pi9+4\pi\left(\frac1{Q_N}+t_N\right).
\tag{7}
\]

The complete physical gamma pair contains a genuine scalar pole at the gauge ratio $z=x_N^{-1}$. Its other factors are nonzero there for all sufficiently large ranks on (1). This follows from their radial exponents: the only possible zero/pole coincidences would require a positive integer angular-nome shift, whereas the scalar radial exponent is $1/Q_N$ of that nome exponent. The transverse factors have strict interior moduli and do not cancel this pole.

Consider a common real one-body gauge graph

\[
z_s(\theta)=\exp\{i\theta-sv(\theta)\},
\qquad 0\le s\le1,
\tag{8}
\]

where $v$ is real and $2\pi$-periodic. A common subtraction of the mean restores the determinant-one representative without altering gauge ratios. If the entire straight graph homotopy (8), applied to the full gauge torus, avoids the scalar pair poles, necessarily

\[
\boxed{v(\theta+\phi_N)-v(\theta)<\delta_N
\quad\text{for every }\theta.}
\tag{9}
\]

Indeed, take a pair with angular separation $-\phi_N$. If the difference on the left is at least $\delta_N$, continuity in $s$ gives a point with $x_Nz_s(\theta)/z_s(\theta+\phi_N)=1$. Other eigenvalues can be chosen generically, so cancellation by a special multiple collision cannot make this a pole-free deformation of the entire cycle.

The increment in (9) has zero circle mean. Its positive part is at most $\delta_N$, hence its $L^1$ mean is at most $2\delta_N$. If $v_m$ is its ordinary Fourier coefficient, this proves

\[
\boxed{|e^{im\phi_N}-1|\,|v_m|\le2\delta_N.}
\tag{10}
\]

For every fixed $m$ not divisible by $18$, the first factor stays bounded below. Thus every such deformation coefficient is $O_m(\delta_N)$. For the simple first-mode graph $v(\theta)=\epsilon\sin\theta$, the sharp necessary condition is

\[
\boxed{|\epsilon|<\frac{\delta_N}{2|\sin(\phi_N/2)|}
=O(\delta_N).}
\tag{11}
\]

A fixed-amplitude first-mode gauge graph therefore crosses genuine scalar contact divisors. Their residue/current must be retained. Equations (9)–(11) concern this explicit global one-body homotopy class; they do not claim an obstruction to every coupled or nonvertical contour deformation.

The inherited complete original-cycle total-variation witness still applies by continuity at (1): its lower pressure is greater than $29/400$, whereas $P_0$ is about $0.027$. Consequently keeping the original contour and taking its modulus cannot give the needed comparison, and (11) explains why a fixed elementary first-mode graph cannot be substituted without an actual contact completion.

## Full physical index after eighteen-fold fusion

There is one complete auxiliary amplitude that is useful if an exact original-current reduction can be supplied. Define the fused physical fugacities

\[
X=x_N^{18},\quad U=u_N^{18}=v_N^{18},\quad P=p_N^{18}=q_N^{18},
\qquad XU^2=P^2.
\tag{12}
\]

These are genuine strict-chamber fugacities. Write $\varepsilon=4^{-18}$ and $R=|X|=e^{-18\delta_N}$. For large ranks,

\[
\frac{|\arg X|}{-\log R}<10,\qquad
|U|=\varepsilon,\quad |P|\le\varepsilon.
\]

The complete fused source is

\[
F_m=X^m+(1-X^m)H_m,
\qquad H_m=1-\frac{(1-U^m)^2}{(1-P^m)^2}.
\]

Elementary bounds give

\[
|1-X^m|\le11(1-R^m),\qquad
|H_m|\le8\varepsilon^m.
\tag{13}
\]

For the first estimate, use $s e^{-s}\le1-e^{-s}$ with $s=18m\delta_N$. Thus

\[
|F_m|\le R^m+88\varepsilon^m(1-R^m)
\le R^{m/2}=e^{-9m\delta_N}
\tag{14}
\]

for every $m$ and sufficiently large rank. The last inequality follows from
$88\varepsilon^m\le R^{m/2}/2$, which holds uniformly once $\delta_N\le1/10$.

Let $I_K^{\rm fus}$ be the original $SU(K)$ index at (12), with all modes and its SU subtraction. The exact Haar character expansion, together with (14), proves

\[
\boxed{
I_K^{\rm fus}
=e^{-\sum_mF_m/m}\prod_{m\ge1}(1-F_m)^{-1}
\left[1+O\left(e^{-\frac92K\delta_N+C/\delta_N}\right)\right].}
\tag{15}
\]

Equation (15) is useful whenever $K\delta_N^2\to\infty$; then its leading factor is nonzero and the relative error tends to zero. The derivation is direct. Haar moments equal their unrestricted Gaussian character values at total symmetric degree at most $K$. For the remaining degrees, with $q=e^{-9\delta_N}$,

\[
\sum_{d>K}p(d)q^d
\le q^{K/2}\prod_{m\ge1}(1-q^{m/2})^{-1}
\le e^{-\frac92K\delta_N+\pi^2/(27\delta_N)}.
\]

The stable product has modulus at least $e^{-1/(9\delta_N)}$ before the common SU factor, giving (15). For every $K$, including smaller $K$, the same expansion gives the complete upper bound

\[
\log^+|I_K^{\rm fus}|\le C/\delta_N+C\log(1/\delta_N).
\tag{16}
\]

Thus this entire effective index has zero upper pressure at the original $N^2$ scale, uniformly for $K\le N$. No selected effective gauge configurations are omitted.

### Why this does not yet bound the original complement

At the limiting scalar root $\omega=e^{2\pi i/18}$, the full gamma multiplication identity gives

\[
\prod_{j=0}^{17}W(\omega^jz;p_0,p_0)
=W_{\rm fus}(z^{18};x^{18}=1,u^{18}=v^{18}=-p_0^{18})=1.
\tag{17}
\]

The final equality uses gamma reflection and retains the vector pair. This is consistent with

\[
h_{18m}=-\frac{4p_0^{18m}}{(1-p_0^{18m})^2}\ne0.
\tag{18}
\]

Equation (18) prevents importing the simpler Hall–Littlewood rank-mod-$18$ descent that requires regularity of $h_m/(1-x^m)$ at resonant modes. The vanishing of $g_{18m}=(1-x^{18m})h_{18m}$ is a different statement.

A bare array of $K$ complete eighteen-clocks has inter-block pair product $W_{\rm fus}(z^{18})^{18}$, because each orbit difference occurs eighteen times. It is therefore not the ordinary index in (15). A reduction to that index would need the actual normal/contact residue Jacobian, its multiplicity, and its original-cycle incidence. None is supplied by the multiplication identity alone. This note does not use (15) to bound $C_N$ without that missing identity.

## Cost of a fixed-mode approximation

Retaining the whole scalar source, let $I_N^{[J]}$ keep only $g_m$ with $m\le J$. Put

\[
A_* =\sum_{m\ge1}\frac{8(1+4^{-m})4^{-m}}{m(1-4^{-m})^2}<\infty,
\qquad \eta_J=\sum_{m>J}\frac{|g_m|}{m}
\le C\frac{4^{-J}}{J+1}.
\]

The exact difference of the full original integrands gives

\[
\boxed{
|I_N-I_N^{[J]}|
\le 2N^2\eta_J
\exp\left[(N^2-1)A_*+\frac{\pi^2}{6\delta_N}\right].}
\tag{19}
\]

Here the pure scalar absolute integral is bounded by $2(r_N;r_N)_\infty^{-1}$; the complete SU subtraction and all omitted regular modes are included. Thus a fixed cutoff, or $J=O(\log N)$, does not make the absolute error have pressure below $P_0$. This particular estimate needs $J=\Theta(N^2)$, with coefficient greater than $(A_*-P_0)/\log4$, to obtain such a conclusion. A small source tail at the pointwise level is insufficient in the presence of the known original-cycle variation gap. This is a limitation of the absolute truncation estimate, not a proof that a signed resummation cannot do better.

## Primary-source boundary

The literature check supplies exact identities but no complete supporting-point amplitude used here.

* [Huang, *Giant Graviton Expansions from Symmetric Functions and Free Fermions*, Sections 2.1 and 2.8](https://arxiv.org/html/2610.18452#S2.SS1) proves the full-index single-sum relation coefficientwise in the transverse fugacities. Its continued rank factors cannot be evaluated by simply keeping their original contours. No uniform large-rank amplitude on (1) follows from that coefficientwise statement.
* [The same paper, Section 3.1](https://arxiv.org/html/2610.18452#S3.SS1) states the Schur condition as one electric fugacity equal to an angular nome. None of $a_N^2,p_N/a_N,p_N/a_N$ equals $p_N=q_N$ here. The free-fermion Schur product therefore does not specialize to (1).
* [Van Leuven–Mathieson–Roy, *Residue sums for superconformal indices*, Section 3.3](https://arxiv.org/html/2511.10732#S3.SS3) gives a higher-rank scheme and explicit rank-one full-index evaluations. Its displayed higher-rank convergence test uses a different symmetric radial scaling. The equal-nome, equal-flavour collisions and the asymmetric scalar-boundary scaling in (1) require their own completed estimates.
* [Choi–Kim–Song, *Large $N$ Universality of 4d $\mathcal N=1$ Superconformal Index and AdS Black Holes*, Section 4](https://arxiv.org/html/2309.07614#S4) supplies a genuine parallelogram saddle. The original-cycle incidence and a bound on the entire complementary current required here are additional obligations, not consequences of the saddle equation.

The direct original current in (4), including its full large-field region, remains the unresolved amplitude. The completed standard pressure and the fused effective amplitude do not remove that current or the scalar contacts exposed by (9).
