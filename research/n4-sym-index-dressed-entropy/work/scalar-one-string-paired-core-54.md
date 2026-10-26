# One scalar string and its paired core current

Date: 2026-10-27. Batch 54. A composition consisting of one scalar string and singleton variables admits an exact reduction to the physical singleton core with a specific paired-character insertion. The two endpoint alphabets are proportional. On positive real fugacities, the insertion is a sum of squares and has a pointwise comparison with logarithmic cost \(O(n/\ell)+O_\beta(1)\), where \(\ell\) is the string length and \(n\) is the singleton count. This comparison passes through a positive core integral.

For complex fugacities, the same formula identifies the additional physical current that needs control. A surviving flavor pole produces an explicit mixed-flavor endpoint observable after the core projection. Thus the center integral is not exhausted by scalar-merging residues. Neither its pointwise analytic bound nor its positive-real comparison supplies a norm comparison with the complex zero-defect core.

## Exact physical partition

Use the full original source and charge relation
\[
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p.
\tag{1}
\]
Every plethystic operation below includes this relation and all Adams modes. Write \(h_m=h(x^m,u^m,v^m,p^m)\). Work initially in a strict transverse analytic chamber and on the actual exterior comparison circle
\[
|x|=R=e^{\kappa/N^2}>1,
\qquad \kappa>0,
\qquad N=n+\ell,
\qquad n\ge1,\quad \ell\ge2.
\tag{2}
\]
The scale in (2) is the original scalar regulator scale. It is not replaced by a fixed exterior annulus. The identities also hold on any common domain on which their stated contours and analytic source exist.

Let \(W=\{w_1,\ldots,w_n\}\) be the singleton variables and let the long string be \(\{z,xz,\ldots,x^{\ell-1}z\}\). Set
\[
P_m(W)=\sum_{i=1}^n w_i^m,
\qquad E_j=\frac{j(j-1)}2,
\qquad S_\ell(x)=\sum_{a=0}^{\ell-1}x^a.
\]
The retained core source and the within-string source are
\[
\mathcal A_n(W)=\operatorname{PE}[g(P_1(W)P_{-1}(W)-1)],
\qquad
\mathcal B_\ell=\operatorname{PE}[h(1-x)S_\ell(x)S_\ell(x^{-1})].
\tag{3}
\]
In particular, the SU subtraction remains in \(\mathcal A_n\). It is not repeated in \(\mathcal B_\ell\).

For an insertion \(F\), define the normalized exterior core functional by the actual common-circle integral
\[
\mathscr P_n^{\mathrm{out}}[F]
=\frac{(x;x)_n x^{-E_n}}{n!}
\oint_{\mathbb T^n}
\det\left[\frac1{1-xw_i/w_j}\right]
\mathcal A_n(W)F(W)
\prod_i\frac{dw_i}{2\pi i w_i}.
\tag{4}
\]
For a common-scaling-invariant insertion, this is the corresponding scalar-normalized SU core functional. Keeping the displayed common-circle representation also defines the exact center projection for a noninvariant insertion. No new trace condition is imposed on the string centers.

Denote by \(\mathscr J_{N;\ell,1^n}\) the actual normalized contribution of the partition \((\ell,1^n)\) in [the complete signed string identity](scalar-chain-continuation.md). Its sign is \((-1)^{\ell-1}\) and its Weyl factor is \(1/n!\). The weighted Cauchy product formula gives
\[
\boxed{
\mathscr J_{N;\ell,1^n}
=C_{N,\ell}\,\mathscr P_n^{\mathrm{out}}[\mathcal V_\ell],
\qquad
C_{N,\ell}
=(-1)^{\ell-1}
\frac{(x;x)_N}{(x;x)_n}
\frac{x^{-E_\ell}}{1-x^\ell}\,\mathcal B_\ell.
}
\tag{5}
\]
All factors in (5) belong to the original partition contribution. In particular, \(C_{N,\ell}\) is not an independently normalized long-string index.

## Full pair telescoping

Define
\[
H(t)=\operatorname{PE}[ht]
=\frac{(uvt;p,q)_\infty(pt;p,q)_\infty(qt;p,q)_\infty}
{(ut;p,q)_\infty(vt;p,q)_\infty(pqt;p,q)_\infty}.
\tag{6}
\]
The two orientations of the regular interaction between the long string and one singleton telescope to
\[
\frac{H(t)}{H(x^\ell t)}
\frac{H(x^{1-\ell}/t)}{H(x/t)},
\qquad t=z/w_i.
\tag{7}
\]
The scalar pair interaction also telescopes. Combining it with (7) gives the complete physical cross interaction
\[
\begin{aligned}
\mathcal R_\ell(t)
={}&x^{-\ell}
\frac{(1-t)(1-x^{\ell-1}t)}{(1-x^\ell t)(1-x^{-1}t)}
\frac{H(t)}{H(x^\ell t)}
\frac{H(x^{1-\ell}/t)}{H(x/t)},\\
\mathcal V_\ell(W)
={}&\oint_{|z|=1}\prod_{i=1}^n\mathcal R_\ell(z/w_i)
\frac{dz}{2\pi i z}.
\end{aligned}
\tag{8}
\]
Thus (5) has integrated the extra center into an explicit, symmetric, common-scaling-invariant core observable. The full physical source remains in both the core and the observable.

