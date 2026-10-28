# Signed singlet residual and degree continuation

Date: 2026-10-28. Tenth analytic batch, after commit `f1f8579`. Status: an improved complete Gaussian ceiling, a controlled initial interval of the actual degree marker, an exact evaluation of its unit-disk growth on a strict physical family, and a finite-wall displacement obstruction. The smaller original signed residual remains unevaluated at gravity. The unit entry and ninth continuation were read; no numerical scan, independent review, new cutoff, shared-report edit, or commit was performed.

## Result

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
H=2b=\frac{1088}{3375},\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

The complete original four-charge Gaussian norm now has the unconditional upper ceiling

\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
\le U_\kappa^{\rm new}
<\frac{3314691}{4096000}<\frac{81}{100},
\qquad\kappa\ge4096.}
\tag{2}
\]

This is an improvement over the previous \(5/6\) ceiling and is still above \(S_\star\). It strengthens the already evaluated cancellation between the entire maximal ordinary-degree packet and its complete lower-degree complement: their relative error at the original endpoint has Gaussian rate strictly below \(-7/100\). Their smaller residual is not determined by this fact.

The actual degree-marked family has upper Gaussian rate below \(S_\star-467/122880\) on the fixed real interval \(0\le z\le51/80\), for the same \(\kappa\ge4096\), with the existing finite-carrier error retained. This small bound has not been transported to the required endpoint \(z=1\).

A new exact growth theorem explains one limitation of that continuation. On the legal physical family

\[
x=-r_N,\quad u=v=-t,\quad p=t,\quad q=-r_Nt,
\qquad t=\frac14,\qquad
r_N=e^{-1/\log(N+e)},
\tag{3}
\]

the original endpoint has raw pressure zero, but the complete marker disk has the evaluated pressure

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\sup_{|z|\le1}|\mathcal I_N(z;\mathbf X_N)|
=A_{\rm deg}(t)
=4\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{t^m}{m(1-t^m)}
=2\log\prod_{k\ge1}\frac{1+t^k}{1-t^k}
>\frac43.}
\tag{4}
\]

This is the actual degree-marked index with its original SU factor, not an absolute-hook comparison. Its stable marked product also has a genuine pole at a negative marker value tending to \(-3/7\), while the finite-rank index is holomorphic on a disk larger than the unit disk. The wall correction must cancel that pole.

Finally, the [finite fermionic companion](singlet-fermionic-residual.md) gives one exact crossing trace carrying the completed residual. Its fully optimized two-pair displacement majorant is nonintegrable whenever any physical Haar-shifted mode is unstable. This is a limitation of that specified estimate; no failure of the signed integral is inferred.

## Exact residual and marker

Keep the full physical source and balance relation:

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,
\]
\[
E(\mathbf X)=\operatorname{PE}[-f]
=(1-x)e^{-G},\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{5}
\]

The ordinary-degree marker is

\[
\boxed{
\mathcal I_N(z;\mathbf X)
=E(\mathbf X)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{z^mf_m(\mathbf X)}m
|\operatorname{Tr}U^m|^2\right]dU.}
\tag{6}
\]

The SU factor is unmarked. At \(z=1\), equation (6) is the original \(SU(N)\) index. Each complete ordinary-degree term in the gauge-source expansion acquires exactly \(z^D\). This marker does not change the physical coefficient requested in the problem; its required value remains one.

Let \(F_N(z)\) be the marked finite forbidden-Schur carrier from [singlet-localized-pressure.md](singlet-localized-pressure.md), before its overall minus sign, and write

\[
c_N(z)=e_N(z)-F_N(z).
\tag{7}
\]

The selections retain the original physical grade \(j\le3n\), ordinary degree \(N<D\le3n/2\), forbidden ordinary length \(\ell(\lambda)>N\), large ordinary dimension, and the specified cycle conditions. Restoring the already controlled cycle omissions gives the complete signed-hook formula in [singlet-short-resummation.md](singlet-short-resummation.md), equation (9). No new label restriction is introduced here. These ordinary diagrams are not Macdonald row labels.

Use the original norm

\[
\|v_N\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha|^2\right].
\tag{8}
\]

The complete marked error obeys

\[
\limsup_N\frac1n\log(1+\|e_N(z)\|_{\kappa,\alpha_\star})
\le\frac7{15},
\qquad 0\le z\le1,\quad\kappa\ge4096,
\tag{9}
\]

uniformly in the real marker. The physical-tail bound uses the complete marked Haar estimate; the small-dimension and cycle comparisons gain factors \(0\le z^D\le1\); and the marked stable gas has coefficient/Gaussian cap below \(7/15\). It is not assigned the zero coefficient rate of the unmarked graviton product. The full proof of this error transfer is in [singlet-degree-continuation.md](singlet-degree-continuation.md), equations (18)–(20).

