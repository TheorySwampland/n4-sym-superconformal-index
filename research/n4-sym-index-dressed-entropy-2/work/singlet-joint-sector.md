# A complete joint physical-marker crossing

Date: 2026-10-28. Twelfth analytic batch, after commit 0d46575. Status: an evaluated macroscopic crossing component of the actual finite singlet carrier, with exact target-window vanishing and an explicitly negative complete Gaussian rate. The remaining signed endpoint current is not evaluated. The full unit entry and eleventh continuation were read. No numerical scan, global marker-disk estimate, Weyl estimate, independent review, shared-report edit, or delegation was used. One exact rational calculation checked the fixed constants.

## Result

Keep
\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]
Let \(\mathcal F_N(z;X)\) be the complete existing finite singlet carrier, before its overall minus sign, with its ordinary-degree marker \(z^D\). Its original physical prefix is \(j\le3n\), and its marker degree is at most \(M_N=\lfloor3n/2\rfloor\). The common SU factor remains unmarked.

There is a complete crossing current at the physical marker \(z=p\). For
\[
K_N=\lfloor n/2\rfloor,
\]
define its full Taylor contribution by
\[
\boxed{
\mathcal H_N(X)
=\sum_{k=0}^{K_N-1}
\frac{(1-p)^k}{k!}
\left.\partial_z^k\mathcal F_N(z;X)\right|_{z=p}.}
\tag{2}
\]
Every ordinary degree, retained diagram/cycle, physical source mode, and SU shift is included in (2).

The complete coefficient array of (2) vanishes identically in every sufficiently small original window about \(\alpha_\star\), through all sufficiently large integer ranks. Its whole four-charge Gaussian norm obeys
\[
\boxed{
\limsup_N\frac1n\log\|\mathcal H_N\|_{\kappa,\alpha_\star}
<-28,\qquad \kappa\ge4096.}
\tag{3}
\]
The finite-rank upper bounds can be taken uniformly over this strength range. Equation (3) uses the ordinary logarithm; the added-one pressure of the removed array is zero.

This is the entire residue of the order-\(K_N\) endpoint kernel at \(z=p\), not a selected normal jet:
\[
\operatorname*{Res}_{z=p}
\frac{(1-p)^{K_N}\mathcal F_N(z;X)}
{(z-1)(z-p)^{K_N}}
=-\mathcal H_N(X).
\tag{4}
\]
The exact remaining current is
\[
\boxed{
\mathcal R_N^{(K)}(X)
=\frac1{2\pi i}\int_{\Gamma_{\rm out}}
\frac{(1-p)^{K_N}\mathcal F_N(z;X)}
{(z-1)(z-p)^{K_N}}\,dz
=\mathcal F_N(1;X)-\mathcal H_N(X),}
\tag{5}
\]
where the contour encloses both \(p\) and \(1\). It retains the entire Taylor remainder, all source modes, and all original charge coefficients. The original target therefore transfers to (5) with the same saved \(7/15\) error ceiling. Its signed rate remains unknown.

The kernel in (5) is not itself a new endpoint upper estimate. The result is the evaluated complete crossing contribution (2)–(4), followed by an exact remaining current.

## Actual carrier and source support

Use the carrier of [singlet-localized-pressure.md](singlet-localized-pressure.md), with its complete marked-error transfer from [singlet-degree-continuation.md](singlet-degree-continuation.md). Write
\[
\mathcal F_N(z;X)
=\mathsf P_{j\le3n}\left[
E(X)\sum_{\nu}w_N(\nu)z^{|\nu|}f_\nu(X)
\right],
\tag{6}
\]
where all the saved forbidden-diagram, large-dimension, total-cycle, and short-cycle restrictions are contained in \(w_N(\nu)\). The exact gauge weights satisfy
\[
0\le w_N(\nu)\le1,
\qquad |\nu|\le M_N.
\tag{7}
\]
The original variables remain \(X=(x,u,v,p)\), with \(q=xuv/p\). The full factor is
\[
E=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right],
\qquad f_\nu=\prod_m f_m^{\nu_m}.
\]
At the original endpoint,
\[
c_N=e_N-\mathcal F_N(1),\qquad
\limsup_N\frac1n\log(1+\|e_N\|_{\kappa,\alpha_\star})
\le\frac7{15}
\quad(\kappa\ge4096).
\tag{8}
\]

