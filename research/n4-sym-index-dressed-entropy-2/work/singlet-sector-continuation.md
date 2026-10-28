# Sector continuation of the signed singlet residual

Date: 2026-10-28. Eleventh analytic batch, after commit `036ef08`. Status: a positive-sector endpoint current with a subgravity complete error, an evaluated signed marker-boundary packet, an exactly vanishing completed physical pole jump, and an evaluated continued scalar-fixed family. The smaller endpoint residual remains unresolved. The unit entry and tenth continuation were reread. No numerical scan, independent review, new source or diagram cutoff, shared-report edit, or commit was performed. One exact rational calculation checked the new fixed constants.

## Result

The entire original coefficient array can be represented by one signed current on three sides of a fixed rectangle in the positive marker half-plane. The complete discarded left edge, combined with the previous carrier error, has original Gaussian upper rate at most \(S_\star-467/245760\), for \(\kappa\ge4096\). The current avoids both the negative marker pole and the marker origin. Its signed rate remains unknown; its definition and full error accounting appear in (37)–(39).

A separate completed boundary calculation transports the known maximal-degree packet after the original physical coefficient extraction. It evaluates a signed contribution in the original four-charge Gaussian space, with every omitted marker angle controlled, and locates the large top/lower-degree cancellation inside that same completed boundary.

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
c=1+2b,\qquad \alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\]
\[
D_N=n+2\lfloor bn\rfloor,\qquad J_N=2D_N,
\qquad \epsilon_0=\frac1{20000}.
\tag{1}
\]

Let \(F_N(z)\) be the actual finite forbidden-Schur carrier, before its overall minus sign, with the ordinary degree marked by \(z^D\). Define its complete physical-grade polynomial

\[
\mathcal F_N(z)=\mathsf P_{j=J_N}F_N(z)
=z^{D_N}P_N+Q_N(z),
\qquad \deg_zQ_N<D_N.
\tag{2}
\]

The full source and the unmarked original SU factor remain in (2). The arrays are measured in

\[
\|v_N\|_{\kappa,\alpha_\star}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha_\star|^2\right].
\tag{3}
\]

For every fixed \(\kappa\ge4096\), the entire marker arc
\(A=[-\epsilon_0,\epsilon_0]\) has the uniform original Gaussian cap

\[
\boxed{
\limsup_N\sup_{\varphi\in A}\frac1n
\log\left(1+\|\mathcal F_N(e^{i\varphi})\|_{\kappa,\alpha_\star}\right)
\le U_\kappa^{\rm new}+B_*\epsilon_0
<\frac{81}{100}+\frac1{20000}
=:C_A,}
\tag{4}
\]

where \(U_\kappa^{\rm new}\) is the complete tenth-batch ceiling and
\(B_*=25712/28561<1\). The original marked stable gas requires a separate complex-arc bound to prove (4); that bound is supplied below.

Let \(B=[-\pi,\pi]\setminus A\), and define the complete complementary top-Fourier current

\[
P_{N,B}
=\frac1{2\pi}\int_B e^{-iD_N\varphi}
\mathcal F_N(e^{i\varphi})\,d\varphi.
\tag{5}
\]

Then

\[
\boxed{
\frac1n\log\|P_{N,B}\|_{\kappa,\alpha_\star}
\longrightarrow\Phi_\kappa,
\qquad
\limsup_N\frac1n\log
\frac{\|P_{N,B}-P_N\|_{\kappa,\alpha_\star}}
{\|P_N\|_{\kappa,\alpha_\star}}
<-\frac{1399}{20000}.}
\tag{6}
\]

Here the fully evaluated packet rate is

\[
\Phi_\kappa
=\max_{\substack{s_1,s_2,s_3\ge0\\s_1+s_2+s_3=c}}
\left\{c\log c-\sum_{i=1}^3s_i\log s_i
-\kappa\bigl[(s_1-1)^2+(s_2-b)^2+(s_3-b)^2\bigr]\right\},
\]
\[
\Phi_\kappa\ge S_{\rm id}:=c\log c-2b\log b>\frac{22}{25}.
\tag{7}
\]

