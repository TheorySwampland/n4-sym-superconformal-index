# Compact light boundary pole

Date: 2026-10-18. A fixed deficit-two inverse-axis block has a controlled one-sided boundary value. Its only zero-normal core pole on the physical small clump is the first outgoing axis pole; color confluence raises its order to at most two. A degree-one triangular identity isolates the singularity in one raw moment. Integrating that moment jointly with the marked root gives a uniform signed Cauchy functional, including when the pole meets an individual core endpoint. The remaining analytic moments retain their high-FI contour shifts and every endpoint curtain.

The resulting compact estimate is proved below for a real-phase, jointly integrated marked-root functional with the stated domain conditions. Identification with the exact continued physical current requires the actual mean-conditioned cycle and its boundary. In particular, a Fourier integral with a regulator-dependent complex trace is not covered. The general fixed-number pole extension is conditional on endpoint separation and does not establish the growing-deficit target.

## Exact outgoing symbol

Write $\Gamma(z)=\Gamma_e(z;p,q)$ and impose $tuw=pq$. The full supersymmetric pair factor is

$$
K(z)=\frac{\Gamma(tz)\Gamma(uz)\Gamma(wz)
\Gamma(t/z)\Gamma(u/z)\Gamma(w/z)}{\Gamma(z)\Gamma(1/z)}.
\tag{1}
$$

For an axis color $s\in\{t,u\}$, let $h$ be the other color. Reflection, $\Gamma(z)\Gamma(pq/z)=1$, gives the exact telescoping identity

$$
\prod_{j=0}^{L-1}K(s^jz)
=\frac{\Gamma(s^Lz)\Gamma(hz)\Gamma(s/z)
\Gamma(hs^{1-L}/z)}
{\Gamma(z)\Gamma(hs^Lz)\Gamma(s^{1-L}/z)\Gamma(sh/z)}.
\tag{2}
$$

Thus the interaction of a retained core coordinate with the inverse triple $\{v,v/s,v/s^2\}$ is

$$
K_{3,s}(z)
=\frac{\Gamma(s^3z)\Gamma(hz)\Gamma(s/z)
\Gamma(h/(s^2z))}
{\Gamma(z)\Gamma(s^3hz)\Gamma(1/(s^2z))\Gamma(sh/z)}.
\tag{3}
$$

Here $z$ is the ratio of the core root to the original marked root, with the orientation chosen as in (3). The outgoing first pole comes from $\Gamma(s^3z)$ and occurs at $z=s^{-3}$. The factor $1/\Gamma(z)$ removes a collision at the original marked root, not this shifted outgoing pole.

Put

$$
s=e^{\delta_s+2\pi i d_s},\qquad
\Delta_s=d_s-\frac{i\delta_s}{2\pi},\qquad
z=e^{2\pi i\xi},\qquad \delta_s>0.
\tag{4}
$$

The unshifted numerator poles of (3) have locations

| Location modulo $1$ | Imaginary part |
| --- | --- |
| $a_s=1-3\Delta_s$ | $3\delta_s/(2\pi)>0$ |
| $-\Delta_h$ | $\delta_h/(2\pi)$ |
| $\Delta_s$ | $-\delta_s/(2\pi)$ |
| $\Delta_h-2\Delta_s$ | $(2\delta_s-\delta_h)/(2\pi)$ |

The compact in [double-scalar-deficit-two-cycle.md](double-scalar-deficit-two-cycle.md), equation (5), has root argument half-width $L_0<\pi/6$. Therefore its core–marked-root difference satisfies $|\operatorname{Re}\xi|<L_0/\pi<1/6$. At the small-temperature cubic phase, $d_s\approx1/3$, so the last three families in the table stay a fixed tangential distance from this compact. Every nonzero nome layer, including reciprocal-gamma pole layers, has a fixed-temperature normal margin when

$$
\max(\delta_t,\delta_u)\ll\min(\operatorname{Im}\sigma,\operatorname{Im}\tau).
\tag{5}
$$