For an original charge \(A\), put
\[
H(A)=A_2+A_3+A_4,\qquad
\ell(A)=A_1-H(A),
\]
and
\[
k(H)=\left\lfloor\frac{1+\sqrt{1+8H}}2\right\rfloor.
\]
The full-source support theorem in [singlet-marker-sector.md](singlet-marker-sector.md), equations (9)–(11), states
\[
[X^A]E f_\nu\ne0
\quad\Longrightarrow\quad
H(A)\ge0,\qquad
\ell(A)\le|\nu|+k(H(A)).
\tag{9}
\]
Its SU contribution comes from the exact factor
\[
E=(x;q)_\infty E_{\ell\le0}.
\]
Choosing \(r\) factors from \((x;q)_\infty\) costs at least \(r(r-1)/2\) units of transverse grade. Thus (9) already retains the fermionic scalar factor and every derivative level. It is used here without changing the source.

## The complete Taylor band vanishes near the target

For one ordinary degree \(D\), the \(k\)-th term in (2) multiplies its complete source coefficient by
\[
\binom Dk p^{D-k}(1-p)^k,\qquad D\ge k.
\tag{10}
\]
Expand only the final finite polynomial
\[
(1-p)^k=\sum_{s=0}^k(-1)^s\binom ks p^s.
\]
If a monomial of the resulting term contributes to charge \(A\), its original complete source charge was
\[
A'=A-(D-k+s)e_4.
\]
Therefore
\[
H(A')=H(A)-D+k-s\le H(A),
\]
\[
\ell(A')=\ell(A)+D-k+s.
\]
Using (9) at this actual source charge gives
\[
\ell(A)-k+s\le k(H(A'))\le k(H(A)).
\]
In particular,
\[
\boxed{
[X^A]\frac{(1-p)^k}{k!}
\left.\partial_z^k\mathcal F_N(z;X)\right|_{z=p}=0
\quad\text{if}\quad
k<\ell(A)-k(H(A)).}
\tag{11}
\]
All terms in each complete Taylor coefficient obey the same support condition; no cancellation assumption is needed to prove the vanishing.

The carrier initially has \(j\le3n\). The extra \(p\)-power in (10) is between zero and \(D\), so the entire head (2), without another projection, has
\[
j(A)\le3n+3M_N\le\frac{15n}{2}.
\tag{12}
\]
The original support semigroup obeys \(j(A)\ge2H(A)\). Hence
\[
H(A)\le\frac{15n}{4}.
\]
Equation (11) gives the complete support bound
\[
\boxed{
[X^A]\mathcal H_N\ne0
\quad\Longrightarrow\quad
\ell(A)\le K_N-1+k(15n/4)=\frac n2+O(N).}
\tag{13}
\]

At the target,
\[
\ell(\alpha_\star)=1-\frac{1088}{3375}
=\frac{2287}{3375},
\qquad
g:=\ell(\alpha_\star)-\frac12
=\frac{1199}{6750}>0.
\tag{14}
\]
For a sup-norm charge window of width \(\epsilon n\), the change in \(\ell/n\) is at most \(4\epsilon\). Every fixed \(\epsilon<g/8\) therefore lies strictly outside (13) for all sufficiently large \(N\). The whole head is exactly zero in that original four-charge window.

This statement is stronger than the value at the single physical marker \(p\). It evaluates a Taylor family whose length is proportional to \(N^2\), with the complete source and SU convolution retained.

## Entire physical coefficient bound

A support statement alone does not control the Gaussian tails. For that purpose use the original positive physical grading norm
\[
\|F\|_{\beta_0}
=\sum_A|[X^A]F|e^{-\beta_0j(A)},
\qquad \beta_0=\log2.
\tag{15}
\]
On this legal grading torus,
\[
|x|=|u|=|v|=\frac14,\qquad |p|=|q|=\frac18.
\]
The complete physical letter majorant is
\[
F_m=
\frac{3\,2^{-2m}+3\,2^{-4m}
+2\,2^{-3m}+2\,2^{-6m}}
{(1-2^{-3m})^2},
\qquad
\|f_m\|_{\beta_0}\le F_m.
\tag{16}
\]
It includes the entire derivative denominator. In particular,
\[
F_1=\frac{78}{49}>1,\qquad F_m\le F_1^m,
\qquad
\|E\|_{\beta_0}
\le\exp\left(\sum_m\frac{F_m}{m}\right)<\infty.
\tag{17}
\]
The last constant is independent of rank.

The full binomial Taylor transform at degree \(D\) has weighted norm at most
\[
\begin{aligned}
\sum_{k=0}^{D}\binom Dk
\|p\|_{\beta_0}^{D-k}\|(1-p)^k\|_{\beta_0}
&\le\sum_{k=0}^{D}\binom Dk
(1/8)^{D-k}(9/8)^k\\
&=(5/4)^D.
\end{aligned}
\tag{18}
\]
This bounds the complete head as well. Combining (7), (16)–(18) gives
\[
\|\mathcal H_N\|_{\beta_0}
\le\|E\|_{\beta_0}
\sum_{D\le M_N}p(D)
\left(\frac{195}{98}\right)^D,
\qquad \frac{195}{98}<2.
\]
The partition factor has logarithm \(O(N+\log N)\). Thus
\[
\boxed{
\|\mathcal H_N\|_{\beta_0}
\le\exp\left[\frac32(\log2)n+o(n)\right].}
\tag{19}
\]
No gauge-diagonal trace, unsigned source Gram, or marker-disk supremum occurs in this estimate. It is a positive upper bound on the already completed crossing component.

Consequently every original coefficient satisfies
\[
|[X^A]\mathcal H_N|
\le\exp\left[\frac32(\log2)n+o(n)
+\beta\cdot A\right],
\qquad
\beta=(\log2)(2,2,2,3).
\tag{20}
\]
The \(o(n)\) is independent of the charge.

## Complete Gaussian tail of the crossing

Keep exactly the original norm
\[
\|\mathcal H_N\|_{\kappa,\alpha_\star}^2
=\sum_{A\in\mathbb Z^4}|[X^A]\mathcal H_N|^2
e^{-2\kappa|A-n\alpha_\star|^2/n}.
\tag{21}
\]
Put \(v=(1,-1,-1,-1)\), so that \(\ell(A)=v\cdot A\),
\[
|v|^2=4,\qquad |\beta|^2=21\log^22,\qquad
v\cdot\beta=-5\log2.
\]
The support bound (13) is a half-space separated from the Gaussian center by \(g+o(1)\).

For completeness, insert the exact Chernoff factor
\[
\mathbf1_{\{v\cdot A\le S_N\}}
\le e^{2s(S_N-v\cdot A)},\qquad
S_N=K_N-1+k(15n/4),\qquad s\ge0,
\]
in the full lattice sum. Complete the square with \(\beta-sv\), then minimize over \(s\). The Gaussian lattice factor has subquadratic logarithm. Equations (13), (20), and (21) give
\[
\begin{aligned}
\limsup_N\frac1n\log\|\mathcal H_N\|_{\kappa,\alpha_\star}
\le{}&
\left(\frac32+j(\alpha_\star)\right)\log2
+\frac{21\log^22}{4\kappa}\\
&-\frac\kappa4
\left(g-\frac{5\log2}{2\kappa}\right)^2.
\end{aligned}
\tag{22}
\]
This is the full constrained Gaussian penalty; half of it has not been discarded.

Equivalently, the right side is
\[
\mathfrak E_\kappa
=\left(\frac32+j(\alpha_\star)+\frac{5g}{4}\right)\log2
-\frac{\kappa g^2}{4}
+\frac{59\log^22}{16\kappa}.
\tag{23}
\]
It decreases with \(\kappa\). The exact values and elementary bounds are
\[
g=\frac{1199}{6750}>\frac7{40},\qquad
g<\frac15,\qquad
j(\alpha_\star)=\frac{8926}{3375}<\frac83,
\]
\[
\log2<\frac7{10},\qquad \log^22<\frac12.
\]
For \(\kappa\ge4096\),
\[
\boxed{
\mathfrak E_\kappa
<
\frac{371}{120}-\frac{784}{25}+\frac{59}{131072}
=-\frac{277884599}{9830400}
<-28.}
\tag{24}
\]
The strict margin below \(-28\) is \(2633399/9830400\).

At finite rank the same optimized expression uses
\(g_N=\ell(\alpha_\star)-S_N/n\to g\).
For all sufficiently large \(N\), its maximum over \(\kappa\ge4096\) is at \(\kappa=4096\). Thus the claimed uniformity does not require interchanging an uncontrolled large-\(\kappa\) limit with the support error. This proves (3), including every original charge tail of the entire unprojected Taylor contribution.

## Entire joint contour and its residue

At fixed physical \(p\), define
\[
\mathcal K_{K,p}(z)
=\frac{(1-p)^K}{(z-1)(z-p)^K}.
\]
The exact partial fraction identity is
\[
\boxed{
\mathcal K_{K,p}(z)
=\frac1{z-1}
-\sum_{k=0}^{K-1}\frac{(1-p)^k}{(z-p)^{k+1}}.}
\tag{25}
\]
The residue at \(z=1\) is the whole endpoint value, and the entire residue at \(z=p\) is minus (2). This proves (4).

One may realize the deformation explicitly for every physical phase with \(|p|\le1/4\). Let \(\Gamma_+\) be the saved positive-half-plane rectangle around \(1\); its left edge is at \(51/160>1/4\), so it excludes every such \(p\). Let \(\Gamma_{\rm out}\) be a fixed rectangle with real boundaries \(-1/2,3/2\) and imaginary boundaries \(\pm1/2\). It encloses both \(1\) and every \(p\) on the physical torus. The finite coefficient carrier is entire in the marker, so
\[
\frac1{2\pi i}\int_{\Gamma_+}
\mathcal K_{K_N,p}(z)\mathcal F_N(z;X)\,dz
=\mathcal F_N(1;X),
\]
\[
\boxed{
\frac1{2\pi i}
\left(\int_{\Gamma_{\rm out}}-\int_{\Gamma_+}\right)
\mathcal K_{K_N,p}(z)\mathcal F_N(z;X)\,dz
=-\mathcal H_N(X).}
\tag{26}
\]
No individual partial residue or physical phase is omitted. Equivalently, the difference contour is a complete small loop about the moving physical point \(z=p\).

The whole outer current is precisely
\[
\boxed{
\mathcal R_N^{(K)}
=\sum_{k=K_N}^{M_N}
\frac{(1-p)^k}{k!}
\left.\partial_z^k\mathcal F_N(z;X)\right|_{z=p}.}
\tag{27}
\]
Equations (5) and (27) are two descriptions of one finite signed remainder. In particular, the full Taylor tail has been retained; there is no asymptotic truncation remainder to estimate separately.

The original four-variable coefficient is taken after the complete joint marker integral. The relation \(q=xuv/p\) is unchanged, and differentiation in the auxiliary marker never marks or removes the physical SU factor. The contour identities use the existing finite coefficient carrier; they do not continue an infinite unextracted scalar or Gaussian series across a pole.

## Transfer to the original target

Combining (8) with the exact decomposition gives
\[
\boxed{
c_N=\widetilde e_N-\mathcal R_N^{(K)},
\qquad
\widetilde e_N=e_N-\mathcal H_N.}
\tag{28}
\]
Equations (3) and (8) imply
\[
\boxed{
\limsup_N\frac1n\log(1+\|\widetilde e_N\|_{\kappa,\alpha_\star})
\le\frac7{15},\qquad\kappa\ge4096.}
\tag{29}
\]
The whole new crossing current is exactly zero in sufficiently small target windows, so the same local error cap is unchanged. Both original all-rank local equality tests and both fixed-strength Gaussian threshold identities therefore transfer to (27), with the saved strict gap below \(S_\star\).

The complete Taylor contact can have physical grade above \(3n\), but all of its shifted coefficients were included in (3). The remainder has the corresponding opposite coefficients outside the old prefix. Reapplying that already established prefix is optional and contractive; it is not needed to justify (28)–(29).

For comparison with the previous positive-sector current, its whole left-edge array was already below gravity. The difference between that three-edge current and the entire remainder (27) is the old left-edge array minus \(\mathcal H_N\), with both contributions completely controlled. Thus the two retained equality tests are compatible. A bound on a single weighted edge is not inferred from this identity.

## Remaining signed rate

The actual completed crossing at the physical marker has now been evaluated: it is zero in the original target windows and exponentially small in the full original Gaussian norm. This is a macroscopic family of Taylor terms after all physical coefficients have been assembled, not a local normal jet on the divisor \(z=x\).

The factor \((1-p)^{K_N}/(z-p)^{K_N}\) can itself have a large modulus on portions of a marker contour. Equations (25)–(29) do not turn it into an improved endpoint upper bound, and no bound for the complete outer current or its full Taylor remainder has been obtained. The original endpoint remains in that signed correlation.

No new full-index lower rate, entropy equality, or counterexample follows. The new evaluated content is the entire joint \(z=p\) crossing component and its complete four-charge error transfer; the signed asymptotic of the remaining current is still required.