The entire lower-degree boundary current on the same set \(B\) has that same rate and cancels (5) with relative gap greater than \(1399/20000\). The remaining endpoint current on \(B\) has only the ceiling \(C_A>S_\star\). Equations (6)–(7) therefore evaluate a completed original-Gaussian component and its error, but do not evaluate the smaller endpoint sum.

The proposed marker-pole mechanism has a separate completed answer. The [pole-jump companion](singlet-pole-jump.md) evaluates a scalar-fiber return of rate \(\log19\), and then proves that the entire corresponding interior scalar jump is exactly zero after the original \(u^Lv^Lp^0\) extraction. The stable coefficient itself is already pole-free there. Its finite signed convolution and the entire finite-rank wall contribution remain, so the zero jump supplies no missing endpoint rate.

The [sector companion](singlet-marker-sector.md) also identifies a large automatic marker zero, its exact original-Gaussian normalization cost, and a continued Schur-line family with evaluated positive pressure away from the endpoint. These facts prevent treating removal of the automatic marker power as a free signed continuation.

## Original source and coefficient order

Use the exact physical letter

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\qquad h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,
\]
\[
E(\mathbf X)=(1-x)e^{-G},\qquad G=\sum_{m\ge1}g_m/m.
\tag{8}
\]

The full degree-marked index is

\[
\mathcal I_N(z;\mathbf X)
=E(\mathbf X)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{z^mf_m(\mathbf X)}m
|\operatorname{Tr}U^m|^2\right]dU.
\tag{9}
\]

The factor \(E\) is not marked. The source degree and physical grade are different: every monomial of \(f_m\) has physical grade at least \(2m\), where
\(j(a)=2(a_1+a_2+a_3)+3a_4\). At a fixed physical grade, the complete coefficient arrays of (9), its stable product, and its wall difference are polynomials in \(z\). Their degree is at most half that grade. Equation (2) is taken after this exact physical coefficient extraction; its marker boundary is not inserted into an uncompleted gauge norm.

The finite carrier retains the existing ordinary forbidden-diagram, dimension, and cycle selections from [singlet-localized-pressure.md](singlet-localized-pressure.md). Its leading coefficient in (2) is exactly the complete packet of [singlet-hard-wall.md](singlet-hard-wall.md). No selection is changed here.

## Full-source angular estimate

For \(z=e^{i\varphi}\), rotate the physical scalar to \(y=zx\), holding \(u,v,p\) fixed and hence rotating \(q\) to \(zq\). This preserves the complete physical torus. For a mode, set

\[
a=x^m,\qquad w=z^m,\qquad
\chi=(uv/p)^m,\qquad
\mathcal A=\frac{(1-u^m)(1-v^m)}{1-p^m}.
\]

Regard

\[
g(a)=(1-a)\left(1-\frac{\mathcal A}{1-\chi a}\right)
\]

as a rational function of the scalar argument. The exact difference between the marked letter and the rotated physical letter is

\[
\begin{aligned}
\Delta_m
&:=z^mg_m(x,u,v,p)-g_m(zx,u,v,p)\\
&=(w-1)\left[
1-\mathcal A
-\frac{\mathcal A\chi a^2w(1-\chi)}
{(1-\chi a)(1-\chi wa)}
\right].
\end{aligned}
\tag{10}
\]

The scalar part is exactly \(y^m\), not a separately optimized phase. If \(|u|=|v|=|p|=t\), \(|x|\le1\), and \(s=t^m\), then

\[
|\Delta_m|\le |z^m-1|L(s),
\qquad
L(s)=s\left[\frac{3+s}{1-s}
+\left(\frac{1+s}{1-s}\right)^3\right].
\tag{11}
\]

Indeed, \(|1-\mathcal A|\le s(3+s)/(1-s)\), and the last term of (10) has modulus at most \(s(1+s)^3/(1-s)^3\). Using \(|z^m-1|\le m|\varphi|\), monotonicity of the bracket in (11), and the geometric sum gives

