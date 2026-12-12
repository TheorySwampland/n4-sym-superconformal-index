# Thermal growth of the full source in the free cubic theory

## Result and permitted change

Consider the ordinary zero-coupling adjoint scalar plasma at $\beta=1$, with the vacuum-normalized Hermitian cubic of [#117](../input/problem.md) at each $N\ge3$. Use the **full** R-singlet primary projection of the cubic pair in [source (3)](source.md#main-construction), $W_E=z_b^E$ on the specified lift. Keep the coefficients of every exact dimension and the factor $1/E$. A basis rotation at fixed dimension and projection onto the single Wilson-coefficient direction give the same source. We do not replace that direction by the thermal one-point direction.

At each finite $L$ the following changes are permitted, in any combination.

* Smear the primary fields by any smooth tests of integral one. All supports must belong to one fixed compact spacetime region, independent of $L,N$.
* Add any finite sum of tested total spacetime derivatives of translation-covariant local Wick polynomials, or test local Wick polynomials by functions of integral zero. The number of fields, derivative orders, coefficients and tests may depend on $L,N$. The same support requirement applies. The proof even allows higher Wick degrees than occur in the cubic OPE. Only the test functions carry explicit position dependence.
* Add constants. These have no effect on the commutator or the seminorm. The identity term $1$ of $H$ remains outside the Ward commutator.

For the intended optimization one may also impose the vacuum energy estimates [source (4)](source.md#main-construction), including convergence with exponential tails. The original source meets them. The lower bound below holds **without** those extra restrictions, so restricting to that class cannot improve it. Each allowed change preserves the finite-cutoff Ward expectation when the local dilatation acts on the common region. Indeed a derivative has vanishing homogeneous expectation, the dilatation commutator of a total derivative is again a sum of derivatives, and the expected dilatation action on a translated local field is constant. Changes of source with zero Ward expectation for other reasons need not preserve the form factors used here.

Let $m$ be the largest even integer $\le L-6$. For all sufficiently large $L$ the sum of the nonstatic quadratic forms of the real and imaginary parts satisfies
$$
\boxed{\displaystyle
\mathcal R(\widetilde Y_L)\ \ge\ c\,m^{9/2}\,2^m .}
\tag{1}
$$
The constant is positive, independent of $N,L$ and of the permitted changes for a fixed support region. Thus even the infimum over these changes diverges at every fixed rank. We do not claim that $9/2$ is optimal. [A further result](#arbitrary-finite-summation-with-the-same-coefficient-limits) gives divergence without a rate for arbitrary finite summation weights converging separately at each dimension. Both results concern the nonstatic real-time form, with a distinct scope from the [separated Euclidean criterion](chart.md).

The free answer itself is regular. Wick pairing gives $H(z)=(\pi z/\sin\pi z)^6$, hence $H(1/2)=(\pi/2)^6$ and $H^\gamma(z_b)=i\pi^6/[8\cosh^6(\pi/2)]$. In particular the full Ward expectation converges to $H^\gamma(z_b)-1$. The even free dimensions give $z_b^E-(-z_b)^E=0$, so (1) concerns only the source **without** phase subtraction. It leaves the phase-subtracted route and the interacting problem open.

## Free state and normalization

Rescale the real scalar components $X^I_a$ to vacuum covariance $|x|^{-2}$ times the Kronecker symbols. Let $D_N$ be the real symmetric cubic color tensor $d^{abc}$ normalized to Euclidean norm one. It is nonzero at all $N\ge3$, as can be seen by evaluating the trace on a traceless diagonal matrix with entries $1,1,-2,0,\ldots$. Put
$$
v=(e_1+i e_2)/\sqrt2,\qquad
P=(v^{\otimes3}+\bar v^{\otimes3})/\sqrt2,
\qquad
O=\frac1{\sqrt{3!}}(D_N\otimes P)\,{:X X X:}_0 .
$$
The real symmetric tensor $P$ is traceless and of unit norm. Wick pairing gives unit vacuum coefficient. R symmetry removes all self-contractions of this cubic in the ordinary Gaussian thermal state.

The scalar Wightman kernel of that state, suppressing species labels, is
$$
\int_{S^2}\frac{d\mathbf n}{4\pi}
\int_{\mathbb R} dk\,
w(k)e^{-k_-}e^{-ikt+ik\mathbf n\cdot\mathbf x},
\qquad
w(k)=\frac{|k|}{1-e^{-|k|}},\quad k_-=\max(-k,0),\quad w(0)=1 .
\tag{2}
$$
This is the positive- and negative-energy oscillator sum with the Bose occupation number. The positive vacuum shell gives $\int_0^\infty k e^{-k\tau}\sin(ku)/(ku)\,dk=(\tau^2+u^2)^{-1}$, $u=|\mathbf x|$. The Bose factors periodize it in Euclidean time. Restricting the state to singlet observables does not alter these Wick computations.

### Sphere prescription at zero coupling

For clarity, the same local Gaussian rule follows from the free singlet projection with **rank fixed**. In the usual free gauge oscillator realization the Gibbs singlet projection is Haar integration over $U\in SU(N)$, with the oscillator trace as weight. See [Aharony et al., §3.3, Eqs. (3.13)–(3.20)](https://arxiv.org/pdf/hep-th/0310285v6#page=21) for the projection, scalar, vector and fermion multiplicities and the $SU(N)$ character. Here is the flat-limit argument for the scalar observables.

Write $S$ for the sphere radius. The six adjoint conformal scalars have energies $j/S$ and multiplicities $6j^2$, $j\ge1$. For a conjugate adjoint eigenvalue pair $e^{\pm i\theta}$ the oscillator factor relative to the identity is
$$
\frac{(1-q)^2}{1-2q\cos\theta+q^2},\qquad q=e^{-j/S}.
$$
It is positive and at most one. Vector factors have the same property, and the ordinary fermionic factor is $(1+2q\cos\theta+q^2)/(1+q)^2$ at its own energy. Away from any fixed neighborhood of the center, at least one adjoint phase is separated from zero uniformly by compactness. The scalar modes $S\le j\le 2S$ alone suppress this region by $e^{-\epsilon_N S^3}$ for some positive constant depending on rank. Conversely for $U=\exp X$, $\|X\|\le S^{-2}$, the log of the entire relative weight is bounded below by $-C_N\|X\|^2 S^3$. This follows from $\sum_j j^2 q/(1-q)^2=O(S^3)$ by splitting at $j=S$, with the corresponding shifted towers for the other modes. For $j\le S$, each scalar summand is $O(S^2)$, while for $j>S$ it is $O(j^2e^{-j/S})$. The Haar volume of this ball is at least a constant times $S^{-2\dim SU(N)}$. The normalized measure therefore concentrates at the center, where the adjoint action is trivial.

At fixed $U$ the twisted scalar Wick contractions have the vacuum cylinder kernel
$$
D_S(\tau,d)=\frac1{2S^2[\cosh(\tau/S)-\cos(d/S)]}
$$
and its thermal images multiplied by the adjoint powers of $U$ (or their inverses according to the ordering). The kernel follows by conformally mapping the normalized vacuum two-point function to the cylinder, with $d$ the geodesic distance. The image expansion follows by the oscillator geometric series. At separated Euclidean points on compact sets, the image tails are bounded by $C\sum_{n\ge n_0} n^{-2}$ independently of $U,S$, since $\cosh u-1\ge u^2/2$ for real $u$. The same bound holds locally with small complex coordinate perturbations and a larger constant. For example $|\cosh(a+ib)-1|=\cosh a-\cos b\ge a^2/2$ and the spatial correction to $1$ in the denominator is $O(S^{-2})$ in a fixed local complex chart. Thus fixed derivative limits also follow by Cauchy's estimate, with the zero image subtracted for vacuum Wick ordering at one point. Every fixed finite scalar Wick correlation at separated Euclidean arguments tends to the flat Gaussian value on taking the normalized group average. This identifies the physical germ at each finite rank. We use its ordinary flat Wightman continuation (2) and form all local tests there. The twisted Wick rule used above follows mode by mode from the normalized trace of each oscillator with a phase multiplying its fugacity. Differentiating the geometric trace gives the Gaussian factorial moments, and conjugate color modes give the corresponding opposite twists. No limit in $L$ or off-strip continuation before flattening is required.

## Positive contribution from six thermal Wick fields

Reorder any finite test $Y$ in Wick powers with respect to (2). The change from vacuum ordering contracts pairs against the smooth thermal correction, and is translation covariant. The Wick powers of distinct degrees are orthogonal for the two-point form since contractions run only between its two arguments. Keep only the degree-six part with all six internal indices equal to $I=1$, while retaining and summing **all colors**. Extra independent free species contribute orthogonal sectors. For fixed directions $\mathbf n=(\mathbf n_1,\ldots,\mathbf n_6)$ let
$$
F_Y(k,\mathbf n)\in (\mathbb C^{N^2-1})^{\otimes6}
$$
denote the symmetrized coefficient after inserting the plane waves $e^{-ik_j t+ik_j\mathbf n_j\cdot\mathbf x}$ at the six scalar slots, including derivatives and tests. The symmetrization averages over simultaneous permutations of momentum and color slots. Thermal Wick pairing then gives $6!\|F_Y\|^2$ for the squared contribution of a Hermitian test, with the product of the six measures in (2).

For $k\in\mathbb R^6$ write
$$
s=\sum_j k_j,\qquad
A_\pm(k)=\sum_j (\pm k_j)_+,\qquad
W(k)=\left(\prod_j w(k_j)\right)e^{-\min(A_+(k),A_-(k))}(1-e^{-|s|}).
$$
With $d\mathbf n$ now denoting normalized product measure, it follows that
$$
\mathcal R(Y)\ \ge\ \frac{6!}{4}
\int d\mathbf n\int_{\mathbb R^6}W(k)\|F_Y(k,\mathbf n)\|^2\,dk .
\tag{3}
$$
Indeed for a Hermitian field the $s>0$ integral has weight $(1-e^{-s})e^{-A_-}\prod_j w(k_j)$. Simultaneous reversal of all $k_j$ conjugates the amplitude, so one half of the integral with weight $W$ is the same quantity. For $Y=Y_1+iY_2$ with Hermitian components use $\|F_1+iF_2\|^2\le2(\|F_1\|^2+\|F_2\|^2)$. All Wick integrals at a fixed finite cutoff converge by rapid decay of smooth tests in the total energy and exponential damping when both signs carry large energy.

Lower Wick degrees of the pair cannot cancel (3). The change from vacuum to thermal ordering leaves its six-slot coefficient intact. A total derivative of any Wick degree, including a higher degree, contributes to the six-slot coefficient only through total derivatives, since reordering commutes with translation. Its amplitude has a factor of the total four-momentum. A test of integral zero also vanishes there. Consequently on the linear subspace
$$
\Pi_{\mathbf n}=\left\{\ell\in\mathbb R^6:
\sum_j \ell_j=0,\quad \sum_j\ell_j\mathbf n_j=0\right\}
\tag{4}
$$
the amplitude is independent of the permitted adjustments and the primary test profiles. The weight $W$ vanishes on this slice. The next estimate is needed before taking a lower bound from such values.

## A restriction estimate using compact support

For any fixed directions the Fourier transform in the **six signed energies separately** of $F_Y(k,\mathbf n)$ is a distribution supported on a common cube $[-T,T]^6$. Indeed each frequency multiplies $t-\mathbf n_j\cdot\mathbf x$ at its slot, bounded on the fixed support. Derivatives give polynomials in the energies and do not enlarge Fourier support. The size of the cube is uniform even when the derivative order depends on $L$.

For fixed $0<\eta<1/3$, consider $\ell$ with $\sum_j\ell_j=0$, $A=A_+(\ell)=A_-(\ell)\ge1$, and $|\ell_j|\ge\eta A$ for every $j$. For each fixed $B>2$ we claim
$$
A^6 e^{-A}\|F_Y(\ell,\mathbf n)\|^2
\le C_{T,\eta,B}\int_{\mathbb R^6}
\frac{W(k)}{(1+|k-\ell|)^B}\|F_Y(k,\mathbf n)\|^2\,dk .
\tag{5}
$$
The constant is independent of the polynomial degree. This also covers changes of the spatial test between fields.

To construct the evaluation kernel, decompose the variables dual to $k$ as $(t,y)$ along $e=(1,\ldots,1)/\sqrt6$ and its five-dimensional orthogonal complement. Fix $\sqrt6<c_0<c_1$, and a nonnegative smooth probability density $\rho$ supported inside $(c_0,c_1)$. Take a compactly supported smooth function $g$ on $\mathbb R^5$ equal to one on the ball of radius $(1+c_1)\sqrt6 T+1$. Define
$$
U(t,y)=\int \rho(c)\,[\cos(ct\sqrt{-\Delta_y})g](y)\,dc.
$$
This equals one on a neighborhood of the support cube by finite propagation for the wave equation. Explicitly the difference from the constant solution has zero initial displacement and velocity on that ball. Its local wave energy on the ball shrunk by $c|t|$ is nonincreasing, since the boundary flux is bounded above by the speed times the energy density. Thus its gradient and time derivative vanish there and its value remains zero.

Write the increment $q=\omega e+p$ with $p\perp e$. The Fourier transform of $U$, up to a fixed normalization and reflection, is the density
$$
K(q)=\text{const}\cdot \widehat g(p)\,|p|^{-1}\rho(|\omega|/|p|).
$$
This follows by averaging the two wave frequencies $\pm c|p|$ at each $p$. The set $p=0$ has zero measure in this computation and contributes no atom. Normalize by Fourier inversion so that
$$
F_Y(\ell,\mathbf n)=\int K(q)F_Y(\ell+q,\mathbf n)\,dq .
$$
The identity holds for compactly supported distributions in the dual variables because $U$ is identically one near their support and $K$ has every absolute polynomial moment. These moments justify the integral after every finite order of differentiation needed by the distribution. On its support all six $q_j$ have the same sign, since $|\omega|/\sqrt6>|p|$. Moreover
$$
\int \frac{|K(q)|^2(1+|q|)^{B+6}}{\min(1,|\omega|)}\,dq<\infty.
$$
Near zero the radial integral in $|p|$ is $O(\int_0^1 r^2dr)$ and at infinity use rapid decay of $\widehat g$.

For $k=\ell+q$ on this support, $\min(A_+(k),A_-(k))\le A$, while $s=\sqrt6\,\omega$. Also $w(k_j)\ge (1+|k_j|)/2\ge\eta A/[2(1+|q|)]$. These lower estimates on $W$ and weighted Cauchy–Schwarz in the evaluation integral prove (5). In particular we have not assigned spectral weight to any static transition.

On a two-dimensional plane (4), integrate (5) over any allowed subset $\mathcal S_{\mathbf n}$ with Euclidean area measure $d\ell$. Since $B>2$, the integral over the plane of $(1+|k-\ell|)^{-B}$ is bounded uniformly in $k$ and in the plane. Thus
$$
\int_{\mathcal S_{\mathbf n}} A^6 e^{-A}\|F_Y(\ell,\mathbf n)\|^2\,d\ell
\le C\int W(k)\|F_Y(k,\mathbf n)\|^2\,dk .
\tag{6}
$$

## The form factor at zero transfer

For the full primary source, the operator
$$
\sum_{E_a=E} f_a\Phi_a
$$
equals, modulo total derivatives, the coefficient of $\tau^E$ in the R-singlet part of
$$
\tau^6 O(\tau/2,0)O(-\tau/2,0).
\tag{7}
$$
This follows by projecting the vacuum OPE at unit separation. At a fixed dimension the descendant space is generated by translations and the complementary primary projection is orthogonal to it since $P_\mu^*=K_\mu$ in radial quantization. Equivalently expand the free-field Wick product in a Taylor series after its vacuum contractions and split each coefficient into primaries and derivatives. The scalar pair selects the even-spin tensor component along the time direction, and the singlet is obtained by Haar averaging the external polarizations simultaneously. This operation commutes with translation. A different choice of expansion center introduces only total derivatives. This argument retains the entire symmetry-allowed primary projection, including any contributions whose individual thermal means might accidentally vanish in a given basis.

Only the term with no vacuum contraction in (7) has six scalar slots. At total four-momentum zero we can therefore compute the six-slot coefficient of the smeared primary source by using this term directly. If $S\subset\{1,\ldots,6\}$ has three elements, set
$$
x_S=\sum_{j\in S}\ell_j,\qquad
(D_S)_{a_1\ldots a_6}=(D_N)_{a_{j_1}a_{j_2}a_{j_3}}(D_N)_{a_{j_4}a_{j_5}a_{j_6}}
$$
with the two triples given by $S$ and its complement. Each $D_S$ has norm one, and $D_S=D_{S^c}$. Let
$$
\kappa=\int_{SO(6)} ((gP)_{111})^2\,dg>0.
$$
The integrand is positive near the identity, and $\kappa$ has no rank dependence. Euclidean time $\tau$ acts as $t=-i\tau$ on a wave of (2). The split into two triples gives $e^{-\tau x_S}$ on the plane, and complementary splits cancel odd Taylor orders. The Wick rotation signs of the primary coefficients are included by evaluating (7) this way. Writing
$$
T_m(x)=\sum_{\substack{0\le n\le m\\ n\ {\rm even}}}
\frac{z_b^{n+6} x^n}{(n+6)n!},
$$
we obtain the **full cutoff** identity
$$
F_{\widetilde Y_L}(\ell,\mathbf n)
=\frac{\kappa}{3!\binom63}
\sum_{|S|=3} D_S\,T_m(x_S),\qquad \ell\in\Pi_{\mathbf n}.
\tag{8}
$$
Each factorial arises from the Taylor series of the whole split. The $n+6$ in the denominator comes from the dilatation weight in the source. The scalar mean and every lower Wick degree still occur in the original source and Ward identity. They are absent from (8) by the orthogonal projection in (3).

### A positive-measure family of planes

There is an open set of directions of fixed positive measure for which (4) has dimension two and the following region exists. Take the first three directions near the vertices of an equilateral triangle on the unit circle centered at the origin in the $xy$ plane, and the last three near such a triangle in the $yz$ plane with direction six on the positive $z$ axis. At the reference configuration the four rows defining (4) have rank four, since the first triangle is noncollinear and the sixth direction lies outside its plane. The vector $a=(1,1,1,-1,-1,-1)/3$ belongs to (4), and the additional row $\sum_{j\le3}a_j=1$ gives a system of rank five. By continuity on a sufficiently small open patch, the affine line given by this additional equation on (4) contains a segment of length at least a fixed positive constant with
$$
a_j\ge1/4\quad(j\le3),\qquad
a_j\le-1/4\quad(j>3).
$$
For example use the nearest point to the reference vector on each line and a fixed short segment around that point.

Take $\ell=Aa$ for $a$ on this segment and $2m\le A\le 2m+\sqrt m$. Then $A=A_+(\ell)=A_-(\ell)$, and $\eta=1/4$ works in (5). The area of this region in the plane is at least $c m^{3/2}$. Indeed at each $A$ the segment length is at least $c A$, and the linear coordinate $\sum_{j\le3}\ell_j$ has gradient norm at most $\sqrt3$ on the plane.

### The truncated exponential at the saddle

Two terms in (8) have $|x_S|=A$ and the same color tensor. Every other triple has $|x_S|\le A/2$, since at least one positive and one negative entry occur in that triple and each entry has magnitude at least $A/4$. For these mixed triples,
$$
|T_m(x_S)|\le C e^{r_b A/2}.
$$
For the two main triples put
$$
B_m(A)=\frac{r_b^{m+6} A^m}{(m+6)m!}.
$$
At $x=A$ the ratio of the term of order $n-2$ to that of order $n$ is
$$
\frac{2i\, n(n-1)(n+6)}{(n+4)A^2}
$$
because $z_b^2=-i/2$. It is purely imaginary of modulus at most $2/3$ for every even $2\le n\le m$ and $A\ge2m$. Rotate the highest term to the positive real axis. The real contribution from all other terms is bounded in absolute value by $B_m\sum_{j\ge1}(2/3)^{2j}=4B_m/5$. Thus $|T_m(A)|\ge B_m/5$. Uniformly throughout the chosen interval,
$$
\log B_m(A)=(1+\log\sqrt2)m+O(\sqrt m+\log m),
\qquad r_b A/2=m/\sqrt2+O(\sqrt m).
$$
The mixed terms are exponentially smaller. The triangle inequality in the color tensor space now gives $\|F_{\widetilde Y_L}(\ell,\mathbf n)\|\ge c B_m(A)$, uniformly for every $N\ge3$. Summing colors before estimating is what makes this constant independent of rank.

Finally Stirling's bound gives
$$
e^{-A}B_m(A)^2
\ge c\,\frac{(4r_b^2)^m}{m^3}
\exp\!\left[2m\log\frac A{2m}-(A-2m)\right]
\ge c'\,\frac{2^m}{m^3}.
$$
The second inequality uses $0\le A-2m\le\sqrt m$. Multiply by $A^6$, integrate over the plane area at least $c m^{3/2}$ and the fixed positive-measure patch of directions, and use (6) and (3). This proves (1).

## Arbitrary finite summation with the same coefficient limits

Keep the common support and the allowed changes above. Replace $z_b^E$ by **any** finite array $W_j(E)$ at step $j$, padded by zeros and with $W_j(E)\to z_b^E$ at each fixed even dimension $E$. Then at each free rank
$$
\liminf_{j\to\infty}\mathcal R(\widetilde Y_j(W_j))=+\infty .
\tag{9}
$$
There is no rate assertion for arbitrary arrays. There is also no assumed uniform growth bound on $W_j$. To establish (9) we first derive the needed bound on any hypothetical bounded subsequence.

### Derivatives of the six-slot amplitude

For each vector $a\perp e$ with $|a|\le2$ and each integer $h\ge0$, there is a fixed $C$ depending on the support with
$$
\left\|\left.\frac{d^h}{dA^h} F_Y(Aa,\mathbf n)\right|_{A=0}\right\|^2
\le C^{2h+2}\int W(k)\|F_Y(k,\mathbf n)\|^2\,dk .
\tag{10}
$$
Adapt the wave construction in (5). Choose a real signed speed density $\rho_h$ supported in $[c_0,c_1]$ with
$$
\int \rho_h(c)P(c)\,dc=P(0)\quad(\deg P\le h),\qquad
\|\rho_h\|_2\le C^{h+1}.
$$
One explicit choice uses $x(c)=(2c-c_0-c_1)/(c_1-c_0)$ and the Legendre polynomials $P_\ell$ normalized by $P_\ell(1)=1$. On the interval take
$$
\rho_h(c)=\sum_{\ell=0}^h
\frac{2\ell+1}{c_1-c_0} P_\ell(x(0))P_\ell(x(c)).
$$
Orthogonality proves the reproducing identity, and the three-term recurrence bounds $|P_\ell(x(0))|$ by a fixed exponential in $\ell$, proving the norm estimate.

Replace the initial displacement $g(y)$ by $g_h(y)=(a\cdot y)^h g(y)$. On the support cube the wave solution agrees by finite propagation with the one for the polynomial initial data $(a\cdot y)^h$ on all space. The latter is a polynomial in $c$ of degree at most $h$, by the finite series
$$
\sum_{r=0}^{\lfloor h/2\rfloor}
\frac{(ct)^{2r}}{(2r)!}\Delta_y^r (a\cdot y)^h.
$$
The signed speed average therefore equals $(a\cdot y)^h$ on a neighborhood of the cube. Its Fourier density $K_h$ as in (5) evaluates the $h$th derivative along $a$ at zero up to a unit phase. It has every absolute moment at each fixed $h$. On the two cones $W(k)\ge c\min(1,|\omega|)$, so
$$
\int \frac{|K_h(k)|^2}{W(k)}\,dk
\le C\|\rho_h\|_2^2\int_{\mathbb R^5}
\frac{|\widehat g_h(p)|^2}{|p|\min(1,|p|)}\,dp
\le C_1^{2h+2}.
$$
For $|p|\le1$ use $\|g_h\|_1$ and local integrability, and outside use Plancherel. Both $\|g_h\|_1$ and $\|g_h\|_2$ grow at most exponentially by compact support. Cauchy–Schwarz proves (10).

### Contradiction for bounded subsequences

Take $a$ on the normalized segments used after (8). For even $h\ge4$ the $h$th derivative of (8) with the new weights has norm at least
$$
\frac{\kappa}{3!\binom63}\frac{|W_j(h+6)|}{h+6}
\left(2-18\cdot2^{-h}\right).
$$
Indeed the two leading triples give the same tensor and every other $|x_S(a)|$ is at most $1/2$. Insert this in (10), integrate over the fixed direction patch and use (3). If there is a subsequence with $\mathcal R\le C_0$, the weights on that subsequence obey
$$
|W_j(h+6)|\le C_2^{h+1}
$$
after increasing the constant to handle $h=0,2$ by the given limits. This also works along changing ranks if the scalar coefficient limits are retained, because all color tensors used here have unit norm.

Consequently the finite scalar sums in (8) converge on every compact interval of real $x$ by the factorial denominator. Their limit is
$$
T_\infty(x)
=z_b^6\int_0^1 t^5\cosh(z_b x t)\,dt.
$$
Since $\Re z_b=-1/2$, integration by parts gives
$$
T_\infty(A)=-\frac{z_b^5}{2A}e^{-z_b A}(1+O(A^{-1}))
\quad(A\to+\infty).
$$
On the normalized segments, the mixed triples contribute at most $C e^{A/4}$ in the limit. Thus uniformly on the direction patch the limiting lower bound on the amplitude norm is $c e^{A/2}/A$ at all sufficiently large $A$. Use (6) and (3) for the entire part of the plane swept by $A$ above this threshold, of area at least $cA\,dA$ per radial interval. Fatou's lemma on the bounded subsequence now forces
$$
\liminf_j\mathcal R(\widetilde Y_j(W_j))
\ge c\int_{A_0}^{\infty} A^7 e^{-A}\frac{e^A}{A^2}\,dA
=+\infty .
$$
This contradiction proves (9). The borderline exponential at the prescribed point survives resummation even though the sharper exponential-in-cutoff estimate (1) used the special truncation.

## Consequence for the problem

The lower bound persists after taking the infimum over the allowed changes at every cutoff. Passing to a closure in the thermal seminorm of that affine class at a fixed cutoff cannot reduce it either. The argument only uses a diagonal *value* to infer nonstatic norm, by recovering it from increments on which the total energy is nonzero. It does not put a zero-frequency atom back into $\mathcal R$.

The free endpoint stays bounded through cancellation of the Ward pairing even though the nonstatic source cost diverges. Compact real-time support and the unchanged six-field form factor at zero transfer are essential to the proof. In the interacting theory we have neither this Gaussian Wick decomposition nor its free on-shell formula (8).

[The chart criterion](chart.md#a-sufficient-thermal-bound-retaining-the-mean-cancellation) uses a finite cutoff chosen separately at each rank and **separated Euclidean** fluctuation forms. It allows polynomial cost in that cutoff. Neither (1) for the original sharp weights nor (9) for the real-time limit excludes that criterion. In particular (9) gives no superpolynomial lower bound for the alternative weights at a single finite cutoff. The [filtered real-time tests](filter.md) use different limiting weights, vanishing at all even dimensions above six. They are outside the coefficient-limit hypothesis of (9).
