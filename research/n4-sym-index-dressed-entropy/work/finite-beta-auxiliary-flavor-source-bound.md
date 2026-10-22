# Source control at the auxiliary complex flavor

Date: 2026-10-22. The whole-pencil source estimate extends to the actual auxiliary crossing flavor, including a negative vertical flavor displacement. The completed kernel is formed from the full gamma source and the Bethe multiplier at that same auxiliary flavor. Its additional positive Fourier mass is controlled after heat smoothing.

Consequently the exact auxiliary Bethe pencil has the same subquadratic smoothed source bound in the remaining wall region. On every regular member, unsmoothing gives an actual gamma-source bound with an explicit divisor-clearance cost. The comparison with the full coefficient determinant-line frame and its resolved contact norm remains a separate task. These deductions await independent review.

## Auxiliary source and exact completion

Fix the original torus and benchmark
\[
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad p=e^{2\pi i\tau},\qquad N=3k.
\tag{1}
\]
All estimates below hold for \(N\ge N_0(M)\), with constants depending only on the fixed benchmark and the fixed constant \(M\). Allow any flavor
\[
\eta=X_\eta+Y_\eta\tau,\qquad
\left|\eta+\frac25\right|\le\frac{M}{N^2}.
\tag{2}
\]
Here \(X_\eta,Y_\eta\) are real, and \(Y_\eta\) may have either sign. In particular,
\[
|X_\eta+2/5|+|Y_\eta|\le C_MN^{-2}.
\tag{3}
\]

Set \(a_\eta=e^{2\pi i\eta}\). The complete balanced auxiliary pair source and its multiplier are
\[
W_\eta(z)=
\frac{\Gamma(a_\eta^2z;p,p)\Gamma(a_\eta^2/z;p,p)
\Gamma((p/a_\eta)z;p,p)^2
\Gamma((p/a_\eta)/z;p,p)^2}
{\Gamma(z;p,p)\Gamma(1/z;p,p)},
\qquad
R_\eta(z)=\frac{W_\eta(pz)}{W_\eta(z)}.
\tag{4}
\]
No positivity or modulus restriction on \(a_\eta\) is used. All factors have their actual auxiliary flavor.

For a particle difference \(u=X+Y\tau\), define
\[
f_\eta(u)=\log|W_\eta(e^{2\pi iu})|,\qquad
g_\eta(u)=\log|R_\eta(e^{2\pi iu})|,
\qquad
\Phi_\eta(u)=f_\eta(u)-Yg_\eta(u).
\tag{5}
\]
The shift identity and balance make \(\Phi_\eta\) even and periodic.

For the fixed torus character and dual lattice vector
\[
\chi_{n,b}(u)=e^{2\pi i(nX+bY)},\qquad
w=n\tau-b,\qquad x=\operatorname{Re}w,
\tag{6}
\]
put
\[
\vartheta=2\pi(nX_\eta+bY_\eta),
\]
\[
D_{Y_\eta}(\vartheta)
=2-2\cos(2\vartheta)
+4Y_\eta[\cos(2\vartheta)-\cos\vartheta],
\qquad
C(\vartheta)=2[\sin(2\vartheta)-2\sin\vartheta].
\tag{7}
\]
Then the exact auxiliary-flavor Fourier coefficients are
\[
\boxed{
\widehat\Phi_\eta(n,b)
=-\frac{y}{2\pi}
\left[
\frac{D_{Y_\eta}(\vartheta)}{|w|^2}
+\frac{C(\vartheta)x}{\pi|w|^4}
\right],\qquad (n,b)\ne(0,0),
}
\tag{8}
\]
\[
\boxed{\widehat\Phi_\eta(0,0)
=4\pi yY_\eta(1-Y_\eta)^2.}
\tag{9}
\]

These identities extend equations (7)--(13) of [the physical positive-mode calculation](finite-beta-physical-source-positive-mode.md), with no one-sided assumption on \(Y_\eta\). To see this directly, use its fixed periodic primitives \(T,H\). Their exact identity is
\[
\begin{aligned}
\Phi_\eta(u)={}&
H(u+2\eta)-H(u-2\eta)
-2H(u+\eta)+2H(u-\eta)\\
&+(2Y_\eta-1)[T(u+2\eta)+T(u-2\eta)]\\
&-2Y_\eta[T(u+\eta)+T(u-\eta)]+2T(u)
+4\pi yY_\eta(1-Y_\eta)^2.
\end{aligned}
\tag{10}
\]
The additive flavors in (4) have vertical coordinates \(2Y_\eta,1-Y_\eta,0\), with multiplicities \(1,2,-1\). Their weighted vertical sum is still \(2\), so the same polynomial cancellation proves (10) for both signs. The global gamma shift identity supplies this continuation even when one displayed argument lies outside the strip used to derive a convergent Fourier expansion.

## Positive Fourier mass with either sign