\[
\sum_{m\ge1}\frac{|\Delta_m|}{m}
\le B(t)|\varphi|,
\qquad
B(t)=\frac{t}{1-t}
\left[\frac{3+t}{1-t}
+\left(\frac{1+t}{1-t}\right)^3\right].
\tag{12}
\]

At the complete endpoint radius \(t=2/15\),

\[
B(2/15)=\frac{25712}{28561}=:B_*<1.
\tag{13}
\]

Apply the finite-rank smoothed Haar estimate to
\(z^mf_m=f_m(y,u,v,p)+\Delta_m\). The rotated physical energy has the same complete source cap as before, and \([A+B]_+\le[A]_++|B|\). With
\(r_N=e^{-1/\log(N+e)}\), equations (12)–(13) therefore prove

\[
\log|\mathcal I_N(e^{i\varphi};\mathbf X)|
\le n(C_*+B_*|\varphi|+o(1)),
\qquad
C_* =\frac{85656800608}{566040864701},
\tag{14}
\]

uniformly in all four physical phases. The smoothing error is unchanged up to a geometric full-source envelope. The complete unmarked \(E\) is bounded in modulus and remains present.

Original four-charge Cauchy extraction and square completion give

\[
\limsup_N\sup_{\varphi\in A}\frac1n
\log\left(1+\|c_N(e^{i\varphi})\|_{\kappa,\alpha_\star}\right)
\le U_\kappa^{\rm new}+B_*\epsilon_0,
\tag{15}
\]

where

\[
U_\kappa^{\rm new}
=C_*+\frac{1088}{3375}\log(15/2)
+\frac{3\log^2(15/2)}{4\kappa}<\frac{81}{100},
\qquad\kappa\ge4096.
\tag{16}
\]

Every original charge is included in (15). Restricting to grade \(J_N\) is a contraction afterward.

## Complex-arc stable error

The real-marker error theorem cannot simply be reused at nonreal \(z\): its stable product needs its own pole-free contour. Use the separate complete physical torus

\[
|x|=\rho=\frac{99}{100},\qquad
|u|=|v|=|p|=\frac14,\qquad q=xuv/p.
\tag{17}
\]

Put \(y=zx\). The full marked stable factorization is

\[
1-z^mf_m=(1-y^m)(1-\widehat h_m),
\qquad
\widehat h_m=h_m(y,u,v,p)+\frac{\Delta_m}{1-y^m}.
\tag{18}
\]

The saved all-phase physical half-variance theorem implies
\(\operatorname{Re}h_m(y,u,v,p)<31/32\). At \(t=1/4\), the bracket in (11) is at most \(242/27\), and \(m4^{-m}\le1/4\). Therefore, for every \(\varphi\in A\) and every mode,

\[
\left|\frac{\Delta_m}{1-y^m}\right|
\le\frac{242}{27}\frac{m4^{-m}\epsilon_0}{1-\rho}
\le\frac{121}{10800}<\frac1{64}.
\tag{19}
\]

Consequently \(\operatorname{Re}(1-\widehat h_m)>1/64\). The full \(\widehat h_m\) sequence has a summable geometric envelope, so

\[
\mathcal S(z;\mathbf X)
=E(\mathbf X)\prod_{m\ge1}(1-z^mf_m)^{-1}
\tag{20}
\]

is uniformly bounded on (17) and \(\varphi\in A\), with a constant independent of rank. The same estimates hold while the common transverse radius decreases to zero and then the scalar radius decreases to the coefficient germ. Thus (20)'s Cauchy coefficients on this torus are the original marked stable polynomials, with no crossed stable pole.

Writing \(\delta_0=-\log\rho<1/99\), four-charge square completion bounds that entire stable coefficient array by

\[
V_{\rm st}
=\delta_0+\frac{1088}{3375}\log4
+\frac{\delta_0^2+3\log^24}{4\kappa}
<\frac7{15},\qquad\kappa\ge4096.
\tag{21}
\]