There is a useful stronger expression. With \(\Gamma(a)=\Gamma(a;p,q)\), the full physical unordered pair is
\[
\mathcal W(t)=
\frac{\Gamma(xt)\Gamma(x/t)
\Gamma(ut)\Gamma(u/t)
\Gamma(vt)\Gamma(v/t)}{\Gamma(t)\Gamma(1/t)}.
\]
Using \(pq=xuv\) and \(\Gamma(a)\Gamma(pq/a)=1\), its product over the string is
\[
\boxed{
\mathcal R_\ell(t)=\prod_{a=0}^{\ell-1}\mathcal W(x^a t)
=\frac{\Gamma(x^\ell t)\Gamma(x^\ell uv t)\Gamma(ut)\Gamma(vt)}
{\Gamma(t)\Gamma(uvt)\Gamma(x^\ell ut)\Gamma(x^\ell vt)}.
}
\tag{9}
\]
For example, the scalar and vector factors first leave \(\Gamma(x^\ell t)/\Gamma(t)\) and \(\Gamma(x/t)/\Gamma(x^{1-\ell}/t)\). The crossed \(u,v\) factors leave \(\Gamma(ut)/\Gamma(x^\ell ut)\) and \(\Gamma(vt)/\Gamma(x^\ell vt)\). Reflection gives (9). This derivation retains the physical scalar cross factor, including its normalization; it is stronger than telescoping the regular letter alone.

## Paired alphabet after center projection

On the exterior circle, rewrite the scalar factor in (8) as
\[
x^{-(\ell+1)}
\frac{1-t}{1-x^{-1}t}
\frac{1-x^{1-\ell}/t}{1-x^{-\ell}/t}.
\]
Introduce virtual alphabets by their Adams substitutions:
\[
A_\ell=x^{-1}-1+h(1-x^\ell),
\qquad
B_\ell=x^{-\ell}-x^{1-\ell}+h(x^{1-\ell}-x).
\tag{10}
\]
They obey the exact identity
\[
\boxed{B_\ell=x^{1-\ell}A_\ell,\qquad
\mathcal R_\ell(t)
=x^{-(\ell+1)}\operatorname{PE}[A_\ell t+B_\ell/t].}
\tag{11}
\]
The scalar negative powers in (10) use their convergent exterior expansions. The original physical transverse grading is unchanged.

To distinguish a complete symmetric function from the source letter \(h\), write \(\mathsf h_r[U]\) for the coefficient defined by
\[
\sum_{r\ge0}\mathsf h_r[U]s^r=\operatorname{PE}[sU].
\tag{12}
\]
The center projection in (8) now has the explicit diagonal expansion
\[
\boxed{
\mathcal V_\ell(W)
=x^{-n(\ell+1)}
\sum_{r\ge0}x^{(1-\ell)r}
\mathsf h_r[A_\ell W^{-1}]\,
\mathsf h_r[A_\ell W].
}
\tag{13}
\]
Here \(W\) denotes the alphabet with power sums \(P_m(W)\). The series converges on the stated exterior contour and strict transverse chamber. Equivalently, its coefficients can first be obtained by the normally convergent center integral. Common scaling forces equality of the two degrees; arbitrary independent gauge marks do not appear in (13).

Consequently the required post-gauge packet is specifically
\[
\mathscr P_n^{\mathrm{out}}
\!\left[\mathsf h_r[A_\ell W^{-1}]
\mathsf h_r[A_\ell W]\right],
\qquad r=0,1,2,\ldots,
\tag{14}
\]
with the exact weights in (13). This is a restricted paired-character current of the actual physical source. It is not the unrestricted marked packet considered in [batch 52](scalar-long-string-source-factor-52.md).

## Positive-real comparison

Assume in this section that \(x=R>1\) and \(u,v,p,q\) are positive real, satisfy \(pq=Ruv\), and stay in a strict transverse subchamber. Every Adams value of \(A_\ell\) is then real. For \(|w_i|=1\), (13) gives
\[
\boxed{
\mathcal V_\ell(W)
=R^{-n(\ell+1)}
\sum_{r\ge0}R^{(1-\ell)r}
\left|\mathsf h_r[A_\ell W]\right|^2
\ge R^{-n(\ell+1)}.
}
\tag{15}
\]
No positivity of the letter coefficients is required.