Write \(\eta_0=-2/5\), and let \(\Phi_0=\Phi_{\eta_0}\). The established fixed-benchmark sign statement is
\[
\widehat\Phi_0(n,b)\le0
\quad\hbox{outside }(n,b)=(1,0),(-1,0),
\qquad
\widehat\Phi_0(\pm1,0)=\sigma,
\tag{11}
\]
where
\[
\sigma=2.847004176971\ldots
\tag{12}
\]
has the exact expression (17) in the cited positive-mode note.

At a general flavor in (2), \(D_{Y_\eta}\) need not be nonnegative. The sufficient replacement is
\[
\boxed{(D_{Y_\eta}(\vartheta))_-\le8|Y_\eta|.}
\tag{13}
\]
Indeed \(2-2\cos2\vartheta\ge0\), and
\(|\cos2\vartheta-\cos\vartheta|\le2\). Thus (8) gives
\[
\boxed{
(\widehat\Phi_\eta(n,b))_+
\le C\left(\frac{|Y_\eta|}{|w|^2}+\frac1{|w|^3}\right).
}
\tag{14}
\]

For low frequencies, the fixed lattice norm equivalence gives
\[
|\vartheta+4\pi n/5|
\le C|\eta-\eta_0|\,|w|.
\]
Differentiating the bounded trigonometric functions in (7)--(8), or using the mean-value theorem, gives
\[
|\widehat\Phi_\eta(n,b)-\widehat\Phi_0(n,b)|
\le C|\eta-\eta_0|
\left(|w|^{-1}+|w|^{-2}\right).
\tag{15}
\]
In particular \(\widehat\Phi_\eta(\pm1,0)=\sigma+O_M(N^{-2})\).

For \(0<t<t_0<1\), the fixed two-dimensional lattice has
\[
\begin{aligned}
\sum_{0<|w|\le N}|w|^{-1}&\le CN,\\
\sum_{0<|w|\le N}|w|^{-2}&\le C\log(N+1),\\
\sum_{|w|>N}|w|^{-3}&\le C/N,\\
\sum_{w\ne0}|w|^{-2}e^{-t^2|w|^2}
&\le C\log(2+1/t).
\end{aligned}
\tag{16}
\]
These follow by counting lattice points in dyadic annuli. The exponential factor makes the annuli beyond \(t^{-1}\) summable.

Use the nonpositivity in (11) and the difference bound (15) inside \(|w|\le N\). Use (14), (3), and (16) outside it. This proves the auxiliary replacement for the physical positive-mass bound:
\[
\boxed{
\sum_{(n,b)\notin\{(0,0),(1,0),(-1,0)\}}
(\widehat\Phi_\eta(n,b))_+
e^{-t^2|w|^2}
\le\frac{C_M}{N}
+\frac{C_M}{N^2}\log(2+1/t).
}
\tag{17}
\]

The last logarithm is the possible negative-\(Y_\eta\) contribution of the inverse-square tail. An unsmoothed summability assertion for that positive tail is not required.

## Uniform auxiliary heat energy

For any \(N\) torus points, counted with multiplicity, set
\[
\mu=\frac1N\sum_i\delta_{u_i},\qquad
\widehat\mu(n,b)=\frac1N\sum_i\overline{\chi_{n,b}(u_i)}.
\tag{18}
\]
Let \(\Phi_{\eta,t}\) denote heat smoothing with multiplier
\(e^{-t^2|w|^2}\). Fourier inversion gives
\[
\sum_{i<j}\Phi_{\eta,t}(u_i-u_j)
=\frac{N^2}{2}\sum_{n,b}\widehat\Phi_\eta(n,b)
e^{-t^2|w|^2}|\widehat\mu(n,b)|^2
-\frac N2\Phi_{\eta,t}(0).
\tag{19}
\]

Uniformly over (2),
\[
\Phi_{\eta,t}(0)=2\log t+O_M(1).
\tag{20}
\]
One way to check uniformity for both signs is (10): the four shifted divisor points stay a fixed distance from zero, and \(H\) has absolutely summable inverse-cube Fourier coefficients. The shifted heat-smoothed terms are therefore uniformly bounded. Fixed-lattice counting gives \(\sum_{w\ne0}|w|^{-2}e^{-t^2|w|^2}=(2\pi/y)\log(1/t)+O(1)\); with \(\widehat T(w)=-y/(2\pi|w|^2)\), this says \(T_t(0)=\log t+O(1)\). The unshifted \(2T_t(0)\) supplies exactly (20).

Use \(|\widehat\mu|\le1\), (9), (15), (17), and (20) in (19). The result is
\[
\boxed{
\sum_{i<j}\Phi_{\eta,t}(u_i-u_j)
\le
\sigma N^2|\widehat\mu(1,0)|^2
+N\log(1/t)
+C_M[N+\log(2+1/t)].
}
\tag{21}
\]

This is an inequality for the completed source at the auxiliary flavor itself. It holds for all point configurations and includes multiple points because its kernel is smoothed.

