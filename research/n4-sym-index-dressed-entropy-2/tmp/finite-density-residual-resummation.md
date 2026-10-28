# Signed residual-length resummation

Date: 2026-10-28. Ninth analytic batch. Status: exact canonical resummation of the complete exterior string current by length modulo five, with its full Gaussian average and \(SU(N)\) factor retained; no new signed pressure estimate or original-index equality density is established. A physical conditional field proves that the corresponding untruncated grand kernel can have zero activity radius. The new derivations await independent review.

The [unit entry](../ENTRY.md) and updated [report](../output/report.md) were reread in full. The previous [moderate-density result](../work/moderate-density-index.md) is an input. The only old-unit source used below is the global scalar-chain identity, read at commit fa83ee2114784bf15feb4deebdc192b9a7d71d37 using git show. No current old-unit working-tree content or cache result is used. No agent was delegated, no numerical scan was made, and no shared report or commit was changed.

## Exact marked current

Retain
\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]
Here \(x,u,v,p\) are the four independent original fugacities. On the actual exterior contour,
\[
x=\zeta e^{c/N+i\eta},\qquad
\zeta=e^{2\pi i/5},\qquad |\eta|\le N^{-2},
\quad |u|=|v|=|p|=e^{-\pi/\sqrt{15}},
\tag{2}
\]
take \(c>0\) small enough that every length at most \(N\) fits the original regular-source annulus.

For a composition \(\boldsymbol\ell=(\ell_1,\ldots,\ell_k)\) of \(N\), write
\[
B(\boldsymbol\ell)=\sum_a(\ell_a\bmod5),\qquad
\mathcal O_{\boldsymbol\ell}(x,z)
=\bigcup_a\{z_a,xz_a,\ldots,x^{\ell_a-1}z_a\}.
\tag{3}
\]
Introduce an ordinary marker \(y^{B(\boldsymbol\ell)}\), without an Adams substitution of \(y\) in the physical source. The exact marked current is
\[
\begin{split}
\mathcal I_N(y)
={}&(1-x)e^{-G}x^{-N(N-1)/2}
\sum_{k=1}^N\frac{(-1)^{N-k}}{k!}
\sum_{\ell_1+\cdots+\ell_k=N}
y^{B(\boldsymbol\ell)}
\\
&\quad\times
\oint_{\mathbb T^k}
\det\left[\frac1{1-x^{\ell_a}z_a/z_b}\right]
\exp\left[
\sum_{m\ge1}\frac{g_m}{m}
P_m(\mathcal O_{\boldsymbol\ell})
P_{-m}(\mathcal O_{\boldsymbol\ell})
\right]
\prod_a\frac{dz_a}{2\pi iz_a}.
\end{split}
\tag{4}
\]
At \(y=1\), this is the original continued \(SU(N)\) index. All signs, source modes, analytic cycle terms, and the full abelian inverse are present. The eighth-batch removed current is the sum of the coefficients \([y^B]\mathcal I_N(y)\) with \(B\le N/5\). The task here is the complementary sum.

Every monomial in (4) has
\[
0\le B\le N,\qquad B\equiv N\pmod5.
\tag{5}
\]
This arithmetic constraint will be preserved by the resummation.

## Canonical Fredholm determinant

First truncate the physical mode sum at \(m=M\). Use independent standard circular Gaussians \(\xi_m\), with the same chosen square root in both terms, and define
\[
\Phi_\xi(z)=\sum_{m=1}^M\sqrt{\frac{g_m}{m}}
(\xi_mz^m+\overline{\xi_m}z^{-m}),
\qquad V_\xi(z)=e^{\Phi_\xi(z)}.
\tag{6}
\]
Then
\[
\mathbb E_\xi\prod_{z_i\in\mathcal O}V_\xi(z_i)
=\exp\left[\sum_{m=1}^M\frac{g_m}{m}P_m(\mathcal O)P_{-m}(\mathcal O)\right].
\tag{7}
\]
This is an identity for the complex physical source, not a positive replacement.