For an elementary certificate, use
\(H\log4<91/200\), \(\log^24<2\),
\(1/99<1/96\), and
\(3/8192+1/(16384\cdot9801)<1/2048\).
Then the right side of (21) is less than
\(91/200+67/6144<7/15\).

The other grade-\(J_N\) errors are the complete small-dimension and cycle omissions. Their existing positive coefficient comparisons remain valid uniformly on \(|z|=1\), since every complete ordinary-degree contribution gains a factor of modulus one. The physical-grade tail vanishes under this exact grade projection. Hence

\[
\mathsf P_{J_N}c_N(e^{i\varphi})
=e_{N,J}(e^{i\varphi})-\mathcal F_N(e^{i\varphi}),
\]
\[
\limsup_N\sup_{\varphi\in A}\frac1n
\log\left(1+\|e_{N,J}(e^{i\varphi})\|_{\kappa,\alpha_\star}\right)
\le\frac7{15}.
\tag{22}
\]

Combining (15) and (22) proves (4). The separate radii in (14) and (17) are used only for complete coefficient arrays; no restricted transverse phase patch is moved between them.

## Evaluated complementary boundary

For the actual polynomial (2), coefficient extraction in the marker gives the exact Bochner integral

\[
P_N=P_{N,A}+P_{N,B},
\qquad
P_{N,A}=\frac1{2\pi}\int_A e^{-iD_N\varphi}
\mathcal F_N(e^{i\varphi})\,d\varphi.
\tag{23}
\]

Equation (4) bounds \(P_{N,A}\) by \(C_A\) in the original norm (3). The previously evaluated packet theorem gives (7) and
\(n^{-1}\log\|P_N\|\to\Phi_\kappa\).
Since

\[
\Phi_\kappa-C_A
>\frac{22}{25}-\frac{81}{100}-\frac1{20000}
=\frac{1399}{20000},
\tag{24}
\]

the two norm triangle inequalities prove (6), through every integer rank.

At the original target sequence
\(a_N=(n,\lfloor bn\rfloor,\lfloor bn\rfloor,0)\), the same argument gives

\[
\frac{P_{N,B}(a_N)}{P_N(a_N)}
=1+O\!\left(e^{-(1399/20000-o(1))n}\right),
\qquad
\frac1n\log|P_{N,B}(a_N)|\longrightarrow S_{\rm id}.
\tag{25}
\]

No raw torus lower bound is being transferred to a localized coefficient in (25). The identity (23) is already an identity of the original coefficient arrays, and its complete missing arc is bounded in exactly the norm (3).

## Endpoint cancellation on the same boundary

Finite degree supplies an endpoint kernel without a marker pole:

\[
K_D(\varphi)=\sum_{d=0}^{D}e^{-id\varphi},
\qquad |K_D(\varphi)|\le D+1.
\tag{26}
\]

For \(C=A\) or \(B\), define

\[
Q_{N,C}
=\frac1{2\pi}\int_C
\left(K_{D_N}(\varphi)-e^{-iD_N\varphi}\right)
\mathcal F_N(e^{i\varphi})\,d\varphi,
\]
\[
R_{N,C}
=P_{N,C}+Q_{N,C}
=\frac1{2\pi}\int_C K_{D_N}(\varphi)
\mathcal F_N(e^{i\varphi})\,d\varphi.
\tag{27}
\]

All integrals are complete signed coefficient arrays. Exact Fourier orthogonality gives

\[
Q_N(1)=Q_{N,A}+Q_{N,B},\qquad
\boxed{P_N+Q_N(1)=R_{N,A}+R_{N,B}.}
\tag{28}
\]

The finite kernels have only polynomial cost. Equation (4) therefore gives cap \(C_A\) for each of \(P_{N,A},Q_{N,A},R_{N,A}\). The tenth-batch theorem gives the evaluated endpoint complement rate
\(n^{-1}\log\|Q_N(1)\|\to\Phi_\kappa\)
and cap \(U_\kappa^{\rm new}\) for \(P_N+Q_N(1)\). Consequently,

