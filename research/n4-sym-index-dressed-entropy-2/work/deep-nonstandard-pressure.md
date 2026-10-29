# Deep three-coset source and complete normal pressure

Date: 2026-10-28. Fifteenth analytic batch, starting from e8f2f40. The exploration entry and fifteenth coordination were read in full. The exact three-coset matrix, fiber identities, dual symbol, and periodic-source comparison are inputs. The completed standard determinant problem is not reopened. New derivations await independent review; no parameter scan or unchanged-proof rerun was used.

The remaining very deep three-coset scalar normal quotient has zero upper quadratic pressure after a common refinement of the existing physical phase. Its normal determinant can have a genuine quadratic inverse cost. That cost is a piecewise tent function and is absorbed by the signed source action before taking an envelope.

The formal quarter-strip expression in the fourteenth record needs correction below flavor fraction \(1/3\). Two exponential aliases compete. Keeping only the smaller one would falsely produce a positive candidate quotient in some cusp families. The calculation below retains both, every edge character, the critical-strip resonances, every vertical character, and the shear carry.

## Actual family and target

Let \(N=3m\), \(Q\asymp\log^2N\) be prime, \(Q>53\), \(Q\nmid N\), and put

\[
L=\log4,\qquad
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},
\]
\[
\alpha_*=-\frac{17}{36}+\frac{i\delta}{4\pi}+\frac1Q.
\tag{1}
\]

The final flavor is \(\alpha=\alpha_*+s_N\), with one common tiny real \(s_N\) for every subgroup and character at rank \(N\). It keeps

\[
a=e^{2\pi i\alpha},\quad x=a^2,\quad u=v=p/a,\quad p=q=e^{2\pi i\tau}
\]

at the original supporting radii and preserves \(xuv=p^2\).

For every subgroup \(H\subset E_\tau\) of order \(m\), set

\[
K=[2]^{-1}H,\qquad S=K\setminus H,\qquad |K|=4m,\quad |S|=3m.
\]

Let \(\mathcal Z_S\) be its complete original \(SU(3m)\) gamma numerator. Let

\[
\Delta_{H,\perp}(1)=
\prod_{\chi\in\widehat H\setminus\{1\}}\det B_{H,\chi}(1)
\tag{2}
\]

be the actual product of the \(3\times3\) punctured-grid normal blocks. It contains all \(3m-3\) nonzero-character directions. No standard principal-minor estimate is substituted for (2).

The exact whole-fiber identity from [the subgroup normal construction](../tmp/subgroup-bethe-normal.md) is

\[
\boxed{
\frac{\mathcal Z_H^{(3)}(\xi)}
{\prod_{\chi\ne1}\det B_{H,\chi}(\xi)}
=\mathcal C_H\,\mathfrak n(\xi),\qquad
\mathcal C_H=\frac{\mathcal Z_S}{4\Delta_{H,\perp}(1)},
\quad \mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi}.
}
\tag{3}
\]

Thus the scalar to be estimated retains the electric ends \(0,\infty\) and vector fiber \(-1\). The trivial character, its first normal jet, and the original cap/current remain outside (3).

The result of this note is the very deep part of

\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\left(1+\sum_{|H|=m}|\mathcal C_H|\right)=0.
}
\tag{4}
\]

For \(Y\le m/\log^8m\), (4) already follows from the selected compact/transition normal theorem. The new argument covers every remaining quotient shape \(Y>m/\log^8m\) on the same refined phase. The restriction \(3\mid N\) belongs to this component geometry; it is not used to discard ranks from an original-index assertion.

## Very deep coordinates

Write the quotient lattice in reduced form

\[
L_H=\omega(\mathbb Z+\sigma\mathbb Z),\qquad
Y=\operatorname{Im}\sigma.
\]

A primitive shortest vector is

\[
\omega=\frac{C\tau+D}{m},\qquad
C=ah,\quad D=hr-bn,\quad an=m,\quad\gcd(h,b)=1.
\]

Put \(g=\gcd(C,D)\), \(c=C/g\), \(d=D/g\), and \(M=m/g\). A base modular transformation with bottom row \((c,d)\) gives