Put
\[
V_{\ell,\xi}(z)=\prod_{j=0}^{\ell-1}V_\xi(x^jz).
\tag{8}
\]
Let \(P_-\) be the negative Fourier projection on the unit circle, with basis \(z^{-k}\), \(k\ge1\), and write \(D_xf(z)=f(xz)\) whenever the analytic domains permit the expression. The exterior Cauchy kernel satisfies
\[
D_x^\ell P_-(z,w)
=\sum_{k\ge1}x^{-\ell k}z^{-k}w^k
=-\frac1{1-x^\ell z/w}.
\tag{9}
\]
For each fixed canonical rank \(N\), define the trace-class polynomial
\[
\mathcal A_N(a,y;\xi)
=\sum_{\ell=1}^N(-a)^\ell y^{\ell\bmod5}
M_{V_{\ell,\xi}}D_x^\ell P_-.
\tag{10}
\]
The activity \(a\) is independent of the physical fugacities. Each term is trace class: \(D_x^\ell P_-\) has summable singular values and \(V_{\ell,\xi}\) is bounded on the assigned circle. Determinant multilinearity and (9) give the exact identity
\[
\boxed{
\mathcal I_N(y)
=(1-x)e^{-G}x^{-N(N-1)/2}
[a^N]\,
\mathbb E_\xi\det(I+\mathcal A_N(a,y;\xi)).
}
\tag{11}
\]
The source truncation is removed after this canonical identity. At fixed \(N\), all arguments in (8) stay in a fixed source annulus. A bound of the form
\[
\left|\prod_{z_i\in\mathcal O}V_\xi(z_i)\right|
\le e^{NY_N},\qquad
Y_N=2\sum_{m\ge1}\sqrt{|g_m|/m}\,e^{cm}|\xi_m|
\tag{12}
\]
has a finite Gaussian moment, because the complete physical source decays geometrically and \(c\) was chosen below its analytic width. The same bound applies to every canonical determinant term; there are only finitely many compositions at fixed \(N\). Dominated convergence therefore passes \(M\to\infty\) in (11), with every physical mode retained.

Equation (11) is an exact signed resummation of the full high-\(B\) current as well:
\[
\mathcal I_N^{\rm high}
=(1-x)e^{-G}x^{-N(N-1)/2}
[a^N]\mathbb E_\xi
\sum_{B>N/5}[y^B]\det(I+\mathcal A_N(a,y;\xi)).
\tag{13}
\]
It is not yet an evaluated asymptotic.

## Five residue classes before the Gaussian average

On analytic Laurent functions set
\[
T_\xi=M_{V_\xi}D_x.
\]
Its finite powers obey the exact identity
\[
T_\xi^\ell=M_{V_{\ell,\xi}}D_x^\ell.
\tag{14}
\]
All subsequent inverses are interpreted in the canonical ring modulo \(a^{N+1}\). They are finite geometric sums there; no infinite-length convergence is assumed.

Summing \(\ell=5j+r\) in (10) gives
\[
\boxed{
\mathcal A_N\equiv
\left[
\sum_{r=1}^4(-a)^ry^rT_\xi^r
+(-a)^5T_\xi^5
\right]
\left(I-(-a)^5T_\xi^5\right)^{-1}P_-
\pmod{a^{N+1}}.
}
\tag{15}
\]
Thus the quotient length has been summed before the Gaussian average, retaining all four nonzero remainder species and the zero species. The equivalent rational expression is especially useful. With \(P_+=I-P_-\),
\[
\boxed{
I+\mathcal A_N\equiv
P_++
\left[
(I+a^5y^5T_\xi^5)
(I+ayT_\xi)^{-1}
(I+a^5T_\xi^5)^{-1}
\right]P_-
\pmod{a^{N+1}}.
}
\tag{16}
\]
This follows from
\[
\sum_{r=0}^4(-ayT_\xi)^r
=(I+a^5y^5T_\xi^5)(I+ayT_\xi)^{-1}.
\]
It exposes two useful exact endpoints:

* \(y=1\) gives the ordinary compressed resolvent \(P_++(I+aT_\xi)^{-1}P_-\).
* \(y=0\) gives \(P_++(I+a^5T_\xi^5)^{-1}P_-\), namely the entire family of lengths divisible by five.