Consequently the only zero-normal poles on this compact are $a_t,a_u$, and both approach from above. This statement uses the full factor (1), including the third chiral and vector multiplets. It fails on a compact reaching the heavy phases $\pm d_s$, and it does not by itself give a uniform simultaneous temperature and regulator limit.

## Global color confluence

Let $R_s=\operatorname{Res}_{z=s}K(z)\,dz/z$ and let $W_s=R_s^2K(s^2)$ be the full axis activity, up to the common Cartan normalization. With $\kappa_\Gamma=[(p;p)_\infty(q;q)_\infty]^{-1}$, reflection gives

$$
W_s=\kappa_\Gamma^2
\frac{\Gamma(s^2)\Gamma(sh)^2\Gamma(h/s)
\Gamma(s^3)\Gamma(h/s^2)}
{\Gamma(s)^2\Gamma(1/s)\Gamma(h)^2
\Gamma(s^2h)\Gamma(1/s^2)\Gamma(s^3h)}.
\tag{6}
$$

Away from additional scalar and nome resonances, the only $t=u$ singularity is the simple factor $\Gamma(h/s)$. The two axis activities have opposite principal parts. Their full evaluated triple alphabets and all remaining source factors coincide at $t=u$, so the principal parts cancel after the two colors are added.

For $n$ retained core coordinates, multiplication of the grouped integrand by

$$
\prod_{j=1}^n(\xi_j-a_t)(\xi_j-a_u)
\tag{7}
$$

makes it holomorphic through color confluence, provided the remaining source is holomorphic. The boundary pole order is therefore at most two in each core coordinate.

This is a divided difference of two full determinant functionals. It is not a determinant whose one-body symbol has been independently color-summed at every core coordinate. Write the singular color combination as a divided difference in $\log t,\log u$, times a nonzero analytic conversion factor. Linear interpolation of these logarithms preserves positive radial logs and the common side of the outgoing poles. Interpolation of the fugacities themselves need not preserve $|s|>1$.

The divided difference is one scalar-parameter derivative integrated along that logarithmic segment. Differentiating a determinant gives a sum of $n$ determinants with one differentiated column. It introduces one additional derivative, not $n$ independent double-pole insertions.

## Conditional interior-pole extension

Here is the general fixed-number version of the contour argument. It is separate from the joint endpoint treatment below.

Suppose a moment weight on a finite real parameter interval is meromorphic in a fixed tube. Its poles whose normal distance may vanish all lie in the same closed half-plane, have total order $K$, and remain a fixed positive distance from the interval endpoints. All other poles retain a fixed normal margin. Assume that multiplication by the usual fixed-degree Laurent polynomial produces the analytic symbol required in [squashed-geronimus.md](squashed-geronimus.md), and that its source has the same spare analytic width.

The triangular identity and its boundary rank are unchanged. Low-FI raw moments may be deformed away from the one-sided poles. Their endpoint curtains have a fixed pole margin, so a fixed number of pole derivatives costs only a polynomial in the rank and the FI parameter. The existing source estimate therefore retains its quadratic source cost and its linear-rank light cost.

For high FI, deform in the direction of Fourier decay. On one half-line no pole is crossed; on the other, retain the crossed residues. For a pole of order $m$ at $a$, the residue matrix has the form

$$
\mathsf R_{jk}(\ell)
=e^{(A_j+B_k-\pi i\ell)a}
\sum_{q=0}^{m-1}c_q(A_j+B_k-\pi i\ell)^q,
\qquad \operatorname{rank}\mathsf R\le m.
\tag{8}
$$

The rank bound follows by expanding the polynomial in $A_j$. On the crossing half-line, the FI modulus at a crossed one-sided pole is at most one. Coalescing poles must be combined before estimating: a grouped residue is a Hermite divided difference, whose nodes and their convex hull remain in the same half-plane. It has a uniform derivative estimate without an inverse pole separation.

A determinant term has at most $k\le K$ residue columns. If $j$ other columns are endpoint curtains, the remaining $n-k-j$ columns are shifted segments. Up to fixed rank polynomials, its bound is

$$
\exp\{nB+CMn+nX-cMjR_{\min}^2\}
(1+|\ell|)^P |\ell|^{-j}
e^{-c(n-k-j)|\ell|}.
\tag{9}
$$