For a useful upper bound, move the center to
\[
z=R^{(1-\ell)/2}y,\qquad |y|=1,
\qquad
c_m=R^{(1-\ell)m/2}
\{R^{-m}-1+h_m(1-R^{\ell m})\}.
\tag{16}
\]
The scalar inner poles have radius \(R^{-\ell}\), below this contour. All source poles remain outside the intervening annulus for sufficiently large \(N\), by the fixed transverse margin and \(\ell\le N\). On the midpoint contour the integrand is the positive real function
\[
\mathcal V_\ell(W)
=R^{-n(\ell+1)}
\oint_{|y|=1}
\exp\left[
\sum_{m\ge1}\frac{c_m}{m}
\{y^mP_{-m}(W)+y^{-m}P_m(W)\}\right]
\frac{dy}{2\pi i y}.
\tag{17}
\]
The exponent has zero angular mean, so Jensen's inequality also proves the lower bound in (15).

Split \(c_m\) into its scalar and regular-source parts. The scalar part obeys the exact sum
\[
\sum_{m\ge1}\frac{|c_m^{\mathrm{sc}}|}{m}
=\log\frac{1-R^{-(\ell+1)/2}}{1-R^{-(\ell-1)/2}}
\le\log\frac{\ell+1}{\ell-1}.
\tag{18}
\]
The last inequality follows from concavity of \(1-e^{-s}\). The strict transverse chamber gives \(|h_m|\le C_\beta e^{-\eta m}\), and hence, at the original radius (2),
\[
\begin{aligned}
\sum_{m\ge1}\frac{|c_m^{\mathrm{reg}}|}{m}
&\le\sum_{m\ge1}\frac{|h_m|}{m}
\left[R^{(\ell+1)m/2}-R^{-(\ell-1)m/2}\right]\\
&\le C_{\beta,\kappa}\frac{\kappa\ell}{N^2}.
\end{aligned}
\tag{19}
\]
Since \(|P_m(W)|\le n\), equations (15)–(19) prove the pointwise comparison
\[
\boxed{
R^{-n(\ell+1)}
\le\mathcal V_\ell(W)
\le R^{-n(\ell+1)}
\exp\left[
2n\log\frac{\ell+1}{\ell-1}
+C_{\beta,\kappa}\frac{\kappa n\ell}{N^2}
\right].
}
\tag{20}
\]
The additional logarithmic cost is \(O(n/\ell)+O_{\beta,\kappa}(1)\). This estimate concerns a long string coupled to an extensive singleton core; it is not an estimate for a fixed number of remaining centers.

The normalized exterior core measure in (4) is positive on this real chamber. Indeed, its scalar part is
\[
\frac{(R;R)_n}{(1-R)^n}
\prod_{i<j}
\frac{(1-w_i/w_j)(1-w_j/w_i)}
{(1-Rw_i/w_j)(1-Rw_j/w_i)},
\tag{21}
\]
which is nonnegative on the unit torus, while \(\mathcal A_n\) is the exponential of a real function. The scalar prefactor in (21) is positive. Thus (20) passes directly through the actual core integral:
\[
\begin{aligned}
R^{-n(\ell+1)}\mathscr P_n^{\mathrm{out}}[1]
\le{}&\mathscr P_n^{\mathrm{out}}[\mathcal V_\ell]\\
\le{}&R^{-n(\ell+1)}
e^{\,2n\log((\ell+1)/(\ell-1))
+C_{\beta,\kappa}\kappa n\ell/N^2}
\mathscr P_n^{\mathrm{out}}[1].
\end{aligned}
\tag{22}
\]
The exact prefactor \(C_{N,\ell}\) in (5) is also positive here. Equations (5) and (22) therefore compare this actual partition contribution with its physical core on the positive-real slice. They do not give a comparison of original-charge coefficient norms or of complex angular integrals. Positivity for general string compositions is a separate question from the single-string calculation above.

## Surviving flavor pole

The full source prevents scalar residues from exhausting (8). For generic parameters, let
\[
t_u=u x^{1-\ell}.
\tag{23}
\]
The factor \(H(x^{1-\ell}/t)\) in (8) has a pole at \(t=t_u\), because its first \(u\)-denominator vanishes. The rational scalar factor and the other source factors are finite and nonzero there for generic nonresonant parameters.