A finite five-state presentation can also be used. If \(C_5\) shifts the five remainder states cyclically, then the entries of
\[
(I+aT_\xi C_5)^{-1}
\]
are \((-aT_\xi)^r(I+a^5T_\xi^5)^{-1}\). Applying terminal weights \(y^r\) gives (15). These are five auxiliary remainder states; each state still carries the full Fourier space and the complete Gaussian source.

The highest residual sector is not affected by the quotient resummation:
\[
\boxed{
[a^Ny^N]\det(I+\mathcal A_N)
=[a^N]\det\left(
I+\sum_{r=1}^4(-a)^rT_\xi^rP_-
\right).
}
\tag{17}
\]
Indeed \(B=N\) forces every string length to be in \(\{1,2,3,4\}\). The retained high-\(B\) sum therefore contains a macroscopic four-species head whose original singleton term is present. The small complete five-cycle source does not evaluate this head.

## Root collapse and the projection term

For the balanced Gaussian realization (6), at \(x=\zeta\),
\[
V_{5,\xi}(z)=1,\qquad T_\xi^5=I.
\tag{18}
\]
For nonresonant modes, the five shifts sum to zero; for resonant modes \(5\mid m\), \(g_m=0\). This identity includes every physical mode. Away from the root,
\[
T_\xi^5=M_{V_{5,\xi}}D_{x^5},
\]
and the exact orbital covariance is
\[
g_m^{(5)}=
g_m S_5(x^m)S_5(x^{-m})
=(1-x^{5m})h_mS_5(x^{-m}),
\quad S_5(z)=1+z+\cdots+z^4.
\tag{19}
\]
The [complete root-cycle calculation](../work/root-cycle-bulk.md) already explains why this bulk can have vanishing Gaussian Wiener pressure while the Hardy correction remains.

The obstruction to multiplying separate compressed determinants is exact. For any three composable factors \(A,B,C\),
\[
\begin{aligned}
P_-ABC P_-
&-(P_-AP_-)(P_-BP_-)(P_-CP_-)\\
&=P_-AP_+BCP_-+P_-AP_-BP_+CP_-.
\end{aligned}
\tag{20}
\]
Applying (20) to the three factors in (16) retains two boundary terms. They do not disappear merely because the bulk \(T_\xi^5\) is close to its free value.

Already at \(y=1\), the canonical Schur complement reads
\[
\boxed{
P_-(I+aT_\xi)^{-1}P_-
=
\left[
I_-+aP_-T_\xi P_-
-a^2P_-T_\xi P_+
(I_++aP_+T_\xi P_+)^{-1}
P_+T_\xi P_-
\right]^{-1}.
}
\tag{21}
\]
This is again a formal canonical identity, so it needs no bounded full-space resolvent. It displays precisely the Fourier boundary term that is lost if the negative projection is moved through the resummation.

For a single marked source mode,
\[
V_\xi(z)=e^{a_1z+b_1/z},
\]
the first contraction of that boundary term comes from the path
\(z^{-1}\to1\to z^{-1}\), and equals \(a_1b_1\,x^{-1}\). Under the physical Gaussian realization, its mean is
\[
\mathbb E(a_1b_1\,x^{-1})=g_1/x.
\tag{22}
\]
This is generally nonzero at the fifth root, although (18) holds exactly. Equation (22) is a finite source coefficient, not a lower bound for the full determinant or its entropy. It shows why a bulk-only replacement already changes the completed source algebra.

There is also exact scalar conjugacy at a nonroot exterior point:
\[
T_\xi=M_H D_xM_H^{-1},\qquad
H(z)=\exp\sum_{m\ge1}
\left[
\frac{a_m}{1-x^m}z^m+
\frac{b_m}{1-x^{-m}}z^{-m}
\right].
\tag{23}
\]
Here \(a_m,b_m\) are the coefficients of \(\log V_\xi\). This does not remove (20) or (21), because multiplication by \(H\) does not preserve \(P_-\). Its resonant coefficients also become singular as the scalar root is approached. At the root itself one may choose the nonresonant conjugator and recover (18); that root identity is not a finite-regulator comparison theorem.

## Why the infinite exterior resolvent is not an analytic sum

Canonical truncation in (15) is necessary. In general \(D_x\) is unbounded on the full Laurent \(L^2\) space when \(|x|>1\). More strongly, the infinite length-kernel series can have zero activity radius on a physical conditional Gaussian field, even when that field is an entire one-mode function.