One safe fixed-$K$ choice is $P=K(K-1)$. Rank alone does not give a bound linear in $K$ for this degree: a $k$-minor of a single order-$m$ polynomial residue matrix can have FI degree $k(m-k)$. Thus the elementary uniform integration proof is stated for $n\gg K^2$. Split at $j=(n-K)/2$. Below that threshold, the shifted columns give $e^{-cMn}$ after choosing the fixed FI threshold large. Above it, the endpoint Gaussian and the integrable power $|\ell|^{P-j}$ give the same suppression. Completing $nX-cMn$ gives a quadratic source cost.

For the fixed deficit-two confluence, the direct residue rank is at most two and its extra FI degree at most one. No assertion for $K$ proportional to $n$ follows from this argument.

## Endpoint obstruction

Same-sidedness is insufficient for a pointwise estimate in the marked root. Even a simple pole can give

$$
\int_A^B\frac{dx}{x-B-i\delta}
=\log(-i\delta)-\log(A-B-i\delta),
\tag{10}
$$

whose modulus diverges logarithmically as $\delta\downarrow0$. Higher pole orders give powers of $\delta^{-1}$. A Gaussian-small coefficient at the endpoint is nonzero at fixed rank and does not remove this divergence.

The outgoing pole $x=a+c+i\delta$ reaches a core endpoint for an interior value of the marked coordinate $a$. The zero at $x=a$ does not cancel it when $c\ne0$. Therefore (9) cannot be applied pointwise in $a$ without an endpoint margin. One must integrate the singular raw moment and the marked root together.

## Degree-one reduction

Consider the single first-layer hyperbolic factor $\Gamma_h(\mu+x;ib,i/b)$ whose normal pole margin tends to zero. Set

$$
P_a(z)=1-\alpha(a)z,\qquad
z=e^{2\pi bx},\qquad \alpha(a)=e^{2\pi b\mu(a)}.
\tag{11}
$$

The exact gamma difference equation converts $P_a\Gamma_h(\mu+x)$ into a nonvanishing elementary exponential times $\Gamma_h(\mu+x+ib)$. More explicitly, with the convention of squashed-geronimus.md,

$$
P_a\Gamma_h(\mu+x)
=-i e^{\pi b(\mu+x)}\Gamma_h(\mu+x+ib),
\qquad
P_a\Psi_b(\mu+x)
=-e^{2\pi b(\mu+x)}\Psi_b(\mu+x+ib).
\tag{12}
$$

The shifted factor has a fixed positive normal margin. The remaining factors are included in a weight $H_a=P_aW_a$ to which the ordinary compact light estimate applies. If the orientation is reversed, the same argument uses a degree-one polynomial in $z^{-1}$.

For the moment matrix $\mathsf X_a$ of $W_a$, let $\mathsf Y_a$ be the moment matrix of $H_a$. With $\mathsf S$ the lower nilpotent row shift,

$$
(I-\alpha(a)\mathsf S)\mathsf X_a
=\mathsf Y_a+e_1\,\mathsf e_a^{\mathsf T},
\qquad
\det\mathsf X_a
=\det\mathsf Y_a+
\sum_k\operatorname{cof}_{1k}(\mathsf Y_a)\,\mathsf e_{a,k}.
\tag{13}
$$

The first-row correction is an extended raw moment, proportional to $\alpha(a)\mathsf X_{0k}$. Equation (13) is exact, requires no inverse matrix, and is linear in this one raw Cauchy integral. The cofactors contain only analytic $H_a$ moments. Any further fixed pole clearing needed for the enlarged saddle box is handled inside the existing compact theorem for $H_a$.

After one global color derivative, the singular part is a sum of terms containing one raw pole of order at most two, or one derivative of an analytic cofactor or scalar prefactor. It never requires assigning a singular raw moment to every core particle.

## Joint Cauchy functional

Let $I=[A,B]$, $L=B-A$, and suppose

$$
\operatorname{dist}\bigl(c,\{0,-L,L\}\bigr)\ge\rho>0,
\qquad |c|<L.
\tag{14}
$$

