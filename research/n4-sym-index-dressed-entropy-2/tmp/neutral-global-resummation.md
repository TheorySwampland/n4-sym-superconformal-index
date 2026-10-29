# Global character resummation and its norm obstruction

Date: 2026-10-28. Fourteenth analytic batch, baseline \(\texttt{937bbcf}\). Status: an exact coefficient-first operator represents the complete neutral band, and every determinant-column identification is coherently summed before estimation. The resulting global operator norm nevertheless has an explicit above-gravity lower barrier at both small targets. This is a quantified failure of the norm certificate, not an index lower bound. The actual signed pairing with the neutral Gram operator remains essential.

The unit entry and fourteenth coordination were read in full, together with the [completed unstable neutral current](../work/unstable-neutral-pressure.md). The exact real GWW pressure in [the prior comparison record](../work/quantitative-original-amplitude.md), equation (9), is an input; its unchanged proof is not reviewed. The Markdown style skill is used. One fixed rational certificate checked the new inequalities. No numerical scan, report edit, commit, or delegation was performed.

## Complete coefficient before a norm

Retain the full physical source and exact SU factor:
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-xuv/p)},
\qquad q=xuv/p,\qquad
E(X)=\exp\left[-\sum_{m\ge1}\frac{f_m(X)}m\right].
\tag{1}
\]
Let \(\chi_N\) be the actual neutral-band weight,
\[
\chi_N(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}\frac{Q_N(U)^k}{k!},
\qquad Q_N=\sum_m\frac{a_m}{m}|p_m(U)|^2.
\tag{2}
\]
It is common-rotation invariant, physical-charge independent, and satisfies \(0\le\chi_N\le1\). The complete unmasked coefficient is
\[
c_N^\chi(a)=[X^a]E(X)\int_{SU(N)}\chi_N(U)
\exp\left[\sum_m\frac{f_m(X)}m|p_m(U)|^2\right]dU.
\tag{3}
\]

For \(\nu\vdash D\), put \(f_\nu=\prod_i f_{\nu_i}\) and
\(z_\nu=\prod_m m^{k_m}k_m!\). The exact cycle expansion is
\[
\exp\left[\sum_m\frac{f_m}{m}|p_m|^2\right]
=\sum_{D\ge0}\sum_{\nu\vdash D}\frac{f_\nu}{z_\nu}
p_\nu(U)p_\nu(U^{-1}).
\tag{4}
\]
Every letter in \(f_m\) has original grading at least \(2m\), while \(E\) has constant term one and no negative grading. Hence the coefficient at \(a\) uses only
\[
D\le D_{\max}(a):=\lfloor j(a)/2\rfloor,
\qquad j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{5}
\]

The matrix \(U^{(D)}_{\lambda\nu}=\chi^\lambda(\nu)/\sqrt{z_\nu}\), indexed by partitions of \(D\), is real orthogonal. Define the Hermitian physical-coefficient operator
\[
\boxed{
A_D(a)=U^{(D)}
\operatorname{diag}_{\nu\vdash D}\bigl([X^a]E(X)f_\nu(X)\bigr)
(U^{(D)})^{\mathsf T}.}
\tag{6}
\]
All signed physical coefficient extraction occurs inside (6), before any norm. The Frobenius character identity gives
\[
c_N^\chi(a)=
\sum_{D\le D_{\max}(a)}
\sum_{\substack{\lambda,\mu\vdash D\\
\ell(\lambda),\ell(\mu)\le N}}
A_D(a)_{\lambda\mu}
\int_{SU(N)}\chi_N\,s_\lambda\overline{s_\mu}\,dU.
\tag{7}
\]
A hard external phase mask is not inserted into this coefficient-first expression: such a mask would destroy the finite support (5).

## Complete determinant-column fold

Write
\[
\lambda=\widehat\lambda+k_\lambda(1^N),\qquad
k_\lambda=\lambda_N,\qquad \widehat\lambda_N=0.
\tag{8}
\]
The canonical partitions with last row zero label distinct \(SU(N)\) irreducible characters. On \(SU(N)\), \(s_\lambda=s_{\widehat\lambda}\). Simultaneously adding the same number of columns to both labels also leaves their product unchanged on \(U(N)\), because the determinant factors cancel.

For canonical partitions \(\alpha,\beta\), set \(d_\alpha=|\alpha|\), \(d_\beta=|\beta|\). Fold every admissible column pair:
\[
\boxed{
\mathcal A_N(a)_{\alpha\beta}
=
\sum_{\substack{
\max(d_\alpha,d_\beta)\le D\le D_{\max}(a)\\
D\equiv d_\alpha\equiv d_\beta\;(\mathrm{mod}\ N)}}
A_D(a)_{
\alpha+((D-d_\alpha)/N)^N,\,
\beta+((D-d_\beta)/N)^N}.}
\tag{9}
\]
Here \((k)^N\) denotes the rectangular partition with \(N\) entries equal to \(k\). Unequal residue classes give zero entries. Every diagonal and off-diagonal orbit is included; each sum has \(O(N)\) terms at the target scale.