Fix \(x=\zeta R\), \(R>1\), and choose a point on the allowed transverse phase torus with
\[
u=p,\qquad v=t\,e^{-i\arg x},\qquad q=xv=r=Rt<1.
\tag{24}
\]
Then
\[
g_1=(1-x)^2\frac{v}{1-r}.
\tag{25}
\]
Take the conditional Gaussian field with only \(\xi_1\ne0\). This is used only to test a proposed pointwise or trace-norm resummation; it is not a restriction of the averaged physical index. For \(\ell=5j\),
\[
g_1S_\ell(x)S_\ell(x^{-1})
=\frac{r}{1-r}
\left(R^\ell+R^{-\ell}-2\right)>0.
\tag{26}
\]
The one-string trace is therefore
\[
\boxed{
\operatorname{Tr}(T_\xi^\ell P_-)
=
\frac{
I_0\left(
2|\xi_1|\sqrt{\frac r{1-r}}
(R^{\ell/2}-R^{-\ell/2})
\right)}
{R^\ell-1},
\qquad 5\mid\ell.
}
\tag{27}
\]
To obtain (27), use (9), take the constant Laurent coefficient of \(V_{\ell,\xi}\), and use
\[
[z^0]e^{Az+B/z}
=\sum_{k\ge0}\frac{(AB)^k}{(k!)^2}
=I_0(2\sqrt{AB})
\]
for the positive product in (26).

No asymptotic citation is needed to see the growth. For \(s\ge1\), restricting
\(I_0(s)=(2\pi)^{-1}\int_{-\pi}^{\pi}e^{s\cos\theta}d\theta\)
to \(|\theta|\le s^{-1/2}\) gives
\[
I_0(s)\ge\frac{e^{s-1/2}}{\pi\sqrt s}.
\tag{28}
\]
The numerator in (27) consequently grows as
\(\exp[\Theta(R^{\ell/2})]\), up to smaller logarithmic factors. Thus
\[
\limsup_{\ell\to\infty,\ 5\mid\ell}
\left|\operatorname{Tr}(T_\xi^\ell P_-)\right|^{1/\ell}
=\infty.
\tag{29}
\]
The infinite series \(\sum_{\ell\ge1}(-a)^\ell T_\xi^\ell P_-\) cannot converge in trace norm for any nonzero \(a\). Its trace series does not even have terms tending to zero. The zero-remainder marker weight is one, so introducing \(y\) does not cure this example.

This is an actual physical-source conditional-field obstruction to an ordinary infinite-length Fredholm resolvent. It is not an artificial matrix with unrelated signs. It does not contradict the exact finite canonical formula (11): on the rank-\(N\) contour \(R=e^{c/N}\), only \(\ell\le N\) occurs, and every required source evaluation stays inside its common annulus. Nor does (29) imply growth of the original Gaussian-averaged index or its coefficients.

For the full physical source, there is an additional elementary issue: arbitrarily long strings eventually leave the original transverse analytic annulus. A meromorphic continuation of individual longer terms would require a new prescription before it could be used under a Gaussian integral. The canonical identity avoids that unlicensed interchange.

## Remaining evaluated target

Equations (11), (15), and (16) sum every quotient length \(5j+r\) with its sign before the Gaussian average, while keeping coefficient extraction at fixed rank. They provide an exact finite five-class operator target for the full retained current \(B>N/5\). The eighth-batch discarded current is not enlarged here.

No evaluated lower-rank entropy replaces the four-species head (17). Any such replacement must retain the projection terms (20)–(22), control the complete Gaussian average on the canonical rank scale, and justify every normal-order and source-order interchange. The divergent physical example (24)–(29) rules out one proposed shortcut: interpreting the formal geometric sum as a convergent exterior grand resolvent before canonical extraction.

The whole benchmark polynomial integral, selected-root amplitude, other scalar roots, and scalar-phase complement remain uncontrolled. All four original charge integrals and all integer ranks are retained in the exact representation, but their signed asymptotic is not evaluated. No new original-index equality region, benchmark lower rate, improved complete benchmark upper rate, or counterexample follows from this note.