## Evaluated real-marker growth

On the complete legal torus \(|x|=r_N\), \(|u|=|v|=|p|=t\le1/4\), define

\[
\Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2},\qquad
C_t(z)=\sum_{m\ge1}\frac{[(1+\Psi(t^m))z^m-1]_+}{m}.
\tag{10}
\]

The quotient-domain theorem and the finite-rank Weyl estimate give

\[
\log|\mathcal I_N(z;\mathbf X)|
\le n(C_t(z)+o(1)),\qquad0\le z\le1,
\tag{11}
\]

uniformly over every physical phase and the real marker. The smoothing error for the slow scalar regulator is \(o(n)\); every mode and the complete SU factor remain. Four-charge Cauchy extraction followed by square completion yields

\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N(z)\|_{\kappa,\alpha_\star})
\le C_t(z)+H\beta+\frac{3\beta^2}{4\kappa},
\qquad\beta=-\log t.}
\tag{12}
\]

The same bound applies to the marked stable-minus-finite-rank wall difference, and (7)–(9) transfer it to the finite carrier after taking its maximum with \(7/15\). Each radius in (12) is used for the whole coefficient array, so no restricted phase patch is moved between radii.

At \(t=1/4\), every \(m\ge2\) bracket vanishes for \(z\le2/3\), and

\[
C_{1/4}(z)=\left[\frac{361}{225}z-1\right]_+,
\qquad z\le\frac{51}{80}
\ \Longrightarrow\ C_{1/4}(z)\le\frac{137}{6000}.
\tag{13}
\]

The saved allowance \(S_\star-H\log4>27/1000\), together with \(\log^24<2\), gives the explicit original Gaussian gap

\[
S_\star-C_{1/4}(z)-H\log4-\frac{3\log^24}{4\kappa}
>\frac{27}{1000}-\frac{137}{6000}-\frac3{8192}
=\frac{467}{122880}>0.
\tag{14}
\]

The error gap \(S_\star-7/15>1/150\) is larger. Thus (14) controls the actual complete marked array, its wall difference, and the same finite carrier on that initial interval.

The endpoint bound (2) is a separate application of (12), with \(t=2/15\):

\[
C_*:=\frac{85656800608}{566040864701}<\frac{19}{125},
\qquad
C_{2/15}(1)\le C_*,
\]
\[
\boxed{
U_\kappa^{\rm new}
=C_*+H\log(15/2)+\frac{3\log^2(15/2)}{4\kappa}.}
\tag{15}
\]

The complete geometric tail and rational certificates for (13)–(15) are in the [degree companion](singlet-degree-continuation.md), equations (22)–(26). The endpoint improvement is a full-source Haar upper bound. It is not a signed continuation of the smaller initial estimate.

To state its implication for the known cancellation, let

\[
b_N=\lfloor bn\rfloor,\qquad D_N=n+2b_N,\qquad J_N=2D_N,
\]
\[
\mathsf P_{J_N}F_N(z)=z^{D_N}P_N+Q_N(z).
\tag{16}
\]

Here \(P_N\) is the entire retained maximal-degree minimal-grade packet, and \(Q_N(z)\) includes every retained lower ordinary degree, its full source, and all nonvacuum SU shifts at this same physical grade. The [packet theorem](singlet-hard-wall.md) gives

\[
\frac1n\log\|P_N\|_{\kappa,\alpha_\star}\longrightarrow\Phi_\kappa,
\qquad
\Phi_\kappa\ge S_{\rm id}
=(1+2b)\log(1+2b)-2b\log b>\frac{22}{25}.
\tag{17}
\]

Since grade projection is contractive in (8), equations (2), (7), and (9) imply

\[
\boxed{
\limsup_N\frac1n\log
\frac{\|P_N+Q_N(1)\|_{\kappa,\alpha_\star}}
{\|P_N\|_{\kappa,\alpha_\star}}
<-\frac7{100}.}
\tag{18}
\]

The same cancellation persists uniformly for \(99/100\le z\le1\), with relative rate at most \(-1679/29700<-1/20\). At the original charge sequence \(a_N=(n,b_N,b_N,0)\), the complete coefficient ratio satisfies
\(Q_N(1;a_N)/P_N(a_N)=-1+O(e^{-(7/100-o(1))n})\).
These are stronger quantitative versions of an already established cancellation. They do not determine the rate of the sum in the numerator.

## Exact marker-disk pressure

We now prove (4). On (3), all physical variables are strict, and \(pq=xuv\) holds exactly. For a mode \(m\), put \(R=r_N^m\), \(s=t^m\). On even modes,

\[
h_m=\frac{s(1-R)}{1-Rs}\ge0,\qquad
f_m=R+\frac{s(1-R)^2}{1-Rs}>0.
\tag{19}
\]