\[
\boxed{
\frac1n\log\|Q_{N,B}\|_{\kappa,\alpha_\star}\longrightarrow\Phi_\kappa,
\qquad
\limsup_N\frac1n\log(1+\|R_{N,B}\|_{\kappa,\alpha_\star})
\le C_A,}
\tag{29}
\]
\[
\boxed{
\limsup_N\frac1n\log
\frac{\|P_{N,B}+Q_{N,B}\|_{\kappa,\alpha_\star}}
{\|P_{N,B}\|_{\kappa,\alpha_\star}}
<-\frac{1399}{20000}.}
\tag{30}
\]

The analogous coefficient statement at \(a_N\) follows from the same exact identities: \(P_{N,B}/P_N\to1\) and \(Q_{N,B}/P_N\to-1\) with that exponential error. Thus the known large cross-degree cancellation occurs within one completely assembled complementary marker boundary. Taking absolute values of its top and lower-degree currents still loses a quadratic amount.

The endpoint kernel in (26) is different from the top-Fourier kernel in (5). Their difference retains the entire lower-degree contribution. Equation (6) therefore cannot be used as a lower bound for the original endpoint. The unresolved object in this decomposition is the signed sum \(R_{N,B}\), together with the controlled but still supergravity upper estimate for \(R_{N,A}\).

## Completed physical pole jump

The [pole-jump companion](singlet-pole-jump.md) distinguishes the stable function evaluated at one physical tuple from its original coefficient-valued function. At marker \(z=-1\), take

\[
u=v=-\frac14,\qquad p=\frac14,\qquad q=x/4.
\]

The complete first stable factor is

\[
\frac1{1+f_1}=\frac{12-3x}{19x-1},
\qquad \xi=\frac1{19}.
\tag{31}
\]

The full \(E\) and every \(m\ge2\) stable factor are analytic and nonzero on \(|x|\le1/2\). Thus crossing this scalar pole produces the exact return

\[
J_K=225\,19^{K-1}E(\xi,-1/4,-1/4,1/4)
\prod_{m\ge2}\left(1-(-1)^mf_m(\xi,-1/4,-1/4,1/4)\right)^{-1}.
\tag{32}
\]

Its prefactor is positive and independent of \(K\), so \(K=n\) has rate \(\log19\). The transverse variables in (32) have been evaluated, not extracted. The same companion proves that returning them to the original coefficient germ necessarily crosses a return divisor, and that this fixed fiber fails the original \(p^0\) stationarity equation.

The complete transverse coefficient has a different analytic form. Let

\[
\mathcal S_L(z;x)=[u^Lv^Lp^0]\mathcal S(z;\mathbf X).
\]

For a finite regular-source occupation \(\mathbf k=(k_1,k_2,\ldots)\), put

\[
w(\mathbf k)=\sum_mmk_m,\qquad
B_{L,\mathbf k}(x)
=[u^Lv^Lp^0]e^{-G}\prod_mg_m^{k_m}.
\]

The exact source support gives \(w(\mathbf k)\le2L\) and
\(\deg_xB_{L,\mathbf k}\le3L\). Completing every regular and scalar source mode yields

\[
\boxed{
\mathcal S_L(z;x)
=\frac{1-x}{(zx;zx)_\infty}
\sum_{w(\mathbf k)\le2L}
\frac{z^{w(\mathbf k)}B_{L,\mathbf k}(x)}
{\prod_m(1-(zx)^m)^{k_m}}.}
\tag{33}
\]

This is a finite regular-source sum multiplying the complete scalar partition product. Its insertion order \(w(\mathbf k)\) is not the ordinary Schur degree in (2). Equation (33) is analytic for \(|zx|<1\); consequently, at \(z=-1\),

\[
\boxed{
\left(\oint_{|x|=\rho_+}-\oint_{|x|=\rho_-}\right)
\frac{\mathcal S_L(-1;x)}{2\pi i\,x^{K+1}}\,dx=0,
\qquad 0<\rho_-<\rho_+<1.}
\tag{34}
\]

Equation (34) is the evaluated complete original-charge interior jump. It includes every residue and physical-contour return needed to complete (32). It does not say that the stable coefficient at \(z=-1\), or the finite-rank wall coefficient, vanishes.