The same fact is transparent after reflecting the four denominator factors in (9):
\[
\begin{aligned}
\mathcal R_\ell(t)={}&
\Gamma(x^\ell t)\Gamma(x^\ell uv t)\Gamma(ut)\Gamma(vt)\\
&\times\Gamma(pq/t)\Gamma(x/t)
\Gamma(x^{1-\ell}v/t)\Gamma(x^{1-\ell}u/t).
\end{aligned}
\tag{24}
\]
The last factor is \(\Gamma(t_u/t)\). Since
\[
\lim_{a\to1}(1-a)\Gamma(a;p,q)
=\frac1{(p;p)_\infty(q;q)_\infty},
\]
the nonzero first-pole coefficient is explicitly
\[
\begin{aligned}
r_{\ell,u}
:={}&\lim_{t\to t_u}(1-t_u/t)\mathcal R_\ell(t)\\
={}&\frac{
\left[
\Gamma(x^\ell t)\Gamma(x^\ell uv t)\Gamma(ut)\Gamma(vt)
\Gamma(pq/t)\Gamma(x/t)\Gamma(x^{1-\ell}v/t)
\right]_{t=t_u}}
{(p;p)_\infty(q;q)_\infty}.
\end{aligned}
\tag{25}
\]
The qualifier “generic” here only separates coincident pole families. The kernel identities hold meromorphically at the physical specializations. When \(u=v\), the first flavor pole is generically double rather than removed; its contour residue then also contains a derivative of the remaining factors. Coincident \(p,q\) descendant poles are likewise handled by their actual multiplicities.

For distinct generic core variables, crossing the pole \(z=t_u w_j\) in the center contour produces
\[
\operatorname*{Res}_{z=t_u w_j}
\left[\prod_{i=1}^n\mathcal R_\ell(z/w_i)\frac{dz}{z}\right]
=r_{\ell,u}\prod_{i\ne j}\mathcal R_\ell(t_u w_j/w_i).
\tag{26}
\]
After the physical core projection, the corresponding layer therefore requires the explicit symmetric observable
\[
\boxed{
r_{\ell,u}\,
\mathscr P_n^{\mathrm{out}}
\!\left[
\sum_{j=1}^n\prod_{i\ne j}
\mathcal R_\ell(u x^{1-\ell}w_j/w_i)
\right].
}
\tag{27}
\]
Equation (27) is an actual post-gauge mixed-flavor endpoint current. It is not an independently chosen mark. Its source uses the same original four fugacities, with the specific flavor endpoint shift forced by the pole. For \(n=1\), its insertion equals one and the residue coefficient is already nonzero, so there is no universal cancellation of this pole by core projection.

The descendant poles \(z=t_u p^a q^b w_j\), \(a,b\ge0\), give further shifted versions, with their actual multiplicities. A small inward displacement of the original center contour can cross just the near-unit scalar poles and retain an inner contour above all these flavor poles. Continuing farther requires these flavor currents as well as the remaining contour. Omitting the inner contour after the scalar-merging residues would omit part of the full physical source.

This also explains a precise limitation of a finite packet based on the endpoint alphabet. Its negative generating vertex contains
\[
\operatorname{PE}[B_\ell y]
=\frac{1-x^{1-\ell}y}{1-x^{-\ell}y}
\frac{H(x^{1-\ell}y)}{H(xy)}.
\tag{28}
\]
For generic fugacities, (28) has the uncanceled poles
\(y=(u x^{1-\ell}p^a q^b)^{-1}\) for infinitely many \((a,b)\). It is therefore not rational in \(y\). Its Taylor coefficients cannot obey a fixed finite-order linear recurrence with coefficients independent of that Taylor index: such a recurrence would make (28) rational. This excludes that particular finite companion-matrix closure of the paired packet. It does not exclude other identities for elliptic hypergeometric integrals or a source-specific estimate for the infinite packet (14).

## Complex-current requirement

At complex fugacities, the two factors in (13) are no longer conjugates. The sum-of-squares inequality and the positive-measure passage in (22) therefore do not apply. An ordinary analytic coefficient bound for the insertion is available: the scalar endpoint denominators contribute at most \(e^{O(n\log N)}\) at (2), and the full regular cross source has effective endpoint count \(4n\), hence coefficient cost \(e^{O_\beta(n)}\) by [the exact endpoint norm](scalar-long-string-source-factor-52.md). Center projection is contractive for that full coefficient norm. This is a norm of the insertion before applying a cancellation-sensitive core functional.

The missing complex estimate is consequently concrete: control the weighted diagonal sum of the actual paired core currents (14), or equivalently the gamma-ratio defect (8)–(9), in the original four-charge coefficient norm. The pole current (27) identifies what a further contour argument must retain. No comparison with \(\mathscr P_n^{\mathrm{out}}[1]\) follows merely from a small insertion norm, and no scalar capture statement is inferred here from the positive-real slice.