## Exact auxiliary pencil

At the selected crossing of [the exact theta-pencil theorem](finite-beta-wall-exact-theta-pencil.md), the original additive flavor is
\[
\eta_*=-\frac25+\frac{\omega\nu_*}{2\pi i},
\qquad \omega=w/k,\qquad
|\nu_*|\le\frac{C}{k|w|}.
\tag{22}
\]
Thus \(|\eta_*+2/5|\le C/k^2=C'/N^2\), exactly the domain (2). Its direction need not agree with the physical positive regulator direction.

Lift that exact pencil to the literal full-rank line as in [the full coefficient-source interface](finite-beta-pencil-physical-source-interface-23.md). Its root measure obeys [the uniform two-character pencil moment bound](finite-beta-theta-pencil-low-moment.md):
\[
|\widehat\mu_\varepsilon(1,0)|
\le C\frac{H+\log(k+1)}{N},\qquad
\varepsilon\in\mathbb P^1,\qquad N=3k.
\tag{23}
\]
The character here is the fixed original-torus character
\(\chi_0(X+Y\tau)=e^{2\pi iX}\).

Combining (21) and (23) gives, uniformly over the full projective pencil,
\[
\boxed{
\sum_{i<j}
\Phi_{\eta_*,t}(u_i(\varepsilon)-u_j(\varepsilon))
\le C_M(H+\log(k+1))^2
+(N+C_M)\log(1/t)+C_MN.
}
\tag{24}
\]
The harmless bounded difference between \(\log(2+1/t)\) and \(\log(1/t)\) has been absorbed.

In the remaining deep-wall region,
\[
R=|w|^2\ge e^{c\sqrt{\log k}},\qquad H=ky/R=o(k).
\tag{25}
\]
For every smoothing scale in
\[
e^{-C_0(H+\log^2(k+1))}\le t<t_0,
\tag{26}
\]
the right side of (24) is
\[
O_M\!\left(H^2+kH+k\log^2(k+1)\right)=o(k^2).
\tag{27}
\]
Both the source and the exact pencil in this statement have flavor \(\eta_*\).

## Same-flavor Bethe source on the regular pencil

Define the actual auxiliary Bethe multipliers by
\[
\mathcal A_i^{\eta_*}
=\prod_{j\ne i}R_{\eta_*}(e^{2\pi i(u_i-u_j)}).
\tag{28}
\]
The full completion identity is
\[
\log|\mathcal W_N^{\eta_*}|
=\sum_{i<j}\Phi_{\eta_*}(u_i-u_j)
+\sum_iY_i\log|\mathcal A_i^{\eta_*}|.
\tag{29}
\]

Every regular member of the exact pencil satisfies
\(\mathcal A_i^{\eta_*}=1\). Therefore the last term of (29) vanishes exactly for the same gamma source used in (24). No multiplier at a different flavor occurs in this cancellation.

Let \(r>0\) be the minimum distance of the nonzero pair differences from the same-flavor divisor classes
\[
0,\qquad \pm\eta_*,\qquad \pm2\eta_*.
\tag{30}
\]
Their classes remain uniformly separated in the flavor disk (2). The logarithmic local expansions of \(\Phi_{\eta_*}\), with the same heat comparison as in the physical positive-mode proof, give
\[
\boxed{
\log|\mathcal W_N^{\eta_*}|
\le \sigma N^2|\widehat\mu(1,0)|^2
+C_MN[\log(N+1)+\log(1/r)].
}
\tag{31}
\]
The extra logarithm in (17) is absorbed by the displayed \(N\log(1/r)\) and \(N\log(N+1)\) allowance.

Using (23), every regular pencil member consequently satisfies the genuine auxiliary Bethe gamma-source bound
\[
\boxed{
\log|\mathcal W_{3k}^{\eta_*}|
\le C_M(H+\log(k+1))^2
+C_Mk[\log(k+1)+\log(1/r)].
}
\tag{32}
\]
In particular this is subquadratic whenever \(H=o(k)\) and \(\log(1/r)=o(k)\).

## Interface with the canonical source

Equations (24) and (32) resolve the flavor mismatch in the source input. The first is global on the root pencil but smoothed; the second is the uncontracted full gamma coefficient on its regular Bethe locus, with the contact cost explicit.

The coefficient source line also contains the canonical root-to-coefficient Jacobian, the target cofactor, the auxiliary determinant, and the physical period transport. Their norm comparison is not contained in (32). At a finite-target chiral contact, the resolved source can be holomorphic even though the ordinary gamma scalar in (29) has a pole. Its limit must therefore be taken in the actual canonical and target frame, with all source-weighted strata retained.

The companion source lane owns that determinant-line and resolved-contact comparison. The present estimate supplies its same-flavor analytic input and does not replace a compact nearby physical group, an ordinary normal thickening, or a bound for the normal residue.