Writing \((1-x)B_{L,\mathbf k}(x)=\sum_jq_{L,\mathbf k,j}x^j\), the surviving scalar coefficient is explicitly

\[
[x^Ku^Lv^Lp^0]\mathcal S(z;\mathbf X)
=\sum_{\mathbf k,j}
q_{L,\mathbf k,j}\,c_{\mathbf k}(K-j)
z^{K+w(\mathbf k)-j},
\]
\[
c_{\mathbf k}(r)
=[y^r]\frac1{(y;y)_\infty}
\prod_m(1-y^m)^{-k_m}.
\tag{35}
\]

Every \(c_{\mathbf k}(r)\) is nonnegative, but the actual coefficients \(q_{L,\mathbf k,j}\) retain their signs. The companion also gives the finite endpoint divided difference of (35). Its value remains a signed convolution, not an evaluated pressure bound.

At every finite rank and fixed Gaussian strength, the completed stable, finite-index, and wall arrays are entire Hilbert-valued functions of \(z\). A strict physical-grade majorant proves normal convergence on each compact marker disk before embedding into (3). Thus matching fixed-tuple principal parts leaves an entire component after localization. The companion constructs an explicit holomorphic ambiguity with endpoint Gaussian rate \(1/2>S_\star\), while retaining the listed initial-interval, top-packet, symmetry, and negative-fiber diagnostics. This is a test of those analytic data, not another gauge index. Additional signed information from the actual wall assembly is essential.

## Positive-sector endpoint current

The [sector companion](singlet-marker-sector.md) works with the complete finite-prefix carrier \(F_N(z)\), rather than only its grade-\(J_N\) projection in (2). Put

\[
a=\frac{51}{80},\qquad
\varepsilon_\star=\frac{467}{122880},\qquad
\eta=\frac{\varepsilon_\star}{3}.
\]

The known complete real-marker estimate is
\(\sup_{0\le z\le a}\|F_N(z)\|\)
of upper rate at most \(S_\star-\varepsilon_\star\).
Since \(\deg_zF_N\le3n/2\), its Hilbert-valued Chebyshev expansion gives, on the closed Bernstein ellipse \(\mathfrak E_\eta\) with foci \(0,a\),

\[
\sup_{z\in\mathfrak E_\eta}\|F_N(z)\|
\le(2M_N+1)e^{M_N\eta}
\sup_{0\le z\le a}\|F_N(z)\|,
\qquad M_N\le3n/2.
\]

Thus the whole ellipse has original Gaussian upper rate

\[
\boxed{
\limsup_N\frac1n\log
\left(1+\sup_{z\in\mathfrak E_\eta}
\|F_N(z)\|_{\kappa,\alpha_\star}\right)
\le S_\star-\varepsilon_\star/2.}
\tag{36}
\]

Set \(h=(a/4)\sinh\eta\), and let \(\Gamma\) be the positively oriented boundary of
\([a/2,9/8]+i[-h,h]\). It lies in \(\operatorname{Re}z>0\), encloses one, and its entire left edge \(\Gamma_L\) lies inside the controlled ellipse. Define

\[
L_N^{\rm sec}
=\frac1{2\pi i}\int_{\Gamma_L}\frac{F_N(z)}{z-1}\,dz,
\qquad
R_N^{\rm sec}
=\frac1{2\pi i}\int_{\Gamma\setminus\Gamma_L}
\frac{F_N(z)}{z-1}\,dz.
\tag{37}
\]

These are completed coefficient arrays. In particular, the part with \(\operatorname{Re}z>1\) is evaluated in the finite physical-prefix polynomial, not in an uncontinued infinite gauge series. The Cauchy kernel and the fixed contour have rank-independent cost, so

\[
F_N(1)=L_N^{\rm sec}+R_N^{\rm sec},\qquad
c_N=\widetilde e_N-R_N^{\rm sec},
\qquad \widetilde e_N=e_N(1)-L_N^{\rm sec}.
\tag{38}
\]