On odd modes,

\[
h_m=1-\frac{(1+s)^2}{(1-s)(1+Rs)}<0,
\qquad f_m=-R+(1+R)h_m<0.
\tag{20}
\]

The strict inequality for \(h_m\) follows because the numerator minus the denominator in the quotient is \((3-R)s+(1+R)s^2>0\). In particular, \((-1)^mf_m=|f_m|\) for every mode. The original factor \(E=(1+r_N)e^{-G}\) is positive and bounded above and away from zero uniformly in rank: \(G\) is real and the full source has a geometric mode envelope.

For every complex marker with \(|z|\le1\), the triangle inequality inside the exact finite-rank integral gives

\[
|\mathcal I_N(z;\mathbf X_N)|
\le E(\mathbf X_N)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{|f_m|}{m}|\operatorname{Tr}U^m|^2\right]dU
=\mathcal I_N(-1;\mathbf X_N)>0.
\]

Equality is attained at \(z=-1\). Therefore the finite-rank disk and circle maxima are both exactly evaluated by one actual marker value:

\[
\boxed{
\sup_{|z|\le1}|\mathcal I_N(z;\mathbf X_N)|
=\sup_{|z|=1}|\mathcal I_N(z;\mathbf X_N)|
=\mathcal I_N(-1;\mathbf X_N).}
\tag{21}
\]

Write the full marked source at that value as

\[
(-1)^mf_m=r_N^m+\widetilde g_{N,m},
\]
\[
\widetilde g_{N,m}
=\begin{cases}
\displaystyle\frac{s(1-R)^2}{1-Rs},&m\text{ even},\\[6pt]
\displaystyle-(1+R)h_m,&m\text{ odd}.
\end{cases}
\tag{22}
\]

Every \(\widetilde g_{N,m}\) is nonnegative. They have a rank-uniform geometric upper bound \(C_t t^m\), and

\[
\widetilde g_{N,m}\longrightarrow
\begin{cases}
0,&m\text{ even},\\
\displaystyle\frac{4t^m}{1-t^m},&m\text{ odd}.
\end{cases}
\tag{23}
\]

The [complete positive-source pressure theorem](singlet-short-resummation.md), equation (21), applies to exactly this full source and the slow \(r_N\). It proves, through every integer rank,

\[
\lim_N\frac1n\log\mathcal I_N(-1;\mathbf X_N)
=4\sum_{m\ {\rm odd}}\frac{t^m}{m(1-t^m)}.
\tag{24}
\]

Its upper bound uses the exact scalar reference and \(|\operatorname{Tr}U^m|^2\le n\); its lower bound uses one narrow-arc eigenvalue density in the complete positive integral. The geometric envelope justifies the entire infinite source, so this application makes no fixed-mode substitution. The original unmarked factor \(E\) has zero logarithmic rate and remains in (24).

Expanding \(\log((1+y)/(1-y))=2\sum_{m\ {\rm odd}}y^m/m\) and summing the absolutely convergent series proves the product expression in (4). At \(t=1/4\), its first odd term is \(4/3\), and every later odd term is strictly positive. Equations (21)–(24) prove (4).

At the original marker \(z=1\), the [complete antipodal amplitude theorem](quarter-root-signed-amplitude.md), equations (4)–(6), applies to the same physical tuple and regulator. It gives the actual limit

\[
\lim_N\frac1n\log|\mathcal I_N(1;\mathbf X_N)|=0.
\tag{25}
\]

Thus the quadratic disk growth is auxiliary-marker growth of the actual family, despite zero original endpoint pressure. It rules out a uniform subquadratic estimate on the full marker unit disk or circle on this physical torus. It does not exclude a sector continuation avoiding the negative marker, an estimate with a compensating quadratic growth term, or cancellation after the original four-charge coefficient extraction. In particular, (4) is not a localized lower bound at \(\alpha_\star\).

## Stable-product pole

The marked stable product is

\[
\mathcal S(z;\mathbf X_N)
=E(\mathbf X_N)\prod_{m\ge1}(1-z^mf_m(\mathbf X_N))^{-1}.
\tag{26}
\]

On (3), the exact first letter is

\[
f_1=1-\frac{(1+r_N)(1+t)^2}{(1-t)(1+r_Nt)}
\longrightarrow-\frac{1+3t}{1-t}.
\tag{27}
\]

For all sufficiently large ranks, \(f_1<-1\). Therefore (26) has a pole at

\[
\boxed{
z_{*,N}=\frac1{f_1}\in(-1,0),\qquad
z_{*,N}\longrightarrow-\frac{1-t}{1+3t}=-\frac37.}
\tag{28}
\]