For a smooth amplitude $f$ on a fixed neighborhood of $I^2$, define

$$
\mathcal C_{m,\delta}[f]
=\int_A^B\int_A^B
\frac{f(x,a)}{(x-a-c-i\delta)^m}\,dx\,da,
\qquad 0<\delta<\rho/4.
\tag{15}
$$

There is a constant depending on $I,\rho,m$ such that

$$
|\mathcal C_{m,\delta}[f]|
\le C\|f\|_{C^m},
\tag{16}
$$

uniformly in $\delta$, and the one-sided distributional limit exists. For $c>0$, use $u=x-a-c$. Near $u=0$ the exact slice is

$$
g(u)=\int_A^{B-c-u}f(a+c+u,a)\,da.
\tag{17}
$$

Its endpoints and integrand are smooth, and holomorphic when $f$ is holomorphic. For $c<0$ the slice is $a\in[A-c-u,B]$. The exclusions in (14) keep the slice formula unchanged near the pole. Away from that neighborhood the denominator is uniformly bounded. Near it, Taylor subtraction proves the $m=1$ Cauchy estimate; integration by parts $m-1$ times reduces the general case to it. This proves (16) and retains the signed endpoint terms.

Consequently a low-FI cofactor term in (13) can be integrated jointly in $(a,x)$ using (16). Cauchy estimates on a spare analytic width control the finite number of amplitude derivatives. Applying the analytic cofactor estimate from squashed-geronimus.md then gives the same form of cost

$$
\exp\{nB+CMd+C(1+F^2+G^2)+Cd(F+G)\},
\tag{18}
$$

with fixed $d=O(1)$ for the deficit-two block, plus the explicit marked-root scalar cost and fixed rank polynomials. In particular, a pointwise $|\log\delta|$ bound is neither used nor integrated. This statement assumes the cofactors and external source have the uniform analytic bounds of the compact theorem on the stated joint domain.

## Joint high-FI estimate

First take fixed rectangular endpoints and a real affine FI phase. Let $\kappa\in\mathbb R$, $1+\kappa\ne0$, and put

$$
I_{m,\delta}(\ell)
=\int_{I^2}
\frac{e^{-\pi i\ell(x+\kappa a)}f(x,a)}
{(x-a-c-i\delta)^m}\,dx\,da.
\tag{19}
$$

For $|\ell|\ge1$,

$$
|I_{m,\delta}(\ell)|
\le C_m\|f\|_{C^{m+2}}(1+|\ell|)^{m-2},
\tag{20}
$$

uniformly in $\delta$. In particular, a simple pole contributes $O(|\ell|^{-1})$ and a double pole contributes $O(1)$.

To prove (20), use the tangent derivative $D=\partial_x+\partial_a$. It annihilates the Cauchy denominator and differentiates the phase by $-\pi i(1+\kappa)\ell$. Integrate by parts twice, retaining all four edges each time. The pole on an edge is either absent or a fixed distance from both corners, by (14). A one-dimensional signed Cauchy transform of order $m$ on such an edge is bounded by $C(1+|\ell|)^{m-1}$ times a fixed amplitude derivative norm. For $m=1$ this follows by subtracting the amplitude at the pole and bounding the constant-amplitude oscillatory Cauchy integral; for larger $m$, integrate by parts. A zero edge frequency, which occurs for $\kappa=0$, is also covered. The first edge term is therefore $O(|\ell|^{m-2})$. For the twice-integrated interior remainder, apply (16) to the amplitude including its FI phase; its $C^m$ norm costs at most $(1+|\ell|)^m$, cancelled by the two integrations by parts. This proves (20).

Now expand (13), and shift only the $n-1$ analytic core variables represented by its cofactor. Keep $(a,x)$ on the original real domain. The usual fixed normal shift of each analytic variable has a shifted segment and its two endpoint curtains. If $j$ of these $n-1$ variables are curtains, their contribution satisfies