The saved \(7/15\) error has a larger gravitational gap than \(\varepsilon_\star/2\). Consequently,

\[
\boxed{
\limsup_N\frac1n\log
(1+\|\widetilde e_N\|_{\kappa,\alpha_\star})
\le S_\star-\frac{467}{245760},
\qquad\kappa\ge4096.}
\tag{39}
\]

The same local-window error follows from the original Gaussian window estimate. The two triangle inequalities therefore transfer both original equality tests to the one signed three-edge current \(R_N^{\rm sec}\), with the usual clipped identities at the error ceiling in (39).

This contour is different from the unit-marker-circle boundary in (23). In particular, \(\Gamma\) excludes zero, so integrating the top-Fourier kernel \(z^{-D_N-1}\) around it gives zero. The large packet rate in (6) does not lower-bound the sector current in (37). Its remaining signed correlation is not settled by that boundary calculation.

## Scalar-fixed charge normalization

There is more support information than the generic rank-wall zero. Write

\[
H(A)=A_2+A_3+A_4,\qquad
\ell(A)=A_1-H(A),\qquad
k(H)=\left\lfloor\frac{1+\sqrt{1+8H}}2\right\rfloor.
\]

The only positive-\(\ell\) monomials of the complete physical letter are \(xq^s\), each of excess one. Hence

\[
f=\frac{x}{1-q}+f_{\ell\le0},\qquad
E=(x;q)_\infty E_{\ell\le0}.
\]

A term selecting \(k\) factors from \(\prod_{s\ge0}(1-xq^s)\) has transverse grade at least \(k(k-1)/2\). Every degree-\(D\) cycle product has excess at most \(D\). The full unmarked SU convolution therefore gives the exact support restriction

\[
\boxed{D\ge\ell(A)-k(H(A)).}
\tag{40}
\]

At the target sequence this is \(D\ge(1-2b)n-O(N)\). This is a source-support identity; no retained term is deleted to impose it.

The physical substitution

\[
X_z=(x/z,zu,zv,zp)
\tag{41}
\]

keeps \(q=xuv/p\) and the marked scalar reference fixed. Its full marked letter is

\[
\boxed{
z f(X_z)
=z-\frac{(z-x)(1-zu)(1-zv)}{(1-zp)(1-q)},}
\tag{42}
\]

with the corresponding Adams identity in every mode. Each original coefficient gains \(z^{-\ell(A)}\). For real \(0<z\le1\), put \(\gamma=-\log z\) and \(v_\ell=(1,-1,-1,-1)\). Exact square completion in the original norm gives

\[
\boxed{
\|z^{-\ell(\cdot)}c_N(z)\|_{\kappa,\alpha}
=e^{n[\gamma v_\ell\cdot\alpha+\gamma^2/\kappa]}
\|c_N(z)\|_{\kappa,\alpha+\gamma v_\ell/(2\kappa)}.}
\tag{43}
\]

At \(z=a\), the leading cost at \(\alpha_\star\) already exceeds \(4n/15\). Removing the automatic zero therefore changes both the quadratic rate allowance and the Gaussian center. The transformed SU factor has only \(O(\sqrt H)\) negative marker order at a fixed transverse charge, but (43) still cannot be omitted.

The scalar-fixed family has an actual full-source evaluation. Take base variables \(x=r_N\), \(u=v=p=t=1/4\), \(q=xt\). After (41), the Schur cancellation gives

\[
z^mf_m(X_z)
=x^m+\frac{t^m(x^m-z^m)^2}{1-x^mt^m},
\qquad
E(X_z)=\frac{(x/z;xt)_\infty(zt;xt)_\infty}
{(xt;xt)_\infty^2}.
\tag{44}
\]

The identity first holds in the strict common domain \(|x|<z\), and the displayed convergent products and gauge source continue it to \(|x|<1\). For fixed \(z<1\), the original scalar argument \(r_N/z\) eventually exceeds one; this continuation is explicitly part of the result. The SU factor has subquadratic logarithm. At its isolated limiting zeros \(z=t^j\), one factor is \(1-r_N^{j+1}\), so the logarithmic cost is still only \(O(\log\log N)\).