\[
w=c\tau+d,\quad R=|w|^2,\quad
\tau'=\frac{a_\gamma\tau+b_\gamma}{c\tau+d},\quad
P'=\frac{2\pi\operatorname{Im}\tau}{R},
\]
\[
H'=H_{M,g,r'},\qquad
\omega=w/M,\qquad
Y=\frac{m\,\operatorname{Im}\tau}{g^2R}
=\frac{MP'}{2\pi g}.
\tag{5}
\]

The standard carry is included in the characters

\[
\chi_{b_1,\nu}(j,k)=
\exp 2\pi i\left[\frac{b_1j}{M}
+\left(\frac{\nu}{g}+\frac{b_1r'}{Mg}\right)k\right].
\tag{6}
\]

In the remaining family,

\[
Y>\frac m{\log^8m}
\quad\Longrightarrow\quad
g^2R\le C_0\log^8m,\qquad
|C|+|D|\le C_0\log^4m,\qquad g\le C_0\log^4m.
\tag{7}
\]

These bounds are uniform because the original base torus stays in a fixed compact set. In particular every modular and layer factor in a local derivative or character clearance is at most a fixed power of \(\log m\), whereas the quotient nome is exponentially small:

\[
P=e^{2\pi i\sigma},\qquad |P|=e^{-2\pi Y}.
\]

## One exact matrix function for all shears

At the rational center, the transformed vertical flavor coefficient is

\[
\beta_*=\frac{17c}{36}+\frac{24d-53c}{48Q}.
\]

Fix the integer \(B=\lfloor g\beta_*\rfloor\) while the small physical phase varies. If necessary invert the flavor and shift a quotient period so its center fraction lies in \([0,1/2]\); inversion multiplies the cubic normal determinant by a sign and does not affect its modulus. Let \(t\) denote this folded center fraction.

With \(a'=e^{2\pi i\alpha/w}\) and \(p'=e^{2\pi i\tau'}\), use

\[
P=(p')^{M/g}e^{2\pi ir'/g},\qquad
A=(a')^MP^{-B},
\]
\[
u=(p')^{b_1/g}\zeta_\nu,\qquad
y=(a')^{b_1}u^{-B},\qquad \zeta_\nu=e^{-2\pi i\nu/g}.
\tag{8}
\]

At the center, \(|A|=|P|^t\) and \(|y|=|u|^t\). These are genuine character variables, not an independent sampling. Character inversion
\((b_1,\nu)\mapsto(M-b_1,-\nu-r')\) gives exactly

\[
(u,y)\longmapsto(P/u,A/y).
\tag{9}
\]

The integer nome shifts in (8) leave the complete twisted theta expression unchanged: the power of \(u\) from the Kronecker quasi-period cancels the displayed \(u^{-B}\) in \(y\).

For clarity, an explicit universal matrix realization is available. Put

\[
F_P(Z,u)=
\frac{\theta_P'(1)\theta_P(uZ)}
{\theta_P(u)\theta_P(Z)},
\]
\[
S(Z)=y^2F_P(A^2Z,u)+2y^{-1}F_P(Z/A,u)
-y^{-2}F_P(Z/A^2,u)-2yF_P(AZ,u),
\]
\[
K_A(Z)=
Z\partial_Z\log
\frac{\theta_P(A^2Z)\theta_P(Z/A)^2}
{\theta_P(Z/A^2)\theta_P(AZ)^2}.
\]

Let

\[
\kappa_1=K_A(-1),\quad
\kappa_2=K_A(\sqrt P),\quad
\kappa_3=K_A(-\sqrt P),
\]
\[
q=\sum_{X\in\{1,-1,\sqrt P,-\sqrt P\}}K_A(X)-S(1),
\quad b_1^{\rm mat}=S(-1),\quad
b_2^{\rm mat}=\sqrt u\,S(\sqrt P),\quad
b_3^{\rm mat}=\sqrt u\,S(-\sqrt P).
\]

The harmless diagonal character gauge makes these the symmetric off-diagonal entries of the exact punctured matrix. Every square root uses the stated additive period; changing its extension only conjugates the matrix. If \(G(P,A;u,y)\) is its determinant, then the actual physical block is

\[
\boxed{\det B_{H,\chi}(1)=\omega^{-3}G(P,A;u,y).}
\tag{10}
\]

This is also the multiplicative version of the completed Kronecker matrix symbol. It retains the subtraction of the removed coset from every diagonal.

The use of the same matrix function for all \((u,y)\) in (8) is an identity, not an extrapolation from a cyclic power relation. On its convergent annulus the bilateral Kronecker expansion is
\[
F_P(Z,u)=-\sum_{h\in\mathbb Z}\frac{Z^h}{1-uP^h}.
\]
Move each shifted argument \(A^sX\) to that annulus using its exact nome multiplier before inserting this expansion. Its terms contain precisely \(yA^h,uP^h\) and their complementary inverses. The geometric sums and the half-period signs therefore give the same complete alias functions for arbitrary phases of \(A,u,y\) with the displayed radial relations. This verifies that all vertical labels and the shear phases in (8) remain in the new calculation.

## Corrected open-strip product

The new [complete alias calculation](../tmp/deep-nonstandard-alias.md) defines in the quarter strip

\[
v=\frac{y^2}{\sqrt u},\quad
w_1=\frac{\sqrt u}{y},\quad
D_1=\frac{A^2}{\sqrt P},\quad
E_1=\frac{\sqrt P}{A},
\quad
\bar v=D_1/v,\quad \bar w_1=E_1/w_1.
\tag{11}
\]

Its exact determinant has degree at least two in each pair
\((v,w_1)\), \((\bar v,\bar w_1)\). The barred degree-two coefficient factors as

\[
\begin{aligned}
G_2={}&\frac{4(v-w_1)^2}{1-u}\\
&\times[\bar v(1-v)(1-vw_1)-\bar w_1(1-w_1)^2(1+w_1)]\\
&\times[\bar v(1+v)(1-vw_1)-\bar w_1(1+w_1)^2(1-w_1)].
\end{aligned}
\tag{12}
\]

The separate degree-two vanishing makes the complete remainder relative even at the mirrored middle character. Three new exact symbolic certificates and their outputs are linked from the alias companion.

For \(0<b_1\le M/2\), the exact complete aliases give the following uniform relative formulas on the three open strips:

\[
\begin{array}{c|c|c}
t&\mathcal L& G/(4\mathcal L)\\ \hline
(0,1/4)&1&
\displaystyle\frac{(1-y)^4(1-u/y^4)}{1-u}\\[4pt]
(1/4,1/3)&A^4/P&
\displaystyle\frac{(1-u/y^3)^2(1-y^4/u)(1-y)^2}{1-u}\\[4pt]
(1/3,1/2)&P/A^2&
\displaystyle\frac{(1-y^3/u)^2(1-u/y^2)^3}{1-u}.
\end{array}
\tag{13}
\]

The error in each row is
\(\operatorname{poly}(\kappa^{-1})e^{-cM\kappa}\), where
\(\kappa\) is the effective horizontal decay \(2\pi Y/M\) times the distance to the adjacent critical fractions. It remains relative for every edge. Equation (9) supplies the other half, including the single middle mode when \(M\) is even.

At a noncritical rational center, every required fractional distance is at least \(c/Q\). By (7), \(M\kappa\ge cY/Q\gg\log m\), uniformly over the very deep family. The tiny physical perturbation leaves these margins unchanged to relative \(1+o(1)\).

Each nonconstant numerator factor in its row of (13) has modulus below one before subtracting it from one. Summing its convergent Euler bound over every \(b_1\) and \(\nu\) gives

\[
\sum_{\chi:\,b_1\ne0}
\left|\log\left|\frac{G_\chi}{4\mathcal L}\right|\right|
\le \frac{Cm}{Y\eta}+o(1)=O(\log^C m),
\tag{14}
\]

where \(\eta\ge c/Q\) is the fractional strip margin. Every shear phase is retained; the modulus bound is uniform in those phases.

The quadratic cost is therefore the continuous tent

\[
\boxed{
J(t)=
\begin{cases}
0,&0\le t\le1/4,\\
4t-1,&1/4\le t\le1/3,\\
1-2t,&1/3\le t\le1/2.
\end{cases}}
\tag{15}
\]

The old formal \(4M^3(p'/a'^2)^M\) is the bulk expression only above \(t=1/3\). Below it, \(4M^3(a'^4/p')^M\) is larger. Dropping this competing alias would overestimate the inverse normal cost.

## Every critical strip

At \(t=0,1/4,1/3,1/2\), the unit aliases must be summed before estimating a nome tail. The alias companion proves exact rational edge models and the following bulk models:

\[
\begin{array}{c|c|c|c}
t&\text{common monomial}&\text{bulk model after normalization}
&\text{resonant order}\\ \hline
1/4&1&
\displaystyle\frac{4R_1(1-r_1)(1-R_1/r_1)}{(1-R_1)^2}
&1\\[5pt]
1/3&4P/A^2&
(r_1-1)^2(R_1/r_1-1)^2&2\\[3pt]
1/2&1&
\displaystyle\frac{4R_1(r_1-R_1)^3(r_1-1)^3}
{r_1^3(R_1-1)^3(R_1+1)^2}
&3\\[6pt]
0&1&
\displaystyle-\frac{4(y-A)^4(y-1)^4(Ay-1)^2(y-A^2)^2}
{y^6(A^2-1)^3(A^2+1)^2}
&4,4,2,2.
\end{array}
\tag{16}
\]

Here the unit variables are respectively
\[
(R_1,r_1)=(D_1^2,v^2),\quad
(A^3/P,y^3/u),\quad
(E_1^2,w_1^2).
\]
Their true \(Q\)-primary components survive because \(Q\nmid m\). The denominators and distinct resonant sets are therefore separated by inverse powers of \(Q\).

Every critical rational fraction forces \(Q\mid(24d-53c)\). The resulting unit phases have rational denominators \(O(Q)\). Their resonant equations impose one of finitely many congruences
\[
b_1\equiv kM\pmod Q,
\qquad k\in\{-1,0,1,2\},
\]
with possibly additional vertical restrictions. Hence there are at most
\[
C(m/Q+g)
\tag{17}
\]
horizontal bulk resonances in each subgroup. No resonance is discarded from the normal determinant.

The first nonzero physical-flavor jets of (16) are explicit. For example, at the third wall and \(r_1=1\),
\[
\frac{d^2}{ds^2}\bigl[(r_1-1)^2(R_1/r_1-1)^2\bigr]
=2\left(\frac{6\pi ib_1}{c\tau+d}\right)^2(R_1-1)^2.
\tag{18}
\]
The other third-wall resonance uses \(M-b_1\). The quarter, half, and zero models have the stated first nonzero orders, with frequencies among
\(b_1,M-b_1,M+b_1,2M-b_1\). These frequencies are nonzero for a nontrivial horizontal character. Torsion clearance and (7) give a polynomial lower bound on each jet.

Choose a bulk/edge cutoff
\[
\frac{2\pi Y}{M}\min(b_1,M-b_1)\ge K_*\log(mQ+e)
\tag{19}
\]
with a sufficiently large fixed \(K_*\). In the bulk, the omitted edge terms and their fixed-order derivatives are smaller than any specified inverse power of \(mQ\). Complete theta tails have error
\(\operatorname{poly}(m,Q)e^{-cY}\). These errors are smaller than the first nonzero jets in (18) and its three companion cases. Thus the jets belong to the actual finite-rank block, not only its limiting model.

The complementary edge windows contain at most
\[
C\left(g+\frac{m\log(mQ+e)}Y\right)=O(\log^9m)
\tag{20}
\]
characters, counting every vertical label \(\nu\) and both ends. Their full rational edge models are retained. After clearing their denominators, each has at most 1000 exponential monomials in the physical flavor variable and a unique extreme-frequency coefficient of polynomial size. On these windows \(|u|\ge(mQ)^{-C}\). Distinct frequencies, combinations of \(M/(c\tau+d)\) and \(b_1/(c\tau+d)\), have inverse-polynomial separation because \(b_1\ll M\). The finite Vandermonde system therefore gives a genuine nonzero derivative of order at most 999, bounded below by \((mQ)^{-C}\). The alias companion displays the edge models and their extreme coefficients explicitly.

This bounded-order anchor applies even when an edge value itself is zero or exponentially small. At the third wall the block is first divided by the analytic nonzero monomial \(4P/A^2\); no quadratic factor is lost in that normalization.

## Common local selection for the horizontal product

Use the existing refined phase interval of radius \(\rho_m\), with

\[
\log(1/\rho_m)=O(m/\log^4m).
\tag{21}
\]

The [local finite-jet lemma](../tmp/deep-nonstandard-phase.md) turns an actual derivative anchor of fixed order into a lower anchor at a point of the same small complex disk. Cauchy's estimate contributes only \(O(\log(1/\rho_m))\) to its logarithm. Cartan's estimate on a fixed enlargement of that disk then excludes real length \(O(\rho_me^{-H_*})\) per block and gives a lower logarithmic cost

\[
C H_*\{\log(1/\rho_m)+\log(mQ+e)\}
\tag{22}
\]

for the actual normalized block. Its holomorphic upper bound on this disk is polynomial: the exact resummations retain their unit-root denominators, and the third-wall common monomial has already been removed. The disk is much smaller than the physical theta-pole clearance.

Apply this to every resonant bulk block in (17) and every edge in (20), for all very deep \(H\). The total number is polynomial in \(m\). Taking \(H_*=C_*\log(m+e)\) makes the union of these bad sets an arbitrarily small fixed fraction of the original real interval. The total cost within one subgroup is at most

\[
C(m/Q+g+\log^9m)\log(m+e)
\{\log(1/\rho_m)+\log(mQ+e)\}
 =o(m^2),
\tag{23}
\]

uniformly in (7). For example, it is bounded by
\[
C\left[\frac{m^2}{\log^5m}+m\log^{12}m\right].
\]
The deliberately loose logarithmic power absorbs all edge and derivative factors. Nonresonant bulk values remain polynomially bounded away from zero on the entire interval, by their actual center bound and uniform derivative estimate.

This is a common physical phase refinement, not a separate phase for each subgroup or mode. It avoids both the assumption of relative continuity of a raw exponentially small block and an unquantified generic nonvanishing assertion.

## Entire vertical product

The vertical characters \(b_1=0\), \(1\le\nu<g\), are included by a separate exact symmetry. The [vertical companion](../tmp/deep-nonstandard-vertical.md) proves that
\(\det B_{H,\chi}(\alpha)\) descends to \(E_\tau/\ker\chi\), with divisor degree at most \(48d_\chi\), where \(d_\chi=\operatorname{ord}\chi\le g\). This follows by reindexing the balanced completed theta traces; no period constant remains.

The physical triple-pole coefficient remains uniformly nonzero on that quotient. Its reduced height is at most \(Cm/d_\chi\). The resulting zero-distance bound is

\[
\log|\det B_{H,\chi}(\alpha)|
\ge-C[m+d_\chi\log(m+e)+d_\chi\log(1/\eta)].
\tag{24}
\]

Since \(\sum_{\nu=1}^{g-1}d_{\chi_{0,\nu}}\le g^2\), deleting an arbitrarily small fixed fraction of the same phase interval around their full zero divisors gives

\[
\boxed{
\log^+\left|
\prod_{\nu=1}^{g-1}\det B_{H,\chi_{0,\nu}}(1)
\right|^{-1}
\le C[mg+g^2\log(1/\rho_m)+g^2\log(m+e)]
=o(m^2).
}
\tag{25}
\]

The last step uses (7) and (21). The conservative original zero count is polynomial in \(m\), so this refinement is compatible with (22)–(23) and with the previously controlled standard and compact normal sets.

If a later current construction changes the phase radius, the precise needed condition is \(mg+g^2\log(1/\rho_m)=o(m^2)\). The zero-mode/jet route imposes no stronger radius at this stage.

## Complete normal cost

Combine the open-strip product, the four complete wall selections, and the vertical product. The original factor \(\omega^{-3}\) in (10) contributes \(O(m\log m)\), with its correct sign and rank power. A vertical block count \(g-1\) instead of the horizontal \(m-g\) changes the common monomial logarithm by at most \(CgY=O(m)\).

At the final common selected phase define

\[
b_N=\{g\beta_N\},\qquad
s_N^{\rm frac}=\min(b_N,1-b_N),\qquad
\beta_N=\frac{17c}{36}+\frac{24d-53c}{48Q}-cs_N.
\]

The phase displacement in the fraction is exponentially small. Since \(J\) is Lipschitz, evaluating its monomial at the rational center or the final point changes the full logarithm by \(o(m^2)\), uniformly in (7).

The completed uniform lower bound is

\[
\boxed{
-\log|\Delta_{H,\perp}(1)|
\le \frac{m^2P'}{g^2}\,J(s_N^{\rm frac})+o(m^2),
\qquad Y>m/\log^8m.
}
\tag{26}
\]

Its error is uniform over every growing cusp, shear, and all nonzero characters. The complete upper estimates for the same normalized models and the physical matrix upper bound give the corresponding two-sided action

\[
\boxed{
\log|\Delta_{H,\perp}(1)|
=-\frac{m^2P'}{g^2}\,J(s_N^{\rm frac})+o(m^2).
}
\tag{27}
\]

In particular the normal inverse cost is generally quadratic. No subquadratic claim is made for it alone.

### Individual block and fixed-jet interface

The same selected phase gives the stronger per-block bound

\[
\boxed{
\max_{\substack{H:\,Y>m/\log^8m\\\chi\ne1}}
\log^+|\det B_{H,\chi}(1)|^{-1}\le Cm.
}
\tag{27a}
\]

For a horizontal block the explicit monomial costs at most \(2\pi YJ\le Cm\). The normalized selected jet cost (22) is
\(O(m/\log^3m+\log^2m)\), and every other horizontal factor is polynomial. For a vertical block, (24) gives
\[
C[m+d_\chi\{\log m+\log(1/\eta)\}]
\le C[m+\log^4m\cdot m/\log^4m]\le Cm.
\]
Thus (27a) does not follow by assuming the whole product is subquadratic; it follows directly from the actual per-mode estimates.

At the punctured anchor \(S\), physical theta arguments have torus clearance \(c/(mQ)\), because their differences lie in \(K\) and \(Q\nmid4m\). The final real phase refinement preserves this clearance. Consequently the entries of \(B_{H,\chi}(1)\), their cofactors, and every fixed number of physical-coordinate derivatives have polynomial upper bounds in \(mQ\). Dividing the adjugate by the actual determinant in (27a) yields

\[
\boxed{
\max_{\substack{H:\,Y>m/\log^8m\\\chi\ne1}}
\log^+\|B_{H,\chi}(1)^{-1}\|\le Cm,
\qquad
\log^+\left|
\operatorname{tr}\bigl(B_{H,\chi}(1)^{-1}\partial B_{H,\chi}(1)\bigr)
\right|\le Cm
}
\tag{27b}
\]

for each fixed coordinate derivative at this anchor. The same conclusion holds for the inverse coefficient \(d_{H,\chi}^{-1}\), since \(\det B_{H,\chi}(1)=4d_{H,\chi}\). Fixed higher jets only introduce a fixed power of this bound.

Equations (27a)–(27b) are the individual interface required by a first-normal-jet sum. They retain all blocks and need no additional phase exclusions. They do not evaluate the residual zero-character current or its original cap.

## Signed source before the envelope

The exact finite-rank source input is

\[
|\mathcal Z_S|^2=|\mathcal I_1|\,|\mathcal Z_K|\,|\mathcal Z_H|^2.
\tag{28}
\]

The [signed source companion](../tmp/deep-nonstandard-source.md) proves a uniform action formula on the very deep family. Put

\[
Z_c=\frac{\operatorname{Re}(c\tau+d)}{g|c\tau+d|^2},
\qquad |Z_c|\le\frac{\pi}{L},
\qquad
\epsilon_N=\operatorname{sgn}(1/2-b_N).
\]

At the endpoints choose either sign. Define

\[
G_0(t)=
\begin{cases}
t(5-18t),&0\le t\le1/4,\\
(1-2t)(9t-2),&1/4\le t\le1/2,
\end{cases}
\]
\[
G_1(t)=
\begin{cases}
t^2(5-18t),&0\le t\le1/4,\\
(1-2t)(3t-1)^2,&1/4\le t\le1/2.
\end{cases}
\]

Then

\[
\boxed{
\frac{\log|\mathcal Z_S|}{(3m)^2}
=-\frac{P'}{9g^2}
\bigl[G_0(s_N^{\rm frac})+
\epsilon_NG_1(s_N^{\rm frac})Z_c\bigr]+o(1).
}
\tag{29}
\]

The source proof does not use fixed-cusp constants outside their scope. Its new primitive-vector argument shows that two competing deep cusp coordinates have determinant divisible by \(m\); a polylogarithmically growing vector cannot coexist with a distinct fixed vector. The complete inherited numerator subsequence classification therefore gives the uniform \(o(m^2)\) source error. Replacing the boundary fraction by the current one costs \(O(1/Q+|s_N|)\) uniformly, even if \(C/Q\) does not tend to zero.

Combining (27) and (29) before taking an envelope gives the actual quotient action

\[
\boxed{
\frac1{(3m)^2}\log|\mathcal C_H|
=\frac{P'}{9g^2}
\bigl[J(t)-G_0(t)-\epsilon_NG_1(t)Z_c\bigr]+o(1),
\qquad t=s_N^{\rm frac}.
}
\tag{30}
\]

The factor four in (3) is retained and contributes only \(O(1)\). The exact sign certificate is

\[
J(t)-G_0(t)-\epsilon G_1(t)Z_c
\le
\begin{cases}
-\kappa_0t(5-18t),&0\le t\le1/4,\\
-\kappa_0(1-3t)(6t-1),&1/4\le t\le1/3,\\
-\kappa_1(1-2t)(3t-1),&1/3\le t\le1/2,
\end{cases}
\tag{31}
\]

where
\[
\kappa_0=1-\frac{\pi}{4L}>0,\qquad
\kappa_1=3-\frac{\pi}{2L}>0.
\]

Thus the joint action is nonpositive. The zero-margin cases \(t=0,1/3,1/2\) are included in the complete normal selection; a strictly negative uniform gap is not assumed there.

The earlier single-exponent formal cost would instead predict a positive value for the family \(7r-n=1\), \(n\equiv6\pmod7\), whose limiting fraction is \(11/36\). That prediction is not an actual violating family: the complete alias uses \(4t-1=2/9\) there, not \(1-2t=7/18\), and (31) makes its actual joint action negative.

## Whole-family consequence and current boundary

There are at most \(m(1+\log m)\) subgroup labels. Equations (30)–(31) prove zero upper added-one quadratic pressure for the absolute sum of the entire very deep scalar quotient. The existing \(Y\le m/\log^8m\) theorem remains valid at the common refined phase, so (4) follows for the full three-coset family.

All new exclusions remove only an arbitrarily small fixed fraction of the existing phase interval. They can be intersected with the standard, compact-normal, and current/jet exclusions already proved by the companion routes. The same real phase is used for every label at rank \(N\); no independent regulator is chosen at ranks \(m,3m,4m\).

This completes the source divided by all nonzero-character normal blocks on the whole quotient fiber (3). It does not evaluate the unsymmetrized trivial-character residue, the first transverse jet of the hard-reduced density, the original cap and winding assignment, or the coherent nonstandard complement. Those quantities remain with their actual original-current data. No full-index pressure or original four-charge entropy conclusion follows from (4).