The actual neutral Gram operator is
\[
G_N^\chi(\alpha,\beta)
=\int_{SU(N)}\chi_N\,s_\alpha\overline{s_\beta}\,dU.
\tag{10}
\]
Schur orthogonality and \(0\le\chi_N\le1\) imply
\[
\boxed{0\le G_N^\chi\le I.}
\tag{11}
\]
Consequently the exact global resummation is
\[
\boxed{
c_N^\chi(a)=\operatorname{Tr}
\bigl(G_N^\chi\mathcal A_N(a)\bigr),\qquad
|c_N^\chi(a)|\le\|\mathcal A_N(a)\|_1.}
\tag{12}
\]
The latter is a nuclear-norm certificate after every allowed column cancellation has occurred. The exact SU factor, all Adams modes, and the entire neutral weight remain in the first identity.

## A top-grade block survives the fold

Take the original all-rank target sequence
\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),
\quad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\]
\[
A=1+2B,\qquad D_N=a_{N,1}+a_{N,2}+a_{N,3}.
\tag{13}
\]
Then \(D_{\max}(a_N)=D_N\) and \(D_N/N^2\to A\). For every canonical \(\alpha\vdash D_N\) with \(\ell(\alpha)\le N-1\), (9) has only its \(D=D_N\) diagonal term. No smaller degree can lift to this canonical label, and no higher degree remains in the physical grading budget.

At this maximal degree, every physical letter must have minimal grading. Therefore
\[
[X^{a_N}]E f_\nu
=
[x^{a_{N,1}}u^{a_{N,2}}v^{a_{N,3}}]
\prod_i(x^{\nu_i}+u^{\nu_i}+v^{\nu_i})\ge0.
\tag{14}
\]
The singlet factor contributes its vacuum term by grading; it has not been omitted from the full operator.

Summing these positive diagonal entries gives exactly the three-bosonic-matrix coefficient at rank \(N-1\):
\[
\boxed{
\sum_{\substack{\alpha\vdash D_N\\\ell(\alpha)\le N-1}}
\mathcal A_N(a_N)_{\alpha\alpha}
=
[x^{a_{N,1}}u^{a_{N,2}}v^{a_{N,3}}]
\int_{U(N-1)}
\operatorname{PE}\bigl[(x+u+v)
\operatorname{Tr}V\operatorname{Tr}V^{-1}\bigr]dV.}
\tag{15}
\]
For any Hermitian matrix, its nuclear norm is at least a selected sum of nonnegative diagonal entries. This remains true with every off-diagonal entry retained.

Selecting only the cycle type \(\nu=(1^{D_N})\) in the positive expression (15), and writing \(n=N-1\), gives
\[
\boxed{
\|\mathcal A_N(a_N)\|_1
\ge
\frac{\displaystyle\int_{U(n)}
|\operatorname{Tr}V|^{2D_N}dV}
{a_{N,1}!\,a_{N,2}!\,a_{N,3}!}.}
\tag{16}
\]

## Explicit density and Haar energy

For the fixed potential \(3\cos\theta\), use the real GWW density
\[
\rho(\theta)=\frac3\pi\cos(\theta/2)
\sqrt{\frac13-\sin^2(\theta/2)}
\quad
\left(|\theta|\le2\arcsin(1/\sqrt3)\right),
\tag{17}
\]
and zero outside this arc. Under \(y=\sin(\theta/2)\),
\[
\rho(\theta)d\theta=\frac6\pi\sqrt{\frac13-y^2}\,dy.
\]
Its first moment is therefore
\[
\int e^{i\theta}\rho(\theta)d\theta
=1-2\mathbb E(y^2)=\frac56.
\tag{18}
\]
Its complete logarithmic Haar energy is
\[
\boxed{
\iint\log|e^{i\theta}-e^{i\phi}|
\rho(\theta)\rho(\phi)\,d\theta\,d\phi
=-\frac14-\frac12\log3.}
\tag{19}
\]