This is a genuine pole of the complete stable product. Its numerator \(E\) is nonzero. The high-mode product converges normally near \(z_{*,N}\), since \(f_m=(-r_N)^m+O(t^m)\); all remaining low-mode denominator zeros can only add pole order and cannot cancel it.

At each finite rank, (6) is holomorphic for
\(|z|<1/\max\{r_N,t\}\), a disk of radius strictly greater than one. Uniform absolute convergence of the mode series proves this on the compact gauge group. Consequently, in the exact stable-minus-wall decomposition
\(\mathcal I_N=\mathcal S-\mathcal T_N\), the continued wall difference \(\mathcal T_N\) has the same principal part as \(\mathcal S\) at (28). The full index has no pole there.

The positive-real precision estimate for
\(h_m^{(z)}=z^m(1-x^m)h_m/(1-z^mx^m)\)
does not extend to a pole-free disk estimate for the stable product. Equation (28) is a concrete obstruction to that proposed extension, while (21)–(24) evaluate the full finite-rank growth that remains after the stable pole has canceled.

## Finite-wall interface

There is also a signed operator realization of the remaining quantity. The [fermionic companion](singlet-fermionic-residual.md) uses the Hall-space row-wall projection \(\Pi_N\), degree operator \(\mathcal E\), unrestricted creation and lowering currents \(\widehat A,\widehat B\), and \(\mathcal Q(a,b)=\sum_m a_mb_m/m\). Its exact conditional trace identity is

\[
\boxed{
T_N(x;a,b)
=Z_N^{\rm sc}(x)e^{\mathcal Q(a,b)}
-\operatorname{Tr}_{\Pi_N\mathscr F}
\left[x^{\mathcal E}\Pi_Ne^{\widehat B}
(1-\Pi_N)e^{\widehat A}\Pi_Ne^{-A_{x,N}}\right].}
\tag{29}
\]

Canonical rank extraction has already been performed. The physical Gaussian covariance is \(a_mb_m=mh_m|Z_m|^2\), and the original index is \(E\mathbb E_ZT_N\). The last inverse creation factor in (29), the complex thermal weight, and the physical covariance prevent replacing its crossing trace by a positive crossing norm.

After the complete auxiliary Gaussian integration, the first term gives

\[
\mathcal S_N^{\rm can}
=E(\mathbf X)\frac1{(x;x)_N}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
\tag{30}
\]

A rank-uniform absolute physical-grade bound proves zero original local and complete four-charge Gaussian rate for (30), at every fixed localization strength. This is a different statement from the positive-real marked stable-product cap in (9). Write its coefficient array as \(s_N\), and the full crossing coefficient array as \(v_N\). Then

\[
c_N=s_N-v_N,
\qquad
\boxed{P_N+Q_N(1)
=\mathsf P_{J_N}v_N+\mathsf P_{J_N}(e_N-s_N).}
\tag{31}
\]

The final error in (31) has original Gaussian upper rate at most \(7/15\), for \(\kappa\ge4096\). This is an exact completed interface; the canonical scalar-reference occupation diagram is not identified termwise with the earlier full-source Frobenius diagram.

The companion's two-pair displacement is a valid finite-rank, all-field identity. Optimizing all independent covariance-preserving diagonal field rescalings yields the modal majorant budget

\[
\mathcal B_m
=\frac{|h_m|}{|1-x^m|}
+\operatorname{Re}\frac{h_m}{1-\overline{x}^{\,m}}
=\frac{|g_m|+\operatorname{Re}g_m}{|1-x^m|^2}.
\tag{32}
\]

Its Gaussian integral is finite exactly when every \(\mathcal B_m<1\). If \(\lambda_m=\operatorname{Re}(f_m-1)>0\), then

\[
\boxed{
\mathcal B_m
\ge1+\frac{1-|x|^{2m}+2\lambda_m}{|1-x^m|^2}>1.}
\tag{33}
\]

Thus even inside the strict scalar disk, any unstable physical mode makes that optimized positive-field majorant diverge. The original signed Gaussian completion remains convergent at finite rank. Equations (29)–(33) isolate a concrete remaining crossing correlation and identify why this particular norm step cannot bound it on the retained unstable region.

## Remaining value

The complete marked family is now controlled on a fixed initial interval, and the original endpoint has the improved full norm cap (2). The whole marker-disk growth on (3) is exactly evaluated, including every physical mode and the original SU factor. The stable-product pole and optimized displacement failure eliminate two specific shortcuts to the missing endpoint estimate.

None of these results evaluates the smaller completed residual at \(S_\star\). A useful next estimate must preserve the signed crossing correlation in (29), or control a degree-continuation domain adapted to the original coefficient extraction without requiring subquadratic growth on the full marker disk. The rank limit remains before strong four-charge localization; no new density lower bound, entropy counterexample, or universal equality follows from this batch.