$$
\begin{aligned}
|\mathcal T_j(\ell)|\le{}&
C\,\operatorname{poly}(n,M)
\exp\{nB+CMn+nX-cMjR_{\min}^2\}\\
&\times(1+|\ell|)^{m-2-j}
e^{-\pi\eta(n-1-j)|\ell|}.
\end{aligned}
\tag{21}
$$

Derivatives of the analytic cofactors, Gaussian, and source contribute fixed-degree rank and source polynomials. They do not change the number of shifted directions. For one global color derivative, the double-pole term uses $m=2$; derivatives of a scalar FI phase or an external coordinate can multiply the simple-pole estimate by one power of $\ell$, giving the same bound. Derivatives of a fixed shift parameter are treated before the estimate or with one spare derivative; they do not require an independent singularity in every column.

For $j\le(n-1)/2$, choosing the fixed FI threshold $\lambda$ large makes the integral over $|\ell|\ge\lambda M$ exponentially small in $Mn$. For $j>(n-1)/2$, the endpoint Gaussian absorbs the rank constants and $nX$. The all-curtain integral is convergent already for $n\ge3$ when $m\le2$. After pure-core normalization and completing $nX-cMn$, (21) gives

$$
\exp\{nB+C\delta_bMq+C(1+X^2)-c'Mn\}
\tag{22}
$$

up to the fixed marked-root cost and fixed-rank polynomial factors. This proves the high-FI part for the jointly integrated rectangular functional. No marked-root contour shift is used, and no endpoint curtain is discarded.

## Affine endpoint version

Reconditioning on the actual retained core mean can give real endpoints depending affinely on the marked coordinate. The same method has a conservative extension sufficient for fixed deficit and large rank. Its domain assumptions are the following.

* The joint $(x,a)$ domain is a compact polygon with uniformly bounded affine slopes, and the divisor $x-a-c=0$ stays a fixed distance from every vertex.
* Every intersection of that divisor with an edge is uniformly transverse. In coordinates $u=x-a-c$, the local slice endpoints are affine with uniformly bounded derivatives.
* The remaining analytic core intervals have a common normal strip and endpoint Gaussian bound. Their affine endpoint slopes are uniformly bounded; slopes of size $O(1/n)$ are allowed.
* All FI coefficients and affine trace targets are real on the real parameter domain. The source and weight derivatives have the same analytic bounds as above.

Under these conditions, the slice proof of (16) remains valid. After the other variables are written as shifted segments or curtains, their endpoint phases can depend on $a$. A finite number of derivatives costs a fixed polynomial in $|\ell|$ and $n$. It produces no exponential in $|\ell|$. The conservative replacement for (21), after the one global color derivative, is

$$
|\mathcal T_j(\ell)|
\le C\,\operatorname{poly}(n,M)
e^{nB+CMn+nX-cMjR_{\min}^2}
(1+|\ell|)^{P-j}
e^{-c(n-1-j)|\ell|},
\qquad P\le2.
\tag{23}
$$

A further fixed number of prescribed derivatives only increases the fixed integer $P$. For sufficiently large $n$, split at $j=(n-1)/2$ exactly as before. The large-$j$ powers are integrable and the endpoint Gaussian gives (22). This proves a fixed-deficit extension under the stated affine-domain conditions.

The sharper $1/|\ell|$ gain in (20) must not be asserted solely from endpoint slopes $O(1/n)$. The accumulated curtain phase can change the tangent FI frequency. A separate lower bound on that frequency would recover the sharper estimate; (23) avoids needing one.

## Fixed-block compact statement

The preceding arguments give the following precise local theorem. Let $n\asymp M$, with fixed rank and flavor changes, and let the deficit-two axis functional have the exact global color combination (6), (13). Assume the ordinary light factors and auxiliary source satisfy the hypotheses of squashed-geronimus.md. Assume also:

* The marked-root amplitude, the cleared cofactors, and the needed fixed number of derivatives are holomorphic and uniformly bounded on the coupled neighborhoods used above, including after the other core variables are shifted.
* The marked/core domain satisfies either the rectangular condition (14), or the affine polygon condition preceding (23).
* The actual real coarea functional is represented by the Fourier integral of these product-domain moments, with real affine trace phase. Its measure prefactor is known and bounded by a fixed rank polynomial. Any partition into affine domains retains all boundary terms.
* The activity, marked-root scalar, and marked-domain integration have an explicit common majorant $e^{B_{\mathrm{ext}}}$. The common analytic light bound is $e^{B_*}$ per retained core coordinate on this joint domain. These costs are retained, not inferred from the local Cauchy lemma.

Then, for sufficiently large $n$ in the affine case, the one-sided joint functional and its single global color divided difference obey

$$
\left|\frac{\mathcal E^T_{n,M}}
{Z^{\infty}_{SU,M,b}}\right|
\le
\exp\left\{
B_{\mathrm{ext}}+nB_*+CMd+C\delta_bMq+Cq
+C(1+F^2+G^2)+Cd(F+G)
\right\},
\qquad d=O(1).
\tag{24}
$$

Fixed rank polynomials are absorbed into $CMd+Cq+C$. For fixed rectangular endpoints and the sharpened estimate (21), $n\ge3$ suffices for high-FI integrability at confluence. The bound is uniform in the one-sided pole regulator when the real-phase coarea representation and the stated analytic bounds are uniform.

For low FI, apply the one-boundary-row expansion (13), the signed joint estimate (16), and the analytic cofactor bound, retaining the Gaussian FI factor of the compact theorem. For high FI, use (21) or (23) and the two curtain-count ranges described above. These prove (24). Derivatives in $x,a$ introduce only fixed-degree polynomials in $F,G,n,M$; their source part is absorbed by the existing $C(1+F^2+G^2)$ and $Cd(F+G)$. No additional $n(F+G)$ survives the estimate. The raw high-FI majorant contains $nX$, exactly as in the ordinary compact theorem, and the negative $cMn$ term absorbs it before (24) is stated.

Equation (24) is a local fixed-block theorem. It does not estimate $B_{\mathrm{ext}}$ for an arbitrary outer cycle or replace the physical action calculation controlling a long marked-root interval.

## Physical interface and remaining scope

The analytic conclusions established here are the exact symbol (3), same-sidedness on the specified physical compact, global color order at most two, the degree-one reduction (13), and the joint low- and high-FI estimates under their explicit domain and real-phase hypotheses.

At zero regulator, all physical holonomies and a real affine trace have real FI phase. Alternatively, an exact ratio-dependent $U(N)$ formulation, followed by division by its abelian factor and conditioning on the actual retained core mean, can keep the core trace real even before the regulator is removed. In that formulation the marked-root FI coefficient can be $\kappa=0$, which is allowed in (19). This is a normalization and cycle interface: the exact transformation and every resulting affine endpoint must be supplied by the physical contour argument, as in the actual-mean convention of [squashed-light-interface.md](squashed-light-interface.md), equation (27).

If instead one directly imposes the sum of all complex inverse-box holonomies, the triple contributes $3a-3\Delta_s$. Its FI scalar contains $e^{3\pi i\ell\Delta_s}$, which grows on one half-line at nonzero exterior regulator. A polynomial compact-endpoint tail cannot absorb that exponential. Equations (20)–(23) do not justify this different Fourier representation.

The boundary functional can also be defined first as a joint one-sided distribution and then pushed forward by the real trace map. In the interior, the pole normal $(1,-1)$ and the trace normal $(1,\kappa)$ are independent when $\kappa\ne-1$. The integrable high-FI estimate gives a well-defined Fourier reconstruction of that pushforward. Identifying it with a particular analytically continued compact physical cycle, including its face and vertex currents, remains a separate step unless the actual mean-conditioned domain has already been established.

No growing-deficit estimate is proved. The conditional general-$K$ residue argument above requires $n\gg K^2$, while the fixed deficit-two argument uses one singular raw moment and one global color derivative. A growing-deficit argument would need controlled jet and factorial combinatorics, together with uniform joint-domain margins, rather than merely substituting $K=O(D)$ into (9). Extending the estimate to $D\le\varepsilon N$, verifying the actual affine-domain margins, and retaining the exact outer-cycle normalization and remainder are not consequences of the local result.