For traceability, the semicircle logarithm gives
\[
\int\log|1-e^{i\theta}|\rho(\theta)d\theta
=-\frac12-\frac12\log3.
\]
The Euler equation, obtained by differentiating and using the elementary semicircle Cauchy transform, is
\[
2\int\log|e^{i\theta}-e^{i\phi}|\rho(\phi)d\phi
+3\cos\theta=2-\log3
\]
on the support. Integrating it and using (18) proves (19). Equivalently, the inherited complete real GWW pressure is
\[
P(v)=2v-\frac12\log(2v)-\frac34\quad(v\ge1/2).
\]
At \(v=3/2\), \(P'(v)/2=5/6\) and
\(3(5/6)-P(3/2)=1/4+\frac12\log3\).

This gives an all-rank lower bound without requiring a special subsequence of eigenvalue configurations. Tilt normalized \(U(n)\) Haar measure by
\(\exp[\frac32n(\operatorname{Tr}V+\operatorname{Tr}V^{-1})]\).
Differentiability of the stated real pressure, applied at two nearby real couplings, gives exponential concentration of \(\operatorname{Re}\operatorname{Tr}V/n\) near \(5/6\). Restrict to a fixed small interval about that value and undo the tilt. Then
\[
\liminf_{N\to\infty}\frac1{N^2}
\log\left[
n^{-2D_N}\int_{U(n)}
|\operatorname{Tr}V|^{2D_N}dV\right]
\ge
2A\log(5/6)-\frac14-\frac12\log3.
\tag{20}
\]
The rank change \(n=N-1\) costs
\(2D_N\log(1-1/N)=O(N)\), which is subquadratic.

Stirling's formula in (16) now proves
\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathcal A_N(a_N)\|_1
\ge\mathcal R(B),}
\]
\[
\boxed{
\mathcal R(B)
=A+2A\log(5/6)-\frac14-\frac12\log3
-2B\log B.}
\tag{21}
\]

## Exact two-target barrier

Use the elementary inequalities
\[
\log(6/5)<1/5,\qquad \log3<11/10.
\]
The second follows from the degree-five Taylor lower bound for \(e^{11/10}\), whose excess over \(3\) is \(15101/12000000>0\).

For \(B=1035/21296\), one has \(-\log B>3\). Indeed \(e<68/25\), as follows by summing through degree five and bounding the Taylor tail geometrically, and
\[
\frac{21296}{1035}-(68/25)^3
=\frac{1462576}{3234375}>0.
\]
Thus
\[
\mathcal R(1035/21296)>
-\frac15+\frac{36}{5}\frac{1035}{21296}
=\frac{3991}{26620},
\qquad
S_{1035/21296}<\frac{23}{154}.
\]
Consequently
\[
\boxed{
\mathcal R(1035/21296)-S_{1035/21296}
>\frac{107}{186340}>0.}
\tag{22}
\]

For \(B=544/3375<1/6\), use \(-\log B>\log6>5/3\). The last inequality follows from \(e<14/5\) and
\(6^3-(14/5)^5=137176/3125>0\). Therefore
\[
\mathcal R(544/3375)>
-\frac15+\frac{68}{15}\frac{544}{3375}
=\frac{26867}{50625},
\qquad S_{544/3375}<\frac{352}{735},
\]
and
\[
\boxed{
\mathcal R(544/3375)-S_{544/3375}
>\frac{128483}{2480625}>0.}
\tag{23}
\]
The gravity bounds use only \(\pi<22/7\), \(\sqrt{2115}<46\), and \(\sqrt2<10/7\).

There are only \(\exp[O(N)]\) canonical partitions of degree at most \(D_N=O(N^2)\). Hence one surviving canonical diagonal entry has the rate in (21), up to \(o(1)\). An operator-norm bound multiplied by the character-space dimension, or another dimension-based Schatten estimate, has the same quadratic obstruction. The barrier survives the complete coherent column fold.

## Exact exterior and remaining cancellation

The operator (12) represents the complete unmasked band. On the actual near-unit torus of the unstable-patch theorem,
\[
c_N^\chi(a)=b_N^\Omega(a)+b_N^{\Omega^c}(a)
\]
is the exact Cauchy decomposition. Restoring the known patch before the physical coefficient extraction gives the valid complete certificate
\[
|b_N^{\Omega^c}(a)|
\le\|\mathcal A_N(a)\|_1+|b_N^\Omega(a)|.
\tag{24}
\]
The patch has its saved subgravity ceiling. Equations (21)–(23) prove that the certificate (24) still cannot fall below gravity.

No lower bound for \(b_N^{\Omega^c}\), the neutral-band coefficient, or the original index follows. In particular, the positive diagonal block of the coefficient operator is not a positive state sector of the index, and the neutral Gram operator cannot be replaced by the identity in a lower bound.

The exact global pairing
\[
\operatorname{Tr}(G_N^\chi\mathcal A_N(a))
\]
retains both the actual neutral weight and the signed cross-channel interference. The failed step is precisely the loss of their alignment when only \(0\le G_N^\chi\le I\) is used. A useful continuation must estimate this actual pairing, or control a smaller operator together with its complete complementary pairing.

The all-rank target sequence (13) lies in every fixed sufficiently small original window for every sufficiently large rank. Thus the norm obstruction is at the specified physical charge scale, not a remote charge tail or a selected rank subsequence. Every source mode, the full SU factor, and the coherent determinant-column orbit sum remain.

The completed result is the exact global resummation (9)–(12) and the fully folded norm barrier (21)–(23). The actual neutral exterior rate remains unestimated by this mechanism.