For real \(0<z\le1\), the entire additional gauge source in (44) is nonnegative and has a uniform geometric envelope. The complete positive-source pressure theorem therefore gives

\[
\boxed{
\lim_N\frac1n\log|\mathcal I_N(z;X_z)|
=\mathcal A(z,t)
=\sum_{m\ge1}\frac{t^m(1-z^m)^2}{m(1-t^m)}
=\log\frac{(zt;t)_\infty^2}
{(t;t)_\infty(z^2t;t)_\infty}.}
\tag{45}
\]

This evaluated pressure is positive for \(0<z<1\), and zero at one. It concerns the complete analytically continued normalized family, not a strict physical torus or an original localized lower rate. Equations (40)–(45) explain why the initial small marked rate cannot be assumed to survive after removing its automatic charge-dependent power.

## Quantified continuation loss

The sector companion also evaluates the exact minimum-norm kernel that reconstructs a polynomial endpoint from \([0,a]\). For marker space \(z^L\mathbb C[z]_{\le M-L}\), Jacobi orthogonality gives a positive finite binomial formula for that kernel. If \(M/n\to m\) and \(L/n\to\lambda\), its normalized logarithmic norm is

\[
\mathcal J_a(m,\lambda)
=-m\log a+
\max_{0\le s\le m-\lambda}
\left[
(m-\lambda)\mathfrak h\!\left(\frac{s}{m-\lambda}\right)
+(m+\lambda)\mathfrak h\!\left(\frac{s}{m+\lambda}\right)
+s\log(1-a)
\right],
\tag{46}
\]

where \(\mathfrak h(y)=-y\log y-(1-y)\log(1-y)\). The maximizing value is explicit; no numerical optimization is used. For the actual grade in (2), the common cycle-count zero gives
\(\mathcal J_a(c,1/25)>157/100\). Even for the target coefficient with its stronger charge-dependent support (40),

\[
\boxed{\mathcal J_a(c,1-2b)>\frac{79}{75}.}
\tag{47}
\]

These are endpoint operator norms, not lower bounds for the actual source polynomial. They quantify the loss when the only retained information is the initial norm cap, polynomial degree, and marker zero. Actual signed correlations could still make the kernel integral much smaller.

A uniform modulus argument on the rectangle has its own explicit limitation. Let \(\omega_\Gamma\) be the harmonic measure of its controlled left edge at one. Comparison with the semi-infinite strip gives

\[
\omega_\Gamma
\le\frac4\pi\arctan
\exp\left[-\frac{\pi(1-a/2)}{2h}\right]
<2e^{-2250}.
\tag{48}
\]

If a future argument supplies a uniform rate \(B_\Gamma\) on the other three edges, the two-constants estimate is only
\(\omega_\Gamma(S_\star-\varepsilon_\star/2)
+(1-\omega_\Gamma)B_\Gamma\).
To improve the endpoint below gravity, that boundary input must already obey

\[
B_\Gamma<S_\star+
\frac{\omega_\Gamma}{1-\omega_\Gamma}\frac{\varepsilon_\star}{2}.
\tag{49}
\]

No such growth estimate is proved here. The exact subtraction in (37)–(39) remains valid without it; its signed three-edge current is the quantity requiring evaluation.

## Remaining sector question

The original equality test now has one exact positive-sector current with a complete subgravity error. The separate marker-circle calculation evaluates its own full top and lower boundary components and their cancellation. The completed physical pole packet is exactly zero, and the scalar-fixed normalized family has the full signed pressure (45). Each statement keeps its own coefficient order, contour, and remaining contribution.

The signed rate of \(R_N^{\rm sec}\), and hence the smaller original endpoint residual, is still unknown. The complete endpoint cap remains below \(81/100\), above \(S_\star\). A successful continuation must control the actual three-edge correlation or the finite scalar convolution together with its full wall contribution. Neither matching principal parts nor a norm-only interval reconstruction supplies that value. No original entropy equality, new-density lower bound, or counterexample is established in this batch.
